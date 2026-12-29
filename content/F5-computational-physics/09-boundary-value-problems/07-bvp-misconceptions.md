---
title: Misconceptions
---

Three wrong ideas about the levels and modes that a program finds, each with the evidence against it.

::: misconception mis:bvp-lowest (The lowest eigenvalue of the matrix is always the ground state)
It is the ground state of the problem the program was given, and that problem includes the walls of the grid. Lay the field of 1.2 MV/cm of @sec:bvp-eigen over the whole grid from $-10$ to 10 nm, instead of only over the well. `Example_spurious` finds the lowest eigenvalue at $-0.861$ eV, with its electron at $\langle z \rangle = -8.1$ nm, held against the end of the grid where the tilt has brought $V$ down to $-1.2$ eV. The next one sits at $-6.7$ nm. Only the third, $-0.433$ eV at $-1.4$ nm, is the electron in the well:

```go file=examples/F5/eigen/wells_test.go region=spurious
// The well of the LED with the field of 1.2 MV/cm laid over the whole box
// from -10 to 10 nm instead of only the well. The lowest eigenvalues belong
// to states held against the wall of the box at -10 nm, where the tilt has
// brought V below the floor of the well; <z> tells where each state sits.
func Example_spurious() {
    c := Hbar * Hbar / (2 * 0.18 * ElectronM) / ElectronV * 1e18 // eV nm²
    v0, w, f := 0.5, 3.0, 1.2
    v := func(z float64) float64 {
        u := 0.1 * f * z
        if math.Abs(z) < w/2 {
            u -= v0
        }
        return u
    }
    d, e, h := Hamiltonian(v, c, -10, 10, 3999)
    for k := 0; k < 4; k++ {
        lam := Eigenvalue(d, e, k)
        psi := Vector(d, e, lam)
        z := 0.0
        for i, p := range psi {
            z += p * p * (-10 + float64(i+1)*h)
        }
        fmt.Printf("level %d: %.4f eV, <z> = %+.2f nm\n", k, lam, z)
    }
    // Output:
    // level 0: -0.8610 eV, <z> = -8.12 nm
    // level 1: -0.6073 eV, <z> = -6.70 nm
    // level 2: -0.4326 eV, <z> = -1.42 nm
    // level 3: -0.3915 eV, <z> = -4.83 nm
}
```

Move the end of the grid to $-15$ nm, and the two states at the end fall by 0.6 eV, while the state of the well moves by only 5 meV and stays in the well. In the LED the field outside the well is usually taken to be far weaker, partly screened by the charges of the doped GaN, so the states at the end are an artefact of the model. Check where each state sits, and whether it moves when the ends of the grid move.
:::

::: misconception mis:bvp-more-levels (A finer grid finds more true levels)
A grid of $N$ points has $N$ eigenvalues, so a finer grid has more. But the number of bound levels is set by the physics. The square well of the LED holds two, and `Count` finds 2 eigenvalues below 0 on 3999 points and still 2 on 7999 points. All the other eigenvalues are standing waves between the ends of the grid (@sec:bvp-eigen), or levels with too few points per wavelength to be right (@fig:bvp-box). A finer grid makes the levels it has more accurate. It does not make more of them true.
:::

::: misconception mis:bvp-growth (Shooting fails when the solution grows)
In the harmonic well the misses reached millions, yet `Levels` found the levels to $2 \times 10^{-8}$ (@sec:bvp-shooting), because it needs only the sign of the miss. The shots of the beam grow like $\cosh b$, and their determinant still gives the modes to seven digits or better (@sec:bvp-beam). Growth does harm only when the growing solution swamps the wanted one by about $10^{16}$, the reach of a float64, before the end. Then the end value holds no digits of the start, and no aim can correct it. The cure is to shoot from both ends and match in the middle, as Hartree did.
:::
