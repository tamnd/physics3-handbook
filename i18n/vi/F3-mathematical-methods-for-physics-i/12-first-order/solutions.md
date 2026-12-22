---
title: Lời giải
source: content/F3-mathematical-methods-for-physics-i/12-first-order/solutions.md
source_hash: "ca25ec3e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fod-ready
1. $\mathrm{d}T/\mathrm{d}t = -(60/\tau)\,e^{-t/\tau}$, theo quy tắc đạo hàm hàm hợp.
2. $x = \ln 3 = 1{,}0986$.
3. $\ln 3 - \ln 1 = 1{,}0986$.
4. Tiếp tuyến cho $1 - 0{,}1 = 0{,}9$, thấp hơn $0{,}0048$, gần với số hạng tiếp theo của chuỗi, $x^2/2 = 0{,}005$.
5. $e^{-t/\tau} = 1/2$ tại $t = \tau\ln 2 = \qty{2.079}{s}$.
:::

::: answer chk:fod-rates
1. $\mathrm{d}y/\mathrm{d}t = y^2$ và $\mathrm{d}v/\mathrm{d}t = g - cv^2/m$ là phương trình cấp một; $\mathrm{d}^2x/\mathrm{d}t^2 = -x$ là phương trình cấp hai.
2. $-(50 - 20)/25 = \qty{-1.20}{°C/min}$.
3. $y' = 2C\,e^{2t} = 2y$ với mọi $C$, và $y(0) = C = 3$.
4. Vế phải và đạo hàm theo $T$ của nó, $-1/\tau$, liên tục ở mọi nơi, nên qua mỗi điểm chỉ có một nghiệm. Tại một chỗ cắt, hai nghiệm sẽ đi qua cùng một điểm.
:::

::: answer chk:fod-separable
1. $\mathrm{d}y/y = -2t\,\mathrm{d}t$, nên $\ln\lvert y \rvert = -t^2 + C$, và $y = e^{-t^2}$.
2. $e^{-3} = 0{,}0498$, 5,0 phần trăm.
3. $\tau = \qty{8.0}{d}/0{,}693147 = \qty{11.54}{d}$. Hai mươi bốn ngày là ba chu kì bán rã, nên còn lại $1/8 = 0{,}125$.
4. $H = RT/(Mg)$ tăng theo $T$. Không khí ấm ở cùng áp suất thì kém đặc hơn, nên cần một lớp dày hơn để có cùng trọng lượng.
:::

::: answer chk:fod-linear
1. Phương trình thứ nhất và thứ ba, phương trình thứ ba với $t \ne 0$; $y^2$ làm phương trình thứ hai phi tuyến.
2. $\mu = e^{2t}$, nên $(y\,e^{2t})' = 4\,e^{2t}$, $y\,e^{2t} = 2\,e^{2t} + C$, và với $y(0) = 0$, $y = 2(1 - e^{-2t})$.
3. $RC = (\qty{2.2e4}{Ω})(\qty{4.7e-5}{F}) = \qty{1.034}{s}$.
4. Muốn $V = Q/C$ nhảy bậc thì điện tích phải nhảy bậc, và như vậy cần một dòng điện vô hạn. Dòng điện $(\mathcal{E} - V)/R$ không bị ràng buộc như vậy: khi suất điện động nhảy bậc, dòng điện nhảy theo.
:::

::: answer chk:fod-drag
1. $b$ tính bằng $\unit{N}/(\unit{m/s}) = \unit{kg/s}$, và $c$ tính bằng $\unit{N}/(\unit{m/s})^2 = \unit{kg/m}$.
2. $v_\mathrm{t}/g = (\qty{30}{m/s})/(\const{g}) = \qty{3.06}{s}$.
3. Với lực cản bậc hai $v_\mathrm{t} = \sqrt{mg/c}$ tăng gấp đôi; với lực cản tuyến tính $v_\mathrm{t} = mg/b$ tăng gấp bốn.
4. Cả hai bắt đầu với độ dốc $g$. Với cùng tốc độ giới hạn, lực cản tuyến tính là $mg\,v/v_\mathrm{t}$ và lực cản bậc hai là $mg\,v^2/v_\mathrm{t}^2$, và dưới $v_\mathrm{t}$ lực thứ nhất lớn hơn. Vì thế vật có lực cản tuyến tính bị giữ lại nhiều hơn ở mọi tốc độ, và nó luôn chậm hơn.
:::

::: answer chk:fod-euler
1. $y_1 = 1 - 0{,}1 = 0{,}9$, so với $e^{-0{,}1} = 0{,}904837$: thấp hơn $0{,}0048$.
2. Giảm 2 lần với phương pháp Euler và 4 lần với phương pháp cải tiến.
3. Các bước tới $\tau = \qty{25}{min}$ không dao động; các bước tới $2\tau = \qty{50}{min}$ không tăng.
:::

## Bài tập

::: answer exr:fod-predict-check
(a) \qty{31.85}{°C} và \qty{25.27}{°C}. (b) $(2/3)^3 = 0{,}296$; cốc ở \qty{37.78}{°C}. (c) Tại \qty{61.29}{min}.
:::

