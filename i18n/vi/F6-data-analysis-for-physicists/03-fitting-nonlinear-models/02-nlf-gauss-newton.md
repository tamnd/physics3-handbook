---
title: Gauss-Newton và Levenberg-Marquardt
source: content/F6-data-analysis-for-physicists/03-fitting-nonlinear-models/02-nlf-gauss-newton.md
source_hash: "e580635c"
translator: agent:m1ch08
reviewed_by: ""
---

Không công thức nào cho ra thời gian tắt dần tốt nhất của sự tắt dần mô phỏng. Nhưng một phỏng đoán có thể được làm tốt hơn, rồi phỏng đoán tốt hơn ấy lại tốt hơn nữa. Làm sao bước một bước như vậy, và khi nào thì dừng?

## Bước tuyến tính hoá

Gần một phỏng đoán $\theta$, hãy thay mô hình bằng tiếp tuyến của nó. Với một thay đổi nhỏ $\delta$ của các tham số,
$$ g(x_i; \theta + \delta) \approx g(x_i; \theta) + \sum_{j=1}^{m} \frac{\partial g(x_i; \theta)}{\partial \theta_j}\, \delta_j . $$
Chia cho $u_i$ và gom các đạo hàm vào một ma trận có $n$ hàng và $m$ cột:
$$ J_{ij} = \frac{1}{u_i} \frac{\partial g(x_i; \theta)}{\partial \theta_j} . $$ {#eq:nlf-jacobian}
Đây là ma trận Jacobi $\mathsf{J}$ của mô hình đã chia theo độ bất định. Sau bước ấy, các phần dư gần bằng $r_i - \sum_j J_{ij}\delta_j$, nên
$$ \chi^2(\theta + \delta) \approx \sum_{i=1}^{n} \Big( r_i - \sum_{j=1}^{m} J_{ij}\, \delta_j \Big)^2 . $$
Vế phải là khi bình phương của một mô hình tuyến tính theo $\delta$. Cực tiểu của nó là một phép khớp của F2, và hệ phương trình chuẩn của nó là
$$ \mathsf{J}^\mathsf{T}\mathsf{J}\, \delta = \mathsf{J}^\mathsf{T} \mathbf{r} , $$ {#eq:nlf-gn}
với $\mathbf{r}$ là cột các phần dư. Giải tìm $\delta$, bước tới $\theta + \delta$, rồi lặp lại với $\mathsf{J}$ và $\mathbf{r}$ mới. Đó là phương pháp Gauss-Newton.

Với một mô hình tuyến tính theo các tham số, tiếp tuyến chính là mô hình. Vì vậy một bước rơi đúng vào đáp số của F2 từ bất kì phỏng đoán nào. Phép kiểm thử `TestLinearOneStep` xuất phát đường thẳng qua năm điểm từ $A = -40$, $B = 13$, và bước đầu tiên rơi vào $A = 1.10$, $B = 1.96$, các giá trị của @eq:lsq-ab.

Với sự tắt dần, tiếp tuyến chỉ là bản sao của mô hình ở gần phỏng đoán. Giữ $A$ ở 0,9996 và chỉ bước theo $\tau$. Khi đó $\mathsf{J}$ chỉ có một cột, và @eq:nlf-gn cho $\delta = \sum_i J_i r_i / \sum_i J_i^2$. @fig:nlf-gn-line vẽ bước này từ hai điểm xuất phát. Từ $\tau = 1$ s nó rơi vào 0,79 s, gần cực tiểu ở 0,80 s. Từ 2 s nó rơi vào 0,34 s, vượt xa cực tiểu, vì tiếp tuyến tại 2 s là bản sao tồi của đường cong.

::: figure fig:nlf-gn-line {fig=f6-03-gn-line width=1}
Một bước Gauss-Newton chỉ theo $\tau$ cho sự tắt dần mô phỏng, với $A$ giữ ở 0,9996. Đường liền là khi bình phương. Parabol nét đứt là khi bình phương của mô hình tiếp tuyến tại điểm xuất phát (chấm tròn), và mũi tên đi tới đáy của nó. (a) Từ $\tau = 2$ s bước rơi vào 0,34 s, vượt xa cực tiểu ở 0,80 s. (b) Từ $\tau = 1$ s nó rơi vào 0,79 s.
:::

Phương pháp này gần với phương pháp Newton tìm cực tiểu của $\chi^2$ (@eq:rts-newton-min). Phương pháp Newton chia cho độ cong của $\chi^2$; Gauss-Newton giữ lại phần độ cong chỉ cần đạo hàm bậc nhất, $\mathsf{J}^\mathsf{T}\mathsf{J}$. @sec:nlf-covariance viết ra phần mà nó bỏ đi.

## Ma trận Jacobi bằng sai phân

Gói mã không đòi các đạo hàm của mô hình. Nó lấy chúng bằng sai phân trung tâm (@eq:drv-central), hai lần gọi mô hình cho mỗi tham số tại mỗi điểm. Bước sai phân bằng $6 \times 10^{-6}$ độ lớn của tham số. Đó xấp xỉ căn bậc ba của sai số làm tròn, bước mà @eq:drv-central-best cho với một hàm có các đạo hàm cùng cỡ với hàm. `TestJacobian` đối chiếu các sai phân với đạo hàm của sự tắt dần tính bằng tay, tới $10^{-8}$.

Hàm tính bước dựng ma trận của @eq:nlf-gn và giải nó. Cùng hàm ấy nhận một hệ số hãm $\lambda$, thứ mà phần sau cần đến:

```go file=examples/F6/nlfit/nlfit.go region=step
// Step returns the step delta that solves
// (J^T J + lambda diag(J^T J)) delta = J^T r. With lambda = 0 it is the
// step of Gauss-Newton: the least-squares fit of the straight-line model
// f + J delta to the residuals r.
func Step(J [][]float64, r []float64, lambda float64) ([]float64, error) {
    m := len(J[0])
    A := make([][]float64, m)
    g := make([]float64, m)
    for a := 0; a < m; a++ {
        A[a] = make([]float64, m)
        for i := range J {
            g[a] += J[i][a] * r[i]
            for b := 0; b < m; b++ {
                A[a][b] += J[i][a] * J[i][b]
            }
        }
    }
    for a := 0; a < m; a++ {
        A[a][a] *= 1 + lambda
    }
    return Solve(A, g)
}
```

`Solve` là phép khử Gauss, chọn phần tử trụ lớn nhất trong mỗi cột.

## Gauss-Newton chạy mất

Bây giờ hãy khớp cả hai tham số, từ phỏng đoán $A = 0.5$, $\tau = 2$ s. Bước đầu tiên của Gauss-Newton đi tới $A = 0.893$ và $\tau = -0.727$ s. Một $\tau$ âm biến sự tắt dần thành sự tăng, $e^{t/0.727}$, và mô hình lên tới 55 ở 3 s. Từ đó phương pháp không bao giờ quay lại, như hình (a) của @fig:nlf-gn-map cho thấy. Từ phỏng đoán tốt hơn $A = 0.9$, $\tau = 0.9$ s, cùng phương pháp ấy hội tụ sau 6 bước.

::: figure fig:nlf-gn-map {fig=f6-03-gn-map width=1}
Hai đường đi trên khi bình phương của sự tắt dần mô phỏng, cùng từ phỏng đoán $A = 0.5$, $\tau = 2$ s. Các đường cong là các mức $\chi^2 = 40$, 100, 300, 1000 và 3000; chấm tròn là cực tiểu, $\chi^2 = 33.45$. (a) Bước đầu tiên của Gauss-Newton đi tới $\tau = -0.727$ s, ra ngoài bản đồ, và phương pháp không quay lại. (b) Phương pháp của Levenberg và Marquardt đi bảy bước và dừng ở cực tiểu.
:::

Gauss-Newton tin mô hình tiếp tuyến xa đến tận chỗ bước với tới. Ở xa cực tiểu, niềm tin ấy đặt sai chỗ. Một phương pháp an toàn phải rút ngắn bước khi mô hình tiếp tuyến tồi, và kéo dài bước trở lại khi mô hình tốt.

## Hệ số hãm

Levenberg thêm một số hạng vào đường chéo của @eq:nlf-gn [@levenberg1944], và Marquardt nhân số hạng ấy theo chính đường chéo [@marquardt1963]:
$$ \left( \mathsf{J}^\mathsf{T}\mathsf{J} + \lambda\, \mathrm{diag}\, \mathsf{J}^\mathsf{T}\mathsf{J} \right) \delta = \mathsf{J}^\mathsf{T} \mathbf{r} . $$ {#eq:nlf-lm}
Khi $\lambda = 0$ đây là bước Gauss-Newton. Khi $\lambda$ lớn, đường chéo thắng thế, và mỗi thành phần của bước là $(\mathsf{J}^\mathsf{T}\mathbf{r})_j / [\lambda (\mathsf{J}^\mathsf{T}\mathsf{J})_{jj}]$. Đó là một bước ngắn xuống dốc, vì $-2\mathsf{J}^\mathsf{T}\mathbf{r}$ là gradient của $\chi^2$. Vậy một $\lambda$ đủ lớn luôn làm $\chi^2$ giảm, trừ khi phỏng đoán đã nằm ở một cực tiểu (@exr:nlf-lm-limit).

Quy tắc cho $\lambda$ rất ngắn. Bắt đầu với $\lambda = 10^{-3}$ và tính bước. Nếu bước làm $\chi^2$ giảm, nhận nó và chia $\lambda$ cho 10. Nếu không, từ chối nó, nhân $\lambda$ với 10 và thử lại từ cùng điểm. Đây là **phương pháp Levenberg-Marquardt**, gọi tắt là LM:

```go file=examples/F6/nlfit/nlfit.go region=lm
// LM fits by the Levenberg-Marquardt method from p0. A step that lowers
// the chi-square is taken, and lambda falls tenfold; a step that raises
// it is refused, and lambda grows tenfold. The fit has converged when a
// step, taken or refused, would move no parameter by more than 1e-8 of
// its size. It gives up after 1000 steps taken, or when lambda passes
// 1e20 without a step that lowers the chi-square.
func LM(f Model, d Data, p0 []float64) Result {
    p := append([]float64(nil), p0...)
    lambda, chi2 := 1e-3, Chi2(f, d, p)
    res := Result{Path: [][]float64{append([]float64(nil), p...)}}
    for res.Steps < 1000 && !res.Converged && lambda < 1e20 {
        J, r := Jacobian(f, d, p), Residuals(f, d, p)
        for lambda < 1e20 {
            delta, err := Step(J, r, lambda)
            if err != nil {
                lambda *= 10
                continue
            }
            if small(delta, p, 1e-8) {
                res.Converged = true
                break
            }
            q := make([]float64, len(p))
            for j := range p {
                q[j] = p[j] + delta[j]
            }
            c := Chi2(f, d, q)
            if c >= chi2 || math.IsNaN(c) {
                lambda *= 10
                res.Refused++
                continue
            }
            p, chi2 = q, c
            res.Steps++
            res.Path = append(res.Path, append([]float64(nil), p...))
            res.Lambdas = append(res.Lambdas, lambda)
            lambda /= 10
            break
        }
    }
    res.P, res.Chi2 = p, chi2
    return res
}
```

Từ phỏng đoán đã đánh bại Gauss-Newton, ba lần thử đầu, với $\lambda = 0.001$, 0,01 và 0,1, làm $\chi^2$ tăng và bị từ chối. Với $\lambda = 1$, bước làm $\chi^2$ giảm từ 2067 xuống 1320 và được nhận. Từ đó mọi bước đều được nhận, và $\lambda$ giảm mười lần mỗi lượt, tới $10^{-6}$ ở bước thứ bảy. Khi bình phương giảm xuống 855, rồi 34,8, và dừng ở 33,45 (@fig:nlf-lm-lambda). Khi $\lambda$ nhỏ đi, các bước trở thành bước Gauss-Newton, mà ở gần cực tiểu thì rơi sát nó (@fig:nlf-gn-map, hình (b)). Phép khớp cho $A = 0.9996$ và $\tau = 0.8003$ s, với $\chi^2 = 33.45$ cho $31 - 2 = 29$ bậc tự do.

::: figure fig:nlf-lm-lambda {fig=f6-03-lm-lambda width=1}
Các lần thử của phương pháp Levenberg-Marquardt trên sự tắt dần mô phỏng từ $A = 0.5$, $\tau = 2$ s. (a) Hệ số hãm $\lambda$ của mỗi lần thử trên trục logarit. Ba bước đầu làm khi bình phương tăng và bị từ chối (rỗng); từ bước thứ tư mọi bước đều được nhận (đặc), và $\lambda$ giảm mười lần mỗi lượt. (b) Khi bình phương sau mỗi bước $k$ được nhận, trên trục logarit.
:::

## Khi nào thì dừng

Một phép khớp phải quyết định khi nào nó xong. Gói mã dừng khi một bước, được nhận hay bị từ chối, không dịch tham số nào quá $10^{-8}$ độ lớn của nó. Vì sao lại là $10^{-8}$? Gần cực tiểu, $\chi^2$ tăng theo bình phương khoảng cách tới nó. Vì vậy vị trí của một cực tiểu chỉ biết được tới cỡ căn bậc hai của sai số làm tròn, như @sec:rts-minima đã chỉ ra cho hàm một biến (@eq:rts-min-floor). Với một `float64`, con số đó là $10^{-8}$. Những bước nhỏ hơn thế chỉ lang thang trong nhiễu làm tròn của $\chi^2$, và một phép khớp chờ chúng có thể không bao giờ kết thúc.

Gói mã cũng bỏ cuộc: sau 1000 bước được nhận, hoặc khi $\lambda$ vượt $10^{20}$ mà không có bước nào làm $\chi^2$ giảm. Khi đó trường `Converged` của kết quả là false. Nhưng chiều ngược lại không đúng. Hội tụ chỉ có nghĩa là các bước đã trở nên nhỏ. Nó không nói gì về việc có một cực tiểu thấp hơn ở chỗ khác hay không.

## Eckerle4 từ hai điểm xuất phát

Bây giờ đến các số đọc của @fig:nlf-opening, với mô hình của @eq:nlf-eckerle và $u = 1$ cho mọi số đọc, như NIST khớp chúng. Phép kiểm thử `TestEckerle4` chạy cả hai phương pháp từ cả hai điểm xuất phát của NIST:

```go file=examples/F6/nlfit/nlfit_test.go region=eckerle
// Eckerle4 of NIST: from the second start both methods find the certified
// values; from the first, neither does. The standard deviations of NIST
// are those of Covariance scaled by chi2/(n - m).
func TestEckerle4(t *testing.T) {
    d, b, sd, rss, starts := nist(t, "Eckerle4", "eckerle4.csv")
    for _, res := range []Result{LM(Eckerle4, d, starts[1]), GaussNewton(Eckerle4, d, starts[1], 100)} {
        if !res.Converged {
            t.Fatal("no convergence from start 2")
        }
        for j := range b {
            if lre := -math.Log10(math.Abs(res.P[j]-b[j]) / math.Abs(b[j])); lre < 8 {
                t.Errorf("b%d = %.12g, certified %.12g", j+1, res.P[j], b[j])
            }
        }
        near(t, "RSS", res.Chi2, rss, 1e-13)
    }
    lm := LM(Eckerle4, d, starts[1])
    V, _ := Covariance(Eckerle4, d, lm.P, true)
    for j := range sd {
        near(t, "sd", math.Sqrt(V[j][j])/sd[j], 1, 1e-6)
    }
    U, _ := Covariance(Eckerle4, d, lm.P, false)
    near(t, "unscaled u(b3), u = 1", math.Sqrt(U[2][2]), 6.92, 0.005)
    near(t, "corr(b1, b2)", Correlation(V, 0, 1), 0.577, 0.0005)
    g1, l1 := GaussNewton(Eckerle4, d, starts[0], 100), LM(Eckerle4, d, starts[0])
    if g1.Converged || l1.Converged || l1.Steps != 1000 {
        t.Errorf("start 1: GN %v, LM %v after %d steps", g1.Converged, l1.Converged, l1.Steps)
    }
    near(t, "LM RSS from start 1", l1.Chi2, 0.4982, 0.00005)
    near(t, "LM width from start 1", l1.P[1], 5265, 1)
}
```

Từ điểm xuất phát thứ hai, $(1.5, 5, 450)$, cả hai phương pháp tìm ra các giá trị được chứng nhận tới ít nhất 8 chữ số. Tổng bình phương khớp với giá trị được chứng nhận $1.4635887487 \times 10^{-3}$ tới chữ số cuối được in. Từ điểm xuất phát thứ nhất, $(1, 10, 500)$, không phương pháp nào hội tụ. LM dùng hết 1000 bước và đứng ở một vạch rộng 5265 nm, với tổng bình phương 0,4982. Một đường phẳng ở độ truyền qua trung bình, 0,0758, cho 0,4985.

Vì sao điểm xuất phát thứ nhất thất bại? Nó đặt tâm ở 500 nm, cách đỉnh của các số đọc 48,5 nm, với độ rộng 10 nm. Tại đỉnh, mô hình khi đó chỉ bằng $e^{-11.8} \approx 8 \times 10^{-6}$ đỉnh của nó. Vì vậy dịch tâm hầu như không đổi mô hình ở chỗ các số đọc lớn. Trái lại, một vạch rộng hơn nâng mô hình lên ở mọi số đọc. LM đi theo độ dốc mà nó thấy được, và nới rộng vạch cho đến khi vạch phẳng.

Những thất bại như vậy có thường gặp không? Phép kiểm thử `TestEckerle4Starts` thử 48 điểm xuất phát, với $b_1 = 1.5$, độ rộng từ 2 đến 10 nm và tâm từ 430 đến 480 nm:

| Phương pháp | Số điểm xuất phát đi tới cực tiểu được chứng nhận |
| --- | --- |
| Gauss-Newton | 16 trên 48 |
| Levenberg-Marquardt | 47 trên 48 |

## Khi nào nó thất bại

LM an toàn hơn Gauss-Newton nhiều, nhưng không hoàn toàn an toàn. Nó đi xuống dốc từ chỗ nó xuất phát, và dừng ở cực tiểu đầu tiên nó gặp, hoặc trên một vùng bằng nơi $\chi^2$ hầu như không đổi. Cả hai đều không nhất thiết là $\chi^2$ thấp nhất. Giá trị xuất phát tốt đến từ vật lí và từ một cái nhìn vào dữ liệu. Với Eckerle4, tâm là chỗ các số đọc lên đỉnh, và độ rộng suy ra từ chỗ chúng giảm còn một nửa (@exr:nlf-eckerle-start). Phần sau của chương dùng một bản đồ của $\chi^2$ để nhìn những cái bẫy như vậy từ trên cao.

::: check chk:nlf-gauss-newton
1. Mô hình $y = \theta x^2$ được khớp vào các số đọc $y = 1.2$ tại $x = 1$ và $y = 3.6$ tại $x = 2$, với $u = 1$. Một bước Gauss-Newton từ $\theta = 0$ rơi vào đâu?
2. Trong LM, một bước thử làm $\chi^2$ tăng. Điều gì xảy ra với bước ấy và với $\lambda$?
3. Vì sao gói mã dừng ở các bước bằng $10^{-8}$ của mỗi tham số, mà không phải $10^{-12}$?
:::
