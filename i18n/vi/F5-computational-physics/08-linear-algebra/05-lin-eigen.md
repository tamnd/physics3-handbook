---
title: Nguyên tử cacbon dao động một mình
source: content/F5-computational-physics/08-linear-algebra/05-lin-eigen.md
source_hash: "69c7a9d2"
translator: agent
reviewed_by: ""
---

Silic dùng làm chip được nuôi từ một khối nóng chảy, và vài nguyên tử cacbon từ các bộ phận bằng than chì của lò lọt vào tinh thể. Mỗi nguyên tử cacbon chiếm chỗ của một nguyên tử silic. Năm 1965, Newman và Willis chiếu ánh sáng hồng ngoại qua những tinh thể như thế và thấy một vạch hấp thụ sắc nét ở 607 sóng trên mỗi xentimét [@newman1965]. Silic tinh khiết không có dao động nào nhanh như vậy. Dao động nhanh nhất của nó, đo bằng tán xạ Raman, ở 520,2 sóng trên mỗi xentimét [@parker1967]. Một dao động cao hơn mọi dao động của tinh thể thì không thể lan truyền qua tinh thể. Vì vậy nguyên tử cacbon nhẹ dao động một mình, còn các nguyên tử lân cận hầu như không dao động theo. Đó là một *mode định xứ*.

Phần vật lí nằm ở Tập F3. Một hệ các vật nặng nối với nhau bằng lò xo có các mode dao động. Tần số của chúng là các giá trị riêng của một ma trận, như ở @sec:eig-tower. Một mô hình tinh thể quanh nguyên tử cacbon cần nhiều nguyên tử, nên ma trận lớn. Ta chỉ cần một giá trị riêng của nó, giá trị lớn nhất. Mục này cho thấy một chương trình tìm giá trị ấy như thế nào mà không phải giải ra các giá trị còn lại. Nó cũng cho thấy một chương trình như thế có thể dừng quá sớm ra sao.

## Một chuỗi có một nguyên tử nhẹ

