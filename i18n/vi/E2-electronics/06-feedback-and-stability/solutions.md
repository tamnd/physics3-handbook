---
title: Lời giải
source: content/E2-electronics/06-feedback-and-stability/solutions.md
source_hash: "3b908394"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fbk-ready
1. Hệ số khuếch đại lí tưởng là $1/\beta_\mathrm{f} = 101$. Với $A_0\beta_\mathrm{f} = 248{,}5$, ta có $G = 25\,100/249{,}5 = 100{,}6$.
2. Tại tần số gãy, độ lớn là $1/\sqrt{2} = 0{,}707$ và pha là $-45^\circ$. Ở tần số gấp mười lần tần số gãy, độ lớn là $1/\sqrt{101} = 0{,}0995$ và pha là $-\arctan 10 = -84{,}3^\circ$.
3. Khoảng ba lần: mỗi dao động bằng $\mathrm{e}^{-\pi/Q} = 0{,}35$ lần dao động trước, nên sau ba lần nó chỉ còn 4 %. Với $Q = 1$, độ vọt lố là 16 %.
4. $\qty{1.0}{m}/(\qty{343}{m/s}) = \qty{2.92}{ms}$, là chu kì của $\qty{343}{Hz}$.
:::

::: answer chk:fbk-loop
1. $L = 400$, $G = 2 \times 10^4/401 = 49{,}88$, và sai lệch bằng $1/401 = 0{,}25\,\%$ của đầu vào.
2. Theo @eq:fbk-desens, $G$ giảm $1\,\%/401 = 0{,}0025\,\%$.
3. $G = 2 \times 10^4/405 = 49{,}38$, giảm 0,99 %. Một thay đổi của khối hồi tiếp đi qua gần như nguyên vẹn.
4. Độ méo bị chia cho $1 + L = 100$: còn $\qty{2}{mV}$.
:::

::: answer chk:fbk-stability
1. $2\sin 30^\circ = 1$, nên theo @eq:fbk-peak độ lớn đúng bằng $1/\beta_\mathrm{f}$: không có đỉnh nào cả.
2. Vòng có $f_\mathrm{u} = \qty{1}{MHz}$ và $f_2 = \qty{500}{kHz}$, nên $f_2/f_\mathrm{u} = 0{,}5$. Theo @exr:fbk-margin-table, $f_\mathrm{x} = \qty{625}{kHz}$, độ dự trữ là $90^\circ - \arctan(625/500) = 38{,}7^\circ$, $Q = \sqrt{2} = 1{,}41$, và một bước nhảy vọt lố 30 %. Hệ số khuếch đại có đỉnh 1,51 gần $f_\mathrm{x}$.
3. Trên $\qty{2.5}{Hz}$, bộ khuếch đại thuật toán quay pha $-90^\circ$, còn điện trở không thêm pha. Pha của $L$ không bao giờ tới $-180^\circ$, nên $L$ không bao giờ bằng $-1$, và độ dự trữ vẫn ở gần $90^\circ$.
4. Dải thông là $1/(2\pi \times \qty{1}{MΩ} \times \qty{5}{pF}) = \qty{31.8}{kHz}$, gấp đôi dải thông với $\qty{10}{pF}$. Một dải thông rộng gấp đôi thì tăng nhanh gấp đôi, và độ dự trữ $68^\circ$ vẫn chỉ cho độ vọt lố 2,9 %. Đầu ra ổn định sau $\qty{23}{\mu s}$, so với $\qty{42}{\mu s}$.
:::

::: answer chk:fbk-oscillators
1. $f_0 = 1/(2\pi \times \qty{4.7}{kΩ} \times \qty{22}{nF}) = \qty{1539}{Hz}$, và $K = 3$ cần $R_\mathrm{f} = 2R_\mathrm{g} = \qty{20}{kΩ}$.
2. Nó tắt dần. $\sigma = (2{,}9 - 3)/(2 \times \qty{0.10}{ms}) = \qty{-500}{s^{-1}}$, nên cứ sau $\qty{2}{ms}$ hàm sin lại chỉ còn $1/\mathrm{e}$.
3. $f_0 = 1/(2\pi\sqrt{6} \times \qty{10}{kΩ} \times \qty{22}{nF}) = \qty{295}{Hz}$, và $R_\mathrm{f} = 29R = \qty{290}{kΩ}$.
4. $\tau = \qty{1.5}{m}/(\qty{343}{m/s}) = \qty{4.37}{ms}$, và các cao độ được phép cách nhau $1/\tau = \qty{229}{Hz}$.
:::

::: answer chk:fbk-schmitt
1. $\beta_\mathrm{f} = 10/57 = 0{,}175$. Hai ngưỡng là $\qty{2.5}{V} \pm 0{,}175 \times \qty{2.475}{V}$, tức $\qty{2.93}{V}$ và $\qty{2.07}{V}$, và khoảng hở là $\qty{0.87}{V}$.
2. $(1 + \beta_\mathrm{f})/(1 - \beta_\mathrm{f}) = \mathrm{e}$ cho $\beta_\mathrm{f} = (\mathrm{e} - 1)/(\mathrm{e} + 1) = 0{,}462$.
3. Nhiễu đạt tới khoảng ba lần giá trị hiệu dụng của nó về mỗi phía, nên nó trải chừng $\qty{0.6}{V}$ từ đỉnh tới đỉnh. Khoảng hở $\qty{0.20}{V}$ nhỏ hơn thế, và nhiễu vẫn có thể đưa đầu vào vượt ngược qua ngưỡng kia. Khoảng hở phải lớn hơn biên độ trải của nhiễu: với $\qty{0.45}{V}$, mạch đổi trạng thái một lần trong bản ghi này, và từ $\qty{0.6}{V}$ trở lên thì an toàn hơn.
:::

