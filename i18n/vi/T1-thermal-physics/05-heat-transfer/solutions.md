---
title: Lời giải
source: content/T1-thermal-physics/05-heat-transfer/solutions.md
source_hash: "0fb119bd"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:htr-ready
1. Từ trà ra phòng, vì nhiệt đi từ vật nóng hơn sang vật lạnh hơn. Không có dòng nhiệt nếu cả hai có cùng nhiệt độ.
2. $P = \qty{3.6e6}{J}/\qty{3600}{s} = \qty{1000}{W}$.
3. $Q = 0{,}25 \times 4186 \times 30 = \qty{31}{kJ}$.
4. Mắc nối tiếp: $2 + 6 = \qty{8}{Ω}$. Mắc song song: $1/(1/2 + 1/6) = \qty{1.5}{Ω}$.
5. Nửa giờ là ba lần giảm còn một nửa, nên còn lại $\tfrac12 \times \tfrac12 \times \tfrac12 = \tfrac18$.
:::

::: answer chk:htr-conduction
1. Ván dày gấp đôi thì \qty{6}{W}. Diện tích gấp đôi thì \qty{24}{W}.
2. Hai lớp không khí ở hai mặt kính. Cùng một mật độ dòng nhiệt đi qua mọi lớp, nên theo @eq:htr-fourier chỗ dốc nhất ứng với $k$ nhỏ nhất. Không khí dẫn nhiệt kém kính rất nhiều.
3. $\Phi = 1{,}4 \times 10 \times 10/0{,}20 = \qty{700}{W}$, và $R = \qty{10}{K}/\qty{700}{W} = \qty{0.0143}{K/W}$.
4. Với cùng diện tích, nhiệt trở bằng nhau khi $d/k$ bằng nhau. Vậy $d = 0{,}20 \times 0{,}039/1{,}4 = \qty{0.0056}{m}$, chưa tới \qty{6}{mm}.
5. Nhiệt trở toàn phần là \qty{0.4}{K/W}, nên $\Phi = 20/0{,}4 = \qty{50}{W}$. Hai lớp chiếm $50 \times 0{,}1 = \qty{5}{K}$ và $50 \times 0{,}3 = \qty{15}{K}$.
:::

::: answer chk:htr-contact
1. Hai khối có cùng $b$, nên nhiệt độ tiếp xúc nằm đúng giữa, ở \qty{50}{°C}.
2. Gạch men có hệ số thâm nhập nhiệt lớn hơn nhiều so với tấm thảm chứa đầy không khí. Vì vậy nó kéo da về gần \qty{20}{°C} hơn. Nhiệt kế chỉ \qty{20}{°C} trên cả hai.
3. $b = \sqrt{1{,}4 \times 2300 \times 880} = \qty{1680}{J/(m^2 K s^{1/2})}$. Khi đó $T_\mathrm{c} = (1180 \times 33 + 1680 \times 20)/(1180 + 1680) = \qty{25.4}{°C}$.
4. Thời gian tăng theo bình phương độ sâu, nên cần $9t$.
5. Khi phòng có nhiệt độ của da, khoảng \qty{33}{°C}. Lúc ấy nhiệt không đi vào chiếc thìa nào.
:::

::: answer chk:htr-convection
1. Lò sưởi làm ấm không khí gần sàn. Không khí ấy bốc lên, khuấy động cả căn phòng, và gặp không khí lạnh chìm xuống từ cửa sổ. Máy lạnh làm lạnh không khí gần trần, không khí ấy chìm xuống và cũng khuấy động căn phòng. Đặt ngược lại thì không khí ấm cứ ở trên trần, còn không khí lạnh cứ nằm dưới sàn.
2. $\Phi = 8{,}0 \times 0{,}50 \times 40 = \qty{160}{W}$.
3. Theo $\delta = k/h$, lớp này dày $0{,}026/8{,}0 = \qty{3.3}{mm}$ khi chưa bật quạt và $0{,}026/40 = \qty{0.65}{mm}$ khi đã bật.
4. $C = 0{,}33 \times 4186 = \qty{1380}{J/K}$, nên $\tau = 1380/(10 \times 0{,}030) = \qty{4600}{s}$, khoảng 77 phút.
5. Xe vẫn ở \qty{10}{°C}. Gió làm $h$ tăng, nhưng không có chênh lệch nhiệt độ thì không có dòng nhiệt.
:::

