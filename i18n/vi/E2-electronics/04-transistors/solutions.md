---
title: Lời giải
source: content/E2-electronics/04-transistors/solutions.md
source_hash: "5d5531a9"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:trn-ready
1. Nó cắt trục hiệu điện thế ở $\qty{5.0}{V}$, nơi không có dòng điện, và cắt trục dòng điện ở $\qty{5.0}{V}/\qty{70}{Ω} = \qty{71}{mA}$. Ở giữa, tải có $\qty{2.5}{V}$ và $\qty{35.7}{mA}$, nên nó nhận $\qty{89}{mW}$.
2. Mỗi lần dòng điện tăng mười lần, hiệu điện thế tăng thêm $V_\mathrm{T}\ln 10 = \qty{59}{mV}$. Vậy cần $\qty{0.709}{V}$ cho $\qty{10}{mA}$ và $\qty{0.591}{V}$ cho $\qty{0.1}{mA}$.
3. $\tau = L/R = \qty{0.10}{H}/\qty{70}{Ω} = \qty{1.43}{ms}$. Sau $\qty{3}{ms}$, dòng điện là $\qty{69}{mA} \times \mathrm{e}^{-3/1{,}43} = \qty{8.5}{mA}$.
4. $\tfrac12 LI^2 = \tfrac12 \times \qty{0.10}{H} \times (\qty{0.069}{A})^2 = \qty{0.24}{mJ}$.
5. Nó tăng thêm $\qty{0.50}{W} \times \qty{200}{K/W} = \qty{100}{K}$, lên $\qty{125}{°C}$.
:::

::: answer chk:trn-bjt
1. Dòng điện bằng một phần mười cần ít hơn $\qty{59}{mV}$: $\qty{0.591}{V}$.
2. $I_\mathrm{C} = 200 \times \qty{25}{\mu A} = \qty{5.0}{mA}$, và $I_\mathrm{E} = \qty{5.0}{mA} + \qty{0.025}{mA} = \qty{5.025}{mA}$.
3. Với $\qty{0.05}{V}$, nó ở vùng bão hoà. Khi không có dòng điện cực gốc, nó ở vùng ngắt, với mọi hiệu điện thế dưới $\qty{40}{V}$.
4. Công suất nhiều nhất là $\qty{625}{mW}$, nên $I_\mathrm{C} \le \qty{0.625}{W}/\qty{12}{V} = \qty{52}{mA}$. Con số này còn xa dưới giới hạn $\qty{200}{mA}$, nên công suất mới là thứ đặt ra giới hạn.
:::

::: answer chk:trn-switch
1. Cực gốc cần $\qty{100}{mA}/10 = \qty{10}{mA}$, nên $R \le (\qty{5.0}{V} - \qty{0.95}{V})/\qty{10}{mA} = \qty{405}{Ω}$. Giá trị chuẩn ngay dưới là $\qty{390}{Ω}$, cho khoảng $\qty{10.4}{mA}$. Khi dùng bình thường, chân được cấp $\qty{20}{mA}$, nên dòng điện này được phép.
2. Công suất $V_\mathrm{CE}(\qty{5.0}{V} - V_\mathrm{CE})/\qty{70}{Ω}$ lớn nhất ở giữa, tại $\qty{2.5}{V}$. Ở đó nó bằng $\qty{2.5}{V} \times \qty{35.7}{mA} = \qty{89}{mW}$.
3. Catốt nối vào nguồn, để điốt chặn dòng khi cuộn dây đang bật. Nếu mắc ngược, điốt nối nguồn với cực góp theo chiều thuận khi tranzito mở. Khi đó tranzito rời vùng bão hoà và mang $\beta I_\mathrm{B}$, vài trăm miliampe, với gần hết hiệu điện thế nguồn đặt trên nó. Nó bị cháy, và khi ngắt thì cuộn dây vẫn không có lối đi.
4. $\tfrac12 \times \qty{0.20}{H} \times (\qty{0.050}{A})^2 = \qty{0.25}{mJ}$. Cực góp lên cao hơn nguồn một sụt áp điốt, khoảng $\qty{5.8}{V}$.
:::

::: answer chk:trn-mosfet
1. $\qty{150}{mA} \times \qty{1.8}{Ω} = \qty{0.27}{V}$, và $(\qty{0.150}{A})^2 \times \qty{1.8}{Ω} = \qty{41}{mW}$.
2. Cực cổng được cách điện, nên cực cổng thả nổi giữ nguyên điện tích của nó và có thể nằm gần ngưỡng. Cực gốc thả nổi không có dòng điện, nên tranzito lưỡng cực ở vùng ngắt, và lớp chuyển tiếp của cực phát xả hết mọi điện tích.
3. $RC = \qty{1.0}{kΩ} \times \qty{50}{pF} = \qty{50}{ns}$.
4. Không. Theo định nghĩa, ở ngưỡng nó chỉ mang $\qty{1}{mA}$. Mô hình của @fig:trn-mosfet-curves, dịch tới ngưỡng $\qty{2.1}{V}$, cho nhiều nhất $\qty{57}{mA}$ ở $\qty{2.5}{V}$, với $R_\mathrm{on}$ khoảng $\qty{4}{Ω}$. Bảng thông số không cam kết gì ở đó.
:::

