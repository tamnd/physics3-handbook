---
title: Lời giải
source: content/E2-electronics/05-operational-amplifiers/solutions.md
source_hash: "995967a0"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:opa-ready
1. Dòng điện là $\qty{2.2}{V}/\qty{110}{kΩ} = \qty{20}{\mu A}$, nên điện trở $\qty{10}{kΩ}$ có $\qty{0.20}{V}$ trên nó.
2. $V_\mathrm{Th} = \qty{2.5}{V}$ và $R_\mathrm{Th} = \qty{100}{kΩ} \parallel \qty{100}{kΩ} = \qty{50}{kΩ}$. Khi có tải, điểm giữa còn giữ được $\qty{2.5}{V} \times \qty{10}{kΩ}/\qty{60}{kΩ} = \qty{0.417}{V}$.
3. $\qty{1.5}{\mu A}$ ở $\qty{20}{lx}$ và $\qty{37.5}{\mu A}$ ở $\qty{500}{lx}$.
4. $1/(2\pi \times \qty{1.0}{MΩ} \times \qty{10}{pF}) = \qty{15.9}{kHz}$.
:::

::: answer chk:opa-ideal
1. $\qty{4.9}{V}/200\,000 = \qty{24.5}{\mu V}$.
2. $\beta_\mathrm{f} = 4{,}7/51{,}7 = 0{,}0909$, và hệ số khuếch đại lí tưởng là $1/\beta_\mathrm{f} = 11$. Với $A_0\beta_\mathrm{f} = 2280$, hệ số khuếch đại thấp đi $1/2281 = 4{,}4 \times 10^{-4}$, tức 0,044 %.
3. Giờ đây hồi tiếp là hồi tiếp dương. Nếu đầu ra tăng, đầu vào không đảo tăng theo, và đầu ra còn tăng nữa. Đầu ra chạy tới một trong hai nguồn và nằm yên ở đó cho tới khi đầu vào vượt qua một ngưỡng mới.
4. (a) Không: không có hồi tiếp, đầu ra nằm kẹt ở một trong hai nguồn. (b) Có: đầu ra được đòi hỏi là $11 \times \qty{0.30}{V} = \qty{3.3}{V}$, nằm trong dải của nó. (c) Không: $\qty{6.6}{V}$ cao hơn nguồn nuôi, nên đầu ra dừng ở $\qty{4.975}{V}$ và hai đầu vào tách khỏi nhau.
:::

::: answer chk:opa-amplifiers
1. $R_\mathrm{in} = \qty{22}{kΩ}$ và $R_\mathrm{f} = 4{,}7 \times \qty{22}{kΩ} = \qty{103}{kΩ}$, chẳng hạn $\qty{100}{kΩ}$ nối tiếp $\qty{3.3}{kΩ}$. Từ một nguồn $\qty{2.2}{kΩ}$, hệ số khuếch đại là $-\qty{103.3}{kΩ}/\qty{24.2}{kΩ} = -4{,}27$.
2. $G = 1 + 39/10 = 4{,}9$. Đầu ra được phép dịch $\qty{2.475}{V}$ khỏi $V_\mathrm{ref}$, nên biên độ đầu vào được phép tới $\qty{2.475}{V}/4{,}9 = \qty{0.51}{V}$.
3. Với $R_\mathrm{f} = R_i/3$ cho mỗi đầu vào, $v_\mathrm{out} = -(v_1 + v_2 + v_3)/3$: trừ trung bình cộng của ba đầu vào.
4. Đầu ra là $V_\mathrm{ref} + 10 \times (\qty{2.51}{V} - \qty{2.50}{V}) = \qty{2.60}{V}$.
:::

::: answer chk:opa-tia
1. Ở $\qty{100}{lx}$, điốt cho $\qty{7.5}{\mu A}$, và đầu ra là $\qty{7.5}{\mu A} \times \qty{220}{kΩ} = \qty{1.65}{V}$. Đầu ra dừng ở $\qty{4.975}{V}/\qty{220}{kΩ} = \qty{22.6}{\mu A}$, tức $\qty{300}{lx}$.
2. $\qty{300}{lx}$ cho $\qty{22.5}{\mu A}$, nên $R_\mathrm{f} \le \qty{4.5}{V}/\qty{22.5}{\mu A} = \qty{200}{kΩ}$. Giá trị E12 ngay dưới là $\qty{180}{kΩ}$, cho $\qty{4.05}{V}$. Một bước $\qty{4.9}{mV}$ khi đó ứng với $\qty{27}{nA}$, tức $\qty{0.36}{lx}$.
3. Bộ khuếch đại giữ hiệu điện thế trên điốt ở không, bất kể ánh sáng. Điện dung của điốt giữ nguyên điện tích, nên không cần dòng điện nào để nạp nó. Với một điện trở đứng riêng, hiệu điện thế trên điốt thay đổi theo ánh sáng, và điện tích của điện dung phải chạy qua điện trở.
4. $C_\mathrm{f} = 1/(2\pi \times \qty{1.0}{MΩ} \times \qty{1.0}{kHz}) = \qty{159}{pF}$; giá trị E12 $\qty{150}{pF}$ cho $\qty{1.06}{kHz}$. Sự nhấp nháy ở $\qty{100}{Hz}$ đi qua với hệ số $0{,}996$, nên vẫn thấy được.
:::

::: answer chk:opa-integrator
1. $RC = \qty{47}{ms}$, nên độ dốc là $-\qty{0.50}{V}/\qty{47}{ms} = -\qty{10.6}{V/s}$. Đầu ra giảm $\qty{2.475}{V}$ trong $\qty{0.23}{s}$.
2. $1/(2\pi \times \qty{1}{kHz} \times \qty{1.0}{ms}) = 0{,}159$. Hệ số khuếch đại bằng 1 ở $1/(2\pi RC) = \qty{159}{Hz}$.
3. Dịch $(1 + R_\mathrm{p}/R)V_\mathrm{OS} = 101 \times \qty{2.0}{mV} = \qty{0.20}{V}$.
4. $R/R_\mathrm{s} = 10$, đạt được trên $1/(2\pi R_\mathrm{s}C) = \qty{1.59}{kHz}$.
:::

