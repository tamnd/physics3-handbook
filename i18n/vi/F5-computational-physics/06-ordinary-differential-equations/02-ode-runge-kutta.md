---
title: Các phương pháp Runge-Kutta
source: content/F5-computational-physics/06-ordinary-differential-equations/02-ode-runge-kutta.md
source_hash: "b7ec107f"
translator: agent
reviewed_by: ""
---

Sai số của phương pháp Euler chỉ giảm tỉ lệ thuận với độ dài bước. Trên quỹ đạo của sao chổi Encke, sau 77 248 bước nó vẫn còn lệch 0,45 au. Muốn sai số chỉ còn $2{,}2 \times 10^{-8}$ au thì cần cỡ $1{,}6 \times 10^{12}$ bước, và sai số làm tròn của ngần ấy phép cộng (Chương 2) sẽ làm hỏng kết quả trước đã. Cách chữa là dùng một độ dốc tốt hơn. Năm 1895, Carl Runge đề xuất lấy độ dốc tại điểm giữa của bước [@runge1895]. Năm 1901, Wilhelm Kutta phát triển ý tưởng đó thành bốn độ dốc [@kutta1901].

## Phương pháp điểm giữa

Đi nửa bước Euler để ước lượng trạng thái tại điểm giữa của bước. Tính độ dốc ở đó, rồi đi theo độ dốc ấy cho cả bước:

