---
title: Sai phân hữu hạn
source: content/F5-computational-physics/09-boundary-value-problems/02-bvp-differences.md
source_hash: "e99d6082"
translator: agent
reviewed_by: ""
---

Phương pháp bắn dựng nghiệm từ một đầu, hết bước này đến bước khác. Sai phân hữu hạn tìm toàn bộ nghiệm cùng một lúc. Cách này thay phương trình vi phân bằng một phương trình tuyến tính ở mỗi điểm của một lưới, rồi giải cả hệ.

## Một cánh tản nhiệt dạng thanh

Một điốt phát quang (LED) công suất vài oát được gắn trên một bộ tản nhiệt, tức một khối nhôm có các thanh dựng đứng trên đó. Mỗi thanh dẫn nhiệt từ chân dọc theo chiều dài của nó, rồi truyền nhiệt cho không khí qua bề mặt. Gọi $\theta(x)$ là phần nhiệt độ của thanh cao hơn không khí, ở khoảng cách $x$ tính từ chân. Xét một lát dài $\mathrm{d}x$. Nhiệt đi vào lát dọc theo thanh nhờ sự dẫn nhiệt, bằng $-kA\,\theta'$ ở mỗi mặt, trong đó $k$ là độ dẫn nhiệt và $A$ là tiết diện. Hiệu giữa hai mặt, $kA\,\theta''\,\mathrm{d}x$, phải bằng lượng nhiệt mà bề mặt truyền cho không khí, $\alpha P\,\theta\,\mathrm{d}x$. Ở đây $\alpha$ là hệ số truyền nhiệt và $P$ là chu vi. Với một thanh tròn đường kính $D$, $P/A = 4/D$, và
$$ \theta'' = \mu^2\theta , \qquad \mu^2 = \frac{\alpha P}{kA} = \frac{4\alpha}{kD} . $$ {#eq:bvp-fin}
Chân được giữ ở $\theta(0) = \theta_\mathrm{b}$. Đầu mút nhỏ và toả ít nhiệt, nên ta coi nó là cách nhiệt: $\theta'(L) = 0$. Khi đó nghiệm là
$$ \theta(x) = \theta_\mathrm{b}\,\frac{\cosh\mu(L - x)}{\cosh\mu L} . $$ {#eq:bvp-fin-exact}

Lấy một thanh bằng hợp kim nhôm, $k = 200$ W/(m K), đường kính 5 mm và dài 50 mm, trong không khí lặng với $\alpha = 10$ W/(m$^2$ K), và chân nóng hơn không khí 40 K. Khi đó $\mu = 6{,}3246$ trên mét và $\mu L = 0{,}3162$. Đầu mút ở 38,080076 K, chỉ mát hơn chân 1,9 K. Thanh ngắn so với $1/\mu = 16$ cm, nên gần như cả thanh làm việc ở nhiệt độ của chân.

## Các hàng của một hệ ba đường chéo

Đặt các điểm $x_i = ih$ trên thanh, với $h = L/n$ và $i$ từ 0 đến $n$, và viết $\theta_i$ thay cho $\theta(x_i)$. Ở mỗi điểm, thay $\theta''$ bằng sai phân bậc hai @eq:drv-second của Chương 4. Nhân với $h^2$, phương trình ở điểm $i$ có dạng
$$ \theta_{i-1} - (2 + \mu^2h^2)\,\theta_i + \theta_{i+1} = 0 . $$ {#eq:bvp-fin-row}
Ở $i = 1$, điểm lân cận $\theta_0 = \theta_\mathrm{b}$ đã biết, nên nó được chuyển sang vế phải. Ở đầu mút, hàng cần $\theta_{n+1}$, một điểm nằm ngoài đầu thanh. Một **điểm ảo** như thế là một điểm của lưới nằm ngoài vật, thêm vào chỉ để viết hàng cuối; giá trị ở đó không phải là nhiệt độ của vật nào cả. Nó chỉ giúp viết điều kiện ở đầu mút. Sai phân trung tâm của hệ số góc tại $x_n$ là $(\theta_{n+1} - \theta_{n-1})/2h$, và đầu mút cách nhiệt đặt nó bằng không. Vậy $\theta_{n+1} = \theta_{n-1}$, và hàng cuối trở thành $2\theta_{n-1} - (2 + \mu^2h^2)\,\theta_n = 0$. Với $q = \mu^2h^2$ và $n = 3$, hệ là
$$ \begin{pmatrix} -(2 + q) & 1 & 0 \\ 1 & -(2 + q) & 1 \\ 0 & 2 & -(2 + q) \end{pmatrix} \begin{pmatrix} \theta_1 \\ \theta_2 \\ \theta_3 \end{pmatrix} = \begin{pmatrix} -\theta_\mathrm{b} \\ 0 \\ 0 \end{pmatrix} . $$ {#eq:bvp-fin-matrix}

Ma trận này có dạng ba đường chéo, giống mạch thang điện trở của @sec:lin-lu, và cùng phép khử ấy giải nó trong khoảng $8n$ phép tính. Trên mỗi hàng, độ lớn của phần tử đường chéo ít nhất bằng tổng độ lớn của hai phần tử kia, $2 + q \ge 2$, nên không cần đổi chỗ hàng nào. Gói của chương này có bản riêng của bộ giải. Bản này báo một phần tử trụ bằng 0 thay vì chia cho nó:

```go file=examples/F5/eigen/eigen.go region=tridiag
// Tridiag solves the tridiagonal system with the sub-diagonal a, the
// diagonal b and the super-diagonal c for the right side d, by elimination
// without row exchanges. Row i reads a[i] x[i-1] + b[i] x[i] + c[i] x[i+1] =
// d[i]; a[0] and c[n-1] are not used. The inputs are left unchanged.
func Tridiag(a, b, c, d []float64) ([]float64, error) {
    n := len(b)
    cp, x := make([]float64, n), make([]float64, n)
    piv := b[0]
    for i := 0; i < n; i++ {
        if i > 0 {
            piv = b[i] - a[i]*cp[i-1]
        }
        if piv == 0 {
            return nil, errors.New("eigen: zero pivot")
        }
        if i < n-1 {
            cp[i] = c[i] / piv
        }
        x[i] = d[i]
        if i > 0 {
            x[i] -= a[i] * x[i-1]
        }
        x[i] /= piv
    }
    for i := n - 2; i >= 0; i-- {
        x[i] -= cp[i] * x[i+1]
    }
    return x, nil
}
```

`Fin` lập các hàng @eq:bvp-fin-row với điểm ảo rồi gọi bộ giải:

```go file=examples/F5/eigen/eigen.go region=fin
// Fin solves the equation of a fin, whose second derivative is μ²θ, on
// [0, L], with θ(0) = θb at the base and θ'(L) = 0 at the tip, by central
// differences on n intervals. The tip row uses a ghost point at L + h with
// θ = θ(L - h). It returns θ at the n + 1 points.
func Fin(mu, l, thb float64, n int) ([]float64, error) {
    h := l / float64(n)
    a, b, c, d := make([]float64, n), make([]float64, n), make([]float64, n), make([]float64, n)
    for i := range b { // the unknown i is θ at x = (i+1)h
        a[i], b[i], c[i] = 1, -(2 + mu*mu*h*h), 1
    }
    d[0] = -thb // θ0 = θb moves to the right side
    a[n-1] = 2  // the ghost point doubles the left neighbour of the tip
    th, err := Tridiag(a, b, c, d)
    if err != nil {
        return nil, err
    }
    return append([]float64{thb}, th...), nil
}
```

## Sai số giảm theo h bình phương

`Example_fin` giải thanh với 5 đến 80 khoảng và so sánh đầu mút với @eq:bvp-fin-exact:

```go file=examples/F5/eigen/diff_test.go region=fin
// A pin fin of aluminium alloy on the heat sink of an LED: 5 mm across and
// 50 mm long, k = 200 W/(m K), in still air with α = 10 W/(m² K), its base
// 40 K above the air. The tip is taken as insulated.
func Example_fin() {
    k, alpha, dia, l, thb := 200.0, 10.0, 0.005, 0.05, 40.0
    mu := math.Sqrt(4 * alpha / (k * dia)) // per m
    exact := thb / math.Cosh(mu*l)
    fmt.Printf("mu = %.4f per m, mu L = %.4f, tip %.6f K\n", mu, mu*l, exact)
    prev := 0.0
    for _, n := range []int{5, 10, 20, 40, 80} {
        th, _ := Fin(mu, l, thb, n)
        err := th[n] - exact
        if prev == 0 {
            fmt.Printf("n = %2d: tip %.6f K, error %.3e K\n", n, th[n], err)
        } else {
            fmt.Printf("n = %2d: tip %.6f K, error %.3e K, ratio %.3f\n", n, th[n], err, prev/err)
        }
        prev = err
    }
    // Output:
    // mu = 6.3246 per m, mu L = 0.3162, tip 38.080076 K
    // n =  5: tip 38.080690 K, error 6.140e-04 K
    // n = 10: tip 38.080230 K, error 1.536e-04 K, ratio 3.998
    // n = 20: tip 38.080115 K, error 3.839e-05 K, ratio 4.000
    // n = 40: tip 38.080086 K, error 9.599e-06 K, ratio 4.000
    // n = 80: tip 38.080079 K, error 2.400e-06 K, ratio 4.000
}
```

::: figure fig:bvp-fin {fig=f5-09-fin width=1}
Thanh tản nhiệt của @eq:bvp-fin, dài 50 mm, với $\mu = 6{,}3246$ trên mét và chân nóng hơn không khí 40 K. (a) Nhiệt độ dọc theo thanh: nghiệm chính xác @eq:bvp-fin-exact (màu nhấn) và lưới 5 khoảng (các chấm). Lưới nằm trên đường cong, lệch không quá $10^{-3}$ K. (b) Sai số của đầu mút theo số khoảng $n$, từ 5 đến $10^6$, trên thang logarit. Với điểm ảo (màu nhấn), sai số giảm theo $h^2$, dọc theo đường chấm có hệ số góc $-2$, tới $1{,}8 \times 10^{-8}$ K ở $n = 1000$. Đến $n = 5000$ các điểm tản mát, và xa hơn nữa thì sự làm tròn làm sai số tăng trở lại. Với hàng ở đầu mút bậc nhất (nét đứt), sai số chỉ giảm theo $h$.
:::

Mỗi lần $n$ gấp đôi, sai số được chia cho 4,000. Sai số có bậc $h^2$, như sai phân bậc hai. Lí do như sau. Đặt các giá trị chính xác $\theta(x_i)$ vào @eq:bvp-fin-row. Khi đó mỗi hàng lệch khỏi số không một lượng $h^4\theta''''/12$, theo số hạng sai số của @eq:drv-second. Gọi $e_i$ là giá trị trên lưới trừ giá trị chính xác tại $x_i$. Khi đó các sai số $e_i$ thỏa mãn cùng các hàng ấy, với lượng lệch nhỏ đó ở vế phải nhưng đổi dấu. Chia cho $h^2$, chúng là dạng sai phân của $e'' = \mu^2 e - (h^2/12)\,\theta''''$: phương trình của chính thanh ấy với một nguồn nhiệt nhỏ, cỡ $h^2$, rải dọc theo nó. Thanh đáp lại một nguồn cỡ $h^2$ bằng một nhiệt độ cỡ $h^2$. Vậy sai số của toàn bộ nghiệm có bậc $h^2$, không lớn hơn, dù có $n$ hàng và hàng nào cũng góp một phần.

Lập luận này cần mọi hàng đều có bậc hai, cả hàng ở đầu mút. `Example_finOneSided` viết điều kiện ở đầu mút thành $\theta_n = \theta_{n-1}$, tức hệ số góc tính bằng sai phân một phía bậc nhất:

```go file=examples/F5/eigen/diff_test.go region=onesided
// The fin again, with the tip condition written as θ_n = θ_(n-1), a
// difference of the first order, instead of the ghost point.
func Example_finOneSided() {
    mu, l, thb := math.Sqrt(40.0), 0.05, 40.0
    exact := thb / math.Cosh(mu*l)
    for _, n := range []int{10, 20, 40, 80} {
        h := l / float64(n)
        a, b, c, d := make([]float64, n), make([]float64, n), make([]float64, n), make([]float64, n)
        for i := range b {
            a[i], b[i], c[i] = 1, -(2 + mu*mu*h*h), 1
        }
        d[0] = -thb
        a[n-1], b[n-1] = 1, -1 // the last row says θ_n - θ_(n-1) = 0
        th, _ := Tridiag(a, b, c, d)
        fmt.Printf("n = %2d: tip error %.3e K\n", n, th[n-1]-exact)
    }
    // Output:
    // n = 10: tip error 1.853e-01 K
    // n = 20: tip error 9.241e-02 K
    // n = 40: tip error 4.614e-02 K
    // n = 80: tip error 2.305e-02 K
}
```

Bây giờ sai số là 0,185 K với $n = 10$, gấp hơn một nghìn lần sai số khi dùng điểm ảo, và nó chỉ giảm một nửa mỗi lần $n$ gấp đôi. Chỉ một hàng kém cũng làm hỏng nghiệm ở mọi nơi, vì sai số của nó tác dụng như một nguồn nhiệt ở đầu mút, và nguồn này không co lại đủ nhanh.

## Bước quá nhỏ

Bước có thể giảm tới đâu? `Example_finRounding` chia thanh thành từ 10 đến một triệu khoảng:

```go file=examples/F5/eigen/diff_test.go region=finround
// The same fin on finer and finer grids: the error of the tip falls as h²
// until rounding takes over.
func Example_finRounding() {
    mu, l, thb := math.Sqrt(40.0), 0.05, 40.0
    exact := thb / math.Cosh(mu*l)
    for _, n := range []int{10, 100, 1000, 10000, 100000, 1000000} {
        th, _ := Fin(mu, l, thb, n)
        h := l / float64(n)
        m2 := mu * mu * h * h
        stored := (2 + m2) - 2 // the part of the diagonal that carries μ²
        fmt.Printf("n = %7d: error %+.1e K, mu^2 h^2 = %.0e stored off by %+.1e\n", n, th[n]-exact, m2,
            (stored-m2)/m2)
    }
    // Output:
    // n =      10: error +1.5e-04 K, mu^2 h^2 = 1e-03 stored off by -1.1e-13
    // n =     100: error +1.5e-06 K, mu^2 h^2 = 1e-05 stored off by +6.6e-12
    // n =    1000: error +1.8e-08 K, mu^2 h^2 = 1e-07 stored off by -1.6e-09
    // n =   10000: error -1.5e-07 K, mu^2 h^2 = 1e-09 stored off by +8.3e-08
    // n =  100000: error -1.0e-07 K, mu^2 h^2 = 1e-11 stored off by +8.3e-08
    // n = 1000000: error +1.5e-03 K, mu^2 h^2 = 1e-13 stored off by -8.0e-04
}
```

Sai số giảm theo $h^2$ xuống tới $1{,}8 \times 10^{-8}$ K ở $n = 1000$. Giữa 1000 và 5000 khoảng, sai số của công thức và sai số làm tròn có cùng độ lớn, và các điểm ở hình (b) của @fig:bvp-fin tản mát. Xa hơn nữa sai số tăng, lên $1{,}5 \times 10^{-7}$ K ở $n = 10^4$ và $1{,}5 \times 10^{-3}$ K ở $n = 10^6$. Nguyên nhân là phần tử đường chéo $2 + \mu^2h^2$. Toàn bộ vật lí của thanh, tức phần nhiệt mất vào không khí, nằm trong phần nhỏ $\mu^2h^2$. Ở $n = 10^6$ phần này bằng $10^{-13}$, trong khi các số float64 gần 2 cách nhau $4{,}4 \times 10^{-16}$. Vậy tổng chỉ giữ được khoảng ba chữ số của $\mu^2h^2$. Chương trình in ra phần được lưu lệch bao nhiêu: nhỏ hơn 0,08 phần trăm ở $n = 10^6$. Điều đó giống như một thanh có $\mu^2$ nhỏ hơn 0,08 phần trăm. Từ @eq:bvp-fin-exact, đầu mút thay đổi theo $\mu^2$ một lượng
$$ \frac{\partial\theta(L)}{\partial\ln\mu^2} = -\frac{\theta(L)\,\mu L\tanh\mu L}{2} = -1.843\ \text{K} , $$ {#eq:bvp-fin-sensitivity}
nên đầu mút ra ấm hơn $1{,}843 \times 8{,}0 \times 10^{-4} = 1{,}5 \times 10^{-3}$ K, đúng bằng sai số được in ra. Ở $n = 10^4$, phần được lưu lớn hơn $8{,}3 \times 10^{-8}$, và điều đó dự đoán $-1{,}5 \times 10^{-7}$ K, cũng đúng như được in ra. Ở $n = 10^5$, sự làm tròn của phép khử góp thêm vào.

Đây lại là sự cân bằng của @sec:drv-best-step: bước nhỏ hơn làm giảm sai số của công thức, nhưng để lại cho các số mang đáp số ít chữ số hơn. Cách chữa là đừng lấy $h$ nhỏ đến thế. Một nghìn khoảng cho đầu mút chính xác tới $2 \times 10^{-8}$ K, vượt xa mọi thứ mà một nhiệt kế có thể kiểm tra. Trên một bộ xử lí gộp một phép nhân và một phép cộng vào một lần làm tròn, các chữ số cuối của những sai số dưới $10^{-6}$ K có thể khác, nhưng quy luật thì không đổi.

::: check chk:bvp-differences
1. Viết các hàng của thanh với $n = 2$, có điểm ảo, rồi giải chúng để tìm $\theta_1$ và $\theta_2$ theo $\theta_\mathrm{b}$ và $q = \mu^2h^2$.
2. Với 40 khoảng, sai số của đầu mút là $9{,}6 \times 10^{-6}$ K. Hãy dự đoán nó với 160 khoảng.
3. Điểm ảo nằm ngoài thanh. Vì sao nó không xuất hiện trong các ẩn của @eq:bvp-fin-matrix?
:::