::: answer chk:trn-bias
1. $V_\mathrm{Th} = \qty{9.0}{V} \times 12/59 = \qty{1.83}{V}$ và $R_\mathrm{Th} = \qty{9.56}{kΩ}$. Khi đó $I_\mathrm{C} \approx (\qty{1.83}{V} - \qty{0.65}{V})/(\qty{1.0}{kΩ} + \qty{9.56}{kΩ}/151) = \qty{1.1}{mA}$. Cực góp tụt xuống $\qty{9.0}{V} - \qty{1.1}{mA} \times \qty{4.7}{kΩ} = \qty{3.8}{V}$, thấp hơn điểm giữa.
2. Dòng điện bằng hiệu điện thế trên $R_\mathrm{E}$ chia cho $R_\mathrm{E}$. Một thay đổi của $V_\mathrm{BE}$ bị trừ thẳng vào hiệu điện thế ấy, nên nó phải là một phần nhỏ của hiệu điện thế ấy. Với $\qty{100}{Ω}$ ở $\qty{0.88}{mA}$, cực phát chỉ ở $\qty{88}{mV}$. Nếu $V_\mathrm{BE}$ giảm $\qty{0.1}{V}$ thì cực phát lên $\qty{188}{mV}$, và dòng điện tăng hơn hai lần. Số hạng $R_\mathrm{Th}/(\beta + 1)$ cũng không còn nhỏ so với $R_\mathrm{E}$ nữa.
3. Với một điện trở cực gốc duy nhất, dòng điện tăng gấp đôi, lên $\qty{1.7}{mA}$. Trên @fig:trn-bias, nó chỉ tăng từ $\qty{0.88}{mA}$ lên $\qty{0.90}{mA}$, tức là 1,03 lần.
:::

::: answer chk:trn-small-signal
1. Ở $\qty{0.10}{mA}$, $g_\mathrm{m} = \qty{3.9}{mS}$ và $r_\pi = 200/g_\mathrm{m} = \qty{51}{kΩ}$. Ở $\qty{10}{mA}$, $g_\mathrm{m} = \qty{0.39}{S}$ và $r_\pi = \qty{514}{Ω}$.
2. Hệ số khuếch đại tăng gấp đôi, lên khoảng $-300$. Nhưng hiệu điện thế tĩnh ở cực góp sẽ là $\qty{9.0}{V} - \qty{0.88}{mA} \times \qty{9.4}{kΩ} = \qty{0.76}{V}$, thấp hơn cực phát, nên tranzito bão hoà. Hệ số khuếch đại $I_\mathrm{C}R_\mathrm{C}/V_\mathrm{T}$ chỉ tăng theo sụt áp tĩnh trên $R_\mathrm{C}$, và nguồn giới hạn sụt áp ấy.
3. Một pin lí tưởng giữ nguyên hiệu điện thế dù dòng điện bằng bao nhiêu, nên hai cực của nó không mang hiệu điện thế tín hiệu nào. Một pin có điện trở trong lớn biến dòng điện tín hiệu thành một hiệu điện thế tín hiệu trên nguồn. Hiệu điện thế ấy tới cầu chia áp và các tầng khác, thậm chí có thể làm mạch tự dao động. Một tụ điện lớn mắc song song với nguồn giữ cho nguồn là một chỗ nối tắt đối với tín hiệu.
4. Chưa tới 1 %. Hệ số khuếch đại là $-R_\mathrm{C}/(R_\mathrm{E} + 1/g_\mathrm{m})$, và $1/g_\mathrm{m}$ chỉ đổi từ $\qty{30}{Ω}$ thành $\qty{28}{Ω}$, bên cạnh $\qty{1.0}{kΩ}$. Mô hình cho $-4{,}52$ và $-4{,}56$.
:::

::: answer chk:trn-limits
1. $V = 4 \times 0{,}05 \times \qty{25.7}{mV} = \qty{5.1}{mV}$, và đầu ra là $155 \times \qty{5.1}{mV} = \qty{0.80}{V}$.
2. Đi xuống. Hiệu điện thế cực góp là $V_\mathrm{CC} - I_\mathrm{C}R_\mathrm{C}$, nên khi dòng điện tăng nhiều hơn thì hiệu điện thế giảm nhiều hơn. Với $\qty{10}{mV}$, cực góp giảm $\qty{1.9}{V}$ và chỉ tăng $\qty{1.3}{V}$.
3. Tụ điện chịu một hiệu điện thế gấp $1 + A$ lần hiệu điện thế của cực gốc. Với hệ số khuếch đại 10, nó tác dụng như $11 \times \qty{4}{pF} = \qty{44}{pF}$, nhỏ hơn $\qty{620}{pF}$ mười bốn lần. Tần số góc cao hơn mười bốn lần.
:::


## Bài tập

::: answer exr:trn-law
(a) $\qty{0.669}{V}$. (b) $\qty{17.8}{mV}$. (c) Tăng 21 %.
:::

::: solution exr:trn-law
(a) Theo @eq:trn-ic, $V_\mathrm{BE} = V_\mathrm{T}\ln(I_\mathrm{C}/I_\mathrm{S}) = \qty{25.69}{mV} \times \ln(2{,}0\times10^{11}) = \qty{0.669}{V}$.

