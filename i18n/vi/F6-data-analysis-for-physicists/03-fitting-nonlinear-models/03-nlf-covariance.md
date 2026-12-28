---
title: Hiệp phương sai từ độ cong
source: content/F6-data-analysis-for-physicists/03-fitting-nonlinear-models/03-nlf-covariance.md
source_hash: "a5169f0b"
translator: agent:m1ch08
reviewed_by: ""
---

Phép khớp đường cộng hưởng cho ba con số: chiều cao, tâm và độ rộng của đỉnh. Mỗi số bất định đến mức nào? Và khi một số bị lệch, các số kia có lệch theo không?

## Đường cộng hưởng của một chiếc ly

Lấy đường cộng hưởng của @eq:nlf-lorentz với $H = 1$, $f_0 = 880$ Hz và $\Gamma = 4$ Hz. Đọc nó mỗi 1 Hz từ 860 đến 900 Hz, với $u = 0.02$ cho mỗi số đọc. Cũng như với sự tắt dần, 41 số đọc này là dữ liệu mô phỏng, nên giá trị thật đã biết. LM xuất phát từ $H = 0.8$, $f_0 = 879$ Hz và $\Gamma = 6$ Hz và hội tụ với $\chi^2 = 39.26$ cho $41 - 3 = 38$ bậc tự do:

| Tham số | Giá trị thật | Giá trị khớp | Độ bất định chuẩn |
| --- | --- | --- | --- |
| $H$ | 1 | 0,9991 | 0,0159 |
| $f_0$ (Hz) | 880 | 880,018 | 0,0320 |
| $\Gamma$ (Hz) | 4 | 3,991 | 0,0901 |

@fig:nlf-lorentz vẽ các số đọc và đường cong đã khớp. Mỗi giá trị khớp nằm trong một độ bất định chuẩn quanh giá trị thật. Các độ bất định ấy từ đâu ra?

::: figure fig:nlf-lorentz {fig=f6-03-lorentz width=1}
Đường cộng hưởng mô phỏng và phép khớp của nó. Bốn mươi mốt số đọc ($H = 1$, $f_0 = 880$ Hz, $\Gamma = 4$ Hz, $u = 0.02$) mang thanh sai số của chúng. Đường cong là phép khớp @eq:nlf-lorentz bằng LM: $H = 0.9991$, $f_0 = 880.018$ Hz, $\Gamma = 3.991$ Hz. Đường chấm chấm đánh dấu $f_0$, và thanh ở nửa chiều cao trải đúng bằng $\Gamma$.
:::

## Từ một tham số đến nhiều tham số

Với một tham số, @sec:lik-intervals tìm độ bất định từ độ cong của $\ln L$ tại đỉnh (@eq:lik-curvature). Đỉnh càng nhọn thì độ bất định càng nhỏ. Theo @eq:lik-chi2, với sai số Gauss thì $-\ln L = \chi^2/2$ cộng một hằng số. Vậy quy tắc trở thành $1/\hat\sigma^2 = \tfrac{1}{2}\,\mathrm{d}^2\chi^2/\mathrm{d}\theta^2$ tại cực tiểu.