::: answer chk:fbk-555
1. $f = 1{,}44/(\qty{104}{kΩ} \times \qty{1}{\mu F}) = \qty{13.8}{Hz}$, và đầu ra ở mức cao trong $57/104 = 55$ % mỗi chu kì.
2. Đầu ra ở mức cao khi $C$ nạp qua $R_\mathrm{A} + R_\mathrm{B}$, và ở mức thấp khi tụ phóng chỉ qua $R_\mathrm{B}$, trên cùng một bước hiệu điện thế. Vì $R_\mathrm{A} + R_\mathrm{B} > R_\mathrm{B}$, thời gian ở mức cao luôn dài hơn.
3. Chỉ có $t_\mathrm{L}$ thay đổi, và nó dài ra: khóa xả làm nó dài hơn $R_\mathrm{B}C\ln 2$ 3,7 % ở $\qty{9}{V}$, và 7,0 % ở $\qty{5}{V}$. Thời gian $t_\mathrm{H}$ không liên quan tới khóa xả.
:::

## Bài tập

::: answer exr:fbk-spread
(a) $L = 100$, $G = 19{,}80$. (b) 19,75 và 19,83. (c) $-0{,}25\,\%$ và $+0{,}17\,\%$, so với $\pm 0{,}20\,\%$ theo @eq:fbk-desens.
:::

::: solution exr:fbk-spread
(a) $L = 2000 \times 0{,}05 = 100$, và $G = 2000/101 = 19{,}80$.

(b) Với $A = 1600$, $L = 80$ và $G = 1600/81 = 19{,}75$. Với $A = 2400$, $L = 120$ và $G = 2400/121 = 19{,}83$.

(c) Hệ số khuếch đại giảm 0,25 % và tăng 0,17 %. @eq:fbk-desens cho $20\,\%/101 = 0{,}20\,\%$ về mỗi phía, điều này đúng với những thay đổi nhỏ. Một thay đổi 20 % thì không nhỏ. Khi $A$ giảm, $L$ giảm theo và vòng sửa ít hơn, nên phần giảm lớn hơn. Khi $A$ tăng, vòng sửa nhiều hơn. Một khoảng sai lệch 40 % ở linh kiện trở thành khoảng sai lệch 0,42 % ở hệ số khuếch đại.
:::

::: answer exr:fbk-distortion
(a) 0,05 %. (b) $L = 499$. (c) Tới $\qty{200}{Hz}$. Ở $\qty{10}{kHz}$, độ méo là 0,45 %.
:::

::: solution exr:fbk-distortion
(a) Theo @eq:fbk-distortion, độ méo bị chia cho $1 + L = 100$: $5\,\%/100 = 0{,}05\,\%$.

(b) $1 + L = 5\,\%/0{,}01\,\% = 500$, nên $L = 499$.

(c) Hệ số khuếch đại 10 có $\beta_\mathrm{f} = 0{,}1$, nên hệ số khuếch đại thuận phải là $A = 4990$. MCP6002 cho được mức đó tới $f = \qty{1}{MHz}/4990 = \qty{200}{Hz}$. Trên tần số ấy, $L$ giảm theo $1/f$. Ở $\qty{2}{kHz}$, $L = 50$ và độ méo là $5\,\%/51 = 0{,}10\,\%$; ở $\qty{10}{kHz}$, $L = 10$ và độ méo là 0,45 %. Vòng làm sạch âm trầm tốt nhất và âm cao kém nhất. Vì thế các bộ khuếch đại âm thanh dùng những bộ khuếch đại thuật toán có tích hệ số khuếch đại với dải thông lớn hơn nhiều.
:::

::: answer exr:fbk-crossover-treble
(a) $\qty{20.5}{\mu s}$. (b) $L = 100$. (c) Ít nhất $\qty{13}{mV}$ và $\qty{126}{mV}$. Mô hình cho $\qty{0.05}{V}$ và $\qty{0.17}{V}$, lớn hơn khoảng 3,5 lần. (d) Xem lời giải.
:::

::: solution exr:fbk-crossover-treble
(a) Đầu ra chết khi $\lvert\sin 2\pi ft\rvert < 0{,}6$, kéo dài $2\arcsin(0{,}6)/(2\pi f)$ ở mỗi lần đi qua. Ở $\qty{10}{kHz}$ đó là $\qty{20.5}{\mu s}$; ở $\qty{1}{kHz}$ đó là $\qty{0.2}{ms}$ trong bài.

(b) Bộ lặp có $\beta_\mathrm{f} = 1$, và $A = \qty{1}{MHz}/\qty{10}{kHz} = 100$, nên $L = 100$.