(b) Muốn gấp đôi cần $\mathrm{e}^{\Delta V/V_\mathrm{T}} = 2$, nên $\Delta V = V_\mathrm{T}\ln 2 = \qty{17.8}{mV}$.

(c) $\mathrm{e}^{\qty{5}{mV}/\qty{25.69}{mV}} = 1{,}21$, tức là tăng 21 %. Nhiệt độ chỉ cần thay đổi chưa tới ba kelvin là gây ra năm milivôn ấy.
:::

::: answer exr:trn-early-data
(a) Độ dốc là $I_\mathrm{C}/(V_\mathrm{A} + V_\mathrm{CE})$, và $V_\mathrm{A} = \qty{115}{V}$. (b) Tăng 8,5 %. (c) $\qty{125}{kΩ}$.
:::

::: solution exr:trn-early-data
(a) Độ dốc của @eq:trn-early là $\beta I_\mathrm{B}/V_\mathrm{A}$. Với $\beta I_\mathrm{B} = I_\mathrm{C}/(1 + V_\mathrm{CE}/V_\mathrm{A})$, nó bằng $I_\mathrm{C}/(V_\mathrm{A} + V_\mathrm{CE})$. Khi đó $V_\mathrm{A} + V_\mathrm{CE} = \qty{1.0}{mA}/\qty{8}{\mu S} = \qty{125}{V}$, và $V_\mathrm{A} = \qty{115}{V}$. Giá trị này gần với $\qty{120}{V}$ trong bài.

(b) Tỉ số của hai dòng điện là $(1 + 12/115)/(1 + 2/115) = 1{,}085$, tức là tăng 8,5 %.

(c) Một nguồn có điện trở $r$ mắc song song có độ dốc $1/r$. Vậy $r = 1/\qty{8}{\mu S} = \qty{125}{kΩ}$.
:::

::: answer exr:trn-gain-spread
(a) $\qty{42}{\mu A}$. (b) $\qty{4.2}{mA}$ và $\qty{4.8}{V}$. (c) Khoảng $\qty{8.8}{mA}$ và $\qty{0.2}{V}$, ở vùng bão hoà. (d) $\beta = 108$.
:::

::: solution exr:trn-gain-spread
(a) $I_\mathrm{B} = (\qty{9.0}{V} - \qty{0.65}{V})/\qty{200}{kΩ} = \qty{41.75}{\mu A}$.

(b) $I_\mathrm{C} = 100 \times \qty{41.75}{\mu A} = \qty{4.2}{mA}$, và $V_\mathrm{CE} = \qty{9.0}{V} - \qty{4.175}{mA} \times \qty{1.0}{kΩ} = \qty{4.8}{V}$.

(c) $\beta I_\mathrm{B}$ sẽ bằng $\qty{12.5}{mA}$, đòi hỏi $V_\mathrm{CE} = \qty{-3.5}{V}$. Điều đó không thể xảy ra, nên tranzito bão hoà. Điện trở của cực góp đặt ra dòng điện, $(\qty{9.0}{V} - \qty{0.2}{V})/\qty{1.0}{kΩ} = \qty{8.8}{mA}$.

(d) $V_\mathrm{CE} = \qty{4.5}{V}$ cần $I_\mathrm{C} = \qty{4.5}{mA}$, nên $\beta = \qty{4.5}{mA}/\qty{41.75}{\mu A} = 108$. Điểm làm việc phụ thuộc vào hệ số khuếch đại của linh kiện, mà bảng thông số chỉ cho trong phạm vi ba lần. Linh kiện này chạy được, linh kiện kế tiếp thì bão hoà. Một cách phân cực tốt không được phụ thuộc vào $\beta$.
:::

::: answer exr:trn-crossing
(a) $\qty{0.12}{W}$. (b) $\qty{0.12}{\mu J}$. (c) Khoảng $\qty{40}{kHz}$.
:::

::: solution exr:trn-crossing
(a) Ở $V_\mathrm{CE} = V$, công suất là $V(\qty{12}{V} - V)/\qty{200}{Ω}$. Giá trị trung bình của nó khi $V$ đi từ 0 đến $V_\mathrm{s} = \qty{12}{V}$ là $V_\mathrm{s}^2/(6R) = 144/1200 = \qty{0.12}{W}$, bằng hai phần ba giá trị đỉnh $\qty{0.18}{W}$ ở giữa.

(b) $\qty{0.12}{W} \times \qty{1}{\mu s} = \qty{0.12}{\mu J}$.

(c) Khi mở trong nửa thời gian, tranzito nhận trung bình nhiều nhất $\qty{9}{mW}$. Mỗi chu kì có hai lần chuyển, cho $2 \times \qty{0.12}{\mu J} \times f$. Hai phần bằng nhau ở $f = \qty{9}{mW}/\qty{0.24}{\mu J} = \qty{37.5}{kHz}$. Ở vài trăm héc, đủ để hết nhấp nháy, các lần chuyển không đáng kể. Các khoá nhanh, như trong bộ sạc, phải chuyển thật nhanh.
:::

