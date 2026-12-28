---
title: Lời giải
source: content/E2-electronics/04-transistors/solutions.md
source_hash: "b0db6205"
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