$$ \mathbf{k}_1 = \mathbf{f}(t_n, \mathbf{y}_n), \qquad \mathbf{k}_2 = \mathbf{f}\bigl(t_n + \tfrac{h}{2}, \mathbf{y}_n + \tfrac{h}{2}\mathbf{k}_1\bigr), \qquad \mathbf{y}_{n+1} = \mathbf{y}_n + h\,\mathbf{k}_2. $$ {#eq:ode-midpoint}

Vì sao cách này tốt hơn? Ta xét một phương trình; với một hệ, lập luận cũng vậy, cho từng thành phần một. Kí hiệu $f$, $f_t$ và $f_y$ là $f$ và các đạo hàm riêng của nó tại $(t_n, y_n)$. Các bước như sau:

- Nghiệm đúng có chuỗi Taylor $y(t_n + h) = y_n + h y' + \tfrac12 h^2 y'' + O(h^3)$.
- Ở đây $y' = f$. Áp dụng quy tắc đạo hàm hàm hợp cho $f(t, y(t))$, ta được $y'' = f_t + f_y f$.
- Vậy nghiệm đúng là $y_n + h f + \tfrac12 h^2 (f_t + f_y f) + O(h^3)$.
- Khai triển $k_2$ đến bậc nhất theo $h$. Ta được $f + \tfrac12 h f_t + \tfrac12 h k_1 f_y + O(h^2)$, với $k_1 = f$.
- Do đó bước tính cho $y_n + h k_2 = y_n + h f + \tfrac12 h^2 (f_t + f_y f) + O(h^3)$.

Hai biểu thức trùng nhau đến số hạng chứa $h^2$. Sai số của một bước có bậc $h^3$, còn sai số toàn cục có bậc $h^2$. Phương pháp điểm giữa có *bậc 2*, với giá phải trả là hai lần tính độ dốc cho mỗi bước.

## Phương pháp bậc 4

Phương pháp của Kutta lấy bốn độ dốc: một ở đầu bước, hai ở điểm giữa và một ở cuối bước. Mỗi độ dốc được dùng để đi tới điểm lấy độ dốc tiếp theo:

$$ \begin{aligned} \mathbf{k}_1 &= \mathbf{f}(t_n, \mathbf{y}_n), & \mathbf{k}_2 &= \mathbf{f}\bigl(t_n + \tfrac{h}{2}, \mathbf{y}_n + \tfrac{h}{2}\mathbf{k}_1\bigr), \\ \mathbf{k}_3 &= \mathbf{f}\bigl(t_n + \tfrac{h}{2}, \mathbf{y}_n + \tfrac{h}{2}\mathbf{k}_2\bigr), & \mathbf{k}_4 &= \mathbf{f}(t_n + h, \mathbf{y}_n + h\,\mathbf{k}_3), \\ \mathbf{y}_{n+1} &= \mathbf{y}_n + \tfrac{h}{6}\bigl(\mathbf{k}_1 + 2\mathbf{k}_2 + 2\mathbf{k}_3 + \mathbf{k}_4\bigr). & & \end{aligned} $$ {#eq:ode-rk4}

@fig:ode-rk4 (a) vẽ bốn độ dốc của một bước. Các trọng số 1, 2, 2 và 1 chia cho 6 lấy từ quy tắc Simpson. Khi $\mathbf{f}$ không phụ thuộc $\mathbf{y}$, hai độ dốc ở giữa bằng nhau. Khi đó @eq:ode-rk4 trở thành quy tắc Simpson @eq:qdr-simpson cho $\int \mathbf{f}\,\mathrm{d}t$ trên một cặp khoảng.

::: figure fig:ode-rk4 {fig=f5-06-rk4 width=1}
Phương pháp Runge-Kutta cổ điển. (a) Một bước của $y' = y$ từ $y(0) = 1$ với $h = 1$. Đường cong là nghiệm đúng $e^t$. Các đoạn ngắn chỉ bốn độ dốc tại nơi chúng được lấy. $k_1 = 1$ ở đầu bước, $k_2 = 1{,}5$ và $k_3 = 1{,}75$ ở điểm giữa, $k_4 = 2{,}75$ ở cuối bước. Bước tính dừng tại 2,7083, so với $e = 2{,}7183$. (b) Sai số tại $t = 10$ của dao động tử điều hoà theo độ dài bước, với phương pháp Euler, phương pháp điểm giữa và RK4, trên các thang logarit. Các đường dẫn có độ dốc 1, 2 và 4.
:::

Với $\mathbf{f}$ tổng quát, đòi hỏi khớp chuỗi Taylor đến $h^4$ cho tám điều kiện lên các hệ số của phương pháp. @eq:ode-rk4 thoả mãn cả tám [@hairer1993]. Kết quả này chỉ đúng khi có điều kiện. Giả sử $\mathbf{f}$ có các đạo hàm riêng liên tục đến cấp 4 và thoả mãn điều kiện Lipschitz với hằng số $L$. Khi đó sai số tại một thời điểm cố định $T$ không vượt quá $C h^4$, trong đó $C$ tăng theo $T$ như $e^{L(T - t_0)}$. RK4 có *bậc 4*, với giá là bốn lần tính độ dốc cho mỗi bước.

Có một trường hợp kiểm tra được bằng tay: phương trình tuyến tính $y' = \lambda y$. Đặt $z = h\lambda$. Mỗi độ dốc bằng $\lambda$ nhân với một bội của $y_n$:

- $k_1 = \lambda y_n$;
- $k_2 = \lambda\bigl(1 + \tfrac12 z\bigr) y_n$;
- $k_3 = \lambda\bigl(1 + \tfrac12 z + \tfrac14 z^2\bigr) y_n$;
- $k_4 = \lambda\bigl(1 + z + \tfrac12 z^2 + \tfrac14 z^3\bigr) y_n$.

Thay chúng vào dòng cuối của @eq:ode-rk4. Biểu thức trong ngoặc $k_1 + 2k_2 + 2k_3 + k_4$ bằng $\lambda\bigl(6 + 3z + z^2 + \tfrac14 z^3\bigr) y_n$. Nhân với $h/6$ rồi cộng thêm $y_n$:

$$ y_{n+1} = \Bigl(1 + z + \frac{z^2}{2} + \frac{z^3}{6} + \frac{z^4}{24}\Bigr) y_n. $$ {#eq:ode-rk4-linear}

Biểu thức trong ngoặc chính là chuỗi Taylor của thừa số đúng $e^z$, cắt sau $z^4$. Số hạng đầu tiên bị bỏ sót là $z^5/120$, có bậc $h^5$.

Mã Go viết lại @eq:ode-midpoint và @eq:ode-rk4 theo từng dòng:

```go file=examples/F5/rk4/rk4.go region=rk
// Midpoint takes half an Euler step to find the slope at the middle,
// k2 = f(t + h/2, y + h k1/2), and follows that slope for the whole step.
func Midpoint(f Func, t float64, y []float64, h float64) []float64 {
    k1 := slope(f, t, y)
    k2 := slope(f, t+h/2, along(y, h/2, k1))
    return along(y, h, k2)
}

// Step is the classical Runge-Kutta step of order 4. It takes four slopes:
// one at the start, two at the middle and one at the end. It follows their
// mean with the weights 1, 2, 2, 1.
func Step(f Func, t float64, y []float64, h float64) []float64 {
    k1 := slope(f, t, y)
    k2 := slope(f, t+h/2, along(y, h/2, k1))
    k3 := slope(f, t+h/2, along(y, h/2, k2))
    k4 := slope(f, t+h, along(y, h, k3))
    out := make([]float64, len(y))
    for i := range y {
        out[i] = y[i] + h*(k1[i]+2*k2[i]+2*k3[i]+k4[i])/6
    }
    return out
}
```

::: example ex:ode-oscillator (RK4 cho dao động tử điều hoà)
Tích phân $y'' = -y$ từ $y = 1$ và $v = y' = 0$ đến $t = 10$, bằng phương pháp Euler, phương pháp điểm giữa và RK4. Dùng các bước từ 0,2 giảm dần đến 0,0125. Nghiệm đúng là $y = \cos t$.

*Bằng tay, một bước.* Lấy $h = 0{,}1$. Trạng thái là $(y, v)$ và độ dốc là $(v, -y)$. Khi đó:

- $\mathbf{k}_1 = (0, -1)$;
- trạng thái $(1, -0{,}05)$ cho $\mathbf{k}_2 = (-0{,}05, -1)$;
- trạng thái $(0{,}9975, -0{,}05)$ cho $\mathbf{k}_3 = (-0{,}05, -0{,}9975)$;
- trạng thái $(0{,}995, -0{,}09975)$ cho $\mathbf{k}_4 = (-0{,}09975, -0{,}995)$.

Bước tính cho $y_1 = 1 + (0{,}1/6)(0 - 0{,}1 - 0{,}1 - 0{,}09975) = 0{,}99500417$. Nó cho $v_1 = (0{,}1/6)(-1 - 2 - 1{,}995 - 0{,}995) = -0{,}09983333$. Các giá trị đúng là $\cos 0{,}1 = 0{,}99500417$ và $-\sin 0{,}1 = -0{,}09983342$. Sai số của $v_1$ là $8{,}3 \times 10^{-8}$, đúng bằng $h^5/120$, số hạng đầu tiên mà @eq:ode-rk4-linear bỏ sót.

*Bằng máy tính.* Kiểm thử in ra sai số của $y(10)$ với mỗi phương pháp, và tỉ số giữa mỗi sai số với sai số ở dòng trước:

```go file=examples/F5/rk4/rk4_test.go region=oscillator
func ExampleStep() {
    osc := func(t float64, y, dy []float64) { dy[0], dy[1] = y[1], -y[0] }
    fmt.Println("h       Euler error  ratio  midpoint error  ratio  RK4 error  ratio")
    var last [3]float64
    for _, h := range []float64{0.2, 0.1, 0.05, 0.025, 0.0125} {
        fmt.Printf("%6.4f", h)
        for i, m := range []Method{Euler, Midpoint, Step} {
            y := Fixed(m, osc, 0, []float64{1, 0}, h, int(math.Round(10/h)))
            e := y[0] - math.Cos(10)
            if h == 0.2 && i < 2 {
                fmt.Printf("  %10.3e       ", e)
            } else if h == 0.2 {
                fmt.Printf("  %10.3e", e)
            } else {
                fmt.Printf("  %10.3e  %5.2f", e, last[i]/e)
            }
            last[i] = e
        }
        fmt.Println()
    }
    // Output:
    // h       Euler error  ratio  midpoint error  ratio  RK4 error  ratio
    // 0.2000  -1.567e+00          2.957e-02         -5.294e-05
    // 0.1000  -5.698e-01   2.75   8.117e-03   3.64  -3.935e-06  13.45
    // 0.0500  -2.438e-01   2.34   2.142e-03   3.79  -2.649e-07  14.86
    // 0.0250  -1.130e-01   2.16   5.507e-04   3.89  -1.714e-08  15.46
    // 0.0125  -5.441e-02   2.08   1.396e-04   3.94  -1.089e-09  15.74
}
```

*Kiểm tra.* Các tỉ số tiến tới 2, 4 và 16, ứng với các bậc 1, 2 và 4. Với $h = 0{,}1$, RK4 lệch $3{,}9 \times 10^{-6}$, còn phương pháp Euler lệch 0,57. RK4 với $h = 0{,}2$ dùng 200 lần tính độ dốc, còn phương pháp điểm giữa với $h = 0{,}0125$ dùng 1600 lần. Vậy mà cách thứ nhất vẫn gần giá trị đúng hơn: $5{,}3 \times 10^{-5}$ so với $1{,}4 \times 10^{-4}$.
:::

Biên độ cũng kể lại câu chuyện của @eq:ode-euler-growth. Dao động tử có $\lambda = \pm i$, nên $z = \pm ih$. Khi đó độ lớn của thừa số trong @eq:ode-rk4-linear thoả mãn

$$ \Bigl|1 + z + \frac{z^2}{2} + \frac{z^3}{6} + \frac{z^4}{24}\Bigr|^2 = 1 - \frac{h^6}{72} + \frac{h^8}{576} \qquad (z = ih). $$

Với RK4, biên độ co lại khoảng $h^6/144$ sau mỗi bước. Với $h = 0{,}1$, 100 bước tới $t = 10$ làm mất $6{,}9 \times 10^{-7}$ biên độ. Phần lớn sai số của RK4 trong bảng là độ trễ pha, không phải sự hụt biên độ. Phương pháp điểm giữa có thừa số $1 + h^4/4$ thay cho $1 + h^2$, nên biên độ của nó tăng, dù chậm hơn nhiều so với phương pháp Euler.

## Cái giá phải trả

Một bước RK4 tốn bốn lần tính độ dốc, một bước của phương pháp điểm giữa tốn hai lần. So sánh công bằng là so sánh khi cùng chi phí. Trên quỹ đạo của sao chổi Encke, với bước cố định trong một chu kì:

```go file=examples/F5/rk4/rk4_test.go region=rk4orbit
func ExampleStep_orbit() {
    mu, y0, p := Encke()
    fmt.Println("steps    h (days)  midpoint error (au)  RK4 error (au)")
    for _, n := range []int{1207, 2414, 4828, 9656, 19312} {
        h := p / float64(n)
        ym := Fixed(Midpoint, Kepler(mu), 0, y0, h, n)
        yr := Fixed(Step, Kepler(mu), 0, y0, h, n)
        fmt.Printf("%6d  %10.4f  %16.3e  %15.3e\n", n, h,
            math.Hypot(ym[0]-y0[0], ym[1]-y0[1]), math.Hypot(yr[0]-y0[0], yr[1]-y0[1]))
    }
    // Output:
    // steps    h (days)  midpoint error (au)  RK4 error (au)
    //   1207      0.9998         6.319e-01        5.379e-04
    //   2414      0.4999         1.952e-01        2.940e-05
    //   4828      0.2499         5.146e-02        1.708e-06
    //   9656      0.1250         1.311e-02        1.027e-07
    //  19312      0.0625         3.304e-03        6.292e-09
}
```

RK4 với 1207 bước dùng 4828 lần tính độ dốc và trượt điểm cận nhật $5{,}4 \times 10^{-4}$ au. Phương pháp điểm giữa với 2414 bước dùng đúng 4828 lần tính độ dốc ấy nhưng trượt 0,195 au, lớn hơn khoảng 360 lần. Mỗi lần chia đôi bước, sai số của RK4 giảm 18,3; 17,2; 16,6 và 16,3 lần, nên tỉ số tiến tới 16. Trên quỹ đạo này, mỗi lần tính độ dốc rất rẻ. Với sao chổi chịu hút bởi Mặt Trời và các hành tinh, mỗi lần tính độ dốc phải cộng lực hút của 45 cặp vật. Khi đó số lần tính độ dốc chính là chi phí.

::: example ex:ode-step-tolerance (Bước cho sai số $10^{-8}$)
Tìm bước cố định của RK4 để theo sao chổi Encke hết một vòng quỹ đạo với sai số vị trí dưới $10^{-8}$ của $a$. Với $a = 2{,}2182116$ au, con số đó là $2{,}218 \times 10^{-8}$ au.

*Ước lượng.* Dòng cuối của bảng có sai số $6{,}292 \times 10^{-9}$ au với $h = 0{,}0625$ ngày. Sai số tỉ lệ với $h^4$, nên bước có thể tăng lên theo thừa số $(2{,}218 \times 10^{-8}/6{,}292 \times 10^{-9})^{1/4} = 1{,}370$. Ta được $h = 0{,}0856$ ngày, tức là $1206{,}71/0{,}0856 = 14\,100$ bước.

*Bằng máy tính.*

```go file=examples/F5/rk4/rk4_test.go region=steptol
func ExampleFixed() {
    mu, y0, p := Encke()
    a := 2.2182116
    for _, n := range []int{14100, 14200} {
        y := Fixed(Step, Kepler(mu), 0, y0, p/float64(n), n)
        e := math.Hypot(y[0]-y0[0], y[1]-y0[1])
        fmt.Printf("%d steps of %.4f days: error %.3e au, %.3e of a\n", n, p/float64(n), e, e/a)
    }
    // Output:
    // 14100 steps of 0.0856 days: error 2.231e-08 au, 1.006e-08 of a
    // 14200 steps of 0.0850 days: error 2.169e-08 au, 9.776e-09 of a
}
```

*Kiểm tra.* 14 100 bước hụt một chút: $1{,}006 \times 10^{-8}$ của $a$. 14 200 bước, mỗi bước 0,0850 ngày, đạt $9{,}78 \times 10^{-9}$. Vậy bước cố định cần khoảng 14 200 bước và 56 800 lần tính độ dốc. Bước nào cũng ngắn như điểm cận nhật đòi hỏi, kể cả khi sao chổi ở xa và chuyển động chậm. @sec:ode-adaptive loại bỏ sự lãng phí đó.
:::

::: check chk:ode-runge-kutta
1. Thực hiện một bước điểm giữa cho $y' = -2y$ từ $y(0) = 1$ với $h = 0{,}1$. So sánh với bước Euler và với $e^{-0{,}2}$.
2. Một phương pháp cho sai số $3{,}2 \times 10^{-5}$ với bước $h$ và $2{,}0 \times 10^{-6}$ với bước $h/2$. Bậc của nó là bao nhiêu?
3. Phương pháp điểm giữa trở thành gì khi $f$ chỉ phụ thuộc $t$?
:::