::: answer chk:opa-filters
1. $f_\mathrm{in} = 1/(2\pi \times \qty{4.7}{ms}) = \qty{33.9}{Hz}$ và $f_\mathrm{f} = 1/(2\pi \times \qty{47}{\mu s}) = \qty{3.39}{kHz}$. Hệ số khuếch đại trong dải gần bằng $R_\mathrm{f}/R_\mathrm{in} = 10$, tức $20$ dB.
2. $f_0 = 1/(2\pi \times \qty{10}{kΩ} \times \qty{10}{nF}) = \qty{1.59}{kHz}$ và $Q = \tfrac{1}{2}\sqrt{1} = 0{,}5$. Chỗ gãy này mềm hơn chỗ gãy của bộ lọc Butterworth, có $Q = 0{,}707$.
3. $C_1 = 2C_2 = \qty{9.4}{nF}$. Giá trị E12 $\qty{10}{nF}$ cho $Q = \tfrac{1}{2}\sqrt{10/4{,}7} = 0{,}729$.
4. Đầu ra của một tầng tích cực lấy từ bộ khuếch đại thuật toán, và nó giữ đầu ra ấy dù tầng sau lấy bao nhiêu dòng điện. Đầu ra của một bộ lọc RC là điểm giữa của một cầu chia áp. Bộ lọc sau lấy dòng điện từ đó, và làm đáp ứng của nó thay đổi.
:::

::: answer chk:opa-real
1. $\beta_\mathrm{f} = 10/57 = 0{,}175$, nên $f_\mathrm{c} = 0{,}175 \times \qty{1}{MHz} = \qty{175}{kHz}$.
2. $f_\mathrm{c} = \qty{1}{MHz}/50 = \qty{20}{kHz}$, nên hệ số khuếch đại là $50/\sqrt{1 + 0{,}75^2} = 40{,}0$.
3. $V_\mathrm{p} = S/(2\pi f) = \qty{4.8}{V}$ ở $\qty{20}{kHz}$, lớn hơn mức mà nguồn $\qty{5}{V}$ cho phép, nên ở đó tốc độ biến thiên không giới hạn gì. Ở $\qty{100}{kHz}$, nó là $\qty{0.95}{V}$.
4. Có. Các đầu vào làm việc từ $\qty{2.5}{V}$ tới $\qty{8.5}{V}$ và đầu ra từ $\qty{0.5}{V}$ tới $\qty{10.8}{V}$, và $\qty{6}{V}$ nằm trong cả hai khoảng. Đầu ra có thể dao động $\qty{4.8}{V}$ về mỗi phía, bị giới hạn ở phía trên. Một đầu vào không đảo có thể dịch $\qty{2.5}{V}$ về mỗi phía.
:::

## Bài tập

::: answer exr:opa-window
(a) $A_0 = 10^5$. (b) $\qty{32}{\mu V}$. (c) 62 cửa sổ.
:::

::: solution exr:opa-window
(a) $A_0 = 10^{100/20} = 100\,000$.

(b) Đầu ra đi được trên $\qty{3.3}{V} - 2 \times \qty{0.05}{V} = \qty{3.2}{V}$. Cửa sổ rộng $\qty{3.2}{V}/100\,000 = \qty{32}{\mu V}$.

(c) $\qty{2}{mV}/\qty{32}{\mu V} = 62$. Không có hồi tiếp, riêng điện áp lệch cũng đủ giữ đầu ra ở một trong hai nguồn, và không ai nói trước được là nguồn nào.
:::

::: answer exr:opa-a0-needed
(a) Xem lời giải. (b) $A_0 \ge 99\,900$, tức 100 dB. Chiếc điển hình đáp ứng được (0,025 %); chiếc kém nhất thì không (0,40 %). (c) $2{,}8 \times 10^{-6}$ của hệ số khuếch đại.
:::

::: solution exr:opa-a0-needed
(a) Theo @eq:opa-loop, $G\beta_\mathrm{f} = A_0\beta_\mathrm{f}/(1 + A_0\beta_\mathrm{f})$. Vậy $1 - G\beta_\mathrm{f} = 1/(1 + A_0\beta_\mathrm{f})$, không cần gần đúng nào. Khi $A_0\beta_\mathrm{f}$ lớn, nó gần bằng $1/(A_0\beta_\mathrm{f})$.

(b) Sai số phải không quá $10^{-3}$, nên $1 + A_0\beta_\mathrm{f} \ge 1000$. Với $\beta_\mathrm{f} = 1/100$, $A_0 \ge 999 \times 100 = 99\,900$, tức 100 dB. Chiếc MCP6002 điển hình, $398\,000$, cho sai số $1/(1 + 3981) = 0{,}025\,\%$ và đáp ứng được. Chiếc kém nhất, $25\,100$, cho $1/(1 + 251) = 0{,}40\,\%$ và không đáp ứng được.

(c) $\mathrm{d}G/\mathrm{d}A_0 = [(1 + A_0\beta_\mathrm{f}) - A_0\beta_\mathrm{f}]/(1 + A_0\beta_\mathrm{f})^2 = 1/(1 + A_0\beta_\mathrm{f})^2$. Chia cho $G = A_0/(1 + A_0\beta_\mathrm{f})$: $\mathrm{d}G/G = (\mathrm{d}A_0/A_0)/(1 + A_0\beta_\mathrm{f})$. Trong @ex:opa-sixteen, $A_0\beta_\mathrm{f} = 36\,200$ với chiếc điển hình. Khi $A_0$ thay đổi 10 %, $G$ thay đổi $0{,}10/36\,200 = 2{,}8 \times 10^{-6}$. Vòng hồi tiếp chia mọi thay đổi của vi mạch cho $1 + A_0\beta_\mathrm{f}$.
:::

::: answer exr:opa-inverting-design
(a) $R_\mathrm{in} = \qty{10}{kΩ}$, $R_\mathrm{f} = \qty{220}{kΩ}$. (b) $-20{,}8$. (c) Từ $-21{,}6$ đến $-22{,}4$. (d) $\qty{0.11}{V}$.
:::

::: solution exr:opa-inverting-design
(a) Tỉ số 22 đòi $R_\mathrm{f} = 22R_\mathrm{in}$. Với $R_\mathrm{in} = \qty{4.7}{kΩ}$, điện trở hồi tiếp sẽ là $\qty{103}{kΩ}$, không phải một giá trị E12. Với $R_\mathrm{in} = \qty{10}{kΩ}$, $R_\mathrm{f} = \qty{220}{kΩ}$ là một giá trị E12, và điện trở vào $\qty{10}{kΩ}$ thoả giới hạn.