::: solution exr:fod-predict-check
(a) Cứ sau mỗi mười phút, phần vượt được nhân với $2/3$. Ở phút thứ bốn mươi nó là $60 \times (2/3)^4 = \qty{11.85}{°C}$, nên cốc ở \qty{31.85}{°C}; ở phút thứ sáu mươi $60 \times (2/3)^6 = \qty{5.27}{°C}$, nên cốc ở \qty{25.27}{°C}.

(b) Ở phút thứ ba mươi phần vượt là $(2/3)^3 = 0{,}296$ của \qty{60}{°C} lúc đầu, \qty{17.78}{°C}: cốc ở \qty{37.78}{°C}, trong khi đường thẳng cho \qty{20}{°C}. Đường thẳng coi tốc độ ban đầu giữ nguyên mãi, nhưng thực ra tốc độ giảm cùng với phần vượt.

(c) Phần vượt phải giảm xuống \qty{5}{°C}, tức còn $1/12$. Với hằng số thời gian của @ex:fod-coffee, $t = \tau\ln 12 = \qty{24.663}{min} \times 2{,}484907 = \qty{61.29}{min}$, hơn một giờ một chút, đúng như (a) cho thấy.
:::

::: answer exr:fod-classify
(a) Cả hai; $N = 0$. (b) Tách biến, không tuyến tính; $v = \pm v_\mathrm{t}$. (c) Tuyến tính, không tách biến; không có. (d) Tách biến, không tuyến tính; $y = 0$. (e) Tuyến tính, không tách biến; không có. (f) Tách biến, không tuyến tính; $h = 0$.
:::

::: solution exr:fod-classify
(a) $-\lambda N$ là tích của hằng số $-\lambda$ và $N$, và nó tuyến tính với $p = \lambda$, $q = 0$. Nghiệm hằng của nó là $N = 0$.

(b) Vế phải là $1 \cdot (g - cv^2/m)$, một tích, nên phương trình tách biến; $v^2$ làm nó phi tuyến. Các nghiệm hằng là $v = \pm\sqrt{mg/c} = \pm v_\mathrm{t}$. Chỉ $+v_\mathrm{t}$ thuộc về một vật đang rơi: số hạng $-cv^2/m$ chỉ là lực cản khi $v \ge 0$, và với một vật đang đi lên, lực cản sẽ hướng xuống.

(c) Ở dạng @eq:fod-linear, $p = 1/\tau$ và $q = (\qty{20}{°C} + bt)/\tau$, nên nó tuyến tính. Vế phải $-(T - \qty{20}{°C} - bt)/\tau$ là tổng của một hàm của $T$ và một hàm của $t$, không phải một tích, nên nó không tách biến. Một $T$ không đổi sẽ cần một căn phòng có nhiệt độ không đổi, nên không có nghiệm hằng.

(d) $t \cdot y^2$ là một tích, nên nó tách biến; $y^2$ làm nó phi tuyến. Nghiệm hằng là $y = 0$.

(e) Tuyến tính với $p = -1$ và $q = t$, không phải một tích. Một $y$ không đổi sẽ cần $y + t = 0$ tại mọi $t$, nên không có nghiệm hằng; đường thẳng $y = -t - 1$ là một nghiệm không phải hằng.

(f) $-k\sqrt{h}$ là tích của $-k$ và $\sqrt{h}$, nên nó tách biến, và căn bậc hai làm nó phi tuyến. Nghiệm hằng là $h = 0$, bể cạn.
:::

::: answer exr:fod-tank
(a) $\sqrt{h} = \sqrt{h_0} - kt/2$ cho tới lúc bể cạn, và $h = 0$ sau đó. (b) Cạn tại \qty{126.5}{s}; một nửa độ sâu tại \qty{37.05}{s}. (c) Đạo hàm của vế phải bị chặn tại nhiệt độ phòng và không bị chặn tại bể cạn.
:::

::: solution exr:fod-tank
(a) Ở nơi $h > 0$, $\mathrm{d}h/\sqrt{h} = -k\,\mathrm{d}t$, nên $2\sqrt{h} = 2\sqrt{h_0} - kt$ và $h = (\sqrt{h_0} - kt/2)^2$. Công thức đúng cho tới khi $\sqrt{h}$ bằng không; sau đó bể vẫn cạn, đúng với nghiệm hằng $h = 0$ mà phép chia đã làm mất.

(b) $\sqrt{h_0} = \qty{0.632456}{m^{1/2}}$, nên bể cạn tại $t = 2\sqrt{h_0}/k = \qty{126.49}{s}$. Một nửa độ sâu, \qty{0.20}{m}, có $\sqrt{h} = \qty{0.447214}{m^{1/2}}$, tại $t = 2(0{,}632456 - 0{,}447214)/0{,}010$ theo giây, \qty{37.05}{s}. Nửa trên chảy hết trong \qty{37}{s} và nửa dưới trong \qty{89}{s}, vì dòng chảy chậm lại khi độ sâu giảm.

(c) Với cà phê, tốc độ tỉ lệ với phần vượt, và đạo hàm $-1/\tau$ của vế phải hữu hạn. Phần vượt giảm theo cùng một thừa số trong mỗi khoảng thời gian bằng nhau và không bao giờ bằng không, và theo tính duy nhất của @sec:fod-rates, không nghiệm nào gặp được đường nhiệt độ phòng. Với bể, tốc độ chỉ giảm theo $\sqrt{h}$, chậm hơn $h$, và đạo hàm $-k/(2\sqrt{h})$ không bị chặn tại $h = 0$. Tốc độ vẫn đủ lớn để làm cạn bể sau một thời gian hữu hạn, và tính duy nhất không còn đúng khi bể cạn.
:::

