---
title: Huygens và Fresnel
source: content/E3-optics/10-diffraction/01-dif-huygens-fresnel.md
source_hash: "47919b92"
translator: agent
reviewed_by: ""
---

M2 dựng mỗi mặt sóng mới từ các sóng con của mặt sóng cũ, theo nguyên lí Huygens (M2, Chương 12, @sec:itf-huygens). M2 cộng các sóng con của một khe hở cùng với pha của chúng, và tìm ra cách âm thanh lan ra sau một cánh cửa. Ở đó còn bỏ ngỏ hai điểm: vì sao không có sóng nào chạy ngược lại từ mặt sóng, và sóng con mạnh bao nhiêu theo mỗi hướng. Huygens không gặp hai điểm này, vì quy tắc năm 1690 của ông chỉ vẽ mặt tiếp xúc với mọi sóng con [@huygens1690]. Năm 1818, Augustin Fresnel gán cho mỗi sóng con một pha, để các sóng con có thể triệt tiêu nhau cũng như cộng vào nhau [@fresnel1826]. Mục này viết tổng của ông với đủ mọi thừa số, và tìm xem khi nào tổng trở nên đơn giản.

## Sóng con có pha

Cho ánh sáng có một bước sóng $\lambda$ chiếu vuông góc vào một màn chắn sáng có một lỗ. Gọi trường của ánh sáng tại một điểm của lỗ là $E_A$. Chia lỗ thành các mảnh nhỏ có diện tích $\mathrm{d}A$. Mỗi mảnh đóng vai trò nguồn của một sóng cầu cùng tần số, gọi là sóng con. Tại điểm $P$ cách mảnh một khoảng $r$, sóng con đã giảm theo $1/r$. Pha của sóng con trễ đi $kr$, với $k = 2\pi/\lambda$. Trường tại $P$ là tổng của mọi sóng con (@fig:dif-wavelets):
$$ E_P = \frac{i}{\lambda}\int_A E_A\,K(\chi)\,\frac{e^{-ikr}}{r}\,\mathrm{d}A , \qquad K(\chi) = \frac{1 + \cos\chi}{2} . $$ {#eq:dif-huygens-fresnel}
Thừa số $e^{-ikr}$ là pha của sóng đã đi quãng đường $r$, theo dạng $e^{i(\omega t - kr)}$ của sách này. Góc $\chi$ nằm giữa pháp tuyến của lỗ và đường thẳng nối mảnh với $P$.

::: figure fig:dif-wavelets {fig=e3-10-wavelets width=1}
(a) Sóng phẳng tới một lỗ trên màn chắn sáng. Mỗi mảnh của lỗ phát ra một sóng con. Ba sóng con tới điểm $P$ theo các đường dài $r_1$, $r_2$ và $r_3$, chênh nhau những phần của bước sóng. Góc $\chi$ nằm giữa pháp tuyến và đường thẳng tới $P$. (b) Hệ số nghiêng $K(\chi)$ theo $\chi$. Hệ số bằng 1 ở phía thẳng trước và bằng 0 ở phía thẳng sau.
:::

Mỗi điểm của mặt sóng đóng vai trò nguồn của một sóng con, và trường phía sau là tổng của các sóng con cùng với pha của chúng. Quy tắc này là **nguyên lí Huygens-Fresnel**. Hai phần của @eq:dif-huygens-fresnel cần giải thích thêm. Thừa số $K(\chi)$ gọi là hệ số nghiêng. Hệ số này bằng 1 ở phía thẳng trước, $1/2$ ở góc vuông và 0 ở phía thẳng sau. Vì vậy các sóng con không gửi sóng nào về phía sau. Thừa số $i/\lambda$ đặt độ lớn và pha của tổng. Thừa số này suy ra từ một phép thử. Khi không có màn chắn nào, các sóng con của sóng phẳng phải cộng lại thành chính sóng phẳng đó ở xa hơn. Fresnel phải đoán cả hai thừa số. Năm 1882, Gustav Kirchhoff suy ra chúng từ phương trình sóng [@kirchhoff1883].

Tổng cần trường $E_A$ trong lỗ, và Fresnel chọn cách đơn giản. Ông lấy trường trong lỗ bằng trường của ánh sáng khi không có màn chắn. Ở mặt sau của màn chắn, ông lấy trường bằng không. Trường thật khác với lựa chọn này trong khoảng một bước sóng quanh mép. Với lỗ rộng nhiều bước sóng, dải đó chỉ là phần nhỏ của toàn bộ, và lựa chọn này dùng tốt.

Gần trục, góc $\chi$ nhỏ, nên $K$ gần bằng 1. Trên khắp lỗ, khoảng cách $r$ ở mẫu số chỉ thay đổi một phần nhỏ so với chính nó. Nên có thể lấy nó bằng khoảng cách $L$ tới màn. Pha $kr$ thì khác. Khi $r$ thay đổi nửa bước sóng, sóng con quay ngược lại, hướng về phía kia. Nên phải giữ pha cẩn thận, ngay cả ở chỗ $r$ hầu như không đổi. Chỉ một điều này tạo nên mọi ảnh nhiễu xạ của chương.

## Gần và xa

Chương 1 cho thấy bóng của một khe đổi hình dạng khi màn lùi ra xa. Vậy khi nào pha có thể viết ở dạng đơn giản? Xét một khe dài có độ rộng $a = 2b$, được chiếu vuông góc, để $E_A$ như nhau tại mọi điểm. Đo $x'$ ngang qua khe từ giữa khe, và đo $X$ trên màn ở khoảng cách $L$. Khoảng cách từ điểm $x'$ tới điểm $X$ là
$$ r = \sqrt{L^2 + (X - x')^2} \approx L + \frac{(X - x')^2}{2L} , $$
trong đó dạng thứ hai dùng $\sqrt{1 + u} \approx 1 + u/2$ với $u$ nhỏ (math3:N1). Khai triển bình phương:
$$ r \approx L + \frac{X^2}{2L} - \frac{Xx'}{L} + \frac{x'^2}{2L} . $$
Hai số hạng đầu như nhau với mọi điểm của khe. Chúng cho mọi sóng con cùng một pha, nên chúng không có mặt trong độ rọi năng lượng. Số hạng thứ ba thay đổi tỉ lệ với $x'$. Với $\theta = X/L$, số hạng này bằng $-x'\theta$, là độ thay đổi đường đi tới một điểm xa theo hướng $\theta$, như ở Chương 7. Số hạng cuối tăng theo bình phương của $x'$. Ở mép khe, số hạng này thêm quãng đường $b^2/(2L)$, và thêm pha $kb^2/(2L) = \pi b^2/(\lambda L)$.

Pha này ở mép bằng $\pi$ nhân với số
$$ N_\mathrm{F} = \frac{b^2}{\lambda L} , $$ {#eq:dif-fresnel-number}
gọi là **số Fresnel**. Ở đây $b$ là nửa độ rộng của khe hoặc bán kính của lỗ tròn. Đường đi từ mép dài hơn đường đi từ giữa một lượng $N_\mathrm{F}\lambda/2$. Nên $N_\mathrm{F}$ đếm số nửa bước sóng trong hiệu này.

Khi $N_\mathrm{F} \ll 1$, pha cuối vẫn nhỏ hơn nhiều so với $\pi$ ngay cả ở mép, và có thể bỏ nó đi. Khi đó pha của mỗi sóng con chỉ phụ thuộc vào $x'$ qua $x'\theta$. Tổng chỉ phụ thuộc vào hướng $\theta$. Nên ảnh nhiễu xạ giữ nguyên hình dạng khi $L$ tăng, và độ rộng của ảnh tăng tỉ lệ với $L$. Đây là **nhiễu xạ Fraunhofer**, hay nhiễu xạ trong trường xa. Khi $N_\mathrm{F}$ cỡ 1 hoặc lớn hơn, số hạng cuối làm các sóng con gần mép quay đi một phần lớn của một vòng. Khi đó ảnh nhiễu xạ đổi hình dạng theo khoảng cách, và được gọi là nhiễu xạ Fresnel, hay nhiễu xạ trong trường gần. Với $N_\mathrm{F} \gg 1$, tổng cho lại bóng sắc nét của mô hình tia, với các vân mảnh ở mép bóng. @fig:dif-fresnel-number cho thấy cả ba trường hợp với một khe.

::: figure fig:dif-fresnel-number {fig=e3-10-fresnel-number width=1 interactive=dif-near-far}
Độ rọi năng lượng sau một khe rộng \qty{1.0}{mm} trong ánh sáng đỏ \qty{650}{nm}, tính từ @eq:dif-huygens-fresnel, theo khoảng cách $X$ tới trục. Mỗi ô có thang riêng, và một dải xám đánh dấu độ rộng của khe. (a) Ở \qty{0.10}{m}, $N_\mathrm{F} = 3{,}85$: đỉnh phẳng rộng bằng khe, có gợn. (b) Ở \qty{1.0}{m}, $N_\mathrm{F} = 0{,}385$: một bướu, rộng cỡ bằng khe. (c) Ở \qty{10}{m}, $N_\mathrm{F} = 0{,}0385$: ảnh nhiễu xạ xa, gồm vân sáng giữa rộng \qty{13}{mm} và các vân sáng yếu ở hai bên. Trong hình động, hãy dời màn từ \qty{1}{mm} tới \qty{10}{m}, và xem bóng biến thành ảnh nhiễu xạ xa.
:::

Chương 1 dùng tỉ số $a^2/(\lambda L)$, với độ rộng toàn phần $a$ của khe. Vì $a = 2b$, tỉ số đó bằng $4N_\mathrm{F}$. Với ba khe của @fig:lit-rays-or-waves, các số Fresnel là 4,8; 0,048 và 0,00048. Trường xa bắt đầu ở chỗ $L \gg b^2/\lambda$. M2 đặt điểm bắt đầu ở khoảng $a^2/\lambda$, tức là $4b^2/\lambda$, nên đòi hỏi nhiều hơn một chút. Với sợi tóc dày \qty{70}{\micro m}, $b^2/\lambda$ bằng \qty{1.9}{mm} trong ánh sáng đỏ. Bức tường cách \qty{2.0}{m} xa hơn thế một nghìn lần, nên các đốm của @fig:dif-opening là ảnh nhiễu xạ xa.

Lỗ lớn cần quãng đường dài để tới trường xa. Khe rộng \qty{1.0}{mm} cần xa hơn nhiều so với \qty{0.38}{m}. Gương kính thiên văn đường kính \qty{2.4}{m} cần xa hơn nhiều so với \qty{2600}{km}. Thấu kính đưa trường xa lại gần. Đặt một thấu kính có tiêu cự $f$ sau lỗ. Thấu kính đưa mọi ánh sáng rời lỗ theo hướng $\theta$ tới một điểm trên mặt phẳng tiêu, tại $X = f\theta$. Trên mặt phẳng tiêu, pha mà thấu kính thêm vào triệt tiêu số hạng cuối của khai triển. Nên mặt phẳng tiêu của kính thiên văn, máy ảnh hay mắt cho thấy ảnh nhiễu xạ xa của lỗ đặt trước nó. Chương 11 xây dựng tiếp trên điều này.

::: example ex:dif-fresnel-lab (Ba cách bố trí)
Tìm số Fresnel của mỗi cách bố trí, và cho biết nó có cho ảnh nhiễu xạ xa hay không. (a) Sợi tóc dày \qty{70}{\micro m} trong chùm tia đỏ \qty{650}{nm}, với bức tường cách \qty{2.0}{m}. (b) Lỗ kim đường kính \qty{1.0}{mm} trong cùng chùm tia đó, với màn cách \qty{1.0}{m}. (c) Cửa sổ rộng \qty{1.0}{m} trong ánh nắng, lấy bằng \qty{550}{nm}, với bức tường cách \qty{5.0}{m}.

*Ước lượng.* So sánh $b$ với $\sqrt{\lambda L}$, vào khoảng \qty{1}{mm} với (a) và (b) và khoảng \qty{2}{mm} với (c). Sợi tóc nhỏ hơn nhiều, lỗ kim cỡ bằng, còn cửa sổ lớn hơn rất nhiều.

*Lời giải.* (a) Ở đây $b = \qty{35}{\micro m}$, và @eq:dif-fresnel-number cho
$$ N_\mathrm{F} = \frac{(35 \times 10^{-6}\,\mathrm{m})^2}{650 \times 10^{-9}\,\mathrm{m} \times 2.0\,\mathrm{m}} = 9.4 \times 10^{-4} . $$
(b) Ở đây $b = \qty{0.50}{mm}$, nên $N_\mathrm{F} = (0{,}50 \times 10^{-3})^2/(650 \times 10^{-9} \times 1{,}0) = 0{,}38$. (c) Ở đây $b = \qty{0.50}{m}$, nên $N_\mathrm{F} = 0{,}25/(550 \times 10^{-9} \times 5{,}0) = 9{,}1 \times 10^4$.

*Kiểm tra.* Sợi tóc cho ảnh nhiễu xạ xa. Lỗ kim nằm giữa gần và xa, nên ảnh vẫn thay đổi khi màn dịch chuyển. Cửa sổ cho bóng sắc nét, với các vân rộng khoảng một milimét ở mép. Ba đáp số khớp với ước lượng.
:::

::: check chk:dif-huygens-fresnel
1. Tìm hệ số nghiêng $K$ tại $\chi = 0$, $90^\circ$ và $180^\circ$.
2. Một khe rộng \qty{0.20}{mm} được chiếu bằng ánh sáng \qty{650}{nm}. Tìm số Fresnel của khe ở \qty{2.0}{m}, và khoảng cách $b^2/\lambda$ mà trường xa cần.
3. Gần trục, vì sao có thể lấy $1/r$ của @eq:dif-huygens-fresnel bằng $1/L$, còn $e^{-ikr}$ thì không?
4. Một thấu kính tiêu cự \qty{0.50}{m} đặt sau một khe. Ánh sáng rời khe ở $\theta = 6{,}5 \times 10^{-3}$ rad tới chỗ nào trên mặt phẳng tiêu?
:::
