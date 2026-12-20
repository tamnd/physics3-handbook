package main

import (
	"bytes"
	"encoding/json"
	"math"
	"math/cmplx"
	"os"
	"path/filepath"
	"strconv"
	"strings"
	"testing"
)

const tidePath = "../../../data/M1/boston-tide-2025/extract/hourly.csv"

// TestFFT checks the FFT against the direct sum, the inverse, and Parseval's identity.
func TestFFT(t *testing.T) {
	x := make([]complex128, 256)
	for i := range x {
		x[i] = complex(math.Sin(float64(i*i%31)), math.Cos(float64(i%7)))
	}
	X, Xd := FFT(x), DFT(x)
	ex, e := 0.0, 0.0
	for k := range X {
		if cmplx.Abs(X[k]-Xd[k]) > 1e-10 {
			t.Fatalf("bin %d: %v against %v", k, X[k], Xd[k])
		}
		ex += real(X[k])*real(X[k]) + imag(X[k])*imag(X[k])
		e += real(x[k])*real(x[k]) + imag(x[k])*imag(x[k])
	}
	if math.Abs(ex/256/e-1) > 1e-13 {
		t.Errorf("Parseval: %g against %g", ex/256, e)
	}
	for i, v := range Inverse(X) {
		if cmplx.Abs(v-x[i]) > 1e-12 {
			t.Fatalf("inverse at %d: %v against %v", i, v, x[i])
		}
	}
}

// TestTone checks one peak of height 1 for a tone on a bin, the scalloping of a tone half way between two bins
// (near 2/pi with no window, where the image at -f adds a little, and 0.849 with the Hann window), and the smaller leakage of the Hann window.
func TestTone(t *testing.T) {
	n := 512
	a := Amplitudes(cosine(n, 1, 40, 1.0/512, 0.7), Rect(n))
	for k, v := range a {
		want := 0.0
		if k == 40 {
			want = 1
		}
		if math.Abs(v-want) > 1e-12 {
			t.Errorf("bin %d: %g", k, v)
		}
	}
	off := cosine(n, 1, 40.5, 1.0/512, 0)
	r, h := Amplitudes(off, Rect(n)), Amplitudes(off, Hann(n))
	if math.Abs(r[40]-2/math.Pi) > 5e-3 || math.Abs(h[40]-0.8488) > 2e-3 {
		t.Errorf("between bins: %g and %g", r[40], h[40])
	}
	if h[60] > r[60]/100 {
		t.Errorf("leakage 20 bins away: %g with Hann, %g without", h[60], r[60])
	}
	if math.Abs(At(off, Rect(n), 1.0/512, 40)-r[40]) > 1e-12 {
		t.Errorf("At and Amplitudes differ on a bin")
	}
}

// TestAliasing checks that cos at f and at fs - f give the same samples, and that a tone above the Nyquist
// frequency appears at its alias.
func TestAliasing(t *testing.T) {
	x1, x2 := cosine(100, 1, 37, 0.01, 0), cosine(100, 1, 63, 0.01, 0)
	for i := range x1 {
		if math.Abs(x1[i]-x2[i]) > 1e-12 {
			t.Fatalf("sample %d: %g and %g", i, x1[i], x2[i])
		}
	}
	if k := argmax(Amplitudes(cosine(400, 1, 300, 1.0/400, 0.2), Rect(400))); k != 100 {
		t.Errorf("300 Hz at 400 samples per second is seen at %d Hz", k)
	}
}

// TestPeaks checks the parabola through three points on a sampled parabola.
func TestPeaks(t *testing.T) {
	var f, a []float64
	for i := 0; i < 20; i++ {
		x := float64(i) * 0.1
		f, a = append(f, x), append(a, 3-(x-0.737)*(x-0.737))
	}
	p := Peaks(f, a, 0)
	if len(p) != 1 || math.Abs(p[0].F-0.737) > 1e-12 || math.Abs(p[0].A-3) > 1e-12 {
		t.Errorf("peaks %v", p)
	}
}

// TestReadTide checks that the reader refuses a record with a missing hour.
func TestReadTide(t *testing.T) {
	path := filepath.Join(t.TempDir(), "gap.csv")
	text := "time_utc,height_m,sigma_m\n2025-01-01 00:00,1,0\n2025-01-01 01:00,2,0\n2025-01-01 03:00,1,0\n"
	if err := os.WriteFile(path, []byte(text), 0o644); err != nil {
		t.Fatal(err)
	}
	if _, err := ReadTide(path); err == nil {
		t.Errorf("a record with a missing hour is accepted")
	}
	h, err := ReadTide(tidePath)
	if err != nil || len(h) != 744 {
		t.Errorf("the record of January 2025: %d hours, %v", len(h), err)
	}
}

