---
title: Lời giải
source: content/E2-electronics/03-diodes/solutions.md
source_hash: "f0b6c97e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dio-ready
1. $I = (\qty{5.0}{V} - V)/\qty{1.0}{kΩ}$. Đường này cắt trục dòng điện tại $\qty{5.0}{mA}$, nơi $V = 0$, và cắt trục hiệu điện thế tại $\qty{5.0}{V}$, nơi $I = 0$.
2. $RC = 10^{-3} \times 120 = \qty{0.12}{s}$. Sau $\qty{10}{ms}$, hiệu điện thế là $12\,\mathrm{e}^{-0{,}010/0{,}12} = \qty{11.04}{V}$, tức giảm $\qty{0.96}{V}$. Một dòng không đổi $\qty{100}{mA}$ cho $I\,\Delta t/C = 0{,}100 \times 0{,}010/10^{-3} = \qty{1.0}{V}$. Hai kết quả gần nhau, vì $\qty{10}{ms}$ ngắn so với $RC$, và dòng điện qua $\qty{120}{Ω}$ bắt đầu ở $\qty{100}{mA}$.
3. $\sqrt{2} \times \qty{9.0}{V} = \qty{12.7}{V}$.
4. $230 \times 80/2000 = \qty{9.2}{V}$ hiệu dụng.
5. $\ln 10 = 2{,}303$. $\mathrm{e}^{4{,}6} = 99{,}5$, gần bằng 100, vì $4{,}6$ gần bằng $2\ln 10$. $x = \ln 1000 = 6{,}91$.
:::

::: answer chk:dio-one-way
1. $\qty{4.5}{V} - \qty{0.7}{V} = \qty{3.8}{V}$, vừa đúng hiệu điện thế định mức của bóng đèn.
2. $\qty{0.73}{V}/\qty{10}{mA} = \qty{73}{Ω}$. Ở $\qty{1}{mA}$, tỉ số này là $\qty{0.62}{V}/\qty{1}{mA} = \qty{620}{Ω}$, gấp hơn tám lần. Tỉ số đó không phải một tính chất cố định của điốt.
3. Gần như toàn bộ $\qty{9.0}{V}$ nằm trên điốt. Dòng điện tối đa là $\qty{25}{nA}$, chỉ gây sụt áp $\qty{25}{nA} \times \qty{470}{Ω} = \qty{12}{\mu V}$ trên điện trở.
4. Với $\qty{24}{V}$ qua $\qty{2.2}{kΩ}$, mô hình điốt lí tưởng là tốt: nó cho $\qty{10.9}{mA}$, so với $\qty{10.6}{mA}$ khi tính cả sụt áp, tức cao hơn 3 %. Với pin $\qty{1.5}{V}$, sụt áp bằng một nửa nguồn, và kết quả phụ thuộc vào giá trị chính xác của sụt áp. Khi đó hãy dùng đường đặc trưng, hoặc ít nhất là mô hình sụt áp kèm điện trở.
:::

::: answer chk:dio-shockley
1. $V_\mathrm{T} = k_\mathrm{B}T/e$ cho $\qty{23.5}{mV}$ ở $\qty{273.15}{K}$ và $\qty{32.2}{mV}$ ở $\qty{373.15}{K}$.
2. Với $n = 1{,}0$, mỗi lần dòng điện tăng gấp mười ứng với $\qty{59.2}{mV}$. Vậy hiệu điện thế là $\qty{0.659}{V}$ ở $\qty{20}{mA}$ và $\qty{0.541}{V}$ ở $\qty{0.20}{mA}$.
3. $r_\mathrm{d} = nV_\mathrm{T}/I_\mathrm{D} = 1{,}5 \times \qty{25.7}{mV}/I_\mathrm{D}$: $\qty{385}{Ω}$ ở $\qty{0.10}{mA}$ và $\qty{7.7}{Ω}$ ở $\qty{5.0}{mA}$.
4. Qua $\qty{20}{K}$, với $\qty{1.8}{mV/K}$, hiệu điện thế giảm $\qty{36}{mV}$, còn $\qty{0.579}{V}$.
:::

::: answer chk:dio-rectifiers
1. Giá trị đỉnh là $\sqrt{2} \times \qty{6.0}{V} = \qty{8.49}{V}$, và giá trị trung bình là $\qty{8.49}{V}/\pi = \qty{2.70}{V}$.
2. Các đỉnh lặp lại với tần số $\qty{120}{Hz}$, nên $C \ge \qty{0.050}{A}/(\qty{120}{Hz} \times \qty{0.5}{V}) = \qty{833}{\mu F}$. Trong thực tế, ta chọn $\qty{1000}{\mu F}$.
3. Mạch chỉnh lưu nửa chu kì cho một đỉnh trong mỗi chu kì, mạch cầu cho hai đỉnh. Vậy giữa hai đỉnh, tụ điện phải cấp điện cho tải lâu gấp đôi, và mất lượng điện tích gấp đôi.
4. Điện áp gợn sóng giảm còn khoảng một nửa. Các xung ngắn lại, vì nguồn gặp hiệu điện thế của tụ ở gần đỉnh hơn. Cùng một lượng điện tích chạy qua trong thời gian ngắn hơn, nên dòng điện đỉnh tăng lên.
:::

