// Command hubblefit fits the Hubble law v = H d, a line through the origin, to the velocities and distances of
// galaxies, with the uncertainty of the slope and the residuals. It is the simulation hubblefit of A1, Chapter 11:
//
//	go run ./A1/hubblefit -out A1/hubblefit/out
//
// It fits four sets: the 24 objects of Hubble (1929) with his distances (data/A1/hubble1929), the same objects
// with the distances of Cosmicflows-4 (data/A1/cf4-hubble), the galaxies of Cosmicflows-4 with a distance from a
// type Ia supernova out to 400 Mpc, and the galaxies of the lab with their SDSS redshifts (data/A1/sdss-galaxies).
// It writes fits.csv, the residuals of each set and summary.json. With no -out it prints the fits.
//
// With -in it fits the reader's own table instead: a CSV file with the columns name, d_mpc and v_kms, and if it
// has them e_d_mpc and e_v_kms.
package main

import (
	"encoding/json"
	"flag"
	"fmt"
	"io"
	"os"
	"path/filepath"
	"strings"

	"github.com/tamnd/physics3-handbook/sims/A1/hubblefit/model"
)

// Set is a set of galaxies with its fits.
type Set struct {
	Name   string        `json:"name"`
	Source string        `json:"source"`
	Fits   []model.Fit   `json:"fits"`
	Points []model.Point `json:"-"`
	Best   int           `json:"-"` // the fit whose residuals are written
}

// Summary is the content of summary.json.
type Summary struct {
	Pec  float64 `json:"pec_kms"`
	Q0   float64 `json:"q0"`
	Sets []Set   `json:"sets"`
	// the fit of Hubble (1929) with the solar motion, with his distances and with those of Cosmicflows-4
	SolarHubble *model.Solar `json:"solar_hubble1929,omitempty"`
	SolarCF4    *model.Solar `json:"solar_hubble1929_cf4,omitempty"`
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "hubblefit:", err)
		os.Exit(1)
	}
}

func readTable(path string) (model.Table, error) {
	f, err := os.Open(path)
	if err != nil {
		return model.Table{}, err
	}
	defer f.Close()
	return model.ReadTable(f)
}

func readPoints(path string, c model.Columns) ([]model.Point, error) {
	t, err := readTable(path)
	if err != nil {
		return nil, err
	}
	pts, err := t.Points(c)
	if err != nil {
		return nil, fmt.Errorf("%s: %v", path, err)
	}
	return pts, nil
}

// hubbleCF4 joins the velocities of Hubble (1929) to the distances of the same objects in Cosmicflows-4.
// It also gives both sets with the directions of the objects (ra_deg, dec_deg), if the table has them, for the fit
// with the solar motion; with no directions the two are nil.
func hubbleCF4(h29 []model.Point, path string) ([]model.Point, []model.Sky, []model.Sky, error) {
	t, err := readTable(path)
	if err != nil {
		return nil, nil, nil, err
	}
	names, err := t.Names("object")
	if err != nil {
		return nil, nil, nil, fmt.Errorf("%s: %v", path, err)
	}
	d, err := t.Col("d_mpc")
	if err != nil {
		return nil, nil, nil, fmt.Errorf("%s: %v", path, err)
	}
	sd, err := t.Col("e_d_mpc")
	if err != nil {
		return nil, nil, nil, fmt.Errorf("%s: %v", path, err)
	}
	var ra, dec []float64
	_, okr := t.Cols["ra_deg"]
	_, okd := t.Cols["dec_deg"]
	if okr && okd {
		if ra, err = t.Col("ra_deg"); err != nil {
			return nil, nil, nil, fmt.Errorf("%s: %v", path, err)
		}
		if dec, err = t.Col("dec_deg"); err != nil {
			return nil, nil, nil, fmt.Errorf("%s: %v", path, err)
		}
	}
	dist := map[string]model.Sky{}
	for i, n := range names {
		if d[i] > 0 {
			s := model.Sky{Point: model.Point{Name: n, D: d[i], SigD: sd[i]}}
			if ra != nil {
				s.RA, s.Dec = ra[i], dec[i]
			}
			dist[n] = s
		}
	}
	var out []model.Point
	var skyH, skyC []model.Sky
	for _, p := range h29 {
		q, ok := dist[p.Name]
		if !ok {
			return nil, nil, nil, fmt.Errorf("%s: no distance of %q", path, p.Name)
		}
		out = append(out, model.Point{Name: p.Name, D: q.D, SigD: q.SigD, V: p.V})
		if ra != nil {
			skyH = append(skyH, model.Sky{Point: p, RA: q.RA, Dec: q.Dec})
			skyC = append(skyC, model.Sky{Point: out[len(out)-1], RA: q.RA, Dec: q.Dec})
		}
	}
	return out, skyH, skyC, nil
}

