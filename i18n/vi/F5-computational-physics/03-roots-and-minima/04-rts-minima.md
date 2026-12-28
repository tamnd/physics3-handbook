---
title: Cực tiểu
source: content/F5-computational-physics/03-roots-and-minima/04-rts-minima.md
source_hash: "cf14e4ca"
translator: agent
reviewed_by: ""
---

Nhiều câu hỏi của vật lí đòi tìm điểm thấp nhất của một hàm, chứ không phải một nghiệm. Một phân tử nằm ở cực tiểu năng lượng của nó, và một đường thẳng khớp với dữ liệu có tổng bình phương nhỏ nhất. Có hai cách tìm một cực tiểu. Ta có thể lần theo các giá trị của $f$ đi xuống dốc. Hoặc ta có thể tìm nghiệm của $f'$ bằng các phương pháp ở nửa đầu của chương. Hai cách cho độ chính xác khác nhau, và lí do chính là sự làm tròn mà @sec:flt-roundoff đã mô tả.

## Ba điểm tạo thành một khoảng chứa

Một nghiệm được chặn giữa hai điểm mà tại đó $f$ trái dấu. Một cực tiểu cần ba điểm. Cho $a < c < b$ với $f(c) < f(a)$ và $f(c) < f(b)$. Khi đó một hàm $f$ liên tục có giá trị nhỏ nhất trên $[a, b]$ ở đâu đó bên trong, nên $[a, b]$ chứa một cực tiểu.

Để thu hẹp khoảng chứa, ta tính $f$ tại một điểm thứ tư $d$, chẳng hạn giữa $c$ và $b$. Nếu $f(d) < f(c)$, ba điểm $c < d < b$ tạo thành khoảng chứa mới $[c, b]$ với $d$ ở bên trong. Nếu không, ba điểm $a < c < d$ tạo thành khoảng chứa $[a, d]$ với $c$ ở bên trong. Trong cả hai trường hợp, khoảng chứa mới lại có một điểm bên trong mà ta đã biết giá trị của $f$.

## Lát cắt vàng

Điểm mới nên đặt ở đâu? Lấy một khoảng chứa có độ dài 1. Đặt hai điểm bên trong cách đều hai đầu một khoảng $r$, tức là tại $1 - r$ và $r$, với $r > 1/2$. Dù bỏ đi phần nào, khoảng chứa mới cũng có độ dài $r$. Bước tiếp theo nên giống bước này. Vậy điểm bên trong cũ phải nằm ở một trong hai vị trí mà quy tắc chọn trong khoảng chứa mới. Trong khoảng $[0, r]$, hai vị trí đó là $r(1 - r)$ và $r^2$, và điểm cũ $1 - r$ phải bằng $r^2$. Do đó $r^2 + r - 1 = 0$, và nghiệm dương là

