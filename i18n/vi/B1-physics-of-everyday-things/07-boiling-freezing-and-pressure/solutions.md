---
title: Lời giải
source: content/B1-physics-of-everyday-things/07-boiling-freezing-and-pressure/solutions.md
source_hash: "b1c0f33f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bol-ready
1. Trọng lượng là $\qty{2.0}{kg} \times \qty{9.81}{m/s^2} = \qty{19.6}{N}$, nên $p = \qty{19.6}{N}/\qty{0.050}{m^2} = \qty{392}{Pa}$.
2. $\rho = pM/(RT) = \qty{101300}{Pa} \times \qty{0.0290}{kg/mol}/(\qty{8.314}{J/(mol K)} \times \qty{288.15}{K}) = \qty{1.226}{kg/m^3}$.
3. $Q = mL_\mathrm{f} = \qty{0.20}{kg} \times \qty{334}{kJ/kg} = \qty{66.8}{kJ}$.
4. $x = -\ln 0{,}68 = 0{,}386$, và $\ln 2 = 0{,}693$.
5. $Q = \qty{0.50}{kg} \times \qty{4184}{J/(kg K)} \times \qty{80}{K} = \qty{1.67e5}{J} = \qty{167}{kJ}$.
:::

::: answer chk:bol-pressure
1. Theo @eq:bol-hydrostatic với khối lượng riêng không đổi, $\Delta p = \rho g d = \qty{1000}{kg/m^3} \times \qty{9.81}{m/s^2} \times \qty{2.0}{m} = \qty{19.6}{kPa}$.
2. Trong không khí ấm của Hà Nội. Độ cao thang tỉ lệ với $T$. Ở cùng áp suất, không khí ấm có khối lượng riêng nhỏ hơn. Vì thế một mét không khí nhẹ hơn, và áp suất giảm chậm hơn theo độ cao.
3. Áp suất giảm $\qty{120}{Pa}$. Với $\qty{12.0}{Pa}$ cho mỗi mét, tầng trên cùng cao hơn $\qty{10}{m}$.
:::

::: answer chk:bol-phase-changes
1. Bếp cho $\qty{1500}{W} \times \qty{600}{s} = \qty{900}{kJ}$. Năng lượng này làm sôi bay đi $\qty{900}{kJ}/(\qty{2256}{kJ/kg}) = \qty{0.399}{kg}$ nước.
2. Nước bay hơi khỏi áo, và mỗi kilôgam lấy nhiệt hóa hơi của nó từ áo và từ da bên dưới. Gió mang hơi đi, nên mỗi giây có thêm nước rời đi được, và áo càng lạnh hơn.
3. Ở $\qty{34}{°C}$. Đồ thị cho khoảng $\qty{2420}{kJ/kg}$ ở đó, so với $\qty{2256}{kJ/kg}$ ở $\qty{100}{°C}$. Tức là nhiều hơn 7,3 phần trăm.
:::

::: answer chk:bol-boiling-point
1. Đường cong đi qua $\qty{47.4}{kPa}$ ở $\qty{80}{°C}$, nên nước sôi ở $\qty{80}{°C}$ dưới áp suất này.
2. Gần đáy nóng, nước nóng hơn nhiệt độ sôi, và bọt hơi có thể hình thành ở đó. Khi nổi lên, bọt gặp nước ở $\qty{98}{°C}$, nơi $p_\mathrm{s} = \qty{94.4}{kPa}$ nhỏ hơn áp suất $\qty{101}{kPa}$ xung quanh. Hơi ngưng lại thành nước, và bọt co lại rồi biến mất.
3. $\qty{99.97}{°C} - \qty{3.3}{K/km} \times \qty{0.60}{km} = \qty{98.0}{°C}$.
:::

## Bài tập

::: answer exr:bol-lift
(a) $\qty{3.6}{kPa}$. (b) 3,6 phần trăm. (c) $\qty{0.23}{N}$.
:::

