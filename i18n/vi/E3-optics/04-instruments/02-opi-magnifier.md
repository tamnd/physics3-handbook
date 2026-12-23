---
title: Kính lúp
source: content/E3-optics/04-instruments/02-opi-magnifier.md
source_hash: "e12283e4"
translator: agent
reviewed_by: ""
---

Một vật trông lớn hay nhỏ là do độ lớn của ảnh trên màng lưới, chứ không phải do độ lớn của vật. Kính lúp làm ảnh ấy lớn hơn, vì nó cho phép mắt đến gần vật hơn.

## Góc trông ở mắt

Với góc nhỏ, vật cao $h$ ở khoảng cách $s$ có kích thước góc $\theta = h/s$ ở mắt. Theo @eq:opi-retina, ảnh trên màng lưới cao \qty{16.7}{mm} $\times\,\theta$. Muốn thấy nhiều chi tiết hơn, bạn đưa vật lại gần, nhưng gần được đến đâu? Mắt không nhìn rõ được vật ở gần hơn điểm cực cận, nên góc lớn nhất mà mắt thường cho một vật nhỏ là
$$ \theta_0 = \frac{h}{d_\mathrm{np}} . $$
Con kiến dài \qty{2.0}{mm} ở \qty{25}{cm} có kích thước góc \qty{8.0}{mrad}.

Thấu kính hội tụ đặt trước mắt cho phép vật đến gần hơn mà mắt vẫn nhìn rõ. Hãy đặt vật tại tiêu điểm $F$ của thấu kính (@fig:opi-magnifier). Khi đó các tia từ mỗi điểm của vật ló ra khỏi thấu kính song song với nhau, như các tia từ vật ở xa. Tia qua tâm thấu kính đi thẳng. Vậy các tia từ đỉnh của vật ló ra dưới góc $\theta = h/f$, dù mắt đặt ở đâu sau thấu kính.

::: figure fig:opi-magnifier {fig=e3-04-magnifier width=1}
(a) Không có thấu kính, vật cao $h$ ở điểm cực cận, cách mắt \qty{25}{cm}, có kích thước góc $\theta_0 = h/d_\mathrm{np}$. (b) Có thấu kính hội tụ, vật nằm tại tiêu điểm $F$. Các tia từ đỉnh của vật ló ra song song, dưới góc $\theta = h/f$, và mắt nghỉ nhìn rõ chúng. Ở đây $f = \qty{100}{mm}$, nên $\theta$ bằng 2,5 lần $\theta_0$. Hai hình vẽ theo tỉ lệ khác nhau.
:::

**Số bội giác** của một dụng cụ là góc trông ở mắt khi có dụng cụ, chia cho góc lớn nhất khi không có nó:
$$ M_\mathrm{A} = \frac{\theta}{\theta_0} . $$ {#eq:opi-angular}
Với kính lúp cho ảnh ở vô cực, $\theta = h/f$ và $\theta_0 = h/d_\mathrm{np}$, nên
$$ M_\mathrm{A} = \frac{d_\mathrm{np}}{f} . $$ {#eq:opi-magnifier}
Số phóng đại ảnh ở Chương 3 ít có ý nghĩa ở đây. Thấu kính tạo ảnh ảo ở vô cực, và không tạo ảnh nào trên màn.

## Ảnh ở điểm cực cận

Mắt được lợi thêm một chút nếu vật dịch vào trong $F$. Khi đó thấu kính tạo ảnh ảo gần hơn vô cực, và mắt điều tiết. Góc lớn nhất có được khi ảnh nằm ở điểm cực cận, $s_\mathrm{i} = -d_\mathrm{np}$, và thấu kính sát mắt. Công thức thấu kính mỏng cho $1/s_\mathrm{o} = 1/f + 1/d_\mathrm{np}$. Góc trông ở mắt là $\theta = h/s_\mathrm{o}$, nên chia cho $\theta_0$ ta được
$$ M_\mathrm{A} = 1 + \frac{d_\mathrm{np}}{f} . $$ {#eq:opi-magnifier-near}

::: example ex:opi-magnifier (Kính lúp 100 mm)
Một kính lúp có $f = \qty{100}{mm}$. Tìm số bội giác khi ảnh ở vô cực và khi ảnh ở điểm cực cận. Trong mỗi trường hợp, vật phải đặt ở đâu?

*Ước lượng.* $d_\mathrm{np}/f = 250/100$, nên kính lúp cho số bội giác lớn hơn 2 một chút.

*Lời giải.* Khi ảnh ở vô cực, vật nằm tại $F$, cách thấu kính \qty{100}{mm}. @eq:opi-magnifier cho $M_\mathrm{A} = 250/100 = 2{,}5$. Khi ảnh ở điểm cực cận, $1/s_\mathrm{o} = 1/100 + 1/250$, nên vật nằm tại $s_\mathrm{o} = \qty{71.4}{mm}$. @eq:opi-magnifier-near cho $M_\mathrm{A} = 3{,}5$.

*Kiểm tra.* Góc trông ở mắt là $h/s_\mathrm{o}$. Với con kiến dài \qty{2.0}{mm}, góc đó là $2{,}0/71{,}4 = \qty{28.0}{mrad}$, so với \qty{8.0}{mrad} ở điểm cực cận, và tỉ số là 3,5.
:::

Thấu kính \qty{5}{mm} sẽ cho 50 lần, nhưng thấu kính có tiêu cự ngắn như vậy thì nhỏ và rất cong. Quang sai tăng lên và mắt phải gần như chạm vào kính. Vì thế kính lúp đơn chỉ đạt khoảng 10 tới 20 lần. Kính lúp của thợ đồng hồ ghi $10\times$ có $f = \qty{25}{mm}$. Muốn hơn nữa, kính hiển vi trước hết tạo một ảnh thật lớn, rồi một kính lúp quan sát ảnh đó.

::: check chk:opi-magnifier
1. Thấu kính $+20\ \mathrm{D}$ được dùng làm kính lúp, cho ảnh ở vô cực. Tìm $f$ và $M_\mathrm{A}$.
2. Cũng thấu kính đó cho ảnh ở điểm cực cận. Tìm $M_\mathrm{A}$ và khoảng cách từ vật tới thấu kính.
3. Kính lúp cho ảnh ở vô cực không tạo ảnh thật nào. Vì sao vật vẫn trông lớn hơn khi nhìn qua nó?
4. Vì sao số bội giác dùng điểm cực cận mà không dùng khoảng cách của vật?
:::
