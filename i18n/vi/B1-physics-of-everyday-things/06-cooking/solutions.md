---
title: Lời giải
source: content/B1-physics-of-everyday-things/06-cooking/solutions.md
source_hash: "f75a0f2b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cok-ready
1. $q = k\,\Delta T/d = \qty{0.80}{W/(m K)} \times \qty{10}{K}/\qty{0.20}{m} = \qty{40}{W/m^2}$.
2. $e^{-t/\tau} = 0{,}1$ cho $t = \tau\ln 10 = 2{,}30\,\tau$.
3. $\ln 8 = 2{,}079$ và $e^{-2} = 0{,}1353$.
4. $E = \qty{2000}{W} \times \qty{90}{s} = \qty{1.8e5}{J} = \qty{180}{kJ}$.
5. $R = \bigl(3 \times \qty{0.060}{kg}/(4\pi \times \qty{1000}{kg/m^3})\bigr)^{1/3} = \qty{0.0243}{m} = \qty{2.43}{cm}$.
:::

::: answer chk:cok-heat-flow
1. Theo @eq:cok-flux, $T_1 - T_2 = qd/k = \qty{5.0e4}{W/m^2} \times \qty{0.0020}{m}/\qty{401}{W/(m K)} = \qty{0.25}{K}$.
2. Không khí dẫn nhiệt kém hơn nước 23 lần. Lớp vỏ đầy không khí có $k$ nhỏ. Với cùng hiệu nhiệt độ, nó chỉ cho một mật độ dòng nhiệt nhỏ đi qua, và phần bên trong nóng lên chậm.
3. $c_p = 0{,}79 \times \qty{4184}{J/(kg K)} + 0{,}21 \times \qty{1700}{J/(kg K)} = \qty{3660}{J/(kg K)}$.
:::

::: answer chk:cok-diffusion
1. $\unit{W/(m K)}$ chia cho $\unit{kg/m^3} \times \unit{J/(kg K)} = \unit{J/(m^3 K)}$ cho $\unit{W\,m^2/J}$, và $\unit{W/J} = \unit{1/s}$, nên đơn vị là $\unit{m^2/s}$.
2. Bề dày bằng một nửa thì cần một phần tư thời gian: $\qty{5}{min}$.
3. $(9/6)^{2/3} = 1{,}31$, nên lâu hơn 31 phần trăm.
:::

::: answer chk:cok-egg
1. $\tau \propto R^2 \propto m^{2/3}$, nên $\tau = \qty{398}{s} \times 0{,}5^{2/3} = \qty{251}{s}$.
2. $t = \qty{398.4}{s} \times \ln(2 \times 96/30) = \qty{398.4}{s} \times 1{,}856 = \qty{740}{s}$, khoảng $\qty{12.3}{min}$. Thời gian này lớn hơn $\tau$, nên số hạng đầu là đủ.
3. Nhiệt độ ban đầu chỉ có mặt trong @eq:cok-egg-time qua hàm lôgarit. Từ $\qty{4}{°C}$ lên $\qty{20}{°C}$, lôgarit giảm $\ln(96/80) = 0{,}18$, nên tiết kiệm khoảng $0{,}18\,\tau = \qty{73}{s}$ với mọi nhiệt độ cần đạt. Cùng khoản tiết kiệm ấy là một phần lớn hơn của thời gian ngắn.
:::

## Bài tập

::: answer exr:cok-glass-dish
(a) Thủy tinh $\qty{4200}{W/m^2}$, thép $\qty{2.2e5}{W/m^2}$. (b) $\qty{0.28}{K}$. (c) Gấp 53 lần.
:::

::: solution exr:cok-glass-dish
(a) Theo @eq:cok-flux, $q = \qty{1.4}{W/(m K)} \times \qty{15}{K}/\qty{0.0050}{m} = \qty{4200}{W/m^2}$ với thủy tinh, và $q = \qty{14.9}{W/(m K)} \times \qty{15}{K}/\qty{0.0010}{m} = \qty{2.2e5}{W/m^2}$ với thép.

(b) $\Delta T = qd/k = \qty{4200}{W/m^2} \times \qty{0.0010}{m}/\qty{14.9}{W/(m K)} = \qty{0.28}{K}$.

(c) Mật độ dòng nhiệt tỉ lệ với $k/d$. Tỉ số là $(14{,}9/0{,}0010)/(1{,}4/0{,}0050) = 14900/280 = 53$.
:::

::: answer exr:cok-clad-pan
(a) Xem lời giải. (b) $\qty{13.9}{K}$, trong đó thép chiếm $\qty{12.8}{K}$. (c) Nó làm nhiệt lan sang ngang và san đều các điểm nóng.
:::

