---
title: Nạp điện và phóng điện cho tụ điện
source: content/E1-electricity-and-magnetism/06-current/05-cur-rc.md
source_hash: "3f77f5c5"
translator: agent
reviewed_by: ""
---

Rút phích cắm của bộ sạc máy tính xách tay, và chiếc đèn nhỏ trên nó thường còn sáng thêm vài giây rồi mới tắt dần. Lúc này không còn nguồn nào nuôi nó. Bên trong, một tụ điện vẫn còn giữ điện tích, và nhả điện tích đó qua phần còn lại của mạch. Cho đến đây, mọi dòng điện đều không đổi, nhưng dòng điện này thì tắt dần. Một dòng điện không đổi không thể chạy qua tụ điện, vì lớp cách điện của nó không cho điện tích nào đi qua. Nhưng trong lúc tụ điện được nạp, có một dòng điện chạy trong dây dẫn: điện tích đi vào một bản và rời khỏi bản kia. Dòng điện này cũng vậy, lúc đầu lớn rồi tắt dần. Nó giảm nhanh đến mức nào, và năng lượng đi đâu? Chương 5 đã nói rằng pin cho năng lượng gấp đôi năng lượng mà tụ điện tích trữ (@sec:cap-energy). Mục này cho thấy nửa còn lại đi đâu.

## Nạp điện

Trong @fig:cur-rc-circuit, khóa nối một tụ điện $C$ và một điện trở $R$ mắc nối tiếp với một nguồn có suất điện động $\mathcal{E}$. $R$ có thể là một linh kiện riêng, điện trở trong của nguồn, điện trở của dây dẫn, hoặc cả ba gộp lại. Tại $t = 0$, tụ điện chưa có điện tích và khóa đóng lại.

::: figure fig:cur-rc-circuit {fig=e1-06-rc-circuit width=1 interactive=rc}
Một nguồn $\mathcal{E}$, một điện trở $R$ và một tụ điện $C$. Khi khóa ở $a$, nguồn nạp điện cho tụ qua $R$. Khi khóa ở $b$, nguồn ra khỏi mạch và tụ điện phóng điện qua $R$. Dòng điện $I$ dương theo chiều mũi tên, và $Q$ là điện tích trên bản phía trên.
:::

