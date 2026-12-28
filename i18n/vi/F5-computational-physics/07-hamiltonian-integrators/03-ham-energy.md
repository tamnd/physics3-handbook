---
title: Năng lượng trong các lần chạy dài
source: content/F5-computational-physics/07-hamiltonian-integrators/03-ham-energy.md
source_hash: "c3dd9f5e"
translator: agent
reviewed_by: ""
---

Một lần chạy dài đặt ra cho phương pháp hai câu hỏi: sai số của năng lượng lớn đến đâu, và nó có tăng lên không. Chỉ một chu kì của dao động tử đã cho thấy sự khác nhau giữa các phương pháp của @sec:ham-leapfrog. Mỗi phương pháp đi 64 bước, xuất phát từ $q = 1$, $p = 0$:

```go file=examples/F5/verlet/verlet_test.go region=period
func ExampleEuler() {
    h := 2 * math.Pi / 64
    fmt.Println("one period of the oscillator in 64 steps, from q = 1, p = 0")
    for _, c := range []struct {
        name string
        m    Method
    }{{"Euler", Euler}, {"symplectic Euler", SymplecticEuler}, {"leapfrog", Leapfrog}} {
        q, p := []float64{1}, []float64{0}
        for k := 0; k < 64; k++ {
            c.m(Oscillator, q, p, h)
        }
        fmt.Printf("%-16s  q %8.5f  p %8.5f  E/E0 %.5f\n", c.name, q[0], p[0], q[0]*q[0]+p[0]*p[0])
    }
    fmt.Printf("(1 + h²)^64 = %.5f\n", math.Pow(1+h*h, 64))
    // Output:
    // one period of the oscillator in 64 steps, from q = 1, p = 0
    // Euler             q  1.35900  p  0.02728  E/E0 1.84762
    // symplectic Euler  q  0.99987  p -0.00253  E/E0 0.99975
    // leapfrog          q  1.00000  p -0.00252  E/E0 1.00000
    // (1 + h²)^64 = 1.84762
}
```

Phương pháp Euler kết thúc với năng lượng thừa 85 phần trăm, đúng như $(1 + h^2)^{64}$ dự đoán. Phương pháp Euler symplectic, cũng chỉ một lần tính lực mỗi bước, kết thúc với năng lượng thiếu 0,025 phần trăm. Phương pháp nhảy cóc kết thúc đúng đến mọi chữ số được in ra. Một chu kì thì chưa cho thấy điều gì xảy ra sau một triệu chu kì.

## Sự trôi năng lượng và sai số bị chặn

Năng lượng tính được có thể sai theo hai cách. Nó có thể dao động lên xuống trong một dải cố định, dù lần chạy dài bao nhiêu. Hoặc nó có thể đều đặn đi về một phía, để sai số tăng theo độ dài của lần chạy. Sự thay đổi đều đặn kiểu này là **sự trôi năng lượng**.

Trên dao động tử, RK4 có sự trôi năng lượng. Chương 6 đã tìm ra thừa số mà một bước RK4 nhân vào bình phương biên độ:

$$ |R(ih)|^2 = 1 - \frac{h^6}{72} + \frac{h^8}{576}. $$

Năng lượng bằng một nửa bình phương đó, nên mỗi bước cũng nhân năng lượng với cùng thừa số ấy. Với 64 bước mỗi chu kì, $h = 2\pi/64 = 0{,}0982$, và mỗi bước làm mất $1{,}24 \times 10^{-8}$ năng lượng. Tức là mất $7{,}95 \times 10^{-7}$ mỗi chu kì. Lượng mất này nhỏ, nhưng bước nào cũng như bước nào, và không có gì bù lại. Phép thử chạy RK4 và phương pháp nhảy cóc trong một triệu chu kì, mỗi phương pháp 64 triệu bước:

