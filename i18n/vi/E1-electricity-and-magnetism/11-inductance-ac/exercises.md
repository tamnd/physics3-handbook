---
title: Bài tập
source: content/E1-electricity-and-magnetism/11-inductance-ac/exercises.md
source_hash: "1a427f8d"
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

## Mạch điện xoay chiều và công suất

::: exercise exr:lac-reactance-match {level=1 kind=computation}
Một cuộn dây $\qty{25}{mH}$ và một tụ điện $\qty{10}{\mu F}$ được mắc nối tiếp. (a) Ở tần số nào thì hai phần tử có cùng điện kháng, và điện kháng đó bằng bao nhiêu? (b) Tìm từng điện kháng ở tần số gấp đôi. Khi đó cặp phần tử hoạt động giống một cuộn dây hơn hay giống một tụ điện hơn?
:::

::: exercise exr:lac-voltmeters {level=1 kind=computation}
Ba vôn kế xoay chiều mắc vào điện trở, cuộn dây và tụ điện của một mạch nối tiếp chỉ $\qty{6.0}{V}$, $\qty{15}{V}$ và $\qty{7.0}{V}$, như @fig:lac-exr-voltmeters. (a) Tìm điện áp hiệu dụng của nguồn. (b) Tìm hệ số công suất. (c) Tần số của nguồn cao hơn hay thấp hơn tần số cộng hưởng của mạch?
:::

::: figure fig:lac-exr-voltmeters {fig=e1-11-exr-voltmeters width=0.7}
Một mạch RLC nối tiếp với một nguồn xoay chiều và ba vôn kế (@exr:lac-voltmeters). Mỗi vôn kế chỉ một giá trị hiệu dụng.
:::

::: exercise exr:lac-scope {level=2 kind=data}
Một cuộn dây có độ tự cảm và điện trở chưa biết được một nguồn $\qty{500}{Hz}$ kích thích. Một máy hiện sóng cho thấy điện áp của nguồn và dòng điện, @fig:lac-exr-scope. (a) Đọc hai biên độ, và tìm $|Z|$. (b) Đọc thời gian từ một đỉnh của điện áp tới đỉnh kế tiếp của dòng điện, và tìm $\varphi$. Dòng điện sớm pha hay trễ pha? (c) Tìm điện trở và độ tự cảm của cuộn dây.
:::

::: figure fig:lac-exr-scope {fig=e1-11-exr-scope width=0.8}
Màn hình của một máy hiện sóng (@exr:lac-scope): điện áp $V$ của nguồn (nét liền, thang bên trái) và dòng điện $I$ (đường màu, thang bên phải), theo thời gian.
:::

::: exercise exr:lac-filter {level=2 kind=derivation}
Một điện trở $R$ và một tụ điện $C$ mắc nối tiếp tạo thành một bộ lọc, @fig:lac-exr-filter. Điện áp vào $V_\mathrm{in}$ kích thích cặp phần tử, và điện áp ra $V_\mathrm{out}$ là điện áp giữa hai bản tụ điện, không có gì nối vào lối ra. (a) Dùng tổng trở để chứng tỏ rằng tỉ số các biên độ là $V_\mathrm{out}/V_\mathrm{in} = 1/\sqrt{1 + (\omega RC)^2}$. (b) Lấy $R = \qty{1.6}{k\Omega}$ và $C = \qty{100}{nF}$. Ở tần số nào thì tỉ số bằng $1/\sqrt{2}$? (c) Tìm tỉ số ở $\qty{10}{kHz}$. Bộ lọc cho những tín hiệu nào đi qua?
:::

::: figure fig:lac-exr-filter {fig=e1-11-exr-filter width=0.6}
Một bộ lọc gồm một điện trở và một tụ điện (@exr:lac-filter). Điện áp ra là điện áp giữa hai bản tụ điện.
:::

::: exercise exr:lac-station {level=2 kind=context}
Một máy thu thanh được dò tới một đài ở $\qty{1000}{kHz}$ bằng một mạch nối tiếp có $Q = 60$. (a) Với cùng một tín hiệu, một đài ở $\qty{1009}{kHz}$ cho dòng điện bằng bao nhiêu phần dòng điện của đài cần thu? (b) Hệ số phẩm chất bằng bao nhiêu thì phần đó giảm còn một nửa?
:::