::: derivation der:cur-rc-charge (Nạp điện cho tụ điện qua một điện trở) {lean="none: physics3-lean does not state the solution of the RC equation yet; it is asked for"}
Gọi $Q$ là điện tích trên tụ điện tại thời điểm $t$ và $I = \mathrm{d}Q/\mathrm{d}t$ là dòng điện. Tụ điện có hiệu điện thế $Q/C$ (@eq:cap-capacitance). Đi một vòng quanh mạch khi khóa ở $a$. Quy tắc vòng @eq:cur-loop-rule cho, tại mỗi thời điểm,
$$ \mathcal{E} = IR + \frac{Q}{C} , \qquad\text{nên}\qquad \frac{\mathrm{d}Q}{\mathrm{d}t} = \frac{C\mathcal{E} - Q}{RC} . $$ {#eq:cur-rc-equation}
Đặt $Q' = C\mathcal{E} - Q$. Khi đó $\mathrm{d}Q'/\mathrm{d}t = -Q'/RC$, có nghiệm là $Q' = Q'_0\,e^{-t/RC}$, như bạn có thể kiểm tra bằng cách lấy đạo hàm. Tại $t = 0$, $Q = 0$, nên $Q'_0 = C\mathcal{E}$. Vì vậy
$$ Q = C\mathcal{E}\left(1 - e^{-t/RC}\right) , \qquad V_C = \mathcal{E}\left(1 - e^{-t/RC}\right) , \qquad I = \frac{\mathcal{E}}{R}\,e^{-t/RC} , $$ {#eq:cur-rc-charge}
trong đó $V_C = Q/C$ là hiệu điện thế của tụ điện.
:::

Lúc đầu tụ điện chưa có hiệu điện thế, nên toàn bộ suất điện động đặt lên $R$, và dòng điện là $\mathcal{E}/R$, như thể tụ điện là một sợi dây. Khi điện tích tăng lên, hiệu điện thế của tụ điện chống lại nguồn, và dòng điện giảm. Cuối cùng tụ điện có toàn bộ suất điện động, và không còn dòng điện chạy qua, như thể nó là một chỗ hở trong mạch.

Tích $RC$ là **hằng số thời gian** của mạch. Đơn vị của nó là $\qty{1}{Ω} \times \qty{1}{F} = \qty{1}{(V/A)(C/V)} = \qty{1}{C/A} = \qty{1}{s}$. Sau một hằng số thời gian, tụ điện đạt $1 - 1/e = 63{,}2\,\%$ hiệu điện thế cuối cùng của nó. Nó đạt 90 % tại $t = RC\ln 10 = 2{,}30\,RC$ và 99 % tại $t = RC\ln 100 = 4{,}61\,RC$. Nó không bao giờ đạt 100 %, nhưng sau $5RC$ phần chênh lệch nhỏ hơn 1 %, và trên thực tế việc nạp điện đã xong. Trong quy tắc vòng, ta đã dùng cùng một dòng điện tại mọi điểm của mạch vòng ở mỗi thời điểm. Điều này đúng khi hằng số thời gian dài hơn nhiều so với thời gian ánh sáng đi qua mạch, vài nanô giây đối với một mạch đặt trên bàn.

::: figure fig:cur-rc-charge {fig=e1-06-rc-charge width=1}
Nạp điện cho một tụ điện $\qty{100}{\mu F}$ qua $\qty{10}{kΩ}$ từ một nguồn $\qty{5}{V}$, nên $RC = \qty{1}{s}$. (a) Hiệu điện thế $V_C$ của tụ điện. Đường liền là @eq:cur-rc-charge, và các chấm là các bước của @sim:cur-rc. Hiệu điện thế đạt $\qty{3.16}{V}$, tức 63,2 % của $\qty{5}{V}$, tại $t = RC$, đạt 90 % tại $2{,}30\,RC$ và 99 % tại $4{,}61\,RC$. (b) Dòng điện bắt đầu từ $\mathcal{E}/R = \qty{0.50}{mA}$ và giảm đi $e$ lần sau mỗi hằng số thời gian.
:::

## Phóng điện

Bây giờ chuyển khóa sang $b$ trong @fig:cur-rc-circuit. Nguồn ra khỏi mạch vòng, và tụ điện, với điện tích $Q_0$ và hiệu điện thế $V_0 = Q_0/C$, đẩy một dòng điện qua $R$.

::: derivation der:cur-rc-discharge (Phóng điện của tụ điện qua một điện trở) {lean="none: physics3-lean does not state the solution of the RC equation yet; it is asked for"}
Khi khóa ở $b$, quy tắc vòng cho $0 = IR + Q/C$, với $I = \mathrm{d}Q/\mathrm{d}t$. Vì vậy $\mathrm{d}Q/\mathrm{d}t = -Q/RC$, và
$$ Q = Q_0\,e^{-t/RC} , \qquad V_C = V_0\,e^{-t/RC} , \qquad I = -\frac{V_0}{R}\,e^{-t/RC} . $$ {#eq:cur-rc-discharge}
Dòng điện âm: nó chạy quanh mạch vòng ngược chiều mũi tên của @fig:cur-rc-circuit, ra khỏi bản dương, qua $R$ tới bản âm.
:::

Sau mỗi hằng số thời gian, hiệu điện thế giảm đi $e$ lần, còn 36,8 % giá trị của nó lúc bắt đầu hằng số thời gian đó. Logarit của hiệu điện thế giảm theo một đường thẳng, $\ln V_C = \ln V_0 - t/RC$. Vì vậy, đồ thị của $\ln V_C$ theo $t$ cho hằng số thời gian từ hệ số góc $-1/RC$ của nó. Thí nghiệm ở mục sau dùng điều này. Tụ điện phóng điện theo cùng một định luật như một mẫu phóng xạ phân rã, và hằng số thời gian đóng vai trò của thời gian sống trung bình.

::: estimate est:cur-flash (Đèn flash của máy ảnh)
Đèn flash của một máy ảnh nạp điện cho một tụ điện khoảng $\qty{120}{\mu F}$ tới khoảng $\qty{330}{V}$, rồi cho nó phóng điện qua một ống chứa khí xenon. Ánh sáng kéo dài khoảng $\qty{1}{ms}$. Ước lượng năng lượng, điện trở của ống và công suất lớn nhất.

Năng lượng là $\frac12 CV^2 = \frac12 \times \qty{120e-6}{F} \times (\qty{330}{V})^2 \approx \qty{6.5}{J}$ (@eq:cap-energy). Nếu ống đang sáng hoạt động như một điện trở, sự phóng điện kéo dài vài hằng số thời gian, nên $RC$ chỉ bằng một phần của một mili giây. Lấy $RC \approx \qty{0.5}{ms}$; khi đó $R \approx \qty{0.5e-3}{s}/\qty{120e-6}{F} \approx \qty{4}{Ω}$. Dòng điện lớn nhất là $V_0/R \approx \qty{80}{A}$, và công suất lớn nhất là $V_0^2/R \approx \qty{25}{kW}$. Một viên pin nhỏ không thể cho công suất như vậy, nhưng nó có thể nạp điện cho tụ trong vài giây. Tụ điện tích trữ năng lượng một cách chậm rãi và trả lại nó thật nhanh. Máy khử rung tim hoạt động theo cùng cách đó.
:::

## Năng lượng đi đâu

::: derivation der:cur-rc-energy (Năng lượng trong quá trình nạp điện cho tụ điện) {lean="none: physics3-lean does not state the energy of the RC circuit yet; it is asked for"}
Trong lúc tụ điện được nạp, nguồn sinh công $\mathcal{E}\,\mathrm{d}Q$ khi điện tích $\mathrm{d}Q$ đi qua nó. Trong cả quá trình nạp, từ $Q = 0$ đến $Q = C\mathcal{E}$, công của nguồn là
$$ W = \mathcal{E} \times C\mathcal{E} = C\mathcal{E}^2 . $$
Nhiệt tỏa ra trên điện trở là tích phân của $I^2R$ (@eq:cur-joule). Với dòng điện của @eq:cur-rc-charge,
$$ W_R = \int_0^\infty \frac{\mathcal{E}^2}{R^2}\,e^{-2t/RC}\,R\,\mathrm{d}t = \frac{\mathcal{E}^2}{R} \times \frac{RC}{2} = \frac12 C\mathcal{E}^2 . $$ {#eq:cur-rc-heat}
Tụ điện tích trữ $\frac12 C\mathcal{E}^2$ (@eq:cap-energy). Vì vậy nguồn cho $C\mathcal{E}^2$, một nửa đi vào tụ điện và một nửa biến thành nhiệt trên điện trở:
$$ C\mathcal{E}^2 = \frac12 C\mathcal{E}^2 + \frac12 C\mathcal{E}^2 . $$
:::

Có thể bạn chờ đợi rằng một điện trở nhỏ sẽ hao phí ít hơn, nhưng $R$ đã triệt tiêu. Một $R$ nhỏ cho dòng điện lớn trong thời gian ngắn, một $R$ lớn cho dòng điện nhỏ trong thời gian dài, và nhiệt lượng như nhau. Ngay cả khi $R$ gần bằng không, một nửa công của nguồn vẫn bị mất. Khi không mắc điện trở nào, điện trở trong của nguồn và điện trở của dây dẫn nhận nhiệt lượng đó, và với dây siêu dẫn thì dòng điện dao động và mạch mất năng lượng dưới dạng sóng điện từ. Muốn tích trữ hơn một nửa, hãy nạp điện cho tụ thật chậm, qua nhiều bước nhỏ của hiệu điện thế.

Khi phóng điện, tụ điện trao toàn bộ năng lượng $\frac12 CV_0^2$ của nó cho điện trở, dưới dạng nhiệt. @fig:cur-rc-energy cho thấy các năng lượng tại mỗi thời điểm đối với mạch của @fig:cur-rc-charge.

::: figure fig:cur-rc-energy {fig=e1-06-rc-energy width=1}
Các năng lượng trong quá trình nạp điện của @fig:cur-rc-charge, từ @sim:cur-rc. Công của nguồn tăng tới $C\mathcal{E}^2 = \qty{2.5}{mJ}$. Năng lượng trong tụ điện và nhiệt lượng trên điện trở mỗi thứ tăng tới $\frac12 C\mathcal{E}^2 = \qty{1.25}{mJ}$. Lúc đầu nhiệt lượng tăng nhanh hơn, vì dòng điện lớn nhất lúc bắt đầu; tại $t = RC$, điện trở đã nhận $\qty{1.08}{mJ}$ còn tụ điện chỉ có $\qty{0.50}{mJ}$.
:::

## Mô phỏng

::: simulation sim:cur-rc (Nạp điện và phóng điện của tụ điện) {sim=rc}
Chương trình `sims/E1/rc` tích phân @eq:cur-rc-equation từng bước, với một nguồn có thể nhảy giữa $0$ và $V_0$. Nó dùng phương pháp Runge và Kutta bậc bốn, với 1000 bước trong mỗi hằng số thời gian, và nó cộng dồn công của nguồn và nhiệt lượng trên điện trở ở mỗi bước. Mạch mặc định của nó là mạch của thí nghiệm: $R = \qty{10}{kΩ}$, $C = \qty{100}{\mu F}$ và $V_0 = \qty{5}{V}$. Chương trình so sánh mỗi bước với @eq:cur-rc-charge và @eq:cur-rc-discharge. Chênh lệch lớn nhất là $\qty{1.6e-14}{V}$, ở mức sai số làm tròn của máy tính. Sau $8RC$, nhiệt lượng là $\qty{1.25000}{mJ}$, đúng như @eq:cur-rc-heat. Các phép kiểm tra của chương trình cho cùng một cách chia năng lượng, chính xác tới một phần $10^9$, với $R = \qty{10}{Ω}$, $\qty{1}{kΩ}$ và $\qty{100}{kΩ}$. @fig:cur-rc-steps cho thấy sai số của một phương pháp từng bước phụ thuộc thế nào vào số bước. Thay đổi mạch bằng các cờ `-r`, `-c` và `-v0`, và thay đổi các chu kì của sóng vuông ở phần sau bằng `-periods`.
:::

::: figure fig:cur-rc-steps {fig=e1-06-rc-steps width=0.8}
Sai số của $V_C$ tính được tại $t = 3RC$, theo số bước trong mỗi hằng số thời gian. Với phương pháp Euler, lấy hệ số góc ở đầu mỗi bước, sai số giảm theo $1/N$: nó giảm một nửa khi số bước tăng gấp đôi. Với phương pháp Runge và Kutta bậc bốn, nó giảm theo $1/N^4$, giảm $2^{4{,}01}$ lần từ 160 đến 320 bước. Ở 320 bước, phương pháp Euler sai $\qty{1.2e-3}{V}$, còn Runge và Kutta sai $\qty{5.9e-13}{V}$.
:::

## Sóng vuông

Bây giờ cho khóa chuyển qua lại giữa $a$ và $b$ nhiều lần. Khi đó tụ điện nhận một sóng vuông: hiệu điện thế $V_0$ trong một nửa mỗi chu kì $T_\mathrm{p}$, và bằng không trong nửa còn lại. Một chân của vi điều khiển bật và tắt liên tục cho sóng này. Sau vài chu kì, hiệu điện thế của tụ điện lặp lại trong mỗi chu kì, giữa một giá trị thấp nhất $V_\text{min}$ và một giá trị cao nhất $V_\text{max}$.

::: derivation der:cur-rc-square (Tụ điện với một sóng vuông) {lean="none: physics3-lean does not state the periodic solution of the RC equation yet; it is asked for"}
Đặt $\beta = e^{-T_\mathrm{p}/(2RC)}$, hệ số mà một hàm mũ giảm đi trong nửa chu kì. Trong nửa có nguồn, $V_C$ tăng từ $V_\text{min}$ về phía $V_0$. Theo @eq:cur-rc-charge với điểm bắt đầu tại $V_\text{min}$, khoảng cách $V_0 - V_C$ giảm theo hệ số $\beta$, nên $V_0 - V_\text{max} = (V_0 - V_\text{min})\,\beta$. Trong nửa không có nguồn, $V_C$ giảm theo hệ số $\beta$ (@eq:cur-rc-discharge), nên $V_\text{min} = V_\text{max}\,\beta$. Giải hai phương trình:
$$ V_\text{max} = \frac{V_0}{1 + \beta} , \qquad V_\text{min} = \frac{V_0\,\beta}{1 + \beta} . $$ {#eq:cur-rc-square}
:::

Ba hình của @fig:cur-rc-square cho kết quả với ba chu kì. Khi $T_\mathrm{p} = 10RC$, $\beta = e^{-5}$ nhỏ, và tụ điện theo nguồn gần tới mức đầy đủ trong mỗi nửa chu kì, từ $\qty{0.03}{V}$ đến $\qty{4.97}{V}$. Khi $T_\mathrm{p} = 2RC$, nó đi từ $\qty{1.34}{V}$ đến $\qty{3.66}{V}$. Khi $T_\mathrm{p} = 0{,}5RC$, nó không có thời gian để theo kịp, và nó ở gần giá trị trung bình $V_0/2$, từ $\qty{2.19}{V}$ đến $\qty{2.81}{V}$. Với $T_\mathrm{p} \ll RC$, $\beta \approx 1 - T_\mathrm{p}/(2RC)$, và độ biến thiên trong mỗi chu kì là $V_\text{max} - V_\text{min} \approx V_0T_\mathrm{p}/(4RC)$. Vì vậy mạch cho các thay đổi chậm của nguồn đi qua và san phẳng các thay đổi nhanh. Đó là một **bộ lọc thông thấp**, và E2 Điện tử học dùng nó để loại nhiễu khỏi một tín hiệu và để biến một sóng vuông nhanh từ vi điều khiển thành một hiệu điện thế ổn định.

::: figure fig:cur-rc-square {fig=e1-06-rc-square width=1}
Hiệu điện thế của tụ điện (đường liền) với một sóng vuông $\qty{5}{V}$ (đường mảnh màu xám), từ @sim:cur-rc với $RC = \qty{1}{s}$. (a) $T_\mathrm{p} = 10RC$: tụ điện theo nguồn, từ $\qty{0.03}{V}$ đến $\qty{4.97}{V}$. (b) $T_\mathrm{p} = 2RC$: từ $\qty{1.34}{V}$ đến $\qty{3.66}{V}$. (c) $T_\mathrm{p} = 0{,}5RC$: nó ở gần $\qty{2.5}{V}$, từ $\qty{2.19}{V}$ đến $\qty{2.81}{V}$. Các đường nét đứt là các giới hạn của @eq:cur-rc-square.
:::

::: check chk:cur-rc
1. Một tụ điện $\qty{47}{\mu F}$ được nạp điện qua $\qty{22}{kΩ}$. Tìm hằng số thời gian, và thời gian để đạt 90 % hiệu điện thế cuối cùng.
2. Một tụ điện $\qty{10}{\mu F}$ được nạp tới $\qty{100}{V}$ rồi phóng điện qua một điện trở. Điện trở nhận bao nhiêu nhiệt lượng? Đáp số có phụ thuộc vào điện trở không?
3. Trong mạch của @fig:cur-rc-circuit, khóa đã ở $a$ trong một thời gian dài. Dòng điện là bao nhiêu, và hiệu điện thế trên $R$ và trên $C$ là bao nhiêu?
:::