::: answer chk:dio-charger
1. $\Delta V = \qty{0.080}{A}/(\qty{100}{Hz} \times \qty{22e-6}{F}) = \qty{36}{V}$.
2. Giá trị đỉnh là $\sqrt{2} \times \qty{220}{V} = \qty{311}{V}$, và $\tfrac12 CV^2 = \tfrac12 \times 10^{-5} \times 311^2 = \qty{0.48}{J}$.
3. Hiệu điện thế trên mỗi vòng dây là $\omega B_0 A/\sqrt2$. Với ít vòng dây hơn, mỗi vòng phải chịu hiệu điện thế lớn hơn, nên từ trường trong lõi phải dao động với biên độ lớn hơn, vượt quá mức $\qty{1.2}{T}$ mà ở đó sắt bị bão hoà. Một lõi nhỏ hơn ở $\qty{50}{Hz}$ cần nhiều vòng dây hơn, chứ không phải ít hơn.
4. Điốt Schottky tiêu hao $\qty{0.45}{V} \times \qty{3.0}{A} = \qty{1.35}{W}$, bằng 9 % công suất ra $\qty{15}{W}$. Tranzito tiêu hao $(\qty{3.0}{A})^2 \times \qty{0.010}{Ω} = \qty{0.09}{W}$.
:::

::: answer chk:dio-zener-led
1. Điện trở chịu $\qty{12}{V} - \qty{5.1}{V} = \qty{6.9}{V}$ và có dòng $\qty{6.9}{mA}$, tất cả đi qua điốt. Điốt tiêu thụ $\qty{6.9}{mA} \times \qty{5.1}{V} = \qty{35}{mW}$.
2. $R = (\qty{5.0}{V} - \qty{2.4}{V})/\qty{10}{mA} = \qty{260}{Ω}$. Giá trị thông dụng $\qty{270}{Ω}$ cho $\qty{2.6}{V}/\qty{270}{Ω} = \qty{9.6}{mA}$.
3. $\qty{1240}{eV nm}/\qty{940}{nm} = \qty{1.32}{eV}$, nên điện áp thuận vào khoảng $\qty{1.3}{V}$.
4. Dòng điện là $0{,}2 \times \qty{75}{\mu A} = \qty{15}{\mu A}$. Nó cho $\qty{71}{mV}$ trên $\qty{4.7}{kΩ}$ và $\qty{1.5}{V}$ trên $\qty{100}{kΩ}$; điốt vẫn còn $\qty{3.5}{V}$ điện áp ngược.
:::

## Bài tập

::: answer exr:dio-two-in-series
(a) $\qty{3.6}{mA}$. (b) Khoảng $\qty{0.68}{V}$ mỗi điốt, nên $\qty{3.64}{mA}$. (c) Cả cặp có hệ số lí tưởng $2n = 4{,}0$ và cùng $I_\mathrm{S}$.
:::

::: solution exr:dio-two-in-series
(a) $I = (\qty{5.0}{V} - 2 \times \qty{0.7}{V})/\qty{1.0}{kΩ} = \qty{3.6}{mA}$.

(b) Ở $\qty{3.6}{mA}$, đường đặc trưng cho khoảng $\qty{0.68}{V}$ trên một điốt. Khi đó $I = (\qty{5.0}{V} - \qty{1.36}{V})/\qty{1.0}{kΩ} = \qty{3.64}{mA}$, và hiệu điện thế ở dòng điện này vẫn là $\qty{0.68}{V}$, nên kết quả đã ổn định.

(c) Mỗi điốt có cùng dòng điện $I$, nên mỗi điốt có hiệu điện thế $nV_\mathrm{T}\ln(I/I_\mathrm{S} + 1)$. Cả cặp có gấp đôi giá trị đó, $2nV_\mathrm{T}\ln(I/I_\mathrm{S} + 1)$. Đây chính là @eq:dio-voltage với $n$ thay bằng $2n = 4{,}0$ và cùng $I_\mathrm{S}$. Mỗi lần dòng điện tăng gấp mười, sụt áp trên cả cặp tăng $\qty{237}{mV}$.
:::

::: answer exr:dio-backup
(a) Điốt của nguồn USB; $\qty{4.38}{V}$. (b) $\qty{1.38}{V}$ theo chiều ngược; tối đa $\qty{25}{nA}$. (c) $\qty{2.38}{V}$. (d) Nguồn USB sẽ đẩy dòng điện vào pin.
:::