::: solution exr:bol-lift
(a) Theo @eq:bol-hydrostatic, $\Delta p = \rho g\,\Delta z = \qty{1.225}{kg/m^3} \times \qty{9.81}{m/s^2} \times \qty{300}{m} = \qty{3605}{Pa}$, tức $\qty{3.6}{kPa}$.

(b) $\qty{3605}{Pa}/\qty{101325}{Pa} = 0{,}036$, tức 3,6 phần trăm.

(c) Không khí trong tai giữa giữ áp suất của mặt đất trong một lúc. Hiệu áp suất đẩy lên màng nhĩ với lực $F = \qty{3605}{Pa} \times \qty{0.65e-4}{m^2} = \qty{0.23}{N}$. Tai hết ù khi ống thông xuống họng mở ra và hai áp suất bằng nhau.
:::

::: answer exr:bol-bag
(a) $\qty{0.96}{L}$. (b) $\qty{0.93}{L}$. (c) Độ cao.
:::

::: solution exr:bol-bag
(a) Ở nhiệt độ không đổi, $pV$ giữ nguyên với một lượng khí cố định. Vậy $V = \qty{0.80}{L} \times 101{,}20/84{,}56 = \qty{0.957}{L}$, tức $\qty{0.96}{L}$.

(b) Ở áp suất không đổi, $V$ tỉ lệ với $T$. Vậy $V = \qty{0.957}{L} \times \qty{293}{K}/\qty{303}{K} = \qty{0.926}{L}$, tức $\qty{0.93}{L}$.

(c) Áp suất thấp hơn làm không khí lớn thêm 20 phần trăm, còn sự lạnh đi làm nó nhỏ đi 3,3 phần trăm. Độ cao quan trọng gấp khoảng sáu lần.
:::

::: answer exr:bol-scale-height
(a) $\qty{8.85}{km}$ trên Hà Nội và $\qty{7.10}{km}$ trên Siberia. (b) $\qty{10.7}{km}$. (c) Xem lời giải.
:::

::: solution exr:bol-scale-height
(a) Theo @eq:bol-scale-height, $H = RT/(Mg) = \qty{8.314}{J/(mol K)} \times \qty{303}{K}/(\qty{0.0290}{kg/mol} \times \qty{9.81}{m/s^2}) = \qty{8855}{m}$ trên Hà Nội. Ở $\qty{243}{K}$, nó là $\qty{7101}{m}$.

(b) $H = \qty{8.314}{J/(mol K)} \times \qty{210}{K}/(\qty{0.0440}{kg/mol} \times \qty{3.71}{m/s^2}) = \qty{1.07e4}{m}$, tức $\qty{10.7}{km}$. Trọng lực yếu của Sao Hỏa bù được nhiều hơn phần do khí lạnh và nặng của nó.

(c) Ở cùng áp suất, không khí lạnh đặc hơn. Một lớp không khí lạnh dày một mét nặng hơn, nên theo @eq:bol-hydrostatic, áp suất giảm nhanh hơn theo độ cao. Không khí đạt tới một phần cho trước của áp suất mặt đất sớm hơn.
:::

::: answer exr:bol-trip
(a) $\qty{8263}{m}$. (b) $\qty{8293}{m}$; không khí của lớp này lạnh hơn $\qty{288.15}{K}$. (c) Khoảng 0,8 phần trăm; một ngày áp suất thấp. (d) Không.
:::

::: solution exr:bol-trip
(a) Theo @eq:bol-isothermal, $\ln(p_1/p_2) = (z_2 - z_1)/H$. Vậy $H = \qty{1500}{m}/\ln(100{,}54/83{,}85) = \qty{1500}{m}/0{,}18153 = \qty{8263}{m}$.

(b) $H = \qty{1500}{m}/\ln(101{,}325/84{,}56) = \qty{8293}{m}$. Độ cao thang $\qty{8435}{m}$ đúng cho không khí ở $\qty{288.15}{K}$. Trong khí quyển chuẩn, lớp này lạnh đi $\qty{6.5}{K}$ mỗi kilômét, nên nhiệt độ trung bình của nó là $\qty{283.3}{K}$. Độ cao thang của không khí lạnh hơn này là $\qty{8435}{m} \times 283{,}3/288{,}15 = \qty{8293}{m}$.