::: answer exr:fod-probe
(a) \qty{70.6}{°C} tại khoảng \qty{7.5}{s}, nên $\tau \approx \qty{7.5}{s}$. (b) Khoảng \qty{10.7}{°C/s}, nên $\tau \approx \qty{7.5}{s}$. (c) Sau \qty{38.1}{s}.
:::

::: solution exr:fod-probe
(a) Đầu đo đã đi được 63,2 phần trăm quãng đường tại $20 + 0{,}632 \times 80 = \qty{70.6}{°C}$, mà đường cong của @fig:fod-exr-probe cắt ở giữa hai đường lưới tại 5 và \qty{10}{s}: $\tau \approx \qty{7.5}{s}$.

(b) Tiếp tuyến lúc đầu xuất phát từ $(0, \qty{20}{°C})$ và đi qua gần $(\qty{5}{s}, \qty{73}{°C})$, nên độ dốc khoảng \qty{10.7}{°C/s}. Theo @eq:fod-cooling độ dốc lúc đầu là $\qty{80}{°C}/\tau$, nên $\tau \approx 80/10{,}7$ theo giây, \qty{7.5}{s}. Tiếp tuyến tới \qty{100}{°C} tại $t = \tau$.

(c) Số đọc cách \qty{100}{°C} không quá \qty{0.5}{°C} khi $80\,e^{-t/\tau} = 0{,}5$, tại $t = \tau\ln 160 = \qty{7.5}{s} \times 5{,}0752 = \qty{38.1}{s}$, khoảng năm hằng số thời gian. Một người nấu ăn đọc nhiệt kế sau mười giây chỉ thấy khoảng \qty{79}{°C}.
:::

::: answer exr:fod-milk
(a) \qty{50.0}{°C}. (b) \qty{49.0}{°C}. (c) Cà phê đen nóng mất nhiều nhiệt hơn trong mười phút. (d) Không; nó làm hiệu số lớn hơn.
:::

::: solution exr:fod-milk
(a) Hỗn hợp ở $(200 \times 80 + 50 \times 5)/250 = \qty{65.0}{°C}$, với phần vượt \qty{45}{°C}. Sau mười phút phần vượt là $45 \times 2/3 = \qty{30}{°C}$: đồ uống ở \qty{50.0}{°C}.

(b) Cà phê đen giảm xuống $20 + 40 = \qty{60}{°C}$. Khi đó hỗn hợp ở $(200 \times 60 + 50 \times 5)/250 = \qty{49.0}{°C}$.

(c) Theo định luật làm nguội, vật càng nóng thì mất nhiệt càng nhanh. Trong (b) cà phê vẫn nóng suốt mười phút, còn sữa nằm lạnh trong tủ lạnh. Lấy nhiệt lượng làm một gam giảm một độ làm đơn vị. Khi đó cà phê mất $200 \times 20 = 4000$, so với $250 \times 15 = 3750$ của hỗn hợp trong (a). Đồ uống trong (b) đã mất nhiều nhiệt hơn, nên nguội hơn.

(d) Trong (a) cốc chứa \qty{250}{g} trong mười phút, và với một hằng số thời gian dài hơn nó mất ít hơn \qty{15}{°C}, nên đồ uống trong (a) còn ấm hơn nữa. Thêm sữa muộn thì đồ uống nguội hơn, chênh nhau quá \qty{1}{°C}.
:::

::: answer exr:fod-radon-counts
(a) $\lambda = \qty{0.18120}{d^{-1}}$, $t_{1/2} = \qty{3.825}{d}$. (b) $0{,}0442$, và $t_{1/2} = \qty{3.83(47)}{d}$, 12 phần trăm. (c) Chúng phù hợp với nhau.
:::

::: solution exr:fod-radon-counts
(a) Mười phút là ngắn so với $\tau \approx \qty{5.5}{d}$, nên mỗi số đếm tỉ lệ với độ phóng xạ trong khoảng đếm đó, và tỉ số của hai số đếm là $e^{\lambda \times \qty{2.00}{d}}$. Với $\ln(1250/870) = 0{,}362406$, $\lambda = \qty{0.18120}{d^{-1}}$ và $t_{1/2} = 0{,}693147/\lambda = \qty{3.825}{d}$.

(b) Độ bất định của $\ln N$ là $\sqrt{N}/N = 1/\sqrt{N}$, và hai số đếm độc lập, nên logarit của tỉ số hai số đếm có độ bất định $\sqrt{1/1250 + 1/870} = \sqrt{0{,}000800 + 0{,}001149} = 0{,}0442$. Con số này là 12,2 phần trăm của $0{,}362406$, và chu kì bán rã có cùng độ bất định tương đối: $t_{1/2} = \qty{3.83(47)}{d}$.

(c) Giá trị trong bảng, \qty{3.8232}{d}, lệch chưa tới một phần trăm của độ bất định của phép đo. Để đạt 1 phần trăm, độ bất định phải giảm 12 lần, và muốn vậy số đếm phải nhiều gấp khoảng 150 lần.
:::

