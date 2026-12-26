---
title: Lời giải
source: content/E2-electronics/01-circuits-as-models/solutions.md
source_hash: "2d64ccbf"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ckt-ready
1. $V = IR = 0{,}012 \times 470 = \qty{5.64}{V}$, và $P = I^2R = 0{,}012^2 \times 470 = \qty{0.0677}{W}$, khoảng $\qty{68}{mW}$.
2. $I = 9{,}0/102 = \qty{0.0882}{A}$, và $V = 9{,}0 - 0{,}0882 \times 2{,}0 = \qty{8.82}{V}$.
3. Mắc song song, $\qty{5.0}{kΩ}$; với điện trở thứ ba mắc nối tiếp, $\qty{15}{kΩ}$.
4. Khi không có tải, $9{,}0 \times 1{,}0/3{,}0 = \qty{3.0}{V}$. Với tải, $R_2$ và tải mắc song song cho $\qty{0.50}{kΩ}$, và điện áp ra là $9{,}0 \times 0{,}50/2{,}5 = \qty{1.8}{V}$.
5. Vào: $2{,}0 + 0{,}5 = \qty{2.5}{A}$; ra qua dây thứ ba: $\qty{1.2}{A}$. Vậy $\qty{1.3}{A}$ chạy ra qua dây thứ tư.
:::

::: answer chk:ckt-parts
1. Một nguồn áp lí tưởng $\qty{3.0}{V}$. Một dây dẫn nối qua nó sẽ cần một dòng điện vô hạn. Một nguồn thật cho một dòng điện lớn, nóng lên, và ra khỏi phạm vi của mô hình: hiệu điện thế của nó giảm, hoặc một cầu chì hay mạch giới hạn của nó chặn dòng điện.
2. $0{,}0010 \times 4700 = \qty{4.7}{V}$. Mạch hở là rủi ro lớn hơn: khi đó một nguồn dòng nâng hiệu điện thế của nó lên cao nhất có thể.
3. Dòng điện là $1{,}40/2{,}0 = \qty{0.70}{A}$, và $r = (1{,}58 - 1{,}40)/0{,}70 = \qty{0.26}{Ω}$.
4. Ở $\qty{5.0}{V}$ trên trục hiệu điện thế và ở $5{,}0/50 = \qty{0.10}{A}$ trên trục dòng điện. Ở $\qty{40}{mA}$, tải có $5{,}0 - 0{,}040 \times 50 = \qty{3.0}{V}$.
:::

::: answer chk:ckt-nodes
1. $1/470 = \qty{2.13}{mS}$ và $1/2200 = \qty{0.455}{mS}$. Cả cặp có $\qty{2.58}{mS}$, nên $1/0{,}002582 = \qty{387}{Ω}$.
2. $(V - 5{,}0)/1 + (V - 2{,}0)/2 + V/2 = 0$, với $V$ tính bằng vôn và các điện trở tính bằng kilôôm. Nhân với 2: $4V = 12$, nên $V = \qty{3.0}{V}$.
3. Tính bằng milisimen, các hàng là $(2{,}1;\ -0{,}1)$ và $(-0{,}1;\ 2{,}0901)$. Hai phần tử ngoài đường chéo đều bằng $-0{,}1$, điện dẫn của đồng hồ, nên ma trận đối xứng.
4. Khoảng $5{,}0 \times 0{,}0010/4 = \qty{1.25}{mV}$.
:::

::: answer chk:ckt-thevenin
1. $V_\mathrm{Th} = \qty{12.0}{V}$ và $R_\mathrm{Th} = 12{,}0/0{,}030 = \qty{400}{Ω}$. Trên $\qty{200}{Ω}$, hiệu điện thế là $12{,}0 \times 200/600 = \qty{4.0}{V}$.
2. $V_\mathrm{Th} = 9{,}0 \times 1{,}0/3{,}0 = \qty{3.0}{V}$, và $R_\mathrm{Th} = 2{,}0 \times 1{,}0/3{,}0 = \qty{0.67}{kΩ}$.
3. Một dây dẫn lấy một dòng điện cỡ một ampe hoặc hơn, gần giới hạn của pin. Pin và dây nóng lên, điện trở trong thay đổi trong lúc đọc, và pin ở xa ngoài phạm vi của mô hình. Hai tải lấy vài chục miliampe cho $R_\mathrm{Th}$ một cách an toàn.
4. Một tải $\qty{0.67}{kΩ}$, bằng $R_\mathrm{Th}$. Nó lấy $3{,}0^2/(4 \times 667) = \qty{0.0034}{W}$, khoảng $\qty{3.4}{mW}$.
:::