::: solution exr:cok-clad-pan
(a) Theo @eq:cok-flux, hiệu nhiệt độ giữa hai mặt mỗi lớp là $\Delta T_1 = qd_1/k_1$ và $\Delta T_2 = qd_2/k_2$. Hai hiệu cộng lại, nên hiệu nhiệt độ của cả đáy là $q\,(d_1/k_1 + d_2/k_2)$.

(b) $\Delta T_1 = \qty{6.37e4}{W/m^2} \times \qty{0.0040}{m}/\qty{237}{W/(m K)} = \qty{1.08}{K}$ và $\Delta T_2 = \qty{6.37e4}{W/m^2} \times \qty{0.0030}{m}/\qty{14.9}{W/(m K)} = \qty{12.8}{K}$. Tổng là $\qty{13.9}{K}$. Thép chiếm phần lớn, dù nó là lớp mỏng hơn.

(c) Ngọn lửa chỉ đốt nóng một vành tròn dưới chảo. Nhiệt trong lớp nhôm cũng truyền sang ngang. Nhờ $k$ lớn, nhiệt lan từ vành tròn ra toàn bộ đáy với hiệu nhiệt độ nhỏ. Khi đó thức ăn gặp một cái đáy nóng đều, không có vành nóng.
:::

::: answer exr:cok-kettle
(a) $\qty{5.02e5}{J}$. (b) $\qty{251}{s}$, khoảng $\qty{4.2}{min}$. (c) Vào chính cái ấm, vào không khí xung quanh và vào hơi nước.
:::

::: solution exr:cok-kettle
(a) Theo @eq:cok-heat, $Q = \qty{1.5}{kg} \times \qty{4184}{J/(kg K)} \times \qty{80}{K} = \qty{5.02e5}{J}$. Giá trị $c_p$ thay đổi ít hơn 1 phần trăm giữa $\qty{20}{°C}$ và $\qty{100}{°C}$.

(b) $t = Q/P = \qty{5.02e5}{J}/\qty{2000}{W} = \qty{251}{s}$.

(c) $\qty{25}{s}$ thêm vào cung cấp $\qty{50}{kJ}$. Năng lượng này làm nóng thân ấm và dây đun, thoát qua thành ấm ra không khí, và đi theo những luồng hơi nước đầu tiên.
:::

::: answer exr:cok-potato-chicken
(a) Khoai tây $\qty{3660}{J/(kg K)}$, ức gà $\qty{3510}{J/(kg K)}$. (b) $\qty{64.1}{kJ}$ và $\qty{61.5}{kJ}$. (c) Không; thời gian do sự khuếch tán quyết định.
:::

::: solution exr:cok-potato-chicken
(a) Theo @eq:cok-mix, $c_p = 0{,}79 \times 4184 + 0{,}21 \times 1700 = \qty{3660}{J/(kg K)}$ với khoai tây và $c_p = 0{,}73 \times 4184 + 0{,}27 \times 1700 = \qty{3510}{J/(kg K)}$ với ức gà.

(b) Theo @eq:cok-heat với $\Delta T = \qty{70}{K}$, $Q = \qty{0.25}{kg} \times \qty{3662}{J/(kg K)} \times \qty{70}{K} = \qty{64.1}{kJ}$ với khoai tây và $Q = \qty{0.25}{kg} \times \qty{3513}{J/(kg K)} \times \qty{70}{K} = \qty{61.5}{kJ}$ với ức gà.

(c) Tự năng lượng thì không quyết định. Lò cung cấp năng lượng cho mỗi món trong chưa tới một phút. Thời gian do tốc độ nhiệt đi từ bề mặt vào tâm quyết định. Tốc độ đó phụ thuộc vào kích thước và hệ số khuếch tán nhiệt (@sec:cok-diffusion).
:::

::: answer exr:cok-beef-d
(a) $\qty{1.22e-7}{m^2/s}$. (b) Nhỏ hơn của nước 15 phần trăm. (c) Thời gian tăng 1,14 lần, lên khoảng $\qty{14.6}{min}$.
:::

::: solution exr:cok-beef-d
(a) $D = \qty{0.45}{W/(m K)}/(\qty{1050}{kg/m^3} \times \qty{3500}{J/(kg K)}) = \qty{1.224e-7}{m^2/s}$.

(b) $1{,}224/1{,}43 = 0{,}86$, nên thịt bò có hệ số nhỏ hơn của nước ở $\qty{20}{°C}$ khoảng 15 phần trăm.

(c) Theo @eq:cok-slab-time, thời gian tỉ lệ với $1/D$. Thừa số là $1{,}4/1{,}224 = 1{,}144$, và $\qty{764}{s} \times 1{,}144 = \qty{874}{s}$, khoảng $\qty{14.6}{min}$.
:::

::: answer exr:cok-thin-steak
(a) $\qty{191}{s}$, khoảng $\qty{3.2}{min}$. (b) Một phần tư của $\qty{764}{s}$. (c) Có.
:::

