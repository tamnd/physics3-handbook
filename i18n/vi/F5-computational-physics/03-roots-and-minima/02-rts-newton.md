---
title: Phương pháp Newton
source: content/F5-computational-physics/03-roots-and-minima/02-rts-newton.md
source_hash: "abe9aea2"
translator: agent
reviewed_by: ""
---

Phương pháp chia đôi chỉ dùng dấu của $f$. Nó bỏ qua độ lớn của $f$ và tốc độ biến thiên của nó. Phương pháp Newton dùng cả hai. Gần một điểm mà $f$ nhỏ và dốc, nghiệm hẳn phải ở gần, và độ dốc cho biết gần đến đâu.

## Tiếp tuyến

Gọi $x_n$ là giá trị đoán hiện tại. Gần $x_n$, hàm số gần với tiếp tuyến của nó,

$$ f(x) \approx f(x_n) + f'(x_n)(x - x_n). $$

Tiếp tuyến bằng không tại chỗ $f(x_n) + f'(x_n)(x - x_n) = 0$. Giải theo $x$ cho giá trị đoán tiếp theo,

$$ x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}. $$ {#eq:rts-newton}

Bước này cần $f'(x_n) \ne 0$. Trên hình vẽ, bạn kẻ tiếp tuyến tại điểm $(x_n, f(x_n))$ của đường cong rồi đi theo nó tới trục hoành (@fig:rts-newton). Nếu $f$ là một đường thẳng, một bước sẽ rơi đúng vào nghiệm. Một hàm $f$ cong sẽ uốn ra xa tiếp tuyến của nó, nên bước đó rơi gần nghiệm, và tiếp tuyến kế tiếp sẽ sửa lại.

Xét $f(x) = x^2 - 2$, có nghiệm dương là $\sqrt2$. Ở đây $f'(x) = 2x$, và @eq:rts-newton trở thành $x_{n+1} = x_n - (x_n^2 - 2)/(2x_n)$. Rút gọn lại được $x_{n+1} = (x_n + 2/x_n)/2$, trung bình cộng của $x_n$ và $2/x_n$. Quy tắc khai căn bậc hai này đã được biết đến ở Babylon. Bắt đầu từ 1:

```go file=examples/F5/roots/roots_test.go region=newtonsqrt
func ExampleNewton_sqrt2() {
    x := 1.0
    for n := 1; n <= 5; n++ {
        x -= (x*x - 2) / (2 * x)
        fmt.Printf("%d %.16f %9.2e\n", n, x, x-math.Sqrt2)
    }
    // Output:
    // 1 1.5000000000000000  8.58e-02
    // 2 1.4166666666666667  2.45e-03
    // 3 1.4142156862745099  2.12e-06
    // 4 1.4142135623746899  1.59e-12
    // 5 1.4142135623730951  0.00e+00
}
```

Hãy nhìn cột cuối. Các sai số lần lượt cỡ $10^{-1}$, $10^{-3}$, $10^{-6}$, $10^{-12}$ rồi bằng 0 trong `float64`. Số chữ số đúng tăng gấp đôi sau mỗi bước. Phương pháp chia đôi sẽ cần khoảng 50 bước để đạt cùng độ chính xác.

## Hội tụ bậc hai

Việc nhân đôi này có lí do. Ký hiệu $e_n = x_n - r$ là sai số của giá trị đoán. Giả sử $f''$ liên tục gần nghiệm. Định lí Taylor với phần dư, khai triển quanh $x_n$ và tính tại $r$, cho

$$ 0 = f(r) = f(x_n) + f'(x_n)(r - x_n) + \tfrac12 f''(\xi_n)(r - x_n)^2, $$

với một $\xi_n$ nào đó nằm giữa $x_n$ và $r$. Chia cho $f'(x_n)$. Theo @eq:rts-newton, $f(x_n)/f'(x_n)$ bằng $x_n - x_{n+1}$. Vậy hai số hạng đầu trở thành $x_n - x_{n+1} + r - x_n = -(x_{n+1} - r) = -e_{n+1}$. Số hạng cuối là $\frac{f''(\xi_n)}{2f'(x_n)} e_n^2$. Chuyển $e_{n+1}$ sang vế trái, ta được

$$ e_{n+1} = \frac{f''(\xi_n)}{2f'(x_n)}\, e_n^2. $$ {#eq:rts-newton-error}

Khi $x_n$ tiến tới $r$ thì $\xi_n$ cũng vậy, và hệ số tiến tới $C = f''(r)/(2f'(r))$. Khi đó mỗi sai số xấp xỉ bằng $C$ nhân với bình phương của sai số trước nó. Một phương pháp có $\lvert e_{n+1} \rvert \approx C\lvert e_n \rvert^2$ được gọi là hội tụ *bậc hai*. Nếu $\lvert C e_n \rvert$ cỡ $10^{-k}$ thì $\lvert C e_{n+1} \rvert$ cỡ $10^{-2k}$, nên số chữ số đúng tăng gấp đôi.

Quy tắc này cần có điều kiện. Cho $f''$ liên tục trên một khoảng $I$ quanh $r$, và $f'$ không có nghiệm nào trong $I$. Gọi $K$ là giá trị lớn nhất của $\lvert f'' \rvert$ trên $I$, chia cho hai lần giá trị nhỏ nhất của $\lvert f' \rvert$ trên đó. Giả sử điểm xuất phát nằm trong $I$ với $K\lvert e_0 \rvert < 1$, và $I$ trải ra ít nhất $\lvert e_0 \rvert$ về cả hai phía của $r$. Khi đó mọi giá trị đoán đều ở lại trong $I$, và

$$ \lvert e_n \rvert \le \frac{(K\lvert e_0 \rvert)^{2^n}}{K}. $$

Vậy phương pháp Newton hội tụ bậc hai khi điểm xuất phát đủ gần. Nếu không có $K$, định lí không cho biết thế nào là đủ gần. Với $\sqrt2$ thì $C = 2/(2 \times 2\sqrt2) = 0{,}354$. Bài kiểm thử cho $e_4 = 1{,}59 \times 10^{-12}$, và quả thật $0{,}354 \times (2{,}12 \times 10^{-6})^2 = 1{,}59 \times 10^{-12}$.

## Phương trình Kepler

Với @eq:rts-kepler-f, đạo hàm là $f'(E) = 1 - e\cos E$, và @eq:rts-newton trở thành

$$ E_{n+1} = E_n - \frac{E_n - e\sin E_n - M}{1 - e\cos E_n}. $$

Bắt đầu tại $E_0 = -\pi$, đầu mút của khoảng chứa nghiệm trong @sec:rts-bisection:

```go file=examples/F5/roots/roots_test.go region=newtonkepler
func ExampleNewton_kepler() {
    f, df, _ := kepler2027()
    root, _, _ := Newton(f, df, -math.Pi, 0, 60)
    x := -math.Pi
    for n := 1; n <= 7; n++ {
        x -= f(x) / df(x)
        fmt.Printf("%d %.15f %10.3e\n", n, x, x-root)
    }
    // Output:
    // 1 -1.554296100111250 -7.132e-01
    // 2 -1.049636883766394 -2.085e-01
    // 3 -0.867555227366230 -2.641e-02
    // 4 -0.841635886720785 -4.947e-04
    // 5 -0.841141361903324 -1.774e-07
    // 6 -0.841141184491369 -2.276e-14
    // 7 -0.841141184491346  2.220e-16
}
```

Ba bước đầu còn xa nghiệm, và sai số chỉ giảm đi từ 3 đến 8 lần. Từ bước 4 trở đi, sự nhân đôi bắt đầu. Tại nghiệm, $\cos E = 0{,}6667$ và $\sin E = -0{,}7454$. Vậy $f' = 0{,}4353$, $f'' = e\sin E = -0{,}6314$, và $C = -0{,}7253$. Tỉ số $e_5/e_4^2 = -1{,}774 \times 10^{-7}/(4{,}947 \times 10^{-4})^2$ bằng $-0{,}725$, đúng như @eq:rts-newton-error dự đoán. Dấu cũng đúng: các giá trị đoán tiến tới nghiệm từ phía dưới. Bảy bước cho nghiệm tới bit cuối cùng, trong khi phương pháp chia đôi cần 42 bước cho mười hai chữ số. Mỗi bước Newton tính $f$ và $f'$, và ở đây $f'$ tốn một phép tính cosin, xấp xỉ bằng chi phí của $f$.

::: figure fig:rts-newton {fig=f5-03-newton width=1 interactive=rts-newton}
Phương pháp Newton với phương trình Kepler của sao chổi Encke vào ngày 1 tháng 1 năm 2027. Đường cong là $f(E) = E - e\sin E - M$. Từ điểm xuất phát $E_0 = -\pi$, mỗi tiếp tuyến nét đứt đi từ điểm $(E_n, f(E_n))$ của đường cong lên tới trục hoành tại $E_{n+1}$. Ba giá trị đoán đầu là $-1{,}554$; $-1{,}050$ và $-0{,}868$. Giá trị thứ tư, $-0{,}8416$, cách nghiệm $-0{,}8411$ chưa tới $5 \times 10^{-4}$, quá gần để phân biệt ở tỉ lệ này.
:::

Hàm `Newton` lặp lại @eq:rts-newton cho tới khi một bước không lớn hơn `tol`:

```go file=examples/F5/roots/roots.go region=newton
// Newton starts at x and steps to the zero of the tangent, x - f(x)/f'(x),
// until a step is no larger than tol. It returns the last x and the number
// of steps, and gives up after maxSteps.
func Newton(f, df func(float64) float64, x, tol float64, maxSteps int) (float64, int, error) {
    for n := 1; n <= maxSteps; n++ {
        d := df(x)
        if d == 0 {
            return x, n - 1, ErrFlat
        }
        dx := f(x) / d
        x -= dx
        if math.Abs(dx) <= tol {
            return x, n, nil
        }
    }
    return x, maxSteps, ErrNoConvergence
}
```

Độ dài bước là một thước đo hợp lí của sai số. Gần nghiệm, bước đi từ $x_n$ là $x_n - x_{n+1} = e_n - e_{n+1}$, và $e_{n+1}$ nhỏ hơn $e_n$ rất nhiều. Vậy một bước có độ dài $s$ nghĩa là $x_n$ lệch khoảng $s$, còn $x_{n+1}$ lệch khoảng $C s^2$. Quy tắc này không còn đúng khi sự hội tụ chưa phải là bậc hai, vì thế `Newton` còn đếm số bước. Khác với phương pháp chia đôi, nó không có khoảng chứa nghiệm nào để dựa vào.

## Khi nào nó thất bại

Phương pháp Newton thất bại theo ba cách. Cách thứ nhất là tiếp tuyến nằm ngang. Tại một điểm có $f'(x_n) = 0$, tiếp tuyến không bao giờ cắt trục hoành. Khi đó `Newton` trả về `ErrFlat`; với $x^2 - 2$, điều này xảy ra khi xuất phát từ 0. Gần một điểm như vậy, tiếp tuyến gần như nằm ngang, và bước đi ném giá trị đoán ra rất xa.

Cách thứ hai là một chu trình. Xét $f(x) = x^3 - 2x + 2$, với $f'(x) = 3x^2 - 2$. Từ $x_0 = 0$, bước đi là $-f(0)/f'(0) = -2/(-2)$, nên $x_1 = 1$. Từ 1, bước đi là $-f(1)/f'(1) = -1/1$, nên $x_2 = 0$. Các giá trị đoán nhảy qua lại mãi giữa 0 và 1 (@fig:rts-cycle). Chu trình này còn hút cả những điểm xuất phát ở gần:

```go file=examples/F5/roots/roots_test.go region=cycle
func ExampleNewton_cycle() {
    f := func(x float64) float64 { return x*x*x - 2*x + 2 }
    df := func(x float64) float64 { return 3*x*x - 2 }
    for _, x0 := range []float64{0, 0.1, -2} {
        x, n, err := Newton(f, df, x0, 1e-12, 50)
        fmt.Printf("from %4.1f: %.6f after %d steps, %v\n", x0, x, n, err)
    }
    // Output:
    // from  0.0: 0.000000 after 50 steps, roots: no convergence
    // from  0.1: 0.000000 after 50 steps, roots: no convergence
    // from -2.0: -1.769292 after 5 steps, <nil>
}
```

Từ 0,1, các giá trị đoán luân phiên ở gần 1 và gần 0, mỗi vòng lại gần chu trình hơn. Nghiệm thực duy nhất là $-1{,}769292$, và từ $-2$ phương pháp Newton tìm ra nó sau năm bước. Hình động của @fig:rts-newton cho bạn kéo điểm xuất phát dọc theo đa thức bậc ba này. Nó tô bóng những điểm xuất phát mà từ đó phương pháp không bao giờ tới được nghiệm.

::: figure fig:rts-cycle {fig=f5-03-cycle width=1}
Phương pháp Newton với $f(x) = x^3 - 2x + 2$. (a) Từ $x_0 = 0$, tiếp tuyến cắt trục hoành tại 1, và từ 1 tiếp tuyến lại cắt trục tại 0. Hai tiếp tuyến nét đứt tạo thành một vòng mà các giá trị đoán đi theo mãi mãi. Nghiệm thực, tại $-1{,}769$, không bao giờ được tới. (b) Các giá trị đoán theo số thứ tự bước, từ các điểm xuất phát 0,1 và $-2$. Từ 0,1, chúng luân phiên và dần nằm trên chu trình của 0 và 1. Từ $-2$, chúng tới nghiệm sau năm bước.
:::

Cách thất bại thứ ba là điểm xuất phát quá xa. Phương trình Kepler với $e = 0{,}99$ cho thấy điều đó. Xuất phát tại $E_0 = M$, một giá trị đoán tự nhiên, với $M = 0{,}0660$. Tại đó $f' = 1 - 0{,}99\cos E$ chỉ khoảng 0,01. Vì thế bước thứ nhất đi tới 5,44, bước thứ hai tới $-12{,}3$ và bước thứ ba tới 279. Bài kiểm thử `TestStartAtM` thử một nghìn giá trị của $M$ từ 0 đến $\pi$. Điểm xuất phát $E_0 = M$ thất bại với 18 giá trị trong số đó. Cả 18 giá trị đều có $M$ nhỏ hơn 0,44, tức là gần điểm cận nhật.

Một điểm xuất phát tốt hơn sẽ khắc phục được. Với $e \ge 0{,}8$, hàm `Kepler` xuất phát tại $E_0 = \pi$, lấy theo dấu của $M$. Hàm $f$ của Kepler lồi trên $(0, \pi)$ và lõm trên $(-\pi, 0)$. Vì thế từ $\pm\pi$, các giá trị đoán tiến tới nghiệm từ phía xa mà không vượt quá nó. Bài kiểm thử `TestKepler` kiểm tra mọi $e$ tới 0,999 trên toàn bộ khoảng giá trị của $M$:

```go file=examples/F5/roots/kepler.go region=kepler
// Kepler solves Kepler's equation E - e sin E = M for the eccentric anomaly E
// by Newton's method, for 0 <= e < 1. M is first brought into [-π, π], and
// the start is E = M + e sin M for e < 0.8 and E = π (with the sign of M)
// above. It returns E for the M it was given and the number of steps.
func Kepler(m, e float64) (float64, int) {
    k := math.Round(m / (2 * math.Pi))
    m -= 2 * math.Pi * k // now -π <= m <= π
    x := m + e*math.Sin(m)
    if e >= 0.8 {
        x = math.Copysign(math.Pi, m)
    }
    f := func(x float64) float64 { return x - e*math.Sin(x) - m }
    df := func(x float64) float64 { return 1 - e*math.Cos(x) }
    x, n, _ := Newton(f, df, x, 1e-14, 50)
    return x + 2*math.Pi*k, n
}
```

Với sao chổi Encke, hàm cần nhiều nhất 8 bước, và với $e = 0{,}99$ thì nhiều nhất 11 bước. Nhờ nó, sao chổi được đặt vào vị trí trong @fig:rts-opening. Ngày 1 tháng 1 năm 2027, $E = 311{,}81°$ và sao chổi cách Mặt Trời $r = a(1 - e\cos E) = 0{,}9656$ au. Một năm trước đó, sao chổi ở xa, gần điểm viễn nhật, cách 3,80 au, với $E = 212{,}80°$.

Bài học của cả ba cách thất bại là một. Phương pháp Newton là một phương pháp cục bộ: định lí của nó chỉ nói về những điểm xuất phát gần nghiệm. Ở xa nghiệm, nó có thể rơi vào chu trình, chạy ra xa hoặc chia cho không. Nó không báo hiệu gì về rắc rối cho tới khi các bước ngừng ngắn lại. Vậy hãy dùng nó với một điểm xuất phát tốt lấy từ vật lí, hoặc bên trong một khoảng chứa nghiệm như trong @sec:rts-secant.

::: check chk:rts-newton
1. Viết bước Newton cho $f(x) = x^3 - a$, tức là căn bậc ba của $a$. Thực hiện hai bước với $a = 10$ từ $x_0 = 2$.
2. Sai số của một bước Newton là $10^{-4}$, và $C = 0{,}5$. Sai số sau bước tiếp theo là bao nhiêu? Sau hai bước?
3. Với $f(x) = (x - 1)^2$, hãy chứng tỏ rằng bước Newton làm sai số giảm một nửa. Vì sao ở đây sự hội tụ không phải là bậc hai?
:::
