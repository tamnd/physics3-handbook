---
title: Khái niệm hàm hợp lí
source: content/F6-data-analysis-for-physicists/02-likelihood/01-lik-function.md
source_hash: "2a62c7d1"
translator: agent:m1ch08
reviewed_by: ""
---

Một máy đếm ghi được 12 sự kiện trong một lần chạy, và tốc độ trung bình của nguồn thì chưa biết. Giá trị trung bình nào sẽ làm cho 12 là kết quả dễ xảy ra nhất?

## Một công thức đọc ngược

Phân bố Poisson của @eq:dis-poisson cho xác suất của $k$ số đếm khi giá trị trung bình là $\mu$:
$$ P(k \mid \mu) = \frac{\mu^k e^{-\mu}}{k!} . $$
Cho đến giờ ta đọc nó theo một chiều: giá trị trung bình cố định, còn số đếm thay đổi từ lần chạy này sang lần chạy khác. Hình (a) của @fig:lik-poisson-12 vẽ nó như thế với $\mu = 12$. Các cột cho xác suất của $k = 0, 1, 2$ và cứ thế, và tổng của chúng bằng 1.

Sau lần chạy thì tình thế đảo ngược, vì số đếm đã biết còn giá trị trung bình mới là thứ ta cần. Vậy hãy cố định $k = 12$ và cho $\mu$ thay đổi; cùng công thức ấy trở thành một hàm của $\mu$, vẽ ở hình (b). Nó nhỏ khi giá trị trung bình là 6 và khi là 20, vì cả hai đều hiếm khi cho 12. Nó lớn nhất tại $\mu = 12$, ở đó nó bằng 0,114.

::: figure fig:lik-poisson-12 {fig=f6-02-poisson-12 width=1}
Một công thức đọc theo hai cách. (a) $P(k \mid 12)$ như một hàm của số đếm $k$: một phân bố, tổng các cột bằng 1. (b) $P(12 \mid \mu)$ như một hàm của giá trị trung bình $\mu$: hàm hợp lí của giá trị trung bình sau 12 số đếm. Nó lớn nhất tại $\mu = 12$, ở đó nó bằng 0,114, và giảm chậm hơn về bên phải.
:::

