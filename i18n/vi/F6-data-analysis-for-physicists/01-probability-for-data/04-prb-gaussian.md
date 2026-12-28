---
title: Nhiễu Gauss và đuôi dày
source: content/F6-data-analysis-for-physicists/01-probability-for-data/04-prb-gaussian.md
source_hash: "127404a9"
translator: agent:m1ch08
reviewed_by: ""
---

Cửa sổ chứa 12 sự kiện trong khi kì vọng là 4,2. Phông dao động khoảng $\sqrt{4.2} = 2.05$, nên phần dư bằng 3,8 độ lệch chuẩn. Nhiều người sẽ tra khả năng ấy trong một bảng phân bố Gauss. Họ có được đáp số đúng không?

## Giới hạn Gauss của phân bố Poisson

@sec:dis-poisson đã cho thấy phân bố Poisson có giá trị trung bình 20 trông rất giống một phân bố Gauss có giá trị trung bình 20 và phương sai 20. Lí do là định lí giới hạn trung tâm của @sec:dis-clt. Theo @eq:prb-poisson-sum, một số đếm có giá trị trung bình $\mu$ là tổng của nhiều số đếm độc lập có giá trị trung bình nhỏ hơn. Tổng của nhiều phần độc lập thì tiến tới một phân bố Gauss. Vậy khi $\mu$ lớn, số đếm gần với một phân bố Gauss có giá trị trung bình $\mu$ và độ lệch chuẩn $\sqrt{\mu}$.

