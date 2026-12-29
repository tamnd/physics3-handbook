---
title: Lời giải
source: content/S15-energy-momentum-and-rotation/13-fluids-in-motion/solutions.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:flu-ready
1. Theo @eq:wgt-weight, trọng lượng của túi là $F_g = \qty{2.0}{kg} \times \const{g} = \qty{19.6}{N}$.
2. Hình chữ nhật có diện tích $\qty{0.30}{m} \times \qty{0.20}{m} = \qty{0.060}{m^2}$, còn hình tròn có diện tích $\pi \times (\qty{0.10}{m})^2 = \qty{0.0314}{m^2}$.
3. Theo @eq:kpe-kinetic, $K = \frac{1}{2} \times \qty{0.50}{kg} \times (\qty{4.0}{m/s})^2 = \qty{4.0}{J}$. Theo @eq:kpe-gravity, phần thế năng tăng thêm là $\qty{0.50}{kg} \times \const{g} \times \qty{2.0}{m} = \qty{9.81}{J}$.
4. Thế năng mất đi $m g h$ trở thành động năng $\frac{1}{2} m v^2$, và khối lượng triệt tiêu. Vậy $v = \sqrt{2 g h} = \sqrt{2 \times \const{g} \times \qty{5.0}{m}} = \qty{9.90}{m/s}$.
5. Theo @eq:ffa-fall-time, quả bóng rơi mất $t = \sqrt{2 \times \qty{0.80}{m}/\const{g}} = \qty{0.404}{s}$. Trong thời gian đó, quả bóng đi được $\qty{2.0}{m/s} \times \qty{0.404}{s} = \qty{0.81}{m}$ tính từ bàn, theo @eq:tdm-range.
6. Nghiệm dương của phương trình thứ nhất là $x = 0{,}70$, của phương trình thứ hai là $x = 4{,}43$.
:::

::: answer chk:flu-pressure
1. Theo @eq:flu-pressure, áp suất lên ngón cái là $\qty{20}{N}/\qty{1.0e-4}{m^2} = \qty{2.0e5}{Pa}$. Dưới mũi ghim, áp suất là $\qty{20}{N}/\qty{1.0e-7}{m^2} = \qty{2.0e8}{Pa}$, gấp một nghìn lần.
2. Nước góp thêm $\qty{1000}{kg/m^3} \times \const{g} \times \qty{2.0}{m} = \qty{19.6}{kPa}$. Theo @eq:flu-depth, áp suất toàn phần ở đáy là $\qty{101}{kPa} + \qty{19.6}{kPa} = \qty{121}{kPa}$.
3. Để có $p = 3 p_0$, nước phải góp thêm $2 p_0$, nên $h = 2 \times \qty{101}{kPa}/(\qty{1000}{kg/m^3} \times \const{g}) = \qty{20.6}{m}$.
4. Hai áp suất bằng nhau, đều bằng $p_0 + \qty{4.9}{kPa}$. Theo @eq:flu-depth, áp suất chỉ phụ thuộc vào độ sâu, không phụ thuộc vào bề rộng của bình chứa.
:::

::: answer chk:flu-buoyancy
1. Chai có $V = \qty{2.0e-3}{m^3}$, nên theo @eq:flu-buoyancy, $F_B = \qty{1000}{kg/m^3} \times \qty{2.0e-3}{m^3} \times \const{g} = \qty{19.6}{N}$.
2. Khối gỗ nổi, nên lực đẩy Archimedes bằng trọng lượng của khối gỗ. Gọi $V_\text{under}$ là thể tích phần dưới mặt thoáng, ta có $\rho V_\text{under} g = \rho_\text{body} V g$, nên $V_\text{under}/V = 600/1000 = 0{,}60$.
3. Lực đẩy Archimedes bằng độ giảm số chỉ, $\qty{2.70}{N} - \qty{1.70}{N} = \qty{1.00}{N}$. Khi đó khối lượng riêng là $\qty{1000}{kg/m^3} \times \qty{2.70}{N}/\qty{1.00}{N} = \qty{2700}{kg/m^3}$.
4. Khối lượng riêng quyết định, không phải trọng lượng: vật chìm khi khối lượng riêng của nó lớn hơn của nước, và nổi khi nhỏ hơn. Khúc gỗ có khối lượng riêng nhỏ hơn của nước, còn đồng xu có khối lượng riêng lớn hơn.
5. Số chỉ không đổi, vì $F_B = \rho V g$ không chứa độ sâu. Ở sâu hơn, áp suất lên mặt trên và lên mặt dưới tăng thêm cùng một lượng, nên hiệu của chúng giữ nguyên.
:::

