---
title: Một dầm dao động
source: content/F5-computational-physics/09-boundary-value-problems/05-bvp-beam.md
source_hash: "c1eed8f9"
translator: agent
reviewed_by: ""
---

Giữ một cây thước kẻ nằm phẳng trên bàn, để một phần thò ra ngoài mép bàn, rồi gảy đầu tự do. Nó rung lên thành tiếng vo vo, và tiếng kêu trầm xuống khi thước thò ra nhiều hơn. Cây thước là một dầm bị kẹp chặt ở một đầu và tự do ở đầu kia. Các mode của nó là một bài toán giá trị riêng khác, lần này bậc bốn, với hai điều kiện ở mỗi đầu.

## Phương trình của dầm

Một dải mỏng chống lại sự uốn với độ cứng $EI$. Ở đây $E$ là suất Young của vật liệu, còn $I$ là mômen bậc hai của tiết diện, với một dải có bề dày $t$ thì bằng bề rộng của nó nhân với $t^3/12$. Chuyển động nhỏ theo phương vuông góc với dải $u(x, t)$ của dải tuân theo phương trình Euler-Bernoulli,
$$ EI\,\frac{\partial^4 u}{\partial x^4} + \mu\,\frac{\partial^2 u}{\partial t^2} = 0 , $$
trong đó $\mu$, khối lượng trên một đơn vị chiều dài, bằng khối lượng riêng $\rho$ nhân với bề rộng nhân với $t$. Một mode chuyển động theo $u = y(x)\cos\omega t$, và khi đó
$$ \frac{\mathrm{d}^4 y}{\mathrm{d}x^4} = \beta^4 y , \qquad \beta^4 = \frac{\mu\omega^2}{EI} . $$ {#eq:bvp-beam}
Đo $x$ theo đơn vị của chiều dài tự do $L$, để dầm chạy từ 0 đến 1, và viết $b = \beta L$. Ở chỗ kẹp, dầm không dịch chuyển cũng không xoay, $y(0) = y'(0) = 0$. Ở đầu tự do, không có gì uốn nó và không có lực nào đẩy nó theo phương vuông góc, nên mômen uốn và lực cắt bằng không, $y''(1) = y'''(1) = 0$. Một nghiệm khác không chỉ tồn tại với những giá trị đặc biệt của $b$, và mỗi giá trị cho một tần số
$$ f = \frac{\omega}{2\pi} = \frac{b^2}{2\pi}\,\frac{1}{L^2}\sqrt{\frac{EI}{\mu}} = \frac{b^2}{2\pi}\,\frac{t}{L^2}\sqrt{\frac{E}{12\rho}} . $$ {#eq:bvp-beam-f}
Bề rộng đã biến mất. Tần số tỉ lệ với bề dày và với $1/L^2$: dài gấp đôi thì thấp đi hai quãng tám.

## Bắn với hai ẩn

Ở chỗ kẹp, hai trong bốn giá trị đầu đã biết, $y$ và $y'$, còn hai giá trị bị thiếu, $y''$ và $y'''$. Ở đầu tự do, hai điều kiện đang chờ. Phương trình tuyến tính, nên mỗi phát bắn là tổng của hai phát: một phát bắt đầu với $(y'', y''') = (1, 0)$ và một phát bắt đầu với $(0, 1)$. Giả sử phát thứ nhất kết thúc với các giá trị $(p_2, p_3)$ của $y''$ và $y'''$, còn phát thứ hai với $(q_2, q_3)$. Một phát bắn bắt đầu với $(\alpha, \gamma)$ kết thúc với $y''(1) = \alpha p_2 + \gamma q_2$ và $y'''(1) = \alpha p_3 + \gamma q_3$. Cả hai phải bằng không. Hai phương trình tuyến tính không có vế phải chỉ có nghiệm khác không khi định thức của chúng bằng không:
$$ D(b) = p_2 q_3 - p_3 q_2 = 0 . $$ {#eq:bvp-beam-det}
Vậy hai phát bắn ở mỗi $b$ cho một con số, và các không điểm của nó là các mode. Đây là độ lệch của @sec:bvp-shooting với hai ẩn. `BeamEnd` viết @eq:bvp-beam thành bốn phương trình bậc nhất và đi từng bước bằng Runge-Kutta:

```go file=examples/F5/eigen/beam.go region=beam
// BeamEnd integrates the equation of a beam vibrating in a mode, whose
// fourth derivative of y is b⁴ y, from the clamped end x = 0 to the free end
// x = 1, in n steps of RK4 for the vector of y and its first three
// derivatives. At the clamp y and y' are 0; the two missing starting values,
// the second and third derivatives, are taken as (1, 0) and as (0, 1). At the
// free end both must vanish, which the two starts can meet together only
// when the 2 × 2 determinant of their end values is 0. BeamEnd returns that
// determinant divided by cosh b, which keeps it between -1 and 1.
func BeamEnd(b float64, n int) float64 {
    b4 := b * b * b * b
    f := func(y, dy *[4]float64) { // y = (y, y', y'', y''')
        dy[0], dy[1], dy[2], dy[3] = y[1], y[2], y[3], b4*y[0]
    }
    end := func(u2, u3 float64) (float64, float64) {
        h := 1 / float64(n)
        y := [4]float64{0, 0, u2, u3}
        var k1, k2, k3, k4, t [4]float64
        for i := 0; i < n; i++ {
            f(&y, &k1)
            for j := range t {
                t[j] = y[j] + h/2*k1[j]
            }
            f(&t, &k2)
            for j := range t {
                t[j] = y[j] + h/2*k2[j]
            }
            f(&t, &k3)
            for j := range t {
                t[j] = y[j] + h*k3[j]
            }
            f(&t, &k4)
            for j := range y {
                y[j] += h / 6 * (k1[j] + 2*k2[j] + 2*k3[j] + k4[j])
            }
        }
        return y[2], y[3]
    }
    p2, p3 := end(1, 0)
    q2, q3 := end(0, 1)
    c := math.Cosh(b)
    return (p2*q3 - p3*q2) / c
}
```

Các giá trị cuối của các phát bắn tăng như $\cosh b$, khoảng $3 \times 10^4$ ở $b = 11$, và hai tích trong $D$ tăng như bình phương của nó. Chúng triệt tiêu nhau, và bản thân $D$ chỉ tăng như $\cosh b$, nên ở $b = 11$ mất khoảng bốn trong mười sáu chữ số. `BeamEnd` chia $D$ cho $\cosh b$ để giữ nó ở cỡ 1, và `Levels` tìm khoảng chứa các lần đổi dấu của nó như đã làm với hộp. Ở đây các phát bắn cũng có thể làm bằng tay. Bốn nghiệm của @eq:bvp-beam là $\cosh bx$, $\sinh bx$, $\cos bx$ và $\sin bx$, và hai phát bắn là $(\cosh bx - \cos bx)/2b^2$ và $(\sinh bx - \sin bx)/2b^3$. Các giá trị cuối của chúng cho
$$ D(b) = \tfrac12\,(1 + \cos b\cosh b) . $$ {#eq:bvp-beam-exact}
Các mode là các nghiệm của $\cos b\cosh b = -1$. `Example_beam` tìm chúng theo cả hai cách:

```go file=examples/F5/eigen/beam_test.go region=beam
// The modes of a beam clamped at one end and free at the other, by shooting
// with the determinant of BeamEnd, against the roots of the formula
// 1 + cos b cosh b = 0.
func Example_beam() {
    shoot := Levels(func(b float64) float64 { return BeamEnd(b, 200) }, 0.5, 12, 0.1, 1e-12)
    exact := Levels(func(b float64) float64 { return (1 + math.Cos(b)*math.Cosh(b)) / math.Cosh(b) }, 0.5, 12, 0.1, 1e-14)
    for k := range shoot {
        fmt.Printf("mode %d: shooting %.10f, formula %.10f, f/f1 = %.3f\n", k+1, shoot[k], exact[k],
            math.Pow(exact[k]/exact[0], 2))
    }
    coarse := Levels(func(b float64) float64 { return BeamEnd(b, 20) }, 0.5, 12, 0.1, 1e-12)
    fmt.Printf("20 steps: %.10f, %.10f\n", coarse[0], coarse[1])
    // Output:
    // mode 1: shooting 1.8751040688, formula 1.8751040687, f/f1 = 1.000
    // mode 2: shooting 4.6940911448, formula 4.6940911330, f/f1 = 6.267
    // mode 3: shooting 7.8547575939, formula 7.8547574382, f/f1 = 17.547
    // mode 4: shooting 10.9955415711, formula 10.9955407349, f/f1 = 34.386
    // 20 steps: 1.8751052740, 4.6942074349
}
```

Với 200 bước, các phát bắn cho nghiệm thứ nhất đúng tới $10^{-10}$ và nghiệm thứ tư đúng tới $8 \times 10^{-7}$. Với 20 bước, các sai số gấp $10^4$ lần, nên chúng giảm như $h^4$, đúng như Runge-Kutta phải thế. Các tần số tỉ lệ với $b^2$: tần số của mode thứ hai gấp 6,267 lần tần số của mode thứ nhất, chứ không phải gấp đôi như họa âm của một dây đàn. Với $b$ lớn, $\cosh b$ rất lớn, nên $\cos b$ phải gần bằng 0, và các nghiệm tiến tới $(k - \tfrac12)\pi$: 7,8540 và 10,9956 so với 7,8548 và 10,9955.

::: figure fig:bvp-beam {fig=f5-09-beam width=1}
Dầm bị kẹp chặt ở $x = 0$ và tự do ở $x = 1$. (a) Định thức $D(b)/\cosh b$ của hai phát bắn, @eq:bvp-beam-det, theo $b$ từ 0 đến 12. Các không điểm của nó, đánh dấu bằng chấm, là các mode, ở 1,8751, 4,6941, 7,8548 và 10,9955. (b) Hình dạng của ba mode đầu tiên, mode 1 (màu nhấn), mode 2 (màu đen) và mode 3 (nét đứt), chia tỉ lệ để có cùng độ cao ở đầu tự do. Mode thứ $k$ cắt trục $k - 1$ lần.
:::

## Âm thứ nhất của một cây thước

::: example ex:bvp-ruler-tone (Âm thứ nhất của một cây thước 20 cm)
Một cây thước thép dày 1,0 mm được giữ nằm phẳng trên bàn, với 20 cm tự do. Tìm âm thứ nhất và âm thứ hai của nó. Lấy suất Young $E = 193$ GPa và khối lượng riêng $\rho = 7930$ kg/m$^3$ của thép không gỉ.

*Ước lượng.* Tốc độ âm trong thép là $\sqrt{E/\rho} \approx 4900$ m/s, và uốn một dầm dễ hơn nhiều so với kéo dãn nó. Thừa số $t/L^2$ bằng $10^{-3}/0{,}04 = 0{,}025$ trên mét, nên $f \approx 0{,}025 \times 4900/\sqrt{12} \times b_1^2/2\pi \approx 20$ Hz.

*Lời giải.* `Example_ruler` lấy $b_1$ và $b_2$ từ các phát bắn và tính @eq:bvp-beam-f dưới dạng $f_1 = K/L^2$:

```go file=examples/F5/eigen/beam_test.go region=ruler
// The first tone of a steel ruler held flat on a table with L = 20 cm free:
// f = b1²/(2 pi) (t/L²) sqrt(E/(12 rho)) for a strip of thickness t.
func Example_ruler() {
    bs := Levels(func(b float64) float64 { return BeamEnd(b, 200) }, 0.5, 5, 0.1, 1e-12)
    b1, r := bs[0], math.Pow(bs[1]/bs[0], 2)
    const e, rho, t = 193e9, 7930.0, 1.0e-3 // Pa, kg/m³, m: stainless steel
    k := b1 * b1 / (2 * math.Pi) * t * math.Sqrt(e/(12*rho))
    fmt.Printf("K = %.4f Hz m²\n", k)
    for _, l := range []float64{0.20, 0.10, 0.05} {
        fmt.Printf("L = %2.0f cm: f1 = %5.1f Hz, f2 = %6.1f Hz\n", 100*l, k/(l*l), r*k/(l*l))
    }
    // Output:
    // K = 0.7969 Hz m²
    // L = 20 cm: f1 =  19.9 Hz, f2 =  124.9 Hz
    // L = 10 cm: f1 =  79.7 Hz, f2 =  499.4 Hz
    // L =  5 cm: f1 = 318.8 Hz, f2 = 1997.7 Hz
}
```

*Kiểm tra.* $\sqrt{E/12\rho} = 1424$ m/s, và $1{,}8751^2/2\pi = 0{,}5596$, nên $K = 0{,}5596 \times 10^{-3} \times 1424 = 0{,}797$ Hz m$^2$, và ở 0,20 m, $f_1 = 0{,}797/0{,}04 = 19{,}9$ Hz. Âm thứ hai là $6{,}267 \times 19{,}9 = 125$ Hz.
:::

Ở 20 cm, cây thước dao động khoảng 20 lần mỗi giây. Bạn thấy vệt mờ nhiều hơn là nghe thấy âm, vốn nằm gần giới hạn dưới của vùng nghe được. Phần lớn âm thanh bạn nghe được là do cây thước đập vào mép bàn, và do mode thứ hai ở 125 Hz. Ở 10 cm, âm thứ nhất là 80 Hz, ở 5 cm là 320 Hz, nằm hẳn trong vùng nghe được. Bài thí nghiệm của mục sau đo các âm này và kiểm tra định luật $f \propto 1/L^2$.

::: check chk:bvp-beam
1. Một cây thước với 10 cm tự do phát âm ở 80 Hz. Âm thứ nhất của nó là bao nhiêu khi có 15 cm tự do?
2. Vì sao dầm cần hai phát bắn ở mỗi $b$, trong khi hộp chỉ cần một phát bắn ở mỗi năng lượng?
3. Dùng @eq:bvp-beam-exact để chứng tỏ rằng $D$ đổi dấu giữa $b = 1{,}8$ và $b = 1{,}9$.
:::