(b) Nguồn cộng điện trở của nó vào $R_\mathrm{in}$: $G = -\qty{220}{kΩ}/\qty{10.6}{kΩ} = -20{,}8$, thấp đi 6 %.

(c) Tỉ số lớn nhất là $22 \times 1{,}01/0{,}99 = 22{,}4$, và nhỏ nhất là $22 \times 0{,}99/1{,}01 = 21{,}6$.

(d) Đầu ra được phép dịch $\qty{2.475}{V}$ khỏi $V_\mathrm{ref}$, nên biên độ đầu vào được phép tới $\qty{2.475}{V}/22 = \qty{0.11}{V}$.
:::

::: answer exr:opa-mixer
(a) $\qty{22}{kΩ}$, $\qty{4.7}{kΩ}$, $\qty{47}{kΩ}$. (b) Chính ba điện trở ấy. (c) Không: các đỉnh cộng lại thành $\qty{3.07}{V}$. $R_\mathrm{f} = \qty{33}{kΩ}$ cho $\qty{2.15}{V}$. (d) Không.
:::

::: solution exr:opa-mixer
(a) Mỗi đầu vào cần hệ số khuếch đại bằng $\qty{1.0}{V}$ chia cho biên độ của nó, và điện trở của nó bằng $R_\mathrm{f}$ chia cho hệ số khuếch đại ấy. Đàn phím cần hệ số khuếch đại 2, nên $\qty{23.5}{kΩ}$, và $\qty{22}{kΩ}$ cho $\qty{1.07}{V}$. Tầng micrô cần 10, nên $\qty{4.7}{kΩ}$ và $\qty{1.00}{V}$. Điện thoại cần 1, nên $\qty{47}{kΩ}$ và $\qty{1.00}{V}$.

(b) Mỗi nguồn thấy điện trở của nó nối tới đất ảo, tức $\qty{22}{kΩ}$, $\qty{4.7}{kΩ}$ và $\qty{47}{kΩ}$.

(c) Đầu ra được phép dịch $\qty{2.475}{V}$ khỏi $V_\mathrm{ref}$. Ba đỉnh cộng lại thành $\qty{1.07}{V} + \qty{1.00}{V} + \qty{1.00}{V} = \qty{3.07}{V}$, nên bản trộn bị xén khi chúng gặp nhau. Mọi hệ số khuếch đại đều tỉ lệ với $R_\mathrm{f}$, nên $R_\mathrm{f}$ lớn nhất là $\qty{47}{kΩ} \times 2{,}475/3{,}07 = \qty{37.9}{kΩ}$. Giá trị E12 $\qty{33}{kΩ}$ đưa các đỉnh về $\qty{0.75}{V}$, $\qty{0.70}{V}$ và $\qty{0.70}{V}$, tổng cộng $\qty{2.15}{V}$.

(d) Không. Nút của ba điện trở vẫn ở $V_\mathrm{ref}$, dù có điện thoại hay không. Dòng điện của đàn phím trong cả hai trường hợp đều bằng hiệu điện thế của nó chia cho $\qty{22}{kΩ}$, và phần của nó ở đầu ra cũng vậy. Không có bộ khuếch đại thuật toán, ba nguồn nối qua điện trở vào một điểm sẽ mỗi nguồn làm thay đổi điểm đó, và rút một nguồn ra sẽ làm thay đổi các nguồn kia.
:::

::: answer exr:opa-ph-meter
(a) $1/21$, tức 4,8 %. (b) $0{,}003$ pH do dòng phân cực, $0{,}08$ pH do điện áp lệch ở $\qty{25}{°C}$. (c) Điện áp lệch. (d) Nối điện cực so sánh với $V_\mathrm{ref} = \qty{2.5}{V}$.
:::

::: solution exr:opa-ph-meter
(a) Theo @eq:ckt-meter-reading, đồng hồ đọc được $10/(200 + 10) = 1/21$ của hiệu điện thế. Một đơn vị pH chỉ hiện thành $\qty{2.8}{mV}$. Tệ hơn, điện trở của điện cực thay đổi theo nhiệt độ và tuổi của nó, nên tỉ lệ ấy thậm chí không biết được.

(b) Dòng phân cực chạy qua $\qty{200}{MΩ}$ của điện cực và tạo ra $\qty{1}{pA} \times \qty{200}{MΩ} = \qty{0.2}{mV}$, tức $0{,}2/59{,}2 = 0{,}003$ pH. Ở $\qty{85}{°C}$ nó sẽ là $\qty{3.8}{mV}$, khoảng $0{,}06$ pH, nên phần điện tử cần được giữ mát. Điện áp lệch tới $\qty{4.5}{mV}$ ứng với $4{,}5/59{,}2 = 0{,}08$ pH.

(c) Cả hai đều là hiệu điện thế không đổi, nên một số đọc trong dung dịch đệm có pH đã biết, chẳng hạn 7,00, đo được tổng của chúng và loại bỏ nó. Dòng phân cực thay đổi theo nhiệt độ, nên việc hiệu chuẩn chỉ đúng ở nhiệt độ lúc hiệu chuẩn. Dùng dung dịch đệm ở hai giá trị pH thì xác định được cả độ dốc.

(d) Nối điện cực so sánh, nửa kia của pin đo, với $V_\mathrm{ref} = \qty{2.5}{V}$ lấy từ nửa kia của MCP6002, và nối điện cực thuỷ tinh với bộ lặp điện áp. Khi đó đầu ra là $\qty{2.5}{V}$ cộng với hiệu điện thế của pin đo. Dải $\pm\qty{0.4}{V}$, khoảng từ pH 0 đến 14, nằm gọn trong dải của các đầu vào và của đầu ra.
:::

::: answer exr:opa-difference-cmrr
(a), (b), (c) Xem lời giải; hệ số khuếch đại đồng pha là $(R_1R_4 - R_2R_3)/[R_1(R_3 + R_4)]$. (d) $\qty{0.50}{V}$; sai số tới $\qty{0.18}{V}$ với điện trở 1 %, $\qty{18}{mV}$ với 0,1 %.
:::

