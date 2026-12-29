package linsolve

import (
	"encoding/csv"
	"fmt"
	"math"
	"math/big"
	"os"
	"strconv"
)

const firasFile = "../../../data/A1/cobe-firas/extract/firas-monopole.csv"

// readFIRAS returns the wave numbers (per cm), the intensities (MJy/sr) and their standard uncertainties (MJy/sr)
// of the 43 points of the FIRAS spectrum, as the strings of the file and as numbers.
func readFIRAS() (nu, in, sig []float64, raw [][3]string, err error) {
	f, err := os.Open(firasFile)
	if err != nil {
		return nil, nil, nil, nil, err
	}
	defer f.Close()
	r := csv.NewReader(f)
	r.Comment = '#'
	rows, err := r.ReadAll()
	if err != nil {
		return nil, nil, nil, nil, err
	}
	for _, row := range rows[1:] { // wavenumber_per_cm,intensity_MJy_sr,residual_kJy_sr,sigma_kJy_sr,galaxy_kJy_sr
		x, _ := strconv.ParseFloat(row[0], 64)
		y, _ := strconv.ParseFloat(row[1], 64)
		s, _ := strconv.ParseFloat(row[3], 64)
		nu, in, sig = append(nu, x), append(in, y), append(sig, s/1000)
		raw = append(raw, [3]string{row[0], row[1], row[3]})
	}
	return nu, in, sig, raw, nil
}

// design returns the rows (x^0, ..., x^p)/sigma and the right side y/sigma of a weighted polynomial fit, so that
// |A c - y|² is the chi-square of the fit.
func design(x, y, sig []float64, p int) ([][]float64, []float64) {
	a, b := make([][]float64, len(x)), make([]float64, len(x))
	for i := range x {
		a[i] = make([]float64, p+1)
		for j := range a[i] {
			a[i][j] = math.Pow(x[i], float64(j)) / sig[i]
		}
		b[i] = y[i] / sig[i]
	}
	return a, b
}

func chi2(a [][]float64, b, c []float64) float64 {
	s := 0.0
	for i, v := range MatVec(a, c) {
		s += (v - b[i]) * (v - b[i])
	}
	return s
}

// exactFit solves the normal equations in fractions, from the decimal strings of the file, and returns the
// coefficients and the chi-square of the exact least-squares fit of degree p. With scaled, x runs from -1 to 1
// instead of nu.
func exactFit(raw [][3]string, p int, scaled bool) ([]*big.Rat, float64) {
	rat := func(s string) *big.Rat { r, _ := new(big.Rat).SetString(s); return r }
	lo, hi := rat(raw[0][0]), rat(raw[len(raw)-1][0])
	mid := new(big.Rat).Add(lo, hi)
	mid.Quo(mid, big.NewRat(2, 1))
	half := new(big.Rat).Sub(hi, lo)
	half.Quo(half, big.NewRat(2, 1))
	n := p + 1
	g := make([][]*big.Rat, n)
	h := make([]*big.Rat, n)
	for j := range g {
		g[j] = make([]*big.Rat, n)
		for k := range g[j] {
			g[j][k] = new(big.Rat)
		}
		h[j] = new(big.Rat)
	}
	pw := make([]*big.Rat, 2*n-1)
	for _, r := range raw {
		x := rat(r[0])
		if scaled {
			x.Sub(x, mid).Quo(x, half)
		}
		s := rat(r[2])
		w := new(big.Rat).Mul(s, s)
		w.Inv(w) // 1/sigma² in (kJy/sr)⁻²; the unit cancels in c and is put back in the chi-square below
		pw[0] = big.NewRat(1, 1)
		for k := 1; k < len(pw); k++ {
			pw[k] = new(big.Rat).Mul(pw[k-1], x)
		}
		y := rat(r[1])
		for j := 0; j < n; j++ {
			for k := 0; k < n; k++ {
				g[j][k].Add(g[j][k], new(big.Rat).Mul(w, pw[j+k]))
			}
			h[j].Add(h[j], new(big.Rat).Mul(w, new(big.Rat).Mul(pw[j], y)))
		}
	}
	for k := 0; k < n; k++ { // Gauss elimination in exact arithmetic, no pivoting needed
		for i := k + 1; i < n; i++ {
			f := new(big.Rat).Quo(g[i][k], g[k][k])
			for j := k; j < n; j++ {
				g[i][j].Sub(g[i][j], new(big.Rat).Mul(f, g[k][j]))
			}
			h[i].Sub(h[i], new(big.Rat).Mul(f, h[k]))
		}
	}
	c := make([]*big.Rat, n)
	for i := n - 1; i >= 0; i-- {
		s := new(big.Rat).Set(h[i])
		for j := i + 1; j < n; j++ {
			s.Sub(s, new(big.Rat).Mul(g[i][j], c[j]))
		}
		c[i] = s.Quo(s, g[i][i])
	}
	sum := new(big.Rat)
	for _, r := range raw {
		x := rat(r[0])
		if scaled {
			x.Sub(x, mid).Quo(x, half)
		}
		f, pk := new(big.Rat), big.NewRat(1, 1)
		for j := 0; j < n; j++ {
			f.Add(f, new(big.Rat).Mul(c[j], pk))
			pk = new(big.Rat).Mul(pk, x)
		}
		d := new(big.Rat).Sub(rat(r[1]), f)
		d.Mul(d, big.NewRat(1000, 1)).Quo(d, rat(r[2])) // residual in units of sigma (kJy/sr)
		sum.Add(sum, d.Mul(d, d))
	}
	v, _ := sum.Float64()
	return c, v
}