func both(name, source string, pts []model.Point, pec float64) (Set, error) {
	pl, err := model.Plain(pts)
	if err != nil {
		return Set{}, fmt.Errorf("%s: %v", name, err)
	}
	wt, err := model.Weighted(pts, pec)
	if err != nil {
		return Set{}, fmt.Errorf("%s: %v", name, err)
	}
	return Set{Name: name, Source: source, Fits: []model.Fit{wt, pl}, Points: pts}, nil
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("hubblefit", flag.ContinueOnError)
	fs.SetOutput(w)
	h29 := fs.String("hubble1929", "../data/A1/hubble1929/extract/hubble1929.csv", "Hubble (1929), Table 1, from the folder sims")
	h29cf := fs.String("hubblecf4", "../data/A1/cf4-hubble/extract/hubble1929-cf4.csv", "the same objects in Cosmicflows-4")
	cf4 := fs.String("cf4", "../data/A1/cf4-hubble/extract/cf4-snia.csv", "the SN Ia galaxies of Cosmicflows-4")
	lab := fs.String("lab", "../data/A1/sdss-galaxies/extract/galaxies.csv", "the galaxies of the lab")
	in := fs.String("in", "", "fit this table only: columns name, d_mpc, v_kms and optionally e_d_mpc, e_v_kms")
	pec := fs.Float64("pec", 300, "the spread of peculiar velocities in the weights, km/s")
	q0 := fs.Float64("q0", -0.55, "the deceleration parameter of the corrected fit of the SN Ia galaxies")
	out := fs.String("out", "", "output folder; with none, print the fits only")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if *pec < 0 {
		return fmt.Errorf("pec %g is negative", *pec)
	}
	if *in != "" {
		t, err := readTable(*in)
		if err != nil {
			return err
		}
		c := model.Columns{Name: "name", D: "d_mpc", V: "v_kms"}
		if _, ok := t.Cols["e_d_mpc"]; ok {
			c.SigD = "e_d_mpc"
		}
		if _, ok := t.Cols["e_v_kms"]; ok {
			c.SigV = "e_v_kms"
		}
		pts, err := t.Points(c)
		if err != nil {
			return fmt.Errorf("%s: %v", *in, err)
		}
		s, err := both(filepath.Base(*in), *in, pts, *pec)
		if err != nil {
			return err
		}
		return print(w, Summary{Pec: *pec, Sets: []Set{s}})
	}

	var sets []Set
	hp, err := readPoints(*h29, model.Columns{Name: "object", D: "r_mpc", V: "v_kms"})
	if err != nil {
		return err
	}
	pl, err := model.Plain(hp)
	if err != nil {
		return fmt.Errorf("hubble1929: %v", err)
	}
	sets = append(sets, Set{Name: "hubble1929", Source: "Hubble (1929), Table 1: his distances and velocities",
		Fits: []model.Fit{pl}, Points: hp})

	hc, skyH, skyC, err := hubbleCF4(hp, *h29cf)
	if err != nil {
		return err
	}
	var solH, solC *model.Solar
	if skyH != nil {
		sh, err := model.SolarFit(skyH)
		if err != nil {
			return fmt.Errorf("hubble1929 with the solar motion: %v", err)
		}
		sc, err := model.SolarFit(skyC)
		if err != nil {
			return fmt.Errorf("hubble1929-cf4 with the solar motion: %v", err)
		}
		solH, solC = &sh, &sc
	}
	s, err := both("hubble1929-cf4", "the velocities of Hubble (1929) against the distances of Cosmicflows-4", hc, *pec)
	if err != nil {
		return err
	}
	sets = append(sets, s)

	cp, err := readPoints(*cf4, model.Columns{Name: "pgc", D: "d_mpc", SigD: "e_d_mpc", V: "vcmb"})
	if err != nil {
		return err
	}
	s, err = both("cf4-snia", "Cosmicflows-4, the galaxies with a SN Ia distance: cz in the CMB frame", cp, *pec)
	if err != nil {
		return err
	}
	cw, err := model.Weighted(model.Correct(cp, *q0), *pec)
	if err != nil {
		return fmt.Errorf("cf4-snia corrected: %v", err)
	}
	cw.Q0, cw.Corrected = *q0, true
	s.Fits = append(s.Fits, cw)
	near := model.MaxD(cp, 200)
	nw, err := model.Weighted(near, *pec)
	if err != nil {
		return fmt.Errorf("cf4-snia within 200 Mpc: %v", err)
	}
	sets = append(sets, s, Set{Name: "cf4-snia-200", Source: "the same galaxies within 200 Mpc",
		Fits: []model.Fit{nw}, Points: near})

	lt, err := readTable(*lab)
	if err != nil {
		return err
	}
	nameByPGC(lt)
	lp, err := lt.Points(model.Columns{Name: "name", D: "d_mpc", SigD: "e_d_mpc", V: "z_sdss", SigV: "zerr_sdss",
		VScale: model.C})
	if err != nil {
		return fmt.Errorf("%s: %v", *lab, err)
	}
	s, err = both("lab", "the galaxies of the lab: v = cz from the heliocentric SDSS redshift", lp, *pec)
	if err != nil {
		return err
	}
	sets = append(sets, s)

	sum := Summary{Pec: *pec, Q0: *q0, Sets: sets, SolarHubble: solH, SolarCF4: solC}
	if *out == "" {
		return print(w, sum)
	}
	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	cmd := "# go run ./A1/hubblefit " + strings.Join(args, " ") + "\n"
	if err := write(*out, "fits.csv", cmd+FitTable(sets)); err != nil {
		return err
	}
	for _, s := range sets {
		if s.Name == "cf4-snia-200" {
			continue
		}
		res := model.Residuals(s.Points, s.Fits[s.Best])
		if err := write(*out, "residuals-"+s.Name+".csv", cmd+ResidualTable(res)); err != nil {
			return err
		}
	}
	js, err := json.MarshalIndent(sum, "", "  ")
	if err != nil {
		return err
	}
	return write(*out, "summary.json", string(js)+"\n")
}

