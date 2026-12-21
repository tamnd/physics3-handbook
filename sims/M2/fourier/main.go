// Command fourier computes the discrete Fourier transform of sampled signals and of a month of sea level at Boston,
// and writes the data for M2, Chapter 9:
//
//	go run ./M2/fourier -out M2/fourier/out
//
// The program checks Parseval's identity and the FFT, shows one peak for a pure tone on a bin, the leakage of a tone
// between two bins with and without the Hann window, aliasing above the Nyquist frequency, the width of the spectrum
// of a tone burst against its length, the Lorentzian of a decaying note, and the tidal lines in the hourly record.
// It writes tone.csv, aliasing.csv, burst.csv, decay.csv, tide.csv, tide_peaks.csv and summary.json.
//
// With -wav it reads a recording instead, as in the lab of the chapter, and writes the Hann spectrum of a piece of
// it to wav.csv and its peaks to wav_peaks.csv:
//
//	go run ./M2/fourier -wav vowel.wav -from 0.5 -dur 0.25 -out mine
package main

import (
	"encoding/csv"
	"encoding/json"
	"flag"
	"fmt"
	"io"
	"math"
	"math/cmplx"
	"os"
	"path/filepath"
	"strconv"
	"strings"
	"time"
)

// Summary is the content of summary.json.
type Summary struct {
	ToneRate     float64   `json:"tone_sample_rate_Hz"`
	ToneN        int       `json:"tone_samples"`
	Resolution   float64   `json:"resolution_Hz"`
	FFTErr       float64   `json:"fft_against_dft"`
	InverseErr   float64   `json:"inverse_error"`
	ParsevalErr  float64   `json:"parseval_error"` // relative
	OnPeak       float64   `json:"on_bin_peak"`
	OnRest       float64   `json:"on_bin_largest_other"`
	OffRect      float64   `json:"off_bin_peak_rect"`
	OffHann      float64   `json:"off_bin_peak_hann"`
	Leak20Rect   float64   `json:"leakage_20_bins_rect"`
	Leak20Hann   float64   `json:"leakage_20_bins_hann"`
	AliasRate    float64   `json:"alias_sample_rate_Hz"`
	AliasErr     float64   `json:"alias_max_error_Hz"`
	Alias300     float64   `json:"alias_of_300_Hz"`
	SameSamples  float64   `json:"cos_f_against_fs_minus_f"`
	BurstCycles  []int     `json:"burst_cycles"`
	BurstLength  []float64 `json:"burst_length_s"`
	BurstZero    []float64 `json:"burst_first_zero_Hz"` // distance of the first zero from the tone
	BurstProduct []float64 `json:"burst_length_times_zero"`
	DecayGamma   float64   `json:"decay_gamma_per_s"`
	DecayWidth   float64   `json:"decay_fwhm_Hz"`
	DecayExact   float64   `json:"decay_fwhm_exact_Hz"` // gamma/pi
	DecayQ       float64   `json:"decay_q"`
	TideFile     string    `json:"tide_file"`
	TideHours    int       `json:"tide_hours"`
	TideMean     float64   `json:"tide_mean_m"`
	TideRes      float64   `json:"tide_resolution_cpd"`
	TideParseval float64   `json:"tide_parseval_error"`
	TidePeaks    []Line    `json:"tide_peaks"`
	TideAt       []float64 `json:"tide_rect_at_constituents_m"` // O1, K1, N2, M2, S2
}

// Line is a peak of the tide spectrum and the tidal constituent nearest to it.
type Line struct {
	Window   string  `json:"window"`
	F        float64 `json:"f_cpd"`
	Period   float64 `json:"period_h"`
	A        float64 `json:"amplitude_m"`
	Name     string  `json:"constituent"`
	FExact   float64 `json:"constituent_f_cpd"`
	PeriodEx float64 `json:"constituent_period_h"`
}

// Constituents are the five main tidal lines, in cycles per day.
var Constituents = []struct {
	Name string
	F    float64
}{
	{"O1", 0.9295357}, {"K1", 1.0027379}, {"N2", 1.8959820}, {"M2", 1.9322736}, {"S2", 2.0},
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "fourier:", err)
		os.Exit(1)
	}
}

