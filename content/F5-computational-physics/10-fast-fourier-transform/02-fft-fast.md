---
title: The fast algorithm
---

The direct sum @eq:fft-dft costs $N$ complex products for each of the $N$ bins, $N^2$ in all. For a million samples that is $10^{12}$ products, which a laptop needs hours for. The fast Fourier transform, the FFT, gives the same numbers in about $\frac12 N\log_2 N$ products, $10^7$ for a million samples. This section builds it from one idea.

## Even and odd samples

Let $N$ be even, and write $W = e^{-2\pi i/N}$, so that the factor of @eq:fft-dft is $W^{jk}$. Split the sum into the samples with even index, $j = 2m$, and those with odd index, $j = 2m + 1$:
$$ X_k = \sum_{m=0}^{N/2-1} x_{2m}\, W^{2mk} + W^k \sum_{m=0}^{N/2-1} x_{2m+1}\, W^{2mk} . $$
Now $W^2 = e^{-2\pi i/(N/2)}$, the factor for a transform of length $N/2$. So each of the two sums is itself a discrete Fourier transform, of the $N/2$ even samples and of the $N/2$ odd ones. Call them $E_k$ and $O_k$. Both repeat with the period $N/2$, and $W^{k + N/2} = -W^k$. So for $k = 0, \dots, N/2 - 1$,
$$ X_k = E_k + W^k O_k , \qquad X_{k+N/2} = E_k - W^k O_k . $$ {#eq:fft-butterfly}
One product $W^k O_k$ serves two bins. The pair of equations is called a *butterfly*, after the shape it has when drawn as in @fig:fft-butterfly. The number $W^k$ is a *twiddle factor*.

So a transform of $N$ samples is two transforms of $N/2$ samples plus $N/2$ butterflies. If $N/2$ is even again, each half splits the same way, and if $N$ is a power of 2 the splitting goes on down to transforms of one sample, which are the sample itself. That is the radix-2 FFT. `Recursive` writes it as it reads:

```go file=examples/F5/fft/fft.go region=recursive
// Recursive returns the transform of x, whose length must be a power of 2,
// by splitting it into its even and odd samples.
func Recursive(x []complex128) ([]complex128, error) {
    n := len(x)
    if n == 0 || n&(n-1) != 0 {
        return nil, ErrLength
    }
    if n == 1 {
        return []complex128{x[0]}, nil
    }
    even, odd := make([]complex128, n/2), make([]complex128, n/2)
    for j := 0; j < n/2; j++ {
        even[j], odd[j] = x[2*j], x[2*j+1]
    }
    e, _ := Recursive(even)
    o, _ := Recursive(odd)
    out := make([]complex128, n)
    for k := 0; k < n/2; k++ {
        t := cmplx.Rect(1, -2*math.Pi*float64(k)/float64(n)) * o[k]
        out[k], out[k+n/2] = e[k]+t, e[k]-t
    }
    return out, nil
}
```

Count the products. Let $P(N)$ be the number of complex products for $N$ samples. The butterflies cost $N/2$, so $P(N) = 2P(N/2) + N/2$, with $P(1) = 0$. For $N = 2^n$ that gives
$$ P(N) = \frac{N}{2}\log_2 N , $$ {#eq:fft-cost}
as you can check by putting it in: $2 \cdot \frac{N}{4}(n - 1) + \frac{N}{2} = \frac{N}{2}n$. Each of the $\log_2 N$ levels of the splitting costs $N/2$ products. For $N = 4096$ that is 24576 products against the $1.7 \times 10^7$ of the direct sum, 1/683 of them.

## The butterflies in place

`Recursive` makes new slices at every level, which costs memory and time. Follow the splitting for $N = 8$. The first level sends the samples $0, 2, 4, 6$ to one half and $1, 3, 5, 7$ to the other. The next level splits each half again, into $0, 4$ and $2, 6$, and $1, 5$ and $3, 7$. At the bottom the samples stand in the order
$$ 0,\; 4,\; 2,\; 6,\; 1,\; 5,\; 3,\; 7 . $$
In binary, 1 is 001 and stands at place 4, which is 100. Sample 3 is 011 and stands at place 6, 110. Each sample stands at the place whose binary digits are its own, read backwards. This is the order of *reversed bits*. The even samples go first because the last bit, the one that tells even from odd, has become the first.

So a program can put the samples in reversed order once, and then do the butterflies of @fig:fft-butterfly level by level, in the same array. Level 1 combines neighbours into transforms of 2, level 2 combines those into transforms of 4, and so on. Each butterfly reads two numbers and writes two, back into the same places. `Transform` does this, and does the inverse too, which by @eq:fft-idft only changes the sign of the angle and divides by $N$:

```go file=examples/F5/fft/fft.go region=inplace
// Transform replaces x, whose length must be a power of 2, by its transform,
// or by its inverse transform if inverse is true. It puts the samples in the
// order of their reversed bits, then combines pairs, fours, eights and so on
// with butterflies.
func Transform(x []complex128, inverse bool) error {
    n := len(x)
    if n == 0 || n&(n-1) != 0 {
        return ErrLength
    }
    for i, j := 1, 0; i < n; i++ {
        // j is i with its bits reversed: add 1 to j from the top bit down
        bit := n >> 1
        for ; j&bit != 0; bit >>= 1 {
            j ^= bit
        }
        j ^= bit
        if i < j {
            x[i], x[j] = x[j], x[i]
        }
    }
    sign := -1.0
    if inverse {
        sign = 1
    }
    for size := 2; size <= n; size *= 2 {
        half := size / 2
        for k := 0; k < half; k++ {
            w := cmplx.Rect(1, sign*2*math.Pi*float64(k)/float64(size))
            for s := 0; s < n; s += size {
                a, b := x[s+k], w*x[s+k+half]
                x[s+k], x[s+k+half] = a+b, a-b
            }
        }
    }
    if inverse {
        for i := range x {
            x[i] /= complex(float64(n), 0)
        }
    }
    return nil
}
```

The loop that reverses the bits adds 1 to $j$ the way a child would add 1 to a number written backwards: it carries from the top bit down. The three loops of the butterflies run over the size of the transforms being made, the twiddle factor within them, and the transforms of that size. So each twiddle factor is computed once per level. `FFT` copies real samples into complex ones and calls `Transform`, and `Amplitudes` turns the lower half of the result into the amplitudes of the sines:

```go file=examples/F5/fft/fft.go region=real
// FFT returns the transform of the real samples x, whose length must be a
// power of 2.
func FFT(x []float64) ([]complex128, error) {
    c := make([]complex128, len(x))
    for i, v := range x {
        c[i] = complex(v, 0)
    }
    err := Transform(c, false)
    return c, err
}

// Amplitudes returns the amplitude of each frequency from 0 to fs/2 in the
// transform X of n real samples: |X[0]|/n at 0, 2|X[k]|/n in between, and
// |X[n/2]|/n at the top. A sine of amplitude A on a bin gives A.
func Amplitudes(X []complex128) []float64 {
    n := len(X)
    a := make([]float64, n/2+1)
    for k := range a {
        a[k] = 2 * cmplx.Abs(X[k]) / float64(n)
    }
    a[0] /= 2
    a[n/2] /= 2
    return a
}
```

::: figure fig:fft-butterfly {fig=f5-10-butterfly width=1}
The FFT of 8 samples in place. The samples enter on the left in the order of reversed bits, and the transform leaves on the right in the natural order. Each level does four butterflies @eq:fft-butterfly: the upper output is the sum $a + Wb$ and the lower one the difference $a - Wb$, with the twiddle factor $W^k$ on the lower input. Level $s$ makes transforms of $2^s$ samples, with the factors $e^{-2\pi i k/2^s}$, written here as powers of $W = e^{-2\pi i/8}$.
:::

## Is it right?

A fast program that gives wrong numbers is worse than a slow one, so check it. The direct sum is slow but plain, and the FFT must agree with it to round-off. `Example_compare` makes 1024 random samples and transforms them three ways:

```go file=examples/F5/fft/dft_test.go region=compare
// The two fast transforms against the direct sum for 1024 random samples,
// the inverse, and Parseval's identity.
func Example_compare() {
    r := rand.New(rand.NewPCG(1, 2))
    n := 1024
    x := make([]complex128, n)
    for j := range x {
        x[j] = complex(r.NormFloat64(), 0)
    }
    d := DFT(x)
    rec, _ := Recursive(x)
    in := append([]complex128(nil), x...)
    Transform(in, false)
    fmt.Printf("largest |X|:            %.1f\n", maxAbs(d, nil))
    fmt.Printf("recursive - direct:     %.1e\n", maxAbs(rec, d))
    fmt.Printf("in place - direct:      %.1e\n", maxAbs(in, d))
    Transform(in, true)
    fmt.Printf("inverse - samples:      %.1e\n", maxAbs(in, x))
    var sx, sX float64
    for j := range x {
        sx += real(x[j]) * real(x[j])
        sX += cmplx.Abs(d[j]) * cmplx.Abs(d[j])
    }
    fmt.Printf("sum |x|^2 = %.6f, sum |X|^2 / N = %.6f\n", sx, sX/float64(n))
    // Output:
    // largest |X|:            80.7
    // recursive - direct:     1.6e-13
    // in place - direct:      1.6e-13
    // inverse - samples:      1.1e-15
    // sum |x|^2 = 1006.130088, sum |X|^2 / N = 1006.130088
}

// maxAbs returns the largest |a[i] - b[i]|, or the largest |a[i]| if b is nil.
func maxAbs(a, b []complex128) float64 {
    m := 0.0
    for i := range a {
        v := a[i]
        if b != nil {
            v -= b[i]
        }
        m = max(m, cmplx.Abs(v))
    }
    return m
}
```

The largest bin is 80.7, and the two fast transforms differ from the direct sum by $1.6 \times 10^{-13}$, a relative error of $2 \times 10^{-15}$. The inverse gets the samples back to $10^{-15}$, and Parseval's identity @eq:fft-parseval holds to all printed digits. The test `TestAgainstDFT` makes the same comparison, with complex samples, for every power of 2 from 1 to 2048, and asks for $10^{-12}$. The error of the FFT grows only as $\log_2 N$, since each number passes through $\log_2 N$ butterflies. For the direct sum, each $X_k$ adds up $N$ terms, so its error tends to be larger.

## How fast?

@fig:fft-cost shows the time of one transform on the writer's computer, against $N$. The direct sum follows $N^2$ and the FFT $N\log_2 N$. From 1024 to 2048 samples the time of the direct sum grows 11 times, not 4, probably because its arrays then stop fitting in the fastest memory of the processor. At $N = 4096$ the direct sum takes 0.26 s and the FFT 0.20 ms, so the direct sum takes 1260 times as long. The count @eq:fft-cost promised 683. The direct sum does worse than its count because its factors $W^{jk \bmod N}$ jump about in memory.

To time it on your own computer, run the benchmarks:

```text
go test -bench . ./F5/fft
```

The numbers will differ from those of @fig:fft-cost, and the jump may come at another $N$, but the FFT should win by a factor of several hundred at $N = 4096$. A phone that records 4096 samples, 85 ms of sound, transforms them in a fraction of a millisecond. That is how a tuner app keeps up with the music.

::: figure fig:fft-cost {fig=f5-10-cost width=0.8}
The time of one transform against the number of samples $N$, on one core of the writer's computer, the fastest of many runs: the direct sum `DFT` (black) and the in-place FFT `Transform` (accent). The thin lines are proportional to $N^2$ and to $N\log_2 N$. At $N = 4096$ the direct sum takes 0.26 s and the FFT 0.20 ms.
:::

::: check chk:fft-fast
1. Write the order of reversed bits for $N = 16$.
2. How many complex products does the radix-2 FFT need for $N = 2^{20}$? How many does the direct sum need?
3. The transform of 2 samples $a$, $b$ is one butterfly. Write $X_0$ and $X_1$.
:::