::: answer chk:flu-continuity
1. Theo @eq:flu-continuity, $v_2 = \qty{5.0}{cm^2} \times \qty{0.80}{m/s}/\qty{2.0}{cm^2} = \qty{2.0}{m/s}$, và đơn vị diện tích triệt tiêu.
2. Phần rộng có $A = \qty{5.0e-4}{m^2}$, nên $Q = \qty{5.0e-4}{m^2} \times \qty{0.80}{m/s} = \qty{4.0e-4}{m^3/s}$. Nhân với 1000 lít và với 60 giây, ta được \qty{24}{L/min}.
3. Diện tích tăng theo bình phương của đường kính, nên tăng gấp chín lần. Tốc độ chỉ còn 1/9 giá trị lúc đầu.
4. Mười lít là \qty{10e-3}{m^3}, nên $Q = \qty{10e-3}{m^3}/\qty{40}{s} = \qty{2.5e-4}{m^3/s}$.
5. Nước chảy nhanh dần khi rơi, và mỗi giây có cùng một thể tích nước đi qua mỗi mức ngang. Vậy $A v$ không đổi, và nước chảy nhanh hơn thì chiếm một diện tích nhỏ hơn.
:::

::: answer chk:flu-bernoulli
1. Ống nằm ngang, nên các số hạng $\rho g h$ triệt tiêu nhau. Khi đó $p_1 - p_2 = \frac{1}{2} \times \qty{1000}{kg/m^3} \times ((\qty{3.0}{m/s})^2 - (\qty{1.0}{m/s})^2) = \qty{4000}{Pa}$.
2. Với $v = 0$, phương trình trở thành $p_1 + \rho g h_1 = p_2 + \rho g h_2$. Đặt điểm 1 ở mặt thoáng, cao hơn điểm 2 một đoạn $h$, ta được $p_2 = p_0 + \rho g h$, chính là @eq:flu-depth.
3. Theo @eq:flu-torricelli, tia nước ra khỏi lỗ với tốc độ $v = \sqrt{2 \times \const{g} \times \qty{0.80}{m}} = \qty{3.96}{m/s}$.
4. Tốc độ tăng theo căn bậc hai của độ sâu, nên muốn tia nước nhanh gấp đôi thì lỗ phải sâu gấp bốn lần.
5. Dòng chảy ổn định, chất lưu không có ma sát (không có độ nhớt), chất lưu không bị nén, và hai điểm nằm trên cùng một đường dòng.
:::

::: answer chk:flu-bottle-lab
1. Khi chai đậy nắp, không khí phía trên nước giãn ra khi mực nước hạ, và áp suất của nó giảm xuống dưới $p_0$. Khi đó các tia nước chậm lại và có thể ngừng chảy. Khi mở nắp, mặt nước luôn ở áp suất $p_0$, đúng như kết quả $v = \sqrt{2gh}$ đòi hỏi.
2. Theo @eq:flu-torricelli, $v = \sqrt{2 \times \const{g} \times \qty{0.10}{m}} = \qty{1.40}{m/s}$. Tầm xa theo lí thuyết là $R = 2\sqrt{\qty{0.10}{m} \times \qty{0.25}{m}} = \qty{0.316}{m}$, tức \qty{31.6}{cm}.
3. Tỉ số là $30{,}4/31{,}6 = 0{,}96$, nên tia nước hụt khoảng 4 phần trăm.
4. Lúc đầu $h = \qty{13}{cm}$, và $R = 2\sqrt{\qty{13}{cm} \times \qty{22}{cm}} = \qty{33.8}{cm}$. Lúc cuối $h = \qty{11}{cm}$, và $R = \qty{31.1}{cm}$. Tầm xa thay đổi \qty{2.7}{cm}, tức 8 phần trăm. Vì vậy hãy đọc $R$ ở khung hình mà mực nước đi qua vạch.
5. Với lỗ trên, \qty{3}{mm} là 6 phần trăm của độ sâu \qty{5}{cm}. Với lỗ dưới, đó chỉ là 1,6 phần trăm của \qty{19}{cm}. Tầm xa theo lí thuyết thay đổi một nửa mỗi tỉ lệ đó, tức 3 phần trăm so với 0,8 phần trăm.
:::