// FitTable is the CSV of the fits of the sets.
func FitTable(sets []Set) string {
	var b strings.Builder
	b.WriteString("set,method,corrected,n,h,sigma_h,sigma_h_scatter,chi2,dof,rms_kms,pec_kms,hubble_time_gyr\n")
	for _, s := range sets {
		for _, f := range s.Fits {
			fmt.Fprintf(&b, "%s,%s,%t,%d,%.2f,%.2f,%.2f,%.1f,%d,%.0f,%g,%.3f\n", s.Name, f.Method, f.Corrected, f.N, f.H,
				f.SigH, f.SigHScat, f.Chi2, f.DOF, f.RMS, f.Pec, f.HubbleTime)
		}
	}
	return b.String()
}

// ResidualTable is the CSV of a list of residuals.
func ResidualTable(res []model.Residual) string {
	var b strings.Builder
	b.WriteString("name,d_mpc,e_d_mpc,v_kms,e_v_kms,v_fit_kms,residual_kms,pull\n")
	for _, r := range res {
		fmt.Fprintf(&b, "%s,%.4g,%.3g,%.0f,%.0f,%.0f,%.0f,%.2f\n", r.Name, r.D, r.SigD, r.V, r.SigV, r.VFit, r.R, r.Pull)
	}
	return b.String()
}

func print(w io.Writer, s Summary) error {
	for _, set := range s.Sets {
		fmt.Fprintf(w, "%s (%s)\n", set.Name, set.Source)
		for _, f := range set.Fits {
			extra := ""
			if f.Method == "weighted" {
				extra = fmt.Sprintf(", chi2 %.1f for %d, pec %g km/s", f.Chi2, f.DOF, f.Pec)
			}
			if f.Corrected {
				extra += fmt.Sprintf(", velocities corrected with q0 = %g", f.Q0)
			}
			fmt.Fprintf(w, "  %s, %d galaxies: H = %.1f +- %.1f km/s/Mpc (scatter %.1f), rms %.0f km/s, 1/H = %.2f Gyr%s\n",
				f.Method, f.N, f.H, f.SigH, f.SigHScat, f.RMS, f.HubbleTime, extra)
		}
	}
	for _, x := range []struct {
		name string
		f    *model.Solar
	}{{"hubble1929", s.SolarHubble}, {"hubble1929-cf4", s.SolarCF4}} {
		if x.f != nil {
			fmt.Fprintf(w, "%s with the solar motion, %d objects: K = %.0f +- %.0f km/s/Mpc, X = %.0f +- %.0f, Y = %.0f +- %.0f, Z = %.0f +- %.0f km/s, speed %.0f km/s, rms %.0f km/s\n",
				x.name, x.f.N, x.f.K, x.f.Sig[0], x.f.X, x.f.Sig[1], x.f.Y, x.f.Sig[2], x.f.Z, x.f.Sig[3], x.f.Speed, x.f.RMS)
		}
	}
	return nil
}

func write(dir, name, text string) error {
	return os.WriteFile(filepath.Join(dir, name), []byte(text), 0o644)
}

// nameByPGC names each galaxy of the table that has no name by its number in the PGC, as PGC4401478.
func nameByPGC(t model.Table) {
	n, okn := t.Cols["name"]
	p, okp := t.Cols["pgc"]
	if !okn || !okp {
		return
	}
	for _, row := range t.Rows {
		if n < len(row) && p < len(row) && strings.TrimSpace(row[n]) == "" && strings.TrimSpace(row[p]) != "" {
			row[n] = "PGC" + strings.TrimSpace(row[p])
		}
	}
}
