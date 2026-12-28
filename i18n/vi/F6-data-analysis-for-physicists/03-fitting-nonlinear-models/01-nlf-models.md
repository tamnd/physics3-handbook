---
title: Những mô hình không phải đường thẳng
source: content/F6-data-analysis-for-physicists/03-fitting-nonlinear-models/01-nlf-models.md
source_hash: "2e1c6154"
translator: agent:m1ch08
reviewed_by: ""
---

Gõ nhẹ vào một ly rượu vang, nó ngân lên. Tiếng ngân tắt dần trong khoảng một giây, và phổ của nó có một đỉnh hẹp ở nốt nhạc của chiếc ly. Mô hình nào mô tả những số đọc như vậy, và vì sao F2 không khớp được nó?

## Ba mô hình

Ba mô hình bao quát phần lớn các tín hiệu loại này. Một đại lượng giảm dần với tốc độ đều theo quy luật tắt dần
$$ y = A\, e^{-t/\tau} , $$ {#eq:nlf-decay}
với giá trị ban đầu $A$ và thời gian tắt dần $\tau$. Công suất của một dao động tử được kích thích gần cộng hưởng theo đường cộng hưởng
$$ y = \frac{H}{1 + \left[ 2(f - f_0)/\Gamma \right]^2} , $$ {#eq:nlf-lorentz}
trong đó $f$ là tần số kích thích. Đường này có chiều cao $H$ tại $f_0$ và bằng một nửa chiều cao ấy tại $f_0 \pm \Gamma/2$, nên $\Gamma$ là độ rộng toàn phần tại nửa cực đại. Chuyển động của chính dao động tử, khi để tự do, là một hàm sin tắt dần:
$$ y = A\, e^{-t/\tau} \cos(\omega t + \varphi) . $$ {#eq:nlf-damped}
@fig:nlf-models vẽ mỗi mô hình với vài giá trị của một tham số.

::: figure fig:nlf-models {fig=f6-03-models width=1}
Ba mô hình không tuyến tính theo các tham số. (a) Sự tắt dần của @eq:nlf-decay với $A = 1$, cho $\tau = 0.8$ s (liền), 0,4 s (nét đứt) và 1,6 s (chấm chấm). (b) Đường cộng hưởng của @eq:nlf-lorentz với $H = 1$ và $f_0 = 880$ Hz, cho $\Gamma = 4$ Hz (liền), 2 Hz và 8 Hz. (c) Hàm sin tắt dần của @eq:nlf-damped với $A = 1$ và $\tau = 1$ s, ở 2 Hz (liền) và 2,25 Hz (nét đứt). Thay đổi $\tau$, $\Gamma$ hay tần số làm đổi hình dạng của đường cong, chứ không chỉ độ lớn của nó.
:::

Một mô hình tuyến tính theo các tham số khi nó là tổng của các tham số, mỗi tham số nhân với một hàm cố định của $x$:
$$ g(x; \theta) = \theta_1 g_1(x) + \theta_2 g_2(x) + \dots + \theta_m g_m(x) . $$ {#eq:nlf-linear}
Đường thẳng $A + Bx$ là một mô hình như vậy, với $g_1 = 1$ và $g_2 = x$. Một parabol theo $x$ cũng vậy, dù đồ thị của nó cong. Chữ tuyến tính nói về các tham số, không nói về đồ thị.

Trong sự tắt dần, $A$ đi vào theo cách này nhưng $\tau$ thì không. Nhân đôi $\tau$ không nhân đôi phần nào của đường cong; nó kéo giãn đường cong dọc theo trục thời gian, như hình (a) cho thấy. Độ rộng $\Gamma$ và tâm $f_0$ của đỉnh, và tần số $\omega$ của hàm sin, cũng làm đổi hình dạng theo cùng cách. Phép khớp bình phương tối thiểu cho một mô hình không tuyến tính theo các tham số là một **phép khớp phi tuyến**.

## Vì sao hệ phương trình chuẩn không dùng được

Lấy các số đọc $y_i$ tại các điểm $x_i$ với độ bất định chuẩn $u_i$, và một mô hình $g(x; \theta)$ có $m$ tham số, như ở @sec:lik-least-squares. Viết các phần dư chuẩn hoá và khi bình phương là
$$ r_i = \frac{y_i - g(x_i; \theta)}{u_i} , \qquad \chi^2(\theta) = \sum_{i=1}^{n} r_i^2 . $$ {#eq:nlf-chi2}
Theo @eq:lik-chi2, khi bình phương nhỏ nhất là hàm hợp lí lớn nhất với sai số Gauss. Tại cực tiểu, mọi đạo hàm riêng của $\chi^2$ bằng không, cho ra một phương trình cho mỗi tham số trong $m$ tham số:
$$ \sum_{i=1}^{n} \frac{r_i}{u_i} \frac{\partial g(x_i; \theta)}{\partial \theta_j} = 0 , \qquad j = 1, \dots, m . $$ {#eq:nlf-normal}
Với một mô hình dạng @eq:nlf-linear, đạo hàm $\partial g/\partial\theta_j$ là số cố định $g_j(x_i)$, và $r_i$ tuyến tính theo các tham số. Khi đó $m$ phương trình là tuyến tính, chính là hệ phương trình chuẩn của @eq:lsq-normal, và một công thức giải được chúng.

Với sự tắt dần, $\partial g/\partial\tau = (A t/\tau^2)\, e^{-t/\tau}$. Phương trình cho $\tau$ chứa $\tau$ bên trong các hàm mũ, cả ở đó lẫn trong $r_i$, và không công thức nào giải được nó.

Để thấy điều đó có nghĩa gì, hãy lấy một sự tắt dần với $A = 1$ và $\tau = 0.8$ s. Đọc nó mỗi 0,1 s từ 0 đến 3 s, với $u = 0.02$ cho mỗi số đọc. Ba mươi mốt số đọc này là dữ liệu mô phỏng, nên đáp số thật đã biết; phép kiểm thử `TestSimulated` tạo lại chúng từ một hạt giống cố định. Gói mã giữ một mô hình dưới dạng một hàm Go, nên cùng một đoạn mã khớp được cả ba mô hình:

```go file=examples/F6/nlfit/nlfit.go region=model
// Model returns the value of a model at x for the parameters p.
type Model func(x float64, p []float64) float64

// Data are readings Y at the points X with the standard uncertainties U.
// With U nil every reading has the uncertainty 1, as in the problems of
// NIST, which give no uncertainties.
type Data struct{ X, Y, U []float64 }

// Residuals returns r_i = (y_i - f(x_i)) / u_i.
func Residuals(f Model, d Data, p []float64) []float64 {
    r := make([]float64, len(d.X))
    for i, x := range d.X {
        r[i] = d.Y[i] - f(x, p)
        if d.U != nil {
            r[i] /= d.U[i]
        }
    }
    return r
}

// Chi2 returns the sum of the squared residuals.
func Chi2(f Model, d Data, p []float64) float64 {
    s := 0.0
    for _, v := range Residuals(f, d, p) {
        s += v * v
    }
    return s
}
```

Cực tiểu của $\chi^2$ cho các số đọc này là 33,45, tại $A = 0.9996$ và $\tau = 0.8003$ s. @fig:nlf-slices cắt $\chi^2$ qua điểm đó dọc theo từng tham số. Dọc theo $A$, nó là một parabol đúng, vì mô hình tuyến tính theo $A$. Dọc theo $\tau$, nó chỉ là parabol ở gần cực tiểu. Về bên trái, nó chững lại gần 8900, khi bình phương của một mô hình đã rơi về không ngay sau số đọc đầu tiên. Về bên phải, nó uốn xuống rồi leo chậm về phía 46 800, khi bình phương của một đường phẳng ở mức $A$.

::: figure fig:nlf-slices {fig=f6-03-slices width=1}
Khi bình phương của sự tắt dần mô phỏng dọc theo từng tham số, với tham số kia giữ ở giá trị tốt nhất. (a) Dọc theo $A$, với $\tau = 0.8003$ s: một parabol đúng (liền), và parabol có cùng độ cong tại cực tiểu (nét đứt) nằm trùng lên nó. (b) Dọc theo $\tau$, với $A = 0.9996$: hai đường khớp nhau gần cực tiểu. Xa cực tiểu, khi bình phương chững lại, về phía khoảng 8900 khi $\tau$ tiến về 0 và về phía 46 800 khi $\tau$ tăng, còn parabol thì cứ tăng mãi.
:::

Một parabol có một cực tiểu, và một công thức cho ra nó. Một đường cong chững lại thì không có công thức như thế. Ở xa cực tiểu nó gần như phẳng, nên độ dốc của nó nói rất ít về chỗ cực tiểu nằm. @sec:nlf-gauss-newton phải sống chung với cả hai sự thật này.

## Mẹo cũ của logarit

Trước khi có máy tính, người ta khớp một sự tắt dần bằng cách lấy logarit. Logarit của @eq:nlf-decay là $\ln y = \ln A - t/\tau$, một đường thẳng theo $t$ với độ dốc $-1/\tau$. F2 khớp những đường như vậy (@sec:lsq-linear-laws). Gói mã có mẹo này ở dạng đơn giản nhất, với mọi điểm có cùng trọng số:

```go file=examples/F6/nlfit/nlfit.go region=loglin
// LogDecay fits A exp(-t/tau) by the old trick: a straight line through
// the points (t, ln y), every point with the same weight. The points with
// y <= 0 have no logarithm and are left out; used counts the others.
func LogDecay(d Data) (A, tau float64, used int) {
    var n, st, sz, stt, stz float64
    for i, t := range d.X {
        if d.Y[i] <= 0 {
            continue
        }
        z := math.Log(d.Y[i])
        n++
        st += t
        sz += z
        stt += t * t
        stz += t * z
    }
    slope := (n*stz - st*sz) / (n*stt - st*st)
    return math.Exp((sz - slope*st) / n), -1 / slope, int(n)
}
```

Trên sự tắt dần mô phỏng, mẹo này cho $A = 0.868$ và $\tau = 0.916$ s. Phép khớp phi tuyến cho $A = 0.9996$ và $\tau = 0.8003$ s, còn giá trị thật là 1 và 0,8 s. @fig:nlf-log-trick vẽ cả hai phép khớp và chỗ mẹo này đi sai.

::: figure fig:nlf-log-trick {fig=f6-03-log-trick width=1}
Sự tắt dần mô phỏng được khớp theo hai cách. Ba mươi mốt số đọc ($A = 1$, $\tau = 0.8$ s, $u = 0.02$) mang thanh sai số của chúng. Đường liền là phép khớp phi tuyến, $\tau = 0.8003$ s; đường nét đứt là đường thẳng qua $(t, \ln y)$, $\tau = 0.916$ s. (a) Các số đọc. (b) Cũng các số đọc ấy trên thang logarit, với thanh từ $\ln(y - u)$ đến $\ln(y + u)$. Các thanh lớn dần từ 0,02 lúc đầu tới hơn 0,5 gần cuối, và số đọc cuối cùng, $-0.026$, không có logarit; mũi tên chỉ chỗ nó nằm.
:::

Mẹo này có hai lỗi. Thứ nhất, số đọc cuối cùng là $-0.026$, không có logarit, nên mẹo bỏ nó đi. Nó chỉ bỏ những số đọc rơi xuống thấp, không bao giờ bỏ những số đọc vọt lên cao. Thứ hai, mọi điểm có cùng trọng số. Theo @eq:lsq-u-ln, độ bất định của $\ln y$ là $u/y$. Lúc đầu nó là 0,02, nhưng ở 2,2 s, nơi $y = 0.039$, nó vào khoảng 0,5. Các điểm nhiễu ở cuối kéo đường thẳng mạnh ngang với các điểm chính xác ở đầu.

Một bộ dữ liệu có thể chỉ là kém may. Vì vậy phép kiểm thử `TestDecayToys` lặp lại thí nghiệm mô phỏng 2000 lần và khớp mỗi bộ theo cả hai cách:

| Phương pháp | Trung bình của $\tau$ (s) | Độ lệch chuẩn của $\tau$ (s) |
| --- | --- | --- |
| Phép khớp phi tuyến | 0,8001 | 0,0152 |
| Đường thẳng qua $(t, \ln y)$ | 0,776 | 0,059 |

Trung bình thì mẹo này lệch xuống thấp, và nó tản mát gấp bốn lần. Bộ dữ liệu của ta, với 0,916 s, nằm trên trung bình của mẹo hơn hai độ lệch chuẩn. Một đường thẳng có trọng số qua $(t, \ln y)$ sửa được trọng số (@exr:nlf-weighted-log), nhưng không trọng số nào cứu được một số đọc bằng hay dưới không. Phép khớp trực tiếp đường cong không cần sửa gì cả.

## Khi nào nó thất bại

Mẹo này dùng được khi mọi số đọc nằm cao hơn hẳn độ bất định của nó, chẳng hạn $y > 10u$. Khi đó $u/y$ nhỏ, $\ln y$ gần với phân bố Gauss, và một đường thẳng có trọng số cho đáp số khá tốt. Đó cũng là công dụng của nó ngày nay: nó cho giá trị xuất phát tốt cho phép khớp phi tuyến của @sec:nlf-gauss-newton. Các mô hình khác có mẹo riêng, như lấy $1/y$ cho đường cộng hưởng. Mỗi mẹo làm méo sai số theo cách riêng, và mỗi mẹo cần cùng sự cẩn thận với trọng số.

::: check chk:nlf-models
1. Mô hình nào sau đây tuyến tính theo các tham số $a$ và $b$: $y = a + bx^2$; $y = a e^{-x} + b$; $y = a e^{-bx}$?
2. Vì sao mẹo logarit không dùng được số đọc $y = -0.01$?
3. Một số đọc là $y = 0.04$ với $u = 0.02$. Trong phép khớp $\ln y$, trọng số của nó nhỏ hơn bao nhiêu lần so với một số đọc $y = 1$ có cùng $u$?
:::
