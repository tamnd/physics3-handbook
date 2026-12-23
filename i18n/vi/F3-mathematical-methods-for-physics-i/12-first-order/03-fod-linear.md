---
title: Phương trình tuyến tính
source: content/F3-mathematical-methods-for-physics-i/12-first-order/03-fod-linear.md
source_hash: "bdfad6fc"
translator: agent
reviewed_by: ""
---

Bấm nút đèn flash của máy ảnh rồi chờ đèn báo sẵn sàng. Trong lúc đó một viên pin đang tích điện cho một tụ. Nhúng một nhiệt kế lạnh vào bồn nước ấm, bạn cũng phải chờ. Trong cả hai trường hợp, một thứ từ bên ngoài, viên pin hay bồn nước, kéo một đại lượng về phía nó. Trong phương trình, sức kéo này là một *nguồn*, một số hạng có thể thay đổi theo thời gian. Nếu ẩn và đạo hàm của nó chỉ xuất hiện với lũy thừa một, thì một mẹo giải được tất cả các phương trình ấy. Trong phần này bạn tìm ra mẹo đó, rồi dùng nó cho một mạch điện và một nhiệt kế.

## Mạch RC

Một pin có suất điện động $\mathcal{E}$, một khóa, một điện trở $R$ và một tụ điện $C$ tạo thành một vòng (@fig:fod-rc-charge a). Đóng khóa, một dòng điện $I = \mathrm{d}Q/\mathrm{d}t$ mang điện tích $Q$ tới tụ. Các hiệu điện thế quanh vòng cộng lại bằng suất điện động: $RI + Q/C = \mathcal{E}$. Viết theo hiệu điện thế $V = Q/C$ của tụ, ta được
$$ RC\,\frac{\mathrm{d}V}{\mathrm{d}t} + V = \mathcal{E} . $$ {#eq:fod-rc}
Tích $RC$ là một thời gian, vì một ôm là một vôn trên một ampe và một fara là một culông trên một vôn. Dòng điện lớn nhất lúc đầu, $\mathcal{E}/R$, khi tụ chưa tích điện. Nó tắt dần khi $V$ tới gần $\mathcal{E}$.

## Thừa số tích phân

Phương trình @eq:fod-rc có dạng
$$ \frac{\mathrm{d}y}{\mathrm{d}t} + p(t)\,y = q(t) , $$ {#eq:fod-linear}
phương trình cấp một *tuyến tính* tổng quát: $y$ và $y'$ xuất hiện với lũy thừa một, và các hệ số $p$ và $q$ có thể phụ thuộc vào $t$. Vế trái gần như là đạo hàm của một tích. Nhân phương trình với *thừa số tích phân* $\mu(t) = e^{\int p\,\mathrm{d}t}$, có $\mu' = p\mu$. Vế trái trở thành $\mu y' + \mu' y = (\mu y)'$, nên $(\mu y)' = \mu q$, và lấy tích phân từ $t_0$ tới $t$, ta được
$$ y(t) = \frac{1}{\mu(t)} \left( \mu(t_0)\,y(t_0) + \int_{t_0}^{t} \mu(s)\,q(s)\,\mathrm{d}s \right) . $$ {#eq:fod-linear-solution}
Điều kiện là $p$ và $q$ liên tục trên khoảng đang xét. Khi đó @eq:fod-linear-solution là nghiệm duy nhất, và nó tồn tại trên cả khoảng, không chỉ gần $t_0$.

Nghiệm có hai phần. Với $q = 0$ phương trình là *thuần nhất*, và các nghiệm của nó là các bội của $1/\mu$. Tích phân của $q$ thêm vào một nghiệm của phương trình đầy đủ. Lấy hai nghiệm bất kì của @eq:fod-linear: hiệu của chúng là nghiệm của phương trình thuần nhất. Vậy mỗi nghiệm là một nghiệm riêng cộng với một nghiệm của phương trình thuần nhất. Chương 13 cũng chia nghiệm như vậy cho phương trình cấp hai.

Với mạch điện, $p = 1/(RC)$ và $q = \mathcal{E}/(RC)$, nên $\mu = e^{t/RC}$, và với $V(0) = V_0$:
$$ V(t) = \mathcal{E} + (V_0 - \mathcal{E})\,e^{-t/RC} . $$ {#eq:fod-rc-solution}
Hằng số $\mathcal{E}$ là *trạng thái ổn định* mà nguồn duy trì, và $(V_0 - \mathcal{E})\,e^{-t/RC}$ là *phần quá độ*, tắt dần với hằng số thời gian $RC$. Với một nguồn không đổi, phương trình cũng tách biến được: đó là định luật làm nguội với $\mathcal{E}$ thay cho nhiệt độ phòng. Khi nguồn thay đổi, thừa số tích phân mới thật có ích.

::: figure fig:fod-rc-charge {fig=f3-12-rc-charge width=1}
(a) Một pin có suất điện động $\mathcal{E} = \qty{9.0}{V}$, một khóa $S$, một điện trở \qty{10}{kΩ} và một tụ điện \qty{100}{\micro F} trong một vòng. (b) Hiệu điện thế của tụ sau khi khóa đóng, $V = \mathcal{E}(1 - e^{-t/RC})$ với $RC = \qty{1.000}{s}$, tăng về phía $\mathcal{E}$ (nét đứt). Tiếp tuyến lúc đầu (nét đứt) tới $\mathcal{E}$ tại $t = RC$, khi đường cong mới ở $0{,}632\,\mathcal{E}$ (chấm).
:::

::: example ex:fod-rc-charge (Tích điện cho một tụ)
Một tụ điện \qty{100}{\micro F}, lúc đầu chưa tích điện, tích điện qua \qty{10}{kΩ} từ một pin \qty{9.0}{V} (@fig:fod-rc-charge). Tìm hằng số thời gian, hiệu điện thế sau một giây, thời gian để tới 90 phần trăm suất điện động, và dòng điện lúc đầu.

*Ước lượng.* Hằng số thời gian tính bằng giây là $10^4 \times 10^{-4}$, tức một giây. Sau một hằng số thời gian, hiệu điện thế của tụ bằng khoảng hai phần ba suất điện động, gần \qty{6}{V}.

*Hằng số thời gian.* $RC = (\qty{1.0e4}{Ω})(\qty{1.00e-4}{F}) = \qty{1.000}{s}$.

*Hiệu điện thế.* Theo @eq:fod-rc-solution với $V_0 = 0$, $V(\qty{1}{s}) = \qty{9.0}{V} \times (1 - e^{-1}) = \qty{5.689}{V}$.

*Chín mươi phần trăm.* $1 - e^{-t/RC} = 0{,}90$ tại $t = RC\ln 10 = \qty{2.303}{s}$.

*Dòng điện.* Lúc đầu $V = 0$, nên toàn bộ suất điện động đặt lên điện trở: $I_0 = \qty{9.0}{V}/\qty{1.0e4}{Ω} = \qty{0.90}{mA}$.

*Kiểm tra.* Thay nghiệm trở lại: $RC\,V' = \mathcal{E}\,e^{-t/RC}$ và $V = \mathcal{E} - \mathcal{E}\,e^{-t/RC}$ cộng lại bằng $\mathcal{E}$. Dòng điện $I = C\,\mathrm{d}V/\mathrm{d}t = (\mathcal{E}/R)\,e^{-t/RC}$ giảm với cùng hằng số thời gian, và tích phân của nó, $C\mathcal{E} = \qty{0.90}{mC}$, là điện tích cuối cùng. Sau $5RC$ hiệu điện thế là \qty{8.939}{V}, bằng 99,3 phần trăm suất điện động.
:::

## Một khóa mở và đóng

Bây giờ dùng khóa đưa pin ra khỏi vòng rồi nối trở lại. Nguồn là $\mathcal{E}$ trong một lúc, rồi $0$, rồi lại $\mathcal{E}$ (@fig:fod-rc-switch). Trong mỗi đoạn nó không đổi, nên @eq:fod-rc-solution đúng, với $V_0$ là hiệu điện thế ở đầu đoạn. Khi pin ở ngoài, tụ đẩy một dòng điện ngược lại qua điện trở và phóng điện với cùng hằng số thời gian. Hiệu điện thế không nhảy bậc. Muốn $V$ nhảy bậc, điện tích phải nhảy bậc, và cần một dòng điện vô hạn, mà điện trở không cho phép. Còn dòng điện, $(\mathcal{E} - V)/R$, thì nhảy bậc mỗi lần chuyển khóa.

::: figure fig:fod-rc-switch {fig=f3-12-rc-switch width=0.8 interactive=rc-switch}
Mạch điện của @ex:fod-rc-charge với pin được nối vào vòng từ 0 tới \qty{3}{s} và từ 5 tới \qty{6}{s}, và ở ngoài vòng giữa hai khoảng đó (nét đứt). Hiệu điện thế của tụ đáp lại mỗi thay đổi với hằng số thời gian \qty{1.000}{s}: \qty{8.552}{V} tại \qty{3}{s}, \qty{1.157}{V} tại \qty{5}{s} và \qty{6.115}{V} tại \qty{6}{s}. Nó gãy khúc tại mỗi lần chuyển khóa nhưng không nhảy bậc.
:::

## Một nguồn thay đổi

Nhiệt kế chỉ nhiệt độ của chính nó, không phải của nước xung quanh. Đầu đo tuân theo định luật làm nguội, với nước thay cho căn phòng. Hằng số thời gian $\tau$ của một đầu đo như vậy là vài giây. Nếu nước ấm lên với tốc độ đều $a$ từ $T_0$, số đọc $T$ tuân theo
$$ \frac{\mathrm{d}T}{\mathrm{d}t} + \frac{T}{\tau} = \frac{T_0 + at}{\tau} , $$
một phương trình tuyến tính có nguồn tăng dần. Ở đây $\mu = e^{t/\tau}$, và @eq:fod-linear-solution cần $\int_0^t (T_0 + as)\,e^{s/\tau}\,\mathrm{d}s/\tau$, tính được bằng tích phân từng phần, @eq:itg-parts. Với $T(0) = T_0$ kết quả là
$$ T(t) = T_0 + at - a\tau\left(1 - e^{-t/\tau}\right) . $$ {#eq:fod-ramp-solution}
Phần ổn định $T_0 + a(t - \tau)$ chạy song song với nhiệt độ nước, thấp hơn một lượng $a\tau$. Bây giờ đầu đo mới chỉ nhiệt độ mà nước đã có cách đây một khoảng thời gian $\tau$. Phần quá độ $a\tau\,e^{-t/\tau}$ tắt dần, và sau $\tau\ln 20 = 3{,}0\,\tau$ độ trễ đạt 95 phần trăm của $a\tau$. Giả sử nước ấm lên với tốc độ \qty{0.30}{°C/s} và đầu đo có $\tau = \qty{6.0}{s}$. Về lâu dài số đọc thấp hơn \qty{1.80}{°C}, và tại \qty{30}{s} nó đã thấp hơn \qty{1.788}{°C} (@fig:fod-lag).

::: figure fig:fod-lag {fig=f3-12-lag width=0.8}
Nước ấm lên từ \qty{20}{°C} với \qty{0.30}{°C/s}, và số đọc của một đầu đo có $\tau = \qty{6.0}{s}$ trong nước, @eq:fod-ramp-solution. Lúc đầu số đọc tách dần khỏi nhiệt độ nước, rồi chạy song song với nó, thấp hơn $a\tau = \qty{1.8}{°C}$ hay chậm hơn \qty{6.0}{s}, như hai bậc tại \qty{30}{s} cho thấy.
:::

Độ trễ là tính chất của đầu đo, không phải của nước. Một nhiệt kế chậm chỉ thấp hơn $a\tau$ khi nhiệt độ tăng đều, và chỉ cao hơn cũng chừng ấy khi nhiệt độ giảm đều. Một trạm thời tiết trong nắng sớm hay cảm biến nhiệt độ của ô tô đều bị như vậy. Muốn tránh, bạn dùng một đầu đo có hằng số thời gian ngắn, hoặc hiệu chỉnh: cộng vào số đọc tích của $\tau$ và tốc độ thay đổi đo được.

::: check chk:fod-linear
1. Phương trình nào trong các phương trình sau là tuyến tính: $\mathrm{d}y/\mathrm{d}t = ty + \sin t$, $\mathrm{d}y/\mathrm{d}t = y^2$, $\mathrm{d}y/\mathrm{d}t + y/t = 1$?
2. Tìm thừa số tích phân của $\mathrm{d}y/\mathrm{d}t + 2y = 4$, và nghiệm có $y(0) = 0$.
3. Tìm hằng số thời gian của một tụ điện \qty{47}{\micro F} tích điện qua \qty{22}{kΩ}.
4. Vì sao khi đóng khóa, dòng điện trong mạch RC có thể nhảy bậc, còn hiệu điện thế của tụ thì không?
:::