// lost returns the digits of the coefficients c lost against the exact ones, 16 + log10 of the largest error over
// the largest exact coefficient.
func lost(c []float64, exact []*big.Rat) float64 {
	e, m := 0.0, 0.0
	for j := range c {
		d := new(big.Rat).SetFloat64(c[j])
		f, _ := d.Sub(d, exact[j]).Float64()
		g, _ := exact[j].Float64()
		e, m = math.Max(e, math.Abs(f)), math.Max(m, math.Abs(g))
	}
	return 16 + math.Log10(e/m)
}

// region lauchli
// Läuchli's matrix: two columns that differ by delta = 1e-8. The normal equations hold 1 + delta², which rounds
// to 1 in float64, so A^T A is singular there; QR never forms it.
func Example_lauchli() {
	d := 1e-8
	a := [][]float64{{1, 1}, {d, 0}, {0, d}}
	y := []float64{2, d, d} // the exact fit is c = (1, 1), with zero residual
	fmt.Printf("1 + delta^2 == 1 in float64: %v\n", 1+d*d == 1)
	if _, _, err := NormalEquations(a, y); err != nil {
		fmt.Println("normal equations:", err)
	}
	c, _, _ := QRSolve(a, y)
	fmt.Printf("QR: c = (%.10f, %.10f)\n", c[0], c[1])
	// Output:
	// 1 + delta^2 == 1 in float64: true
	// normal equations: linsolve: zero pivot, the matrix is singular
	// QR: c = (1.0000000000, 1.0000000000)
}

// endregion

// region firas
// Polynomial fits of degree p to the FIRAS spectrum, weighted by 1/sigma, in the powers of nu itself and in the
// powers of x = (nu - 11.8)/9.53, which runs from -1 to 1. For each fit: the condition number of R, the
// chi-square by QR, by the normal equations and exactly, from fractions, and the digits of the coefficients
// that QR and the normal equations lose.
func Example_firas() {
	nu, in, sig, raw, err := readFIRAS()
	if err != nil {
		fmt.Println(err)
		return
	}
	x := make([]float64, len(nu))
	mid, half := (nu[0]+nu[len(nu)-1])/2, (nu[len(nu)-1]-nu[0])/2
	for i := range nu {
		x[i] = (nu[i] - mid) / half
	}
	fmt.Printf("%d points, from %.2f to %.2f per cm\n", len(nu), nu[0], nu[len(nu)-1])
	for _, scaled := range []bool{false, true} {
		t := nu
		if scaled {
			t = x
			fmt.Println("powers of x, from -1 to 1")
		} else {
			fmt.Println("powers of nu")
		}
		fmt.Println(" p   kappa(R)    chi2 QR   chi2 normal   chi2 exact   lost QR   lost normal")
		for p := 6; p <= 16; p += 2 {
			a, b := design(t, in, sig, p)
			cq, r, _ := QRSolve(a, b)
			kr, _ := Cond(r)
			cn, _, _ := NormalEquations(a, b)
			ce, ex := exactFit(raw, p, scaled)
			fmt.Printf("%2d %10.1e %10.2f %13.2f %12.2f %9.1f %13.1f\n", p, kr, chi2(a, b, cq), chi2(a, b, cn), ex,
				lost(cq, ce), lost(cn, ce))
		}
	}
	// Output:
	// 43 points, from 2.27 to 21.33 per cm
	// powers of nu
	//  p   kappa(R)    chi2 QR   chi2 normal   chi2 exact   lost QR   lost normal
	//  6    8.3e+08  365222.16     365222.16    365222.16       1.9           7.8
	//  8    9.9e+11     856.98        856.98       856.98       5.3          10.4
	// 10    1.6e+15      56.71         56.71        56.71       6.4          13.3
	// 12    2.6e+18      39.87         44.05        39.87       8.1          15.7
	// 14    4.8e+21      36.99         40.77        36.99      10.2          15.9
	// 16    9.7e+24      36.80         39.80        36.80      12.5          15.8
	// powers of x, from -1 to 1
	//  p   kappa(R)    chi2 QR   chi2 normal   chi2 exact   lost QR   lost normal
	//  6    2.4e+02  365222.16     365222.16    365222.16       1.6           3.9
	//  8    1.4e+03     856.98        856.98       856.98       2.1           5.2
	// 10    7.0e+03      56.71         56.71        56.71       2.7           6.4
	// 12    4.2e+04      39.87         39.87        39.87       3.6           7.9
	// 14    2.5e+05      36.99         36.99        36.99       4.2           9.7
	// 16    1.5e+06      36.80         36.80        36.80       6.1          11.3
}

// endregion
