---
title: Tóm tắt
source: content/Q2-quantum-mechanics/03-scattering-and-tunnelling/summary.md
source_hash: "91a1000e"
translator: agent
reviewed_by: ""
---

- Một bậc. Một sóng đi tới, một sóng quay về, một sóng đi tiếp. Tại mép, $\psi$ và độ dốc của nó liên tục, và điều đó xác định các biên độ (@eq:tnl-step-waves, @eq:tnl-step-amplitudes).
- Xác suất là tỉ số của các dòng. $R = (k_1 - k_2)^2/(k_1 + k_2)^2$ và $T = 4k_1k_2/(k_1 + k_2)^2$ (@eq:tnl-step-rt). Trong $T$ phải kể cả tỉ số của hai tốc độ. $R + T = 1$, vì không có electron nào bị mất.
- Lên hay xuống. Một bậc xuống dựng đứng trả về số hạt bằng một bậc lên nằm giữa cùng hai bước sóng ấy. Hạt càng chậm thì càng dễ quay về.
- Dựng đứng nghĩa là dựng đứng đối với sóng. Khi thế năng thay đổi trên một đoạn cỡ một bước sóng hoặc dài hơn, hầu như không có gì phản xạ (@fig:tnl-smooth). Vì thế quả bóng không bao giờ quay lại ở một bậc đủ thấp đối với nó.
- Một bậc quá cao. Mọi hạt đều quay về, $R = 1$. Phía sau mép có một cái đuôi. Mật độ của nó giảm $e$ lần qua độ sâu $1/(2\kappa)$ (@eq:tnl-depth), bằng $\qty{0.098}{nm}$ với một electron ở dưới đỉnh $\qty{1.0}{eV}$. Không có dòng nào chảy trong đuôi.
- Pha của sóng phản xạ. Mọi chuyện như thể có một vách cứng ở sau mép một chút (@eq:tnl-hard-wall), và một bó sóng trở về muộn $\hbar/\sqrt{E(U_0 - E)}$ (@eq:tnl-delay).
- Rào vuông. $T = [1 + U_0^2\sinh^2\kappa a/(4E(U_0 - E))]^{-1}$ (@eq:tnl-barrier). Khi $\kappa a > 2$, công thức gọn $16(E/U_0)(1 - E/U_0)\,e^{-2\kappa a}$ đúng đến 4 % (@eq:tnl-thick). Sau rào, các hạt có lại năng lượng cũ.
- Số mũ quyết định. Nó chứa bề dày và căn bậc hai của khối lượng và của $U_0 - E$. Ở rào $\qty{2.0}{eV}$ và $\qty{0.50}{nm}$, cứ 42 electron $\qty{1.0}{eV}$ thì một hạt qua được, còn với proton chỉ có một phần $2 \times 10^{-95}$.
- Các năng lượng trong suốt. Ở phía trên đỉnh, $T = 1$ khi rào chứa vừa một số nguyên nửa sóng (@eq:tnl-over, @eq:tnl-clear). Khi đó các sóng từ hai mép triệt tiêu nhau (@eq:tnl-echoes). Giếng cũng làm như vậy. Với nguyên tử, đó là hiệu ứng Ramsauer-Townsend.
- Hai rào. Ở năng lượng của một mức nằm giữa hai rào, mọi hạt đều có thể đi qua, dù một rào chỉ cho qua rất ít. Sóng tích lại trong khe (@fig:tnl-inside). Đó là hiệu ứng đường hầm cộng hưởng.
- Rào có hình dạng bất kì. $T \approx e^{-G}$, trong đó $G$ gấp đôi diện tích dưới đường cong $\kappa(x)$ giữa hai điểm quay lui (@eq:tnl-gamow). Một ngọn đồi tròn có $G = \pi\kappa_\mathrm{m}c$ (@eq:tnl-round), còn một chiếc hộp cùng độ cao và bề rộng có $4\kappa_\mathrm{m}c$.
- Phân rã alpha. Hạt alpha chui hầm qua ngọn đồi điện của hạt nhân. Chu kì bán rã là $\ln 2\,(2r_1/v)\,e^G$ (@eq:tnl-gamow-hill, @eq:tnl-alpha-life). Chỉ chỉnh một hằng số bán kính, mô hình đã theo được 81 chu kì bán rã trải trên 25 bậc độ lớn, và thường lệch khoảng 2,2 lần (@fig:tnl-alpha-fit).
- Khe giữa hai kim loại. Dòng điện tỉ lệ với $e^{-2\kappa s}$ (@eq:tnl-gap-current). Với $\qty{4.5}{eV}$, cứ thêm $\qty{0.10}{nm}$ thì nó giảm 8,8 lần. Kính hiển vi đường hầm dùng điều này.
- Phát xạ trường. Điện trường mạnh làm mỏng cái rào ở mặt kim loại, với $G = \frac43\kappa\phi/(e\mathcal{E})$ (@eq:tnl-field). Ở $\qty{4}{V/nm}$ và $\qty{4.5}{eV}$, $G = 16{,}3$.
- Một bó sóng. Sóng thì tách, còn electron thì không. $T$ là trung bình của $T(E)$ trên các năng lượng có trong bó sóng (@eq:tnl-packet). Rào là một bộ lọc ưu tiên các sóng nhanh.
- Thời gian. Đỉnh sóng ở sau một rào dày ra sớm, nhưng không tín hiệu nào nhanh hơn ánh sáng. Thời gian chui hầm chỉ có nghĩa khi nói rõ chiếc đồng hồ đã đo nó (@sec:tnl-packets).
- Ánh sáng cũng có cái đuôi. Khi góc tới lớn hơn góc giới hạn, nó vẫn vượt qua được một khe không khí mỏng. Với ánh sáng lục và thuỷ tinh ở $45^\circ$, một nửa vượt qua khe $\qty{0.16}{\micro m}$ (@lab:tnl-prism).

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $E$ | năng lượng của các hạt trong chùm | @sec:tnl-step |
| $U_0$ | độ cao của bậc hoặc của rào, độ sâu của giếng | @sec:tnl-step |
| $k_1$, $k_2$ | số sóng ở trước mép và ở sau mép | @sec:tnl-step |
| $A$, $B$, $C$ | biên độ của sóng tới, của sóng phản xạ và của sóng sau bậc | @sec:tnl-step |
| $R$ | xác suất phản xạ | @sec:tnl-step |
| $T$ | xác suất truyền qua | @sec:tnl-step |
| $w$ | bề rộng của bậc thoải, từ 10 % đến 90 % | @sec:tnl-step |
| $\kappa$ | hằng số của cái đuôi | @sec:tnl-under-the-step |
| $\delta$ | độ sâu của cái đuôi, $1/(2\kappa)$ | @sec:tnl-under-the-step |
| $\theta$ | góc có tang bằng $\kappa/k_1$ | @sec:tnl-under-the-step |
| $x_0$ | vị trí của vách cứng cho cùng sóng phản xạ | @sec:tnl-under-the-step |
| $\tau$ | độ trễ của một bó sóng phản xạ | @sec:tnl-under-the-step |
| $a$ | bề rộng của rào hoặc của giếng | @sec:tnl-barrier |
| $F$ | biên độ của sóng ở sau rào | @sec:tnl-barrier |
| $\psi_a$ | giá trị của hàm sóng ở mép sau | @sec:tnl-barrier |
| $r$ | phần biên độ mà mép trước phản xạ | @sec:tnl-resonances |
| $E_n$ | các năng lượng trong suốt của rào | @sec:tnl-resonances |
| $T_1$, $R_1$ | các xác suất của một trong hai rào giống nhau | @sec:tnl-resonances |
| $x_1$, $x_2$ | các điểm quay lui | @sec:tnl-any-barrier |
| $G$ | số mũ của xác suất truyền qua | @sec:tnl-any-barrier |
| $\kappa_\mathrm{m}$ | giá trị lớn nhất của $\kappa$ trong một ngọn đồi | @sec:tnl-any-barrier |
| $b$ | nửa bề rộng của đồi ở chân đồi | @sec:tnl-any-barrier |
| $c$ | nửa bề rộng của đồi ở mức năng lượng $E$ | @sec:tnl-any-barrier |
| $Q$ | năng lượng mà một phân rã giải phóng | @sec:tnl-alpha |
| $Z_\mathrm{d}$, $A_\mathrm{d}$ | số hiệu nguyên tử và số nucleon của hạt nhân còn lại | @sec:tnl-alpha |
| $r_1$, $r_2$ | điểm quay lui phía trong và phía ngoài của đồi hạt nhân | @sec:tnl-alpha |
| $r_0$ | hằng số của bán kính hạt nhân | @sec:tnl-alpha |
| $\beta_1$ | góc có côsin bằng $\sqrt{r_1/r_2}$ | @sec:tnl-alpha |
| $\mu$ | khối lượng rút gọn | @sec:tnl-alpha |
| $v$ | tốc độ của hạt alpha | @sec:tnl-alpha |
| $t_{1/2}$ | chu kì bán rã | @sec:tnl-alpha |
| $\phi$ | công thoát | @sec:tnl-microscope |
| $s$ | khoảng cách giữa hai mẩu kim loại | @sec:tnl-microscope |
| $V$, $I$ | điện áp và dòng điện | @sec:tnl-microscope |
| $\mathcal{E}$ | cường độ điện trường | @sec:tnl-microscope |
| $w(E)$ | phân bố năng lượng trong một bó sóng | @sec:tnl-packets |
| $\sigma_x$ | bề rộng của một bó sóng | @sec:tnl-packets |
| $n$ | chiết suất | @sec:tnl-prism-lab |
| $d$ | khe giữa lăng kính và thấu kính | @sec:tnl-prism-lab |
| $y$ | khoảng cách tính từ tâm của vết | @sec:tnl-prism-lab |
| $f$, $R_\mathrm{L}$ | tiêu cự và bán kính cong của thấu kính | @sec:tnl-prism-lab |
