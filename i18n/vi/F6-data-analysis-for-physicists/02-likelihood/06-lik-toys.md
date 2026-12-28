---
title: Kiểm tra một ước lượng bằng dữ liệu mô phỏng
source: content/F6-data-analysis-for-physicists/02-likelihood/06-lik-toys.md
source_hash: "ccf0d5fa"
translator: agent:m1ch08
reviewed_by: ""
---

Khoảng 123,31 đến 126,05 GeV lẽ ra phải chứa khối lượng thật trong chừng 68 phần trăm số thí nghiệm. Nhưng điều đó dựa trên một độ tản mát Gauss, mà 28 sự kiện thì ít. Làm sao biết lời hứa ấy có giữ được không?

## Các thí nghiệm mô phỏng

Ta không thể lặp lại thí nghiệm CMS, nhưng máy tính có thể lặp lại một mô hình của nó. Hãy rút 28 sự kiện từ @eq:lik-peak-bg với một đỉnh đã biết ở 125 GeV và $s = 0.25$. Khớp chúng đúng như đã khớp dữ liệu thật. Làm vậy 10 000 lần, rồi xem 10 000 kết quả. Các nhà vật lí gọi những thí nghiệm mô phỏng như thế là toy, tức dữ liệu mô phỏng.

```go file=examples/F6/higgs4l/higgs4l_test.go region=toys
// Simulated experiments like the CMS data: 28 events from 110 to 150 GeV,
// a quarter of them in a peak at 125 GeV. Each is fitted, and the pull of
// its peak position is taken from the side of the interval facing 125 GeV.
func toys(n, count int, seed uint64) (pulls []float64, covered, lost int) {
    p := Model{110, 150, 2}
    r := rand.New(rand.NewPCG(seed, seed))
    for i := 0; i < count; i++ {
        m := p.Draw(n, 125, 0.25, r)
        M, _, lo, hi := p.Fit(m)
        pull := (M - 125) / (M - lo)
        if M < 125 {
            pull = (M - 125) / (hi - M)
        }
        pulls = append(pulls, pull)
        if lo <= 125 && 125 <= hi {
            covered++
        }
        if math.Abs(M-125) > 5 {
            lost++
        }
    }
    sort.Float64s(pulls)
    return pulls, covered, lost
}
```

Với mỗi bộ dữ liệu mô phỏng, phép thử ghi lại ba điều. Khoảng có chứa 125 GeV không? Phép khớp có rơi xa hơn 5 GeV, nơi nó đã đánh mất đỉnh, không? Và $\hat M$ rơi cách 125 GeV bao xa, tính theo đơn vị khoảng của nó?

Con số cuối là độ lệch chuẩn hoá, và trên nhiều bộ dữ liệu mô phỏng, các giá trị $(\hat\theta - \theta_\mathrm{true})/\hat\sigma$ tạo thành **phân bố độ lệch chuẩn hoá**. Vì khoảng không nhất thiết đối xứng, $\hat\sigma$ được lấy từ nửa khoảng quay về phía giá trị thật. Nếu ước lượng công bằng và khoảng của nó đúng, các độ lệch chuẩn hoá tuân theo hàm Gauss chuẩn, với giá trị trung bình 0 và độ lệch chuẩn 1. Giá trị trung bình khác 0 cho thấy một độ chệch, còn độ trải lớn hơn 1 cho thấy các khoảng quá ngắn.

## Dữ liệu mô phỏng cho thấy gì

Phép thử chạy 10 000 bộ 28 sự kiện, giống dữ liệu CMS, và 2000 bộ có số sự kiện gấp bốn:

| Đại lượng | 28 sự kiện | 112 sự kiện | Gauss chuẩn |
| --- | --- | --- | --- |
| trung bình các độ lệch chuẩn hoá | 0,44 | 0,01 | 0 |
| độ lệch chuẩn của các độ lệch chuẩn hoá | 3,37 | 1,05 | 1 |
| phần khoảng chứa 125 GeV | 0,584 | 0,670 | 0,683 |
| phần phép khớp rơi xa hơn 5 GeV | 0,100 | 0,0005 | |

