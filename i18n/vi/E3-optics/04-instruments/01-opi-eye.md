---
title: Mắt
source: content/E3-optics/04-instruments/01-opi-eye.md
source_hash: "3a6675b7"
translator: agent
reviewed_by: ""
---

Mọi dụng cụ trong chương này cuối cùng đều đưa ánh sáng vào mắt, nên ta xét mắt trước tiên. Mắt là một camera chứa đầy chất lỏng, với thấu kính tự thay đổi được độ tụ.

## Quang học của mắt

@fig:opi-eye cho thấy một mặt cắt của mắt. Ánh sáng vào qua giác mạc, vòm trong suốt ở phía trước, rồi qua đồng tử, lỗ tròn giữa mống mắt có màu. Sau đó ánh sáng đi qua thể thủy tinh và tạo ảnh thật trên màng lưới. Màng lưới là lớp tế bào nhạy sáng ở đáy mắt. Mắt dài khoảng \qty{24}{mm}, và các chất lỏng bên trong có chiết suất khoảng 1,336 [@atchison2000].

::: figure fig:opi-eye {fig=e3-04-eye width=1}
(a) Mặt cắt của mắt phải, nhìn từ trên xuống. Hình gồm giác mạc, mống mắt và đồng tử, thể thủy tinh, cơ mi, màng lưới, điểm vàng và dây thần kinh thị giác. Các tia song song từ một điểm ở xa gặp nhau trên màng lưới. (b) Mắt rút gọn: một mặt cầu bán kính \qty{5.56}{mm}, phía sau là chất lỏng có chiết suất $4/3$. Các tia song song gặp nhau ở sau mặt cầu \qty{22.2}{mm}. Tia hướng tới tâm cong $N$ đi thẳng. Vậy vật ở xa có kích thước góc $\theta$ cho ảnh cao \qty{16.7}{mm} $\times\,\theta$.
:::

Bộ phận nào của mắt làm ánh sáng lệch nhiều nhất? Phần lớn sự khúc xạ xảy ra ở mặt trước giác mạc, nơi chiết suất tăng vọt từ 1,00 trong không khí lên 1,376. Cả giác mạc có độ tụ khoảng $+43\ \mathrm{D}$. Thể thủy tinh nằm trong chất lỏng có chiết suất 1,336, gần với chiết suất của chính nó, khoảng 1,41. Vì vậy nó chỉ góp thêm khoảng $+20\ \mathrm{D}$. Tính cả khoảng cách giữa hai bộ phận, cả mắt có khoảng $+60\ \mathrm{D}$, giá trị ở Chương 3 [@atchison2000].

Trong nhiều trường hợp, mắt rút gọn có thể thay cho cả con mắt. Đó là một mặt cầu bán kính $R = \qty{5.56}{mm}$, phía sau là chất lỏng có chiết suất $n = 4/3$ [@atchison2000]. Độ tụ bằng $(n - 1)/R = 0{,}333/\qty{5.56}{mm}$, tức $+60\ \mathrm{D}$. Theo @eq:lns-surface-focus, các tia song song gặp nhau ở sau mặt cầu $nR/(n - 1) = \qty{22.2}{mm}$. Màng lưới của mắt rút gọn nằm ở đó.

Tia hướng tới tâm cong $N$ gặp mặt cầu theo phương pháp tuyến, nên nó không bị lệch. $N$ nằm trước màng lưới $22{,}2 - 5{,}56 = \qty{16.7}{mm}$. Vậy vật ở xa có kích thước góc nhỏ $\theta$ cho ảnh trên màng lưới có chiều cao
$$ h' = \qty{16.7}{mm} \times \theta $$ {#eq:opi-retina}
Mặt Trời rộng \qty{9.3}{mrad} cho ảnh rộng \qty{0.16}{mm}, giá trị ở Chương 1. Ảnh bị lộn ngược, như trong mọi camera có một thấu kính.

## Sự điều tiết

