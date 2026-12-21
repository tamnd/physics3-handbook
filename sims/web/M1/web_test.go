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

	"github.com/tamnd/physics3-handbook/sims/M1/orbit/model"
)

// A call of the bundle: the simulation, the function and its arguments.
type call struct {
	Sim  string    `json:"sim"`
	Fn   string    `json:"fn"`
	Args []float64 `json:"args"`
}

// The calls of the gate, and the values of the native models for them (nil where the bundle must give null).
func gate() ([]call, [][]float64) {
	var calls []call
	var want [][]float64
	add := func(c call, w []float64) { calls, want = append(calls, c), append(want, w) }

	for _, c := range []struct {
		m1, m2, a, e float64
		method       int
		steps, n     int
	}{{1, 0.1, 1, 0.2, 0, 4000, 200}, {1, 1, 2, 0.6, 0, 20000, 100}, {1, 0.1, 1, 0.5, 1, 20000, 200}} {
		step := []model.Step{model.Verlet, model.Euler}[c.method]
		pts := model.Track(model.Kepler(c.m1, c.m2, c.a, c.e), step, model.Period(c.m1, c.m2, c.a), c.steps, c.n)
		var w []float64
		for _, p := range pts {
			w = append(w, p[0].X, p[0].Y, p[1].X, p[1].Y)
		}
		add(call{"orbit", "track", []float64{c.m1, c.m2, c.a, c.e, float64(c.method), float64(c.steps), float64(c.n)}}, w)
	}
	for _, c := range []struct {
		e             float64
		method        int
		orbits, steps int
	}{{0.2, 0, 5, 4000}, {0.5, 1, 3, 20000}} {
		s := model.Kepler(1, 0.1, 1, c.e)
		step := []model.Step{model.Verlet, model.Euler}[c.method]
		var w []float64
		for _, d := range model.Run(&s, step, model.Period(1, 0.1, 1), c.orbits, c.steps) {
			w = append(w, d.EMin, d.EMax, d.LMax)
		}
		add(call{"orbit", "drift", []float64{1, 0.1, 1, c.e, float64(c.method), float64(c.orbits), float64(c.steps)}}, w)
	}
	add(call{"orbit", "period", []float64{1, 0.1, 1.5}}, []float64{model.Period(1, 0.1, 1.5)})
	// Bad arguments give null: e = 1, an unknown method, steps not a multiple of n, too much work, a step count that
	// is not whole, and a mass of zero.
	for _, args := range [][]float64{
		{1, 0.1, 1, 1, 0, 2000, 100}, {1, 0.1, 1, 0.2, 2, 2000, 100}, {1, 0.1, 1, 0.2, 0, 2001, 100},
		{1, 0.1, 1, 0.2, 0, 4_000_000, 100}, {1, 0.1, 1, 0.2, 0, 2000.5, 100},
	} {
		add(call{"orbit", "track", args}, nil)
	}
	add(call{"orbit", "drift", []float64{1, 0.1, 1, 0.2, 0, 1000, 4000}}, nil)
	add(call{"orbit", "period", []float64{0, 0.1, 1}}, nil)
	return calls, want
}

// The native functions of the bundle give the values of the models.
func TestNativeAPI(t *testing.T) {
	calls, want := gate()
	for i, c := range calls {
		var got []float64
		var err error
		a := c.Args
		switch c.Fn {
		case "track":
			got, err = orbitTrack(a[0], a[1], a[2], a[3], intOf(a[4]), intOf(a[5]), intOf(a[6]))
		case "drift":
			got, err = orbitDrift(a[0], a[1], a[2], a[3], intOf(a[4]), intOf(a[5]), intOf(a[6]))
		case "period":
			var T float64
			T, err = orbitPeriod(a[0], a[1], a[2])
			got = []float64{T}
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
	bundle := filepath.Join(dir, "M1.wasm")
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
	t.Logf("M1.wasm: %d bytes, %d gzipped", len(raw), z.Len())
	// fmt and encoding/json would make the bundle about 3.4 MB; without them it is under 2.5 MB.
	if len(raw) > 2_500_000 {
		t.Errorf("M1.wasm has %d bytes, want at most 2.5 MB", len(raw))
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
	if res.Vol != "M1" || len(res.Out) != len(calls) {
		t.Fatalf("node gave volume %q and %d results, want M1 and %d", res.Vol, len(res.Out), len(calls))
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
