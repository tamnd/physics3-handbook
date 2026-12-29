---
title: Biến đổi Fourier rời rạc
source: content/F5-computational-physics/10-fast-fourier-transform/01-fft-dft.md
source_hash: "f20865e7"
translator: agent
reviewed_by: ""
---

Micrô biến áp suất của không khí thành một hiệu điện thế, và điện thoại đọc hiệu điện thế ấy sau những khoảng thời gian đều nhau. Các số đọc là các *mẫu*. Một chiếc điện thoại lấy $f_\mathrm{s} = 48000$ mẫu mỗi giây; $f_\mathrm{s}$ là *tần số lấy mẫu*. Mẫu $j$ được lấy ở thời điểm $t_j = j/f_\mathrm{s}$, và một bản ghi gồm $N$ mẫu kéo dài $T = N/f_\mathrm{s}$. Mục này hỏi làm sao tìm các hàm sin trong một danh sách như thế.

## Từ chuỗi đến tổng

Chương 14 của Tập F3 đã viết một hàm có chu kì $T$ thành tổng các hàm sin và côsin. Ở dạng phức,
$$ x(t) = \sum_{k=-\infty}^{\infty} c_k\, e^{2\pi i k t/T} , \qquad c_k = \frac{1}{T}\int_0^T x(t)\, e^{-2\pi i k t/T}\,\mathrm{d}t . $$
Số hạng $k$ có tần số $k/T$. Một hàm $x$ thực có $c_{-k} = c_k^*$, trong đó dấu sao chỉ số phức liên hợp, và cặp số hạng $k$ và $-k$ tạo thành một hàm sin thực có tần số $k/T$.

