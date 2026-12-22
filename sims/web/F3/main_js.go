//go:build js && wasm

package main

import (
	"encoding/binary"
	"math"
	"syscall/js"

	"github.com/tamnd/physics3-handbook/sims/F3/taylor/model"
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

// number gives a number to JavaScript, or null for an error.
func number(x float64, err error) any {
	if err != nil {
		return nil
	}
	return x
}

func main() {
	taylor := map[string]any{
		"sum": fn(4, func(a []float64) any {
			return number(taylorSum(whole(a[0]), a[1], whole(a[2]), a[3]))
		}),
		"poly": fn(6, func(a []float64) any {
			return result(taylorPoly(whole(a[0]), a[1], whole(a[2]), a[3], a[4], whole(a[5])))
		}),
		"sums": fn(4, func(a []float64) any {
			return result(taylorSums(whole(a[0]), a[1], whole(a[2]), a[3]))
		}),
		"bound": fn(4, func(a []float64) any {
			return number(taylorBound(whole(a[0]), a[1], whole(a[2]), a[3]))
		}),
		"reach": fn(6, func(a []float64) any {
			return number(taylorReach(whole(a[0]), a[1], whole(a[2]), a[3], a[4], a[5]))
		}),
		"period": fn(1, func(a []float64) any { return number(model.Ratio(a[0])) }),
		"midpoint": fn(2, func(a []float64) any {
			return number(model.Midpoint(a[0], whole(a[1])))
		}),
		"series": fn(2, func(a []float64) any {
			return number(model.AmplitudeSeries(a[0], whole(a[1])))
		}),
		"swing": fn(3, func(a []float64) any {
			return result(taylorSwing(a[0], a[1], whole(a[2])))
		}),
		"agm": fn(2, func(a []float64) any { return result(taylorAGM(a[0], a[1])) }),
	}
	g := js.Global()
	if g.Get("phbSim").IsUndefined() {
		g.Set("phbSim", map[string]any{})
	}
	g.Get("phbSim").Set("taylor", taylor)
	if ready := g.Get("phbSimReady"); ready.Type() == js.TypeFunction {
		ready.Invoke("F3")
	}
	select {}
}
