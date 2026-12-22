---
title: Công và công suất trong chuyển động quay
source: content/M1-mechanics/08-rotation/05-work-in-rotation.md
source_hash: "7ad9df5f"
translator: agent:m1ch08
reviewed_by: ""
---

Khi bạn xay cà phê bằng cối quay tay, sau mỗi vòng tay quay lại về đúng chỗ cũ. Vậy mà tay bạn mỏi, và bột cà phê ấm lên: mỗi vòng bạn đều sinh công. Chương 6 đã tìm công của một lực dọc theo một đường đi. Ở đây đường đi là một đường tròn, nên dùng mômen lực và góc quay thì tiện hơn. Mục này tìm công của mômen lực khi vật quay một góc, và công suất của mômen lực khi vật quay với một vận tốc góc. Nhờ đó ta theo dõi được năng lượng truyền qua các bánh răng và đi vào bánh đà.

## Công của một mômen lực

Một lực $\mathbf{F}$ tác dụng tại một điểm P của một vật rắn quay quanh một trục cố định. P chuyển động trên một đường tròn bán kính $r$. Khi vật quay một góc nhỏ $\mathrm{d}\theta$, P đi được quãng đường $\mathrm{d}s = r\,\mathrm{d}\theta$ dọc theo đường tròn. Chỉ phần $F_\parallel$ của lực dọc theo đường tròn mới sinh công, vì các phần khác vuông góc với độ dịch chuyển. Vậy lực thực hiện lên vật công $\mathrm{d}W = F_\parallel r\,\mathrm{d}\theta$. Tích $F_\parallel r$ là mômen $\tau$ của lực đối với trục, theo @sec:torque. Vậy
$$ \mathrm{d}W = \tau\,\mathrm{d}\theta , \qquad W = \int_{\theta_1}^{\theta_2} \tau\,\mathrm{d}\theta . $$ {#eq:work-torque}
Công của một mômen lực là diện tích dưới đồ thị của $\tau$ theo $\theta$, như @fig:work-torque-area cho thấy. Với mômen lực không đổi, $W = \tau\,\Delta\theta$. Một mômen lực cùng chiều quay sinh công dương lên vật. Một mômen lực ngược chiều quay, chẳng hạn mômen của lực ma sát ở ổ trục, sinh công âm.

::: figure fig:work-torque-area {fig=m1-08-work-torque-area width=1}
(a) Một lực tác dụng ở khoảng cách $r$ đến trục. Trong một góc quay nhỏ $\mathrm{d}\theta$, điểm đặt của nó đi được $r\,\mathrm{d}\theta$, và chỉ phần $F_\parallel$ dọc theo đường tròn mới sinh công. (b) Mômen lực theo góc quay. Công là diện tích dưới đồ thị. Dải màu xám là công $\tau\,\mathrm{d}\theta$ của một góc quay nhỏ.
:::

Ở đây $\theta$ tính bằng radian, và radian là một số thuần túy. Vậy đơn vị của công là đơn vị của mômen lực, N m, tức là jun. Đây là mối liên hệ giữa mômen lực và năng lượng mà @sec:torque đã nhắc đến. Một mômen lực $\qty{1}{N m}$ làm vật quay một radian thì sinh công $\qty{1}{J}$. Bản thân mômen lực không phải là năng lượng: cùng một mômen lực sinh công lớn hơn khi góc quay lớn hơn.

Bây giờ cộng công của mọi lực lên một vật rắn trên một trục cố định. Các nội lực đi thành từng cặp dọc theo đường nối các hạt, nên mômen của chúng triệt tiêu nhau, như trong @der:tau-i-alpha. Công của chúng cũng triệt tiêu, vì khoảng cách giữa các hạt không đổi. Với @eq:tau-i-alpha, $\tau_{\text{ext},z} = I\,\mathrm{d}\omega/\mathrm{d}t$, và $\mathrm{d}\theta = \omega\,\mathrm{d}t$:
$$ W_\text{ext} = \int \tau_{\text{ext},z}\,\mathrm{d}\theta = \int I\,\frac{\mathrm{d}\omega}{\mathrm{d}t}\,\omega\,\mathrm{d}t = \tfrac12 I\omega_2^2 - \tfrac12 I\omega_1^2 . $$ {#eq:work-energy-rotation}
Công của các mômen ngoại lực lên một vật rắn trên một trục cố định bằng độ biến thiên động năng quay của nó. Đây là [định lí động năng]{.idx sub="cho chuyển động quay"}, @thm:work-energy, cho chuyển động quay. Nó chỉ đúng cho vật rắn, vì một vật bị uốn hoặc có ma sát bên trong có thể biến một phần công thành nhiệt.

## Công suất

Chia @eq:work-torque cho thời gian $\mathrm{d}t$ của góc quay nhỏ. [Tốc độ mà một]{.idx key="công suất!của mômen lực"} mômen lực sinh công lên vật là
$$ P = \frac{\mathrm{d}W}{\mathrm{d}t} = \tau\omega . $$ {#eq:power-torque}
Đây là quy tắc $P = \mathbf{F}\cdot\mathbf{v}$ của @eq:power-force-velocity cho chuyển động quay: mômen lực thay cho lực và vận tốc góc thay cho tốc độ. Vậy cùng một công suất có thể đến từ mômen lực lớn khi quay chậm, hoặc từ mômen lực nhỏ khi quay nhanh. Một động cơ ô tô có mômen lực $\qty{200}{N m}$ ở 3000 vòng/phút, tức là $\qty{314}{rad/s}$, cho công suất $\qty{200}{N m} \times \qty{314}{rad/s} = \qty{62.8}{kW}$.

## Bánh răng

Hai [bánh răng]{.idx} ăn khớp nhau, như trong @fig:gears, quay ngược chiều nhau. Tại điểm tiếp xúc, răng của hai bánh chuyển động cùng nhau, nên vành của chúng có cùng tốc độ: $\omega_1r_1 = \omega_2r_2$. Các răng cách đều nhau trên cả hai bánh, nên số răng $N_1$ và $N_2$ tỉ lệ với bán kính. Khi đó
$$ \frac{\omega_2}{\omega_1} = \frac{r_1}{r_2} = \frac{N_1}{N_2} . $$ {#eq:gear-ratio}
Tại chỗ tiếp xúc, hai bánh răng đẩy nhau bằng hai lực bằng nhau và ngược chiều, có độ lớn $F$, theo định luật 3. Lực lên bánh 1 có mômen $Fr_1$ đối với trục của nó, và lực lên bánh 2 có mômen $Fr_2$. Vậy các mômen lực tỉ lệ với bán kính, tức là tỉ lệ nghịch với các vận tốc góc. Công suất đi vào bằng công suất đi ra, $\tau_1\omega_1 = Fr_1\omega_1 = Fr_2\omega_2 = \tau_2\omega_2$, nếu không có năng lượng mất vào ma sát. Bánh răng nhỏ kéo bánh răng lớn thì bánh lớn quay chậm với mômen lực lớn. Bánh răng lớn kéo bánh răng nhỏ thì bánh nhỏ quay nhanh với mômen lực nhỏ. Một sợi xích trên hai [đĩa xích]{.idx}, như ở xe đạp, tác dụng theo cùng cách, nhưng hai đĩa xích quay cùng chiều.

::: figure fig:gears {fig=m1-08-gears width=1}
Hai bánh răng ăn khớp nhau. Bánh răng nhỏ 1, bán kính $r_1$ và có $N_1$ răng, kéo bánh răng lớn 2. Tại chỗ tiếp xúc, các vành có cùng tốc độ $v$, và hai bánh răng đẩy nhau bằng hai lực $\mathbf{F}$ bằng nhau và ngược chiều.
:::

::: example ex:bicycle-gears (Bộ truyền động của xe đạp)
Một người đi xe đạp quay bàn đạp ở 90 vòng/phút và truyền cho chúng công suất $P = \qty{200}{W}$. Xích chạy từ một đĩa trước 48 răng đến một líp sau 16 răng. Bánh sau có bán kính $R = \qty{0.34}{m}$ và lăn không trượt, như @sec:rolling giải thích: tốc độ của xe là $v = \omega R$. Tìm tốc độ của xe đạp, mômen lực lên bàn đạp và lực đẩy tới của mặt đường lên lốp sau. Bỏ qua hao phí ở xích.

*Lời giải.* Bàn đạp quay với $\omega_1 = 90 \times 2\pi/\qty{60}{s} = \qty{9.42}{rad/s}$. Líp sau và bánh sau quay cùng nhau, và với @eq:gear-ratio,
$$ \omega_2 = \frac{48}{16}\,\omega_1 = \qty{28.3}{rad/s}, \qquad v = \omega_2R = \qty{28.3}{rad/s} \times \qty{0.34}{m} = \qty{9.6}{m/s} , $$
khoảng $\qty{35}{km/h}$. Với @eq:power-torque, mômen lực lên bàn đạp là $\tau_1 = P/\omega_1 = (200/9{,}42)\,\mathrm{N\,m} = \qty{21.2}{N m}$. Mômen lực lên bánh sau chỉ bằng một phần ba, $\tau_2 = P/\omega_2 = \qty{7.07}{N m}$. Ở tốc độ không đổi, bánh xe không quay nhanh thêm, nên mômen lực này phải bằng mômen của lực đẩy tới của mặt đường đối với trục bánh. Lực đó là $\tau_2/R = (7{,}07/0{,}34)\,\mathrm{N} = \qty{20.8}{N}$.

*Kiểm tra.* Ở tốc độ không đổi, lực của mặt đường cân bằng lực cản của không khí, và lực cản tiêu thụ công suất $Fv = \qty{20.8}{N} \times \qty{9.6}{m/s} = \qty{200}{W}$, đúng bằng công suất của đôi chân. Bản thân lực của mặt đường không sinh công lên lốp, vì điểm tiếp xúc không chuyển động. Nó chỉ truyền lực kéo của xích sang xe đạp.
:::

## Bánh đà tích trữ năng lượng

[Bánh đà]{.idx key="bánh đà"} là một bánh xe nặng tích trữ năng lượng dưới dạng động năng quay. Một động cơ công suất nhỏ làm nó quay nhanh dần từ từ, và khi một cỗ máy cần đến, bánh đà trả lại năng lượng trong thời gian ngắn. Một số xe buýt và xe đua tích trữ năng lượng của lúc phanh trong một bánh đà và dùng lại nó để tăng tốc. Bàn xoay của thợ gốm và bánh đà của động cơ dùng cùng ý tưởng đó để giữ tốc độ quay ổn định.

::: example ex:flywheel (Năng lượng của một bánh đà)
Một bánh đà là một đĩa thép đồng chất khối lượng $M = \qty{100}{kg}$ và bán kính $R = \qty{0.50}{m}$. Một động cơ với mômen lực không đổi $\tau = \qty{50}{N m}$ làm nó quay nhanh dần từ trạng thái nghỉ đến 3000 vòng/phút. Bỏ qua ma sát. Tìm năng lượng mà bánh đà tích trữ, thời gian và số vòng mà động cơ cần, và công suất của động cơ lúc cuối.

*Lời giải.* Đĩa có $I = \tfrac12MR^2 = \tfrac12 \times \qty{100}{kg} \times (\qty{0.50}{m})^2 = \qty{12.5}{kg m^2}$. Ở 3000 vòng/phút, $\omega = \qty{314.16}{rad/s}$, và
$$ K = \tfrac12 I\omega^2 = \tfrac12 \times \qty{12.5}{kg m^2} \times (\qty{314.16}{rad/s})^2 = \qty{6.17e5}{J} , $$
khoảng $\qty{0.17}{kW h}$. Với @eq:work-torque, động cơ làm đĩa quay một góc $\Delta\theta = K/\tau = (6{,}17 \times 10^5/50)\,\mathrm{rad} = \qty{1.23e4}{rad}$, khoảng 1960 vòng. Gia tốc góc là $\alpha = \tau/I = \qty{4.0}{rad/s^2}$, nên thời gian là $t = \omega/\alpha = (314/4{,}0)\,\mathrm{s} = \qty{79}{s}$. Lúc cuối, động cơ cho $P = \tau\omega = \qty{50}{N m} \times \qty{314}{rad/s} = \qty{15.7}{kW}$.

*Kiểm tra.* Công suất trung bình là $K/t = \qty{7.9}{kW}$, bằng một nửa công suất lúc cuối, vì với mômen lực không đổi, $P = \tau\omega$ tăng tuyến tính theo thời gian. Năng lượng này bằng động năng của một ô tô $\qty{1000}{kg}$ chạy với tốc độ $\qty{35}{m/s}$, tức là $\qty{6.1e5}{J}$. Vành chuyển động với tốc độ $\omega R = \qty{157}{m/s}$, và thép phải đủ bền để giữ nó lại: một bánh đà thật quay trong một vỏ bọc chắc chắn.
:::

@fig:flywheel-energy cho thấy năng lượng tích trữ tăng theo tốc độ quay như thế nào. Nó tăng theo $\omega^2$, nên một bánh nhẹ quay nhanh có thể tích trữ nhiều năng lượng hơn một bánh nặng quay chậm. Giới hạn là độ bền của vật liệu: vành cần lực $m\omega^2R$ hướng vào trục, và lực này cũng tăng theo $\omega^2$. Các bánh đà hiện đại là những rôto bằng sợi cacbon quay hàng chục nghìn vòng/phút trong chân không.

::: figure fig:flywheel-energy {fig=m1-08-flywheel-energy width=1}
Động năng của ba bánh xe $\qty{100}{kg}$, bán kính $\qty{0.50}{m}$, theo tốc độ quay: một vành, một đĩa đồng chất và một đĩa có moay ơ nặng. Ở 3000 vòng/phút, đĩa của @ex:flywheel tích trữ $\qty{0.62}{MJ}$, và một vành cùng khối lượng tích trữ gấp đôi.
:::

::: check chk:work-in-rotation
1. Một mômen lực không đổi $\qty{4.0}{N m}$ làm một bánh xe quay 10 vòng. Nó sinh công bao nhiêu?
2. Một động cơ điện cho $\qty{1.5}{kW}$ ở 1500 vòng/phút. Mômen lực của nó bằng bao nhiêu?
3. Một bánh răng 12 răng kéo một bánh răng 36 răng. Bánh răng nhỏ quay ở 600 vòng/phút với mômen lực $\qty{2.0}{N m}$. Tìm tốc độ quay và mômen lực của bánh răng lớn.
4. Một bánh xe quay tự do, và lực ma sát ở ổ trục có mômen $\qty{0.10}{N m}$. Bánh xe có động năng $\qty{50}{J}$. Nó quay được bao nhiêu radian trước khi dừng lại?
5. Vì sao một tay đua xe đạp chuyển sang đĩa trước nhỏ hơn khi lên một con dốc đứng?
:::