::: answer exr:fod-troposphere
(a) $n = 5{,}2558$. (b) \qty{54020}{Pa} và \qty{26437}{Pa}, thấp hơn dữ liệu 0,05 và 0,24 phần trăm; mô hình đẳng nhiệt cho \qty{56011}{Pa} và \qty{30962}{Pa}, cao hơn 3,6 và 16,8 phần trăm. (c) Xem lời giải.
:::

::: hint exr:fod-troposphere
Tách biến thành $\mathrm{d}p/p = -(Mg/R)\,\mathrm{d}z/(T_0 - Lz)$. Tích phân của $1/(T_0 - Lz)$ theo $z$ là $-(1/L)\ln(T_0 - Lz)$. Với (c), lấy logarit của $(1 - Lz/T_0)^n$ và dùng @eq:ser-log.
:::

::: solution exr:fod-troposphere
(a) Theo gợi ý, $\ln(p/p_0) = (Mg/(RL))\ln\bigl((T_0 - Lz)/T_0\bigr)$, nên $p = p_0\,(T/T_0)^{n}$ với $n = Mg/(RL)$. Với $M = \qty{0.0289644}{kg/mol}$, $g = \const{g_n}$, $R = \const{R}$ và $L = \qty{0.0065}{K/m}$, $n = 5{,}2558$.

(b) Ở \qty{5}{km}, $T = \qty{255.65}{K}$ và $p = \const{atm} \times (255{,}65/288{,}15)^{5{,}2558} = \qty{54020}{Pa}$, thấp hơn 0,05 phần trăm so với \qty{54048.3}{Pa}. Ở \qty{10}{km}, $T = \qty{223.15}{K}$ và $p = \qty{26437}{Pa}$, thấp hơn 0,24 phần trăm so với \qty{26499.9}{Pa}. Mô hình đẳng nhiệt cho \qty{56011}{Pa} và \qty{30962}{Pa}, cao hơn dữ liệu 3,6 và 16,8 phần trăm, vì mô hình này coi không khí trên cao cũng ấm như ở mặt đất. Vẫn còn một khoảng chênh nhỏ, vì $g$ giảm theo độ cao. Khí quyển chuẩn có tính đến điều này: đường thẳng của nó được vẽ theo độ cao địa thế vị $r_0z/(r_0 + z)$, với $r_0 = \qty{6356.766}{km}$. Ở \qty{10}{km} độ cao này bằng \qty{9.984}{km}, và khi dùng nó công thức cho \qty{26500.5}{Pa}.

(c) $\ln(p/p_0) = n\ln(1 - Lz/T_0) = n\bigl(-Lz/T_0 - L^2z^2/(2T_0^2) - \dots\bigr)$ theo @eq:ser-log. Với $n = Mg/(RL)$ số hạng đầu là $-Mgz/(RT_0) = -z/H$, và các số hạng tiếp theo có các thừa số $L$, $L^2$ và cứ thế. Các thừa số này tiến tới không khi $L \to 0$. Vậy $p \to p_0\,e^{-z/H}$, @eq:fod-barometric.
:::

::: answer exr:fod-bleeder
(a) \qty{47.0}{s}. (b) \qty{108.2}{s}. (c) \qty{21.15}{J} và \qty{0.90}{W}.
:::

::: solution exr:fod-bleeder
(a) $RC = (\qty{1.0e5}{Ω})(\qty{4.70e-4}{F}) = \qty{47.0}{s}$.

(b) Khi không có nguồn, @eq:fod-rc-solution cho $V = V_0\,e^{-t/RC}$, và $V = V_0/10$ tại $t = RC\ln 10 = \qty{108.2}{s}$, gần hai phút.

(c) $\tfrac12 CV^2 = \tfrac12 (\qty{4.70e-4}{F})(\qty{300}{V})^2 = \qty{21.15}{J}$. Công suất lúc đầu là $V^2/R = \qty{0.90}{W}$. Nó giảm theo $e^{-2t/RC}$, và tích phân của nó, $0{,}90 \times 47{,}0/2$ theo jun, đúng bằng \qty{21.15}{J} đã dự trữ.
:::

::: answer exr:fod-house
(a) Xem lời giải. (b) $r = 0{,}537$, $\varphi = \qty{1.004}{rad}$, trễ \qty{3.83}{h}; bên trong từ \qty{24.78}{°C} tới \qty{31.22}{°C}, nóng nhất lúc \qty{18.83}{h}. (c) Nó tắt dần theo $e^{-t/\tau}$; sau hai ngày còn $3{,}4 \times 10^{-4}$ độ lớn ban đầu.
:::

::: hint exr:fod-house
Viết $s = t - \qty{15}{h}$ và thử $T = 28 + A\cos\omega s + B\sin\omega s$. Thay vào phương trình, rồi cho các số hạng chứa $\cos\omega s$ ở hai vế bằng nhau, và các số hạng chứa $\sin\omega s$ cũng vậy.
:::

::: solution exr:fod-house
(a) Với hàm thử của gợi ý, $T' = -A\omega\sin\omega s + B\omega\cos\omega s$ và $-(T - T_\mathrm{out})/\tau = -\bigl((A - 6)\cos\omega s + B\sin\omega s\bigr)/\tau$. Các số hạng côsin cho $B\omega\tau = 6 - A$ và các số hạng sin cho $A\omega\tau = B$. Vậy $A = 6/(1 + \omega^2\tau^2)$ và $B = 6\omega\tau/(1 + \omega^2\tau^2)$. Tổng $A\cos + B\sin$ là $\sqrt{A^2 + B^2}\cos(\omega s - \varphi)$ với $\tan\varphi = B/A = \omega\tau$ và $\sqrt{A^2 + B^2} = 6/\sqrt{1 + \omega^2\tau^2} = 6r$.

