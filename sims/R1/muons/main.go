// Command muons predicts how many cosmic-ray muons a detector counts at the foot of a tall building, for each one
// it counts on the roof, and writes the data of the lab of R1, Chapter 3 (lab:tdl-muons):
//
//	go run ./R1/muons -out R1/muons/out
//
// It sums the spectrum of the muons on the roof over the momenta and the angles, with the loss of energy in the air
// and the decays on the way, once with time dilation and once without it. It writes ratio.csv (the predicted ratio
// of the rates against the height), runs.csv (simulated hourly counts on the roof and at the foot, not a
// measurement) and summary.json.
package main

import (
	"encoding/json"
	"errors"
	"flag"
	"fmt"
	"io"
	"math"
	"math/rand/v2"
	"os"
	"path/filepath"
	"strings"

	"github.com/tamnd/physics3-handbook/sims/R1/muons/model"
)

// Run is one run of the simulated lab: its number, the place and the counts in it.
type Run struct {
	N      int
	Place  string
	Counts int
}

// Summary is the content of summary.json.
type Summary struct {
	Height      float64 `json:"height_m"`
	Density     float64 `json:"air_density_kg_m3"`
	Column      float64 `json:"air_column_g_cm2"`
	Above       float64 `json:"matter_above_the_foot_g_cm2"`
	Threshold   float64 `json:"threshold_MeV"`
	Top         float64 `json:"rate_on_the_roof_per_cm2_s"`
	Dilated     float64 `json:"ratio_with_dilation"`
	Newton      float64 `json:"ratio_without_dilation"`
	NoLoss      float64 `json:"ratio_with_dilation_and_no_loss"`
	Stops       float64 `json:"fraction_that_stops"`
	Rate        float64 `json:"simulated_rate_on_the_roof_per_s"`
	Minutes     float64 `json:"minutes_per_run"`
	Seed        uint64  `json:"seed"`
	RoofCounts  int     `json:"simulated_counts_on_the_roof"`
	FootCounts  int     `json:"simulated_counts_at_the_foot"`
	Ratio       float64 `json:"simulated_ratio"`
	RatioError  float64 `json:"simulated_ratio_error"`
	SigmaDilate float64 `json:"sigmas_from_dilation"`
	SigmaNewton float64 `json:"sigmas_from_no_dilation"`
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "muons:", err)
		os.Exit(1)
	}
}

// count is the number of muons in one run: arrivals at random, with gaps drawn from the exponential law of the
// mean rate, until the run ends.
func count(r *rand.Rand, rate, seconds float64) int {
	n := 0
	for t := r.ExpFloat64() / rate; t < seconds; t += r.ExpFloat64() / rate {
		n++
	}
	return n
}