::: answer exr:trn-led-string
(a) $\qty{680}{Ω}$. (b) Từ $\qty{4.6}{mA}$ đến $\qty{6.4}{mA}$. (c) $\qty{12}{mW}$.
:::

::: solution exr:trn-led-string
(a) Cực gốc cần $\qty{40}{mA}/10 = \qty{4.0}{mA}$, nên $R \le (\qty{4.1}{V} - \qty{0.95}{V})/\qty{4.0}{mA} = \qty{788}{Ω}$. Giá trị chuẩn ngay dưới là $\qty{680}{Ω}$.

(b) Ít nhất là $(\qty{4.1}{V} - \qty{0.95}{V})/\qty{680}{Ω} = \qty{4.6}{mA}$, và nhiều nhất là $(\qty{5.0}{V} - \qty{0.65}{V})/\qty{680}{Ω} = \qty{6.4}{mA}$. Cả hai đều nằm gọn trong mức $\qty{20}{mA}$ của chân.

(c) $\qty{0.3}{V} \times \qty{40}{mA} = \qty{12}{mW}$, bằng 2 % của mức $\qty{625}{mW}$ trong bảng thông số.
:::

::: answer exr:trn-gain-table
(a) $\qty{2.5}{\mu A}$, $\qty{14}{\mu A}$, $\qty{100}{\mu A}$, $\qty{0.83}{mA}$ và $\qty{3.3}{mA}$. (b) Gấp 3 lần. (c) Dòng điện nhỏ đi một trăm lần làm tỉ số lớn lên mười lần.
:::

::: solution exr:trn-gain-table
(a) Nhu cầu lớn nhất là $I_\mathrm{C}/\beta_\mathrm{min}$: $\qty{0.1}{mA}/40 = \qty{2.5}{\mu A}$, $\qty{1}{mA}/70 = \qty{14}{\mu A}$, $\qty{10}{mA}/100 = \qty{100}{\mu A}$, $\qty{50}{mA}/60 = \qty{0.83}{mA}$ và $\qty{100}{mA}/30 = \qty{3.3}{mA}$.

(b) Khoá cấp $\qty{10}{mA}$, gấp ba lần mức $\qty{3.3}{mA}$ mà linh kiện tệ nhất cần. Quy tắc hệ số khuếch đại cưỡng bức bằng 10 có khoảng dư nhỏ hơn khi dòng điện lớn, so với ở $\qty{10}{mA}$, nơi nó cho gấp mười lần nhu cầu.

(c) Theo @eq:trn-ic, $\mathrm{e}^{V_\mathrm{BE}/V_\mathrm{T}} = I_\mathrm{C}/I_\mathrm{S}$. Vậy $\mathrm{e}^{V_\mathrm{BE}/(2V_\mathrm{T})} = \sqrt{I_\mathrm{C}/I_\mathrm{S}}$, và phần dòng điện cực gốc thêm vào tỉ lệ với $\sqrt{I_\mathrm{C}}$. Tỉ số của nó với $I_\mathrm{C}$ biến thiên theo $1/\sqrt{I_\mathrm{C}}$. Từ $\qty{10}{mA}$ xuống $\qty{0.1}{mA}$, tỉ số ấy tăng mười lần. Ở $\qty{10}{mA}$, phần này của dòng điện cực gốc nhỏ so với phần còn lại. Ở $\qty{0.1}{mA}$, nó chiếm một phần lớn. Khi đó mỗi miliampe của cực góp cần nhiều dòng điện cực gốc hơn, và $\beta$ giảm từ 100 xuống 40.
:::

::: answer exr:trn-relay
(a) $\qty{45}{mA}$, $\qty{1.85}{V}$ và $\qty{3.15}{V}$; rơle không chắc chắn đóng; $\qty{83}{mW}$. (b) Khoảng $\qty{2.1}{ms}$.
:::

::: solution exr:trn-relay
(a) Nếu tranzito ở vùng tích cực, $I_\mathrm{C} = 150 \times \qty{0.30}{mA} = \qty{45}{mA}$. Khi đó cuộn dây sụt $\qty{45}{mA} \times \qty{70}{Ω} = \qty{3.15}{V}$, nên $V_\mathrm{CE} = \qty{1.85}{V}$, còn xa trên vùng bão hoà, đúng như đã giả sử. Cuộn dây nhận ít hơn mức $\qty{3.75}{V}$ làm rơle chắc chắn đóng. Rơle này có thể đóng, rơle kế tiếp có thể không. Tranzito nhận $\qty{1.85}{V} \times \qty{45}{mA} = \qty{83}{mW}$.

(b) Rơle chắc chắn nhả khi dòng điện dưới $\qty{0.5}{V}/\qty{70}{Ω} = \qty{7.1}{mA}$. Đặt dòng điện của @ex:trn-flyback bằng $I_\mathrm{r}$ và giải ra thời gian:
$$ t = \tau\ln\frac{I_0 + V_\mathrm{D}/R}{I_\mathrm{r} + V_\mathrm{D}/R} = \qty{1.43}{ms} \times \ln\frac{\qty{69}{mA} + \qty{11.4}{mA}}{\qty{7.1}{mA} + \qty{11.4}{mA}} = \qty{2.1}{ms} . $$
:::

