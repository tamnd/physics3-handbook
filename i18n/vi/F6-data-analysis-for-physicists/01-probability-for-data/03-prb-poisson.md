---
title: Số đếm trên nền phông
source: content/F6-data-analysis-for-physicists/01-probability-for-data/03-prb-poisson.md
source_hash: "d9a7785b"
translator: agent:m1ch08
reviewed_by: ""
---

Một cửa sổ rộng 9 GeV quanh 125 GeV chứa 12 sự kiện. Nếu không có hạt mới, phông trơn chỉ đặt vào đó khoảng 4 sự kiện. Riêng phông thôi thì bao lâu mới cho 12 sự kiện trở lên?

## Gặp lại phân bố Poisson

Bạn đã gặp phân bố Poisson ở @sec:dis-poisson. Một số đếm có giá trị trung bình $\mu$ có các xác suất $P(k) = \mu^k e^{-\mu}/k!$ của @eq:dis-poisson, với phương sai bằng giá trị trung bình (@eq:dis-poisson-variance). Một số đếm duy nhất $N$ có độ bất định chuẩn $\sqrt{N}$ (@eq:dis-sqrt-n), và phông được trừ đi như trong @eq:dis-net-rate. Mục này coi các kết quả ấy là đã biết. Nó thêm ba điều: phân bố đến từ đâu, các số đếm cộng với nhau thế nào, và một số đếm lớn có khả năng xảy ra đến đâu.

## Giới hạn của rất nhiều lần thử

Trong những năm thu các dữ liệu này, LHC đã cho proton va chạm khoảng $10^{15}$ lần. Mỗi va chạm có cơ hội cỡ $10^{-13}$ để tạo ra một trong các sự kiện của tệp. Vậy số sự kiện là một số đếm nhị thức, với $n$ khổng lồ và $\varepsilon$ cực nhỏ. Tích của chúng, giá trị trung bình $\mu = n\varepsilon$, là một số vừa phải.

