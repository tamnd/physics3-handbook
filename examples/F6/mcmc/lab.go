package mcmc

import (
	"bufio"
	"errors"
	"fmt"
	"math"
	"os"
	"sort"
	"strconv"
	"strings"

	"github.com/tamnd/physics3-handbook/examples/F6/nlfit"
	"github.com/tamnd/physics3-handbook/examples/F6/posterior"
)

// HubbleData is a Hubble diagram: the redshifts in rising order, the distance moduli and their covariance.
type HubbleData struct {
	Z, Mu []float64
	Cov   [][]float64
}

func readRows(path string) ([][]string, error) {
	f, err := os.Open(path)
	if err != nil {
		return nil, err
	}
	defer f.Close()
	var rows [][]string
	sc := bufio.NewScanner(f)
	sc.Buffer(make([]byte, 1<<20), 1<<20)
	for sc.Scan() {
		if line := strings.TrimSpace(sc.Text()); line != "" {
			rows = append(rows, strings.Split(line, ","))
		}
	}
	return rows, sc.Err()
}

func floats(s []string) ([]float64, error) {
	v := make([]float64, len(s))
	for i, w := range s {
		x, err := strconv.ParseFloat(w, 64)
		if err != nil {
			return nil, err
		}
		v[i] = x
	}
	return v, nil
}

// ReadNodes reads the 20 nodes of the Hubble diagram of DES-SN5YR (nodes.csv, the columns z and mu) and their
// covariance (nodes-cov.csv, a matrix without a header), which carries the systematic uncertainties.
func ReadNodes(nodes, cov string) (HubbleData, error) {
	var h HubbleData
	rows, err := readRows(nodes)
	if err != nil {
		return h, err
	}
	if len(rows) < 3 || rows[0][0] != "z" {
		return h, errors.New("nodes: no header z,mu")
	}
	for _, r := range rows[1:] {
		v, err := floats(r)
		if err != nil || len(v) != 2 {
			return h, fmt.Errorf("nodes: bad row %v", r)
		}
		h.Z, h.Mu = append(h.Z, v[0]), append(h.Mu, v[1])
	}
	rows, err = readRows(cov)
	if err != nil {
		return h, err
	}
	if len(rows) != len(h.Z) {
		return h, fmt.Errorf("nodes: %d rows of covariance for %d nodes", len(rows), len(h.Z))
	}
	for _, r := range rows {
		v, err := floats(r)
		if err != nil || len(v) != len(h.Z) {
			return h, fmt.Errorf("nodes: bad row of covariance")
		}
		h.Cov = append(h.Cov, v)
	}
	return h, nil
}

// ReadHD reads all the supernovae of the Hubble diagram of DES-SN5YR, with the diagonal covariance of their
// uncertainties MUERR_FINAL alone. The modulus moves by -5 log10((1+zHEL)/(1+zHD)), as for the nodes, so that
// it is that of the distance (1+z) D_C(z) at z = zHD.
func ReadHD(path string) (HubbleData, error) {
	var h HubbleData
	rows, err := readRows(path)
	if err != nil {
		return h, err
	}
	if len(rows) < 2 {
		return h, errors.New("hd: empty file")
	}
	col := map[string]int{}
	for i, name := range rows[0] {
		col[name] = i
	}
	type sn struct{ z, mu, u float64 }
	var s []sn
	for _, r := range rows[1:] {
		var v [4]float64
		for k, name := range []string{"zHD", "zHEL", "MU", "MUERR_FINAL"} {
			j, ok := col[name]
			if !ok || j >= len(r) {
				return h, fmt.Errorf("hd: no column %s", name)
			}
			if v[k], err = strconv.ParseFloat(r[j], 64); err != nil {
				return h, err
			}
		}
		s = append(s, sn{v[0], v[2] - 5*math.Log10((1+v[1])/(1+v[0])), v[3]})
	}
	sort.Slice(s, func(i, j int) bool { return s[i].z < s[j].z })
	h.Cov = make([][]float64, len(s))
	for i, p := range s {
		h.Z, h.Mu = append(h.Z, p.z), append(h.Mu, p.mu)
		h.Cov[i] = make([]float64, len(s))
		h.Cov[i][i] = p.u * p.u
	}
	return h, nil
}

