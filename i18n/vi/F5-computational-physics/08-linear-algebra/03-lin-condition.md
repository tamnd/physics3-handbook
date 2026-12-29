---
title: Còn lại bao nhiêu chữ số đúng
source: content/F5-computational-physics/08-linear-algebra/03-lin-condition.md
source_hash: "0ff22e94"
translator: agent
reviewed_by: ""
---

Các góc pha của lưới điện ở @fig:lin-opening ra với khoảng 15 chữ số đúng. Còn ma trận Hilbert cỡ 13, tức ma trận có các phần tử $1/(i + j - 1)$, cho một đáp số không còn chữ số nào đúng. Cả hai lần giải đều dùng cùng một chương trình có chọn phần tử trội theo cột. Sự khác biệt nằm ở ma trận, và có một con số đo được nó. Tập F3 đã gặp con số này, số điều kiện $\kappa$, ở @sec:mtx-ill-conditioned. Tập ấy định nghĩa nó qua các hệ số co giãn của ma trận, trong @eq:mtx-condition. Mục này bổ sung hai điều mà một chương trình cần đến. Thứ nhất là một $\kappa$ tính được với chi phí thấp. Thứ hai là điều mà $\kappa$ cho biết về sai số làm tròn bên trong phép giải.

## Phần dư nhỏ che giấu sai số

Nhắc lại hai đường thẳng gần song song của @eq:mtx-near-parallel, $x + y = 2$ và $x + 1{,}01y = 2{,}01$. Chúng cắt nhau tại $(1, 1)$. Đổi vế phải thứ hai đi 0,01, thành 2, thì chúng cắt nhau tại $(2, 0)$. Giờ làm ngược lại: thay đáp số sai $(2, 0)$ vào hệ thứ nhất. Phần dư $\mathbf{b} - \mathsf{A}\mathbf{x}$ của @eq:mtx-residual là $(0;\ 0{,}01)$, trông có vẻ nhỏ. Thế nhưng sai số ở mỗi thành phần là 1, lớn ngang chính đáp số. `Example_nearlyParallel` làm hai lần giải và tính phần dư:

```go file=examples/F5/linsolve/linsolve_test.go region=parallel
// The nearly parallel lines x + y = 2, x + 1.01 y = 2.01 of Volume F3: a change of 0.01 in one right side moves the
// crossing by 1, and the residual of the wrong answer is only 0.01.
func Example_nearlyParallel() {
    a := [][]float64{{1, 1}, {1, 1.01}}
    x, _ := Solve(a, []float64{2, 2.01})
    fmt.Printf("b = (2, 2.01): x = %.6f, y = %.6f\n", x[0], x[1])
    w, _ := Solve(a, []float64{2, 2})
    fmt.Printf("b = (2, 2):    x = %.6f, y = %.6f\n", w[0], w[1])
    aw := MatVec(a, w)
    fmt.Printf("residual of the second for the first b: %.6f\n", math.Max(math.Abs(aw[0]-2), math.Abs(aw[1]-2.01)))
    k, _ := Cond(a)
    fmt.Printf("kappa = %.2f\n", k)
    // Output:
    // b = (2, 2.01): x = 1.000000, y = 1.000000
    // b = (2, 2):    x = 2.000000, y = 0.000000
    // residual of the second for the first b: 0.010000
    // kappa = 404.01
}
```

Phần dư nhỏ cho biết $\mathbf{x}$ là nghiệm của một hệ gần với hệ ta đặt ra. Nó không cho biết $\mathbf{x}$ gần với đáp số. Hai thứ ấy có thể chênh nhau bao xa là tùy ma trận.

## Số điều kiện mà chương trình tính được

