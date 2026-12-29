---
title: Bình phương tối thiểu mà không mất chữ số
source: content/F5-computational-physics/08-linear-algebra/04-lin-least-squares.md
source_hash: "bc52fc5e"
translator: agent
reviewed_by: ""
---

Năm 1990, thiết bị FIRAS trên vệ tinh COBE đo phổ của bức xạ phông vi sóng vũ trụ. Phổ cuối cùng có 43 điểm, từ 2,27 đến 21,33 sóng trên mỗi xentimét [@fixsen1996]. Đỉnh phổ cao 383 MJy/sr, còn độ bất định chuẩn nhỏ nhất là 10 kJy/sr, cỡ $3 \times 10^{-5}$ của đỉnh. Một vật đen chỉ có một số tự do là nhiệt độ của nó. Khớp với 43 điểm, nó cho $T = 2{,}725$ K và $\chi^2 = 45{,}1$ với 42 bậc tự do. Mục @sec:bbg-firas-lab của Tập A1 làm phép khớp này.

Bây giờ ta đặt một câu hỏi khác. Giả sử ta không biết định luật bức xạ của vật đen. Cần một đa thức có bao nhiêu số hạng để mô tả phổ tốt như thế? Đây là một phép thử công bằng xem định luật ấy nói được bao nhiêu. Đây cũng là một cái bẫy tính toán, và mục này chỉ ra cái bẫy nằm ở đâu.

## Nhiều phương trình hơn ẩn số

