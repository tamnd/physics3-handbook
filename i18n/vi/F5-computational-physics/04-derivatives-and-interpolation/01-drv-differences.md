---
title: Thương sai phân
source: content/F5-computational-physics/04-derivatives-and-interpolation/01-drv-differences.md
source_hash: "0a17d2f1"
translator: agent
reviewed_by: ""
---

Đạo hàm của $f$ tại $x$ là một giới hạn,

$$ f'(x) = \lim_{h \to 0} \frac{f(x + h) - f(x)}{h}. $$ {#eq:drv-limit}

Máy tính không lấy được giới hạn. Nó tính được thương ứng với một giá trị $h$ nhỏ, và câu hỏi là giá trị đó cách giới hạn bao xa. Mục này trả lời câu hỏi đó cho ba thương, bằng định lí Taylor.

## Ba thương sai phân

Thương trong @eq:drv-limit với một bước cố định $h > 0$ là *sai phân tiến*,

$$ D_+ f(x) = \frac{f(x + h) - f(x)}{h}. $$ {#eq:drv-forward}

Nó dùng điểm $x$ và một điểm ở phía trước. *Sai phân lùi* dùng một điểm ở phía sau,

$$ D_- f(x) = \frac{f(x) - f(x - h)}{h}. $$ {#eq:drv-backward}

*Sai phân trung tâm* dùng mỗi bên một điểm và bỏ qua chính điểm $x$,

$$ D_0 f(x) = \frac{f(x + h) - f(x - h)}{2h}. $$ {#eq:drv-central}

Mỗi thương là hệ số góc của một cát tuyến, tức một đường thẳng đi qua hai điểm của đường cong. @fig:drv-secants vẽ ba cát tuyến của $f = \sin$ tại $x = 1$ với bước lớn $h = 0{,}7$. Tiếp tuyến có hệ số góc $\cos 1 = 0{,}540$. Cát tuyến tiến có hệ số góc 0,215, cát tuyến lùi có hệ số góc 0,780. Cát tuyến trung tâm có hệ số góc 0,497, gần nhất trong ba cát tuyến.

::: figure fig:drv-secants {fig=f5-04-secants width=1}
Ba thương sai phân của $f = \sin$ tại $x = 1$ với bước $h = 0{,}7$, vẽ thành các cát tuyến. Tiếp tuyến tại $x$ có hệ số góc $\cos 1 = 0{,}540$. Cát tuyến tiến qua $x$ và $x + h$ có hệ số góc 0,215, cát tuyến lùi qua $x - h$ và $x$ có hệ số góc 0,780. Cát tuyến trung tâm qua $x - h$ và $x + h$ có hệ số góc 0,497. Nó gần như song song với tiếp tuyến, dù không đi qua tiếp điểm.
:::

Gần $x = 1$, đường cong uốn xuống. Vì vậy cát tuyến tiến thoải hơn tiếp tuyến, còn cát tuyến lùi dốc hơn. Sai số của chúng trái dấu nhau, và khi lấy trung bình thì chúng gần như triệt tiêu. Trung bình của hai thương đúng bằng sai phân trung tâm, vì $(D_+ f + D_- f)/2 = (f(x + h) - f(x - h))/(2h)$.

## Sai số suy từ định lí Taylor

Định lí Taylor với phần dư Lagrange (math3:N1) cho sai số của mỗi thương. Giả sử $f''$ liên tục trên $[x; x + h]$. Khi đó

$$ f(x + h) = f(x) + h f'(x) + \frac{h^2}{2} f''(\xi) $$

với một $\xi$ nào đó nằm giữa $x$ và $x + h$. Trừ $f(x)$ ở cả hai vế rồi chia cho $h$. Vế trái trở thành $D_+ f(x)$, nên

$$ D_+ f(x) - f'(x) = \frac{h}{2} f''(\xi). $$ {#eq:drv-forward-error}

Khi $h$ nhỏ, sai số của sai phân tiến tỉ lệ với $h$. Giảm $h$ đi một nửa thì sai số giảm một nửa. Khi $h \to 0$, $\xi$ dần tới $x$, và sai số dần tới $h f''(x)/2$. Với hàm sin tại 1, $f''(1) = -\sin 1 = -0{,}841$. Vậy với $h = 0{,}1$, sai số phải gần $-0{,}0421$. Sai phân lùi có cùng sai số nhưng trái dấu, $-h f''(\xi')/2$, với một $\xi'$ nào đó trong $[x - h; x]$.

Với sai phân trung tâm, ta khai triển ở cả hai điểm tới cấp ba. Giả sử $f'''$ liên tục trên $[x - h; x + h]$. Khi đó

$$ f(x \pm h) = f(x) \pm h f'(x) + \frac{h^2}{2} f''(x) \pm \frac{h^3}{6} f'''(\xi_\pm), $$

với $\xi_+$ trong $[x; x + h]$ và $\xi_-$ trong $[x - h; x]$. Lấy khai triển của $f(x + h)$ trừ đi khai triển của $f(x - h)$. Các số hạng chứa $f(x)$ và chứa $h^2$ triệt tiêu, và

$$ f(x + h) - f(x - h) = 2h f'(x) + \frac{h^3}{6}\bigl(f'''(\xi_+) + f'''(\xi_-)\bigr). $$

Trung bình của $f'''(\xi_+)$ và $f'''(\xi_-)$ nằm giữa hai giá trị đó. Theo định lí giá trị trung gian, nó bằng $f'''(\xi)$ với một $\xi$ nào đó trong $[x - h; x + h]$. Chia cho $2h$:

$$ D_0 f(x) - f'(x) = \frac{h^2}{6} f'''(\xi). $$ {#eq:drv-central-error}

Các số hạng chứa $h^2$ triệt tiêu vì hai điểm nằm đối xứng qua $x$. Do đó sai số của sai phân trung tâm tỉ lệ với $h^2$, và giảm $h$ đi một nửa thì sai số nhỏ đi bốn lần.

Một phương pháp có sai số biến thiên như $C h^p$ khi $h$ nhỏ thì có *bậc* $p$. Sai phân tiến và sai phân lùi có bậc 1, sai phân trung tâm có bậc 2. Bậc cho biết sai số giảm nhanh đến đâu khi $h$ nhỏ dần. Nó không cho biết sai số lớn bao nhiêu ở một $h$ cho trước, vì điều đó còn phụ thuộc vào $C$.

Bậc chỉ đúng khi $f$ có các đạo hàm mà khai triển đã dùng. Xét $f(x) = x\lvert x \rvert$ tại $x = 0$, nơi $f'(0) = 0$. Đạo hàm cấp hai của nó nhảy từ $-2$ lên 2 tại 0, và $f'''(0)$ không tồn tại. Sai phân trung tâm cho $(h^2 - (-h^2))/(2h) = h$. Sai số của nó là $h$, tức bậc 1, không phải bậc 2.

## Hàm sin tại 1

Trong Go, ba thương được viết như sau:

```go file=examples/F5/diff/diff.go region=diffs
// Forward returns the forward difference (f(x+h) - f(x))/h, an estimate of f'(x)
// whose error is of order h. It divides by the step between the two floats
// that it uses, which can differ a little from h.
func Forward(f func(float64) float64, x, h float64) float64 {
    xp := x + h
    return (f(xp) - f(x)) / (xp - x)
}

// Backward returns the backward difference (f(x) - f(x-h))/h, with an error of
// order h.
func Backward(f func(float64) float64, x, h float64) float64 {
    xm := x - h
    return (f(x) - f(xm)) / (x - xm)
}

// Central returns the central difference (f(x+h) - f(x-h))/(2h), with an error
// of order h².
func Central(f func(float64) float64, x, h float64) float64 {
    xp, xm := x+h, x-h
    return (f(xp) - f(xm)) / (xp - xm)
}
```

Mỗi hàm chia cho khoảng cách giữa hai số dấu phẩy động mà nó đã dùng, chứ không chia cho $h$. @sec:drv-best-step giải thích vì sao. Phép thử tính sai phân tiến và sai phân trung tâm của hàm sin tại 1, với $h$ từ $10^{-1}$ xuống tới $10^{-12}$. Nó in ra sai số của mỗi sai phân, tức giá trị tính được trừ đi $\cos 1$:

```go file=examples/F5/diff/diff_test.go region=sinexample
func ExampleCentral() {
    d := math.Cos(1) // the exact derivative of sin at 1
    fmt.Println("h       forward     central")
    for k := 1; k <= 12; k++ {
        h := math.Pow(10, -float64(k))
        ef := Forward(math.Sin, 1, h) - d
        ec := Central(math.Sin, 1, h) - d
        fmt.Printf("1e-%02d  %+.2e  %+.2e\n", k, ef, ec)
    }
    // Output:
    // h       forward     central
    // 1e-01  -4.29e-02  -9.00e-04
    // 1e-02  -4.22e-03  -9.00e-06
    // 1e-03  -4.21e-04  -9.01e-08
    // 1e-04  -4.21e-05  -9.00e-10
    // 1e-05  -4.21e-06  -1.17e-11
    // 1e-06  -4.21e-07  +4.22e-11
    // 1e-07  -4.21e-08  -2.10e-10
    // 1e-08  -1.08e-08  +2.87e-09
    // 1e-09  -1.03e-07  -7.32e-08
    // 1e-10  -1.03e-07  -1.03e-07
    // 1e-11  -1.21e-06  -1.21e-06
    // 1e-12  -1.16e-04  -3.03e-05
}
```

Các hàng trên cùng khớp với lí thuyết. Ở $h = 0{,}1$, sai số tiến là $-0{,}0429$, gần với giá trị dự đoán $-0{,}0421$. Số hạng tiếp theo của chuỗi, $h^2 f'''(1)/6 = -0{,}0009$, bù phần lớn khoảng chênh đó. Cho tới $h = 10^{-7}$, sai số tiến ở mỗi hàng nhỏ đi khoảng 10 lần. Sai số trung tâm ở $h = 0{,}1$ là $-9{,}00 \times 10^{-4}$, và @eq:drv-central-error dự đoán $-h^2\cos 1/6 = -9{,}005 \times 10^{-4}$. Cho tới $h = 10^{-4}$, sai số đó ở mỗi hàng nhỏ đi 100 lần.

Sau đó quy luật bị phá vỡ. Sai số trung tâm ở $h = 10^{-6}$ lớn hơn ở $10^{-5}$, và dấu của nó sai. Sai số tiến chỉ giảm cho tới $h = 10^{-8}$. Dưới mức đó, cả hai sai số có xu hướng tăng khi $h$ nhỏ đi. Các hàng này là chủ đề của @sec:drv-best-step.

## Sai phân cấp hai

Gia tốc là một đạo hàm cấp hai. Để ước lượng nó, ta cộng các khai triển của $f(x + h)$ và $f(x - h)$, lần này tới cấp bốn. Giả sử $f''''$ liên tục trên $[x - h; x + h]$. Các số hạng bậc lẻ triệt tiêu, và như trước, hai phần dư gộp lại thành một giá trị $f''''(\xi)$:

$$ f(x + h) + f(x - h) = 2f(x) + h^2 f''(x) + \frac{h^4}{12} f''''(\xi). $$

Trừ đi $2f(x)$ rồi chia cho $h^2$. Kết quả là *sai phân trung tâm cấp hai* và sai số của nó,

$$ D^2 f(x) = \frac{f(x + h) - 2f(x) + f(x - h)}{h^2} = f''(x) + \frac{h^2}{12} f''''(\xi). $$ {#eq:drv-second}

Nó có bậc 2. Nó cũng là hiệu của hai sai phân cấp một, $D^2 f = (D_+ f - D_- f)/h$. Trong Go:

```go file=examples/F5/diff/diff.go region=second
// Second returns the central second difference (f(x+h) - 2f(x) + f(x-h))/h²,
// an estimate of the second derivative with an error of order h².
func Second(f func(float64) float64, x, h float64) float64 {
    return (f(x+h) - 2*f(x) + f(x-h)) / (h * h)
}
```

Với hàm sin tại 1, giá trị đúng là $-\sin 1$. Phép thử in ra sai số ứng với sáu bước:

```go file=examples/F5/diff/diff_test.go region=secondexample
func ExampleSecond() {
    for k := 1; k <= 6; k++ {
        h := math.Pow(10, -float64(k))
        fmt.Printf("1e-%d  %+.2e\n", k, Second(math.Sin, 1, h)+math.Sin(1))
    }
    // Output:
    // 1e-1  +7.01e-04
    // 1e-2  +7.01e-06
    // 1e-3  +7.01e-08
    // 1e-4  +3.03e-09
    // 1e-5  +7.58e-07
    // 1e-6  -7.81e-05
}
```

Ở $h = 0{,}1$, sai số là $+7{,}01 \times 10^{-4}$, đúng như $h^2\sin 1/12$ dự đoán. Cho tới $h = 10^{-3}$, nó giảm 100 lần sau mỗi hàng. Ở $10^{-4}$, nó là $3{,}03 \times 10^{-9}$, khoảng bốn lần giá trị dự đoán $7{,}0 \times 10^{-10}$. Ở $10^{-6}$, nó đã tăng tới $-7{,}81 \times 10^{-5}$. Sai phân cấp hai hỏng ở một bước lớn hơn so với sai phân cấp một, vì nó chia cho $h^2$.

## Vận động viên ở mốc 50 m

Số liệu ở phần mở đầu cho thời điểm $t$ tại mỗi mốc $x$, nên nó cho $t(x)$ chứ không phải $x(t)$. Đạo hàm $\mathrm{d}t/\mathrm{d}x$ của nó là thời gian chạy mỗi mét, và tốc độ là $v = 1/(\mathrm{d}t/\mathrm{d}x)$. Hệ thức đó đúng ở mọi chỗ có $v > 0$, điều luôn đúng khi vận động viên đã rời bàn đạp. Với bước $h = 10$ m, ba thương tại mốc 50 m cho

$$ \begin{aligned} D_+ t &= \frac{6.29 - 5.47}{10}\ \mathrm{s/m} = 0.0820\ \mathrm{s/m}, \\ D_- t &= \frac{5.47 - 4.64}{10}\ \mathrm{s/m} = 0.0830\ \mathrm{s/m}, \\ D_0 t &= \frac{6.29 - 4.64}{20}\ \mathrm{s/m} = 0.0825\ \mathrm{s/m}. \end{aligned} $$

Nghịch đảo của chúng là các tốc độ 12,20; 12,05 và 12,12 m/s. Hàm `Splits` đọc các thời điểm từ bộ số liệu. Phép thử in ra các tốc độ trung bình của @fig:drv-opening (b) và ba tốc độ tại mốc 50 m:

```go file=examples/F5/diff/diff_test.go region=splitsexample
func ExampleSplits() {
    x, t, err := Splits("../../../data/M1/berlin-2009-100m/extract/splits_10m.csv", "Bolt")
    if err != nil {
        fmt.Println(err)
        return
    }
    time := func(xx float64) float64 { return t[int(math.Round(xx/10))] } // t(x) at the marks
    for k := 0; k+1 < len(x); k++ {
        fmt.Printf("%.0f m: %.2f m/s\n", (x[k]+x[k+1])/2, (x[k+1]-x[k])/(t[k+1]-t[k]))
    }
    fmt.Printf("at 50 m: forward %.2f, backward %.2f, central %.2f m/s\n",
        1/Forward(time, 50, 10), 1/Backward(time, 50, 10), 1/Central(time, 50, 10))
    // Output:
    // 5 m: 5.77 m/s
    // 15 m: 10.00 m/s
    // 25 m: 11.11 m/s
    // 35 m: 11.63 m/s
    // 45 m: 12.05 m/s
    // 55 m: 12.20 m/s
    // 65 m: 12.35 m/s
    // 75 m: 12.20 m/s
    // 85 m: 12.20 m/s
    // 95 m: 11.90 m/s
    // at 50 m: forward 12.20, backward 12.05, central 12.12 m/s
}
```

Ở đây sai số của số liệu quan trọng hơn bậc. Báo cáo cho 0,02 s với mỗi thời điểm [@graubner2011], và ta coi đó là độ bất định chuẩn $u(t)$. Ta cũng coi sai số ở các mốc khác nhau là độc lập. Khi đó một sai số chung cho mọi thời điểm, chẳng hạn độ trễ của tín hiệu xuất phát, không gây hại gì. Nó dịch mọi thời điểm đi cùng một lượng và triệt tiêu trong mọi hiệu.

Một tốc độ $v = h/\Delta t$ có độ bất định tương đối $u(v)/v = u(\Delta t)/\Delta t$. Hiệu của hai thời điểm độc lập có $u(\Delta t) = \sqrt2 \times 0{,}02$ s $= 0{,}028$ s. Vậy tốc độ tiến là $12{,}20 \pm 0{,}42$ m/s, và tốc độ lùi là $12{,}05 \pm 0{,}41$ m/s. Tốc độ trung tâm là $12{,}12 \pm 0{,}21$ m/s. Độ bất định của nó chỉ bằng một nửa, vì cùng một $u(\Delta t)$ được chia cho một khoảng thời gian dài gấp đôi.

Số liệu laser cho thấy Bolt đạt 99 phần trăm tốc độ cao nhất của mình, tức 12,22 m/s, ở 51,27 m [@graubner2011]. Vậy ở mốc 50 m anh chạy chậm hơn 12,22 m/s một chút. Cả ba ước lượng đều phù hợp với điều đó trong phạm vi độ bất định của chúng. Ước lượng trung tâm có độ bất định nhỏ nhất, và sai số cắt cụt của nó có bậc $h^2$ chứ không phải $h$.

Trung bình của tốc độ tiến và tốc độ lùi là 12,12 m/s, bằng tốc độ trung tâm tới bốn chữ số. Độ bất định của nó là bao nhiêu? Hai tốc độ dùng chung thời điểm ở mốc 50 m. Một sai số làm $t(50)$ quá lớn sẽ làm tốc độ tiến quá lớn và tốc độ lùi quá nhỏ. Vì thế hai tốc độ tương quan với nhau. Hiệp phương sai của chúng là $-v_+^2 v_-^2 u^2(t)/h^2 = -0{,}086$ (m/s)$^2$, trong đó $v_+$ và $v_-$ là tốc độ tiến và tốc độ lùi. Điều đó ứng với hệ số tương quan $-1/2$.

Nếu bỏ qua hiệp phương sai, trung bình có độ bất định $\sqrt{0{,}42^2 + 0{,}41^2}/2 = 0{,}29$ m/s. Khi tính cả hiệp phương sai, phương sai của trung bình là $(0{,}42^2 + 0{,}41^2 - 2 \times 0{,}086)/4$, và độ bất định là 0,21 m/s. Đúng như ta mong đợi, đó là độ bất định của tốc độ trung tâm. Sai số của $t(50)$ triệt tiêu trong trung bình tới bậc nhất, và chỉ còn lại các thời điểm ở 40 m và 60 m.

::: check chk:drv-differences
1. Tìm $D_+ f$, $D_- f$ và $D_0 f$ của $f(x) = x^2$ tại $x = 3$ với $h = 0{,}5$. Thương nào bằng $f'(3) = 6$, và vì sao?
2. Sai số trung tâm của hàm sin tại 1 là $-9{,}00 \times 10^{-6}$ ở $h = 0{,}01$. Hãy dự đoán nó ở $h = 0{,}001$ dựa vào bậc, rồi so sánh với bảng.
3. Vì sao số liệu không thể cho tốc độ của Bolt ở vạch đích bằng một sai phân trung tâm? Ở đó có thể dùng thương nào, và nó cho tốc độ bao nhiêu?
:::