// TestRunWritesOut runs the command and checks the files and the summary.
func TestRunWritesOut(t *testing.T) {
	dir := t.TempDir()
	var w bytes.Buffer
	if err := run([]string{"-tide", tidePath, "-out", dir}, &w); err != nil {
		t.Fatal(err)
	}
	for _, f := range []string{"tone.csv", "aliasing.csv", "burst.csv", "decay.csv", "tide.csv", "tide_peaks.csv",
		"summary.json"} {
		if _, err := os.Stat(filepath.Join(dir, f)); err != nil {
			t.Error(err)
		}
	}
	b, err := os.ReadFile(filepath.Join(dir, "summary.json"))
	if err != nil {
		t.Fatal(err)
	}
	var s Summary
	if err := json.Unmarshal(b, &s); err != nil {
		t.Fatal(err)
	}
	if s.ParsevalErr > 1e-12 || s.OnRest > 1e-12 || s.AliasErr != 0 || s.Alias300 != 100 ||
		math.Abs(s.DecayWidth/s.DecayExact-1) > 1e-4 || s.TideParseval > 1e-12 {
		t.Errorf("summary %+v", s)
	}
	for i, p := range s.BurstProduct {
		if math.Abs(p-1) > 1e-3 {
			t.Errorf("burst %d: length times width %g", s.BurstCycles[i], p)
		}
	}
	// Both windows show O1, K1 and M2. The Hann window shows no side lobes of M2 above 0.1 m. N2 and S2 lie
	// within one or two resolution widths of M2, so their peaks in the rectangular window mix with the side lobes
	// of M2, and the test does not ask for them.
	found := map[string]bool{}
	for _, l := range s.TidePeaks {
		found[l.Window+" "+l.Name] = true
		if l.Window == "hann" && l.Name == "M2" && (math.Abs(l.F-1.9323) > 0.005 || l.A < 1.2 || l.A > 1.5) {
			t.Errorf("M2: %+v", l)
		}
	}
	for _, k := range []string{"rect O1", "rect K1", "rect M2", "hann O1", "hann K1", "hann M2"} {
		if !found[k] {
			t.Errorf("no peak %s", k)
		}
	}
	if found["hann "] {
		t.Errorf("the Hann spectrum has a peak with no constituent")
	}
	for _, bad := range [][]string{{"-cycles", "0"}, {"-gamma", "100"}, {"-tide", "nofile.csv"}} {
		if err := run(append(bad, "-out", dir), &w); err == nil {
			t.Errorf("%v is accepted", bad)
		}
	}
}

// writeWAV writes the samples x (from -1 to 1) as a 16-bit PCM WAV file with the given channels, each channel
// carrying the same samples.
func writeWAV(t *testing.T, path string, x []float64, rate, channels int) {
	t.Helper()
	data := make([]byte, 0, 2*channels*len(x))
	for _, v := range x {
		s := uint16(int16(math.Round(v * 32767)))
		for c := 0; c < channels; c++ {
			data = append(data, byte(s), byte(s>>8))
		}
	}
	le := func(v uint32, n int) []byte {
		b := make([]byte, n)
		for i := range b {
			b[i] = byte(v >> (8 * i))
		}
		return b
	}
	var b bytes.Buffer
	b.WriteString("RIFF")
	b.Write(le(uint32(36+len(data)), 4))
	b.WriteString("WAVEfmt ")
	b.Write(le(16, 4))
	b.Write(le(1, 2))
	b.Write(le(uint32(channels), 2))
	b.Write(le(uint32(rate), 4))
	b.Write(le(uint32(rate*2*channels), 4))
	b.Write(le(uint32(2*channels), 2))
	b.Write(le(16, 2))
	b.WriteString("data")
	b.Write(le(uint32(len(data)), 4))
	b.Write(data)
	if err := os.WriteFile(path, b.Bytes(), 0o644); err != nil {
		t.Fatal(err)
	}
}

// TestWAV writes a recording of eight harmonics of 125 Hz, with the amplitudes 0.3/n, reads it back, and checks the
// peaks of its spectrum.
func TestWAV(t *testing.T) {
	dir := t.TempDir()
	const rate = 48000
	x := make([]float64, rate)
	for i := range x {
		for n := 1; n <= 8; n++ {
			x[i] += 0.3 / float64(n) * math.Sin(2*math.Pi*125*float64(n)*float64(i)/rate+0.3*float64(n))
		}
	}
	for _, ch := range []int{1, 2} {
		path := filepath.Join(dir, "voice.wav")
		writeWAV(t, path, x, rate, ch)
		y, r, err := ReadWAV(path)
		if err != nil || r != rate || len(y) != rate || math.Abs(y[100]-x[100]) > 1e-4 {
			t.Fatalf("%d channels: rate %g, %d samples, %v", ch, r, len(y), err)
		}
		var w bytes.Buffer
		if err := run([]string{"-wav", path, "-out", dir}, &w); err != nil {
			t.Fatal(err)
		}
		b, err := os.ReadFile(filepath.Join(dir, "wav_peaks.csv"))
		if err != nil {
			t.Fatal(err)
		}
		var got []float64
		for _, line := range strings.Split(strings.TrimSpace(string(b)), "\n")[2:] {
			f, _ := strconv.ParseFloat(strings.Split(line, ",")[0], 64)
			got = append(got, f)
		}
		if len(got) != 8 {
			t.Fatalf("%d channels: peaks %v", ch, got)
		}
		for n, f := range got {
			if math.Abs(f-125*float64(n+1)) > 0.5 {
				t.Errorf("%d channels: peak %d at %g Hz", ch, n+1, f)
			}
		}
	}
	if err := run([]string{"-wav", filepath.Join(dir, "voice.wav"), "-from", "0.9", "-out", dir}, &bytes.Buffer{}); err == nil {
		t.Error("a piece past the end of the recording gave no error")
	}
	if err := os.WriteFile(filepath.Join(dir, "bad.wav"), []byte("not a wav file"), 0o644); err != nil {
		t.Fatal(err)
	}
	if _, _, err := ReadWAV(filepath.Join(dir, "bad.wav")); err == nil {
		t.Error("a file that is not WAV gave no error")
	}
}