::: answer chk:ckt-norton
1. $I_\mathrm{N} = I_\mathrm{sc} = \qty{15}{mA}$, và $R_\mathrm{N} = \qty{3.0}{V}/\qty{15}{mA} = \qty{200}{Ω}$: một nguồn dòng $\qty{15}{mA}$ mắc song song với $\qty{200}{Ω}$.
2. $V_\mathrm{Th} = \qty{4.0}{mA} \times \qty{2.5}{kΩ} = \qty{10}{V}$, nối tiếp với $R_\mathrm{Th} = \qty{2.5}{kΩ}$.
3. Các dòng cộng lại thành $\qty{3.0}{mA}$, và hai điện trở song song bằng $3{,}0 \times 6{,}0/9{,}0 = \qty{2.0}{kΩ}$. Khi không có tải, toàn bộ $\qty{3.0}{mA}$ chạy qua $\qty{2.0}{kΩ}$, nên điện áp là $\qty{6.0}{V}$.
4. Một tải chỉ thấy hiệu điện thế và dòng điện ở hai cực, và với mọi tải, mô hình Norton cho đúng cặp giá trị như cục pin. Nhiệt trong mô hình nằm ở bên trong nó, nơi không tải nào đo được. Mô hình Thévenin của cùng cục pin ấy không toả nhiệt chút nào khi nằm trên giá, nên nhiệt bên trong không phải là điều mà một mạch tương đương mô tả.
:::

::: answer chk:ckt-multimeter
1. Thấp hơn một phần bằng $R_\mathrm{Th}/(R_\mathrm{Th} + R_\mathrm{in}) = 0{,}1/10{,}1$, khoảng 1 %.
2. $\pm(0{,}005 \times 1{,}234 + 0{,}002)\ \mathrm{V} = \pm\qty{0.008}{V}$, nên hiệu điện thế thật nằm giữa $\qty{1.226}{V}$ và $\qty{1.242}{V}$.
3. $I = \qty{9.0}{V}/\qty{11}{Ω} = \qty{0.82}{A}$, chứ không phải $\qty{0.90}{A}$ như khi không có đồng hồ. Sụt áp trên đồng hồ là $\qty{0.82}{A} \times \qty{1.0}{Ω} = \qty{0.82}{V}$.
4. Ở thang điện áp một chiều, nó chỉ giá trị trung bình, $\qty{2.0}{V}$. Phần biến thiên là $\pm\qty{1.0}{V}$, nên đồng hồ đo giá trị hiệu dụng thực ở thang xoay chiều chỉ $\qty{1.0}{V}$.
:::

## Bài tập

::: answer exr:ckt-wire-model
(a) $\qty{0.067}{Ω}$. (b) 0,7 % với $\qty{10}{Ω}$, 12 % với $\qty{0.50}{Ω}$.
:::

::: solution exr:ckt-wire-model
(a) $R = \rho L/A = 1{,}68 \times 10^{-8} \times 1{,}0/(0{,}25 \times 10^{-6}) = \qty{0.067}{Ω}$. (b) Dòng điện giảm theo tỉ số $R_\mathrm{L}/(R_\mathrm{L} + R)$, nên giảm đi một tỉ lệ $R/(R_\mathrm{L} + R)$: $0{,}067/10{,}067 = 0{,}0067$, và $0{,}067/0{,}567 = 0{,}12$. Mô hình dây dẫn hoàn hảo là tốt khi điện trở của dây nhỏ so với phần còn lại của mạch, như với tải $\qty{10}{Ω}$. Với một tải chỉ một phần của một ôm, như một lò sưởi hay một động cơ, dây là một phần của mạch.
:::

::: answer exr:ckt-lamp-six-volts
(a) Khoảng $\qty{3.7}{V}$ và $\qty{0.23}{A}$. (b) Khoảng $\qty{17}{Ω}$. (c) $\qty{12}{V}$.
:::

::: solution exr:ckt-lamp-six-volts
(a) Đường tải là $V = 6{,}0 - 10I$, tính bằng vôn và ampe. Thử $V = \qty{3.7}{V}$: bóng đèn lấy $0{,}30 \times (3{,}7/6{,}0)^{0{,}6} = \qty{0.224}{A}$, và đường tải ở dòng điện đó cho $6{,}0 - 2{,}24 = \qty{3.76}{V}$, gần đúng. Tìm kĩ hơn cho $\qty{3.74}{V}$ và $\qty{0.226}{A}$. (b) $3{,}74/0{,}226 = \qty{16.5}{Ω}$, nhỏ hơn $\qty{20}{Ω}$ ở điểm định mức, vì dây tóc nguội hơn. (c) Ở điểm định mức, bóng đèn có $\qty{6.0}{V}$ và $\qty{0.30}{A}$, nên nguồn cần $6{,}0 + 0{,}30 \times 20 = \qty{12}{V}$.
:::