::: hint exr:opa-difference-cmrr
Đầu vào không đảo không lấy dòng điện, nên nó nằm ở $v_2R_4/(R_3 + R_4)$. Đầu vào đảo cũng nằm ở đó, và dòng điện của $R_1$ chạy tiếp qua $R_2$. Với câu (c), hãy chọn dấu của các sai số sao cho $R_1R_4$ lớn nhất và $R_2R_3$ nhỏ nhất có thể.
:::

::: solution exr:opa-difference-cmrr
(a) Cầu chia áp cho $v_+ = v_2R_4/(R_3 + R_4)$, và theo quy tắc thứ nhất $v_- = v_+$. Dòng điện từ $v_1$ qua $R_1$ là $(v_1 - v_-)/R_1$. Theo quy tắc thứ hai, toàn bộ dòng này chạy tiếp qua $R_2$, nên $v_\mathrm{out} = v_- - (R_2/R_1)(v_1 - v_-) = (1 + R_2/R_1)v_- - (R_2/R_1)v_1$. Thay $v_-$ vào:
$$ v_\mathrm{out} = \frac{R_4}{R_3 + R_4}\left(1 + \frac{R_2}{R_1}\right)v_2 - \frac{R_2}{R_1}\,v_1 . $$

(b) Với $v_1 = v_2 = v_\mathrm{cm}$,
$$ \frac{v_\mathrm{out}}{v_\mathrm{cm}} = \frac{R_4(R_1 + R_2)}{R_1(R_3 + R_4)} - \frac{R_2}{R_1} = \frac{R_1R_4 - R_2R_3}{R_1(R_3 + R_4)} . $$
Nó bằng không khi $R_4/R_3 = R_2/R_1$: hai cặp phải có cùng tỉ số. Độ lớn của chúng không cần khớp nhau.

(c) Lấy trường hợp xấu nhất, $R_1 = R(1 + \varepsilon)$, $R_4 = GR(1 + \varepsilon)$, $R_2 = GR(1 - \varepsilon)$ và $R_3 = R(1 - \varepsilon)$. Tử số là $GR^2[(1 + \varepsilon)^2 - (1 - \varepsilon)^2] = 4\varepsilon GR^2$. Mẫu số là $R^2(1 + \varepsilon)[(1 - \varepsilon) + G(1 + \varepsilon)]$, bằng $R^2(1 + G)$ khi bỏ qua các bậc cao của $\varepsilon$. Vậy hệ số khuếch đại đồng pha không vượt quá khoảng $4\varepsilon G/(1 + G)$. Với $G = 1$ và 1 %, nó bằng 0,02, như ở @sec:opa-amplifiers.

(d) Điện trở sun có $\qty{0.10}{Ω} \times \qty{0.50}{A} = \qty{50}{mV}$ trên nó. $v_2$ nối với phía nguồn và $v_1$ với phía tải, nên đầu ra là $10 \times \qty{50}{mV} = \qty{0.50}{V}$. Cả hai đầu vào đều ở gần $\qty{5.0}{V}$. Đầu vào không đảo nằm ở $\qty{5.0}{V} \times 10/11 = \qty{4.55}{V}$, trong dải đầu vào của MCP6002. Với điện trở 1 %, hệ số khuếch đại đồng pha tới $4 \times 0{,}01 \times 10/11 = 0{,}036$, nên sai số tới $0{,}036 \times \qty{5.0}{V} = \qty{0.18}{V}$, bằng 36 % số đọc. Với 0,1 %, sai số là $\qty{18}{mV}$, tức 3,6 %. Một vi mạch đo dòng, có các điện trở đã được tinh chỉnh cho khớp, làm tốt hơn nhiều.
:::

::: answer exr:opa-psrr
(a) $\qty{25}{\mu V}$ ở đầu vào, $\qty{0.28}{mV}$ ở đầu ra. (b) $\qty{25}{mV}$ ở $V_\mathrm{ref}$, $\qty{0.28}{V}$ ở đầu ra. (c) $\qty{88}{\mu V}$ qua mức chuẩn và $\qty{0.28}{mV}$ từ vi mạch, tổng cộng tới $\qty{0.36}{mV}$.
:::

::: solution exr:opa-psrr
(a) Lấy 66 dB đọc trên đồ thị, $10^{66/20} \approx 2000$. Gợn sóng tác dụng như $\qty{50}{mV}/2000 = \qty{25}{\mu V}$ ở đầu vào, và hệ số khuếch đại 11 biến nó thành $\qty{0.28}{mV}$ ở đầu ra. Mức này thấp hơn nhiều so với một bước của bộ chuyển đổi: bản thân vi mạch nén gợn sóng tốt. Ở $\qty{100}{Hz}$ trở xuống, với 86 dB, nó còn để lọt ít hơn mười lần.

(b) Cầu chia áp gồm hai điện trở bằng nhau đưa một nửa gợn sóng, $\qty{25}{mV}$, tới $V_\mathrm{ref}$. Đối với mức chuẩn, mạch là một bộ khuếch đại không đảo: tụ ở đầu vào nối $R_\mathrm{in}$ với nguồn tín hiệu, vốn ở mức đất đối với gợn sóng. Vậy hệ số khuếch đại là $1 + R_\mathrm{f}/R_\mathrm{in} = 11$, và đầu ra mang $\qty{0.28}{V}$ gợn sóng, bằng 56 bước của bộ chuyển đổi. Phần $\qty{0.28}{mV}$ từ vi mạch nhỏ hơn một nghìn lần.

(c) Tụ và $\qty{50}{kΩ}$ của cầu chia áp tạo thành một bộ lọc thông thấp có tần số gãy $\qty{0.32}{Hz}$. Ở $\qty{1}{kHz}$, nó để lọt $0{,}32/1000$ của gợn sóng, tức $\qty{8}{\mu V}$ ở $V_\mathrm{ref}$. Đầu ra mang $11 \times \qty{8}{\mu V} = \qty{88}{\mu V}$ từ mức chuẩn. Vi mạch cộng thêm $\qty{0.28}{mV}$ của nó, nên đầu ra mang nhiều nhất $\qty{0.36}{mV}$ nếu hai phần cùng pha, thấp hơn nhiều so với một bước. Khi thiếu tụ, mức chuẩn là điểm yếu của một nguồn đơn. Khi có tụ, vi mạch để lọt nhiều hơn mức chuẩn.
:::

