---
title: Quỹ đạo quay
source: content/M3-analytical-mechanics/05-central-forces-and-scattering/04-orb-precession.md
source_hash: "b5b9f36d"
translator: agent:m1ch12
reviewed_by: ""
---

Không có quỹ đạo thật nào là một elip Kepler thuần túy. Trái Đất không phải là một quả cầu, các hành tinh kéo lẫn nhau, và bản thân lực hấp dẫn cũng không đúng hẳn là nghịch đảo bình phương. Mỗi điều đó thêm một lực nhỏ vào lực kéo chính, và theo định lí Bertrand, quỹ đạo khi đó không còn khép kín. Elip vẫn gần như cũ, nhưng nó quay chậm trong mặt phẳng của nó, và điểm gần của nó đi vòng quanh tâm. Mục này tìm tốc độ của sự quay đó, và áp dụng nó cho một vệ tinh và cho Sao Thủy.

## Một lực thêm nhỏ

Cho thế năng là số hạng Kepler cộng một số hạng nhỏ giảm theo $1/r^3$:

$$ U = -\frac{\kappa}{r} - \frac{\beta}{r^3} , $$ {#eq:orb-extra}

với $\beta$ nhỏ. Khi $\beta > 0$ lực thêm kéo vào trong, và lực kéo toàn phần giảm nhanh hơn $1/r^2$. Trong phương trình quỹ đạo @eq:orb-binet, $\mathrm{d}U/\mathrm{d}u = -\kappa - 3\beta u^2$, nên

$$ u'' + u = \frac1p + \frac{3\mu\beta}{\ell^2}\,u^2 , \qquad p = \frac{\ell^2}{\mu\kappa} . $$ {#eq:orb-extra-binet}

Không có số hạng cuối, quỹ đạo là elip @eq:orb-kepler, với $u$ dao động quanh $1/p$. Viết $u = 1/p + w$ và trong số hạng cuối chỉ giữ bậc nhất của các đại lượng nhỏ $\beta$ và $w$: $u^2 \approx 1/p^2 + 2w/p$. Khi đó

$$ w'' + \left(1 - \frac{6\mu\beta}{\ell^2p}\right)w = \text{hằng số} . $$

Dao động của $w$ có tần số góc $\nu = \sqrt{1 - 6\mu\beta/(\ell^2p)} \approx 1 - 3\beta/(\kappa p^2)$ theo $\phi$, khi dùng $\ell^2 = \mu\kappa p$. Vậy các điểm gần trở lại sau góc $2\pi/\nu$, hơn một vòng trọn một chút. Trong mỗi vòng quỹ đạo, điểm gần tiến lên một góc

$$ \Delta\varpi = \frac{2\pi}{\nu} - 2\pi = \frac{6\pi\beta}{\kappa p^2} = \frac{6\pi\beta}{\kappa a^2(1 - e^2)^2} . $$ {#eq:orb-turn}

Số hạng bị bỏ qua, $w^2$, thêm những dao động có tần số gấp đôi, nhưng không thêm sự quay đều nào ở bậc nhất theo $\beta$, nên @eq:orb-turn đúng với mọi tâm sai. Với một quỹ đạo gần tròn, nó khớp với @eq:orb-psi-circle: @exr:orb-extra-circle kiểm tra điều này.

Dấu của sự quay đáng ghi nhớ. Một lực kéo thêm tăng nhanh hơn khi vào gần tâm làm lực toàn phần giảm nhanh hơn $1/r^2$, như với $n < -2$ trong @fig:orb-apsidal. Khi đó $\psi > 180^\circ$ và điểm gần tiến lên, theo chiều chuyển động. Một lực kéo thêm tăng khi ra xa làm lực toàn phần giảm chậm hơn, và điểm gần lùi lại.

Phiên bản chuyển động của @fig:orb-rosettes theo dõi quỹ đạo của @eq:orb-extra-binet từng bước, trong hệ đơn vị với $\ell = \mu = \kappa = 1$, sao cho $p = 1$. Bạn chọn $\beta$ và tâm sai, và nó đánh dấu các điểm gần của tám vòng. Với $\beta = 0{,}01$ và $e = 0{,}3$, điểm gần dịch đi $11{,}70^\circ$ trong mỗi vòng, so với $10{,}80^\circ$ từ @eq:orb-turn. Phần chênh là bậc hai theo $\beta$, mà @eq:orb-turn bỏ qua. Một $\beta$ âm làm điểm gần lùi lại.

## Một vệ tinh trên xích đạo

Trái Đất phình ra ở xích đạo, và chỗ phình thêm vào lực kéo lên một vệ tinh. Trên mặt phẳng xích đạo, thế năng của một vệ tinh khối lượng $m$, đến bậc nhất theo độ dẹt, là

$$ U = -\frac{GM_\mathrm{E}m}{r} - \frac{GM_\mathrm{E}m\,J_2R_\mathrm{E}^2}{2r^3} , $$ {#eq:orb-j2-potential}

với $R_\mathrm{E}$ là bán kính xích đạo và $J_2 = 1{,}08263\times10^{-3}$ là một con số đo độ dẹt [@moritz2000]. Số hạng thêm có dạng của @eq:orb-extra, với $\kappa = GM_\mathrm{E}m$ và $\beta = GM_\mathrm{E}m\,J_2R_\mathrm{E}^2/2$. Vậy điểm gần tiến lên một góc

$$ \Delta\varpi = 3\pi J_2\left(\frac{R_\mathrm{E}}{p}\right)^2 $$ {#eq:orb-j2}

trong mỗi vòng quỹ đạo. Khối lượng của vệ tinh không có mặt trong kết quả.

::: example ex:orb-j2 (Sự quay của quỹ đạo một vệ tinh)
*Bài toán.* Một vệ tinh bay vòng trên xích đạo, cách tâm Trái Đất từ \qty{6900}{km} đến \qty{7100}{km}. Tìm góc mà điểm gần của nó dịch đi trong mỗi vòng quỹ đạo và trong một ngày, với $GM_\mathrm{E} = \const{GM_E}$ và $R_\mathrm{E} = \const{R_E}$.

*Lời giải.* Quỹ đạo có $a = \qty{7000}{km}$ và $e = 200/14\,000 = 0{,}01429$, nên $p = a(1 - e^2) = \qty{6998.6}{km}$. Khi đó

$$ \Delta\varpi = 3\pi\,(1.08263\times10^{-3})\left(\frac{6378.1}{6998.6}\right)^2 = \qty{8.47e-3}{rad} = 0.486^\circ $$

trong mỗi vòng quỹ đạo. Chu kì là $2\pi\sqrt{a^3/GM_\mathrm{E}} = \qty{5829}{s}$, nên vệ tinh bay 14,82 vòng một ngày, và điểm gần của nó tiến lên $7{,}2^\circ$ một ngày. Sau 50 ngày nó đi hết một vòng quanh Trái Đất.

*Kiểm tra.* @fig:orb-j2 theo dõi quỹ đạo với lực của @eq:orb-j2-potential, từng bước một, từ phương trình quỹ đạo. Các điểm gần nằm trên một đường thẳng có hệ số góc $7{,}23^\circ$ một ngày. Phần chênh lệch, $0{,}4$ phần trăm, đến từ các số hạng bậc hai theo $J_2$ và $e$ mà @eq:orb-turn bỏ qua. Với một vệ tinh có quỹ đạo nghiêng so với xích đạo, mặt phẳng quỹ đạo cũng quay, và cả hai tốc độ đều phụ thuộc vào độ nghiêng.
:::

::: figure fig:orb-j2 {fig=m3-05-j2 width=0.65}
Hướng $\varpi$ của điểm gần của vệ tinh trong @ex:orb-j2 trong một ngày. Các chấm là các điểm gần của một quỹ đạo tính với độ dẹt của Trái Đất; đường thẳng là @eq:orb-j2, $7{,}2^\circ$ một ngày.
:::

## Điểm cận nhật của Sao Thủy

Điểm cận nhật của Sao Thủy, điểm gần Mặt Trời nhất của nó, tiến lên khoảng 5600 giây cung mỗi thế kỉ khi nhìn từ Trái Đất (@sec:mercury). Phần lớn con số này hoàn toàn không phải là chuyển động của quỹ đạo. Trục của Trái Đất quay chậm, và các hướng trên bầu trời được đo từ nó. Tuế sai chung này làm mọi hướng dịch đi 5025,6 giây cung mỗi thế kỉ. Phần còn lại, khoảng 574 giây cung mỗi thế kỉ, là sự quay thật của quỹ đạo.

Năm 1947, Clemence cộng các phần lại [@clemence1947]. @fig:orb-mercury trình bày chúng, từ bộ dữ liệu `mercury-perihelion` [@berche2024]. Lực kéo của các hành tinh cho 531,5 giây cung mỗi thế kỉ, phần lớn từ Sao Kim, Sao Mộc và Trái Đất. Độ dẹt của Mặt Trời gần như không đóng góp gì. Sự quay quan sát được là 5599,74 giây cung mỗi thế kỉ, và tổng các phần là 5557,18, nên còn lại 42,56 giây cung mỗi thế kỉ, với độ bất định 0,94. (Các phần trong bảng cộng lại được 5557,15; bộ dữ liệu ghi chú sự chênh lệch này, nhỏ hơn rất nhiều so với độ bất định.)

::: figure fig:orb-mercury {fig=m3-05-mercury width=0.9}
Các phần của sự quay của điểm cận nhật Sao Thủy, tính bằng giây cung mỗi thế kỉ, theo cách chia của Clemence [@clemence1947; @berche2024]. Phần còn lại mà các hành tinh để lại là 42,56 với độ bất định 0,94; đường nét đứt là giá trị của thuyết tương đối rộng, 42,98. Tuế sai chung, 5025,6 giây cung mỗi thế kỉ, không được vẽ.
:::

## Các hành tinh như những vành

Bây giờ đến câu hỏi của @fig:orb-predict: vì sao các hành tinh khác làm điểm cận nhật tiến lên? Qua nhiều vòng quỹ đạo, lực kéo của một hành tinh tính trung bình bằng lực kéo của một vành: khối lượng của hành tinh trải đều quanh quỹ đạo của nó. Bên trong một vành khối lượng $m_\mathrm{p}$ và bán kính $a_\mathrm{p}$, trong mặt phẳng của vành, lực kéo của phía gần thắng, nên vành kéo ra ngoài. Đến bậc nhất theo $r/a_\mathrm{p}$, lực hướng ra ngoài là $Gm_\mathrm{p}\mu r/(2a_\mathrm{p}^3)$, một lò xo yếu kéo ra ngoài. Thế năng của nó là $\delta U = -Gm_\mathrm{p}\mu r^2/(4a_\mathrm{p}^3)$. Khi đó lực kéo toàn phần về phía Mặt Trời giảm nhanh hơn $1/r^2$, và điểm gần tiến lên, theo chiều chuyển động. Đó là câu trả lời cho câu hỏi. @exr:orb-ring tìm tốc độ quay từ @eq:orb-ratio:

$$ \Delta\varpi = \frac{3\pi}{2}\,\frac{m_\mathrm{p}}{M_\odot}\left(\frac{a}{a_\mathrm{p}}\right)^3 $$ {#eq:orb-ring}

trong mỗi vòng quỹ đạo của Sao Thủy, với một quỹ đạo gần tròn bán kính $a$. Với $a = \qty{0.3871}{au}$, 415,2 vòng quỹ đạo mỗi thế kỉ, và $m_\mathrm{p}/M_\odot = 1/1047{,}35$ của Sao Mộc ở $a_\mathrm{p} = \qty{5.203}{au}$, công thức này cho 158,7 giây cung mỗi thế kỉ; Clemence có 153,6.

Số hạng chính tốt cho các hành tinh ở xa Sao Thủy và kém cho các hành tinh ở gần nó. Với Sao Kim, ở $a/a_\mathrm{p} = 0{,}535$, nó cho 151 giây cung mỗi thế kỉ, khoảng một nửa con số 278 của Clemence. @fig:orb-ring so sánh nó với lực kéo của cả vành, tính bằng cách theo dõi Sao Thủy qua vài vòng quỹ đạo. Cả vành cho 293 với Sao Kim và 157 với Sao Mộc, sai khác dưới bảy phần trăm so với Clemence cho mỗi hành tinh. Phần chênh lệch còn lại đến từ hình elip và độ nghiêng của các quỹ đạo thật, những thứ mà các vành bỏ qua.

::: figure fig:orb-ring {fig=m3-05-ring width=0.8}
Sự quay của điểm cận nhật Sao Thủy do từng hành tinh, tính bằng giây cung mỗi thế kỉ. Mỗi hành tinh là một vành mang khối lượng của nó, trải quanh quỹ đạo của nó. Trong mỗi nhóm, thanh trên cùng là số hạng chính @eq:orb-ring, thanh giữa là cả vành, tính bằng máy, và thanh dưới cùng là giá trị của Clemence [@clemence1947]. Số hạng chính thất bại với Sao Kim, hành tinh ở gần Sao Thủy.
:::

## Phần còn lại

43 giây cung mỗi thế kỉ mà các hành tinh để lại là dấu hiệu đầu tiên cho thấy định luật hấp dẫn của Newton không chính xác hoàn toàn. Năm 1915, Einstein tìm ra rằng thuyết tương đối rộng thêm một số hạng nhỏ vào phương trình quỹ đạo của một hành tinh. Số hạng đó có dạng của @eq:orb-extra-binet, với $3\mu\beta/\ell^2$ được thay bằng $3GM_\odot/c^2$. R2 rút ra nó. Theo @eq:orb-turn, sự quay thêm trong mỗi vòng quỹ đạo là

$$ \Delta\varpi = \frac{6\pi GM_\odot}{c^2a(1 - e^2)} . $$ {#eq:orb-gr}

Với Sao Thủy, $a = \qty{0.38710}{au}$ và $e = 0{,}20564$, con số này là \qty{5.02e-7}{rad} trong mỗi vòng quỹ đạo, tức 42,98 giây cung mỗi thế kỉ. Nó khớp với phần còn lại trong bảng của Clemence, 42,56 với độ bất định 0,94, và với phép đo khoảng cách bằng radar sau này đến vài phần nghìn [@nobili1986; @will2014].

Điểm cận nhật của Sao Thủy không chỉ dịch chuyển vì thuyết tương đối rộng. Hơn chín phần mười sự quay thật của nó đến từ lực kéo của các hành tinh khác, theo định luật Newton. Thuyết tương đối rộng là phần nhỏ còn lại, và phải đếm cẩn thận tất cả các phần kia mới tìm ra được nó.

::: check chk:orb-precession
1. Một lực thêm đẩy ra ngoài, $\beta < 0$ trong @eq:orb-extra. Điểm gần dịch chuyển theo hướng nào?
2. Vệ tinh của @ex:orb-j2 được nâng lên một quỹ đạo tròn bán kính \qty{14000}{km}. $\Delta\varpi$ trong mỗi vòng quỹ đạo thay đổi bao nhiêu lần? Sự quay trong một ngày thay đổi bao nhiêu lần?
3. Dùng @eq:orb-gr để tìm sự quay của điểm cận nhật Trái Đất do thuyết tương đối rộng, tính bằng giây cung mỗi thế kỉ, với $a = \qty{1}{au}$, $e = 0{,}0167$.
4. Vì sao tuế sai chung làm điểm cận nhật của mọi hành tinh dịch đi cùng một lượng?
:::
