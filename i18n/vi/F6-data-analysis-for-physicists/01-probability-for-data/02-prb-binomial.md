---
title: Hiệu suất và phân bố nhị thức
source: content/F6-data-analysis-for-physicists/01-probability-for-data/02-prb-binomial.md
source_hash: "040b85ea"
translator: agent:m1ch08
reviewed_by: ""
---

Một sự kiện bốn lepton chỉ được tính khi máy dò tìm thấy cả bốn. Giả sử mỗi lepton được tìm thấy với xác suất 0,95. Máy dò tìm thấy trọn vẹn bao nhiêu phần các sự kiện?

## Bốn lepton

Xác suất để một phép chọn lọc chấp nhận một đối tượng mà nó nên chấp nhận là **hiệu suất chọn lọc** của nó, kí hiệu $\varepsilon$. Với một lepton ở đây, $\varepsilon = 0.95$. Nếu bốn lepton được tìm thấy độc lập với nhau, quy tắc nhân của @sec:prb-rules nhân các xác suất của chúng:
$$ \varepsilon_{4\ell} = \varepsilon^4 = 0.95^4 = 0.81 . $$ {#eq:prb-four}
Cứ năm sự kiện thì mất một, dù mỗi lepton chỉ bị mất một lần trong hai mươi. @fig:prb-four-leptons cho thấy mất mát tăng nhanh thế nào. Với $\varepsilon = 0.9$, hiệu suất của sự kiện là 0,66, còn với 0,98 là 0,92. Một chút lợi cho một lepton là một món lợi lớn cho cả sự kiện. Vì thế các thí nghiệm dồn rất nhiều công sức cho phần trăm cuối cùng.

::: figure fig:prb-four-leptons {fig=f6-01-four-leptons width=1}
Hiệu suất của trọn một sự kiện bốn lepton, $\varepsilon^4$, theo hiệu suất $\varepsilon$ của một lepton, với $\varepsilon$ từ 0,8 đến 1. Đường nét đứt là hiệu suất của một lepton. Chấm đánh dấu $\varepsilon = 0.95$, nơi bốn lepton cùng được tìm thấy với xác suất 0,81.
:::

## Phân bố nhị thức

Bây giờ hãy đếm. Một phép chọn lọc được thử trên $n$ đối tượng, mỗi đối tượng đạt với xác suất $\varepsilon$, độc lập với nhau. Xác suất để đúng $k$ đối tượng đạt là bao nhiêu? Trước hết lấy $n = 3$ và $k = 2$. Các lần đạt có thể đến theo thứ tự đạt, đạt, trượt; hoặc đạt, trượt, đạt; hoặc trượt, đạt, đạt. Mỗi thứ tự có xác suất $\varepsilon^2 (1 - \varepsilon)$, và có ba thứ tự. Tổng quát, một thứ tự gồm $k$ lần đạt và $n - k$ lần trượt có xác suất $\varepsilon^k (1 - \varepsilon)^{n-k}$. Số thứ tự là số cách chọn ra $k$ đối tượng đạt trong $n$ đối tượng. Vậy
$$ P(k \mid n, \varepsilon) = \binom{n}{k} \varepsilon^k (1 - \varepsilon)^{n-k} , \qquad \binom{n}{k} = \frac{n!}{k!\,(n-k)!} , \qquad k = 0, 1, \ldots, n . $$ {#eq:prb-binomial}
Đây là phân bố nhị thức. Giá trị trung bình và phương sai của nó là
$$ \bar{k} = n\varepsilon , \qquad \sigma^2 = n\varepsilon(1 - \varepsilon) . $$ {#eq:prb-binomial-moments}
Cách nhanh nhất để thấy điều này là đếm từng lần thử một. Gọi $x_i$ là 1 nếu lần thử $i$ đạt và 0 nếu nó trượt. Giá trị trung bình của nó là $\varepsilon$. Vì $x_i^2 = x_i$, phương sai của nó là $\varepsilon - \varepsilon^2 = \varepsilon(1 - \varepsilon)$. Số đếm $k$ là tổng của $n$ giá trị $x_i$. Các giá trị trung bình cộng được với nhau, và với các lần thử độc lập thì các phương sai cũng cộng được. Ta có @eq:prb-binomial-moments.

::: figure fig:prb-binomial {fig=f6-01-binomial width=1}
Phân bố nhị thức của số lần đạt $k$ trong $n = 20$ lần thử, tính từ @eq:prb-binomial. (a) $\varepsilon = 0.5$: các cột đối xứng quanh giá trị trung bình 10. (b) $\varepsilon = 0.9$: các cột dồn về phía $k = 20$, với giá trị trung bình 18. Trong mỗi hình, đường nét đứt đánh dấu giá trị trung bình, và ngoặc phía trên nó trải một độ lệch chuẩn về mỗi bên: 2,24 ở (a) và 1,34 ở (b).
:::

@fig:prb-binomial cho thấy phân bố với 20 lần thử. Với $\varepsilon = 0.5$, nó đối xứng, đỉnh là $P(10) = 0.176$. Với $\varepsilon = 0.9$, nó lệch hẳn về một phía, vì không số đếm nào vượt quá 20. Đỉnh của nó là $P(18) = 0.285$, và cả 20 lần đều đạt với xác suất $0.9^{20} = 0.122$. Độ rộng thu hẹp khi $\varepsilon$ tiến gần 0 hay 1, qua thừa số $\varepsilon(1 - \varepsilon)$.

Gói `examples/F6/counts` tính @eq:prb-binomial bằng logarit, để $n!$ không bao giờ tràn số khi $n$ lớn:

```go file=examples/F6/counts/counts.go region=binomial
// Binomial returns the probability of k passes in n independent trials,
// each of which passes with the probability eps.
func Binomial(k, n int, eps float64) float64 {
    if k < 0 || k > n {
        return 0
    }
    lc := lgamma(n+1) - lgamma(k+1) - lgamma(n-k+1) // ln of n!/(k!(n-k)!)
    switch {
    case eps == 0:
        return b2f(k == 0)
    case eps == 1:
        return b2f(k == n)
    }
    return math.Exp(lc + float64(k)*math.Log(eps) + float64(n-k)*math.Log1p(-eps))
}
```

## Đo một hiệu suất

Hãy lật ngược câu hỏi. Bạn không biết $\varepsilon$, và bạn đo nó. Bạn thấy $k$ lần đạt trong $n$ lần thử. Ước lượng tự nhiên là tỉ lệ $\hat\varepsilon = k/n$, và độ bất định chuẩn của nó là độ lệch chuẩn của @eq:prb-binomial-moments chia cho $n$:
$$ \hat\varepsilon = \frac{k}{n} , \qquad u(\hat\varepsilon) = \sqrt{\frac{\hat\varepsilon(1 - \hat\varepsilon)}{n}} . $$ {#eq:prb-efficiency}
Dải màu của @fig:prb-frequency chính là độ bất định này, với $\varepsilon$ thật thay cho $\hat\varepsilon$.

Các lần thử lấy từ đâu ra? Không ai đưa cho máy dò được một muon biết chắc là thật. Các nhà vật lí dùng một phương pháp gọi là gắn thẻ và thăm dò (tag and probe) [@behnke2013]. Họ lấy các sự kiện trong đó một boson Z phân rã thành hai muon. Một muon, gọi là thẻ, đạt một phép chọn lọc nghiêm ngặt. Khối lượng của cặp phải gần khối lượng của Z, và điều đó khiến vết còn lại, gọi là đầu dò, gần như chắc chắn là một muon thật. Các đầu dò được chọn mà không dùng phép nhận dạng đang được kiểm tra, nên tỉ lệ đầu dò đạt nó đo được hiệu suất của nó.

::: example ex:prb-tag-probe (Gắn thẻ và thăm dò mô phỏng)
Một mô phỏng rút 1000 đầu dò, mỗi đầu dò đạt với hiệu suất thật 0,94, từ một bộ sinh số có hạt giống cố định. Nó thấy 940 lần đạt. Ước lượng của hiệu suất là bao nhiêu, và giá trị thật có nằm trong độ bất định của nó không?

*Ước lượng.* Với 1000 lần thử, độ lệch chuẩn của số đếm vào khoảng $\sqrt{1000 \times 0.06} \approx 8$, nên tỉ lệ chính xác cỡ 0,008.

*Giải.* Theo @eq:prb-efficiency, $\hat\varepsilon = 940/1000 = 0.940$ và $u(\hat\varepsilon) = \sqrt{0.940 \times 0.060/1000} = 0.0075$. Kết quả là $\hat\varepsilon = 0.940 \pm 0.008$.

*Kiểm tra.* Giá trị thật 0,94 nằm bên trong, ở đây lại trùng đúng ước lượng, một sự may mắn. Một lần chạy không thể kiểm tra độ bất định. Phép kiểm thử dưới đây lặp lại mô phỏng 2000 lần.
:::

Phép kiểm thử được viết trước khi công thức được tin dùng trên dữ liệu thật. Nó mô phỏng các phép chọn lọc có hiệu suất đã biết và kiểm tra rằng các ước lượng tản quanh giá trị thật với đúng độ rộng mà @eq:prb-efficiency khẳng định:

```go file=examples/F6/counts/counts_test.go region=toys
// Simulated selections with a known efficiency: the estimates scatter
// about it with the standard deviation that Efficiency gives.
func TestEfficiencyToys(t *testing.T) {
    const n, eps, toys = 1000, 0.94, 2000
    r := rand.New(rand.NewPCG(7, 0))
    var s, s2 float64
    for range toys {
        e, _ := Efficiency(Simulate(n, eps, r), n)
        s += e
        s2 += e * e
    }
    mean := s / toys
    sd := math.Sqrt((s2 - toys*mean*mean) / (toys - 1))
    want := math.Sqrt(eps * (1 - eps) / n) // 0.00751
    near(t, "mean of the estimates", mean, eps, 3*want/math.Sqrt(toys))
    near(t, "their standard deviation", sd, want, 3*want/math.Sqrt(2*toys))
}
```

Dung sai là ba sai số chuẩn của giá trị trung bình của 2000 lần mô phỏng, và ba sai số chuẩn của độ lệch chuẩn của chúng. Phép kiểm thử đạt. Một công thức có $n$ thay cho $\sqrt{n}$ sẽ trượt ngay.

## Khi mọi lần thử đều đạt

Một bộ kích hoạt (trigger) mới được thử trên 20 sự kiện, và cả 20 đều đạt. @eq:prb-efficiency cho $\hat\varepsilon = 1$ với độ bất định 0. Điều đó không thể đúng. Một bộ kích hoạt cứ năm mươi lần trượt một lần vẫn thường xuyên cho đạt 20 sự kiện liền.

Hãy đặt một câu hỏi tốt hơn: tỉ lệ trượt $1 - \varepsilon$, phần còn thiếu của hiệu suất, có thể lớn đến đâu trước khi 20 lần đạt trên 20 trở nên khó xảy ra? Cả $n$ lần cùng đạt với xác suất $\varepsilon^n$. Đặt nó bằng 0,05:
$$ \varepsilon^n = 0.05 , \qquad 1 - \varepsilon = 1 - 0.05^{1/n} \approx \frac{3}{n} . $$ {#eq:prb-rule-of-three}
Bước cuối dùng $\ln 0.05 = -3.0$ và $\varepsilon^n = e^{n \ln \varepsilon} \approx e^{-n(1 - \varepsilon)}$ khi $\varepsilon$ gần 1. Với $n = 20$, cận chính xác là 0,139, còn $3/n$ cho 0,15. Với $n = 100$, chúng cho 0,0295 và 0,03. Đây là quy tắc số ba. Sau $n$ lần đạt trong $n$ lần thử, hãy báo cáo rằng tỉ lệ trượt nhỏ hơn $3/n$ ở độ tin cậy 95 phần trăm. @fig:prb-all-pass cho thấy cận ấy đến từ đâu.

::: figure fig:prb-all-pass {fig=f6-01-all-pass width=1}
Xác suất để cả 20 trong 20 lần thử đều đạt, $(1 - d)^{20}$, theo tỉ lệ trượt $d = 1 - \varepsilon$. Đường nét đứt là mức 0,05. Nó cắt đường cong tại $d = 0.139$: một bộ kích hoạt trượt thường hơn thế sẽ cho đạt 20 lần liền ít hơn một lần trong hai mươi. Vạch $3/n$ tại 0,15 là quy tắc số ba.
:::

## Khi nào nó thất bại

Phân bố nhị thức cần các lần thử độc lập và có chung một $\varepsilon$. Hiệu suất thật phụ thuộc vào động lượng và hướng của từng lepton, nên một con số duy nhất là trung bình trên cả một phổ, và trung bình ấy phụ thuộc vào mẫu. Bốn lepton của một sự kiện cũng không hoàn toàn độc lập: một khe hở trong máy dò hay một sự kiện quá đông vết có thể làm mất hai lepton cùng lúc. @eq:prb-efficiency cũng thất bại ở hai biên. Gần $k = 0$ hay $k = n$, độ bất định co về không, và khoảng $\hat\varepsilon \pm u$ có thể vượt quá 1. Ở đó, quy tắc số ba, hay một khoảng lấy từ hàm hợp lí của Chương 2, mới là báo cáo trung thực.

::: check chk:prb-binomial
1. Mỗi photon trong hai photon được tìm thấy với xác suất 0,9. Xác suất để cả hai được tìm thấy là bao nhiêu?
2. Một đồng xu được tung 4 lần. Dùng @eq:prb-binomial để tìm xác suất có đúng 2 lần ngửa.
3. Một phép chọn lọc đạt cả 50 trong 50 sự kiện thử. Quy tắc số ba cho cận trên nào cho tỉ lệ trượt của nó?
:::