::: answer exr:opa-tia-daylight
(a) $\qty{750}{\mu A}$; $R_\mathrm{f} = \qty{5.6}{kΩ}$, cho $\qty{4.2}{V}$. (b) $\qty{12}{lx}$; tới $\qty{11}{lx}$. (c) $\qty{27}{nF}$. (d) Thấp quá: ánh sáng ban ngày có ít hồng ngoại trên mỗi lux hơn ánh đèn.
:::

::: solution exr:opa-tia-daylight
(a) $10 \times \qty{75}{\mu A} = \qty{750}{\mu A}$. Đầu ra phải ở dưới $\qty{4.975}{V}$, nên $R_\mathrm{f} \le \qty{4.975}{V}/\qty{750}{\mu A} = \qty{6.6}{kΩ}$. Giá trị E12 ngay dưới là $\qty{5.6}{kΩ}$, và đầu ra ở $\qty{10}{klx}$ là $\qty{750}{\mu A} \times \qty{5.6}{kΩ} = \qty{4.2}{V}$. MCP6002 cấp được dòng này, thấp hơn nhiều so với giới hạn khoảng $\qty{20}{mA}$ của nó.

(b) Một bước $\qty{4.9}{mV}$ ứng với $\qty{4.9}{mV}/\qty{5.6}{kΩ} = \qty{0.87}{\mu A}$, tức $\qty{12}{lx}$. Điện áp lệch tới $\qty{4.5}{mV}$ ứng với $\qty{0.80}{\mu A}$, tức $\qty{11}{lx}$.

(c) $C_\mathrm{f} = 1/(2\pi \times \qty{5.6}{kΩ} \times \qty{1}{kHz}) = \qty{28}{nF}$, và giá trị E12 $\qty{27}{nF}$ cho $\qty{1.05}{kHz}$.

(d) Con số $\qty{75}{\mu A}$ cho mỗi klx là của đèn sợi đốt, giàu hồng ngoại, vùng mà BPW34 nhạy nhất. Ánh sáng ban ngày có ít hồng ngoại hơn trên mỗi lux, nên cho dòng điện nhỏ hơn. Máy đo, được chia thang theo ánh đèn, khi đó đọc ánh sáng ban ngày thấp đi, và con số $\qty{750}{\mu A}$ là ước lượng hơi cao. Mạch an toàn, còn dư nhiều chỗ.
:::

::: answer exr:opa-tia-flicker
(a) Khoảng $\qty{16}{lx}$. (b) Khoảng $\qty{1.2}{V}$. (c) Biên độ khoảng $\qty{60}{mV}$ với $\qty{10}{pF}$; khoảng $\qty{0.1}{mV}$ với $\qty{1}{\mu F}$. (d) $\qty{1}{\mu F}$ cho giá trị trung bình, $\qty{10}{pF}$ cho sự nhấp nháy.
:::

::: solution exr:opa-tia-flicker
(a) $\qty{800}{lm}$ trải trên một mặt cầu bán kính $\qty{2.0}{m}$, diện tích $4\pi(\qty{2.0}{m})^2 = \qty{50}{m^2}$, cho $\qty{16}{lm/m^2} = \qty{16}{lx}$. Một chao đèn hay một trần nhà trắng sẽ làm con số này thay đổi vài chục phần trăm, nên ước lượng đúng trong khoảng 1,5 lần.

(b) $\qty{16}{lx}$ cho $0{,}016 \times \qty{75}{\mu A} = \qty{1.2}{\mu A}$, và $\qty{1.2}{V}$ với $\qty{1}{MΩ}$. Mức đó nằm gọn trong dải $\qty{66}{lx}$.

(c) Giảm 10 % là dao động khoảng $\pm 5\,\%$ quanh giá trị trung bình, tức $\pm\qty{60}{mV}$ ở $\qty{100}{Hz}$. Với $\qty{10}{pF}$, tần số gãy là $\qty{16}{kHz}$, và gợn sóng đi qua trọn vẹn. Với $\qty{1}{\mu F}$, tần số gãy là $1/(2\pi \times \qty{1}{MΩ} \times \qty{1}{\mu F}) = \qty{0.16}{Hz}$. Ở $\qty{100}{Hz}$, bộ lọc để lọt $0{,}16/100$, nên còn lại khoảng $\qty{0.1}{mV}$ gợn sóng, thấp hơn nhiều so với một bước của bộ chuyển đổi.

(d) Để ghi ánh sáng trung bình, chọn $\qty{1}{\mu F}$: mỗi số đọc là giá trị trung bình, và một bộ ghi chậm không cần gì hơn. Sau khi ánh sáng thay đổi, nó cần vài giây, năm lần $\qty{1}{s}$, để ổn định. Để nghiên cứu sự nhấp nháy, chọn $\qty{10}{pF}$, và khi đó bo mạch phải lấy mẫu nhanh hơn $\qty{100}{Hz}$ rất nhiều, vài nghìn lần mỗi giây.
:::

::: answer exr:opa-inverting-finite
(a), (b), (c) Xem lời giải. (d) $G = -9{,}9956$; đầu vào đảo cách mức chuẩn $\qty{80}{\mu V}$; điện trở là $\qty{4.0}{Ω}$.
:::

::: hint exr:opa-inverting-finite
Dòng điện đi vào nút qua $R_\mathrm{in}$ là $(v_\mathrm{in} - v_-)/R_\mathrm{in}$, và dòng điện đi ra qua $R_\mathrm{f}$ là $(v_- - v_\mathrm{out})/R_\mathrm{f}$. Thay $v_- = -v_\mathrm{out}/A_0$ vào cả hai. Với câu (c), hãy tìm tỉ số giữa $v_-$ và dòng điện chạy từ $R_\mathrm{in}$ vào nút.
:::

