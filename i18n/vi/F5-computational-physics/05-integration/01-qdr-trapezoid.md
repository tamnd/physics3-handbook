---
title: Quy tắc hình thang và quy tắc Simpson
source: content/F5-computational-physics/05-integration/01-qdr-trapezoid.md
source_hash: "a54fd045"
translator: agent
reviewed_by: ""
---

Chiếc điện thoại trong bài thí nghiệm báo gia tốc của nó sau mỗi 0,01 s. Vận tốc của nó là tích phân của các số đọc đó theo thời gian, và ta chỉ có các mẫu ấy. Giữa hai số đọc, máy tính phải đoán đường cong, và cách đoán đơn giản nhất là một đoạn thẳng. Cách đoán đó chính là quy tắc hình thang. Mục này tìm sai số của nó, và sai số của quy tắc Simpson, quy tắc đoán bằng một parabol.

## Hai quy tắc

Chia đoạn $[a; b]$ thành $n$ khoảng có độ rộng $h = (b - a)/n$, với các mút $x_i = a + ih$. Viết $f_i$ thay cho $f(x_i)$. *Quy tắc hình thang* thay $f$ trên mỗi khoảng bằng dây cung nối hai mút của khoảng. Diện tích của một hình thang là $h(f_{i-1} + f_i)/2$, và tổng trên các khoảng là