Với 112 sự kiện, mọi thứ đúng như lời hứa, nhưng với 28 sự kiện thì có hai điều sai. Cứ mười phép khớp thì có một phép đánh mất đỉnh và dừng ở một cụm phông ngẫu nhiên ở chỗ khác. Hình (a) của @fig:lik-pulls cho thấy các phép khớp này như một nền thấp trải từ 110 đến 150 GeV. Độ lệch chuẩn hoá của chúng rất lớn, và chúng đẩy độ lệch chuẩn lên 3,37.

::: figure fig:lik-pulls {fig=f6-02-pulls width=1}
Các thí nghiệm mô phỏng với một đỉnh chiếm một phần tư số sự kiện ở 125 GeV trên phông phẳng từ 110 đến 150 GeV. (a) Giá trị $\hat M$ khớp được của 10 000 bộ 28 sự kiện, trên trục logarit. Phần lớn nằm gần 125 GeV, nhưng một nền các phép khớp đã mất đỉnh phủ cả miền. (b) Độ lệch chuẩn hoá của 2000 bộ 112 sự kiện, trong các khoảng rộng $1/2$, cùng hàm Gauss chuẩn.
:::

Những độ lệch rất lớn ấy hầu như không ảnh hưởng đến phần giữa, và phần giữa của các độ lệch chuẩn hoá với 28 sự kiện gần với lời hứa. Trung vị của cả 10 000 giá trị là 0,05, và hai phần ba số đó nằm giữa $-1,17$ và 1,34, so với $-1$ và 1 của hàm Gauss. Vậy ngay cả ở đây các khoảng cũng hơi ngắn. Tính chung, khoảng chứa giá trị thật trong 58 phần trăm số bộ dữ liệu mô phỏng, chứ không phải 68. Với 112 sự kiện, các độ lệch chuẩn hoá theo đúng hàm Gauss ở hình (b).

Điều này nói gì về phép khớp CMS? Khoảng của nó, 123,31 đến 126,05 GeV, cũng đến từ 28 sự kiện. Vậy nó chứa khối lượng thật với cơ hội gần 60 phần trăm hơn là 68, và một kết quả cẩn thận phải nói rõ điều đó.

## Độ chệch của một ước lượng

Trung bình của 20 thời gian phân rã cho $\tau$ đúng về trung bình, như dữ liệu mô phỏng của @sec:lik-maximum đã cho thấy. Tốc độ phân rã $\lambda = 1/\tau$ đến từ cùng hàm hợp lí, và ước lượng của nó là $\hat\lambda = 1/\hat\tau$. Nó có đúng về trung bình không?

Không: với $n$ thời gian phân rã, trung bình của $1/\hat\tau$ bằng $n/(n - 1)$ lần tốc độ thật. Với 5 thời gian, nó cao quá một phần tư. Phép thử `TestRateBias` rút 100 000 bộ 5 thời gian và thấy trung bình của $\hat\tau$ cách 2,197 μs không quá 0,01 μs. Trung bình của $\hat\lambda$ là $1.25/\tau$. Độ chệch giảm như $1/n$, nhanh hơn độ tản mát, vốn giảm như $1/\sqrt{n}$. Vậy với mẫu lớn nó không đáng kể, nhưng với 5 sự kiện thì có.

Khoảng hợp lí không mắc phải rắc rối này. Khoảng của $\lambda$ là khoảng của $\tau$ lộn ngược, và nó chứa tốc độ thật đúng khi khoảng của $\tau$ chứa thời gian sống thật.

## Độ phủ của một số đếm

