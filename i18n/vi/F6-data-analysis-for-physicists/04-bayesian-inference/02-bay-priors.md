---
title: Tiên nghiệm
source: content/F6-data-analysis-for-physicists/04-bayesian-inference/02-bay-priors.md
source_hash: "0abee81c"
translator: agent:m1ch08
reviewed_by: ""
---

Hậu nghiệm nào cũng cần một tiên nghiệm, và @sec:bay-theorem đã cho thấy ngay cả một tiên nghiệm phẳng cũng là một lựa chọn. Tiên nghiệm từ đâu ra, và nó quan trọng đến mức nào?

## Ba tiên nghiệm cho một trung bình

Một **phân bố tiên nghiệm**, gọi tắt là tiên nghiệm, là mật độ $p(\theta)$ của @eq:bay-theorem: điều bạn tin về một tham số trước khi có dữ liệu. Có ba tiên nghiệm hay dùng cho một trung bình $\mu > 0$ mà bạn biết rất ít. Mỗi tiên nghiệm biến hàm hợp lí Poisson $\mu^k e^{-\mu}$ của $k$ số đếm thành một mật độ gamma:

| Tiên nghiệm | $p(\mu)$ tỉ lệ với | Phẳng theo | Hậu nghiệm cho $k$ số đếm | Trung bình hậu nghiệm |
| --- | --- | --- | --- | --- |
| phẳng | 1 | $\mu$ | gamma hình dạng $k + 1$ | $k + 1$ |
| Jeffreys | $\mu^{-1/2}$ | $\sqrt{\mu}$ | gamma hình dạng $k + \tfrac{1}{2}$ | $k + \tfrac{1}{2}$ |
| phẳng theo logarit | $1/\mu$ | $\ln \mu$ | gamma hình dạng $k$ | $k$ |

Tiên nghiệm phẳng cho xác suất bằng nhau với những bước bằng nhau theo $\mu$. Tiên nghiệm phẳng theo $\ln \mu$ cho xác suất bằng nhau với mỗi lần gấp mười. Nó cho $1 < \mu < 10$ nhiều đúng bằng $10 < \mu < 100$. Nó hợp với một thang đo mà bạn không biết cả bậc độ lớn.

Tiên nghiệm ở giữa là của Harold Jeffreys [@jeffreys1946]. Ông lấy tiên nghiệm tỉ lệ với căn bậc hai của thông tin Fisher ở @sec:lik-intervals. Với một trung bình Poisson, thông tin ấy là $I(\mu) = 1/\mu$, nên tiên nghiệm là $\mu^{-1/2}$. Quy tắc của ông cho cùng các xác suất hậu nghiệm dù bạn gọi tham số là gì: $\mu$, $\tau = 1/\mu$ hay $\sqrt{\mu}$ (@exr:bay-jeffreys). Điều đó chữa được rắc rối ở cuối @sec:bay-theorem, nơi tiên nghiệm thay đổi theo biến.

Không tiên nghiệm nào trong ba có diện tích hữu hạn từ 0 đến vô cùng. Một tiên nghiệm như thế gọi là không chính quy. Nó vẫn được phép dùng, miễn là hậu nghiệm có diện tích hữu hạn, và với tiên nghiệm thứ ba điều đó cần ít nhất một số đếm.

## Khi nào tiên nghiệm có ảnh hưởng

@fig:bay-priors vẽ ba hậu nghiệm cho 3 số đếm và cho 300. Với 3 số đếm, các trung bình là 4, 3,5 và 3, còn các độ lệch chuẩn là 2, 1,87 và 1,73. Hai trung bình ngoài cùng cách nhau 1, bằng nửa độ rộng của hậu nghiệm. Với 300 số đếm, các trung bình là 301, 300,5 và 300, với độ lệch chuẩn 17,3. Hai trung bình ngoài cùng vẫn cách nhau 1, nhưng giờ đó chỉ là một phần mười bảy độ rộng, và các đường cong nằm chồng lên nhau.

::: figure fig:bay-priors {fig=f6-04-priors width=1}
Hậu nghiệm của một trung bình Poisson với ba tiên nghiệm: phẳng theo $\mu$ (nét liền), tiên nghiệm Jeffreys (nét đứt) và phẳng theo $\ln \mu$ (chấm chấm). (a) Với 3 số đếm, các trung bình là 4, 3,5 và 3, cách nhau một phần tư độ rộng 2. (b) Với 300 số đếm, các trung bình là 301, 300,5 và 300, và độ rộng là 17,3: không thể phân biệt ba đường cong.
:::