## Bài tập

::: answer exr:htr-box
(a) \qty{24}{W}. (b) \qty{2.1}{MJ}. (c) \qty{6.3}{kg}.
:::

::: solution exr:htr-box
(a) Theo @eq:htr-fourier, $\Phi = 0{,}027 \times 0{,}90 \times 30/0{,}030 = \qty{24.3}{W}$. (b) Một ngày có \qty{86400}{s}, nên $Q = 24{,}3 \times 86400 = \qty{2.10e6}{J}$. (c) $2{,}10 \times 10^6/(334 \times 10^3) = \qty{6.3}{kg}$. Các lớp không khí ở hai mặt thêm một ít nhiệt trở mà ta đã bỏ qua, nên thật ra nước đá tan ít hơn một chút. Mở nắp thùng làm mất nhiều hơn thành thùng.
:::

::: answer exr:htr-read-profile
(a) Lớp giữa. (b) \qty{5.6}{W/m^2}. (c) \qty{0.28}{W/(m.K)} ở lớp bên trái và \qty{0.14}{W/(m.K)} ở lớp bên phải.
:::

::: solution exr:htr-read-profile
(a) Trên hình, hiệu nhiệt độ ở ba lớp là 2, 14 và \qty{4}{K}. Cùng một mật độ dòng nhiệt đi qua mỗi lớp, nên lớp có hiệu nhiệt độ lớn nhất có nhiệt trở lớn nhất, tức là lớp giữa. (b) $q = 0{,}040 \times 14/0{,}10 = \qty{5.6}{W/m^2}$. (c) Độ dẫn nhiệt là $k = qd/\Delta T$. Lớp bên trái có $5{,}6 \times 0{,}10/2 = \qty{0.28}{W/(m.K)}$, lớp bên phải có $5{,}6 \times 0{,}10/4 = \qty{0.14}{W/(m.K)}$.
:::

::: answer exr:htr-igloo
Khoảng \qty{-5}{°C}. Vách lều không tan.
:::

::: solution exr:htr-igloo
Với một mét vuông, các nhiệt trở là \qty{0.13}{m^2 K/W} ở phía trong, $0{,}30/0{,}19 = \qty{1.58}{m^2 K/W}$ trong tuyết và \qty{0.04}{m^2 K/W} ở phía ngoài, cộng lại được \qty{1.75}{m^2 K/W}. Với \qty{14}{m^2}, đó là $1{,}75/14 = \qty{0.125}{K/W}$. Ở trạng thái dừng, \qty{200}{W} của hai người đi qua vách, nên trong lều ấm hơn ngoài trời $200 \times 0{,}125 = \qty{25}{K}$, tức vào khoảng \qty{-5}{°C}. Mặt trong của tuyết còn lạnh hơn khoảng \qty{2}{K}, thấp hơn nhiều so với điểm nóng chảy. Nếu có đèn hay bếp, mặt trong sẽ tan.
:::

::: answer exr:htr-bridge
(a) \qty{7.6}{W}. (b) \qty{12}{W}, qua khoảng một phần nghìn diện tích. (c) Miếng nhựa đặt một nhiệt trở lớn nối tiếp với thép.
:::