## Bài tập

::: answer exr:flu-heel
(a) Gót giày gây ra \qty{3.6e6}{Pa}, còn bàn chân voi gây ra \qty{1.02e5}{Pa}. (b) Gót giày gây ra áp suất gấp khoảng 35 lần áp suất của bàn chân voi, còn bàn chân voi ép với áp suất cỡ áp suất không khí. Gót giày dễ làm lõm sàn hơn.
:::

::: solution exr:flu-heel
(a) Người đó có trọng lượng $\qty{55}{kg} \times \const{g} = \qty{540}{N}$. Gót giày có diện tích \qty{1.5e-4}{m^2}, vì một xentimét vuông là \qty{1e-4}{m^2}. Theo @eq:flu-pressure, áp suất dưới gót giày là
$$ p = \frac{\qty{540}{N}}{\qty{1.5e-4}{m^2}} = \qty{3.6e6}{Pa} . $$
Con voi có trọng lượng $\qty{5000}{kg} \times \const{g} = \qty{4.9e4}{N}$, và bốn bàn chân có tổng diện tích $4 \times \qty{0.12}{m^2} = \qty{0.48}{m^2}$. Vậy áp suất dưới bàn chân voi là $\qty{4.9e4}{N}/\qty{0.48}{m^2} = \qty{1.02e5}{Pa}$.

(b) Tỉ số của hai áp suất là $\qty{3.6e6}{Pa}/\qty{1.02e5}{Pa} = 35$. Bàn chân voi ép với áp suất khoảng \qty{102}{kPa}, gần bằng áp suất không khí \qty{101}{kPa}. Con voi nặng hơn rất nhiều, nhưng trọng lượng của nó trải ra trên một diện tích lớn hơn nhiều. Vì vậy gót giày dễ làm lõm sàn hơn.
:::

::: answer exr:flu-tower
(a) Vượt quá áp suất không khí \qty{245}{kPa}; áp suất toàn phần \qty{346}{kPa}. (b) Vượt quá áp suất không khí \qty{157}{kPa}; áp suất toàn phần \qty{258}{kPa}, thấp hơn \qty{88}{kPa}. (c) Mặt nước phải cao hơn vòi ít nhất \qty{15.3}{m}.
:::

::: solution exr:flu-tower
Nước trong tháp và trong ống đứng yên và có cùng một khối lượng riêng. Vậy @eq:flu-depth đúng, với $h$ là độ sâu dưới mặt nước trong tháp, dù đường ống đi thế nào.

(a) Nước góp thêm $\rho g h = \qty{1000}{kg/m^3} \times \const{g} \times \qty{25}{m} = \qty{245}{kPa}$. Áp suất toàn phần là $\qty{101}{kPa} + \qty{245}{kPa} = \qty{346}{kPa}$.

(b) Vòi ở tầng trên nằm $\qty{25}{m} - \qty{9.0}{m} = \qty{16}{m}$ dưới mặt nước, nên nước góp thêm \qty{157}{kPa}. Áp suất toàn phần ở đó là \qty{258}{kPa}, thấp hơn ở tầng trệt \qty{88}{kPa}.

(c) Giải phương trình $\rho g h = \qty{150}{kPa}$ để tìm độ sâu $h$:
$$ h = \frac{\qty{150e3}{Pa}}{\qty{1000}{kg/m^3} \times \const{g}} = \qty{15.3}{m} . $$
Khi mở vòi, nước chuyển động, và theo @eq:flu-bernoulli áp suất tại vòi khi đó thấp hơn các giá trị này.
:::

::: answer exr:flu-iceberg
(a) Phần dưới mặt nước chiếm 0,895 thể tích, nên khoảng 1/10 nhô lên trên. (b) Khối lượng là \qty{1.83e7}{kg} và trọng lượng là \qty{1.80e8}{N}, với \qty{1.79e4}{m^3} dưới mặt nước và \qty{2.1e3}{m^3} trên mặt nước. (c) Phần dưới mặt nước chiếm 0,917 thể tích, nên nước đá nổi thấp hơn so với khi ở biển.
:::

