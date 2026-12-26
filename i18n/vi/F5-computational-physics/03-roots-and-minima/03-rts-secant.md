---
title: Phương pháp dây cung và một cách phối hợp an toàn
source: content/F5-computational-physics/03-roots-and-minima/03-rts-secant.md
source_hash: "b6ac5675"
translator: agent
reviewed_by: ""
---

Phương pháp Newton cần đạo hàm. Thường thì $f$ đến từ một chương trình, một bảng số hay một mô phỏng, và ta không có sẵn $f'$. Phương pháp dây cung thay tiếp tuyến bằng một đường thẳng qua hai điểm của đường cong. Sau đó, một cách phối hợp an toàn đặt tốc độ của phương pháp dây cung vào bên trong khoảng chứa nghiệm của phương pháp chia đôi.

## Bước dây cung

Giữ lại hai giá trị đoán gần nhất, $x_{n-1}$ và $x_n$. Đường thẳng qua $(x_{n-1}, f(x_{n-1}))$ và $(x_n, f(x_n))$ có hệ số góc

$$ s_n = \frac{f(x_n) - f(x_{n-1})}{x_n - x_{n-1}}. $$

Dùng $s_n$ thay cho $f'(x_n)$ trong @eq:rts-newton, ta được bước dây cung,

$$ x_{n+1} = x_n - f(x_n)\,\frac{x_n - x_{n-1}}{f(x_n) - f(x_{n-1})}. $$ {#eq:rts-secant}

Mỗi bước cần một giá trị mới của $f$, tại $x_{n+1}$; giá trị tại $x_n$ được giữ lại từ bước trước. Viết bằng Go:

```go file=examples/F5/roots/roots.go region=secant
// Secant steps to the zero of the line through the last two points, until
// a step is no larger than tol, and gives up after maxSteps.
func Secant(f func(float64) float64, x0, x1, tol float64, maxSteps int) (float64, int, error) {
    f0, f1 := f(x0), f(x1)
    for n := 1; n <= maxSteps; n++ {
        if f1 == f0 {
            return x1, n - 1, ErrFlat
        }
        dx := f1 * (x1 - x0) / (f1 - f0)
        x0, f0 = x1, f1
        x1 -= dx
        f1 = f(x1)
        if math.Abs(dx) <= tol {
            return x1, n, nil
        }
    }
    return x1, maxSteps, ErrNoConvergence
}
```

Hãy thử với phương trình Kepler, từ hai đầu $-\pi$ và 0 của khoảng chứa nghiệm. Sai số của các giá trị đoán lần lượt là $0{,}631$; $-0{,}477$; $0{,}211$; $0{,}0633$; $-0{,}0108$; $5{,}08 \times 10^{-4}$; $3{,}97 \times 10^{-6}$; $-1{,}46 \times 10^{-9}$; $4{,}3 \times 10^{-15}$ rồi bằng 0. Các giá trị đoán đầu tiên rơi về cả hai phía của nghiệm. Từ giá trị thứ sáu trở đi, số chữ số đúng tăng lên khoảng 1,6 lần sau mỗi bước.

## Bậc 1,618

Phương pháp dây cung tuân theo một định luật sai số giống @eq:rts-newton-error, với cùng các điều kiện của định luật đó: $f''$ liên tục gần nghiệm, $f'(r) \ne 0$ và điểm xuất phát đủ gần. Định luật này đến từ cùng một ý tưởng, chỉ khác là dùng dây cung thay cho tiếp tuyến, và @exr:rts-secant-law sẽ dẫn ra nó từng bước. Nó có dạng

$$ e_{n+1} \approx C\, e_n e_{n-1}, \qquad C = \frac{f''(r)}{2f'(r)}. $$ {#eq:rts-secant-error}

Với phương trình Kepler, $C = -0{,}725$. Tích $-0{,}725 \times 3{,}97 \times 10^{-6} \times 5{,}08 \times 10^{-4}$ bằng $-1{,}46 \times 10^{-9}$, đúng là sai số thứ tám trong danh sách.

Như vậy nhanh đến mức nào? Giả sử các sai số dần tuân theo $\lvert e_{n+1} \rvert = A\lvert e_n \rvert^p$ với một bậc $p$ và một hằng số $A$ nào đó. Khi đó cũng có $\lvert e_n \rvert = A\lvert e_{n-1} \rvert^p$, nên $\lvert e_{n-1} \rvert = (\lvert e_n \rvert/A)^{1/p}$. Thay cả hai vào @eq:rts-secant-error. Vế trái là $A\lvert e_n \rvert^p$. Vế phải là $\lvert C \rvert \lvert e_n \rvert (\lvert e_n \rvert/A)^{1/p}$, tức một hằng số nhân với $\lvert e_n \rvert^{1 + 1/p}$. Với sai số nhỏ, hai lũy thừa của $\lvert e_n \rvert$ phải bằng nhau, nên $p = 1 + 1/p$. Đó là phương trình $p^2 - p - 1 = 0$, có nghiệm dương là

$$ p = \frac{1 + \sqrt5}{2} = 1.618. $$

Phương pháp dây cung hội tụ với bậc bằng tỉ lệ vàng. Tính theo từng bước, nó chậm hơn bậc 2 của phương pháp Newton, nhưng nhanh hơn nhiều so với bậc 1 của phương pháp chia đôi.

## Chi phí tính theo số lần tính hàm

Một cuộc đua công bằng phải đếm số lần tính hàm, chứ không đếm số bước. Mỗi bước Newton cần cả $f$ lẫn $f'$. Nếu tính $f'$ tốn bằng tính $f$, hai bước Newton tốn bốn lần tính và nâng sai số lên lũy thừa 4. Bốn bước dây cung cũng tốn bốn lần tính, nhưng nâng sai số lên lũy thừa $1{,}618^4 = 6{,}85$. Tính trên mỗi lần tính hàm, bậc của phương pháp Newton là $\sqrt2 = 1{,}414$, còn bậc của phương pháp dây cung là 1,618. @fig:rts-errors cho thấy cuộc đua trên phương trình Kepler:

```go file=examples/F5/roots/roots_test.go region=secantexample
func ExampleSecant() {
    f, df, _ := kepler2027()
    const tol = 1e-12
    xb, nb, _ := Bisect(f, -math.Pi, 0, tol)
    xn, nn, _ := Newton(f, df, -math.Pi, tol, 50)
    xs, ns, _ := Secant(f, -math.Pi, 0, tol, 50)
    xf, nf, _ := Safe(f, -math.Pi, 0, tol)
    fmt.Printf("bisection %.15f %2d\n", xb, nb)
    fmt.Printf("Newton    %.15f %2d\n", xn, nn)
    fmt.Printf("secant    %.15f %2d\n", xs, ns)
    fmt.Printf("safe      %.15f %2d\n", xf, nf)
    // Output:
    // bisection -0.841141184491239 42
    // Newton    -0.841141184491346  7
    // secant    -0.841141184491346 10
    // safe      -0.841141184491842 10
}
```

Với dung sai $10^{-12}$, phương pháp chia đôi cần 42 lần tính sau hai đầu mút. Phương pháp Newton cần 7 bước, tức 14 lần tính $f$ và $f'$. Phương pháp dây cung cần 10 lần. Khi đạo hàm tốn kém hơn $f$, hoặc hoàn toàn không biết, phương pháp dây cung thắng.

::: figure fig:rts-errors {fig=f5-03-errors width=1}
Sai số theo số lần tính $f$ đối với phương trình Kepler của sao chổi Encke vào ngày 1 tháng 1 năm 2027, trên thang logarit. Phương pháp chia đôi trên $[-\pi; 0]$ (chấm rỗng) nằm dọc một đường thẳng, mỗi lần tính được thêm một chữ số nhị phân. Phương pháp Newton từ $-\pi$ (chấm đặc) tính hai lần mỗi bước, cho $f$ và $f'$. Phương pháp dây cung từ $-\pi$ và 0 (dấu nhân) tính một lần. Cả hai đều chúc xuống dốc khi đã gần nghiệm, và cả hai chạm tới giới hạn của `float64` từ lâu trước phương pháp chia đôi.
:::

## Khi phương pháp dây cung thất bại

Phương pháp dây cung có các điểm yếu của phương pháp Newton, và thêm một điểm nữa: nó không giữ khoảng chứa nghiệm. Xét $f(x) = x^9 - 10^{-9}$, có nghiệm là 0,1, và xuất phát từ 0 và 2. Giá trị $f(2) = 512$ lớn áp đảo so với $f(0) = -10^{-9}$, nên đường thẳng qua hai điểm cắt trục hoành tại $3{,}9 \times 10^{-12}$. Đường thẳng tiếp theo, qua 2 và điểm vừa tìm, rơi vào $7{,}8 \times 10^{-12}$. Giờ cả hai điểm đều cho $f = -10^{-9}$ tới mọi chữ số, vì lũy thừa bậc chín của chúng nhỏ hơn rất nhiều so với khoảng cách giữa hai số dấu phẩy động kề nhau quanh $10^{-9}$. Đường thẳng nằm ngang, và `Secant` dừng với `ErrFlat` sau hai bước. Nếu xuất phát gần 0,1 thì nó đã hội tụ; xuất phát từ khoảng chứa nghiệm này thì nó thất bại.

## Một cách phối hợp an toàn

Phương pháp chia đôi chắc chắn nhưng chậm; phương pháp dây cung nhanh nhưng không chắc chắn. Nhiều tác giả trong thập niên 1960 đã kết hợp hai phương pháp, trong đó có Theodorus Dekker năm 1969, và Richard Brent làm cho cách phối hợp này an toàn vào năm 1971 [@brent1971]. Ý tưởng là luôn giữ một khoảng chứa nghiệm và thử một bước nhanh trước. Bước nhanh chỉ được nhận nếu nó rơi vào trong khoảng chứa nghiệm và khoảng đó đang thu hẹp đủ nhanh. Nếu không, phương pháp sẽ chia đôi. Hàm `Safe` là một phiên bản ngắn của ý tưởng đó:

```go file=examples/F5/roots/roots.go region=safe
// Safe keeps a bracket [a, b] of the root, as Bisect does, but tries a secant
// step through the last two points first. It takes the midpoint instead when
// the secant step leaves the bracket or when the last two steps have not
// halved it. A secant step shorter than tol/2 is lengthened to tol/2, so that
// it can land on the far side of the root. Safe returns the last point when
// the bracket is no longer than tol, with the number of evaluations of f
// after the two ends.
func Safe(f func(float64) float64, a, b, tol float64) (float64, int, error) {
    if a > b {
        a, b = b, a
    }
    fa, fb := f(a), f(b)
    switch {
    case fa == 0:
        return a, 0, nil
    case fb == 0:
        return b, 0, nil
    case (fa > 0) == (fb > 0):
        return 0, 0, ErrBracket
    }
    x0, f0, x1, f1 := a, fa, b, fb     // the last two points
    w2, w1 := math.Inf(1), math.Inf(1) // the bracket two steps and one step ago
    for n := 1; n <= 200; n++ {
        w := b - a
        x := a + w/2
        if f1 != f0 {
            d := -f1 * (x1 - x0) / (f1 - f0)
            if math.Abs(d) < tol/2 {
                d = math.Copysign(tol/2, d)
            }
            if s := x1 + d; s > a && s < b && w <= w2/2 {
                x = s
            }
        }
        fx := f(x)
        if fx == 0 {
            return x, n, nil
        }
        if (fx > 0) == (fa > 0) {
            a, fa = x, fx
        } else {
            b = x
        }
        x0, f0, x1, f1 = x1, f1, x, fx
        w2, w1 = w1, w
        if b-a <= tol {
            return x, n, nil
        }
    }
    return x1, 200, ErrNoConvergence
}
```

Hai quy tắc làm cho nó an toàn. Quy tắc thứ nhất là phép thử khoảng chứa nghiệm. Nếu hai bước vừa qua chưa làm khoảng giảm một nửa, bước tiếp theo sẽ là một bước chia đôi. Vì vậy, cứ ba bước thì khoảng chứa nghiệm giảm ít nhất một nửa. Do đó `Safe` cần nhiều nhất khoảng gấp ba số bước của phương pháp chia đôi, dù $f$ có ra sao, miễn là $f$ liên tục và đổi dấu. Quy tắc thứ hai là bước nhỏ nhất bằng $\mathrm{tol}/2$. Gần nghiệm, các bước dây cung nhích dần tới từ một phía, còn đầu bên kia của khoảng chứa nghiệm thì đứng yên. Bước được kéo dài sẽ nhảy qua nghiệm một chút, và khoảng chứa nghiệm khép lại tới dung sai.

Với phương trình Kepler, mọi bước của `Safe` đều là bước dây cung. Chín điểm mới đầu tiên của nó chính là các giá trị đoán của phương pháp dây cung thuần túy, mà ở đây không bao giờ rời khỏi khoảng chứa nghiệm. Điểm thứ mười là bước được kéo dài. Nó rơi qua nghiệm $5{,}0 \times 10^{-13}$, về phía bên kia, và khoảng chứa nghiệm khép lại. Điểm được trả về cách nghiệm chừng ấy, nằm trong dung sai $10^{-12}$, đúng như đã hứa. Với hàm lũy thừa bậc chín, nơi phương pháp dây cung thuần túy thất bại:

```go file=examples/F5/roots/roots_test.go region=ninth
func ExampleSafe() {
    f := func(x float64) float64 { return math.Pow(x, 9) - 1e-9 }
    x, n, err := Secant(f, 0, 2, 1e-12, 200)
    fmt.Printf("secant:    %.15f after %2d steps, %v\n", x, n, err)
    x, n, err = Safe(f, 0, 2, 1e-12)
    fmt.Printf("safe:      %.15f after %2d steps, %v\n", x, n, err)
    x, n, err = Bisect(f, 0, 2, 1e-12)
    fmt.Printf("bisection: %.15f after %2d steps, %v\n", x, n, err)
    // Output:
    // secant:    0.000000000007812 after  2 steps, roots: zero slope
    // safe:      0.099999999999500 after 23 steps, <nil>
    // bisection: 0.099999999999909 after 41 steps, <nil>
}
```

`Safe` nhích dần với hai bước dây cung, chia đôi, rồi lặp lại như vậy thêm bốn lần nữa. Sau lần chia đôi thứ năm, sai số là 0,022. Sau đó các bước dây cung tiếp quản, và tám lần tính nữa, lần cuối là một bước được kéo dài, đưa sai số xuống dưới $10^{-12}$. Nó cần 23 lần tính, so với 41 lần của phương pháp chia đôi.

Phương pháp Brent, có trong nhiều thư viện, thêm một ý tưởng nữa. Qua ba điểm gần nhất, nó dựng một parabol với $x$ là hàm của $f$. Giá trị đoán tiếp theo là điểm mà parabol đó cho $f = 0$. Đó là *nội suy bậc hai ngược*. Bậc của nó vào khoảng 1,84 [@brent1973]. Thư viện chuẩn của Go không có hàm tìm nghiệm, và khoảng một trăm dòng của `Bisect`, `Newton`, `Secant` và `Safe` đã đủ cho những gì cuốn sách này cần.

Vậy nên dùng phương pháp nào? Khi có khoảng chứa nghiệm mà không có đạo hàm, hãy dùng một cách phối hợp an toàn như `Safe` hoặc phương pháp Brent. Khi có điểm xuất phát tốt và đạo hàm rẻ, phương pháp Newton là nhanh nhất. Phương trình Kepler thuộc trường hợp này. Phương pháp chia đôi vẫn là phương pháp dự phòng, và là phương pháp mà bạn biết chi phí ngay từ trước khi bắt đầu.

::: check chk:rts-secant
1. Thực hiện một bước dây cung cho $f(x) = x^2 - 2$ từ $x_0 = 1$ và $x_1 = 2$. Giá trị $x_2$ bằng bao nhiêu, và nó cách $\sqrt2$ bao xa?
2. Sai số của một lần chạy phương pháp dây cung là $10^{-2}$ và $10^{-3}$, với $C = 1$. Hãy ước lượng hai sai số tiếp theo.
3. Vì sao `Safe` không bao giờ bước ra ngoài khoảng chứa nghiệm của nó, còn `Secant` thì có thể?
:::
