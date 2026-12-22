---
title: Bên trong Trái Đất
source: content/F3-mathematical-methods-for-physics-i/04-multiple-integrals/06-mul-earth.md
source_hash: "3343f04d"
translator: agent
reviewed_by: ""
---

Chưa có lỗ khoan nào xuống sâu hơn khoảng \qty{12}{km} theo phương thẳng đứng, tức 0,2 phần trăm quãng đường đến tâm Trái Đất. Vậy mà ta biết khối lượng riêng ở tâm chính xác đến vài phần trăm. Con số ấy tính được từ thời gian truyền của sóng địa chấn qua Trái Đất. Hai con số nữa ràng buộc nó, khối lượng và mômen quán tính của Trái Đất, và bạn có thể kiểm tra cả hai bằng các tích phân của chương này. Ta sẽ tính chúng từ mô hình chuẩn về bên trong Trái Đất. Sau đó ta hỏi: riêng mômen quán tính cho biết gì về nhân Trái Đất?

## Khối lượng và mômen quán tính từ một phân bố

Trái Đất gần như một quả cầu có khối lượng riêng chỉ phụ thuộc vào khoảng cách đến tâm. Một vật như vậy được mô tả bằng **phân bố khối lượng riêng** của nó: khối lượng riêng $\rho(r)$ là hàm của khoảng cách $r$ đến tâm, với một vật ghép từ các vỏ cầu, mỗi vỏ có một khối lượng riêng. Phân bố này biến tích phân bội ba thành tích phân theo một biến. Vỏ cầu giữa $r$ và $r + \mathrm{d}r$ có thể tích $4\pi r^2\,\mathrm{d}r$ của @eq:mul-shell-element và khối lượng $\mathrm{d}m = 4\pi r^2\rho(r)\,\mathrm{d}r$. Cộng mọi vỏ cầu lại, ta được khối lượng, tính bằng kilôgam,
$$ M = \int_0^R 4\pi r^2 \rho(r)\,\mathrm{d}r . $$ {#eq:mul-profile-mass}
Theo phần kiểm tra của @ex:mul-ball-inertia, mỗi vỏ cầu mỏng đóng góp $\tfrac23 r^2\,\mathrm{d}m$ vào mômen quán tính đối với một trục đi qua tâm. Tổng của chúng, tính bằng $\unit{kg m^2}$, là
$$ I = \frac{8\pi}{3} \int_0^R r^4 \rho(r)\,\mathrm{d}r . $$ {#eq:mul-profile-inertia}
Hai tích phân lấy cùng một phân bố nhưng với trọng số khác nhau. Trong khối lượng, mỗi độ sâu có trọng số $r^2$, còn trong mômen quán tính là $r^4$. Khi khối lượng nằm gần tâm, $I$ nhỏ so với $M$. Vì vậy hệ số $\beta = I/(MR^2)$ của @eq:mul-inertia-factor cho biết khối lượng dồn về phía tâm đến mức nào. Quả cầu đồng chất có $\beta = \tfrac25$, còn quả cầu có nhiều khối lượng ở gần tâm hơn thì có hệ số nhỏ hơn.

## Mô hình Trái Đất Tham chiếu Sơ bộ

Năm 1981, Adam Dziewonski và Don Anderson khớp một phân bố duy nhất với ba loại dữ liệu [@dziewonski1981]. Đó là thời gian truyền của sóng địa chấn từ hàng nghìn trận động đất, các tần số mà cả Trái Đất rung lên sau một trận động đất lớn, và khối lượng cùng mômen quán tính của Trái Đất. Mô hình Trái Đất Tham chiếu Sơ bộ của họ, PREM, đến nay vẫn là mô hình chuẩn. Mô hình chia Trái Đất thành các vỏ cầu có ranh giới rõ nét, nơi sóng bị phản xạ. Trong mỗi vỏ, khối lượng riêng là một đa thức bậc không quá ba theo $r/R$, với $R = \qty{6371}{km}$. Bộ dữ liệu `prem` chứa các hệ số, chép lại từ Bảng 1 của bài báo, và một bảng khối lượng riêng cứ mỗi \qty{10}{km}. @fig:mul-prem-density cho thấy phân bố này, và bảng dưới đây gom mười ba vỏ cầu của nó thành các lớp chính.

| Lớp | $r$ (km) | $\rho$ ở đáy lớp ($\unit{kg/m^3}$) | $\rho$ ở đỉnh lớp ($\unit{kg/m^3}$) | phần của $M$ | phần của $I$ |
| --- | --- | --- | --- | --- | --- |
| nhân trong | 0 đến 1221,5 | 13088,5 | 12763,6 | 1,6 % | 0,1 % |
| nhân ngoài | 1221,5 đến 3480 | 12166,3 | 9903,4 | 30,8 % | 11,3 % |
| manti dưới | 3480 đến 5701 | 5566,5 | 4380,7 | 49,2 % | 55,5 % |
| đới chuyển tiếp | 5701 đến 6151 | 3992,1 | 3435,8 | 12,4 % | 21,6 % |
| manti trên | 6151 đến 6346,6 | 3359,5 | 3380,7 | 5,4 % | 10,5 % |
| vỏ và đại dương | 6346,6 đến 6371 | 2900 | 1020 | 0,5 % | 1,0 % |

::: figure fig:mul-prem-density {fig=f3-04-prem-density width=1}
Khối lượng riêng của Trái Đất theo khoảng cách đến tâm trong PREM [@dziewonski1981], từ \qty{13088.5}{kg/m^3} ở tâm đến \qty{1020}{kg/m^3} trong đại dương. Nhân trong và nhân ngoài, manti dưới, đới chuyển tiếp, manti trên và vỏ được tô bằng các sắc xám. Bước nhảy lớn nhất ở ranh giới của nhân, $r = \qty{3480}{km}$, từ \qty{9903}{kg/m^3} xuống \qty{5566}{kg/m^3} (màu nhấn). Đường nét đứt là khối lượng riêng trung bình của PREM, \qty{5514}{kg/m^3}.
:::

::: example ex:mul-earth-mass (Khối lượng của Trái Đất từ PREM)
Tính khối lượng của nhân trong của PREM, nơi khối lượng riêng là $\rho_\mathrm{c} - \rho_2 (r/R)^2$ với $\rho_\mathrm{c} = \qty{13088.5}{kg/m^3}$ và $\rho_2 = \qty{8838.1}{kg/m^3}$, ra đến $r_\mathrm{ic} = \qty{1221.5}{km}$, với $R = \qty{6371}{km}$. Sau đó so sánh khối lượng của cả mô hình với khối lượng suy ra từ lực hút của Trái Đất.

*Nhân trong.* Theo @eq:mul-profile-mass, với $r = R\xi$,
$$ m_\mathrm{ic} = 4\pi R^3 \int_0^{r_\mathrm{ic}/R} \left(\rho_\mathrm{c} - \rho_2\xi^2\right)\xi^2\,\mathrm{d}\xi = 4\pi R^3 \left( \frac{\rho_\mathrm{c}}{3}\left(\frac{r_\mathrm{ic}}{R}\right)^3 - \frac{\rho_2}{5}\left(\frac{r_\mathrm{ic}}{R}\right)^5 \right) = \qty{9.843e22}{kg} . $$

*Cả Trái Đất.* Mỗi vỏ cầu là một đa thức, và mỗi số hạng $\xi^k$ của nó cho tích phân $\xi^{k+3}/(k+3)$ theo cùng cách đó. Chương trình của bộ dữ liệu `prem` cộng mười ba vỏ cầu và cho khối lượng $M = \qty{5.9732e24}{kg}$, mômen quán tính $I = \qty{8.0202e37}{kg m^2}$. Nhân trong, với 0,7 phần trăm thể tích, có 1,6 phần trăm khối lượng, và @fig:mul-prem-mass cho thấy khối lượng và mômen quán tính tích lũy dần từ tâm ra như thế nào.

*So sánh.* Quỹ đạo của các vệ tinh cho tích của $G$ và khối lượng Trái Đất chính xác đến chín chữ số, và $\const{GM_E}/\const{G} = \qty{5.9722e24}{kg}$. Trọng lượng ở bề mặt cho một giá trị thô hơn: $g R^2/\const{G} = \qty{5.966e24}{kg}$.

*Kiểm tra.* PREM và các vệ tinh chỉ lệch nhau 0,02 phần trăm. Giá trị từ $g$ thấp hơn 0,1 phần trăm, vì $g = \const{g}$ đã được làm tròn và bao gồm ảnh hưởng của sự quay của Trái Đất. Trên mặt đất, $g$ thay đổi từ \qty{9.780}{m/s^2} ở xích đạo đến \qty{9.832}{m/s^2} ở hai cực. Cả ba cho cùng khối lượng đến chữ số thứ ba, và khối lượng riêng trung bình ở @ex:mul-ball-volume chỉ cần đến mức đó.
:::

Sự phù hợp này không phải là một phép thử độc lập đối với PREM, vì các tác giả đã khớp mô hình với cả khối lượng, mômen quán tính lẫn dữ liệu địa chấn. Nhưng nó cho thấy một phân bố duy nhất có thể khớp cùng lúc với thời gian truyền của sóng địa chấn, khối lượng và mômen quán tính. Nó cũng là phép kiểm tra cho các tích phân của ta: tích phân 13 đa thức, hết vỏ này đến vỏ khác, ta được đúng con số mà vệ tinh đo được.

::: figure fig:mul-prem-mass {fig=f3-04-prem-mass width=1}
(a) Khối lượng nằm trong bán kính $r$, tính theo phần của $M$, từ PREM (nét liền) và với một quả cầu đồng chất (nét đứt, $(r/R)^3$). Ở ranh giới của nhân, $r = 0{,}546\,R$, PREM có 32,5 phần trăm khối lượng ở bên trong và quả cầu đồng chất có 16,3 phần trăm (các dấu màu nhấn). (b) Các hàm dưới dấu tích phân của @eq:mul-profile-mass và @eq:mul-profile-inertia, $4\pi r^2\rho$ và $\tfrac{8\pi}{3} r^4\rho$, mỗi hàm chia cho tích phân của nó, theo $r/R$. Nhân đóng góp 32 phần trăm khối lượng nhưng chỉ 11 phần trăm mômen quán tính (màu xám).
:::

## Hệ số 0,3307

Mômen quán tính của PREM là $I = \qty{8.0202e37}{kg m^2}$, và hệ số của nó là $I/(MR^2) = 0{,}3308$. Nếu Trái Đất đồng chất, hệ số sẽ là 0,4. Người ta đo mômen quán tính của Trái Đất thực qua hai bước, không cần mô hình nào về bên trong Trái Đất. Bước thứ nhất dùng quỹ đạo của các vệ tinh, vì chúng cho biết khối lượng Trái Đất phân bố dẹt đến mức nào. Hãy lấy mômen quán tính đối với trục cực và mômen quán tính đối với một trục nằm trong mặt phẳng xích đạo. Hiệu của chúng chia cho $Ma^2$, với $a$ là bán kính xích đạo, là số $J_2 = 1{,}0826 \times 10^{-3}$ [@petit2010]. Bước thứ hai dùng chuyển động quay chậm của trục Trái Đất trong không gian, một vòng trong khoảng 25 800 năm [@capitaine2003]. Mặt Trời và Mặt Trăng gây ra chuyển động này, vì chúng hút phần phình ra ở xích đạo. Nó cho ta cùng hiệu đó chia cho chính mômen quán tính đối với trục cực, $H = 0{,}0032738$ [@chen2015]. Chia số thứ nhất cho số thứ hai, ta còn lại mômen quán tính đối với trục cực chia cho $M a^2$: $J_2/H = 0{,}3307$. Lấy trung bình theo ba trục và quy về bán kính trung bình, hệ số đo được vẫn là $0{,}3307$ [@chen2015; @yoder1995].

Vậy Trái Đất thực khác xa một quả cầu đồng chất, và PREM chỉ lệch 0,03 phần trăm so với số đo. @fig:mul-inertia-factor đặt Trái Đất lên thang các hệ số. Hệ số chỉ có thể nhỏ hơn 0,4 khi khối lượng dồn về phía tâm. Khối lượng dồn vào đó bao nhiêu, và dồn như thế nào?

::: figure fig:mul-inertia-factor {fig=f3-04-inertia-factor width=0.9}
Hệ số mômen quán tính $I/(MR^2)$ trên một thang từ 0 đến 0,7. Một vỏ cầu mỏng có 0,667, một quả cầu đồng chất 0,400, mô hình hai lớp của @ex:mul-two-layer 0,3307, PREM 0,3308, và Trái Đất đo được 0,3307 (màu nhấn, với độ bất định nhỏ hơn dấu đánh dấu). Một chất điểm ở tâm sẽ có 0.
:::

## Tìm ra cái nhân từ một con số

Hãy thử với một Trái Đất đơn giản nhất mà có nhân. Bên trong bán kính $r_\mathrm{c}$, khối lượng riêng ở mọi chỗ là $\rho_\mathrm{c}$, còn trong lớp manti bên ngoài, ở mọi chỗ là $\rho_\mathrm{m}$. Sóng địa chấn xác định bán kính của nhân. Sóng P chậm lại và bị bẻ cong khi đi vào nhân ngoài lỏng. Điều này để lại một vùng bóng từ khoảng \qty{104}{\degree} đến \qty{140}{\degree} tính từ trận động đất, và sóng S hoàn toàn không đi qua được nhân ngoài. Với khối lượng riêng trung bình $\bar\rho$ và phần vượt $\Delta\rho = \rho_\mathrm{c} - \rho_\mathrm{m}$ của nhân, @eq:mul-profile-mass và @eq:mul-profile-inertia trở thành, với hai lớp,
$$ M = \frac{4\pi}{3}R^3\left(\rho_\mathrm{m} + \Delta\rho\left(\frac{r_\mathrm{c}}{R}\right)^3\right) , \qquad I = \frac{8\pi}{15}R^5\left(\rho_\mathrm{m} + \Delta\rho\left(\frac{r_\mathrm{c}}{R}\right)^5\right) . $$
Biểu thức trong ngoặc thứ nhất là khối lượng riêng trung bình. Chia phương trình thứ hai cho $MR^2$, ta được hệ số
$$ \beta = \frac25\,\frac{\rho_\mathrm{m} + \Delta\rho\,(r_\mathrm{c}/R)^5}{\bar\rho} . $$ {#eq:mul-two-layer}
Hai con số, khối lượng riêng trung bình và hệ số, xác định hai khối lượng riêng (@fig:mul-earth-layers).

::: example ex:mul-two-layer (Khối lượng riêng của nhân từ mômen quán tính)
Lấy bán kính của nhân $r_\mathrm{c} = \qty{3480}{km}$ từ địa chấn học, bán kính $R = \const{R_E_mean}$, khối lượng riêng trung bình $\bar\rho = \qty{5513}{kg/m^3}$ và hệ số đo được $\beta = 0{,}3307$. Tìm khối lượng riêng của một nhân đồng chất và một lớp manti đồng chất.

*Ước lượng.* Nhân chiếm 16 phần trăm thể tích. Để kéo hệ số từ 0,4 xuống 0,33, nhân phải chứa một phần lớn khối lượng, nên khối lượng riêng của nhân phải gấp khoảng hai lần lớp manti.

*Giải.* Thay $\rho_\mathrm{m} = \bar\rho - \Delta\rho\,(r_\mathrm{c}/R)^3$ vào @eq:mul-two-layer và giải ra phần vượt:
$$ \Delta\rho = \bar\rho\,\frac{1 - 5\beta/2}{(r_\mathrm{c}/R)^3 - (r_\mathrm{c}/R)^5} = \qty{8.35e3}{kg/m^3} . $$
Khi đó $\rho_\mathrm{m} = \bar\rho - \Delta\rho\,(r_\mathrm{c}/R)^3 = \qty{4152}{kg/m^3}$, và $\rho_\mathrm{c} = \rho_\mathrm{m} + \Delta\rho = \qty{12505}{kg/m^3}$.

*Kiểm tra.* Khối lượng riêng của nhân gấp 3,0 lần lớp manti, và nhân chứa $(r_\mathrm{c}/R)^3 \rho_\mathrm{c}/\bar\rho = 0{,}370$ khối lượng. Trong PREM, khối lượng riêng trung bình là \qty{10987}{kg/m^3} với nhân và \qty{4449}{kg/m^3} với lớp manti cùng lớp vỏ. Mô hình hai lớp đặt quá nhiều khối lượng vào nhân và quá ít vào lớp manti, lần lượt 14 phần trăm và 7 phần trăm.
:::

Tại sao mô hình đơn giản sai theo chiều đó? Trong PREM, lớp manti không đồng chất. Đá của nó bị trọng lượng phía trên nén lại, và khối lượng riêng của nó tăng từ khoảng \qty{3400}{kg/m^3} dưới lớp vỏ đến \qty{5566}{kg/m^3} ở sát nhân. Vì thế một phần khối lượng của lớp manti nằm ở dưới sâu, gần nhân, nơi nó đóng góp ít vào $I$. Mô hình hai lớp không mô tả được điều đó, nên nó dồn phần khối lượng ấy vào nhân. Bạn có thể kiểm tra. Đặt khối lượng riêng trung bình của PREM vào hai lớp của mô hình đơn giản, ta được $\beta = 0{,}346$, cao hơn hẳn giá trị đo được. Phần 0,015 chênh lệch là do khối lượng riêng thay đổi bên trong mỗi lớp, gần như toàn bộ ở lớp manti. Vậy riêng mômen quán tính không xác định được phân bố. Nó chỉ xác định một giá trị trung bình có trọng số của phân bố, và địa chấn học cho biết phần còn lại.

Nhân chủ yếu là sắt. Sắt ở bề mặt có khối lượng riêng \qty{7870}{kg/m^3}. Nhân còn đặc hơn, từ \qty{9900}{kg/m^3} đến \qty{13000}{kg/m^3}, vì áp suất ở đó, hơn một triệu lần áp suất không khí, nén nó lại. Nhân ngoài nhẹ hơn sắt nguyên chất ở cùng áp suất và nhiệt độ khoảng 10 phần trăm, và nhân trong nhẹ hơn vài phần trăm. Phần hụt đó cho thấy có các nguyên tố nhẹ hơn hòa tan trong sắt [@hirose2013].

::: figure fig:mul-earth-layers {fig=f3-04-earth-layers width=1 interactive=earth-layers}
Trái Đất hai lớp với khối lượng cố định. (a) Khối lượng riêng theo $r/R$ với một nhân bán kính \qty{3480}{km} và khối lượng riêng \qty{12505}{kg/m^3}, cùng khối lượng riêng của lớp manti \qty{4152}{kg/m^3} giữ nguyên khối lượng (nét liền), bên cạnh PREM (màu xám). (b) Hệ số $I/(MR^2)$ theo khối lượng riêng của nhân, với bán kính nhân \qty{3480}{km}. Đường cong cắt giá trị đo được 0,3307 (đường màu nhấn) tại \qty{12505}{kg/m^3}; khi không có nhân, nó bằng 0,4. Trên trang web, các thanh trượt đặt bán kính và khối lượng riêng của nhân, khối lượng riêng của lớp manti thay đổi theo để giữ nguyên khối lượng, và ô hiển thị cho hệ số bên cạnh 0,3307.
:::

## Những gì phân bố không cho thấy

Phép tính coi Trái Đất là một chồng các vỏ cầu. Trái Đất thực dẹt vì nó tự quay: bán kính cực ngắn hơn bán kính xích đạo \qty{21}{km}. Mômen quán tính đối với trục cực và đối với một trục xích đạo khác nhau 0,3 phần trăm. Chính hiệu này đã cho ta $J_2$ và $H$ ở trên, và nếu không có nó thì trục Trái Đất sẽ không quay chậm trong không gian. PREM lấy trung bình theo mọi hướng, nên nó không thể thấy các lục địa, các mảng lạnh chìm vào lớp manti, hay các chùm nóng trồi lên dưới Hawaii và Iceland. Trong phần lớn lớp manti, chúng làm khối lượng riêng thay đổi chưa đến một phần trăm từ nơi này sang nơi khác. Khối lượng và hệ số thay đổi ít hơn nhiều, vì các chênh lệch ấy bù trừ nhau trên cả vỏ cầu. Từ năm 1981, các mô hình sau này đã làm chính xác thêm các chi tiết của manti trên và nhân trong, nhưng khối lượng và hệ số của cả Trái Đất vẫn không đổi.

::: check chk:mul-earth
1. Một hành tinh có phân bố khối lượng riêng $\rho = \rho_0 (1 - r/R)$, đặc nhất ở tâm và bằng không ở bề mặt. Tìm khối lượng và hệ số $I/(MR^2)$ của nó. Nó dồn khối lượng về phía tâm nhiều hơn hay ít hơn Trái Đất?
2. Từ bảng của PREM, nhân chứa 32 phần trăm khối lượng của Trái Đất nhưng chỉ 11 phần trăm mômen quán tính của nó. Giải thích sự khác nhau bằng các trọng số $r^2$ và $r^4$ của hai tích phân.
3. Làm lại @ex:mul-two-layer với bán kính nhân \qty{3000}{km}. Nhân sẽ phải đặc đến mức nào? Điều đó hợp lí hơn hay kém hợp lí hơn so với \qty{3480}{km}?
:::