// run parses the flags in args, makes the predictions and the simulated runs, prints the result to w and writes the
// files.
func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("muons", flag.ContinueOnError)
	height := fs.Float64("height", 100, "the height of the roof above the foot of the building, in m")
	rho := fs.Float64("rho", 1.2, "the density of the air, in kg/m^3")
	above := fs.Float64("above", 0, "the matter above the place at the foot, such as floors of concrete, in g/cm^2")
	thr := fs.Float64("threshold", 5, "the kinetic energy that a muon needs to pass both slabs, in MeV")
	rate := fs.Float64("rate", 0.28, "the simulated rate of counts on the roof, per second")
	runs := fs.Int("runs", 6, "the number of simulated runs at each place, taken in turn")
	minutes := fs.Float64("minutes", 30, "the length of each simulated run, in minutes")
	seed := fs.Uint64("seed", 3, "the seed of the simulated counts")
	out := fs.String("out", "", "the folder for the output; with none, the program only prints the result")
	if err := fs.Parse(args); err != nil {
		return err
	}
	switch {
	case !(*height >= 0 && *height <= 3000):
		return errors.New("need a height from 0 to 3000 m")
	case !(*rho > 0.5 && *rho < 1.5):
		return errors.New("need a density of the air from 0.5 to 1.5 kg/m^3")
	case !(*above >= 0 && *above <= 5000):
		return errors.New("need the matter above the foot from 0 to 5000 g/cm^2")
	case !(*thr > 0 && *thr < 1000):
		return errors.New("need a threshold from 0 to 1000 MeV")
	case !(*rate > 0) || *runs < 1 || !(*minutes > 0):
		return errors.New("need a positive rate, number of runs and length of a run")
	}
	d := *rho / 1000 // g/cm^3
	site := model.Site{H: *height, Rho: d, Above: *above, Threshold: *thr}
	pr := site.Predict()

	r := rand.New(rand.NewPCG(*seed, 1))
	var list []Run
	roof, foot := 0, 0
	for i := 0; i < *runs; i++ {
		a := count(r, *rate, 60**minutes)
		b := count(r, *rate*pr.Dilated, 60**minutes)
		list = append(list, Run{2*i + 1, "roof", a}, Run{2*i + 2, "foot", b})
		roof, foot = roof+a, foot+b
	}
	ratio := float64(foot) / float64(roof)
	er := ratio * math.Sqrt(1/float64(roof)+1/float64(foot))
	s := Summary{Height: *height, Density: *rho, Column: d * *height * 100, Above: *above, Threshold: *thr, Top: pr.Top,
		Dilated: pr.Dilated, Newton: pr.Newton, NoLoss: pr.NoLoss, Stops: pr.Stops, Rate: *rate, Minutes: *minutes,
		Seed: *seed, RoofCounts: roof, FootCounts: foot, Ratio: ratio, RatioError: er,
		SigmaDilate: (ratio - pr.Dilated) / er, SigmaNewton: (ratio - pr.Newton) / er}
	fmt.Fprintf(w, "%g m of air, %.2f g/cm^2, and %g g/cm^2 above the foot: ratio %.4f with dilation, %.4f without, %.4f with no loss; %.4f stop\n",
		*height, s.Column, *above, pr.Dilated, pr.Newton, pr.NoLoss, pr.Stops)
	fmt.Fprintf(w, "simulated: %d counts on the roof, %d at the foot, ratio %.3f +- %.3f (%.1f and %.1f sigma)\n",
		roof, foot, ratio, er, s.SigmaDilate, s.SigmaNewton)
	if *out == "" {
		return nil
	}

	head := fmt.Sprintf("# muons -height %g -rho %g -above %g -threshold %g -rate %g -runs %d -minutes %g -seed %d\n",
		*height, *rho, *above, *thr, *rate, *runs, *minutes, *seed)
	var a, b strings.Builder
	a.WriteString(head + "h_m,with_dilation,without_dilation,no_loss,stops\n")
	for h := 0.0; h <= 400; h += 20 {
		p := model.Site{H: h, Rho: d, Above: *above, Threshold: *thr}.Predict()
		fmt.Fprintf(&a, "%g,%.5f,%.5f,%.5f,%.5f\n", h, p.Dilated, p.Newton, p.NoLoss, p.Stops)
	}
	b.WriteString(head + "run,place,counts\n")
	for _, x := range list {
		fmt.Fprintf(&b, "%d,%s,%d\n", x.N, x.Place, x.Counts)
	}
	js, err := json.MarshalIndent(s, "", "  ")
	if err != nil {
		return err
	}
	for _, f := range [][2]string{{"ratio.csv", a.String()}, {"runs.csv", b.String()}, {"summary.json", string(js) + "\n"}} {
		if err := write(*out, f[0], f[1]); err != nil {
			return err
		}
	}
	return nil
}

func write(dir, name, text string) error {
	if err := os.MkdirAll(dir, 0o755); err != nil {
		return err
	}
	return os.WriteFile(filepath.Join(dir, name), []byte(text), 0o644)
}