Mắt bình thường ở trạng thái nghỉ hội tụ các tia song song trên màng lưới, nên nó thấy rõ các vật ở xa. Các tia từ cuốn sách ở \qty{25}{cm} loe ra khi vào mắt, và chúng sẽ gặp nhau ở sau màng lưới. Khoảng cách từ thể thủy tinh tới màng lưới không đổi được, nên mắt thay đổi độ tụ. Khi cơ mi quanh thể thủy tinh co lại, các sợi giữ thể thủy tinh chùng xuống. Thể thủy tinh khi đó tự phồng lên nhờ tính đàn hồi. Sự thay đổi độ tụ này là **sự điều tiết của mắt** (@fig:opi-accommodation).

::: figure fig:opi-accommodation {fig=e3-04-accommodation width=1}
(a) Mắt ở trạng thái nghỉ hội tụ các tia song song từ vật ở xa trên màng lưới. (b) Các tia từ một điểm cách \qty{25}{cm}, không theo tỉ lệ. Mắt ở trạng thái nghỉ sẽ hội tụ chúng ở sau màng lưới (nét đứt). Thể thủy tinh phồng lên và độ tụ tăng thêm $4{,}0\ \mathrm{D}$, nên các tia gặp nhau trên màng lưới.
:::

Vật ở gần cần độ tụ bao nhiêu? Trong mắt rút gọn, khoảng cách ảnh vẫn là \qty{22.2}{mm}. Với $n_1 = 1$ và $n_2 = 4/3$, @eq:lns-surface cho độ tụ cần để vật ở $s_\mathrm{o}$ hội tụ trên màng lưới:
$$ P = 60\ \mathrm{D} + \frac{1}{s_\mathrm{o}} . $$
Vật ở \qty{0.25}{m} cần nhiều hơn vật ở xa $4{,}0\ \mathrm{D}$, và vật ở \qty{0.10}{m} cần nhiều hơn $10\ \mathrm{D}$.