::: answer exr:trn-zener-release
(b) $\qty{0.25}{ms}$, nhanh hơn mười một lần. (c) $\qty{0.28}{ms}$. (d) $\qty{29.8}{V}$; điện áp Zener nhiều nhất khoảng $\qty{34}{V}$.
:::

::: hint exr:trn-zener-release
Vòng mạch giống của @ex:trn-flyback, với $V_\mathrm{D}$ thay bằng $V_\mathrm{D} + V_\mathrm{Z}$. Với câu (c), dùng $\ln(1 + x) \approx x$ khi $x$ nhỏ. Với câu (d), đi từ đất qua nguồn, điốt Zener và điốt tới cực góp.
:::

::: solution exr:trn-zener-release
(a) Theo vòng mạch, $L\,\mathrm{d}I/\mathrm{d}t = -(RI + V_\mathrm{D} + V_\mathrm{Z})$. Đặt $V = V_\mathrm{D} + V_\mathrm{Z}$, nghiệm bắt đầu từ $I_0$ là $I(t) = (I_0 + V/R)\mathrm{e}^{-t/\tau} - V/R$. Nó bằng không khi $\mathrm{e}^{t/\tau} = 1 + RI_0/V$, cho ra $t_0$.

(b) $RI_0 = \qty{70}{Ω} \times \qty{69}{mA} = \qty{4.83}{V}$, và $V = \qty{24.8}{V}$. Khi đó $t_0 = \qty{1.43}{ms} \times \ln(1 + 4{,}83/24{,}8) = \qty{0.25}{ms}$, nhỏ hơn $\qty{2.8}{ms}$ mười một lần.

(c) Khi $V$ lớn so với $RI$, cuộn dây chịu một hiệu điện thế gần như cố định $V$, và dòng điện của nó giảm với tốc độ không đổi $V/L$. Trong công thức, $\ln(1 + x) \approx x$ cho $t_0 \approx \tau RI_0/V = LI_0/V = \qty{0.10}{H} \times \qty{69}{mA}/\qty{24.8}{V} = \qty{0.28}{ms}$. Ở đây $x = 0{,}19$ không nhỏ, nên kết quả này cao hơn 10 %.

(d) Cực góp nằm ở $\qty{5}{V} + \qty{24}{V} + \qty{0.8}{V} = \qty{29.8}{V}$, dưới mức $\qty{40}{V}$ của 2N3904. Giới hạn là $V_\mathrm{Z} \le \qty{40}{V} - \qty{5}{V} - \qty{0.8}{V} = \qty{34}{V}$. Người thiết kế chừa một khoảng dư, nên $\qty{24}{V}$ là một lựa chọn hợp lí. Nhả nhanh hơn không tốn thêm năng lượng: cũng $\qty{0.24}{mJ}$ ấy đi vào điốt Zener thay vì vào điện trở của cuộn dây.
:::

::: answer exr:trn-gate-charge
(a) $\qty{26}{ns}$. (b) $\qty{0.54}{nJ}$. (c) $\qty{3.3}{\mu A}$, bằng một phần mười mức $\qty{33}{\mu A}$ qua điện trở khi chân ở mức cao.
:::

::: solution exr:trn-gate-charge
(a) Cực cổng theo $V(t) = \qty{3.3}{V}\,(1 - \mathrm{e}^{-t/RC})$, với $RC = \qty{11}{ns}$. Nó đạt $\qty{3.0}{V}$ khi $\mathrm{e}^{-t/RC} = 0{,}3/3{,}3$, tức là ở $t = \qty{11}{ns} \times \ln 11 = \qty{26}{ns}$.

(b) Chân chuyển điện tích $CV = \qty{50}{pF} \times \qty{3.3}{V} = \qty{165}{pC}$ qua $\qty{3.3}{V}$, nên nó cấp $CV^2 = \qty{0.54}{nJ}$. Một nửa được tích trong cực cổng, nửa kia biến thành nhiệt trong điện trở.

(c) Mỗi chu kì lấy điện tích $\qty{165}{pC}$ từ chân, nên dòng điện trung bình là $\qty{165}{pC} \times \qty{20000}{s^{-1}} = \qty{3.3}{\mu A}$. Điện trở $\qty{100}{kΩ}$ lấy $\qty{33}{\mu A}$ khi chân ở mức cao. Cả hai đều rất nhỏ so với $\qty{6.7}{mA}$ của khoá lưỡng cực.
:::

::: answer exr:trn-square-law
(b) $K = \qty{0.116}{A/V^2}$, và $\qty{0.67}{A}$ so với khoảng $\qty{0.60}{A}$ trên hình. (c) $\qty{14}{Ω}$; LED nhận khoảng $\qty{9.2}{mA}$, nên nó vẫn sáng.
:::

::: hint exr:trn-square-law
Đặt $x = V_\mathrm{GS} - V_\mathrm{th}$. Độ dốc của phần dưới ở $V_\mathrm{DS} = 0$ là $\mathrm{d}I_\mathrm{D}/\mathrm{d}V_\mathrm{DS}$, và điện trở là nghịch đảo của nó. Với câu (c), kiểm tra rằng dòng điện của LED nhỏ hơn phần nằm ngang, $Kx^2$.
:::

