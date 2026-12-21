package main

import (
	"bytes"
	"compress/gzip"
	"encoding/json"
	"fmt"
	"math"
	"os"
	"os/exec"
	"path/filepath"
	"runtime"
	"strings"
	"testing"
	"time"

	"github.com/tamnd/physics3-handbook/sims/A1/skychart/model"
)

// A call of the bundle: the simulation, the function and its arguments.
type call struct {
	Sim  string    `json:"sim"`
	Fn   string    `json:"fn"`
	Args []float64 `json:"args"`
}

// The calls of the gate, and the values of the native model for them (nil where the bundle must give null).
func gate() ([]call, [][]float64) {
	var calls []call
	var want [][]float64
	add := func(c call, w []float64) { calls, want = append(calls, c), append(want, w) }

	// 20:00 at Hanoi (UTC+7) on 1 January 2027, the moment of the map of the southern sky in chapter 1, and two more.
	hanoi := time.FixedZone("", 7*3600)
	for _, c := range []struct {
		t        time.Time
		lat, lon float64
		args     []float64
	}{
		{time.Date(2027, 1, 1, 20, 0, 0, 0, hanoi), 21.0285, 105.8542, []float64{2027, 1, 1, 20, 0, 7}},
		{time.Date(2027, 6, 21, 4, 30, 0, 0, time.UTC), -33.87, 151.21, []float64{2027, 6, 21, 4, 30, 0}},
		{time.Date(1900, 3, 1, 23, 59, 0, 0, time.FixedZone("", -5*3600)), 60.17, -24.94, []float64{1900, 3, 1, 23, 59, -5}},
	} {
		jd := model.JD(c.t)
		add(call{"skychart", "jd", c.args}, []float64{jd})
		add(call{"skychart", "lst", []float64{jd, c.lon}}, []float64{model.LST(jd, c.lon)})
		var w []float64
		for _, b := range model.Sky(model.Time(jd), c.lat, c.lon) {
			w = append(w, b.Alt, b.Az, b.RA, b.Dec)
		}
		add(call{"skychart", "sky", []float64{jd, c.lat, c.lon}}, w)
	}
	var w []float64
	for _, s := range model.Stars {
		w = append(w, float64(s.HR), s.V)
	}
	add(call{"skychart", "stars", nil}, w)
	// The Sun at Hanoi on the solstices and the equinox of 2027, and a polar day and a polar night at 70 degrees.
	for _, d := range [][]float64{
		{2027, 6, 21, 21.0285, 105.8542, 7}, {2027, 3, 20, 21.0285, 105.8542, 7}, {2027, 12, 22, 21.0285, 105.8542, 7},
		{2027, 6, 21, 70, 25, 2}, {2027, 12, 22, 70, 25, 2},
	} {
		loc := time.FixedZone("", int(d[5]*3600))
		mid := time.Date(int(d[0]), time.Month(d[1]), int(d[2]), 0, 0, 0, 0, loc)
		rise, noon, set := model.SunEvents(int(d[0]), time.Month(d[1]), int(d[2]), d[3], d[4], d[5])
		h := func(e model.Event) float64 { return float64(e.T.Sub(mid)) / float64(time.Hour) }
		alt, _ := model.SunAltAz(noon.T, d[3], d[4])
		w := []float64{-1, h(noon), -1, -1, -1, alt, model.EquationOfTime(noon.T)}
		if rise.OK && set.OK {
			w[0], w[2], w[3], w[4] = h(rise), h(set), rise.Az, set.Az
		}
		add(call{"skychart", "sun", d}, w)
	}
	// Bad arguments give null: 30 February, a month 13, a year out of the span, a minute 60, a latitude beyond the
	// pole, a Julian date before 1800, a NaN and a day that is not whole.
	add(call{"skychart", "jd", []float64{2027, 2, 30, 0, 0, 7}}, nil)
	add(call{"skychart", "jd", []float64{2027, 13, 1, 0, 0, 7}}, nil)
	add(call{"skychart", "jd", []float64{1700, 1, 1, 0, 0, 0}}, nil)
	add(call{"skychart", "jd", []float64{2027, 1, 1, 0, 60, 0}}, nil)
	add(call{"skychart", "sky", []float64{2461407, 91, 0}}, nil)
	add(call{"skychart", "sky", []float64{2000000, 21, 105}}, nil)
	add(call{"skychart", "lst", []float64{math.NaN(), 105}}, nil)
	add(call{"skychart", "sun", []float64{2027, 6, 21.5, 21, 105, 7}}, nil)
	add(call{"skychart", "sun", []float64{2027, 6, 21, 90, 105, 7}}, nil)
	return calls, want
}

// The native functions of the bundle give the values of the model.
func TestNativeAPI(t *testing.T) {
	calls, want := gate()
	for i, c := range calls {
		var got []float64
		var err error
		a := c.Args
		switch c.Fn {
		case "jd":
			var x float64
			x, err = skyJD(a[0], a[1], a[2], a[3], a[4], a[5])
			got = []float64{x}
		case "lst":
			var x float64
			x, err = skyLST(a[0], a[1])
			got = []float64{x}
		case "sky":
			got, err = skySky(a[0], a[1], a[2])
		case "stars":
			got = skyStars()
		case "sun":
			got, err = skySun(a[0], a[1], a[2], a[3], a[4], a[5])
		}
		if want[i] == nil {
			if err == nil {
				t.Errorf("call %d %s%v: no error, want one", i, c.Fn, a)
			}
			continue
		}
		if err != nil {
			t.Errorf("call %d %s%v: %v", i, c.Fn, a, err)
			continue
		}
		if d := differ(got, want[i]); d != "" {
			t.Errorf("call %d %s%v: %s", i, c.Fn, a, d)
		}
	}
	if n := len(model.Sky(time.Date(2027, 1, 1, 0, 0, 0, 0, time.UTC), 0, 0)); n != Bodies {
		t.Errorf("model.Sky gives %d bodies, Bodies is %d", n, Bodies)
	}
}

