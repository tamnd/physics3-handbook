---
title: Ánh nắng tới Trái Đất
source: content/B2-energy-and-environmental-physics/02-the-earths-energy-balance/01-ebl-sunlight.md
source_hash: "badfc067"
translator: agent
reviewed_by: ""
---

Mọi năng lượng của thời tiết, của gió, sông ngòi và cây cối đều đến từ một nguồn, Mặt Trời. Nhiệt từ lòng Trái Đất thoát ra ngoài, khoảng $\qty{47}{TW}$ [@davies2010], chưa bằng một phần ba nghìn lượng ánh nắng mà Trái Đất chắn được. Mục này tìm xem bao nhiêu ánh nắng tới đỉnh khí quyển, một hành tinh hình cầu chia lượng ấy ra sao, và nó đổi thế nào theo vĩ độ và theo mùa.

## Tổng độ rọi Mặt Trời

Mặt Trời phát công suất của nó theo mọi hướng. Ở khoảng cách $d$, công suất ấy trải trên một mặt cầu diện tích $4\pi d^2$, nên thông lượng giảm theo nghịch đảo bình phương khoảng cách (A1, @eq:tel-inverse-square). @fig:ebl-inverse minh hoạ ý này. Thông lượng của toàn bộ ánh sáng Mặt Trời trên một mét vuông đặt vuông góc với tia sáng, ở khoảng cách trung bình của Trái Đất và phía trên khí quyển, là tổng độ rọi Mặt Trời, $S_0$. A1 trình bày cách các bức xạ kế trong vũ trụ đo đại lượng này (A1, @sec:str-solar-constant), và gọi trung bình của nó qua một chu kì Mặt Trời là hằng số mặt trời.

::: figure fig:ebl-inverse {fig=b2-02-inverse width=0.8}
Ánh sáng Mặt Trời trải trên các mặt cầu bao quanh nó. Ở khoảng cách gấp đôi, cùng một công suất phủ diện tích gấp bốn, nên mỗi mét vuông chỉ nhận một phần tư thông lượng. Ô vuông ở 1 au nhận $S_0$. Không theo tỉ lệ.
:::

::: example ex:ebl-tsi (Tổng độ rọi Mặt Trời từ công suất của Mặt Trời)
Mặt Trời phát công suất $L_\odot = \qty{3.828e26}{W}$, giá trị danh định của IAU [@prsa2016]. Tìm thông lượng ở 1 au, tức $\qty{1.496e11}{m}$.

*Ước lượng.* Diện tích mặt cầu vào khoảng $12 \times (\qty{1.5e11}{m})^2 \approx \qty{2.7e23}{m^2}$. Khi đó thông lượng gần bằng $\qty{3.8e26}{W}/\qty{2.7e23}{m^2} \approx \qty{1400}{W/m^2}$.

*Lời giải.* Mặt cầu bán kính 1 au có diện tích $4\pi \times (\qty{1.496e11}{m})^2 = \qty{2.812e23}{m^2}$. Vậy
$$ S_0 = \frac{L_\odot}{4\pi d^2} = \frac{\qty{3.828e26}{W}}{\qty{2.812e23}{m^2}} = \qty{1361}{W/m^2} . $$

*Kiểm tra.* Các bức xạ kế trên vệ tinh cho $\qty{1360.8}{W/m^2}$ vào lúc Mặt Trời hoạt động yếu nhất năm 2008 [@kopp2011]. IAU đã chọn công suất danh định của Mặt Trời sao cho khớp với thông lượng $\qty{1361}{W/m^2}$, nên sự trùng khớp này là có chủ ý.
:::

Thông lượng không hoàn toàn cố định. @fig:ebl-tsi cho thấy bản ghi của các bức xạ kế trong vũ trụ từ năm 1990 đến năm 2025 [@kopp2025tsi]. Trung bình của mỗi năm lên xuống theo chu kì vết đen mười một năm. Giá trị thấp nhất của nó trong những năm này là $\qty{1361.14}{W/m^2}$ vào năm 1996, còn cao nhất là $\qty{1362.28}{W/m^2}$ vào năm 2002. Mức chênh, $\qty{1.14}{W/m^2}$, bằng 0,08 phần trăm giá trị trung bình. Quỹ đạo của Trái Đất làm thông lượng đổi nhiều hơn hẳn. Khoảng cách tới Mặt Trời đi từ 0,983 au vào đầu tháng 1 đến 1,017 au vào đầu tháng 7, nên thông lượng ở đỉnh khí quyển đi từ $\qty{1408}{W/m^2}$ xuống $\qty{1316}{W/m^2}$, lệch khoảng 3,4 phần trăm về mỗi phía. Vì thế $S_0$ được cho ở khoảng cách trung bình.

::: figure fig:ebl-tsi {fig=b2-02-tsi width=1}
Tổng độ rọi Mặt Trời ở 1 au từ năm 1990 đến năm 2025, theo chuỗi tổng hợp chung của các bức xạ kế trong vũ trụ [@kopp2025tsi]. Đường mảnh: trung bình mỗi tháng. Đường đậm: trung bình mỗi năm. Đường nét đứt ứng với $\qty{1361}{W/m^2}$. Trục đứng bắt đầu từ $\qty{1359}{W/m^2}$, nên các thay đổi trông lớn hơn thực tế.
:::