::: solution exr:htr-bridge
(a) $\Phi = 0{,}038 \times 1{,}0 \times 20/0{,}10 = \qty{7.6}{W}$. (b) Năm bu lông có diện tích $5\pi \times (\qty{0.0080}{m})^2 = \qty{1.005e-3}{m^2}$, bằng một phần nghìn diện tích bông. Chúng cho qua $60{,}5 \times 1{,}005 \times 10^{-3} \times 20/0{,}10 = \qty{12.2}{W}$. Hai lối đi nằm cạnh nhau, nên tấm tường mất \qty{19.8}{W}, gấp 2,6 lần so với khi chỉ có bông thủy tinh. Trong bức tường thật, trước hết nhiệt phải dồn về phía các bu lông qua những lớp xung quanh, nên tổn thất nhỏ hơn một chút. (c) Miếng nhựa chắn đường của thép, nối tiếp với nó. Độ dẫn nhiệt của nhựa nhỏ hơn hàng trăm lần, nên vài milimét nhựa có nhiệt trở lớn hơn cả chiếc bu lông. Thợ xây gọi một bu lông như thế là *cầu nhiệt*.
:::

::: answer exr:htr-wind-window
(a) Khoảng \qty{16}{\%} và \qty{7}{\%}. (b) Chưa tới \qty{1}{\%}. (c) Không khí lạnh lọt vào nhà.
:::

::: solution exr:htr-wind-window
(a) Nhiệt trở của lớp không khí ngoài giảm từ \qty{0.040}{m^2 K/W} xuống $1/60 = \qty{0.0167}{m^2 K/W}$. Với một lớp kính, tổng nhiệt trở giảm từ \qty{0.1729}{m^2 K/W} xuống \qty{0.1495}{m^2 K/W}, nên tổn thất tăng $0{,}1729/0{,}1495 = 1{,}16$ lần. Với hai lớp kính, tổng giảm từ \qty{0.3457}{m^2 K/W} xuống \qty{0.3224}{m^2 K/W}, và tổn thất tăng 1,07 lần. (b) Gạch, bông thủy tinh và hai lớp không khí có tổng cộng \qty{3.107}{m^2 K/W}, và tổng này giảm xuống \qty{3.084}{m^2 K/W}. Tổn thất tăng \qty{0.8}{\%}. Lớp không khí ngoài chỉ là một phần rất nhỏ của toàn bộ. (c) Gió ép không khí lạnh vào qua các khe quanh cửa sổ và cửa ra vào, còn không khí ấm thoát ra ở phía bên kia nhà. Tổn thất này không hề đi qua tường, nên những dải xốp dán vào khe có ích hơn là kính dày hơn.
:::

::: answer exr:htr-floors
(a) Bần \qty{32}{°C}, gỗ sồi \qty{29}{°C}, bê tông \qty{25}{°C}. (b) Cả ba cho cảm giác như nhau. (c) Bê tông.
:::

::: solution exr:htr-floors
(a) Trên hình, bần ở khoảng \qty{32}{°C}, gỗ sồi \qty{29}{°C} và bê tông \qty{25}{°C}, nên bần cho cảm giác ấm nhất và bê tông lạnh nhất. (b) Ở \qty{33}{°C}, nền có nhiệt độ của da, nên không có dòng nhiệt và cả ba đều không nóng không lạnh. (c) Nhiệt của ống phải đi qua nền bằng dẫn nhiệt. Bê tông có $k$ lớn nhất trong ba loại, khoảng 36 lần bần, nên nó cần hiệu nhiệt độ nhỏ nhất. Một lớp bần dày phủ trên ống sẽ giữ nhiệt lại dưới đất.
:::

::: answer exr:htr-sauna
(a) \qty{49}{°C}. (b) \qty{82}{°C}. (c) Bằng gỗ.
:::

::: solution exr:htr-sauna
(a) $T_\mathrm{c} = (1180 \times 33 + 470 \times 90)/(1180 + 470) = \qty{49}{°C}$, nóng nhưng chịu được trong chốc lát. Sau đó chỗ gỗ bạn ngồi nguội đi, vì chỉ một lớp mỏng của nó có nhiệt để trao. (b) $T_\mathrm{c} = (1180 \times 33 + 7490 \times 90)/(1180 + 7490) = \qty{82}{°C}$. (c) Thép đưa da lên quá \qty{60}{°C} ngay lập tức, còn gỗ thì không. Vì thế tay nắm làm bằng gỗ, và đầu đinh được đóng chìm dưới mặt gỗ.
:::

