---
title: Lời giải
source: content/E2-electronics/01-circuits-as-models/solutions.md
source_hash: "19b2b2da"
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