::: solution exr:trn-square-law
(a) Đặt $x = V_\mathrm{GS} - V_\mathrm{th}$. Ở $V_\mathrm{DS} = x$, phần dưới cho $K(2x^2 - x^2) = Kx^2$, đúng bằng giá trị của phần trên, nên hai phần gặp nhau. Độ dốc của phần dưới là $K(2x - 2V_\mathrm{DS})$, bằng $2Kx$ ở $V_\mathrm{DS} = 0$. Vậy $R_\mathrm{on} = 1/(2Kx)$.

(b) $x = \qty{2.4}{V}$, nên $K = 1/(2 \times \qty{1.8}{Ω} \times \qty{2.4}{V}) = \qty{0.116}{A/V^2}$. Phần nằm ngang là $Kx^2 = 0{,}116 \times 2{,}4^2 = \qty{0.67}{A}$. Mô hình của @fig:trn-mosfet-curves cho $\qty{604}{mA}$ ở $\qty{4.5}{V}$, ít hơn 10 %, vì dòng điện của nó tăng chậm hơn khi dòng điện lớn.

(c) Lúc này $x = \qty{0.3}{V}$ và $R_\mathrm{on} = 1/(2 \times 0{,}116 \times 0{,}3) = \qty{14}{Ω}$. Với LED ở $\qty{1.76}{V}$, dòng điện sẽ là $(\qty{5.0}{V} - \qty{1.76}{V})/(\qty{330}{Ω} + \qty{14}{Ω}) = \qty{9.4}{mA}$. Nhưng phần nằm ngang chỉ là $Kx^2 = \qty{10.4}{mA}$, nên kênh dẫn ở gần chỗ gập, và điện trở của nó ở đó lớn hơn $R_\mathrm{on}$. Giải định luật của phần dưới cùng với đường của điện trở cho $V_\mathrm{DS} = \qty{0.20}{V}$ và $\qty{9.2}{mA}$. LED vẫn sáng, nhưng khoảng dư nhỏ. Mô hình đơn giản này bi quan hơn mô hình trên hình.
:::

::: answer exr:trn-bias-design
(a) $\qty{1.2}{kΩ}$. (b) $\qty{5.6}{kΩ}$. (c) $R_\mathrm{Th} = \qty{12}{kΩ}$, $V_\mathrm{Th} = \qty{1.93}{V}$; $R_1 = \qty{82}{kΩ}$, $R_2 = \qty{15}{kΩ}$. (d) $\qty{0.90}{mA}$, $\qty{0.93}{mA}$ và $\qty{0.97}{mA}$; cực góp ở $\qty{7.0}{V}$, $\qty{6.8}{V}$ và $\qty{6.6}{V}$.
:::

::: solution exr:trn-bias-design
(a) $R_\mathrm{E} = \qty{1.2}{V}/\qty{1.0}{mA} = \qty{1.2}{kΩ}$, với $I_\mathrm{E} \approx I_\mathrm{C}$.

(b) Mép vùng bão hoà ở $\qty{1.4}{V}$, nên cực góp cần nằm ở $(\qty{12}{V} + \qty{1.4}{V})/2 = \qty{6.7}{V}$. Khi đó $R_\mathrm{C} = \qty{5.3}{V}/\qty{1.0}{mA} = \qty{5.3}{kΩ}$, và giá trị gần nhất là $\qty{5.6}{kΩ}$.

(c) $R_\mathrm{Th} = 100 \times \qty{1.2}{kΩ}/10 = \qty{12}{kΩ}$. Dòng điện cực gốc là $\qty{1.0}{mA}/150 = \qty{6.7}{\mu A}$, nên $V_\mathrm{Th} = \qty{1.2}{V} + \qty{0.65}{V} + \qty{6.7}{\mu A} \times \qty{12}{kΩ} = \qty{1.93}{V}$. Từ $R_\mathrm{Th} = R_1R_2/(R_1 + R_2)$ và $V_\mathrm{Th} = V_\mathrm{CC}R_2/(R_1 + R_2)$ suy ra $R_1 = R_\mathrm{Th}V_\mathrm{CC}/V_\mathrm{Th} = \qty{75}{kΩ}$ và $R_2 = R_\mathrm{Th}V_\mathrm{CC}/(V_\mathrm{CC} - V_\mathrm{Th}) = \qty{14.3}{kΩ}$. Làm tròn $R_2$ thành $\qty{15}{kΩ}$, thì muốn giữ $V_\mathrm{Th}$ cần $R_1 = \qty{78}{kΩ}$, nên chọn $\qty{82}{kΩ}$.

(d) Bây giờ $V_\mathrm{Th} = \qty{12}{V} \times 15/97 = \qty{1.86}{V}$ và $R_\mathrm{Th} = \qty{12.7}{kΩ}$. Với $\beta = 150$, @eq:trn-bias cho $I_\mathrm{E} = \qty{1.21}{V}/(\qty{1.2}{kΩ} + \qty{0.084}{kΩ}) = \qty{0.94}{mA}$, nên $I_\mathrm{C} = \qty{0.93}{mA}$ và cực góp nằm ở $\qty{12}{V} - \qty{0.93}{mA} \times \qty{5.6}{kΩ} = \qty{6.8}{V}$. Với 100 và 300, cũng các bước ấy cho $\qty{0.90}{mA}$ và $\qty{0.97}{mA}$. Việc làm tròn hạ dòng điện 7 %, không có hại gì. Khoảng chênh của $\beta$ làm dòng điện đổi 7 % từ đầu này tới đầu kia.
:::