(b) $\omega\tau = (2\pi/\qty{24}{h})(\qty{6.0}{h}) = \pi/2 = 1{,}5708$. Khi đó $r = 1/\sqrt{1 + 2{,}4674} = 0{,}5370$ và $\varphi = \arctan 1{,}5708 = \qty{1.0039}{rad}$, tức trễ $\varphi/\omega = \qty{3.835}{h}$. Nhiệt độ bên trong dao động $6 \times 0{,}5370 = \qty{3.222}{°C}$ quanh \qty{28}{°C}, từ \qty{24.78}{°C} tới \qty{31.22}{°C}, và nóng nhất lúc \qty{18.83}{h}, gần bảy giờ kém mười tối.

(c) Mỗi nghiệm là nghiệm ổn định cộng với $C\,e^{-t/\tau}$, một nghiệm của phương trình thuần nhất. Sau hai ngày, tức tám hằng số thời gian, nghiệm này chỉ còn $e^{-8} = 3{,}4 \times 10^{-4}$ lần giá trị đầu. Ngôi nhà đã quên nhiệt độ lúc bắt đầu.
:::

::: answer exr:fod-square
(a) $V_\mathrm{hi} = \mathcal{E}/(1 + e^{-1}) = \qty{6.580}{V}$ và $V_\mathrm{lo} = \qty{2.420}{V}$. (b) \qty{4.500}{V}, một nửa suất điện động. (c) Từ đỉnh thứ tư trở đi, tại \qty{7}{s}.
:::

::: solution exr:fod-square
(a) Trong giây có pin, @eq:fod-rc-solution cho $V_\mathrm{hi} = \mathcal{E} + (V_\mathrm{lo} - \mathcal{E})\,e^{-1}$; trong giây không có pin, $V_\mathrm{lo} = V_\mathrm{hi}\,e^{-1}$. Thay phương trình thứ hai vào phương trình thứ nhất: $V_\mathrm{hi}(1 - e^{-2}) = \mathcal{E}(1 - e^{-1})$, nên $V_\mathrm{hi} = \mathcal{E}/(1 + e^{-1}) = \qty{9.0}{V}/1{,}367879 = \qty{6.580}{V}$, và $V_\mathrm{lo} = 0{,}367879\,V_\mathrm{hi} = \qty{2.420}{V}$.

(b) $(V_\mathrm{hi} + V_\mathrm{lo})/2 = \mathcal{E}(1 + e^{-1})/\bigl(2(1 + e^{-1})\bigr) = \mathcal{E}/2 = \qty{4.500}{V}$: pin có mặt trong vòng một nửa thời gian. Độ chênh từ đáy tới đỉnh là $\qty{4.159}{V}$.

(c) Đỉnh thứ nhất, tại \qty{1}{s}, là $\mathcal{E}(1 - e^{-1}) = \qty{5.689}{V}$, thiếu \qty{0.890}{V} so với $V_\mathrm{hi}$. Sau mỗi chu kì hai giây, khoảng thiếu được nhân với $e^{-2} = 0{,}1353$: các đỉnh tại 3, 5 và \qty{7}{s} thiếu \qty{0.121}{V}, \qty{0.016}{V} và \qty{0.0022}{V}. Từ đỉnh thứ tư trở đi, tại \qty{7}{s}, chúng cách $V_\mathrm{hi}$ không quá \qty{0.01}{V}.
:::

::: answer exr:fod-fog
(a) \qty{1.211e-2}{m/s}. (b) \qty{1.235}{ms}. (c) \qty{2.29}{h}. (d) $0{,}016$; có.
:::

::: solution exr:fod-fog
(a) Trọng lượng $\tfrac43\pi r^3\rho g$ bằng lực cản $6\pi\eta r v_\mathrm{t}$ tại $v_\mathrm{t} = 2r^2\rho g/(9\eta) = 2(\qty{1.0e-5}{m})^2(\qty{1000}{kg/m^3})(\const{g})/\bigl(9 \times \qty{1.8e-5}{Pa.s}\bigr) = \qty{1.211e-2}{m/s}$, khoảng một xentimét mỗi giây. Ta bỏ qua lực đẩy của không khí lên giọt, bằng 0,12 phần trăm trọng lượng.

(b) $\tau = v_\mathrm{t}/g = \qty{1.235e-3}{s}$. Giọt đạt tốc độ giới hạn chỉ sau vài miligiây, nên coi như nó rơi với $v_\mathrm{t}$ trên cả quãng đường.

(c) $\qty{100}{m}/(\qty{1.211e-2}{m/s}) = \qty{8257}{s} = \qty{2.29}{h}$. Chỉ cần một luồng không khí nhẹ đi lên, một xentimét mỗi giây, là đủ giữ sương mù ở trên cao.

(d) $(\qty{1.2}{kg/m^3})(\qty{1.211e-2}{m/s})(\qty{2.0e-5}{m})/(\qty{1.8e-5}{Pa.s}) = 0{,}016$, nhỏ hơn 1 rất nhiều, nên định luật tuyến tính đúng.
:::

