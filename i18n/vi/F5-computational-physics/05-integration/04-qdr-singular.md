---
title: Đầu mút kì dị và khoảng vô hạn
source: content/F5-computational-physics/05-integration/04-qdr-singular.md
source_hash: "4d515db9"
translator: agent
reviewed_by: ""
---

Một con lắc dao động với biên độ lớn có chu kì dài hơn giá trị $2\pi\sqrt{L/g}$ của công thức cho dao động nhỏ. Dài hơn bao nhiêu, khi biên độ là 170°? Câu trả lời là một tích phân có hàm dưới dấu tích phân vô hạn tại một đầu. Các quy tắc ở những mục trước đều giả thiết hàm dưới dấu tích phân là trơn, và ở đây chúng thất bại. Một phép đổi biến sửa lại hàm dưới dấu tích phân trước khi dùng bất kì quy tắc nào.

## Chu kì của con lắc

Xét một con lắc có chiều dài $L$, dao động tới góc $\theta_0$ về mỗi phía. Năng lượng được bảo toàn, nên tại góc $\theta$

$$ \tfrac12 L^2 \dot\theta^2 - gL\cos\theta = -gL\cos\theta_0, $$

tính cho một đơn vị khối lượng. Giải ra tốc độ góc: $\dot\theta = \sqrt{2g/L}\,\sqrt{\cos\theta - \cos\theta_0}$. Một phần tư chu kì là thời gian đi từ $\theta = 0$ tới $\theta_0$, tức là $\int \mathrm{d}\theta/\dot\theta$. Chia chu kì $P$ cho chu kì dao động nhỏ $P_0 = 2\pi\sqrt{L/g}$:

$$ \frac{P}{P_0} = \frac{\sqrt2}{\pi} \int_0^{\theta_0} \frac{\mathrm{d}\theta}{\sqrt{\cos\theta - \cos\theta_0}}. $$ {#eq:qdr-pendulum}

Tại $\theta = \theta_0$, con lắc dừng lại, và hàm dưới dấu tích phân vô hạn. Gần đầu mút đó, $\cos\theta - \cos\theta_0 \approx (\theta_0 - \theta)\sin\theta_0$. Vì vậy hàm dưới dấu tích phân tăng như $1/\sqrt{\theta_0 - \theta}$. Hàm này có tích phân hữu hạn, nên @eq:qdr-pendulum cũng vậy. @fig:qdr-pendulum (a) vẽ hàm dưới dấu tích phân với $\theta_0 = 170°$.

Quy tắc hình thang cần giá trị tại $\theta_0$, mà giá trị này không tồn tại. Quy tắc trung điểm của Tập F3 tránh được hai đầu mút, và phép thử dùng nó, cùng với quy tắc Gauss:

```go file=examples/F5/quad/quad_test.go region=singularexample
func Example_pendulumSingular() {
    // The same ratio as (√2/π) times the integral of 1/√(cos θ - cos θ0) over
    // [0, θ0]: the integrand is infinite at θ0, so the midpoint rule is used.
    th0 := 170 * math.Pi / 180
    f := func(t float64) float64 { return 1 / math.Sqrt(math.Cos(t)-math.Cos(th0)) }
    exact := 2.4393627197
    for _, n := range []int{10, 100, 1000} {
        h := th0 / float64(n)
        s := 0.0
        for i := range n {
            s += f((float64(i) + 0.5) * h)
        }
        fmt.Printf("%4d points: midpoint %10.3e, Gauss %10.3e\n", n,
            math.Sqrt2/math.Pi*h*s-exact, math.Sqrt2/math.Pi*Gauss(f, 0, th0, n)-exact)
    }
    // Output:
    // 10 points: midpoint -3.680e-01, Gauss -1.551e-01
    //  100 points: midpoint -1.130e-01, Gauss -1.612e-02
    // 1000 points: midpoint -3.561e-02, Gauss -1.619e-03
}
```

Các sai số được đo so với tỉ số chính xác 2,4393627197, tìm được ở phần dưới. Với 10 điểm, sai số của quy tắc trung điểm là $-0{,}37$, và với 1000 điểm, nó vẫn còn $-0{,}036$. Tăng số điểm lên mười lần chỉ chia sai số cho $\sqrt{10}$. Khoảng cuối cùng bỏ sót phần lớn chỗ nhọn, và phần diện tích của nó chỉ giảm như $\sqrt{h}$. Quy tắc Gauss làm tốt hơn, với sai số giảm như $1/n$, nhưng 1000 điểm vẫn để lại $-0{,}0016$. Không quy tắc nào đạt được bậc như ở @sec:qdr-trapezoid, vì hàm dưới dấu tích phân không có đạo hàm tại $\theta_0$.

::: figure fig:qdr-pendulum {fig=f5-05-pendulum width=1}
Hàm dưới dấu tích phân của chu kì con lắc với biên độ 170°. (a) Theo góc $\theta$: hàm $1/\sqrt{\cos\theta - \cos\theta_0}$ tăng không giới hạn tại $\theta_0$, ở đây được cắt tại 12. (b) Theo biến mới $\varphi$, với $\sin(\theta/2) = k\sin\varphi$: hàm $1/\sqrt{1 - k^2\sin^2\varphi}$ trơn và đạt đỉnh 11,5 tại $\varphi = \pi/2$.
:::

## Một phép đổi biến

Cách chữa là đổi biến sao cho chỗ nhọn biến mất. Đặt $k = \sin(\theta_0/2)$, và định nghĩa $\varphi$ bởi $\sin(\theta/2) = k\sin\varphi$. Khi $\theta$ chạy từ 0 tới $\theta_0$, $\varphi$ chạy từ 0 tới $\pi/2$. Dùng $\cos\theta = 1 - 2\sin^2(\theta/2)$ cho cả hai góc:

$$ \cos\theta - \cos\theta_0 = 2k^2 - 2k^2\sin^2\varphi = 2k^2\cos^2\varphi. $$

Lấy vi phân hai vế của định nghĩa: $\tfrac12\cos(\theta/2)\,\mathrm{d}\theta = k\cos\varphi\,\mathrm{d}\varphi$. Ở đây $\cos(\theta/2) = \sqrt{1 - k^2\sin^2\varphi}$, nên

$$ \mathrm{d}\theta = \frac{2k\cos\varphi\,\mathrm{d}\varphi}{\sqrt{1 - k^2\sin^2\varphi}}. $$

Chia $\mathrm{d}\theta$ cho $\sqrt{2k^2\cos^2\varphi} = \sqrt2\,k\cos\varphi$. Thừa số $k\cos\varphi$ triệt tiêu, và cùng với nó là số không đã gây ra chỗ nhọn. @eq:qdr-pendulum trở thành

$$ \frac{P}{P_0} = \frac{2}{\pi} \int_0^{\pi/2} \frac{\mathrm{d}\varphi}{\sqrt{1 - k^2\sin^2\varphi}}. $$ {#eq:qdr-pendulum-smooth}

Với $k < 1$, hàm dưới dấu tích phân này trơn (@fig:qdr-pendulum b). Tích phân này là tích phân eliptic đầy đủ $K(k)$. Nó cũng bằng $\pi/2$ chia cho trung bình cộng-nhân của 1 và $\sqrt{1 - k^2}$. Trung bình đó hội tụ sau vài bước, và nó cho tỉ số chính xác dùng trong các phép thử.

::: example ex:qdr-pendulum (Con lắc ở 170°)
Tìm $P/P_0$ với $\theta_0 = 170°$ từ @eq:qdr-pendulum-smooth bằng quy tắc hình thang, quy tắc Simpson và quy tắc Gauss, với từ 4 đến 32 khoảng hoặc điểm.

*Hàm dưới dấu tích phân.* Ở đây $k = \sin 85° = 0{,}996195$. Tại $\varphi = \pi/2$, hàm dưới dấu tích phân bằng $1/\sqrt{1 - k^2} = 1/\cos 85° = 11{,}47$, một đỉnh cao nhưng trơn.

*Bằng máy tính.*

```go file=examples/F5/quad/quad_test.go region=pendulumexample
func Example_pendulum() {
    // The period P over the small-swing period P0 = 2π√(L/g) at the amplitude θ0
    // is (2/π) times the integral of 1/√(1 - k² sin²φ) over [0, π/2], k = sin(θ0/2).
    th0 := 170 * math.Pi / 180
    k := math.Sin(th0 / 2)
    f := func(p float64) float64 { return 1 / math.Sqrt(1-k*k*math.Sin(p)*math.Sin(p)) }
    // the exact value is 1 over the arithmetic-geometric mean of 1 and √(1 - k²)
    a, b := 1.0, math.Sqrt(1-k*k)
    for range 10 {
        a, b = (a+b)/2, math.Sqrt(a*b)
    }
    exact := 1 / a
    fmt.Printf("k = %.6f, P/P0 = %.10f\n", k, exact)
    for _, n := range []int{4, 8, 16, 32} {
        fmt.Printf("%2d panels: trapezoid %10.3e, Simpson %10.3e, Gauss %10.3e\n", n,
            2/math.Pi*Trapezoid(f, 0, math.Pi/2, n)-exact,
            2/math.Pi*Simpson(f, 0, math.Pi/2, n)-exact,
            2/math.Pi*Gauss(f, 0, math.Pi/2, n)-exact)
    }
    // Output:
    // k = 0.996195, P/P0 = 2.4393627197
    //  4 panels: trapezoid  3.818e-01, Simpson  4.787e-02, Gauss  1.129e-02
    //  8 panels: trapezoid  5.869e-02, Simpson -4.901e-02, Gauss  1.592e-03
    // 16 panels: trapezoid  2.473e-03, Simpson -1.627e-02, Gauss  1.630e-05
    // 32 panels: trapezoid  6.565e-06, Simpson -8.155e-04, Gauss -3.720e-11
}
```

*Kết quả.* Con lắc ở 170° có chu kì dài gấp 2,4394 lần chu kì dao động nhỏ. Với 32 điểm, sai số của quy tắc Gauss là $4 \times 10^{-11}$, còn sai số của quy tắc hình thang là $7 \times 10^{-6}$.

*Kiểm tra.* Quy tắc Gauss tốt nhất ở mọi hàng. Từ 16 khoảng trở đi, quy tắc hình thang thắng quy tắc Simpson, giống như với $Z$ ở @sec:qdr-romberg. Hàm dưới dấu tích phân của @eq:qdr-pendulum-smooth đối xứng qua $\varphi = \pi/2$ và có chu kì $\pi$. Vì vậy quy tắc hình thang trên $[0; \pi/2]$ bằng một nửa quy tắc hình thang trên trọn một chu kì. Với biên độ nhỏ, $k$ nhỏ, và tỉ số gần bằng $1 + \theta_0^2/16$ (@exr:qdr-small-swing).
:::

## Khoảng vô hạn

Định luật Planck cho năng lượng của bức xạ vật đen trong mỗi dải tần số. Năng lượng toàn phần trong một đơn vị thể tích cần tích phân trên mọi tần số. Gọi $x$ là năng lượng của một photon chia cho $k_\mathrm{B}$ nhân với nhiệt độ. Khi đó tích phân là

$$ \int_0^\infty \frac{x^3}{e^x - 1}\,\mathrm{d}x = \frac{\pi^4}{15} = 6.493939. $$ {#eq:qdr-planck}

Con số đó quyết định hằng số trong định luật Stefan-Boltzmann. Định luật này nói rằng một vật đen bức xạ tỉ lệ với lũy thừa bậc bốn của nhiệt độ [@stefan1879]. Nhiệt dung của chất rắn trong mô hình Debye có một tích phân cùng loại. Ở nhiệt độ thấp, cận trên của nó tiến ra vô cùng, và nhiệt dung tăng như lập phương của nhiệt độ [@debye1912].

Không quy tắc nào lấy mẫu được trên một khoảng vô hạn. Có hai cách chữa. Cách thứ nhất cắt khoảng tại một giá trị $L$ nào đó và bỏ phần đuôi. Với $x$ lớn, hàm dưới dấu tích phân gần bằng $x^3 e^{-x}$, nên phần đuôi gần bằng $(L^3 + 3L^2 + 6L + 6)e^{-L}$. Cách thứ hai biến khoảng vô hạn thành một khoảng hữu hạn. Với $x = u/(1 - u)$, $u$ chạy từ 0 tới 1, và $\mathrm{d}x = \mathrm{d}u/(1 - u)^2$. Hàm dưới dấu tích phân cũng cần được xử lí cẩn thận tại $x = 0$, nơi nó có dạng $0/0$. Giới hạn của nó tại đó bằng 0, và hàm `math.Expm1` tính $e^x - 1$ mà không mất chữ số như ở @sec:flt-cancellation. Phép thử dùng cả hai cách:

```go file=examples/F5/quad/quad_test.go region=planckexample
func Example_planck() {
    // the integral of x³/(eˣ - 1) over [0, ∞) is π⁴/15
    f := func(x float64) float64 {
        if x == 0 {
            return 0
        }
        return x * x * x / math.Expm1(x)
    }
    exact := math.Pow(math.Pi, 4) / 15
    fmt.Printf("pi^4/15 = %.6f\n", exact)
    for _, top := range []float64{10, 20, 30} {
        fmt.Printf("cut at %2.0f, 20 points: error %10.3e\n", top, Gauss(f, 0, top, 20)-exact)
    }
    // x = u/(1 - u) maps [0, 1) onto [0, ∞), with dx = du/(1 - u)²
    g := func(u float64) float64 { return f(u/(1-u)) / ((1 - u) * (1 - u)) }
    for _, n := range []int{8, 16, 32} {
        fmt.Printf("substitution, %2d points: error %10.3e\n", n, Gauss(g, 0, 1, n)-exact)
    }
    // Output:
    // pi^4/15 = 6.493939
    // cut at 10, 20 points: error -6.202e-02
    // cut at 20, 20 points: error -1.922e-05
    // cut at 30, 20 points: error -4.340e-09
    // substitution,  8 points: error -3.293e-01
    // substitution, 16 points: error  5.937e-03
    // substitution, 32 points: error -2.960e-06
}
```

Khi cắt tại $L = 10$, sai số chính là phần đuôi, $-0{,}062$. Tại $L = 20$, phần đuôi là $1{,}9 \times 10^{-5}$, và tại $L = 30$, sai số là $4 \times 10^{-9}$. Tích phân sau phép biến đổi không cần đoán $L$. Hàm dưới dấu tích phân của nó giảm dốc gần $u = 1$, nên nó cần 32 điểm để đạt $3 \times 10^{-6}$. Ở đây cách cắt thắng, vì phần đuôi đã biết. Khi phần đuôi chưa biết, phép biến đổi cho một kết quả không phụ thuộc vào cách chọn $L$.

Quy tắc chung cho cả hai trường hợp: trước khi chọn quy tắc, hãy nhìn hàm dưới dấu tích phân. Loại bỏ chỗ nhọn hay khoảng vô hạn bằng một phép đổi biến, hoặc bằng cách tính chính xác một phần đã biết. Khi đó các quy tắc của chương này đạt đủ bậc của chúng.

::: check chk:qdr-singular
1. Gần $\theta_0$, hàm dưới dấu tích phân của @eq:qdr-pendulum xấp xỉ bằng $1/\sqrt{(\theta_0 - \theta)\sin\theta_0}$. Lấy tích phân hàm này từ $\theta_0 - h$ tới $\theta_0$.
2. Tìm $P/P_0$ với $\theta_0 = 10°$ từ $1 + \theta_0^2/16$, với $\theta_0$ tính bằng radian.
3. Với phép thế $x = u/(1 - u)$, hàm dưới dấu tích phân của $\int_0^\infty e^{-x}\,\mathrm{d}x$ theo $u$ là gì? Nó có trơn tại $u = 1$ không?
:::
