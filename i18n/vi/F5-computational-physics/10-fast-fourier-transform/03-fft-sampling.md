---
title: Lấy mẫu và cửa sổ
source: content/F5-computational-physics/10-fast-fourier-transform/03-fft-sampling.md
source_hash: "5d6e32fc"
translator: agent
reviewed_by: ""
---

Phép biến đổi của @sec:fft-dft là chính xác: nó trả lại các mẫu tới sai số làm tròn. Nhưng các mẫu không phải là âm thanh. Giữa hai mẫu, điện thoại không biết gì, và trước mẫu đầu hay sau mẫu cuối nó cũng không biết gì. Mục này hỏi các mẫu có thể cho thấy gì và không thể cho thấy gì. Có hai điều trục trặc, và cả hai đều thấy được trong vài dòng Go. Một hàm sin quá nhanh hiện ra ở sai tần số. Một hàm sin không lấp đầy một số nguyên chu kì thì nhoè ra trên nhiều ô.

## Chồng phổ

Lấy mẫu một hàm sin 7 Hz tám lần mỗi giây. Vì $7 = 8 - 1$,
$$ \sin\left(2\pi\cdot 7\cdot\frac{j}{8}\right) = \sin\left(2\pi j - 2\pi\frac{j}{8}\right) = -\sin\left(2\pi\cdot 1\cdot\frac{j}{8}\right) $$
với mọi số nguyên $j$. Các mẫu của 7 Hz chính là các mẫu của 1 Hz, đổi dấu. Không gì trong danh sách phân biệt được hai hàm, và phép biến đổi đặt hàm sin 7 Hz vào ô của $-1$ Hz. Hàm sin nhanh đã mượn tên của một hàm sin chậm, và hiện tượng này được gọi là *chồng phổ*. `Example_alias` in cả hai danh sách, rồi lấy mẫu một âm đơn 30 kHz ở 48 kHz:

```go file=examples/F5/fft/sampling_test.go region=alias
// Sines of 1 and 7 Hz sampled at 8 Hz, and a tone of 30 kHz sampled at
// 48 kHz.
func Example_alias() {
    fmt.Print("1 Hz:")
    for j := 0; j < 8; j++ {
        t := float64(j) / 8
        fmt.Printf("%6.2f", math.Sin(2*math.Pi*1*t))
    }
    fmt.Println()
    fmt.Print("7 Hz:")
    for j := 0; j < 8; j++ {
        t := float64(j) / 8
        fmt.Printf("%6.2f", clean(math.Sin(2*math.Pi*7*t)))
    }
    fmt.Println()
    n, fs := 4096, 48000.0
    x := make([]float64, n)
    for j := range x {
        x[j] = math.Sin(2 * math.Pi * 30000 * float64(j) / fs)
    }
    X, _ := FFT(x)
    a := Amplitudes(X)
    k := peak(a, 0, len(a))
    fmt.Printf("30000 Hz at 48 kHz: peak at %.0f Hz, amplitude %.3f\n", Freqs(n, fs)[k], a[k])
    // Output:
    // 1 Hz:  0.00  0.71  1.00  0.71  0.00 -0.71 -1.00 -0.71
    // 7 Hz:  0.00 -0.71 -1.00 -0.71  0.00  0.71  1.00  0.71
    // 30000 Hz at 48 kHz: peak at 18000 Hz, amplitude 1.000
}

// peak returns the index of the largest of a[lo:hi].
func peak(a []float64, lo, hi int) int {
    k := lo
    for i := lo; i < hi; i++ {
        if a[i] > a[k] {
            k = i
        }
    }
    return k
}
```