// ReadTide reads the hourly record with the columns time_utc and height_m, and checks that the samples are one hour
// apart.
func ReadTide(path string) ([]float64, error) {
	f, err := os.Open(path)
	if err != nil {
		return nil, err
	}
	defer f.Close()
	rows, err := csv.NewReader(f).ReadAll()
	if err != nil {
		return nil, err
	}
	if len(rows) < 3 || rows[0][0] != "time_utc" || rows[0][1] != "height_m" {
		return nil, fmt.Errorf("%s: need the columns time_utc and height_m", path)
	}
	var h []float64
	var last time.Time
	for i, r := range rows[1:] {
		t, err := time.Parse("2006-01-02 15:04", r[0])
		if err != nil {
			return nil, fmt.Errorf("%s: row %d: %v", path, i+2, err)
		}
		if i > 0 && t.Sub(last) != time.Hour {
			return nil, fmt.Errorf("%s: row %d is not one hour after the row before", path, i+2)
		}
		last = t
		v, err := strconv.ParseFloat(r[1], 64)
		if err != nil {
			return nil, fmt.Errorf("%s: row %d: %v", path, i+2, err)
		}
		h = append(h, v)
	}
	return h, nil
}

func cosine(n int, a, f, dt, ph float64) []float64 {
	x := make([]float64, n)
	for i := range x {
		x[i] = a * math.Cos(2*math.Pi*f*float64(i)*dt+ph)
	}
	return x
}

func argmax(a []float64) int {
	k := 0
	for i, v := range a {
		if v > a[k] {
			k = i
		}
	}
	return k
}