**Điểm cực cận** là điểm gần nhất mà mắt nhìn rõ được khi điều tiết tối đa. Độ tụ tăng thêm lớn nhất, gọi là biên độ điều tiết, giảm theo tuổi vì thể thủy tinh cứng dần. Ở tuổi 20 nó vào khoảng $10\ \mathrm{D}$, với điểm cực cận ở \qty{10}{cm}. Ở tuổi 45 nó giảm còn khoảng $4\ \mathrm{D}$, với điểm cực cận ở \qty{25}{cm}, và ở tuổi 60 còn khoảng $1\ \mathrm{D}$ [@atchison2000]. Sự suy giảm này là lão thị. Vì thế người khoảng 45 tuổi bắt đầu cầm sách xa ra hết tầm tay. Ngành kính mắt và chương này dùng điểm cực cận chuẩn
$$ d_\mathrm{np} = \qty{25}{cm} , $$ {#eq:opi-near-point}
là khoảng cách mà phần lớn mọi người đọc thoải mái. Điểm xa nhất mà mắt nghỉ nhìn rõ là điểm cực viễn. Với mắt bình thường, điểm này ở vô cực.

## Các tật của mắt và kính đeo

Mắt cận thị có độ tụ quá lớn so với độ dài của mắt, thường vì nhãn cầu quá dài. Các tia song song gặp nhau ở trước màng lưới rồi lại loe ra thành một vết mờ (@fig:opi-myopia). Điểm cực viễn ở một khoảng cách hữu hạn, và chỉ các vật ở trong khoảng đó trông rõ nét. Thấu kính phân kì sửa được tật này. Nó làm các tia song song từ vật ở xa loe ra như thể đi ra từ điểm cực viễn. Khi đó mắt nghỉ hội tụ được chúng.

::: figure fig:opi-myopia {fig=e3-04-myopia width=1}
(a) Mắt cận thị có điểm cực viễn $\mathrm{FP}$ ở \qty{0.50}{m}, không theo tỉ lệ. Các tia song song từ vật ở xa gặp nhau ở trước màng lưới rồi lại loe ra thành một vết mờ. (b) Thấu kính phân kì $-2{,}0\ \mathrm{D}$ làm các tia song song loe ra như thể đi ra từ FP. Khi đó mắt nghỉ hội tụ chúng trên màng lưới.
:::

::: example ex:opi-myopia (Kính cho điểm cực viễn ở 0,50 m)
Một mắt cận thị chỉ nhìn rõ tới \qty{0.50}{m}. Tìm độ tụ của kính áp tròng, và của kính đeo cách mắt \qty{12}{mm}, để mắt nhìn rõ các vật ở xa.

*Ước lượng.* Thấu kính phải làm các tia song song trông như đi ra từ khoảng \qty{0.5}{m}, nên $f \approx -\qty{0.5}{m}$ và $P \approx -2\ \mathrm{D}$.

*Lời giải.* Kính áp tròng nằm trên giác mạc, nên khoảng cách tới nó bằng khoảng cách tới mắt. Các tia song song phải ló ra như thể đi ra từ điểm cực viễn, ở trước mắt \qty{0.50}{m}. Điểm đó là tiêu điểm $F'$ của thấu kính phân kì, nên $f = -\qty{0.50}{m}$ và $P = -2{,}0\ \mathrm{D}$. Kính đeo cách mắt \qty{12}{mm} thì điểm cực viễn ở trước kính $0{,}500 - 0{,}012 = \qty{0.488}{m}$. Vậy $f = -\qty{0.488}{m}$ và $P = -2{,}05\ \mathrm{D}$.

*Kiểm tra.* Mắt có điểm cực viễn ở \qty{0.50}{m} thừa $1/0{,}50 = 2{,}0\ \mathrm{D}$ độ tụ đối với vật ở xa. Kính áp tròng bớt đi đúng $2{,}0\ \mathrm{D}$ này, vì độ tụ của các thấu kính mỏng ghép sát nhau thì cộng lại (@eq:lns-contact).
:::

Mắt viễn thị có độ tụ quá nhỏ so với độ dài của mắt. Khi nghỉ, mắt hội tụ các tia song song ở sau màng lưới. Mắt trẻ có thể bù phần thiếu bằng điều tiết. Nhưng khi đó phần điều tiết còn lại cho vật ở gần ít đi, và điểm cực cận lùi ra xa. Thấu kính hội tụ giúp được, chẳng hạn với điểm cực cận ở \qty{1.0}{m} và cuốn sách ở \qty{0.25}{m}. Thấu kính phải tạo ảnh ảo của trang sách ở \qty{1.0}{m}, với $s_\mathrm{i} = -\qty{1.0}{m}$. Công thức thấu kính mỏng cho $P = 1/0{,}25 - 1/1{,}0 = +3{,}0\ \mathrm{D}$. Kính đọc sách cho người lão thị cũng hoạt động như vậy.

Giác mạc cong theo một phương nhiều hơn theo phương kia gây ra loạn thị. Các đường theo một phương trông rõ nét, còn các đường vuông góc với chúng trông mờ. Thấu kính có một mặt trụ, chỉ cong theo một phương, sửa được tật này.

::: check chk:opi-eye
1. Một chữ cái có kích thước góc 5 phút góc, tức \qty{1.45}{mrad}, ở mắt. Tìm chiều cao ảnh của chữ trên màng lưới của mắt rút gọn.
2. Mắt bình thường phải tăng độ tụ thêm bao nhiêu để nhìn rõ vật ở \qty{0.50}{m}?
3. Một mắt có điểm cực viễn ở vô cực và điểm cực cận ở \qty{0.40}{m}. Tìm biên độ điều tiết của mắt.
4. Mắt cận thị cần thấu kính hội tụ hay phân kì? Hãy giải thích bằng vị trí của ảnh.
5. Một mắt có điểm cực viễn ở \qty{2.0}{m}. Tìm độ tụ của kính áp tròng sửa tật cho mắt này.
:::