::: answer exr:ckt-battery-hours
(a) Khoảng $\qty{22}{h}$ ở $\qty{25}{mA}$ và $\qty{60}{h}$ ở $\qty{10}{mA}$. (b) $\qty{44}{h}$, quá ngắn.
:::

::: solution exr:ckt-battery-hours
(a) $560/25 = \qty{22.4}{h}$ và $600/10 = \qty{60}{h}$. (b) Ở $\qty{50}{mA}$, pin chạy $440/50 = \qty{8.8}{h}$, và năm lần số đó là $\qty{44}{h}$. Cách nhân như vậy giả định rằng pin chứa một điện lượng cố định, nhưng pin cho nhiều điện lượng hơn ở dòng điện nhỏ hơn, nên thời gian thật ở $\qty{10}{mA}$ dài hơn.
:::

::: answer exr:ckt-two-node
(b) $V_1 = \qty{4.75}{V}$, $V_2 = \qty{2.88}{V}$.
:::

::: solution exr:ckt-two-node
(a) Nút 1 có $\qty{1.0}{mS}$ tới nguồn, $\qty{0.5}{mS}$ tới nút gốc và $\qty{1.0}{mS}$ tới nút 2: $G_{11} = 2{,}5$. Nút 2 có $\qty{1.0}{mS}$ tới nút 1 và $\qty{1.0}{mS}$ tới nút gốc: $G_{22} = 2$. Ngoài đường chéo, $-1$. Các dòng điện nguồn là $9{,}0 \times 1{,}0 = \qty{9.0}{mA}$ vào nút 1 và $\qty{1.0}{mA}$ vào nút 2. (b) Các hàng là $2{,}5V_1 - V_2 = 9$ và $-V_1 + 2V_2 = 1$, tính bằng vôn. Hàng thứ hai cho $V_1 = 2V_2 - 1$; khi đó hàng đầu cho $4V_2 = 11{,}5$, nên $V_2 = \qty{2.875}{V}$ và $V_1 = \qty{4.75}{V}$. (c) Riêng nguồn $\qty{9.0}{V}$, với nguồn dòng để hở: các hàng có $(9;\ 0)$ ở vế phải, và cho $\qty{4.5}{V}$ và $\qty{2.25}{V}$. Riêng nguồn dòng, với nguồn áp thay bằng dây dẫn: các hàng có $(0;\ 1)$ ở vế phải, và cho $\qty{0.25}{V}$ và $\qty{0.625}{V}$. Các tổng là $4{,}5 + 0{,}25 = \qty{4.75}{V}$ và $2{,}25 + 0{,}625 = \qty{2.875}{V}$.
:::

::: answer exr:ckt-bridge-balance
(a) $\qty{1.03}{kΩ}$. (b) $\qty{36}{mV}$, với $a$ cao hơn.
:::

::: solution exr:ckt-bridge-balance
(a) Sự cân bằng cần $R_1/R_2 = R_3/R_4$, nên $R_4 = R_3R_2/R_1 = 470 \times 2{,}2/1{,}0 = \qty{1034}{Ω}$. (b) $V_\mathrm{a} = 5{,}0 \times 2{,}2/3{,}2 = \qty{3.4375}{V}$ và $V_\mathrm{b} = 5{,}0 \times 1{,}00/1{,}47 = \qty{3.401}{V}$. Đồng hồ chỉ $\qty{36}{mV}$, với $a$ cao hơn $b$.
:::

::: answer exr:ckt-thevenin-network
$V_\mathrm{Th} = \qty{2.88}{V}$, $R_\mathrm{Th} = \qty{0.625}{kΩ}$; $\qty{1.77}{V}$ khi có tải.
:::