Một đa thức bậc $p$ có $p + 1$ hệ số:
$$ I(\nu) \approx c_0 + c_1 \nu + c_2 \nu^2 + \dots + c_p \nu^p . $$ {#eq:lin-poly}
Mỗi điểm trong 43 điểm cho một phương trình của các hệ số. Chia phương trình thứ $i$ cho độ bất định $\sigma_i$ của điểm ấy, như trong các phép khớp có trọng số ở @sec:lsq-weighted. Khi đó hàng $i$ của ma trận $\mathsf{A}$ chứa $\nu_i^j/\sigma_i$ với $j = 0, \dots, p$, và vectơ $\mathbf{y}$ chứa $I_i/\sigma_i$. Ta viết 43 phương trình ấy là $\mathsf{A}\mathbf{c} \approx \mathbf{y}$.

Số phương trình nhiều hơn số ẩn, nên nói chung không có $\mathbf{c}$ nào thỏa mãn tất cả. Phương pháp bình phương tối thiểu tìm $\mathbf{c}$ làm cho độ dài của phần dư nhỏ nhất. Vì các hàng đã được chia cho $\sigma_i$, bình phương độ dài ấy chính là chi bình phương của phép khớp:
$$ \chi^2 = \lVert\mathsf{A}\mathbf{c} - \mathbf{y}\rVert^2 = \sum_i \left( \frac{I_i - I(\nu_i)}{\sigma_i} \right)^2 . $$ {#eq:lin-chi2}

Tập F2 đã tìm đường thẳng tốt nhất ở @sec:lsq-least-squares. Tập ấy cho các đạo hàm của tổng bình phương bằng không và thu được hệ phương trình chuẩn @eq:lsq-normal. Tập ấy cũng xem phép khớp như một phép chiếu vuông góc: phần dư vuông góc với mọi cột của $\mathsf{A}$. Điều đó vẫn đúng với số cột bất kì. Vuông góc với mọi cột nghĩa là $\mathsf{A}^\mathsf{T}(\mathbf{y} - \mathsf{A}\mathbf{c}) = \mathbf{0}$. Chuyển phần đã biết sang vế phải, ta được:
$$ \mathsf{A}^\mathsf{T}\mathsf{A}\,\mathbf{c} = \mathsf{A}^\mathsf{T}\mathbf{y} . $$ {#eq:lin-normal}
Đó là *hệ phương trình chuẩn*. $\mathsf{A}^\mathsf{T}\mathsf{A}$ là một ma trận vuông cỡ $p + 1$, nên các chương trình giải ở @sec:lin-elimination dùng được. Hàm `NormalEquations` lập ma trận ấy rồi gọi `Solve`:

```go file=examples/F5/linsolve/lsqeig.go region=normal
// NormalEquations returns the c that makes |A c - y| smallest by solving the normal equations Aᵀ A c = Aᵀ y with
// Solve. It also returns Aᵀ A, whose condition number is about the square of that of A.
func NormalEquations(a [][]float64, y []float64) ([]float64, [][]float64, error) {
    n := len(a[0])
    g, h := make([][]float64, n), make([]float64, n)
    for j := range g {
        g[j] = make([]float64, n)
        for k := range g[j] {
            for i := range a {
                g[j][k] += a[i][j] * a[i][k]
            }
        }
        for i := range a {
            h[j] += a[i][j] * y[i]
        }
    }
    c, err := Solve(g, h)
    return c, g, err
}
```

## Hệ phương trình chuẩn bình phương số điều kiện

Tập F3 định nghĩa $\kappa$ qua các hệ số co giãn của ma trận, ở @eq:mtx-condition. Giả sử $\mathsf{A}$ kéo giãn các vectơ đơn vị theo những hệ số nằm giữa $\sigma_\mathrm{min}$ và $\sigma_\mathrm{max}$. Với một vectơ đơn vị $\mathbf{x}$, ta có
$$ \mathbf{x}^\mathsf{T}\mathsf{A}^\mathsf{T}\mathsf{A}\,\mathbf{x} = \lVert\mathsf{A}\mathbf{x}\rVert^2 . $$ {#eq:lin-square}
Vậy dạng toàn phương này của $\mathsf{A}^\mathsf{T}\mathsf{A}$ chạy giữa $\sigma_\mathrm{min}^2$ và $\sigma_\mathrm{max}^2$. Với một ma trận đối xứng không có giá trị riêng âm, hai cực trị ấy của dạng toàn phương chính là hệ số co giãn nhỏ nhất và lớn nhất của nó. Do đó
$$ \kappa(\mathsf{A}^\mathsf{T}\mathsf{A}) = \frac{\sigma_\mathrm{max}^2}{\sigma_\mathrm{min}^2} = \kappa(\mathsf{A})^2 . $$ {#eq:lin-kappa-square}
Theo @eq:lin-digits, giải hệ phương trình chuẩn có thể mất tới $2\log_{10}\kappa(\mathsf{A})$ chữ số. Một phương pháp làm việc thẳng trên $\mathsf{A}$ chỉ mất khoảng $\log_{10}\kappa(\mathsf{A})$ chữ số khi phép khớp tốt. Phép khớp tốt ở đây nghĩa là phần dư nhỏ so với $\mathbf{y}$ [@higham2002].

Năm 1961, Läuchli đưa ra ví dụ nhỏ nhất [@lauchli1961]. Lấy hai cột chỉ khác nhau một chút:
$$ \mathsf{A} = \begin{pmatrix} 1 & 1 \\ \delta & 0 \\ 0 & \delta \end{pmatrix} , \qquad \mathsf{A}^\mathsf{T}\mathsf{A} = \begin{pmatrix} 1 + \delta^2 & 1 \\ 1 & 1 + \delta^2 \end{pmatrix} . $$ {#eq:lin-lauchli}
Với $\delta = 10^{-8}$, ma trận $\mathsf{A}$ không có vấn đề gì, với $\kappa \approx 1{,}4 \times 10^{8}$. Nhưng $\delta^2 = 10^{-16}$ nhỏ hơn một nửa $\epsilon_\mathrm{m}$. Vì vậy $1 + \delta^2$ được làm tròn thành 1, và ma trận $\mathsf{A}^\mathsf{T}\mathsf{A}$ lưu trong máy có hai hàng bằng nhau. Nó suy biến, và thông tin chứa trong $\delta$ đã mất trước khi phép giải bắt đầu. `Example_lauchli` cho thấy điều đó:

```go file=examples/F5/linsolve/lsq_test.go region=lauchli
// Läuchli's matrix: two columns that differ by delta = 1e-8. The normal equations hold 1 + delta², which rounds
// to 1 in float64, so A^T A is singular there; QR never forms it.
func Example_lauchli() {
    d := 1e-8
    a := [][]float64{{1, 1}, {d, 0}, {0, d}}
    y := []float64{2, d, d} // the exact fit is c = (1, 1), with zero residual
    fmt.Printf("1 + delta^2 == 1 in float64: %v\n", 1+d*d == 1)
    if _, _, err := NormalEquations(a, y); err != nil {
        fmt.Println("normal equations:", err)
    }
    c, _, _ := QRSolve(a, y)
    fmt.Printf("QR: c = (%.10f, %.10f)\n", c[0], c[1])
    // Output:
    // 1 + delta^2 == 1 in float64: true
    // normal equations: linsolve: zero pivot, the matrix is singular
    // QR: c = (1.0000000000, 1.0000000000)
}
```

## QR: xoay bài toán, giữ nguyên độ dài

Cách chữa là biến đổi bài toán mà không làm thay đổi độ dài nào. Phép phản xạ qua một mặt phẳng đi qua gốc tọa độ giữ nguyên mọi độ dài. Với một vectơ $\mathbf{v}$, phép phản xạ qua mặt phẳng vuông góc với nó là
$$ \mathsf{H} = \mathsf{I} - \frac{2\,\mathbf{v}\mathbf{v}^\mathsf{T}}{\mathbf{v}^\mathsf{T}\mathbf{v}} . $$ {#eq:lin-householder}
Householder dùng những phép phản xạ như thế vào năm 1958 [@householder1958]. Chọn $\mathbf{v}$ bằng cột đầu $\mathbf{a}_1$ trừ đi một vectơ cùng độ dài nằm dọc trục thứ nhất, tức $\alpha\mathbf{e}_1$ với $\lvert\alpha\rvert = \lVert\mathbf{a}_1\rVert$. Khi đó $\mathsf{H}$ đổi chỗ hai vectơ này, và đưa $\mathbf{a}_1$ thành $\alpha\mathbf{e}_1$. Cột đầu bây giờ chỉ còn số 0 ở dưới phần tử đầu tiên. Làm như vậy với cột thứ hai, từ hàng 2 trở xuống, và cứ thế tiếp tục. Sau $p + 1$ phép phản xạ, phần trên của ma trận là tam giác trên, còn bên dưới toàn số 0:
$$ \mathsf{Q}^\mathsf{T}\mathsf{A} = \begin{pmatrix} \mathsf{R} \\ \mathsf{0} \end{pmatrix} , \qquad \mathsf{Q}^\mathsf{T}\mathbf{y} = \begin{pmatrix} \mathbf{y}_1 \\ \mathbf{y}_2 \end{pmatrix} . $$ {#eq:lin-qr}
Ở đây $\mathsf{Q}^\mathsf{T}$ là tích của các phép phản xạ, còn $\mathsf{R}$ là ma trận vuông cỡ $p + 1$. Các phép phản xạ giữ nguyên độ dài, nên sau chúng phần dư vẫn dài như cũ:
$$ \lVert\mathsf{A}\mathbf{c} - \mathbf{y}\rVert^2 = \lVert\mathsf{R}\mathbf{c} - \mathbf{y}_1\rVert^2 + \lVert\mathbf{y}_2\rVert^2 . $$ {#eq:lin-qr-split}
Số hạng thứ hai không phụ thuộc vào $\mathbf{c}$. Số hạng thứ nhất bằng không khi $\mathsf{R}\mathbf{c} = \mathbf{y}_1$, và hệ này giải bằng phép thế ngược. Vậy $\mathbf{c}$ ấy là nghiệm bình phương tối thiểu, và $\lVert\mathbf{y}_2\rVert^2$ là chi bình phương của nó.

Các phép phản xạ cũng giữ nguyên các hệ số co giãn, nên $\kappa(\mathsf{R}) = \kappa(\mathsf{A})$. Không có gì bị bình phương. Năm 1965, Golub đã xây dựng chi tiết cách khớp này [@golub1965]. Nó tốn khoảng $2mn^2 - 2n^3/3$ phép tính với $m$ hàng và $n$ cột, so với khoảng $mn^2$ để lập $\mathsf{A}^\mathsf{T}\mathsf{A}$. Với một ma trận cao, đó là gấp đôi khối lượng công việc, một cái giá nhỏ. Dấu của $\alpha$ được chọn ngược với dấu phần tử đầu của cột, để phép trừ trong $\mathbf{v}$ không bao giờ triệt tiêu chữ số:

```go file=examples/F5/linsolve/lsqeig.go region=qr
// QRSolve returns the c that makes |A c - y| smallest, for A with more rows than columns, by Householder
// reflections. Reflection k sends column k, from row k down, to a multiple of the unit vector, and keeps every
// length. After all of them, A has become R, square and upper triangular above rows of zeros, and y has become
// Qᵀ y. QRSolve then solves R c = (Qᵀ y)[:n] backward, and returns R as well.
func QRSolve(a [][]float64, y []float64) ([]float64, [][]float64, error) {
    m, n := len(a), len(a[0])
    r, b := clone(a), append([]float64(nil), y...)
    v := make([]float64, m)
    for k := 0; k < n; k++ {
        s := 0.0
        for i := k; i < m; i++ {
            s += r[i][k] * r[i][k]
        }
        if s == 0 {
            return nil, nil, ErrSingular
        }
        alpha := -math.Copysign(math.Sqrt(s), r[k][k]) // the sign that avoids a cancellation in v[k]
        for i := k; i < m; i++ {
            v[i] = r[i][k]
        }
        v[k] -= alpha
        vv := s - r[k][k]*r[k][k] + v[k]*v[k]
        reflect := func(col func(i int) *float64) { // x -> x - 2 v (v·x)/(v·v), rows k to m-1
            d := 0.0
            for i := k; i < m; i++ {
                d += v[i] * *col(i)
            }
            d *= 2 / vv
            for i := k; i < m; i++ {
                *col(i) -= d * v[i]
            }
        }
        for j := k; j < n; j++ {
            reflect(func(i int) *float64 { return &r[i][j] })
        }
        reflect(func(i int) *float64 { return &b[i] })
    }
    c := make([]float64, n)
    for i := n - 1; i >= 0; i-- {
        s := b[i]
        for j := i + 1; j < n; j++ {
            s -= r[i][j] * c[j]
        }
        c[i] = s / r[i][i]
    }
    return c, r[:n], nil
}
```

## Khớp phổ theo cả hai cách

`Example_firas` khớp các đa thức bậc chẵn từ 6 đến 16 với 43 điểm. Nó dùng QR và hệ phương trình chuẩn. Để có kết quả đối chiếu, nó còn giải đúng hệ phương trình chuẩn bằng phân số, từ các số thập phân trong tệp:

```go file=examples/F5/linsolve/lsq_test.go region=firas
// Polynomial fits of degree p to the FIRAS spectrum, weighted by 1/sigma, in the powers of nu itself and in the
// powers of x = (nu - 11.8)/9.53, which runs from -1 to 1. For each fit: the condition number of R, the
// chi-square by QR, by the normal equations and exactly, from fractions, and the digits of the coefficients
// that QR and the normal equations lose.
func Example_firas() {
    nu, in, sig, raw, err := readFIRAS()
    if err != nil {
        fmt.Println(err)
        return
    }
    x := make([]float64, len(nu))
    mid, half := (nu[0]+nu[len(nu)-1])/2, (nu[len(nu)-1]-nu[0])/2
    for i := range nu {
        x[i] = (nu[i] - mid) / half
    }
    fmt.Printf("%d points, from %.2f to %.2f per cm\n", len(nu), nu[0], nu[len(nu)-1])
    for _, scaled := range []bool{false, true} {
        t := nu
        if scaled {
            t = x
            fmt.Println("powers of x, from -1 to 1")
        } else {
            fmt.Println("powers of nu")
        }
        fmt.Println(" p   kappa(R)    chi2 QR   chi2 normal   chi2 exact   lost QR   lost normal")
        for p := 6; p <= 16; p += 2 {
            a, b := design(t, in, sig, p)
            cq, r, _ := QRSolve(a, b)
            kr, _ := Cond(r)
            cn, _, _ := NormalEquations(a, b)
            ce, ex := exactFit(raw, p, scaled)
            fmt.Printf("%2d %10.1e %10.2f %13.2f %12.2f %9.1f %13.1f\n", p, kr, chi2(a, b, cq), chi2(a, b, cn), ex,
                lost(cq, ce), lost(cn, ce))
        }
    }
    // Output:
    // 43 points, from 2.27 to 21.33 per cm
    // powers of nu
    //  p   kappa(R)    chi2 QR   chi2 normal   chi2 exact   lost QR   lost normal
    //  6    8.3e+08  365222.16     365222.16    365222.16       1.9           7.8
    //  8    9.9e+11     856.98        856.98       856.98       5.3          10.4
    // 10    1.6e+15      56.71         56.71        56.71       6.4          13.3
    // 12    2.6e+18      39.87         44.05        39.87       8.1          15.7
    // 14    4.8e+21      36.99         40.77        36.99      10.2          15.9
    // 16    9.7e+24      36.80         39.80        36.80      12.5          15.8
    // powers of x, from -1 to 1
    //  p   kappa(R)    chi2 QR   chi2 normal   chi2 exact   lost QR   lost normal
    //  6    2.4e+02  365222.16     365222.16    365222.16       1.6           3.9
    //  8    1.4e+03     856.98        856.98       856.98       2.1           5.2
    // 10    7.0e+03      56.71         56.71        56.71       2.7           6.4
    // 12    4.2e+04      39.87         39.87        39.87       3.6           7.9
    // 14    2.5e+05      36.99         36.99        36.99       4.2           9.7
    // 16    1.5e+06      36.80         36.80        36.80       6.1          11.3
}
```

Hãy đọc bảng thứ nhất, theo các lũy thừa của chính $\nu$. $\kappa(\mathsf{R})$ của nó, bằng $\kappa_\infty(\mathsf{A})$ sai khác một thừa số vừa phải, tăng khoảng 40 lần sau mỗi bậc. Ở bậc 12 nó bằng $2{,}6 \times 10^{18}$, vượt quá $1/\epsilon_\mathrm{m}$. Hai cột cuối so các hệ số tính được với các hệ số đúng. Ngay ở bậc 6, hệ phương trình chuẩn đã mất 7,8 trong 16 chữ số, còn QR mất 1,9. Từ bậc 12 trở đi, hệ phương trình chuẩn đã mất cả 16 chữ số.

Chi bình phương kể một câu chuyện nhẹ nhàng hơn. Đến bậc 10, cả hai phương pháp đều cho đúng chi bình phương, dù ở đó hệ phương trình chuẩn đã mất 13 chữ số của các hệ số. Lí do là chi bình phương rất phẳng ở gần điểm thấp nhất. Gọi $\mathbf{c}^*$ là nghiệm đúng, để $\mathsf{R}\mathbf{c}^* = \mathbf{y}_1$. Thay $\mathbf{c} = \mathbf{c}^* + \boldsymbol{\delta}$ vào @eq:lin-qr-split. Số hạng thứ nhất trở thành $\lVert\mathsf{R}\boldsymbol{\delta}\rVert^2$, và nó bằng $\lVert\mathsf{A}\boldsymbol{\delta}\rVert^2$ vì các phép phản xạ giữ nguyên độ dài. Vậy một sai số của các hệ số chỉ làm chi bình phương tăng thêm bằng bình phương độ dịch của đường cong tại các điểm. Các hệ số sai vẫn có thể vẽ ra một đường cong gần đúng.

Từ bậc 12 trở đi, chính đường cong bị sai. Hệ phương trình chuẩn cho chi bình phương 44,05 thay vì 39,87. Đường cong của nó không phải là đường tốt nhất, và nó lệch khỏi các điểm nhiều hơn. Khoảng chênh 4,2 lớn hơn 3,84. Ở @sec:gof-model-choice của Tập F2, chi bình phương giảm 3,84 khi thêm một hệ số là bằng chứng cho thấy hệ số ấy có thật. Vậy sai số làm tròn của hệ phương trình chuẩn lớn ngang một hiệu ứng thật trong dữ liệu.

QR cho đúng chi bình phương ở mọi bậc, kể cả bậc 16, nơi $\kappa(\mathsf{R}) = 10^{25}$. Khi đó các hệ số của nó đã mất 12,5 chữ số, nhưng đường cong của nó thì không sai. Ý tưởng của Wilkinson ở @sec:lin-condition giải thích điều này: QR giải đúng một bài toán ở gần, và một bài toán ở gần có đường cong tốt nhất gần như cũ.

@fig:lin-lsq (a) vẽ phần dư của hai phép khớp bậc 12. Ở từng điểm, chúng chênh nhau tới $0{,}66\sigma$, đủ để cộng thêm 4,2 vào chi bình phương.

::: figure fig:lin-lsq {fig=f5-08-lsq width=1}
Các đa thức khớp với 43 điểm của phổ FIRAS. (a) Phần dư, tức dữ liệu trừ đường cong, tính theo độ bất định của từng điểm, của các phép khớp bậc 12 theo lũy thừa của $\nu$. Chấm: QR, với $\chi^2 = 39{,}87$, giá trị đúng. Vòng tròn rỗng: hệ phương trình chuẩn, với $\chi^2 = 44{,}05$. (b) Số chữ số của các hệ số bị mất so với nghiệm đúng, với các bậc từ 1 đến 16 theo lũy thừa của $x = (\nu - 11{,}80)/9{,}53$, vẽ theo $\log_{10}\kappa_\infty(\mathsf{R})$. Chấm: QR. Vòng tròn rỗng: hệ phương trình chuẩn. Đường liền có hệ số góc 1, đường nét đứt có hệ số góc 2.
:::

## Một cơ sở tốt hơn

Bảng thứ hai khớp cũng những đa thức ấy, nhưng viết theo lũy thừa của $x = (\nu - 11{,}80)/9{,}53$. Biến $x$ này chạy từ $-1$ đến 1 trên miền dữ liệu. Các đường cong vẫn như cũ, vì một đa thức của $\nu$ cũng là một đa thức cùng bậc của $x$. Vì thế chi bình phương đúng trùng với bảng thứ nhất. Nhưng ở bậc 12, $\kappa(\mathsf{R})$ giảm từ $2{,}6 \times 10^{18}$ xuống $4{,}2 \times 10^4$, và giờ cả hai phương pháp đều tìm được đường cong tốt nhất.

@fig:lin-lsq (b) vẽ số chữ số bị mất trong cơ sở này ở mọi bậc từ 1 đến 16. QR mất khoảng $\log_{10}\kappa$ chữ số, còn hệ phương trình chuẩn mất khoảng gấp đôi, đúng như @eq:lin-kappa-square dự đoán. Ở bậc 16, với $\log_{10}\kappa = 6{,}2$, QR mất 6,1 chữ số và hệ phương trình chuẩn mất 11,3. Hệ phương trình chuẩn còn giữ được khoảng 5 chữ số, và ở đây chi bình phương cho thấy như vậy là đủ.

Theo lũy thừa của $\nu$, số chữ số mất ít hơn mức mà $\log_{10}\kappa$ gợi ý. Ở bậc 16, QR mất 12,5 chữ số, trong khi $\log_{10}\kappa = 25{,}0$. Phần lớn $\kappa$ ấy đến từ độ dài khác nhau của các cột: cột của $\nu^{16}$ dài gấp khoảng $10^{20}$ lần cột của 1. Sai số làm tròn trong QR làm hỏng mỗi cột theo tỉ lệ với độ dài của chính cột ấy [@higham2002]. Vậy $\kappa$ đáng kể là $\kappa$ của $\mathsf{A}$ sau khi các cột được co giãn về cùng độ dài. Ở bậc 16, lôgarit của nó là 12,5, đúng bằng số chữ số ta thấy bị mất.

Vì sao chỉ dịch và co giãn biến số lại giúp nhiều đến thế? Trong khoảng từ 2 đến 21, các lũy thừa $\nu^{10}$ và $\nu^{11}$ đều tăng rất nhanh và bị vài điểm cuối lấn át. Hai cột của chúng gần như cùng hướng, giống những đường thẳng gần song song ở @sec:lin-condition. Trên $[-1, 1]$, các lũy thừa chẵn đối xứng còn các lũy thừa lẻ đổi dấu, nên các cột khác nhau nhiều hơn. Dạng quy tâm @eq:lsq-b-centred của đường thẳng trong Tập F2 dùng cùng mẹo này. Một cơ sở gồm các đa thức Chebyshev, đã gặp ở @sec:drv-interpolation, còn tốt hơn nữa. Hãy chọn cơ sở trước, rồi để QR bảo vệ những chữ số còn lại.

## Phép khớp nói lên điều gì

Bậc 12 có 13 hệ số và đưa chi bình phương xuống 39,9, với $43 - 13 = 30$ bậc tự do. Bậc 16 đưa nó xuống 36,8, với 26 bậc tự do. Vật đen làm tốt ngang như vậy chỉ với một con số: 45,1 với 42 bậc tự do. Một đa thức có thể mô tả phổ. Chỉ có định luật mới giải thích được nó, và chỉ cần một nhiệt độ. Phép khớp của chính nhóm FIRAS còn dùng cả tương quan giữa các điểm [@fixsen1996]. Ở đây ta bỏ qua chúng, vì mục này bàn về phép tính số học.

::: check chk:lin-lsq
1. Một ma trận $\mathsf{A}$ có $\kappa = 10^{6}$. Giải hệ phương trình chuẩn bằng float64 có thể mất khoảng bao nhiêu chữ số? Còn một phép khớp QR, khi phép khớp tốt?
2. Vì sao chi bình phương của một phép khớp đa thức không bao giờ tăng khi bậc tăng thêm một?
3. Bạn khớp một đa thức bậc ba với các nhiệt độ đo từ năm 1900 đến năm 2020, theo lũy thừa của năm. Việc đầu tiên bạn sẽ làm là gì?
:::
