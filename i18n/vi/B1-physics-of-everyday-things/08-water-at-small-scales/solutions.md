---
title: Lời giải
source: content/B1-physics-of-everyday-things/08-water-at-small-scales/solutions.md
source_hash: "4e107f11"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:srf-ready
1. $W = mg = \qty{4.0e-4}{kg} \times \qty{9.81}{m/s^2} = \qty{3.92e-3}{N}$, hay $\qty{3.92}{mN}$.
2. $W = F d = \qty{2.0e-3}{N} \times \qty{0.030}{m} = \qty{6.0e-5}{J}$.
3. $\Delta p = \rho g d = \qty{998.2}{kg/m^3} \times \qty{9.81}{m/s^2} \times \qty{0.030}{m} = \qty{294}{Pa}$.
4. $A = 4\pi R^2 = \qty{1.26e-5}{m^2}$, hay $\qty{12.6}{mm^2}$, và $V = 4\pi R^3/3 = \qty{4.19e-9}{m^3}$, hay $\qty{4.19}{mm^3}$.
5. Diện tích tăng 4 lần và thể tích tăng 8 lần.
:::

::: answer chk:srf-surface-tension
1. Theo @eq:srf-wire, $F = 2\gamma\ell = 2 \times \qty{0.0370}{N/m} \times \qty{0.080}{m} = \qty{5.92e-3}{N}$, hay $\qty{5.92}{mN}$.
2. $W = F\,\Delta x = \qty{5.92e-3}{N} \times \qty{0.020}{m} = \qty{1.18e-4}{J}$. @eq:srf-energy cho cùng kết quả: mặt mới là $2 \times \qty{0.080}{m} \times \qty{0.020}{m} = \qty{3.2e-3}{m^2}$, và $\gamma\,\Delta A = \qty{1.18e-4}{J}$.
3. Gần $\qty{0.066}{N/m}$ hơn. Đường cong đi qua $\qty{0.0662}{N/m}$ ở $\qty{60}{°C}$.
:::

::: answer chk:srf-pressure-in-drops
1. Theo @eq:srf-laplace, $\Delta p = 2 \times \qty{0.0727}{N/m}/\qty{5.0e-4}{m} = \qty{291}{Pa}$.
2. Theo @eq:srf-bubble, bong bóng $\qty{2}{cm}$ có $\qty{7.4}{Pa}$ và bong bóng $\qty{5}{cm}$ có $\qty{2.96}{Pa}$. Không khí chảy từ bong bóng nhỏ sang bong bóng lớn, nên bong bóng $\qty{5}{cm}$ phồng lên.
3. Ngắn hơn. Nước nóng có sức căng mặt ngoài nhỏ hơn, và $\ell_\mathrm{c}$ tăng như $\sqrt{\gamma}$. Ở $\qty{100}{°C}$ thừa số là $\sqrt{0{,}0589/0{,}0727} = 0{,}900$, nên $\ell_\mathrm{c}$ ngắn hơn 10 phần trăm.
:::

::: answer chk:srf-capillary-rise
1. Theo @eq:srf-jurin, $h = 2 \times \qty{0.0727}{N/m}/(\qty{998.2}{kg/m^3} \times \qty{9.81}{m/s^2} \times \qty{1.0e-3}{m}) = \qty{0.0148}{m}$, hay $\qty{1.48}{cm}$.
2. Chiều cao đi như $1/r$, nên nó tăng gấp đôi, thành $\qty{6.0}{cm}$.
3. Không dâng cũng không hạ. Nước gặp bạc dưới góc $\qty{90}{°}$, nên $\cos\theta_\mathrm{c} = 0$ và $h = 0$. Mặt nước gặp thành ống nằm ngang và không kéo lên cũng không kéo xuống.
:::

## Bài tập

::: answer exr:srf-ring
(a) $\qty{18.3}{mN}$. (b) $\qty{47.7}{mN}$.
:::

::: solution exr:srf-ring
(a) Màng bám dọc theo hai đường tròn, phía trong và phía ngoài của sợi dây, mỗi đường dài $2\pi R$. Trên mỗi mét nó kéo với $\gamma$, nên lực kéo lớn nhất là
$$ F = 2 \times 2\pi R\,\gamma = 4\pi \times \qty{0.020}{m} \times \qty{0.0727}{N/m} = \qty{0.0183}{N} = \qty{18.3}{mN} . $$

