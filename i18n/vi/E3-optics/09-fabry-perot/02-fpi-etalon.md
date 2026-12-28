---
title: Giao thoa kế Fabry-Pérot
source: content/E3-optics/09-fabry-perot/02-fpi-etalon.md
source_hash: "0ff412a3"
translator: agent
reviewed_by: ""
---

Các đỉnh sắc nét ở @sec:fpi-many-beams tạo nên dụng cụ tinh để đo ánh sáng. Vào những năm 1890, Charles Fabry và Alfred Pérot giữ hai tấm thủy tinh tráng bạc song song, cách nhau một khoảng cố định. Họ nhìn các ngọn đèn qua chúng. Mỗi vạch của đèn cho một hệ vân tròn sáng mảnh. Hai vạch có bước sóng gần nhau cho hai hệ vân [@fabry1899]. Mục này tìm vị trí của các đỉnh và độ hẹp của chúng. Mục cũng tìm xem hai vạch được gần nhau tới mức nào trước khi các vân tròn của chúng nhập làm một.

Cặp gương song song dùng theo cách này là **giao thoa kế Fabry-Pérot**. Khi khe cố định, nhờ miếng đệm hoặc nhờ hai mặt của cùng một bản, dụng cụ thường được gọi là etalon. Khi một gương dịch chuyển, dụng cụ quét các đỉnh của nó qua một phổ.

## Khoảng phổ tự do