// differ says where got and want differ by more than 1e-12 of the size of want, or "".
func differ(got, want []float64) string {
	if len(got) != len(want) {
		return fmt.Sprintf("%d values, want %d", len(got), len(want))
	}
	for i := range want {
		if math.Abs(got[i]-want[i]) > 1e-12*math.Max(1, math.Abs(want[i])) {
			return fmt.Sprintf("value %d is %.17g, want %.17g", i, got[i], want[i])
		}
	}
	return ""
}

// The script that runs the bundle in Node: it loads wasm_exec.js of the Go that built it, reads the calls on stdin
// and writes the results as JSON when the bundle calls phbSimReady. JSON has no NaN, so a NaN argument is sent as the
// string "NaN" and turned back into a number here.
const driver = `
require(process.argv[2]);
const fs = require("fs");
const calls = JSON.parse(fs.readFileSync(0, "utf8"));
globalThis.phbSimReady = (vol) => {
  const out = calls.map((c) => {
    const args = (c.args || []).map((a) => (a === "NaN" ? NaN : a));
    const r = phbSim[c.sim][c.fn](...args);
    return r === null ? null : typeof r === "number" ? [r] : Array.from(r);
  });
  fs.writeSync(1, JSON.stringify({ vol, out }));
  process.exit(0);
};
const go = new Go();
WebAssembly.instantiate(fs.readFileSync(process.argv[3]), go.importObject).then((r) => go.run(r.instance));
`

// jsonCalls writes the calls as JSON, with a NaN argument as the string "NaN".
func jsonCalls(calls []call) []byte {
	type jcall struct {
		Sim  string `json:"sim"`
		Fn   string `json:"fn"`
		Args []any  `json:"args"`
	}
	var out []jcall
	for _, c := range calls {
		j := jcall{c.Sim, c.Fn, []any{}}
		for _, a := range c.Args {
			if math.IsNaN(a) {
				j.Args = append(j.Args, "NaN")
			} else {
				j.Args = append(j.Args, a)
			}
		}
		out = append(out, j)
	}
	b, _ := json.Marshal(out)
	return b
}

// The gate of the bundle: built for js/wasm as the site builds it, and run in Node, it gives the values of the model
// run natively, to 1e-12. The test needs node on PATH; it is skipped without node and with -short.
func TestBundleInNode(t *testing.T) {
	if testing.Short() {
		t.Skip("-short: the bundle is not built")
	}
	node, err := exec.LookPath("node")
	if err != nil {
		t.Skip("no node on PATH")
	}
	gocmd, err := exec.LookPath("go")
	if err != nil {
		gocmd = filepath.Join(runtime.GOROOT(), "bin", "go")
	}
	root, err := exec.Command(gocmd, "env", "GOROOT").Output()
	if err != nil {
		t.Fatal(err)
	}
	wasmExec := filepath.Join(strings.TrimSpace(string(root)), "lib", "wasm", "wasm_exec.js")
	if _, err := os.Stat(wasmExec); err != nil {
		t.Fatalf("no wasm_exec.js: %v", err)
	}
	dir := t.TempDir()
	bundle := filepath.Join(dir, "A1.wasm")
	build := exec.Command(gocmd, "build", "-trimpath", "-ldflags=-s -w", "-o", bundle, ".")
	build.Env = append(os.Environ(), "GOOS=js", "GOARCH=wasm")
	if out, err := build.CombinedOutput(); err != nil {
		t.Fatalf("go build for js/wasm: %v\n%s", err, out)
	}
	raw, err := os.ReadFile(bundle)
	if err != nil {
		t.Fatal(err)
	}
	var z bytes.Buffer
	zw, _ := gzip.NewWriterLevel(&z, gzip.BestCompression)
	zw.Write(raw)
	zw.Close()
	t.Logf("A1.wasm: %d bytes, %d gzipped", len(raw), z.Len())
	// fmt and encoding/json would make the bundle about 3.4 MB; without them it is under 2.5 MB.
	if len(raw) > 2_500_000 {
		t.Errorf("A1.wasm has %d bytes, want at most 2.5 MB", len(raw))
	}

	script := filepath.Join(dir, "driver.js")
	if err := os.WriteFile(script, []byte(driver), 0o644); err != nil {
		t.Fatal(err)
	}
	calls, want := gate()
	run := exec.Command(node, script, wasmExec, bundle)
	run.Stdin = bytes.NewReader(jsonCalls(calls))
	var stderr bytes.Buffer
	run.Stderr = &stderr
	out, err := run.Output()
	if err != nil {
		t.Fatalf("node: %v\n%s", err, stderr.String())
	}
	var res struct {
		Vol string      `json:"vol"`
		Out [][]float64 `json:"out"`
	}
	if err := json.Unmarshal(out, &res); err != nil {
		t.Fatalf("the output of node: %v\n%.300s", err, out)
	}
	if res.Vol != "A1" || len(res.Out) != len(calls) {
		t.Fatalf("node gave volume %q and %d results, want A1 and %d", res.Vol, len(res.Out), len(calls))
	}
	for i, c := range calls {
		if want[i] == nil {
			if res.Out[i] != nil {
				t.Errorf("call %d %s.%s%v: %d values, want null", i, c.Sim, c.Fn, c.Args, len(res.Out[i]))
			}
			continue
		}
		if d := differ(res.Out[i], want[i]); d != "" {
			t.Errorf("call %d %s.%s%v in Node: %s", i, c.Sim, c.Fn, c.Args, d)
		}
	}
}