Lí do mang tính tổng quát. Mỗi tiên nghiệm dời hậu nghiệm khoảng một số đếm, trong khi độ rộng của hậu nghiệm tăng như $\sqrt{k}$. Với $n$ số đọc, hàm hợp lí hẹp lại như $1/\sqrt{n}$, còn tiên nghiệm vẫn giữ nguyên. Vậy tiên nghiệm quan trọng khi dữ liệu ít, và mờ dần khi dữ liệu dồn lại.

## Không có số đếm nào

Khi dữ liệu ít nhất, tiên nghiệm quan trọng nhất. Một phép tìm kiếm quá trình hiếm mà không thấy gì là trường hợp cực đoan.

::: example ex:bay-zero (Giới hạn từ không số đếm)
Một phép tìm kiếm một phân rã hiếm không thấy sự kiện nào, và không có phông dự kiến. Tìm giới hạn trên 95 phần trăm của trung bình $\mu$ với mỗi tiên nghiệm trong ba: giá trị mà hậu nghiệm chứa 95 phần trăm ở phía dưới nó.

*Ước lượng.* Không có số đếm nào chỉ dễ xảy ra khi $\mu$ nhỏ. Xác suất của nó là $P(0 \mid \mu) = e^{-\mu}$, bằng 0,05 tại $\mu = 3$. Vậy hãy chờ đợi các giới hạn gần 3, và nhỏ hơn với một tiên nghiệm nghiêng về $\mu$ nhỏ.

*Giải.* Với $k = 0$, hàm hợp lí là $e^{-\mu}$.

- Tiên nghiệm phẳng. Hậu nghiệm là $e^{-\mu}$, có diện tích 1. Xác suất phía trên $\mu_{95}$ là $e^{-\mu_{95}} = 0.05$, nên $\mu_{95} = \ln 20 = 3.00$.
- Jeffreys. Hậu nghiệm là $\mu^{-1/2} e^{-\mu}/\sqrt{\pi}$, mật độ gamma có hình dạng $\tfrac{1}{2}$. Đặt $\mu = z^2/2$. Theo @eq:prb-density-change, khi đó $z$ có mật độ Gauss $e^{-z^2/2}/\sqrt{2\pi}$ ở mỗi phía của số không. Vậy $\mu < \mu_{95}$ nghĩa là $|z| < \sqrt{2\mu_{95}}$, điều này chứa 95 phần trăm khi $\sqrt{2\mu_{95}} = 1.960$. Ta được $\mu_{95} = 1.960^2/2 = 1.92$.
- Phẳng theo logarit. Hậu nghiệm sẽ tỉ lệ với $e^{-\mu}/\mu$, có diện tích gần $\mu = 0$ là vô hạn. Không có hậu nghiệm, và không có giới hạn.

*Kiểm tra.* Giới hạn phẳng 3,00 chính là số 3 trong quy tắc ba của Chương 1 (@eq:prb-rule-of-three). Quy tắc ấy đến từ cùng phương trình $e^{-\mu} = 0.05$. Các phép kiểm thử Go tìm ra $\ln 20$ trên lưới 1000 ô, và 1,9207 trên lưới theo $\sqrt{\mu}$ của @sec:bay-grid.
:::

@fig:bay-zero vẽ hai hậu nghiệm tồn tại. Hai giới hạn chênh nhau 1,56 lần, và cả hai tiên nghiệm đều là những lựa chọn mà một nhà vật lí có thể đưa ra. Khi không có sự kiện nào, tiên nghiệm chiếm một phần lớn của đáp số, và bản báo cáo phải nói rõ nó.

::: figure fig:bay-zero {fig=f6-04-zero width=1}
Hậu nghiệm của một trung bình Poisson sau 0 số đếm. Tiên nghiệm phẳng cho $e^{-\mu}$ (nét liền); vùng tô đậm, 95 phần trăm của nó, kết thúc ở $\ln 20 = 3.00$. Tiên nghiệm Jeffreys cho mật độ gamma có hình dạng $\tfrac{1}{2}$ (nét đứt), vô hạn tại $\mu = 0$ và chứa 95 phần trăm dưới 1,92. Tiên nghiệm phẳng theo $\ln \mu$ không cho hậu nghiệm nào: $e^{-\mu}/\mu$ không có diện tích hữu hạn.
:::