(b) Trọng lượng của vòng là $\qty{3.0e-3}{kg} \times \qty{9.81}{m/s^2} = \qty{29.4}{mN}$. Cân giữ cả hai, nên nó chỉ $\qty{29.4}{mN} + \qty{18.3}{mN} = \qty{47.7}{mN}$. Một vòng kiểu này đo $\gamma$ từ hiệu của hai số chỉ.
:::

::: answer exr:srf-needle
(a) $\qty{1.55}{mN}$. (b) $\qty{5.82}{mN}$. (c) $\qty{1.55}{mm}$.
:::

::: solution exr:srf-needle
(a) Thể tích là $\pi (\qty{0.40e-3}{m})^2 \times \qty{0.040}{m} = \qty{2.01e-8}{m^3}$, nên khối lượng là $\qty{2.01e-8}{m^3} \times \qty{7850}{kg/m^3} = \qty{1.58e-4}{kg}$ và trọng lượng là $\qty{1.55e-3}{N}$, hay $\qty{1.55}{mN}$.

(b) Hai cạnh dài $L$ cho $2\gamma L = 2 \times \qty{0.0727}{N/m} \times \qty{0.040}{m} = \qty{5.82e-3}{N}$, hay $\qty{5.82}{mN}$. Lực này lớn hơn ba lần trọng lượng, nên cây kim có thể nổi.

(c) Trọng lượng của một cây kim dày $d$ là $(\pi d^2/4)\,L\rho_\mathrm{s} g$, và lực kéo lớn nhất là $2\gamma L$. Chúng bằng nhau khi
$$ d = \sqrt{\frac{8\gamma}{\pi\rho_\mathrm{s} g}} = \sqrt{\frac{8 \times \qty{0.0727}{N/m}}{\pi \times \qty{7850}{kg/m^3} \times \qty{9.81}{m/s^2}}} = \qty{1.55e-3}{m} = \qty{1.55}{mm} . $$
Cả trọng lượng và lực kéo đều tăng tỉ lệ với $L$, nên $L$ triệt tiêu. Giới hạn này rộng rãi. Mặt nước chỉ kéo thẳng lên khi nước dưới cây kim bị ấn xuống thật sâu, và một cây kim thật thường chìm trước lúc đó.
:::

::: answer exr:srf-bubble-energy
(a) $\qty{0.0628}{m^2}$. (b) $\qty{2.32}{mJ}$. (c) $\qty{23.6}{cm}$.
:::

::: solution exr:srf-bubble-energy
(a) Màng có hai mặt, nên $A = 2 \times 4\pi R^2 = 8\pi \times (\qty{0.050}{m})^2 = \qty{0.0628}{m^2}$.

(b) Theo @eq:srf-energy, $E = \gamma A = \qty{0.0370}{N/m} \times \qty{0.0628}{m^2} = \qty{2.32e-3}{J}$, hay $\qty{2.32}{mJ}$.

(c) $h = E/(mg) = \qty{2.32e-3}{J}/(\qty{1.0e-3}{kg} \times \qty{9.81}{m/s^2}) = \qty{0.236}{m}$, hay $\qty{23.6}{cm}$. Một bong bóng cỡ quả cam lớn chứa đủ năng lượng để nâng hai ba chiếc kẹp giấy lên khoảng một gang tay.
:::

::: answer exr:srf-temperature
(a) Ở $\qty{20}{°C}$: $\qty{0.0727}{N/m}$ và $\qty{998.2}{kg/m^3}$; ở $\qty{60}{°C}$: $\qty{0.0662}{N/m}$ và $\qty{983.2}{kg/m^3}$. (b) $\qty{2.72}{mm}$ và $\qty{2.62}{mm}$. (c) Thấp hơn 7,55 phần trăm.
:::

::: solution exr:srf-temperature
(a) Tệp trích có các hàng ở $\qty{19.953}{°C}$ và $\qty{20.576}{°C}$. Giữa hai hàng ấy $\gamma$ đi từ $\qty{0.072743}{N/m}$ tới $\qty{0.072649}{N/m}$, nên ở $\qty{20}{°C}$ nó là $\qty{0.0727}{N/m}$, và khối lượng riêng là $\qty{998.2}{kg/m^3}$. Các hàng ở $\qty{59.840}{°C}$ và $\qty{60.463}{°C}$ cho $\qty{0.0662}{N/m}$ và $\qty{983.2}{kg/m^3}$ ở $\qty{60}{°C}$.

