---
title: Phương pháp bắn
source: content/F5-computational-physics/09-boundary-value-problems/01-bvp-shooting.md
source_hash: "790423ff"
translator: agent
reviewed_by: ""
---

Chương 6 đã giải các bài toán cho sẵn mọi thứ ngay từ đầu: vị trí và vận tốc của một sao chổi tại một thời điểm, rồi phương trình chuyển động đưa nó đi tiếp từng bước. Nhiều bài toán lại cho một điều kiện ở mỗi đầu. Một sợi cáp treo giữa hai cột, và độ cao của nó được cố định ở cả hai đầu. Một hàm sóng triệt tiêu ở cả hai thành của một hộp. Bài toán như thế là một *bài toán giá trị biên*. Cách đầu tiên để giải nó chỉ dùng các công cụ của Chương 3 và Chương 6: đoán giá trị ban đầu còn thiếu, đi từng bước tới đầu kia, rồi sửa lại giá trị đoán.

## Ngắm rồi chỉnh

Một sợi cáp có trọng lượng $w$ trên mỗi mét treo giữa hai cột cao bằng nhau, cách nhau một khoảng $L$. Gọi $y(x)$ là độ cao của nó. Không có lực nào kéo cáp sang ngang, nên thành phần nằm ngang $T_\mathrm{H}$ của lực căng như nhau ở mọi chỗ. Thành phần thẳng đứng là $T_\mathrm{H}\,y'$, vì lực căng hướng dọc theo cáp. Một đoạn ngắn từ $x$ đến $x + \mathrm{d}x$ có độ dài $\mathrm{d}s = \sqrt{1 + y'^2}\,\mathrm{d}x$ và trọng lượng $w\,\mathrm{d}s$. Các lực kéo thẳng đứng ở hai đầu của nó phải đỡ trọng lượng ấy: $T_\mathrm{H}\,y'(x + \mathrm{d}x) - T_\mathrm{H}\,y'(x) = w\,\mathrm{d}s$. Chia cho $\mathrm{d}x$:
$$ y'' = k\sqrt{1 + y'^2} , \qquad k = \frac{w}{T_\mathrm{H}} , \qquad y(0) = y(L) = 0 . $$ {#eq:bvp-cable}
Phương trình này không tuyến tính, vì có căn bậc hai. Nghiệm của nó là đường dây xích,
$$ y = \frac{\cosh k(x - L/2) - \cosh(kL/2)}{k} , $$ {#eq:bvp-catenary}
điều mà bạn có thể kiểm tra bằng cách lấy đạo hàm hai lần và dùng $\cosh^2 - \sinh^2 = 1$. Ta sẽ chỉ dùng công thức này để kiểm tra chương trình.

Lấy $L = 300$ m và $k = 1/1500$ trên mỗi mét, ứng với một dây nặng 15 N trên mỗi mét được kéo với lực 22,5 kN. Giá trị $y(0) = 0$ đã cho, nhưng hệ số góc $s = y'(0)$ thì chưa. Hãy đoán nó, rồi đi từng bước theo @eq:bvp-cable từ 0 đến $L$ bằng phương pháp Runge-Kutta của @sec:ode-runge-kutta. Độ cao ở đầu kia là một hàm của giá trị đoán. Gọi nó là độ lệch, $m(s) = y(L)$. Hệ số góc đúng làm cho độ lệch bằng không:
$$ m(s) = 0 . $$ {#eq:bvp-miss}
Đó là một bài toán tìm nghiệm với một ẩn, bài toán của Chương 3. Người pháo thủ chỉnh góc ngắm của khẩu pháo cho tới khi đạn rơi trúng mục tiêu cũng làm đúng như vậy, và phương pháp này được gọi là *phương pháp bắn*. `Shoot` đi từng bước một phương trình cấp hai, viết thành cặp $y$ và $y'$:

```go file=examples/F5/eigen/eigen.go region=shoot
// Rhs gives the second derivative of y as a function of x, y and y'.
type Rhs func(x, y, yp float64) float64

// Shoot starts at x = a with y = ya and the slope y' = s, and integrates
// the equation whose second derivative f gives to x = b, in n steps of RK4.
// It returns y and y' at b.
func Shoot(f Rhs, a, b, ya, s float64, n int) (yb, ypb float64) {
    h := (b - a) / float64(n)
    x, y, p := a, ya, s
    for i := 0; i < n; i++ {
        k1y, k1p := p, f(x, y, p)
        k2y, k2p := p+h/2*k1p, f(x+h/2, y+h/2*k1y, p+h/2*k1p)
        k3y, k3p := p+h/2*k2p, f(x+h/2, y+h/2*k2y, p+h/2*k2p)
        k4y, k4p := p+h*k3p, f(x+h, y+h*k3y, p+h*k3p)
        y += h / 6 * (k1y + 2*k2y + 2*k3y + k4y)
        p += h / 6 * (k1p + 2*k2p + 2*k3p + k4p)
        x = a + float64(i+1)*h
    }
    return y, p
}
```

Mỗi lần tính độ lệch là cả một phát bắn gồm $n$ bước Runge-Kutta, nên một cách tìm nghiệm cần ít lần tính sẽ có lợi. Phương pháp dây cung của @sec:rts-secant không cần đạo hàm của độ lệch. Điều đó tốt, vì ta không có công thức nào cho đạo hàm ấy. `Secant` là @eq:rts-secant, kèm điều kiện dừng theo độ dài của bước:

```go file=examples/F5/eigen/eigen.go region=secant
// Secant finds a zero of g from the two first guesses s0 and s1. It stops
// when a step is shorter than tol, and returns the zero and the number of
// steps.
func Secant(g func(float64) float64, s0, s1, tol float64, maxit int) (float64, int, error) {
    g0, g1 := g(s0), g(s1)
    for k := 1; k <= maxit; k++ {
        if g1 == g0 {
            return s1, k, errors.New("eigen: the secant is flat")
        }
        s0, s1, g0 = s1, s1-g1*(s1-s0)/(g1-g0), g1
        g1 = g(s1)
        if math.Abs(s1-s0) < tol {
            return s1, k, nil
        }
    }
    return s1, maxit, errors.New("eigen: no convergence")
}
```

`Example_cable` bắn hai lần để thấy độ lệch ở cả hai phía, rồi để phương pháp dây cung tìm hệ số góc:

```go file=examples/F5/eigen/shoot_test.go region=cable
// The sag of a cable between two towers 300 m apart at the same height,
// with k = 1/1500 per metre. The unknown is the slope at the left tower.
func Example_cable() {
    // y'' = k √(1 + y'²), y(0) = y(L) = 0
    k, l := 1.0/1500, 300.0
    f := func(x, y, yp float64) float64 { return k * math.Sqrt(1+yp*yp) }
    miss := func(s float64) float64 {
        yb, _ := Shoot(f, 0, l, 0, s, 100)
        return yb
    }
    fmt.Printf("miss at s = 0: %.3f m, at s = -0.2: %.3f m\n", miss(0), miss(-0.2))
    s, n, _ := Secant(miss, 0, -0.2, 1e-12, 50)
    fmt.Printf("s = %.12f after %d steps, exact %.12f\n", s, n, -math.Sinh(k*l/2))
    ym, _ := Shoot(f, 0, l/2, 0, s, 50)
    fmt.Printf("sag %.4f m, exact %.4f m, parabola %.4f m\n", -ym, (math.Cosh(k*l/2)-1)/k, k*l*l/8)
    // Output:
    // miss at s = 0: 30.100 m, at s = -0.2: -29.705 m
    // s = -0.100166750020 after 5 steps, exact -0.100166750020
    // sag 7.5063 m, exact 7.5063 m, parabola 7.5000 m
}
```

::: figure fig:bvp-cable {fig=f5-09-cable width=1}
Bắn sợi cáp của @eq:bvp-cable giữa hai cột cách nhau 300 m, với $k = 1/1500$ trên mỗi mét. (a) Độ cao theo khoảng cách, với các hệ số góc ban đầu $s = 0$ (nét chấm), $s = -0{,}2$ (nét đứt) và hệ số góc cuối cùng $s = -0{,}100167$ (màu nhấn). Hai phát bắn đầu tiên trượt cột bên kia, một lần cao hơn 30,1 m và một lần thấp hơn 29,7 m. (b) Độ lệch $m(s)$ theo $s$, với hai phát bắn đầu tiên là hai chấm. Độ lệch gần như là một đường thẳng có hệ số góc 300 m, và dây cung qua hai chấm (nét đứt) gần như nằm trên nó. Dây cung cắt trục ở $s = -0{,}10066$, sát bên nghiệm.
:::

Khi đặt nằm ngang lúc đầu, sợi cáp lên tới 30,100 m ở cột bên kia. Khi ngắm xuống ở $-0{,}2$, nó kết thúc thấp hơn 29,705 m. Sau đó phương pháp dây cung cần năm bước để có mười hai chữ số, và hệ số góc khớp với đường dây xích, $-\sinh(kL/2)$, đến cả mười hai chữ số ấy. Độ võng ở giữa là 7,5063 m, đúng như @eq:bvp-catenary cho.

Vì sao nhanh như vậy? @fig:bvp-cable (b) cho thấy độ lệch gần như là một đường thẳng. Một sợi cáp không có trọng lượng sẽ thẳng, $y = sx$, với độ lệch $sL$, tuyến tính đúng theo $s$, và phương pháp dây cung sẽ trúng chỉ sau một bước. Trọng lượng chỉ làm đường thẳng cong đi một chút, nên bước dây cung đầu tiên rơi cách nghiệm chưa tới 15 cm, và các bước sau chỉ mài giũa các chữ số. Cùng lí do ấy giải thích parabol. Hệ số góc lớn nhất là $\sinh(kL/2) = 0{,}1002$, nên $\sqrt{1 + y'^2}$ khác 1 nhiều nhất 0,5 phần trăm. Thay nó bằng 1, @eq:bvp-cable cho parabol với độ võng $kL^2/8 = 7{,}5000$ m, chỉ thiếu 6 mm.

## Bắn theo năng lượng

Bây giờ đến một hộp. Theo đơn vị trong đó hộp chạy từ 0 đến 1, phương trình Schrödinger @eq:bvp-schrodinger với $V = 0$ có dạng
$$ \psi'' = -\varepsilon\,\psi , \qquad \psi(0) = \psi(1) = 0 , $$ {#eq:bvp-box}
với $\varepsilon = 2mEL^2/\hbar^2$ cho một hộp có độ rộng $L$. Ở đây ẩn không phải là hệ số góc. Phương trình tuyến tính theo $\psi$, nên nhân đôi hệ số góc lúc đầu chỉ nhân đôi cả phát bắn. Lấy $\psi'(0) = 1$, và thay vào đó bắn theo năng lượng: độ lệch là $\psi(1)$, xem như một hàm của $\varepsilon$. Các mức là những chỗ nó bằng không, $\varepsilon = (k\pi)^2$.

Một bài toán chỉ có nghiệm với những giá trị đặc biệt của một con số là một *bài toán giá trị riêng*. Năng lượng đóng vai trò của giá trị riêng. Để tìm mọi mức trong một khoảng, `Levels` tăng dần năng lượng, theo dõi xem độ lệch có đổi dấu không, và chia đôi mỗi khoảng chứa nghiệm mà nó tìm được, như phương pháp chia đôi đã làm ở Chương 3:

```go file=examples/F5/eigen/eigen.go region=levels
// Levels scans e from lo to hi in steps of de for changes of sign of the
// miss g(e), and halves each bracket it finds until it is shorter than tol.
// It returns the zeros in increasing order.
func Levels(g func(float64) float64, lo, hi, de, tol float64) []float64 {
    var out []float64
    e0, g0 := lo, g(lo)
    for e0 < hi {
        e1 := math.Min(e0+de, hi)
        g1 := g(e1)
        if g0*g1 < 0 {
            a, b, ga := e0, e1, g0
            for b-a > tol {
                m := a + (b-a)/2
                gm := g(m)
                if ga*gm <= 0 {
                    b = m
                } else {
                    a, ga = m, gm
                }
            }
            out = append(out, a+(b-a)/2)
        }
        e0, g0 = e1, g1
    }
    return out
}
```

`Example_boxShoot` in ra hai độ lệch, các mức tới 100, và sai số của mức thấp nhất với ba số bước khác nhau:

```go file=examples/F5/eigen/shoot_test.go region=boxshoot
// The levels of a box, shot from the left wall with the slope 1; the
// unknown is the energy ε.
func Example_boxShoot() {
    // ψ'' = -εψ on [0, 1], ψ(0) = ψ(1) = 0
    end := func(n int) func(float64) float64 {
        return func(eps float64) float64 {
            f := func(x, y, yp float64) float64 { return -eps * y }
            yb, _ := Shoot(f, 0, 1, 0, 1, n)
            return yb
        }
    }
    for _, eps := range []float64{9, 10} {
        fmt.Printf("eps = %2.0f: psi(1) = %+.6f\n", eps, end(100)(eps))
    }
    fmt.Printf("levels up to 100: %.6f\n", Levels(end(100), 1, 100, 1, 1e-12))
    for _, n := range []int{10, 20, 40} {
        e1, _, _ := Secant(end(n), 9, 10, 1e-13, 50)
        fmt.Printf("%2d steps: eps1 - pi^2 = %.2e\n", n, e1-math.Pi*math.Pi)
    }
    // Output:
    // eps =  9: psi(1) = +0.047040
    // eps = 10: psi(1) = -0.006541
    // levels up to 100: [9.869605 39.478428 88.826556]
    // 10 steps: eps1 - pi^2 = 1.55e-03
    // 20 steps: eps1 - pi^2 = 9.93e-05
    // 40 steps: eps1 - pi^2 = 6.25e-06
}
```

Phát bắn ở $\varepsilon = 9$ kết thúc trên trục, còn phát bắn ở 10 kết thúc dưới trục, nên mức thấp nhất nằm ở giữa. `Levels` tìm ra $\pi^2$, $4\pi^2$ và $9\pi^2$ đến sáu chữ số thập phân. Sai số của mức thấp nhất giảm từ $1{,}55 \times 10^{-3}$ với 10 bước xuống $9{,}93 \times 10^{-5}$ với 20 bước và $6{,}25 \times 10^{-6}$ với 40 bước. Mỗi lần chia đôi bước, sai số được chia cho khoảng 16, đúng với bậc bốn của Runge-Kutta. Tập F4, trong chương về các bài toán Sturm-Liouville, tìm các mode của một sợi xích treo theo cùng cách ấy, bằng phương pháp chia đôi và bằng cách đếm số lần mỗi phát bắn cắt trục.

## Đi vào vùng cấm

Giếng điều hoà khó hơn. Theo đơn vị độ dài $\sqrt{\hbar/m\omega}$, phương trình Schrödinger của nó là
$$ \psi'' = (x^2 - \varepsilon)\,\psi , $$ {#eq:bvp-harmonic}
với $\varepsilon = 2E/\hbar\omega$. Các mức $E = (n + 1/2)\hbar\omega$ ứng với $\varepsilon = 1, 3, 5$, và cứ thế. Ở chỗ $x^2 > \varepsilon$, electron ở trong một vùng cấm, và $\psi''$ cùng dấu với $\psi$. Đường cong uốn ra xa trục. Ở xa, nó có hai loại nghiệm: một loại tắt dần như $e^{-x^2/2}$ và một loại tăng như $e^{x^2/2}$. Một trạng thái liên kết phải tắt dần ở cả hai phía.

Bắt đầu phát bắn ở $x = -6$, sâu trong vùng cấm, với $\psi = 0$ và hệ số góc rất nhỏ $10^{-6}$. Khi đi từng bước sang phải, về phía giếng, nghiệm tăng về bên phải chính là nghiệm tắt dần về bên trái. Vậy điểm bắt đầu tự chọn đúng phần đuôi. Bên trong giếng, phát bắn dao động. Qua khỏi điểm quay lui bên phải, nghiệm tăng quay trở lại, và chỉ một chút dấu vết của nó cũng lấn át mọi thứ. Ở $x = 6$ nó lớn hơn nghiệm tắt dần khoảng $e^{36}$ lần. Chỉ năng lượng đúng mới không để lại chút dấu vết nào của nó.

```go file=examples/F5/eigen/shoot_test.go region=harmonic
// The harmonic well in its own units, shot from x = -6 with ψ = 0 and a
// tiny slope, to x = 6 in 1200 steps.
func Example_harmonicShoot() {
    // ψ'' = (x² - ε)ψ
    end := func(eps float64) float64 {
        f := func(x, y, yp float64) float64 { return (x*x - eps) * y }
        yb, _ := Shoot(f, -6, 6, 0, 1e-6, 1200)
        return yb
    }
    for _, eps := range []float64{0.9, 1, 1.1} {
        fmt.Printf("eps = %.1f: psi(6) = %+.1e\n", eps, end(eps))
    }
    fmt.Printf("levels up to 8: %.9f\n", Levels(end, 0.1, 8, 0.05, 1e-13))
    // Output:
    // eps = 0.9: psi(6) = +6.9e+06
    // eps = 1.0: psi(6) = +5.7e-03
    // eps = 1.1: psi(6) = -4.3e+06
    // levels up to 8: [1.000000000 3.000000002 5.000000007 7.000000018]
}
```

::: figure fig:bvp-shoot {fig=f5-09-shoot width=1 interactive=bvp-shoot}
Bắn theo năng lượng của giếng điều hoà @eq:bvp-harmonic, từ $x = -6$ với $\psi = 0$ và hệ số góc $10^{-6}$, trong 1200 bước Runge-Kutta. (a) Các phát bắn với $\varepsilon = 0{,}9$ (nét đứt), $1{,}0$ (màu nhấn) và $1{,}1$ (nét chấm). Ở $x = 0$ chúng đạt 6,4; 5,6 và 4,8. Sau $x = 2$, phát thứ nhất ngoặt lên và phát thứ ba ngoặt xuống, và cả hai đều ra khỏi khung hình. Phát bắn ở đúng mức rơi trở về không. (b) Độ lớn của độ lệch, $\log_{10}\lvert\psi(6)\rvert$, theo $\varepsilon$ từ 0,5 đến 7,5, nét liền khi $\psi(6) > 0$ và nét đứt khi nó âm. Ở giữa các mức, độ lệch giảm từ $4 \times 10^6$ ở $\varepsilon = 2$ xuống $3 \times 10^3$ ở $\varepsilon = 6$. Nó tụt xuống ở $\varepsilon = 1, 3, 5, 7$, nơi dấu của nó đổi.
:::

Ở $\varepsilon = 0{,}9$ phát bắn kết thúc ở $+6{,}9 \times 10^6$, còn ở 1,1 thì kết thúc ở $-4{,}3 \times 10^6$. Trông như thất bại, nhưng đó là một tín hiệu mạnh. Dấu của độ lệch đổi ở mỗi mức, nên mỗi mức nằm trong một khoảng chứa nghiệm, và `Levels` tìm ra 1,000000000; 3,000000002; 5,000000007 và 7,000000018. Phát bắn ở $\varepsilon = 1$ kết thúc ở $5{,}7 \times 10^{-3}$, sau một đỉnh cao 5,6 ở $x = 0$. Phương pháp bắn không thất bại vì nghiệm tăng. Nó sẽ thất bại nếu độ lệch lớn đến mức không lưu được hai độ lệch của một khoảng chứa nghiệm, gần $10^{308}$. @fig:bvp-shoot cho bạn thay đổi năng lượng và xem phát bắn vung từ phía này sang phía kia.

Các sai số nhỏ của các mức tăng theo $\varepsilon$. @exr:bvp-harmonic-steps yêu cầu bạn tìm xem chúng đến từ đâu.

::: check chk:bvp-shooting
1. Sợi cáp của @fig:bvp-cable được thay bằng một sợi nặng gấp đôi, với cùng lực kéo nằm ngang. Hãy ước lượng độ võng của nó từ parabol.
2. Vì sao hộp của @eq:bvp-box có thể bắt đầu với hệ số góc $\psi'(0) = 1$, còn sợi cáp thì không thể bắt đầu với một hệ số góc tuỳ ý?
3. Một phát bắn cho giếng điều hoà ở $\varepsilon = 4$: $\psi(6)$ kết thúc lớn và dương hay lớn và âm, và phát bắn cắt trục bao nhiêu lần?
:::
