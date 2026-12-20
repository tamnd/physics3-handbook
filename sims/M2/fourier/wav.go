package main

import (
	"encoding/binary"
	"fmt"
	"io"
	"math"
	"os"
	"strings"
)

// ReadWAV reads a WAV file of 16-bit PCM samples and returns the samples of the first channel, scaled to -1 to 1,
// and the sample rate in Hz. This is the format that the voice recorders of phones and Audacity write.
func ReadWAV(path string) ([]float64, float64, error) {
	b, err := os.ReadFile(path)
	if err != nil {
		return nil, 0, err
	}
	if len(b) < 12 || string(b[0:4]) != "RIFF" || string(b[8:12]) != "WAVE" {
		return nil, 0, fmt.Errorf("%s: not a WAV file", path)
	}
	var channels, bits int
	var rate float64
	for p := 12; p+8 <= len(b); {
		id, size := string(b[p:p+4]), int(binary.LittleEndian.Uint32(b[p+4:p+8]))
		p += 8
		if size < 0 || p+size > len(b) {
			size = len(b) - p
		}
		switch id {
		case "fmt ":
			if size < 16 {
				return nil, 0, fmt.Errorf("%s: short fmt chunk", path)
			}
			format := binary.LittleEndian.Uint16(b[p:])
			channels = int(binary.LittleEndian.Uint16(b[p+2:]))
			rate = float64(binary.LittleEndian.Uint32(b[p+4:]))
			bits = int(binary.LittleEndian.Uint16(b[p+14:]))
			if (format != 1 && format != 0xFFFE) || bits != 16 || channels < 1 {
				return nil, 0, fmt.Errorf("%s: need 16-bit PCM, got format %d with %d bits", path, format, bits)
			}
		case "data":
			if channels == 0 {
				return nil, 0, fmt.Errorf("%s: data before fmt", path)
			}
			step := 2 * channels
			x := make([]float64, size/step)
			for i := range x {
				x[i] = float64(int16(binary.LittleEndian.Uint16(b[p+i*step:]))) / 32768
			}
			return x, rate, nil
		}
		p += size + size%2
	}
	return nil, 0, fmt.Errorf("%s: no data chunk", path)
}

// spectrumWAV computes the Hann spectrum of dur seconds of the recording in path, from the time from, and writes
// wav.csv (the amplitude up to fmax, on the bins or every step Hz if step > 0, and the level in dB below the
// largest) and wav_peaks.csv (the peaks less than 50 dB below the largest, refined by a parabola, with the levels
// below the highest peak).
func spectrumWAV(path string, from, dur, fmax, step float64, out string, w io.Writer) error {
	x, rate, err := ReadWAV(path)
	if err != nil {
		return err
	}
	n0, n := int(from*rate), int(dur*rate)
	if from < 0 || n < 16 || n0+n > len(x) {
		return fmt.Errorf("%s: %.3f s long at %g Hz, cannot take %g s from %g s", path, float64(len(x))/rate, rate,
			dur, from)
	}
	// The bins from 0 to fmax, each by the sum of At: no more work than the points that are written.
	piece, win, df := x[n0:n0+n], Hann(n), rate/float64(n)
	if step > 0 {
		df = step
	}
	var f, a []float64
	for k := 0; float64(k)*df <= math.Min(fmax, rate/2); k++ {
		f = append(f, float64(k)*df)
		a = append(a, At(piece, win, 1/rate, float64(k)*df))
	}
	top := a[argmax(a)]
	head := fmt.Sprintf("# fourier -wav %s -from %g -dur %g -fmax %g -step %g\n", path, from, dur, fmax, step)
	var b strings.Builder
	b.WriteString(head + "f_Hz,amplitude,dB\n")
	for k, v := range a {
		fmt.Fprintf(&b, "%.3f,%.6e,%.2f\n", f[k], v, 20*math.Log10(math.Max(v/top, 1e-10)))
	}
	if err := write(out, "wav.csv", b.String()); err != nil {
		return err
	}
	b.Reset()
	b.WriteString(head + "f_Hz,amplitude,dB\n")
	pk := Peaks(f, a, top*math.Pow(10, -50.0/20))
	for _, p := range pk {
		top = math.Max(top, p.A) // the levels of the peaks are below the highest refined peak
	}
	for _, p := range pk {
		fmt.Fprintf(&b, "%.2f,%.6e,%.2f\n", p.F, p.A, 20*math.Log10(p.A/top))
	}
	if err := write(out, "wav_peaks.csv", b.String()); err != nil {
		return err
	}
	fmt.Fprintf(w, "%s: %d samples at %g Hz from %g s, bin width %.3f Hz, step %.3f Hz, %d peaks to %g Hz\n", path, n,
		rate, from, rate/float64(n), df, len(pk), fmax)
	for _, p := range pk {
		fmt.Fprintf(w, "  %9.2f Hz  %7.2f dB\n", p.F, 20*math.Log10(p.A/top))
	}
	return nil
}