// run parses the flags in args, computes, writes the files and prints the results to w.
func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("fourier", flag.ContinueOnError)
	tide := fs.String("tide", "../data/M1/boston-tide-2025/extract/hourly.csv", "the hourly sea level record")
	gamma := fs.Float64("gamma", 2, "the decay rate of the note, 1/s")
	cycles := fs.String("cycles", "3,10,30", "the cycles of the tone bursts")
	out := fs.String("out", "out", "the folder for the output")
	wav := fs.String("wav", "", "a recording (16-bit PCM WAV) to analyse in place of the built-in signals")
	from := fs.Float64("from", 0.5, "with -wav: the start of the piece to analyse, s")
	dur := fs.Float64("dur", 0.25, "with -wav: the length of the piece, s")
	fmax := fs.Float64("fmax", 4000, "with -wav: the highest frequency written, Hz")
	step := fs.Float64("step", 0, "with -wav: the step in frequency, Hz (0 for the bin width)")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if *wav != "" {
		return spectrumWAV(*wav, *from, *dur, *fmax, *step, *out, w)
	}
	var bc []int
	for _, s := range strings.Split(*cycles, ",") {
		v, err := strconv.Atoi(strings.TrimSpace(s))
		if err != nil || v < 1 || v > 100 {
			return fmt.Errorf("bad burst cycles %q (1 to 100)", s)
		}
		bc = append(bc, v)
	}
	if *gamma < 0.5 || *gamma > 20 {
		return fmt.Errorf("need 0.5 <= gamma <= 20")
	}
	heights, err := ReadTide(*tide)
	if err != nil {
		return err
	}
	head := fmt.Sprintf("# fourier -tide %s -gamma %g -cycles %s\n", filepath.ToSlash(*tide), *gamma, *cycles)
	sum := Summary{TideFile: filepath.ToSlash(*tide), BurstCycles: bc, DecayGamma: *gamma}

	// A tone on a bin and a tone half way between two bins: 1 s at 1024 samples per second.
	const fs1, n1 = 1024.0, 1024
	dt := 1 / fs1
	sum.ToneRate, sum.ToneN, sum.Resolution = fs1, n1, fs1/n1
	on := cosine(n1, 1, 100, dt, 0.3)
	off := cosine(n1, 1, 100.5, dt, 0.3)
	aOn, aOff, aHann := Amplitudes(on, Rect(n1)), Amplitudes(off, Rect(n1)), Amplitudes(off, Hann(n1))
	sum.OnPeak = aOn[100]
	for k, v := range aOn {
		if k != 100 {
			sum.OnRest = math.Max(sum.OnRest, v)
		}
	}
	sum.OffRect, sum.OffHann = math.Max(aOff[100], aOff[101]), math.Max(aHann[100], aHann[101])
	sum.Leak20Rect, sum.Leak20Hann = aOff[120], aHann[120]
	var b strings.Builder
	b.WriteString(head + "f_Hz,tone_100Hz_rect,tone_100.5Hz_rect,tone_100.5Hz_hann\n")
	for k := range aOn {
		fmt.Fprintf(&b, "%d,%.6e,%.6e,%.6e\n", k, aOn[k], aOff[k], aHann[k])
	}
	if err := write(*out, "tone.csv", b.String()); err != nil {
		return err
	}
	// The FFT against the direct sum, the inverse, and Parseval's identity for the tone with some noise.
	c := make([]complex128, n1)
	e := 0.0
	for i := range c {
		c[i] = complex(off[i]+0.3*math.Sin(float64(i*i%97)), 0)
		e += real(c[i]) * real(c[i])
	}
	X, Xd := FFT(c), DFT(c)
	ex := 0.0
	for k := range X {
		sum.FFTErr = math.Max(sum.FFTErr, cmplx.Abs(X[k]-Xd[k]))
		ex += real(X[k])*real(X[k]) + imag(X[k])*imag(X[k])
	}
	sum.ParsevalErr = math.Abs(ex/n1/e - 1)
	for i, v := range Inverse(X) {
		sum.InverseErr = math.Max(sum.InverseErr, cmplx.Abs(v-c[i]))
	}

	// Aliasing: 1 s at 400 samples per second (a phone accelerometer), tones from 10 to 790 Hz.
	const fs2, n2 = 400.0, 400
	b.Reset()
	b.WriteString(head + "f_in_Hz,f_peak_Hz,f_alias_Hz\n")
	for f := 10.0; f < 800; f += 10 {
		a := Amplitudes(cosine(n2, 1, f, 1/fs2, 0.3), Rect(n2))
		fp := float64(argmax(a)) * fs2 / n2
		fa := math.Abs(f - fs2*math.Round(f/fs2))
		sum.AliasErr = math.Max(sum.AliasErr, math.Abs(fp-fa))
		if f == 300 {
			sum.Alias300 = fp
		}
		fmt.Fprintf(&b, "%g,%g,%g\n", f, fp, fa)
	}
	sum.AliasRate = fs2
	x1, x2 := cosine(n2, 1, 130, 1/fs2, 0), cosine(n2, 1, fs2-130, 1/fs2, 0)
	for i := range x1 {
		sum.SameSamples = math.Max(sum.SameSamples, math.Abs(x1[i]-x2[i]))
	}
	if err := write(*out, "aliasing.csv", b.String()); err != nil {
		return err
	}

	// Tone bursts of 100 Hz at 1000 samples per second, in a record of 4 s.
	const fs3, n3, f0 = 1000.0, 4000, 100.0
	var bursts [][]float64
	for _, m := range bc {
		x := make([]float64, n3)
		l := int(math.Round(float64(m) * fs3 / f0))
		for i := 0; i < l; i++ {
			x[i] = math.Sin(2 * math.Pi * f0 * float64(i) / fs3)
		}
		bursts = append(bursts, x)
		T := float64(l) / fs3
		// the first zero of the spectrum above the tone, near f0 + 1/T
		g := func(f float64) float64 { return At(x, Rect(n3), 1/fs3, f) }
		z := minimum(g, f0+0.5/T, f0+1.5/T)
		sum.BurstLength = append(sum.BurstLength, T)
		sum.BurstZero = append(sum.BurstZero, z-f0)
		sum.BurstProduct = append(sum.BurstProduct, T*(z-f0))
	}
	b.Reset()
	b.WriteString(head + "f_Hz")
	for _, m := range bc {
		fmt.Fprintf(&b, ",burst_%d_cycles", m)
	}
	b.WriteString("\n")
	peaks := make([]float64, len(bursts))
	for i, x := range bursts {
		peaks[i] = At(x, Rect(n3), 1/fs3, f0)
	}
	for f := 0.0; f <= 200+1e-9; f += 0.25 {
		fmt.Fprintf(&b, "%g", f)
		for i, x := range bursts {
			fmt.Fprintf(&b, ",%.6e", At(x, Rect(n3), 1/fs3, f)/peaks[i])
		}
		b.WriteString("\n")
	}
	if err := write(*out, "burst.csv", b.String()); err != nil {
		return err
	}

	// A decaying note e^{-gamma t} cos(2 pi 100 t) for 16 s at 1000 samples per second: the power spectrum is a
	// Lorentzian with the full width gamma/pi at half height.
	const n4 = 16000
	x := make([]float64, n4)
	for i := range x {
		t := float64(i) / fs3
		x[i] = math.Exp(-*gamma*t) * math.Cos(2*math.Pi*f0*t)
	}
	r4 := Rect(n4)
	pw := func(f float64) float64 { a := At(x, r4, 1/fs3, f); return a * a }
	p0 := pw(f0)
	half := func(f float64) float64 { return pw(f) - p0/2 }
	hw := *gamma / (2 * math.Pi)
	lo, hi := bisect(half, f0-3*hw, f0), bisect(half, f0, f0+3*hw)
	sum.DecayWidth, sum.DecayExact = hi-lo, *gamma/math.Pi
	sum.DecayQ = f0 / sum.DecayWidth
	b.Reset()
	b.WriteString(head + "f_Hz,power,lorentzian\n")
	for i := -400; i <= 400; i++ {
		f := f0 + float64(i)*0.01
		d := (f - f0) / hw
		fmt.Fprintf(&b, "%.2f,%.6e,%.6e\n", f, pw(f)/p0, 1/(1+d*d))
	}
	if err := write(*out, "decay.csv", b.String()); err != nil {
		return err
	}

	// The tide: the mean removed, the spectrum with each window on a grid of 0.002 cycles per day.
	nt := len(heights)
	mean := 0.0
	for _, v := range heights {
		mean += v
	}
	mean /= float64(nt)
	hs := make([]float64, nt)
	ht := make([]complex128, nt)
	e = 0
	for i, v := range heights {
		hs[i] = v - mean
		ht[i] = complex(hs[i], 0)
		e += hs[i] * hs[i]
	}
	ex = 0
	for _, v := range DFT(ht) {
		ex += real(v)*real(v) + imag(v)*imag(v)
	}
	sum.TideHours, sum.TideMean, sum.TideRes = nt, mean, 24/float64(nt)
	sum.TideParseval = math.Abs(ex/float64(nt)/e - 1)
	const day = 1.0 / 24 // the sample interval in days
	rt, hn := Rect(nt), Hann(nt)
	var fg, ar, ah []float64
	b.Reset()
	b.WriteString(head + "f_cpd,amplitude_rect_m,amplitude_hann_m\n")
	for i := 0; i <= 1500; i++ {
		f := float64(i) * 0.002
		fg, ar, ah = append(fg, f), append(ar, At(hs, rt, day, f)), append(ah, At(hs, hn, day, f))
		fmt.Fprintf(&b, "%.3f,%.6f,%.6f\n", f, ar[i], ah[i])
	}
	if err := write(*out, "tide.csv", b.String()); err != nil {
		return err
	}
	b.Reset()
	b.WriteString(head + "window,f_cpd,period_h,amplitude_m,constituent,constituent_f_cpd,constituent_period_h\n")
	// The peaks above 0.1 m in the diurnal and the semidiurnal bands, 0.5 to 2.5 cycles per day. A peak is named
	// for a constituent within half the resolution 1/T of it. The other peaks are side lobes of M2.
	for _, wn := range []struct {
		name string
		a    []float64
	}{{"rect", ar}, {"hann", ah}} {
		for _, p := range Peaks(fg, wn.a, 0.1) {
			if p.F < 0.5 || p.F > 2.5 {
				continue
			}
			l := Line{Window: wn.name, F: p.F, Period: 24 / p.F, A: p.A}
			for _, cst := range Constituents {
				if math.Abs(cst.F-p.F) <= sum.TideRes/2 {
					l.Name, l.FExact, l.PeriodEx = cst.Name, cst.F, 24/cst.F
				}
			}
			sum.TidePeaks = append(sum.TidePeaks, l)
			if l.Name == "" {
				fmt.Fprintf(&b, "%s,%.4f,%.3f,%.4f,,,\n", l.Window, l.F, l.Period, l.A)
			} else {
				fmt.Fprintf(&b, "%s,%.4f,%.3f,%.4f,%s,%.7f,%.4f\n", l.Window, l.F, l.Period, l.A, l.Name, l.FExact,
					l.PeriodEx)
			}
		}
	}
	for _, cst := range Constituents {
		sum.TideAt = append(sum.TideAt, At(hs, rt, day, cst.F))
	}
	if err := write(*out, "tide_peaks.csv", b.String()); err != nil {
		return err
	}

	js, err := json.MarshalIndent(sum, "", "  ")
	if err != nil {
		return err
	}
	if err := write(*out, "summary.json", string(js)+"\n"); err != nil {
		return err
	}
	fmt.Fprintf(w, "fft against dft %.3e, inverse %.3e, parseval %.3e\n", sum.FFTErr, sum.InverseErr, sum.ParsevalErr)
	fmt.Fprintf(w, "tone on a bin: peak %.12f, largest other %.3e\n", sum.OnPeak, sum.OnRest)
	fmt.Fprintf(w, "tone between bins: peak rect %.6f, hann %.6f; 20 bins away rect %.3e, hann %.3e\n", sum.OffRect,
		sum.OffHann, sum.Leak20Rect, sum.Leak20Hann)
	fmt.Fprintf(w, "aliasing at %g Hz: error %g Hz, 300 Hz seen at %g Hz, cos(f) - cos(fs - f) %.3e\n", fs2,
		sum.AliasErr, sum.Alias300, sum.SameSamples)
	for i, m := range bc {
		fmt.Fprintf(w, "burst of %d cycles: length %g s, first zero %.4f Hz from the tone, product %.4f\n", m,
			sum.BurstLength[i], sum.BurstZero[i], sum.BurstProduct[i])
	}
	fmt.Fprintf(w, "decay: width %.6f Hz (gamma/pi %.6f), Q %.2f\n", sum.DecayWidth, sum.DecayExact, sum.DecayQ)
	fmt.Fprintf(w, "tide: %d hours, mean %.4f m, resolution %.4f cpd, parseval %.3e, rect at O1 K1 N2 M2 S2 %.4f\n",
		nt, mean, sum.TideRes, sum.TideParseval, sum.TideAt)
	lobes := map[string]int{}
	for _, l := range sum.TidePeaks {
		if l.Name == "" {
			lobes[l.Window]++
			continue
		}
		fmt.Fprintf(w, "  %s: peak %.4f cpd (%.3f h), %.4f m: %s %.4f h\n", l.Window, l.F, l.Period, l.A, l.Name,
			l.PeriodEx)
	}
	fmt.Fprintf(w, "  peaks with no constituent (side lobes): rect %d, hann %d\n", lobes["rect"], lobes["hann"])
	return nil
}

// minimum finds the minimum of g on [a, b] by golden-section search.
func minimum(g func(float64) float64, a, b float64) float64 {
	r := (math.Sqrt(5) - 1) / 2
	c, d := b-r*(b-a), a+r*(b-a)
	for i := 0; i < 100 && b-a > 1e-10; i++ {
		if g(c) < g(d) {
			b, d = d, c
			c = b - r*(b-a)
		} else {
			a, c = c, d
			d = a + r*(b-a)
		}
	}
	return (a + b) / 2
}

// bisect finds a zero of g between a and b, where g changes sign.
func bisect(g func(float64) float64, a, b float64) float64 {
	ga := g(a)
	for i := 0; i < 100 && b-a > 1e-12; i++ {
		m := (a + b) / 2
		if gm := g(m); (gm > 0) == (ga > 0) {
			a, ga = m, gm
		} else {
			b = m
		}
	}
	return (a + b) / 2
}

func write(dir, name, text string) error {
	if err := os.MkdirAll(dir, 0o755); err != nil {
		return err
	}
	return os.WriteFile(filepath.Join(dir, name), []byte(text), 0o644)
}
