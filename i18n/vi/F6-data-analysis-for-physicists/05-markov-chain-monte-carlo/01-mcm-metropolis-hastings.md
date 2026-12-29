---
title: Thuật toán Metropolis-Hastings
source: content/F6-data-analysis-for-physicists/05-markov-chain-monte-carlo/01-mcm-metropolis-hastings.md
source_hash: "99d7f76f"
translator: agent:m1ch08
reviewed_by: ""
---

Một lưới hỏi giá trị của hậu nghiệm ở khắp mọi nơi, còn **Monte Carlo chuỗi Markov**, viết tắt là MCMC, chỉ hỏi nó tại các điểm của một bước đi. Mỗi bước chỉ phụ thuộc vào chỗ bước đi đang đứng, và điều đó làm nó thành một chuỗi Markov. Mục này dựng chuỗi, thử nó trên một hậu nghiệm có công thức, và chỉ ra vì sao nó lấy mẫu đúng mật độ.

## Một bước đi nghe theo hậu nghiệm

Gọi $p(\theta)$ là một hậu nghiệm đã biết sai khác một hằng số: hàm hợp lí nhân tiên nghiệm của @eq:bay-theorem, không có bằng chứng. Chuỗi đứng tại một điểm $\theta_t$ của không gian tham số. Một bước của thuật toán Metropolis gồm ba phần.