Với $m$ tham số, có $m^2$ đạo hàm bậc hai. Gom chúng vào một ma trận $\mathsf{H}$, viết chữ đứng để phân biệt với chiều cao $H$:
$$ \mathsf{H}_{jk} = \frac{\partial^2 (-\ln L)}{\partial \theta_j\, \partial \theta_k} = \frac{1}{2} \frac{\partial^2 \chi^2}{\partial \theta_j\, \partial \theta_k} \quad \text{tại cực tiểu} . $$
Gần cực tiểu, $\chi^2$ là một cái bát, và $\mathsf{H}$ cho hình dạng của nó. Quy tắc cho một tham số trở thành quy tắc cho cả ma trận độ bất định $\mathsf{V}$ của @sec:cov-law:
$$ \mathsf{V} \approx \mathsf{H}^{-1} . $$ {#eq:nlf-cov}
Đường chéo của $\mathsf{V}$ chứa các phương sai $u^2(\theta_j)$, phần còn lại chứa các hiệp phương sai. Đây là **hiệp phương sai từ độ cong**. Với một đường thẳng, cái bát là một paraboloid đúng, và @eq:nlf-cov cho lại các công thức của F2, trong đó có @eq:lsq-u-ab (@exr:nlf-line-cov).

Lấy đạo hàm hai lần của $\chi^2 = \sum r_i^2$, với $\partial r_i/\partial\theta_j = -J_{ij}$ theo @eq:nlf-jacobian:
$$ \mathsf{H}_{jk} = \sum_{i=1}^{n} J_{ij} J_{ik} - \sum_{i=1}^{n} \frac{r_i}{u_i} \frac{\partial^2 g(x_i; \theta)}{\partial \theta_j\, \partial \theta_k} . $$ {#eq:nlf-curvature}
Tổng thứ nhất là $\mathsf{J}^\mathsf{T}\mathsf{J}$, ma trận mà Gauss-Newton dùng để giải. Tổng thứ hai chứa các phần dư. Tại một cực tiểu tốt, chúng có cả hai dấu và cỡ bằng 1, nên các số hạng của chúng phần lớn triệt tiêu nhau. Gauss-Newton bỏ tổng này đi, như @sec:nlf-gauss-newton đã nói. Gói mã cũng làm vậy:
$$ \mathsf{V} \approx \left( \mathsf{J}^\mathsf{T}\mathsf{J} \right)^{-1} . $$
Vậy phép khớp đã có sẵn những gì hiệp phương sai của nó cần. Hàm `Covariance` dựng $\mathsf{J}^\mathsf{T}\mathsf{J}$ tại cực tiểu và nghịch đảo nó:

```go file=examples/F6/nlfit/nlfit.go region=cov
// Covariance returns the covariance matrix of the fitted parameters,
// (J^T J)^-1, the inverse of half the curvature of the chi-square. With
// scale true it is multiplied by chi2/(n - m), the residual variance, as
// for readings whose uncertainty is not known.
func Covariance(f Model, d Data, p []float64, scale bool) ([][]float64, error) {
    J := Jacobian(f, d, p)
    m := len(p)
    A := make([][]float64, m)
    for a := range A {
        A[a] = make([]float64, m)
        for i := range J {
            for b := 0; b < m; b++ {
                A[a][b] += J[i][a] * J[i][b]
            }
        }
    }
    s2 := 1.0
    if scale {
        s2 = Chi2(f, d, p) / float64(len(d.X)-m)
    }
    V, err := Inverse(A)
    if err != nil {
        return nil, err
    }
    for a := range V {
        for b := range V[a] {
            V[a][b] *= s2
        }
    }
    return V, nil
}
```

Tổng bị bỏ có nhỏ không? Hàm `Curvature` lấy mọi đạo hàm bậc hai của $\chi^2/2$ bằng sai phân, kể cả tổng bị bỏ. Với đường cộng hưởng, phép kiểm thử `TestLorentzExample` thấy hai cách cho các độ bất định chuẩn chênh nhau không quá 2%.

## Các độ bất định có đứng vững không?

Một công thức cho độ bất định nên được thử trên dữ liệu mô phỏng, như ở @sec:lik-intervals. Lặp lại thí nghiệm mô phỏng 2000 lần, khớp từng bộ, và so độ tản mát của các giá trị khớp với độ bất định từ một phép khớp:

| Đại lượng | Từ một phép khớp | Độ tản mát của 2000 bộ mô phỏng |
| --- | --- | --- |
| $u(\tau)$ của sự tắt dần (s) | 0,0153 | 0,0152 |
| $u(H)$ của đường cộng hưởng | 0,0159 | 0,0160 |
| $u(\Gamma)$ của đường cộng hưởng (Hz) | 0,0901 | 0,090 |
| $r(H, \Gamma)$ | $-0.71$ | $-0.69$ |

Với sự tắt dần, phép kiểm thử còn tính độ lệch chuẩn hoá $(\hat\tau - 0.8)/u(\hat\tau)$ của mỗi bộ mô phỏng, với $u$ lấy từ chính phép khớp của bộ đó. Các độ lệch chuẩn hoá có trung bình $-0.02$ và độ lệch chuẩn 0,99, đúng như các độ lệch chuẩn hoá Gauss phải có.

## Chiều cao và độ rộng đi cùng nhau

Hàng cuối của bảng là một hệ số tương quan, $r(H, \Gamma) = \mathsf{V}_{H\Gamma}/[u(H)\,u(\Gamma)]$, như trong @eq:cov-r. Nó bằng $-0.71$. Một đỉnh vẽ hơi cao quá sẽ khớp các số đọc tốt nhất khi nó cũng hơi hẹp quá. Các số đọc xác định diện tích dưới đỉnh tốt hơn độ rộng của nó, và tốt ngang với chiều cao. Diện tích ấy là $\tfrac{\pi}{2} H\Gamma$, nên $H$ lớn hơn phải đi với $\Gamma$ nhỏ hơn.

@fig:nlf-ellipse cho thấy điều này. Elip là tập các điểm thoả $(\theta - \hat\theta)^\mathsf{T} \mathsf{V}^{-1} (\theta - \hat\theta) = 1$, trong mặt phẳng của $\Gamma$ và $H$. Bóng của nó trên các trục là các dải một độ bất định chuẩn. Kết quả khớp của 400 bộ mô phỏng nằm dọc theo độ nghiêng của nó.

::: figure fig:nlf-ellipse {fig=f6-03-ellipse width=1}
Chiều cao $H$ và độ rộng $\Gamma$ của đường cộng hưởng mô phỏng. Elip là $(\theta - \hat\theta)^\mathsf{T} \mathsf{V}^{-1} (\theta - \hat\theta) = 1$ với phần $2 \times 2$ của $\mathsf{V} = (\mathsf{J}^\mathsf{T}\mathsf{J})^{-1}$. Bóng của nó trên các trục (nét đứt) là các dải $u(\Gamma) = 0.090$ Hz và $u(H) = 0.016$. Các chấm là kết quả khớp của 400 bộ mô phỏng tạo giống bộ đầu tiên. Chúng nằm dọc theo độ nghiêng của elip, tức tương quan $-0.71$.
:::

Tâm $f_0$ là một trường hợp khác. Tương quan của nó với $\Gamma$ gần bằng 0, vì đỉnh đối xứng quanh $f_0$ và các số đọc trải đều hai bên. Thay đổi tâm dời đường cong sang một bên; thay đổi độ rộng làm nó loe ra cả hai bên.

Tương quan trở nên quan trọng ngay khi một kết quả dùng hai tham số. Hãy lấy hệ số phẩm chất của chiếc ly, $Q = f_0/\Gamma$, cho biết cộng hưởng của nó nhọn đến đâu. Một chiếc ly có $Q$ lớn ngân được nhiều chu kì (@exr:nlf-glass-decay). Theo @eq:cov-law, độ bất định của nó chứa hiệp phương sai của $f_0$ và $\Gamma$. Hiệp phương sai ấy gần bằng không, nên
$$ Q = 880.018/3.991 = 220.5 , \qquad \frac{u(Q)}{Q} \approx \frac{u(\Gamma)}{\Gamma} = \frac{0.0901}{3.991} = 2.26\% , $$
cho $u(Q) = 5.0$. Diện tích $\tfrac{\pi}{2} H\Gamma$ thì khác: ở đó tương quan $-0.71$ làm độ bất định co lại nhiều (@exr:nlf-area).

## Khi không biết độ bất định

Có những dữ liệu không đi kèm độ bất định. Các bài toán của NIST là như vậy: mọi số đọc được gán $u = 1$. Với Eckerle4, khi đó @eq:nlf-cov cho $u(b_3) = 6.92$ nm cho tâm của vạch. Điều đó vô lí, vì cả vạch chỉ rộng khoảng 10 nm. Giá trị ấy là độ bất định cho những số đọc chính xác tới 1, trong khi độ truyền qua không bao giờ vượt 0,37.

Lối ra là ước lượng cỡ của sai số từ độ tản mát quanh đường khớp. Đó là độ lệch chuẩn phần dư của F2 (@eq:lsq-s), $s^2 = \chi^2/(n - m)$, ở đây với $u = 1$. Khi đó $\mathsf{V}$ được nhân với $s^2$, đúng như `Covariance` làm khi `scale` là true. Với Eckerle4, $s = 0.0067629$, và độ bất định đã nhân của tâm là $6.92 \times 0.0067629 = 0.0468$ nm. Đó chính là giá trị được chứng nhận của NIST, $4.6800518816 \times 10^{-2}$ nm. `TestEckerle4` kiểm tra cả ba độ lệch chuẩn được chứng nhận theo cách này, tới $10^{-6}$.

Khi đã biết độ bất định, đừng nhân. Với đường cộng hưởng, $\chi^2/\nu = 39.26/38 = 1.03$. Nhân vào sẽ đổi mỗi độ bất định 1,6%. Nhưng bản thân $\chi^2/\nu$ tản mát $\sqrt{2/38} = 0.23$ từ bộ dữ liệu này sang bộ khác (@sec:gof-degrees-of-freedom). Một thay đổi 1,6% chỉ là nhiễu.

Phép nhân còn giấu một giả thiết: rằng mô hình đúng, nên độ tản mát là nhiễu. @fig:nlf-residuals kiểm tra điều đó cho cả hai phép khớp. Phần dư của đường cộng hưởng không có quy luật nào. Phần dư của Eckerle4 thì có. Mười bốn phần dư đầu, từ 400 đến 444 nm, đều dương, và 28 trên 35 phần dư là dương. Chúng chỉ tạo thành 7 chuỗi cùng dấu, trong khi @eq:gof-runs chờ đợi $1 + 2 \cdot 28 \cdot 7/35 = 12.2$ với dấu ngẫu nhiên. Vậy vạch của Eckerle4 không phải là một vạch Gauss. Độ tản mát mà $s$ đo phần lớn là chỗ mô hình khớp sai, và các độ bất định đã nhân không phải là độ bất định của một phép đo.

::: figure fig:nlf-residuals {fig=f6-03-residuals width=1}
Phần dư của hai phép khớp. (a) Đường cộng hưởng mô phỏng: các phần dư chuẩn hoá của phép khớp ở @fig:nlf-lorentz tản mát quanh không, không có quy luật, $\chi^2/\nu = 39.26/38$. (b) Eckerle4: các phần dư $y - g$ tại các giá trị được chứng nhận, theo đơn vị $10^{-3}$, với dải một độ lệch chuẩn phần dư, $s = 0.0068$. Mười bốn phần dư đầu và 28 trên 35 phần dư là dương.
:::

## Khi nào nó thất bại

@eq:nlf-cov mô tả một cái bát có dạng paraboloid. Nó đúng khi $\chi^2$ còn sát parabol của nó trong vài độ bất định chuẩn quanh cực tiểu. Với sự tắt dần và đường cộng hưởng thì đúng như vậy: số đọc nhiều và chính xác, và dữ liệu mô phỏng khớp với công thức. Với ít số đọc hoặc số đọc nhiễu, cái bát có thể lệch, như hình (b) của @fig:nlf-slices ở xa cực tiểu. Khi đó hãy dùng khoảng mà $\chi^2$ nằm trong phạm vi 1 so với cực tiểu, quy tắc của @eq:lik-half, hoặc dùng dữ liệu mô phỏng. Hiệp phương sai đã nhân còn một điểm yếu thứ hai: nó chỉ tốt bằng mô hình, như phần dư của Eckerle4 cho thấy.

::: check chk:nlf-covariance
1. Gần cực tiểu, khi bình phương của một phép khớp một tham số là $\chi^2 = 50 + 400(\theta - 2)^2$. $u(\theta)$ bằng bao nhiêu?
2. Hai tham số khớp được có $u(a) = 0.1$, $u(b) = 0.2$ và $r(a, b) = -0.5$. Độ bất định của $a + b$ bằng bao nhiêu?
3. Một phép khớp vào các số đọc có độ bất định đã biết cho $\chi^2 = 44$ với $\nu = 40$. Có nên nhân hiệp phương sai với $\chi^2/\nu$ không?
:::