Toàn bộ ý tưởng là thế này: đọc xác suất của dữ liệu như một hàm của tham số chưa biết $\theta$, trong khi giữ dữ liệu cố định. Hàm đó là **hàm hợp lí**:
$$ L(\theta) = P(\text{dữ liệu} \mid \theta) . $$ {#eq:lik-def}
Với máy đếm, $\theta$ là $\mu$ và dữ liệu là một số đếm duy nhất. Những giá trị $\theta$ có $L$ lớn thường cho ra dữ liệu ta đã thấy. Những giá trị có $L$ nhỏ hiếm khi cho ra chúng.

Bảng sau gắn số liệu vào hình (b):

| $\mu$ | 6 | 8 | 10 | 12 | 14 | 16 | 20 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $L(\mu) = P(12 \mid \mu)$ | 0,011 | 0,048 | 0,095 | 0,114 | 0,098 | 0,066 | 0,018 |

Giá trị trung bình 8 cho dữ liệu xác suất 0,048, so với 0,114 tại $\mu = 12$. Vậy 12 số đếm có xác suất dưới $\mu = 12$ lớn gấp 2,4 lần dưới $\mu = 8$. Hàm hợp lí so sánh các giá trị của tham số theo cách này: bằng tỉ số.

## Nhiều sự kiện: một tích

Phần lớn các tập dữ liệu chứa nhiều giá trị, không phải một số đếm. Lấy các giá trị độc lập $x_1$ đến $x_n$, mỗi giá trị có mật độ $f(x \mid \theta)$. Theo quy tắc nhân của @sec:prb-rules, xác suất của cả tập là tích các xác suất riêng lẻ. Với $x$ liên tục, mỗi thừa số là một mật độ:
$$ L(\theta) = \prod_{i=1}^{n} f(x_i \mid \theta) . $$ {#eq:lik-product}
Các thừa số $\mathrm{d}x_i$ biến mật độ thành xác suất không phụ thuộc $\theta$, nên ta bỏ chúng đi.

Một muon đứng yên phân rã sau một thời gian ngẫu nhiên $t$. Các thời gian tuân theo mật độ hàm mũ $f(t \mid \tau) = e^{-t/\tau}/\tau$, với $\tau$ là thời gian sống trung bình. Giả sử ba muon phân rã sau 3,11, 3,79 và 0,79 μs. Hình (a) của @fig:lik-three-times vẽ hàm hợp lí của từng thời gian riêng rẽ, và mỗi đường lớn nhất khi $\tau$ bằng chính thời gian của nó. Lần phân rã sớm ở 0,79 μs nghiêng về thời gian sống ngắn, còn hai lần kia nghiêng về thời gian sống dài.

::: figure fig:lik-three-times {fig=f6-02-three-times width=1}
Hàm hợp lí của thời gian sống $\tau$ từ ba thời điểm phân rã, 3,11, 3,79 và 0,79 μs. (a) Mật độ $f(t_i \mid \tau) = e^{-t_i/\tau}/\tau$ của từng thời gian như một hàm của $\tau$; mỗi đường lớn nhất tại $\tau = t_i$. (b) Tích của cả ba, lớn nhất tại trung bình của chúng, 2,56 μs.
:::

Hình (b) nhân ba đường cong với nhau, và tích lớn nhất tại 2,56 μs, trung bình của ba thời gian. Mỗi sự kiện kéo đáp số về phía mình, và tích cân các lực kéo ấy với nhau. Đỉnh của nó chỉ cao 0,0030 μs⁻³, nhưng bản thân độ cao không mang ý nghĩa gì. Điều quan trọng là $L$ thay đổi thế nào từ giá trị $\tau$ này sang giá trị khác.

## Vì sao dùng logarit

Tích của nhiều số nhỏ chẳng mấy chốc trở nên cực nhỏ. Với 20 thời điểm phân rã như thế này, $L$ ở đỉnh vào khoảng $2 \times 10^{-16}$ μs⁻²⁰, và một nghìn thời điểm sẽ cho khoảng $10^{-780}$. Con số ấy nhỏ hơn rất nhiều so với số `float64` chuẩn nhỏ nhất, khoảng $2 \times 10^{-308}$, nên máy tính lưu thành 0 (@sec:flt-floats). Khi đó mọi giá trị $\tau$ trông như nhau.

Cách chữa là lấy logarit. Tích trở thành tổng:
$$ \ln L(\theta) = \sum_{i=1}^{n} \ln f(x_i \mid \theta) . $$ {#eq:lik-log}
Với một nghìn thời điểm phân rã, $\ln L$ vào khoảng $-1800$, một con số bình thường. Logarit tăng mỗi khi đối số của nó tăng, nên $\ln L$ lớn nhất tại cùng giá trị $\theta$ với $L$, và không mất gì cả. Tổng cũng dễ lấy đạo hàm hơn tích, như mục sau sẽ cho thấy.

Với thời gian sống, mỗi số hạng là $\ln f(t_i \mid \tau) = -\ln\tau - t_i/\tau$. Gói Go cộng các số hạng này:

```go file=examples/F6/likelihood/likelihood.go region=expo
// LogExp returns ln L(tau) for decay times t, each with the density
// exp(-t/tau)/tau. A sum of logs does not underflow as a product would.
func LogExp(t []float64, tau float64) float64 {
    s := 0.0
    for _, x := range t {
        s += -math.Log(tau) - x/tau
    }
    return s
}

// Lifetime returns the tau that makes LogExp largest: the mean time.
func Lifetime(t []float64) float64 {
    s := 0.0
    for _, x := range t {
        s += x
    }
    return s / float64(len(t))
}
```

`LogExp` là @eq:lik-log cho mật độ này. `Lifetime` cho giá trị $\tau$ tại đó nó lớn nhất; mục sau sẽ suy ra giá trị ấy.

## Hàm hợp lí không phải xác suất của tham số

Hình (b) của @fig:lik-poisson-12 trông giống một mật độ của $\mu$, và diện tích của nó thậm chí đúng bằng 1, vì $\int_0^\infty \mu^{12} e^{-\mu}\,\mathrm{d}\mu = 12!$. Vậy $L(\mu)$ có phải là phân bố xác suất của giá trị trung bình không? Không phải, và một phép đổi biến cho thấy vì sao.

Hãy mô tả cùng nguồn ấy bằng $\tau = 1/\mu$, thời gian trung bình giữa hai số đếm, tính theo đơn vị độ dài lần chạy. Dữ liệu không đổi, nên hàm hợp lí tại $\tau$ bằng hàm hợp lí tại $\mu = 1/\tau$. Đỉnh của nó nằm ở $\tau = 1/12$, đúng như phải thế. Nhưng diện tích của nó theo $\tau$ là $1/132$, không phải 1. Một mật độ thật của $\mu$ sẽ nhận thêm thừa số $|\mathrm{d}\mu/\mathrm{d}\tau| = 1/\tau^2$ khi đổi biến, và thừa số ấy giữ diện tích bằng 1. Hàm hợp lí không nhận thừa số nào, vì nó là xác suất của dữ liệu, mà dữ liệu thì vẫn như cũ. @exr:lik-reparam tính chi tiết hai diện tích này.

Vậy $L(\theta)$ không phải là $P(\theta \mid \text{dữ liệu})$: diện tích của nó không có nghĩa, chỉ tỉ số giữa các giá trị của nó mới có nghĩa. Muốn nói về xác suất của một giá trị của tham số, bạn cần một phân bố tiên nghiệm và định lí Bayes của @sec:prb-rules. Chương 4 sẽ đi theo con đường ấy.

## Khối lượng của đỉnh, lần thử đầu tiên

Giờ đến câu hỏi của chương. Cửa sổ từ 121 đến 130 GeV chứa 12 sự kiện, với khối lượng từ 121,56 đến 129,91 GeV. Như một mô hình đầu tiên, giả sử mỗi sự kiện đều là hạt mới, khi đó khối lượng đo được của nó phân bố Gauss quanh khối lượng thật $M$. Độ tản là độ phân giải của máy dò, mà Chương 1 tìm được vào khoảng 1,6 phần trăm khối lượng ở đỉnh Z. Nếu nó tăng tỉ lệ với khối lượng thì ở 125 GeV nó bằng 2,0 GeV. Vậy ta lấy
$$ f(m_i \mid M) = \frac{1}{\sigma\sqrt{2\pi}} \exp\!\left[ -\frac{(m_i - M)^2}{2\sigma^2} \right] , \qquad \sigma = 2 \text{ GeV} , $$
tức phân bố Gauss của @eq:dis-gaussian với giá trị trung bình $M$.

Hình (a) của @fig:lik-mass vẽ một thừa số cho mỗi sự kiện như một hàm của $M$. Hình (b) vẽ tổng các logarit của chúng trừ đi giá trị lớn nhất, đó là một parabol có đỉnh ở 125,22 GeV. Đó là trung bình của 12 khối lượng, và @sec:lik-least-squares sẽ giải thích vì sao. Cách đỉnh một GeV, đường cong đã giảm 1,5, và cách hai GeV thì giảm 6.

::: figure fig:lik-mass {fig=f6-02-mass-likelihood width=1}
Hàm hợp lí của khối lượng $M$ của đỉnh từ 12 sự kiện trong cửa sổ. (a) Thừa số Gauss của mỗi sự kiện, $f(m_i \mid M)$ với $\sigma = 2$ GeV; các vạch ngắn đánh dấu 12 khối lượng. (b) $\ln L(M)$ trừ đi giá trị lớn nhất của nó: một parabol có đỉnh tại khối lượng trung bình, 125,22 GeV.
:::

## Khi nào nó thất bại

Mô hình khối lượng này quá đơn giản. Chương 1 ước lượng rằng khoảng 4,2 trong 12 sự kiện là phông, rải đều trên cửa sổ và không mang thông tin gì về $M$. Ở đây chúng vẫn kéo $M$ về giữa cửa sổ, 125,5 GeV. Cửa sổ cũng cắt cụt phân bố Gauss của mỗi sự kiện ở hai mép, điều mà mô hình bỏ qua.

Hàm hợp lí chỉ tốt bằng mô hình nằm trong nó. Ở đây cách chữa là một mô hình tốt hơn: một đỉnh cộng với một phông phẳng, khớp vào các sự kiện trên một miền rộng hơn. Ở phần sau của chương, mô hình ấy sẽ thay cho cửa sổ.

::: check chk:lik-function
1. Một lần chạy cho 0 số đếm. Hãy viết $L(\mu)$. Giá trị lớn nhất của nó nằm ở đâu?
2. Hai sự kiện độc lập có mật độ 0,2 và 0,5 tại một giá trị nào đó của $\theta$. $L(\theta)$ và $\ln L(\theta)$ ở đó bằng bao nhiêu?
3. Vì sao có thể bỏ khỏi $L(\theta)$ một thừa số không phụ thuộc $\theta$?
:::