::: solution exr:cok-thin-steak
(a) $L^2/(\pi^2 D) = (\qty{0.010}{m})^2/(\pi^2 \times \qty{1.4e-7}{m^2/s}) = \qty{72.4}{s}$, và lôgarit là $\ln(4 \times 11/\pi) = 2{,}640$, nên $t = \qty{191}{s}$.

(b) Bề dày bằng một nửa thì cần một phần tư thời gian: $\qty{764}{s}/4 = \qty{191}{s}$.

(c) Tâm đạt cùng giá trị $\theta_\mathrm{c} = 5/55 = 0{,}09$ như trong @ex:cok-steak, nhỏ hơn nhiều so với 0,9, nên số hạng đầu là đủ.
:::

::: answer exr:cok-frying
(a) $\qty{3.9}{mm}$. (b) $\qty{785}{s}$, khoảng $\qty{13}{min}$. (c) Xem lời giải.
:::

::: solution exr:cok-frying
(a) Một nửa bước nhảy nhiệt độ ở $x = 0{,}954\sqrt{Dt} = 0{,}954 \times \sqrt{\qty{1.4e-7}{m^2/s} \times \qty{120}{s}} = \qty{3.9}{mm}$.

(b) $t = (x/0{,}954)^2/D = (\qty{0.010}{m}/0{,}954)^2/\qty{1.4e-7}{m^2/s} = \qty{785}{s}$, khoảng $\qty{13}{min}$.

(c) Trong vài phút, nhiệt chỉ vào sâu được vài milimét. Lật miếng bít tết là làm nóng nó từ cả hai mặt, nên mỗi mặt chỉ cần đưa nhiệt vào tới nửa bề dày, và việc đó mất một phần tư thời gian. Bề mặt miếng bít tết trong chảo nóng sẽ vàng rồi cháy từ lâu trước khi nhiệt tới tâm của một miếng dày. Nhiệt dịu hơn từ mọi phía, như trong lò nướng, cho phần bên trong kịp nóng lên mà bên ngoài không bị cháy.
:::

::: answer exr:cok-turkey-predict
(a) $\qty{3.9}{h}$. (b) $\qty{2.2}{h}$. (c) Nó nằm ngoài khoảng của số liệu.
:::

::: solution exr:cok-turkey-predict
(a) $t = \qty{1.04}{h} \times 7{,}0^{0{,}68} = \qty{1.04}{h} \times 3{,}76 = \qty{3.9}{h}$.

(b) $t = \qty{1.04}{h} \times 3{,}0^{0{,}68} = \qty{1.04}{h} \times 2{,}11 = \qty{2.2}{h}$.

(c) Các hàng của bảng đi từ 8 pao, tức $\qty{3.6}{kg}$, tới 24 pao, tức $\qty{10.9}{kg}$. Khối lượng $\qty{7.0}{kg}$ nằm trong khoảng này, nên (a) là phép nội suy. Khối lượng $\qty{3.0}{kg}$ nằm ngoài khoảng, và đường khớp chưa được kiểm chứng ở đó. Trong bếp, hãy kiểm tra bên trong con gà bằng nhiệt kế thực phẩm, như tờ hướng dẫn yêu cầu.
:::

::: answer exr:cok-quail-egg
(a) $\qty{121}{s}$. (b) $\qty{308}{s}$, khoảng $\qty{5.1}{min}$. (c) $\qty{16.9}{min} \times (1/6)^{2/3} = \qty{5.1}{min}$.
:::

::: solution exr:cok-quail-egg
(a) $\tau \propto R^2 \propto m^{2/3}$, nên $\tau = \qty{398.4}{s} \times (10/60)^{2/3} = \qty{398.4}{s} \times 0{,}3029 = \qty{121}{s}$.

(b) Theo @eq:cok-egg-time, $t = \qty{120.7}{s} \times \ln 12{,}8 = \qty{120.7}{s} \times 2{,}549 = \qty{308}{s}$. Thời gian này lớn hơn $\tau$, nên số hạng đầu là đủ.

(c) Lôgarit giống như với quả trứng $\qty{60}{g}$, nên thời gian tỉ lệ với $m^{2/3}$: $\qty{16.93}{min} \times 0{,}3029 = \qty{5.13}{min}$, cùng đáp án.
:::

::: answer exr:cok-ostrich-egg
(a) Khoảng $\qty{2.3}{h}$. (b) Quá ngắn, vài phần trăm.
:::

::: solution exr:cok-ostrich-egg
(a) Tỉ số khối lượng là $1400/60 = 23{,}3$, và $(1400/60)^{2/3} = 8{,}17$. Vậy $t = \qty{16.93}{min} \times 8{,}17 = \qty{138}{min}$, khoảng $\qty{2.3}{h}$.