::: answer exr:htr-tongue
(a) \qty{-12.5}{°C} với thép và \qty{19}{°C} với gỗ sồi. (b) Trên thép nước đóng băng, trên gỗ nước vẫn lỏng.
:::

::: solution exr:htr-tongue
(a) Với thép, $T_\mathrm{c} = (1180 \times 35 - 7490 \times 20)/(1180 + 7490) = \qty{-12.5}{°C}$. Với gỗ sồi, $T_\mathrm{c} = (1180 \times 35 - 470 \times 20)/(1180 + 470) = \qty{19}{°C}$. (b) Trên thép, bề mặt xuống thấp hơn \qty{0}{°C} nhiều, và màng nước mỏng đóng băng ngay. Trên gỗ sồi, nước vẫn lỏng. (c) Băng đã ăn vào những chỗ lõm nhỏ của kim loại và vào giữa các gai lưỡi, và nó bền hơn da. Nước ấm đưa nhiệt tới nhanh hơn thép kịp mang đi, nên nó làm tan màng băng. Ước lượng này bỏ qua nhiệt mà màng nước tỏa ra khi đóng băng, nhiệt ấy làm sự đóng băng chậm đi chút ít.
:::

::: answer exr:htr-uptake-ratio
(a) Xem lời giải. (b) Khoảng 3. (c) $Q/A \approx b_1 (T_1 - T_2)\sqrt{t}$.
:::

::: solution exr:htr-uptake-ratio
(a) Theo @eq:htr-uptake, mỗi mét vuông của ngón tay mất khoảng $b_1(T_1 - T_\mathrm{c})\sqrt{t}$. Từ @eq:htr-contact,
$$ T_1 - T_\mathrm{c} = \frac{(b_1 + b_2)T_1 - b_1T_1 - b_2T_2}{b_1 + b_2} = \frac{b_2\,(T_1 - T_2)}{b_1 + b_2} , $$
và tích của hai biểu thức chính là công thức cần tìm. (b) Thừa số $b_1b_2/(b_1 + b_2)$ bằng $1180 \times 7490/8670 = 1019$ với thép và $1180 \times 470/1650 = 336$ với gỗ sồi. Tỉ số là 3,0 chứ không phải 88. (c) Khi $b_2$ rất lớn, thừa số trở thành $b_1$. Lúc đó mặt da có nhiệt độ của kim loại, và sự mất nhiệt bị giới hạn bởi việc chính ngón tay đưa nhiệt ra bề mặt nhanh đến đâu. Không kim loại nào lấy được nhiều hơn thế.
:::

::: answer exr:htr-flask
(a) \qty{23.5}{h} và \qty{0.0495}{W/K}. (b) \qty{3.7}{W}. (c) \qty{47}{°C}. (d) Bằng bức xạ qua chân không, và bằng dẫn nhiệt qua nút và cổ phích.
:::

::: solution exr:htr-flask
(a) Phần vượt giảm từ \qty{75}{K} xuống \qty{45}{K} trong \qty{12}{h}. Theo @eq:htr-cooling, $\tau = \qty{12}{h}/\ln(75/45) = \qty{23.5}{h}$, tức \qty{84600}{s}. Với $C = \qty{4186}{J/K}$, @eq:htr-tau cho $hA = C/\tau = \qty{0.0495}{W/K}$. (b) $0{,}0495 \times 75 = \qty{3.7}{W}$. (c) Cứ 12 giờ phần vượt lại nhân với $45/75 = 0{,}60$. Sau 24 giờ nó là $75 \times 0{,}60^2 = \qty{27}{K}$, nên nước ở \qty{47}{°C}. (d) Bức xạ vượt qua được chân không, và nhà sản xuất làm vỏ phích bóng như gương để bức xạ yếu đi. Nhiệt còn được dẫn qua nút và dọc theo lớp thép mỏng ở cổ phích, nơi hai lớp vỏ gặp nhau.
:::

