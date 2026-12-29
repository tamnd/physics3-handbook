---
title: Phân tích LU và nhiều vế phải
source: content/F5-computational-physics/08-linear-algebra/02-lin-lu.md
source_hash: "6018cd2b"
translator: agent
reviewed_by: ""
---

Người vận hành lưới điện ở @fig:lin-opening hỏi: nếu phụ tải ở một nút tăng thêm 1 MW thì mỗi đường dây phải tải thêm bao nhiêu? Trả lời câu hỏi đó cho mọi nút cần 13 lần giải $\mathsf{B}\boldsymbol{\theta} = \mathbf{P}$, mỗi nút một lần. Lần nào ma trận cũng như nhau, chỉ vế phải thay đổi. Dù $\mathbf{P}$ là gì, phép khử vẫn làm đúng những phép biến đổi hàng ấy trên $\mathsf{B}$. Vậy nên làm chúng một lần rồi giữ lại bản ghi.

## Các thừa số LU

Bản ghi chính là tập các hệ số nhân. Ta cất mỗi $l_{ik}$ vào chỗ của phần tử $a_{ik}$ mà nó đã khử. Trước hết giả sử không có hàng nào đổi chỗ. Gọi $\mathsf{L}$ là ma trận tam giác dưới có các số 1 trên đường chéo và các $l_{ik}$ ở bên dưới, còn $\mathsf{U}$ là ma trận tam giác trên mà phép khử để lại. Khi đó
$$ \mathsf{A} = \mathsf{L}\mathsf{U} . $$ {#eq:lin-lu}
Để thấy vì sao, hãy theo dõi hàng $i$. Với mỗi $k < i$, phép khử trừ hàng ấy đi $l_{ik}$ lần hàng $k$ của $\mathsf{U}$. Phần còn lại là hàng $i$ của $\mathsf{U}$. Vậy hàng $i$ của $\mathsf{A}$ bằng hàng $i$ của $\mathsf{U}$ cộng tổng các tích của $l_{ik}$ với hàng $k$ của $\mathsf{U}$. Tổng đó, cùng với số 1 trên đường chéo, chính là hàng $i$ của $\mathsf{L}\mathsf{U}$. Viết $\mathsf{A}$ thành tích này là **phân tích LU** của nó. Năm 1948, Turing đã viết phép khử dưới dạng này [@turing1948].

Khi chọn phần tử trội theo cột, các hàng đổi chỗ trong lúc khử. Ta ghi các lần đổi chỗ vào một *ma trận hoán vị* $\mathsf{P}$, tức ma trận đơn vị với các hàng xếp theo thứ tự mới. Khi đó các thừa số thuộc về ma trận có các hàng xếp theo thứ tự ấy:
$$ \mathsf{P}\mathsf{A} = \mathsf{L}\mathsf{U} . $$ {#eq:lin-plu}

::: example ex:lin-lu (Các thừa số của một hệ có phần tử trụ bằng 0)
Tìm $\mathsf{P}$, $\mathsf{L}$ và $\mathsf{U}$ cho ma trận của @eq:lin-zero-pivot.

*Lời giải.* Bước 1 của @ex:lin-zero-pivot lấy hàng 2 và hàng 3 trừ đi hàng 1, nên $l_{21} = l_{31} = 1$. Bước 2 đổi chỗ hàng 2 và hàng 3, cùng với các hệ số nhân đã cất của chúng. Khi đó phần tử nằm dưới phần tử trụ mới đã bằng 0 sẵn, nên $l_{32} = 0$. Do đó
$$ \mathsf{P} = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 0 & 1 \\ 0 & 1 & 0 \end{pmatrix}, \quad \mathsf{L} = \begin{pmatrix} 1 & 0 & 0 \\ 1 & 1 & 0 \\ 1 & 0 & 1 \end{pmatrix}, \quad \mathsf{U} = \begin{pmatrix} 1 & 1 & 1 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{pmatrix} . $$

*Kiểm tra.* Hàng 2 của $\mathsf{L}\mathsf{U}$ bằng hàng 1 của $\mathsf{U}$ cộng hàng 2 của $\mathsf{U}$, tức $(1, 2, 2)$. Hàng 3 bằng hàng 1 cộng hàng 3, tức $(1, 1, 2)$. Đó là hàng 3 và hàng 2 của $\mathsf{A}$, theo đúng thứ tự mà $\mathsf{P}$ cho.
:::

Để giải $\mathsf{A}\mathbf{x} = \mathbf{b}$ bằng các thừa số, ta nhân hai vế với $\mathsf{P}$ để được $\mathsf{L}(\mathsf{U}\mathbf{x}) = \mathsf{P}\mathbf{b}$. Rồi giải hệ ấy qua hai bước tam giác:

- giải $\mathsf{L}\mathbf{y} = \mathsf{P}\mathbf{b}$ từ trên xuống, bằng *phép thế xuôi*;
- giải $\mathsf{U}\mathbf{x} = \mathbf{y}$ từ dưới lên, bằng phép thế ngược.

Mỗi bước mất khoảng $N^2$ phép tính. `Factor` làm phép khử của `Solve` một lần và giữ lại các hệ số nhân. Phương thức `Solve` của các thừa số làm hai bước tam giác:

```go file=examples/F5/linsolve/linsolve.go region=lu
// LU holds the factors of P A = L U in one matrix: U on and above the diagonal, and below it the multipliers l of
// L, whose diagonal is 1. Row i of P A is row Perm[i] of A.
type LU struct {
    M    [][]float64
    Perm []int
}

// Factor does the elimination of Solve once, with partial pivoting, and keeps the multipliers.
func Factor(a [][]float64) (*LU, error) {
    n := len(a)
    m, perm := clone(a), make([]int, n)
    for i := range perm {
        perm[i] = i
    }
    for k := 0; k < n; k++ {
        p := k
        for i := k + 1; i < n; i++ {
            if math.Abs(m[i][k]) > math.Abs(m[p][k]) {
                p = i
            }
        }
        m[k], m[p] = m[p], m[k]
        perm[k], perm[p] = perm[p], perm[k]
        if m[k][k] == 0 {
            return nil, ErrSingular
        }
        for i := k + 1; i < n; i++ {
            m[i][k] /= m[k][k]
            for j := k + 1; j < n; j++ {
                m[i][j] -= m[i][k] * m[k][j]
            }
        }
    }
    return &LU{m, perm}, nil
}

// Solve solves A x = b with the factors: L y = P b forward, then U x = y backward. It costs about 2N² operations.
func (f *LU) Solve(b []float64) []float64 {
    n := len(b)
    x := make([]float64, n)
    for i := 0; i < n; i++ {
        s := b[f.Perm[i]]
        for j := 0; j < i; j++ {
            s -= f.M[i][j] * x[j]
        }
        x[i] = s
    }
    for i := n - 1; i >= 0; i-- {
        s := x[i]
        for j := i + 1; j < n; j++ {
            s -= f.M[i][j] * x[j]
        }
        x[i] = s / f.M[i][i]
    }
    return x
}
```

Các thừa số tốn $2N^3/3$ phép tính một lần, sau đó mỗi vế phải chỉ tốn $2N^2$. Với $N = 1000$, đó là $6{,}7 \times 10^8$ phép tính cho các thừa số và $2 \times 10^6$ cho mỗi lần giải, chưa bằng 1/300 con số kia. Ma trận nghịch đảo $\mathsf{A}^{-1}$ cũng cho mọi nghiệm, dưới dạng $\mathsf{A}^{-1}\mathbf{b}$. Nhưng tính nó tốn khoảng gấp ba lần các thừa số, mà đáp số cũng không tốt hơn [@higham2002]. Một chương trình cần nhiều nghiệm thì giữ các thừa số, chứ không giữ ma trận nghịch đảo.

## Phần chia của các đường dây trong lưới

Trở lại câu hỏi của người vận hành. Phụ tải ở nút $k$ tăng thêm làm công suất ròng $P_k$ giảm 1 MW, tức 0,01 đơn vị tương đối. Ta giải để tìm độ thay đổi của các góc pha, rồi đưa nó vào @eq:lin-dc-flow để được độ thay đổi của từng dòng công suất. `ExampleLU_sensitivity` phân tích $\mathsf{B}$ một lần và giải 13 lần. Nó in ra phần công suất tăng thêm trên hai đường dây rời nút 1, tính cho mỗi megaoát phụ tải tăng thêm. Chương trình cộng thêm 1 đơn vị tương đối phụ tải chứ không phải 0,01. Vì mô hình tuyến tính nên phần chia vẫn như nhau:

```go file=examples/F5/linsolve/grid_test.go region=sensitivity
// Factor once, then solve once for each bus: the share of 1 MW of extra load at that bus that the lines 1-2 and
// 1-5 carry. The extra power all comes from bus 1, so the two shares add up to 1.
func ExampleLU_sensitivity() {
    g, err := readGrid()
    if err != nil {
        fmt.Println(err)
        return
    }
    f, err := Factor(reduce(DCMatrix(14, g.br)))
    if err != nil {
        fmt.Println(err)
        return
    }
    fmt.Println("bus  line 1-2  line 1-5   sum")
    for k := 1; k < 14; k++ {
        dp := make([]float64, 13)
        dp[k-1] = -1 // 1 per-unit more load at bus k+1; the model is linear, so the share does not depend on the size
        theta := append([]float64{0}, f.Solve(dp)...)
        s12, s15 := DCFlow(g.br[0], theta), DCFlow(g.br[1], theta)
        fmt.Printf("%3d %9.3f %9.3f %6.3f\n", k+1, s12, s15, s12+s15)
    }
    // Output:
    // bus  line 1-2  line 1-5   sum
    //   2     0.838     0.162  1.000
    //   3     0.747     0.253  1.000
    //   4     0.667     0.333  1.000
    //   5     0.611     0.389  1.000
    //   6     0.629     0.371  1.000
    //   7     0.657     0.343  1.000
    //   8     0.657     0.343  1.000
    //   9     0.652     0.348  1.000
    //  10     0.648     0.352  1.000
    //  11     0.639     0.361  1.000
    //  12     0.631     0.369  1.000
    //  13     0.632     0.368  1.000
    //  14     0.643     0.357  1.000
}
```

Hai phần chia luôn có tổng bằng 1. Nút 1 là nút gốc, nên nó cấp mọi megaoát tăng thêm, và chỉ có hai đường dây rời nó là 1-2 và 1-5. Vì mô hình tuyến tính, phụ tải ở một nút tăng 10 MW thì các dòng công suất cũng thay đổi gấp 10 lần. Một megaoát ở nút 2 đi 84 phần trăm theo đường dây 1-2, đúng như ta chờ đợi. Đáng ngạc nhiên hơn là nút 5. Đường dây 1-5 chạy thẳng đến nó, vậy mà 61 phần trăm megaoát của nó lại đi vòng qua nút 2. Đường dây 1-2 có điện kháng 0,059, khoảng một phần tư điện kháng 0,223 của đường dây 1-5. Từ nút 2 có ba đường dây dẫn tiếp về nút 5: đường dây 2-5 đi thẳng, còn các đường dây 2-4 và 2-3 đi qua nút 4. Vì thế đường vòng qua nút 2 gồm nhiều lối đi song song, và gộp lại chúng dễ đi hơn đường dây thẳng duy nhất kia. Công suất chia ra như dòng điện qua các điện trở mắc song song, và phần nhiều hơn đi theo lối dễ hơn. Người vận hành lưới gọi những phần chia như thế là *hệ số phân bố*, và lập bảng các hệ số này để kiểm tra nhanh xem một thay đổi có làm quá tải đường dây nào không.

## Mạch thang điện trở

Có những ma trận nhiều số 0 đến mức phép khử gần như không phải làm gì. Lấy một mạch thang $N$ bậc, lắp từ các điện trở bằng nhau $R$. Nút $i$ nối với nút $i - 1$ và nút $i + 1$, mỗi bên qua một điện trở, và nối đất qua một điện trở thứ ba. Một nguồn 1 V cấp cho nút 1 qua điện trở thứ nhất. Nút cuối $N$ chỉ nối với nút $N - 1$ và với đất. Tổng các dòng điện đi vào mỗi nút bằng 0. Ở nút $i$, sau khi nhân với $R$, điều đó cho $(v_{i-1} - v_i) + (v_{i+1} - v_i) - v_i = 0$. Với nguồn $v_0 = 1$, ta có $N$ phương trình
$$ 3v_1 - v_2 = 1, \qquad -v_{i-1} + 3v_i - v_{i+1} = 0, \qquad -v_{N-1} + 2v_N = 0 . $$ {#eq:lin-ladder}
Mỗi hàng có nhiều nhất ba phần tử: trên đường chéo và sát hai bên nó. Ma trận như thế gọi là ma trận *ba đường chéo*.

Trong phép khử, dưới mỗi phần tử trụ chỉ có một phần tử. Vì thế mỗi bước chỉ có một hệ số nhân và chỉ làm thay đổi hai số: phần tử tiếp theo trên đường chéo và vế phải tiếp theo. Không chỗ 0 nào bị lấp. Đường chéo là trội, vì $3 \ge 1 + 1$ và $2 \ge 1$, nên không cần đổi hàng. Viết các phương trình dưới dạng $a_i v_{i-1} + d_i v_i + c_i v_{i+1} = r_i$. Lượt quét xuôi chia mỗi hàng cho phần tử trụ của nó và giữ hai số cho mỗi hàng. Sau đó phép thế ngược tốn một phép nhân và một phép trừ cho mỗi hàng. Tổng cộng chỉ khoảng $8N$ phép tính, so với $2N^3/3$ cho một ma trận đầy đủ [@golub2013]:

```go file=examples/F5/linsolve/linsolve.go region=tridiag
// Tridiag solves lo[i] x[i-1] + di[i] x[i] + up[i] x[i+1] = r[i] for i = 0, ..., n-1 (lo[0] and up[n-1] are not
// used) in about 8n operations. It eliminates without row exchanges, which is safe when each |di[i]| is at least
// |lo[i]| + |up[i]|, as for a ladder of resistors.
func Tridiag(lo, di, up, r []float64) []float64 {
    n := len(di)
    c, d := make([]float64, n), make([]float64, n)
    c[0], d[0] = up[0]/di[0], r[0]/di[0]
    for i := 1; i < n; i++ {
        w := di[i] - lo[i]*c[i-1]
        if i < n-1 {
            c[i] = up[i] / w
        }
        d[i] = (r[i] - lo[i]*d[i-1]) / w
    }
    x := make([]float64, n)
    x[n-1] = d[n-1]
    for i := n - 2; i >= 0; i-- {
        x[i] = d[i] - c[i]*x[i+1]
    }
    return x
}
```

Điện trở vào của mạch thang là điện áp của nguồn chia cho dòng điện nó cấp, $R_\mathrm{in} = R/(1 - v_1)$:

```go file=examples/F5/linsolve/linsolve_test.go region=ladder
// ladder solves a ladder of N equal resistors in series, with one equal resistor from each node to the ground,
// driven at 1 V. It returns the input resistance in units of R and the voltage at the last node.
func ladder(n int) (rin, vlast float64) {
    lo, di, up, r := make([]float64, n), make([]float64, n), make([]float64, n), make([]float64, n)
    for i := range di {
        lo[i], di[i], up[i] = -1, 3, -1
    }
    di[n-1] = 2 // the last node has no resistor beyond it
    r[0] = 1    // the source of 1 V pushes current into node 1 through the first resistor
    v := Tridiag(lo, di, up, r)
    return 1 / (1 - v[0]), v[n-1]
}

// The input resistance of the ladder tends to the golden ratio times R.
func Example_ladder() {
    for _, n := range []int{1, 2, 3, 4, 10, 1000000} {
        rin, _ := ladder(n)
        fmt.Printf("N = %7d  R_in/R = %.10f\n", n, rin)
    }
    fmt.Printf("golden ratio      %.10f\n", (1+math.Sqrt(5))/2)
    // Output:
    // N =       1  R_in/R = 2.0000000000
    // N =       2  R_in/R = 1.6666666667
    // N =       3  R_in/R = 1.6250000000
    // N =       4  R_in/R = 1.6190476190
    // N =      10  R_in/R = 1.6180339985
    // N = 1000000  R_in/R = 1.6180339887
    // golden ratio      1.6180339887
}
```

Với một bậc, $R_\mathrm{in} = 2R$: điện trở thứ nhất và bậc nối đất mắc nối tiếp. Mỗi bậc thêm vào ở cuối mang theo hai điện trở mắc nối tiếp: điện trở kế tiếp và bậc nối đất của nó. Cặp điện trở này mắc song song với bậc nối đất cuối cùng trước đó, nên làm $R_\mathrm{in}$ giảm xuống. Các giá trị $2$, $5/3$, $13/8$, $34/21$ là tỉ số của các số Fibonacci. Chúng tiến tới tỉ lệ vàng $(1 + \sqrt 5)/2 \approx 1{,}618$. Với một mạch thang dài vô tận, điều này suy ra chỉ trong một dòng. Thêm một bậc nữa ở đầu không làm thay đổi một mạch thang vô tận. Vậy $R_\mathrm{in}$ bằng $R$ nối tiếp với tổ hợp song song của $R$ và $R_\mathrm{in}$:
$$ R_\mathrm{in} = R + \frac{R\,R_\mathrm{in}}{R + R_\mathrm{in}} , \qquad\text{so}\qquad R_\mathrm{in}^2 - R\,R_\mathrm{in} - R^2 = 0 . $$ {#eq:lin-ladder-limit}
Nghiệm dương của nó là $R_\mathrm{in} = R(1 + \sqrt 5)/2$. Mười bậc đã cho giá trị này đúng đến 8 chữ số.

Một triệu bậc chỉ mất 0,02 s trên máy chủ của @fig:lin-time. Giải hệ ấy theo kiểu dày đặc sẽ cần $2 \times (10^6)^3/3 \approx 7 \times 10^{17}$ phép tính, khoảng 20 năm với tốc độ ở hình (b). Bộ giải ba đường chéo sẽ trở lại trong một chương sau, khi ta tính phương trình truyền nhiệt từng bước trên một lưới và giải một hệ như thế ở mỗi bước.

::: check chk:lin-lu
1. Đã biết các thừa số của một ma trận cỡ $N = 2000$. Thêm một vế phải nữa thì tốn bao nhiêu phép tính?
2. Hai đường dây nào tải megaoát tăng thêm khi phụ tải ở nút 9 tăng, và theo phần chia nào?
3. Viết @eq:lin-ladder với $N = 2$ và giải nó. $R_\mathrm{in}$ bằng bao nhiêu?
:::
