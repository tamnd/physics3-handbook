---
title: Giá trị riêng của một phương trình vi phân
source: content/F5-computational-physics/09-boundary-value-problems/03-bvp-eigen.md
source_hash: "6bb8be8d"
translator: agent
reviewed_by: ""
---

Phương trình của thanh có một nguồn, là chân nóng, và lưới đã biến nó thành một hệ tuyến tính có một nghiệm. Phương trình Schrödinger @eq:bvp-schrodinger không có nguồn. Các nghiệm của nó bằng không, trừ ở các mức. Trên một lưới, nó trở thành bài toán giá trị riêng của một ma trận, bài toán của @sec:lin-eigen.

## Ma trận của đạo hàm bậc hai đổi dấu

Bắt đầu với hộp @eq:bvp-box, viết dưới dạng $-\psi'' = \lambda\psi$ với $\psi(0) = \psi(1) = 0$. Các giá trị riêng của nó là $\lambda_k = (k\pi)^2$ và các hàm riêng là $\sin k\pi x$, với $k = 1, 2, 3$, v.v. Đặt $N$ điểm ở bên trong, $x_j = jh$ với $h = 1/(N + 1)$, để hai bức tường là các điểm 0 và $N + 1$, nơi $\psi = 0$. Sai phân bậc hai ở mỗi điểm trong cho
$$ \frac{-\psi_{j-1} + 2\psi_j - \psi_{j+1}}{h^2} = \lambda\,\psi_j , \qquad 1 \le j \le N . $$ {#eq:bvp-box-grid}
Đây là $N$ phương trình cho $N$ giá trị: ma trận có $2/h^2$ trên đường chéo và $-1/h^2$ ngay bên cạnh, nhân với vectơ các $\psi_j$, bằng $\lambda$ lần vectơ ấy. Ma trận đối xứng và có ba đường chéo. Nó là ma trận của chuỗi vật nặng ở @sec:lin-eigen, chia cho $h^2$. Tập Q2 lập nó bằng tay cho bốn điểm.

Với hộp, ta biết chính xác các giá trị riêng của ma trận. Thử hàm sin lấy mẫu, $\psi_j = \sin(k\pi jh)$. Vì $\sin(a - b) + \sin(a + b) = 2\sin a\cos b$, hai điểm lân cận cộng lại thành $2\cos(k\pi h)\,\psi_j$, và @eq:bvp-box-grid đúng với
$$ \lambda_k^{(h)} = \frac{2 - 2\cos k\pi h}{h^2} = \frac{4}{h^2}\sin^2\frac{k\pi h}{2} , \qquad 1 \le k \le N . $$ {#eq:bvp-box-exact}
Điều kiện ở hai bức tường cũng được thỏa mãn: $\sin 0 = 0$, và ở $j = N + 1$ hàm sin bằng $\sin k\pi = 0$. Vậy các vectơ riêng của lưới chính là các hàm sin đúng, lấy mẫu tại các điểm. Chỉ các giá trị riêng là lệch.

::: example ex:bvp-box (Các mức của một hộp từ 10 điểm)
Tìm các giá trị riêng của ma trận của @eq:bvp-box-grid với $N = 10$, và so sánh chúng với $(k\pi)^2$.

*Ước lượng.* Bước là $h = 1/11$. Hàm sin thấp nhất trải qua hộp với mười điểm, nên nó phải gần đúng. Hàm cao nhất, $k = 10$, đổi dấu từ mỗi điểm sang điểm kế tiếp, và không thể đúng.

*Lời giải.* `Example_box` lập ma trận và lần lượt hỏi từng giá trị riêng, bằng hàm `Eigenvalue` của phần tiếp theo trong mục này:

```go file=examples/F5/eigen/eigen_test.go region=box
// The levels of a box on a grid of 10 inner points: the matrix of minus the
// second derivative, with ψ = 0 at both walls, against the levels (kπ)² of
// the box.
func Example_box() {
    n := 10
    h := 1 / float64(n+1)
    d, e := make([]float64, n), make([]float64, n-1)
    for i := range d {
        d[i] = 2 / (h * h)
        if i < n-1 {
            e[i] = -1 / (h * h)
        }
    }
    for k := 0; k < n; k++ {
        lam := Eigenvalue(d, e, k)
        exact := math.Pow(float64(k+1)*math.Pi, 2)
        fmt.Printf("k = %2d: %8.3f, exact %8.3f, ratio %.3f\n", k+1, lam, exact, lam/exact)
    }
    u := Vector(d, e, Eigenvalue(d, e, 0))
    fmt.Printf("ground state: %.4f\n", u[:5])
    // Output:
    // k =  1:    9.803, exact    9.870, ratio 0.993
    // k =  2:   38.417, exact   39.478, ratio 0.973
    // k =  3:   83.524, exact   88.826, ratio 0.940
    // k =  4:  141.470, exact  157.914, ratio 0.896
    // k =  5:  207.560, exact  246.740, ratio 0.841
    // k =  6:  276.440, exact  355.306, ratio 0.778
    // k =  7:  342.530, exact  483.611, ratio 0.708
    // k =  8:  400.476, exact  631.655, ratio 0.634
    // k =  9:  445.583, exact  799.438, ratio 0.557
    // k = 10:  474.197, exact  986.960, ratio 0.480
    // ground state: [0.1201 0.2305 0.3223 0.3879 0.4221]
}
```

*Kiểm tra.* Với $k = 1$, @eq:bvp-box-exact cho $4 \times 121 \times \sin^2(\pi/22) = 9{,}803$, đúng như số in ra. Trạng thái cơ bản là $\sqrt{2/11}\,\sin(j\pi/11)$, hàm sin lấy mẫu có độ dài 1: 0,1201 ở $j = 1$ và 0,4221 ở $j = 5$.
:::

Mức thấp nhất thấp hơn 0,7 phần trăm, mức thứ ba thấp hơn 6 phần trăm, và mức thứ mười chưa bằng một nửa giá trị đúng. Tỉ số của hai giá trị là $[\sin(k\pi h/2)/(k\pi h/2)]^2$, giảm khi $kh$ tăng. Không giá trị riêng nào của lưới vượt quá $4/h^2 = 484$, trong khi các mức đúng tăng mãi. Bước sóng của mức $k$ là $2/k$, nên nó trải qua $2(N + 1)/k$ bước. Mức 10 có 2,2 điểm trên một bước sóng, và lưới không phân biệt được hàm sin của nó với một dãy $+$ và $-$. Chỉ những mức có nhiều điểm trên một bước sóng là đúng. Với $kh$ nhỏ, khai triển hàm sin:
$$ \lambda_k^{(h)} - (k\pi)^2 \approx -\frac{(k\pi)^4h^2}{12} . $$ {#eq:bvp-box-error}

`Example_boxError` kiểm tra điều này cho mức thấp nhất:

```go file=examples/F5/eigen/eigen_test.go region=boxerror
// The error of the lowest level of the box against the step h, with the
// leading term -π⁴h²/12.
func Example_boxError() {
    for _, n := range []int{10, 20, 40, 80, 160} {
        h := 1 / float64(n+1)
        d, e := make([]float64, n), make([]float64, n-1)
        for i := range d {
            d[i] = 2 / (h * h)
            if i < n-1 {
                e[i] = -1 / (h * h)
            }
        }
        err := Eigenvalue(d, e, 0) - math.Pi*math.Pi
        fmt.Printf("n = %3d, h = %.5f: error %.4e, -pi^4 h^2/12 = %.4e\n", n, h, err, -math.Pow(math.Pi, 4)*h*h/12)
    }
    // Output:
    // n =  10, h = 0.09091: error -6.6904e-02, -pi^4 h^2/12 = -6.7086e-02
    // n =  20, h = 0.04762: error -1.8393e-02, -pi^4 h^2/12 = -1.8407e-02
    // n =  40, h = 0.02439: error -4.8280e-03, -pi^4 h^2/12 = -4.8289e-03
    // n =  80, h = 0.01235: error -1.2372e-03, -pi^4 h^2/12 = -1.2372e-03
    // n = 160, h = 0.00621: error -3.1316e-04, -pi^4 h^2/12 = -3.1316e-04
}
```

::: figure fig:bvp-box {fig=f5-09-box width=1}
Hộp @eq:bvp-box trên một lưới. (a) Mười giá trị riêng của ma trận với $N = 10$ (chấm) so với các mức đúng $(k\pi)^2$ (vòng tròn rỗng), với $k$ từ 1 đến 10. Các giá trị của lưới uốn cong xuống và nằm dưới đường nét đứt $4/h^2 = 484$. (b) Sai số của mức thấp nhất theo bước $h$, trên thang logarit: lưới (chấm màu nhấn), đi theo $\pi^4h^2/12$ (nét đứt), và phương pháp bắn với Runge-Kutta (hình vuông), có sai số giảm như $h^4$.
:::

Sai số đi theo @eq:bvp-box-error đến ba chữ số ở $N = 40$, và đến năm chữ số ở $N = 160$. Chia đôi bước thì sai số chỉ còn 1/4. Để có mức 5 với sai số dưới 0,1 phần trăm, @eq:bvp-box-error đòi $(5\pi h)^2/12 \le 10^{-3}$, nên $h \le 0{,}0070$ và $N \ge 143$. Các mức của lưới nằm dưới các mức đúng, còn phương pháp bắn với Runge-Kutta cho các mức nằm trên, với sai số giảm như $h^4$ (@fig:bvp-box). Phương pháp bắn chính xác hơn cho một mức. Lưới cho mọi mức của nó cùng một lúc, và ma trận của nó dẫn tới các phương pháp của đại số tuyến tính.

## Đếm các giá trị riêng

Giếng ở @fig:bvp-opening cần một lưới mịn: 3999 điểm. Phương pháp Jacobi của @sec:lin-eigen tốn khoảng $9N^3$ phép tính cho mỗi lượt quét, ở đây cỡ $6 \times 10^{11}$, mất vài phút cho mỗi lượt. Một ma trận ba đường chéo cho phép làm một việc rẻ hơn nhiều: đếm số giá trị riêng của nó nằm dưới một số $x$ bất kì.

Khử trong $\mathsf{A} - x\mathsf{I}$ mà không đổi hàng. Với một ma trận đối xứng, phép khử cho $\mathsf{A} - x\mathsf{I} = \mathsf{L}\mathsf{D}\mathsf{L}^\mathsf{T}$, trong đó $\mathsf{L}$ là ma trận tam giác dưới có 1 trên đường chéo và $\mathsf{D}$ là ma trận đường chéo của các phần tử trụ. Định luật quán tính Sylvester nói rằng $\mathsf{A} - x\mathsf{I}$ và $\mathsf{D}$ có cùng số giá trị riêng âm. Các giá trị riêng của $\mathsf{D}$ là các phần tử trụ, còn các giá trị riêng của $\mathsf{A} - x\mathsf{I}$ là $\lambda - x$. Vậy số phần tử trụ âm bằng số giá trị riêng nằm dưới $x$. Với đường chéo $d_i$ và đường cạnh chéo $e_i$, nối hàng $i$ với hàng $i + 1$, các phần tử trụ là
$$ q_1 = d_1 - x , \qquad q_i = d_i - x - \frac{e_{i-1}^2}{q_{i-1}} . $$ {#eq:bvp-pivots}

Lấy ma trận cỡ 3 có 2 trên đường chéo và $-1$ ở bên cạnh. Các giá trị riêng của nó là $2 - \sqrt 2 = 0{,}59$, 2 và $2 + \sqrt 2 = 3{,}41$. Ở $x = 1{,}5$ các phần tử trụ là 0,5, rồi $0{,}5 - 1/0{,}5 = -1{,}5$, rồi $0{,}5 - 1/(-1{,}5) = 1{,}17$. Một phần tử trụ âm, và một giá trị riêng, 0,59, nằm dưới 1,5.

Một lần đếm tốn khoảng $4N$ phép tính. Để tìm giá trị riêng $k$, đếm từ 0, ta chia đôi: bắt đầu với một khoảng chứa mọi giá trị riêng, đếm ở điểm giữa của nó, và giữ lại nửa mà số đếm vượt qua $k$. Quy tắc Gershgorin cho khoảng ban đầu: mỗi giá trị riêng cách phần tử đường chéo của một hàng nào đó không quá tổng độ lớn các phần tử ngoài đường chéo của hàng ấy. Mỗi lần đếm chia đôi khoảng, nên khoảng 60 lần đếm là tới chữ số cuối của một float64. Nếu một phần tử trụ đúng bằng không, `Count` thay nó bằng một số dương rất nhỏ, như thể $x$ thấp hơn một chút. Phương pháp này là của Givens, và Barth, Martin và Wilkinson đã chỉ ra rằng sai số làm tròn không thể làm hỏng số đếm nhiều [@barth1967]:

```go file=examples/F5/eigen/eigen.go region=sturm
// Count returns the number of eigenvalues below x of the symmetric
// tridiagonal matrix with the diagonal d and the off-diagonal e, where e[i]
// joins rows i and i+1. It counts the negative pivots of the elimination of
// the matrix minus x (Sylvester's law of inertia). A zero pivot is moved to a
// tiny positive number, as if x were a little lower.
func Count(d, e []float64, x float64) int {
    n := 0
    q := 1.0
    for i := range d {
        if i == 0 {
            q = d[0] - x
        } else {
            q = d[i] - x - e[i-1]*e[i-1]/q
        }
        if q == 0 {
            q = 1e-300
        }
        if q < 0 {
            n++
        }
    }
    return n
}

// Eigenvalue returns the eigenvalue k, counted upwards from 0, of the
// symmetric tridiagonal matrix (d, e), by bisection on Count between the
// Gershgorin bounds, until the bracket is as short as float64 allows.
func Eigenvalue(d, e []float64, k int) float64 {
    lo, hi := math.Inf(1), math.Inf(-1)
    for i := range d {
        r := 0.0
        if i > 0 {
            r += math.Abs(e[i-1])
        }
        if i < len(d)-1 {
            r += math.Abs(e[i])
        }
        lo, hi = math.Min(lo, d[i]-r), math.Max(hi, d[i]+r)
    }
    for {
        m := lo + (hi-lo)/2
        if m <= lo || m >= hi {
            return m
        }
        if Count(d, e, m) > k {
            hi = m
        } else {
            lo = m
        }
    }
}
```

Số đếm có một hình ảnh. Vectơ riêng $k$, đếm từ 0, đổi dấu $k$ lần từ điểm này sang điểm kế tiếp, cũng như hàm riêng của hộp có $k$ không điểm ở bên trong. Đây là cách đếm không điểm mà Tập F4 dùng để đánh số các mode của một sợi xích treo, trong chương về các bài toán Sturm-Liouville. Một lưới có $N$ điểm, nên nó chứa được nhiều nhất $N - 1$ lần đổi dấu, và nó có đúng $N$ giá trị riêng.

Vectơ riêng có được nhờ phép lặp nghịch đảo, như ở @sec:lin-eigen. Độ dịch nằm ngay trên giá trị riêng, nên $\mathsf{A} - s\mathsf{I}$ gần suy biến, và mỗi lần giải nhân phần cần tìm của vectơ lên nhiều hơn các phần khác hàng tỉ lần. Mỗi bước là một lần giải hệ ba đường chéo, và ba bước là quá đủ:

```go file=examples/F5/eigen/eigen.go region=vector
// Vector returns the eigenvector of the symmetric tridiagonal matrix (d, e)
// for the eigenvalue lam, scaled to the length 1, by three steps of inverse
// iteration, with the sign that makes its first part positive. The start
// 1 + i/n has a part along every eigenvector, the odd ones of a symmetric
// well too. The shift is moved off lam by a part in 10^10 so that the matrix
// is not exactly singular.
func Vector(d, e []float64, lam float64) []float64 {
    n := len(d)
    s := lam + 1e-10*math.Max(1, math.Abs(lam))
    a, b, c := make([]float64, n), make([]float64, n), make([]float64, n)
    for i := range d {
        b[i] = d[i] - s
        if i > 0 {
            a[i] = e[i-1]
        }
        if i < n-1 {
            c[i] = e[i]
        }
    }
    x := make([]float64, n)
    for i := range x {
        x[i] = 1 + float64(i)/float64(n)
    }
    for it := 0; it < 3; it++ {
        y, err := Tridiag(a, b, c, x)
        if err != nil {
            return nil
        }
        norm := 0.0
        for _, v := range y {
            norm += v * v
        }
        norm = math.Sqrt(norm)
        for i := range y {
            x[i] = y[i] / norm
        }
    }
    for _, v := range x {
        if v != 0 {
            if v < 0 {
                for i := range x {
                    x[i] = -x[i]
                }
            }
            break
        }
    }
    return x
}
```

## Các mức của giếng

Với một thế năng, đường chéo được cộng thêm $V(x_i)$, và cả ma trận được nhân với $c = \hbar^2/2m$, để các giá trị riêng là năng lượng:

```go file=examples/F5/eigen/eigen.go region=schrodinger
// Hamiltonian returns the diagonal and the off-diagonal of the matrix of
// -c times the second derivative of ψ, plus V(x) ψ, on the n points
// x_i = a + i h, for i from 1 to n, with h = (b - a)/(n + 1) and ψ = 0 at a
// and b. With c = ħ²/(2m) the eigenvalues are energies.
func Hamiltonian(v func(float64) float64, c, a, b float64, n int) (d, e []float64, h float64) {
    h = (b - a) / float64(n+1)
    d, e = make([]float64, n), make([]float64, n-1)
    for i := range d {
        d[i] = 2*c/(h*h) + v(a+float64(i+1)*h)
        if i < n-1 {
            e[i] = -c / (h * h)
        }
    }
    return d, e, h
}
```

`Example_tiltedWell` đặt giếng của @fig:bvp-opening lên 3999 điểm từ $-10$ đến 10 nm, với $h = 0{,}005$ nm. Với khối lượng hiệu dụng $0{,}18\,m_\mathrm{e}$, $c = 0{,}212$ eV nm$^2$. Khi không có điện trường, nó cũng giải điều kiện khớp của Chương 3, viết không có các cực như ở @eq:rts-well-smooth:

```go file=examples/F5/eigen/eigen_test.go region=well
// The levels of an electron in a well of In0.16Ga0.84N 3 nm wide in GaN,
// 0.5 eV deep, with the effective mass 0.18 mₑ, on 3999 points from -10 to
// 10 nm, without a field and in the field of 1.2 MV/cm.
func Example_tiltedWell() {
    c := Hbar * Hbar / (2 * 0.18 * ElectronM) / ElectronV * 1e18 // eV nm²
    v0, w := 0.5, 3.0
    // the matching conditions of the square well, without the poles, for F = 0
    a := w / 2
    z0 := a * math.Sqrt(v0/c)
    eta := func(x float64) float64 { return math.Sqrt(z0*z0 - x*x) }
    even := Levels(func(x float64) float64 { return x*math.Sin(x) - eta(x)*math.Cos(x) }, 1e-9, z0, 0.01, 1e-13)
    odd := Levels(func(x float64) float64 { return x*math.Cos(x) + eta(x)*math.Sin(x) }, 1e-9, z0, 0.01, 1e-13)
    fmt.Printf("z0 = %.4f, matching: %.4f, %.4f eV\n", z0, -v0+c*math.Pow(even[0]/a, 2), -v0+c*math.Pow(odd[0]/a, 2))
    for _, f := range []float64{0, 1.2} { // MV/cm, that is 0.1 V/nm
        v := func(z float64) float64 {
            if math.Abs(z) < w/2 {
                return -v0 + 0.1*f*z
            }
            return 0
        }
        d, e, _ := Hamiltonian(v, c, -10, 10, 3999)
        fmt.Printf("F = %.1f MV/cm: %.4f, %.4f eV; next %.4f eV\n", f, Eigenvalue(d, e, 0), Eigenvalue(d, e, 1),
            Eigenvalue(d, e, 2))
    }
    // Output:
    // z0 = 2.3054, matching: -0.3898, -0.1055 eV
    // F = 0.0 MV/cm: -0.3896, -0.1048 eV; next 0.0251 eV
    // F = 1.2 MV/cm: -0.4063, -0.0954 eV; next 0.0250 eV
}
```

Khi không có điện trường, lưới cho $-0{,}3896$ và $-0{,}1048$ eV, còn điều kiện khớp cho $-0{,}3898$ và $-0{,}1055$ eV. Lưới cao hơn 0,2 và 0,7 meV, nhiều hơn mức mà @eq:bvp-box-error gợi ý cho $h = 0{,}005$ nm. Lí do là các thành giếng, nơi $V$ nhảy bậc. Tại một chỗ nhảy bậc, đạo hàm bậc hai của hàm sóng cũng nhảy bậc, số hạng sai số của @eq:drv-second không còn nhỏ, và sai số chỉ giảm như $h$, như Tập Q2 thấy với các giếng của nó. Với các mức của một LED, một mô hình đúng tới một phần mười electronvôn, lưới đã đủ chính xác.

Trong điện trường, mức dưới hạ xuống $-0{,}4063$ eV, thấp hơn 16,8 meV, còn mức trên tăng lên $-0{,}0954$ eV. Giá trị riêng thứ ba, 0,0250 eV, nằm trên miệng giếng. Nó không phải là một trạng thái liên kết của electron. Nó là một sóng dừng giữa hai bức tường của lưới ở $\pm 10$ nm, mà chương trình đặt ở đó để kết thúc lưới. Dời hai bức tường ấy đi, nó cũng dời theo, còn hai mức liên kết thì không. Các trạng thái liên kết tắt dần bên ngoài giếng trên quãng $\sqrt{c/\lvert E \rvert}$, 1,5 nm cho mức trên trong điện trường, nên hai bức tường cách giếng 8,5 nm hầu như không chạm tới chúng.

::: check chk:bvp-eigen
1. Một hộp có lưới 4 điểm trong. Dùng @eq:bvp-box-exact để tìm giá trị riêng thấp nhất của nó, và so sánh với $\pi^2$.
2. Đếm các phần tử trụ âm của ma trận $3 \times 3$ trong mục này ở $x = 2{,}5$. Có bao nhiêu giá trị riêng nằm dưới 2,5?
3. Vì sao giá trị riêng thứ ba của giếng trong điện trường, 0,0250 eV, không phải là một mức của electron trong LED?
:::