(b) Theo @eq:srf-capillary-length,
$$ \ell_\mathrm{c} = \sqrt{\frac{\qty{0.0727}{N/m}}{\qty{998.2}{kg/m^3} \times \qty{9.81}{m/s^2}}} = \qty{2.72}{mm} , \qquad \ell_\mathrm{c} = \sqrt{\frac{\qty{0.0662}{N/m}}{\qty{983.2}{kg/m^3} \times \qty{9.81}{m/s^2}}} = \qty{2.62}{mm} . $$

(c) Theo @eq:srf-jurin, $h$ đi như $\gamma/\rho$ khi ống và $\theta_\mathrm{c}$ giữ nguyên. Tỉ số là
$$ \frac{h_{60}}{h_{20}} = \frac{0.0662/983.2}{0.0727/998.2} = 0.9245 , $$
nên chiều cao dâng ở $\qty{60}{°C}$ thấp hơn 7,55 phần trăm. Trong ống $\qty{0.50}{mm}$, nước đứng cao $\qty{2.97}{cm}$ ở $\qty{20}{°C}$ và cao $\qty{2.75}{cm}$ ở $\qty{60}{°C}$.
:::

::: answer exr:srf-fog
(a) $\qty{14.5}{kPa}$ và $\qty{145}{Pa}$. (b) 0,143.
:::

::: solution exr:srf-fog
(a) Theo @eq:srf-laplace, giọt sương mù có $\Delta p = 2 \times \qty{0.0727}{N/m}/\qty{1.0e-5}{m} = \qty{1.45e4}{Pa}$, hay $\qty{14.5}{kPa}$. Hạt mưa lớn hơn một trăm lần, nên độ chênh của nó nhỏ hơn một trăm lần, $\qty{145}{Pa}$.

(b) $\qty{14.5}{kPa}/\qty{101.325}{kPa} = 0{,}143$, khoảng một phần bảy áp suất không khí.
:::

::: answer exr:srf-bubble-pair
(a) $\qty{14.8}{Pa}$ và $\qty{4.93}{Pa}$. (b) Từ bong bóng nhỏ sang bong bóng lớn. (c) Khi bong bóng nhỏ đã thành một chỏm cong như bong bóng lớn.
:::

::: solution exr:srf-bubble-pair
(a) Theo @eq:srf-bubble, bong bóng nhỏ có $4 \times \qty{0.0370}{N/m}/\qty{0.010}{m} = \qty{14.8}{Pa}$ và bong bóng lớn có $4 \times \qty{0.0370}{N/m}/\qty{0.030}{m} = \qty{4.93}{Pa}$.

(b) Không khí chảy từ áp suất cao hơn trong bong bóng nhỏ sang bong bóng lớn. Khi bong bóng nhỏ mất không khí, bán kính của nó giảm và độ chênh $4\gamma/R$ của nó tăng. Bong bóng lớn phồng thêm, và độ chênh của nó giảm. Vậy hiệu giữa hai độ chênh tăng lên, và dòng chảy nhanh dần.

(c) Bong bóng nhỏ co lại cho tới khi nó là một chỏm ở đầu ống, dẹt hơn nửa hình cầu. Khi chỏm cong với cùng bán kính như bong bóng lớn, hai độ chênh bằng nhau, và dòng chảy dừng.
:::

::: answer exr:srf-capillary-lengths
(a) $\qty{2.26}{mm}$. (b) $\qty{6.71}{mm}$. (c) Nó tăng không giới hạn, và giọt cỡ nào cũng tròn.
:::

::: solution exr:srf-capillary-lengths
(a) Theo @eq:srf-capillary-length, $\ell_\mathrm{c} = \sqrt{\qty{0.0631}{N/m}/(\qty{1260}{kg/m^3} \times \qty{9.81}{m/s^2})} = \qty{2.26e-3}{m}$, hay $\qty{2.26}{mm}$.