::: solution exr:dio-backup
(a) Hai điốt gặp nhau ở đồng hồ. Nếu cả hai cùng dẫn, đồng hồ sẽ vừa ở $\qty{4.38}{V}$ vừa ở $\qty{2.38}{V}$, điều không thể xảy ra. Điốt của nguồn USB dẫn điện và giữ đồng hồ ở $\qty{5.0}{V} - \qty{0.62}{V} = \qty{4.38}{V}$.

(b) Điốt của pin có $\qty{4.38}{V}$ ở catốt và $\qty{3.0}{V}$ ở anốt: nó bị phân cực ngược $\qty{1.38}{V}$. Nó chỉ cho qua dòng ngược, tối đa $\qty{25}{nA}$ như bảng thông số cho ở $\qty{20}{V}$, và còn nhỏ hơn ở hiệu điện thế nhỏ này.

(c) Lúc này chỉ điốt của pin có thể dẫn, và đồng hồ nhận $\qty{3.0}{V} - \qty{0.62}{V} = \qty{2.38}{V}$.

(d) Nếu nối thẳng, pin sẽ bị đặt ở $\qty{5.0}{V}$, và nguồn sẽ đẩy một dòng điện lớn vào pin. Pin cúc áo không được chế tạo để sạc lại, nên nó có thể bị chảy dịch hoặc nổ. Điốt chỉ cho dòng điện chạy ra khỏi mỗi nguồn.
:::

::: answer exr:dio-model-error
(a) Cao hơn một phần $\qty{0.7}{V}/(V_\mathrm{s} - \qty{0.7}{V})$. (b) $V_\mathrm{s} = \qty{7.7}{V}$. (c) Trên $\qty{10.7}{V}$.
:::

::: solution exr:dio-model-error
(a) Dòng điện thật vào khoảng $(V_\mathrm{s} - \qty{0.7}{V})/R$. Mô hình lí tưởng cho $V_\mathrm{s}/R$, cao hơn $\qty{0.7}{V}/R$, tức bằng phần $\qty{0.7}{V}/(V_\mathrm{s} - \qty{0.7}{V})$ của dòng điện thật.

(b) $\qty{0.7}{V}/(V_\mathrm{s} - \qty{0.7}{V}) \le 0{,}10$ cho $V_\mathrm{s} \ge \qty{7.7}{V}$, gấp mười một lần sụt áp.

(c) Sụt áp cố định sai nhiều nhất $\qty{0.1}{V}$, nên dòng điện sai nhiều nhất một phần $\qty{0.1}{V}/(V_\mathrm{s} - \qty{0.7}{V})$. Phần này không quá 1 % khi $V_\mathrm{s} \ge \qty{10.7}{V}$.
:::

::: answer exr:dio-fit-sheet
(a) $n = 2{,}14$. (b) $I_\mathrm{S} = \qty{14}{nA}$. (c) $n = 2{,}03$, với $I_\mathrm{S} = \qty{8.3}{nA}$; giá trị này gần với đường khớp hơn.
:::

::: solution exr:dio-fit-sheet
(a) Ba lần tăng gấp mười làm hiệu điện thế tăng $\qty{0.38}{V}$, nên mỗi lần tăng $\qty{0.127}{V}$. Theo @eq:dio-decade, $n = \qty{0.127}{V}/(V_\mathrm{T}\ln 10) = \qty{0.127}{V}/\qty{59.2}{mV} = 2{,}14$.

(b) Khi dòng điện lớn hơn nhiều so với $I_\mathrm{S}$, định luật cho $I_\mathrm{S} = I_\mathrm{D}\,\mathrm{e}^{-V_\mathrm{D}/(nV_\mathrm{T})}$. Với $nV_\mathrm{T} = 2{,}14 \times \qty{25.7}{mV} = \qty{55.0}{mV}$, ta được $\qty{0.1}{mA} \times \mathrm{e}^{-0{,}49/0{,}0550} = \qty{14}{nA}$.

(c) Ở $\qty{100}{mA}$, điện trở chiếm $\qty{0.100}{A} \times \qty{0.2}{Ω} = \qty{0.02}{V}$, nên lớp chuyển tiếp còn $\qty{0.85}{V}$. Bây giờ mỗi lần tăng gấp mười thêm $\qty{0.36}{V}/3 = \qty{0.120}{V}$, nên $n = 2{,}03$ và $I_\mathrm{S} = \qty{8.3}{nA}$. Kết quả này gần với đường khớp ở @fig:dio-log-curve, $n = 2{,}0$ và $I_\mathrm{S} = \qty{6.8}{nA}$, vốn đã tính đến cùng điện trở ấy. Nếu bỏ qua điện trở, sụt áp trên nó ở dòng lớn làm như thể mỗi lần tăng gấp mười cần thêm nhiều vôn hơn, và $n$ ra quá lớn.
:::

::: answer exr:dio-thermometer
(a) $\qty{77}{°C}$. (b) $\qty{0.2}{K}$, hầu như không đáng kể. (c) $\qty{2.6}{K}$.
:::

