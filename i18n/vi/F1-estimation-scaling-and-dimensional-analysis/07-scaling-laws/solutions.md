---
title: "Lời giải"
source: content/F1-estimation-scaling-and-dimensional-analysis/07-scaling-laws/solutions.md
source_hash: "46b9dded"
translator: agent:f1
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:scl-ready
1. $10^{3/2} = 31.6$, $8^{2/3} = 4$ và $1000^{-1/3} = 0.1$.
2. $y$ tăng theo thừa số $5^{2} = 25$.
3. Số mũ là $\ln(96/12)/\ln(8/2) = \ln 8/\ln 4 = 1.5$.
:::

::: answer chk:scl-square-cube
1. Diện tích lớn hơn $5^{2} = 25$ lần, nên bức tượng cần $25 \times 0.20 = \qty{5.0}{L}$.
2. $(1.80/1.20)^{3} = 1.5^{3} = 3.375$.
3. Diện tích chia cho thể tích biến đổi theo $1/L$, nên nó giảm còn một nửa.
:::

::: answer chk:scl-strength
1. Tiết diện lớn hơn $2^{2} = 4$ lần, nên sợi dây giữ được $4 \times 20 = \qty{80}{kN}$.
2. Theo @eq:scl-stress-size, ứng suất trong chân của con ngựa lớn hơn 4 lần.
3. $h_\text{max} = 250 \times 10^{6}/(7850 \times 9.80665) = \qty{3.25e3}{m}$, tức là 3,25 km.
:::

::: answer chk:scl-heat
1. Con chuột chù. Tỉ số là $(20/5)^{1/3} = 4^{1/3} = 1.59$.
2. Thời gian tăng theo $L^{2}$: $6 \times 1.2^{2} = 6 \times 1.44 = \qty{8.64}{min}$.
3. Theo $L$. Đồng dẫn nhiệt tốt, và không khí đứng yên lấy nhiệt khỏi bề mặt một cách chậm chạp. Vì vậy bề mặt quyết định thời gian, và thời gian tăng theo thể tích chia cho diện tích.
:::

::: answer chk:scl-jumping
1. $h = 3.1^{2}/(2 \times 1.62) = \qty{2.97}{m}$.
2. Theo @eq:scl-push, lần đẩy của động vật dài hơn kéo dài gấp 5 lần.
3. Lực cản tăng theo $L^{2}$ và trọng lượng tăng theo $L^{3}$, nên ở cùng một tốc độ, lực cản chia cho trọng lượng tăng theo $1/L$. Con bọ chét ngắn hơn người khoảng 1000 lần.
:::

::: answer chk:scl-vibrations
1. Theo @eq:scl-string-size, $f = 110 \times 65/52 = \qty{137.5}{Hz}$.
2. Mọi độ dài lớn hơn 1,5 lần, nên theo @eq:scl-beam tần số thay đổi theo thừa số $1/1.5 = 0.667$.
3. Độ dày giữ nguyên, nên $f \propto L^{-2}$: $f = 80/1.25^{2} = \qty{51.2}{Hz}$.
:::

## Bài tập

::: answer exr:scl-flour
(b) $\qty{80}{m^2}$. (c) $\qty{0.046}{m^2}$, nhỏ hơn khoảng $1.7 \times 10^{3}$ lần. (d) Lửa cháy ở bề mặt.
:::

::: solution exr:scl-flour
(a) Một quả cầu có diện tích $\pi d^{2}$ và khối lượng $\rho\pi d^{3}/6$. Vì vậy $N = 6M/(\rho\pi d^{3})$, và tổng diện tích là $N\pi d^{2} = 6M/(\rho d)$.

(b) $6 \times 1.0/(1500 \times 50 \times 10^{-6}) = \qty{80}{m^2}$.

(c) Khối lập phương có thể tích $1.0/1500 = \qty{6.67e-4}{m^3}$ và cạnh $\qty{0.0874}{m}$. Diện tích của nó là $6 \times 0.0874^{2} = \qty{0.046}{m^2}$. Các hạt có diện tích lớn hơn $80/0.046 = 1.7 \times 10^{3}$ lần, bằng cạnh của khối lập phương chia cho đường kính của một hạt.

(d) Lửa cháy ở nơi nhiên liệu gặp ôxi của không khí, tức là ở bề mặt. Trong một đám mây bụi, mỗi hạt có không khí bao quanh, và diện tích lớn cháy cùng một lúc.
:::

::: answer exr:scl-bone-shape
(b) 4 lần. (c) Chúng thay đổi tư thế.
:::

::: solution exr:scl-bone-shape
(a) Cùng ứng suất đòi hỏi $d^{2} \propto M \propto L^{3}$, nên $d \propto L^{3/2}$, như trong @eq:scl-bone. Chiều dài tăng theo $L$, nên $d/L \propto L^{1/2}$.

(b) $16^{1/2} = 4$.