::: solution exr:opa-inverting-finite
(a) Không có dòng điện đi vào bộ khuếch đại thuật toán, nên hai dòng điện bằng nhau: $(v_\mathrm{in} - v_-)/R_\mathrm{in} = (v_- - v_\mathrm{out})/R_\mathrm{f}$. Với $v_- = -v_\mathrm{out}/A_0$, nhân hai vế với $R_\mathrm{f}$:
$$ \frac{R_\mathrm{f}}{R_\mathrm{in}}\,v_\mathrm{in} + \frac{R_\mathrm{f}}{R_\mathrm{in}}\,\frac{v_\mathrm{out}}{A_0} = -\frac{v_\mathrm{out}}{A_0} - v_\mathrm{out} . $$
Gom các số hạng chứa $v_\mathrm{out}$: $-(R_\mathrm{f}/R_\mathrm{in})v_\mathrm{in} = v_\mathrm{out}[1 + (1 + R_\mathrm{f}/R_\mathrm{in})/A_0]$, từ đó ra $G$. Khi $A_0 \to \infty$, $G \to -R_\mathrm{f}/R_\mathrm{in}$, như ở @eq:opa-inverting.

(b) Cầu chia áp từ đầu ra tới đầu vào, khi nguồn tín hiệu bằng không, đưa về $\beta_\mathrm{f} = R_\mathrm{in}/(R_\mathrm{in} + R_\mathrm{f})$. Khi đó $(1 + R_\mathrm{f}/R_\mathrm{in})/A_0 = 1/(A_0\beta_\mathrm{f})$. Nhân @eq:opa-loop với $-R_\mathrm{f}/(R_\mathrm{f} + R_\mathrm{in})$:
$$ -\frac{R_\mathrm{f}}{R_\mathrm{f} + R_\mathrm{in}}\cdot\frac{1}{\beta_\mathrm{f}}\cdot\frac{1}{1 + 1/(A_0\beta_\mathrm{f})} = -\frac{R_\mathrm{f}/R_\mathrm{in}}{1 + 1/(A_0\beta_\mathrm{f})} , $$
cùng một kết quả. Vòng hồi tiếp vẫn là vòng của @sec:opa-ideal; chỉ có đầu vào đi vào qua một cầu chia áp.

(c) Dòng điện tới nút từ $R_\mathrm{in}$ đi ra qua $R_\mathrm{f}$: $i = (v_- - v_\mathrm{out})/R_\mathrm{f} = v_-(1 + A_0)/R_\mathrm{f}$. Nút nhận dòng $i$ ở hiệu điện thế $v_-$, giống như một điện trở $v_-/i = R_\mathrm{f}/(1 + A_0)$ nối xuống đất.

(d) Với chiếc MCP6002 kém nhất, $A_0 = 25\,100$, và $G = -10/(1 + 11/25\,100) = -9{,}9956$. Khi đầu ra cách mức chuẩn $\qty{2.0}{V}$, đầu vào đảo cách nó $\qty{2.0}{V}/25\,100 = \qty{80}{\mu V}$, về phía bên kia. Nút hoạt động như $\qty{100}{kΩ}/25\,100 = \qty{4.0}{Ω}$: bên cạnh $\qty{10}{kΩ}$, đúng là một điểm đất.
:::

::: answer exr:opa-charge
(a) $-\qty{1.0}{V}$. (b) $\qty{4.95}{s}$. (c) Tới $\qty{0.094}{V}$, khoảng 9 % số đọc. (d) Đầu ra chỉ tới được $-\qty{0.43}{V}$.
:::

::: solution exr:opa-charge
(a) $RC = \qty{0.10}{s}$, nên độ dốc là $-\qty{50}{mV}/\qty{0.10}{s} = -\qty{0.50}{V/s}$. Sau $\qty{2.0}{s}$, đầu ra thấp hơn $V_\mathrm{ref}$ một lượng $\qty{1.0}{V}$.

(b) Đầu ra có thể giảm $\qty{2.475}{V}$, mất $\qty{2.475}{V}/(\qty{0.50}{V/s}) = \qty{4.95}{s}$.

(c) Điện áp lệch giữ đầu vào đảo cao hơn $V_\mathrm{ref}$ một lượng $V_\mathrm{OS}$, nên dòng điện là $(v_\mathrm{in} - V_\mathrm{OS})/R$. Đầu ra bắt đầu ở $V_\mathrm{OS}$ và dịch thêm $V_\mathrm{OS}t/(RC)$ so với lẽ ra phải có. Sau $\qty{2.0}{s}$, sai số là $\qty{4.5}{mV} \times (1 + 20) = \qty{0.094}{V}$, khoảng 9 % của $\qty{1.0}{V}$. Một lần hiệu chuẩn với đầu vào bằng không sẽ đo được sai số ấy để trừ đi.

(d) Có $R_\mathrm{p}$, mạch rò với hằng số thời gian $R_\mathrm{p}C = \qty{1.0}{s}$, dài cỡ chính phép đo. Khi đó một đầu vào không đổi đẩy đầu ra về phía $-(R_\mathrm{p}/R) \times \qty{50}{mV} = -\qty{0.50}{V}$. Sau $\qty{2.0}{s}$, nó mới tới $-\qty{0.50}{V} \times (1 - \mathrm{e}^{-2}) = -\qty{0.43}{V}$, chứ không phải $-\qty{1.0}{V}$. Ở đây công tắc làm thay việc của $R_\mathrm{p}$: nó chặn sự trôi bằng cách xả hết tụ trước mỗi phép đo.
:::

::: answer exr:opa-lab-capacitor
(a) $\qty{98.4}{nF}$. (b) $\qty{0.25}{V}$, khoảng 52 bước. (c) Khoảng $\qty{26}{Hz}$, thấp hơn $\qty{31}{Hz}$: không tần số nào của `tone()` làm nó bị xén đỉnh. (d) $V_\mathrm{OS} = \qty{1.2}{mV}$, sai số khoảng $\pm\qty{0.2}{mV}$.
:::

::: solution exr:opa-lab-capacitor
(a) Độ dốc là $V_\mathrm{CC}/(2RC)$, nên $C = \qty{4.950}{V}/(2 \times \qty{99.6}{kΩ} \times \qty{252.5}{V/s}) = \qty{98.4}{nF}$.

(b) Ở $\qty{500}{Hz}$, mỗi nửa chu kì dài $\qty{1.0}{ms}$, và đầu ra dịch $\qty{252.5}{V/s} \times \qty{1.0}{ms} = \qty{0.25}{V}$. Như vậy là $\qty{0.2525}{V}/\qty{4.83}{mV} = 52$ bước, trên chỉ 9 số đọc của mỗi đường dốc.