::: solution exr:dio-thermometer
(a) Hiệu điện thế đã giảm $\qty{95}{mV}$; với $\qty{1.84}{mV/K}$, mức giảm này ứng với $\qty{52}{K}$. Trà có nhiệt độ $25 + 52 = \qty{77}{°C}$.

(b) Điốt tiêu thụ $\qty{1.0}{mA} \times \qty{0.615}{V} = \qty{0.62}{mW}$, làm nó nóng hơn trà nhiều nhất $\qty{0.62}{mW} \times \qty{350}{K/W} = \qty{0.2}{K}$. Con số này nhỏ hơn nửa kelvin mà một đồng hồ có độ phân giải $\qty{1}{mV}$ phân biệt được. Trong nước, điốt toả nhiệt tốt hơn trong không khí, nên độ tăng nhiệt còn nhỏ hơn nữa.

(c) Ở $\qty{10}{mA}$, điốt tiêu thụ $\qty{7.3}{mW}$ và tự nóng lên tới $\qty{2.6}{K}$. Nhiệt kế khi đó đo nhiệt độ của điốt chứ không phải của trà. Dòng điện nhỏ thì tốt hơn.
:::

::: answer exr:dio-ptat
(b) $\qty{53.4}{mV}$, tăng $\qty{0.179}{mV/K}$. (c) Khoảng $\qty{3}{K}$.
:::

::: hint exr:dio-ptat
Viết @eq:dio-voltage cho mỗi điốt rồi trừ cho nhau; logarit của một tỉ số bằng hiệu các logarit. Ở câu (c), độ chênh tỉ lệ với $nT$, nên sai số của $n$ trở thành sai số của $T$ với cùng tỉ lệ phần trăm.
:::

::: solution exr:dio-ptat
(a) Khi dòng điện lớn hơn nhiều so với $I_\mathrm{S}$, @eq:dio-voltage cho $V_1 = nV_\mathrm{T}\ln(I/I_\mathrm{S})$ và $V_2 = nV_\mathrm{T}\ln(8I/I_\mathrm{S})$. Độ chênh giữa chúng là $nV_\mathrm{T}[\ln(8I/I_\mathrm{S}) - \ln(I/I_\mathrm{S})] = nV_\mathrm{T}\ln 8$. Cả $I$ lẫn $I_\mathrm{S}$ đều triệt tiêu, miễn là hai điốt có cùng $I_\mathrm{S}$ và cùng nhiệt độ.

(b) $\qty{25.69}{mV} \times \ln 8 = \qty{53.4}{mV}$. Độ chênh tỉ lệ với nhiệt độ tuyệt đối, nên nó tăng $\qty{53.4}{mV}/\qty{298.15}{K} = \qty{0.179}{mV/K}$.

(c) Vi mạch tính $T$ bằng cách chia độ chênh cho $(nk_\mathrm{B}/e)\ln 8$. Sai số 1 % của $n$ cho sai số 1 % của $T$, tức $\qty{3}{K}$ ở $\qty{300}{K}$. Hai điốt nằm cạnh nhau trên một vi mạch được chế tạo qua cùng các bước, nên chúng có chung $I_\mathrm{S}$ và $n$, và ở cùng nhiệt độ. Hai điốt rời có thể có $I_\mathrm{S}$ khác nhau hàng chục phần trăm, và điều đó sẽ thêm vào một độ lệch lớn.
:::

::: answer exr:dio-half-wave
(a) $\qty{7.79}{V}$. (b) $\qty{0.45}{V}$; $\qty{7.33}{V}$. (c) $\qty{16.3}{V}$.
:::

::: solution exr:dio-half-wave
(a) $\sqrt{2} \times \qty{6.0}{V} - \qty{0.7}{V} = \qty{8.49}{V} - \qty{0.7}{V} = \qty{7.79}{V}$.

(b) Mạch chỉnh lưu nửa chu kì cho một đỉnh trong mỗi chu kì, nên $f_\mathrm{r} = \qty{50}{Hz}$ và $\Delta V = \qty{0.050}{A}/(\qty{50}{Hz} \times \qty{2200e-6}{F}) = \qty{0.45}{V}$. Hiệu điện thế thấp nhất là $\qty{7.33}{V}$.

(c) Catốt giữ ở khoảng $\qty{7.79}{V}$, còn anốt ở $\qty{-8.49}{V}$. Điốt chịu điện áp ngược $\qty{16.3}{V}$, gần gấp đôi giá trị đỉnh của nguồn.
:::

::: answer exr:dio-supply
(a) $\qty{815}{\mu F}$. (b) $\qty{1000}{\mu F}$. (c) Khoảng $\qty{0.95}{W}$.
:::

::: hint exr:dio-supply
Hãy thiết kế cho trường hợp xấu nhất: giá trị đỉnh khi điện lưới thấp, trừ đi hai lần sụt áp và điện áp gợn sóng, vẫn phải còn $\qty{7.0}{V}$. Ở câu (c), hiệu điện thế vào trung bình của bộ ổn áp xấp xỉ bằng giá trị đỉnh trừ đi một nửa điện áp gợn sóng.
:::

