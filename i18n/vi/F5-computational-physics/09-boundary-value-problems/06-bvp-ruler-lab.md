---
title: "Thí nghiệm: các âm của một cây thước"
source: content/F5-computational-physics/09-boundary-value-problems/06-bvp-ruler-lab.md
source_hash: "9f6d002f"
translator: agent
reviewed_by: ""
---

@sec:bvp-beam dự đoán rằng âm thứ nhất của một cây thước bị kẹp giảm như $1/L^2$. Bài thí nghiệm này kiểm tra điều đó với một cây thước thép, một cái bàn và micrô của một chiếc điện thoại. Một chỗ kẹp thật không hoàn hảo: mép bàn và bàn tay giữ thước để nó uốn một chút bên trong chỗ kẹp, nên cây thước chuyển động như thể nó dài hơn một chút so với chiều dài bạn đo. Bài thí nghiệm tìm phần chiều dài thêm ấy từ các số đọc. Các số đọc in ở đây là số đọc mô phỏng, không phải số đo. Với cây thước của chính bạn, hãy thay chúng bằng các số đọc của bạn.

::: lab lab:bvp-ruler-tones (Các âm của một cây thước) {kind=home kit=phone}
*Mục tiêu.* Đo âm thứ nhất của một cây thước kẹp trên mép bàn với tám chiều dài tự do từ 5 đến 12 cm. Khớp định luật $f = K/(L + \delta)^2$ của một dầm có độ lệch kẹp $\delta$, và so sánh $K$ với @eq:bvp-beam-f.

*Dụng cụ.* Một cây thước thép dài 30 cm. Một cái bàn có mép chắc và vuông, và một cuốn sách nặng hoặc một cái kẹp nhỏ. Một điện thoại có phyphox [@staacks2018]. Một thước cặp hoặc một panme để đo bề dày của thước, nếu bạn có. Một cây bút chì, và một máy tính có Go.

*Các bước.*

1. Đo bề dày $t$ của thước ở ba chỗ, nếu có thể, và lấy trung bình.
2. Đánh dấu trên thước ở 5, 6, 7, 8, 9, 10, 11 và 12 cm tính từ đầu thước.
3. Đặt thước nằm phẳng trên bàn với vạch 5 cm nằm đúng trên mép bàn. Ấn mạnh phần nằm trên bàn xuống, sát mép bàn, bằng cái kẹp, hoặc bằng cuốn sách và một bàn tay. Tay kia gảy thước, nên hãy cho điện thoại chạy (bước 4) trước khi gảy.
4. Làm trong một căn phòng yên tĩnh. Trong phyphox, mở mục "Audio Autocorrelation", mục này cho tần số của một âm đều, và bắt đầu ghi. Cầm hoặc dựng điện thoại sao cho micrô của nó ở gần đầu tự do, lệch sang một bên 2 đến 5 cm, chứ không ở bên dưới, nơi thước có thể đập vào.
5. Ấn đầu tự do xuống rồi thả ra: nhiều nhất 2 mm với chiều dài từ 5 đến 7 cm, và tới 5 mm với chiều dài từ 8 đến 12 cm. Âm tắt trong khoảng một giây, và phép tự tương quan cần vài chu kì nằm trong cửa sổ của nó, nên hãy đọc tần số ngay, hoặc tạm dừng đồ thị ngay sau khi gảy rồi mới đọc. Mục "Audio Scope" ghi lại chính âm thanh, và bạn có thể đếm các chu kì trên đó. Làm như vậy ba lần, và lấy trung bình. Nếu ba số đọc chênh nhau hơn 2 phần trăm, hãy ấn chỗ kẹp mạnh hơn và làm lại.
6. Kiểm tra từng số đọc. Một dải mỏng phát các âm trầm rất yếu, và micrô của điện thoại thu được rất ít dưới khoảng 100 Hz, nên ở các đoạn dài điện thoại có thể đọc tiếng thước đập vào bàn hoặc mode thứ hai. Một số đọc cao gấp khoảng 6 lần là mode thứ hai. Một số đọc 50 hay 60 Hz vẫn còn khi thước đứng yên là tiếng ù của tủ lạnh, quạt hay đèn gần đó, không phải của thước. Nếu bạn không thu được âm ở 11 và 12 cm, hãy dùng các chiều dài từ 4 đến 10 cm, và ở 4 cm chỉ ấn đầu thước xuống nhiều nhất 1 mm.
7. Lặp lại các bước 3 đến 6 cho các vạch khác.
8. Chạy `TestMyRuler` với các chiều dài và các âm của bạn, như mô tả bên dưới.