::: answer exr:trn-input-resistance
(c) Điện trở vào là $\qty{5.0}{kΩ}$, $\qty{5.8}{kΩ}$ và $\qty{6.8}{kΩ}$; hệ số khuếch đại là $-36{,}7$, $-36{,}8$ và $-36{,}9$. Điện trở vào phụ thuộc vào $\beta$, còn hệ số khuếch đại hầu như không.
:::

::: hint exr:trn-input-resistance
Dòng điện $i_\mathrm{b}$ vào cực gốc và dòng điện $\beta i_\mathrm{b}$ của nguồn dòng đều chảy ra qua $R_\mathrm{E}$. Viết $v_\mathrm{in}$ theo vòng mạch qua cực gốc và cực phát.
:::

::: solution exr:trn-input-resistance
(a) Dòng điện cực gốc chảy qua $r_\pi$, nên $v_\mathrm{be} = i_\mathrm{b}r_\pi$, và nguồn dòng mang $g_\mathrm{m}v_\mathrm{be} = \beta i_\mathrm{b}$. Cả hai cùng ra qua $R_\mathrm{E}$, nên $R_\mathrm{E}$ mang $(\beta + 1)i_\mathrm{b}$. Theo vòng mạch, $v_\mathrm{in} = i_\mathrm{b}r_\pi + (\beta + 1)i_\mathrm{b}R_\mathrm{E}$. Vậy cực gốc có điện trở vào $v_\mathrm{in}/i_\mathrm{b} = r_\pi + (\beta + 1)R_\mathrm{E}$. Nhìn từ cực gốc, điện trở cực phát như lớn lên $\beta + 1$ lần.

(b) Đầu ra là $v_\mathrm{out} = -\beta i_\mathrm{b}R_\mathrm{C}$, và cùng với (a)
$$ A = -\frac{\beta R_\mathrm{C}}{r_\pi + (\beta + 1)R_\mathrm{E}} = -\frac{R_\mathrm{C}}{1/g_\mathrm{m} + R_\mathrm{E}(\beta + 1)/\beta} , $$
vì $r_\pi/\beta = 1/g_\mathrm{m}$. Khi $\beta$ lớn, đây chính là @eq:trn-degen.

(c) $g_\mathrm{m} = \qty{0.947}{mA}/\qty{25.69}{mV} = \qty{36.9}{mS}$. Với $\beta = 150$, $r_\pi = \qty{4.07}{kΩ}$ và cực gốc có $\qty{4.07}{kΩ} + 151 \times \qty{100}{Ω} = \qty{19.2}{kΩ}$. Mắc song song với cầu chia áp $\qty{8.25}{kΩ}$, tầng có $\qty{5.8}{kΩ}$. Hệ số khuếch đại là $-150 \times \qty{4.7}{kΩ}/\qty{19.2}{kΩ} = -36{,}8$. Với $\beta = 100$, cực gốc có $\qty{12.8}{kΩ}$, tầng có $\qty{5.0}{kΩ}$, và hệ số khuếch đại là $-36{,}7$. Với $\beta = 300$, các giá trị ấy là $\qty{38.2}{kΩ}$, $\qty{6.8}{kΩ}$ và $-36{,}9$. Điện trở vào thay đổi một phần ba, còn hệ số khuếch đại chỉ đổi nửa phần trăm.
:::

::: answer exr:trn-mic-distortion
(a) Khoảng 5 %, với đầu ra $\qty{0.78}{V}$. (b) Đầu ra $\qty{0.19}{V}$; ở đó tầng có nối thoát có độ méo 1,2 %, còn tầng có hồi tiếp âm khoảng 0,25 %.
:::

::: solution exr:trn-mic-distortion
(a) Theo @eq:trn-hd2, $\mathrm{HD}_2 \approx \qty{5}{mV}/(4 \times \qty{25.7}{mV}) = 4{,}9 \%$. Đầu ra là $155 \times \qty{5}{mV} = \qty{0.78}{V}$.

(b) Đầu ra là $37 \times \qty{5}{mV} = \qty{0.19}{V}$. Tầng có nối thoát cho đầu ra ấy từ $\qty{0.19}{V}/155 = \qty{1.2}{mV}$, với độ méo $\qty{1.2}{mV}/\qty{103}{mV} = 1{,}2 \%$. Tầng có hồi tiếp âm có khoảng $1{,}2 \%/4{,}7 = 0{,}25 \%$. Mô hình của @fig:trn-distortion cho 0,22 %. Tầng có hồi tiếp âm cho một phần tư đầu ra, với độ méo bằng một phần hai mươi độ méo ở câu (a).
:::

::: answer exr:trn-pickup
(a) Khoảng $\qty{6.7}{MHz}$. (b) 5,5 %; khoảng $\qty{0.19}{MHz}$. (c) Khoảng 360. Sự mất tín hiệu ở câu (b) quan trọng hơn nhiều.
:::