::: solution exr:dio-supply
(a) Khi điện lưới thấp, giá trị đỉnh của nguồn là $0{,}9 \times \sqrt{2} \times \qty{9.0}{V} = \qty{11.46}{V}$, và tụ điện được nạp tới $\qty{11.46}{V} - \qty{2.0}{V} = \qty{9.46}{V}$. Khi đó điện áp gợn sóng tối đa là $\qty{9.46}{V} - \qty{7.0}{V} = \qty{2.46}{V}$. Theo @eq:dio-ripple với $f_\mathrm{r} = \qty{100}{Hz}$, $C \ge \qty{0.200}{A}/(\qty{100}{Hz} \times \qty{2.46}{V}) = \qty{815}{\mu F}$.

(b) Tụ $\qty{680}{\mu F}$ quá nhỏ, nên chọn $\qty{1000}{\mu F}$. Tụ này cho điện áp gợn sóng $\qty{2.0}{V}$ và hiệu điện thế vào thấp nhất $\qty{7.46}{V}$ khi điện lưới thấp, còn dư một chút.

(c) Ở điện lưới bình thường, giá trị đỉnh là $\qty{12.73}{V} - \qty{2.0}{V} = \qty{10.73}{V}$, và hiệu điện thế vào trung bình vào khoảng $\qty{10.73}{V} - \qty{1.0}{V} = \qty{9.7}{V}$. Bộ ổn áp biến $(\qty{9.7}{V} - \qty{5.0}{V}) \times \qty{0.200}{A} = \qty{0.95}{W}$ thành nhiệt, gần bằng $\qty{1.0}{W}$ mà tải nhận được.
:::

::: answer exr:dio-pulse-rms
(a) $\qty{0.83}{A}$; $\qty{0.29}{A}$ hiệu dụng. (b) Khoảng 8 lần. (c) Khoảng $\qty{0.40}{ms}$, $\qty{2.5}{A}$, và nhiệt gấp khoảng 25 lần nhiệt của dòng không đổi $\qty{0.10}{A}$.
:::

::: solution exr:dio-pulse-rms
(a) $\qty{1.0}{mC}/\qty{1.2}{ms} = \qty{0.83}{A}$. Bình phương dòng điện bằng $(\qty{0.83}{A})^2$ trong 12 % thời gian và bằng không trong phần còn lại. Vậy trung bình bình phương là $0{,}12 \times 0{,}83^2$, và giá trị hiệu dụng là $\qty{0.83}{A} \times \sqrt{0{,}12} = \qty{0.29}{A}$.

(b) Nhiệt tỉ lệ với trung bình bình phương: $(0{,}29/0{,}10)^2 = 8{,}3$ lần nhiệt của dòng không đổi $\qty{0.10}{A}$.

(c) Các điốt bắt đầu dẫn khi nguồn đã lên tới cách đỉnh một khoảng bằng điện áp gợn sóng: $V_\mathrm{p}(\omega t)^2/2 = \qty{0.10}{V}$. Với $\omega = 2\pi \times \qty{50}{Hz} = \qty{314}{s^{-1}}$, $t = \sqrt{2 \times 0{,}10/12{,}7}/314 = \qty{0.40}{ms}$. Cùng $\qty{1.0}{mC}$ trong $\qty{0.40}{ms}$ là $\qty{2.5}{A}$. Giá trị hiệu dụng là $\qty{2.5}{A} \times \sqrt{0{,}040} = \qty{0.50}{A}$, và nhiệt gấp $(0{,}50/0{,}10)^2 = 25$ lần nhiệt của dòng không đổi. Với $\Delta V = \qty{0.88}{V}$, cùng phép ước lượng này cho $\qty{1.2}{ms}$, đúng bằng độ dài xung ở @fig:dio-ripple. Điện áp gợn sóng nhỏ hơn phải trả giá bằng nhiệt trong biến áp.
:::

::: answer exr:dio-holdup
(a) Khoảng $\qty{30}{ms}$. (b) Một chu kì rưỡi. (c) Tầng chuyển mạch lấy một công suất, và hồi tiếp giữ đầu ra không đổi.
:::

::: solution exr:dio-holdup
(a) Tụ điện nhả ra $\tfrac12 C(V_1^2 - V_2^2) = \tfrac12 \times 10^{-5} \times (285^2 - 100^2) = \qty{0.36}{J}$. Với $\qty{12}{W}$, năng lượng này đủ dùng trong $\qty{0.36}{J}/\qty{12}{W} = \qty{30}{ms}$.

(b) Điện lưới có chu kì $\qty{20}{ms}$, nên bộ sạc vượt qua được một lần mất điện dài một chu kì rưỡi.