$$ r = \frac{\sqrt5 - 1}{2} = 0.618034 = \frac{1}{\varphi}, $$ {#eq:rts-golden}

trong đó $\varphi = (1 + \sqrt5)/2$ là tỉ số vàng. Mỗi bước giữ lại phần $0{,}618034$ của khoảng chứa và tốn một lần tính $f$. Phương pháp chia đôi giữ lại một nửa cho mỗi lần tính. Để thu hẹp khoảng chứa theo cùng một hệ số, lát cắt vàng cần số lần tính gấp $\ln 2/\ln\varphi = 1{,}44$ lần.

```go file=examples/F5/roots/minima.go region=golden
// invPhi is 1/φ = (√5 - 1)/2, the fraction of the bracket that each step of Golden keeps.
const invPhi = 0.6180339887498949

// Golden finds a minimum of f in [a, b] by the golden section. It keeps two
// inner points, c = b - (b-a)/φ and d = a + (b-a)/φ, and drops the part of
// the bracket beyond the higher of the two. The point that stays is an inner
// point of the new bracket in the right place, so each step costs one
// evaluation of f. Golden stops when the bracket is no longer than tol, or
// after 200 steps, and returns the midpoint and the number of steps.
func Golden(f func(float64) float64, a, b, tol float64) (float64, int) {
    if a > b {
        a, b = b, a
    }
    c, d := b-invPhi*(b-a), a+invPhi*(b-a)
    fc, fd := f(c), f(d)
    n := 0
    for ; n < 200 && b-a > tol; n++ {
        if fc < fd { // a minimum lies in [a, d]
            b, d, fd = d, c, fc
            c = b - invPhi*(b-a)
            fc = f(c)
        } else { // a minimum lies in [c, b]
            a, c, fc = c, d, fd
            d = a + invPhi*(b-a)
            fd = f(d)
        }
    }
    return a + (b-a)/2, n
}
```

## Cực tiểu của một cặp nguyên tử

Hai nguyên tử argon hút nhau khi ở xa và đẩy nhau khi bị ép lại gần. Thế Lennard-Jones cho năng lượng của cặp nguyên tử ở khoảng cách $r$,

$$ V(r) = 4\varepsilon\left[\left(\frac{\sigma}{r}\right)^{12} - \left(\frac{\sigma}{r}\right)^{6}\right]. $$ {#eq:rts-lj}

Rahman đã dùng nó cho argon lỏng với $\varepsilon/k = 120$ K và $\sigma = 0{,}34$ nm [@rahman1964]. Trong các đơn vị rút gọn của @sec:flt-units, $r$ được đo bằng đơn vị $\sigma$ và $V$ bằng đơn vị $\varepsilon$, nên $V = 4(r^{-12} - r^{-6})$. Hệ số góc của nó là $V'(r) = 24(r^{-7} - 2r^{-13})$. Hệ số góc bằng không khi $r^6 = 2$, nên cực tiểu nằm tại $r_\mathrm{m} = 2^{1/6} = 1{,}122462048309373$ với $V(r_\mathrm{m}) = -1$. Với argon, giá trị đó là $0{,}3816$ nm. Đáp số chính xác này cho phép ta đo sai số của từng phương pháp.

```go file=examples/F5/roots/minima.go region=lj
// LJ is the Lennard-Jones potential V(r) = 4[(1/r)^12 - (1/r)^6] in units of
// its depth ε, with r in units of σ, and LJ1 and LJ2 are its first and second
// derivatives.
func LJ(r float64) float64 {
    s := math.Pow(r, -6)
    return 4 * (s*s - s)
}

// LJ1 is dV/dr = 24(r^-7 - 2 r^-13).
func LJ1(r float64) float64 {
    return 24 * (math.Pow(r, -7) - 2*math.Pow(r, -13))
}

// LJ2 is d²V/dr² = 24(26 r^-14 - 7 r^-8).
func LJ2(r float64) float64 {
    return 24 * (26*math.Pow(r, -14) - 7*math.Pow(r, -8))
}
```

Bắt đầu lát cắt vàng trên $[1, 2]$. Hai điểm bên trong đầu tiên là $c = 1{,}381966$ và $d = 1{,}618034$, với $V(c) = -0{,}491785$ và $V(d) = -0{,}210490$. Vì $V(c) < V(d)$, phần $[d, 2]$ bị bỏ đi (@fig:rts-golden (a)). Chương trình chạy với ba dung sai:

```go file=examples/F5/roots/minima_test.go region=goldenexample
func ExampleGolden() {
    fmt.Printf("r_m = %.16f, V''(r_m) = %.6f\n", rmin, LJ2(rmin))
    for _, tol := range []float64{1e-4, 1e-8, 1e-12} {
        r, n := Golden(LJ, 1, 2, tol)
        fmt.Printf("tol %g: r = %.16f after %d steps, error %9.2e\n", tol, r, n, r-rmin)
    }
    // Output:
    // r_m = 1.1224620483093730, V''(r_m) = 57.146438
    // tol 0.0001: r = 1.1224454386712108 after 20 steps, error -1.66e-05
    // tol 1e-08: r = 1.1224620502261531 after 39 steps, error  1.92e-09
    // tol 1e-12: r = 1.1224620497030204 after 58 steps, error  1.39e-09
}
```

Với dung sai $10^{-4}$, sai số là $1{,}66 \times 10^{-5}$, nằm trong dung sai. Với $10^{-8}$, sai số là $1{,}92 \times 10^{-9}$. Với $10^{-12}$, chương trình chạy thêm 19 bước, và sai số vẫn là $1{,}39 \times 10^{-9}$. Các bước thêm đó không mang lại gì.

::: figure fig:rts-golden {fig=f5-03-golden width=1}
Lát cắt vàng trên thế Lennard-Jones $V = 4(r^{-12} - r^{-6})$, theo đơn vị $\varepsilon$ và $\sigma$. (a) $V$ trên $[1, 2]$. Bên dưới là các khoảng chứa của `Golden` trước mỗi bước trong bốn bước đầu và sau bước thứ tư, với các vạch tại hai điểm bên trong. (b) Độ lớn của sai số theo số lần tính $V$ hoặc các đạo hàm của nó. Chấm rỗng: trung điểm của khoảng chứa trong lát cắt vàng. Chấm đặc: phương pháp Newton trên $V'$ từ $r = 1$, mỗi bước hai lần tính. Đường chấm chấm là mức sàn $1{,}39 \times 10^{-9}$ của @eq:rts-min-floor.
:::

## Vì sao cực tiểu chỉ biết được tới một nửa số chữ số

Gần cực tiểu, $V$ gần bằng đa thức Taylor của nó,

$$ V(r) \approx V(r_\mathrm{m}) + \tfrac12 V''(r_\mathrm{m})(r - r_\mathrm{m})^2, $$

không có số hạng bậc nhất, vì $V'(r_\mathrm{m}) = 0$. Ở đây $V''(r_\mathrm{m}) = 72/2^{1/3} = 57{,}146438$. Phía trên $-1$ và gần nó, các số dấu phẩy động cách nhau $\epsilon_\mathrm{m}/2 = 2^{-53}$, nên giá trị $V$ tính được làm tròn về $-1$ mỗi khi $V + 1 < 2^{-54}$. Điều đó xảy ra khi $\tfrac12 V''(r_\mathrm{m})(r - r_\mathrm{m})^2 < 2^{-54}$. Vậy mọi $r$ thỏa mãn

$$ \lvert r - r_\mathrm{m} \rvert < \sqrt{\frac{2 \times 2^{-54}}{V''(r_\mathrm{m})}} = 1.39 \times 10^{-9} $$ {#eq:rts-min-floor}

đều cho cùng một giá trị của $V$, và việc so sánh các giá trị không thể chọn ra một điểm trong số đó. Đó chính là sai số mà tại đó lát cắt vàng dừng lại.

Điều này cũng đúng với mọi hàm trơn $f$ có $f''(x_\mathrm{m}) > 0$ và $f(x_\mathrm{m}) \ne 0$, được tính với sai số tương đối cỡ $\epsilon_\mathrm{m}$. Một phương pháp chỉ so sánh các giá trị tìm được $x_\mathrm{m}$ tới cỡ $\sqrt{\epsilon_\mathrm{m} \lvert f(x_\mathrm{m})\rvert / f''(x_\mathrm{m})}$. Khi $\lvert f \rvert/(x_\mathrm{m}^2 f'')$ gần bằng 1, đây là sai số tương đối khoảng $\sqrt{\epsilon_\mathrm{m}} = 1{,}5 \times 10^{-8}$: tám chữ số chứ không phải mười sáu. Một dung sai nhỏ hơn mức đó chỉ phí các bước. Giá trị cực tiểu $f(x_\mathrm{m})$ thì vẫn biết được với đủ độ chính xác, vì ở đó $f$ phẳng.

## Phương pháp Newton trên hệ số góc

Tại cực tiểu của một hàm trơn $f$, hệ số góc bằng không, nên cực tiểu là một nghiệm của $f'$. Phương pháp Newton trên $f'$ cần $f'$ và $f''$:

$$ x_{n+1} = x_n - \frac{f'(x_n)}{f''(x_n)}. $$ {#eq:rts-newton-min}

Gần cực tiểu, $f'$ cắt trục không với hệ số góc $f''(x_\mathrm{m}) \ne 0$. Vì vậy nghiệm của $f'$ là nghiệm đơn, và dấu của $f'$ được biết tới sát $x_\mathrm{m}$ trong giới hạn mà các số dấu phẩy động cho phép. Chương trình chạy bảy bước từ $r = 1$ và bảy bước từ $r = 1{,}3$:

```go file=examples/F5/roots/minima_test.go region=ljnewton
func ExampleNewton_minimum() {
    for _, r0 := range []float64{1, 1.3} {
        r := r0
        for n := 1; n <= 7; n++ {
            r -= LJ1(r) / LJ2(r) // Newton's step on V'
            fmt.Printf("%d %.16f %9.2e\n", n, r, r-rmin)
        }
    }
    // Output:
    // 1 1.0526315789473684 -6.98e-02
    // 2 1.0934930712316753 -2.90e-02
    // 3 1.1161217779234613 -6.34e-03
    // 4 1.1221046301778574 -3.57e-04
    // 5 1.1224608568004029 -1.19e-06
    // 6 1.1224620482960928 -1.33e-11
    // 7 1.1224620483093728 -2.22e-16
    // 1 1.7718811920854813  6.49e-01
    // 2 2.0409416814190484  9.18e-01
    // 3 2.3397950754404495  1.22e+00
    // 4 2.6776245715554037  1.56e+00
    // 5 3.0619397304838962  1.94e+00
    // 6 3.5002737290340633  2.38e+00
    // 7 4.0007798721385175  2.88e+00
}
```

Từ $r = 1$, sai số giảm dần: $-6{,}98 \times 10^{-2}$, rồi $-6{,}34 \times 10^{-3}$ ở bước 3, sau đó $-3{,}57 \times 10^{-4}$, $-1{,}19 \times 10^{-6}$ và $-1{,}33 \times 10^{-11}$. Mỗi sai số xấp xỉ $-9{,}4$ lần bình phương của sai số trước, đúng như @eq:rts-newton-error dự đoán khi thay $f$ bằng $V'$. Sau bảy bước, sai số là $-2{,}22 \times 10^{-16}$, nhỏ hơn mức sàn của lát cắt vàng một triệu lần, với 14 lần tính (@fig:rts-golden (b)).

Từ $r = 1{,}3$, các giá trị đoán chạy ra xa: $1{,}771881$; $2{,}040942$; $2{,}339795$ và cứ thế. Phương pháp Newton tìm một nghiệm của hệ số góc, và không phân biệt được cực tiểu với cực đại hay với một phần đuôi phẳng. Khi $r > (26/7)^{1/6} = 1{,}244455$, đường cong uốn xuống, $V'' < 0$, và tiếp tuyến của $V'$ cắt trục không ở phía bên kia. Ở xa, $V' \approx 24 r^{-7}$ và $V'' \approx -168 r^{-8}$, nên bước $-V'/V''$ bằng $r/7$. Mỗi bước đẩy $r$ ra xa thêm khoảng một phần bảy, và hai nguyên tử bay ra xa nhau (@fig:rts-lj).

::: figure fig:rts-lj {fig=f5-03-lj width=1}
Phương pháp Newton trên hệ số góc $V'$ của thế Lennard-Jones $V = 4(r^{-12} - r^{-6})$. Đường chấm chấm đánh dấu điểm uốn của $V$ tại $(26/7)^{1/6} = 1{,}2445$, nơi $V'$ lớn nhất. Bên trái đường đó $V'' > 0$, bên phải $V'' < 0$. (a) Ba bước tiếp tuyến đầu tiên của @eq:rts-newton-min từ $r = 1$. Chúng tiến dần tới nghiệm của $V'$ tại $r_\mathrm{m} = 2^{1/6}$. (b) Ba bước tiếp tuyến đầu tiên từ $r = 1{,}3$, đi ra xa.
:::

Vậy phương pháp Newton trên $f'$ chỉ tìm được cực tiểu từ những điểm xuất phát mà $f'' > 0$ trên suốt đoạn tới cực tiểu. Hãy kiểm tra rằng $f'' > 0$ tại đáp số. Khi không chắc về điểm xuất phát, hãy giữ một khoảng chứa ba điểm. Chỉ nhận bước Newton khi nó rơi vào bên trong, như `Safe` làm với nghiệm.

::: check chk:rts-minima
1. Ba điểm $a < c < b$ có $f(a) = 2$, $f(c) = 1$ và $f(b) = 3$, và $f(d) = 1{,}5$ tại một điểm $d$ giữa $c$ và $b$. Khoảng chứa mới là gì, và điểm nào nằm bên trong nó?
2. Một hàm có cực tiểu tại $x_\mathrm{m} = 3$, với $f(x_\mathrm{m}) = 2$ và $f''(x_\mathrm{m}) = 0{,}5$. Một phép tìm kiếm bằng giá trị có thể tới gần $x_\mathrm{m}$ cỡ bao nhiêu trong `float64`?
3. Vì sao phương pháp Newton trên $f'$ có thể dừng tại một cực đại của $f$? Ở cuối, ta kiểm tra điều gì?
:::
