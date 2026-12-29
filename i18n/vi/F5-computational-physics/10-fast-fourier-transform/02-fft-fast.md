---
title: Thuật toán nhanh
source: content/F5-computational-physics/10-fast-fourier-transform/02-fft-fast.md
source_hash: "5c9970b0"
translator: agent
reviewed_by: ""
---

Tổng trực tiếp @eq:fft-dft tốn $N$ phép nhân phức cho mỗi ô trong $N$ ô, tổng cộng $N^2$. Với một triệu mẫu, đó là $10^{12}$ phép nhân, mà một máy tính xách tay cần nhiều giờ. Biến đổi Fourier nhanh, FFT, cho cùng các con số ấy trong khoảng $\frac12 N\log_2 N$ phép nhân, $10^7$ với một triệu mẫu. Mục này dựng nó từ một ý tưởng duy nhất.

## Mẫu chẵn và mẫu lẻ

Cho $N$ chẵn, và viết $W = e^{-2\pi i/N}$, sao cho thừa số của @eq:fft-dft là $W^{jk}$. Tách tổng thành các mẫu có chỉ số chẵn, $j = 2m$, và các mẫu có chỉ số lẻ, $j = 2m + 1$:
$$ X_k = \sum_{m=0}^{N/2-1} x_{2m}\, W^{2mk} + W^k \sum_{m=0}^{N/2-1} x_{2m+1}\, W^{2mk} . $$
Mà $W^2 = e^{-2\pi i/(N/2)}$, chính là thừa số của một phép biến đổi độ dài $N/2$. Vậy mỗi tổng trong hai tổng tự nó là một biến đổi Fourier rời rạc, của $N/2$ mẫu chẵn và của $N/2$ mẫu lẻ. Gọi chúng là $E_k$ và $O_k$. Cả hai lặp lại với chu kì $N/2$, và $W^{k + N/2} = -W^k$. Vậy với $k = 0, \dots, N/2 - 1$,
$$ X_k = E_k + W^k O_k , \qquad X_{k+N/2} = E_k - W^k O_k . $$ {#eq:fft-butterfly}
Một phép nhân $W^k O_k$ phục vụ hai ô. Cặp phương trình này được gọi là một *phép bướm*, theo hình dạng của nó khi được vẽ như trong @fig:fft-butterfly. Số $W^k$ là một *thừa số xoay*.

Vậy một phép biến đổi $N$ mẫu là hai phép biến đổi $N/2$ mẫu cộng với $N/2$ phép bướm. Nếu $N/2$ lại chẵn, mỗi nửa được tách theo cùng cách, và nếu $N$ là một luỹ thừa của 2 thì việc tách tiếp tục xuống tới các phép biến đổi một mẫu, chính là bản thân mẫu đó. Đó là FFT cơ số 2. `Recursive` viết nó đúng như cách đọc:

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

Hãy đếm các phép nhân. Gọi $P(N)$ là số phép nhân phức cho $N$ mẫu. Các phép bướm tốn $N/2$, nên $P(N) = 2P(N/2) + N/2$, với $P(1) = 0$. Với $N = 2^n$, điều đó cho
$$ P(N) = \frac{N}{2}\log_2 N , $$ {#eq:fft-cost}
như bạn có thể kiểm tra bằng cách thay vào: $2 \cdot \frac{N}{4}(n - 1) + \frac{N}{2} = \frac{N}{2}n$. Mỗi tầng trong $\log_2 N$ tầng của việc tách tốn $N/2$ phép nhân. Với $N = 4096$, đó là 24576 phép nhân so với $1{,}7 \times 10^7$ của tổng trực tiếp; tổng trực tiếp cần gấp 683 lần.

## Các phép bướm tại chỗ

`Recursive` tạo các slice mới ở mỗi tầng, việc này tốn bộ nhớ và thời gian. Hãy theo dõi việc tách với $N = 8$. Tầng thứ nhất đưa các mẫu $0, 2, 4, 6$ vào một nửa và $1, 3, 5, 7$ vào nửa kia. Tầng tiếp theo lại tách mỗi nửa, thành $0, 4$ và $2, 6$, rồi $1, 5$ và $3, 7$. Ở tầng dưới cùng, các mẫu đứng theo thứ tự
$$ 0,\; 4,\; 2,\; 6,\; 1,\; 5,\; 3,\; 7 . $$
Trong hệ nhị phân, 1 là 001 và đứng ở vị trí 4, tức 100. Mẫu 3 là 011 và đứng ở vị trí 6, tức 110. Mỗi mẫu đứng ở vị trí có các chữ số nhị phân là chữ số của chính nó, đọc ngược lại. Đây là thứ tự *bit đảo ngược*. Các mẫu chẵn đứng trước vì bit cuối, bit phân biệt chẵn với lẻ, đã trở thành bit đầu.

Vậy một chương trình có thể xếp các mẫu theo thứ tự đảo ngược một lần, rồi làm các phép bướm của @fig:fft-butterfly từng tầng một, trong cùng một mảng. Tầng 1 ghép các mẫu kề nhau thành các phép biến đổi 2 mẫu, tầng 2 ghép chúng thành các phép biến đổi 4 mẫu, và cứ thế. Mỗi phép bướm đọc hai số và ghi hai số, trở lại đúng những vị trí đó. `Transform` làm việc này, và làm cả phép biến đổi ngược, mà theo @eq:fft-idft chỉ đổi dấu của góc và chia cho $N$:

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

Vòng lặp đảo bit cộng 1 vào $j$ theo cách một đứa trẻ cộng 1 vào một số viết ngược: nó nhớ từ bit trên cùng xuống. Ba vòng lặp của các phép bướm chạy theo cỡ của các phép biến đổi đang tạo, theo thừa số xoay bên trong chúng, và theo các phép biến đổi có cỡ đó, sao cho mỗi thừa số xoay chỉ được tính một lần ở mỗi tầng. `FFT` chép các mẫu thực vào các số phức và gọi `Transform`, còn `Amplitudes` biến nửa dưới của kết quả thành biên độ của các hàm sin:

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
FFT tại chỗ của 8 mẫu. Các mẫu đi vào bên trái theo thứ tự bit đảo ngược, và phép biến đổi đi ra bên phải theo thứ tự tự nhiên. Mỗi tầng làm bốn phép bướm @eq:fft-butterfly: đầu ra trên là tổng $a + Wb$ và đầu ra dưới là hiệu $a - Wb$, với thừa số xoay $W^k$ ở đầu vào dưới. Tầng $s$ tạo các phép biến đổi $2^s$ mẫu, với các thừa số $e^{-2\pi i k/2^s}$, ở đây được viết thành các luỹ thừa của $W = e^{-2\pi i/8}$.
:::

## Nó có đúng không?

Một chương trình nhanh mà cho số sai thì tệ hơn một chương trình chậm, nên hãy kiểm tra nó. Tổng trực tiếp chậm nhưng đơn giản, và FFT phải khớp với nó tới sai số làm tròn. `Example_compare` tạo 1024 mẫu ngẫu nhiên và biến đổi chúng theo ba cách:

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

Ô lớn nhất là 80,7, và hai phép biến đổi nhanh khác tổng trực tiếp $1{,}6 \times 10^{-13}$, một sai số tương đối $2 \times 10^{-15}$. Phép biến đổi ngược trả lại các mẫu tới $10^{-15}$, và đẳng thức Parseval @eq:fft-parseval đúng tới mọi chữ số được in. Phép thử `TestAgainstDFT` làm cùng phép so sánh, với các mẫu phức, cho mọi luỹ thừa của 2 từ 1 đến 2048, và đòi sai số dưới $10^{-12}$. Sai số của FFT chỉ tăng như $\log_2 N$, vì mỗi số đi qua $\log_2 N$ phép bướm. Với tổng trực tiếp, mỗi $X_k$ cộng $N$ số hạng, nên sai số của nó thường lớn hơn.

## Nhanh đến đâu?

@fig:fft-cost cho thấy thời gian của một phép biến đổi trên máy tính của người viết, theo $N$. Tổng trực tiếp đi theo $N^2$ và FFT theo $N\log_2 N$. Từ 1024 đến 2048 mẫu, thời gian của tổng trực tiếp tăng 11 lần, không phải 4, có lẽ vì khi đó các mảng của nó không còn vừa trong bộ nhớ nhanh nhất của bộ xử lí. Với $N = 4096$, tổng trực tiếp mất 0,26 s và FFT mất 0,20 ms, tức tổng trực tiếp mất gấp 1260 lần. Phép đếm @eq:fft-cost hứa hẹn 683. Tổng trực tiếp làm kém hơn phép đếm của nó vì các thừa số $W^{jk \bmod N}$ của nó nhảy lung tung trong bộ nhớ.

Để đo thời gian trên máy tính của bạn, hãy chạy các phép đo hiệu năng:

```text
go test -bench . ./F5/fft
```

Các con số sẽ khác những con số của @fig:fft-cost, và bước nhảy có thể đến ở một $N$ khác, nhưng FFT hẳn vẫn nhanh hơn vài trăm lần ở $N = 4096$. Một chiếc điện thoại ghi 4096 mẫu, tức 85 ms âm thanh, biến đổi chúng trong một phần nhỏ của một phần nghìn giây. Đó là cách một ứng dụng lên dây đàn theo kịp tiếng nhạc.

::: figure fig:fft-cost {fig=f5-10-cost width=0.8}
Thời gian của một phép biến đổi theo số mẫu $N$, trên một lõi của máy tính của người viết, lấy lần chạy nhanh nhất trong nhiều lần: tổng trực tiếp `DFT` (màu đen) và FFT tại chỗ `Transform` (màu nhấn). Các đường mảnh tỉ lệ với $N^2$ và với $N\log_2 N$. Với $N = 4096$, tổng trực tiếp mất 0,26 s và FFT mất 0,20 ms.
:::

::: check chk:fft-fast
1. Viết thứ tự bit đảo ngược với $N = 16$.
2. FFT cơ số 2 cần bao nhiêu phép nhân phức với $N = 2^{20}$? Tổng trực tiếp cần bao nhiêu?
3. Phép biến đổi của 2 mẫu $a$, $b$ là một phép bướm. Viết $X_0$ và $X_1$.
:::