(c) Tầng chuyển mạch lấy một công suất, chứ không phải một dòng điện. Khi hiệu điện thế trên tụ giảm, hồi tiếp giữ khoá đóng lâu hơn, và tầng này lấy dòng lớn hơn ở hiệu điện thế thấp hơn. Đầu ra giữ ở $\qty{5.0}{V}$ cho đến khi tụ điện xuống quá thấp, không đủ cho tầng này làm việc. Chỉ năng lượng của tụ và công suất của tải là đáng kể.
:::

::: answer exr:dio-charger-losses
(a) Vào $\qty{11.4}{W}$; hao phí $\qty{1.36}{W}$. (b) 94 %. (c) Thành nhiệt bên trong vỏ.
:::

::: solution exr:dio-charger-losses
(a) Công suất vào là $\qty{10}{W}/0{,}88 = \qty{11.4}{W}$, và công suất hao phí là $\qty{11.4}{W} - \qty{10}{W} = \qty{1.36}{W}$.

(b) Hao phí giảm $\qty{0.80}{W} - \qty{0.04}{W} = \qty{0.76}{W}$, còn $\qty{0.60}{W}$. Hiệu suất trở thành $\qty{10}{W}/\qty{10.6}{W} = 0{,}94$, tức 94 %.

(c) Toàn bộ công suất hao phí biến thành nhiệt trong các linh kiện, và nhiệt phải thoát ra qua lớp vỏ nhựa, vốn dẫn nhiệt kém. Mỗi oát hao phí làm bên trong nóng thêm nhiều kelvin. Hao phí ít hơn nghĩa là bộ sạc mát hơn và bền hơn, hoặc vỏ nhỏ hơn mà nhiệt độ vẫn như cũ.
:::

::: answer exr:dio-led-battery
(a) $\qty{120}{Ω}$. (b) Khoảng $\qty{5}{mA}$. (c) $\qty{6.7}{mA}$, giảm một phần ba; trên $\qty{5.0}{V}$ chỉ giảm một phần tám.
:::

::: solution exr:dio-led-battery
(a) $R = (\qty{3.0}{V} - \qty{1.8}{V})/\qty{10}{mA} = \qty{120}{Ω}$, một giá trị thông dụng.

(b) $(\qty{2.4}{V} - \qty{1.8}{V})/\qty{120}{Ω} = \qty{5.0}{mA}$, bằng một nửa. Ở nửa dòng điện, LED cần hiệu điện thế nhỏ hơn một chút, theo mô hình là khoảng $\qty{1.73}{V}$, nên dòng điện gần $\qty{5.6}{mA}$ hơn.

(c) $(\qty{3.0}{V} - \qty{2.2}{V})/\qty{120}{Ω} = \qty{6.7}{mA}$, kém $\qty{10}{mA}$ một phần ba. Trên $\qty{5.0}{V}$, cũng LED ấy chỉ giảm một phần tám. Độ thay đổi $\Delta V_\mathrm{F}$ làm dòng điện đổi một lượng $\Delta V_\mathrm{F}/R$, còn bản thân dòng điện là $(V_\mathrm{s} - V_\mathrm{F})/R$. Tỉ số của chúng là $\Delta V_\mathrm{F}/(V_\mathrm{s} - V_\mathrm{F})$: phần hiệu điện thế nguồn đặt lên điện trở càng lớn thì độ thay đổi càng nhỏ. Cái giá phải trả là công suất tiêu hao trên điện trở.
:::

::: answer exr:dio-zener-design
(a) $\qty{380}{Ω}$; chọn $\qty{330}{Ω}$. (b) $\qty{69}{mW}$; từ $\qty{5.8}{mA}$ đến $\qty{13.6}{mA}$. (c) $\qty{63}{mV}$. (d) Khoảng $\qty{60}{h}$.
:::

::: solution exr:dio-zener-design
(a) Ở $\qty{7.0}{V}$, điện trở phải cho qua $\qty{2.0}{mA} + \qty{3.0}{mA} = \qty{5.0}{mA}$ khi chịu $\qty{1.9}{V}$, nên $R \le \qty{1.9}{V}/\qty{5.0}{mA} = \qty{380}{Ω}$. Giá trị thông dụng ngay dưới là $\qty{330}{Ω}$, cho $\qty{5.8}{mA}$ ở $\qty{7.0}{V}$ và để lại $\qty{3.8}{mA}$ cho điốt.

(b) Điốt tiêu thụ nhiều nhất khi pin mới và không có tải: $(\qty{9.6}{V} - \qty{5.1}{V})/\qty{330}{Ω} = \qty{13.6}{mA}$, và $\qty{13.6}{mA} \times \qty{5.1}{V} = \qty{69}{mW}$, thấp hơn nhiều so với $\qty{500}{mW}$. Pin cung cấp đúng dòng điện qua điện trở, từ $\qty{13.6}{mA}$ khi mới đến $\qty{5.8}{mA}$ khi gần hết, bất kể tải lấy bao nhiêu.