Xét một hàng $N = 101$ nguyên tử giữa hai bức tường cố định, nối với nhau bằng $N + 1$ lò xo giống nhau có độ cứng $k$. Mọi nguyên tử đều có khối lượng $M$ của silic, trừ nguyên tử ở giữa có khối lượng $\mu M$ của cacbon. Với cacbon-12, $\mu = 12/28{,}0855 = 0{,}4273$. Các phương trình chuyển động là $\mathsf{K}\mathbf{a} = \omega^2\mathsf{M}\mathbf{a}$, như ở @eq:eig-generalized. Nhân cả hai vế với $\mathsf{M}^{-1/2}$, ta được dạng đối xứng @eq:eig-mass-weighted. Theo đơn vị $k/M$, ma trận của nó là
$$ \mathsf{A} = \mathsf{M}^{-1/2}\,\mathsf{K}\,\mathsf{M}^{-1/2} , \qquad A_{nn} = \frac{2}{m_n} , \qquad A_{n,n\pm1} = \frac{-1}{\sqrt{m_n m_{n\pm1}}} , $$ {#eq:lin-chain}
với $m_n = 1$ cho silic và $m_n = \mu$ cho cacbon. Các giá trị riêng $\lambda$ của nó là các giá trị của $\omega^2$ theo đơn vị $k/M$.

Khi không có nguyên tử cacbon, mọi $m_n = 1$, và ta biết chính xác các mode. Thay $x_n = \sin(nj\pi/102)$ vào hàng $n$ của $\mathsf{A}\mathbf{x} = \lambda\mathbf{x}$. Hằng đẳng thức $\sin(\theta - \phi) + \sin(\theta + \phi) = 2\sin\theta\cos\phi$ biến hàng ấy thành $\lambda = 2 - 2\cos(j\pi/102)$. Điều kiện ở hai bức tường được thỏa mãn, vì $x_0 = x_{102} = 0$. Vậy chuỗi tinh khiết có
$$ \lambda_j = 2 - 2\cos\frac{j\pi}{102} , \qquad j = 1, \dots, 101 . $$ {#eq:lin-band}
Các giá trị này nằm giữa 0 và 4. Với một chuỗi dài, chúng lấp kín dải từ 0 đến 4. Ta đặt đỉnh của dải, $\omega = 2\sqrt{k/M}$, bằng 520,2 sóng trên mỗi xentimét của silic. Điều đó xác định $k$.

## Mode nằm trên dải

Bây giờ đặt nguyên tử cacbon ở $n = 0$, và đếm các nguyên tử ở mỗi bên tính từ nó. Giả sử chuỗi dài đến mức hai bức tường ở rất xa. Thử một mode mà độ dịch chuyển, từ nguyên tử này sang nguyên tử kế tiếp, được nhân với $z$ và đổi dấu:
$$ u_n = (-z)^{\lvert n\rvert}\,u_0 , \qquad 0 < z < 1 . $$ {#eq:lin-local-shape}
Ở đây $u_n$ là độ dịch chuyển của chính nguyên tử $n$, và phương trình chuyển động của nguyên tử ấy là $m_n\lambda u_n = 2u_n - u_{n-1} - u_{n+1}$.

Với một nguyên tử silic, tức $n \neq 0$, chia phương trình ấy cho $u_n$. Hai nguyên tử lân cận cho $-1/z$ và $-z$ lần $u_n$, dấu trừ đến từ sự đổi dấu. Vậy
$$ \lambda = 2 + z + \frac{1}{z} = \frac{(1 + z)^2}{z} . $$ {#eq:lin-local-band}
Giá trị này lớn hơn 4 với mọi $z$ nằm giữa 0 và 1, nên mode nằm trên dải.

Với nguyên tử cacbon, cả hai nguyên tử lân cận đều có $u_{\pm1} = -z u_0$. Phương trình của nó trở thành $\mu\lambda = 2 + 2z$. Thay @eq:lin-local-band vào và chia cho $1 + z$. Ta còn lại $\mu(1 + z) = 2z$, nên $z = \mu/(2 - \mu)$. Khi đó
$$ \lambda_\mathrm{L} = \frac{(1 + z)^2}{z} = \frac{4}{\mu(2 - \mu)} . $$ {#eq:lin-local}
Mode này chỉ tồn tại khi $z < 1$, tức là khi $\mu < 1$. Một nguyên tử nặng hơn không có mode nào nằm trên dải.

Với cacbon-12, $z = 0{,}2717$ và $\lambda_\mathrm{L} = 5{,}9526$. Mỗi nguyên tử lân cận dịch chuyển chỉ bằng khoảng 1/4 nguyên tử đứng trước nó. Vì vậy dao động chỉ trải ra hai, ba nguyên tử quanh cacbon. Tần số là $520{,}2\sqrt{\lambda_\mathrm{L}/4} = 635$ sóng trên mỗi xentimét. Vạch đo được ở 607. Một chuỗi lò xo không phải là tinh thể, nên sai lệch 5 phần trăm là một kết quả khá tốt. Mô hình còn đặt vạch đúng chỗ của nó, trên dải, và xếp các đồng vị theo đúng thứ tự, như ta sẽ thấy.

## Phương pháp lũy thừa

Một ma trận cỡ 101 là nhỏ. Nhưng cùng câu hỏi ấy xuất hiện với $10^6$ nguyên tử trong ba chiều, và khi đó không thể tính hết mọi giá trị riêng. *Phương pháp lũy thừa* tìm giá trị lớn nhất mà không cần các giá trị khác. Bắt đầu từ một vectơ $\mathbf{x}_0$ bất kì, nhân với $\mathsf{A}$ hết lần này đến lần khác, và chuẩn hóa về độ dài 1 sau mỗi bước.

Vì sao cách này dùng được? $\mathsf{A}$ đối xứng, nên các vectơ riêng $\mathbf{v}_j$ của nó vuông góc với nhau, và mọi vectơ ban đầu đều là một tổng của chúng (@eq:eig-spectral). Viết $\mathbf{x}_0 = \sum_j c_j\mathbf{v}_j$. Mỗi phép nhân nhân thành phần dọc theo $\mathbf{v}_j$ với $\lambda_j$:
$$ \mathsf{A}^k\mathbf{x}_0 = \lambda_1^k\Big( c_1\mathbf{v}_1 + \sum_{j \geq 2} c_j\Big(\frac{\lambda_j}{\lambda_1}\Big)^k\mathbf{v}_j \Big) . $$ {#eq:lin-power}
Gọi $\lambda_1$ là giá trị riêng có độ lớn lớn nhất, và $\lambda_2$ là giá trị kế tiếp. Mọi tỉ số trong tổng đều có độ lớn không quá $\lvert\lambda_2/\lambda_1\rvert$. Vậy các thành phần khác giảm như $\lvert\lambda_2/\lambda_1\rvert^k$, và vectơ quay dần về phía $\mathbf{v}_1$. Vectơ ban đầu chỉ cần chứa một phần $\mathbf{v}_1$, tức $c_1 \neq 0$.

Ước lượng của giá trị riêng là *thương Rayleigh* $\rho = \mathbf{x}^\mathsf{T}\mathsf{A}\mathbf{x}/\mathbf{x}^\mathsf{T}\mathbf{x}$. Giả sử $\mathbf{x} = \mathbf{v}_1 + \varepsilon\mathbf{v}_2$, với các vectơ riêng đơn vị. Hai vectơ này vuông góc với nhau, nên
$$ \rho = \frac{\lambda_1 + \varepsilon^2\lambda_2}{1 + \varepsilon^2} = \lambda_1 - \varepsilon^2(\lambda_1 - \lambda_2) + \dots . $$ {#eq:lin-rayleigh}
Sai số của $\rho$ tỉ lệ với $\varepsilon^2$, bình phương sai số của vectơ. Vậy với một ma trận đối xứng, ước lượng có thêm chữ số đúng nhanh gấp đôi: sau mỗi bước, sai số được nhân với $(\lambda_2/\lambda_1)^2$.

::: example ex:lin-power (Phương pháp lũy thừa làm bằng tay)
Ba vật nặng bằng nhau giữa hai bức tường, nối với nhau bằng bốn lò xo giống nhau, có ma trận dưới đây, theo đơn vị $k/m$. Tập F3 yêu cầu tìm các giá trị riêng của nó ở @exr:eig-three-masses. Đó là $2 - \sqrt{2}$, 2 và $2 + \sqrt{2} = 3{,}4142$. Hãy tìm giá trị lớn nhất bằng phương pháp lũy thừa, bắt đầu từ $\mathbf{x}_0 = (1, 0, 0)$.
$$ \mathsf{A} = \begin{pmatrix} 2 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 2 \end{pmatrix} . $$

*Ước lượng.* Tỉ số $\lambda_2/\lambda_1$ là $2/3{,}4142 = 0{,}586$, và bình phương của nó là 0,343. Vậy sau mỗi bước, sai số của ước lượng chỉ còn khoảng 1/3.

*Các bước.* Bỏ qua việc chuẩn hóa: nó không làm đổi hướng nào, và thương Rayleigh không phụ thuộc vào độ dài. Khi đó $\mathbf{x}_1 = \mathsf{A}\mathbf{x}_0 = (2, -1, 0)$, và $\mathbf{x}_2 = \mathsf{A}\mathbf{x}_1 = (5, -4, 1)$. Thương của $\mathbf{x}_1$ là $\mathbf{x}_1 \cdot \mathbf{x}_2/\mathbf{x}_1 \cdot \mathbf{x}_1 = (10 + 4)/5 = 2{,}8$. `Example_threeMasses` làm tiếp:

```go file=examples/F5/linsolve/eigen_test.go region=threemasses
// Three equal masses between two walls, joined by four equal springs: the matrix of -k/m times the second
// difference. The power method from (1, 0, 0), step by step, against the largest eigenvalue 2 + √2.
func Example_threeMasses() {
    a := [][]float64{{2, -1, 0}, {-1, 2, -1}, {0, -1, 2}}
    x := []float64{1, 0, 0}
    for k := 0; k <= 5; k++ {
        y := MatVec(a, x)
        fmt.Printf("x%d = (%4.0f, %4.0f, %4.0f)   Rayleigh quotient %.4f\n", k, x[0], x[1], x[2], dot(x, y)/dot(x, x))
        x = y
    }
    fmt.Printf("2 + sqrt 2 = %.4f\n", 2+math.Sqrt2)
    // Output:
    // x0 = (   1,    0,    0)   Rayleigh quotient 2.0000
    // x1 = (   2,   -1,    0)   Rayleigh quotient 2.8000
    // x2 = (   5,   -4,    1)   Rayleigh quotient 3.1429
    // x3 = (  14,  -14,    6)   Rayleigh quotient 3.3084
    // x4 = (  42,  -48,   26)   Rayleigh quotient 3.3761
    // x5 = ( 132, -164,  100)   Rayleigh quotient 3.4009
    // 2 + sqrt 2 = 3.4142
}
```

*Kiểm tra.* Sai số là $3{,}4142 - 3{,}3761 = 0{,}0381$ ở bước 4 và $3{,}4142 - 3{,}4009 = 0{,}0133$ ở bước 5. Tỉ số của chúng là 0,35, gần với 0,343 đã dự đoán. Vectơ tiến tới $(1, -\sqrt{2}, 1)$, mode nhanh nhất: vật ở giữa chuyển động ngược chiều với hai vật ở ngoài.
:::

Hàm `Power` dừng khi hai ước lượng liên tiếp trùng nhau trong một dung sai tương đối:

```go file=examples/F5/linsolve/lsqeig.go region=power
// Power applies the symmetric matrix A to x again and again, and scales x to length 1 after each step. Its
// estimate of the eigenvalue of largest size is the Rayleigh quotient xᵀ A x. It stops when two estimates in a
// row agree to tol in relative size, or after max steps, and returns the estimate, x and the number of steps.
func Power(a [][]float64, x []float64, tol float64, max int) (float64, []float64, int) {
    x = unit(x)
    lam := math.Inf(1)
    for k := 1; k <= max; k++ {
        y := MatVec(a, x)
        est := dot(x, y)
        x = unit(y)
        if math.Abs(est-lam) <= tol*math.Abs(est) {
            return est, x, k
        }
        lam = est
    }
    return lam, x, max
}

// InverseIter does the same with (A - shift I)⁻¹, from one LU factoring and one solve per step. It finds the
// eigenvalue of A nearest to the shift, and its vector.
func InverseIter(a [][]float64, shift float64, x []float64, tol float64, max int) (float64, []float64, int, error) {
    s := clone(a)
    for i := range s {
        s[i][i] -= shift
    }
    f, err := Factor(s)
    if err != nil {
        return 0, nil, 0, err
    }
    x = unit(x)
    lam := math.Inf(1)
    for k := 1; k <= max; k++ {
        x = unit(f.Solve(x))
        est := dot(x, MatVec(a, x))
        if math.Abs(est-lam) <= tol*math.Abs(est) {
            return est, x, k, nil
        }
        lam = est
    }
    return lam, x, max, nil
}

func dot(x, y []float64) float64 {
    s := 0.0
    for i := range x {
        s += x[i] * y[i]
    }
    return s
}

func unit(x []float64) []float64 {
    n := math.Sqrt(dot(x, x))
    y := make([]float64, len(x))
    for i := range x {
        y[i] = x[i] / n
    }
    return y
}
```

## Mode định xứ, và một phép kiểm tra đánh lừa

`Example_localMode` chạy `Power` trên chuỗi với từng đồng vị của cacbon, rồi trên chuỗi tinh khiết:

```go file=examples/F5/linsolve/eigen_test.go region=localmode
// A chain of 101 atoms, all silicon but the one in the middle, which is carbon. The power method finds the highest
// mode, which lies above the band of the pure chain. The top of the band, 4 k/M, is set to 520.2 per cm, the
// highest vibration of pure silicon (Parker, Feldman and Ashkin, 1967). The measured lines are those of Newman
// and Willis (1965).
func Example_localMode() {
    const mSi, top = 28.0855, 520.2
    start := make([]float64, 101)
    for i := range start {
        start[i] = 1 / float64(1+i%7) // any start with some of the highest mode in it
    }
    for _, c := range []struct {
        name    string
        m, meas float64
    }{{"12C", 12.0000, 607}, {"13C", 13.0034, 586}, {"14C", 14.0032, 572}} {
        mu := c.m / mSi
        lam, _, steps := Power(chain(101, mu), start, 1e-14, 10000)
        exact := 4 / (mu * (2 - mu)) // the local mode of an endless chain
        fmt.Printf("%s: lambda = %.12f in %3d steps, endless chain %.12f, %.0f per cm, measured %.0f\n",
            c.name, lam, steps, exact, top*math.Sqrt(lam/4), c.meas)
    }
    lam, _, steps := Power(chain(101, 1), start, 1e-14, 100000)
    fmt.Printf("pure chain: lambda = %.12f in %d steps, exact %.12f\n", lam, steps, 2+2*math.Cos(math.Pi/102))
    // Output:
    // 12C: lambda = 5.952588125316 in  47 steps, endless chain 5.952588125316, 635 per cm, measured 607
    // 13C: lambda = 5.620946934413 in  51 steps, endless chain 5.620946934413, 617 per cm, measured 586
    // 14C: lambda = 5.343380191793 in  57 steps, endless chain 5.343380191793, 601 per cm, measured 572
    // pure chain: lambda = 3.999051439396 in 13839 steps, exact 3.999051439427
}
```

Với cacbon, sau 47 bước phương pháp trùng với @eq:lin-local đến cả 12 chữ số được in ra. Hai bức tường cách 50 nguyên tử không làm thay đổi gì, vì $0{,}27^{50}$ nhỏ hơn rất nhiều so với sai số làm tròn. Ba đồng vị cho 635, 617 và 601 sóng trên mỗi xentimét, so với 607, 586 và 572 đo được [@newman1965]. Với mỗi đồng vị, mô hình cao hơn khoảng 5 phần trăm. Tỉ số của nó giữa cacbon-12 và cacbon-13 là $635/617 = 1{,}029$, còn tỉ số đo được là $607/586 = 1{,}036$. Một nguyên tử cacbon gắn vào các lò xo có đầu kia giữ cố định sẽ cho $\sqrt{13{,}0034/12} = 1{,}041$. Các nguyên tử lân cận thật có dịch chuyển một chút, nên độ dịch tần số bé hơn giá trị đó, nhưng không bé như trong chuỗi.

Chuỗi tinh khiết là lời cảnh báo. Phương pháp chạy 13 839 bước, và dừng với chữ số thứ mười một sai: $3{,}999051439396$ thay vì $3{,}999051439427$ theo @eq:lin-band. Cả hai hiện tượng đều đến từ tỉ số của hai giá trị riêng lớn nhất. Với cacbon, tỉ số ấy là $3{,}996/5{,}953 = 0{,}671$, và sau mỗi bước sai số được nhân với $0{,}671^2 = 0{,}45$. Trong chuỗi tinh khiết, tỉ số là 0,9993, và sau mỗi bước sai số được nhân với $0{,}9986$.

Bây giờ hãy xem phép kiểm tra. Gọi sai số sau bước $k$ là $e_k$, với $e_{k+1} = r e_k$ và $r = 0{,}9986$. Độ thay đổi của ước lượng trong bước ấy là $e_k - e_{k+1} = (1 - r)e_k$, chỉ bằng 0,14 phần trăm sai số. Phép kiểm tra dừng khi độ thay đổi xuống dưới $10^{-14}$ lần ước lượng, khoảng $4 \times 10^{-14}$. Lúc đó sai số lớn gấp khoảng $1/(1 - r) = 700$ lần, tức $3{,}0 \times 10^{-11}$. @fig:lin-power (a) vẽ hai đường cong này. Độ thay đổi nhỏ sau mỗi bước chỉ có nghĩa là sai số nhỏ khi phương pháp hội tụ nhanh.

Một phép kiểm tra an toàn hơn hỏi xem vectơ thỏa mãn phương trình của nó tốt đến đâu. Với một ma trận đối xứng và một vectơ đơn vị $\mathbf{x}$, có một giá trị riêng cách $\rho$ không quá $\lVert\mathsf{A}\mathbf{x} - \rho\mathbf{x}\rVert$ [@golub2013]. Cận này không phụ thuộc vào việc các bước hội tụ nhanh hay chậm.

::: figure fig:lin-power {fig=f5-08-power width=1}
Phương pháp lũy thừa trên một chuỗi 101 nguyên tử. (a) Sai số của ước lượng theo số bước, cả hai trục theo thang lôgarit. Màu nhấn: chuỗi có một nguyên tử cacbon ở giữa, so với @eq:lin-local; phương pháp dừng sau 47 bước. Màu đen: chuỗi tinh khiết, so với @eq:lin-band. Đường nét đứt là độ thay đổi của ước lượng sau mỗi bước, đại lượng mà phương pháp kiểm tra. Nó chạm dung sai (đường chấm) sau 13 839 bước, khi sai số vẫn còn $3{,}0 \times 10^{-11}$. (b) Mode định xứ của cacbon-12, lấy từ vectơ của phương pháp lũy thừa. Hình vẽ độ dịch chuyển của 21 nguyên tử quanh nguyên tử cacbon, chuẩn về 1 tại nguyên tử cacbon. Chúng đổi dấu từ nguyên tử này sang nguyên tử kế tiếp và được nhân với $z = 0{,}2717$, theo đường bao nét đứt của @eq:lin-local-shape.
:::

## Phép lặp nghịch đảo

Phương pháp lũy thừa chỉ tìm được giá trị riêng có độ lớn lớn nhất. Để tìm giá trị gần một số $s$ nhất, ta áp dụng nó cho $(\mathsf{A} - s\mathsf{I})^{-1}$. Ma trận này có cùng các vectơ riêng, với các giá trị riêng $1/(\lambda_j - s)$. Giá trị lớn nhất trong số đó thuộc về $\lambda_j$ gần $s$ nhất. Đó là *phép lặp nghịch đảo*.

Không có ma trận nghịch đảo nào được lập ra. Như ở @sec:lin-lu, chương trình phân tích $\mathsf{A} - s\mathsf{I}$ một lần, và mỗi bước gồm một phép thế xuôi và một phép thế ngược:

```go file=examples/F5/linsolve/eigen_test.go region=inverse
// Inverse iteration on the chain with carbon: one LU factoring of A - shift I, then one solve per step. A shift
// of 0 finds the lowest mode, a shift of 6 the local mode.
func Example_inverseIter() {
    a := chain(101, 12/28.0855)
    start := make([]float64, 101)
    for i := range start {
        start[i] = 1 / float64(1+i%7)
    }
    for _, shift := range []float64{0, 6} {
        lam, _, steps, err := InverseIter(a, shift, start, 1e-14, 1000)
        if err != nil {
            fmt.Println(err)
            return
        }
        fmt.Printf("shift %g: lambda = %.12f in %d steps\n", shift, lam, steps)
    }
    // Output:
    // shift 0: lambda = 0.000959303089 in 9 steps
    // shift 6: lambda = 5.952588125316 in 7 steps
}
```

Độ dịch 0 tìm ra mode chậm nhất, $\lambda = 0{,}000959$, sau 9 bước. Độ dịch 6 tìm ra mode định xứ sau 7 bước. Tốc độ bây giờ phụ thuộc vào tỉ số $\lvert\lambda_1 - s\rvert/\lvert\lambda_2 - s\rvert$, trong đó $\lambda_1$ là giá trị riêng gần $s$ nhất và $\lambda_2$ là giá trị kế tiếp. Với độ dịch 6, tỉ số ấy là $0{,}047/2{,}004 = 0{,}024$. Một phỏng đoán tốt về giá trị riêng làm phương pháp chạy nhanh, và @eq:lin-local cho một phỏng đoán rất sát.

## Tất cả các mode: các phép quay Jacobi

Đôi khi ta cần mọi mode, chẳng hạn để cộng nhiệt lượng chứa trong tất cả các dao động. Năm 1846, Jacobi tìm ra một cách [@jacobi1846]. Một phép quay trong mặt phẳng của hai trục $p$ và $q$ chỉ thay đổi các hàng và các cột $p$ và $q$ của $\mathsf{A}$. Chọn góc quay sao cho $A_{pq}$ mới bằng không. Tổng bình phương của mọi phần tử giữ nguyên, và đường chéo nhận thêm lượng $2A_{pq}^2$ mà phần ngoài đường chéo mất đi. Một *lượt quét* làm việc này một lần cho mỗi cặp $p < q$. Một số 0 tạo ra sớm sẽ bị các phép quay sau làm hỏng, nhưng phần ngoài đường chéo giảm sau mỗi lượt quét, và gần cuối nó giảm theo bậc hai. Tập F3 đã dùng phương pháp này trong các chương trình của nó. Dưới đây là một phiên bản giữ cả các vectơ riêng:

```go file=examples/F5/linsolve/lsqeig.go region=jacobi
// Jacobi makes the symmetric A diagonal by plane rotations. A sweep visits every entry above the diagonal once and
// turns the plane of its row and column by the angle that sets it to zero. Jacobi stops after the first sweep that
// leaves the entries off the diagonal below tol times the size of A, in the root of the sum of squares. It returns
// the diagonal, the eigenvectors as the columns of v, and the number of sweeps.
func Jacobi(a [][]float64, tol float64) ([]float64, [][]float64, int) {
    n := len(a)
    b, v := clone(a), make([][]float64, n)
    size := 0.0
    for i := range v {
        v[i] = make([]float64, n)
        v[i][i] = 1
        for j := range b[i] {
            size += b[i][j] * b[i][j]
        }
    }
    size = math.Sqrt(size)
    sweeps := 0
    for ; sweeps < 100; sweeps++ {
        off := 0.0
        for p := 0; p < n; p++ {
            for q := p + 1; q < n; q++ {
                off += 2 * b[p][q] * b[p][q]
            }
        }
        if math.Sqrt(off) <= tol*size {
            break
        }
        for p := 0; p < n; p++ {
            for q := p + 1; q < n; q++ {
                if b[p][q] == 0 {
                    continue
                }
                // tan t solves t² + 2θ t - 1 = 0 with θ = (b_qq - b_pp)/(2 b_pq); the smaller root keeps |angle| <= 45°
                th := (b[q][q] - b[p][p]) / (2 * b[p][q])
                t := math.Copysign(1, th) / (math.Abs(th) + math.Sqrt(th*th+1))
                c := 1 / math.Sqrt(t*t+1)
                s := t * c
                for k := 0; k < n; k++ { // columns p and q
                    bp, bq := b[k][p], b[k][q]
                    b[k][p], b[k][q] = c*bp-s*bq, s*bp+c*bq
                }
                for k := 0; k < n; k++ { // rows p and q
                    bp, bq := b[p][k], b[q][k]
                    b[p][k], b[q][k] = c*bp-s*bq, s*bp+c*bq
                }
                b[p][q], b[q][p] = 0, 0
                for k := 0; k < n; k++ {
                    vp, vq := v[k][p], v[k][q]
                    v[k][p], v[k][q] = c*vp-s*vq, s*vp+c*vq
                }
            }
        }
    }
    d := make([]float64, n)
    for i := range d {
        d[i] = b[i][i]
    }
    return d, v, sweeps
}
```

Tang $t$ của góc quay là nghiệm của một phương trình bậc hai. Lấy nghiệm có độ lớn nhỏ hơn thì góc quay không vượt quá $45^\circ$, nhờ đó mỗi phép quay đều nhỏ và phương pháp ổn định. `Example_jacobiChain` kiểm tra kết quả với nghiệm đúng của chuỗi tinh khiết, rồi tìm cả 101 mode khi có cacbon:

```go file=examples/F5/linsolve/eigen_test.go region=jacobi
// All 101 modes of the chain with carbon, by Jacobi rotations: the sweeps and the check against the
// pure chain, whose eigenvalues 2 - 2 cos(j pi/102) are known exactly.
func Example_jacobiChain() {
    for _, mu := range []float64{1, 12.0 / 28.0855} {
        d, _, sweeps := Jacobi(chain(101, mu), 1e-15)
        sort.Float64s(d)
        if mu == 1 {
            worst := 0.0
            for j := range d {
                worst = math.Max(worst, math.Abs(d[j]-(2-2*math.Cos(float64(j+1)*math.Pi/102))))
            }
            fmt.Printf("pure chain: %d sweeps, largest error of an eigenvalue %.0e\n", sweeps, worst)
        } else {
            fmt.Printf("with carbon: %d sweeps, top two %.6f and %.6f\n", sweeps, d[100], d[99])
        }
    }
    // Output:
    // pure chain: 11 sweeps, largest error of an eigenvalue 1e-13
    // with carbon: 10 sweeps, top two 5.952588 and 3.996207
}
```

Cả 101 giá trị riêng của chuỗi tinh khiết trùng với @eq:lin-band đến $10^{-13}$, sau 11 lượt quét. Khi có cacbon, giá trị riêng lớn nhất lại là mode định xứ, 5,952588. Giá trị kế tiếp là 3,996207, đúng bằng $\lambda_{100}$ của chuỗi tinh khiết. Đó không phải là tình cờ. Mode $j$ của @eq:lin-band có một nút ở nguyên tử chính giữa khi $j$ chẵn. Ở đó nguyên tử cacbon đứng yên, nên khối lượng của nó không có vai trò gì. Một nửa số mode của chuỗi hoàn toàn không cảm nhận được nguyên tử cacbon.

Cái giá phải trả là lớn. Một phép quay thay đổi hai hàng, hai cột và hai cột của $\mathsf{V}$, khoảng $18N$ phép tính, và một lượt quét có $N(N - 1)/2$ phép quay. Vậy một lượt quét tốn khoảng $9N^3$ phép tính, và 10 lượt quét tốn gấp khoảng 140 lần một lần phân tích LU. Các chương trình thư viện đưa ma trận về dạng ba đường chéo trước, rồi dùng thuật toán QR, tổng cộng khoảng $9N^3$ phép tính, tính cả các vectơ riêng [@golub2013]. Phương pháp Jacobi vẫn là phương pháp dễ viết và dễ kiểm tra nhất. Như chuỗi tinh khiết đã cho thấy, các giá trị riêng của nó đúng đến mức sai số làm tròn.

::: check chk:lin-eigen
1. Hai giá trị riêng lớn nhất của một ma trận đối xứng là 10 và 9. Phương pháp lũy thừa cần khoảng bao nhiêu bước để có thêm một chữ số đúng của giá trị riêng?
2. Một nguyên tử nặng hơn, $\mu > 1$, thay cho một nguyên tử của chuỗi. Vì sao không có mode nào nằm trên dải?
3. Phép lặp nghịch đảo với độ dịch 4,5 chạy trên chuỗi có cacbon. Nó tìm ra mode nào, và nhanh cỡ nào?
:::
