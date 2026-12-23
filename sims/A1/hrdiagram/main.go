// Command hrdiagram makes the Hertzsprung-Russell diagram of a sample of Gaia DR3 with the uncertainty of each point.
// It is the simulation hrdiagram of A1, Chapter 8, and writes the data of the figures of the lab:
//
//	go run ./A1/hrdiagram -out A1/hrdiagram/out
//
// It reads the random subset of the stars within 100 pc (data/A1/gaia-dr3-100pc) and the members of the Hyades
// (data/A1/gaia-dr3-hyades), keeps the stars with a relative error of the parallax below the cut, and gives each
// one its absolute magnitude M_G and the error of M_G. It writes points.csv (the stars of the sample that pass the
// cut), hyades.csv (the Hyades), cuts.csv (what each of eight cuts keeps) and summary.json. With no -out it prints
// the summary.
package main

import (
	"encoding/json"
	"flag"
	"fmt"
	"io"
	"os"
	"path/filepath"
	"strings"

	"github.com/tamnd/physics3-handbook/sims/A1/hrdiagram/model"
)

// Limits are the cuts of cuts.csv, as relative errors of the parallax.
var Limits = []float64{0.005, 0.01, 0.02, 0.05, 0.1, 0.2, 0.5, 1}

// Summary is the content of summary.json.
type Summary struct {
	Cut       float64     `json:"cut"`       // the limit on the relative error of the parallax
	Sources   int         `json:"sources"`   // the rows of the sample
	NoColour  int         `json:"no_colour"` // of them with no BP - RP
	NoG       int         `json:"no_g"`      // of them with no G
	Kept      int         `json:"kept"`      // the points of the cut
	MainSeq   int         `json:"main_sequence"`
	WD        int         `json:"white_dwarfs"`
	Giants    int         `json:"giants"`
	MedianSig float64     `json:"median_sigma_mg"` // the median error of M_G of the points, mag
	MaxSig    float64     `json:"max_sigma_mg"`    // the largest
	SunBPRP   float64     `json:"sun_bp_rp"`       // the Sun, a G2 V star of Pecaut and Mamajek (2013)
	SunMG     float64     `json:"sun_mg"`
	SunBand   model.Band  `json:"sun_band"` // the main sequence of the points at the colour of the Sun, +- 0.05
	Hyades    int         `json:"hyades"`   // the members with a G and a colour that pass the cut
	HyadesWD  int         `json:"hyades_white_dwarfs"`
	HyadesGi  int         `json:"hyades_giants"`
	HyadesSig float64     `json:"hyades_max_sigma_mg"`
	Cuts      []model.Cut `json:"cuts"`
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "hrdiagram:", err)
		os.Exit(1)
	}
}