(c) Ở lần đi qua, đầu vào thay đổi với tốc độ $2\pi f \times \qty{1.0}{V}$. Trong $\qty{2}{\mu s}$, nó dịch $\qty{12.6}{mV}$ ở $\qty{1}{kHz}$ và $\qty{126}{mV}$ ở $\qty{10}{kHz}$. Trong lúc nhảy, đầu ra nằm yên ở mức giữa, nên đó là các sai số nhỏ nhất ở mỗi lần đi qua.

Bộ khuếch đại thuật toán dịch đầu ra với tốc độ bằng $2\pi f_\mathrm{GBW}$ nhân sai lệch, nên một sai lệch nhỏ cho một cú nhảy chậm. Ở $\qty{1}{kHz}$, sai lệch không bao giờ lớn tới mức chạm tốc độ biến thiên, và cú nhảy mất $\qty{7.6}{\mu s}$. Trong thời gian đó đầu vào dịch $2\pi \times \qty{1}{kHz} \times \qty{7.6}{\mu s} \times \qty{1.0}{V} = \qty{48}{mV}$, và mô hình cho $\qty{0.05}{V}$. Ở $\qty{10}{kHz}$, sai lệch lớn lên nhanh gấp mười. Bộ khuếch đại thuật toán sớm chạm tốc độ biến thiên của nó, và cú nhảy mất $\qty{2.6}{\mu s}$, gần thời gian nhỏ nhất. Đầu vào dịch $\qty{163}{mV}$, và mô hình kết thúc gần $\qty{0.17}{V}$. Đầu vào chạy nhanh gấp mười, nhưng cú nhảy chỉ mất một phần ba thời gian, nên sai số chỉ lớn gấp khoảng 3,5 lần.

(d) Khi cả hai tranzito ở ngưỡng dẫn, khoảng hở biến mất. Khi đó khối thuận chỉ hơi cong một chút gần mức giữa, và vòng chia chỗ cong ấy cho $1 + L$ như @eq:fbk-distortion cho biết. Bộ khuếch đại thuật toán không còn phải đưa đầu ra vượt qua $\qty{1.2}{V}$ nữa.
:::

::: answer exr:fbk-margin-table
(a) và (b) Xem lời giải. (c) $f_\mathrm{x} = 0{,}972f_\mathrm{u}$ và $76^\circ$; $f_\mathrm{x} = 0{,}786f_\mathrm{u}$ và $52^\circ$. (d) Xem lời giải.
:::

::: hint exr:fbk-margin-table
Với (a), hãy bình phương độ lớn: $\lvert L\rvert^2 = 1$ là một phương trình bậc hai theo $f^2$, và chỉ một nghiệm của nó dương. Với (b), pha của $L$ là $-90^\circ - \arctan(f/f_2)$. Với (d), hãy khai triển căn bậc hai khi $f_\mathrm{u}/f_2$ nhỏ hoặc lớn.
:::

::: solution exr:fbk-margin-table
(a) $\lvert L\rvert^2 = (f_\mathrm{u}/f)^2/(1 + f^2/f_2^2)$. Cho nó bằng 1 ta được $f^4/f_2^2 + f^2 - f_\mathrm{u}^2 = 0$, một phương trình bậc hai theo $f^2$. Nghiệm dương của nó là $f^2 = \tfrac{1}{2}f_2^2\left(\sqrt{1 + 4f_\mathrm{u}^2/f_2^2} - 1\right)$.

(b) Thừa số $1/\mathrm{i}$ cho $-90^\circ$, và cực cho $-\arctan(f/f_2)$. Tại $f_\mathrm{x}$, pha là $-90^\circ - \arctan(f_\mathrm{x}/f_2)$, và cộng thêm $180^\circ$ ta được độ dự trữ.

(c) Với $f_2 = 4f_\mathrm{u}$, $f_\mathrm{x}^2 = 8f_\mathrm{u}^2(\sqrt{1{,}25} - 1) = 0{,}944f_\mathrm{u}^2$, nên $f_\mathrm{x} = 0{,}972f_\mathrm{u}$ và $\varphi_\mathrm{m} = 90^\circ - \arctan 0{,}243 = 76^\circ$. Với $f_2 = f_\mathrm{u}$, $f_\mathrm{x}^2 = \tfrac{1}{2}(\sqrt{5} - 1)f_\mathrm{u}^2 = 0{,}618f_\mathrm{u}^2$, nên $f_\mathrm{x} = 0{,}786f_\mathrm{u}$ và $\varphi_\mathrm{m} = 90^\circ - \arctan 0{,}786 = 52^\circ$. Cả hai đều khớp với bảng.

(d) Khi $f_2 \ll f_\mathrm{u}$, căn bậc hai vào khoảng $2f_\mathrm{u}/f_2$, và $f^2 \approx f_\mathrm{u}f_2$. Khi $f_2 \gg f_\mathrm{u}$, $\sqrt{1 + \varepsilon} \approx 1 + \varepsilon/2$ với $\varepsilon = 4f_\mathrm{u}^2/f_2^2$, và $f^2 \approx f_\mathrm{u}^2$: cực ở xa không làm dời tần số cắt.
:::

