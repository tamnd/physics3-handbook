---
title: Nội suy
source: content/F5-computational-physics/04-derivatives-and-interpolation/04-drv-interpolation.md
source_hash: "7fc3f762"
translator: agent
reviewed_by: ""
---

Các sai phân trung tâm của @sec:drv-differences cho tốc độ của Bolt tại các vạch 10, 20, ..., 90 m. Theo thiết bị laser, anh đạt tốc độ cao nhất tại 67,9 m, giữa hai vạch. Muốn hỏi tốc độ lớn nhất ở đâu, bạn cần thời gian tại mọi quãng đường, không chỉ tại các vạch. Một đường cong đi qua các điểm trong bảng cho ta điều đó, và hệ số góc của nó cho tốc độ ở mọi chỗ. Việc vẽ một đường cong như thế gọi là *nội suy*. Mục này dựng hai loại đường cong: một đa thức đi qua tất cả các điểm, và một chuỗi các đa thức bậc ba nối với nhau.

## Đa thức đi qua các điểm

Cho $x_0, x_1, \dots, x_n$ là các số phân biệt, gọi là các *nút*, và $y_0, \dots, y_n$ là các giá trị tùy ý. Có đúng một đa thức $p$ bậc không quá $n$ thỏa mãn $p(x_j) = y_j$ với mọi $j$. Lagrange viết nó thành một tổng:

$$ p(x) = \sum_{j=0}^{n} y_j L_j(x), \qquad L_j(x) = \prod_{k \ne j} \frac{x - x_k}{x_j - x_k}. $$ {#eq:drv-lagrange}

Mỗi $L_j$ là tích của $n$ thừa số, nên nó là một đa thức bậc $n$. Tại $x_j$ mọi thừa số đều bằng 1, còn tại một nút khác thì có một thừa số bằng 0. Vậy $L_j$ bằng 1 tại nút của chính nó và bằng 0 tại các nút còn lại, nên $p(x_j) = y_j$.

Không có đa thức nào khác làm được như vậy. Giả sử $q$ cũng có bậc không quá $n$ và đi qua các điểm đó. Khi đó $p - q$ có bậc không quá $n$ và triệt tiêu tại $n + 1$ nút. Một đa thức khác không, bậc không quá $n$, có nhiều nhất $n$ nghiệm. Vậy $p - q$ bằng không.

Trong Go, @eq:drv-lagrange trở thành hai vòng lặp:

```go file=examples/F5/spline/spline.go region=lagrange
// Lagrange returns the value at x of the polynomial of degree n-1 through the
// n points (xs[i], ys[i]). The nodes xs must be distinct.
func Lagrange(xs, ys []float64, x float64) float64 {
    s := 0.0
    for i := range xs {
        l := 1.0 // the basis polynomial of node i, 1 at xs[i] and 0 at the others
        for j := range xs {
            if j != i {
                l *= (x - xs[j]) / (xs[i] - xs[j])
            }
        }
        s += ys[i] * l
    }
    return s
}
```

Mỗi giá trị tốn khoảng $n^2$ phép tính. Với số ít nút dùng ở đây, chi phí đó là nhỏ.

## Sai số của phép nội suy

Đa thức $p$ cách hàm $f$ đã cho các giá trị $y_j = f(x_j)$ bao xa? Giả sử $f$ có các đạo hàm liên tục tới cấp $n + 1$ trên một khoảng $I$ chứa các nút và điểm $x$. Khi đó có một $\xi$ thuộc $I$ sao cho

$$ f(x) - p(x) = \frac{f^{(n+1)}(\xi)}{(n + 1)!} \prod_{j=0}^{n} (x - x_j). $$ {#eq:drv-interp-error}

Công thức này giống phần dư trong định lí Taylor, với $n + 1$ thừa số $x - x_j$ thay cho $(x - x_0)^{n+1}$.

Chứng minh dùng định lí Rolle: giữa hai không điểm của một hàm trơn có một không điểm của đạo hàm của nó. Tại một nút, cả hai vế của @eq:drv-interp-error đều bằng 0, nên ta lấy $x$ khác các nút. Đặt $w(s) = \prod_j (s - x_j)$ và gọi nó là *tích nút*. Chọn hằng số $K$ sao cho hàm $g(s) = f(s) - p(s) - K w(s)$ triệt tiêu tại $s = x$. Khi đó $g$ triệt tiêu tại $n + 2$ điểm: $n + 1$ nút và $x$. Theo định lí Rolle, $g'$ có $n + 1$ không điểm trong $I$, $g''$ có $n$, và $g^{(n+1)}$ có ít nhất một, tại một điểm $\xi$ nào đó. Đa thức $p$ có bậc không quá $n$, nên đạo hàm cấp $n + 1$ của nó bằng 0. Tích nút bắt đầu bằng $s^{n+1}$, nên đạo hàm cấp đó của nó bằng $(n + 1)!$. Do đó $0 = g^{(n+1)}(\xi) = f^{(n+1)}(\xi) - K (n + 1)!$. Từ đây ta có $K$, và $g(x) = 0$ trở thành @eq:drv-interp-error.

Sai số có hai thừa số. Đạo hàm phụ thuộc vào $f$. Tích nút chỉ phụ thuộc vào vị trí các nút, và phần đó bạn có thể chọn.

## Hàm Runge

Năm 1901, Carl Runge xét hàm $f(x) = 1/(1 + 25x^2)$ trên $[-1; 1]$ [@trefethen2019, Chapter 13]. Đó là một cái bướu trơn, không có góc gãy. Ông cho các đa thức đi qua nó tại ngày càng nhiều nút cách đều, và chúng ngày càng tệ hơn. Đoạn kiểm thử dưới đây lặp lại thí nghiệm của ông. Nó in ra sai số lớn nhất trên 2001 điểm của $[-1; 1]$, với từ 5 đến 21 nút. Trong mã, `n` đếm số nút, nên bậc là `n - 1`. Các cột khác được giải thích ở phần sau.

```go file=examples/F5/spline/spline_test.go region=rungeexample
func ExampleLagrange() {
    fmt.Println("n   equal     Chebyshev  spline")
    for _, n := range []int{5, 9, 13, 17, 21} {
        xe, xc := Equal(-1, 1, n), Chebyshev(-1, 1, n)
        ye, yc := make([]float64, n), make([]float64, n)
        for i := range n {
            ye[i], yc[i] = runge(xe[i]), runge(xc[i])
        }
        pe := func(x float64) float64 { return Lagrange(xe, ye, x) }
        pc := func(x float64) float64 { return Lagrange(xc, yc, x) }
        fmt.Printf("%2d  %.2e  %.2e  %.2e\n", n, worst(runge, pe), worst(runge, pc), worst(runge, Natural(xe, ye).At))
    }
    // Output:
    // n   equal     Chebyshev  spline
    //  5  4.38e-01  4.02e-01  2.79e-01
    //  9  1.05e+00  1.71e-01  5.61e-02
    // 13  3.66e+00  6.92e-02  6.91e-03
    // 17  1.44e+01  3.26e-02  3.75e-03
    // 21  5.98e+01  1.53e-02  3.18e-03
}
```

Với các nút cách đều, sai số tăng theo từng dòng. @fig:drv-runge (a) cho thấy lí do. Với 11 nút, đa thức khớp tốt với $f$ ở giữa. Gần hai đầu nó dao động, lên tới 1,96 tại $x = -0{,}94$, nơi $f$ chỉ bằng 0,043.

Cả hai thừa số của @eq:drv-interp-error đều góp phần. Gần 0, hàm có chuỗi $f(x) = \sum_k (-25x^2)^k$, nên các đạo hàm cấp chẵn của nó tại đó là $f^{(2k)}(0) = (2k)!\,(-25)^k$. Lấy $n + 1$ chẵn và $\xi = 0$. Khi đó giai thừa này giản ước với $(n + 1)!$ trong công thức sai số, và còn lại thừa số $5^{n+1}$. Chuỗi chỉ hội tụ khi $\lvert x \rvert < 1/5$. Giới hạn đó đến từ các điểm phức $x = \pm \mathrm{i}/5$, nơi $1 + 25x^2 = 0$.

Tích nút làm cho tình hình gần hai đầu tệ hơn. Với 11 nút cách đều, $\lvert w(x) \rvert$ đạt $8{,}53 \times 10^{-3}$ tại $x = \pm 0{,}943$. Giá trị đó gấp 87 lần giá trị lớn nhất của nó khi $\lvert x \rvert \le 0{,}1$. Vì thế sai số lớn nhất nằm giữa các nút ngoài cùng.

::: figure fig:drv-runge {fig=f5-04-runge width=1}
Nội suy hàm Runge $1/(1 + 25x^2)$ trên $[-1; 1]$. (a) Hàm số (màu đen) và đa thức bậc 10 đi qua 11 nút cách đều (chấm rỗng, đường nét đứt). Các chấm và đường cong màu nhấn là đa thức đi qua 11 nút Chebyshev. (b) Sai số lớn nhất trên $[-1; 1]$ theo số nút. Chấm rỗng: đa thức trên các nút cách đều. Chấm màu nhấn: đa thức trên các nút Chebyshev. Chấm đen: spline bậc ba tự nhiên trên các nút cách đều.
:::

## Nút Chebyshev

Nếu được chọn các nút, hãy chọn sao cho giá trị lớn nhất của $\lvert w \rvert$ nhỏ. Trên $[-1; 1]$, cách chọn tốt nhất cho $n + 1$ nút là

$$ x_k = \cos \frac{(2k + 1)\pi}{2n + 2}, \qquad k = 0, 1, \dots, n. $$ {#eq:drv-chebyshev}

Đó là các *nút Chebyshev*. Chúng là hình chiếu xuống trục của $n + 1$ điểm rải đều trên một nửa đường tròn, nên chúng dồn về phía hai đầu. Với chúng, $\lvert w(x) \rvert \le 2^{-n}$ trên cả khoảng. Không cách chọn nút nào khác cho giá trị lớn nhất nhỏ hơn. Với 11 nút, cận này là $2^{-10} = 9{,}77 \times 10^{-4}$, nhỏ hơn gần chín lần so với $8{,}53 \times 10^{-3}$ của các nút cách đều. Trên một khoảng khác $[a; b]$, hãy chuyển mỗi nút thành $(a + b)/2 + (b - a) x_k/2$:

```go file=examples/F5/spline/spline.go region=nodes
// Equal returns n equally spaced nodes from a to b, both ends included.
func Equal(a, b float64, n int) []float64 {
    xs := make([]float64, n)
    for k := range xs {
        xs[k] = a + (b-a)*float64(k)/float64(n-1)
    }
    return xs
}

// Chebyshev returns the n Chebyshev nodes on [a, b] in increasing order. They
// are the projections onto the axis of n equally spaced points on a half
// circle, and they crowd towards the ends.
func Chebyshev(a, b float64, n int) []float64 {
    xs := make([]float64, n)
    for k := range xs {
        c := math.Cos(math.Pi * float64(2*(n-1-k)+1) / float64(2*n))
        xs[k] = (a+b)/2 + (b-a)/2*c
    }
    return xs
}
```

Trong bảng trên, sai số với nút Chebyshev giảm theo từng dòng, từ 0,40 với 5 nút xuống 0,015 với 21 nút. Hình (a) của @fig:drv-runge không còn dao động ở hai đầu. Các đạo hàm của $f$ vẫn lớn như trước, nhưng tích nút không còn dồn lại ở hai đầu. Nút Chebyshev chỉ giúp được khi bạn chọn được chỗ lấy mẫu. Một vận động viên chạy qua các vạch cách nhau 10 m, và một bộ ghi dữ liệu đọc số tại các thời điểm cách đều. Với số liệu như thế cần một công cụ khác.

## Spline bậc ba

Thay vì một đa thức bậc cao, hãy nối nhiều đa thức bậc thấp. Một *spline bậc ba* là một đa thức bậc ba trên mỗi khoảng $[x_i; x_{i+1}]$. Mỗi đa thức bậc ba đi qua các giá trị ở hai đầu khoảng của nó. Tại mỗi nút bên trong, đạo hàm cấp một và cấp hai của hai đa thức kề nhau bằng nhau. Vì thế đường cong không có góc gãy và độ cong không nhảy bậc. Cái tên đến từ những thanh gỗ mỏng mà người vẽ kĩ thuật uốn qua các chốt để vẽ đường cong trơn.

Hãy đếm các điều kiện. Có $n$ khoảng, mỗi khoảng 4 hệ số, tức là $4n$ ẩn. Các giá trị cho $2n$ điều kiện, và các đạo hàm cho $2(n - 1)$ điều kiện tại các nút bên trong. Còn thiếu hai điều kiện. Spline *tự nhiên* lấy đạo hàm cấp hai bằng 0 ở cả hai đầu.

Nên chọn ẩn là các đạo hàm cấp hai $m_i$ tại các nút [@press2007, Section 3.3]. Trên mỗi khoảng, đạo hàm cấp hai của một đa thức bậc ba là hàm bậc nhất, nên nó chạy từ $m_i$ đến $m_{i+1}$. Lấy tích phân hai lần, rồi xác định hai hằng số nhờ các giá trị $y_i$ và $y_{i+1}$. Với $h_i = x_{i+1} - x_i$, $A = (x_{i+1} - x)/h_i$ và $B = 1 - A$, đa thức bậc ba trên $[x_i; x_{i+1}]$ là

$$ s(x) = A y_i + B y_{i+1} + \left[(A^3 - A) m_i + (B^3 - B) m_{i+1}\right] \frac{h_i^2}{6}. $$ {#eq:drv-spline-piece}

Đạo hàm cấp một phải bằng nhau tại mỗi nút bên trong. Cho hệ số góc của hai mảnh kề nhau tại $x_i$ bằng nhau, ta được một phương trình cho mỗi $i = 1, \dots, n - 1$:

$$ h_{i-1} m_{i-1} + 2(h_{i-1} + h_i) m_i + h_i m_{i+1} = 6 \left( \frac{y_{i+1} - y_i}{h_i} - \frac{y_i - y_{i-1}}{h_{i-1}} \right), $$ {#eq:drv-spline-system}

với $m_0 = m_n = 0$. Mỗi phương trình chỉ liên kết ba ẩn kề nhau, nên ma trận là ma trận ba đường chéo. Phần tử trên đường chéo $2(h_{i-1} + h_i)$ lớn hơn tổng $h_{i-1} + h_i$ của hai phần tử kia. Với ma trận như thế, phép khử không đổi hàng là ổn định. Chi phí của nó chỉ tăng tỉ lệ với $n$:

```go file=examples/F5/spline/spline.go region=natural
// Spline is a natural cubic spline: a cubic on each interval between nodes,
// with continuous first and second derivatives, and a second derivative of 0
// at both ends.
type Spline struct {
    x, y, m []float64 // the nodes, the values and the second derivatives there
}

// Natural builds the natural cubic spline through the points (x[i], y[i]).
// The nodes x must increase, and there must be at least two.
func Natural(x, y []float64) *Spline {
    n := len(x) - 1
    m := make([]float64, n+1)
    // Row i of the system, for i = 1 to n-1, is
    // h[i-1] m[i-1] + 2(h[i-1] + h[i]) m[i] + h[i] m[i+1] = 6(d[i] - d[i-1]),
    // with h[i] = x[i+1] - x[i] and d[i] = (y[i+1] - y[i])/h[i], and m[0] = m[n] = 0.
    // Elimination down the diagonal, then back substitution.
    diag := make([]float64, n+1)
    rhs := make([]float64, n+1)
    for i := 1; i < n; i++ {
        hl, hr := x[i]-x[i-1], x[i+1]-x[i]
        diag[i] = 2 * (hl + hr)
        rhs[i] = 6 * ((y[i+1]-y[i])/hr - (y[i]-y[i-1])/hl)
        if i > 1 {
            w := hl / diag[i-1]
            diag[i] -= w * hl
            rhs[i] -= w * rhs[i-1]
        }
    }
    for i := n - 1; i >= 1; i-- {
        m[i] = (rhs[i] - (x[i+1]-x[i])*m[i+1]) / diag[i]
    }
    return &Spline{x, y, m}
}

// piece returns the index k of the interval [x[k], x[k+1]] that holds t, its
// length h and the weights A = (x[k+1] - t)/h and B = (t - x[k])/h.
func (s *Spline) piece(t float64) (k int, h, a, b float64) {
    k = sort.SearchFloat64s(s.x, t) - 1
    k = max(0, min(k, len(s.x)-2))
    h = s.x[k+1] - s.x[k]
    a = (s.x[k+1] - t) / h
    return k, h, a, 1 - a
}

// At returns the value of the spline at t.
func (s *Spline) At(t float64) float64 {
    k, h, a, b := s.piece(t)
    return a*s.y[k] + b*s.y[k+1] + ((a*a*a-a)*s.m[k]+(b*b*b-b)*s.m[k+1])*h*h/6
}

// Slope returns the first derivative of the spline at t.
func (s *Spline) Slope(t float64) float64 {
    k, h, a, b := s.piece(t)
    return (s.y[k+1]-s.y[k])/h - (3*a*a-1)*h*s.m[k]/6 + (3*b*b-1)*h*s.m[k+1]/6
}
```

Spline tốt đến mức nào? Giả sử $f$ có các đạo hàm liên tục tới cấp bốn, và các điều kiện ở hai đầu cũng đúng với $f$. Khi đó sai số của spline giảm như $h^4$ và sai số của hệ số góc giảm như $h^3$, với $h$ là khoảng dài nhất. Với hàm sin trên $[0; \pi]$, các điều kiện tự nhiên được thỏa mãn, vì $\sin'' = -\sin$ triệt tiêu ở cả hai đầu. Với 11, 21, 41 và 81 nút, sai số giá trị lớn nhất giảm khoảng 16 lần mỗi khi $h$ giảm một nửa. Sai số hệ số góc lớn nhất giảm khoảng 8 lần. Với hàm cosin trên cùng khoảng đó, các điều kiện tự nhiên sai, vì $\cos''$ bằng $-1$ tại 0. Khi đó các sai số lớn nhất nằm ở hai đầu và chỉ giảm 4 lần và 2 lần. Một điều kiện biên sai làm hỏng spline gần hai đầu.

Với hàm Runge, spline cho kết quả tốt; xem cột cuối của bảng. Sai số của nó nhỏ hơn sai số với nút Chebyshev ở mọi dòng, dù dùng các nút cách đều.

## Tốc độ của Bolt tính bằng spline

Bây giờ hãy trở lại với vận động viên. Cho một spline tự nhiên đi qua mười một điểm (quãng đường, thời gian) của cuộc chạy của Bolt, kể cả thời gian phản xạ tại 0 m. Hệ số góc của nó là $\mathrm{d}t/\mathrm{d}x$, nghịch đảo của tốc độ, và nó tồn tại tại mọi quãng đường. Đoạn kiểm thử in ra tốc độ tại mỗi vạch và dò từng 0,1 m để tìm tốc độ lớn nhất:

```go file=examples/F5/spline/spline_test.go region=sprintexample
func ExampleSpline_Slope() {
    x, t, err := diff.Splits("../../../data/M1/berlin-2009-100m/extract/splits_10m.csv", "Bolt")
    if err != nil {
        fmt.Println(err)
        return
    }
    s := Natural(x, t)
    for xx := 10.0; xx <= 100; xx += 10 {
        fmt.Printf("%.0f m: %.2f m/s\n", xx, 1/s.Slope(xx))
    }
    top, at := 0.0, 0.0
    for k := 0; k <= 1000; k++ { // every 0.1 m
        if v := 1 / s.Slope(float64(k)/10); v > top {
            top, at = v, float64(k)/10
        }
    }
    fmt.Printf("top speed %.2f m/s at %.1f m\n", top, at)
    // Output:
    // 10 m: 7.39 m/s
    // 20 m: 11.59 m/s
    // 30 m: 11.17 m/s
    // 40 m: 11.94 m/s
    // 50 m: 12.12 m/s
    // 60 m: 12.31 m/s
    // 70 m: 12.28 m/s
    // 80 m: 12.21 m/s
    // 90 m: 12.07 m/s
    // 100 m: 11.83 m/s
    // top speed 12.37 m/s at 64.6 m
}
```

Tốc độ lớn nhất của spline là 12,37 m/s tại 64,6 m. Thiết bị laser cho 12,34 m/s tại 67,9 m. Tại 50 m, spline cho 12,12 m/s, bằng sai phân trung tâm tới hai chữ số thập phân.

Các tốc độ gần lúc xuất phát thì sai. Spline cho 11,59 m/s tại 20 m, 10,98 m/s tại 25 m và 11,17 m/s tại 30 m, như trên @fig:drv-spline-speed. Bolt không hề chạy chậm lại ở 25 m. Lỗi nằm ở điểm tại 0 m. Ở đó Bolt rời bàn đạp từ trạng thái nghỉ, nên $\mathrm{d}t/\mathrm{d}x$ là vô cùng. Không đa thức bậc ba nào theo được điều đó. Spline trải sự lệch này sang các khoảng tiếp theo, thành một làn sóng đổi dấu và nhỏ dần từ nút này sang nút khác. Một spline đi qua các điểm từ 10 m trở đi thì không có chỗ trũng. Nó cho 9,76; 10,51 và 11,48 m/s tại 10, 20 và 30 m. Từ 40 m trở đi, hai spline lệch nhau dưới 0,1 m/s, và từ 60 m trở đi thì dưới 0,01 m/s.

::: figure fig:drv-spline-speed {fig=f5-04-sprint width=1}
Tốc độ của Bolt tính từ một spline bậc ba tự nhiên đi qua các mốc thời gian của anh ở Berlin năm 2009. (a) Cả cuộc đua. Đường cong màu nhấn là nghịch đảo hệ số góc của spline đi qua cả mười một điểm, từ 0 m. Đường nét đứt màu đen dùng các điểm từ 10 m trở đi. Các chấm là tốc độ trung bình trên mỗi đoạn 10 m, như trên @fig:drv-opening. (b) Từ 40 m đến 100 m, spline đi qua mọi điểm. Các đường chấm chấm nằm trên và dưới nó một độ bất định chuẩn. Chấm màu nhấn là đỉnh của spline, còn chấm rỗng là tốc độ cao nhất theo thiết bị laser.
:::

## Độ bất định của hệ số góc spline

Mỗi mốc thời gian có độ bất định chuẩn 0,02 s, và mười một thời điểm là độc lập. Spline phụ thuộc tuyến tính vào các giá trị của nó: spline đi qua $y + z$ bằng spline đi qua $y$ cộng spline đi qua $z$. Vì vậy hệ số góc của nó tại một điểm $x$ là một tổng có trọng số của các thời điểm, $s'(x) = \sum_j w_j t_j$. Trọng số $w_j$ là hệ số góc tại $x$ của spline nhận giá trị 1 tại nút $j$ và 0 tại các nút khác. Với các thời điểm độc lập,

$$ u\big(s'(x)\big) = u(t) \sqrt{\sum_j w_j^2}. $$ {#eq:drv-spline-u}

Tốc độ là $v = 1/s'$, nên độ bất định của nó là $u(v) = v^2\,u(s')$, như trong @sec:drv-differences. Trong Go:

```go file=examples/F5/spline/spline.go region=weights
// SlopeWeights returns the weights w for which Slope(t) is the sum of w[i] y[i],
// for every natural spline on the nodes x. A spline is linear in its values, so
// w[i] is the slope at t of the spline through 1 at node i and 0 at the others.
func SlopeWeights(x []float64, t float64) []float64 {
    w := make([]float64, len(x))
    e := make([]float64, len(x))
    for i := range x {
        e[i] = 1
        w[i] = Natural(x, e).Slope(t)
        e[i] = 0
    }
    return w
}
```

```go file=examples/F5/spline/spline_test.go region=weightsexample
func ExampleSlopeWeights() {
    x, t, err := diff.Splits("../../../data/M1/berlin-2009-100m/extract/splits_10m.csv", "Bolt")
    if err != nil {
        fmt.Println(err)
        return
    }
    s := Natural(x, t)
    for _, at := range []float64{50, 64.6} {
        w := SlopeWeights(x, at)
        sum := 0.0
        for _, wi := range w {
            sum += wi * wi
        }
        v := 1 / s.Slope(at)
        fmt.Printf("%.1f m: v = %.2f m/s, u(v) = %.2f m/s\n", at, v, v*v*0.02*math.Sqrt(sum))
    }
    fmt.Printf("weights at 50 m (1/m): %.4f\n", SlopeWeights(x, 50))
    // Output:
    // 50.0 m: v = 12.12 m/s, u(v) = 0.35 m/s
    // 64.6 m: v = 12.37 m/s, u(v) = 0.56 m/s
    // weights at 50 m (1/m): [-0.0002 0.0014 -0.0057 0.0215 -0.0804 0.0000 0.0804 -0.0215 0.0057 -0.0014 0.0002]
}
```

Tại 50 m, tốc độ theo spline có độ bất định 0,35 m/s. Sai phân trung tâm với $h = 10$ m cho cùng tốc độ đó với 0,21 m/s. Các trọng số cho thấy lí do. Sai phân trung tâm gán cho các thời điểm tại 40 m và 60 m các trọng số $\mp 1/20 = \mp 0{,}05$ trên mét. Spline gán cho chúng $\mp 0{,}0804$, và thêm các trọng số nhỏ hơn, đổi dấu xen kẽ, ở xa hơn. Đường cong trơn phải trả giá bằng một độ bất định lớn hơn.

Giữa các vạch, độ bất định còn lớn hơn nữa. Tại 64,6 m nó bằng 0,56 m/s, nên tốc độ cao nhất của spline là $12{,}37 \pm 0{,}56$ m/s. Giá trị 12,34 m/s của thiết bị laser nằm gọn trong khoảng đó. Vị trí của đỉnh kém chắc chắn hơn giá trị của nó. Từ 55 m đến 85 m, mọi tốc độ của spline đều cách đỉnh không quá 0,25 m/s, nhỏ hơn nhiều so với độ bất định. Vậy các mốc thời gian phù hợp với vị trí 67,9 m của thiết bị laser, nhưng chúng cũng phù hợp với 60 m hay 80 m. Chúng không thể định vị tốc độ cao nhất giữa hai vạch.

::: check chk:drv-interpolation
1. Tìm đa thức bậc không quá 2 đi qua các điểm $(0, 1)$, $(1, 3)$ và $(2, 7)$.
2. Cần bao nhiêu nút Chebyshev trên $[-1; 1]$ để $\lvert w(x) \rvert$ nhỏ hơn $10^{-6}$?
3. Cho một spline tự nhiên đi qua các điểm của $f(x) = x^2$ trên $[0; 1]$. Spline đó có trùng với $x^2$ không? Vì sao?
:::