// region flat
// MuFlat returns the distance moduli at the rising redshifts z in a flat universe of matter and a
// cosmological constant, with the matter density om and H0 = 70 km/s/Mpc: mu = 5 log10(D_L/10 pc), with
// D_L = (1+z) (c/H0) int_0^z dz'/E(z') and E(z) = sqrt(om (1+z)^3 + 1 - om). The integral runs by
// Simpson's rule on 8 slices between each redshift and the one before.
func MuFlat(z []float64, om float64) []float64 {
	e := func(x float64) float64 { return 1 / math.Sqrt(om*(1+x)*(1+x)*(1+x)+1-om) }
	mu := make([]float64, len(z))
	dc, prev := 0.0, 0.0
	for k, zk := range z {
		h := (zk - prev) / 8
		s := e(prev) + e(zk)
		for i := 1; i < 8; i++ {
			s += float64(2+2*(i%2)) * e(prev+float64(i)*h)
		}
		dc += s * h / 3
		prev = zk
		mu[k] = 5*math.Log10((1+zk)*posterior.C/70*dc) + 25
	}
	return mu
}

// endregion

// region labpost
// LabPost is the posterior of the matter density, H0 and the absolute magnitude M of a type Ia supernova:
// x = (om, H0, M). The moduli of the data were made with M = M70, which gives H0 = 70; a supernova with the
// true magnitude M has the modulus mu + M70 - M, which must equal MuFlat(z, om) - 5 log10(H0/70). The
// residuals are weighted by the inverse of the covariance. The priors are flat in om between 0 and 1 and
// in H0 between 50 and 100, and Gaussian in M, -19.253 +- 0.027, from the Cepheids of SH0ES.
func LabPost(h HubbleData) (LogPost, error) {
	ci, err := nlfit.Inverse(h.Cov)
	if err != nil {
		return nil, err
	}
	n := len(h.Z)
	r := make([]float64, n)
	return func(x []float64) float64 {
		om, h0, m := x[0], x[1], x[2]
		if om <= 0 || om >= 1 || h0 <= 50 || h0 >= 100 {
			return math.Inf(-1)
		}
		mf := MuFlat(h.Z, om)
		shift := m - posterior.M70 - 5*math.Log10(h0/70)
		for k := range r {
			r[k] = h.Mu[k] - mf[k] - shift
		}
		chi2 := 0.0
		for i := range r {
			s := 0.0
			for j := range r {
				s += ci[i][j] * r[j]
			}
			chi2 += r[i] * s
		}
		pm := (m - posterior.MSH0ES) / posterior.USH0ES
		return -(chi2 + pm*pm) / 2
	}, nil
}

// endregion

// DiagPost is LabPost for a Hubble diagram whose covariance is diagonal, without the inverse of the matrix.
func DiagPost(h HubbleData) LogPost {
	n := len(h.Z)
	w := make([]float64, n)
	for i := range w {
		w[i] = 1 / h.Cov[i][i]
	}
	return func(x []float64) float64 {
		om, h0, m := x[0], x[1], x[2]
		if om <= 0 || om >= 1 || h0 <= 50 || h0 >= 100 {
			return math.Inf(-1)
		}
		mf := MuFlat(h.Z, om)
		shift := m - posterior.M70 - 5*math.Log10(h0/70)
		chi2 := 0.0
		for k := range w {
			d := h.Mu[k] - mf[k] - shift
			chi2 += d * d * w[k]
		}
		pm := (m - posterior.MSH0ES) / posterior.USH0ES
		return -(chi2 + pm*pm) / 2
	}
}