::: answer exr:fbk-peak
(a) Xem lời giải. (b) 1,93. (c) Ít nhất $54^\circ$.
:::

::: solution exr:fbk-peak
(a) Đặt $\theta = \varphi_\mathrm{m} - 180^\circ$. Khi đó $1 + \mathrm{e}^{\mathrm{i}\theta} = \mathrm{e}^{\mathrm{i}\theta/2}\cdot 2\cos(\theta/2)$, có độ lớn $2\lvert\cos(\varphi_\mathrm{m}/2 - 90^\circ)\rvert = 2\sin(\varphi_\mathrm{m}/2)$. Vì $\lvert L\rvert = 1$, ta có $\lvert G\rvert = (1/\beta_\mathrm{f})/\lvert 1 + L\rvert$, chính là @eq:fbk-peak.

(b) $1/(2\sin 15^\circ) = 1{,}93$.

(c) $2\sin(\varphi_\mathrm{m}/2) \ge 1/1{,}1$ cho $\varphi_\mathrm{m}/2 \ge 27{,}0^\circ$, nên $\varphi_\mathrm{m} \ge 54^\circ$.
:::

::: answer exr:fbk-tia-bright
(a) $f_\mathrm{p} = \qty{36.7}{kHz}$, $f_\mathrm{x} = \qty{190}{kHz}$, $\varphi_\mathrm{m} = 11^\circ$, $Q = 5{,}2$, độ vọt lố 74 %. (b) $C_\mathrm{f} = \qty{13}{pF}$, dải thông $\qty{192}{kHz}$. (c) $\qty{171}{kHz}$.
:::

::: solution exr:fbk-tia-bright
(a) $f_\mathrm{p} = 1/(2\pi \times \qty{62}{kΩ} \times \qty{70}{pF}) = \qty{36.7}{kHz}$. Tần số cắt ở gần $\sqrt{f_\mathrm{u}f_\mathrm{p}} = \qty{192}{kHz}$; nghiệm đúng của @exr:fbk-margin-table cho $\qty{190}{kHz}$. Độ dự trữ là $90^\circ - \arctan(190/36{,}7) = 10{,}9^\circ$, và $Q = \sqrt{10^6/36\,700} = 5{,}2$. Với $\zeta = 1/(2Q)$, một bước nhảy vọt lố $\mathrm{e}^{-\pi\zeta/\sqrt{1 - \zeta^2}} = 74\,\%$. Điện trở nhỏ hơn đẩy cực thứ hai lên cao, nên vòng này tốt hơn vòng có độ dự trữ $2{,}7^\circ$ với $\qty{1}{MΩ}$, nhưng nó vẫn rung mạnh.

(b) $C_\mathrm{f} = \sqrt{\qty{70}{pF}/(2\pi \times \qty{62}{kΩ} \times \qty{1}{MHz})} = \qty{13.4}{pF}$. Dải thông là $1/(2\pi \times \qty{62}{kΩ} \times \qty{13.4}{pF}) = \qty{192}{kHz}$. Ở đây $C_\mathrm{f}$ bằng một phần năm $C_\mathrm{d}$, không nhỏ so với nó, nên độ dự trữ ra $56^\circ$ chứ không phải $53^\circ$.

(c) $1/(2\pi \times \qty{62}{kΩ} \times \qty{15}{pF}) = \qty{171}{kHz}$. Một $R_\mathrm{f}$ nhỏ hơn cần một $C_\mathrm{f}$ lớn hơn, và cho một dải thông rộng hơn.
:::

::: answer exr:fbk-wien-a
(a) $\qty{36.2}{kΩ}$. (b) $\qty{482}{Hz}$, $\qty{408}{Hz}$ và $\qty{442}{Hz}$. (c) $\qty{21}{kΩ}$.
:::

::: solution exr:fbk-wien-a
(a) $R = 1/(2\pi \times \qty{440}{Hz} \times \qty{10}{nF}) = \qty{36.2}{kΩ}$.

(b) Với $\qty{33}{kΩ}$, $f_0 = \qty{482}{Hz}$, cao hơn 9,6 %. Với $\qty{39}{kΩ}$, $f_0 = \qty{408}{Hz}$, thấp hơn 7,3 %. Với $\qty{36}{kΩ}$, $f_0 = \qty{442}{Hz}$, cao hơn 0,5 %: hơi cao một chút, nhưng vẫn nằm trong khoảng sai lệch của linh kiện.

(c) $K = 1 + R_\mathrm{f}/R_\mathrm{g} = 3{,}1$ cần $R_\mathrm{f} = 2{,}1R_\mathrm{g} = \qty{21}{kΩ}$, một giá trị của dãy E96, hoặc $\qty{20}{kΩ}$ nối tiếp với $\qty{1}{kΩ}$.
:::

::: answer exr:fbk-wien-start
(a) $\sigma = \qty{500}{s^{-1}}$, $\qty{28}{ms}$. (b) $\qty{50}{s^{-1}}$, $\qty{0.28}{s}$. (c) Từ 2,96 tới 3,04; không phải mạch nào cũng khởi động.
:::