Âm đơn 30 kHz hiện ra ở 18 kHz, với đủ biên độ của nó. Nói chung, một hàm sin tần số $f$ cho cùng các mẫu như một hàm sin tần số $f - m f_\mathrm{s}$, với mọi số nguyên $m$, vì hiệu giữa chúng thêm một số nguyên vòng ở mỗi mẫu. Trong tất cả các tần số đó, phép biến đổi cho thấy tần số nằm giữa $-f_\mathrm{s}/2$ và $f_\mathrm{s}/2$. Vậy một hàm sin thực hiện ra ở
$$ f_\mathrm{alias} = |f - m f_\mathrm{s}| , \qquad m \text{ là số nguyên gần } f/f_\mathrm{s} \text{ nhất} . $$ {#eq:fft-alias}
Với $f = 30$ kHz và $f_\mathrm{s} = 48$ kHz, $m = 1$ và $f_\mathrm{alias} = 18$ kHz. Khi $f$ tăng từ 0, tần số hiện ra tăng theo tới $f_\mathrm{s}/2$, rồi giảm về 0 tại $f_\mathrm{s}$, lại tăng, và cứ thế. Hình (b) của @fig:fft-alias vẽ đường gấp khúc này.

Vậy các mẫu chỉ phân biệt được các tần số dưới một nửa tần số lấy mẫu, $f_\mathrm{s}/2$, gọi là tần số Nyquist. Một âm thanh không có tần số nào trên $f_\mathrm{max}$ cần nhiều hơn $2f_\mathrm{max}$ mẫu mỗi giây; $2f_\mathrm{max}$ là tốc độ Nyquist. Năm 1949, Claude Shannon chứng minh rằng khi đó âm thanh ấy được xác định hoàn toàn bởi các mẫu của nó [@shannon1949]: các mẫu không làm mất phần âm thanh nằm giữa chúng, nếu trong âm thanh không có gì nhanh hơn $f_\mathrm{s}/2$. Tai người nghe tới khoảng 20 kHz, và đó là lí do âm thanh được lấy mẫu ở 44,1 hay 48 kHz. Quy tắc này còn nửa thứ hai. Bất kì âm thanh nào trên $f_\mathrm{s}/2$ đến được bộ chuyển đổi đều gập xuống vùng nghe được, và không chương trình nào gỡ được nó về sau. Vì vậy một máy ghi âm đặt một bộ lọc thông thấp trước bộ chuyển đổi, để bỏ đi phần nằm trên $f_\mathrm{s}/2$ trước khi lấy mẫu.

::: figure fig:fft-alias {fig=f5-10-alias width=1 interactive=fft-alias}
Chồng phổ. (a) Một hàm sin 7 Hz (màu đen) và tám mẫu của nó trong một giây (các chấm). Hàm sin $-1$ Hz (màu nhấn, nét đứt) đi qua đúng các mẫu đó. (b) Tần số mà một phép biến đổi ở $f_\mathrm{s} = 8$ Hz cho thấy, theo tần số của hàm sin, từ @eq:fft-alias. Tới tần số Nyquist 4 Hz, hai tần số trùng nhau; trên đó, tần số hiện ra giảm trở lại. Hình động có các thanh trượt cho tần số và tần số lấy mẫu.
:::

## Rò rỉ phổ

Một âm đơn 440 Hz, lấy mẫu 4096 lần ở 48 kHz, nằm ở ô $440/11{,}719 = 37{,}547$, giữa ô 37 và ô 38. Ô nào nhận nó? `Example_leakage` biến đổi nó, trước hết để nguyên, rồi với một cửa sổ mà mục này sẽ nói đến ở dưới:

```go file=examples/F5/fft/sampling_test.go region=leakage
// A tone of 440 Hz and amplitude 1, 4096 samples at 48 kHz, which puts it
// between the bins 37 and 38, with no window and with the Hann window. The
// window halves the mean of the samples, so its amplitudes are doubled.
func Example_leakage() {
    n, fs := 4096, 48000.0
    w := Hann(n)
    x, y := make([]float64, n), make([]float64, n)
    for j := range x {
        x[j] = math.Sin(2 * math.Pi * 440 * float64(j) / fs)
        y[j] = 2 * w[j] * x[j]
    }
    X, _ := FFT(x)
    Y, _ := FFT(y)
    a, b := Amplitudes(X), Amplitudes(Y)
    f := Freqs(n, fs)
    fmt.Printf("440 Hz is bin %.3f\n", 440/f[1])
    for _, k := range []int{37, 38, 40, 48, 85, 170} {
        fmt.Printf("bin %3d, %7.1f Hz: plain %.1e, Hann %.1e\n", k, f[k], a[k], b[k])
    }
    // Output:
    // 440 Hz is bin 37.547
    // bin  37,   433.6 Hz: plain 5.8e-01, Hann 8.2e-01
    // bin  38,   445.3 Hz: plain 6.9e-01, Hann 8.7e-01
    // bin  40,   468.8 Hz: plain 1.2e-01, Hann 2.6e-02
    // bin  48,   562.5 Hz: plain 2.7e-02, Hann 2.8e-04
    // bin  85,   996.1 Hz: plain 4.2e-03, Hann 2.8e-06
    // bin 170,  1992.2 Hz: plain 9.7e-04, Hann 1.0e-07
}
```

Trước hết hãy nhìn cột "plain". Âm đơn có biên độ 1, nhưng ô lớn nhất chỉ 0,69, và ô 37 chỉ 0,58. Tệ hơn, âm đơn đã rò rỉ sang mọi ô. Ô 85, ở 996 Hz, cách xa hơn 500 Hz, vẫn chứa $4 \times 10^{-3}$, tức $-48$ dB. Bên cạnh một nốt to, một nốt nhỏ cách đó 500 Hz có thể bị che khuất dưới phần rò rỉ này.

Nguyên nhân là chỗ kết thúc của bản ghi. Phép biến đổi coi $N$ mẫu là một chu kì của một âm thanh lặp lại, như @sec:fft-dft đã làm. Một âm đơn có 37,547 chu kì không lặp lại sau $N$ mẫu: mẫu cuối không dẫn về mẫu đầu, và âm thanh lặp lại có một bước nhảy sau mỗi 85 ms. Một bước nhảy cần các hàm sin ở mọi tần số. Với một âm đơn ở ô $\kappa$, biên độ mà ô $k$ cho thấy gần bằng
$$ a_k \approx \frac{|\sin \pi(k - \kappa)|}{\pi\,|k - \kappa|} , $$ {#eq:fft-leak}
như @exr:fft-leak-formula đề nghị bạn suy ra từ cấp số nhân. Khi $\kappa$ là một số nguyên, hàm sin ở tử số bằng 0 ở mọi ô trừ $k = \kappa$, và âm đơn rơi vào một ô, như trong `Example_tone`. Nếu không, phần rò rỉ chỉ giảm như $1/|k - \kappa|$. Tại $k = 38$, @eq:fft-leak cho 0,695, đúng như được in ra.

## Cửa sổ Hann

Cách chữa là bỏ bước nhảy đi. Nhân các mẫu với một *cửa sổ*, một trọng số bằng 1 ở giữa và giảm êm về 0 ở cả hai đầu của chu kỳ, tại $j = 0$ và tại $j = N$, mẫu đầu tiên của lần lặp sau. Khi đó âm thanh lặp lại không có bước nhảy, thậm chí không có cả chỗ gãy. Cửa sổ Hann, mang tên nhà khí tượng học người Áo Julius von Hann, là
$$ w_j = \sin^2\frac{\pi j}{N} = \frac{1}{2}\left(1 - \cos\frac{2\pi j}{N}\right) . $$ {#eq:fft-hann}
Trong mã, nó chỉ là một dòng:

```go file=examples/F5/fft/fft.go region=hann
// Hann returns the n weights w[j] = sin²(πj/n) of the Hann window.
func Hann(n int) []float64 {
    w := make([]float64, n)
    for j := range w {
        s := math.Sin(math.Pi * float64(j) / float64(n))
        w[j] = s * s
    }
    return w
}
```

Cửa sổ có giá trị trung bình $1/2$, nên nó làm mọi biên độ giảm một nửa, và `Example_leakage` nhân với 2 để bù lại. Bây giờ hãy nhìn cột "Hann". Phần rò rỉ ở ô 85 giảm từ $4{,}2 \times 10^{-3}$ xuống $2{,}8 \times 10^{-6}$, và ở ô 170 xuống $10^{-7}$. Với cửa sổ, nó giảm như $1/|k - \kappa|^3$. Ô đỉnh chỉ 0,87 thay vì 0,69. Bù lại, đỉnh rộng hơn: với cửa sổ, một âm đơn chiếm bốn ô thay vì hai, nên hai âm đơn cần cách nhau xa hơn mới được thấy là hai. @fig:fft-leakage cho thấy cả hai phổ. Năm 1978, Fredric Harris đã so sánh hàng chục cửa sổ [@harris1978], và cửa sổ Hann vẫn là lựa chọn thông dụng cho cái nhìn đầu tiên vào một phổ. @fig:fft-opening đã dùng nó.

::: figure fig:fft-leakage {fig=f5-10-leakage width=1}
Rò rỉ phổ. (a) Phổ của một âm đơn 440 Hz biên độ 1, 4096 mẫu ở 48 kHz, theo đêxiben, không có cửa sổ (màu đen) và với cửa sổ Hann (màu nhấn). Âm đơn nằm giữa ô 37 và ô 38. Không có cửa sổ, phần rò rỉ giảm như $1/|k - \kappa|$; có cửa sổ, như $1/|k - \kappa|^3$. (b) Hai âm đơn 440 và 446 Hz với cửa sổ Hann: 4096 mẫu (các chấm đen), cùng các mẫu đó được thêm số 0 tới 65536 (đường đen, nhân với 65536/4096 để nó đi qua các chấm), và 32768 mẫu (màu nhấn). Chỉ bản ghi dài hơn cho thấy hai đỉnh.
:::

## Thêm số 0

Thuật toán nhanh cần $N$ là một luỹ thừa của 2, mà một bản ghi 48000 mẫu thì không phải. Một cách sửa là thêm các số 0 vào cuối cho đủ 65536. Khi đó phép biến đổi có các ô cách nhau $48000/65536 = 0{,}73$ Hz, gần hơn 1 Hz của bản ghi. Các ô gần nhau hơn có cho thấy nhiều hơn không?

`Example_padding` thử điều này với hai âm đơn, 440 và 446 Hz. Nó đếm các đỉnh giữa 400 và 500 Hz, với 4096 mẫu, với cùng 4096 mẫu đó được thêm số 0 tới 65536, và với 32768 mẫu:

```go file=examples/F5/fft/sampling_test.go region=padding
// Tones of 440 and 446 Hz, amplitude 1 each, at 48 kHz: 4096 samples, the
// same 4096 padded with zeros to 65536, and 32768 samples. Each spectrum has
// the Hann window; the peaks counted are the local maxima between 400 and
// 500 Hz above half the largest.
func Example_padding() {
    fs := 48000.0
    run := func(n, pad int) {
        w := Hann(n)
        x := make([]float64, pad)
        for j := 0; j < n; j++ {
            t := float64(j) / fs
            x[j] = w[j] * (math.Sin(2*math.Pi*440*t) + math.Sin(2*math.Pi*446*t))
        }
        X, _ := FFT(x)
        a := Amplitudes(X)
        df := fs / float64(pad)
        lo, hi := int(400/df), int(500/df)
        top := a[peak(a, lo, hi)]
        var at []string
        for k := lo + 1; k < hi; k++ {
            if a[k] > a[k-1] && a[k] >= a[k+1] && a[k] > top/2 {
                at = append(at, fmt.Sprintf("%.1f", float64(k)*df))
            }
        }
        fmt.Printf("%5d samples in %5d: bins %.2f Hz apart, peaks at %v Hz\n", n, pad, df, at)
    }
    run(4096, 4096)
    run(4096, 65536)
    run(32768, 32768)
    // Output:
    // 4096 samples in  4096: bins 11.72 Hz apart, peaks at [445.3] Hz
    //  4096 samples in 65536: bins 0.73 Hz apart, peaks at [443.1] Hz
    // 32768 samples in 32768: bins 1.46 Hz apart, peaks at [439.5 445.3] Hz
}
```

Với 4096 mẫu, tức 0,085 s, các ô cách nhau 11,7 Hz và chỉ có một đỉnh. Thêm số 0 tới 65536 làm các ô cách nhau 0,73 Hz, nhưng vẫn chỉ có một đỉnh, ở 443,1 Hz, chính giữa hai âm đơn. Chỉ bản ghi dài hơn, 0,68 s, tách được chúng, ở 439,5 và 445,3 Hz, cách các tần số thật chưa tới một ô.

Việc thêm số 0 không thêm thông tin nào: các số 0 không nói gì về âm thanh. Phép biến đổi của danh sách đã thêm số 0 vẫn là đường cong trơn như trước, chỉ được lấy mẫu ở nhiều điểm hơn. Nó vẽ hình dạng của một đỉnh trơn hơn, và nó có thể định vị một đỉnh đơn lẻ chính xác hơn giữa các ô. Nhưng độ rộng của mỗi đỉnh vẫn vào khoảng $1/T$, với $T$ là độ dài của chính bản ghi, và gấp đôi như thế với cửa sổ Hann. Để phân biệt hai âm đơn cách nhau $\delta f$, hãy ghi lâu hơn khoảng $2/\delta f$. Với 6 Hz, đó là 0,33 s, lâu hơn 0,085 s của 4096 mẫu. Đó là câu trả lời cho câu hỏi (3) ở đầu chương. Một máy lên dây chỉ đọc các ô sẽ cần một phần ba giây để phân biệt những nốt thấp nhất của đàn guitar với các nốt bên cạnh, dù bản thân phép biến đổi chỉ mất một phần nhỏ của một phần nghìn giây.

::: check chk:fft-sampling
1. Một bánh xe quay 23 vòng mỗi giây và được quay phim ở 24 khung hình mỗi giây. Nó có vẻ quay nhanh đến đâu, và theo chiều nào?
2. Một âm đơn 1000 Hz được lấy mẫu ở 1500 Hz. Nó hiện ra ở tần số nào?
3. Với cửa sổ Hann, bạn phải ghi trong bao lâu để phân biệt hai nốt cách nhau 1 Hz?
:::
