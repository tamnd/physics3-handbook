---
title: Lời giải
source: content/E2-electronics/05-operational-amplifiers/solutions.md
source_hash: "1eadd349"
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
(a) $10^{66/20} = 2000$. Gợn sóng tác dụng như $\qty{50}{mV}/2000 = \qty{25}{\mu V}$ ở đầu vào, và hệ số khuếch đại 11 biến nó thành $\qty{0.28}{mV}$ ở đầu ra. Mức này thấp hơn nhiều so với một bước của bộ chuyển đổi: bản thân vi mạch nén gợn sóng tốt. Ở $\qty{100}{Hz}$ trở xuống, với 86 dB, nó còn để lọt ít hơn mười lần.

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