(c) Chia mỗi số đọc cho áp suất chuẩn được 0,991 đến 0,993. Vậy ở mọi độ cao, các số đọc thấp hơn khoảng 0,8 phần trăm. Cả cột không khí nặng hơi ít hơn mức trung bình. Hôm đó áp suất ở bờ biển vào khoảng $\qty{100.5}{kPa}$, một ngày áp suất thấp. Độ cao thang của (a) và (b) gần nhau. Khi áp suất giảm cùng một phần ở mọi độ cao, tỉ số của hai số đọc vẫn giữ nguyên.

(d) Không. Trong khí quyển chuẩn, $\qty{83.85}{kPa}$ là áp suất ở $\qty{1569}{m}$, cao hơn độ cao thật khoảng $\qty{70}{m}$. Thời tiết làm áp suất thay đổi nhiều hơn nhiễu của điện thoại. Điện thoại có thể cho độ thay đổi độ cao trong một thời gian ngắn. Nó cũng có thể cho độ cao, nếu nó biết áp suất ở bờ biển hôm đó.
:::

::: answer exr:bol-meter
(a) $\qty{5.54e5}{J}$ và $\qty{0.229}{kg}$. (b) $\qty{2420}{kJ/kg}$, cao hơn $\qty{2256}{kJ/kg}$ 7,3 phần trăm. (c) $\qty{126}{W}$. (d) Xem lời giải.
:::

::: solution exr:bol-meter
(a) $E = \qty{0.154}{kW.h} \times \qty{3.6e6}{J/(kW.h)} = \qty{5.544e5}{J}$, và khối lượng nước đã sôi bay đi là $\qty{1.712}{kg} - \qty{1.483}{kg} = \qty{0.229}{kg}$.

(b) $L_\mathrm{v} = \qty{5.544e5}{J}/\qty{0.229}{kg} = \qty{2.42e6}{J/kg}$, tức $\qty{2420}{kJ/kg}$. Giá trị này cao hơn $\qty{2256}{kJ/kg}$ 7,3 phần trăm.

(c) Hơi nước lấy $\qty{0.229}{kg} \times \qty{2256}{kJ/kg} = \qty{516.6}{kJ}$. Phần còn lại, $\qty{37.8}{kJ}$ trong $\qty{300}{s}$, là phần mất cho căn phòng với công suất $\qty{126}{W}$.

(d) Khi nước sôi, nhiệt độ của nó không đổi, nên năng lượng không làm nước nóng thêm. Phần năng lượng không bị mất ra ngoài đi vào hơi nước. Nước nóng mà chưa sôi vẫn cần năng lượng để nóng lên, và chỉ một ít năng lượng rời đi theo hơi.
:::

::: answer exr:bol-iced-tea
(a) $\qty{0.088}{kg}$, tức $\qty{88}{g}$. (b) $\qty{1.5}{kg}$. (c) Xem lời giải.
:::

::: solution exr:bol-iced-tea
(a) Trà tỏa ra $\qty{0.30}{kg} \times \qty{4184}{J/(kg K)} \times \qty{25}{K} = \qty{31.4}{kJ}$. Mỗi kilôgam nước đá cần $\qty{334}{kJ}$ để nóng chảy và $\qty{4184}{J/(kg K)} \times \qty{5}{K} = \qty{20.9}{kJ}$ để nóng lên $\qty{5}{°C}$, tổng cộng $\qty{354.9}{kJ}$. Khối lượng nước đá là $\qty{31.4}{kJ}/(\qty{354.9}{kJ/kg}) = \qty{0.088}{kg}$.

(b) Nước ở $\qty{0}{°C}$ chỉ cần $\qty{20.9}{kJ/kg}$ để lên $\qty{5}{°C}$. Khối lượng là $\qty{31.4}{kJ}/(\qty{20.9}{kJ/kg}) = \qty{1.5}{kg}$, gấp năm lần lượng trà.