(c) Các loài thú lớn đứng và chạy với chân thẳng hơn. Lực của mặt đất đi qua gần các khớp hơn, và xương mang lực nhỏ hơn so với cùng trọng lượng đó trên chân co [@biewener1989].
:::

::: answer exr:scl-column
(a) 1,07 km. (b) Ví dụ, một hệ số an toàn, sự uốn cong trong gió, và vữa yếu hơn.
:::

::: solution exr:scl-column
(a) Theo @eq:scl-column, $h_\text{max} = 20 \times 10^{6}/(1900 \times 9.80665) = \qty{1.07e3}{m}$.

(b) Người xây dựng giữ ứng suất thấp hơn nhiều so với độ bền, với một hệ số an toàn. Một tháp cao và mảnh bị uốn cong trong gió và có thể đổ sang một bên trước khi chân của nó bị nghiền vỡ. Vữa thường yếu hơn gạch, và nền đất dưới tháp cũng phải mang tải.
:::

::: answer exr:scl-women-records
(a) 0,499. (c) 294 kg với số mũ của (a), 298 kg với $\frac{2}{3}$, 306 kg từ đường khớp.
:::

::: solution exr:scl-women-records
(a) Các kỉ lục là 221 kg và 284 kg. Số mũ là $\ln(284/221)/\ln(81/49) = 0.2508/0.5026 = 0.499$.

(b) Nó thấp hơn đường khớp, $0.588 \pm 0.050$, 1,8 độ bất định chuẩn, và thấp hơn $\frac{2}{3}$ nhiều hơn nữa. Hai điểm cho một đường thẳng và không cho độ bất định, nên đường khớp của cả tám hạng cân là giá trị tốt hơn.

(c) $284 \times (87/81)^{0.499} = \qty{294}{kg}$ và $284 \times (87/81)^{2/3} = \qty{298}{kg}$. Đường khớp tại 87 kg cho \qty{306}{kg}. Mức 294 kg gần nhất với số mũ của hai hạng cân ở gần, vì các kỉ lục tăng chậm ở khối lượng lớn.
:::

::: answer exr:scl-per-kg
(a) 5,35 và 3,99. (b) 0,747. (c) Định luật dự đoán 0,796.
:::

::: solution exr:scl-per-kg
(a) $294/55 = 5.35$ và $435/109 = 3.99$.

(b) $(435/109)/(294/55) = 0.747$.

(c) Tổng cử tăng theo $M^{2/3}$, nên tổng cử cho mỗi kilôgam tăng theo $M^{-1/3}$: $(109/55)^{-1/3} = 0.796$. Các kỉ lục giảm nhanh hơn, phù hợp với số mũ khớp được của nam, nhỏ hơn $\frac{2}{3}$.
:::

::: answer exr:scl-centrifuge
(a) $50g$. (b) 106 vòng trên phút. (c) 559 kPa ở cả hai.
:::

::: solution exr:scl-centrifuge
(a) Ứng suất do trọng lượng là $\rho g h$. Mô hình có chiều cao $h/50$, nên nó cần gia tốc $50g = \qty{490}{m/s^2}$.

(b) $\omega^{2} r = 50g$ cho $\omega = \sqrt{50 \times 9.80665/4.0} = \qty{11.1}{rad/s}$. Đó là $11.1 \times 60/(2\pi) = 106$ vòng trên phút.

(c) Con đập: $1900 \times 9.80665 \times 30 = \qty{559}{kPa}$. Mô hình: $1900 \times 50 \times 9.80665 \times 0.60 = \qty{559}{kPa}$.
:::

::: answer exr:scl-baby
(a) 2,71. (b) Đầu của một em bé lớn so với cơ thể của nó. (c) Đầu là một phần lớn của bề mặt của em bé.
:::

::: solution exr:scl-baby
(a) Theo @eq:scl-heat-per-kg, tỉ số là $(70/3.5)^{1/3} = 20^{1/3} = 2.71$.

(b) Một em bé không phải là một bản sao nhỏ của một người lớn. Đầu của em bé là một phần lớn hơn của cơ thể, và lớp mỡ của em bé mỏng. Vì vậy em bé có nhiều diện tích cho mỗi kilôgam hơn một người lớn cùng hình dạng được thu nhỏ.

(c) Đầu là một phần lớn của diện tích của một em bé, và nhiệt thoát ra qua diện tích. Một cái mũ làm giảm sự mất nhiệt.
:::

::: answer exr:scl-ham
(a) 3,2 h. (b) 4,0 h. (c) Quy tắc cho mỗi kilôgam, lâu hơn 0,8 h. (d) Nhỏ hơn.
:::

::: solution exr:scl-ham
(a) Khối lượng lớn hơn 2 lần, nên $L$ lớn hơn $2^{1/3}$ lần. Theo @eq:scl-cooling, thời gian dài hơn $2^{2/3} = 1.59$ lần: $\qty{3.2}{h}$.

