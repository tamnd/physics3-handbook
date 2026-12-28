---
title: Khoảng từ hàm hợp lí
source: content/F6-data-analysis-for-physicists/02-likelihood/05-lik-intervals.md
source_hash: "98a1b22f"
translator: agent:m1ch08
reviewed_by: ""
---

Phép khớp đặt đỉnh ở 124,64 GeV. Khối lượng thật có thể cách đó bao xa? Còn đỉnh Z thì nằm thấp hơn khối lượng của Z 0,7 GeV. Đó là dấu hiệu có chuyện, hay chỉ là độ tản mát của 47 sự kiện?

## Độ rộng của đỉnh

Gần đỉnh, $\ln L$ trông như một parabol, nên hãy khai triển nó quanh $\hat\theta$ đến bậc hai. Đạo hàm bậc nhất bằng không ở đó, nên
$$ \ln L(\theta) \approx \ln L(\hat\theta) + \frac{1}{2} \frac{\mathrm{d}^2 \ln L}{\mathrm{d}\theta^2} (\theta - \hat\theta)^2 . $$
Logarit của một hàm Gauss có độ lệch chuẩn $\hat\sigma$ là $-(\theta - \hat\theta)^2/2\hat\sigma^2$ cộng một hằng số. Hai biểu thức trùng nhau khi
$$ \frac{1}{\hat\sigma^2} = -\frac{\mathrm{d}^2 \ln L}{\mathrm{d}\theta^2} \bigg|_{\hat\theta} . $$ {#eq:lik-curvature}
Đỉnh nhọn cho $\hat\sigma$ nhỏ, đỉnh bẹt cho $\hat\sigma$ lớn. Quy tắc này cho lại những kết quả bạn đã biết từ F2:

| Trường hợp | $-\mathrm{d}^2\ln L/\mathrm{d}\theta^2$ tại đỉnh | $\hat\sigma$ | Giá trị |
| --- | --- | --- | --- |
| 12 khối lượng, mỗi cái có $\sigma = 2$ GeV | $n/\sigma^2$ | $\sigma/\sqrt{n}$ | 0,58 GeV |
| một số đếm 12 | $k/\mu^2 = 1/k$ | $\sqrt{k}$ | 3,46 |
| 20 thời gian phân rã | $n/\hat\tau^2$ | $\hat\tau/\sqrt{n}$ | 0,50 μs |
| đỉnh Z của @sec:lik-maximum | $-S'(\hat M) = 7.148$ GeV⁻² | $1/\sqrt{7.148}$ | 0,37 GeV |

Hàng đầu là độ bất định của một giá trị trung bình, $\sigma/\sqrt{n}$, còn hàng thứ hai là quy tắc $u = \sqrt{N}$ cho một số đếm. Hàm hợp lí cho cả hai từ một quy tắc duy nhất.

## Giảm một nửa

Thay $\theta - \hat\theta = \pm\hat\sigma$ vào parabol, ta thấy ở đó nó đã giảm đúng $1/2$. Điều này gợi ý một quy tắc dùng được cả khi không có parabol. Lấy làm khoảng mọi giá trị của $\theta$ mà tại đó $\ln L$ còn cách đỉnh không quá $1/2$:
$$ \ln L(\theta) \ge \ln L(\hat\theta) - \tfrac{1}{2} . $$ {#eq:lik-half}
Tập này là **khoảng hợp lí**. Nơi $\ln L$ là parabol, nó bằng $\hat\theta \pm \hat\sigma$; nơi khác, khoảng không đối xứng quanh $\hat\theta$.

::: example ex:lik-count-interval (Khoảng của 12 số đếm)
Một khoảng của biểu đồ tần số chứa 12 số đếm. Hãy tìm khoảng hợp lí của giá trị trung bình $\mu$.

*Ước lượng.* Độ cong cho $\hat\sigma = \sqrt{12} = 3.46$, nên khoảng hẳn ở gần 8,5 đến 15,5.

*Giải.* Theo @eq:lik-half, hai đầu mút là nghiệm của $12\ln\mu - \mu = 12\ln 12 - 12 - \tfrac{1}{2}$. Dò ở mỗi phía của 12, ta được $\mu = 8.86$ và $\mu = 15.81$. Vậy $\mu = 12^{+3.81}_{-3.14}$.

*Kiểm tra.* Tại 8,86, $12\ln(8.86/12) + 3.14 = -3.64 + 3.14 = -0.50$. Khoảng phía trên 12 dài hơn phía dưới, vì $\ln L$ Poisson giảm chậm hơn về phía $\mu$ lớn.
:::

Phép dò là hàm `Interval`. Nó bước dần ra từ đỉnh cho đến khi $\ln L$ đã giảm hơn $1/2$, rồi chia đôi bước cuối cho đến khi tìm được đầu mút:

```go file=examples/F6/likelihood/likelihood.go region=interval
// Interval returns the values on each side of top, the maximum of the
// log-likelihood l, where l has fallen by 1/2. It walks out from top in
// steps of step and then halves the last step 50 times. If l has not
// fallen by 1/2 at the limit lo or hi of the parameter, it returns the limit.
func Interval(l func(float64) float64, top, step, lo, hi float64) (a, b float64) {
    cut := l(top) - 0.5
    edge := func(dir, limit float64) float64 {
        in := top
        for in != limit {
            out := in + dir*step
            if (out-limit)*dir > 0 {
                out = limit
            }
            if l(out) < cut {
                for i := 0; i < 50; i++ {
                    mid := (in + out) / 2
                    if l(mid) >= cut {
                        in = mid
                    } else {
                        out = mid
                    }
                }
                return (in + out) / 2
            }
            in = out
        }
        return limit
    }
    return edge(-1, lo), edge(1, hi)
}
```

Hai mươi thời gian phân rã của @ex:lik-muon cho $\hat\tau = 2.25$ μs và khoảng từ 1,81 đến 2,84 μs. Khoảng vươn 0,59 μs lên trên ước lượng và 0,44 μs xuống dưới, so với $\pm 0.50$ từ độ cong. @fig:lik-curve vẽ đường cong và khoảng của nó, và trong hình động, các thanh trượt chọn số thời gian và mẫu. Với một thời gian, khoảng chạy từ 1,32 đến 10,31 μs. Với 200 thời gian, độ dài của nó chỉ còn 0,31 μs, và nó trông đối xứng.

::: figure fig:lik-curve {fig=f6-02-lik-curve width=1 interactive=lik-curve}
Độ giảm của $\ln L$ theo thời gian sống, với khoảng hợp lí được tô và thời gian sống thật, 2,197 μs, vẽ nét đứt. (a) 20 thời gian của @ex:lik-muon: $\hat\tau = 2.25$ μs, và khoảng từ 1,81 đến 2,84 μs chứa giá trị thật. (b) Năm thời gian đầu trong số đó: $\hat\tau = 3.43$ μs, và khoảng từ 2,26 đến 5,56 μs bỏ lỡ nó.
:::

Đỉnh của các sự kiện CMS cũng có khoảng: đường cong của @fig:lik-unbinned đã giảm $1/2$ tại 123,31 và tại 126,05 GeV. Vậy $\hat M = 124.64^{+1.41}_{-1.33}$ GeV.

## Vì sao là một nửa

Vì sao khoảng này lại có ý nghĩa? Giả sử $\hat\theta$ tản mát quanh $\theta$ thật theo một hàm Gauss có độ lệch chuẩn $\hat\sigma$. Khi đó $\hat\theta \pm \hat\sigma$ chứa giá trị thật trong 68,3 phần trăm số thí nghiệm, theo @sec:dis-gaussian. Giảm $1/2$ là cùng phát biểu ấy, nói bằng ngôn ngữ của $\ln L$, còn giảm 2 cho $\pm 2\hat\sigma$ và 95,4 phần trăm.

Phép giảm vẫn dùng được cả nơi parabol không còn đúng. Đổi tên tham số không làm thay đổi các giá trị của $L$, như @sec:lik-function đã chỉ ra. Vậy nếu $\ln L$ là parabol theo một tham số khác, phép giảm $1/2$ tìm ra cùng khoảng ấy ở đó. Lấy tốc độ phân rã $\lambda = 1/\tau$. Khoảng của nó là $1/2.84$ đến $1/1.81$, tức 0,352 đến 0,551 μs⁻¹, không cần tính thêm gì. Quy tắc độ cong cho một khoảng theo $\lambda$ khác với theo $\tau$, và hai khoảng không thể cùng đúng (@exr:lik-rate-interval).

Một khoảng có thể hẹp đến đâu? Hãy lấy trung bình độ cong của @eq:lik-curvature trên nhiều bộ dữ liệu rút tại $\theta$ thật. Giá trị trung bình đó là thông tin Fisher $I(\theta)$. Giới hạn Cramér-Rao nói rằng không ước lượng không chệch nào có phương sai dưới $1/I(\theta)$. Với $n$ thời gian phân rã, $I = n/\tau^2$, nên giới hạn là $\tau^2/n$. Thời gian trung bình đạt đúng giới hạn ấy, như dữ liệu mô phỏng của @sec:lik-maximum đã cho thấy. Một ước lượng từ trung vị tản mát nhiều hơn (@exr:lik-cramer-rao). Với nhiều sự kiện, ước lượng hợp lí cực đại tiến sát giới hạn, và đó là lí do các nhà vật lí dùng nó. math3:P2 dẫn ra giới hạn này.

## Z có nằm đúng chỗ không?

::: example ex:lik-z-gap (Đỉnh Z khi mô hình có độ phân giải)
Bốn mươi bảy sự kiện từ 80 đến 100 GeV đã cho $\hat M = 90.48$ GeV với chỉ một đường Breit-Wigner. Khối lượng của Z là 91,1876 GeV [@navas2024]. Khoảng cách 0,7 GeV có đáng ngạc nhiên không, khi mô hình đã tính đến độ phân giải của máy dò?

*Ước lượng.* Độ cong đã cho $\hat\sigma = 0.37$ GeV, nên khoảng cách vào cỡ hai độ lệch chuẩn. Độ phân giải chừng 1,5 GeV từ @sec:prb-transform làm mỗi sự kiện nhòe rộng ra, nên khoảng hẳn sẽ dài ra và khoảng cách thu nhỏ lại.

*Giải.* Một khối lượng đo được bằng khối lượng thật cộng một sai số Gauss có độ lệch chuẩn $\sigma_\mathrm{det}$. Mật độ của nó là đường Breit-Wigner lấy trung bình theo sai số ấy. Kiểu `Voigt` của gói tính trung bình này bằng quy tắc Simpson trên sáu độ lệch chuẩn ở mỗi phía. Sau đó nó chia cho diện tích từ 80 đến 100 GeV. Bảng cho phép khớp với bốn độ phân giải; cột cuối là độ giảm của $\ln L$ từ đỉnh đến 91,1876 GeV.

| $\sigma_\mathrm{det}$ (GeV) | $\hat M$ (GeV) | Khoảng hợp lí (GeV) | Độ giảm tại 91,1876 GeV |
| --- | --- | --- | --- |
| 0 | 90,48 | 90,12 đến 90,88 | 1,50 |
| 0,9 | 90,62 | 90,23 đến 91,01 | 1,04 |
| 1,5 | 90,63 | 90,16 đến 91,10 | 0,70 |
| 2,1 | 90,75 | 90,24 đến 91,26 | 0,36 |

Với $\sigma_\mathrm{det} = 1.5$ GeV, khoảng hụt khối lượng Z 0,09 GeV. Nơi $\ln L$ là parabol, độ giảm $\Delta$ ứng với khoảng cách $z = \sqrt{2\Delta}$ độ lệch chuẩn. Độ giảm 0,70 cho $z = \sqrt{1.40} = 1.18$.

*Kiểm tra.* Một biến Gauss rơi cách giá trị trung bình 1,18 độ lệch chuẩn trở lên, về phía nào cũng được, với xác suất 0,24. Vậy cứ khoảng bốn bộ 47 sự kiện thì có một bộ cho khoảng cách lớn như vậy. Không có độ phân giải, độ giảm 1,50 cho $z = 1.73$ và xác suất 0,08.
:::

Vậy khoảng cách không đáng ngạc nhiên, một khi mô hình biết máy dò làm gì. Độ phân giải tác động hai lần. Nó đẩy ước lượng lên 0,15 GeV, và nó nới khoảng từ 0,76 lên 0,94 GeV. Trên dải độ phân giải mà Chương 1 cho phép, $z$ chạy từ 1,44 đến 0,85. Vẫn còn một khoảng cách, và mô hình thiếu một nguyên nhân đã biết. Một lepton bức xạ một photon thì mất năng lượng, làm cho đỉnh có một đuôi ở phía thấp. @fig:lik-interval vẽ các đường cong.

::: figure fig:lik-interval {fig=f6-02-interval width=1}
Khoảng hợp lí từ độ giảm $1/2$ của $\ln L$, tại đường ngang mảnh. (a) Một số đếm 12: $\ln L$ Poisson (màu nhấn) cho 8,86 đến 15,81, còn parabol có cùng độ cong (nét đứt) cho $12 \pm 3.46$. (b) 47 sự kiện của đỉnh Z: chỉ một đường Breit-Wigner (nét đứt) và cùng đường ấy bị nhòe bởi độ phân giải 1,5 GeV (màu nhấn). Tại khối lượng của Z, 91,19 GeV (chấm chấm), chúng đã giảm 1,50 và 0,70.
:::

## Khi nào nó thất bại

Một số đếm bằng không cho $\ln L = -\mu$, với đỉnh nằm ở mép, $\mu = 0$, nơi độ dốc khác không. Phép giảm $1/2$ cho khoảng từ 0 đến 0,5, quá ngắn, như @sec:lik-toys chỉ ra. Quy tắc đã giả định một đỉnh có độ dốc bằng không, và mọi đỉnh nằm ở mép miền cho phép đều phá vỡ nó.

Với hai tham số, khoảng của tham số này phải để tham số kia nhận giá trị tốt nhất của nó. Đường cong của @fig:lik-unbinned làm đúng như vậy, vì nó tìm $s$ tốt nhất tại mọi $M$. Nếu giữ cố định $s$ ở 0,253, đỉnh sẽ nhọn hơn và khoảng sẽ quá ngắn. Chương 8 gọi đường cong của các giá trị tốt nhất là hàm hợp lí profile.

Một đường cong có hai đỉnh cao gần bằng nhau cho một tập gồm hai mảnh. Khi đó khoảng nói được rất ít, và một hình vẽ $\ln L$ trên lưới cho biết nhiều hơn bất kì con số nào.

Ý nghĩa của 68,3 phần trăm dựa trên giả định $\hat\theta$ tản mát theo hàm Gauss. Với 28 sự kiện, hay với một số đếm gần 1, đó chỉ là hi vọng, và mục tiếp theo sẽ kiểm tra nó.

::: check chk:lik-intervals
1. Một logarit hàm hợp lí là $\ln L(\theta) = -2(\theta - 5)^2$. $\hat\sigma$ và khoảng hợp lí bằng bao nhiêu?
2. Một khoảng của biểu đồ tần số chứa 100 số đếm, và khoảng hợp lí là 90,33 đến 110,34. Vì sao nó gần đối xứng hơn khoảng của 12 số đếm?
3. Phép khớp đỉnh Z với $\sigma_\mathrm{det} = 2.1$ GeV đã giảm 0,36 tại 91,19 GeV. Đó là bao nhiêu độ lệch chuẩn?
:::