::: solution exr:trn-pickup
(a) Điện dung tác dụng như $(1 + 28) \times \qty{4}{pF} = \qty{116}{pF}$. Nó thấy $\qty{212}{Ω} \parallel \qty{5.8}{kΩ} = \qty{204}{Ω}$, nên tần số góc là $1/(2\pi \times \qty{204}{Ω} \times \qty{116}{pF}) = \qty{6.7}{MHz}$.

(b) Bộ thu âm và tầng tạo thành một cầu chia áp: $\qty{5.8}{kΩ}/(\qty{100}{kΩ} + \qty{5.8}{kΩ}) = 5{,}5 \%$. Điện dung tác dụng như $38 \times \qty{4}{pF} = \qty{152}{pF}$, và nó thấy $\qty{100}{kΩ} \parallel \qty{5.8}{kΩ} = \qty{5.45}{kΩ}$. Tần số góc là $1/(2\pi \times \qty{5.45}{kΩ} \times \qty{152}{pF}) = \qty{0.19}{MHz}$.

(c) Tần số góc $\qty{20}{kHz}$ cần $1/(2\pi \times \qty{5.45}{kΩ} \times \qty{20}{kHz}) = \qty{1.46}{nF}$, tức là $365 \times \qty{4}{pF}$. Vậy hệ số khuếch đại phải khoảng 360. Tầng đã bỏ mất 95 % tín hiệu của bộ thu âm trước khi khuếch đại. Đàn ghi-ta cần một điện trở vào cỡ một megaôm. Một tầng phát chung không cho được điện trở ấy, còn một bộ khuếch đại thuật toán ở Chương 5 thì cho được.
:::

::: answer exr:trn-lab-corner
(a) 28,0. (b) Khoảng $\qty{65}{Hz}$. (c) Khoảng $\qty{22}{\mu F}$. (d) Khoảng 3,8.
:::

::: solution exr:trn-lab-corner
(a) Trung bình của 28,1; 27,9; 28,0; 28,2 và 28,0 là 28,0.

(b) Giá trị cần tìm là $28{,}0/\sqrt2 = 19{,}8$. Nó nằm giữa 17,2 ở $\qty{50}{Hz}$ và 20,5 ở $\qty{70}{Hz}$. Trên thang logarit, $f = \qty{50}{Hz} \times 1{,}4^{(19{,}8 - 17{,}2)/(20{,}5 - 17{,}2)} = \qty{65}{Hz}$. Mô hình của tầng cho $\qty{64.5}{Hz}$.

(c) $R = \qty{820}{Ω} \parallel \qty{127}{Ω} = \qty{110}{Ω}$, nên $C = 1/(2\pi \times \qty{110}{Ω} \times \qty{65}{Hz}) = \qty{22}{\mu F}$. Đó đúng là linh kiện trên bảng mạch. Một tụ điện hoá thật có thể lệch 20 %, và bản ghi thực hành sẽ cho thấy điều đó ở đây.

(d) Khi tụ thoát coi như hở, cực phát có $\qty{920}{Ω}$, và hệ số khuếch đại là $\qty{3.57}{kΩ}/(\qty{27}{Ω} + \qty{920}{Ω}) = 3{,}8$. Số đọc 8,9 ở $\qty{20}{Hz}$ vẫn còn đang giảm.
:::

::: answer exr:trn-battery-power
(a) $\qty{1.1}{mA}$; khoảng 450 giờ. (b) $\qty{10}{mW}$ và $\qty{3.4}{mW}$. (c) $\qty{2.5}{\mu W}$ và $\qty{9.3}{nW}$, tỉ số khoảng 270. Nó lấy từ pin.
:::

::: solution exr:trn-battery-power
(a) Cầu chia áp lấy $\qty{9.0}{V}/\qty{57}{kΩ} = \qty{0.16}{mA}$, và cực góp lấy $\qty{0.95}{mA}$. Tổng cộng là $\qty{1.1}{mA}$, nên pin $\qty{500}{mAh}$ dùng được $\qty{500}{mAh}/\qty{1.1}{mA} = 450$ giờ, gần ba tuần.

(b) Pin cấp $\qty{9.0}{V} \times \qty{1.1}{mA} = \qty{10}{mW}$. Tranzito có $V_\mathrm{CE} = \qty{4.5}{V} - \qty{0.88}{V} = \qty{3.6}{V}$, và tiêu thụ $\qty{3.6}{V} \times \qty{0.95}{mA} = \qty{3.4}{mW}$.

(c) Một hình sin có đỉnh $V$ cho công suất $V^2/(2R)$. Đầu ra có $(\qty{0.29}{V})^2/(2 \times \qty{16.7}{kΩ}) = \qty{2.5}{\mu W}$, còn đầu vào có $(\qty{10.4}{mV})^2/(2 \times \qty{5.8}{kΩ}) = \qty{9.3}{nW}$. Tỉ số khoảng 270. Tín hiệu ở cực gốc không cấp công suất cho đầu ra: nó chỉ điều khiển dòng điện của pin. Chỉ một phần bốn nghìn của $\qty{10}{mW}$ từ pin tới được tải dưới dạng tín hiệu; phần còn lại biến thành nhiệt.
:::