::: exercise exr:lac-rms-shapes {level=2 kind=derivation}
(a) Một sóng vuông chuyển qua lại giữa $+V_0$ và $-V_0$, với thời gian bằng nhau ở mỗi mức. Tìm giá trị hiệu dụng của nó. (b) Một sóng tam giác tăng đều từ $-V_0$ tới $+V_0$ rồi giảm trở lại trong cùng thời gian. Tìm giá trị hiệu dụng của nó. (c) Một đồng hồ vạn năng rẻ tiền lấy trung bình của $|V|$ rồi nhân với $\pi/(2\sqrt{2}) = 1{,}11$, cho giá trị hiệu dụng đúng với một sóng sin. Nó chỉ bao nhiêu với sóng vuông của (a), và sai bao nhiêu phần trăm?
:::

::: exercise exr:lac-real-transformer {level=2 kind=computation}
Một máy biến áp hạ điện lưới $\qty{230}{V}$ cho một bóng đèn. Nó nhận $\qty{0.250}{A}$ hiệu dụng từ lưới điện với hệ số công suất 0,92, và cấp $\qty{4.40}{A}$ hiệu dụng ở $\qty{11.5}{V}$ hiệu dụng cho bóng đèn, một điện trở. (a) Tìm công suất trung bình đi vào cuộn sơ cấp, và công suất trung bình mà bóng đèn nhận. (b) Tìm hiệu suất của máy biến áp, và công suất làm nóng nó. (c) Những hao phí nào ở @sec:lac-power tăng theo dòng điện của bóng đèn, và những hao phí nào gần như không đổi khi tắt bóng đèn?
:::

::: exercise exr:lac-lab-mutual {level=2 kind=data}
Dùng kết quả của bạn ở @sec:lac-transformer-lab, hoặc kết quả của lần chạy mô phỏng: $k = 0{,}955$, $L_1 = \qty{1.19}{mH}$ cho cuộn sơ cấp 200 vòng và $L_2 = \qty{4.74}{mH}$ cho cuộn thứ cấp 400 vòng. (a) Từ thông qua mỗi vòng của cuộn thứ cấp bằng $k$ lần từ thông qua một vòng của cuộn sơ cấp. Chứng tỏ rằng $M = kN_2L_1/N_1$, và rằng nó bằng $k\sqrt{L_1L_2}$ khi $L_2 = (N_2/N_1)^2L_1$. (b) Tìm $M$. (c) Trong lần chạy, dòng điện của cuộn sơ cấp có giá trị hiệu dụng $\qty{14.60}{mA}$ ở $\qty{400}{Hz}$. Tìm suất điện động hiệu dụng của toàn bộ cuộn thứ cấp, và so sánh nó với số đo $\qty{83.1}{mV}$.
:::

::: exercise exr:lac-lab-tune {level=1 kind=data}
Dùng $L_2$ của bạn ở @sec:lac-transformer-lab, hoặc $L_2 = \qty{4.74}{mH}$ của lần chạy mô phỏng. (a) Tụ điện nào mắc song song với cuộn thứ cấp đặt đỉnh ở $\qty{1.00}{kHz}$? (b) Tụ điện nào làm được điều đó với cuộn sơ cấp, $L_1 = \qty{1.19}{mH}$?
:::

::: exercise exr:lac-parallel-peak {level=3 kind=derivation}
Trong phần thứ hai của bài thực hành, cuộn dây có độ tự cảm $L$ và điện trở dây $r$, và nó mắc song song với $C$. (a) Viết tổng trở của cặp phần tử, với $r + i\omega L$ cho cuộn dây. (b) Chứng tỏ rằng tại $\omega_0 = 1/\sqrt{LC}$, và khi $\omega_0L \gg r$, tổng trở gần bằng $L/(rC)$, một điện trở thuần. (c) Tìm nó với $L = \qty{4.74}{mH}$, $r = \qty{2.4}{\Omega}$ và $C = \qty{10.3}{\mu F}$. Khi đó phần nào của điện áp của điện thoại nằm trên cặp phần tử, với $R_\mathrm{f} = \qty{1.0}{k\Omega}$?
:::
