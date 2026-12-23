// Package model is the model of the simulation hrdiagram of A1, Chapter 8: the Hertzsprung-Russell diagram of a
// sample of Gaia DR3 with the uncertainty of each point. A star of parallax w (mas) and mean magnitude G has the
// absolute magnitude
//
//	M_G = G + 5 log10(w) - 10,
//
// and an error s of the parallax gives, to first order, the error (5/ln 10) s/w of M_G. The magnitudes G and the
// colours BP - RP of Gaia have errors of a few thousandths of a magnitude for the stars of the sample, which the
// model leaves out. The cut keeps the stars with a colour, a magnitude and a relative error of the parallax s/w below
// a limit. Three rough borders, those of the figures of the chapter, split the diagram into the white dwarfs, the
// giants and the main sequence.
package model

import (
	"encoding/csv"
	"errors"
	"fmt"
	"io"
	"math"
	"sort"
	"strconv"
	"strings"
)

// The Sun as a G2 V star in the bands of Gaia: the colour BP - RP and the absolute magnitude M_G of the mean G2 V
// dwarf of Pecaut and Mamajek (2013), in the table of E. Mamajek, version 2022.04.16 (refs/pecaut2013.yaml). The
// Sun is not in the data.
const (
	SunBPRP = 0.823
	SunMG   = 4.635
)

// K is 5/ln 10, the factor that turns a relative error of the parallax into an error of M_G.
var K = 5 / math.Ln10

// Star is a row of a Gaia extract. A field that the row does not give is NaN.
type Star struct {
	ID            string
	Parallax      float64 // mas
	ParallaxError float64 // mas
	G             float64 // mag
	BPRP          float64 // mag
	RUWE          float64
}

// Point is a star on the diagram: its colour, its absolute magnitude and the error of the magnitude.
type Point struct {
	Star
	MG    float64 // absolute magnitude in G
	SigMG float64 // its error from the error of the parallax, to first order
	Rel   float64 // the relative error of the parallax, s/w
	Group string  // "main sequence", "giant" or "white dwarf"
}

// AbsMag is the absolute magnitude of a star of mean magnitude g and parallax plx (mas): g + 5 log10(plx) - 10.
// At plx = 100 mas, 10 pc, it is g.
func AbsMag(g, plx float64) float64 {
	return g + 5*math.Log10(plx) - 10
}

// SigmaAbsMag is the error of the absolute magnitude from the error sig of the parallax plx, to first order:
// (5/ln 10) sig/plx.
func SigmaAbsMag(plx, sig float64) float64 {
	return K * sig / plx
}

// AbsMagRange gives the absolute magnitudes at the parallaxes plx - sig and plx + sig: the bright and the faint
// end of the exact range. A smaller parallax puts the star farther away, so it must be more luminous. The bright end
// is -Inf when sig >= plx.
func AbsMagRange(g, plx, sig float64) (bright, faint float64) {
	faint = AbsMag(g, plx+sig)
	if sig >= plx {
		return math.Inf(-1), faint
	}
	return AbsMag(g, plx-sig), faint
}

// Group places a point of colour bprp and absolute magnitude mg by the borders of the figures of the chapter
// (figs/A1/a1-08-opening.py): below the line M_G = 10 + 2.5 (BP - RP) a white dwarf; brighter than M_G = 2.5 and
// redder than BP - RP = 0.8 a giant; else the main sequence. The borders are rough: a subgiant counts as the main
// sequence.
func Group(bprp, mg float64) string {
	switch {
	case mg > 10+2.5*bprp:
		return "white dwarf"
	case mg < 2.5 && bprp > 0.8:
		return "giant"
	}
	return "main sequence"
}

// Keep reports whether a star passes the cut: a magnitude G, a colour, a positive parallax and a relative error of
// the parallax below maxRel. At maxRel = 0.1 it keeps the stars with parallax_over_error > 10.
func Keep(s Star, maxRel float64) bool {
	if math.IsNaN(s.G) || math.IsNaN(s.BPRP) || !(s.Parallax > 0) || math.IsNaN(s.ParallaxError) {
		return false
	}
	return s.ParallaxError < maxRel*s.Parallax
}

// Place makes the point of a star, with no cut.
func Place(s Star) Point {
	mg := AbsMag(s.G, s.Parallax)
	return Point{Star: s, MG: mg, SigMG: SigmaAbsMag(s.Parallax, s.ParallaxError), Rel: s.ParallaxError / s.Parallax,
		Group: Group(s.BPRP, mg)}
}

// Points gives the points of the stars that pass the cut maxRel, in the order of the stars.
func Points(stars []Star, maxRel float64) []Point {
	var out []Point
	for _, s := range stars {
		if Keep(s, maxRel) {
			out = append(out, Place(s))
		}
	}
	return out
}