::: safety
Giữ mặt bạn tránh xa đầu tự do của thước, và đừng ấn nó xuống quá mức mà bước 5 cho, không bao giờ quá 5 mm: bị ấn quá mức đó, một cây thước thép ngắn sẽ cong luôn, nó có thể bật lại rất mạnh, và các góc của nó sắc. Cố định cái kẹp để nó không thể trượt khỏi bàn, và để điện thoại ngoài đường đi của thước.
:::
:::

## Độ lệch kẹp

Với một chỗ kẹp lí tưởng, @eq:bvp-beam-f cho $f = K/L^2$, nên $fL^2$ phải như nhau với mọi chiều dài. Với các số đọc mô phỏng bên dưới thì không phải vậy: nó tăng từ 6648 Hz cm$^2$ ở 5 cm lên 7286 ở 12 cm. Một cây thước ngắn nhạy hơn với một chỗ kẹp bị lún, vì cùng một phần chiều dài thêm chiếm một phần lớn hơn của nó. Giả sử chỗ kẹp tác dụng như thể nó thêm vào một chiều dài $\delta$. Khi đó
$$ \frac{1}{\sqrt f} = \frac{L + \delta}{\sqrt K} , $$ {#eq:bvp-ruler-line}
một đường thẳng theo $L$, có hệ số góc $1/\sqrt K$, cắt trục ở $L = -\delta$. Một phép khớp bình phương tối thiểu, như ở @sec:lin-least-squares, cho cả hai. `rulerFit` khớp đường thẳng và biến hệ số góc $s$ và tung độ gốc $c$ của nó thành $K = 1/s^2$ và $\delta = c/s$, cùng các sai số chuẩn của chúng tính từ độ phân tán của các điểm quanh đường thẳng:

```go file=examples/F5/eigen/lab_test.go region=rulerfit
// rulerFit fits the line 1/sqrt(f) = (L + delta)/sqrt(K) to the free lengths
// l, in cm, and the tones f, in Hz, by least squares, and returns K in Hz cm²,
// the clamp offset delta in cm, and their standard errors from the scatter
// about the line.
func rulerFit(l, f []float64) (k, delta, dk, ddelta float64) {
    n := float64(len(l))
    var sx, sy, sxx, sxy float64
    for i := range l {
        y := 1 / math.Sqrt(f[i])
        sx, sy, sxx, sxy = sx+l[i], sy+y, sxx+l[i]*l[i], sxy+l[i]*y
    }
    dd := n*sxx - sx*sx
    s := (n*sxy - sx*sy) / dd // the slope 1/sqrt(K)
    c := (sy - s*sx) / n      // the intercept delta/sqrt(K)
    var r2, sl float64
    for i := range l {
        r := 1/math.Sqrt(f[i]) - s*l[i] - c
        r2 += r * r
    }
    sig := math.Sqrt(r2 / (n - 2)) // the scatter of 1/sqrt(f) about the line
    k, delta = 1/(s*s), c/s
    for i := range l {
        sl += (l[i] + delta) * (l[i] + delta)
    }
    // the errors of the slope and the intercept are correlated; for delta
    // = c/s they combine into the sum of (L + delta)²
    dk = 2 * k * sig * math.Sqrt(n/dd) / s
    ddelta = sig / s * math.Sqrt(sl/dd)
    return k, delta, dk, ddelta
}
```

Các sai số của hệ số góc và của tung độ gốc tương quan với nhau, vì cả hai đến từ cùng các điểm. Với $\delta = c/s$, chúng kết hợp thành tổng các $(L + \delta)^2$ trong mã, khoảng cách của các điểm tới chỗ đường thẳng cắt trục.

## Số đọc mô phỏng và phép khớp

`Example_rulerSimulate` tạo ra các số đọc. Nó lấy một cây thước có $K = 7800$ Hz cm$^2$, thấp hơn 2 phần trăm so với 7969 Hz cm$^2$ mà `Example_ruler` cho, như một cây thước mỏng hơn một chút sẽ có, và một chỗ kẹp thêm vào $\delta = 0{,}4$ cm. Mỗi chiều dài được đặt với sai số 0,5 mm, và mỗi âm được đọc với sai số 0,5 phần trăm, cả hai lấy từ một phân bố chuẩn với một hạt giống cố định:

```go file=examples/F5/eigen/lab_test.go region=rulersimulate
// Example_rulerSimulate makes the SIMULATED readings of the lab: a ruler with
// K = 7800 Hz cm² that the clamp lets move as if it were 0.4 cm longer, set
// to free lengths read to 0.5 mm, and its tone read from the phone to
// 0.5 percent.
func Example_rulerSimulate() {
    rng := rand.New(rand.NewPCG(9, 2033))
    const k, delta = 7800.0, 0.4
    fmt.Print("L (cm), f (Hz):")
    for l := 5.0; l <= 12; l++ {
        lt := l + 0.05*rng.NormFloat64()
        f := k / ((lt + delta) * (lt + delta)) * (1 + 0.005*rng.NormFloat64())
        fmt.Printf(" %.0f %.1f,", l, f)
    }
    fmt.Println()
    // Output:
    // L (cm), f (Hz): 5 265.9, 6 189.1, 7 139.6, 8 108.1, 9 89.2, 10 72.2, 11 59.2, 12 50.6,
}
```

`Example_rulerLab` khớp chúng:

```go file=examples/F5/eigen/lab_test.go region=rulerlab
// Example_rulerLab fits the SIMULATED readings of Example_rulerSimulate. The
// product f L² would be K for an ideal clamp; it creeps up with L because the
// clamp adds delta to every length. From K the thickness of the ruler
// follows, with the E and rho of stainless steel and b1 = 1.8751.
func Example_rulerLab() {
    l := []float64{5, 6, 7, 8, 9, 10, 11, 12}                          // cm
    f := []float64{265.9, 189.1, 139.6, 108.1, 89.2, 72.2, 59.2, 50.6} // Hz
    fmt.Print("f L^2 (Hz cm^2):")
    for i := range l {
        fmt.Printf(" %.0f", f[i]*l[i]*l[i])
    }
    fmt.Println()
    k, delta, dk, dd := rulerFit(l, f)
    fmt.Printf("K = %.0f +- %.0f Hz cm^2, delta = %.2f +- %.2f cm\n", k, dk, delta, dd)
    const e, rho, b1 = 193e9, 7930.0, 1.8751040687
    t := k * 1e-4 * 2 * math.Pi / (b1 * b1 * math.Sqrt(e/(12*rho)))
    fmt.Printf("thickness from K: %.3f mm\n", 1000*t)
    fmt.Printf("predicted at 20 cm: %.1f Hz\n", k/((20+delta)*(20+delta)))
    // Output:
    // f L^2 (Hz cm^2): 6648 6808 6840 6918 7225 7220 7163 7286
    // K = 7820 +- 126 Hz cm^2, delta = 0.44 +- 0.07 cm
    // thickness from K: 0.981 mm
    // predicted at 20 cm: 18.7 Hz
}
```

Phép khớp cho $K = 7820 \pm 126$ Hz cm$^2$ và $\delta = 0{,}44 \pm 0{,}07$ cm, cách các giá trị mà phép mô phỏng đã dùng chưa tới một sai số chuẩn. Các điểm phân tán quanh đường thẳng khoảng 1 phần trăm theo $f$. Đúng như ta chờ đợi từ các sai số ấy. Một sai số 0,5 mm trên một chiều dài từ 5 đến 12 cm làm dịch âm từ 1,9 đến 0,8 phần trăm, vì $f$ tỉ lệ nghịch với bình phương chiều dài. Một phép khớp buộc $\delta = 0$ cho $K = 7113$ Hz cm$^2$, thấp hơn 9 phần trăm, và đường thẳng của nó lệch khỏi âm ở 5 cm tới 7 phần trăm, vượt xa các sai số. Vậy độ lệch kẹp là cần thiết, và các số đọc đo được nó.

::: figure fig:bvp-lab {fig=f5-09-lab width=1}
Các âm của một cây thước. (a) Cây thước trên mép bàn, được ấn xuống sát mép, với chiều dài tự do $L$. Chỗ kẹp để thước uốn một chút bên trong nó, như thể thước dài hơn $\delta$. Hình không theo tỉ lệ: $\delta$ được vẽ lớn hơn thực tế rất nhiều. (b) $fL^2$ theo $L$ với các số đọc mô phỏng (chấm). Với một chỗ kẹp lí tưởng, nó sẽ như nhau ở mọi chiều dài. Phép khớp với $\delta = 0$ cho hằng số 7113 Hz cm$^2$ (nét đứt), nằm trên các số đọc ở các đoạn ngắn và dưới chúng ở các đoạn dài. Phép khớp @eq:bvp-ruler-line, với $\delta = 0{,}44$ cm, cho $fL^2 = KL^2/(L + \delta)^2$ (màu nhấn), bám theo xu hướng ấy.
:::

Từ $K$, @eq:bvp-beam-f cho bề dày của thước, nếu thép của nó có $E$ và $\rho$ như trong ví dụ: 0,98 mm. Một thước cặp kiểm tra được điều đó. Nếu bề dày đo được là, chẳng hạn, 0,95 mm, công thức cho $K = 7571$ Hz cm$^2$, thấp hơn phép khớp 3 phần trăm. Khi đó $E$ của loại thép này sẽ cao hơn 193 GPa 7 phần trăm, hoặc $b_1$, cây thước hay chỗ kẹp không đúng như mô hình giả định. Bài thí nghiệm kiểm tra tốt định luật $1/L^2$, còn hằng số thì chỉ tốt bằng mức $E$, $\rho$ và $t$ được biết.

## Số đọc của chính bạn

`TestMyRuler` khớp các số đọc của bạn và in ra, với mỗi chiều dài, âm của bạn nằm cách đường thẳng bao xa:

```go file=examples/F5/eigen/lab_test.go region=myruler
// TestMyRuler fits your own readings of lab:bvp-ruler-tones. Run it from the
// folder examples as
//
//  RULER_L="5 6 7 8 9 10 11 12" RULER_F="265.9 189.1 139.6 108.1 89.2 72.2 59.2 50.6" \
//      go test ./F5/eigen -run TestMyRuler -v
//
// RULER_L holds the free lengths in cm and RULER_F the tones in Hz, in the
// same order; at least three of each. RULER_T, the thickness of the ruler in
// mm, may be added to compare K with the formula for stainless steel. Without
// RULER_L the test is skipped.
func TestMyRuler(t *testing.T) {
    if os.Getenv("RULER_L") == "" {
        t.Skip("set RULER_L and RULER_F to your readings")
    }
    nums := func(name string) []float64 {
        var x []float64
        for _, s := range strings.Fields(os.Getenv(name)) {
            v, err := strconv.ParseFloat(s, 64)
            if err != nil || v <= 0 {
                t.Fatalf("%s: %q is not a positive number", name, s)
            }
            x = append(x, v)
        }
        return x
    }
    l, f := nums("RULER_L"), nums("RULER_F")
    if len(l) != len(f) || len(l) < 3 {
        t.Fatalf("RULER_L and RULER_F must hold the same number of readings, at least 3; they hold %d and %d",
            len(l), len(f))
    }
    k, delta, dk, dd := rulerFit(l, f)
    var b strings.Builder
    fmt.Fprintf(&b, "K = %.0f +- %.0f Hz cm^2, delta = %.2f +- %.2f cm\n", k, dk, delta, dd)
    for i := range l {
        fit := k / ((l[i] + delta) * (l[i] + delta))
        fmt.Fprintf(&b, "L = %5.1f cm: f = %7.1f Hz, line %7.1f Hz (%+.1f percent)\n", l[i], f[i], fit,
            100*(f[i]/fit-1))
    }
    if os.Getenv("RULER_T") != "" {
        th := nums("RULER_T")[0] * 1e-3
        const e, rho, b1 = 193e9, 7930.0, 1.8751040687
        kt := b1 * b1 / (2 * math.Pi) * th * math.Sqrt(e/(12*rho)) * 1e4
        fmt.Fprintf(&b, "formula for steel %.2f mm thick: K = %.0f Hz cm^2\n", 1000*th, kt)
    }
    t.Log("\n" + b.String())
}
```

## Bài thí nghiệm cho thấy gì

Dầm của @sec:bvp-beam dự đoán dạng của định luật, $1/L^2$, còn chương trình bắn dự đoán hằng số của nó. Một chỗ kẹp thật thêm vào một chiều dài $\delta$ mà không công thức nào cho, và một phép khớp với các số đọc ở nhiều chiều dài tìm ra nó, ở đây là vài milimét. Âm thứ hai là một phép thử nữa: ở 12 cm tần số của nó phải gấp 6,27 lần tần số của âm thứ nhất, gần 320 Hz. Mục "Audio Spectrum" trong phyphox cho thấy nó như một đỉnh thứ hai, yếu hơn, nếu cú gảy kích thích được nó.