(b) Bán kính của quả trứng đà điểu mô hình là $\qty{2.43}{cm} \times (1400/60)^{1/3} = \qty{6.9}{cm}$. Vỏ là một lớp mà nhiệt cũng phải đi qua. Nếu vỏ dẫn nhiệt gần như bên trong quả trứng, nó tác dụng như một quả trứng có bán kính lớn hơn $\qty{2}{mm}$. Khi đó thời gian tăng $(7{,}1/6{,}9)^2 = 1{,}06$ lần. Vậy thời gian của mô hình quá ngắn, vài phần trăm.
:::

::: answer exr:cok-pressure-cooker
(a) $\qty{754}{s}$, khoảng $\qty{12.6}{min}$. (b) So với $\qty{16.9}{min}$ ở mực nước biển và $\qty{24.2}{min}$ trên Phan Xi Păng. (c) Thời gian phụ thuộc vào $\ln\bigl(1/(T_\mathrm{w} - T_\mathrm{c})\bigr)$.
:::

::: solution exr:cok-pressure-cooker
(a) Theo @eq:cok-egg-time, $t = \qty{398.4}{s} \times \ln\bigl(2 \times 116/35\bigr) = \qty{398.4}{s} \times 1{,}8914 = \qty{754}{s}$.

(b) Nồi áp suất tiết kiệm $\qty{4.4}{min}$ so với ở mực nước biển, còn trên Phan Xi Păng mất thêm $\qty{7.2}{min}$.

(c) Lôgarit tăng không giới hạn khi $T_\mathrm{w}$ hạ xuống tới $T_\mathrm{c} = \qty{85}{°C}$. Ở $\qty{89.5}{°C}$, nước chỉ cao hơn nhiệt độ cần đạt $\qty{4.5}{K}$, và một thay đổi nhỏ của $T_\mathrm{w}$ làm lôgarit thay đổi nhiều. Ở xa phía trên nhiệt độ cần đạt, tại $\qty{120}{°C}$, cùng thay đổi đó của $T_\mathrm{w}$ làm lôgarit thay đổi ít hơn nhiều.
:::

::: answer exr:cok-sphere-mode
(a) Xem lời giải. (b) $\beta = \pi/R$. (c) $e^{-6} = 0{,}0025$ ở $t = 2\tau$.
:::

::: hint exr:cok-sphere-mode
(a) Thay $T - T_\mathrm{w} \propto u/r$ vào phương trình và khai triển $\partial(u/r)/\partial r$ bằng quy tắc đạo hàm của tích; các số hạng chứa $\partial u/\partial r$ triệt tiêu nhau. (b) $\sin(\beta R) = 0$, và điểm không đầu tiên của hàm sin nằm ở $\pi$. (c) Số hạng $n$ có $\beta = n\pi/R$, nên nó tắt dần với tốc độ $D\beta^2 = n^2/\tau$.
:::

::: solution exr:cok-sphere-mode
(a) Với mọi hàm $u(r, t)$ mà $T - T_\mathrm{w} \propto u/r$, quy tắc đạo hàm của tích cho $\frac{1}{r^2}\frac{\partial}{\partial r}\bigl(r^2\frac{\partial (u/r)}{\partial r}\bigr) = \frac{1}{r}\frac{\partial^2 u}{\partial r^2}$. Vậy phương trình của hình cầu trở thành $\partial u/\partial t = D\,\partial^2 u/\partial r^2$, tức phương trình truyền nhiệt của tấm. Hàm $u = r\theta_1 = (\sin(\beta r)/\beta)\,e^{-D\beta^2 t}$ có $\partial u/\partial t = -D\beta^2 u$ và $\partial^2 u/\partial r^2 = -\beta^2 u$, nên nó là nghiệm của phương trình này. Do đó $\theta_1$ là nghiệm của phương trình của hình cầu.

(b) $\sin(\beta R) = 0$ mà không có điểm không nào với $0 < r < R$ đòi hỏi $\beta R = \pi$, nên $\beta = \pi/R$. Khi đó $D\beta^2 = \pi^2 D/R^2 = 1/\tau$, và $\theta_1 = \dfrac{\sin(\pi r/R)}{\pi r/R}\,e^{-t/\tau}$. Đây là số hạng $n = 1$ của @eq:cok-sphere-series, chỉ khác thừa số 2 do trạng thái ban đầu ở nhiệt độ đồng đều quy định.

(c) Số hạng $n = 2$ có $\beta = 2\pi/R$, nên tốc độ tắt của nó là $4/\tau$. So với số hạng đầu, nó giảm theo $e^{-4t/\tau}/e^{-t/\tau} = e^{-3t/\tau}$. Ở $t = 2\tau$, thừa số này là $e^{-6} = 0{,}0025$.
:::