// Quantile is the q-quantile of xs by linear interpolation between the order statistics (the default of numpy). It
// sorts a copy.
func Quantile(xs []float64, q float64) float64 {
	if len(xs) == 0 {
		return math.NaN()
	}
	s := append([]float64(nil), xs...)
	sort.Float64s(s)
	h := q * float64(len(s)-1)
	i := int(math.Floor(h))
	if i >= len(s)-1 {
		return s[len(s)-1]
	}
	return s[i] + (h-float64(i))*(s[i+1]-s[i])
}

// Band is the main sequence of the sample at one colour: the 16th, 50th and 84th percentiles of M_G of the points of
// the main sequence with a colour within half of bprp, and their number.
type Band struct {
	BPRP float64 `json:"bp_rp"`
	Half float64 `json:"half"` // half the width of the colour bin
	Lo   float64 `json:"lo"`   // the 16th percentile of M_G
	Mid  float64 `json:"mid"`  // the median
	Hi   float64 `json:"hi"`   // the 84th percentile
	N    int     `json:"n"`
}

// MainSequence gives the band of the main sequence of the points at the colour bprp.
func MainSequence(pts []Point, bprp, half float64) Band {
	var m []float64
	for _, p := range pts {
		if p.Group == "main sequence" && math.Abs(p.BPRP-bprp) <= half {
			m = append(m, p.MG)
		}
	}
	return Band{BPRP: bprp, Half: half, Lo: Quantile(m, 0.16), Mid: Quantile(m, 0.5), Hi: Quantile(m, 0.84), N: len(m)}
}

// Cut sums up the points that one cut keeps.
type Cut struct {
	MaxRel       float64 `json:"max_rel_err"` // the limit on the relative error of the parallax
	N            int     `json:"n"`           // the stars kept
	MainSequence int     `json:"main_sequence"`
	WD           int     `json:"white_dwarfs"`
	Giant        int     `json:"giants"`
	MedianSig    float64 `json:"median_sigma_mg"` // the median error of M_G, mag
	MaxSig       float64 `json:"max_sigma_mg"`    // the largest
	MedianG      float64 `json:"median_g"`        // the median magnitude G of the stars kept
}

// Cuts sums up the points of each limit.
func Cuts(stars []Star, limits []float64) []Cut {
	var out []Cut
	for _, l := range limits {
		pts := Points(stars, l)
		c := Cut{MaxRel: l, N: len(pts)}
		var sig, g []float64
		for _, p := range pts {
			switch p.Group {
			case "white dwarf":
				c.WD++
			case "giant":
				c.Giant++
			default:
				c.MainSequence++
			}
			sig = append(sig, p.SigMG)
			g = append(g, p.G)
			c.MaxSig = math.Max(c.MaxSig, p.SigMG)
		}
		c.MedianSig, c.MedianG = Quantile(sig, 0.5), Quantile(g, 0.5)
		out = append(out, c)
	}
	return out
}

// ReadCSV reads a Gaia extract: comment lines start with #, the first other line names the columns. It needs
// source_id, parallax, parallax_error, phot_g_mean_mag and bp_rp; ruwe may be missing. An empty field is NaN.
func ReadCSV(r io.Reader) ([]Star, error) {
	cr := csv.NewReader(r)
	cr.Comment = '#'
	cr.FieldsPerRecord = -1
	head, err := cr.Read()
	if err != nil {
		return nil, err
	}
	col := map[string]int{}
	for i, h := range head {
		col[strings.TrimSpace(h)] = i
	}
	for _, need := range []string{"source_id", "parallax", "parallax_error", "phot_g_mean_mag", "bp_rp"} {
		if _, ok := col[need]; !ok {
			return nil, fmt.Errorf("no column %s", need)
		}
	}
	get := func(rec []string, name string) (float64, error) {
		i, ok := col[name]
		if !ok || i >= len(rec) || strings.TrimSpace(rec[i]) == "" {
			return math.NaN(), nil
		}
		return strconv.ParseFloat(strings.TrimSpace(rec[i]), 64)
	}
	var out []Star
	for {
		rec, err := cr.Read()
		if errors.Is(err, io.EOF) {
			return out, nil
		}
		if err != nil {
			return nil, err
		}
		s := Star{ID: rec[col["source_id"]]}
		for _, f := range []struct {
			p    *float64
			name string
		}{{&s.Parallax, "parallax"}, {&s.ParallaxError, "parallax_error"}, {&s.G, "phot_g_mean_mag"},
			{&s.BPRP, "bp_rp"}, {&s.RUWE, "ruwe"}} {
			if *f.p, err = get(rec, f.name); err != nil {
				return nil, fmt.Errorf("source %s, %s: %w", s.ID, f.name, err)
			}
		}
		out = append(out, s)
	}
}