Một bản ghi chỉ cho $x$ tại các mẫu. Hãy coi $N$ mẫu là một chu kì của $x$, và thay tích phân bằng tổng các giá trị tại các mẫu, nhân với bước $1/f_\mathrm{s}$. Vì $t_j/T = j/N$, tích phân trở thành $c_k \approx X_k/N$, với
$$ X_k = \sum_{j=0}^{N-1} x_j\, e^{-2\pi i jk/N} , \qquad k = 0, 1, \dots, N - 1 . $$ {#eq:fft-dft}
Đây là biến đổi Fourier rời rạc. Nó nhận $N$ số $x_j$ và cho $N$ số $X_k$, là các số phức ngay cả khi các $x_j$ là số thực. Trong tổng không còn gì biết đến thời gian nữa. Chỉ còn lại chỉ số $j$ và độ dài $N$.

Tổng này có thể đảo ngược chính xác, không mất gì cả. Công cụ là tổng của một cấp số nhân. Đặt $\omega = e^{2\pi i/N}$, sao cho $\omega^N = 1$. Với một số nguyên $m$,
$$ \sum_{j=0}^{N-1} \omega^{jm} = \begin{cases} N , & m = 0, \pm N, \pm 2N, \dots \\ 0 & \text{trong các trường hợp khác.} \end{cases} $$ {#eq:fft-orthogonal}
Khi $m$ là bội của $N$, mỗi số hạng bằng 1. Nếu không thì $\omega^m \ne 1$, và tổng của cấp số bằng $(1 - \omega^{mN})/(1 - \omega^m) = 0$. $N$ luỹ thừa của $\omega^m$ nằm đều quanh đường tròn đơn vị trên mặt phẳng phức, và chúng triệt tiêu nhau. Bây giờ nhân @eq:fft-dft với $\omega^{lk}$ và lấy tổng theo $k$. Tổng theo $k$ của $\omega^{k(l-j)}$ bằng $N$ khi $j = l$ và bằng 0 với mọi $j$ khác, nên
$$ x_j = \frac{1}{N}\sum_{k=0}^{N-1} X_k\, e^{2\pi i jk/N} . $$ {#eq:fft-idft}
Phép biến đổi ngược chỉ khác phép biến đổi ở dấu của số mũ và thừa số $1/N$. Cùng tính trực giao ấy cho *đẳng thức Parseval*,
$$ \sum_{j=0}^{N-1} |x_j|^2 = \frac{1}{N}\sum_{k=0}^{N-1} |X_k|^2 , $$ {#eq:fft-parseval}
nói rằng năng lượng của các mẫu và năng lượng của phép biến đổi bằng nhau. @exr:fft-parseval-proof đề nghị bạn chứng minh nó.

Trong Go, tổng trực tiếp là hai vòng lặp. $N$ luỹ thừa của $e^{-2\pi i/N}$ được tính một lần, và tích $jk$, lấy theo mod $N$, chọn luỹ thừa mà mỗi số hạng cần:

```go file=examples/F5/fft/fft.go region=dft
// DFT returns the discrete Fourier transform of x by the direct sum,
//
//  X[k] = Σ_j x[j] exp(-2πi jk/N),
//
// in N² complex products. The N powers of exp(-2πi/N) are computed once;
// jk mod N picks the one each product needs.
func DFT(x []complex128) []complex128 {
    return direct(x, -1)
}

// IDFT returns the inverse of DFT, x[j] = (1/N) Σ_k X[k] exp(+2πi jk/N).
func IDFT(X []complex128) []complex128 {
    x := direct(X, 1)
    for j := range x {
        x[j] /= complex(float64(len(x)), 0)
    }
    return x
}

// direct is the sum of DFT with exp(sign 2πi jk/N).
func direct(x []complex128, sign float64) []complex128 {
    n := len(x)
    w := make([]complex128, n)
    for m := range w {
        w[m] = cmplx.Rect(1, sign*2*math.Pi*float64(m)/float64(n))
    }
    out := make([]complex128, n)
    for k := range out {
        var s complex128
        for j, v := range x {
            s += v * w[j*k%n]
        }
        out[k] = s
    }
    return out
}
```

Việc lấy mod $N$ không chỉ để tiết kiệm. Nếu không có nó, góc $2\pi jk/N$ sẽ tăng tới gần $2\pi N$. Một số thực dấu phẩy động cỡ đó mang sai số tuyệt đối gấp khoảng $N$ lần sai số của một số dưới $2\pi$, như @sec:flt-floats đã chỉ ra, và hàm sin sẽ thừa hưởng sai số ấy.

## Các tần số

$X_k$ thuộc về tần số nào? Trong chuỗi, $c_k$ thuộc về $k/T$. Vậy $X_k$ thuộc về
$$ f_k = \frac{k}{T} = \frac{k f_\mathrm{s}}{N} , \qquad \Delta f = \frac{f_\mathrm{s}}{N} = \frac{1}{T} . $$ {#eq:fft-freqs}
Các tần số của phép biến đổi cách nhau $\Delta f$, và mỗi tần số được gọi là một *ô*. Khoảng cách chỉ do độ dài của bản ghi quyết định: một giây mẫu cho các ô cách nhau 1 Hz, dù tần số lấy mẫu là bao nhiêu.

Nhưng danh sách dừng ở $k = N - 1$, và $f_{N-1}$ gần bằng $f_\mathrm{s}$. Một phép biến đổi của 48000 mẫu mỗi giây có thấy được một hàm sin 47999 Hz không? Không. Đặt $k + N$ vào @eq:fft-dft: vì $e^{-2\pi i jN/N} = 1$ với mọi $j$, nên $X_{k+N} = X_k$. Phép biến đổi lặp lại với chu kì $N$, nên $X_{N-k}$ chính là $X_{-k}$, và nó thuộc về tần số $-k f_\mathrm{s}/N$. Nửa trên của danh sách chứa các tần số âm. Với các mẫu thực,
$$ X_{N-k} = X_k^* , $$ {#eq:fft-real}
như bạn thấy khi lấy liên hợp của @eq:fft-dft. Khi đó nửa trên không thêm gì mới: nó là ảnh gương của nửa dưới. Các ô có ý nghĩa chạy từ 0 đến $N/2$, từ 0 Hz đến $f_\mathrm{s}/2$. `Freqs` cho mỗi ô tần số của nó:

```go file=examples/F5/fft/fft.go region=freqs
// Freqs returns the frequency of each bin of a transform of n samples taken
// at the rate fs: k fs/n for k below n/2, and (k - n) fs/n above, so that the
// upper half holds the negative frequencies.
func Freqs(n int, fs float64) []float64 {
    f := make([]float64, n)
    for k := range f {
        if 2*k < n {
            f[k] = float64(k) * fs / float64(n)
        } else {
            f[k] = float64(k-n) * fs / float64(n)
        }
    }
    return f
}
```

Một hàm côsin thực $a\cos(2\pi k_0 j/N)$, với $0 < k_0 < N/2$, bằng $\frac{a}{2}(\omega^{k_0 j} + \omega^{-k_0 j})$. Theo @eq:fft-orthogonal, phép biến đổi của nó bằng $aN/2$ tại $k_0$ và tại $N - k_0$, và bằng không ở những chỗ khác. Vậy biên độ của một hàm sin nằm trên ô $k$ là $2|X_k|/N$. Tại $k = 0$ và $k = N/2$, hai nửa của cặp rơi vào cùng một ô, và biên độ là $|X_k|/N$.

::: example ex:fft-eight (Phép biến đổi của 8 mẫu, tính bằng tay)
Lấy mẫu $x(t) = 1 + 2\cos 2\pi t + \sin 4\pi t$ với $f_\mathrm{s} = 8$ Hz trong 1 s, sao cho $N = 8$ và $\Delta f = 1$ Hz. Tìm $X_0$ đến $X_7$.

Các mẫu tại $t_j = j/8$ là $x_j = 1 + 2\cos(\pi j/4) + \sin(\pi j/2)$:
$$ 3,\; 2 + \sqrt2,\; 1,\; -\sqrt2,\; -1,\; 2 - \sqrt2,\; 1,\; \sqrt2 . $$
Hình (a) của @fig:fft-sines vẽ chúng trên đường cong.

$X_0$ chỉ là tổng, bằng 8. Với $X_2$, các thừa số là $e^{-2\pi i\,2j/8} = (-i)^j$, lần lượt là $1, -i, -1, i$ rồi lặp lại:
$$ X_2 = 3 - (2 + \sqrt2)\,i - 1 - \sqrt2\,i - 1 - (2 - \sqrt2)\,i - 1 + \sqrt2\,i = -4i . $$
Làm như thế cho các ô khác thì dài, và các hàm côsin của từng phần làm nhanh hơn. Hằng số 1 cho $N = 8$ tại $k = 0$. Hàm côsin 1 Hz cho $2 \times 8/2 = 8$ tại $k = 1$ và tại $k = 7$. Hàm sin 2 Hz bằng $(\omega^{2j} - \omega^{-2j})/2i$, nên nó cho $8/2i = -4i$ tại $k = 2$ và $+4i$ tại $k = 6$. Mọi ô khác bằng 0. `Example_eight` tính tổng:

```go file=examples/F5/fft/dft_test.go region=eight
// The transform of 8 samples of 1 + 2 cos(2πj/8) + sin(2π 2j/8): a constant,
// a cosine of one cycle and a sine of two cycles.
func Example_eight() {
    x := make([]complex128, 8)
    for j := range x {
        t := 2 * math.Pi * float64(j) / 8
        x[j] = complex(1+2*math.Cos(t)+math.Sin(2*t), 0)
    }
    X := DFT(x)
    for k, v := range X {
        fmt.Printf("X[%d] = %5.2f %+5.2fi\n", k, clean(real(v)), clean(imag(v)))
    }
    // Output:
    // X[0] =  8.00 +0.00i
    // X[1] =  8.00 +0.00i
    // X[2] =  0.00 -4.00i
    // X[3] =  0.00 +0.00i
    // X[4] =  0.00 +0.00i
    // X[5] =  0.00 +0.00i
    // X[6] =  0.00 +4.00i
    // X[7] =  8.00 +0.00i
}

// clean rounds a number below 1e-12 to zero, so that it prints as 0.00
// and not as -0.00.
func clean(v float64) float64 {
    if math.Abs(v) < 1e-12 {
        return 0
    }
    return v
}
```

Các ô 1 và 7 chứa hàm côsin, ở $+1$ và $-1$ Hz, còn các ô 2 và 6 chứa hàm sin. Các biên độ $2|X_1|/8 = 2$ và $2|X_2|/8 = 1$ đúng là biên độ của từng phần. Một hàm côsin cho $X_k$ thực và một hàm sin cho $X_k$ thuần ảo: pha của $X_k$ cho biết là hàm nào. @eq:fft-real nghiệm đúng: $X_6 = X_2^*$.
:::

::: figure fig:fft-sines {fig=f5-10-sines width=1}
Phép biến đổi của @ex:fft-eight. (a) Hàm $1 + 2\cos 2\pi t + \sin 4\pi t$ trong 1 s và 8 mẫu của nó ở 8 Hz. (b) Phần thực (màu nhấn) và phần ảo (màu đen) của $X_0$ đến $X_7$. Hàm côsin 1 Hz nằm ở các ô 1 và 7, hàm sin 2 Hz ở các ô 2 và 6. Trục dưới cho tần số của mỗi ô: nửa trên của danh sách chứa các tần số âm.
:::

::: example ex:fft-resolution (Các ô của một bản ghi 1 s ở 48 kHz)
Một chiếc điện thoại ghi 1 s tiếng đàn guitar ở 48 kHz. Các ô cách nhau bao xa, và tần số cao nhất mà phép biến đổi cho thấy là bao nhiêu? Thuật toán nhanh của @sec:fft-fast cần $N$ là một luỹ thừa của 2. Điều gì thay đổi nếu bạn chỉ giữ 32768 mẫu đầu, hay 4096 mẫu đầu?

Theo @eq:fft-freqs, $N = 48000$ cho $\Delta f = 48000/48000 = 1$ Hz. Các ô có ý nghĩa chạy tới $N/2 = 24000$, tức $f_\mathrm{s}/2 = 24$ kHz. Với 32768 mẫu, bản ghi kéo dài 0,683 s và các ô cách nhau $48000/32768 = 1{,}465$ Hz. Với 4096 mẫu, nó kéo dài 0,085 s và các ô cách nhau 11,72 Hz. Tần số cao nhất vẫn là 24 kHz trong cả ba trường hợp, vì nó chỉ phụ thuộc vào tần số lấy mẫu. `Example_resolution` cho cùng kết quả:

```go file=examples/F5/fft/dft_test.go region=resolution
// A recording of 1 s at 48 kHz: the spacing of the bins and the highest
// frequency, for the whole second and for the 32768 samples that the radix-2
// transform can take.
func Example_resolution() {
    fs := 48000.0
    for _, n := range []int{48000, 32768, 4096} {
        f := Freqs(n, fs)
        fmt.Printf("N = %5d: %.3f s, df = %6.3f Hz, top %.0f Hz\n",
            n, float64(n)/fs, f[1], f[n/2-1]+f[1])
    }
    // Output:
    // N = 48000: 1.000 s, df =  1.000 Hz, top 24000 Hz
    // N = 32768: 0.683 s, df =  1.465 Hz, top 24000 Hz
    // N =  4096: 0.085 s, df = 11.719 Hz, top 24000 Hz
}
```

Hai nốt cách nhau nửa cung có tần số khác nhau 6 phần trăm: gần 110 Hz, đó là 6,5 Hz. Một phép biến đổi 4096 mẫu, với các ô cách nhau 11,7 Hz, không thể phân biệt những nốt như thế theo từng ô. @sec:fft-sampling sẽ quay lại điều này.
:::

Một hàm sin rơi đúng vào một ô thì chỉ nằm trong ô đó. `Example_tone` lấy mẫu một âm đơn 375 Hz biên độ 0,3 với 4096 mẫu ở 48 kHz. Vì $375 = 32 \times 11{,}71875$, âm đơn này là ô 32:

```go file=examples/F5/fft/dft_test.go region=tone
// A tone of 375 Hz and amplitude 0.3, 4096 samples at 48 kHz: 375 Hz is
// bin 32, so one bin takes all of it.
func Example_tone() {
    n, fs := 4096, 48000.0
    x := make([]float64, n)
    for j := range x {
        x[j] = 0.3 * math.Sin(2*math.Pi*375*float64(j)/fs)
    }
    X, _ := FFT(x)
    a := Amplitudes(X)
    f := Freqs(n, fs)
    for k := 30; k <= 34; k++ {
        fmt.Printf("bin %d, %.3f Hz: %.6f\n", k, f[k], a[k])
    }
    rest := 0.0
    for k := range a {
        if k != 32 {
            rest = max(rest, a[k])
        }
    }
    fmt.Printf("largest of the other bins: %.0e\n", rest)
    // Output:
    // bin 30, 351.562 Hz: 0.000000
    // bin 31, 363.281 Hz: 0.000000
    // bin 32, 375.000 Hz: 0.300000
    // bin 33, 386.719 Hz: 0.000000
    // bin 34, 398.438 Hz: 0.000000
    // largest of the other bins: 5e-16
}
```

Ô 32 chứa 0,300000, và không ô nào khác chứa hơn $5 \times 10^{-16}$, tức sai số làm tròn. Phần lớn các âm đơn không rơi đúng vào một ô, và @sec:fft-sampling chỉ ra điều gì xảy ra với chúng.

::: check chk:fft-dft
1. Tìm phép biến đổi của bốn mẫu $1, 0, 0, 0$, và của $1, 1, 1, 1$.
2. Một bản ghi 2 s ở 44,1 kHz có bao nhiêu mẫu? Khoảng cách giữa các ô của nó là bao nhiêu, và tần số của ô 1000 là bao nhiêu?
3. Với 8 mẫu thực, $X_3 = 2 - 5i$. $X_5$ bằng bao nhiêu?
:::