$$ T(h) = h\Bigl( \tfrac12 f_0 + f_1 + f_2 + \dots + f_{n-1} + \tfrac12 f_n \Bigr). $$ {#eq:qdr-trapezoid}

*Quy tắc Simpson* lấy các khoảng theo từng cặp, nên $n$ phải chẵn. Nó dựng một parabol qua ba giá trị của mỗi cặp, rồi lấy tích phân của parabol. Trên cặp từ $x_0$ đến $x_2$, diện tích đó là $h(f_0 + 4f_1 + f_2)/3$. Tổng trên các cặp là

$$ S(h) = \frac{h}{3}\Bigl( f_0 + 4f_1 + 2f_2 + 4f_3 + \dots + 2f_{n-2} + 4f_{n-1} + f_n \Bigr). $$ {#eq:qdr-simpson}

@fig:qdr-rules vẽ cả hai quy tắc cho $\int_0^\pi \sin x\,\mathrm{d}x = 2$ với 4 khoảng. Đường cong cong xuống, nên các dây cung nằm dưới nó, và quy tắc hình thang cho kết quả quá nhỏ. Các parabol bám sát đường cong đến mức khó thấy khe hở.

::: figure fig:qdr-rules {fig=f5-05-rules width=1}
Hai quy tắc cho $\int_0^\pi \sin x\,\mathrm{d}x = 2$ với 4 khoảng có độ rộng $\pi/4$. (a) Quy tắc hình thang: một dây cung trên mỗi khoảng. Các khe tô màu giữa dây cung và đường cong là sai số, $-0{,}104$. (b) Quy tắc Simpson: một parabol qua ba điểm của mỗi cặp khoảng. Sai số của nó là $+0{,}0046$.
:::

Trong Go, hai quy tắc được viết như sau:

```go file=examples/F5/quad/quad.go region=rules
// Trapezoid returns the composite trapezoid rule for the integral of f over
// [a, b] with n panels of width h = (b - a)/n: h times the sum of the values,
// with the two end values counted half.
func Trapezoid(f func(float64) float64, a, b float64, n int) float64 {
    h := (b - a) / float64(n)
    s := (f(a) + f(b)) / 2
    for i := 1; i < n; i++ {
        s += f(a + float64(i)*h)
    }
    return h * s
}

// Simpson returns the composite Simpson rule with n panels, n even: the
// weights h/3 times 1, 4, 2, 4, ..., 2, 4, 1.
func Simpson(f func(float64) float64, a, b float64, n int) float64 {
    if n%2 != 0 {
        panic("quad: Simpson needs an even number of panels")
    }
    h := (b - a) / float64(n)
    s := f(a) + f(b)
    for i := 1; i < n; i++ {
        w := 2.0
        if i%2 == 1 {
            w = 4
        }
        s += w * f(a+float64(i)*h)
    }
    return h * s / 3
}
```

## Sai số của một khoảng

Sai số đến từ đâu? Xét một khoảng của quy tắc hình thang, có điểm giữa tại $m$. Giả sử $f$ có đạo hàm cấp bốn liên tục trên khoảng đó. Viết $s$ cho khoảng cách tới điểm giữa, rồi khai triển $f$ quanh $m$:

$$ f(m + s) = f(m) + s f'(m) + \frac{s^2}{2} f''(m) + \frac{s^3}{6} f'''(m) + \frac{s^4}{24} f''''(m) + \dots $$

Lấy tích phân biểu thức này từ $s = -h/2$ đến $s = h/2$. Trên đoạn đối xứng, tích phân của các lũy thừa lẻ của $s$ bằng 0. Các lũy thừa chẵn cho

$$ \int_{-h/2}^{h/2} f(m + s)\,\mathrm{d}s = h f(m) + \frac{h^3}{24} f''(m) + \frac{h^5}{1920} f''''(m) + \dots $$

Hình thang dùng hai mút, $s = \pm h/2$. Trong tổng của hai giá trị ấy, các số hạng lẻ cũng triệt tiêu, còn các số hạng chẵn nhân đôi:

$$ \frac{h}{2}\Bigl( f(m - \tfrac{h}{2}) + f(m + \tfrac{h}{2}) \Bigr) = h f(m) + \frac{h^3}{8} f''(m) + \frac{h^5}{384} f''''(m) + \dots $$

Lấy hình thang trừ đi tích phân. Các số hạng chứa $f(m)$ triệt tiêu. Số hạng đầu tiên còn lại là $h^3 f''(m)/12$, vì $\tfrac18 - \tfrac1{24} = \tfrac1{12}$. Vậy sai số của một khoảng là $h^3 f''(m)/12$, sai khác một số hạng bậc $h^5$.

## Sai số của các quy tắc ghép

Bây giờ cộng sai số của $n$ khoảng. Mỗi khoảng góp $h^3/12$ nhân với $f''$ tại điểm giữa của nó. Tổng của $h f''(m_i)$ trên các khoảng gần bằng $\int_a^b f''\,\mathrm{d}x$, tức là $(b - a)$ nhân với giá trị trung bình của $f''$. Vậy sai số toàn phần bằng $h^2/12$ nhân với tích đó. Khi thay phép gần đúng bằng một đánh giá chặt, kết quả trở thành một định lí (math3:C1). Giả sử $f''$ liên tục trên $[a; b]$. Khi đó

$$ T(h) - I = \frac{(b - a)\,h^2}{12} f''(\xi) $$ {#eq:qdr-trapezoid-error}

với một $\xi$ nào đó trong $[a; b]$, trong đó $I$ là tích phân. Quy tắc hình thang có bậc 2. Một đường cong cong xuống có $f'' < 0$, và quy tắc cho kết quả quá nhỏ, như ở @fig:qdr-rules (a).

Quy tắc Simpson khử luôn cả số hạng chứa $f''$. Một parabol qua ba điểm cho kết quả đúng với mọi đa thức bậc ba, nên sai số đầu tiên đến từ $f''''$. Giả sử $f''''$ liên tục trên $[a; b]$. Khi đó

$$ S(h) - I = \frac{(b - a)\,h^4}{180} f''''(\xi) $$ {#eq:qdr-simpson-error}

với một $\xi$ nào đó trong $[a; b]$. Quy tắc Simpson có bậc 4. Giảm $h$ đi một nửa thì sai số của nó giảm 16 lần, còn sai số của quy tắc hình thang giảm 4 lần.

Các bậc này chỉ đúng khi các đạo hàm tồn tại. Trên $[0; 1]$, hàm $\sqrt{x}$ không có đạo hàm cấp hai tại 0. Khi giảm $h$ đi một nửa, sai số hình thang của nó giảm khoảng 2,8 lần, chứ không phải 4 lần. Sai số của quy tắc Simpson cũng chỉ giảm 2,8 lần, chứ không phải 16 lần (@exr:qdr-root).

::: example ex:qdr-sine (Hàm sin bằng hai quy tắc)
Tìm $\int_0^\pi \sin x\,\mathrm{d}x = 2$ bằng quy tắc hình thang và quy tắc Simpson, với từ 4 đến 64 khoảng. So sánh các sai số với @eq:qdr-trapezoid-error và @eq:qdr-simpson-error.

*Tính tay, 4 khoảng.* Với $h = \pi/4$, các giá trị là 0; 0,7071068; 1; 0,7071068 và 0. Theo @eq:qdr-trapezoid, $T = (\pi/4) \times 2{,}4142136 = 1{,}8961189$. Theo @eq:qdr-simpson, $S = (\pi/12) \times (4 \times 0{,}7071068 + 2 \times 1 + 4 \times 0{,}7071068) = 2{,}0045598$.

*Dự đoán.* Ở đây $f'' = -\sin x$, có giá trị trung bình $-2/\pi$ trên $[0; \pi]$. Đặt giá trị trung bình đó vào chỗ của $f''(\xi)$. Khi đó @eq:qdr-trapezoid-error cho $T - I \approx -\pi \times (\pi/4)^2/12 \times 2/\pi = -0{,}103$. Tương tự, $f'''' = \sin x$ có giá trị trung bình $2/\pi$, và @eq:qdr-simpson-error cho $S - I \approx +0{,}0042$.

*Bằng máy tính.* Phép thử in ra các sai số và tỉ số của mỗi sai số với sai số kế tiếp:

```go file=examples/F5/quad/quad_test.go region=trapexample
func ExampleTrapezoid() {
    fmt.Println(" n   trapezoid error  ratio  Simpson error  ratio")
    var et, es float64
    for _, n := range []int{4, 8, 16, 32, 64} {
        t := Trapezoid(math.Sin, 0, math.Pi, n) - 2
        s := Simpson(math.Sin, 0, math.Pi, n) - 2
        if n == 4 {
            fmt.Printf("%2d  %10.3e             %10.3e\n", n, t, s)
        } else {
            fmt.Printf("%2d  %10.3e  %9.2f  %10.3e  %6.2f\n", n, t, et/t, s, es/s)
        }
        et, es = t, s
    }
    // Output:
    // n   trapezoid error  ratio  Simpson error  ratio
    //  4  -1.039e-01              4.560e-03
    //  8  -2.577e-02       4.03   2.692e-04   16.94
    // 16  -6.430e-03       4.01   1.659e-05   16.22
    // 32  -1.607e-03       4.00   1.033e-06   16.06
    // 64  -4.016e-04       4.00   6.453e-08   16.01
}
```

*Kiểm tra.* Với 4 khoảng, các sai số là $-0{,}1039$ và $+0{,}00456$, gần với dự đoán. Dấu cũng khớp. Các tỉ số của quy tắc hình thang ổn định ở 4,00, còn của quy tắc Simpson ở 16,0, đúng như các bậc 2 và 4. Quy tắc Simpson với 8 khoảng còn tốt hơn quy tắc hình thang với 64 khoảng.
:::

## Sai số từ hai bước

Phép dự đoán trên dùng $f''$ chính xác, thứ mà máy tính hiếm khi có. Dù vậy, ta vẫn ước lượng được sai số từ chính quy tắc. Tính $T(h)$ và $T(h/2)$. Khi $h$ nhỏ, sai số của mỗi giá trị gần bằng $C h^2$ với cùng một hằng số $C$:

$$ T(h) \approx I + C h^2, \qquad T(h/2) \approx I + \tfrac14 C h^2. $$

Lấy đẳng thức đầu trừ đẳng thức sau: $T(h) - T(h/2) \approx \tfrac34 C h^2$. Sai số của $T(h/2)$ là $\tfrac14 C h^2$, tức là một phần ba hiệu số đó. Vậy

$$ T(h/2) - I \approx \frac{T(h) - T(h/2)}{3}. $$ {#eq:qdr-two-step}

Phép ước lượng này không cần giá trị chính xác, chỉ cần bậc của quy tắc. Với quy tắc Simpson, số 3 thành 15, vì $2^4 - 1 = 15$. Phép thử so sánh ước lượng với sai số thật cho hàm sin:

```go file=examples/F5/quad/quad_test.go region=twostepexample
func ExampleTrapezoid_twoSteps() {
    for _, n := range []int{4, 8, 16} {
        t1 := Trapezoid(math.Sin, 0, math.Pi, n)
        t2 := Trapezoid(math.Sin, 0, math.Pi, 2*n)
        fmt.Printf("%2d and %2d panels: estimate %.4e, true error %.4e\n", n, 2*n, (t1-t2)/3, t2-2)
    }
    // Output:
    //  4 and  8 panels: estimate -2.6038e-02, true error -2.5768e-02
    //  8 and 16 panels: estimate -6.4462e-03, true error -6.4297e-03
    // 16 and 32 panels: estimate -1.6077e-03, true error -1.6066e-03
}
```

Với 4 và 8 khoảng, ước lượng là $-0{,}02604$, còn sai số thật của $T$ với 8 khoảng là $-0{,}02577$. Hai số khớp nhau tới khoảng 1 phần trăm. Với 16 và 32 khoảng, chúng khớp tới 0,07 phần trăm. Một chương trình có thể giảm $h$ đi một nửa cho tới khi ước lượng nhỏ hơn một mức sai số cho phép. Khi các mẫu được lấy với bước cố định, ta không thể chia đôi $h$. Khi đó hãy dùng các mẫu cách một lấy một cho $T(2h)$, và dùng tất cả các mẫu cho $T(h)$.

Phép ước lượng cũng là một phép hiệu chỉnh. Trừ nó khỏi $T(h/2)$, và kết quả tốt hơn cả hai giá trị ban đầu. @sec:qdr-romberg chỉ ra rằng phép hiệu chỉnh này chính là quy tắc Simpson, rồi xây tiếp trên nó.

::: check chk:qdr-trapezoid
1. Tìm $\int_0^2 x^3\,\mathrm{d}x$ bằng quy tắc hình thang với 2 khoảng và bằng quy tắc Simpson với 2 khoảng. Kết quả nào đúng chính xác, và vì sao?
2. Với $\int_0^1 e^{-x^2}\,\mathrm{d}x$, quy tắc hình thang cho 0,742984 với 4 khoảng và 0,745866 với 8 khoảng. Ước lượng sai số của kết quả thứ hai.
3. Một quy tắc có sai số $C h^4$. Sai số giảm bao nhiêu lần khi số khoảng tăng từ 10 lên 30?
:::