Hãy theo dõi @eq:prb-binomial khi $n$ tăng mà $\mu$ giữ nguyên. Ba bước là đủ. Thứ nhất, khi $k$ nhỏ hơn $n$ rất nhiều, tỉ số $n!/(n-k)! = n(n-1)\cdots(n-k+1)$ gần bằng $n^k$. Vậy hệ số nhị thức gần bằng $n^k/k!$, và $n^k \varepsilon^k = \mu^k$. Thứ hai, $(1 - \varepsilon)^{n-k}$ gần bằng $(1 - \varepsilon)^n$, vì $k$ thừa số gần 1 hầu như không thay đổi gì. Thứ ba, $(1 - \mu/n)^n$ tiến tới $e^{-\mu}$, nhờ cùng bước $\ln(1 - x) \approx -x$ đã cho ta quy tắc số ba. Gộp lại,
$$ \binom{n}{k} \varepsilon^k (1 - \varepsilon)^{n-k} \;\to\; \frac{\mu^k e^{-\mu}}{k!} \quad \text{khi } n \to \infty \text{ với } n\varepsilon = \mu . $$ {#eq:prb-poisson-limit}
Vế phải là @eq:dis-poisson. Phân bố Poisson là phân bố nhị thức của rất nhiều lần thử, mỗi lần hiếm khi thành công. Phương sai nhị thức $n\varepsilon(1 - \varepsilon)$ trở thành $\mu$, vì $1 - \varepsilon$ gần bằng 1.

::: figure fig:prb-poisson-limit {fig=f6-01-poisson-limit width=1}
Phân bố nhị thức, vẽ bằng cột, và phân bố Poisson có cùng giá trị trung bình 2, vẽ bằng chấm. (a) $n = 1000$, $\varepsilon = 0.002$: hai phân bố khớp nhau trong phạm vi 0,0003. (b) $n = 10$, $\varepsilon = 0.2$: phân bố nhị thức hẹp hơn, và hai phân bố lệch nhau tới 0,03.
:::

@fig:prb-poisson-limit cho thấy giới hạn ấy tốt đến đâu. Với 1000 lần thử, cột và chấm khớp nhau đến bề dày nét vẽ. Với 10 lần thử có xác suất 0,2 thì không. Ở đó số đếm nhị thức không thể vượt quá 10, và phương sai của nó là $2 \times 0.8 = 1.6$, không phải 2. Quy tắc thực hành: dùng phân bố Poisson khi $\varepsilon$ nhỏ, dù $n$ lớn hay nhỏ.

## Các số đếm cộng với nhau

12 sự kiện của cửa sổ đến từ ba trạng thái cuối: bốn muon, bốn electron, và hai electron với hai muon. Mỗi trạng thái được ghi trong năm 2011 và năm 2012. @fig:prb-channels cho thấy sáu số đếm. Mỗi số là một số đếm Poisson riêng. Tổng của chúng có phân bố gì?

::: figure fig:prb-channels {fig=f6-01-channels width=1}
12 sự kiện từ 121 đến 130 GeV theo trạng thái cuối và năm. Bốn muon: 0 trong năm 2011 và 3 trong năm 2012. Bốn electron: 1 và 2. Hai electron và hai muon: 0 và 6. Đếm trong dữ liệu mở của CMS.
:::

Lấy hai số đếm độc lập có giá trị trung bình $\mu_1$ và $\mu_2$. Tổng của chúng bằng $k$ khi số thứ nhất là $j$ và số thứ hai là $k - j$, với $j$ bất kì từ 0 đến $k$. Quy tắc nhân cho xác suất của mỗi trường hợp, và quy tắc cộng gộp chúng lại:
$$ \sum_{j=0}^{k} \frac{\mu_1^j e^{-\mu_1}}{j!}\,\frac{\mu_2^{k-j} e^{-\mu_2}}{(k-j)!} = \frac{(\mu_1 + \mu_2)^k e^{-(\mu_1 + \mu_2)}}{k!} . $$ {#eq:prb-poisson-sum}
Để thấy vế phải, hãy đưa $e^{-(\mu_1 + \mu_2)}/k!$ ra ngoài. Phần còn lại là $\sum_j \binom{k}{j} \mu_1^j \mu_2^{k-j}$, bằng $(\mu_1 + \mu_2)^k$ theo định lí nhị thức. Vậy tổng của các số đếm Poisson độc lập là một số đếm Poisson, và các giá trị trung bình cộng lại. Sáu số đếm của @fig:prb-channels có thể gộp thành một số đếm 12, với giá trị trung bình bằng tổng sáu giá trị trung bình.

Cùng quy tắc ấy tách một giá trị trung bình theo nguồn gốc của nó. Các sự kiện trong cửa sổ đến từ phông và, có thể, từ một tín hiệu. Nếu hai nguồn độc lập, số đếm có phân bố Poisson với giá trị trung bình
$$ \mu = s + b , $$ {#eq:prb-mean-count}
trong đó $s$ là tín hiệu kì vọng và $b$ là phông kì vọng. Câu hỏi của chương giờ đã rõ ràng. Liệu 12 sự kiện có phải là một số đếm dễ xảy ra khi $s = 0$?

## Phông từ các dải biên

Để trả lời, ta cần $b$. Gần 125 GeV, phông chính là quá trình tạo trực tiếp hai boson Z, và phổ của nó trơn. Các nhà vật lí ước lượng nó từ dữ liệu ở hai bên cửa sổ, trong những vùng gọi là dải biên. Một dải biên không được chứa tín hiệu, và phải đủ gần để phông ở đó như trong cửa sổ.

@fig:prb-sidebands cho thấy lựa chọn của chương này. Cửa sổ đi từ 121 đến 130 GeV, nên $w = 9$ GeV. Các dải biên đi từ 103 đến 118 GeV và từ 133 đến 148 GeV, nên $w_\mathrm{sb} = 30$ GeV. Chúng chứa 3 và 11 sự kiện, tổng cộng $N_\mathrm{sb} = 14$. Nếu phông có cùng mật độ trên mỗi GeV trong cửa sổ như trong các dải biên, thì **ước lượng từ dải biên** của phông trong cửa sổ là
$$ b = N_\mathrm{sb}\,\frac{w}{w_\mathrm{sb}} , \qquad u(b) = \sqrt{N_\mathrm{sb}}\,\frac{w}{w_\mathrm{sb}} . $$ {#eq:prb-sideband}
Độ bất định là độ bất định của một số đếm đã nhân hệ số, như ở @sec:dis-poisson: $\sqrt{N_\mathrm{sb}}$ nhân với hệ số tỉ lệ. Ở đây $b = 14 \times 9/30 = 4.2$ và $u(b) = \sqrt{14} \times 0.3 = 1.12$. Trong một khoảng 3 GeV, phông là 1,4 sự kiện.

::: figure fig:prb-sidebands {fig=f6-01-sidebands width=1}
Khối lượng bốn lepton từ 97 đến 154 GeV theo các khoảng 3 GeV. Cửa sổ từ 121 đến 130 GeV và các dải biên từ 103 đến 118 GeV và từ 133 đến 148 GeV được tô màu. Các dải biên chứa 3 và 11 sự kiện, tổng cộng 14 trong 30 GeV. Đường nét đứt là phông phẳng có mật độ ấy, 1,4 sự kiện mỗi khoảng, hay 4,2 trong cửa sổ, nơi có 12 sự kiện.
:::

Hai dải biên không khớp nhau lắm: 3 sự kiện bên trái và 11 bên phải. Điều này gợi ý rằng phông tăng theo khối lượng. Đó là lí do các dải biên nằm cách đều hai bên cửa sổ. Tâm của chúng, 110,5 và 140,5 GeV, có trung bình là 125,5 GeV, đúng tâm cửa sổ. Với một phông tăng theo đường thẳng, ước lượng vẫn đúng.

## Ngẫu nhiên làm được điều đó thường đến đâu

Giờ câu hỏi đã có thể trả lời. Nếu $s = 0$, số đếm trong cửa sổ có phân bố Poisson với giá trị trung bình $b$. Xác suất của một số đếm từ $N$ trở lên là **xác suất đuôi**
$$ P(k \ge N \mid b) = \sum_{k=N}^{\infty} \frac{b^k e^{-b}}{k!} = 1 - \sum_{k=0}^{N-1} \frac{b^k e^{-b}}{k!} . $$ {#eq:prb-tail}
Ta hỏi xác suất của $N$ trở lên, không phải của đúng $N$. Bất cứ số đếm đơn lẻ nào cũng khó xảy ra, kể cả số đếm có xác suất lớn nhất. Điều làm ta ngạc nhiên là một số đếm lớn chừng này hoặc lớn hơn.

::: example ex:prb-tail (Mười hai sự kiện trên phông 4,2)
Cửa sổ chứa $N = 12$ sự kiện, và các dải biên cho $b = 4.2$. Riêng phông thôi thì bao lâu mới cho 12 sự kiện trở lên?

*Ước lượng.* Phần dư là $12 - 4.2 = 7.8$ sự kiện. Phông dao động khoảng $\sqrt{4.2} = 2.05$, nên phần dư cỡ 3,8 lần độ lệch chuẩn của nó. Điều đó gợi ý một khả năng gần một phần vạn. Phân bố Poisson có đuôi bên phải dài hơn phân bố Gauss, nên hãy chờ một con số lớn hơn một chút.

*Giải.* Theo @eq:prb-tail, $P(k \ge 12 \mid 4.2) = 0.00137$. Số hạng lớn nhất là $P(12) = 0.00094$, và các số hạng giảm theo thừa số $4.2/(k+1)$ từ số này sang số kế tiếp. Riêng phông cho 12 sự kiện trở lên khoảng một lần trong 730 lần lặp lại thí nghiệm.

*Kiểm tra.* Hàm `Tail` của gói cho 0,0013739. Một phép kiểm thử rút 400 000 số đếm có giá trị trung bình 4,2 và thấy tỉ lệ số đếm từ 12 trở lên đúng như @eq:prb-tail dự đoán, trong phạm vi dao động của nó.
:::

Gói cộng các số hạng từ $N$ trở lên, mỗi số hạng tính từ số hạng trước:

```go file=examples/F6/counts/counts.go region=poisson
// Poisson returns the probability of k counts when the mean is mu.
func Poisson(k int, mu float64) float64 {
    if k < 0 {
        return 0
    }
    if mu == 0 {
        return b2f(k == 0)
    }
    return math.Exp(float64(k)*math.Log(mu) - mu - lgamma(k+1))
}

// Tail returns the probability of k or more counts when the mean is mu.
// It adds the terms from k upward, so a small tail keeps its digits.
func Tail(k int, mu float64) float64 {
    if k <= 0 {
        return 1
    }
    sum, term := 0.0, Poisson(k, mu)
    for j := k; term > 1e-17*sum || j < int(mu)+1; j++ {
        sum += term
        term *= mu / float64(j+1)
    }
    return sum
}
```

Sao không lấy 1 trừ tổng các số hạng dưới $N$, vốn ít số hạng hơn? Với một đuôi nhỏ, hai số bị trừ đều gần 1 và gần nhau. Hiệu của chúng chỉ giữ được ít chữ số, như @sec:flt-cancellation đã chỉ ra. Một đuôi cỡ $10^{-20}$ sẽ ra 0. Tổng từ $N$ trở lên giữ được các chữ số.

Phép kiểm thử chạy phương pháp trên các số đếm mô phỏng trước. Các số đếm được rút với giá trị trung bình đã biết, rồi giá trị trung bình, phương sai và đuôi của chúng được so với công thức:

```go file=examples/F6/counts/counts_test.go region=draws
// Simulated counts of a known mean: their mean, their variance and the
// fraction of 12 or more agree with the formulas.
func TestTailToys(t *testing.T) {
    const mu, toys = 4.2, 400000
    r := rand.New(rand.NewPCG(3, 0))
    var s, s2, big float64
    for range toys {
        k := float64(Draw(mu, r))
        s, s2 = s+k, s2+k*k
        if k >= 12 {
            big++
        }
    }
    mean := s / toys
    p := Tail(12, mu)
    near(t, "mean", mean, mu, 3*math.Sqrt(mu/toys))
    near(t, "variance", s2/toys-mean*mean, mu, 0.03)
    near(t, "fraction of 12 or more", big/toys, p, 3*math.Sqrt(p/toys))
}
```

::: figure fig:prb-tail {fig=f6-01-tail width=1 interactive=prb-poisson-tail}
Các xác suất Poisson $P(k \mid 4.2)$ với $k$ từ 0 đến 15, trên trục logarit. Các cột từ 12 trở đi, tô màu nhấn, cộng lại được 0,00137, là xác suất để số đếm từ 12 trở lên khi kì vọng là 4,2. Đường nét đứt đánh dấu giá trị trung bình 4,2.
:::

@fig:prb-tail cho thấy phân bố trên trục logarit, nơi ta nhìn thấy được cái đuôi. Trong hình động, bạn chọn $b$ và số đếm quan sát được, và hình cho đuôi dưới dạng một con số và dưới dạng một lần trong bao nhiêu lần.

## Phông quan trọng đến đâu

Đáp số phụ thuộc vào $b$, mà $b$ có độ bất định 1,12. @fig:prb-tail-vs-b vẽ đuôi theo $b$. Trên khoảng $b = 4.2 \pm 1.12$, đuôi chạy từ 0,00009 đến 0,0087, chênh nhau gần một trăm lần. Số đếm 12 là chính xác, nhưng phông mà nó được so sánh thì không.

::: figure fig:prb-tail-vs-b {fig=f6-01-tail-vs-b width=1}
Xác suất để số đếm từ 12 trở lên, $P(k \ge 12 \mid b)$, theo phông kì vọng $b$ từ 2 đến 6,5, trên trục logarit. Chấm đặc là ước lượng từ dải biên $b = 4.2$, và dải màu trải theo độ bất định chuẩn 1,12 của nó. Các chấm rỗng là ước lượng từ các dải biên hẹp hơn, $b = 2.25$, và từ các dải biên rộng hơn, $b = 4.5$.
:::

Việc chọn dải biên cũng làm $b$ dịch chuyển. Các dải biên hẹp, từ 112 đến 118 GeV và từ 133 đến 139 GeV, chứa 3 sự kiện trong 12 GeV, nên $b = 2.25$ và đuôi là $4.5 \times 10^{-6}$. Các dải biên rộng, từ 100 đến 118 GeV và từ 133 đến 151 GeV, chứa 18 sự kiện trong 36 GeV, nên $b = 4.5$ và đuôi là 0,0024. Cả hai lựa chọn đều trông hợp lí. Đáp số của chúng chênh nhau 500 lần. Một phép phân tích công bằng cố định các dải biên trước khi nhìn vào cửa sổ, và @exr:prb-sideband-choice yêu cầu bạn bảo vệ một lựa chọn.

Hãy quay về khoảng của phần mở đầu. Nó chứa 7 sự kiện, và phông phẳng cho 1,4 mỗi khoảng. Đuôi là $P(k \ge 7 \mid 1.4) = 0.00062$, khoảng một phần 1600. Đó là câu trả lời cho câu hỏi đầu tiên của phần dự đoán. Nhưng @fig:prb-opening có 37 khoảng. Khả năng ít nhất một khoảng trong số đó đạt tới một đuôi như vậy là $1 - (1 - 0.00062)^{37} = 0.023$, khoảng một phần 44. Nơi bạn nhìn làm thay đổi điều gì là đáng ngạc nhiên.

## Khi nào nó thất bại

Xác suất đuôi giả định rằng cửa sổ và các dải biên đã được cố định trước khi có ai nhìn vào dữ liệu. Ở đây chúng được chọn quanh một đỉnh đã biết từ trước. Chương 9 tính cái giá của việc nhìn trước, như 37 khoảng ở trên đã bắt đầu làm.

Phông phẳng hay phông thẳng cũng là một giả định. Phổ ZZ thật bị cong, và các sự kiện của những loại phông khác có hình dạng riêng. Chương 2 sẽ khớp một hình dạng với toàn bộ phổ. Các nhà vật lí thường báo cáo một đuôi bằng số độ lệch chuẩn Gauss có cùng đuôi một phía. Khi đó 0,00137 của ta là 3,0 độ lệch chuẩn. Ví dụ phân tích đi kèm dữ liệu mở mô hình hoá phông bằng mô phỏng và tìm được khoảng 2 [@jomhari2017]. Bài báo phát hiện tìm được 3,2 trong kênh này, với nhiều thông tin hơn cho mỗi sự kiện. Phương pháp quan trọng không kém số đếm.

Cuối cùng, đuôi là xác suất của dữ liệu nếu không có tín hiệu. Nó không phải là xác suất để không có tín hiệu. Lẫn lộn hai điều này chính là phép đảo điều kiện của @sec:prb-rules, và Chương 4 cho thấy chúng có thể cách xa nhau đến đâu.

::: check chk:prb-poisson
1. Hai số đếm độc lập có giá trị trung bình 1,5 và 2,5. Tổng của chúng tuân theo phân bố nào, và giá trị trung bình của nó là bao nhiêu?
2. Các dải biên có tổng độ rộng 40 GeV chứa 20 sự kiện. Chúng cho phông nào, kèm độ bất định chuẩn, trong một cửa sổ rộng 10 GeV?
3. Kì vọng một phông $b = 1$. Xác suất để số đếm từ 1 trở lên là bao nhiêu?
:::