(c) Đầu ra thấy $\qty{330}{Ω}$ mắc song song với $\qty{35}{Ω}$, tức $\qty{31.6}{Ω}$. Tải thay đổi $\qty{2.0}{mA}$ làm điện áp ra dịch đi $\qty{2.0}{mA} \times \qty{31.6}{Ω} = \qty{63}{mV}$.

(d) Pin cung cấp trung bình khoảng $\qty{10}{mA}$, nên $\qty{600}{mA h}$ dùng được khoảng $\qty{60}{h}$, chừng hai ba ngày. Dòng điện chạy suốt, cả khi cảm biến ngủ và gần như không cần gì. Nguồn chuẩn cho một cảm biến như vậy phải chỉ tốn vài micrôampe, chứ không phải vài miliampe.
:::

::: answer exr:dio-led-colour
(a) $\qty{1.91}{eV}$, $\qty{2.00}{eV}$ và $\qty{2.19}{eV}$; các hiệu là $\qty{-0.11}{V}$, $\qty{0.00}{V}$ và $\qty{+0.21}{V}$. (b) Đến khoảng $\qty{0.2}{V}$. (c) Khoảng $\qty{2.1}{V}$.
:::

::: solution exr:dio-led-colour
(a) Với $hc = \qty{1240}{eV nm}$: $1240/648 = 1{,}91$, $1240/620 = 2{,}00$ và $1240/565 = 2{,}19$, tính bằng electronvôn. Điện áp thuận trừ đi các giá trị này là $\qty{1.8}{V} - \qty{1.91}{V} = \qty{-0.11}{V}$, $\qty{2.0}{V} - \qty{2.00}{V} = \qty{0.00}{V}$ và $\qty{2.4}{V} - \qty{2.19}{V} = \qty{+0.21}{V}$.

(b) Quy tắc đúng đến khoảng $\qty{0.2}{V}$, cỡ một phần mười hiệu điện thế. LED đỏ thứ nhất phát photon có năng lượng lớn hơn $eV_\mathrm{F}$; nhiệt của tinh thể bù phần chênh lệch. LED xanh lục cần nhiều hơn năng lượng photon của nó, vì một phần hiệu điện thế rơi trên điện trở của tinh thể.

(c) $\qty{1240}{eV nm}/\qty{590}{nm} = \qty{2.10}{eV}$, nên vào khoảng $\qty{2.1}{V}$, nằm giữa LED đỏ và LED xanh lục.
:::

::: answer exr:dio-photodiode-voc
(b) $I_\mathrm{S} = \qty{5.7e-11}{A}$; $\qty{0.24}{V}$ ở $\qty{10}{lx}$ và $\qty{0.42}{V}$ ở $\qty{10}{klx}$. (c) $\qty{0.63}{A/W}$; 0,82 số photon.
:::

::: hint exr:dio-photodiode-voc
Khi không có gì nối vào, dòng điện tổng qua điốt bằng không: dòng thuận của lớp chuyển tiếp phải bằng $I_\mathrm{ph}$. Với câu (c), dòng điện $I$ mang $I/e$ electron mỗi giây, còn chùm sáng công suất $P$ mang $P\lambda/(hc)$ photon mỗi giây.
:::

::: solution exr:dio-photodiode-voc
(a) Dòng điện đi ra khỏi điốt bằng dòng thuận của lớp chuyển tiếp trừ đi dòng do ánh sáng, $I_\mathrm{S}(\mathrm{e}^{V/V_\mathrm{T}} - 1) - I_\mathrm{ph}$. Khi không có gì nối vào, dòng này bằng không, nên $\mathrm{e}^{V_\mathrm{oc}/V_\mathrm{T}} = I_\mathrm{ph}/I_\mathrm{S} + 1$ và $V_\mathrm{oc} = V_\mathrm{T}\ln(I_\mathrm{ph}/I_\mathrm{S} + 1)$. Khi $I_\mathrm{ph} \gg I_\mathrm{S}$, số hạng $1$ không đáng kể, và ánh sáng mạnh gấp mười thì hiệu điện thế tăng thêm $V_\mathrm{T}\ln 10 = \qty{59.2}{mV}$ ở $\qty{25}{°C}$.

(b) $I_\mathrm{S} = \qty{47}{\mu A}/(\mathrm{e}^{0{,}350/0{,}02569} - 1) = \qty{47}{\mu A}/(8{,}25 \times 10^{5}) = \qty{5.7e-11}{A}$. Ở $\qty{10}{lx}$, $I_\mathrm{ph} = \qty{0.75}{\mu A}$ và $V_\mathrm{oc} = \qty{25.69}{mV} \times \ln(1{,}32 \times 10^{4}) = \qty{0.24}{V}$. Ở $\qty{10}{klx}$, $I_\mathrm{ph} = \qty{750}{\mu A}$ và $V_\mathrm{oc} = \qty{25.69}{mV} \times \ln(1{,}32 \times 10^{7}) = \qty{0.42}{V}$. Ánh sáng mạnh gấp nghìn lần chỉ thêm ba lần $\qty{59}{mV}$.

