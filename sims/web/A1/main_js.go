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

func result(x []float64, err error) any {
	if err != nil {
		return nil
	}
	return array(x)
}

func number(x float64, err error) any {
	if err != nil {
		return nil
	}
	return x
}

func main() {
	skychart := map[string]any{
		"jd":    fn(6, func(a []float64) any { return number(skyJD(a[0], a[1], a[2], a[3], a[4], a[5])) }),
		"lst":   fn(2, func(a []float64) any { return number(skyLST(a[0], a[1])) }),
		"sky":   fn(3, func(a []float64) any { return result(skySky(a[0], a[1], a[2])) }),
		"stars": fn(0, func(a []float64) any { return array(skyStars()) }),
		"sun":   fn(6, func(a []float64) any { return result(skySun(a[0], a[1], a[2], a[3], a[4], a[5])) }),
	}
	g := js.Global()
	if g.Get("phbSim").IsUndefined() {
		g.Set("phbSim", map[string]any{})
	}
	g.Get("phbSim").Set("skychart", skychart)
	if ready := g.Get("phbSimReady"); ready.Type() == js.TypeFunction {
		ready.Invoke("A1")
	}
	select {}
}