::: solution exr:flu-iceberg
(a) Tảng băng nổi, nên $F_B = F_g$. Gọi $V_\text{under}$ là thể tích phần dưới mặt nước, @eq:flu-buoyancy cho
$$ \rho_\text{sea} V_\text{under} g = \rho_\text{ice} V g . $$
Chia hai vế cho $\rho_\text{sea} V g$, ta được $V_\text{under}/V = \rho_\text{ice}/\rho_\text{sea} = 917/1025 = 0{,}895$. Hình dạng của tảng băng không quan trọng, vì chỉ có hai khối lượng riêng xuất hiện trong kết quả.

(b) Khối lượng là $\qty{917}{kg/m^3} \times \qty{2.0e4}{m^3} = \qty{1.83e7}{kg}$, và trọng lượng là $\qty{1.83e7}{kg} \times \const{g} = \qty{1.80e8}{N}$. Lực đẩy Archimedes bằng trọng lượng này, nên thể tích phần dưới mặt nước là
$$ V_\text{under} = \frac{\qty{1.80e8}{N}}{\qty{1025}{kg/m^3} \times \const{g}} = \qty{1.79e4}{m^3} . $$
Kết quả này khớp với $0{,}895 \times \qty{2.0e4}{m^3}$. Phần còn lại, $\qty{2.0e4}{m^3} - \qty{1.79e4}{m^3} = \qty{2.1e3}{m^3}$, nhô lên trên mặt nước.

(c) Trong nước ngọt, phần dưới mặt nước chiếm $917/1000 = 0{,}917$. Nước ngọt có khối lượng riêng nhỏ hơn nước biển. Vì vậy nước đá phải chiếm chỗ một thể tích lớn hơn để đỡ trọng lượng của nó, và nó nổi thấp hơn.
:::

::: answer exr:flu-statue
(a) Lực đẩy Archimedes là \qty{0.25}{N}, khối lượng riêng là \qty{1.9e4}{kg/m^3} và thể tích là \qty{2.5e-5}{m^3}, tức \qty{25}{cm^3}. (b) Trong phạm vi sai số của số chỉ, khối lượng riêng nằm giữa \qty{1.86e4}{kg/m^3} và \qty{2.01e4}{kg/m^3}. (c) Bức tượng bằng đồng sẽ làm lực kế chỉ \qty{4.28}{N}. Vậy các số chỉ phù hợp với vàng, nhưng không loại trừ được việc có lẫn một ít kim loại khác.
:::

::: solution exr:flu-statue
(a) Lực đẩy Archimedes bằng độ giảm số chỉ, $\qty{4.83}{N} - \qty{4.58}{N} = \qty{0.25}{N}$. Hai số chỉ và hệ thức $\rho_\text{body}/\rho = F_g/F_B$ cho khối lượng riêng của bức tượng:
$$ \rho_\text{body} = \qty{1000}{kg/m^3} \times \frac{\qty{4.83}{N}}{\qty{0.25}{N}} = \qty{1.9e4}{kg/m^3} . $$
Lực đẩy Archimedes chỉ có hai chữ số có nghĩa, nên khối lượng riêng cũng chỉ có hai. Theo @eq:flu-buoyancy, thể tích là $V = F_B/(\rho g) = \qty{0.25}{N}/(\qty{1000}{kg/m^3} \times \const{g}) = \qty{2.5e-5}{m^3}$, tức \qty{25}{cm^3}.

(b) Với \qty{0.26}{N}, khối lượng riêng là $\qty{1000}{kg/m^3} \times \qty{4.83}{N}/\qty{0.26}{N} = \qty{1.86e4}{kg/m^3}$. Với \qty{0.24}{N}, các bước tương tự cho \qty{2.01e4}{kg/m^3}.

(c) Một bức tượng bằng đồng có cùng trọng lượng sẽ chịu lực đẩy $F_B = \qty{4.83}{N} \times 1000/8800 = \qty{0.549}{N}$. Khi đó lực kế chỉ dưới nước $\qty{4.83}{N} - \qty{0.549}{N} = \qty{4.28}{N}$, thấp hơn nhiều so với số đo \qty{4.58}{N}. Khối lượng riêng của vàng nằm trong khoảng ở câu (b), nên các số chỉ phù hợp với lời người bán. Tuy vậy khoảng này rộng, nên các số chỉ không loại trừ được việc có lẫn một ít kim loại khác.
:::

