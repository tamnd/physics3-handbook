---
title: Phương pháp jackknife
source: content/F6-data-analysis-for-physicists/06-monte-carlo-errors/04-mce-jackknife.md
source_hash: "a76bc739"
translator: agent:m1ch08
reviewed_by: ""
---

Bootstrap rút hàng nghìn mẫu ngẫu nhiên. Một phương pháp cũ hơn chỉ cần $N$ mẫu, và không cần số ngẫu nhiên nào: nó bỏ ra từng số đo một. Maurice Quenouille nghĩ ra nó để hiệu chỉnh độ chệch của một ước lượng [@quenouille1949; @quenouille1956]. John Tukey dùng chính các giá trị ấy để tính một sai số. Ông gọi phương pháp này là **phương pháp jackknife**, theo tên một con dao gấp bỏ túi dùng được cho nhiều việc [@efron1982]. Mục này áp dụng nó cho chu kì của hai con lắc, rồi so sánh nó với các công thức và với bootstrap.

## Bỏ ra từng số đo một

Lấy $N$ số đo và một thống kê $\theta$ của chúng. Bỏ số đo $i$ ra, tính thống kê của $N - 1$ số đo còn lại, và gọi nó là $\theta_{(i)}$. Trung bình của $N$ giá trị jackknife này là $\bar\theta_{(\cdot)}$. Hai giá trị bất kì trong số đó chung nhau $N - 2$ số đo, nên chúng nằm sát nhau, sát hơn nhiều so với sai số của $\theta$. Phương pháp jackknife nhân phương sai của các giá trị ấy lên $N - 1$ lần:
$$ \sigma_\mathrm{J}^2 = \frac{N - 1}{N} \sum_{i=1}^{N} \left( \theta_{(i)} - \bar\theta_{(\cdot)} \right)^2 . $$ {#eq:mce-jack-error}
Hàm này trả về các giá trị jackknife, ước lượng đã hiệu chỉnh độ chệch của phần tiếp theo, và sai số:

```go file=examples/F6/mcerr/jackknife.go region=jackknife
// Jackknife returns the jackknife values of the statistic stat of x, its estimate corrected for bias, and its
// error. The value loo[i] leaves out point i. With tbar the mean of the n values, the bias of stat(x) is
// (n - 1)(tbar - stat(x)), and the error is the square root of (n - 1)/n times the sum of (loo[i] - tbar)^2.
func Jackknife(x []float64, stat func([]float64) float64) (loo []float64, est, err float64) {
    n := len(x)
    loo = make([]float64, n)
    y := make([]float64, n-1)
    for i := range x {
        copy(y, x[:i])
        copy(y[i:], x[i+1:])
        loo[i] = stat(y)
    }
    theta, tbar, s := stat(x), Mean(loo), 0.0
    for _, v := range loo {
        s += (v - tbar) * (v - tbar)
    }
    return loo, theta - float64(n-1)*(tbar-theta), math.Sqrt(float64(n-1) / float64(n) * s)
}
```

Hệ số ấy đến từ trung bình. Bỏ $x_i$ ra thì được $\bar x_{(i)} = (N\bar x - x_i)/(N - 1)$. Giá trị này cách $\bar x$ một khoảng $(x_i - \bar x)/(N - 1)$, ở phía bên kia so với $x_i$. Vậy các trung bình jackknife chính là các số đo, lấy đối xứng qua trung bình của chúng và thu nhỏ theo hệ số $N - 1$. Đưa vào @eq:mce-jack-error, chúng cho đúng $\sigma_\mathrm{J} = s/\sqrt{N}$ (@exr:mce-jack-mean). Với 15 chu kì của con lắc dài, cả hai đều bằng 0,013656 s. Khác với bootstrap, phương pháp jackknife không có sai số ngẫu nhiên và không có hệ số $\sqrt{(N - 1)/N}$.

@fig:mce-jack-values cho thấy phép lấy đối xứng ấy. Các số đo trải trên 0,18 s, từ 1,92 s đến 2,10 s. Các trung bình jackknife của chúng trải trên 0,0128 s, từ 2,0186 s đến 2,0314 s, tức chỉ bằng 1/14 độ trải của các số đo.

::: figure fig:mce-jack-values {fig=f6-06-jack-values width=1}
Mười lăm chu kì của con lắc dài (thang trên) và 15 trung bình jackknife của chúng (thang dưới). Mỗi đường nối một số đo với trung bình của 14 số đo còn lại. Thang dưới mịn gấp 14 lần thang trên, và cả hai đều lấy tâm ở trung bình 2,024 s. Khi đó mọi đường cắt nhau tại một điểm, vì mỗi trung bình jackknife là số đo của nó, lấy đối xứng qua trung bình và thu nhỏ theo hệ số 14. Chu kì dài nhất, 2,10 s, cho trung bình nhỏ nhất, 2,0186 s.
:::

## Hiệu chỉnh độ chệch

Một thống kê bị chệch khi trung bình của nó trên nhiều mẫu khác với đại lượng mà nó ước lượng. Với nhiều thống kê, độ chệch giảm theo $1/N$, nên trung bình của $\theta$ là $\Theta + a/N$ cộng các số hạng bậc $1/N^2$. Một giá trị jackknife đến từ $N - 1$ số đo, nên độ chệch của nó là $a/(N - 1)$. Hiệu của hai độ chệch là $a/(N(N - 1))$, và $N - 1$ lần hiệu ấy là độ chệch $a/N$ của $\theta$. Ước lượng độ chệch của Quenouille, và ước lượng đã hiệu chỉnh theo nó, là
$$ b_\mathrm{J} = (N - 1)\left( \bar\theta_{(\cdot)} - \theta \right), \qquad \theta_\mathrm{J} = \theta - b_\mathrm{J} . $$ {#eq:mce-jack-bias}
Phép hiệu chỉnh khử số hạng bậc $1/N$ và để lại một độ chệch bậc $1/N^2$.

Phép thử là phương sai với $1/N$, $v = \frac1N \sum_i (x_i - \bar x)^2$. Trung bình của nó là $(N - 1)\sigma^2/N$, nên độ chệch của nó là $-\sigma^2/N$. Với 15 chu kì, $v = 0.0026107$ s$^2$. Phương pháp jackknife cho $b_\mathrm{J} = -0.0001865$ s$^2$ và $\theta_\mathrm{J} = 0.0027971$ s$^2$. Đó chính là $s^2$, phương sai với $N - 1$, tới từng chữ số, và nó bằng $s^2$ với mọi mẫu (@exr:mce-jack-var). Phương pháp jackknife tìm ra phép hiệu chỉnh của sách giáo khoa mà không cần ai chỉ cho nó.

Một con lắc chiều dài $L$ cho gia tốc rơi tự do $g = 4\pi^2 L/T^2$. Với $L = 1.00$ m và chu kì trung bình 2,0240 s, $g = 9.637$ m/s$^2$. Đường cong $1/T^2$ uốn lên trên, nên $g$ tính từ một chu kì trung bình bị chệch lên trên. Bậc hai của phép lan truyền cho độ chệch $3g\,\sigma_{\bar T}^2/\bar T^2$, với $\sigma_{\bar T} = s/\sqrt{N} = 0.0137$ s, và nó bằng 0,00132 m/s$^2$ (@exr:mce-g-bias). Phương pháp jackknife cũng cho $b_\mathrm{J} = 0.00132$ m/s$^2$, cùng sai số $\sigma_\mathrm{J} = 0.130$ m/s$^2$. Phép lan truyền cho sai số $2g\,\sigma_{\bar T}/\bar T = 0.130$ m/s$^2$, giống nhau tới ba chữ số. Vậy con lắc cho $g = 9.64 \pm 0.13$ m/s$^2$, thấp hơn 9,81 m/s$^2$ là 1,3 sai số.

Độ chệch bằng 1 phần trăm của sai số, và hiệu chỉnh nó không thay đổi điều gì đáng kể. Đó là trường hợp thường gặp với một hàm trơn của các trung bình: độ chệch giảm theo $1/N$, còn sai số giảm theo $1/\sqrt N$. Phương pháp jackknife có chỗ đứng vì nó nói ra điều đó bằng con số. Nó cũng hiệu chỉnh độ chệch ở chỗ độ chệch thật sự quan trọng, như với $v$ khi có ít số đo, hay với một hàm của các trung bình có sai số lớn.

## Một hàm của hai mẫu

Tỉ số của hai chu kì trung bình phụ thuộc vào hai mẫu đo riêng rẽ. Phương pháp jackknife lần lượt bỏ ra từng chu kì của con lắc dài, và giữ nguyên mẫu của con lắc ngắn. Rồi nó làm như thế với con lắc ngắn. Hai độ chệch cộng lại, còn hai sai số cộng bình phương:

```go file=examples/F6/mcerr/jackknife.go region=jackpairs
// JackPairs is Jackknife for a statistic of two samples x and y measured apart. It leaves out each point of x with
// y whole, then each point of y with x whole. The two biases add, and the two errors add in quadrature.
func JackPairs(x, y []float64, stat func(x, y []float64) float64) (est, err float64) {
    theta := stat(x, y)
    _, ex, sx := Jackknife(x, func(a []float64) float64 { return stat(a, y) })
    _, ey, sy := Jackknife(y, func(b []float64) float64 { return stat(x, b) })
    return theta + (ex - theta) + (ey - theta), math.Hypot(sx, sy)
}
```

::: example ex:mce-jack-ratio (Sai số jackknife của một tỉ số)
Con lắc dài cho 15 chu kì `Long` và con lắc ngắn cho 15 chu kì `Short` của @sec:mce-bootstrap. Hãy tìm tỉ số của hai chu kì trung bình, độ chệch và sai số của nó bằng phương pháp jackknife, rồi so sánh chúng với phép lan truyền và với bootstrap.

*Ước tính.* Hai trung bình có các sai số tương đối $0.0137/2.0240 = 0.68$ phần trăm và $0.0105/0.9967 = 1.05$ phần trăm. Cộng bình phương, chúng cho 1,25 phần trăm, nên sai số của một tỉ số gần 2,03 phải vào khoảng 0,025. Độ chệch của $1/\bar y$ là bậc hai, vào khoảng $\bar x/\bar y$ lần bình phương sai số tương đối của $\bar y$, tức $2.03 \times 0.0105^2 = 0.0002$.

*Giải.* Lời gọi `JackPairs(Long, Short, Ratio)` tính 30 tỉ số. Mười lăm giá trị bỏ ra một chu kì dài chạy từ 2,0253 đến 2,0382. Mười lăm giá trị bỏ ra một chu kì ngắn chạy từ 2,0197 đến 2,0415. Với @eq:mce-jack-error, bộ thứ nhất cho sai số 0,0137 và bộ thứ hai cho 0,0213. Cộng bình phương, chúng cho 0,0253. Tỉ số tuyến tính theo trung bình của con lắc dài, nên bộ thứ nhất không có độ chệch. Bộ thứ hai cho độ chệch 0,00022 theo @eq:mce-jack-bias. Vậy tỉ số là $2.0308 \pm 0.0253$, hay 2,0305 sau khi hiệu chỉnh độ chệch.

*Kiểm tra.* Phép lan truyền đã cho 0,02532 ở @sec:mce-bootstrap, và phương pháp jackknife cho 0,02531. Bootstrap đã cho 0,0247. Theo @exr:mce-boot-factor, nó phải cho $\sqrt{14/15}$ lần sai số lan truyền, tức 0,0245, và chênh lệch nằm trong phạm vi sai số ngẫu nhiên của nó. Độ chệch 0,00022 khớp với ước tính, và nó chưa tới một phần trăm của sai số.
:::

Với một hàm trơn của các trung bình, phương pháp jackknife và phép lan truyền khớp nhau tới bậc nhất. Sai số jackknife là sai số bootstrap của phần tuyến tính của thống kê [@efron1982]. Phương pháp jackknife không cần đạo hàm, không cần số ngẫu nhiên, và chỉ cần tính thống kê $N$ lần. Nó rẻ hơn bootstrap khi mỗi lần tính là một phép tính dài. Các ghi chú của Young dành cho nhà vật lí dùng nó theo cách này, cho các hàm của trung bình và độ chệch của chúng [@young2015]. Điểm yếu của nó là mặt kia của điểm mạnh. Nó chỉ nhìn thấy thống kê qua các thay đổi nhỏ, từng số đo một, nên nó cần một thống kê thay đổi trơn. @sec:mce-failures cho thấy điều gì xảy ra khi thống kê không như thế.

::: check chk:mce-jackknife
1. Một mẫu gồm 40 số đo có bao nhiêu giá trị jackknife, và mỗi giá trị dùng bao nhiêu số đo?
2. Các giá trị jackknife của một thống kê của 10 số đo có độ lệch chuẩn 0,03, tính với $1/N$. Sai số jackknife bằng bao nhiêu?
3. Một thống kê của 20 số đo bằng 5,00, và trung bình các giá trị jackknife của nó là 5,01. Hãy ước tính độ chệch của nó, và cho giá trị đã hiệu chỉnh.
:::
