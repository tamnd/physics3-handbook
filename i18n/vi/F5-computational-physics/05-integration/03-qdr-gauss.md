---
title: Quy tắc Gauss
source: content/F5-computational-physics/05-integration/03-qdr-gauss.md
source_hash: "d414ad95"
translator: agent
reviewed_by: ""
---

Khi khớp một mô hình với dữ liệu, ta có thể phải gọi một tích phân hàng nghìn lần, mỗi lần với các tham số mới. Nhiệt dung của chất rắn trong mô hình Debye là một tích phân như thế. Ở đây hàm dưới dấu tích phân là một công thức, không phải một bảng số, và máy tính có thể tính nó tại bất kì điểm nào. Khi đó các điểm không cần cách đều nhau, và đặt chúng khéo léo lợi hơn là thêm điểm.

## Hai điểm, bốn điều kiện

Một quy tắc dùng $n$ điểm có dạng

$$ \int_{-1}^{1} f(t)\,\mathrm{d}t \approx \sum_{k=1}^{n} w_k f(t_k), $$ {#eq:qdr-gauss-form}

với các *nút* $t_k$ và các *trọng số* $w_k$. Quy tắc hình thang và quy tắc Simpson cố định các nút ở những bước bằng nhau và chỉ chọn trọng số. Nếu các nút cũng được chọn tự do, quy tắc có $2n$ con số để chọn. Như thế là đủ để nó đúng chính xác với $2n$ lũy thừa $1, t, \dots, t^{2n-1}$, và do đó với mọi đa thức bậc không quá $2n - 1$.

Lấy $n = 2$. Quy tắc phải đúng chính xác với $1$, $t$, $t^2$ và $t^3$, mà tích phân trên $[-1; 1]$ lần lượt là 2, 0, $\tfrac23$ và 0:

$$ w_1 + w_2 = 2, \quad w_1 t_1 + w_2 t_2 = 0, \quad w_1 t_1^2 + w_2 t_2^2 = \tfrac23, \quad w_1 t_1^3 + w_2 t_2^3 = 0. $$

Thử một quy tắc đối xứng, với $t_2 = -t_1$ và $w_2 = w_1$. Khi đó điều kiện thứ hai và thứ tư được thỏa mãn. Điều kiện thứ nhất cho $w_1 = w_2 = 1$. Điều kiện thứ ba cho $2t_1^2 = \tfrac23$, nên $t_1 = 1/\sqrt3 = 0{,}57735$. Quy tắc

$$ \int_{-1}^{1} f(t)\,\mathrm{d}t \approx f\bigl(-1/\sqrt3\bigr) + f\bigl(1/\sqrt3\bigr) $$

dùng hai giá trị và đúng chính xác với mọi đa thức bậc ba. Quy tắc Simpson cần ba giá trị để làm được như vậy.

## Các nút là nghiệm của đa thức Legendre

Với $n$ lớn hơn, các phương trình là phi tuyến, và có một con đường tốt hơn. Các *đa thức Legendre* $P_0 = 1$, $P_1 = t$, $P_2 = (3t^2 - 1)/2$, và cứ thế tiếp tục, trực giao trên $[-1; 1]$. Nghĩa là $\int_{-1}^1 P_m P_n\,\mathrm{d}t = 0$ khi $m \ne n$. Vì vậy $P_n$ trực giao với mọi đa thức có bậc nhỏ hơn $n$. Các đa thức này được tính theo hệ thức truy hồi

$$ (k + 1) P_{k+1}(t) = (2k + 1)\, t\, P_k(t) - k\, P_{k-1}(t). $$ {#eq:qdr-legendre}

*Quy tắc Gauss-Legendre* với $n$ điểm lấy $n$ nghiệm của $P_n$ làm các nút. Các trọng số của nó là những số làm cho nó đúng chính xác với mọi đa thức có bậc nhỏ hơn $n$. Vậy vì sao nó lại đúng chính xác tới bậc $2n - 1$? Gọi $p$ là một đa thức như thế. Chia $p$ cho $P_n$, được thương $q$ và dư $r$:

$$ p = q P_n + r, $$

trong đó $q$ và $r$ đều có bậc nhỏ hơn $n$. Tích phân của $q P_n$ bằng 0, do tính trực giao. Quy tắc cũng cho 0 với $q P_n$, vì $P_n$ bằng 0 tại mọi nút. Chỉ còn lại $r$, và quy tắc đúng chính xác với $r$ nhờ cách chọn trọng số. Vậy quy tắc đúng chính xác với $p$.

Các trọng số có dạng

$$ w_k = \frac{2}{(1 - t_k^2)\, P_n'(t_k)^2}, $$ {#eq:qdr-gauss-weights}

và tất cả đều dương [@davis1984]. Chứng minh có trong math3:C1. Trọng số dương là điều quan trọng: một quy tắc có trọng số âm có thể khuếch đại sai số làm tròn trong các giá trị.

Với một hàm trơn, quy tắc không đúng chính xác, nhưng sai số của nó nhỏ. Giả sử $f$ có đạo hàm cấp $2n$ liên tục trên $[a; b]$. Khi đó sai số của quy tắc $n$ điểm trên $[a; b]$ là

$$ G_n - I = -\frac{(b - a)^{2n+1} (n!)^4}{(2n + 1)\,\bigl((2n)!\bigr)^3}\, f^{(2n)}(\xi) $$ {#eq:qdr-gauss-error}

với một $\xi$ nào đó trong $[a; b]$. Các giai thừa ở mẫu số tăng rất nhanh. Với một hàm có các đạo hàm không quá lớn, sai số giảm nhanh hơn mọi lũy thừa cố định của $1/n$.

## Tìm nút bằng phương pháp Newton

Với $n$ lớn, các nghiệm của $P_n$ không có công thức, nhưng phương pháp Newton tìm được chúng. Hệ thức truy hồi @eq:qdr-legendre cho $P_n(t)$, và từ đó cho đạo hàm $P_n'(t) = n(t P_n - P_{n-1})/(t^2 - 1)$. Nghiệm thứ $k$, đếm từ $k = 0$, nằm gần $\cos\bigl(\pi(k + \tfrac34)/(n + \tfrac12)\bigr)$, và phương pháp Newton bắt đầu từ đó. Để lấy tích phân trên $[a; b]$, quy tắc đổi $t$ thành $x = (a + b)/2 + (b - a)t/2$ và nhân với $(b - a)/2$. Trong Go:

```go file=examples/F5/quad/quad.go region=legendre
// Legendre returns P_n(x) and its derivative from the recurrence
// (k+1) P_{k+1} = (2k+1) x P_k - k P_{k-1}, for |x| < 1.
func Legendre(n int, x float64) (p, dp float64) {
    p0, p1 := 1.0, x
    if n == 0 {
        return 1, 0
    }
    for k := 1; k < n; k++ {
        p0, p1 = p1, (float64(2*k+1)*x*p1-float64(k)*p0)/float64(k+1)
    }
    return p1, float64(n) * (x*p1 - p0) / (x*x - 1)
}

// GaussNodes returns the n nodes and weights of the Gauss-Legendre rule on
// [-1, 1]. The nodes are the roots of P_n, found by Newton's method from the
// guesses cos(π(k + 3/4)/(n + 1/2)); the weights are 2/((1 - x²) P_n'(x)²).
func GaussNodes(n int) (x, w []float64) {
    x, w = make([]float64, n), make([]float64, n)
    for k := range n {
        r := math.Cos(math.Pi * (float64(k) + 0.75) / (float64(n) + 0.5))
        for range 100 {
            p, dp := Legendre(n, r)
            step := p / dp
            r -= step
            if math.Abs(step) < 1e-15 {
                break
            }
        }
        _, dp := Legendre(n, r)
        x[k], w[k] = r, 2/((1-r*r)*dp*dp)
    }
    return x, w
}

// Gauss returns the n-point Gauss-Legendre rule for the integral of f over
// [a, b], with the nodes mapped from [-1, 1] by x = (a + b)/2 + (b - a) t/2.
func Gauss(f func(float64) float64, a, b float64, n int) float64 {
    t, w := GaussNodes(n)
    c, r := (a+b)/2, (b-a)/2
    s := 0.0
    for k := range n {
        s += w[k] * f(c+r*t[k])
    }
    return r * s
}
```

Phép thử in ra các nút và trọng số cho hai, ba và bốn điểm:

```go file=examples/F5/quad/quad_test.go region=nodesexample
func ExampleGaussNodes() {
    for n := 2; n <= 4; n++ {
        x, w := GaussNodes(n)
        fmt.Printf("n = %d:", n)
        for k := range n {
            fmt.Printf("  (%.6f, %.6f)", x[k], w[k])
        }
        fmt.Println()
    }
    // Output:
    // n = 2:  (0.577350, 1.000000)  (-0.577350, 1.000000)
    // n = 3:  (0.774597, 0.555556)  (0.000000, 0.888889)  (-0.774597, 0.555556)
    // n = 4:  (0.861136, 0.347855)  (0.339981, 0.652145)  (-0.339981, 0.652145)  (-0.861136, 0.347855)
}
```

Quy tắc hai điểm chính là quy tắc ta đã tìm bằng tay. Quy tắc ba điểm có các nút 0 và $\pm\sqrt{3/5} = \pm 0{,}774597$, với các trọng số $\tfrac89$ và $\tfrac59$. Ở mọi hàng, tổng các trọng số bằng 2, tức là độ dài của $[-1; 1]$. @fig:qdr-gauss cho thấy các nút là nghiệm của $P_n$, và chúng dồn về hai đầu khi $n$ tăng.

::: figure fig:qdr-gauss {fig=f5-05-gauss width=1}
(a) Đa thức Legendre $P_4$ trên $[-1; 1]$. Bốn nghiệm của nó, đánh dấu bằng các chấm, là các nút của quy tắc Gauss bốn điểm. (b) Các trọng số theo các nút, cho các quy tắc Gauss với 4, 8 và 16 điểm. Các nút dồn về hai đầu đoạn, nơi các trọng số nhỏ.
:::

## Bốn quy tắc trên hàm sin

Phép thử áp dụng quy tắc cho $\int_0^\pi \sin x\,\mathrm{d}x$ với 2, 4, 6 và 8 điểm:

```go file=examples/F5/quad/quad_test.go region=gaussexample
func ExampleGauss() {
    for n := 2; n <= 8; n += 2 {
        fmt.Printf("%d points: error %10.3e\n", n, Gauss(math.Sin, 0, math.Pi, n)-2)
    }
    // Output:
    // 2 points: error -6.418e-02
    // 4 points: error -1.577e-05
    // 6 points: error -5.227e-10
    // 8 points: error -4.219e-15
}
```

Hai điểm cho sai số $-0{,}064$. Vì $\lvert \sin \xi \rvert \le 1$, @eq:qdr-gauss-error chặn độ lớn của sai số này bởi $\pi^5 \times 16/(5 \times 24^3) = 0{,}071$, và cho đúng dấu. Mỗi lần thêm hai điểm, sai số giảm 4000 lần trở lên. Tám điểm đạt $4 \times 10^{-15}$, gần mức sai số làm tròn.

@fig:qdr-errors so sánh bốn quy tắc theo số giá trị mà chúng dùng. Với 9 giá trị, sai số hình thang là $2{,}6 \times 10^{-2}$ và sai số Simpson là $2{,}7 \times 10^{-4}$. Đường chéo của bảng Romberg đạt $5{,}6 \times 10^{-6}$. Quy tắc Gauss với 8 giá trị đạt $4 \times 10^{-15}$. Với một hàm dưới dấu tích phân trơn và tính được tại mọi điểm, quy tắc Gauss thắng.

::: figure fig:qdr-errors {fig=f5-05-errors width=0.8 interactive=qdr-rules}
Độ lớn sai số của bốn quy tắc cho $\int_0^\pi \sin x\,\mathrm{d}x$ theo số giá trị của hàm sin mà chúng dùng, trên trục log-log. Sai số hình thang và sai số Simpson nằm trên các đường thẳng có hệ số góc $-2$ và $-4$. Đường chéo của bảng Romberg và quy tắc Gauss giảm nhanh hơn mọi đường thẳng, cho tới khi sai số làm tròn chặn quy tắc Gauss ở gần $10^{-15}$.
:::

Chiến thắng này có điều kiện. Các nút là những điểm vô tỉ, nên quy tắc Gauss không dùng được các mẫu lấy với bước bằng nhau, như các số đọc của điện thoại. Các quy tắc $n$ điểm và $2n$ điểm hầu như không có nút chung. Vì vậy, ước lượng sai số từ hai quy tắc Gauss tốn nhiều giá trị hơn ước lượng từ hai quy tắc hình thang. Do đó các thư viện ghép một quy tắc Gauss với một quy tắc *Kronrod* dùng lại các nút của nó [@press2007]. Ngoài ra, sự giảm nhanh đòi hỏi các đạo hàm trơn. @sec:qdr-singular gặp một hàm dưới dấu tích phân vô hạn tại một đầu, và ở đó quy tắc Gauss mất gần hết lợi thế.

::: check chk:qdr-gauss
1. Kiểm tra rằng quy tắc Gauss hai điểm đúng chính xác với $t^2$ nhưng không đúng với $t^4$ trên $[-1; 1]$. Nó cho kết quả gì với $t^4$?
2. Dùng quy tắc ba điểm để tìm $\int_{-1}^{1} t^4\,\mathrm{d}t$, rồi so sánh với $\tfrac25$.
3. Đổi quy tắc hai điểm sang đoạn $[0; 2]$. Các nút nằm ở đâu, và các trọng số bằng bao nhiêu?
:::
