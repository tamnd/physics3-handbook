---
title: Các mẫu có tương quan
source: content/F6-data-analysis-for-physicists/06-monte-carlo-errors/01-mce-autocorrelation.md
source_hash: "eb73edad"
translator: agent:m1ch08
reviewed_by: ""
---

Sai số của trung bình của $N$ lần rút độc lập là $\sigma/\sqrt{N}$. Các điểm của một chuỗi thì không độc lập, vì mỗi bước bắt đầu ở nơi bước trước kết thúc. Mục này đo xem các điểm tương quan với nhau mạnh đến đâu, rồi cộng các tương quan lại thành một con số, thời gian tự tương quan tích phân. Con số ấy cho sai số của trung bình.

## Phương sai của một trung bình có tương quan

Gọi $x_1, \dots, x_N$ là các điểm của một chuỗi đã quên điểm xuất phát, mỗi điểm có cùng trung bình $\mu$ và cùng phương sai $\sigma^2$. Hiệp phương sai của hai điểm chỉ phụ thuộc vào khoảng cách $k$ giữa chúng dọc theo chuỗi. Hàm tự tương quan của chuỗi thời gian trong math3:C5 là
$$ \rho(k) = \frac{\operatorname{Cov}(x_t, x_{t+k})}{\sigma^2} , $$ {#eq:mce-rho}
với $\rho(0) = 1$. Phương sai của trung bình $\bar x$ là tổng của mọi hiệp phương sai, chia cho $N^2$. Trong $N^2$ cặp điểm, có $N$ cặp ở khoảng cách 0 và $2(N - k)$ cặp ở khoảng cách $k$, nên
$$ \operatorname{Var}(\bar x) = \frac{\sigma^2}{N} \left[ 1 + 2 \sum_{k=1}^{N-1} \left(1 - \frac{k}{N}\right) \rho(k) \right] . $$ {#eq:mce-var-mean}
Với các lần rút độc lập, mọi $\rho(k)$ với $k \ge 1$ đều bằng không, và biểu thức trong ngoặc bằng 1. Với một chuỗi, biểu thức trong ngoặc lớn hơn 1, vì các điểm kề nhau có tương quan dương.

Trong một chuỗi dài, $\rho(k)$ đã tắt hẳn từ lâu trước khi $k$ tiến gần tới $N$. Ở bất cứ đâu mà $\rho$ chưa thể bỏ qua, thừa số $1 - k/N$ đều gần bằng 1. Khi đó
$$ \operatorname{Var}(\bar x) = \frac{2 \tau_\mathrm{int}\, \sigma^2}{N} , \qquad \tau_\mathrm{int} = \frac12 + \sum_{k=1}^{\infty} \rho(k) . $$ {#eq:mce-tauint}
Số $\tau_\mathrm{int}$ là *thời gian tự tương quan tích phân*, tính bằng số bước, và sai số của trung bình là $\sigma \sqrt{2\tau_\mathrm{int}/N}$. Chuỗi cho cùng sai số như $N/(2\tau_\mathrm{int})$ lần rút độc lập, và con số này là **cỡ mẫu hiệu dụng** của nó. Các lần rút độc lập có $\tau_\mathrm{int} = \tfrac12$, và cỡ mẫu hiệu dụng của chúng là $N$.

Số một phần hai trong @eq:mce-tauint là quy ước của Sokal [@sokal1997], và chương này theo quy ước ấy. Nhiều nhà thống kê, cũng như chương trình `emcee`, gọi $1 + 2\sum_k \rho(k)$ là thời gian tự tương quan, gấp đôi thời gian của chúng ta. Cỡ mẫu hiệu dụng của họ là $N$ chia cho thời gian của họ, vẫn đúng bằng con số của chúng ta. Hãy kiểm tra xem một chương trình dùng quy ước nào trước khi so sánh các thời gian.

## Chuỗi AR(1)

Có một chuỗi mà hàm tự tương quan được biết chính xác, và nó dùng để kiểm tra mọi phương pháp của chương này. Chuỗi AR(1), tức chuỗi tự hồi quy bậc 1, lấy mỗi điểm từ điểm ngay trước nó:
$$ x_t = \phi\, x_{t-1} + \sqrt{1 - \phi^2}\; z_t , $$ {#eq:mce-ar1}
với mỗi $z_t$ rút từ $N(0, 1)$. Thừa số $\sqrt{1 - \phi^2}$ giữ phương sai bằng 1: nếu $x_{t-1}$ có phương sai 1 thì $x_t$ có phương sai $\phi^2 + (1 - \phi^2) = 1$. Hàm `AR1` rút điểm đầu tiên từ $N(0, 1)$, nên chuỗi không cần giai đoạn khởi động:

```go file=examples/F6/mcerr/mcerr.go region=ar1
// AR1 returns n steps of the chain x_t = phi x_(t-1) + sqrt(1 - phi^2) z_t, with each z_t from N(0, 1). The
// first point is drawn from N(0, 1), so every point has the mean 0 and the variance 1, and two points k steps
// apart have the correlation phi^k.
func AR1(n int, phi float64, rng *rand.Rand) []float64 {
    x := make([]float64, n)
    c := math.Sqrt(1 - phi*phi)
    v := rng.NormFloat64()
    for t := range x {
        if t > 0 {
            v = phi*v + c*rng.NormFloat64()
        }
        x[t] = v
    }
    return x
}
```

Nhân @eq:mce-ar1 với $x_{t-1}$ rồi lấy trung bình. Nhiễu $z_t$ độc lập với $x_{t-1}$, nên $\operatorname{Cov}(x_t, x_{t-1}) = \phi$, và lặp lại bước ấy cho $\rho(k) = \phi^k$. Tổng trong @eq:mce-tauint là một cấp số nhân:
$$ \tau_\mathrm{int} = \frac12 + \frac{\phi}{1 - \phi} = \frac{1 + \phi}{2(1 - \phi)} . $$ {#eq:mce-tau-ar1}
Với $\phi = 0.9$, giá trị này là 9,5 bước. Sai số của trung bình bằng $\sqrt{19} = 4.36$ lần $\sigma/\sqrt{N}$, và một triệu bước chỉ đáng giá 52 600 lần rút độc lập. Với $\phi = 0.98$, thời gian là 49,5 bước, và sai số tăng theo thừa số $\sqrt{99} = 9.95$. Đó chính là thừa số mười trong @fig:mce-opening.

::: figure fig:mce-ar1 {fig=f6-06-ar1 width=1}
Ba chuỗi AR(1) qua 500 bước đầu tiên, mỗi chuỗi có trung bình 0 và phương sai 1. Trên cùng: $\phi = 0$, các lần rút độc lập, $\tau_\mathrm{int} = 0.5$. Ở giữa: $\phi = 0.9$, $\tau_\mathrm{int} = 9.5$. Dưới cùng: $\phi = 0.99$, $\tau_\mathrm{int} = 99.5$. Các đường nét đứt là trung bình và hai độ lệch chuẩn về mỗi phía.
:::

@fig:mce-ar1 cho thấy ba chuỗi có cùng trung bình và phương sai. Với $\phi = 0$, các điểm độc lập, và vết là một dải dày đặc. Với $\phi = 0.9$, vết dao động thành những nhịp nhỏ dài chừng mười bước, còn với $\phi = 0.99$ các nhịp kéo dài chừng một trăm bước. Chuỗi ấy nằm lì ở một phía của số không trong những quãng dài, và trung bình của 500 bước của nó kém chắc chắn hơn nhiều.

## Đo sự tự tương quan

Một chuỗi thực không đi kèm sẵn $\rho(k)$ của nó, và chính chuỗi phải cho ra hàm ấy. Ước lượng thay hiệp phương sai bằng một trung bình dọc theo chuỗi:
$$ \hat\rho(k) = \frac{\hat C(k)}{\hat C(0)} , \qquad \hat C(k) = \frac{1}{N} \sum_{t=1}^{N-k} (x_t - \bar x)(x_{t+k} - \bar x) . $$ {#eq:mce-rho-hat}
Tổng có $N - k$ số hạng nhưng được chia cho $N$, và điều này làm cho các độ trễ xa, nơi chỉ còn ít cặp, nhỏ hơn và ít nhiễu hơn. Hàm `Autocorr` tính $\hat\rho(k)$ cho mỗi độ trễ tới `kmax`:

```go file=examples/F6/mcerr/mcerr.go region=autocorr
// Autocorr returns the autocorrelation rho(k) of x for k = 0, 1, ..., kmax. It sums (x_t - m)(x_(t+k) - m)
// over the n - k pairs and divides by n, as Sokal does, then by the same sum for k = 0. Dividing by n, not by
// n - k, keeps the far lags, where few pairs are left, from adding noise.
func Autocorr(x []float64, kmax int) []float64 {
    d := centre(x)
    rho := make([]float64, kmax+1)
    for k := range rho {
        rho[k] = lagged(d, k) / lagged(d, 0)
    }
    return rho
}
```

Phép kiểm thử `TestAR1Chain` chạy chuỗi AR(1) với $\phi = 0.9$ trong $2^{20} = 1\,048\,576$ bước. Các ước lượng bám sát $0.9^k$. Chúng cho $\hat\rho(1) = 0.8996$ so với 0,9, $\hat\rho(10) = 0.3453$ so với 0,3487, và $\hat\rho(40) = 0.0107$ so với 0,0148. Ô (b) của @fig:mce-acf vẽ cùng các giá trị ấy theo thang logarit. Từ độ trễ 15 trở đi, ước lượng nằm dưới đường chính xác từ 0,002 đến 0,005. Khoảng hở này hiện rõ trên thang logarit khi $0.9^k$ xuống dưới 0,05, gần độ trễ 28. Khoảng hở là nhiễu: mỗi $\hat\rho(k)$ là một trung bình dọc theo chuỗi, và tự nó có sai số cỡ $\sqrt{2\tau_\mathrm{int}/N} = 0.004$. Sai số của các độ trễ kề nhau tương quan mạnh với nhau, vì cả hai tổng chạy trên cùng một đoạn của chuỗi. Vì thế ước lượng trôi về một phía của đường chính xác chứ không tản mát quanh nó.

::: figure fig:mce-acf {fig=f6-06-acf width=1}
Hàm tự tương quan của một chuỗi AR(1) gồm $2^{20}$ bước với $\phi = 0.9$. (a) Ước lượng $\hat\rho(k)$ của @eq:mce-rho-hat vẽ bằng các chấm, và giá trị chính xác $0.9^k$ vẽ bằng đường liền, cho các độ trễ tới 60. (b) Cũng các giá trị ấy theo thang logarit, ở đây các ước lượng dưới 0,001 không được vẽ. Ước lượng bám theo đường liền xuống tới khoảng 0,05, gần độ trễ 28. Quá đó, ước lượng chạy dưới đường liền tới 0,005, tức là nhiễu của chuỗi.
:::

## Cửa sổ của Sokal

Thời gian $\tau_\mathrm{int}$ là tổng của mọi $\rho(k)$, nhưng cộng tất cả các $\hat\rho(k)$ lại thì không được. Mỗi độ trễ xa gần như không thêm vào điều gì thật mà lại thêm một ít nhiễu. Madras và Sokal đã chỉ ra rằng tổng tới độ trễ $W$ có phương sai
$$ \operatorname{Var}\big(\hat\tau(W)\big) \approx \frac{2(2W + 1)}{N}\, \tau_\mathrm{int}^2 , $$ {#eq:mce-tau-error}
tăng theo $W$ [@madras1988]. Công thức đúng với những cửa sổ dài so với $\tau_\mathrm{int}$ và ngắn so với $N$, và trong khoảng ấy nhiễu tăng theo cửa sổ. Tổng đầy đủ thì không cho biết điều gì cả, vì nó luôn bằng không. Các độ lệch $x_t - \bar x$ có tổng bằng không, nên bình phương của tổng ấy cũng bằng không. Bình phương ấy là $N\hat C(0) + 2N \sum_{k=1}^{N-1} \hat C(k)$, nên $\tfrac12 + \sum_{k=1}^{N-1} \hat\rho(k) = 0$ với mọi chuỗi (@exr:mce-sum-zero). Dừng quá sớm thì hỏng theo hướng ngược lại, vì nó bỏ sót tương quan thật: với chuỗi AR(1), các độ trễ sau $W$ chứa $\phi^{W+1}/(1 - \phi)$.

Lời giải của Sokal là một cửa sổ lớn dần theo chính thời gian mà nó đo [@sokal1997]. Cộng $\hat\rho(k)$ tới $W$, và dừng ở $W$ đầu tiên thỏa $W \ge c\, \hat\tau(W)$. Sokal nhận xét rằng $c$ gần 4 là đủ khi $\rho$ gần với một hàm mũ thuần túy, vì khi đó phần đuôi bị bỏ sót vào khoảng $\mathrm{e}^{-4}$, tức 2 phần trăm của $\tau_\mathrm{int}$. Khi $\rho$ có một phần đuôi giảm chậm hơn hàm mũ, ông khuyên dùng $c$ ít nhất là 6, và có thể tới 10. Các chuỗi của chương này có $\rho$ gần với hàm mũ, nên chương chọn $c = 5$. Khi đó phần đuôi bị bỏ sót nhỏ hơn một phần trăm của $\tau_\mathrm{int}$, mà nhiễu vẫn nhỏ. Hàm `TauInt` áp dụng quy tắc này:

```go file=examples/F6/mcerr/mcerr.go region=tauint
// TauInt returns the integrated autocorrelation time tau = 1/2 + rho(1) + ... + rho(W) of x, and the window W:
// the smallest W with W >= c tau(W), the automatic window of Sokal. A window much shorter than tau misses
// correlation; a window much longer adds the noise of the far lags. Sokal finds c near 4 enough for an
// exponential rho, and advises at least 6, up to 10, for a slower tail. The chapter takes c = 5.
func TauInt(x []float64, c float64) (tau float64, w int) {
    d := centre(x)
    c0 := lagged(d, 0)
    tau = 0.5
    for w = 1; w < len(d)/4; w++ {
        tau += lagged(d, w) / c0
        if float64(w) >= c*tau {
            break
        }
    }
    return tau, w
}
```

Trên chuỗi AR(1) với $c = 5$, cửa sổ dừng ở $W = 47$ với $\hat\tau = 9.278$. @eq:mce-tau-error cho ước lượng này sai số 0,125, nên chuỗi cho $\tau_\mathrm{int} = 9.28 \pm 0.13$, so với giá trị chính xác 9,5. Phần đuôi sau độ trễ 47 chiếm $9 \times 0.9^{47} = 0.064$ bước trong thời gian chính xác. Phần còn lại của khoảng chênh, hơn một sai số một chút, là nhiễu của chuỗi này. @fig:mce-window vẽ tổng khi cửa sổ lớn dần. Tổng leo lên dọc theo đường cong chính xác, rồi lang thang giữa 8,96 và 9,34 với các cửa sổ từ 50 đến 400. Khi cửa sổ đã vượt quá $5\tau_\mathrm{int}$, một cửa sổ dài hơn chỉ thêm nhiễu.

::: figure fig:mce-window {fig=f6-06-window width=1}
Tổng $\hat\tau(W) = \tfrac12 + \sum_{k=1}^{W} \hat\rho(k)$ cho chuỗi AR(1) của @fig:mce-acf, theo cửa sổ $W$ từ 1 đến 400 (các chấm), và tổng chính xác $\tfrac12 + 9(1 - 0.9^W)$ (đường liền). Đường nét đứt là giá trị chính xác $\tau_\mathrm{int} = 9.5$. Đường đi lên là $W/5$. Cửa sổ của Sokal là $W$ đầu tiên mà tại đó tổng rơi xuống dưới đường này, $W = 47$, với $\hat\tau = 9.278$.
:::

Khi đã có thời gian, sai số suy ra từ @eq:mce-tauint. Hàm `ErrMean` cho sai số ấy:

```go file=examples/F6/mcerr/mcerr.go region=errmean
// ErrMean returns the error of the mean of a chain x with the integrated time tau: sqrt(2 tau / n) times its
// standard deviation. The chain counts as n/(2 tau) independent draws, its effective sample size.
func ErrMean(x []float64, tau float64) float64 {
    return SD(x) * math.Sqrt(2*tau/float64(len(x)))
}
```

Chuỗi có trung bình $-0.0030$ và độ lệch chuẩn 0,9976. Sai số tính từ $\hat\tau$ là 0,0042, so với giá trị chính xác $\sqrt{19/2^{20}} = 0.00426$. Trung bình nằm cách giá trị thật 0 một khoảng 0,7 sai số. Công thức $\sigma/\sqrt{N}$ sẽ cho 0,00097 và đặt trung bình thật cách xa ba lần sai số của nó.

Sai số từ $\hat\tau$ có đứng vững hết chuỗi này đến chuỗi khác không? Phép kiểm thử `TestToys` chạy 400 chuỗi AR(1) gồm 16 384 bước với $\phi = 0.9$. Độ tản mát của 400 trung bình của chúng là 0,0340, tức sai số thật của một trung bình, và giá trị chính xác từ @eq:mce-var-mean cũng là 0,0340. Sai số từ $\hat\tau$, lấy trung bình trên các chuỗi, là 0,0339. Sai số ngây thơ $\sigma/\sqrt{N}$ là 0,0078, chỉ bằng 1/4,4 giá trị đó.

## Hai chuỗi ở phần mở đầu

Cùng phương pháp ấy cho các sai số của @fig:mce-opening. @fig:mce-poisson-acf vẽ hàm tự tương quan của mỗi chuỗi. Chuỗi đã chỉnh, với bước có độ rộng 8, có $\hat\rho(1) = 0.65$, và tương quan của nó mất hẳn trước độ trễ 10. Cửa sổ của nó là 12 bước và $\hat\tau = 2.39$, nên một triệu bước đáng giá 209 000 lần rút độc lập và sai số của trung bình là 0,0079.

Chuỗi rụt rè, với bước có độ rộng 0,35, có $\hat\rho(1) = 0.9955$. Tương quan của nó chỉ giảm còn một nửa ở gần độ trễ 160, và còn 0,02 ở gần độ trễ 1000. Cửa sổ của nó là 1205 bước và $\hat\tau = 241$, nên một triệu bước chỉ đáng giá 2075 lần rút và sai số là 0,079. Tỉ số của hai sai số là $\sqrt{241/2.39} = 10.0$. Hai chuỗi tốn như nhau, mỗi chuỗi một triệu lần tính hậu nghiệm, nhưng với chừng ấy, chuỗi đã chỉnh mua được lượng thông tin gấp một trăm lần.

::: figure fig:mce-poisson-acf {fig=f6-06-poisson-acf width=1}
Hàm tự tương quan $\hat\rho(k)$ của hai chuỗi trong @fig:mce-opening, theo độ trễ trên thang logarit từ 1 đến 5000. Chuỗi đã chỉnh (bước có độ rộng 8) mất tương quan trong vòng 10 bước, và $\hat\tau$ của nó là 2,39. Chuỗi rụt rè (bước có độ rộng 0,35) giữ một nửa tương quan trong 160 bước, và $\hat\tau$ của nó là 241. Các vạch đánh dấu là cửa sổ của Sokal, ở độ trễ 12 và 1205.
:::

Thời gian thuộc về đại lượng được lấy trung bình, chứ không chỉ thuộc về chuỗi. Trung bình của $\mu$ và trung bình của $\mu^2$ từ cùng một chuỗi có thể có các thời gian khác nhau, và mỗi trung bình cần thời gian riêng của nó. Đại lượng cần quan tâm chậm nhất quyết định chuỗi phải chạy bao lâu.

::: check chk:mce-autocorrelation
1. Một chuỗi AR(1) có $\phi = 0.5$. Hãy tính $\rho(2)$ và $\tau_\mathrm{int}$.
2. Một chuỗi 200 000 bước có $\tau_\mathrm{int} = 50$ và độ lệch chuẩn 2. Sai số của trung bình và cỡ mẫu hiệu dụng của nó là bao nhiêu?
3. Một chương trình báo thời gian tự tương quan bằng 20 theo quy ước $1 + 2\sum_k \rho(k)$. Theo quy ước của chương này, $\tau_\mathrm{int}$ bằng bao nhiêu?
:::
