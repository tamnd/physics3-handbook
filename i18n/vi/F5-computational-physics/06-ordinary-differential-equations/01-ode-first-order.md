---
title: Hệ phương trình cấp một
source: content/F5-computational-physics/06-ordinary-differential-equations/01-ode-first-order.md
source_hash: "224fe438"
translator: agent
reviewed_by: ""
---

Định luật II Newton cho ta gia tốc, tức đạo hàm cấp hai của vị trí. Các phương pháp trong chương này chỉ làm việc với những phương trình chứa đạo hàm cấp một. Mục này đưa mọi phương trình chuyển động về dạng đó, xét xem khi nào bài toán có nghiệm, rồi nhắc lại phương pháp đơn giản nhất để tính nghiệm.

## Trạng thái

Con lắc có chiều dài $l$ tuân theo phương trình

$$ \frac{\mathrm{d}^2\theta}{\mathrm{d}t^2} = -\frac{g}{l}\sin\theta. $$

Đặt vận tốc góc $\omega = \mathrm{d}\theta/\mathrm{d}t$. Khi đó, một phương trình cấp hai trở thành hai phương trình cấp một:

$$ \frac{\mathrm{d}\theta}{\mathrm{d}t} = \omega, \qquad \frac{\mathrm{d}\omega}{\mathrm{d}t} = -\frac{g}{l}\sin\theta. $$ {#eq:ode-pendulum}

Cặp $(\theta, \omega)$ là *trạng thái* của con lắc. Biết trạng thái tại một thời điểm, hai phương trình trên cho ta tốc độ biến thiên của nó, và do đó cho trạng thái ngay sau đó một chút. Gom các số của trạng thái vào một vectơ $\mathbf{y}$ và dùng dấu phẩy trên để chỉ $\mathrm{d}/\mathrm{d}t$. Mọi hệ loại này đều có dạng

$$ \mathbf{y}' = \mathbf{f}(t, \mathbf{y}), \qquad \mathbf{y}(t_0) = \mathbf{y}_0. $$ {#eq:ode-system}

Phương trình thứ hai là *điều kiện ban đầu*. Hai phương trình cùng nhau tạo thành một *bài toán giá trị ban đầu*.

Cách làm này dùng được cho mọi cấp. Một phương trình cấp $n$ với một ẩn cho ta $n$ phương trình cấp một. Ẩn và $n - 1$ đạo hàm đầu tiên của nó hợp thành trạng thái. Chương này dùng ba hệ:

- Con lắc, @eq:ode-pendulum, có trạng thái gồm 2 số.
- Một quả bóng bay trong không khí chịu trọng lực và lực cản ngược chiều vận tốc $\mathbf{v}$. Với lực cản tăng theo bình phương tốc độ, ta có $\mathbf{r}' = \mathbf{v}$ và $\mathbf{v}' = \mathbf{g} - (k/m)|\mathbf{v}|\mathbf{v}$. Trong một mặt phẳng thẳng đứng, trạng thái gồm 4 số: hai toạ độ và hai thành phần vận tốc.
- Một sao chổi quay quanh Mặt Trời tuân theo $\mathbf{r}' = \mathbf{v}$ và $\mathbf{v}' = -\mu\mathbf{r}/r^3$, với $\mu = GM$ của Mặt Trời. Trong mặt phẳng quỹ đạo, trạng thái gồm 4 số; trong không gian là 6 số.

$N$ vật hút lẫn nhau cần $6N$ số. Sao chổi cùng Mặt Trời và tám hành tinh có trạng thái gồm 60 số.

Thời gian $t$ chỉ xuất hiện ở vế phải khi có một tác nhân bên ngoài cưỡng bức hệ, chẳng hạn một lực tuần hoàn. Trong chương này không hệ nào bị cưỡng bức, nhưng chương trình vẫn cho phép điều đó. Trong Go, một hệ là một hàm ghi độ dốc $\mathbf{f}(t, \mathbf{y})$ vào một slice:

```go file=examples/F5/rk4/rk4.go region=types
// Func is the right side of the system y' = f(t, y). It writes f(t, y) into
// dy, which has the length of y.
type Func func(t float64, y, dy []float64)

// Method takes one step of the length h from (t, y) and returns the new state.
type Method func(f Func, t float64, y []float64, h float64) []float64
```

Quỹ đạo của một sao chổi quanh riêng Mặt Trời, trong mặt phẳng quỹ đạo, được viết như sau:

```go file=examples/F5/rk4/systems.go region=kepler
// Kepler returns the right side of the motion of a comet about the Sun by itself,
// in the plane of the orbit, for the state (x, y, vx, vy):
// d²r/dt² = -mu r/|r|³, with mu = GM of the Sun.
func Kepler(mu float64) Func {
    return func(t float64, y, dy []float64) {
        r2 := y[0]*y[0] + y[1]*y[1]
        s := -mu / (r2 * math.Sqrt(r2))
        dy[0], dy[1] = y[2], y[3]
        dy[2], dy[3] = s*y[0], s*y[1]
    }
}
```

## Khi nào có nghiệm?

Trước khi để chương trình tính nghiệm, ta nên hỏi nghiệm có tồn tại không, và nếu có thì có duy nhất không. Một định lí trả lời cả hai câu hỏi (math3:N1). Giả sử $\mathbf{f}$ liên tục gần $(t_0, \mathbf{y}_0)$. Giả sử thêm rằng ở đó nó thoả mãn *điều kiện Lipschitz* theo $\mathbf{y}$:

$$ |\mathbf{f}(t, \mathbf{y}) - \mathbf{f}(t, \mathbf{z})| \le L\,|\mathbf{y} - \mathbf{z}| $$ {#eq:ode-lipschitz}

với một hằng số $L$ nào đó. Khi đó bài toán giá trị ban đầu có đúng một nghiệm trên một khoảng nào đó quanh $t_0$. Một hàm $\mathbf{f}$ có các đạo hàm riêng theo $\mathbf{y}$ liên tục thì thoả mãn điều kiện này trên mọi miền đóng và bị chặn. Khi đó hằng số $L$ là một cận trên của các đạo hàm ấy.

Nếu thiếu điều kiện này, nghiệm có thể không duy nhất. Phương trình $y' = 3y^{2/3}$ với $y(0) = 0$ có nghiệm $y = 0$. Nó cũng có nghiệm $y = t^3$, vì $(t^3)' = 3t^2 = 3(t^3)^{2/3}$. Vế phải có đạo hàm vô hạn tại $y = 0$, nên định lí không áp dụng được. Một chương trình xuất phát từ $y = 0$ thấy độ dốc bằng 0 ở đó và cứ đứng yên tại 0. Nó không hề báo rằng còn một nghiệm thứ hai.

Khoảng mà định lí bảo đảm cũng có thể ngắn. Phương trình $y' = y^2$ với $y(0) = 1$ có nghiệm $y = 1/(1 - t)$, nghiệm này tiến ra vô hạn tại $t = 1$ (@exr:ode-blowup). Điểm yếu của lực hấp dẫn nằm ở $r = 0$, nơi lực trở nên vô hạn. Định lí vẫn đúng chừng nào chưa có hai vật nào gặp nhau. Với một sao chổi không bao giờ đi vào bên trong Mặt Trời, nghiệm tồn tại với mọi thời gian.

## Phương pháp Euler

Chương 1 đã dùng phương pháp đơn giản nhất này trong vòng lặp của quả bóng rơi (@sec:gop-types-functions), và Tập F3 đã dẫn ra nó (@sec:fod-euler). Phương pháp này lấy độ dốc ở đầu bước và giữ nguyên nó suốt cả bước:

$$ \mathbf{y}_{n+1} = \mathbf{y}_n + h\,\mathbf{f}(t_n, \mathbf{y}_n), \qquad t_{n+1} = t_n + h. $$ {#eq:ode-euler}

Ở đây $h$ là độ dài bước và $\mathbf{y}_n$ là trạng thái tính được tại thời điểm $t_n$. Trong chương trình của chương này, mỗi phương pháp thực hiện một bước, còn `Fixed` lặp lại bước đó:

```go file=examples/F5/rk4/rk4.go region=euler
// Euler follows the slope at the start for the whole step: y + h k1, with
// k1 = f(t, y).
func Euler(f Func, t float64, y []float64, h float64) []float64 {
    return along(y, h, slope(f, t, y))
}
```

```go file=examples/F5/rk4/rk4.go region=fixed
// Fixed takes n steps of the method m with the step h from (t0, y0) and
// returns the state at t0 + n h.
func Fixed(m Method, f Func, t0 float64, y0 []float64, h float64, n int) []float64 {
    y := y0
    for i := range n {
        y = m(f, t0+float64(i)*h, y, h)
    }
    return y
}
```

Sai số đến từ đâu? Khai triển nghiệm đúng quanh $t_n$ theo định lí Taylor:

$$ \mathbf{y}(t_n + h) = \mathbf{y}(t_n) + h\,\mathbf{y}'(t_n) + \frac{h^2}{2}\mathbf{y}''(t_n) + \dots $$

Hai số hạng đầu chính là bước Euler, vì $\mathbf{y}' = \mathbf{f}$. Vậy mỗi bước bỏ đi số hạng $h^2\mathbf{y}''/2$. Đó là *sai số địa phương*, tức sai số của một bước khi xuất phát từ một trạng thái đúng. Một lượt chạy tới thời điểm cố định $T$ cần $(T - t_0)/h$ bước. Nếu các sai số địa phương chỉ cộng dồn lại, sai số ở cuối sẽ vào khoảng $(T - t_0)/h$ lần $h^2\mathbf{y}''/2$, tức cỡ $h$.

Nhưng các sai số không chỉ cộng dồn. Một sai số mắc phải từ sớm đẩy nghiệm sang một đường cong lân cận, và đường cong đó có thể tách xa dần đường cong đúng. Hằng số Lipschitz chặn tốc độ tách xa ấy. Giả sử $\mathbf{f}$ thoả mãn @eq:ode-lipschitz với hằng số $L$, và $|\mathbf{y}''| \le M$ trên $[t_0; T]$. Khi đó tại mọi bước, phương pháp Euler có *sai số toàn cục*

$$ |\mathbf{y}_n - \mathbf{y}(t_n)| \le \frac{M h}{2L}\Bigl(e^{L(t_n - t_0)} - 1\Bigr) $$ {#eq:ode-euler-bound}

[@hairer1993]. Cận này cỡ $h$, nên phương pháp Euler có *bậc 1*. Thừa số $e^{L(t_n - t_0)}$ của nó cảnh báo rằng sai số có thể tăng nhanh khi lượt chạy kéo dài.

## Phương pháp Euler cho con lắc và cho quỹ đạo

Trước hết, xét con lắc dao động với biên độ nhỏ, khi đó $\sin\theta \approx \theta$. Chọn đơn vị sao cho $g/l = 1$, và viết $y$ thay cho $\theta$, $v$ thay cho $\omega$. Hệ trở thành $y' = v$ và $v' = -y$, và một bước Euler có dạng

$$ y_{n+1} = y_n + h v_n, \qquad v_{n+1} = v_n - h y_n. $$

Bình phương hai phương trình rồi cộng lại. Các số hạng chéo $2h y_n v_n$ và $-2h v_n y_n$ triệt tiêu nhau. Còn lại

$$ y_{n+1}^2 + v_{n+1}^2 = (1 + h^2)(y_n^2 + v_n^2). $$ {#eq:ode-euler-growth}

Năng lượng $(y^2 + v^2)/2$ tăng theo thừa số $1 + h^2$ sau mỗi bước, dù bước dài hay ngắn. Với $h = 0{,}1$, 100 bước tới $t = 10$ nhân biên độ lên $1{,}01^{50} = 1{,}645$ lần. Bước ngắn hơn làm sự tăng chậm lại, nhưng không bao giờ chặn được nó.

Con lắc đầy đủ, @eq:ode-pendulum, cũng vậy. @fig:ode-euler (a) vẽ trạng thái của nó trong mặt phẳng $\theta$, $\omega$. Chuyển động đúng chạy vòng quanh một đường cong kín, còn phương pháp Euler xoắn ốc ra ngoài. Thả con lắc không vận tốc đầu từ $\theta = 1$ rad, với $g/l = 1\ \mathrm{s^{-2}}$ và $h = 0{,}1$ s, thì sau 100 bước năng lượng tính trên một đơn vị $m l^2$ tăng từ 0,460 lên 0,999 $\mathrm{s^{-2}}$.

Với quỹ đạo, kết quả còn tệ hơn. Cho sao chổi Encke xuất phát từ điểm cận nhật trên elip Kepler của nó, với $a = 2{,}2182116$ au và $e = 0{,}8470858$ [@sbdb2026encke]. Khi đó nó cách Mặt Trời $q = a(1 - e) = 0{,}33920$ au và chuyển động với tốc độ 69,50 km/s. Một chu kì kéo dài 1206,710 ngày, và sau đó sao chổi phải trở lại điểm cận nhật. Phương pháp Euler lại đặt nó ở chỗ khác:

```go file=examples/F5/rk4/rk4_test.go region=eulerorbit
func ExampleEuler_orbit() {
    mu, y0, p := Encke()
    fmt.Println("steps  h (days)  r after one period (au)")
    for _, n := range []int{1207, 4828, 19312, 77248} {
        y := Fixed(Euler, Kepler(mu), 0, y0, p/float64(n), n)
        fmt.Printf("%5d  %8.4f  %6.3f\n", n, p/float64(n), math.Hypot(y[0], y[1]))
    }
    // Output:
    // steps  h (days)  r after one period (au)
    //  1207    0.9998  12.089
    //  4828    0.2499   5.341
    // 19312    0.0625   2.138
    // 77248    0.0156   0.793
}
```

::: figure fig:ode-euler {fig=f5-06-euler width=1}
Phương pháp Euler trên hai hệ. (a) Con lắc với $g/l = 1\ \mathrm{s^{-2}}$, thả không vận tốc đầu từ góc 1 rad, trong mặt phẳng của góc và vận tốc góc. Chuyển động đúng chạy vòng quanh đường cong kín. Phương pháp Euler với bước 0,1 s xoắn ốc ra ngoài trong 10 s. (b) Sao chổi Encke quanh riêng Mặt Trời, từ điểm cận nhật, trong một chu kì. Elip nét đứt là quỹ đạo đúng. Đường liền là phương pháp Euler với bước 0,25 ngày. Nó kết thúc cách Mặt Trời 5,34 au.
:::

Với bước một ngày, sao chổi kết thúc cách Mặt Trời 12,09 au, ở tận bên ngoài Sao Thổ. Tại điểm cận nhật, mỗi bước đi theo một tiếp tuyến thẳng, và tiếp tuyến đó đưa sao chổi ra xa Mặt Trời. Vì vậy sao chổi được thêm năng lượng, và quỹ đạo của nó lớn dần. @fig:ode-euler (b) vẽ đường đi với bước 0,25 ngày. Ngay cả 77 248 bước, mỗi bước 22 phút, vẫn để sao chổi cách Mặt Trời 0,79 au, xa hơn hai lần so với vị trí đúng.

Bậc của phương pháp chỉ lộ ra ở các hàng cuối. Từ 19 312 lên 77 248 bước, độ dài bước giảm 4 lần. Sai số $r - q$ giảm từ 1,80 au xuống 0,45 au, tức 3,96 lần. Ở các hàng đầu, nó chỉ giảm 2,35 và 2,78 lần, vì bước vẫn còn quá dài để số hạng đầu tiên chiếm ưu thế. Ta cần một phương pháp bậc cao hơn, và @sec:ode-runge-kutta sẽ xây dựng một phương pháp như thế.

::: check chk:ode-first-order
1. Viết $y''' = -y\,y''$ thành một hệ cấp một. Những số nào hợp thành trạng thái?
2. Hàm $f(y) = |y|$ có thoả mãn điều kiện Lipschitz không? Còn $f(y) = \sqrt{|y|}$ gần $y = 0$ thì sao?
3. Thực hiện bốn bước Euler cho $y' = -y$ từ $y(0) = 1$ với $h = 0{,}5$. So sánh với $e^{-2}$.
:::
