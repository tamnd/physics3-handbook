---
title: Phương trình tuyến tính
source: content/F3-mathematical-methods-for-physics-i/12-first-order/03-fod-linear.md
source_hash: "97ce25d2"
translator: agent
reviewed_by: ""
---

Một tụ điện tích điện từ một pin, và một nhiệt kế ấm lên trong nước, tuân theo các phương trình có nguồn: một số hạng ở vế phải điều khiển đại lượng và có thể thay đổi theo thời gian. Khi ẩn và đạo hàm của nó chỉ xuất hiện với lũy thừa một, một mẹo giải được tất cả. Phần này tìm mẹo đó và dùng nó cho một mạch điện và một nhiệt kế.

## Mạch RC

Một pin có suất điện động $\mathcal{E}$, một khóa, một điện trở $R$ và một tụ điện $C$ tạo thành một vòng (@fig:fod-rc-charge a). Khi khóa đóng, các hiệu điện thế quanh vòng cộng lại bằng suất điện động: $RI + Q/C = \mathcal{E}$, với điện tích $Q$ trên tụ và dòng điện $I = \mathrm{d}Q/\mathrm{d}t$ mang điện tích đó tới. Theo hiệu điện thế $V = Q/C$ của tụ,
$$ RC\,\frac{\mathrm{d}V}{\mathrm{d}t} + V = \mathcal{E} . $$ {#eq:fod-rc}
Tích $RC$ là một thời gian, vì một ôm là một vôn trên một ampe và một fara là một culông trên một vôn. Dòng điện lớn nhất khi tụ chưa tích điện, $\mathcal{E}/R$, và dừng khi $V$ tới $\mathcal{E}$.

## Thừa số tích phân

Phương trình @eq:fod-rc có dạng
$$ \frac{\mathrm{d}y}{\mathrm{d}t} + p(t)\,y = q(t) , $$ {#eq:fod-linear}
phương trình cấp một *tuyến tính* tổng quát: $y$ và $y'$ xuất hiện với lũy thừa một, và các hệ số $p$ và $q$ có thể phụ thuộc vào $t$. Vế trái gần như là đạo hàm của một tích. Nhân phương trình với *thừa số tích phân* $\mu(t) = e^{\int p\,\mathrm{d}t}$, có $\mu' = p\mu$. Vế trái trở thành $\mu y' + \mu' y = (\mu y)'$, nên $(\mu y)' = \mu q$, và một tích phân từ $t_0$ tới $t$ cho
$$ y(t) = \frac{1}{\mu(t)} \left( \mu(t_0)\,y(t_0) + \int_{t_0}^{t} \mu(s)\,q(s)\,\mathrm{d}s \right) . $$ {#eq:fod-linear-solution}
Điều kiện là $p$ và $q$ liên tục trên khoảng đang xét; khi đó @eq:fod-linear-solution là nghiệm duy nhất, và nó tồn tại trên cả khoảng, không chỉ gần $t_0$.

Nghiệm có hai phần. Với $q = 0$ phương trình là *thuần nhất*, và các nghiệm của nó là các bội của $1/\mu$. Tích phân của $q$ thêm vào một nghiệm của phương trình đầy đủ. Mỗi nghiệm của @eq:fod-linear là một nghiệm riêng cộng với một nghiệm của phương trình thuần nhất, vì hiệu của hai nghiệm là nghiệm của phương trình thuần nhất. Chương 13 dùng cùng cách chia này cho các phương trình cấp hai.

Với mạch điện, $p = 1/(RC)$ và $q = \mathcal{E}/(RC)$, nên $\mu = e^{t/RC}$, và với $V(0) = V_0$:
$$ V(t) = \mathcal{E} + (V_0 - \mathcal{E})\,e^{-t/RC} . $$ {#eq:fod-rc-solution}
Hằng số $\mathcal{E}$ là *trạng thái ổn định*, do nguồn giữ, và $(V_0 - \mathcal{E})\,e^{-t/RC}$ là *phần quá độ*, tắt dần với hằng số thời gian $RC$. Với một nguồn không đổi, phương trình cũng tách biến được, và nó là định luật làm nguội với nhiệt độ phòng là $\mathcal{E}$. Thừa số tích phân có ích khi nguồn thay đổi.

::: figure fig:fod-rc-charge {fig=f3-12-rc-charge width=1}
(a) Một pin có suất điện động $\mathcal{E} = \qty{9.0}{V}$, một khóa $S$, một điện trở \qty{10}{kΩ} và một tụ điện \qty{100}{\micro F} trong một vòng. (b) Hiệu điện thế của tụ sau khi khóa đóng, $V = \mathcal{E}(1 - e^{-t/RC})$ với $RC = \qty{1.000}{s}$, tăng về phía $\mathcal{E}$ (nét đứt). Tiếp tuyến lúc đầu (nét đứt) tới $\mathcal{E}$ tại $t = RC$, nơi đường cong ở $0{,}632\,\mathcal{E}$ (chấm).
:::

::: example ex:fod-rc-charge (Tích điện cho một tụ)
Một tụ điện \qty{100}{\micro F}, lúc đầu chưa tích điện, tích điện qua \qty{10}{kΩ} từ một pin \qty{9.0}{V} (@fig:fod-rc-charge). Tìm hằng số thời gian, hiệu điện thế sau một giây, thời gian để tới 90 phần trăm suất điện động, và dòng điện lúc đầu.

*Ước lượng.* Hằng số thời gian là $10^4 \times 10^{-4}$ theo giây, một giây, và sau một hằng số thời gian tụ có khoảng hai phần ba suất điện động, gần \qty{6}{V}.

*Hằng số thời gian.* $RC = (\qty{1.0e4}{Ω})(\qty{1.00e-4}{F}) = \qty{1.000}{s}$.

*Hiệu điện thế.* Theo @eq:fod-rc-solution với $V_0 = 0$, $V(\qty{1}{s}) = \qty{9.0}{V} \times (1 - e^{-1}) = \qty{5.689}{V}$.

*Chín mươi phần trăm.* $1 - e^{-t/RC} = 0{,}90$ tại $t = RC\ln 10 = \qty{2.303}{s}$.

*Dòng điện.* Lúc đầu $V = 0$, nên toàn bộ suất điện động đặt lên điện trở: $I_0 = \qty{9.0}{V}/\qty{1.0e4}{Ω} = \qty{0.90}{mA}$.

*Kiểm tra.* Đặt nghiệm trở lại: $RC\,V' = \mathcal{E}\,e^{-t/RC}$ và $V = \mathcal{E} - \mathcal{E}\,e^{-t/RC}$ cộng lại bằng $\mathcal{E}$. Dòng điện $I = C\,\mathrm{d}V/\mathrm{d}t = (\mathcal{E}/R)\,e^{-t/RC}$ giảm với cùng hằng số thời gian, và tích phân của nó, $C\mathcal{E} = \qty{0.90}{mC}$, là điện tích cuối cùng. Sau $5RC$ hiệu điện thế là \qty{8.939}{V}, bằng 99,3 phần trăm suất điện động.
:::

## Một khóa mở và đóng

Bây giờ để khóa đưa pin ra khỏi vòng rồi đưa trở lại, sao cho nguồn là $\mathcal{E}$ trong một lúc, rồi $0$, rồi lại $\mathcal{E}$ (@fig:fod-rc-switch). Trong mỗi đoạn nguồn không đổi, và @eq:fod-rc-solution đúng với giá trị ở đầu đoạn làm $V_0$. Khi pin ở ngoài, tụ đẩy dòng điện ngược qua điện trở và phóng điện với cùng hằng số thời gian. Hiệu điện thế không có bước nhảy: một bước nhảy của $V$ sẽ cần một bước nhảy của điện tích, và do đó một dòng điện vô hạn qua một điện trở hữu hạn. Dòng điện, $(\mathcal{E} - V)/R$, nhảy tại mỗi lần chuyển khóa.

::: figure fig:fod-rc-switch {fig=f3-12-rc-switch width=0.8 interactive=rc-switch}
Mạch điện của @ex:fod-rc-charge với pin được nối vào vòng từ 0 tới \qty{3}{s} và từ 5 tới \qty{6}{s}, và ở ngoài vòng giữa hai khoảng đó (nét đứt). Hiệu điện thế của tụ đi theo mỗi thay đổi với hằng số thời gian \qty{1.000}{s}: \qty{8.552}{V} tại \qty{3}{s}, \qty{1.157}{V} tại \qty{5}{s} và \qty{6.115}{V} tại \qty{6}{s}. Nó gãy khúc tại mỗi lần chuyển khóa nhưng không nhảy. Trong hình động, người đọc mở và đóng khóa.
:::

## Một nguồn thay đổi

Một nhiệt kế đọc nhiệt độ của chính nó, không phải của nước mà nó nằm trong. Đầu đo của nó tuân theo định luật làm nguội với nước thay cho căn phòng, và hằng số thời gian $\tau$ của nó là vài giây. Nếu nước ấm lên với tốc độ đều $a$ từ $T_0$, số đọc $T$ tuân theo
$$ \frac{\mathrm{d}T}{\mathrm{d}t} + \frac{T}{\tau} = \frac{T_0 + at}{\tau} , $$
một phương trình tuyến tính có nguồn tăng dần. Ở đây $\mu = e^{t/\tau}$, và @eq:fod-linear-solution cần $\int_0^t (T_0 + as)\,e^{s/\tau}\,\mathrm{d}s/\tau$, mà tích phân từng phần, @eq:itg-parts, cho ra. Với $T(0) = T_0$ kết quả là
$$ T(t) = T_0 + at - a\tau\left(1 - e^{-t/\tau}\right) . $$ {#eq:fod-ramp-solution}
Phần ổn định $T_0 + a(t - \tau)$ chạy song song với nước, thấp hơn nước một lượng $a\tau$: đầu đo bây giờ chỉ nhiệt độ mà nước có cách đây một khoảng thời gian $\tau$. Phần quá độ $a\tau\,e^{-t/\tau}$ tắt dần, và sau $\tau\ln 20 = 3{,}0\,\tau$ độ trễ đạt 95 phần trăm của $a\tau$. Với nước ấm lên \qty{0.30}{°C/s} và một đầu đo có $\tau = \qty{6.0}{s}$, số đọc trễ \qty{1.80}{°C}, và tại \qty{30}{s} nó đã thấp hơn \qty{1.788}{°C} (@fig:fod-lag).

::: figure fig:fod-lag {fig=f3-12-lag width=0.8}
Nước ấm lên từ \qty{20}{°C} với \qty{0.30}{°C/s}, và số đọc của một đầu đo có $\tau = \qty{6.0}{s}$ trong nước, @eq:fod-ramp-solution. Số đọc cong ra xa lúc đầu rồi chạy song song với nước, thấp hơn $a\tau = \qty{1.8}{°C}$ hay chậm hơn \qty{6.0}{s}, như hai bậc tại \qty{30}{s} cho thấy.
:::

Độ trễ là một tính chất của đầu đo, không phải của nước. Một nhiệt kế chậm trong một thay đổi nhanh đọc thấp đi $a\tau$, và một trạm thời tiết trong nắng sớm và cảm biến nhiệt độ của một ô tô cũng vậy. Cách chữa là một đầu đo có hằng số thời gian ngắn, hoặc một hiệu chỉnh: cộng $\tau$ nhân với tốc độ đo được vào số đọc.

::: check chk:fod-linear
1. Phương trình nào trong các phương trình sau là tuyến tính: $\mathrm{d}y/\mathrm{d}t = ty + \sin t$, $\mathrm{d}y/\mathrm{d}t = y^2$, $\mathrm{d}y/\mathrm{d}t + y/t = 1$?
2. Tìm thừa số tích phân của $\mathrm{d}y/\mathrm{d}t + 2y = 4$, và nghiệm có $y(0) = 0$.
3. Tìm hằng số thời gian của một tụ điện \qty{47}{\micro F} tích điện qua \qty{22}{kΩ}.
4. Vì sao dòng điện trong một mạch RC có thể nhảy khi một khóa đóng, trong khi hiệu điện thế của tụ thì không?
:::