Với một số đếm đơn lẻ, không cần mô phỏng, vì mỗi số đếm có một xác suất đã biết. Khoảng của số đếm $k$ chứa giá trị trung bình thật $\mu$ khi $\ln L(\mu)$ còn cách đỉnh của nó tại $k$ không quá $1/2$. Vậy xác suất để khoảng chứa $\mu$, tức độ phủ của nó, là tổng các $P(k \mid \mu)$ theo những $k$ ấy:

```go file=examples/F6/likelihood/likelihood.go region=coverage
// Coverage returns the probability that the interval of one Poisson count
// holds the true mean mu. The interval of the count k holds mu when
// ln L(mu) lies within 1/2 of its top, ln L(k), so it need not be found.
func Coverage(mu float64) float64 {
    c := 0.0
    for k := 0; k < int(mu+10*math.Sqrt(mu)+20); k++ {
        if LogPoisson(k, mu) >= LogPoisson(k, float64(k))-0.5 {
            c += math.Exp(LogPoisson(k, mu))
        }
    }
    return c
}
```

::: figure fig:lik-coverage {fig=f6-02-coverage width=1}
Xác suất để khoảng hợp lí của một số đếm Poisson chứa giá trị trung bình thật $\mu$. Đường cong nhảy bậc mỗi khi một đầu mút khoảng của một số đếm nào đó vượt qua $\mu$. Đường nét đứt là 0,683. Với giá trị trung bình dưới 5, độ phủ dao động từ 0,30 đến gần 1; từ 10 đến 20, nó nằm giữa 0,62 và 0,75.
:::

@fig:lik-coverage vẽ kết quả. Lấy $\mu = 1$: số đếm 0 có khoảng từ 0 đến 0,5, không chứa 1. Các số đếm 1 và 2 có khoảng chứa 1, còn số đếm 3 thì không. Vậy độ phủ là $P(1 \mid 1) + P(2 \mid 1) = e^{-1}(1 + \tfrac{1}{2}) = 0.552$. Ngay trên $\mu = 0.5$, số đếm 0 thôi phủ, và độ phủ rơi xuống 0,30. Tại $\mu = 10$ nó là 0,644, và với giá trị trung bình 2000 nó là 0,683. Quy tắc giảm $1/2$ chỉ giữ lời hứa với các số đếm lớn.

## Khi nào nó thất bại

Dữ liệu mô phỏng trả lời một câu hỏi về chính mô hình đã sinh ra nó, và mô hình của ta có phông phẳng và một đỉnh rộng 2 GeV. Nếu phông thật không phẳng, hay độ rộng không phải 2 GeV, dữ liệu mô phỏng không thể cho biết. Muốn kiểm tra điều đó, hãy rút dữ liệu mô phỏng từ một mô hình khác rồi khớp bằng mô hình đầu.

Dữ liệu mô phỏng cũng là số đếm, và chúng cũng tản mát. Độ phủ 0,584 từ 10 000 bộ có độ bất định nhị thức $\sqrt{0.584 \times 0.416/10\,000} = 0.005$. Với số bộ ít hơn mười lần, độ bất định sẽ là 0,016.

Một nghiên cứu bằng dữ liệu mô phỏng cần một giá trị thật để rút, và độ phủ có thể đổi theo giá trị ấy. Các bộ 28 sự kiện đã dùng $s = 0.25$, và với một đỉnh nhỏ hơn, phép khớp sẽ mất đỉnh thường hơn. Một nghiên cứu cẩn thận lặp lại phép mô phỏng trên cả dải giá trị mà dữ liệu cho phép.

::: check chk:lik-toys
1. Một nghìn bộ dữ liệu mô phỏng cho các độ lệch chuẩn hoá có trung bình $-0.3$ và độ lệch chuẩn 1,0. Ước lượng sai ở chỗ nào?
2. Ba thời gian phân rã được đo. Trung bình của $1/\hat\tau$ lớn quá bao nhiêu lần?
3. Độ phủ của khoảng của một số đếm bằng bao nhiêu khi $\mu = 0.3$? Khoảng của 0 và 1 là 0 đến 0,5 và 0,302 đến 2,358.
:::