1. Đề xuất một điểm $\theta'$ gần $\theta_t$. Ở đây mỗi tọa độ nhận một bước Gauss: $\theta' = \theta_t + s\,z$, với $z$ rút từ $N(0, 1)$ cho mỗi tọa độ.
2. Tính tỉ số $p(\theta')/p(\theta_t)$.
3. Chuyển tới $\theta'$ với xác suất
$$ \alpha = \min\!\left(1, \frac{p(\theta')}{p(\theta_t)}\right) , $$ {#eq:mcm-accept}
và nếu không thì đứng yên. Điểm tiếp theo $\theta_{t+1}$ là $\theta'$ sau một lần chuyển, và là $\theta_t$ sau một lần từ chối.

Bước lên dốc luôn được nhận. Bước xuống dốc thỉnh thoảng mới được nhận: một điểm có hậu nghiệm bằng một nửa được chấp nhận trong một nửa số lần. Vì thế chuỗi leo về phía đỉnh, nhưng không ở lì trên đỉnh. Nó lang thang khắp vùng hậu nghiệm lớn, và xuống các đuôi đúng thường xuyên như xác suất của chúng đòi hỏi.

Tỉ số trong @eq:mcm-accept chứa hậu nghiệm hai lần, nên bằng chứng triệt tiêu. Chính sự triệt tiêu ấy làm MCMC có ích. Bằng chứng là tích phân trên mọi tham số, tức là cái tổng mà lưới của @sec:bay-grid không kham nổi. Chuỗi chỉ cần hàm hợp lí nhân tiên nghiệm, mỗi lần tại một điểm.

Hàm `Metropolis` viết ra ba phần ấy, và nó làm việc với logarit, như lưới đã làm. Phép thử của bước 3 so $\ln u$, với $u$ phân bố đều, với $\ln p(\theta') - \ln p(\theta_t)$:

```go file=examples/F6/mcmc/mcmc.go region=metropolis
// Metropolis runs n steps of the Metropolis algorithm on logPost from x0. Each step proposes
// y = x + step*N(0, 1) in every coordinate and accepts it with the probability min(1, p(y)/p(x)).
// It returns the chain, one point a step, and the number of proposals accepted.
func Metropolis(logPost LogPost, x0, step []float64, n int, rng *rand.Rand) ([][]float64, int) {
    x := append([]float64(nil), x0...)
    lp := logPost(x)
    chain := make([][]float64, n)
    acc := 0
    for t := range chain {
        y := make([]float64, len(x))
        for i := range y {
            y[i] = x[i] + step[i]*rng.NormFloat64()
        }
        ly := logPost(y)
        if math.Log(rng.Float64()) < ly-lp { // the evidence cancels in ly - lp
            x, lp = y, ly
            acc++
        }
        chain[t] = x // a refused step repeats the old point
    }
    return chain, acc
}
```

Phép so sánh ấy chính là bước 3 dưới một dạng khác. Một số đều $u$ rơi xuống dưới $\alpha$ với xác suất $\alpha$, và $\ln u < \ln \alpha$ là cùng một biến cố. Khi $\theta'$ nằm cao hơn, $\ln \alpha$ dương và bước luôn được nhận.

## Một hậu nghiệm có công thức

Lấy 12 số đếm của @sec:bay-theorem với tiên nghiệm phẳng. Hậu nghiệm của giá trị trung bình là $p(\mu) \propto \mu^{12} e^{-\mu}$ với $\mu > 0$. Đó là mật độ gamma có trung bình 13 và độ lệch chuẩn $\sqrt{13} = 3.61$. Logarit của nó là `LogPoisson(12, mu)` trong gói của Chương 2. Phép kiểm thử bọc hàm ấy lại để nó trả về $-\infty$ khi $\mu \le 0$, và chuỗi từ chối mọi bước xuống dưới không.

Phép kiểm thử `TestPoisson` cho chuỗi xuất phát tại $\mu = 12$, với bước $s = 4$. Đề xuất đầu tiên là 10,66, với tỉ số $(10.66/12)^{12} e^{12 - 10.66} = 0.92$, và chuỗi chuyển tới đó. Đề xuất thứ hai là 8,00, với tỉ số 0,46, và chuỗi lại chuyển. Đề xuất thứ ba bị từ chối, nên điểm thứ ba của chuỗi vẫn là 8,00. Sau 100 000 bước, chuỗi đã chấp nhận 66,7 phần trăm số đề xuất. Các con số của nó khớp với công thức:

| Hậu nghiệm của 12 số đếm | Chuỗi | Chính xác |
|---|---|---|
| Trung bình | 12,93 | 13 |
| Độ lệch chuẩn | 3,56 | 3,61 |
| Trung vị | 12,64 | 12,67 |
| Phân vị 16 phần trăm | 9,43 | 9,44 |
| Phân vị 84 phần trăm | 16,37 | 16,56 |

Cũng chuỗi ấy, dừng sau 1000 bước, cho trung bình 12,32, và sau 10 000 bước cho 12,89. Sai số giảm chậm, vì mỗi điểm của chuỗi nằm sát điểm trước nó. Một chuỗi $n$ bước mang ít thông tin hơn $n$ lần rút độc lập, và Chương 6 đo xem ít hơn bao nhiêu.

::: figure fig:mcm-poisson {fig=f6-05-poisson width=1}
Một chuỗi Metropolis trên hậu nghiệm của giá trị trung bình Poisson từ 12 số đếm, với tiên nghiệm phẳng. Chuỗi xuất phát tại $\mu = 12$ và đi những bước có độ rộng 4. (a) Hai trăm bước đầu tiên. Mỗi đoạn nằm ngang là một dãy bước bị từ chối, tổng cộng 70 trong 200 bước. (b) Biểu đồ tần số của 100 000 bước trong các khoảng rộng 0,5, chia tỉ lệ thành mật độ, cùng hậu nghiệm chính xác $\mu^{12} e^{-\mu}/12!$. Chuỗi cho trung bình 12,93 và độ lệch chuẩn 3,56, và chấp nhận 66,7 phần trăm số đề xuất.
:::

Các đoạn nằm ngang trong ô (a) của @fig:mcm-poisson là những lần từ chối, và chúng thuộc về mẫu. Một điểm mà chuỗi đứng yên năm bước thì được tính năm lần. Bỏ các lần lặp đi, thì những điểm hay bị từ chối đề xuất sẽ mất trọng số. Gọi $a(\mu)$ là xác suất để một bước từ $\mu$ được chấp nhận. Khi đó các điểm phân biệt tuân theo $p(\mu)\, a(\mu)$ chứ không phải $p(\mu)$. Với 12 số đếm, $a$ bằng 0,58 tại $\mu = 6$, 0,65 tại 12 và 0,68 tại 20. Nó nhỏ nhất ở $\mu$ nhỏ, nơi nhiều bước rơi xuống dưới không. Các điểm phân biệt có trung bình 13,14 thay vì 13 (@exr:mcm-repeat).

## Vì sao bước đi tìm ra hậu nghiệm

Một chuỗi trên một tập hữu hạn trạng thái làm lập luận trở nên dễ thấy. Gọi $P_{ij}$ là xác suất để chuỗi đi từ trạng thái $i$ sang trạng thái $j$ trong một bước. Ma trận $P$ là *nhân chuyển* của chuỗi, và mỗi hàng của nó có tổng bằng 1. Giả sử chuỗi ở trạng thái $i$ với xác suất $f_i$. Một bước sau, nó ở trạng thái $j$ với xác suất $\sum_i f_i P_{ij}$.

Giả sử nhân chuyển có tính chất
$$ \pi_i P_{ij} = \pi_j P_{ji} \quad \text{với mọi } i, j . $$ {#eq:mcm-balance}
Đây là *cân bằng chi tiết*: trong một chuỗi phân bố theo $\pi$, dòng từ $i$ sang $j$ trong một bước bằng dòng ngược lại. Lấy tổng hai vế theo $i$. Vế phải bằng $\pi_j$, vì hàng $j$ của $P$ có tổng bằng 1, nên
$$ \sum_i \pi_i P_{ij} = \pi_j . $$ {#eq:mcm-stationary}
Một chuỗi phân bố theo $\pi$ vẫn giữ phân bố $\pi$, và phân bố đích là một *phân bố dừng* của nhân chuyển.

Quy tắc Metropolis có cân bằng chi tiết với hậu nghiệm làm phân bố đích. Lấy hai điểm với $p(\theta') < p(\theta)$ và một đề xuất đối xứng $q$, tức là $q(\theta' \mid \theta) = q(\theta \mid \theta')$. Dòng từ $\theta$ sang $\theta'$ là $p(\theta)\, q(\theta' \mid \theta)\, p(\theta')/p(\theta) = p(\theta')\, q(\theta' \mid \theta)$. Bước quay lại luôn được nhận, nên dòng ngược là $p(\theta')\, q(\theta \mid \theta')$. Hai dòng bằng nhau, nên hậu nghiệm là một phân bố dừng của chuỗi.

Hàm `Kernel` dựng ma trận của thuật toán trên một không gian hữu hạn. Nó nhận phân bố đích và một ma trận đề xuất, không nhất thiết đối xứng:

```go file=examples/F6/mcmc/mcmc.go region=kernel
// Kernel returns the transition matrix of the Metropolis-Hastings algorithm on a finite space,
// for the target pi and the proposal matrix q: a move from i to j != i has the probability
// q[i][j] min(1, pi[j] q[j][i] / (pi[i] q[i][j])), and the chain stays at i with the rest.
func Kernel(pi []float64, q [][]float64) [][]float64 {
    n := len(pi)
    p := make([][]float64, n)
    for i := range p {
        p[i] = make([]float64, n)
        stay := 1.0
        for j := range p[i] {
            if j != i && q[i][j] > 0 {
                p[i][j] = q[i][j] * math.Min(1, pi[j]*q[j][i]/(pi[i]*q[i][j]))
                stay -= p[i][j]
            }
        }
        p[i][i] = stay
    }
    return p
}
```

Lấy ba trạng thái với phân bố đích $\pi = (0.5, 0.3, 0.2)$. Từ mỗi trạng thái, đề xuất chọn một trong hai trạng thái còn lại với xác suất $\tfrac12$. Một bước từ trạng thái 1 sang trạng thái 2 được đề xuất trong một nửa số lần. Nó được chấp nhận với xác suất $\min(1, 0.3/0.5) = 0.6$, nên $P_{12} = 0.3$. Phép kiểm thử `TestKernel` nhận được toàn bộ nhân chuyển:
$$ P = \begin{pmatrix} 0.5 & 0.3 & 0.2 \\ 0.5 & 1/6 & 1/3 \\ 0.5 & 0.5 & 0 \end{pmatrix} . $$
Các dòng trong ô (a) của @fig:mcm-balance bằng nhau từng cặp. Với trạng thái 1 và 2, chúng là $\pi_1 P_{12} = 0.5 \times 0.3 = 0.15$ và $\pi_2 P_{21} = 0.3 \times 0.5 = 0.15$. Ô (b) cho chuỗi xuất phát ở trạng thái 3. Sau một bước, nó ở trạng thái 1 hoặc 2, mỗi trạng thái với xác suất $\tfrac12$. Sau hai bước, các xác suất là $(0.5, 0.233, 0.267)$. Sau mười bước, chúng khớp với phân bố đích trong phạm vi $10^{-4}$.

::: figure fig:mcm-balance {fig=f6-05-balance width=1}
Cân bằng chi tiết trên ba trạng thái. Phân bố đích là $\pi = (0.5, 0.3, 0.2)$, và từ mỗi trạng thái, đề xuất chọn một trong hai trạng thái kia với xác suất $\tfrac12$. (a) Các trạng thái cùng xác suất đích của chúng. Mỗi mũi tên mang dòng $\pi_i P_{ij}$ của một bước của nhân chuyển: 0,15 mỗi chiều giữa 1 và 2, và 0,1 mỗi chiều giữa 1 và 3 cũng như giữa 2 và 3. (b) Một chuỗi xuất phát ở trạng thái 3. Xác suất của mỗi trạng thái sau $n$ bước đạt tới phân bố đích (các đường nét đứt) trong phạm vi $10^{-4}$ sau 10 bước.
:::

Tự bản thân tính dừng chưa đưa được chuỗi tới phân bố đích từ mọi điểm xuất phát. Chuỗi còn phải đi được từ mỗi trạng thái tới mọi trạng thái khác, và không được lặp vòng theo một chu kì cố định. Một chuỗi có hai tính chất ấy tiến tới phân bố dừng của nó từ mọi điểm xuất phát, và các trung bình của nó tiến tới các trung bình của phân bố đích. Một bước Gauss tới được mọi điểm, và một bước bị từ chối phá vỡ mọi vòng lặp, nên chuỗi Metropolis có cả hai tính chất trên một hậu nghiệm trơn.

## Những bước không đối xứng

Có những đề xuất không đối xứng. Một giá trị trung bình $\mu$ phải luôn dương, và một bước tự nhiên là nhân nó với một thừa số ngẫu nhiên: $\mu' = \mu\, e^{s z}$. Khi đó một bước từ 10 lên 20 có khả năng xảy ra như một bước từ 10 xuống 5. Các bước đi lên dài hơn các bước đi xuống, và năm 1970 Hastings đã chỉ ra cách bù cho điều đó [@hastings1970]. Xác suất chấp nhận trở thành
$$ \alpha = \min\!\left(1, \frac{p(\theta')\, q(\theta_t \mid \theta')}{p(\theta_t)\, q(\theta' \mid \theta_t)}\right) . $$ {#eq:mcm-hastings}
Cùng lập luận như trên cho cân bằng chi tiết. Thuật toán với tỉ số này là **thuật toán Metropolis-Hastings**. Với một đề xuất đối xứng, hai giá trị của $q$ triệt tiêu, và ta trở lại @eq:mcm-accept.

Với thừa số $e^{sz}$, $\ln \mu'$ có phân bố Gauss quanh $\ln \mu$. Phép đổi biến của @sec:prb-transform cho mật độ của $\mu'$ bằng mật độ Gauss ấy chia cho $\mu'$. Tỉ số của hai đề xuất khi đó là $\mu'/\mu$, và `MetropolisLog` cộng thêm logarit của nó:

```go file=examples/F6/mcmc/mcmc.go region=hastings
// MetropolisLog samples a positive parameter with the proposal y = mu*exp(s*N(0, 1)). This
// proposal is not symmetric: the ratio q(mu | y)/q(y | mu) is y/mu, and the Hastings ratio
// multiplies p(y)/p(mu) by it. With hastings false the chain leaves the factor out.
func MetropolisLog(logPost func(float64) float64, mu0, s float64, n int, hastings bool,
    rng *rand.Rand) ([]float64, int) {
    mu, lp := mu0, logPost(mu0)
    chain := make([]float64, n)
    acc := 0
    for t := range chain {
        y := mu * math.Exp(s*rng.NormFloat64())
        ly := logPost(y)
        r := ly - lp
        if hastings {
            r += math.Log(y / mu)
        }
        if math.Log(rng.Float64()) < r {
            mu, lp = y, ly
            acc++
        }
        chain[t] = mu
    }
    return chain, acc
}
```

Phép kiểm thử `TestHastings` chạy cả hai phiên bản trên 12 số đếm, với $s = 0.5$, qua 100 000 bước từ $\mu = 12$. Có hệ số thì trung bình là 13,005, còn không có nó thì trung bình là 12,031: chuỗi lấy mẫu sai hậu nghiệm. @fig:mcm-hastings cho thấy đó là hậu nghiệm nào. Bỏ $\mu'/\mu$ đi là nhân phân bố đích với $1/\mu$, và $\mu^{11} e^{-\mu}$ có trung bình 12. Đó là hậu nghiệm ứng với tiên nghiệm phẳng theo $\ln \mu$ (@sec:bay-priors). Thiếu hệ số Hastings là đổi tiên nghiệm mà không có lời cảnh báo nào.

::: figure fig:mcm-hastings {fig=f6-05-hastings width=0.8}
Hệ số Hastings cho một đề xuất không đối xứng. Hậu nghiệm của giá trị trung bình Poisson từ 12 số đếm, với tiên nghiệm phẳng, được lấy mẫu bằng đề xuất $\mu' = \mu\, e^{0.5 z}$, qua 100 000 bước từ $\mu = 12$. Có hệ số $\mu'/\mu$ (màu nhấn), biểu đồ tần số theo đúng $\mu^{12} e^{-\mu}/12!$, có trung bình 13. Không có nó (màu đen), chuỗi theo $\mu^{11} e^{-\mu}/11!$, có trung bình 12, tức hậu nghiệm ứng với tiên nghiệm phẳng theo $\ln \mu$. Hai đường cong là các mật độ chính xác.
:::

## Các siêu tân tinh

Bây giờ lấy hậu nghiệm của Chương 4, với các tiên nghiệm phẳng. Các tham số của nó là độ dời $\Delta$ và độ giảm tốc $q_0$ của 955 siêu tân tinh trong DES-SN5YR có dịch chuyển đỏ dưới $z = 0.5$. `SNPost` bọc hàm hợp lí của @sec:bay-grid thành một hàm của một điểm. Mỗi bước của chuỗi lấy tổng qua 955 siêu tân tinh một lần.

Phép kiểm thử `TestSN` cho chuỗi xuất phát tại trung bình của lưới, $(0.0317, -0.449)$. Bước theo mỗi tham số bằng $2.38/\sqrt{2}$ lần độ lệch chuẩn của nó trên lưới, tức 0,0138 cho $\Delta$ và 0,0454 cho $q_0$. @sec:mcm-tuning giải thích thừa số ấy. Chuỗi đi 100 000 bước và chấp nhận 21,4 phần trăm trong số đó. Các con số của nó khớp với lưới:

| Hậu nghiệm của $\Delta$ và $q_0$ | Chuỗi | Lưới |
|---|---|---|
| $\Delta$ | $0.0317 \pm 0.0082$ | $0.0317 \pm 0.0082$ |
| $q_0$ | $-0.449 \pm 0.027$ | $-0.449 \pm 0.027$ |
| Hệ số tương quan | 0,837 | 0,835 |

::: figure fig:mcm-path {fig=f6-05-path width=1}
Một chuỗi Metropolis trên hậu nghiệm của $\Delta$ và $q_0$ từ 955 siêu tân tinh có dịch chuyển đỏ dưới $z = 0.5$. Hai đường cong bao 68 và 95 phần trăm hậu nghiệm trên lưới của Chương 4. (a) Bốn mươi bước đầu tiên từ trung bình $(0.0317, -0.449)$, với bước bằng $2.38/\sqrt{2}$ lần độ lệch chuẩn của mỗi tham số. Mỗi chấm là một điểm mới của chuỗi. Một bước bị từ chối không thêm chấm nào, và 33 trong 40 đề xuất đã bị từ chối. (b) Cứ hai mươi điểm lấy một, trong 100 000 bước. Cả 5000 chấm lấp đầy các đường cong của lưới.
:::

Ô (a) của @fig:mcm-path cho thấy bước đi. Trong 40 bước, chuỗi chỉ di chuyển 7 lần, và mỗi lần chỉ đi một phần nhỏ bề rộng của hậu nghiệm. Ô (b) vẽ cứ hai mươi điểm lấy một. Đám điểm nghiêng đúng như lưới. Chuỗi không biết gì về hệ số tương quan, vậy mà vẫn tìm ra nó.

Với hai chiều, lưới rẻ hơn: 15 360 lần tính so với 100 000. Chuỗi thắng khi số tham số tăng lên: với hai mươi độ dời của @fig:mcm-opening, cũng 100 000 bước ấy là đủ. Với một phân bố đích Gauss có các tham số độc lập, số bước cần thiết tăng gần như tỉ lệ với số tham số $d$ [@roberts1997]. Lưới tăng theo $100^d$. Cỡ bước quyết định điều đó, và nó là đề tài của mục sau.

::: check chk:mcm-metropolis-hastings
1. Một chuỗi đứng tại một điểm có $\ln p = -3.2$ và đề xuất một điểm có $\ln p = -4.0$. Nó chuyển đi với xác suất bao nhiêu?
2. Vì sao thuật toán Metropolis không bao giờ cần đến bằng chứng của định lí Bayes?
3. Trong ví dụ ba trạng thái, $P_{23}$, xác suất của một bước từ trạng thái 2 sang trạng thái 3, bằng bao nhiêu?
:::