::: solution exr:ckt-thevenin-network
Điện áp hở mạch là $V_2$ của @exr:ckt-two-node, $\qty{2.875}{V}$. Khi các nguồn được đặt bằng không, nguồn áp là một dây dẫn và nguồn dòng để hở. Nhìn từ nút 2, điện trở $\qty{1.0}{kΩ}$ tới nút gốc mắc song song với $\qty{1.0}{kΩ}$ nối tiếp với cặp $\qty{1.0}{kΩ}$ và $\qty{2.0}{kΩ}$ mắc song song, tức là $\qty{0.667}{kΩ}$. Vậy $R_\mathrm{Th} = 1{,}0 \times 1{,}667/2{,}667 = \qty{0.625}{kΩ}$. Cách thứ hai: một dây dẫn từ nút 2 tới nút gốc làm $V_2 = 0$, nên nút 1 có $2{,}5V_1 = 9$, $V_1 = \qty{3.6}{V}$. Dây mang $\qty{3.6}{mA}$ từ nút 1 và $\qty{1.0}{mA}$ của nguồn dòng: $I_\mathrm{sc} = \qty{4.6}{mA}$, và $2{,}875/4{,}6 = \qty{0.625}{kΩ}$. Khi có tải, $2{,}875 \times 1{,}0/1{,}625 = \qty{1.77}{V}$.
:::

::: answer exr:ckt-charger
(a) $\qty{5.15}{V}$ mắc nối tiếp với $\qty{0.20}{Ω}$. (b) Khoảng $\qty{26}{A}$. (c) Mô hình chỉ đúng tới khoảng $\qty{2}{A}$.
:::

::: solution exr:ckt-charger
(a) $V_\mathrm{Th} = \qty{5.15}{V}$, và $R_\mathrm{Th} = (5{,}15 - 4{,}95)/1{,}0 = \qty{0.20}{Ω}$. (b) $I_\mathrm{sc} = 5{,}15/0{,}20 \approx \qty{26}{A}$. (c) Bộ sạc không phải là một mạng gồm pin và điện trở: một mạch bên trong nó giữ hiệu điện thế, rồi sau đó giữ dòng điện. Vậy đường thẳng của mô hình chỉ đúng trong khoảng dòng điện mà bộ sạc hoạt động như một nguồn áp, tới khoảng $\qty{2}{A}$. Vượt quá đó, nó hoạt động giống một nguồn dòng hơn, và mô hình ở (a) không nói gì về nó.
:::

::: answer exr:ckt-box-loads
(a) $\qty{0.50}{kΩ}$. (b) $\qty{2.9}{V}$. (c) $\qty{12}{mA}$.
:::

::: solution exr:ckt-box-loads
(a) Một nửa $V_\mathrm{Th}$ rơi trên tải khi tải bằng $R_\mathrm{Th}$, $\qty{0.50}{kΩ}$. (b) $6{,}0 \times 0{,}47/0{,}97 = \qty{2.9}{V}$. (c) $I_\mathrm{sc} = 6{,}0/0{,}50 = \qty{12}{mA}$.
:::

::: answer exr:ckt-norton-source
(a) $\qty{10}{V}$ nối tiếp với $\qty{2.0}{kΩ}$. (b) $\qty{6.0}{V}$. (c) $\qty{4.0}{mA}$.
:::

::: solution exr:ckt-norton-source
(a) $V_\mathrm{Th} = I_\mathrm{N}R_\mathrm{N} = \qty{5.0}{mA} \times \qty{2.0}{kΩ} = \qty{10}{V}$, và $R_\mathrm{Th} = R_\mathrm{N} = \qty{2.0}{kΩ}$. (b) Mạch chia điện áp gồm $R_\mathrm{Th}$ và tải cho $\qty{10}{V} \times 3{,}0/5{,}0 = \qty{6.0}{V}$. (c) Dòng của nguồn chia cho $R_\mathrm{N}$ và tải theo tỉ lệ nghịch với điện trở của chúng: tải nhận $\qty{5.0}{mA} \times 2{,}0/2{,}5 = \qty{4.0}{mA}$. Dạng Thévenin cho cùng kết quả, $\qty{10}{V}/\qty{2.5}{kΩ} = \qty{4.0}{mA}$.
:::

::: answer exr:ckt-transform-ladder
(a) $V_\mathrm{Th} = \qty{3.5}{V}$, $R_\mathrm{Th} = \qty{1.0}{kΩ}$. (b) $V_b = \qty{3.5}{V}$. (c) $\qty{1.75}{V}$.
:::

::: solution exr:ckt-transform-ladder
(a) Nguồn $\qty{10}{V}$ sau $\qty{2.0}{kΩ}$ tương đương với $\qty{5.0}{mA}$ song song với $\qty{2.0}{kΩ}$. Ghép thêm điện trở $\qty{2.0}{kΩ}$ của nút $a$ song song vào, ta được $\qty{5.0}{mA}$ song song với $\qty{1.0}{kΩ}$, tức $\qty{5.0}{V}$ sau $\qty{1.0}{kΩ}$. Điện trở $\qty{1.0}{kΩ}$ giữa hai nút mắc nối tiếp: $\qty{5.0}{V}$ sau $\qty{2.0}{kΩ}$, tức $\qty{2.5}{mA}$ song song với $\qty{2.0}{kΩ}$. Ở nút $b$, nguồn dòng thêm $\qty{1.0}{mA}$ và điện trở $\qty{2.0}{kΩ}$ ở đó ghép song song: $\qty{3.5}{mA}$ song song với $\qty{1.0}{kΩ}$, tức $V_\mathrm{Th} = \qty{3.5}{V}$ sau $R_\mathrm{Th} = \qty{1.0}{kΩ}$.