(c) Nóng chảy cần năng lượng gấp 16 lần việc làm nóng nước đã tan thêm $\qty{5}{K}$. Một khối lượng nhỏ nước đá lấy một lượng nhiệt lớn từ trà, và nó vẫn ở $\qty{0}{°C}$ trong lúc đó.
:::

::: answer exr:bol-sweat
(a) $\qty{672}{W}$. (b) $\qty{403}{W}$. (c) Xem lời giải.
:::

::: solution exr:bol-sweat
(a) $P = \qty{1.0}{kg} \times \qty{2420}{kJ/kg}/\qty{3600}{s} = \qty{672}{W}$.

(b) Chỉ 60 phần trăm bay hơi, nên $P = 0{,}60 \times \qty{672}{W} = \qty{403}{W}$.

(c) Nhiệt hóa hơi đi theo các phân tử rời đi dưới dạng hơi. Một giọt rơi xuống chỉ mang theo một ít nhiệt, vì nó ấm gần bằng da. Nó chỉ làm mát cơ thể bằng phần nhiệt nhỏ đã làm nó ấm lên, không bằng nhiệt hóa hơi.
:::

::: answer exr:bol-puddle
(a) $\qty{2.0}{kg}$. (b) $\qty{4.9}{MJ}$. (c) $\qty{450}{W/m^2}$. (d) Xem lời giải.
:::

::: solution exr:bol-puddle
(a) Thể tích là $\qty{1.0}{m^2} \times \qty{0.0020}{m} = \qty{2.0e-3}{m^3}$, và khối lượng là $\qty{2.0}{kg}$.

(b) $Q = \qty{2.0}{kg} \times \qty{2430}{kJ/kg} = \qty{4860}{kJ}$, tức $\qty{4.9}{MJ}$.

(c) $P = \qty{4.86e6}{J}/(\qty{3.0}{h} \times \qty{3600}{s/h}) = \qty{450}{W}$ trên một mét vuông.

(d) Ánh nắng chiếu lên vũng nước và lên mặt đường bên dưới, và nhiệt từ không khí ấm và mặt đường ấm. Trong bóng râm, vũng nước sẽ khô lâu hơn.
:::

::: answer exr:bol-town
(a) $\qty{96.59}{°C}$. (b) Thấp hơn dữ liệu $\qty{0.06}{K}$. (c) $\qty{96.7}{°C}$.
:::

::: solution exr:bol-town
(a) Với $R/(L_\mathrm{v}M) = \qty{8.314}{J/(mol K)}/(\qty{2.256e6}{J/kg} \times \qty{0.018015}{kg/mol}) = \qty{2.0457e-4}{K^{-1}}$ và $\ln(89{,}88/101{,}325) = -0{,}11986$, @eq:bol-cc-boiling cho
$$ \frac{1}{T_\mathrm{b}} = \qty{2.68010e-3}{K^{-1}} + \qty{2.0457e-4}{K^{-1}} \times 0.11986 = \qty{2.70462e-3}{K^{-1}} , $$
nên $T_\mathrm{b} = \qty{369.74}{K} = \qty{96.59}{°C}$.

(b) $\qty{96.65}{°C} - \qty{96.59}{°C} = \qty{0.06}{K}$. Độ lệch nhỏ hơn trên Phan Xi Păng, vì $L_\mathrm{v}$ thay đổi ít hơn trên một bước nhiệt độ nhỏ hơn.

(c) $\qty{99.97}{°C} - \qty{3.3}{K} = \qty{96.7}{°C}$. Quy tắc này gần với cả hai giá trị.
:::

::: answer exr:bol-slope
(a) Xem lời giải. (b) $\qty{0.281}{K/kPa}$. (c) $\qty{0.276}{K/kPa}$; xem lời giải.
:::