::: answer exr:flu-nozzle
(a) Lưu lượng là \qty{2.41e-4}{m^3/s}, tức \qty{14.5}{L/min}; (b) nước ra khỏi đầu vòi phun với tốc độ \qty{12.3}{m/s}; (c) bình tưới đầy sau \qty{33}{s}.
:::

::: solution exr:flu-nozzle
(a) Ống tưới có tiết diện $A_1 = \pi \times (\qty{0.016}{m})^2/4 = \qty{2.01e-4}{m^2}$. Vậy $Q = \qty{2.01e-4}{m^2} \times \qty{1.2}{m/s} = \qty{2.41e-4}{m^3/s}$. Nhân với 1000 và với 60, ta được \qty{14.5}{L/min}.

(b) Miệng vòi có $A_2 = \pi \times (\qty{0.0050}{m})^2/4 = \qty{1.96e-5}{m^2}$. Theo @eq:flu-continuity, nước ra khỏi miệng vòi với tốc độ
$$ v_2 = \frac{Q}{A_2} = \frac{\qty{2.41e-4}{m^3/s}}{\qty{1.96e-5}{m^2}} = \qty{12.3}{m/s} . $$
Để kiểm tra: đường kính chỉ còn 1/3,2, nên diện tích chỉ còn 1/10,24, vì $3{,}2^2 = 10{,}24$. Tốc độ tăng gấp 10,24 lần, và $\qty{1.2}{m/s} \times 10{,}24 = \qty{12.3}{m/s}$.

(c) Thời gian bằng thể tích chia cho lưu lượng, $\qty{8.0e-3}{m^3}/\qty{2.41e-4}{m^3/s} = \qty{33}{s}$.
:::

::: answer exr:flu-stream
(a) Lưu lượng là \qty{4.52e-5}{m^3/s}, tức \qty{2.71}{L/min}. (b) Ở \qty{5.0}{cm}, nước chảy với tốc độ \qty{1.07}{m/s} trong dòng rộng \qty{0.73}{cm}. Ở \qty{20}{cm}, nước chảy với tốc độ \qty{2.02}{m/s} trong dòng rộng \qty{0.53}{cm}. (c) Dòng nước hẹp đi \qty{0.47}{cm} trong \qty{5.0}{cm} đầu và \qty{0.20}{cm} trong \qty{15}{cm} tiếp theo.
:::

::: solution exr:flu-stream
(a) Tại vòi, tiết diện là $A_0 = \pi \times (\qty{0.012}{m})^2/4 = \qty{1.13e-4}{m^2}$. Vậy $Q = \qty{1.13e-4}{m^2} \times \qty{0.40}{m/s} = \qty{4.52e-5}{m^3/s}$, tức \qty{2.71}{L/min}.

(b) Nước rơi tự do, nên @eq:acc-v2 ở Tập S14 cho $v^2 = v_0^2 + 2 g h$, với $h$ là quãng đường rơi. Sau \qty{5.0}{cm}, $v^2 = (\qty{0.40}{m/s})^2 + 2 \times \const{g} \times \qty{0.050}{m} = \qty{1.141}{m^2/s^2}$, nên $v = \qty{1.07}{m/s}$. Sau \qty{20}{cm}, các bước tương tự cho $v^2 = \qty{4.084}{m^2/s^2}$ và $v = \qty{2.02}{m/s}$. Tích $A v$ không đổi, nên $A/A_0 = v_0/v$, và bề rộng tỉ lệ với căn bậc hai của diện tích. Ở \qty{5.0}{cm}, bề rộng là $\qty{1.2}{cm} \times \sqrt{0{,}40/1{,}07} = \qty{0.73}{cm}$, còn ở \qty{20}{cm} là $\qty{1.2}{cm} \times \sqrt{0{,}40/2{,}02} = \qty{0.53}{cm}$.

(c) Trong \qty{5.0}{cm} đầu, dòng nước hẹp đi $\qty{1.2}{cm} - \qty{0.73}{cm} = \qty{0.47}{cm}$. Trong \qty{15}{cm} tiếp theo, nó chỉ hẹp đi $\qty{0.73}{cm} - \qty{0.53}{cm} = \qty{0.20}{cm}$. Gần vòi, nước còn chậm, nên một chút tốc độ tăng thêm đã là một tỉ lệ lớn của tốc độ. Ở phía dưới, nước nhanh hơn, và mỗi phần tốc độ tăng thêm chỉ là một tỉ lệ nhỏ hơn.
:::