```go file=examples/F5/verlet/verlet_test.go region=million
// rk4osc is one step of rk4.Step on the oscillator, written out for a state
// of two numbers so that a million periods run without new slices.
func rk4osc(q, p, h float64) (float64, float64) {
    k1q, k1p := p, -q
    k2q, k2p := p+h/2*k1p, -(q + h/2*k1q)
    k3q, k3p := p+h/2*k2p, -(q + h/2*k2q)
    k4q, k4p := p+h*k3p, -(q + h*k3q)
    return q + h*(k1q+2*k2q+2*k3q+k4q)/6, p + h*(k1p+2*k2p+2*k3p+k4p)/6
}

func ExampleRun_oscillator() {
    h := 2 * math.Pi / 64
    f := func(t float64, y, dy []float64) { dy[0], dy[1] = y[1], -y[0] }
    y := rk4.Step(f, 0, []float64{1, 0}, h)
    a, b := rk4osc(1, 0, h)
    fmt.Printf("one step: rk4.Step %.15f %.15f, rk4osc %.15f %.15f\n", y[0], y[1], a, b)
    r2 := 1 - math.Pow(h, 6)/72 + math.Pow(h, 8)/576
    rq, rp := 1.0, 0.0
    q, p := []float64{1}, []float64{0}
    lo, hi := 1.0, 1.0
    fmt.Println("periods   RK4 E/E0   (|R|²)^n     leapfrog E/E0 so far    change of the shadow")
    for n, next := 0, 1; n < 1000000; {
        for k := 0; k < 64; k++ {
            rq, rp = rk4osc(rq, rp, h)
            Run(Oscillator, q, p, h, 1)
            e := q[0]*q[0] + p[0]*p[0]
            lo, hi = math.Min(lo, e), math.Max(hi, e)
        }
        n++
        if n == next {
            s := p[0]*p[0] + (1-h*h/4)*q[0]*q[0] - (1 - h*h/4)
            fmt.Printf("%7d   %.6f   %.6f   %.6f to %.6f   %9.1e\n", n, rq*rq+rp*rp,
                math.Pow(r2, float64(64*n)), lo, hi, s)
            next *= 10
        }
    }
    // Output:
    // one step: rk4.Step 0.995184727915543 -0.098017064346188, rk4osc 0.995184727915543 -0.098017064346188
    // periods   RK4 E/E0   (|R|²)^n     leapfrog E/E0 so far    change of the shadow
    //       1   0.999999   0.999999   0.997590 to 1.000000     3.3e-16
    //      10   0.999992   0.999992   0.997590 to 1.000000     5.4e-15
    //     100   0.999921   0.999921   0.997590 to 1.000000    -1.4e-15
    //    1000   0.999205   0.999205   0.997590 to 1.000000     7.8e-15
    //   10000   0.992082   0.992082   0.997590 to 1.000000    -1.0e-13
    //  100000   0.923585   0.923585   0.997590 to 1.000000    -1.8e-13
    // 1000000   0.451617   0.451617   0.997590 to 1.000000    -5.5e-13
}
```

Cột của RK4 khớp với $(|R|^2)^n$ đến mọi chữ số được in ra. Sau một triệu chu kì, chỉ còn lại 45 phần trăm năng lượng. Phương pháp nhảy cóc giữ năng lượng trong khoảng từ 0,997590 đến 1,000000 lần giá trị ban đầu suốt cả lần chạy. Sai số của nó sau chu kì đầu tiên không nhỏ hơn sai số sau chu kì thứ một triệu.

@fig:ham-energy (a) vẽ các lần chạy này, cùng một lần chạy thứ ba với chi phí bằng nhau.

::: figure fig:ham-energy {fig=f5-07-energy width=1}
Năng lượng của dao động tử trong các lần chạy dài. (a) $E/E_0$ theo số chu kì, trên thang logarit. Với 64 bước mỗi chu kì, RK4 giảm xuống 0,452 sau một triệu chu kì, còn phương pháp nhảy cóc nằm trong khoảng từ 0,997590 đến 1. RK4 với 16 bước mỗi chu kì có cùng chi phí với phương pháp nhảy cóc, và mất một nửa năng lượng trong vòng 870 chu kì. (b) Phương pháp nhảy cóc với bước dài $h = 1$, xuất phát từ $q = 1$, $p = 0$. Sáu trạng thái của nó trong một chu kì nằm trên elip $\tfrac34 q^2 + p^2 = \tfrac34$, một đường mức của hàm Hamilton bóng. Đường tròn là quỹ đạo đúng.
:::

