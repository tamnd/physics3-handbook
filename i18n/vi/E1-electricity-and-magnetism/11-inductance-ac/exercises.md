---
title: Bài tập
source: content/E1-electricity-and-magnetism/11-inductance-ac/exercises.md
source_hash: "32805b54"
translator: agent
reviewed_by: ""
---

Lấy các hằng số ở phần cuối sách. Coi mỗi cuộn dây là một cuộn cảm lí tưởng mắc nối tiếp với điện trở của dây quấn, trừ khi bài toán nói khác. Cho mỗi đáp số với số chữ số có nghĩa của dữ liệu.

## Độ tự cảm

::: exercise exr:lac-coil-design {level=1 kind=context}
Bạn cần một cuộn dây $\qty{1.0}{mH}$ cho một bộ lọc, và bạn có một ống nhựa đường kính $\qty{3.0}{cm}$. Bạn muốn phần dây quấn dài $\qty{12}{cm}$. (a) @eq:lac-solenoid đòi hỏi bao nhiêu vòng? (b) Cuộn dây không dài: $d/\ell = 0{,}25$, và @fig:lac-solenoid (b) cho hệ số Nagaoka 0,90 tại đó. Bạn cần bao nhiêu vòng?
:::

::: exercise exr:lac-coax {level=2 kind=derivation}
Một cáp đồng trục có một dây trong bán kính $a$ và một ống ngoài mỏng bán kính $b$, như @fig:lac-exr-coax cho thấy. Dòng điện $I$ đi dọc theo dây trong và quay về dọc theo ống ngoài. Coi dòng điện của dây trong là một lớp trên bề mặt của nó, như ở tần số cao. (a) Dùng định luật Ampère để tìm từ trường với $a < r < b$ và với $r > b$. (b) Tìm từ thông qua một dải dài $\ell$ chạy dọc theo cáp từ $r = a$ tới $r = b$. (c) Chứng tỏ rằng độ tự cảm trên một đơn vị chiều dài là $(\mu_0/2\pi)\ln(b/a)$, và tìm nó cho một cáp có $b/a = 3{,}5$.
:::

::: figure fig:lac-exr-coax {fig=e1-11-exr-coax width=0.45}
Đầu của một cáp đồng trục (@exr:lac-coax và @exr:lac-energy-coax). Dây trong, bán kính $a$, mang dòng điện $I$ hướng về phía bạn. Ống ngoài, bán kính $b$, mang nó quay về. Một đường sức của $\mathbf{B}$ là một vòng tròn nằm giữa chúng.
:::

::: exercise exr:lac-series-coils {level=2 kind=derivation}
Hai cuộn dây $L_1$ và $L_2$ có hệ số hỗ cảm $M$ được mắc nối tiếp, như @fig:lac-exr-series-coils cho thấy. (a) Cùng một dòng điện $I$ đi qua cả hai. Dùng @eq:lac-self-emf và @eq:lac-mutual-emf để chứng tỏ rằng cặp cuộn dây hoạt động như một cuộn $L_1 + L_2 + 2M$ khi các từ thông cộng vào nhau, và như một cuộn $L_1 + L_2 - 2M$ khi chúng ngược nhau. (b) Một máy đo chỉ $\qty{18.0}{mH}$ cho cặp cuộn dây theo một cách mắc và $\qty{6.0}{mH}$ khi một cuộn bị đảo đầu. Tìm $M$ và $L_1 + L_2$.
:::

::: figure fig:lac-exr-series-coils {fig=e1-11-exr-series-coils width=0.8}
Hai cuộn dây mắc nối tiếp có hệ số hỗ cảm $M$ (@exr:lac-series-coils). Dấu chấm đánh dấu đầu của mỗi cuộn mà dòng điện phải đi vào để các từ thông cộng vào nhau. (a) Dòng điện đi vào ở cả hai dấu chấm. (b) Cuộn 2 bị đảo đầu.
:::

::: exercise exr:lac-toroid-ratio {level=1 kind=computation}
Một cuộn dây hình xuyến gồm $N = 400$ vòng có $a = \qty{5.0}{cm}$, $b = \qty{5.5}{cm}$ và $h = \qty{0.50}{cm}$. (a) Tìm độ tự cảm của nó bằng @eq:lac-toroid. (b) Tìm lại nó bằng @eq:lac-solenoid, coi nó là một ống dây dài $2\pi r$ với $r$ ở giữa vòng xuyến, $r = \qty{5.25}{cm}$. (c) Hai đáp số khác nhau bao nhiêu phần trăm? Khi nào công thức đơn giản là đủ tốt?
:::

