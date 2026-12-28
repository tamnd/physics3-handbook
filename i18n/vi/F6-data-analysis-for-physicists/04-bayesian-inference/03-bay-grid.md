---
title: Hậu nghiệm trên lưới
source: content/F6-data-analysis-for-physicists/04-bayesian-inference/03-bay-grid.md
source_hash: "9711d087"
translator: agent:m1ch08
reviewed_by: ""
---

Các hậu nghiệm từ đầu chương đến giờ đều có công thức. Phần lớn hậu nghiệm thì không. Một lưới tính được mọi hậu nghiệm của một hoặc hai tham số. Tính tiên nghiệm nhân hàm hợp lí tại nhiều điểm, rồi chỉnh các giá trị sao cho tổng của chúng bằng 1.

## Một tham số

Chia miền của $\theta$ thành $n$ ô bằng nhau có độ rộng $h$, với các trung điểm $\theta_i$. Trên lưới, tích phân của bằng chứng trở thành một tổng, và @eq:bay-theorem trở thành
$$ p_i = \frac{L(\theta_i)\, p(\theta_i)}{\sum_{j=1}^{n} L(\theta_j)\, p(\theta_j)\, h} . $$ {#eq:bay-grid}
Hàm `Posterior` tính biểu thức này. Nó nhận logarit của tiên nghiệm nhân hàm hợp lí, sai khác một hằng số, dưới dạng một hàm Go:

```go file=examples/F6/posterior/posterior.go region=grid1
// Grid holds a posterior density on the midpoints X of n equal cells of width DX.
type Grid struct {
    X, P []float64
    DX   float64
}

// Posterior evaluates logPost, the log of likelihood times prior up to a constant,
// at the midpoints of n cells from lo to hi, and normalises it so that the sum
// of P times DX is 1. The sum is the evidence of Bayes' theorem, on the grid.
func Posterior(logPost func(float64) float64, lo, hi float64, n int) Grid {
    g := Grid{X: make([]float64, n), P: make([]float64, n), DX: (hi - lo) / float64(n)}
    top := math.Inf(-1)
    for i := range g.X {
        g.X[i] = lo + (float64(i)+0.5)*g.DX
        g.P[i] = logPost(g.X[i])
        top = math.Max(top, g.P[i])
    }
    sum := 0.0
    for i := range g.P {
        g.P[i] = math.Exp(g.P[i] - top) // subtract the top: no overflow
        sum += g.P[i] * g.DX
    }
    for i := range g.P {
        g.P[i] /= sum
    }
    return g
}
```

Chương trình làm việc với logarit vì hàm hợp lí của nhiều số đọc là cực nhỏ. Với cả 1829 siêu tân tinh của DES-SN5YR, $\ln L$ bằng $-871$ tại điểm tốt nhất tìm được ở dưới. Một số độ chính xác kép nhỏ hơn khoảng $e^{-745}$ thì bằng không, nên bản thân $L$ sẽ bằng không ở mọi ô. Trừ đi logarit lớn nhất trước làm cho ô cao nhất bằng 1, và hình dạng được giữ lại. Trung bình, độ lệch chuẩn và các phân vị của hậu nghiệm khi đó là những tổng trên các ô. Phương thức `Quantile` giả định rằng xác suất tăng tuyến tính trong mỗi ô.

Ba tiên nghiệm của @sec:bay-priors và hậu nghiệm Poisson chỉ cần vài dòng. `PoissonPost` cộng logarit của tiên nghiệm vào logarit của hàm hợp lí lấy từ gói của Chương 2:

```go file=examples/F6/posterior/posterior.go region=priors
// The log of three priors of a Poisson mean, each up to a constant.
func FlatPrior(mu float64) float64     { return 0 }                   // flat in mu
func JeffreysPrior(mu float64) float64 { return -0.5 * math.Log(mu) } // flat in the square root of mu
func LogPrior(mu float64) float64      { return -math.Log(mu) }       // flat in ln mu

// PoissonPost returns the log of the posterior of a Poisson mean, up to a constant, for k counts and
// the log prior logPrior: the likelihood of Chapter 2 times the prior.
func PoissonPost(k int, logPrior func(float64) float64) func(float64) float64 {
    return func(mu float64) float64 { return likelihood.LogPoisson(k, mu) + logPrior(mu) }
}
```

Các phép kiểm thử so lưới với công thức. Với 12 số đếm và tiên nghiệm phẳng, 4000 ô từ 0 đến 40 cho trung bình 13 và độ lệch chuẩn $\sqrt{13}$ sai không quá $10^{-4}$. Với 3 và 300 số đếm, 8000 ô cho các trung bình trong bảng của @sec:bay-priors sai không quá $10^{-3}$. Một hậu nghiệm trơn chỉ cần ít ô: 20 ô từ 0 đến 40 đã cho trung bình 13 sai không quá $10^{-5}$ (@exr:bay-cells).

## Hai tham số: các siêu tân tinh

Quá $z = 0.1$, định luật Hubble cần một số hạng hiệu chỉnh, và các siêu tân tinh đo được nó. Khai triển khoảng cách độ sáng theo lũy thừa của $z$:
$$ d_L = \frac{cz}{H_0} \left[ 1 + \frac{1 - q_0}{2}\, z - \frac{1 - q_0 - 3q_0^2 + j_0}{6}\, z^2 \right] . $$ {#eq:bay-dl}
Ở đây $q_0$ là độ giảm tốc của sự giãn nở hiện nay; một $q_0$ âm nghĩa là sự giãn nở đang nhanh dần. Số hạng tiếp theo chứa độ giật $j_0$, mà chương trình cố định bằng 1, giá trị của nó trong mô hình chuẩn của vũ trụ học. Phép kiểm thử `TestMu70` so chuỗi này với khoảng cách chính xác của mô hình ấy. Tới $z = 0.5$, nó sai không quá 0,007 cấp sao, tức 0,3 phần trăm về khoảng cách. Vì thế lưới dùng 955 siêu tân tinh dưới $z = 0.5$: 761 của DES và 194 siêu tân tinh ở gần.

Với mỗi siêu tân tinh, DES công bố môđun khoảng cách $y_i = m_i - M_{70}$, trong đó $m_i$ là cấp sao cực đại đã hiệu chỉnh. Bản công bố ghi rằng các môđun này giả định $H_0 = 70$, và hiệu của hai cột trong tệp dữ liệu cho $M_{70} = -19.3232$. Viết @eq:bay-modulus với @eq:bay-dl và tách $H_0$ ra:
$$ y_i = 5 \log_{10} d_L(z_i;\, 70,\, q_0) + 25 + \Delta , \qquad \Delta = M - M_{70} - 5 \log_{10} \frac{H_0}{70} . $$ {#eq:bay-offset}
Ở đây $d_L(z;\, 70,\, q_0)$ là @eq:bay-dl với $H_0 = 70$, tính bằng megaparsec. Độ dời $\Delta$ gói $M$ và $H_0$ lại với nhau, và các siêu tân tinh chỉ xác định được $\Delta$, như phần mở đầu của chương đã thấy.

Mỗi $y_i$ có độ bất định $u_i$ do DES công bố. Nó gồm sai số đo, độ tản mát của các siêu tân tinh quanh ngọn nến chuẩn, và khả năng vật thể không phải loại Ia. Coi mỗi $y_i$ là Gauss quanh mô hình, với tiên nghiệm phẳng theo $\Delta$ và theo $q_0$. Khi đó logarit của hậu nghiệm là $-\chi^2/2$, như trong @eq:lik-chi2:

```go file=examples/F6/posterior/posterior.go region=model
// C is the speed of light in km/s. M70 is the absolute magnitude that DES-SN5YR subtracts
// from each corrected peak magnitude: mB_corr - MU in its metadata file, the same for every
// supernova. The release says that its moduli assume H0 = 70 km/s/Mpc.
const (
    C   = 299792.458
    M70 = -19.3232
)

// Mu70 returns the distance modulus at the redshift z for H0 = 70 km/s/Mpc, from the
// expansion of the luminosity distance to z^3 with the deceleration q0 and the jerk 1.
func Mu70(z, q0 float64) float64 {
    dl := C * z / 70 * (1 + (1-q0)*z/2 - (1-q0-3*q0*q0+1)*z*z/6) // Mpc
    return 5*math.Log10(dl) + 25
}

// LogLikeSN returns ln L(delta, q0) up to a constant: each modulus is Gaussian about
// Mu70(z, q0) + delta with its own uncertainty.
func LogLikeSN(sn []SN) func(delta, q0 float64) float64 {
    return func(delta, q0 float64) float64 {
        s := 0.0
        for _, p := range sn {
            r := (p.Mu - Mu70(p.Z, q0) - delta) / p.U
            s += r * r
        }
        return -s / 2
    }
}
```

`Posterior2` làm cho hai tham số điều mà `Posterior` làm cho một, với một ô cho mỗi cặp giá trị:

```go file=examples/F6/posterior/posterior.go region=grid2
// Grid2 holds a posterior density on a grid of nx by ny cells: P[i][j] at X[i], Y[j].
type Grid2 struct {
    X, Y   []float64
    P      [][]float64
    DX, DY float64
}

// Posterior2 is Posterior for two parameters.
func Posterior2(logPost func(x, y float64) float64, xlo, xhi float64, nx int,
    ylo, yhi float64, ny int) Grid2 {
    g := Grid2{DX: (xhi - xlo) / float64(nx), DY: (yhi - ylo) / float64(ny)}
    for i := 0; i < nx; i++ {
        g.X = append(g.X, xlo+(float64(i)+0.5)*g.DX)
    }
    for j := 0; j < ny; j++ {
        g.Y = append(g.Y, ylo+(float64(j)+0.5)*g.DY)
    }
    top, sum := math.Inf(-1), 0.0
    g.P = make([][]float64, nx)
    for i, x := range g.X {
        g.P[i] = make([]float64, ny)
        for j, y := range g.Y {
            g.P[i][j] = logPost(x, y)
            top = math.Max(top, g.P[i][j])
        }
    }
    for i := range g.P {
        for j := range g.P[i] {
            g.P[i][j] = math.Exp(g.P[i][j] - top)
            sum += g.P[i][j] * g.DX * g.DY
        }
    }
    for i := range g.P {
        for j := range g.P[i] {
            g.P[i][j] /= sum
        }
    }
    return g
}
```

Phép kiểm thử `TestSimulated` trước hết thay mỗi môđun bằng một môđun mô phỏng, với $\Delta = 0.03$ và $q_0 = -0.45$. Mỗi siêu tân tinh mô phỏng giữ dịch chuyển đỏ và độ bất định của siêu tân tinh thật. Lưới tìm lại cả hai giá trị trong phạm vi ba độ lệch chuẩn. Sau đó `TestDES` chạy trên các môđun thật:

| Đại lượng | Giá trị |
| --- | --- |
| Số siêu tân tinh dưới $z = 0.5$ | 955 |
| Lưới | 128 nhân 120 ô, $0 < \Delta < 0.064$, $-0.6 < q_0 < -0.3$ |
| $\Delta$, trung bình và độ lệch chuẩn | $0.0317 \pm 0.0082$ |
| $q_0$, trung bình và độ lệch chuẩn | $-0.449 \pm 0.027$ |
| Hệ số tương quan của $\Delta$ và $q_0$ | 0,835 |
| $\chi^2$ tại mốt | 854,3 với 953 bậc tự do |

@fig:bay-grid2 vẽ hậu nghiệm. Độ giảm tốc nằm dưới số không hơn 16 độ lệch chuẩn: sự giãn nở đang nhanh dần. Đó là phát hiện năm 1998 từ các siêu tân tinh [@riess1998; @perlmutter1999]. Ở đây nó đứng vững khi chỉ dùng độ bất định thống kê, và với độ giật cố định. Giá trị của $\chi^2$ bằng 0,90 lần số bậc tự do. Như vậy là thấp khoảng hai độ lệch chuẩn của nó, $\sqrt{2/953} = 0.046$, nên các $u_i$ được công bố, nếu có lệch, thì hơi rộng rãi.

::: figure fig:bay-grid2 {fig=f6-04-grid2 width=1}
Hậu nghiệm của độ dời $\Delta$ của các môđun và độ giảm tốc $q_0$, từ 955 siêu tân tinh của DES-SN5YR dưới $z = 0.5$, trên lưới 128 nhân 120 ô với tiên nghiệm phẳng. Hai đường cong kín bao 68 phần trăm (trong) và 95 phần trăm (ngoài) của hậu nghiệm; dấu chấm là mốt. Các đường cong phía trên và bên phải là hậu nghiệm của riêng $\Delta$ và của riêng $q_0$, tức tổng của lưới theo tham số kia: $\Delta = 0.032 \pm 0.008$ và $q_0 = -0.449 \pm 0.027$.
:::

Hai tham số tương quan với hệ số 0,835, và các hình bầu dục nằm nghiêng. Một $\Delta$ lớn hơn nâng mọi môđun lên cùng một lượng. Một $q_0$ lớn hơn hạ các môđun ở xa và để các môđun ở gần gần như yên chỗ. Các siêu tân tinh ở xa xác định tổng của hai hiệu ứng, nên một $\Delta$ lớn hơn đi cùng một $q_0$ lớn hơn.

Các siêu tân tinh ở gần hầu như không thấy $q_0$. Thay đổi $q_0$ một đơn vị chỉ dời môđun tại $z = 0.1$ đi 0,11 cấp sao, cỡ độ tản mát của một siêu tân tinh. Nếu chỉ dùng 197 siêu tân tinh dưới $z = 0.1$, hậu nghiệm của $q_0$ vẫn chạm tới các mép của một lưới từ $-1.5$ đến $0.5$. `TestDES` kiểm tra điều đó. Siêu tân tinh ở gần đo $\Delta$, còn siêu tân tinh ở xa đo $q_0$.

## Cái giá khi có nhiều chiều

Lưới của @fig:bay-grid2 có $128 \times 120 = 15\,360$ ô. Mỗi ô cần một tổng 955 số hạng, tất cả khoảng 15 triệu số hạng, và phép kiểm thử chạy chưa tới hai giây. Với 100 ô dọc mỗi trục, $d$ tham số cần $100^d$ ô. Con số ấy là $10^4$ cho hai tham số, và $10^{12}$ cho sáu tham số của mô hình chuẩn của vũ trụ học. Với 20 tham số, nó là $10^{40}$, nhiều hơn mọi máy tính sẽ từng tính được.

Phần lớn các ô ấy là phí phạm. Trong lưới của @fig:bay-grid2, ô trống nhất chỉ chứa $10^{-62}$ lần mật độ của ô đầy nhất. Khi số chiều tăng, tỉ lệ các ô còn chứa chút xác suất nào càng thu nhỏ. Chương 5 không lấp đầy một lưới. Nó đi qua không gian tham số bằng một chuỗi Markov ghé mỗi vùng thường xuyên đúng như hậu nghiệm đòi hỏi.

## Khi nào nó thất bại

@fig:bay-grid1 vẽ một lưới thất bại ngay với một tham số. Hậu nghiệm Jeffreys cho 0 số đếm, $\mu^{-1/2} e^{-\mu}/\sqrt{\pi}$, vô hạn tại $\mu = 0$. Ô đầu tiên trong 20 ô, từ 0 đến 0,2, chứa 0,47 xác suất dưới đường cong. Giá trị tại trung điểm của nó, nhân độ rộng, chỉ cho 0,32. Phép chuẩn hoá rải phần thiếu ra mọi ô, và mọi cột đều cao quá 19 phần trăm. Trên lưới từ 0 đến 20, điểm 95 phần trăm bò xuống chậm chạp: 2,07 với 100 ô, 1,96 với 1000, 1,93 với 10 000. Giá trị chính xác là 1,9207.

::: figure fig:bay-grid1 {fig=f6-04-grid1 width=1}
Một lưới đối đầu với một mật độ vô hạn: hậu nghiệm Jeffreys cho 0 số đếm. (a) Mật độ $\mu^{-1/2} e^{-\mu}/\sqrt{\pi}$ (đường cong) và lưới 20 ô rộng 0,2 của nó (các cột), chỉnh cho tổng bằng 1. Ô đầu tiên bỏ sót một phần đáng kể diện tích gần $\mu = 0$, nên mọi cột đều cao hơn đường cong 19 phần trăm. (b) Điểm 95 phần trăm theo số ô trên $[0, 20]$. Trên lưới theo $\mu$ (chấm), nó giảm chậm về giá trị chính xác 1,9207 (đường nét đứt); trên lưới theo $s = \sqrt{\mu}$ (dấu nhân), nó đúng ngay từ 100 ô.
:::

Cách chữa là đổi biến. Theo $s = \sqrt{\mu}$, @eq:prb-density-change cho mật độ $2e^{-s^2}/\sqrt{\pi}$, trơn và hữu hạn ở mọi nơi. Một lưới 100 ô theo $s$ tìm điểm 95 phần trăm sai không quá 0,001. Lưới cũng thất bại khi miền của nó cắt mất một phần hậu nghiệm. Phương thức `Edge` trả về mật độ lớn nhất trên biên của lưới, tính theo tỉ lệ so với đỉnh. Với lưới của @fig:bay-grid2, nó nhỏ hơn $10^{-3}$, và phép kiểm thử có kiểm tra điều đó.

::: check chk:bay-grid
1. Một lưới có 50 ô từ 0 đến 10. Các giá trị của $L(\theta)\,p(\theta)$ tại các trung điểm, với một tiên nghiệm đã chuẩn hoá, cộng lại bằng 4,0. Bằng chứng trên lưới này là bao nhiêu?
2. Một hậu nghiệm của năm tham số được tính trên 100 ô dọc mỗi trục, mỗi ô mất một micrô giây. Phép tính mất bao lâu?
3. Vì sao `Posterior` trừ đi logarit lớn nhất trước khi lấy hàm mũ?
:::