## Hình tròn và mặt cầu

Trái Đất chắn phần ánh nắng rơi lên hình tròn của nó. Nhìn từ Mặt Trời, Trái Đất bán kính $R$ là một hình tròn diện tích $\pi R^2$, và nó nhận công suất $\pi R^2 S_0$. Trái Đất quay, nên công suất này được chia trên toàn bộ bề mặt của nó, diện tích $4\pi R^2$. @fig:ebl-disc vẽ hai diện tích đó.

::: figure fig:ebl-disc {fig=b2-02-disc width=0.8}
Trái Đất nhận ánh nắng trên hình tròn của nó, diện tích $\pi R^2$, và quay để ánh nắng được chia trên mặt cầu, diện tích $4\pi R^2$. Ở mỗi thời điểm, một nửa mặt cầu nằm trong bóng tối. Không theo tỉ lệ.
:::

::: definition def:ebl-insolation (Bức xạ mặt trời tới)
**Bức xạ mặt trời tới** là công suất ánh nắng rơi trên một mét vuông mặt nằm ngang ở đỉnh khí quyển. Trung bình của nó trong một ngày, tại một vĩ độ, là bức xạ mặt trời tới theo ngày $\bar Q$. Trung bình của nó trên toàn Trái Đất và cả năm là
$$ \bar Q_\text{global} = \frac{\pi R^2 S_0}{4\pi R^2} = \frac{S_0}{4} . $$ {#eq:ebl-quarter}
:::

Với $S_0 = \qty{1361}{W/m^2}$, bức xạ mặt trời tới trung bình là $\qty{340}{W/m^2}$. Hình tròn của Trái Đất, với $R = \qty{6371}{km}$, có diện tích $\qty{1.275e14}{m^2}$. Vậy Trái Đất nhận $\qty{1.275e14}{m^2} \times \qty{1361}{W/m^2} = \qty{1.735e17}{W}$ ánh nắng. Năm 2025 thế giới dùng khoảng $\qty{1.9e13}{W}$ năng lượng sơ cấp (@sec:enu-one-person), ít hơn chín nghìn lần.

Dự án CERES của NASA lưu bản ghi lượng ánh nắng tới từng điểm ở đỉnh khí quyển, theo từng tháng. Dự án tính lượng ánh nắng này từ tổng độ rọi Mặt Trời đo được, tức chuỗi tổng hợp của @fig:ebl-tsi, và từ vị trí của Mặt Trời [@ceres2026dqs]. Trung bình trên toàn Trái Đất từ năm 2001 đến năm 2022 là $\qty{340.5}{W/m^2}$ [@loeb2018]. Bốn lần giá trị này là $\qty{1362}{W/m^2}$, sát với $S_0$.

## Ánh nắng theo vĩ độ và theo mùa

Giá trị trung bình $\qty{340}{W/m^2}$ che đi những khác biệt lớn. Một mét vuông mặt đất nằm ngang nhận nhiều nhất khi Mặt Trời ở thiên đỉnh. Khi Mặt Trời lệch góc $\theta_\mathrm{z}$ so với phương thẳng đứng, gọi là góc thiên đỉnh, cùng một chùm tia trải trên diện tích lớn hơn. Khi đó bức xạ mặt trời tới là $S\cos\theta_\mathrm{z}$, với $S$ là thông lượng ở khoảng cách của ngày hôm đó. Ban đêm nó bằng không.

Góc thiên đỉnh phụ thuộc vào ba góc. Vĩ độ $\varphi$ xác định nơi đứng. Độ xích vĩ $\delta$ là vĩ độ nơi Mặt Trời đứng ở thiên đỉnh lúc giữa trưa. Nó đi từ $\qty{23.44}{°}$ vào ngày 21 tháng 6 đến $-\qty{23.44}{°}$ vào ngày 21 tháng 12, và qua 0 vào các ngày xuân phân, thu phân. Góc giờ $h$ quay $\qty{15}{°}$ mỗi giờ tính từ giữa trưa. Hình học cầu cho
$$ \cos\theta_\mathrm{z} = \sin\varphi \sin\delta + \cos\varphi \cos\delta \cos h . $$
Mặt Trời mọc và lặn khi $\cos\theta_\mathrm{z} = 0$, tại góc giờ $h_0$ với $\cos h_0 = -\tan\varphi\tan\delta$. Trung bình của $S\cos\theta_\mathrm{z}$ trên cả một vòng quay, tức $2\pi$ góc giờ, lấy tích phân từ lúc mọc đến lúc lặn, là bức xạ mặt trời tới theo ngày:
$$ \bar Q = \frac{S}{\pi} \left( h_0 \sin\varphi \sin\delta + \cos\varphi \cos\delta \sin h_0 \right) , $$ {#eq:ebl-daily}
với $h_0$ tính bằng radian. Nơi $\tan\varphi\tan\delta > 1$, Mặt Trời không bao giờ lặn, và $h_0 = \pi$. Nơi $\tan\varphi\tan\delta < -1$, Mặt Trời không bao giờ mọc, và $\bar Q = 0$, đó là đêm địa cực.

Vào ngày phân, $\delta = 0$, xích đạo nhận $\bar Q = S/\pi$. Với $S = S_0$, giá trị này là $\qty{433}{W/m^2}$. @fig:ebl-insolation vẽ @eq:ebl-daily cho mọi vĩ độ và mọi ngày trong năm.

::: figure fig:ebl-insolation {fig=b2-02-insolation width=1 interactive=ebl-latitude}
Bức xạ mặt trời tới theo ngày ở đỉnh khí quyển, theo vĩ độ và tháng, tính từ @eq:ebl-daily với $S_0 = \qty{1361}{W/m^2}$ và khoảng cách của từng ngày. Các đường đồng mức cách nhau $\qty{50}{W/m^2}$, đậm hơn sau mỗi $\qty{100}{W/m^2}$. Các vùng tô xám không nhận ánh nắng, đó là đêm địa cực. Đường nét đứt là vĩ độ nơi Mặt Trời ở thiên đỉnh lúc giữa trưa. Đây là giá trị mô hình tính từ hình học, không phải số đo. Trong hình động, một thanh trượt chọn ngày trong năm, và đồ thị cho bức xạ mặt trời tới của ngày đó theo vĩ độ.
:::

::: example ex:ebl-solstice (Cực và xích đạo ngày 21 tháng 6)
Ngày 21 tháng 6, độ xích vĩ là $\qty{23.44}{°}$, và Trái Đất cách Mặt Trời 1,0162 au. Tìm bức xạ mặt trời tới theo ngày ở Bắc Cực, ở xích đạo và ở Hà Nội, vĩ độ $\qty{21.03}{°}$ Bắc.

*Ước lượng.* Ở cực, Mặt Trời đi vòng quanh suốt ngày ở độ cao $\qty{23}{°}$ trên đường chân trời, nên bức xạ mặt trời tới vào khoảng $S \sin \qty{23}{°} \approx 0{,}4 S$. Xích đạo có mười hai giờ ban ngày với Mặt Trời lên cao, khoảng $S/\pi \approx 0{,}32 S$.

*Lời giải.* Thông lượng của ngày hôm đó là $S = \qty{1361}{W/m^2}/1{,}0162^2 = \qty{1318}{W/m^2}$, và $S/\pi = \qty{419.5}{W/m^2}$. Ở cực $\tan\varphi\tan\delta > 1$, nên $h_0 = \pi$ và @eq:ebl-daily cho
$$ \bar Q = S \sin\delta = \qty{1318}{W/m^2} \times 0.3978 = \qty{524}{W/m^2} . $$
Ở xích đạo $h_0 = \pi/2$, và $\bar Q = (S/\pi)\cos\delta = \qty{419.5}{W/m^2} \times 0{,}9175 = \qty{385}{W/m^2}$. Ở Hà Nội $\cos h_0 = -\tan\qty{21.03}{°} \tan\qty{23.44}{°} = -0{,}1667$, nên $h_0 = \qty{99.6}{°} = 1{,}738$ rad, một ngày dài 13,3 giờ. Khi đó
$$ \bar Q = \qty{419.5}{W/m^2} \times (1.738 \times 0.1428 + 0.8444) = \qty{458}{W/m^2} . $$

*Kiểm tra.* Hôm đó cực nhận nhiều hơn xích đạo, vì ngày ở cực dài 24 giờ. Ngày 21 tháng 12, ở khoảng cách 0,9837 au, các bước tương tự cho Hà Nội $\qty{288}{W/m^2}$ và cực không nhận gì.
:::

Cả năm san bằng phần lớn những khác biệt này. Trong cả năm, xích đạo nhận $\qty{416}{W/m^2}$ theo @eq:ebl-daily, và bản ghi CERES, tính từ cùng hình học đó, cho $\qty{415.9}{W/m^2}$ [@loeb2018]. Hai cực nhận khoảng 0,40 giá trị ấy. Mùa hè ấm vì Mặt Trời lên cao và ngày dài. Khoảng cách tới Mặt Trời góp phần rất nhỏ: Trái Đất gần Mặt Trời nhất vào tháng 1, giữa mùa đông của bán cầu Bắc.

::: check chk:ebl-sunlight
1. Sao Kim cách Mặt Trời 0,723 au. Tìm thông lượng ánh nắng ở đó, và giá trị trung bình trên mặt cầu của Sao Kim.
2. Trái Đất nhận $\qty{1.735e17}{W}$. Tìm công suất trung bình trên mỗi mét vuông bề mặt của nó.
3. Tìm bức xạ mặt trời tới theo ngày ở xích đạo vào ngày phân, khi Trái Đất cách Mặt Trời 1 au.
4. Giải thích vì sao Bắc Cực không nhận chút ánh nắng nào vào ngày 21 tháng 12, dù trời quang hay mây.
:::