(c) Cửa sổ nhận $\qty{1}{mW/cm^2} \times \qty{0.075}{cm^2} = \qty{75}{\mu W}$, nên điốt cho $\qty{47}{\mu A}/\qty{75}{\mu W} = \qty{0.63}{A/W}$. Một photon $\qty{950}{nm}$ mang $\qty{1240}{eV nm}/\qty{950}{nm} = \qty{1.31}{eV}$. Nếu mỗi photon cho một electron, một oát sẽ cho $1/\qty{1.31}{V} = \qty{0.77}{A}$. Điốt cho $0{,}63/0{,}77 = 0{,}82$ lượng đó: cứ năm photon thì bốn photon giải phóng được một electron đến được các chân điốt.
:::

::: answer exr:dio-lab-resolution
(a) $\qty{3.3}{\mu A}$, $\pm 15$ %. (b) Khoảng $\qty{7.7}{mV}$. (c) Khoảng 6 % và $\qty{3}{mV}$. (d) Dưới $\qty{20}{mV}$, sai số của dòng điện vượt quá 10 %.
:::

::: solution exr:dio-lab-resolution
(a) $I = \qty{33}{mV}/\qty{10}{kΩ} = \qty{3.3}{\mu A}$. Mỗi số đọc có thể lệch $\qty{2.4}{mV}$, nên hiệu có thể lệch đến $\qty{4.8}{mV}$, tức 15 % của $\qty{33}{mV}$.

(b) Sai số 15 % của $I$ là sai số $0{,}15$ của $\ln I$. Dọc theo đường đặc trưng, nó ứng với $nV_\mathrm{T} \times 0{,}15 = 2{,}0 \times \qty{25.7}{mV} \times 0{,}15 = \qty{7.7}{mV}$ hiệu điện thế, một sai số lớn so với các điểm khác.

(c) Hai sai số độc lập $\qty{1.5}{mV}$ cho $\sqrt2 \times \qty{1.5}{mV} = \qty{2.1}{mV}$ ở hiệu, tức 6 % của $\qty{33}{mV}$. Sai số này ứng với $2{,}0 \times \qty{25.7}{mV} \times 0{,}064 = \qty{3.3}{mV}$ dọc theo đường đặc trưng.

(d) Với sai số $\qty{2.1}{mV}$, một hiệu dưới $\qty{20}{mV}$ cho dòng điện với sai số hơn 10 %. Những điểm như vậy kéo lệch đường khớp nhiều hơn là giúp ích. Các dòng lớn hơn lấy từ loạt đo với $\qty{1.0}{kΩ}$, khi hiệu đủ lớn.
:::

::: answer exr:dio-lab-fit
(a) $n = 2{,}05$ từ cả hai cặp. (b) Khoảng $\qty{9}{nA}$. (c) $n = 2{,}01$ đến $2{,}02$. (d) $n$ tăng 1 %, thành $2{,}07$; các dòng điện cũng tăng 1 %.
:::

::: solution exr:dio-lab-fit
(a) Theo @eq:dio-voltage, $n = \Delta V_\mathrm{D}/(V_\mathrm{T}\ln(I_2/I_1))$. Dòng thứ nhất và thứ ba cho $\qty{0.237}{V}/(\qty{25.69}{mV} \times \ln 90{,}9) = 2{,}046$. Dòng thứ hai và thứ tư cho $\qty{0.221}{V}/(\qty{25.69}{mV} \times \ln 66{,}2) = 2{,}052$. Làm tròn, cả hai đều là $2{,}05$.

(b) Với $n = 2{,}046$ từ cặp thứ nhất, $I_\mathrm{S} = I\,\mathrm{e}^{-V_\mathrm{D}/(nV_\mathrm{T})} = \qty{300}{\mu A} \times \mathrm{e}^{-0{,}548/(2{,}046 \times 0{,}02569)} = \qty{8.9}{nA}$, gần với $\qty{8.2}{nA}$ của đường khớp qua cả bảy dòng.

(c) Ở $\qty{30}{°C}$, $V_\mathrm{T} = \qty{25.69}{mV} \times 303{,}15/298{,}15 = \qty{26.12}{mV}$. Cùng một độ dốc khi đó cho $n = 2{,}046 \times 25{,}69/26{,}12 = 2{,}01$ từ cặp thứ nhất và $2{,}052 \times 25{,}69/26{,}12 = 2{,}02$ từ cặp thứ hai.

(d) Mọi hiệu điện thế đều bị đọc thấp đi 1 %, theo tỉ số $4{,}95/5{,}00$. Các hiệu của $V_\mathrm{D}$ tăng 1 %, nên $n$ tăng 1 %, thành $2{,}07$. Các dòng điện cũng tăng 1 %, nhưng tỉ số giữa chúng không đổi. Sai số của nguồn là sai số về thang đo của $n$, và vì thế bài thực hành đo hiệu điện thế nguồn.
:::