(b) $2.0 \times 2 = \qty{4.0}{h}$.

(c) Quy tắc cho mỗi kilôgam cho một thời gian dài quá $4.0 - 3.17 = \qty{0.83}{h}$, khoảng 50 phút.

(d) Trong một lò nướng, không khí truyền nhiệt cho bề mặt một cách chậm chạp, như trong @ex:scl-potato. Khi đó thời gian tăng chậm hơn $L^{2}$, nên tỉ số nhỏ hơn.
:::

::: answer exr:scl-takeoff
(a) 25 ms. (b) Nó ở đầu thấp của khoảng đo được. (c) 13 $g$.
:::

::: solution exr:scl-takeoff
(a) $t_\text{push} = 2 \times 0.040/3.2 = \qty{0.025}{s}$.

(b) Giá trị này ở đầu thấp của khoảng 25 ms đến 30 ms. Mô hình gia tốc không đổi là thô.

(c) $a = 3.2/0.025 = \qty{128}{m/s^2}$, tức là $128/9.80665 = 13$ lần $g$.
:::

::: answer exr:scl-drag-jump
(a) $\rho_\text{a} C_\mathrm{D} v^{2}/(2\rho g L)$. (b) 0,061 với con bọ chét và 0,0014 với người. (c) 0,55 mm.
:::

::: hint exr:scl-drag-jump
Trọng lượng của khối lập phương là $\rho L^{3} g$. Hãy chia lực cản cho nó, và dùng $L^{2}/L^{3} = 1/L$. Với (c), hãy cho tỉ số bằng 1 và giải tìm $L$.
:::

::: answer exr:scl-tuning-fork
73,4 mm.
:::

::: solution exr:scl-tuning-fork
Ở cùng một độ dày, $f \propto L^{-2}$, nên $L \propto f^{-1/2}$. Các nhánh phải dài $80 \times \sqrt{440/523.25} = \qty{73.4}{mm}$.
:::

::: answer exr:scl-bass
(a) 61,6 Hz. (b) 2,53. (c) 0,66 m.
:::

::: solution exr:scl-bass
(a) $196 \times 0.33/1.05 = \qty{61.6}{Hz}$.

(b) Theo @eq:scl-string, $f$ tăng theo $\sqrt{F_\mathrm{T}/\mu}$ ở cùng một $L$. Vì vậy $F_\mathrm{T}/\mu$ phải lớn hơn $(98/61.6)^{2} = 2.53$ lần.

(c) Theo @eq:scl-string-size, $L = 0.33 \times 196/98 = \qty{0.66}{m}$. Một cây đàn contrabass cỡ đó cho các dây trầm một chiều dài quá ngắn, nên người làm đàn dùng các dây thuộc loại khác.
:::

::: answer exr:scl-ruler-thickness
(a) $\qty{0.655}{m^2/s}$. (b) 0,80 mm. (c) 27,5 Hz với $\delta$ và 29,1 Hz không có nó.
:::

::: solution exr:scl-ruler-thickness
(a) Hệ số góc là $1/\sqrt{C}$, nên $C = 1/1.236^{2} = \qty{0.655}{m^2/s}$.

(b) Theo @eq:scl-beam, $C = 0.162\,t\sqrt{E/\rho}$. Với $\sqrt{E/\rho} = \qty{5032}{m/s}$, $t = 0.655/(0.162 \times 5032) = \qty{8.0e-4}{m}$, tức là 0,80 mm. Đây là độ dày của cây thước của @ex:scl-ruler-half.

(c) Với $\delta$: $f = 0.655/(0.150 + 0.0043)^{2} = \qty{27.5}{Hz}$. Không có nó: $f = 0.655/0.150^{2} = \qty{29.1}{Hz}$. Chiều dài thêm vào ít quan trọng hơn ở một chiều dài tự do lớn.
:::

::: answer exr:scl-legs-program
(a) Khoảng $\lambda = 33$: chiều cao khoảng 58 m và khối lượng khoảng $\qty{2.5e6}{kg}$. (b) Khoảng $\lambda = 1.1 \times 10^{3}$. (c) $\lambda = 33.0$ và $\lambda = 33.0^{2} = 1090$. (d) Chương trình có hệ số an toàn 33 ở $\lambda = 1$. Sự uốn và các cơ làm ứng suất cực đại thật khi chạy lớn hơn 8 đến 17 lần.
:::

::: hint exr:scl-legs-program
Ứng suất khi chạy là $\sigma = 3Mg/A$. Với hệ số $\lambda$, $M$ tăng theo $\lambda^{3}$. Trong (a), $A$ tăng theo $\lambda^{2}$, nên $\sigma$ tăng theo $\lambda$. Trong (b), $A$ tăng theo $\lambda^{5/2}$, nên $\sigma$ tăng theo $\lambda^{1/2}$. Hãy dừng vòng lặp ở $\lambda$ đầu tiên có $\sigma$ lớn hơn 170 MPa.
:::