(b) Tính bằng kilôôm, miliampe và vôn, quy tắc nút ở $a$ là $(V_a - 10)/2 + V_a/2 + (V_a - V_b)/1 = 0$, tức $2V_a - V_b = 5$, và ở $b$ là $(V_b - V_a)/1 + V_b/2 = 1$, tức $-V_a + 1{,}5V_b = 1$. Phương trình thứ nhất cho $V_a = (5 + V_b)/2$, thay vào phương trình thứ hai được $V_b = \qty{3.5}{V}$, và $V_a = \qty{4.25}{V}$.

(c) Tải và $R_\mathrm{Th}$ tạo thành một mạch chia điện áp: $\qty{3.5}{V} \times 1{,}0/2{,}0 = \qty{1.75}{V}$.
:::

::: answer exr:ckt-photodiode
(a) $\qty{0.50}{V}$; điện trở $\qty{100}{MΩ}$ làm nó tăng khoảng 0,1 %. (b) Khoảng $\qty{50}{V}$, lớn hơn $\qty{5.0}{V}$ của nguồn; mô hình đúng đến khoảng $\qty{100}{kΩ}$. (c) $\qty{2.34}{V}$, thấp hơn 0,5 %.
:::

::: solution exr:ckt-photodiode
(a) Dòng $\qty{50}{\mu A}$ của nguồn dòng chạy tiếp qua $R$, và tín hiệu là $\qty{50}{\mu A} \times \qty{10}{kΩ} = \qty{0.50}{V}$. Trên điện trở $\qty{100}{MΩ}$ có hiệu điện thế của nguồn trừ đi tín hiệu, khoảng $\qty{4.5}{V}$, nên nó mang dòng $\qty{4.5}{V}/\qty{100}{MΩ} = \qty{0.045}{\mu A}$. Dòng này cùng chiều với dòng của nguồn dòng, đi qua điốt từ catốt sang anốt rồi tiếp qua $R$, nên tín hiệu tăng 0,09 %, khoảng 0,1 %. Dòng này vẫn chạy cả trong bóng tối, và nó là một phần của dòng tối của điốt quang.

(b) Mô hình cho $\qty{50}{\mu A} \times \qty{1.0}{MΩ} = \qty{50}{V}$ trên $R$. Nguồn chỉ có $\qty{5.0}{V}$, và tổng các hiệu điện thế quanh mạch vòng phải bằng giá trị đó, nên điốt sẽ phải có $\qty{45}{V}$ theo chiều thuận. Mô hình chỉ đúng khi điốt còn giữ hiệu điện thế theo chiều ngược, tức là khi tín hiệu còn dưới $\qty{5.0}{V}$: $R$ nhỏ hơn $\qty{5.0}{V}/\qty{50}{\mu A} = \qty{100}{kΩ}$. Vượt quá giá trị đó, dòng điện giảm, và điốt quang không còn là một nguồn dòng nữa.

(c) Bỏ qua dòng nhỏ ở câu (a). Khi không có đồng hồ, tín hiệu là $\qty{50}{\mu A} \times \qty{47}{kΩ} = \qty{2.35}{V}$. Đồng hồ đặt $\qty{10}{MΩ}$ song song với $R$, gộp lại thành $\qty{46.8}{kΩ}$, và số chỉ là $\qty{2.34}{V}$, thấp hơn $47/10047 \approx 0{,}5\,\%$. Với một nguồn dòng, sai số do tải do tỉ số $R/R_\mathrm{in}$ quyết định, vì $R$ là điện trở mà đồng hồ nhìn thấy.
:::

::: answer exr:ckt-meter-series
$V_\mathrm{Th} = \qty{5.00}{V}$ và $R_\mathrm{Th} = \qty{0.50}{MΩ}$; khi không có đồng hồ, hiệu điện thế là $\qty{5.00}{V}$.
:::