::: answer exr:fod-skydiver
(a) \qty{0.2594}{kg/m} và \qty{31.39}{kg/m}. (b) $x_0 = 0{,}09116$; \qty{0.565}{s}. (c) $120\,g$, \qty{1177}{m/s^2}.
:::

::: solution exr:fod-skydiver
(a) $c = mg/v_\mathrm{t}^2 = (\qty{80}{kg})(\const{g})/(\qty{55}{m/s})^2 = \qty{0.2594}{kg/m}$ trước, và $(\qty{784.8}{N})/(\qty{5.0}{m/s})^2 = \qty{31.39}{kg/m}$ sau, lớn gấp 121 lần.

(b) Đạo hàm của $\coth x$ là $1 - \coth^2 x$, nên $\mathrm{d}v/\mathrm{d}t = v_\mathrm{t}(g/v_\mathrm{t})(1 - \coth^2) = g(1 - v^2/v_\mathrm{t}^2)$, đúng phương trình; và $\coth > 1$ cho $v > v_\mathrm{t}$. Lúc đầu $\coth x_0 = 55/5{,}0 = 11$, nên $x_0 = \operatorname{artanh}(1/11) = 0{,}09116$. Tại \qty{6.0}{m/s}, $\coth x = 1{,}2$ và $x = \operatorname{artanh}(1/1{,}2) = 1{,}19895$. Thời gian là $(v_\mathrm{t}/g)(x - x_0) = (\qty{0.5097}{s})(1{,}10779) = \qty{0.565}{s}$.

(c) Ngay sau khi mở dù, $\mathrm{d}v/\mathrm{d}t = g(1 - 11^2) = -120\,g = \qty{-1177}{m/s^2}$. Khi đó dây đai sẽ phải kéo với lực gấp 120 lần trọng lượng của người nhảy dù. Vậy mô hình dù mở ngay lập tức không dùng được. Một chiếc dù thật phải mở trong một thời gian dài hơn nhiều so với $v_\mathrm{t}/g = \qty{0.51}{s}$, để lực cản tăng trong khi tốc độ giảm.
:::

::: answer exr:fod-euler-hand
\qty{0.4905}{m/s}, \qty{0.8990}{m/s} và \qty{1.1142}{m/s}, so với \qty{0.4649}{m/s}, \qty{0.8084}{m/s} và \qty{1.0098}{m/s}.
:::

::: solution exr:fod-euler-hand
Độ dốc là $f(v) = g(1 - v^2/v_\mathrm{t}^2)$. Từ $v_0 = 0$: $f = \const{g}$, $v_1 = \qty{0.4905}{m/s}$. Rồi $f = g(1 - 0{,}16708) = \qty{8.1710}{m/s^2}$ và $v_2 = 0{,}4905 + 0{,}4085 = \qty{0.8990}{m/s}$. Rồi $f = g(1 - 0{,}56131) = \qty{4.3035}{m/s^2}$ và $v_3 = 0{,}8990 + 0{,}2152 = \qty{1.1142}{m/s}$. @eq:fod-tanh cho \qty{0.4649}{m/s}, \qty{0.8084}{m/s} và \qty{1.0098}{m/s} tại 0,05; 0,10 và \qty{0.15}{s}, nên chuỗi cao hơn 0,026; 0,091 và \qty{0.104}{m/s}.

Đường cong tốc độ uốn xuống: độ dốc $f$ giảm khi $v$ tăng. Một bước giữ nguyên độ dốc ở đầu bước thì lên quá nhanh và kết thúc phía trên đường cong. Đường cong của cà phê uốn lên: độ dốc âm và tăng dần về không. Một bước giữ nguyên độ dốc ở đầu bước thì xuống quá nhanh và kết thúc phía dưới. Trong cả hai trường hợp, mỗi bước đi theo tiếp tuyến tại điểm đầu. Bước $h = \qty{0.05}{s}$ là lớn, với $h/(v_\mathrm{t}/g) = 0{,}41$, nên sai số cũng lớn.
:::

::: answer exr:fod-heun-order
(a) Xem lời giải. (b) $x^3/6$ nhân với $y$. (c) $T/h$ bước, mỗi bước có sai số cỡ $h^3$. (d) $0{,}8857586$ so với $0{,}8854675$, chênh nhau $2{,}91 \times 10^{-4}$, so với $x^3/6 = 3{,}00 \times 10^{-4}$. (e) Với $0 < x < 2$; chuỗi không bao giờ đổi dấu.
:::

::: hint exr:fod-heun-order
Viết $k_1$, giá trị thử $y_n + hk_1$ ở cuối bước, và $k_2$, mỗi đại lượng dưới dạng một số nhân với $y_n$.
:::

::: solution exr:fod-heun-order
(a) $k_1 = -y_n/\tau$, giá trị thử là $y_n(1 - x)$, và $k_2 = -y_n(1 - x)/\tau$. Khi đó $y_{n+1} = y_n - (x/2)\bigl(y_n + y_n(1 - x)\bigr) = y_n(1 - x + x^2/2)$.

(b) Theo @eq:ser-exp, $e^{-x} = 1 - x + x^2/2 - x^3/6 + \dots$. Thừa số trùng ở ba số hạng đầu, và sai số của một bước là $y_n(x^3/6) + \dots$, có cỡ $h^3$.