Ở gần tâm, hai phân bố khớp nhau từ sớm. Với $\mu = 4.2$, xác suất của 4 số đếm là 0,1944, còn mật độ Gauss tại 4 là 0,1937. Số đếm là một số nguyên, còn phân bố Gauss trải trên mọi số thực. Vì vậy số đếm $k$ đại diện cho đoạn của phân bố Gauss từ $k - \tfrac{1}{2}$ đến $k + \tfrac{1}{2}$. Xác suất để số đếm từ $N$ trở lên khi đó là diện tích Gauss phía trên $N - \tfrac{1}{2}$:
$$ P(k \ge N \mid \mu) \approx 1 - \Phi(z) , \qquad z = \frac{N - \tfrac{1}{2} - \mu}{\sqrt{\mu}} , $$ {#eq:prb-gauss-tail}
trong đó $\Phi(z)$ là xác suất để một biến Gauss có giá trị trung bình 0 và độ lệch chuẩn 1 nằm dưới $z$. Số $\tfrac{1}{2}$ được gọi là nửa số đếm, hay hiệu chỉnh liên tục. Hàm $\Phi$ là diện tích của @eq:dis-probability-area dưới đường cong của @eq:dis-gaussian.

::: example ex:prb-gauss-tail (Đáp số Gauss cho mười hai trên 4,2)
@eq:prb-gauss-tail cho gì với xác suất để số đếm từ 12 trở lên trên phông 4,2, và nó cách đáp số Poisson 0,00137 bao xa?

*Ước lượng.* Phân bố Gauss giảm theo $e^{-z^2/2}$, nhanh hơn mọi đuôi Poisson. Hãy chờ đáp số Gauss nhỏ quá.

*Giải.* Không có nửa số đếm, $z = (12 - 4.2)/2.05 = 3.81$ và $1 - \Phi(z) = 7.06 \times 10^{-5}$. Con số này nhỏ đi 19 lần. Có nửa số đếm, $z = (11.5 - 4.2)/2.05 = 3.56$ và đuôi là $1.84 \times 10^{-4}$. Con số vẫn nhỏ đi 7,5 lần. Phân bố Gauss nói một phần 5400, trong khi sự thật là một phần 730.

*Kiểm tra.* Hàm `GaussApprox` của gói `examples/F6/fourlep` cho $1.84 \times 10^{-4}$. Tỉ số với `counts.Tail(12, 4.2)` là 7,47, và phép kiểm thử in ra con số đó.
:::

::: figure fig:prb-gauss-tail {fig=f6-01-gauss-tail width=1}
Các xác suất Poisson $P(k \mid 4.2)$ vẽ bằng cột, và phân bố Gauss có cùng giá trị trung bình 4,2 và phương sai 4,2 vẽ bằng đường cong, trên trục logarit. Từ $k = 1$ đến 8, hai phân bố khớp nhau trong phạm vi 1,2 lần. Tại $k = 12$, cột lớn gấp 6,8 lần đường cong, và tại $k = 15$ là 140 lần. Đường nét đứt đánh dấu chỗ bắt đầu của 12 trở lên.
:::

@fig:prb-gauss-tail cho thấy vì sao. Phân bố Poisson có giá trị trung bình nhỏ thì lệch về bên phải: nó không thể xuống dưới 0, nhưng không có cận trên. Phân bố Gauss đối xứng, nên nó cho quá ít ở bên phải và quá nhiều ở bên trái. Nó còn đặt 0,036 diện tích của mình dưới $\tfrac{1}{2}$, trong khi phân bố Poisson chỉ có $P(0) = 0.015$.

Sai số giảm khi $\mu$ tăng, nhưng giảm chậm. Lấy một số đếm cao hơn giá trị trung bình 3,8 độ lệch chuẩn, như số đếm của ta. Với $\mu = 100$, đó là 138 số đếm, và đuôi Poisson gấp 2,08 lần đuôi Gauss. Với $\mu = 1000$, đó là 1121 số đếm, và tỉ số là 1,31. Bạn nhìn càng xa ra đuôi, $\mu$ càng phải lớn thì phân bố Gauss mới tốt ở đó.

Gói tính đuôi Gauss bằng hàm sai số bù trong thư viện `math` của Go. Giống như tổng từ $N$ trở lên ở @sec:prb-poisson, nó giữ được các chữ số của một đuôi nhỏ:

```go file=examples/F6/fourlep/fourlep.go region=gauss
// GaussTail returns the probability that a Gaussian variable lies z or
// more standard deviations above its mean.
func GaussTail(z float64) float64 {
    return 0.5 * math.Erfc(z/math.Sqrt2)
}

// GaussApprox returns the Gaussian approximation of P(k >= n | mu): the
// tail above n - 1/2 of the Gaussian with the mean mu and the variance mu.
func GaussApprox(n int, mu float64) float64 {
    return GaussTail((float64(n) - 0.5 - mu) / math.Sqrt(mu))
}

// Sigmas returns the z whose one-sided Gaussian tail is p.
func Sigmas(p float64) float64 {
    return math.Sqrt2 * math.Erfcinv(2*p)
}
```

`Sigmas` đi theo chiều ngược lại. Nó đổi một xác suất đuôi thành số độ lệch chuẩn có cùng đuôi Gauss một phía. `Sigmas(0.0013739)` bằng 2,995, tức 3,0 độ lệch chuẩn đã nêu ở cuối @sec:prb-poisson. Vậy "3,8 sigma" và "3,0 sigma" cùng mô tả 12 sự kiện ấy. Con số thứ nhất đếm độ lệch chuẩn, con số thứ hai là một xác suất đội lốt. Chỉ con số thứ hai mang đúng khả năng xảy ra.

## Nhiễu của một máy dò thật

Một mức ý nghĩa tính bằng sigma ngầm giả định nhiễu Gauss. Nhiễu của một dụng cụ thật có còn là Gauss ở xa như vậy không? Ngày 14 tháng 9 năm 2015, hai máy dò LIGO ghi được sóng hấp dẫn đầu tiên, GW150914. Sóng đến từ hai lỗ đen hợp nhất cách xa 1,3 tỉ năm ánh sáng [@abbott2016]. Trung tâm Khoa học Mở về Sóng hấp dẫn cung cấp biến dạng của mỗi máy dò trong 4096 giây quanh sự kiện [@abbott2021]. Ta đọc dữ liệu của LIGO Hanford, 4096 mẫu mỗi giây.

Biến dạng $h(t)$ là độ thay đổi tương đối của chiều dài các cánh tay, cỡ $10^{-21}$. Nhiễu của nó ở tần số thấp lớn hơn nhiều so với ở tần số cao. Chương trình `fetch.py` của bộ dữ liệu loại bỏ sự chênh lệch đó, một bước gọi là làm trắng, mà Chương 11 sẽ giải thích. Nó giữ dải từ 20 đến 1000 Hz và chia cho độ phân tán của kết quả. Khi đó mỗi mẫu là một độ lệch $z$ tính theo đơn vị của nhiễu. Sau khi bỏ 8 giây ở mỗi đầu, còn lại 4080 giây, với 16 711 680 mẫu.

Độ phân tán không được để mấy giá trị lớn mà ta đang tìm làm xê dịch. Vì vậy chương trình dùng một thước đo bền vững: trung vị của các khoảng cách từ các mẫu tới trung vị của chúng. Với phân bố Gauss, một nửa số giá trị nằm trong khoảng $0.6745\sigma$ quanh tâm. Vậy $1/0.6745 = 1.4826$ lần trung vị ấy là độ lệch chuẩn, và một nhúm giá trị ở xa không thể làm nó thay đổi. Hàm `RobustSigma` của gói làm đúng như vậy, và @sec:prb-transform sẽ dùng lại nó.

Nếu nhiễu là Gauss, số mẫu nằm ngoài $\pm k$ độ lệch chuẩn phải bằng $16\,711\,680 \times 2[1 - \Phi(k)]$. Bảng sau đặt các số đếm cạnh quy tắc đó:

| Ngoài | Quan sát | Gauss |
| --- | --- | --- |
| 1 | 5 301 151 | 5 302 792 |
| 2 | 760 227 | 760 386 |
| 3 | 45 409 | 45 118 |
| 4 | 1145 | 1059 |
| 5 | 9 | 9,58 |
| 6 | 3 | 0,033 |
| 7 | 3 | $4.3 \times 10^{-5}$ |
| 8 | 3 | $2.1 \times 10^{-8}$ |

Tới 3 độ lệch chuẩn, các số đếm khớp với phân bố Gauss trong phạm vi 0,7 phần trăm. Tại 4, số mẫu nhiều hơn 8 phần trăm. Ngoài 5, đuôi $5.7 \times 10^{-7}$ của @sec:dis-gaussian dự đoán 9,58 mẫu, và có 9 mẫu. Ba trong 9 mẫu ấy nằm ngoài 8, cách xa các mẫu còn lại. Sáu mẫu kia vẫn hợp với phân bố Gauss: giá trị trung bình 9,58 cho từ 6 mẫu trở xuống khoảng một lần trong sáu. Ba mẫu này thì không. Ngoài 8, phân bố Gauss chỉ cho một mẫu như thế trong 50 triệu lần chạy 4080 giây.

::: figure fig:prb-ligo-noise {fig=f6-01-ligo-noise width=1}
Biến dạng đã làm trắng của LIGO Hanford quanh GW150914, 4080 giây với 4096 mẫu mỗi giây, tính theo đơn vị độ lệch chuẩn bền vững của nó. (a) Số mẫu trong các khoảng rộng 0,25 theo $z$, trên trục logarit, cùng với phân bố Gauss có cùng số mẫu vẽ bằng đường cong. Các chấm bám theo đường cong qua bảy bậc lũy thừa của mười. Ba mẫu gần $-8$, $-10$ và $-12$ nằm xa hẳn đường cong. (b) Giá trị $|z|$ lớn nhất trong mỗi đoạn 8 giây. Nó dao động trong khoảng từ 3,7 đến 5,5, với một lần nhảy lên 11,7 tại giây thứ 2308, 261 giây sau GW150914.
:::

@fig:prb-ligo-noise cho thấy ba mẫu ấy đến từ đâu. Cả ba nằm trong cùng một giây, giây thứ 2308 của tệp: $-11.7$, $-10.1$ và $-8.1$. Đó là một nhiễu đột biến, một loạt nhiễu ngắn đến từ dụng cụ hay môi trường quanh nó. Phân bố Gauss chỉ đặt $1.4 \times 10^{-31}$ diện tích của nó ngoài 11,7 độ lệch chuẩn. Các máy dò này có nhiều loại nhiễu đột biến đã biết, và mọi cuộc tìm kiếm đều phải sống chung với chúng.

Giờ hãy nhìn vào thời điểm của sự kiện, giây thứ 2047 của tệp. Mẫu lớn nhất ở đó là 5,32. Một giây khác, 742 giây sau, có một mẫu bằng 5,47. Xét từng mẫu một, sóng hấp dẫn đầu tiên con người thấy được còn yếu hơn nhiễu ngẫu nhiên. Nó được tìm ra nhờ một bộ lọc phối hợp, bộ lọc cộng dồn tín hiệu qua nhiều chu kì, với tỉ số tín hiệu trên nhiễu bằng 24 [@abbott2016]. Chương 11 sẽ xây dựng bộ lọc ấy.

Một nhiễu đột biến có thể giả dạng tín hiệu, nên đuôi của nhiễu phải được đo, không được giả định. LIGO làm việc đó bằng phép trượt thời gian. Hai máy dò cách nhau 3000 km, và một sóng thật tới cả hai trong vòng 10 ms. Hãy dịch dữ liệu của một máy dò đi một khoảng lớn hơn thế nhiều, thì mọi trùng hợp còn lại đều là nhiễu. Lặp lại với nhiều độ dịch, bạn đếm được nhiễu tự nó cho một trùng hợp mạnh như sự kiện thường đến đâu. Đây chính là ý tưởng của các dải biên ở @sec:prb-poisson: ước lượng phông từ dữ liệu không thể chứa tín hiệu. Với GW150914, phép trượt thời gian cho ít hơn một báo động giả như thế trong 203 000 năm [@abbott2016].

## Khi nào nó thất bại

@eq:prb-gauss-tail tốt ở gần tâm và kém ở đuôi, và sai số tăng theo khoảng cách tới giá trị trung bình. Với một số đếm nhỏ, hãy dùng đuôi Poisson, như gói vẫn làm. Ngay cả khi $\mu = 1000$, đuôi Poisson ở 3,8 độ lệch chuẩn vẫn lớn hơn đuôi Gauss 31 phần trăm.

Bảng nhiễu cũng cần thận trọng. Các mẫu liền nhau không độc lập, vì dải từ 20 đến 1000 Hz buộc mỗi mẫu với vài mẫu kế tiếp. Vì vậy các số đếm trong bảng dao động nhiều hơn số đếm Poisson. Điều đó không cứu được phân bố Gauss. Ngoài 7 độ lệch chuẩn, nó chỉ cho phép $4.3 \times 10^{-5}$ mẫu, còn một nhiễu đột biến đã cho 3. Đuôi dày đến từ những nguyên nhân hiếm mà phân bố Gauss không hề biết, các sai lầm thô của @sec:dis-gaussian. Một mức ý nghĩa tính bằng sigma, đọc từ bảng Gauss, là một khẳng định về đuôi của nhiễu. Nó phải được kiểm tra trên chính nhiễu.

::: check chk:prb-gaussian
1. Một số đếm có giá trị trung bình 25. Hãy dùng @eq:prb-gauss-tail để ước lượng xác suất để số đếm từ 35 trở lên.
2. Vì sao phân bố Gauss cho đuôi quá nhỏ với 12 số đếm trên phông 4,2?
3. Một máy dò ghi $10^8$ mẫu nhiễu Gauss. Khoảng bao nhiêu mẫu nằm ngoài $\pm 5$ độ lệch chuẩn?
:::