::: solution exr:ckt-meter-series
Theo @eq:ckt-meter-reading, hai số chỉ là $V_1 = V_\mathrm{Th}R_\mathrm{in}/(R_\mathrm{Th} + R_\mathrm{in})$ và $V_2 = V_\mathrm{Th}R_\mathrm{in}/(R_\mathrm{Th} + R_x + R_\mathrm{in})$, với $R_x = \qty{10.0}{MΩ}$. Lấy nghịch đảo mỗi biểu thức rồi trừ cho nhau: $1/V_2 - 1/V_1 = R_x/(V_\mathrm{Th}R_\mathrm{in})$. Ở đây $1/2{,}439 - 1/4{,}762 = \qty{0.2000}{V^{-1}}$ và $R_x/R_\mathrm{in} = 1$, nên $V_\mathrm{Th} = \qty{5.00}{V}$. Khi đó $R_\mathrm{Th} = R_\mathrm{in}(V_\mathrm{Th}/V_1 - 1) = \qty{10.0}{MΩ} \times 0{,}050 = \qty{0.50}{MΩ}$. Đây chính là mạch chia điện áp và đồng hồ ở @ex:ckt-meter-divider, tìm ra mà không cần biết gì về mạch chia.
:::

::: answer exr:ckt-meter-choice
(a) $\qty{1.67}{V}$. (b) $\qty{0.67}{V}$. (c) Khoảng $\qty{200}{MΩ}$ trở lên.
:::

::: solution exr:ckt-meter-choice
(a) $\qty{2.00}{V} \times 10/12 = \qty{1.67}{V}$, thấp hơn 17 %. (b) $\qty{2.00}{V} \times 1{,}0/3{,}0 = \qty{0.67}{V}$, một phần ba hiệu điện thế thật. (c) Số chỉ thấp hơn một phần bằng $R_\mathrm{Th}/(R_\mathrm{Th} + R_\mathrm{in})$, phần này bằng 1 % khi $R_\mathrm{in} = 99R_\mathrm{Th} = \qty{198}{MΩ}$. Một nguồn yếu như thế cần một tầng đệm, tức một bộ khuếch đại có điện trở vào hàng nghìn megaôm, như ở Chương 5.
:::

::: answer exr:ckt-ammeter
(a) $\qty{199}{mA}$. (b) $\qty{191}{mA}$, và $\qty{0.19}{V}$. (c) $\qty{199}{mA}$. (d) $\qty{199}{mA}$.
:::

::: solution exr:ckt-ammeter
(a) $I = \qty{4.5}{V}/(\qty{0.60}{Ω} + \qty{22}{Ω}) = \qty{199}{mA}$. (b) Khi có đồng hồ, mạch vòng có $\qty{23.6}{Ω}$, nên số chỉ là $\qty{4.5}{V}/\qty{23.6}{Ω} = \qty{191}{mA}$, thấp hơn 4 %. Sụt áp trên đồng hồ là $\qty{191}{mA} \times \qty{1.0}{Ω} = \qty{0.19}{V}$. (c) Nhìn từ chỗ hở, phần còn lại của mạch vòng có $R_\mathrm{Th} = \qty{22.6}{Ω}$, nên $I = \qty{191}{mA} \times (1 + 1{,}0/22{,}6) = \qty{199}{mA}$. (d) $\qty{4.38}{V}/\qty{22}{Ω} = \qty{199}{mA}$. Vôn kế chỉ lấy $\qty{0.4}{\mu A}$ và không làm thay đổi gì, trong khi ampe kế đã lấy đi 4 % dòng điện. Phải biết giá trị của điện trở, nên hãy đo nó trước bằng thang ôm.
:::

::: answer exr:ckt-accuracy
(a) $\pm\qty{0.07}{V}$. (b) $\pm\qty{0.0028}{V}$ (1,8 %) ở thang $\qty{6.000}{V}$, và $\pm\qty{0.0010}{V}$ (0,6 %) ở thang $\qty{600.0}{mV}$; dùng thang thứ hai.
:::

::: solution exr:ckt-accuracy
(a) $0{,}005 \times \qty{9.36}{V} = \qty{0.047}{V}$, và hai đơn vị đếm $\qty{0.01}{V}$ là $\qty{0.02}{V}$, nên $\pm\qty{0.07}{V}$. (b) Ở thang $\qty{6.000}{V}$, đồng hồ hiện $\qty{0.152}{V}$, chính xác đến $\pm(0{,}00076 + 0{,}002)\ \mathrm{V} = \pm\qty{0.0028}{V}$, tức 1,8 %. Ở thang $\qty{600.0}{mV}$, nó hiện $\qty{152.0}{mV}$, chính xác đến $\pm(0{,}76 + 0{,}2)\ \mathrm{mV} = \pm\qty{0.96}{mV}$, tức 0,6 %. Thang thấp hơn tốt gấp ba lần, vì ở đó hai đơn vị đếm là một bước nhỏ hơn.
:::