::: solution exr:fbk-wien-start
(a) $\sigma = (3{,}1 - 3)/(2 \times \qty{0.10}{ms}) = \qty{500}{s^{-1}}$. Đầu ra đạt $\qty{1}{V}$ sau $\ln(10^6)/\sigma = 13{,}8/\qty{500}{s^{-1}} = \qty{28}{ms}$.

(b) $\sigma = \qty{50}{s^{-1}}$, và sự khởi động mất $\qty{0.28}{s}$, đủ lâu để nhận ra.

(c) Hệ số khuếch đại lớn nhất là $1 + 2 \times 1{,}01/0{,}99 = 3{,}04$, và nhỏ nhất là $1 + 2 \times 0{,}99/1{,}01 = 2{,}96$. Các mạch dao động có $K$ dưới 3 không bao giờ khởi động; các mạch có $K$ trên 3 lớn lên cho tới khi các mức nguồn cắt mất đỉnh sóng. Một bóng đèn hay hai điốt làm hệ số khuếch đại phụ thuộc vào độ lớn của đầu ra. Hệ số khuếch đại được đặt trên 3 khi hàm sin còn nhỏ, nên mạch nào cũng khởi động. Nó giảm về đúng 3 khi đầu ra lớn lên, nên biên độ ổn định ở dưới các mức nguồn.
:::

::: answer exr:fbk-ladder
(a) tới (c) Xem lời giải. (d) Tại $f_0 = 1/(2\pi\sqrt{6}\,RC)$, nơi $1/29$ của đầu ra tới được điện trở thứ ba, bị lộn ngược.
:::

::: hint exr:fbk-ladder
Mỗi bước đi xuống thang làm hai việc. Dòng điện qua một tụ điện nâng hiệu điện thế lên một lượng bằng $Z$ nhân dòng điện ấy, và điện trở ở nút mới thêm vào dòng riêng của nó, $v/R$. Hãy giữ hiệu điện thế và dòng điện của mỗi nút thành một cặp.
:::

::: solution exr:fbk-ladder
(a) Tụ điện thứ ba mang dòng $i_3$ của điện trở thứ ba, nên $v_2 = v_3 + i_3Z = v_3(1 - \mathrm{i}x)$. Điện trở thứ hai chịu hiệu điện thế $v_2$, nên tụ điện thứ hai mang dòng $i_2 = i_3 + v_2/R = (v_3/R)(2 - \mathrm{i}x)$.

(b) Khi đó $v_1 = v_2 + i_2Z = v_3[(1 - \mathrm{i}x) - \mathrm{i}x(2 - \mathrm{i}x)] = v_3(1 - x^2 - 3\mathrm{i}x)$. Điện trở thứ nhất thêm vào $v_1/R$, nên $i_1 = (v_3/R)(3 - x^2 - 4\mathrm{i}x)$. Ở đầu ra
$$ v_\mathrm{out} = v_1 + i_1Z = v_3\left[1 - x^2 - 3\mathrm{i}x - \mathrm{i}x(3 - x^2 - 4\mathrm{i}x)\right] = v_3\left[1 - 5x^2 - \mathrm{i}(6x - x^3)\right] . $$
Tỉ số $\beta_\mathrm{f} = v_3/v_\mathrm{out}$ là nghịch đảo của nó, như trong @ex:fbk-phase-shift.

(c) $x = 0$ là giới hạn tần số cao. Khi đó các tụ điện là những chỗ nối tắt, mọi nút đều ở hiệu điện thế của đầu ra, và tỉ số bằng 1, đúng như công thức cho.

(d) Pha bằng $180^\circ$ ở chỗ phần ảo triệt tiêu, tại $x^2 = 6$, tức $f_0 = 1/(2\pi\sqrt{6}\,RC)$. Ở đó $v_\mathrm{out}/v_3 = 1 - 30 = -29$, nên điện trở thứ ba nhận $1/29$ của đầu ra, với dấu bị đảo.
:::

::: answer exr:fbk-howl-closer
(a) $\tau = \qty{2.33}{ms}$; các cao độ cách nhau khoảng $\qty{400}{Hz}$, so với $1/\tau = \qty{429}{Hz}$. (b) 1,21; 1,31 và 1,17; $\qty{2567}{Hz}$ rú, sau 3,7 lượt. (c) $\qty{2171}{Hz}$, lâu gấp 1,4 lần. (d) $K < 0{,}80$.
:::

::: solution exr:fbk-howl-closer
(a) $\tau = \qty{0.80}{m}/(\qty{343}{m/s}) = \qty{2.33}{ms}$, và $1/\tau = \qty{429}{Hz}$. Các cao độ cách nhau 396 và $\qty{402}{Hz}$: dải thông kéo chúng dồn về phía đỉnh của nó, như ở $\qty{1.0}{m}$.

(b) Vòng có $K/d = 1{,}3125$ ở đỉnh. Ở $\qty{2567}{Hz}$, $Q(f/f_\mathrm{s} - f_\mathrm{s}/f) = 0{,}079$, và $\lvert L\rvert = 1{,}3125/\sqrt{1{,}006} = 1{,}308$. Tương tự, $\qty{2171}{Hz}$ cho 1,208 và $\qty{2969}{Hz}$ cho 1,165. Cả ba đều lớn hơn 1, nhưng $\qty{2567}{Hz}$ lớn lên nhanh nhất và rú. Nó lớn lên $\mathrm{e}$ lần sau $1/\ln 1{,}308 = 3{,}7$ lượt, tức $\qty{8.7}{ms}$.