(c) $K = 10{,}04 \times \qty{2.475}{V} = \qty{24.85}{V}$ và $\tau = \qty{1.00}{MΩ} \times \qty{98.4}{nF} = \qty{98.4}{ms}$. Với mức giữa ở $V_\mathrm{ref} = \qty{2.478}{V}$, đỉnh trên được lên thêm $\qty{4.925}{V} - \qty{2.478}{V} = \qty{2.447}{V}$, nên sóng tam giác được phép có $\qty{4.894}{V}$ từ đỉnh tới đỉnh. Khi đó $\tanh(T/4\tau) = \qty{4.894}{V}/\qty{49.70}{V} = 0{,}0985$, nên $T/4\tau = 0{,}0988$ và $T = \qty{38.9}{ms}$, tức $f = \qty{25.7}{Hz}$. Dưới khoảng $\qty{26}{Hz}$, các đỉnh bị cắt. Tần số thấp nhất của Uno, $\qty{31}{Hz}$, cho $T/4\tau = 0{,}0820$ và $\qty{4.07}{V}$ từ đỉnh tới đỉnh, mỗi đỉnh còn dư $\qty{0.4}{V}$. Không tần số nào mà `tone()` phát được có thể làm nó bị xén đỉnh.

(d) Từ công thức của bài thực hành, $V_\mathrm{OS} = (\Delta + 10{,}04\,\delta)/11{,}04$, trong đó $\Delta$ là độ cao của mức giữa so với $V_\mathrm{ref}$. Bản ghi mẫu cho $(\qty{43.6}{mV} - \qty{30.1}{mV})/11{,}04 = \qty{1.2}{mV}$. Sai số $\qty{2.4}{mV}$ của $\Delta$ cho $\qty{0.22}{mV}$, và sai số $\qty{0.1}{mV}$ của $\delta$ cho $\qty{0.09}{mV}$. Gộp lại, $V_\mathrm{OS}$ được biết tới khoảng $\pm\qty{0.2}{mV}$, tốt hơn nhiều so với khi đọc thẳng bằng đồng hồ.
:::

::: answer exr:opa-woofer
(a) $C_1 = \qty{220}{nF}$, $Q = 0{,}742$. (b) $R = \qty{10}{kΩ}$, $f_0 = \qty{107}{Hz}$. (c) $-38{,}8$ dB so với $-19{,}4$ dB. (d) $\qty{22}{H}$.
:::

::: solution exr:opa-woofer
(a) Đáp ứng Butterworth cần $C_1 = 2C_2 = \qty{200}{nF}$. Giá trị E12 gần nhất là $\qty{220}{nF}$, cho $Q = \tfrac{1}{2}\sqrt{2{,}2} = 0{,}742$, như ở @ex:opa-sallen-key.

(b) $\sqrt{C_1C_2} = \qty{148}{nF}$, và tần số gãy $\qty{100}{Hz}$ cần $R = 1/(2\pi \times \qty{100}{Hz} \times \qty{148}{nF}) = \qty{10.7}{kΩ}$. Giá trị E12 $\qty{10}{kΩ}$ cho $f_0 = \qty{107}{Hz}$; $\qty{12}{kΩ}$ sẽ cho $\qty{89}{Hz}$.

(c) Ở $\qty{1}{kHz}$, $x = 9{,}32$, giống như ở $\qty{10}{kHz}$ trong @ex:opa-sallen-key. Mọi linh kiện đều lớn gấp mười, nên cả đáp ứng dời xuống một đêcac. Hệ số khuếch đại là $0{,}0115$, tức $-38{,}8$ dB, so với $-19{,}4$ dB của bộ lọc thông thấp RC.

(d) $L = 1/(\omega_0^2C) = 1/[(2\pi \times \qty{107}{Hz})^2 \times \qty{100}{nF}] = \qty{22}{H}$, một cuộn cảm to và nặng. Bộ lọc tích cực làm cùng việc ấy với bốn linh kiện nhỏ và một nửa MCP6002.
:::

::: answer exr:opa-leak
(a), (b), (c) Xem lời giải. (d) $0{,}083$ %, so với $5{,}0$ % ở hai đỉnh. (e) $\qty{0.62}{s}$.
:::

::: hint exr:opa-leak
Với câu (a), dòng điện của $R$ chia ra giữa $C$ và $R_\mathrm{p}$. Viết định luật về dòng điện ở đất ảo và giải phương trình bậc một. Với câu (b), dùng tính đối xứng: ở trạng thái ổn định, đầu ra ở cuối mỗi nửa chu kì bằng số đối của giá trị lúc đầu nửa chu kì ấy. Với câu (c), dùng $\tanh x \approx x - x^3/3$ khi $x$ nhỏ.
:::

::: solution exr:opa-leak
(a) Đo mọi hiệu điện thế từ $V_\mathrm{ref}$. Ở đất ảo, dòng điện vào $V/R$ chảy tiếp vào $C$ và $R_\mathrm{p}$: $V/R = -C\,\mathrm{d}v/\mathrm{d}t - v/R_\mathrm{p}$, trong đó $v$ là đầu ra. Nhân với $R_\mathrm{p}$: $\tau\,\mathrm{d}v/\mathrm{d}t = -(K + v)$. Nghiệm là $v(t) = -K + (v_0 + K)\,\mathrm{e}^{-t/\tau}$, tiến dần về $-K$, tức đầu ra của bộ khuếch đại đảo có hệ số khuếch đại $-R_\mathrm{p}/R$.

(b) Ở trạng thái ổn định, nửa chu kì có $+V$ bắt đầu ở $+A$ và kết thúc ở $-A$, còn nửa kia là ảnh đối xứng của nó. Đặt $v_0 = A$ và $v = -A$ lúc $t = T/2$, với $h = T/(2\tau)$:
$$ -A = -K + (A + K)\,\mathrm{e}^{-h} , \qquad A = K\,\frac{1 - \mathrm{e}^{-h}}{1 + \mathrm{e}^{-h}} = K\tanh\frac{h}{2} = K\tanh\frac{T}{4\tau} . $$
Đầu ra chạy từ $-A$ tới $+A$, nên sóng tam giác có $2A$ từ đỉnh tới đỉnh.