(c) Để tới một thời điểm cố định $T$ cần $T/h$ bước, mỗi bước có sai số cỡ $h^3$. Với phương trình này, mỗi bước còn làm giảm các sai số đã mắc trước đó. Vậy sai số tại $T$ có cỡ $(T/h)h^3 = Th^2$, và phương pháp là phương pháp cấp 2.

(d) $x = \qty{3}{min}/\qty{24.663}{min} = 0{,}121640$. Thừa số là $0{,}8857586$ và $e^{-x} = 0{,}8854675$, hai số khác nhau $2{,}911 \times 10^{-4}$; $x^3/6 = 3{,}000 \times 10^{-4}$, và số hạng tiếp theo, $-x^4/24 = -9{,}1 \times 10^{-6}$, bù đúng khoảng chênh.

(e) $1 - x + x^2/2 = \tfrac12\bigl((1 - x)^2 + 1\bigr)$ dương với mọi $x$, nên chuỗi không bao giờ đổi dấu. Thừa số nhỏ hơn 1 khi $x^2/2 < x$, tức với $0 < x < 2$: cùng giới hạn $h < 2\tau$ như phương pháp Euler, nhưng không có dao động.
:::

::: answer exr:fod-stable
(a) Dưới \qty{15}{s} nó không tăng, dưới \qty{7.5}{s} nó không dao động. (b) Khoảng 240. (c) $-7$, và $7^{10} = 2{,}8 \times 10^8$ trong mười bước. (d) Hằng số thời gian của đầu đo.
:::

::: solution exr:fod-stable
(a) Một sai số $e$ trong số đọc của đầu đo tuân theo $\mathrm{d}e/\mathrm{d}t = -e/\tau_\mathrm{p}$, nên mỗi bước Euler nhân nó với $1 - h/\tau_\mathrm{p}$, như trong @sec:fod-euler. Nó không tăng với $h < 2\tau_\mathrm{p} = \qty{15}{s}$ và không dao động với $h < \tau_\mathrm{p} = \qty{7.5}{s}$.

(b) $\qty{3600}{s}/\qty{15}{s} = 240$ bước; cần một bước ngắn hơn \qty{15}{s} một chút, vì tại \qty{15}{s} thừa số là $-1$ và sai số giữ nguyên.

(c) $1 - \qty{60}{s}/\qty{7.5}{s} = -7$. Sau mười bước một sai số đã tăng $7^{10} = 2{,}8 \times 10^8$ lần, và chuỗi trở nên vô nghĩa.

(d) Hằng số thời gian nhanh nhất trong bài toán, \qty{7.5}{s} của đầu đo, quyết định bước cho cả chuỗi, dù cà phê nguội trong khoảng nửa giờ. Những phương trình như vậy, có các hằng số thời gian chênh nhau rất xa, được gọi là phương trình cứng, và cần những phương pháp riêng.
:::

::: answer exr:fod-convection
(b) \qty{15.14}{min}, \qty{33.14}{min} và \qty{54.54}{min}; các thời gian giảm một nửa là \qty{15.14}{min}, \qty{18.00}{min} và \qty{21.41}{min}. (d) \qty{6.40}{°C} so với \qty{2.99}{°C}.
:::

::: hint exr:fod-convection
Viết phương trình thành $\Delta^{-5/4}\,\mathrm{d}\Delta = -\mathrm{d}t/(\tau_0\Delta_0^{1/4})$; tích phân của $\Delta^{-5/4}$ là $-4\Delta^{-1/4}$.
:::

::: solution exr:fod-convection
(a) Tách biến, $\Delta^{-5/4}\,\mathrm{d}\Delta = -\mathrm{d}t/(\tau_0\Delta_0^{1/4})$. Lấy tích phân từ $0$ tới $t$, $-4\Delta^{-1/4} + 4\Delta_0^{-1/4} = -t/(\tau_0\Delta_0^{1/4})$, nên $\Delta^{-1/4} = \Delta_0^{-1/4}\bigl(1 + t/(4\tau_0)\bigr)$ và $\Delta = \Delta_0(1 + t/(4\tau_0))^{-4}$. Kiểm tra: đạo hàm là $-\Delta_0(1 + t/(4\tau_0))^{-5}/\tau_0 = -(\Delta/\tau_0)(\Delta/\Delta_0)^{1/4}$.

(b) $\Delta = \Delta_0/2^n$ khi $1 + t/(4\tau_0) = 2^{n/4}$, tại $t_n = 4\tau_0(2^{n/4} - 1)$. Với $4\tau_0 = \qty{80}{min}$: $t_1 = 80 \times 0{,}189207 = \qty{15.14}{min}$, $t_2 = 80 \times 0{,}414214 = \qty{33.14}{min}$, $t_3 = 80 \times 0{,}681793 = \qty{54.54}{min}$. Các thời gian giảm một nửa là \qty{15.14}{min}, \qty{18.00}{min} và \qty{21.41}{min}.

(c) $t_n - t_{n-1} = 4\tau_0\,2^{(n-1)/4}(2^{1/4} - 1)$, nên mỗi thời gian dài gấp $2^{1/4} = 1{,}189$ lần thời gian ngay trước: $15{,}14 \times 1{,}189 = 18{,}00$ và $18{,}00 \times 1{,}189 = 21{,}41$.

