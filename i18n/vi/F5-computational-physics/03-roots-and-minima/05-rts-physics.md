---
title: Nghiệm trong vật lí
source: content/F5-computational-physics/03-roots-and-minima/05-rts-physics.md
source_hash: "5a7b9c91"
translator: agent
reviewed_by: ""
---

Ba bài toán vật lí dưới đây đều dẫn tới một phương trình mà không công thức nào giải được. Trong mỗi bài, chính vật lí cho các phương pháp thứ chúng cần: một khoảng chứa nghiệm, một điểm xuất phát tốt, hoặc một cách khử cực điểm. Khi đó các phương pháp của chương này cho đáp số tới chữ số cuối cùng.

## Hằng số Wien

Một vật đen ở nhiệt độ $T$ bức xạ mạnh nhất gần một bước sóng, và bước sóng đó dịch chuyển theo $1/T$ [@wien1893]. Định luật Planck cho năng lượng trên một đơn vị thể tích và trên một đơn vị bước sóng [@planck1900b],

$$ u_\lambda = \frac{8\pi hc}{\lambda^5} \, \frac{1}{e^{hc/(\lambda kT)} - 1}. $$ {#eq:rts-planck}

Đặt $x = hc/(\lambda kT)$. Ở một nhiệt độ $T$ cố định, $u_\lambda$ bằng một hằng số nhân với $x^5/(e^x - 1)$, và $x$ giảm khi $\lambda$ tăng. Vậy đỉnh của $u_\lambda$ chính là đỉnh của $x^5/(e^x - 1)$. Đạo hàm của biểu thức này là

$$ \frac{d}{dx}\, \frac{x^5}{e^x - 1} = \frac{5x^4(e^x - 1) - x^5 e^x}{(e^x - 1)^2}. $$

Đạo hàm bằng không khi $5(e^x - 1) = x e^x$. Chia cho $e^x$, ta được

$$ x = 5\left(1 - e^{-x}\right). $$ {#eq:rts-wien}

Phương trình có nghiệm $x = 0$, nhưng đó không phải là đỉnh. Nghiệm còn lại nhỏ hơn 5, vì vế phải nhỏ hơn 5. Tại $x = 5$, thừa số $e^{-5} = 0{,}0067$ nhỏ, nên 5 là một điểm xuất phát tốt. Phương pháp Newton trên $f(x) = x - 5(1 - e^{-x})$, với $f'(x) = 1 - 5e^{-x}$, cho nghiệm sau bốn bước:

```go file=examples/F5/roots/physics.go region=wien
// WienX solves x = 5(1 - e^-x), the peak of the Planck spectrum per unit of
// wavelength with x = hc/(λkT), by Newton's method from x = 5.
func WienX() (float64, int) {
    f := func(x float64) float64 { return x - 5*(1-math.Exp(-x)) }
    df := func(x float64) float64 { return 1 - 5*math.Exp(-x) }
    x, n, _ := Newton(f, df, 5, 1e-15, 50)
    return x, n
}
```

```go file=examples/F5/roots/physics_test.go region=wienexample
func ExampleWienX() {
    x, n := WienX()
    c2 := PlanckH * LightC / BoltzK // hc/k, m K
    fmt.Printf("x = %.15f after %d steps\n", x, n)
    fmt.Printf("hc/k = %.10e m K, b = hc/(xk) = %.10e m K\n", c2, c2/x)
    g := 5.0
    for k := 1; k <= 4; k++ {
        g = 5 * (1 - math.Exp(-g)) // the fixed-point iteration
        fmt.Printf("%d %.15f %9.2e\n", k, g, g-x)
    }
    // Output:
    // x = 4.965114231744277 after 4 steps
    // hc/k = 1.4387768775e-02 m K, b = hc/(xk) = 2.8977719552e-03 m K
    // 1 4.966310265004573  1.20e-03
    // 2 4.965155931341398  4.17e-05
    // 3 4.965115686436428  1.45e-06
    // 4 4.965114282492292  5.07e-08
}
```

Vậy $x = 4{,}965114231744277$. Từ năm 2019, SI cố định chính xác các giá trị của $h$, $c$ và $k$ [@bipm2019], nên $hc/k = 1{,}4387768775 \times 10^{-2}$ m K không có độ bất định. Khi đó hằng số Wien là

$$ b = \frac{hc}{xk} = 2.8977719552 \times 10^{-3}\ \mathrm{m\,K}, $$

và $\lambda_\mathrm{max} = b/T$. CODATA cho đúng các chữ số này, không kèm độ bất định [@mohr2025]. Dây tóc của một bóng đèn ở 3000 K có đỉnh bức xạ tại $965{,}9$ nm, trong vùng hồng ngoại.

Phương trình cũng gợi ý một cách đơn giản hơn: thay một giá trị đoán vào vế phải của @eq:rts-wien và lấy kết quả làm giá trị đoán tiếp theo. Chương trình in ra bốn bước như vậy, bắt đầu từ 5. Các sai số là $1{,}20 \times 10^{-3}$; $4{,}17 \times 10^{-5}$; $1{,}45 \times 10^{-6}$ và $5{,}07 \times 10^{-8}$, mỗi sai số bằng $0{,}0349$ lần sai số trước. Lí do nằm ở hệ số góc của vế phải, $g(x) = 5(1 - e^{-x})$. Gần nghiệm, $x_{n+1} - x = g(x_n) - g(x) \approx g'(x)(x_n - x)$, và tại nghiệm $g'(x) = 5e^{-x} = 5 - x = 0{,}034886$. Một phép lặp điểm bất động như thế hội tụ gần nghiệm $x$ khi $\lvert g'(x) \rvert < 1$, và khi đó mỗi sai số xấp xỉ $\lvert g'(x) \rvert$ lần sai số trước. Ở đây, cách này cho 16 chữ số sau mười bước. Cũng phép lặp ấy trên $x = \ln(5/(5 - x))$, phương trình có cùng nghiệm, lại có $g' = 1/(5 - x) = 28{,}7$ và chạy ra xa.

## Điểm L1

Một tàu vũ trụ ở giữa Mặt Trời và Trái Đất có thể đứng yên trong một hệ quy chiếu quay cùng Trái Đất. Ở đó lực hút của Mặt Trời, lực hút của Trái Đất và lực li tâm cân bằng nhau. Vị trí đó là điểm Lagrange L1, nơi đài quan sát SOHO theo dõi Mặt Trời.

Lấy khoảng cách giữa Mặt Trời và Trái Đất làm đơn vị độ dài. Cho hai vật chuyển động trên các đường tròn quanh khối tâm chung. Đặt $\mu = m/(M + m)$, với $m$ là khối lượng của Trái Đất và $M$ là khối lượng của Mặt Trời. Chọn đơn vị thời gian sao cho $G(M + m) = 1$; khi đó hệ quy chiếu quay một vòng trong thời gian $2\pi$. Mặt Trời nằm tại $x = -\mu$ và Trái Đất tại $x = 1 - \mu$. Một vật đứng yên trong hệ quy chiếu tại $x$, giữa hai thiên thể, chịu ba lực trên một đơn vị khối lượng dọc theo đường nối. Mặt Trời kéo nó về phía $-x$ với lực $(1 - \mu)/(x + \mu)^2$. Trái Đất kéo nó về phía $+x$ với lực $\mu/(1 - \mu - x)^2$. Lực li tâm đẩy nó ra ngoài với lực $x$. Gọi $r$ là khoảng cách tới Trái Đất, nên $x = 1 - \mu - r$. Điều kiện cân bằng trở thành

$$ \frac{1 - \mu}{(1 - r)^2} - \frac{\mu}{r^2} - (1 - \mu - r) = 0. $$ {#eq:rts-l1}

Vật lí cho ta khoảng chứa nghiệm. Khi $\mu$ nhỏ, điểm này ở gần Trái Đất, nên $r$ nhỏ. Khi đó $(1 - r)^{-2} \approx 1 + 2r$, và nếu bỏ $\mu$ bên cạnh 1 thì điều kiện cân bằng trở thành $3r = \mu/r^2$. Đây là ước lượng của Hill,

$$ r_\mathrm{H} = \left(\frac{\mu}{3}\right)^{1/3}. $$ {#eq:rts-hill}

Vế trái của @eq:rts-l1 âm tại $r_\mathrm{H}/2$ và dương tại $2r_\mathrm{H}$, nên `Safe` có thể bắt đầu từ đó:

```go file=examples/F5/roots/physics.go region=l1
// L1 returns the distance r of the Lagrange point L1 from the smaller body,
// in units of the distance between the two bodies, for the mass ratio
// mu = m/(M + m). It is the root in (0, 1) of the balance of the two pulls
// and the centrifugal force in the frame that turns with the bodies,
//
// (1-mu)/(1-r)² - mu/r² - (1-mu-r) = 0,
//
// found by Safe in the bracket [(mu/3)^(1/3)/2, 2(mu/3)^(1/3)] for mu < 0.01.
func L1(mu float64) (float64, int, error) {
    f := func(r float64) float64 {
        return (1-mu)/((1-r)*(1-r)) - mu/(r*r) - (1 - mu - r)
    }
    h := math.Cbrt(mu / 3) // Hill's estimate
    return Safe(f, h/2, 2*h, 1e-15)
}
```

Khối lượng Mặt Trời bằng $328\,900{,}56$ lần tổng khối lượng của Trái Đất và Mặt Trăng [@jplplanphys2026], nên $\mu = 3{,}040423 \times 10^{-6}$:

```go file=examples/F5/roots/physics_test.go region=l1example
func ExampleL1() {
    mu := 1 / (SunEarth + 1)
    r, n, _ := L1(mu)
    h := math.Cbrt(mu / 3)
    fmt.Printf("mu = %.6e\n", mu)
    fmt.Printf("Hill: r = %.10f, %.0f km\n", h, h*AU/1e3)
    fmt.Printf("root: r = %.10f, %.0f km, %d evaluations\n", r, r*AU/1e3, n)
    // Output:
    // mu = 3.040423e-06
    // Hill: r = 0.0100447147, 1502668 km
    // root: r = 0.0100109772, 1497621 km, 10 evaluations
}
```

Với khoảng cách 1 au [@iau2012], L1 nằm cách Trái Đất 1 497 621 km, khoảng $1{,}5$ triệu km. Ước lượng của Hill đặt nó ở 1 502 668 km, xa quá $0{,}34$ phần trăm. `Safe` cần mười lần tính điều kiện cân bằng.

## Các mức năng lượng của một giếng thế hữu hạn

Một electron trong một giếng thế vuông có độ sâu $V_0$ và bề rộng $2a$ có một vài mức liên kết, với năng lượng $E$ nằm giữa $-V_0$ và 0. Bên trong giếng, hàm sóng của nó là $\cos kx$ với một trạng thái chẵn hoặc $\sin kx$ với một trạng thái lẻ, trong đó $\hbar k = \sqrt{2m(E + V_0)}$. Bên ngoài, hàm sóng giảm theo $e^{-\kappa \lvert x \rvert}$, với $\hbar\kappa = \sqrt{-2mE}$. Hàm sóng và hệ số góc của nó phải khớp nhau tại $x = a$. Với một trạng thái chẵn, $\cos$ và hệ số góc $-k\sin$ của nó phải có cùng tỉ số như $e^{-\kappa x}$ và $-\kappa e^{-\kappa x}$, nên $k \tan ka = \kappa$. Với một trạng thái lẻ, lập luận tương tự cho $-k \cot ka = \kappa$. Đặt $\xi = ka$ và $\eta = \kappa a$. Khi đó $\xi^2 + \eta^2 = z_0^2$, với độ mạnh của giếng $z_0 = a\sqrt{2mV_0}/\hbar$, và các mức năng lượng là nghiệm của

$$ \xi \tan \xi = \sqrt{z_0^2 - \xi^2}, \qquad -\xi \cot \xi = \sqrt{z_0^2 - \xi^2}. $$ {#eq:rts-well}

Phương trình thứ nhất cho các trạng thái chẵn, phương trình thứ hai cho các trạng thái lẻ. @fig:rts-well vẽ ba vế của @eq:rts-well. Các mức năng lượng nằm ở chỗ đường tròn bán kính $z_0$ gặp các nhánh của $\xi\tan\xi$ và $-\xi\cot\xi$.

::: figure fig:rts-well {fig=f5-03-well width=1}
Các mức năng lượng của một giếng thế hữu hạn có độ mạnh $z_0 = 3{,}6226$, ứng với một electron trong giếng rộng $1{,}00$ nm và sâu $2{,}00$ eV. Đường tròn là $\eta = \sqrt{z_0^2 - \xi^2}$; nó trông dẹt vì hai trục có tỉ lệ khác nhau. Các đường màu nhấn: $\xi\tan\xi$, cho các trạng thái chẵn. Đường nét đứt màu mực: $-\xi\cot\xi$, cho trạng thái lẻ. Các đường chấm chấm tại $\pi/2$, $\pi$ và $3\pi/2$ đánh dấu các cực điểm của $\tan$ và $\cot$. Các chấm là ba mức năng lượng, tại $\xi = 1{,}2257$; $2{,}4127$ và $3{,}4508$.
:::

Các cực điểm là một cái bẫy. Tại $\xi = \pi/2$, hàm $\xi\tan\xi - \eta$ nhảy từ $+\infty$ xuống $-\infty$. Một khoảng chứa vắt qua cực điểm có đổi dấu, và phương pháp chia đôi hội tụ về cực điểm, như nó đã làm với $1/x$ trong @sec:rts-bisection. Vì vậy hãy khử các cực điểm trước. Nhân điều kiện chẵn với $\cos\xi$ và điều kiện lẻ với $-\sin\xi$:

$$ \xi\sin\xi - \eta\cos\xi = 0, \qquad \xi\cos\xi + \eta\sin\xi = 0. $$ {#eq:rts-well-smooth}

Các hàm này trơn trên $[0, z_0]$ và không có nghiệm nào khác. Tại một nghiệm của hàm thứ nhất, $\cos\xi = 0$ sẽ đòi hỏi cả $\xi\sin\xi = 0$, điều không thể xảy ra khi $\xi > 0$. Tại mỗi bội số của $\pi/2$, một số hạng của mỗi hàm bằng không. Dấu của số hạng còn lại đổi từ bội số này sang bội số kế tiếp. Vậy mỗi phần tư chu kì chứa một lần đổi dấu của một trong hai hàm. Các nghiệm chẵn nằm trong $[0, \pi/2]$, $[\pi, 3\pi/2]$, và cứ thế, còn các nghiệm lẻ nằm trong các phần tư ở giữa. Một phần tư bắt đầu dưới $z_0$ chứa một mức, nên giếng có $\lceil 2z_0/\pi \rceil$ mức.

```go file=examples/F5/roots/physics.go region=well
// WellLevels returns the roots ξ in (0, z0) of the matching conditions of a
// finite square well of strength z0 = a√(2mV0)/ħ, in order: the even states,
// ξ tan ξ = η, and the odd ones, -ξ cot ξ = η, with η = √(z0² - ξ²). The poles
// of tan and cot are taken out first: the even condition is written as
// ξ sin ξ - η cos ξ = 0 and the odd one as ξ cos ξ + η sin ξ = 0. Each root
// lies in its own quarter period, [kπ/2, (k+1)π/2] for k = 0, 1, 2, ...,
// cut at z0, and is found there by Safe.
func WellLevels(z0 float64) []float64 {
    var xs []float64
    for k := 0; float64(k)*math.Pi/2 < z0; k++ {
        f := func(x float64) float64 {
            eta := math.Sqrt(math.Max(z0*z0-x*x, 0))
            if k%2 == 0 {
                return x*math.Sin(x) - eta*math.Cos(x)
            }
            return x*math.Cos(x) + eta*math.Sin(x)
        }
        lo, hi := float64(k)*math.Pi/2, math.Min(float64(k+1)*math.Pi/2, z0)
        if x, _, err := Safe(f, lo, hi, 1e-14); err == nil && x > 0 && x < z0 {
            xs = append(xs, x)
        }
    }
    return xs
}
```

Lấy một electron trong giếng rộng $1{,}00$ nm và sâu $2{,}00$ eV, với khối lượng electron lấy từ CODATA [@mohr2025]:

```go file=examples/F5/roots/physics_test.go region=wellexample
func ExampleWellLevels() {
    const a, v0 = 0.5e-9, 2.0 // the half width (m) and the depth (eV)
    hbar := PlanckH / (2 * math.Pi)
    z0 := a * math.Sqrt(2*ElectronM*v0*ElectronV) / hbar
    inf := hbar * hbar / (2 * ElectronM * a * a) / ElectronV // eV, times ξ² for the infinite well
    fmt.Printf("z0 = %.6f, %d levels\n", z0, int(math.Ceil(2*z0/math.Pi)))
    for k, x := range WellLevels(z0) {
        xi := float64(k+1) * math.Pi / 2 // the infinite well
        fmt.Printf("xi = %.6f: %.6f eV above the bottom (infinite well %.6f eV)\n", x, v0*x*x/(z0*z0), inf*xi*xi)
    }
    // Output:
    // z0 = 3.622626, 3 levels
    // xi = 1.225652: 0.228938 eV above the bottom (infinite well 0.376030 eV)
    // xi = 2.412735: 0.887160 eV above the bottom (infinite well 1.504121 eV)
    // xi = 3.450811: 1.814786 eV above the bottom (infinite well 3.384271 eV)
}
```

Độ mạnh là $z_0 = 3{,}622626$, nên giếng có ba mức, hai mức chẵn và một mức lẻ. Chúng nằm trên đáy giếng $0{,}228938$; $0{,}887160$ và $1{,}814786$ eV. Một giếng vô hạn có cùng bề rộng có các mức tại $\xi = \pi/2$, $\pi$ và $3\pi/2$, nằm trên đáy $0{,}376030$; $1{,}504121$ và $3{,}384271$ eV. Các mức của giếng hữu hạn thấp hơn, từ 39 đến 46 phần trăm. Sóng lấn vào trong thành giếng, nên bước sóng của nó dài hơn trong giếng vô hạn. Mức trên cùng chỉ nằm dưới miệng giếng $0{,}185$ eV.