Tiên nghiệm thứ ba là một lời cảnh báo. Một chương trình được yêu cầu tính hậu nghiệm của nó vẫn trả về một con số. Trên lưới từ 0 đến 20, điểm 95 phần trăm là 0,89 với 1000 ô và 0,558 với 100 000 ô. Một kết quả thay đổi khi bạn làm mịn lưới là kết quả của lưới, không phải của dữ liệu.

## Tiên nghiệm từ một phép đo trước

Tiên nghiệm tốt nhất là điều một phép đo trước đã tìm ra. @fig:bay-bayes đã làm thế với số đếm, lấy hậu nghiệm của lần đo thứ nhất làm tiên nghiệm cho lần thứ hai. Cách ấy cũng dùng được cho kết quả Gauss. Một kết quả trước $x_1 \pm u_1$ cho tiên nghiệm, một phân bố Gauss có trung bình $x_1$ và độ rộng $u_1$. Một kết quả mới $x_2 \pm u_2$ cho một hàm hợp lí Gauss. Theo @eq:bay-proportional, tích của chúng là
$$ p(\theta \mid x_1, x_2) \propto \exp\!\left[ -\frac{(\theta - x_1)^2}{2u_1^2} - \frac{(\theta - x_2)^2}{2u_2^2} \right] . $$
Đưa về bình phương đủ theo $\theta$ (@exr:bay-gauss-product). Hậu nghiệm là một phân bố Gauss với
$$ \hat\theta = \frac{w_1 x_1 + w_2 x_2}{w_1 + w_2} , \qquad \frac{1}{u^2(\hat\theta)} = w_1 + w_2 , \qquad w_i = \frac{1}{u_i^2} . $$ {#eq:bay-gauss-product}
Đây là trung bình có trọng số của F2, @eq:cmb-wmean cùng độ bất định @eq:cmb-u-wmean. Vậy trung bình có trọng số chính là định lí Bayes cho sai số Gauss, với kết quả thứ nhất làm tiên nghiệm cho kết quả thứ hai.

Số đếm cũng làm việc theo cách ấy. Giả sử một lần đo trước thấy 16 số đếm trong 4 khoảng thời gian. Xuất phát từ tiên nghiệm phẳng theo $\ln \mu$, nó để lại mật độ gamma có hình dạng 16 và tốc độ 4. Mật độ ấy có trung bình 4 và độ lệch chuẩn 1. Hãy lấy mật độ đó làm tiên nghiệm cho một lần đo mới gồm $n$ khoảng với các số đếm $k_1, \dots, k_n$. Mỗi khoảng nhân mật độ với $\mu^{k_i} e^{-\mu}$, nên hình dạng tăng thêm đúng số đếm và tốc độ tăng thêm một. Với một tiên nghiệm có trung bình $\mu_\mathrm{p}$ và tốc độ 4, trung bình hậu nghiệm là
$$ \hat\mu = \frac{4\mu_\mathrm{p} + \sum_i k_i}{4 + n} = w\, \mu_\mathrm{p} + (1 - w)\, \bar k , \qquad w = \frac{4}{4 + n} , $$ {#eq:bay-gamma-update}
trong đó $\bar k$ là số đếm trung bình. Đây lại là một trung bình có trọng số của tiên nghiệm và dữ liệu. Tiên nghiệm có giá trị như 4 khoảng, và trọng số của nó giảm dần khi các khoảng mới dồn lại. Hàm `GammaUpdate` làm phép cộng này:

```go file=examples/F6/posterior/posterior.go region=update
// GammaUpdate returns the posterior of a Poisson mean for a gamma prior of shape a and rate b: the
// prior times the likelihood of the counts is the gamma density of shape a plus the sum of the counts,
// and rate b plus their number. Its mean is a/b, and its standard deviation is sqrt(a)/b.
func GammaUpdate(a, b float64, counts []int) (shape, rate float64) {
    shape, rate = a, b
    for _, k := range counts {
        shape += float64(k)
        rate++
    }
    return shape, rate
}
```

@fig:bay-update vẽ một lần mô phỏng với trung bình thật bằng 6. Tổng 20 số đếm của nó là 122, tức số đếm trung bình 6,10. Hậu nghiệm là mật độ gamma có hình dạng 138 và tốc độ 24, với trung bình 5,75 và độ lệch chuẩn 0,49. Tiên nghiệm vẫn giữ một phần sáu trọng số và kéo trung bình xuống 0,35 so với 6,10. Trong hình động, bạn có thể thay đổi trung bình của tiên nghiệm và số các số đếm.

::: figure fig:bay-update {fig=f6-04-update width=1 interactive=bay-update}
Một tiên nghiệm từ lần đo trước và hậu nghiệm sau 20 số đếm mới. Tiên nghiệm là mật độ gamma có hình dạng 16 và tốc độ 4, với trung bình 4 (nét đứt). Có 20 số đếm được rút với trung bình thật 6 (đường chấm chấm), và tổng của chúng là 122. Hậu nghiệm là mật độ gamma có hình dạng 138 và tốc độ 24: $5.75 \pm 0.49$ (màu nhấn).
:::

## Tiên nghiệm là một phát biểu bạn phải bảo vệ

Hằng số Hubble cho thấy điều gì có thể sai. Vệ tinh Planck tìm được $H_0 = 67.4 \pm 0.5$ km/s/Mpc từ bức xạ nền vi sóng vũ trụ [@planck2020]. Nhóm SH0ES tìm được $73.04 \pm 1.04$ từ thang khoảng cách [@riess2022]. Lấy Planck làm tiên nghiệm và SH0ES làm dữ liệu. @eq:bay-gauss-product cho $68.46 \pm 0.45$, một hậu nghiệm hẹp trông có vẻ chính xác.

Nhưng hai kết quả chênh nhau 5,64 km/s/Mpc, và độ bất định của hiệu là $\sqrt{0.5^2 + 1.04^2} = 1.15$. Chúng vênh nhau 4,9 độ lệch chuẩn. Định lí Bayes kết hợp chúng mà không phàn nàn gì, vì nó giả định rằng tiên nghiệm và dữ liệu mô tả cùng một con số. Trước khi dùng kết quả này làm tiên nghiệm cho kết quả kia, hãy kiểm tra xem chúng có phù hợp nhau không, như ở @sec:cmb-consistency. Ở đây chúng không phù hợp, và giá trị 68,46 không mô tả kết quả nào cả. Chương 12 của A1 quay lại sự bất đồng này.

Vậy hãy coi tiên nghiệm là một phát biểu bạn viết ra và bảo vệ. Hãy nói nó là gì và từ đâu ra. Hãy tính lại hậu nghiệm với một tiên nghiệm hợp lí thứ hai. Nếu hai hậu nghiệm trùng nhau, dữ liệu đã quyết định. Nếu chúng khác nhau, hãy báo cáo cả hai: dữ liệu chưa quyết định, và tiên nghiệm không nên giả vờ là đã quyết định.

## Khi nào nó thất bại

Một tiên nghiệm không chính quy có thể cho một hậu nghiệm không chính quy, như tiên nghiệm phẳng theo $\ln \mu$ với 0 số đếm. Lưới che giấu điều này bằng cách vẫn trả về một con số. Một tiên nghiệm cũng có thể hỏng vì quá chắc chắn. Ở nơi $p(\theta) = 0$, hậu nghiệm bằng 0 dù dữ liệu nói gì. Một tiên nghiệm chỉ cho phép $\mu < 10$ sẽ không bao giờ tìm ra $\mu = 15$, dù có thêm bao nhiêu số đếm. Vậy một tiên nghiệm nên dành một chút xác suất cho mọi giá trị có thể có về mặt vật lí.

::: check chk:bay-priors
1. Một lần đo cho 10 số đếm. Trung bình hậu nghiệm với tiên nghiệm phẳng, tiên nghiệm Jeffreys và tiên nghiệm phẳng theo $\ln \mu$ là bao nhiêu?
2. Một tiên nghiệm phẳng theo $\ln \mu$ giữa 1 và 1000. Nó cho $1 < \mu < 10$ xác suất bao nhiêu?
3. Một kết quả trước là $10.0 \pm 0.3$ và một kết quả mới là $10.6 \pm 0.4$, cả hai đều Gauss. Hậu nghiệm là gì khi kết quả thứ nhất làm tiên nghiệm cho kết quả thứ hai?
:::
