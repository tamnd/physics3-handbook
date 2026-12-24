// Package model is the model of the cycle simulation: the Otto, Diesel, Stirling and Carnot cycles of an ideal gas
// with a fixed ratio of the heat capacities. Each cycle is given by the states at its corners. Between them the gas
// goes along an isochore, an isobar, an isotherm or an adiabat, and the work, the heat and the entropy of each step
// follow from its two ends. The command in the folder above writes the data of the figures with it, and the
// WebAssembly bundle of T1 (sims/web/T1) runs it.
//
// The signs are those of the book: Q is the heat that the gas takes in and W the work done on the gas, so
// dU = Q + W. All quantities are in SI units.
package model

import (
	"errors"
	"math"
)

// R is the gas constant with the value that the chapters use, in J/(mol K).
const R = 8.314

// Gas is an amount N (mol) of an ideal gas with the ratio Gamma of its heat capacities.
type Gas struct{ N, Gamma float64 }

// CV and CP are the heat capacities of the gas in J/K.
func (g Gas) CV() float64 { return g.N * R / (g.Gamma - 1) }
func (g Gas) CP() float64 { return g.Gamma * g.CV() }

// State is a state of the gas.
type State struct{ P, V, T float64 }

// At is the state of the gas with the volume v at the temperature t.
func (g Gas) At(v, t float64) State { return State{g.N * R * t / v, v, t} }

// Kind is a kind of step.
type Kind int

// The kinds of steps.
const (
	Isochore Kind = iota
	Isobar
	Isotherm
	Adiabat
)

func (k Kind) String() string { return [...]string{"isochore", "isobar", "isotherm", "adiabat"}[k] }

// Step is a step of a cycle from state A to state B: the work W done on the gas and the heat Q that it takes in.
// Inside says that the heat of the step stays inside the engine, in the regenerator, and is no heat of a reservoir.
type Step struct {
	Kind   Kind
	A, B   State
	W, Q   float64
	Inside bool
}

// step fills in the work and the heat. Each comes from its own formula, so the first law is a test of both.
func (g Gas) step(k Kind, a, b State) Step {
	s := Step{Kind: k, A: a, B: b}
	switch k {
	case Isochore:
		s.Q = g.CV() * (b.T - a.T)
	case Isobar:
		s.W = -a.P * (b.V - a.V)
		s.Q = g.CP() * (b.T - a.T)
	case Isotherm:
		s.W = -a.P * a.V * math.Log(b.V/a.V)
		s.Q = g.N * R * a.T * math.Log(b.V/a.V)
	case Adiabat:
		s.W = (b.P*b.V - a.P*a.V) / (g.Gamma - 1)
	}
	return s
}

// DU is the change of the internal energy in a step, CV times the change of the temperature.
func (g Gas) DU(s Step) float64 { return g.CV() * (s.B.T - s.A.T) }

// DS is the change of the entropy of the gas in a step, from its two ends.
func (g Gas) DS(s Step) float64 {
	return g.CV()*math.Log(s.B.T/s.A.T) + g.N*R*math.Log(s.B.V/s.A.V)
}

// Along is the state at the fraction x of a step, from 0 to 1. The volume grows by equal factors in equal parts of x,
// except in an isochore, where the temperature does.
func (g Gas) Along(s Step, x float64) State {
	if s.Kind == Isochore {
		return g.At(s.A.V, s.A.T*math.Pow(s.B.T/s.A.T, x))
	}
	v := s.A.V * math.Pow(s.B.V/s.A.V, x)
	switch s.Kind {
	case Isobar:
		return g.At(v, s.A.T*v/s.A.V)
	case Adiabat:
		return g.At(v, s.A.T*math.Pow(s.A.V/v, g.Gamma-1))
	}
	return g.At(v, s.A.T)
}

// Cycle is a cycle of the gas. Tc and Th are the temperatures of its two reservoirs, or its lowest and highest
// temperatures.
type Cycle struct {
	Gas    Gas
	Steps  []Step
	Tc, Th float64
}

// ErrArgs says that a cycle cannot have the given numbers.
var ErrArgs = errors.New("bad arguments")

func (g Gas) ok() bool { return g.N > 0 && g.Gamma > 1 }

func (g Gas) round(tc, th float64, kinds []Kind, s ...State) Cycle {
	c := Cycle{Gas: g, Tc: tc, Th: th}
	for i, k := range kinds {
		c.Steps = append(c.Steps, g.step(k, s[i], s[(i+1)%len(s)]))
	}
	return c
}

