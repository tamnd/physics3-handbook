---
title: Cực đại của hàm hợp lí
source: content/F6-data-analysis-for-physicists/02-likelihood/02-lik-maximum.md
source_hash: "51eeea62"
translator: agent:m1ch08
reviewed_by: ""
---

Hai mươi muon dừng lại trong một khối kim loại rồi phân rã, và một đồng hồ ghi lại mỗi hạt sống được bao lâu. Hai mươi thời gian ấy cho thời gian sống bằng bao nhiêu, và đó có phải một ước lượng tốt không?

## Số đếm tốt nhất chính là số đếm

Hãy bắt đầu với máy đếm của @sec:lik-function. Logarit hàm hợp lí của nó là
$$ \ln L(\mu) = k \ln\mu - \mu - \ln k! . $$
Ở đỉnh của một đường cong trơn, độ dốc bằng không. Đạo hàm là $k/\mu - 1$, và nó bằng không tại $\mu = k$. Đạo hàm bậc hai, $-k/\mu^2$, âm, nên đây là một cực đại chứ không phải cực tiểu. Với 12 số đếm, giá trị trung bình tốt nhất là 12, như @fig:lik-poisson-12 đã cho thấy.

Giá trị của tham số làm cho hàm hợp lí lớn nhất là **ước lượng hợp lí cực đại**, kí hiệu $\hat\theta$:
$$ L(\hat\theta) \ge L(\theta) \quad \text{với mọi } \theta . $$ {#eq:lik-mle}
Với một số đếm, nó cho $\hat\mu = k$, đúng như ai cũng đoán. Phương pháp này tỏ ra có giá trị ở những bài toán khó đoán hơn.

## Thời gian sống của muon

::: example ex:lik-muon (Thời gian sống từ 20 thời điểm phân rã)
Một máy tính rút 20 thời gian phân rã từ mật độ hàm mũ với $\tau = 2.197$ μs, thời gian sống của muon [@navas2024]. Các thời gian, tính bằng μs, là

| thời gian 1 đến 5 | 3,11 | 3,79 | 0,79 | 1,96 | 7,49 |
| --- | --- | --- | --- | --- | --- |
| thời gian 6 đến 10 | 2,17 | 0,61 | 0,61 | 2,53 | 1,10 |
| thời gian 11 đến 15 | 0,46 | 3,73 | 1,82 | 0,14 | 2,82 |
| thời gian 16 đến 20 | 1,07 | 2,98 | 4,91 | 2,91 | 0,00 |

Muon cuối cùng phân rã chưa đầy 0,005 μs sau khi tới. Hãy tìm ước lượng hợp lí cực đại của $\tau$.

*Ước lượng.* Các thời gian trải từ 0 đến 7,5 μs, và khoảng một nửa nằm dưới 2,2 μs. Đáp số hẳn ở gần 2 μs.

*Giải.* Theo @eq:lik-log, logarit hàm hợp lí là
$$ \ln L(\tau) = \sum_{i=1}^{n} \left( -\ln\tau - \frac{t_i}{\tau} \right) = -n \ln\tau - \frac{1}{\tau} \sum_{i=1}^{n} t_i . $$
Đạo hàm của nó là $-n/\tau + \sum t_i/\tau^2$. Cho đạo hàm bằng không rồi nhân với $\tau^2/n$, ta được
$$ \hat\tau = \frac{1}{n} \sum_{i=1}^{n} t_i = \bar{t} . $$ {#eq:lik-lifetime}
Thời gian sống tốt nhất là trung bình của các thời gian. Tổng 20 thời gian là 45,0 μs, nên $\hat\tau = 2.25$ μs, cao hơn ước lượng của ta một chút.

*Kiểm tra.* Ước lượng cao hơn giá trị thật 0,05 μs. Khoảng cách ấy có hợp lí không? Phép kiểm thử dưới đây rút rất nhiều bộ 20 thời gian, và các ước lượng của chúng dao động khoảng 0,49 μs. Vậy 0,05 μs chỉ là một phần nhỏ của mức dao động thông thường.
:::

Trung bình không phải cách đoán duy nhất, và trung vị của 20 thời gian là 2,1 μs. Nhưng trung vị của phân bố hàm mũ nằm ở $\tau \ln 2$ chứ không ở $\tau$, nên trung vị cần thêm một bước hiệu chỉnh. Hàm hợp lí cho ước lượng đúng mà không cần bước đó.

Phương pháp này tốt đến đâu? Một mẫu duy nhất không trả lời được, nên phép kiểm thử chạy nó trên 10 000 mẫu mô phỏng, mỗi mẫu 20 thời gian với $\tau$ đã biết:

```go file=examples/F6/likelihood/likelihood_test.go region=toys
// Toy experiments of 20 decay times of known mean: the estimate scatters
// about tau with the standard deviation tau/sqrt(20).
func TestLifetimeToys(t *testing.T) {
    r := rand.New(rand.NewPCG(5, 5))
    const tau, n, toys = 2.197, 20, 10000
    var s, s2 float64
    for i := 0; i < toys; i++ {
        e := Lifetime(Times(n, tau, r))
        s += e
        s2 += e * e
    }
    mean := s / toys
    sd := math.Sqrt(s2/toys - mean*mean)
    near(t, "mean of the estimates", mean, tau, 3*tau/math.Sqrt(n*toys))
    near(t, "spread of the estimates", sd, tau/math.Sqrt(n), 0.03*tau/math.Sqrt(n))
}
```

Trung bình các ước lượng bằng 2,197 μs, giá trị thật, trong phạm vi dao động của chúng. Độ lệch chuẩn của chúng là $\tau/\sqrt{20} = 0.49$ μs. Đó là độ phân tán của trung bình 20 giá trị có độ lệch chuẩn $\tau$, như ở @sec:dis-clt. Vậy một bộ 20 muon xác định thời gian sống với độ chính xác khoảng 20 phần trăm.

## Hàm điểm

Độ dốc của logarit hàm hợp lí có tên riêng. **Hàm điểm** là
$$ S(\theta) = \frac{\mathrm{d} \ln L}{\mathrm{d}\theta} . $$ {#eq:lik-score}
Tại cực đại, hàm điểm bằng không. Với máy đếm, $S(\mu) = k/\mu - 1$, còn với thời gian sống, $S(\tau) = -n/\tau + \sum t_i/\tau^2$. Vì $\ln L$ là tổng theo các sự kiện, mỗi sự kiện góp một số hạng riêng vào hàm điểm.

Hàm điểm còn một tính chất mà các chương sau sẽ dùng: lấy trung bình trên nhiều tập dữ liệu rút tại $\theta$ thật, nó bằng không. Với máy đếm, trung bình của $k$ là $\mu$, nên trung bình của $k/\mu - 1$ bằng 0. @exr:lik-score-mean chứng tỏ điều này đúng với mọi mật độ có miền xác định không phụ thuộc $\theta$.

## Khi không công thức nào cho ra đỉnh

Đỉnh Z của Chương 1 có 47 sự kiện từ 80 đến 100 GeV. Đường phổ tự nhiên của nó là phân bố Breit-Wigner của @sec:prb-transform, với độ rộng toàn phần $\Gamma = 2.4955$ GeV [@navas2024]. Tâm $M$ của nó ở đâu? Lấy mật độ của một khối lượng là
$$ f(m \mid M) = \frac{\Gamma/2\pi}{(m - M)^2 + \Gamma^2/4} . $$
Lấy logarit rồi đạo hàm theo $M$, ta được hàm điểm:
$$ S(M) = \sum_{i=1}^{n} \frac{2(m_i - M)}{(m_i - M)^2 + \Gamma^2/4} . $$ {#eq:lik-bw-score}
Quy đồng mẫu số, phương trình $S(M) = 0$ trở thành một đa thức bậc 93 theo $M$. Không có công thức nào cho nghiệm của nó.

Thay vào đó, phương pháp Newton của @sec:rts-newton tìm nghiệm: mỗi bước đi theo tiếp tuyến của hàm điểm xuống tới không:
$$ M_{j+1} = M_j - \frac{S(M_j)}{S'(M_j)} . $$
Đây chính là @eq:rts-newton-min áp dụng cho $\ln L$, vì $S$ là đạo hàm bậc nhất của nó và $S'$ là đạo hàm bậc hai. Hàm `PeakScore` của gói trả về $S$ và $S'$, còn `Newton` thực hiện các bước:

```go file=examples/F6/likelihood/likelihood.go region=newton
// Newton finds a zero of the score s, whose derivative is ds, starting
// from x. It stops when a step is below tol times x, and returns the zero
// and the number of steps.
func Newton(s, ds func(float64) float64, x, tol float64) (float64, int, error) {
    for n := 1; n <= 50; n++ {
        d := ds(x)
        if d == 0 || math.IsNaN(d) {
            return x, n, errors.New("likelihood: zero or undefined derivative")
        }
        step := s(x) / d
        x -= step
        if math.Abs(step) < tol*math.Abs(x) {
            return x, n, nil
        }
    }
    return x, 50, errors.New("likelihood: no convergence in 50 steps")
}
```

Một điểm xuất phát tốt là trung vị của các khối lượng, 90,68 GeV, vì các sự kiện xa ở hai đuôi Breit-Wigner hầu như không làm nó dịch chuyển. Hình (b) của @fig:lik-newton vẽ các bước. Bước đầu tới 90,463 GeV, bước hai tới 90,478 GeV, và bước ba dịch chưa tới 0,0001 GeV. Tại 90,478 GeV hàm điểm bằng không và độ dốc của nó âm, nên $\ln L$ đạt cực đại. Ước lượng là $\hat M = 90.48$ GeV.

::: figure fig:lik-newton {fig=f6-02-newton width=1}
Phương pháp Newton trên hàm điểm của đỉnh Z, $S(M)$ của @eq:lik-bw-score cho 47 sự kiện từ 80 đến 100 GeV. (a) Xuất phát từ 96 GeV, các tiếp tuyến dẫn tới 92,96 GeV rồi tới 85,27 GeV, nơi hàm điểm gần như nằm ngang; bước tiếp theo ra khỏi hình. (b) Xuất phát từ trung vị, 90,68 GeV, các bước tới 90,463 GeV và 90,478 GeV, nghiệm của hàm điểm.
:::

## Khi nào nó thất bại

Hãy cho cùng phương pháp ấy xuất phát từ 96 GeV, như ở hình (a) của @fig:lik-newton. Tiếp tuyến đầu tiên dẫn tới 92,96 GeV, vượt qua nghiệm, và tiếp tuyến thứ hai tới 85,27 GeV, nơi đường cong gần như phẳng. Ở đó tiếp tuyến gần như nằm ngang và cắt trục không ở rất xa, quá 6000 GeV, và phương pháp không bao giờ quay lại.

Nguyên nhân nằm ở hình dạng của hàm điểm. Mỗi sự kiện góp vào một cái bướu, và xa tâm các bướu tạo thành những chỗ gợn. Ở đó $S'$ có thể dương hoặc gần bằng không, nên $\ln L$ không có dạng một ngọn đồi. Phương pháp Newton tin vào tiếp tuyến tại chỗ, và một chỗ gợn đẩy nó đi sai hướng.

Ba thói quen giúp tránh điều này. Hãy xuất phát từ một giá trị mà các sự kiện ở xa hầu như không làm dịch chuyển, như trung vị, và cuối cùng kiểm tra rằng $S$ bằng không còn $S'$ âm. Hãy nhìn $\ln L$ trên một lưới điểm một lần, để thấy đỉnh vừa tìm được là đỉnh cao nhất. Phép kiểm thử của gói cho mỗi đỉnh trong 2000 đỉnh mô phỏng xuất phát từ trung vị của nó, rồi kiểm tra hàm điểm và độ dốc ở cuối.

Ước lượng 90,48 GeV thấp hơn khối lượng của Z, 91,19 GeV, khoảng 0,7 GeV, và mô hình đã bỏ qua độ phân giải của máy dò. Một khoảng chênh 0,7 GeV với 47 sự kiện có đáng ngạc nhiên không là câu hỏi dành cho các khoảng tin cậy ở phần sau của chương này.

::: check chk:lik-maximum
1. Ba lần chạy cùng thời lượng cho 3, 5 và 4 số đếm. Ước lượng hợp lí cực đại của giá trị trung bình chung của chúng là bao nhiêu?
2. Ba muon phân rã sau 1, 2 và 6 μs. $\hat\tau$ bằng bao nhiêu?
3. Tại 90,68 GeV, hàm điểm của đỉnh Z bằng $-1.342$ GeV⁻¹ và độ dốc của nó bằng $-6.181$ GeV⁻². Một bước Newton dẫn tới đâu?
:::