::: solution exr:bol-slope
(a) Dọc theo đường cong, @eq:bol-cc-slope cho $\mathrm{d}p_\mathrm{s}/\mathrm{d}T = L_\mathrm{v}Mp_\mathrm{s}/(RT^2)$. Nhiệt độ sôi đi theo đường cong, nên với một bước nhỏ, $\Delta p \approx (L_\mathrm{v}Mp_1/(RT_1^2))\,\Delta T_\mathrm{b}$. Giải ra $\Delta T_\mathrm{b}$: $\Delta T_\mathrm{b} = RT_1^2\,\Delta p/(L_\mathrm{v}Mp_1)$.

(b) $\dfrac{RT_1^2}{L_\mathrm{v}Mp_1} = \dfrac{\qty{8.314}{J/(mol K)} \times (\qty{373.12}{K})^2}{\qty{2.256e6}{J/kg} \times \qty{0.018015}{kg/mol} \times \qty{1.01325e5}{Pa}} = \qty{2.81e-4}{K/Pa} = \qty{0.281}{K/kPa}$.

(c) $1/(\qty{3.62}{kPa/K}) = \qty{0.276}{K/kPa}$. Phương trình cho độ dốc của đường cong nhỏ hơn khoảng 2 phần trăm. Nguyên nhân chính là hơi thật đặc hơn khí lí tưởng 1,6 phần trăm. Vì thế nó cho độ thay đổi của nhiệt độ sôi lớn hơn một chút.
:::

::: answer exr:bol-tiny-bubble
(a) $\qty{1.16}{µm}$. (b) Nước phải nóng hơn $\qty{120.6}{°C}$. (c) Xem lời giải.
:::

::: solution exr:bol-tiny-bubble
(a) $r = 2\gamma/p = 2 \times \qty{0.0589}{N/m}/\qty{101325}{Pa} = \qty{1.16e-6}{m}$, tức $\qty{1.16}{µm}$.

(b) Hơi trong bọt phải đẩy với một atmôtphe cho không khí và thêm một atmôtphe cho mặt ngoài. Theo @eq:bol-boiling, $p_\mathrm{s}$ chỉ đạt $\qty{202.65}{kPa}$ ở $\qty{120.63}{°C}$. Vậy nước phải được đun tới khoảng $\qty{120.6}{°C}$ thì một bọt nhỏ như thế mới lớn lên được.

(c) Các vết xước giữ những túi khí lớn hơn một micrômét nhiều. Với chúng, $2\gamma/r$ nhỏ, và hơi có thể đẩy chúng nở ra ở nhiệt độ gần $\qty{100}{°C}$.
:::

::: answer exr:bol-everest-tea
(a) $\qty{71.8}{°C}$. (b) $\qty{328}{kJ}$. (c) $\qty{437}{s}$, khoảng $\qty{7.3}{min}$. (d) Xem lời giải.
:::

::: solution exr:bol-everest-tea
(a) @sec:bol-boiling-point cho nhiệt độ sôi $\qty{71.8}{°C}$ ở $\qty{33.7}{kPa}$.

(b) Làm nóng tuyết lên $\qty{0}{°C}$ cần $\qty{0.50}{kg} \times \qty{2100}{J/(kg K)} \times \qty{10}{K} = \qty{10.5}{kJ}$. Làm nó nóng chảy cần $\qty{0.50}{kg} \times \qty{334}{kJ/kg} = \qty{167}{kJ}$. Làm nước nóng lên $\qty{71.8}{°C}$ cần $\qty{0.50}{kg} \times \qty{4184}{J/(kg K)} \times \qty{71.8}{K} = \qty{150.2}{kJ}$. Tổng là $\qty{327.7}{kJ}$, tức $\qty{328}{kJ}$.

(c) Một nửa của $\qty{1.5}{kW}$ là $\qty{750}{W}$, nên $t = \qty{327.7}{kJ}/\qty{0.750}{kW} = \qty{437}{s}$, khoảng $\qty{7.3}{min}$.

(d) Vị trà thoát ra khỏi lá nhanh hơn trong nước nóng hơn. Ở $\qty{71.8}{°C}$, vị trà ra chậm, nên trà pha trong cùng thời gian sẽ nhạt.
:::