::: answer exr:ckt-four-wire-leads
(a) Chỉ biết được rằng nó nhỏ hơn khoảng $\qty{0.5}{Ω}$. (b) Dòng điện giảm một chút, từ $\qty{184}{mA}$ xuống khoảng $\qty{180}{mA}$; $R_x$ không đổi.
:::

::: solution exr:ckt-four-wire-leads
(a) Hiệu hai số chỉ là $\qty{0.1}{Ω}$, nhưng mỗi số chỉ chỉ chính xác đến $\pm(0{,}009 \times 0{,}3 + 0{,}2)\ \Omega \approx \pm\qty{0.2}{Ω}$, nên hiệu là $(0{,}1 \pm 0{,}4)\ \Omega$. Điều đó chỉ cho biết đoạn dây có điện trở nhỏ hơn khoảng $\qty{0.5}{Ω}$, còn giá trị thật $\qty{0.067}{Ω}$ thì không thấy được. (b) Hai kẹp thêm $\qty{1.0}{Ω}$ vào mạch vòng, và dòng điện giảm từ $9{,}40/51{,}07$ xuống $9{,}40/52{,}07$ ampe, khoảng $\qty{180}{mA}$. Hiệu điện thế trên đoạn dây giảm theo cùng tỉ lệ. Nhưng dòng điện được đo, qua hiệu điện thế trên điện trở $\qty{47}{Ω}$, và vôn kế trên đoạn dây được nối ở phía trong hai kẹp. Vì thế cả hai số chỉ cùng giảm, và tỉ số của chúng, $R_x$, vẫn là $\qty{0.067}{Ω}$. Đó chính là ý nghĩa của phương pháp.
:::

::: answer exr:ckt-square-wave
(a) $\qty{1.25}{V}$. (b) $\qty{2.17}{V}$. (c) $\qty{2.50}{V}$, và $\qty{6.25}{mW}$. (d) $\qty{2.08}{V}$.
:::

::: solution exr:ckt-square-wave
(a) Giá trị trung bình là $\qty{5.0}{V} \times 1/4 = \qty{1.25}{V}$. (b) Phần biến thiên là $\qty{3.75}{V}$ trong một phần tư thời gian và $-\qty{1.25}{V}$ trong phần còn lại. Trung bình bình phương của nó là $(3{,}75^2 \times 1 + 1{,}25^2 \times 3)/4 = \qty{4.69}{V^2}$, và giá trị hiệu dụng là $\qty{2.17}{V}$. (c) Trung bình bình phương của toàn bộ sóng là $5{,}0^2/4 = \qty{6.25}{V^2}$, nên giá trị hiệu dụng là $\qty{2.50}{V}$, và công suất trên $\qty{1.0}{kΩ}$ là $\qty{6.25}{V^2}/\qty{1.0}{kΩ} = \qty{6.25}{mW}$. Kiểm tra: $1{,}25^2 + 2{,}17^2 = 6{,}25$; bình phương của giá trị trung bình và bình phương của giá trị hiệu dụng phần biến thiên cộng lại với nhau. (d) Giá trị trung bình của độ lớn phần biến thiên là $(3{,}75 \times 1 + 1{,}25 \times 3)/4 = \qty{1.875}{V}$, và $1{,}11 \times \qty{1.875}{V} = \qty{2.08}{V}$, thấp hơn 4 % so với số chỉ của đồng hồ đo giá trị hiệu dụng thực. Tần số $\qty{100}{Hz}$ nằm trong khoảng $\qty{45}{Hz}$ đến $\qty{500}{Hz}$ của đồng hồ.
:::

::: answer exr:ckt-lab-two-points
(a) $\mathcal{E} = \qty{9.40}{V}$, $r = \qty{4.02}{Ω}$. (b) $r = \qty{4.3}{Ω}$, nhưng giá trị này có thể lệch khoảng $\qty{1}{Ω}$; giá trị ở câu (a) lệch dưới $\qty{0.1}{Ω}$. (c) $\qty{2.35}{A}$.
:::