Các hệ số co giãn của @eq:mtx-condition cần đến các giá trị kì dị, mà tính chúng còn tốn hơn cả phép giải. Một chương trình đo độ lớn bằng một *chuẩn* đơn giản hơn. Với một vectơ, ta lấy thành phần có độ lớn lớn nhất, $\lVert\mathbf{x}\rVert_\infty = \max_i \lvert x_i \rvert$. Với một ma trận, ta lấy tổng độ lớn lớn nhất theo một hàng:
$$ \lVert\mathsf{A}\rVert_\infty = \max_i \sum_j \lvert a_{ij} \rvert . $$ {#eq:lin-norm}
Đây là mức tối đa mà $\mathsf{A}$ có thể kéo giãn một vectơ, khi đo bằng $\lVert\cdot\rVert_\infty$. Do đó $\lVert\mathsf{A}\mathbf{x}\rVert_\infty \le \lVert\mathsf{A}\rVert_\infty \lVert\mathbf{x}\rVert_\infty$ với mọi $\mathbf{x}$.

Bây giờ ta suy ra cận trên. Cho $\mathsf{A}\mathbf{x} = \mathbf{b}$, và cho dữ liệu thay đổi một lượng $\delta\mathbf{b}$. Đáp số thay đổi một lượng $\delta\mathbf{x}$, với $\mathsf{A}(\mathbf{x} + \delta\mathbf{x}) = \mathbf{b} + \delta\mathbf{b}$. Trừ đi phương trình thứ nhất, ta được $\mathsf{A}\,\delta\mathbf{x} = \delta\mathbf{b}$, nên $\delta\mathbf{x} = \mathsf{A}^{-1}\delta\mathbf{b}$. Tính chất kéo giãn cho $\lVert\delta\mathbf{x}\rVert \le \lVert\mathsf{A}^{-1}\rVert\,\lVert\delta\mathbf{b}\rVert$. Nó cũng cho $\lVert\mathbf{b}\rVert \le \lVert\mathsf{A}\rVert\,\lVert\mathbf{x}\rVert$, nên $1/\lVert\mathbf{x}\rVert \le \lVert\mathsf{A}\rVert/\lVert\mathbf{b}\rVert$. Nhân hai bất đẳng thức với nhau:
$$ \frac{\lVert\delta\mathbf{x}\rVert}{\lVert\mathbf{x}\rVert} \le \kappa_\infty \frac{\lVert\delta\mathbf{b}\rVert}{\lVert\mathbf{b}\rVert} , \qquad \kappa_\infty = \lVert\mathsf{A}\rVert_\infty \lVert\mathsf{A}^{-1}\rVert_\infty . $$ {#eq:lin-cond}
Số $\kappa_\infty$ là **số điều kiện** của $\mathsf{A}$ theo chuẩn này. Nó có cùng dạng với @eq:mtx-condition, chỉ khác chuẩn. Hai số điều kiện ấy khác nhau, nhưng chênh nhau không quá $N$ lần. Một quy tắc kinh nghiệm chỉ đếm chữ số thì không nhận ra sự chênh lệch đó.

Với hai đường thẳng gần song song, $\lVert\mathsf{A}\rVert_\infty = 1 + 1{,}01 = 2{,}01$. Ma trận nghịch đảo là
$$ \mathsf{A}^{-1} = \frac{1}{0.01}\begin{pmatrix} 1.01 & -1 \\ -1 & 1 \end{pmatrix} , $$
với $\lVert\mathsf{A}^{-1}\rVert_\infty = 201$. Vậy $\kappa_\infty = 404{,}01$, gần với $\kappa = 402$ của tập F3. Độ thay đổi $\delta\mathbf{b} = (0;\ -0{,}01)$ có độ lớn tương đối $0{,}01/2{,}01$. Cận trên cho phép đáp số thay đổi tương đối tới $404{,}01 \times 0{,}01/2{,}01 = 2{,}01$. Độ thay đổi thật $(1, -1)$ có độ lớn tương đối 1, bằng một nửa cận trên.

`Cond` tính $\kappa_\infty$ từ các thừa số LU. Nó giải tìm ma trận nghịch đảo từng cột một, tốn khoảng gấp ba lần các thừa số. Các thư viện thì ước lượng $\kappa$ bằng vài lần giải thêm, chỉ tốn cỡ vài lần $N^2$ phép tính [@higham2002]:

```go file=examples/F5/linsolve/linsolve.go region=cond
// NormInf is the largest |x[i]|.
func NormInf(x []float64) float64 {
    s := 0.0
    for _, v := range x {
        s = math.Max(s, math.Abs(v))
    }
    return s
}

// MatNormInf is the largest sum of |a[i][j]| along a row, the norm that goes with NormInf.
func MatNormInf(a [][]float64) float64 {
    s := 0.0
    for _, row := range a {
        r := 0.0
        for _, v := range row {
            r += math.Abs(v)
        }
        s = math.Max(s, r)
    }
    return s
}

// Cond returns the condition number ||A|| ||A⁻¹|| in the norm MatNormInf. It finds the inverse column by column
// from the LU factors, which costs about three times as much as the factors; libraries estimate it more cheaply.
func Cond(a [][]float64) (float64, error) {
    f, err := Factor(a)
    if err != nil {
        return math.Inf(1), err
    }
    n := len(a)
    inv := make([][]float64, n)
    for i := range inv {
        inv[i] = make([]float64, n)
    }
    e := make([]float64, n)
    for j := 0; j < n; j++ {
        e[j] = 1
        col := f.Solve(e)
        e[j] = 0
        for i := 0; i < n; i++ {
            inv[i][j] = col[i]
        }
    }
    return MatNormInf(a) * MatNormInf(inv), nil
}

// Hilbert returns the n×n Hilbert matrix, h[i][j] = 1/(i + j + 1) counting from 0.
func Hilbert(n int) [][]float64 {
    h := make([][]float64, n)
    for i := range h {
        h[i] = make([]float64, n)
        for j := range h[i] {
            h[i][j] = 1 / float64(i+j+1)
        }
    }
    return h
}
```

## Sai số làm tròn ảnh hưởng thế nào đến phép giải

Giờ giả sử dữ liệu là chính xác, và chỉ có phép làm tròn ở mỗi phép tính gây ra sai số. Năm 1961, Wilkinson đã chỉ ra cách suy nghĩ về điều này [@wilkinson1961]. Đừng hỏi $\hat{\mathbf{x}}$ tính được sai bao nhiêu. Hãy hỏi nó là nghiệm đúng của bài toán nào. Với phép khử có chọn phần tử trội theo cột, $\hat{\mathbf{x}}$ là nghiệm đúng của một hệ $(\mathsf{A} + \mathsf{E})\hat{\mathbf{x}} = \mathbf{b}$. Độ thay đổi $\mathsf{E}$ rất nhỏ: $\lVert\mathsf{E}\rVert/\lVert\mathsf{A}\rVert$ chỉ bằng một bội số vừa phải của $\epsilon_\mathrm{m}$ ở @eq:flt-epsilon, nhân với hệ số tăng trưởng ở @sec:lin-elimination [@higham2002]. Một phương pháp như thế gọi là *ổn định ngược*. Sai số của nó đến từ một thay đổi của dữ liệu không lớn hơn chính sai số làm tròn của dữ liệu.

Thay đổi $\mathsf{A}$ làm đáp số dịch đi giống như thay đổi $\mathbf{b}$, tức tới $\kappa$ lần theo độ lớn tương đối. Vậy với đáp số tính được,
$$ \frac{\lVert\hat{\mathbf{x}} - \mathbf{x}\rVert}{\lVert\mathbf{x}\rVert} \lesssim \kappa\,\epsilon_\mathrm{m} . $$ {#eq:lin-digits}
Một số float64 mang khoảng 16 chữ số. Lấy $\log_{10}$ của @eq:lin-digits: đáp số có thể mất tới $\log_{10}\kappa$ chữ số trong đó. Đây là một ước lượng trên, không phải lượng mất thật trong mỗi lần giải. Cận trên cộng mọi sai số làm tròn với dấu bất lợi nhất, còn các sai số thật thì triệt tiêu nhau một phần.

Các ma trận Hilbert là phép thử khắt khe cho quy tắc này. Hilbert gặp chúng năm 1894, trong một bài toán khớp đa thức [@hilbert1894]. Số điều kiện của chúng tăng khoảng 30 lần mỗi khi cỡ ma trận tăng thêm 1. `Example_hilbert` giải $\mathsf{H}\mathbf{x} = \mathsf{H}\mathbf{1}$, mà đáp số đúng có mọi thành phần bằng 1. Chương trình đếm xem mất bao nhiêu chữ số:

```go file=examples/F5/linsolve/linsolve_test.go region=hilbert
// Solve H x = H 1 for Hilbert matrices: the digits lost against log10 of the condition number.
func Example_hilbert() {
    fmt.Println(" n   log10 kappa   digits lost   residual")
    for n := 2; n <= 13; n++ {
        h := Hilbert(n)
        ones := make([]float64, n)
        for i := range ones {
            ones[i] = 1
        }
        b := MatVec(h, ones)
        x, _ := Solve(h, b)
        err, res := 0.0, 0.0
        hx := MatVec(h, x)
        for i := range x {
            err = math.Max(err, math.Abs(x[i]-1))
            res = math.Max(res, math.Abs(hx[i]-b[i]))
        }
        k, _ := Cond(h)
        lost := 16 + math.Log10(math.Max(err, 1e-16)) // 16 digits minus the digits still right
        fmt.Printf("%2d %10.1f %13.1f %12.0e\n", n, math.Log10(k), lost, res/NormInf(b))
    }
    // Output:
    // n   log10 kappa   digits lost   residual
    //  2        1.4           0.8        0e+00
    //  3        2.9           2.0        1e-16
    //  4        4.5           3.8        5e-17
    //  5        6.0           3.8        2e-16
    //  6        7.5           6.7        0e+00
    //  7        9.0           8.4        9e-17
    //  8       10.5           9.6        2e-16
    //  9       12.0          11.3        2e-16
    // 10       13.5          12.5        8e-17
    // 11       15.1          14.0        1e-16
    // 12       16.6          15.6        3e-16
    // 13       17.7          16.6        3e-16
}
```

@fig:lin-hilbert vẽ hai cột này. Ở mọi cỡ, lượng chữ số mất đều nằm dưới $\log_{10}\kappa$, thấp hơn từ 0,6 đến 2,2 chữ số. Với $N = 5$, nghiệm tính được tình cờ gặp may hơn so với $N = 4$. Ở $N = 12$, cận trên vượt quá 16 và lượng mất lên tới 15,6 chữ số. Ở $N = 13$, sai số còn lớn hơn cả đáp số. Với $N \ge 12$, ngay cả $\kappa$ tính được cũng chỉ là con số thô, vì nó đến từ một ma trận nghịch đảo mà bản thân đã mất hết chữ số. Suốt quá trình ấy, cột phần dư vẫn ở gần $10^{-16}$. Lần nào chương trình cũng giải đúng một hệ ở gần, đúng như phân tích của Wilkinson khẳng định. Phần dư không thể cho biết như thế đã đủ tốt hay chưa.

::: figure fig:lin-hilbert {fig=f5-08-hilbert width=1}
Số chữ số bị mất khi giải $\mathsf{H}\mathbf{x} = \mathsf{H}\mathbf{1}$ bằng float64, với các ma trận Hilbert cỡ $N = 2$ đến 13. Hình vuông: ước lượng trên $\log_{10}\kappa_\infty$. Chấm tròn: số chữ số mất thật, bằng 16 cộng $\log_{10}$ của sai số lớn nhất. Đường nét đứt ở mức 16 đánh dấu toàn bộ chữ số của một số float64. Hai tam giác ở $N = 13$ thuộc về ma trận rút gọn của lưới điện 14 nút. Tam giác rỗng là ước lượng của nó, $\log_{10} 180 = 2{,}3$; tam giác tô đặc là 0,9 chữ số mà nó mất thật.
:::

## Ý nghĩa đối với lưới điện

Ma trận rút gọn của lưới điện có $\kappa_\infty = 180$, nên $\log_{10}\kappa_\infty = 2{,}3$. Sai số làm tròn của phép giải có thể làm mất tới 2,3 trong 16 chữ số. Thực tế nó làm mất chưa tới 1 chữ số. Các góc pha của `Example_grid` lệch $7{,}4 \times 10^{-16}$ theo độ lớn tương đối so với nghiệm chính xác của cùng các số đã lưu, tính bằng phân số.

Dữ liệu quan trọng hơn. Tệp dữ liệu của bài toán in mỗi điện kháng với 4 hoặc 5 chữ số thập phân. Vậy mỗi giá trị có thể lệch tới nửa đơn vị ở chữ số thập phân cuối. Với đường dây 9-10, in là 0,0845, đó là một thay đổi tương đối $5{,}9 \times 10^{-4}$. Thay đổi các điện kháng là thay đổi $\mathsf{A}$, và quy tắc của @eq:lin-cond cũng đúng cho thay đổi ấy, như mục ở trên đã nói. Cận trên này áp cho góc pha lớn nhất, chứ không cho từng dòng công suất. Vậy các góc pha có thể dịch đi tới $180 \times 5{,}9 \times 10^{-4} \approx 11$ phần trăm của góc pha lớn nhất. Nếu một dòng công suất cũng dịch đi chừng ấy thì trên đường dây 1-2, vốn tải 148 MW, nó sẽ thay đổi 16 MW. `Example_gridRounding` dịch ngẫu nhiên mọi điện kháng trong phạm vi làm tròn của nó, 2000 lần, và mỗi lần lại giải lại:

```go file=examples/F5/linsolve/grid_test.go region=rounding
// The case file prints each reactance to 4 or 5 decimals. Move each one at random by up to half a unit in its last
// decimal, 2000 times, and record the largest change of any DC flow.
func Example_gridRounding() {
    g, err := readGrid()
    if err != nil {
        fmt.Println(err)
        return
    }
    fh, err := os.Open(caseDir + "branches.csv")
    if err != nil {
        fmt.Println(err)
        return
    }
    rows, err := csv.NewReader(fh).ReadAll()
    fh.Close()
    if err != nil {
        fmt.Println(err)
        return
    }
    half, rel := make([]float64, len(g.br)), 0.0
    for i, r := range rows[1:] {
        s := strings.TrimSpace(r[3]) // x_pu as printed
        half[i] = 0.5 * math.Pow(10, -float64(len(s)-strings.Index(s, ".")-1))
        rel = math.Max(rel, half[i]/g.br[i].X)
    }
    flows := func(br []Branch) []float64 {
        f, err := Factor(reduce(DCMatrix(14, br)))
        if err != nil {
            return nil
        }
        theta := append([]float64{0}, f.Solve(g.p[1:])...)
        out := make([]float64, len(br))
        for i, e := range br {
            out[i] = 100 * DCFlow(e, theta)
        }
        return out
    }
    f0 := flows(g.br)
    rng := rand.New(rand.NewPCG(1, 2))
    br, worst := make([]Branch, len(g.br)), 0.0
    for k := 0; k < 2000; k++ {
        copy(br, g.br)
        for i := range br {
            br[i].X += half[i] * (2*rng.Float64() - 1)
        }
        for i, v := range flows(br) {
            worst = math.Max(worst, math.Abs(v-f0[i]))
        }
    }
    fmt.Printf("largest relative rounding of a reactance: %.1e\n", rel)
    fmt.Printf("bound from kappa = 180: %.0f percent\n", 180*rel*100)
    fmt.Printf("largest change of a flow in 2000 draws: %.3f MW\n", worst)
    // Output:
    // largest relative rounding of a reactance: 5.9e-04
    // bound from kappa = 180: 11 percent
    // largest change of a flow in 2000 draws: 0.004 MW
}
```

Không dòng công suất nào dịch quá 0,004 MW. Cận trên an toàn, nhưng ở đây bi quan quá mức. Bản thân mô hình DC đã lệch tới 9 MW, như hình (b) của @fig:lin-opening cho thấy. Đó mới là sai số đáng lo, chứ không phải các chữ số của phép giải.

Giờ đến ma trận suy biến đầu tiên của chương. Trước khi ta cố định $\theta_1 = 0$, $\mathsf{B}$ chứa cả 14 nút. Mỗi hàng có tổng bằng 0, vì chỉ hiệu các góc pha mới làm công suất truyền đi. Trong số học chính xác, phần tử trụ cuối cùng sẽ bằng 0. `Example_gridSingular` phân tích nó bằng float64:

```go file=examples/F5/linsolve/grid_test.go region=singular
// With all 14 buses the matrix is singular: each row sums to 0, so adding one angle to every bus changes nothing.
// In floating point the last pivot comes out tiny instead of 0.
func Example_gridSingular() {
    g, err := readGrid()
    if err != nil {
        fmt.Println(err)
        return
    }
    b := DCMatrix(14, g.br)
    f, err := Factor(b)
    if err != nil {
        fmt.Println(err)
        return
    }
    swaps := 0
    for i, p := range f.Perm {
        if p != i {
            swaps++
        }
    }
    fmt.Printf("rows moved by pivoting: %d\n", swaps)
    fmt.Printf("first pivot %.2f, last pivot %.1e\n", f.M[0][0], f.M[13][13])
    k, _ := Cond(b)
    fmt.Printf("kappa of the full matrix: %.0e\n", k)
    k, _ = Cond(reduce(b))
    fmt.Printf("kappa with bus 1 fixed:   %.0f\n", k)
    // Output:
    // rows moved by pivoting: 0
    // first pivot 21.38, last pivot 9.8e-15
    // kappa of the full matrix: 1e+17
    // kappa with bus 1 fixed:   180
}
```

Phần tử trụ cuối cùng ra $9{,}8 \times 10^{-15}$, cỡ vài lần $\epsilon_\mathrm{m}$ nhân với độ lớn các phần tử, chứ không phải 0. Chương trình không báo lỗi, vì phần tử trụ không đúng bằng 0. Một lần giải sẽ chia cho nó và trả về những góc pha khổng lồ, chẳng có ý nghĩa gì. Giá trị $\kappa$ tính được, $10^{17}$, chính là lời cảnh báo: nó vượt quá $1/\epsilon_\mathrm{m} = 4{,}5 \times 10^{15}$, nên không chữ số nào của đáp số đáng tin. Một số hàm thư viện báo một giá trị $\kappa$ như thế cùng với đáp số. Một chương trình cẩn thận sẽ kiểm tra nó, chứ không chỉ kiểm tra xem phần tử trụ có bằng 0 hay không.

## Hình ảnh của một hệ điều kiện xấu

Mỗi phương trình của một hệ $2 \times 2$ là một đường thẳng, và đáp số là giao điểm của hai đường. Nếu mỗi vế phải chỉ biết được trong khoảng $\pm\delta$, mỗi đường thẳng trở thành một dải. Đáp số có thể nằm ở bất cứ đâu trong mảng giao của hai dải. @fig:lin-lines vẽ điều đó với hai góc khác nhau giữa hai đường. Khi hai đường cắt nhau dưới một góc rộng, mảng giao nhỏ. Khi chúng gần song song, mảng giao kéo dài theo chúng, theo hướng mà đáp số kém chắc chắn nhất.

::: figure fig:lin-lines {fig=f5-08-lines width=1 interactive=lin-condition}
Hai đường thẳng đi qua $(1, 1)$, mỗi đường có một dải $\pm 0{,}15$ ứng với sai số của vế phải. Đáp số có thể nằm ở bất cứ đâu trong mảng tô màu, nơi hai dải chồng lên nhau. (a) Hai đường cắt nhau dưới góc 60 độ: mảng giao là một hình thoi nhỏ, dài 0,6, và $\kappa_\infty = 2{,}4$. (b) Chúng cắt nhau dưới góc 8 độ: mảng giao kéo dài 4,3 dọc theo hai đường và $\kappa_\infty = 16{,}2$. Trong hình động, một thanh trượt xoay đường thứ hai trong khoảng từ 6 đến 90 độ. Ô hiển thị cho $\kappa_\infty$ và độ dài của mảng giao. Thanh trượt dừng ở 6 độ, khi mảng giao dài 5,7 và vẫn còn nằm gọn trong hình.
:::

::: check chk:lin-condition
1. Một ma trận có $\kappa_\infty = 10^{9}$. Khi giải bằng float64, bạn có thể tin vào khoảng bao nhiêu chữ số đúng? Còn khi giải bằng float32, với $\epsilon_\mathrm{m} \approx 10^{-7}$?
2. Tìm $\kappa_\infty$ của ma trận đường chéo có các phần tử 1 và $10^{-6}$. Hệ này có khó giải không?
3. Một lần giải trả về phần dư có độ lớn tương đối $10^{-16}$. Bạn còn cần biết gì nữa trước khi tin đáp số?
:::