(c) Cao độ lớn kế tiếp là $\qty{2171}{Hz}$, với 1,208. Nó cần $1/\ln 1{,}208 = 5{,}3$ lượt, tức $\qty{12}{ms}$, để lớn lên $\mathrm{e}$ lần, lâu gấp 1,4 lần. Hội trường vẫn rú, chỉ thấp hơn một chút. Bộ lọc chặn làm tiếng rú dời đi; giảm hệ số khuếch đại mới chặn được nó.

(d) Không cao độ nào được có $\lvert L\rvert \ge 1$. Lớn nhất là cao độ ở $\qty{2567}{Hz}$, nên $K$ phải giảm xuống dưới $1{,}05/1{,}308 = 0{,}80$. Vì dải thông không bao giờ cho qua nhiều hơn mức đỉnh của nó, $K < d = 0{,}80$ là một quy tắc an toàn ở khoảng cách này.
:::

::: answer exr:fbk-schmitt-design
(a) $\beta_\mathrm{f} = 0{,}0606$. (b) $\qty{155}{kΩ}$; $\qty{150}{kΩ}$. (c) $\qty{2.655}{V}$ và $\qty{2.345}{V}$, khoảng hở $\qty{0.309}{V}$.
:::

::: solution exr:fbk-schmitt-design
(a) Đầu ra dao động trong khoảng $\qty{4.95}{V}$, nên @eq:fbk-schmitt đòi hỏi $\beta_\mathrm{f} = \qty{0.30}{V}/\qty{4.95}{V} = 0{,}0606$.

(b) $\beta_\mathrm{f} = R_1/(R_1 + R_2)$ cho $R_2 = R_1(1/\beta_\mathrm{f} - 1) = \qty{10}{kΩ} \times 15{,}5 = \qty{155}{kΩ}$. Giá trị gần nhất của dãy E12 là $\qty{150}{kΩ}$.

(c) Giờ đây $\beta_\mathrm{f} = 10/160 = 0{,}0625$. Hai ngưỡng là $\qty{2.5}{V} \pm 0{,}0625 \times \qty{2.475}{V}$, tức $\qty{2.655}{V}$ và $\qty{2.345}{V}$, và khoảng hở là $\qty{0.309}{V}$, rộng hơn yêu cầu 3 %.
:::

::: answer exr:fbk-relaxation-duty
(a) $\qty{3.49}{V}$ và $\qty{1.01}{V}$. (b) $0{,}980RC$ ở mức cao và $1{,}255RC$ ở mức thấp. (c) $\qty{448}{Hz}$, ở mức cao trong 44 % mỗi chu kì.
:::

::: solution exr:fbk-relaxation-duty
(a) Đầu ra cao hơn mức tham chiếu $\qty{2.975}{V}$ khi ở mức cao, và thấp hơn nó $\qty{1.975}{V}$ khi ở mức thấp. Lấy một nửa mỗi giá trị, ta được $V_\mathrm{T+} = \qty{3.4875}{V}$ và $V_\mathrm{T-} = \qty{1.0125}{V}$.

(b) Khi đầu ra ở mức cao, $C$ nạp về phía $\qty{4.975}{V}$, từ $V_\mathrm{T-}$ tới $V_\mathrm{T+}$: $t_1 = RC\ln(3{,}9625/1{,}4875) = 0{,}980RC$. Khi đầu ra ở mức thấp, $C$ phóng về phía $\qty{0.025}{V}$, từ $V_\mathrm{T+}$ tới $V_\mathrm{T-}$: $t_2 = RC\ln(3{,}4625/0{,}9875) = 1{,}255RC$.

(c) $T = 2{,}234RC = \qty{2.234}{ms}$, nên $f = \qty{448}{Hz}$, và đầu ra ở mức cao trong $0{,}980/2{,}234 = 44$ % mỗi chu kì. @eq:fbk-relaxation giả thiết rằng đầu ra dao động đều hai bên mức tham chiếu. Ở đây tụ điện đi cùng một quãng $\qty{2.475}{V}$ theo cả hai chiều. Nhưng mức cao của đầu ra nằm cách ngưỡng trên $\qty{1.49}{V}$, còn mức thấp chỉ cách ngưỡng dưới $\qty{0.99}{V}$. Vì thế quá trình nạp kết thúc trên một đoạn dốc hơn của cung so với quá trình phóng, và mất ít thời gian hơn. Tần số chỉ lệch 1,7 %, nhưng sóng vuông không còn đều nữa.
:::

::: answer exr:fbk-hc14-spread
(a) $\qty{12.2}{kHz}$. (b) $\qty{28.0}{kHz}$ và $\qty{4.90}{kHz}$. (c) Chỉ được với từng vi mạch một; mạch 555 có các ngưỡng cố định ở một phần ba và hai phần ba nguồn.
:::