## Mạch RL

::: exercise exr:lac-lr-basic {level=1 kind=computation}
Một cuộn dây $\qty{0.12}{H}$ có điện trở $\qty{40}{\Omega}$ được nối với một pin $\qty{12}{V}$ tại $t = 0$. Tìm (a) hằng số thời gian, (b) dòng điện cuối, (c) dòng điện tại $t = \qty{6.0}{ms}$, và (d) điện áp giữa hai đầu độ tự cảm tại thời điểm đó.
:::

::: exercise exr:lac-lr-record {level=2 kind=data}
Dòng điện của một cuộn dây tắt dần qua điện trở của cuộn dây và một điện trở, tổng cộng $\qty{50}{\Omega}$. Một bộ ghi dữ liệu đọc nó sau mỗi $\qty{2.0}{ms}$, @fig:lac-exr-lr-record:

| $t$ (ms) | 0 | 2 | 4 | 6 | 8 | 10 | 12 | 14 | 16 | 18 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $I$ (mA) | 101,4 | 72,0 | 50,5 | 37,0 | 26,5 | 18,9 | 13,7 | 9,8 | 6,9 | 5,0 | 3,6 |

(a) Vẽ đồ thị $\ln(I/\mathrm{mA})$ theo $t$. Đường đó có thẳng không? (b) Tìm hằng số thời gian từ độ dốc. (c) Tìm độ tự cảm của cuộn dây.
:::

::: figure fig:lac-exr-lr-record {fig=e1-11-exr-lr-record width=0.7}
Dòng điện của một cuộn dây tắt dần qua $\qty{50}{\Omega}$, đọc sau mỗi $\qty{2.0}{ms}$ (@exr:lac-lr-record).
:::

::: exercise exr:lac-switch {level=2 kind=computation}
Trong @fig:lac-exr-switch, pin có $\mathcal{E} = \qty{9.0}{V}$, $R_1 = \qty{10}{\Omega}$, $R_2 = \qty{30}{\Omega}$, và cuộn dây có $L = \qty{0.20}{H}$ và không có điện trở. Khoá $S$ đóng tại $t = 0$. (a) Tìm dòng điện qua pin ngay sau khi $S$ đóng, và một thời gian dài sau đó. (b) Tìm hằng số thời gian của sự tăng dòng điện của cuộn dây. (Gợi ý: nhìn từ cuộn dây, pin và hai điện trở hoạt động như một pin có điện trở $R_1R_2/(R_1 + R_2)$.) (c) Một thời gian dài sau đó, $S$ mở ra. Tìm điện áp giữa hai đầu $R_2$ ngay sau khi khoá mở, và hằng số thời gian của sự tắt dần. Vì sao điện áp này có thể lớn hơn $\mathcal{E}$?
:::

::: figure fig:lac-exr-switch {fig=e1-11-exr-switch width=0.7}
Một pin, một khoá $S$ và một điện trở $R_1$ cấp điện cho một cuộn dây $L$ và một điện trở $R_2$ mắc song song (@exr:lac-switch).
:::

::: exercise exr:lac-lamps-open {level=2 kind=context}
Quay lại @ex:lac-two-lamps và @fig:lac-predict. Khoá đã đóng trong một thời gian dài, và cả hai bóng đèn có dòng điện $\qty{0.30}{A}$. Bây giờ khoá mở. (a) Dòng điện của cuộn dây còn có thể chạy quanh vòng mạch nào? (b) Ngay sau khi khoá mở, dòng điện trong bóng đèn B bằng bao nhiêu, và nó chạy theo chiều nào? (c) Tìm hằng số thời gian của sự tắt dần. Bóng đèn B có tắt ngay không?
:::

