---
title: Vị trí cân bằng bền và không bền
source: content/M3-analytical-mechanics/06-small-oscillations/06-sml-stability.md
source_hash: "6298f1f9"
translator: agent:m1ch12
reviewed_by: ""
---

Cho tới đây, mọi vị trí cân bằng trong chương này đều là cực tiểu của $U$. Hạt cườm trên một vòng quay thì không dễ chịu như vậy. Khi tốc độ quay vượt quá $\Omega_\mathrm{c} = \sqrt{g/R}$, nó vẫn có thể nằm yên ở đáy vòng, nơi thế năng hiệu dụng có một chỗ gồ lên. Chương 1 đã thấy rằng khi đó nó chạy ra xa (@sec:cns-dalembert). Hàm Lagrange bậc hai vẫn đúng gần một vị trí cân bằng như vậy, và nó cho biết hạt cườm rời đi nhanh tới đâu. Mục này đọc tính bền từ dấu của các giá trị $\omega^2$ và theo dõi hạt cườm khi nó rời đi. Sau đó mục này xét chỗ rẽ nhánh, nơi đáy vòng đổi bản chất.

## Dấu của bình phương tần số

@der:sml-real-frequencies đã chỉ ra rằng $\omega^2$ là số thực với mọi $\mathsf{K}$ đối xứng. Dấu của nó đi theo $\mathsf{K}$. Nếu $U$ giảm dọc theo một dạng nào đó, thương @eq:sml-quotient nhỏ hơn không với dạng đó. Theo @sec:sml-modes, $\omega^2$ thấp nhất không lớn hơn thương đó, nên nó cũng nhỏ hơn không. Viết nó thành $\omega^2 = -\gamma^2$ với $\gamma > 0$. Hàm cosin không còn là nghiệm của phương trình của mode đó, $\ddot\zeta = \gamma^2\zeta$, nhưng hai hàm mũ thì là nghiệm:

$$ \boldsymbol\eta(t) = \mathbf{a}\left(C\,\mathrm{e}^{\gamma t} + D\,\mathrm{e}^{-\gamma t}\right) . $$ {#eq:sml-runaway}

Hầu như mọi trạng thái ban đầu đều có $C \neq 0$. Khi đó độ lệch tăng lên e lần sau mỗi khoảng thời gian $1/\gamma$, cho tới khi nó quá lớn đối với hàm Lagrange bậc hai. Vậy nếu mọi $\omega^2$ đều lớn hơn không, tức là $\mathsf{K}$ xác định dương, thì vị trí cân bằng là một [[stable-equilibrium|vị trí cân bằng bền]]. Chỉ cần một giá trị nhỏ hơn không là vị trí cân bằng không bền. Một giá trị bằng không thì phải để các số hạng bậc cao hơn quyết định.

Số giá trị nhỏ hơn không đếm số hướng mà theo đó hệ có thể rơi khỏi vị trí cân bằng. Con số này như nhau trong mọi hệ tọa độ, vì $U$ giảm dọc theo cùng những chuyển động đó, dù mô tả chúng thế nào. Đáy vòng không có giá trị âm nào khi tốc độ quay dưới $\Omega_\mathrm{c}$, và có một giá trị âm khi tốc độ quay trên $\Omega_\mathrm{c}$. Đỉnh vòng có một giá trị âm ở mọi tốc độ quay, với $\omega^2 = -(\Omega_\mathrm{c}^2 + \Omega^2)$ theo @eq:lag-hoop-omega. Một giá trị đúng bằng không nằm trên ranh giới giữa hai trường hợp.

## Hạt cườm rời đáy vòng

Tại đáy vòng, @eq:lag-hoop-omega cho $\omega^2 = \Omega_\mathrm{c}^2 - \Omega^2$. Trên $\Omega_\mathrm{c}$, giá trị này nhỏ hơn không, với tốc độ tăng $\gamma = \sqrt{\Omega^2 - \Omega_\mathrm{c}^2}$.

::: example ex:sml-hoop-runaway (Vòng quay nhanh gấp rưỡi tốc độ ở chỗ rẽ nhánh)
*Bài toán.* Vòng của @lab:noe-turning-hoop có $R = \qty{0.12}{m}$. Nó quay với $\Omega = 1{,}5\,\Omega_\mathrm{c}$, với $g = \qty{9.81}{m/s^2}$. Một hạt cườm được giữ đứng yên trên vòng, cách đáy \qty{1.0}{mm} dọc theo dây, rồi được thả ra. Nó rời đáy nhanh tới đâu? Thay vào đó nó có thể dao động ở đâu, và nhanh tới đâu?

*Lời giải.* $\Omega_\mathrm{c} = \sqrt{g/R} = \qty{9.04}{rad/s}$ và $\Omega = \qty{13.56}{rad/s}$. Tại đáy, $\gamma^2 = \Omega^2 - \Omega_\mathrm{c}^2 = 1{,}25\,\Omega_\mathrm{c}^2$, nên $\gamma = 1{,}118\,\Omega_\mathrm{c} = \qty{10.11}{rad/s}$. Độ lệch tăng lên e lần sau mỗi \qty{0.099}{s}. Hạt cườm bắt đầu tại $\theta_0 = \qty{1.0}{mm}/\qty{120}{mm} = \qty{0.0083}{rad}$ với vận tốc bằng không, nên $C = D = \theta_0/2$ và
$$ \theta = \theta_0\cosh\gamma t . $$
Nó đạt \qty{0.1}{rad} khi $\cosh\gamma t = 12$, tại $t = \qty{0.314}{s}$, và đạt \qty{0.2}{rad} khi $\cosh\gamma t = 24$, tại $t = \qty{0.383}{s}$.

Các vị trí cân bằng nghiêng nằm tại $\cos\theta_\mathrm{b} = (\Omega_\mathrm{c}/\Omega)^2 = 0{,}444$, nên $\theta_\mathrm{b} = 63{,}6^\circ$. Tại đó @eq:lag-hoop-omega cho $\omega = \Omega\sin\theta_\mathrm{b} = (\qty{13.56}{rad/s})(0{,}896) = \qty{12.15}{rad/s}$, với chu kì \qty{0.517}{s}. Trên một vòng đứng yên, hạt cườm sẽ dao động với chu kì $2\pi/\Omega_\mathrm{c} = \qty{0.695}{s}$.

*Kiểm tra.* Lời giải số của phương trình chuyển động đầy đủ cho \qty{0.199}{rad} tại \qty{0.383}{s}, sai khác với hàm cosh chưa tới 1 phần trăm. Hai tốc độ thỏa mãn $\omega^2 = \gamma^2(1 + \Omega_\mathrm{c}^2/\Omega^2)$, vì $\Omega^2\sin^2\theta_\mathrm{b} = \Omega^2 - \Omega_\mathrm{c}^4/\Omega^2$. Ở đây $1{,}25 \times 1{,}444 = 1{,}806$, và $\sqrt{1{,}806}\,\Omega_\mathrm{c} = \qty{12.15}{rad/s}$.
:::

::: figure fig:sml-runaway {fig=m3-06-runaway width=1}
Hạt cườm của @ex:sml-hoop-runaway, được thả cách đáy \qty{1.0}{mm} trên một vòng bán kính \qty{0.12}{m} quay với tốc độ $1{,}5\,\Omega_\mathrm{c}$. (a) \qty{0.55}{s} đầu tiên. Hàm cosh của hàm Lagrange bậc hai (nét đứt) và chuyển động đầy đủ khớp nhau trong phạm vi 1 phần trăm, cho tới khoảng \qty{0.25}{rad}. Sau đó chuyển động đầy đủ tụt lại phía sau. (b) Chuyển động đầy đủ trong \qty{3}{s}. Không có ma sát, hạt cườm vượt qua vị trí cân bằng nghiêng ở $63{,}6^\circ$ (nét đứt) tới $96^\circ$, và trở về chỗ xuất phát sau mỗi \qty{1.38}{s}.
:::

@fig:sml-runaway (b) cho thấy điều xảy ra tiếp theo. Không có ma sát, hạt cườm không dừng ở vị trí cân bằng nghiêng. Nó giữ nguyên hàm năng lượng của @sec:noe-energy, với giá trị nó đã có ở đáy. Vì vậy nó lắc ra tới $96^\circ$ rồi quay về chỗ xuất phát, cách đáy \qty{1.0}{mm}. Hàm Lagrange bậc hai quanh đáy chỉ mô tả \qty{0.4}{s} đầu tiên. Hàm Lagrange bậc hai quanh vị trí cân bằng nghiêng chỉ mô tả các dao động nhỏ quanh đó. Ma sát sẽ lấy đi dao động lớn và để hạt cườm lại trong chỗ trũng, nơi nó dao động với tần số góc \qty{12.15}{rad/s} trong lúc lắng xuống.

## Qua chỗ rẽ nhánh

Gần $\Omega_\mathrm{c}$, đáy và các vị trí cân bằng nghiêng đều nông, và tần số của chúng tiến về không. Cách chúng tiến về không là như nhau với mọi chỗ rẽ nhánh có đối xứng gương, và các số hạng bậc bốn quyết định điều đó.

::: derivation der:sml-fork (Các tần số gần chỗ rẽ nhánh)
Khai triển @eq:lag-hoop-ueff tới bậc bốn theo $\theta$, với $\cos\theta \approx 1 - \theta^2/2 + \theta^4/24$ và $\sin^2\theta \approx \theta^2 - \theta^4/3$:
$$ U_\mathrm{eff} \approx -mgR + \tfrac12 u_2\theta^2 + \tfrac14 u_4\theta^4 , \qquad u_2 = mR^2(\Omega_\mathrm{c}^2 - \Omega^2) , \quad u_4 = \tfrac16 mR^2(4\Omega^2 - \Omega_\mathrm{c}^2) . $$
Gần chỗ rẽ nhánh, $u_4 \approx \tfrac12 mR^2\Omega_\mathrm{c}^2$, lớn hơn không. Độ cong tại đáy là $u_2$. Khi $u_2 < 0$, các vị trí cân bằng mới xuất hiện tại nơi $u_2 + u_4\theta^2 = 0$, và độ cong tại đó là $u_2 + 3u_4\theta^2 = -2u_2$. Chia cho $mR^2$:
$$ \omega^2_\text{bottom} = \Omega_\mathrm{c}^2 - \Omega^2 , \qquad \omega^2_\text{tilted} \approx 2\,(\Omega^2 - \Omega_\mathrm{c}^2) . $$ {#eq:sml-fork}
:::

Các vị trí cân bằng mới dao động với $\omega^2$ gấp đôi lượng mà đáy mất đi. Chỉ có $u_2$ và $u_4$ tham gia, nên hệ số 2 đúng với mọi thế năng như nhau tại $\theta$ và $-\theta$, với $u_4 > 0$. @fig:sml-fork (a) cho thấy điều đó: đường cong của các vị trí cân bằng nghiêng rời $\Omega_\mathrm{c}$ dốc gấp đôi đường cong của đáy. Đường cong chính xác của các vị trí cân bằng nghiêng là $\Omega^2 - \Omega_\mathrm{c}^4/\Omega^2$, và hệ số 2 chỉ đúng ở sát chỗ rẽ nhánh.

::: figure fig:sml-fork {fig=m3-06-fork width=1}
Chỗ rẽ nhánh của vòng quay. (a) Giá trị $\omega^2$ của mỗi vị trí cân bằng, theo đơn vị $\Omega_\mathrm{c}^2$, theo tốc độ quay. Nét liền là bền, nét đứt là không bền. Đường của đáy đi xuống qua không tại $\Omega_\mathrm{c}$, đường của các vị trí cân bằng nghiêng đi lên từ đó dốc gấp đôi, còn đỉnh luôn không bền. Các chấm đánh dấu @ex:sml-hoop-runaway. (b) Chu kì dao động tại $\Omega = \Omega_\mathrm{c}$ trên một vòng bán kính \qty{0.12}{m}, theo biên độ. Chu kì giảm tỉ lệ nghịch với biên độ, và lớn hơn nhiều so với \qty{0.695}{s} của vòng đứng yên.
:::

Tại chính $\Omega_\mathrm{c}$, $u_2 = 0$, và gần đáy thế năng là $U_\mathrm{eff} - U_\mathrm{eff}(0) \approx \tfrac18 mR^2\Omega_\mathrm{c}^2\theta^4$. Hoàn toàn không có dao động nhỏ, vì không có số hạng bậc hai. Hạt cườm vẫn dao động, nhưng chu kì phụ thuộc vào biên độ $A$ của nó. Từ năng lượng ta có $\dot\theta = \tfrac12\Omega_\mathrm{c}\sqrt{A^4 - \theta^4}$, và một dao động trọn vẹn gồm bốn phần tư mất thời gian

$$ T = \frac{8}{A\,\Omega_\mathrm{c}}\int_0^1\frac{\mathrm{d}u}{\sqrt{1 - u^4}} = \frac{10.49}{A\,\Omega_\mathrm{c}} . $$ {#eq:sml-quartic}

Với vòng bán kính \qty{0.12}{m} và $A = \qty{0.20}{rad}$, công thức này cho $T = \qty{5.80}{s}$, gấp tám lần chu kì của vòng đứng yên, còn lời giải đầy đủ cho \qty{5.82}{s}. Giảm biên độ đi một nửa thì chu kì tăng gấp đôi, như @fig:sml-fork (b) cho thấy. Gần chỗ rẽ nhánh, hạt cườm lắng xuống chậm và phản ứng chậm. Đó là lí do thí nghiệm của Chương 4 đã cảnh báo rằng chỗ rẽ nhánh là phần khó quan sát nhất.

## Vị trí cân bằng giữ được nhờ rung lắc

Đỉnh của một con lắc có điểm treo cố định có $\omega^2 = -g/l$. Tuy vậy, nếu rung điểm treo lên xuống đủ nhanh, quả nặng có thể đứng thẳng. Cho điểm treo chuyển động theo $a\cos\omega_\mathrm{d}t$, với biên độ $a$ nhỏ và tần số góc $\omega_\mathrm{d}$ cao. Lấy trung bình theo sự rung nhanh, quả nặng chịu thêm một thế năng tăng theo bình phương của $a\omega_\mathrm{d}$, tức tốc độ lớn nhất của điểm treo. Với quả nặng trên một thanh nhẹ dài $l$, đỉnh trở thành bền nếu [@landau1976, §30]

$$ a^2\omega_\mathrm{d}^2 > 2gl . $$

Với $l = \qty{0.20}{m}$ và $a = \qty{1.0}{cm}$, điều này đòi hỏi $\omega_\mathrm{d} > \qty{198}{rad/s}$, tức rung với tần số \qty{31.5}{Hz}. Thiết bị này thường được gọi là con lắc Kapitza. Phương pháp của chương này không tìm được vị trí cân bằng đó. Hàm Lagrange của con lắc bị rung phụ thuộc vào thời gian, nên nó không có $\mathsf{K}$ cố định. Phép lấy trung bình theo chuyển động nhanh là một công cụ khác.

::: check chk:sml-stability
1. Tại một vị trí cân bằng, $\mathsf{M}$ là ma trận đơn vị và $\mathsf{K}$ có các hàng $(2, 0)$ và $(0, -3)$, theo đơn vị $\mathrm{s^{-2}}$. Vị trí cân bằng có bền không? Dạng nào tăng lên, và với tốc độ nào?
2. Tại $\Omega = 2\,\Omega_\mathrm{c}$, tìm tốc độ tăng tại đáy vòng và tần số tại các vị trí cân bằng nghiêng, cả hai theo đơn vị $\Omega_\mathrm{c}$.
3. Vì sao hạt cườm của @ex:sml-hoop-runaway không dừng lại ở $63{,}6^\circ$?
4. Vì sao giá trị $\omega^2 = 0$ tại một vị trí cân bằng không quyết định được vị trí cân bằng đó có bền hay không?
:::