(b) $\ell_\mathrm{c} = \sqrt{\qty{0.0727}{N/m}/(\qty{998.2}{kg/m^3} \times \qty{1.62}{m/s^2})} = \qty{6.71e-3}{m}$, hay $\qty{6.71}{mm}$.

(c) Trên quỹ đạo mọi vật cùng rơi, nên nước không có trọng lượng đối với trạm, và $g$ trong @eq:srf-capillary-length coi như bằng không. Khi đó $\ell_\mathrm{c}$ không có giới hạn, mặt ngoài thắng ở mọi kích thước, và một giọt trôi lơ lửng cỡ nào cũng tự co lại thành một quả cầu.
:::

::: hint exr:srf-laplace-energy
Thể tích của một hình cầu là $4\pi R^3/3$ và diện tích của nó là $4\pi R^2$. Hãy tìm độ thay đổi của mỗi đại lượng khi $R$ tăng thêm $\mathrm{d}R$. Một màng xà phòng có hai mặt, và thứ mà cái bơm đẩy vào là không khí bên trong.
:::

::: answer exr:srf-laplace-energy
(a) $4\pi R^2\,\Delta p\,\mathrm{d}R$. (b) $8\pi R\,\gamma\,\mathrm{d}R$. (c) $\Delta p = 2\gamma/R$. (d) $\Delta p = 4\gamma/R$.
:::

::: solution exr:srf-laplace-energy
(a) Thể tích tăng thêm $\mathrm{d}V = 4\pi R^2\,\mathrm{d}R$, nên công là $\Delta p\,\mathrm{d}V = 4\pi R^2\,\Delta p\,\mathrm{d}R$.

(b) Diện tích tăng thêm $\mathrm{d}A = 8\pi R\,\mathrm{d}R$, nên theo @eq:srf-energy mặt mới cần $\gamma\,\mathrm{d}A = 8\pi R\,\gamma\,\mathrm{d}R$.

(c) Công đi vào mặt mới: $4\pi R^2\,\Delta p\,\mathrm{d}R = 8\pi R\,\gamma\,\mathrm{d}R$. Chia cho $4\pi R^2\,\mathrm{d}R$, và $\Delta p = 2\gamma/R$, như trong @eq:srf-laplace.

(d) Một bong bóng có hai mặt với bán kính gần như bằng nhau, nên mặt mới là $2 \times 8\pi R\,\mathrm{d}R$. Các bước như trên cho $4\pi R^2\,\Delta p\,\mathrm{d}R = 16\pi R\,\gamma\,\mathrm{d}R$, và $\Delta p = 4\gamma/R$, chính là @eq:srf-bubble.
:::

::: answer exr:srf-hair-tube
(a) $\qty{14.8}{cm}$. (b) $\qty{7.56}{cm}$.
:::

::: solution exr:srf-hair-tube
(a) Theo @eq:srf-jurin, $h = 2 \times \qty{0.0727}{N/m}/(\qty{998.2}{kg/m^3} \times \qty{9.81}{m/s^2} \times \qty{1.0e-4}{m}) = \qty{0.148}{m}$, hay $\qty{14.8}{cm}$.

(b) $h = 2 \times \qty{0.0370}{N/m}/(\qty{998.2}{kg/m^3} \times \qty{9.81}{m/s^2} \times \qty{1.0e-4}{m}) = \qty{0.0756}{m}$, hay $\qty{7.56}{cm}$. Xà phòng làm lực kéo của mặt ngoài giảm một nửa, và chiều cao dâng giảm theo cùng thừa số.
:::

::: answer exr:srf-mercury
(a) Thấp hơn mức bên ngoài $\qty{8.68}{mm}$. (b) Thấp hơn mức ấy $\qty{5.34}{mm}$.
:::

::: solution exr:srf-mercury
(a) Nước gặp sáp dưới góc $\qty{107}{°}$, và $\cos\qty{107}{°} = -0{,}2924$. Theo @eq:srf-jurin,
$$ h = \frac{2 \times \qty{0.0727}{N/m} \times (-0.2924)}{\qty{998.2}{kg/m^3} \times \qty{9.81}{m/s^2} \times \qty{5.0e-4}{m}} = \qty{-8.68e-3}{m} , $$
nên nước bên trong đứng thấp hơn mức bên ngoài $\qty{8.68}{mm}$.

