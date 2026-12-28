// Command mlfit fits by maximum likelihood and by nonlinear least squares, and writes the data for F6, Chapters 2
// and 3:
//
//	go run ./F6/mlfit -out F6/mlfit/out
//
// It fits three problems of the NIST Statistical Reference Datasets, Misra1a, Thurber and MGH09, from both starts
// of NIST by Levenberg-Marquardt and by Gauss-Newton, and counts the digits that agree with the certified values.
// Then it draws toys: events from a Cauchy (Lorentzian) density whose centre it finds by Newton's method on -ln L,
// and readings of a resonance curve that it fits by Levenberg-Marquardt, and it records the pull of the fitted peak
// position, (fit - truth)/uncertainty. The files are nist.csv, pulls.csv and summary.json.
package main

import (
	"encoding/json"
	"flag"
	"fmt"
	"io"
	"math"
	"math/rand/v2"
	"os"
	"path/filepath"
	"strings"
)

// Summary is the content of summary.json.
type Summary struct {
	Runs   []Run   `json:"runs"`
	Toys   int     `json:"toys"`
	Events int     `json:"events"`
	MLMean float64 `json:"ml_pull_mean"`
	MLSd   float64 `json:"ml_pull_sd"`
	LMMean float64 `json:"lm_pull_mean"`
	LMSd   float64 `json:"lm_pull_sd"`
}

func run(args []string, stderr io.Writer) error {
	fs := flag.NewFlagSet("mlfit", flag.ContinueOnError)
	fs.SetOutput(stderr)
	out := fs.String("out", "F6/mlfit/out", "the output folder")
	data := fs.String("data", "../data/F6/nist-strd-nonlinear/extract", "the extract of the NIST problems")
	toys := fs.Int("toys", 10000, "the number of toys of each kind")
	events := fs.Int("events", 100, "the events in each toy of the likelihood fit")
	seed := fs.Uint64("seed", 2026, "the seed of the toys")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if *toys < 2 || *events < 3 {
		return fmt.Errorf("mlfit: need at least 2 toys and 3 events")
	}
	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	head := fmt.Sprintf("# mlfit -toys %d -events %d -seed %d\n", *toys, *events, *seed)
	var sum Summary
	var b strings.Builder
	b.WriteString(head + "problem,difficulty,method,start,converged,steps,refused,digits,rss_digits,sd_digits\n")
	for _, name := range []string{"Misra1a", "Thurber", "MGH09"} {
		pr, err := ReadProblem(*data, name)
		if err != nil {
			return err
		}
		for _, r := range FitProblem(pr) {
			sum.Runs = append(sum.Runs, r)
			fmt.Fprintf(&b, "%s,%s,%s,%d,%v,%d,%d,%.2f,%.2f,%.2f\n", r.Problem, pr.Difficulty, r.Method, r.Start,
				r.Converged, r.Steps, r.Refused, r.Digits, r.RSSDigits, r.SdDigits)
		}
	}
	if err := os.WriteFile(filepath.Join(*out, "nist.csv"), []byte(b.String()), 0o644); err != nil {
		return err
	}
	ml, lm := Pulls(*toys, *events, rand.New(rand.NewPCG(*seed, 3)))
	sum.Toys, sum.Events = *toys, *events
	sum.MLMean, sum.MLSd = MeanSd(ml)
	sum.LMMean, sum.LMSd = MeanSd(lm)
	b.Reset()
	b.WriteString(head + "pull,ml_count,lm_count\n")
	for k := 0; k < 40; k++ {
		lo := -4 + 0.2*float64(k)
		var nm, nl int
		for i := range ml {
			if ml[i] >= lo && ml[i] < lo+0.2 {
				nm++
			}
			if lm[i] >= lo && lm[i] < lo+0.2 {
				nl++
			}
		}
		fmt.Fprintf(&b, "%.1f,%d,%d\n", lo+0.1, nm, nl)
	}
	if err := os.WriteFile(filepath.Join(*out, "pulls.csv"), []byte(b.String()), 0o644); err != nil {
		return err
	}
	for _, v := range []*float64{&sum.MLMean, &sum.MLSd, &sum.LMMean, &sum.LMSd} {
		*v = math.Round(*v*1e4) / 1e4
	}
	js, err := json.MarshalIndent(sum, "", "  ")
	if err != nil {
		return err
	}
	return os.WriteFile(filepath.Join(*out, "summary.json"), append(js, '\n'), 0o644)
}

func main() {
	if err := run(os.Args[1:], os.Stderr); err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
}
