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

	"github.com/tamnd/physics3-handbook/sims/F3/taylor/model"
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
	add := func(fn string, args []float64, w []float64) {
		calls, want = append(calls, call{"taylor", fn, args}), append(want, w)
	}
	one := func(x float64, err error) []float64 {
		if err != nil {
			panic(err)
		}
		return []float64{x}
	}
	many := func(x []float64, err error) []float64 {
		if err != nil {
			panic(err)
		}
		return x
	}
	for _, c := range []struct {
		f model.Func
		p float64
		n int
		x float64
	}{{model.Sin, 0, 7, 2}, {model.Cos, 0, 6, 0.5}, {model.Exp, 0, 7, 3}, {model.Binomial, 0.5, 3, 0.02}, {model.Log, 0, 1000, 1}} {
		args := []float64{float64(c.f), c.p, float64(c.n), c.x}
		add("sum", args, one(model.Sum(c.f, c.p, c.n, c.x)))
		add("sums", args, many(model.Sums(c.f, c.p, c.n, c.x)))
		add("bound", args, one(model.Bound(c.f, c.p, c.n, c.x)))
	}
	var poly []float64
	for i := 0; i <= 100; i++ {
		poly = append(poly, one(model.Sum(model.Sin, 0, 9, -2*math.Pi+4*math.Pi*float64(i)/100))[0])
	}
	add("poly", []float64{0, 0, 9, -2 * math.Pi, 2 * math.Pi, 101}, poly)
	add("reach", []float64{0, 0, 7, 0.01, 1e-3, 2 * math.Pi}, one(model.Reach(model.Sin, 0, 7, 0.01, 1e-3, 2*math.Pi)))
	for _, d := range []float64{10, 90, 170} {
		th := d * math.Pi / 180
		add("period", []float64{th}, one(model.Ratio(th)))
		add("midpoint", []float64{th, 8}, one(model.Midpoint(th, 8)))
		add("series", []float64{th, 2}, one(model.AmplitudeSeries(th, 2)))
		add("swing", []float64{th, 1e-3, 5000}, many(model.Swing(th, 1e-3, 5000)))
	}
	_, steps := model.AGM(1, math.Cos(math.Pi/4))
	var agm []float64
	for _, s := range steps {
		agm = append(agm, s[0], s[1])
	}
	add("agm", []float64{1, math.Cos(math.Pi / 4)}, agm)
	// Bad arguments give null: an unknown function, ln(1 + x) at x = -1, an order that is not whole, too much work,
	// an amplitude of 180 degrees, an order of the series above 3, and an AGM of a negative number.
	add("sum", []float64{5, 0, 3, 0.5}, nil)
	add("sum", []float64{4, 0, 3, -1}, nil)
	add("sums", []float64{0, 0, 2.5, 0.5}, nil)
	add("poly", []float64{0, 0, 9, 0, 1, 3_000_000}, nil)
	add("reach", []float64{0, 0, 7, 0.01, 1e-9, 2 * math.Pi}, nil)
	add("period", []float64{math.Pi}, nil)
	add("series", []float64{1, 4}, nil)
	add("swing", []float64{1, 1e-3, 3_000_000}, nil)
	add("agm", []float64{-1, 1}, nil)
	return calls, want
}

// native runs a call of the gate on the native functions of the bundle.
func native(c call) ([]float64, error) {
	a := c.Args
	pair := func(x float64, err error) ([]float64, error) { return []float64{x}, err }
	switch c.Fn {
	case "sum":
		return pair(taylorSum(intOf(a[0]), a[1], intOf(a[2]), a[3]))
	case "poly":
		return taylorPoly(intOf(a[0]), a[1], intOf(a[2]), a[3], a[4], intOf(a[5]))
	case "sums":
		return taylorSums(intOf(a[0]), a[1], intOf(a[2]), a[3])
	case "bound":
		return pair(taylorBound(intOf(a[0]), a[1], intOf(a[2]), a[3]))
	case "reach":
		return pair(taylorReach(intOf(a[0]), a[1], intOf(a[2]), a[3], a[4], a[5]))
	case "period":
		return pair(model.Ratio(a[0]))
	case "midpoint":
		return pair(model.Midpoint(a[0], intOf(a[1])))
	case "series":
		return pair(model.AmplitudeSeries(a[0], intOf(a[1])))
	case "swing":
		return taylorSwing(a[0], a[1], intOf(a[2]))
	case "agm":
		return taylorAGM(a[0], a[1])
	}
	return nil, fmt.Errorf("no function %s", c.Fn)
}

// The native functions of the bundle give the values of the model.
func TestNativeAPI(t *testing.T) {
	calls, want := gate()
	for i, c := range calls {
		got, err := native(c)
		if want[i] == nil {
			if err == nil {
				t.Errorf("call %d %s%v: no error, want one", i, c.Fn, c.Args)
			}
			continue
		}
		if err != nil {
			t.Errorf("call %d %s%v: %v", i, c.Fn, c.Args, err)
			continue
		}
		if d := differ(got, want[i]); d != "" {
			t.Errorf("call %d %s%v: %s", i, c.Fn, c.Args, d)
		}
	}
}

func intOf(a float64) int {
	if a != math.Trunc(a) {
		return -1
	}
	return int(a)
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
// and writes the results as JSON when the bundle calls phbSimReady.
const driver = `
require(process.argv[2]);
const fs = require("fs");
const calls = JSON.parse(fs.readFileSync(0, "utf8"));
globalThis.phbSimReady = (vol) => {
  const out = calls.map((c) => {
    const r = phbSim[c.sim][c.fn](...c.args);
    return r === null ? null : typeof r === "number" ? [r] : Array.from(r);
  });
  fs.writeSync(1, JSON.stringify({ vol, out }));
  process.exit(0);
};
const go = new Go();
WebAssembly.instantiate(fs.readFileSync(process.argv[3]), go.importObject).then((r) => go.run(r.instance));
`

// The gate of the bundle: built for js/wasm as the site builds it, and run in Node, it gives the values of the
// models run natively, to 1e-12. The test needs node on PATH; it is skipped without node and with -short.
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
	bundle := filepath.Join(dir, "F3.wasm")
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
	t.Logf("F3.wasm: %d bytes, %d gzipped", len(raw), z.Len())
	// fmt and encoding/json would make the bundle about 3.4 MB; without them it is under 2.5 MB.
	if len(raw) > 2_500_000 {
		t.Errorf("F3.wasm has %d bytes, want at most 2.5 MB", len(raw))
	}

	script := filepath.Join(dir, "driver.js")
	if err := os.WriteFile(script, []byte(driver), 0o644); err != nil {
		t.Fatal(err)
	}
	calls, want := gate()
	in, _ := json.Marshal(calls)
	run := exec.Command(node, script, wasmExec, bundle)
	run.Stdin = bytes.NewReader(in)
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
	if res.Vol != "F3" || len(res.Out) != len(calls) {
		t.Fatalf("node gave volume %q and %d results, want F3 and %d", res.Vol, len(res.Out), len(calls))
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