::: solution exr:ckt-lab-two-points
(a) Số chỉ khi để hở là $\mathcal{E} = \qty{9.40}{V}$. Với $\qty{47}{Ω}$, dòng điện là $\qty{8.66}{V}/\qty{47}{Ω} = \qty{184}{mA}$, nên $r = (9{,}40 - 8{,}66)\ \mathrm{V}/\qty{0.184}{A} = \qty{4.02}{Ω}$. (b) Với $\qty{1.0}{kΩ}$, $r = \qty{1000}{Ω} \times (9{,}40 - 9{,}36)/9{,}36 = \qty{4.3}{Ω}$. Độ giảm $\qty{0.04}{V}$ chỉ là bốn bước của đồng hồ. Nếu mỗi số chỉ lệch một bước theo hai chiều ngược nhau thì độ giảm là $\qty{0.03}{V}$ hoặc $\qty{0.05}{V}$, cho $r$ từ $\qty{3.2}{Ω}$ đến $\qty{5.3}{Ω}$. Ở câu (a), độ giảm là $\qty{0.74}{V}$, và hai bước chỉ làm $r$ thay đổi 3 %, khoảng $\qty{0.1}{Ω}$. Các tải nặng mang thông tin về $r$. (c) $I_\mathrm{sc} = \qty{9.40}{V}/\qty{4.0}{Ω} = \qty{2.35}{A}$. Một dây dẫn nối qua pin sẽ lấy dòng cỡ đó hoặc hơn, làm nóng pin và dây, và làm $r$ thay đổi ngay trong lúc đọc; mô hình chưa được kiểm chứng ở vùng đó, và pin có thể bị hỏng.
:::

::: answer exr:ckt-lab-box-inside
(a) $V_\mathrm{Th} = \qty{6.454}{V}$, $R_\mathrm{Th} = \qty{689}{Ω}$, đúng như kết quả từ hai tải. (b) $\qty{0.41}{V}$. (c) $V_\mathrm{Th}$ giảm xuống $\qty{6.42}{V}$ và $R_\mathrm{Th}$ tăng lên $\qty{697}{Ω}$, khoảng 1 %.
:::

::: solution exr:ckt-lab-box-inside
(a) Khi không nối gì, cục pin đẩy một dòng $9{,}40/3204$ ampe quanh mạch vòng gồm $\qty{4.0}{Ω}$, $\qty{1.0}{kΩ}$ và $\qty{2.2}{kΩ}$, và hiệu điện thế trên điện trở $\qty{2.2}{kΩ}$ là $V_\mathrm{Th} = 9{,}40 \times 2200/3204 = \qty{6.454}{V}$. Khi thay suất điện động của pin bằng một dây dẫn, điện trở $\qty{4.0}{Ω}$ của nó vẫn còn, và hai cực nhìn thấy $\qty{1004}{Ω}$ song song với $\qty{2200}{Ω}$: $R_\mathrm{Th} = \qty{689}{Ω}$. Hai tải trong bản ghi mẫu đã cho $\qty{6.454}{V}$ và $\qty{689}{Ω}$. (b) $\qty{6.454}{V} \times 47/736 = \qty{0.41}{V}$. (c) $V_\mathrm{Th} = 9{,}40 \times 2200/3220 = \qty{6.42}{V}$ và $R_\mathrm{Th} = 1020 \times 2200/3220\ \Omega = \qty{697}{Ω}$. Các điện trở trong hộp lớn hơn nhiều so với $r$ của pin, nên chiếc hộp che giấu rất kĩ tình trạng của cục pin bên trong.
:::

::: answer exr:ckt-efficiency
(a) $\qty{5.5}{W}$, 50 %. (b) $\qty{0.82}{W}$, 96 %. (c) Tải $\qty{4.0}{Ω}$, nhanh hơn 1,9 lần.
:::

::: solution exr:ckt-efficiency
(a) Dòng điện là $\qty{9.40}{V}/\qty{8.0}{Ω} = \qty{1.18}{A}$, và tải nhận $(\qty{1.18}{A})^2 \times \qty{4.0}{Ω} = \qty{5.5}{W}$. Cũng công suất ấy làm nóng $r$, nên một nửa công suất đến được tải. (b) Dòng điện là $\qty{9.40}{V}/\qty{104}{Ω} = \qty{90.4}{mA}$, và tải nhận $\qty{0.82}{W}$. Phần đến được tải là $R/(R + r) = 100/104 = 96\,\%$. (c) Với mỗi jun trên tải, cục pin phải cho $1/0{,}50 = \qty{2.0}{J}$ khi tải là $\qty{4.0}{Ω}$, và $1/0{,}96 = \qty{1.04}{J}$ khi tải là $\qty{100}{Ω}$: gấp 1,9 lần. Trên thực tế hệ số này còn lớn hơn, vì cục pin giữ được ít điện tích hơn khi cho dòng lớn (@fig:ckt-capacity), và $\qty{1.2}{A}$ nằm xa ngoài phạm vi của mô hình.
:::