// Otto is the Otto cycle from the largest volume v1 at the temperature t1, with the compression ratio r and the
// highest temperature t3.
func Otto(g Gas, v1, t1, r, t3 float64) (Cycle, error) {
	t2 := t1 * math.Pow(r, g.Gamma-1)
	if !(g.ok() && v1 > 0 && t1 > 0 && r > 1 && t3 > t2) {
		return Cycle{}, ErrArgs
	}
	return g.round(t1, t3, []Kind{Adiabat, Isochore, Adiabat, Isochore},
		g.At(v1, t1), g.At(v1/r, t2), g.At(v1/r, t3), g.At(v1, t3*math.Pow(r, 1-g.Gamma))), nil
}

// Diesel is the Diesel cycle from the largest volume v1 at the temperature t1, with the compression ratio r and the
// cutoff ratio rho.
func Diesel(g Gas, v1, t1, r, rho float64) (Cycle, error) {
	if !(g.ok() && v1 > 0 && t1 > 0 && rho > 1 && r > rho) {
		return Cycle{}, ErrArgs
	}
	t2 := t1 * math.Pow(r, g.Gamma-1)
	t3 := rho * t2
	return g.round(t1, t3, []Kind{Adiabat, Isobar, Adiabat, Isochore},
		g.At(v1, t1), g.At(v1/r, t2), g.At(rho*v1/r, t3), g.At(v1, t3*math.Pow(rho/r, g.Gamma-1))), nil
}

// Stirling is the ideal Stirling cycle between the volumes v1 < v2 and the temperatures tc < th. With regen true,
// a perfect regenerator keeps the heat of the two isochores inside the engine.
func Stirling(g Gas, v1, v2, tc, th float64, regen bool) (Cycle, error) {
	if !(g.ok() && v1 > 0 && v2 > v1 && tc > 0 && th > tc) {
		return Cycle{}, ErrArgs
	}
	c := g.round(tc, th, []Kind{Isotherm, Isochore, Isotherm, Isochore},
		g.At(v1, th), g.At(v2, th), g.At(v2, tc), g.At(v1, tc))
	c.Steps[1].Inside, c.Steps[3].Inside = regen, regen
	return c, nil
}

// Carnot is the Carnot cycle between tc < th, whose hot isotherm runs from the volume va to vb.
func Carnot(g Gas, va, vb, tc, th float64) (Cycle, error) {
	if !(g.ok() && va > 0 && vb > va && tc > 0 && th > tc) {
		return Cycle{}, ErrArgs
	}
	k := math.Pow(th/tc, 1/(g.Gamma-1))
	return g.round(tc, th, []Kind{Isotherm, Adiabat, Isotherm, Adiabat},
		g.At(va, th), g.At(vb, th), g.At(vb*k, tc), g.At(va*k, tc)), nil
}

// Reversed is the cycle run backward: a fridge or a heat pump.
func (c Cycle) Reversed() Cycle {
	r := Cycle{Gas: c.Gas, Tc: c.Tc, Th: c.Th}
	for i := len(c.Steps) - 1; i >= 0; i-- {
		s := c.Steps[i]
		r.Steps = append(r.Steps, Step{s.Kind, s.B, s.A, -s.W, -s.Q, s.Inside})
	}
	return r
}

// Total is the account of a cycle: the net work Out that the gas does, the heat In that it takes from the reservoirs
// and the heat Back that it gives to them. The heat that a regenerator keeps is in none of them.
type Total struct{ Out, In, Back float64 }

// Total adds up the steps.
func (c Cycle) Total() Total {
	var t Total
	for _, s := range c.Steps {
		t.Out -= s.W
		if s.Inside {
			continue
		}
		if s.Q > 0 {
			t.In += s.Q
		} else {
			t.Back -= s.Q
		}
	}
	return t
}

// Efficiency is the net work over the heat taken in. It has a meaning for an engine, whose net work is positive.
func (t Total) Efficiency() float64 { return t.Out / t.In }

// Cooling is the coefficient of performance of a reversed cycle as a fridge: the heat taken in at the cold side
// over the work done on the gas.
func (t Total) Cooling() float64 { return t.In / -t.Out }

// Heating is the coefficient of performance of a reversed cycle as a heat pump: the heat given out at the hot side
// over the work done on the gas.
func (t Total) Heating() float64 { return t.Back / -t.Out }

// Path gives n+1 points of each step, with the entropy S from the first corner: P, V, T, S for each point.
func (c Cycle) Path(n int) [][4]float64 {
	var out [][4]float64
	var s0 float64
	for _, s := range c.Steps {
		for i := range n + 1 {
			q := c.Gas.Along(s, float64(i)/float64(n))
			ds := c.Gas.CV()*math.Log(q.T/s.A.T) + c.Gas.N*R*math.Log(q.V/s.A.V)
			out = append(out, [4]float64{q.P, q.V, q.T, s0 + ds})
		}
		s0 += c.Gas.DS(s)
	}
	return out
}