(c) Với $x = T/4\tau$ nhỏ, $\tanh x \approx x(1 - x^2/3)$. Số hạng đầu cho $2Kx = 2(R_\mathrm{p}/R)V\,T/(4R_\mathrm{p}C) = VT/(2RC)$, tức sóng tam giác lí tưởng, trong đó $R_\mathrm{p}$ không còn xuất hiện. Số hạng tiếp theo làm nó hụt đi một phần $x^2/3$.

(d) $\tau = \qty{0.10}{s}$ và $T = \qty{20}{ms}$, nên $x = 0{,}05$, và phần hụt là $0{,}05^2/3 = 0{,}083$ %. Ở hai đỉnh, đầu ra cách mức giữa $\qty{1.24}{V}$, và $\qty{1.24}{\mu A}$ chảy qua $R_\mathrm{p}$, bằng $5{,}0$ % dòng điện vào $\qty{24.75}{\mu A}$. Mỗi đường dốc dốc hơn $5$ % lúc đầu và thoải hơn $5$ % lúc cuối. Hai phần ấy gần như bù nhau trong nửa chu kì, nên độ lớn của sóng tam giác hầu như không bị ảnh hưởng. Một đường thẳng khớp với một đường dốc thì vẫn cảm thấy chỗ uốn ấy.

(e) Một điểm xuất phát lệch khỏi trạng thái ổn định tắt dần theo $\mathrm{e}^{-t/\tau}$. Nó giảm từ $\qty{2.475}{V}$ xuống $\qty{4.83}{mV}$ trong $\tau\ln(2{,}475/0{,}00483) = \qty{0.10}{s} \times 6{,}24 = \qty{0.62}{s}$. Thời gian chờ $\qty{1}{s}$ trong bài thực hành chỉ để lại $\qty{0.11}{mV}$, nhỏ hơn nhiều so với một bước.
:::

::: answer exr:opa-gain-1000
(a) $49{,}9$, $714$ và $943$: ba tầng. (b) $371$ với một tầng và $994$ với hai tầng: hai tầng. (c) Có: nó cần $\qty{0.13}{V/µs}$. (d) Ở một nguồn; trong mỗi tầng, một tụ mắc nối tiếp với điện trở nối từ đầu vào đảo tới $V_\mathrm{ref}$.
:::

::: solution exr:opa-gain-1000
(a) Một tầng có hệ số khuếch đại 1000 có tần số gãy ở $\qty{1}{MHz}/1000 = \qty{1}{kHz}$. Ở $\qty{20}{kHz}$, @eq:opa-bandwidth cho $1000/\sqrt{1 + 20^2} = 49{,}9$. Hai tầng có hệ số khuếch đại $31{,}6$ có tần số gãy ở $\qty{31.6}{kHz}$, mỗi tầng cho $31{,}6/\sqrt{1 + 0{,}632^2} = 26{,}7$, nên chuỗi cho $714$, tức $-2{,}9$ dB. Ba tầng có hệ số khuếch đại 10 cho $9{,}81^3 = 943$, tức $-0{,}51$ dB. Ba tầng đáp ứng được yêu cầu.

(b) Một tầng OPA2134 có hệ số khuếch đại 1000 có tần số gãy ở $\qty{8}{kHz}$, và cho $1000/\sqrt{1 + 2{,}5^2} = 371$ ở $\qty{20}{kHz}$, tức $-8{,}6$ dB. Hai tầng có hệ số khuếch đại $31{,}6$ có tần số gãy ở $\qty{253}{kHz}$ và cho $994$, tức $-0{,}05$ dB. Hai tầng là đủ.

(c) Một sóng sin $\qty{1}{V}$ ở $\qty{20}{kHz}$ biến thiên nhanh nhất là $2\pi \times \qty{20}{kHz} \times \qty{1}{V} = \qty{0.13}{V/µs}$, nhỏ hơn nhiều so với $\qty{0.6}{V/µs}$.

(d) Điện áp lệch của tầng đầu, tới $\qty{4.5}{mV}$, được cả ba tầng khuếch đại: tới $\qty{4.5}{V}$ ở đầu ra. Đầu ra chỉ có $\qty{2.475}{V}$ ở mỗi phía của $V_\mathrm{ref}$, nên nó có thể nằm ở một nguồn ngay khi chưa có tín hiệu nào. Điện áp lệch của các tầng sau còn thêm tới $\qty{0.45}{V}$ và $\qty{45}{mV}$. Các tầng là tầng không đảo, nên cách chữa của @sec:opa-real là một tụ mắc nối tiếp với điện trở nối từ đầu vào đảo tới $V_\mathrm{ref}$ trong mỗi tầng. Khi đó mỗi tầng là một bộ lặp điện áp ở tần số không, và mỗi điện áp lệch đi qua với hệ số khuếch đại 1.
:::

::: answer exr:opa-slew-step
(a) Khoảng $\qty{5}{\mu s}$, bằng một phần hai mươi của một lần đọc. (b) Khoảng $\qty{95}{kHz}$, do tốc độ biến thiên quyết định; khoảng $\qty{1}{MHz}$, do dải thông quyết định. (c) Có.
:::

::: solution exr:opa-slew-step
(a) Đầu ra phải dịch $\qty{3.0}{V}$ với tốc độ $\qty{0.6}{V/µs}$, mất $\qty{5}{\mu s}$. Một lần đọc A0 lâu gấp khoảng hai mươi lần, nên với bo mạch, bước nhảy ấy không hề chậm.

(b) Với $\qty{1}{V}$, @eq:opa-slew cho $\qty{0.6}{V/µs}/(2\pi \times \qty{1}{V}) = \qty{95}{kHz}$, thấp hơn nhiều so với tần số gãy của bộ lặp, $\qty{1}{MHz}$, nên tốc độ biến thiên tác động trước. Với $\qty{0.1}{V}$, tốc độ biến thiên cho phép tới $\qty{955}{kHz}$, gần $\qty{1}{MHz}$, nơi hệ số khuếch đại của bộ lặp đã giảm còn $0{,}71$. Cả hai giới hạn tới gần $\qty{1}{MHz}$, và dải thông tác động trước một chút.

(c) Mỗi sườn là một bước nhảy $\qty{2}{V}$, mất $\qty{3.3}{\mu s}$. Một nửa chu kì dài $\qty{500}{\mu s}$, nên các sườn chiếm chưa tới 1 % thời gian ấy, và mắt vẫn thấy sóng vuông.
:::