func readFile(path string) ([]model.Star, error) {
	f, err := os.Open(path)
	if err != nil {
		return nil, err
	}
	defer f.Close()
	return model.ReadCSV(f)
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("hrdiagram", flag.ContinueOnError)
	fs.SetOutput(w)
	sample := fs.String("sample", "../data/A1/gaia-dr3-100pc/extract/sample-100pc.csv", "the sample, from the folder sims")
	hyades := fs.String("hyades", "../data/A1/gaia-dr3-hyades/extract/hyades.csv", "the Hyades, from the folder sims")
	cut := fs.Float64("cut", 0.1, "keep the stars with parallax_error/parallax below this")
	out := fs.String("out", "", "output folder; with none, print the summary only")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if !(*cut > 0 && *cut <= 1) {
		return fmt.Errorf("cut %g is not above 0 and at most 1", *cut)
	}
	stars, err := readFile(*sample)
	if err != nil {
		return err
	}
	hy, err := readFile(*hyades)
	if err != nil {
		return err
	}
	pts := model.Points(stars, *cut)
	hp := model.Points(hy, *cut)
	s := Summary{Cut: *cut, Sources: len(stars), Kept: len(pts), SunBPRP: model.SunBPRP, SunMG: model.SunMG,
		SunBand: model.MainSequence(pts, model.SunBPRP, 0.05), Hyades: len(hp), Cuts: model.Cuts(stars, Limits)}
	for _, x := range stars {
		if x.BPRP != x.BPRP {
			s.NoColour++
		}
		if x.G != x.G {
			s.NoG++
		}
	}
	c := model.Cuts(stars, []float64{*cut})[0]
	s.MainSeq, s.WD, s.Giants, s.MedianSig, s.MaxSig = c.MainSequence, c.WD, c.Giant, c.MedianSig, c.MaxSig
	for _, p := range hp {
		switch p.Group {
		case "white dwarf":
			s.HyadesWD++
		case "giant":
			s.HyadesGi++
		}
		if p.SigMG > s.HyadesSig {
			s.HyadesSig = p.SigMG
		}
	}
	if *out == "" {
		return writeSummary(w, s)
	}
	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	cmd := "# go run ./A1/hrdiagram " + strings.Join(args, " ") + "\n"
	if err := write(*out, "points.csv", cmd+Table(pts)); err != nil {
		return err
	}
	if err := write(*out, "hyades.csv", cmd+Table(hp)); err != nil {
		return err
	}
	if err := write(*out, "cuts.csv", cmd+CutTable(s.Cuts)); err != nil {
		return err
	}
	js, err := json.MarshalIndent(s, "", "  ")
	if err != nil {
		return err
	}
	return write(*out, "summary.json", string(js)+"\n")
}

var short = map[string]string{"main sequence": "MS", "white dwarf": "WD", "giant": "G"}

// Table is the CSV of the points: the source, the colour, M_G, its error, the relative error of the parallax and
// the group (MS, WD or G).
func Table(pts []model.Point) string {
	var b strings.Builder
	b.WriteString("source_id,bp_rp,mg,sigma_mg,rel_err,group\n")
	for _, p := range pts {
		fmt.Fprintf(&b, "%s,%.4f,%.3f,%.4f,%.4f,%s\n", p.ID, p.BPRP, p.MG, p.SigMG, p.Rel, short[p.Group])
	}
	return b.String()
}

// CutTable is the CSV of the cuts.
func CutTable(cs []model.Cut) string {
	var b strings.Builder
	b.WriteString("max_rel_err,n,main_sequence,white_dwarfs,giants,median_sigma_mg,max_sigma_mg,median_g\n")
	for _, c := range cs {
		fmt.Fprintf(&b, "%g,%d,%d,%d,%d,%.4f,%.4f,%.2f\n", c.MaxRel, c.N, c.MainSequence, c.WD, c.Giant, c.MedianSig,
			c.MaxSig, c.MedianG)
	}
	return b.String()
}

func writeSummary(w io.Writer, s Summary) error {
	fmt.Fprintf(w, "%d sources, %d with no colour and %d with no G\n", s.Sources, s.NoColour, s.NoG)
	fmt.Fprintf(w, "cut %g: %d stars, %d main sequence, %d white dwarfs, %d giants\n", s.Cut, s.Kept, s.MainSeq, s.WD,
		s.Giants)
	fmt.Fprintf(w, "error of M_G: median %.4f mag, largest %.4f mag\n", s.MedianSig, s.MaxSig)
	b := s.SunBand
	fmt.Fprintf(w, "the Sun, BP-RP %.3f, M_G %.3f; the main sequence there (%d stars): M_G %.2f to %.2f, median %.2f\n",
		s.SunBPRP, s.SunMG, b.N, b.Lo, b.Hi, b.Mid)
	fmt.Fprintf(w, "the Hyades: %d stars, %d white dwarfs, %d giants, largest error of M_G %.4f mag\n", s.Hyades,
		s.HyadesWD, s.HyadesGi, s.HyadesSig)
	_, err := io.WriteString(w, CutTable(s.Cuts))
	return err
}

func write(dir, name, text string) error {
	return os.WriteFile(filepath.Join(dir, name), []byte(text), 0o644)
}
