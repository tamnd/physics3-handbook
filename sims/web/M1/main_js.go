//go:build js && wasm

package main

import (
	"encoding/binary"
	"math"
	"syscall/js"
)

// array gives x to JavaScript as a Float64Array, in one copy.
func array(x []float64) js.Value {
	b := make([]byte, 8*len(x))
	for i, v := range x {
		binary.LittleEndian.PutUint64(b[8*i:], math.Float64bits(v))
	}
	u := js.Global().Get("Uint8Array").New(len(b))
	js.CopyBytesToJS(u, b)
	return js.Global().Get("Float64Array").New(u.Get("buffer"))
}

// fn makes a JavaScript function of n numbers; a call with fewer numbers, or with a value that is not a number, gives
// null.
func fn(n int, f func(a []float64) any) js.Func {
	return js.FuncOf(func(_ js.Value, args []js.Value) any {
		if len(args) < n {
			return nil
		}
		a := make([]float64, n)
		for i := range a {
			if args[i].Type() != js.TypeNumber {
				return nil
			}
			a[i] = args[i].Float()
		}
		return f(a)
	})
}

// whole is a, if a is a whole number that an int holds, or -1.
func whole(a float64) int {
	if a != math.Trunc(a) || a < 0 || a > 1e9 {
		return -1
	}
	return int(a)
}

func result(x []float64, err error) any {
	if err != nil {
		return nil
	}
	return array(x)
}

func main() {
	orbit := map[string]any{
		"period": fn(3, func(a []float64) any {
			T, err := orbitPeriod(a[0], a[1], a[2])
			if err != nil {
				return nil
			}
			return T
		}),
		"track": fn(7, func(a []float64) any {
			return result(orbitTrack(a[0], a[1], a[2], a[3], whole(a[4]), whole(a[5]), whole(a[6])))
		}),
		"drift": fn(7, func(a []float64) any {
			return result(orbitDrift(a[0], a[1], a[2], a[3], whole(a[4]), whole(a[5]), whole(a[6])))
		}),
	}
	g := js.Global()
	if g.Get("phbSim").IsUndefined() {
		g.Set("phbSim", map[string]any{})
	}
	g.Get("phbSim").Set("orbit", orbit)
	if ready := g.Get("phbSimReady"); ready.Type() == js.TypeFunction {
		ready.Invoke("M1")
	}
	select {}
}