::: answer exr:htr-steel-ball
(a) \qty{126}{s}. (b) Sau \qty{281}{s}. (c) Chênh lệch bên trong chưa tới \qty{2}{\%} chênh lệch bên ngoài. (d) Không.
:::

::: hint exr:htr-steel-ball
Thể tích hình cầu là $\tfrac43\pi r^3$ và diện tích bề mặt là $4\pi r^2$. Với câu (c), cùng một mật độ dòng nhiệt rời bề mặt và từ bên trong đi tới bề mặt. Hãy so sánh $q = h\,\Delta T_\text{ngoài}$ với $q \approx k\,\Delta T_\text{trong}/r$.
:::

::: solution exr:htr-steel-ball
(a) Nhiệt dung là $C = \rho c \times \tfrac43\pi r^3$ và diện tích bề mặt là $A = 4\pi r^2$. Vậy @eq:htr-tau cho
$$ \tau = \frac{\rho c \times \tfrac43\pi r^3}{h \times 4\pi r^2} = \frac{\rho c\, r}{3h} = \frac{7900 \times 477 \times 0.0050}{3 \times 50}\ \mathrm{s} = \qty{126}{s} . $$
(b) Phần vượt giảm từ \qty{280}{K} xuống \qty{30}{K}, nên $t = 125{,}6 \times \ln(280/30) = \qty{281}{s}$. (c) Tại bề mặt, mật độ dòng nhiệt là $h\,\Delta T_\text{ngoài}$. Ở bên trong, trên khoảng cách chừng $r$, nó vào khoảng $k\,\Delta T_\text{trong}/r$. Hai lượng này bằng nhau, nên
$$ \frac{\Delta T_\text{trong}}{\Delta T_\text{ngoài}} \approx \frac{hr}{k} = \frac{50 \times 0.0050}{14.9} = 0.017 . $$
Cả viên bi gần như có một nhiệt độ, và định luật đúng. (d) Trong dầu, tỉ số này là $1000 \times 0{,}0050/14{,}9 = 0{,}34$. Khi đó bề mặt lạnh hơn tâm nhiều, nên một nhiệt độ duy nhất không mô tả được viên bi. Tỉ số $hr/k$ là một dạng của số Biot ở B1, Chương 6.
:::

::: answer exr:htr-can
(a) Khoảng 60 phút và 20 phút. (b) Khoảng 87 và 29 phút. (c) Khoảng 9 và \qty{26}{W/(m^2 K)}. (d) Khoảng 3 giờ và 1 giờ.
:::

::: solution exr:htr-can
(a) Lúc đầu phần vượt là \qty{40}{K}, nên khi lon ở \qty{40}{°C} thì còn lại một nửa. Hai đường cong đi qua \qty{40}{°C} sau khoảng 60 phút trong không khí lặng và khoảng 20 phút trước quạt. (b) Phần vượt giảm còn một nửa sau $\tau\ln 2$, nên $\tau = 60/0{,}693 = 87$ phút và $\tau = 20/0{,}693 = 29$ phút. (c) $C = 0{,}33 \times 4186 = \qty{1380}{J/K}$. Theo @eq:htr-tau, $h = C/(A\tau)$. Từ đó có $1380/(0{,}030 \times 87 \times 60) = \qty{8.8}{W/(m^2 K)}$ trong không khí lặng và $1380/(0{,}030 \times 29 \times 60) = \qty{26}{W/(m^2 K)}$ khi có quạt. (d) Ở \qty{25}{°C} còn lại phần vượt \qty{5}{K}, bằng một phần tám của \qty{40}{K}. Vậy cần ba lần giảm còn một nửa: 180 phút, và 60 phút.
:::