::: exercise exr:lac-relay-spark {level=3 kind=estimation}
Một tranzito đóng ngắt cuộn dây của một rơle, $L = \qty{0.10}{H}$, có dòng điện $\qty{50}{mA}$. Tranzito và dây nối có điện dung khoảng $\qty{50}{pF}$. (a) Ước lượng điện áp lớn nhất giữa hai cực của tranzito khi nó ngắt, nếu không có gì giới hạn điện áp đó. (b) Tranzito chịu được $\qty{40}{V}$. Một điốt mắc song song với cuộn dây giải quyết vấn đề này, như trong @fig:lac-flyback (b). Cuộn dây có điện trở $\qty{240}{\Omega}$. Dòng điện của cuộn dây cần bao lâu để tắt dần?
:::

## Năng lượng từ trường

::: exercise exr:lac-energy-compare {level=1 kind=computation}
Cái nào tích trữ nhiều năng lượng hơn: một cuộn dây $\qty{0.20}{H}$ có dòng điện $\qty{1.0}{A}$, hay một tụ điện $\qty{100}{\mu F}$ ở điện áp $\qty{50}{V}$?
:::

::: exercise exr:lac-energy-coax {level=3 kind=derivation}
Lấy cáp đồng trục của @exr:lac-coax và @fig:lac-exr-coax. (a) Tích phân mật độ năng lượng @eq:lac-energy-density trên khoảng không gian giữa $r = a$ và $r = b$, với một đoạn cáp dài $\ell$. (b) Đặt kết quả bằng $\tfrac12 LI^2$ và tìm $L/\ell$. Nó có khớp với @exr:lac-coax không? (c) Tìm năng lượng trên một mét với $I = \qty{10}{A}$ và $b/a = 3{,}5$.
:::

::: exercise exr:lac-m-bound {level=2 kind=computation}
Hai cuộn dây có $L_1 = \qty{4.0}{mH}$ và $L_2 = \qty{9.0}{mH}$. (a) Hệ số hỗ cảm lớn nhất mà chúng có thể có là bao nhiêu? (b) Với $M = \qty{3.0}{mH}$, các dòng điện là $I_1 = \qty{1.0}{A}$ và $I_2 = \qty{-2.0}{A}$. Tìm năng lượng của cặp cuộn dây bằng @eq:lac-two-coil-energy. (c) Năng lượng này có nhỏ hơn tổng các năng lượng mà hai cuộn dây có khi mỗi cuộn mang dòng điện của nó và cuộn kia không có dòng điện không? Giải thích bằng các từ trường.
:::

## Mạch LC và mạch RLC

::: exercise exr:lac-lc-basic {level=1 kind=computation}
Một tụ điện $\qty{50}{nF}$ được tích điện tới $\qty{10}{V}$ rồi nối với một cuộn dây $\qty{2.0}{mH}$ không có điện trở. Tìm (a) tần số của dao động, (b) dòng điện lớn nhất, và (c) năng lượng của mạch.
:::

::: exercise exr:lac-ring {level=2 kind=data}
Một máy hiện sóng cho thấy điện áp của tụ điện trong một mạch RLC nối tiếp đang dao động, @fig:lac-exr-ring. Chu kì là $\qty{0.50}{ms}$, và mỗi đỉnh bằng 0,80 đỉnh trước nó. Tụ điện có $\qty{0.47}{\mu F}$. Tìm (a) hệ số tắt dần $\gamma$, (b) hệ số phẩm chất, (c) độ tự cảm, và (d) điện trở của mạch.
:::

::: figure fig:lac-exr-ring {fig=e1-11-exr-ring width=0.7}
Điện áp của tụ điện trong một mạch RLC đang dao động, chia cho giá trị ban đầu của nó (@exr:lac-ring). Các chấm đánh dấu các đỉnh.
:::

::: exercise exr:lac-critical {level=3 kind=derivation}
(a) Chứng tỏ rằng $q = (A + Bt)e^{-\omega_0t}$ là nghiệm của @eq:lac-rlc-ode khi $\gamma = \omega_0$. (b) Tìm $A$ và $B$ với điện tích $q_0$ và không có dòng điện tại $t = 0$. (c) Lấy mạch của @ex:lac-ringing với $R = R_\mathrm{c}$. Điện tích cần bao lâu để giảm xuống 1 phần trăm của $q_0$? So sánh với thời gian mà đường bao của mạch có $R = \qty{2.0}{\Omega}$ cần để giảm xuống 1 phần trăm.
:::