(d) Đối lưu tự nhiên: $60 \times 1{,}75^{-4} = \qty{6.40}{°C}$. Newton: $60\,e^{-3} = \qty{2.99}{°C}$. Lúc đầu hai tốc độ bằng nhau. Nhưng hằng số thời gian tức thời của đối lưu tự nhiên, $\tau_0(\Delta_0/\Delta)^{1/4}$, dài hơn $\tau_0$ khi $\Delta < \Delta_0$. Vì thế, ở cùng một phần vượt nhỏ hơn giá trị đầu, cốc này mất nhiệt chậm hơn, và phần vượt luôn lớn hơn so với định luật Newton.
:::

::: answer exr:fod-two-mugs
(a) \qty{40.07}{min}, \qty{39.79}{min}, \qty{39.92}{min} và \qty{40.05}{min}. (b) \qty{23.03}{min} và \qty{30.02}{min}. (d) Cốc để hở sau \qty{16.6}{min}, cốc có nắp sau \qty{27.3}{min}.
:::

::: solution exr:fod-two-mugs
(a) Giữa hai số đọc cách nhau mười phút, $\tau = \qty{10}{min}/\ln(\Delta_1/\Delta_2)$ với $\Delta = T - \qty{21.4}{°C}$. Các phần vượt là 56,6; 44,1; 34,3; 26,7 và \qty{20.8}{°C}, cho $10/\ln(56{,}6/44{,}1) = \qty{40.07}{min}$, rồi \qty{39.79}{min}, \qty{39.92}{min} và \qty{40.05}{min}. Một sai số đọc \qty{0.05}{°C} làm mỗi giá trị thay đổi nhiều nhất khoảng \qty{0.5}{min}, nên bốn giá trị này phù hợp với nhau.

(b) Cốc để hở: $10/\ln(56{,}5/36{,}6) = \qty{23.03}{min}$ từ phút 0 tới phút 10 và $10/\ln(18{,}0/12{,}9) = \qty{30.02}{min}$ từ phút 30 tới phút 40.

(c) Hằng số thời gian của cốc có nắp không đổi, gần \qty{40}{min}, nên cốc này tuân theo định luật Newton trong suốt lần đo. Cốc để hở bắt đầu với một hằng số thời gian gần 0,6 lần giá trị đó và kết thúc ở ba phần tư giá trị đó. Nắp đậy chặn sự bay hơi và hầu như không thay đổi gì khác. Vì vậy lượng nhiệt mà cốc để hở mất thêm, nhiều nhất khi cốc còn nóng, là do bay hơi. Trong các số đọc mô phỏng này, chúng tôi đã đưa nó vào bằng mô hình của @sec:fod-limits. Với hai chiếc cốc thật, cùng phép so sánh này sẽ đo được nó.

(d) Cốc có nắp: từ các số đọc tại phút 0 và 40, $\tau = \qty{40}{min}/\ln(56{,}6/20{,}8) = \qty{39.96}{min}$, và $T = \qty{50}{°C}$ khi $\Delta = \qty{28.6}{°C}$, tại $39{,}96\ln(56{,}6/28{,}6) = \qty{27.3}{min}$. Cốc để hở: bảng số đi qua \qty{50}{°C} giữa \qty{50.7}{°C} ở phút 16 và \qty{49.6}{°C} ở phút 17, tại $16 + 0{,}7/1{,}1 = \qty{16.6}{min}$. Nhờ nắp đậy, đồ uống nóng thêm được hơn mười phút.
:::

::: answer exr:fod-room-error
(a) $-0{,}0177$, $-0{,}0395$ và $-0{,}0775$. (b) Khoảng $-0{,}0356$ trên phút và \qty{28.1}{min}, so với \qty{29.71}{min}. (c) Cong xuống ở cuối.
:::

::: solution exr:fod-room-error
(a) $\ln(T - T_\mathrm{a} - \delta) - \ln(T - T_\mathrm{a}) \approx -\delta/(T - T_\mathrm{a})$. Với $\delta = \qty{1.0}{°C}$ và các phần vượt 56,5; 25,3 và \qty{12.9}{°C}: $-0{,}0177$, $-0{,}0395$ và $-0{,}0775$.

(b) Các điểm tại phút 20 và 40 dịch xuống 0,0395 và 0,0775, nên độ dốc thay đổi khoảng $(-0{,}0775 + 0{,}0395)/20 = -0{,}0019$ trên phút, từ $-0{,}03366$ thành $-0{,}0356$, và $\tau = 1/0{,}0356 = \qty{28.1}{min}$. Một phép khớp đầy đủ với $T_\mathrm{a} = \qty{22.4}{°C}$ cho \qty{28.04}{min}.

(c) Nếu nhiệt độ phòng bị đọc quá cao, các điểm cuối bị kéo xuống, phần vượt càng nhỏ thì càng nhiều. Vì vậy đồ thị cong xuống ở cuối, và hằng số thời gian tính từ phần cuối ngắn hơn thực tế. Sự bay hơi thì làm đồ thị cong ở phần đầu: lúc đầu đồ thị dốc hơn, còn các điểm cuối nằm gần một đường thẳng. Nhiệt độ phòng đọc quá thấp làm phần cuối cong lên.
:::