(b) $\cos\qty{140}{°} = -0{,}766$, và
$$ h = \frac{2 \times \qty{0.465}{N/m} \times (-0.766)}{\qty{13600}{kg/m^3} \times \qty{9.81}{m/s^2} \times \qty{1.0e-3}{m}} = \qty{-5.34e-3}{m} . $$
Thủy ngân đứng thấp hơn mức bên ngoài $\qty{5.34}{mm}$. Ống rộng khoảng một nửa $\ell_\mathrm{c} = \qty{1.87}{mm}$ của thủy ngân, nên giá trị này chỉ để tham khảo.

(c) Trong cả hai ống, chất lỏng không dính ướt thành, nên mặt khum phồng lên ở giữa và cong xuống ở thành.
:::

::: answer exr:srf-plates
(a) $\qty{7.42}{cm}$. (b) $\qty{8.91}{cm^2}$. (c) $\qty{2.97}{cm}$ và $\qty{1.48}{cm}$.
:::

::: solution exr:srf-plates
(a) Theo @eq:srf-plates, $h = 2 \times \qty{0.0727}{N/m}/(\qty{998.2}{kg/m^3} \times \qty{9.81}{m/s^2} \times \qty{2.0e-4}{m}) = \qty{0.0742}{m}$, hay $\qty{7.42}{cm}$.

(b) Theo @eq:srf-wedge,
$$ h x = \frac{2 \times \qty{0.0727}{N/m} \times \qty{0.12}{m}}{\qty{998.2}{kg/m^3} \times \qty{9.81}{m/s^2} \times \qty{2.0e-3}{m}} = \qty{8.91e-4}{m^2} = \qty{8.91}{cm^2} . $$

(c) $h = \qty{8.91}{cm^2}/\qty{3.0}{cm} = \qty{2.97}{cm}$ và $h = \qty{8.91}{cm^2}/\qty{6.0}{cm} = \qty{1.48}{cm}$. Khe ở hai chỗ ấy rộng $\qty{0.50}{mm}$ và $\qty{1.0}{mm}$, cả hai đều nhỏ hơn hẳn $\ell_\mathrm{c}$.
:::

::: answer exr:srf-tree
(a) $\qty{0.495}{µm}$. (b) $\qty{0.59}{m}$. (c) $\qty{294}{kPa}$.
:::

::: solution exr:srf-tree
(a) $r = 2\gamma/(\rho g h) = 2 \times \qty{0.0727}{N/m}/(\qty{998.2}{kg/m^3} \times \qty{9.81}{m/s^2} \times \qty{30}{m}) = \qty{4.95e-7}{m}$, hay $\qty{0.495}{µm}$.

(b) $h = 2 \times \qty{0.0727}{N/m}/(\qty{998.2}{kg/m^3} \times \qty{9.81}{m/s^2} \times \qty{2.5e-5}{m}) = \qty{0.59}{m}$, bằng một phần năm mươi chiều cao của cây.

(c) $\rho g h = \qty{998.2}{kg/m^3} \times \qty{9.81}{m/s^2} \times \qty{30}{m} = \qty{2.94e5}{Pa}$, hay $\qty{294}{kPa}$. Con số này gần gấp ba áp suất không khí. Nếu ở gốc là $\qty{101}{kPa}$, thì nước ở ngọn ở khoảng $\qty{-193}{kPa}$. Nó bị kéo, không phải bị đẩy.
:::

::: answer exr:srf-puddle
(a) $\qty{3.51}{mm}$. (b) $\qty{3.85}{mm}$. (c) $\qty{137}{mL}$.
:::

::: solution exr:srf-puddle
(a) $e = 2 \times \qty{1.87}{mm} \times \sin\qty{70}{°} = \qty{3.51}{mm}$.

(b) $e = 2 \times \qty{2.72}{mm} \times \sin\qty{45}{°} = \qty{3.85}{mm}$.

(c) Diện tích là $\pi \times (\qty{0.10}{m})^2 = \qty{0.0314}{m^2}$, nên thể tích là $\qty{0.0314}{m^2} \times \qty{4.37e-3}{m} = \qty{1.37e-4}{m^3}$, hay $\qty{137}{mL}$. Cách tính này bỏ qua mép tròn của vũng, nơi chứa ít nước hơn một chút.
:::
