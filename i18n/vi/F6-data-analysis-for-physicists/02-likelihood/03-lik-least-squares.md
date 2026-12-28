---
title: Bình phương tối thiểu từ hàm hợp lí
source: content/F6-data-analysis-for-physicists/02-likelihood/03-lik-least-squares.md
source_hash: "7fe000ef"
translator: agent:m1ch08
reviewed_by: ""
---

F2 khớp các đường thẳng bằng cách làm cho một tổng bình phương nhỏ nhất có thể. Vì sao lại là bình phương, mà không phải một thước đo độ lệch nào khác? Và quy tắc ấy có đúng cho một biểu đồ tần số mà mỗi khoảng chỉ chứa 0, 1 hay 2 sự kiện không?

## Sai số Gauss cho ra khi bình phương

Lấy các số đọc $y_i$ tại các điểm $x_i$, với mô hình $y = g(x; \theta)$. Giả sử mỗi số đọc phân bố Gauss quanh mô hình với độ bất định chuẩn $u_i$ đã biết, nên theo @eq:dis-gaussian mật độ của nó là
$$ f(y_i \mid \theta) = \frac{1}{u_i\sqrt{2\pi}} \exp\!\left[ -\frac{(y_i - g(x_i; \theta))^2}{2u_i^2} \right] . $$
Logarit hàm hợp lí của @eq:lik-log là tổng các logarit. Mỗi logarit gồm một bình phương và một hằng số, $-\ln(u_i\sqrt{2\pi})$, không phụ thuộc $\theta$. Nhân với $-2$, ta được
$$ -2 \ln L(\theta) = \sum_{i=1}^{n} \left( \frac{y_i - g(x_i; \theta)}{u_i} \right)^2 + \text{hằng số} = \chi^2(\theta) + \text{hằng số} . $$ {#eq:lik-chi2}
Tổng này là khi bình phương của phép khớp có trọng số, @eq:lsq-chi2 và @eq:gof-chi2. Vậy hàm hợp lí lớn nhất và khi bình phương nhỏ nhất cho cùng một $\theta$. Khi mọi $u_i$ bằng nhau, chúng triệt tiêu, và quy tắc trở thành bình phương tối thiểu thông thường của @eq:lsq-sum.

@sec:lsq-least-squares đã nói trong một câu rằng với sai số Gauss, bình phương tối thiểu làm cho các số đọc có xác suất lớn nhất, và @eq:lik-chi2 là câu ấy được tính ra đầy đủ. Nó cũng cho biết khi nào quy tắc đúng. Các bình phương đến từ phân bố Gauss, và với sai số có hình dạng khác, hàm hợp lí cho một quy tắc khác.

Khối lượng của đỉnh ở @sec:lik-function là một phép khớp như vậy, với $g = M$ và $u_i = \sigma$ cho mọi sự kiện:

```go file=examples/F6/likelihood/likelihood.go region=gauss
// LogGauss returns ln L(M) for masses m, each Gaussian about the peak
// position M with the standard deviation sigma.
func LogGauss(m []float64, M, sigma float64) float64 {
    s := 0.0
    for _, x := range m {
        z := (x - M) / sigma
        s += -0.5*z*z - math.Log(sigma*math.Sqrt(2*math.Pi))
    }
    return s
}
```

Ở đây $\chi^2(M) = \sum (m_i - M)^2/\sigma^2$, và đạo hàm của nó theo $M$ là $-2\sum(m_i - M)/\sigma^2$. Đạo hàm bằng không khi $M$ là trung bình của các $m_i$, nên $\hat M = 125.22$ GeV. Parabol của @fig:lik-mass chỉ cần thêm một bước. Viết $m_i - M = (m_i - \hat M) + (\hat M - M)$ rồi khai triển bình phương. Các số hạng chéo cộng lại bằng không, vì tổng các $m_i - \hat M$ bằng không. Phần còn lại là
$$ \ln L(M) - \ln L(\hat M) = -\frac{n (M - \hat M)^2}{2\sigma^2} . $$ {#eq:lik-gauss-parabola}
Với 12 sự kiện và $\sigma = 2$ GeV, hệ số là $12/8 = 1.5$ trên mỗi GeV bình phương. Khi mỗi sự kiện có một $u_i$ riêng, cùng các bước ấy cho trung bình có trọng số của @eq:cmb-wmean (@exr:lik-weighted-mean).

## Những khoảng có ít số đếm

Số đếm trong một khoảng tuân theo phân bố Poisson chứ không phải phân bố Gauss. Với giá trị trung bình lớn, hai phân bố gần nhau, với $u = \sqrt{\mu}$, nhưng với giá trị trung bình gần 1 thì không. Khi đó bình phương tối thiểu làm gì?

Hãy thử trên các dải biên của Chương 1, từ 103 đến 118 GeV và từ 133 đến 148 GeV, chia thành các khoảng rộng 1 GeV. Ba mươi khoảng chứa 14 sự kiện: 21 khoảng trống, 6 khoảng có một sự kiện, 2 khoảng có hai và một khoảng có bốn. Ta khớp một mức phẳng $b$, như nhau cho mọi khoảng, và có ba quy tắc đang được dùng.

*Khi bình phương Neyman* lấy phương sai của một khoảng từ chính số đếm của nó, $u_i^2 = k_i$, giống quy tắc $u = \sqrt{N}$ của F2. Một khoảng trống sẽ có $u = 0$, nên phải bỏ nó ra. Cho đạo hàm của $\sum (k_i - b)^2/k_i$ bằng không, ta được $\sum (1 - b/k_i) = 0$. Vậy $\hat b$ là số khoảng không trống chia cho tổng các $1/k_i$ trên những khoảng ấy.

*Khi bình phương Pearson* lấy phương sai từ mô hình, $u_i^2 = b$. Cực tiểu của nó, tính ở @exr:lik-pearson-bias, nằm tại chỗ $\hat b^2$ bằng trung bình của các $k_i^2$.

*Hàm hợp lí Poisson* không cần phương sai nào cả. Logarit của nó là $\sum (k_i \ln b - b - \ln k_i!)$. Hàm điểm của nó là $\sum k_i/b - N_\text{bins}$, bằng không khi $\hat b$ là số đếm trung bình.

Gói có cả ba quy tắc:

```go file=examples/F6/likelihood/likelihood.go region=levels
// Three fits of one mean b to every bin of a histogram. Neyman's
// chi-square weights a bin by 1/k and must leave out the empty bins;
// Pearson's weights it by 1/b; the Poisson likelihood needs no weight.
func LevelNeyman(k []int) float64 { // minimum of sum (k-b)^2/k over k > 0
    n, inv := 0.0, 0.0
    for _, x := range k {
        if x > 0 {
            n++
            inv += 1 / float64(x)
        }
    }
    return n / inv
}

func LevelPearson(k []int) float64 { // minimum of sum (k-b)^2/b
    s := 0.0
    for _, x := range k {
        s += float64(x * x)
    }
    return math.Sqrt(s / float64(len(k)))
}

func LevelPoisson(k []int) float64 { // maximum of sum ln P(k | b)
    s := 0
    for _, x := range k {
        s += x
    }
    return float64(s) / float64(len(k))
}
```

Trên các dải biên, ba quy tắc chênh nhau gần ba lần:

| Quy tắc | Phương sai của một khoảng | $\hat b$ mỗi khoảng | Số sự kiện trong 30 khoảng |
| --- | --- | --- | --- |
| Khi bình phương Neyman | $k_i$ | 1,24 | 37 |
| Khi bình phương Pearson | $b$ | 1,00 | 30 |
| Hàm hợp lí Poisson | không cần | 0,467 | 14 |

Cột cuối nhân $\hat b$ với 30 khoảng, và chỉ phép khớp Poisson trả lại đúng 14 sự kiện có thật. Khi bình phương Neyman bỏ 21 khoảng trống, nên nó chỉ khớp những khoảng tình cờ bắt được sự kiện. Khi bình phương Pearson bị khoảng có bốn sự kiện kéo lên, vì bình phương của nó được tính 16 lần.

## Thử các quy tắc trên dữ liệu mô phỏng

Một tập dữ liệu có thể chỉ là tình cờ. Vì vậy phép kiểm thử rút 10 000 biểu đồ tần số 20 khoảng ở mỗi mức thật $b$ trong sáu mức. Nó khớp mỗi biểu đồ bằng ba quy tắc và lấy trung bình của $\hat b/b$:

| $b$ thật | Neyman | Pearson | Poisson |
| --- | --- | --- | --- |
| 0,5 | 2,30 | 1,69 | 1,00 |
| 1 | 1,32 | 1,39 | 1,00 |
| 2 | 0,88 | 1,21 | 1,00 |
| 5 | 0,79 | 1,09 | 1,00 |
| 10 | 0,89 | 1,05 | 1,00 |
| 20 | 0,95 | 1,02 | 1,00 |

```go file=examples/F6/likelihood/likelihood_test.go region=levels-toys
// Toy histograms of 20 bins with the same mean b: the Poisson likelihood
// gives b on average; Pearson's chi-square gives too much, and Neyman's
// gives too much at small b and too little from b = 2 on (the table of the text).
func TestLevelToys(t *testing.T) {
    r := rand.New(rand.NewPCG(7, 7))
    table := [][4]float64{ // b, then the mean estimate over b: Neyman, Pearson, Poisson
        {0.5, 2.30, 1.69, 1.00}, {1, 1.32, 1.39, 1.00}, {2, 0.88, 1.21, 1.00},
        {5, 0.79, 1.09, 1.00}, {10, 0.89, 1.05, 1.00}, {20, 0.95, 1.02, 1.00},
    }
    const toys = 10000
    for _, row := range table {
        b := row[0]
        var est [3]float64
        for i := 0; i < toys; i++ {
            k := make([]int, 20)
            for j := range k {
                k[j] = counts.Draw(b, r)
            }
            est[0] += LevelNeyman(k) / b / toys
            est[1] += LevelPearson(k) / b / toys
            est[2] += LevelPoisson(k) / b / toys
        }
        t.Logf("b = %g: %.3f %.3f %.3f", b, est[0], est[1], est[2])
        for m, name := range []string{"Neyman", "Pearson", "Poisson"} {
            near(t, name, est[m], row[m+1], 0.01)
        }
    }
    near(t, "Neyman of 1 and 3", LevelNeyman([]int{1, 3}), 1.5, 1e-12)
    near(t, "Pearson of 1 and 3", LevelPearson([]int{1, 3}), math.Sqrt(5), 1e-12)
    near(t, "Poisson of 1 and 3", LevelPoisson([]int{1, 3}), 2, 1e-12)
}
```

@fig:lik-chi2-bias vẽ bảng này. Phép khớp Poisson đúng ở mọi mức, còn Pearson lệch lên gần nửa số đếm mỗi khoảng. Lí do rất ngắn: trung bình của $k^2$ bằng phương sai cộng bình phương của trung bình, tức $b + b^2$. Vậy $\hat b \approx \sqrt{b^2 + b}$, gần với $b + \tfrac{1}{2}$. Neyman lệch xuống khoảng một số đếm mỗi khoảng khi $b$ đạt tới 5. Những khoảng rơi thấp nhận trọng số lớn $1/k_i$, và chúng kéo phép khớp xuống. Từ $b = 1$ trở xuống, các khoảng trống bị bỏ đi lại đẩy nó lên.

::: figure fig:lik-chi2-bias {fig=f6-02-chi2-bias width=1}
Trung bình của ba phép khớp một mức phẳng, chia cho mức thật $b$, với 10 000 biểu đồ tần số mô phỏng 20 khoảng ở mỗi $b$. Khi bình phương Neyman quá cao khi $b$ nhỏ và quá thấp từ $b = 2$ trở đi. Khi bình phương Pearson quá cao ở mọi mức. Hàm hợp lí Poisson cho đúng $b$ về trung bình.
:::

Vậy hãy khớp số đếm bằng hàm hợp lí Poisson, và chỉ tin một phép khớp khi bình phương khi mọi khoảng đều kì vọng nhiều số đếm. Ngay cả với 20 số đếm mỗi khoảng, Neyman vẫn lệch 5 phần trăm và Pearson lệch 2 phần trăm. Mức lệch ấy nhỏ so với dao động của một khoảng, nhưng nó không giảm khi thêm khoảng.

## Khi nào nó thất bại

Hàm hợp lí Poisson cho giá trị tốt nhất của $b$, nhưng không cho biết một mức phẳng có khớp được hay không. Khi bình phương của @sec:gof-chi-square chỉ có phân bố đã biết khi mọi khoảng chứa nhiều số đếm. Với ít số đếm, việc kiểm định một phép khớp cần những công cụ khác, mà Chương 7 sẽ xây dựng.

Bản thân mô hình Poisson cũng có thể thất bại. Nếu tốc độ trôi dần trong một lần chạy, các số đếm phân tán nhiều hơn mức phân bố Poisson cho phép. Ước lượng giá trị trung bình vẫn công bằng, nhưng độ bất định của nó ra quá nhỏ. Vẽ số đếm theo thời gian sẽ cho thấy sự trôi như vậy trước khi khớp.

::: check chk:lik-least-squares
1. Các số đọc đều có độ bất định chuẩn 0,5. $-2\ln L$ liên hệ thế nào với tổng $S$ của @eq:lsq-sum?
2. Hai khoảng chứa 0 và 2 số đếm. Mỗi quy tắc trong ba quy tắc cho mức phẳng nào?
3. Vì sao khi bình phương Neyman phải bỏ các khoảng trống?
:::