Đỉnh nằm ở chỗ $\delta$ là một số nguyên vòng, $\delta = 2\pi m$. Theo @eq:fpi-delta, đây là điều kiện
$$ 2nd\cos\theta = m\lambda , $$ {#eq:fpi-peaks}
trong đó số nguyên $m$ là bậc giao thoa của đỉnh. Xét ánh sáng tới vuông góc, với $\theta = 0$, và viết điều kiện theo tần số $\nu = c/\lambda$. Khi đó các đỉnh nằm ở $\nu_m = mc/(2nd)$, cách đều nhau theo tần số. Khoảng cách giữa hai đỉnh liền nhau là **khoảng phổ tự do**,
$$ \Delta\nu_\mathrm{FSR} = \frac{c}{2nd} . $$ {#eq:fpi-fsr}
Nó là nghịch đảo của thời gian ánh sáng đi một lượt đi về trong khe. Theo bước sóng, các đỉnh cách nhau $\Delta\lambda_\mathrm{FSR} = \lambda^2/(2nd)$, từ $\Delta\lambda = \lambda^2\,\Delta\nu/c$.

Vì sao khoảng này gọi là tự do? Hai vạch có tần số chênh nhau đúng $\Delta\nu_\mathrm{FSR}$ cho đỉnh ở cùng các vị trí, lệch nhau một bậc. Etalon không phân biệt được chúng. Vì vậy nó chỉ đo phổ mà không nhầm lẫn trong phạm vi một khoảng phổ tự do.

::: example ex:fpi-etalon-5mm (Etalon 5 mm)
Hai gương đặt cách nhau \qty{5.00}{mm} trong không khí. Tìm khoảng phổ tự do theo tần số, và theo bước sóng gần vạch vàng của natri ở \qty{589.0}{nm}. Tìm cả bậc giao thoa của đỉnh theo phương pháp tuyến.

*Ước lượng.* Một lượt đi về dài \qty{1}{cm} mất khoảng \qty{33}{ps}, và nghịch đảo của thời gian này vào khoảng \qty{30}{GHz}.

*Lời giải.* @eq:fpi-fsr với $n = 1$ cho
$$ \Delta\nu_\mathrm{FSR} = \frac{\qty{2.998e8}{m/s}}{2 \times \qty{5.00e-3}{m}} = \qty{30.0}{GHz} . $$
Theo bước sóng, $\Delta\lambda_\mathrm{FSR} = (\qty{589.0e-9}{m})^2/\qty{0.0100}{m} = \qty{3.47e-11}{m}$, tức \qty{0.0347}{nm}. Bậc giao thoa là $m = 2d/\lambda = \qty{0.0100}{m}/\qty{589.0e-9}{m} = 16\,978$.

*Kiểm tra.* Ánh sáng có tần số $c/\lambda = \qty{509}{THz}$, và $16\,978 \times \qty{30.0}{GHz} = \qty{509}{THz}$.
:::

## Độ mịn

Các đỉnh cách nhau $2\pi$ theo $\delta$, và mỗi đỉnh rộng $\varepsilon = 4/\sqrt{F}$ (@eq:fpi-width). Tỉ số của hai đại lượng này là **độ mịn**,
$$ \mathcal{F} = \frac{2\pi}{\varepsilon} = \frac{\pi\sqrt{F}}{2} = \frac{\pi\sqrt{R}}{1 - R} . $$ {#eq:fpi-finesse}
Độ mịn cho biết bao nhiêu độ rộng đỉnh xếp vừa một khoảng phổ tự do. Vậy theo tần số, mỗi đỉnh có độ rộng toàn phần
$$ \delta\nu = \frac{\Delta\nu_\mathrm{FSR}}{\mathcal{F}} . $$ {#eq:fpi-peak-width}
Độ mịn cũng đếm số chùm. Với $R$ gần 1, $\mathcal{F}/\pi$ gần bằng $1/(1 - R)$, tức số chùm có đóng góp trong đường xoắn ốc ở @fig:fpi-phasors. Độ mịn chỉ phụ thuộc vào các gương. Khe dài hơn cho đỉnh hẹp hơn, nhưng các đỉnh cũng gần nhau hơn theo cùng thừa số.

::: example ex:fpi-finesse-95 (Gương 95 phần trăm)
Các gương của etalon ở @ex:fpi-etalon-5mm phản xạ 95 phần trăm và không hấp thụ gì. Tìm hệ số độ mịn, độ mịn, và độ rộng của đỉnh theo tần số.

*Ước lượng.* Mỗi lượt đi về mất một phần hai mươi ánh sáng, nên khoảng hai mươi chùm có đóng góp, và độ mịn vào khoảng $20\pi \approx 60$.

*Lời giải.* @eq:fpi-airy cho $F = 4 \times 0{,}95/0{,}05^2 = 1520$. @eq:fpi-finesse cho
$$ \mathcal{F} = \frac{\pi\sqrt{0.95}}{1 - 0.95} = 61.2 . $$
Độ rộng của đỉnh là $\delta\nu = \qty{30.0}{GHz}/61{,}2 = \qty{0.49}{GHz}$.

*Kiểm tra.* Dạng $\pi\sqrt{F}/2 = \pi \times 38{,}99/2 = 61{,}2$ cho cùng kết quả.
:::

@fig:fpi-fsr-width vẽ độ truyền qua của etalon này theo tần số. Bản thật không bao giờ phẳng hoàn toàn. Một chỗ gồ làm thay đổi khe, nên các đỉnh của những phần khác nhau của bản rơi vào các vị trí hơi khác nhau. Bản phẳng tới một phần trăm bước sóng giới hạn độ mịn ở khoảng 50, dù lớp phủ tốt đến đâu. Vì vậy etalon tốt được đánh bóng phẳng tới vài nanômét.

::: figure fig:fpi-fsr-width {fig=e3-09-fsr-width width=1}
Độ truyền qua của etalon ở @ex:fpi-finesse-95, với $d = \qty{5.00}{mm}$ và $R = 0{,}95$, theo tần số đo từ một đỉnh. (a) Ba đỉnh, cách nhau \qty{30.0}{GHz}. (b) Một đỉnh, vẽ rộng gấp mười lần: độ rộng toàn phần ở nửa chiều cao là \qty{0.49}{GHz}, bằng một phần 61 khoảng phổ tự do.
:::

## Năng suất phân giải

Hai vạch có bước sóng gần bằng nhau, mỗi vạch cho các đỉnh riêng. Độ rọi năng lượng của chúng cộng lại, vì ánh sáng của hai tần số không giao thoa khi lấy trung bình (@sec:coh-temporal). Khi nào hai đỉnh được thấy là hai? Một quy tắc thông dụng đòi tâm của chúng cách nhau ít nhất một độ rộng đỉnh. @fig:fpi-resolved (a) cho thấy khi đó tổng có chỗ trũng ở giữa.

Hai vạch cùng bậc $m$ có đỉnh ở $\nu = m\,\Delta\nu_\mathrm{FSR}$. Vậy hiệu tần số nhỏ nhất mà etalon phân giải được, so với chính tần số, là
$$ \frac{\delta\nu}{\nu} = \frac{\Delta\nu_\mathrm{FSR}/\mathcal{F}}{m\,\Delta\nu_\mathrm{FSR}} = \frac{1}{m\mathcal{F}} . $$
Tỉ số này cũng đúng theo bước sóng. Năng suất phân giải là
$$ \frac{\lambda}{\delta\lambda} = m\mathcal{F} . $$ {#eq:fpi-resolving}
Khe rộng cho bậc cao, và gương tốt cho độ mịn cao. Cả hai đều làm tăng năng suất phân giải.

::: figure fig:fpi-resolved {fig=e3-09-resolved width=1}
Hai vạch sát nhau qua etalon ở @ex:fpi-finesse-95. (a) Hai vạch bằng nhau, cách nhau nửa độ rộng đỉnh và một độ rộng đỉnh. Mỗi vạch vẽ bằng nét đứt, và tổng của chúng vẽ bằng nét liền. Ở nửa độ rộng, tổng chỉ có một bướu. Ở một độ rộng, tổng có một chỗ trũng giữa hai đỉnh. (b) Vạch đỏ của cadmi ở \qty{643.8}{nm} trong từ trường \qty{0.50}{T}. Nhìn vuông góc với từ trường, vạch tách thành ba vạch cách nhau \qty{7.0}{GHz}, vạch giữa mạnh gấp đôi hai vạch ngoài. Đường nét đứt là vạch khi không có từ trường.
:::

::: example ex:fpi-zeeman (Tách vạch trong từ trường)
Trong từ trường $B$, vạch đỏ của cadmi tách thành ba. Hai vạch ngoài dịch đi $\Delta\nu = eB/(4\pi m_\mathrm{e})$ theo tần số, tức \qty{14.0}{GHz} cho mỗi tesla. Tìm năng suất phân giải của etalon ở @ex:fpi-finesse-95 gần vạch này, và $\delta\lambda$ nhỏ nhất mà nó phân giải được. Hãy xét xem nó có cho thấy vạch bị tách trong từ trường \qty{0.50}{T} không.

*Ước lượng.* Bậc giao thoa vào khoảng $16\,000$ và độ mịn khoảng 60, nên năng suất phân giải vào khoảng một triệu.

*Lời giải.* Ở \qty{643.8}{nm}, bậc giao thoa là $m = \qty{0.0100}{m}/\qty{643.8e-9}{m} = 15\,533$. @eq:fpi-resolving cho $m\mathcal{F} = 15\,533 \times 61{,}2 = 9{,}5 \times 10^5$, nên $\delta\lambda = \qty{643.8}{nm}/(9{,}5 \times 10^5) = \qty{0.68}{pm}$. Trong từ trường, các vạch cách nhau $\Delta\nu = \qty{14.0}{GHz/T} \times \qty{0.50}{T} = \qty{7.0}{GHz}$. Theo bước sóng, khoảng cách này là
$$ \Delta\lambda = \frac{\lambda^2\,\Delta\nu}{c} = \frac{(\qty{643.8e-9}{m})^2 \times \qty{7.0e9}{Hz}}{\qty{2.998e8}{m/s}} = \qty{9.7}{pm} , $$
gấp mười bốn lần $\delta\lambda$ nhỏ nhất. Ba vạch trải trên \qty{14}{GHz}, nhỏ hơn khoảng phổ tự do \qty{30.0}{GHz}, nên chúng không chồng lên bậc kế tiếp. Etalon cho thấy chúng là ba đỉnh tách biệt, như ở @fig:fpi-resolved (b).

*Kiểm tra.* Tỉ số $\lambda/\Delta\lambda = 643{,}8/0{,}0097 = 66\,500$. Máy quang phổ cần ít nhất năng suất phân giải này để thấy vạch bị tách. Etalon có năng suất phân giải lớn hơn khoảng mười bốn lần.
:::

Khoảng phổ tự do cũng đặt ra giới hạn. Hai vạch vàng của natri cách nhau \qty{0.597}{nm} (@sec:coh-fourier-spectroscopy), lớn hơn 17 khoảng phổ tự do của etalon \qty{5}{mm}. Các đỉnh của chúng xen kẽ nhau. Etalon chỉ cho hiệu của chúng sai khác một số nguyên khoảng phổ tự do. Một dụng cụ thô hơn, như cách tử ở Chương 12, phải cho giá trị gần đúng trước.

## Vân tròn

Ngọn đèn chiếu ánh sáng qua etalon theo nhiều góc. Một thấu kính tiêu cự $f$ đặt sau etalon. Nó đưa mọi ánh sáng đi ra theo góc $\theta$ tới cùng một đường tròn trên mặt phẳng tiêu, bán kính $r = f\theta$ (@fig:fpi-rings (a)). Theo @eq:fpi-peaks, mỗi bậc $m$ sáng trên đường tròn riêng. Vậy ngọn đèn chiếu nhiều góc cho một hệ vân tròn sáng mảnh, chính là các vân tròn mà Fabry và Pérot đã thấy.

::: figure fig:fpi-rings {fig=e3-09-rings width=1}
Các vân tròn của etalon. (a) Bố trí: ánh sáng từ đèn rộng đi qua etalon theo nhiều góc. Thấu kính tiêu cự $f$ đưa ánh sáng đi ra theo góc $\theta$ tới đường tròn bán kính $f\theta$ trên màn. (b) Các vân tròn tính cho một vạch ở \qty{589.0}{nm}, với $d = \qty{5.00}{mm}$, $R = 0{,}90$ và $f = \qty{200}{mm}$. Ở tâm, bậc giao thoa có phần lẻ $q = 0{,}30$.
:::

::: derivation der:fpi-rings (Bán kính của các vân tròn)
Xét khe không khí, $n = 1$, nên góc trong khe bằng góc bên ngoài. Ở tâm, $\theta = 0$, bậc giao thoa là $m_0 = 2d/\lambda$, nói chung không phải số nguyên. Viết $m_0 = m_1 + q$, trong đó $m_1$ là số nguyên lớn nhất nhỏ hơn $m_0$ và $q$ là phần lẻ, từ 0 tới 1. Bậc giao thoa giảm khi $\theta$ tăng. Vậy vân tròn sáng thứ nhất có bậc $m_1$, vân thứ hai có bậc $m_1 - 1$, và vân thứ $p$ có bậc $m_p = m_1 - (p - 1)$.

Các góc nhỏ, nên $\cos\theta \approx 1 - \theta^2/2$. @eq:fpi-peaks trở thành $m_0(1 - \theta_p^2/2) = m_p$. Vậy $\theta_p^2 = 2(m_0 - m_p)/m_0 = 2(p - 1 + q)/m_0$. Với $2/m_0 = \lambda/d$ và $r_p = f\theta_p$,
$$ r_p^2 = \frac{f^2\lambda}{d}\,(p - 1 + q) , \qquad p = 1, 2, 3, \ldots $$ {#eq:fpi-rings}
:::

Bình phương bán kính tăng cùng một bước $f^2\lambda/d$ từ vân này sang vân kế tiếp. Vì vậy càng ra xa, các vân càng sít nhau, như vân tròn Newton (@eq:ifr-newton-rings). Đồ thị $r_p^2$ theo $p$ là đường thẳng. Hệ số góc của đường này cho $\lambda/d$, và giá trị ở $p = 1$ cho phần lẻ $q$ ở tâm. Giao thoa kế Michelson cũng tạo ra vân tròn (@sec:ifr-michelson). Vân của Michelson là vân hai chùm, rộng và mờ. Còn vân của etalon tốt là những đường mảnh trên nền tối.

Bước là $(\qty{0.200}{m})^2 \times \qty{589.0e-9}{m}/\qty{5.00e-3}{m} = \qty{4.71}{mm^2}$. Với $q = 0{,}30$, ba vân tròn đầu tiên có bán kính 1,19, 2,47 và \qty{3.29}{mm}. Vạch thứ hai có bước sóng hơi khác thì có phần lẻ khác, nên các vân tròn của vạch đó nằm xen giữa các vân này. Fabry và Pérot đo tỉ số của hai bước sóng bằng cách so sánh hai hệ vân tròn như vậy.

::: check chk:fpi-etalon
1. Tìm khoảng phổ tự do theo tần số của etalon đặc bằng thủy tinh, dày \qty{2.0}{mm} với $n = 1{,}52$.
2. Gương không hấp thụ gì phản xạ 90 phần trăm. Tìm độ mịn.
3. Khe dài hơn làm tăng độ mịn, năng suất phân giải, cả hai hay không cái nào?
4. Etalon có độ mịn 30, và các đỉnh cách nhau \qty{10}{GHz}. Tìm độ rộng của đỉnh.
5. Trong @eq:fpi-rings, bước $f^2\lambda/d$ bằng \qty{4.0}{mm^2}. Vân tròn thứ nhất có $r_1^2 = \qty{1.0}{mm^2}$. Tìm $q$ và bán kính của vân tròn thứ ba.
:::