::: solution exr:fbk-hc14-spread
(a) $RC = \qty{0.1}{ms}$ và $T = 0{,}818RC = \qty{81.8}{\mu s}$, nên $f = \qty{12.2}{kHz}$.

(b) Khoảng hở hẹp nhất quanh điểm giữa, $\qty{2.5}{V}$ và $\qty{2.1}{V}$, cho $T = 0{,}357RC$ và $\qty{28.0}{kHz}$. Khoảng hở rộng nhất, $\qty{3.13}{V}$ và $\qty{1.03}{V}$, cho $T = 2{,}04RC$ và $\qty{4.90}{kHz}$.

(c) Một biến trở tinh chỉnh có thể chỉnh tay từng vi mạch về $\qty{12}{kHz}$, nhưng nó phải chỉnh được trong khoảng gần sáu lần, và giá trị đã chỉnh chỉ đúng cho vi mạch đó. Mạch 555 lấy các ngưỡng từ một cầu chia gồm ba điện trở bằng nhau. Vì thế cùng các giá trị $R_\mathrm{A}$, $R_\mathrm{B}$ và $C$ cho cùng một tần số ở mọi vi mạch, trong phạm vi dung sai của linh kiện.
:::

::: answer exr:fbk-555-blink
(a) $R_\mathrm{B} = \qty{28.9}{kΩ}$ và $R_\mathrm{A} = \qty{14.4}{kΩ}$; $\qty{27}{kΩ}$ và $\qty{15}{kΩ}$. (b) $t_\mathrm{H} = \qty{0.291}{s}$, $t_\mathrm{L} = \qty{0.187}{s}$, $f = \qty{2.09}{Hz}$. (c) Từ $\qty{1.74}{Hz}$ tới $\qty{2.61}{Hz}$.
:::

::: solution exr:fbk-555-blink
(a) $t_\mathrm{L} = R_\mathrm{B}C\ln 2$ cho $R_\mathrm{B} = \qty{0.2}{s}/(\qty{10}{\mu F} \times 0{,}693) = \qty{28.9}{kΩ}$. $t_\mathrm{H} = (R_\mathrm{A} + R_\mathrm{B})C\ln 2$ cho $R_\mathrm{A} + R_\mathrm{B} = \qty{43.3}{kΩ}$, nên $R_\mathrm{A} = \qty{14.4}{kΩ}$. Các giá trị gần nhất của dãy là $\qty{27}{kΩ}$ và $\qty{15}{kΩ}$.

(b) $t_\mathrm{H} = \qty{42}{kΩ} \times \qty{10}{\mu F} \times 0{,}693 = \qty{0.291}{s}$ và $t_\mathrm{L} = \qty{27}{kΩ} \times \qty{10}{\mu F} \times 0{,}693 = \qty{0.187}{s}$. Chu kì là $\qty{0.478}{s}$, và $f = \qty{2.09}{Hz}$.

(c) Tần số tỉ lệ với $1/C$. Khi $C$ lớn hơn 20 %, nó bằng $\qty{2.09}{Hz}/1{,}2 = \qty{1.74}{Hz}$, và khi $C$ nhỏ hơn 20 %, nó bằng $\qty{2.09}{Hz}/0{,}8 = \qty{2.61}{Hz}$. Với một đèn nhấp nháy, điều đó không quan trọng.
:::

::: answer exr:fbk-555-diode
(a) Xem lời giải. (b) $t_\mathrm{H} = 0{,}811R_\mathrm{A}C$, lớn hơn $R_\mathrm{A}C\ln 2$ 17 %. (c) $R_\mathrm{A} = \qty{5.81}{kΩ}$.
:::

::: solution exr:fbk-555-diode
(a) Khi khóa xả ngắt, chân 7 được $R_\mathrm{A}$ kéo lên và điốt dẫn từ chân 7 vào $C$. Điốt mang gần hết dòng nạp, và $R_\mathrm{B}$ mắc cạnh nó góp thêm rất ít. Khi khóa xả đóng, chân 7 nằm gần đất, thấp hơn tụ điện, nên điốt bị khóa và $C$ chỉ phóng qua $R_\mathrm{B}$. Nếu không có sụt áp, $t_\mathrm{H} = R_\mathrm{A}C\ln 2$ và $t_\mathrm{L} = R_\mathrm{B}C\ln 2$, bằng nhau khi $R_\mathrm{A} = R_\mathrm{B}$.

(b) Khi có sụt áp, $C$ nạp về phía $V_\mathrm{CC} - \qty{0.6}{V} = \qty{8.4}{V}$, từ $\qty{3}{V}$ tới $\qty{6}{V}$. Vậy $t_\mathrm{H} = R_\mathrm{A}C\ln(5{,}4/2{,}4) = R_\mathrm{A}C\ln 2{,}25 = 0{,}811R_\mathrm{A}C$, lớn hơn $R_\mathrm{A}C\ln 2$ 17 %.

(c) Hai thời gian bằng nhau khi $0{,}811R_\mathrm{A} = 0{,}693R_\mathrm{B}$, nên $R_\mathrm{A} = \qty{6.8}{kΩ} \times 0{,}855 = \qty{5.81}{kΩ}$. Trong thực tế, một điện trở $\qty{5.6}{kΩ}$ nối với một biến trở tinh chỉnh nhỏ là đủ.
:::