Phép so sánh công bằng phải đặt hai phương pháp ở cùng chi phí. RK4 tính lực bốn lần mỗi bước, nên với chi phí của phương pháp nhảy cóc, nó được đi những bước dài gấp bốn, tức 16 bước mỗi chu kì. Khi đó mỗi bước làm mất $5{,}0 \times 10^{-5}$ năng lượng. Sau một triệu chu kì, tức $1{,}6 \times 10^7$ bước, năng lượng chỉ còn $10^{-347}$ giá trị ban đầu. Muốn ở trong dải của phương pháp nhảy cóc suốt một triệu chu kì, RK4 cần 205 bước mỗi chu kì (@exr:ham-drift-cost). Như vậy là 820 lần tính lực mỗi chu kì, gấp 12,8 lần con số 64 của phương pháp nhảy cóc.

## Hàm Hamilton bóng

Vì sao năng lượng của phương pháp nhảy cóc ở yên trong dải của nó? Vì phương pháp nhảy cóc bảo toàn đúng một năng lượng khác. Trên dao động tử, năng lượng đó là

$$ \tilde H = \frac{p^2}{2} + \Bigl(1 - \frac{h^2}{4}\Bigr)\frac{q^2}{2}. $$ {#eq:ham-shadow-osc}

Để chứng minh, đặt $A = 1 - h^2/2$ và $c = 1 - h^2/4$. Ma trận @eq:ham-leapfrog-matrix có các hàng $(A, h)$ và $(-hc, A)$. Định thức của nó bằng 1, nghĩa là $A^2 + h^2 c = 1$. Một bước cho $q' = Aq + hp$ và $p' = -hcq + Ap$. Các bước như sau:

- Bình phương động lượng: $p'^2 = h^2c^2q^2 - 2Ahc\,qp + A^2p^2$.
- Bình phương vị trí rồi nhân với $c$: $c\,q'^2 = cA^2q^2 + 2Ahc\,qp + ch^2p^2$.
- Cộng hai đẳng thức. Các số hạng chứa $qp$ triệt tiêu nhau, và $p'^2 + c\,q'^2 = c\,(A^2 + h^2c)\,q^2 + (A^2 + h^2c)\,p^2$.
- Dùng $A^2 + h^2c = 1$. Tổng bằng $c\,q^2 + p^2$, đúng giá trị trước bước.

Vậy $2\tilde H$ sau bước bằng trước bước. Mọi trạng thái tính được đều nằm trên cùng một elip $\tilde H = \text{const}$, gần với đường tròn của chuyển động đúng. @fig:ham-energy (b) vẽ elip này với bước dài $h = 1$, khi nó cách xa đường tròn.

Năng lượng đúng khác $\tilde H$ một lượng $H - \tilde H = h^2q^2/8$. Lượng này không bao giờ âm, và trên elip, $q^2$ không vượt quá $2\tilde H/c$. Với dao động tử có tần số góc $\omega$, $h^2$ trở thành $\omega^2h^2$, và

$$ \tilde H \le H \le \frac{\tilde H}{1 - \omega^2h^2/4}. $$ {#eq:ham-band}

Năng lượng của phương pháp nhảy cóc dao động trong một dải có bề rộng tương đối cỡ $\omega^2h^2/4$. Nó không thể trôi, dù đi bao nhiêu bước. Với 64 bước mỗi chu kì, $1 - h^2/4 = 0{,}997590$, đúng là đầu dưới của cột phương pháp nhảy cóc. Lần chạy bắt đầu với $p = 0$, ở đầu trên của dải, nên $H/H_0$ dao động giữa 0,997590 và 1. Cột cuối của phép thử in ra độ thay đổi của $2\tilde H$. Sau 64 triệu bước, nó bằng $-5{,}5 \times 10^{-13}$, cỡ sai số làm tròn (Chương 2).

Một năng lượng gần với $H$ mà phương pháp bảo toàn, đúng hoặc gần đúng, được gọi là một **hàm Hamilton bóng** của phương pháp. Các trạng thái tính được đi theo các đường mức của nó, như các trạng thái đúng đi theo các đường mức của $H$.

::: example ex:ham-energy-error (Sai số năng lượng $\omega^2 h^2/4$)
Cần bao nhiêu bước nhảy cóc mỗi chu kì để giữ năng lượng của một dao động tử sai không quá 0,1 phần trăm? Kiểm tra dải ứng với 64 bước mỗi chu kì bằng phép thử.

*Bằng tay.* Theo @eq:ham-band, sai số tương đối không vượt quá cỡ $\omega^2h^2/4$. Cho nó bằng $10^{-3}$. Khi đó $\omega h = \sqrt{0{,}004} = 0{,}0632$. Một chu kì dài $2\pi/\omega$, nên cần $2\pi/(\omega h) = 99{,}3$ bước. Với 100 bước, $\omega h = 0{,}0628$ và dải rộng $9{,}87 \times 10^{-4}$. Với 99 bước, dải rộng $1{,}007 \times 10^{-3}$, vừa quá một chút. Vậy cần 100 bước mỗi chu kì.

*Bằng máy tính.* Với 64 bước, $\omega h = 0{,}0982$ và $\omega^2h^2/4 = 0{,}0024096$. Phép thử một triệu chu kì cho đầu dưới 0,997590, tức là $1 - 0{,}002410$.

*Kiểm tra.* Dải tỉ lệ với bình phương của bước. Đi từ 64 lên 100 bước, dải co lại theo thừa số $(64/100)^2 = 0{,}41$, và $0{,}0024096 \times 0{,}4096 = 9{,}87 \times 10^{-4}$.
:::

## Bóng của các hệ khác

Dao động tử là hệ tuyến tính, và hàm Hamilton bóng của nó có dạng tường minh. Các hệ khác cũng có hàm Hamilton bóng, với một số điều kiện. Giả sử $H$ giải tích, bước $h$ cố định và nhỏ, và quỹ đạo tính được ở trong một miền bị chặn. Xét một phương pháp symplectic bậc $r$. Khi đó tồn tại một hàm Hamilton bóng $\tilde H = H + h^rH_r + h^{r+1}H_{r+1} + \dots$, được phương pháp bảo toàn sai khác một lượng nhỏ theo hàm mũ của $1/h$. Sai số năng lượng $H - H_0$ khi đó giữ ở cỡ $h^r$ trong những khoảng thời gian tăng theo hàm mũ của $1/h$ [@benettin1994; @hairer2006].

Với phương pháp nhảy cóc, $r = 2$, và chuỗi bắt đầu bằng

$$ \tilde H = H + h^2\Bigl(\frac{V''(q)\,p^2}{12} - \frac{V'(q)^2}{24}\Bigr) + O(h^4). $$ {#eq:ham-shadow}

Với con lắc, $V = -\cos q$, nên $V' = \sin q$ và $V'' = \cos q$. Hàm Hamilton bóng là $H + h^2(p^2\cos q/12 - \sin^2 q/24)$, sai khác các số hạng chứa $h^4$. Mã cộng số hạng này vào năng lượng:

```go file=examples/F5/verlet/verlet.go region=pendulum
// Pendulum is the acceleration -sin q of the pendulum H = p²/2 - cos q, in
// units where the small swings have the angular frequency 1.
func Pendulum(q, a []float64) {
    a[0] = -math.Sin(q[0])
}

// PendulumEnergy returns H = p²/2 - cos q.
func PendulumEnergy(q, p float64) float64 {
    return p*p/2 - math.Cos(q)
}

// PendulumShadow returns the energy of the pendulum corrected by the first
// term of the shadow Hamiltonian of the leapfrog with the step h:
// H + h² (p² cos q / 12 - sin² q / 24).
func PendulumShadow(q, p, h float64) float64 {
    s := math.Sin(q)
    return PendulumEnergy(q, p) + h*h*(p*p*math.Cos(q)/12-s*s/24)
}
```

Phép thử thả con lắc từ góc 90 độ, vận tốc ban đầu bằng không. Nó chạy đến $t = 1000$, khoảng 135 dao động với chu kì 7,4163, với ba độ dài bước. Nó ghi lại độ thay đổi lớn nhất của $H$ và của năng lượng đã hiệu chỉnh:

```go file=examples/F5/verlet/verlet_test.go region=shadow
func ExampleLeapfrog_shadow() {
    fmt.Println("pendulum from 90 degrees at rest, to t = 1000")
    fmt.Println("h      max |H - H0|   ratio   max |H~ - H~0|   ratio   RK4 H(1000) - H0")
    var last [2]float64
    for _, h := range []float64{0.2, 0.1, 0.05} {
        q, p := []float64{math.Pi / 2}, []float64{0}
        e0, s0 := PendulumEnergy(q[0], p[0]), PendulumShadow(q[0], p[0], h)
        var de, ds float64
        n := int(math.Round(1000 / h))
        for k := 0; k < n; k++ {
            Run(Pendulum, q, p, h, 1)
            de = math.Max(de, math.Abs(PendulumEnergy(q[0], p[0])-e0))
            ds = math.Max(ds, math.Abs(PendulumShadow(q[0], p[0], h)-s0))
        }
        f := func(t float64, y, dy []float64) { dy[0], dy[1] = y[1], -math.Sin(y[0]) }
        y := rk4.Fixed(rk4.Step, f, 0, []float64{math.Pi / 2, 0}, h, n)
        dr := PendulumEnergy(y[0], y[1]) - e0
        if h == 0.2 {
            fmt.Printf("%.2f   %.3e             %.3e            %10.3e\n", h, de, ds, dr)
        } else {
            fmt.Printf("%.2f   %.3e      %5.2f  %.3e       %5.2f  %10.3e\n", h, de, last[0]/de, ds, last[1]/ds, dr)
        }
        last = [2]float64{de, ds}
    }
    // Output:
    // pendulum from 90 degrees at rest, to t = 1000
    // h      max |H - H0|   ratio   max |H~ - H~0|   ratio   RK4 H(1000) - H0
    // 0.20   8.340e-03             6.249e-05            -2.510e-03
    // 0.10   2.084e-03       4.00  3.893e-06       16.05  -7.947e-05
    // 0.05   5.209e-04       4.00  2.431e-07       16.01  -2.500e-06
}
```

Mỗi lần bước giảm một nửa, sai số lớn nhất của $H$ giảm 4,00 lần, dấu hiệu của bậc 2. Năng lượng đã hiệu chỉnh thay đổi ít hơn nhiều, và độ thay đổi lớn nhất của nó mỗi lần giảm 16 lần. Số hạng chứa $h^2$ trong @eq:ham-shadow là đúng, và phần còn lại có cỡ $h^4$.

Cột cuối cho kết quả của RK4 với cùng các bước, mỗi bước tốn bốn lần tính lực. Tại $t = 1000$, sai số của nó nhỏ hơn sai số lớn nhất của phương pháp nhảy cóc ở mọi hàng. Nhưng đó là một sự trôi. Với $h = 0{,}2$, năng lượng của RK4 đã giảm $2{,}51 \times 10^{-3}$ tại $t = 1000$. Nó giảm $5{,}01 \times 10^{-3}$ tại $t = 2000$ và $9{,}99 \times 10^{-3}$ tại $t = 4000$, tỉ lệ thuận với thời gian. Đến $t = 4000$, mức giảm đã lớn hơn sai số lớn nhất của phương pháp nhảy cóc, $8{,}34 \times 10^{-3}$. Ở cùng chi phí, RK4 thua sớm hơn. RK4 với $h = 0{,}2$ tốn số lần tính lực bằng phương pháp nhảy cóc với $h = 0{,}05$. Sai số của nó tại $t = 1000$, $2{,}51 \times 10^{-3}$, đã gấp 4,8 lần sai số lớn nhất của phương pháp nhảy cóc ấy.

Hàm Hamilton bóng giữ năng lượng, chứ không giữ pha. Với 64 bước mỗi chu kì, phương pháp nhảy cóc chạy nhanh 0,040 phần trăm (@sec:ham-leapfrog). Sau một triệu chu kì, nó đi trước dao động tử thật 402 chu kì. Trạng thái tính được nằm đúng trên đường cong, nhưng sai vị trí trên đường cong ấy. Các điều kiện của định lí cũng quan trọng. Một bước thay đổi từ bước này sang bước khác, hay một lực có chỗ gãy, sẽ phá vỡ hàm Hamilton bóng. Một mục sau của chương gặp điều kiện thứ nhất trên quỹ đạo của Trái Đất.

::: check chk:ham-energy
1. Phương pháp nhảy cóc đi 32 bước mỗi chu kì trên dao động tử. Dải năng lượng của nó rộng bao nhiêu?
2. RK4 đi các bước $h = 0{,}2$ trên dao động tử. Nó mất bao nhiêu phần năng lượng trong một chu kì?
3. Trên dao động tử, phương pháp nhảy cóc bảo toàn đúng năng lượng nào? Nó không bảo toàn điều gì?
:::