::: answer exr:fbk-555-control
(a) Xem lời giải. (b) $\qty{1363}{Hz}$, $\qty{988}{Hz}$ và $\qty{793}{Hz}$. (c) Trong còi hụ và chuông báo động; các ngưỡng không còn là những phần của nguồn nữa.
:::

::: hint exr:fbk-555-control
Lặp lại @der:fbk-555 với hai ngưỡng $V_\mathrm{c}$ và $V_\mathrm{c}/2$. Khi tụ phóng, hiệu điện thế vẫn giảm còn một nửa.
:::

::: solution exr:fbk-555-control
(a) Khi đầu ra ở mức cao, $C$ nạp về phía $V_\mathrm{CC}$, từ $V_\mathrm{c}/2$ tới $V_\mathrm{c}$. Quãng còn phải đi co lại từ $V_\mathrm{CC} - V_\mathrm{c}/2$ còn $V_\mathrm{CC} - V_\mathrm{c}$, và điều đó cho $t_\mathrm{H}$ của đề bài. Khi đầu ra ở mức thấp, $C$ phóng về phía đất, từ $V_\mathrm{c}$ tới $V_\mathrm{c}/2$. Hiệu điện thế giảm còn một nửa, dù $V_\mathrm{c}$ bằng bao nhiêu, nên $t_\mathrm{L} = R_\mathrm{B}C\ln 2$ như trước.

(b) $t_\mathrm{L} = \qty{0.471}{ms}$. Với $V_\mathrm{c} = \qty{4}{V}$, $t_\mathrm{H} = \qty{0.78}{ms} \times \ln(7/5) = \qty{0.262}{ms}$ và $f = \qty{1363}{Hz}$. Với $\qty{6}{V}$, $\ln 2$ trở lại, $t_\mathrm{H} = \qty{0.541}{ms}$ và $f = \qty{988}{Hz}$. Với $\qty{7}{V}$, $t_\mathrm{H} = \qty{0.78}{ms} \times \ln(5{,}5/2) = \qty{0.789}{ms}$ và $f = \qty{793}{Hz}$.

(c) Một cao độ lên xuống liên tục là tiếng của còi hụ, của chuông báo động hay của đồ chơi. Hai mạch 555 tạo ra nó: một mạch chậm điều khiển chân điều khiển của một mạch nhanh. Nguồn bị triệt tiêu khỏi @eq:fbk-555 vì cả hai ngưỡng đều là những phần của nó. Một $V_\mathrm{c}$ cố định phá vỡ điều đó, và giờ đây $t_\mathrm{H}$ phụ thuộc vào $V_\mathrm{CC}$ qua tỉ số ở câu (a).
:::

::: answer exr:fbk-lab-electrolytic
(a) Có: khoảng cho phép là từ $\qty{82}{Hz}$ tới $\qty{123}{Hz}$ với các giá trị ghi trên linh kiện, và khóa xả hạ nó xuống 1,7 %, còn khoảng $\qty{81}{Hz}$. (b) $\qty{1.19}{\mu F}$; có. (c) Độ nghiêng làm dịch các mức, chứ không làm dịch thời điểm nhảy.
:::

::: solution exr:fbk-lab-electrolytic
(a) Với $\pm 20$ %, @eq:fbk-555 cho từ $\qty{98.6}{Hz}/1{,}2 = \qty{82.2}{Hz}$ tới $\qty{98.6}{Hz}/0{,}8 = \qty{123}{Hz}$. Khóa xả hạ mọi tần số xuống 1,7 %, nên đầu dưới vào khoảng $\qty{80.8}{Hz}$, và $\qty{81.5}{Hz}$ nằm trong khoảng đó. Tụ điện lớn hơn giá trị ghi chừng 19 %, vẫn trong dung sai của nó.

(b) $T = t_\mathrm{H}(1 + t_\mathrm{L}/t_\mathrm{H})$ và $t_\mathrm{H} = (R_\mathrm{A} + R_\mathrm{B})C\ln 2$, nên
$$ C = \frac{1}{f\,(R_\mathrm{A} + R_\mathrm{B})\ln 2\,(1 + t_\mathrm{L}/t_\mathrm{H})} = \frac{1}{\qty{81.5}{Hz} \times \qty{7.786}{kΩ} \times 0.693 \times 1.904} = \qty{1.19}{\mu F} . $$
Đồng hồ đọc được $\qty{1.21}{\mu F}$, chính xác tới khoảng $\pm\qty{0.04}{\mu F}$, nên hai giá trị khớp nhau.

(c) Tụ ghép của card âm thanh làm các đoạn phẳng suy giảm dần về không, nhưng nó cho một bước nhảy nhanh đi qua trọn vẹn. Mỗi sườn vẫn là một bước nhảy $\qty{0.66}{V}$, được mạch 555 thực hiện trong một phần nhỏ của micrô giây, vào cùng thời điểm như trước. Điểm giữa của hai mức ngay trước và ngay sau sườn rơi vào đúng thời điểm đó, dù độ nghiêng đã làm gì với các mức.
:::
