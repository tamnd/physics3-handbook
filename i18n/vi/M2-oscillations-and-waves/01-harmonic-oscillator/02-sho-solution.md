---
title: Biên độ, tần số và pha
source: content/M2-oscillations-and-waves/01-harmonic-oscillator/02-sho-solution.md
source_hash: "ea6b2a1d"
translator: agent:m1ch10
reviewed_by: ""
---

Muốn mô tả chiếc điện thoại nhún trên lò xo, bạn phải nói ba điều: nó đi xa đến đâu, nó lặp lại nhanh thế nào, và nó ở đâu khi bạn bắt đầu bấm giờ. Hàm côsin là nghiệm của @eq:sho chứa ba con số, mỗi con số cho một điều. Mục này đặt tên cho chúng, tìm chúng từ điều kiện ban đầu của chuyển động, và chứng minh rằng không có nghiệm nào khác. Sau đó mục này vẽ nghiệm trong hai hình mà phần còn lại của tập sách dùng: đường tròn tham chiếu và [mặt phẳng pha]{.idx}.

## Ba con số

Viết nghiệm của M1 với tần số góc riêng:
$$ x(t) = A\cos(\omega_0 t - \varphi) . $$ {#eq:sho-solution}
**Biên độ** $A$ là độ dịch chuyển lớn nhất. Ta luôn lấy $A \ge 0$, nên vật chuyển động giữa $x = -A$ và $x = +A$. Đối số $\omega_0 t - \varphi$ của hàm côsin là [pha]{.idx} của chuyển động. Pha tăng thêm $2\pi$ trong mỗi chu kì, nên chuyển động lặp lại sau $T = 2\pi/\omega_0$. Tốc độ tăng $\omega_0$ của pha là **tần số góc**, tính bằng radian trên giây. Nó bằng $2\pi$ lần tần số $f = 1/T$:
$$ \omega_0 = 2\pi f = \frac{2\pi}{T} . $$
**Pha ban đầu** $\varphi$ cho biết chuyển động đang ở đâu trong chu trình của nó tại $t = 0$. Hàm côsin có giá trị lớn nhất khi đối số của nó bằng không, nên vật đến $x = +A$ tại $t = \varphi/\omega_0$, và lại đến đó một chu kì sau. @fig:sho-reading-a-curve cho thấy cách đọc ba con số này từ một đồ thị.

::: figure fig:sho-reading-a-curve {fig=m2-01-reading-a-curve width=0.9}
Cách đọc ba con số từ đồ thị của $x(t)$. Biên độ là độ cao của một đỉnh so với đường giữa. Chu kì là thời gian từ một đỉnh đến đỉnh tiếp theo. Pha ban đầu bằng $\omega_0$ nhân với thời gian từ $t = 0$ đến đỉnh đầu tiên.
:::

Pha ban đầu không phải là một góc trong không gian. Một vật trên một lò xo chuyển động trên một đường thẳng, và không có gì trong nó quay. Pha ban đầu là một thời gian, đo bằng đơn vị là chu kì chia cho $2\pi$. @fig:sho-phase-family cho thấy bốn chuyển động có cùng $A$ và $\omega_0$ và bốn giá trị của $\varphi$. Mỗi đường cong là đường cong thứ nhất dời sang phải một đoạn $\varphi/\omega_0$. Vì $\varphi$ và $\varphi + 2\pi$ cho cùng một chuyển động, ta có thể lấy $\varphi$ giữa $0$ và $2\pi$, hoặc giữa $-\pi$ và $\pi$.

::: figure fig:sho-phase-family {fig=m2-01-phase-family width=0.9}
Bốn chuyển động có cùng biên độ và chu kì và các pha ban đầu $0$, $\pi/2$, $\pi$ và $3\pi/2$. Mỗi đường cong là đường cong thứ nhất dời sang phải thêm một phần tư chu kì so với đường cong trước nó.
:::

## Dạng thứ hai và điều kiện ban đầu

Công thức $\cos(a - b) = \cos a\cos b + \sin a\sin b$ biến @eq:sho-solution thành một tổng:
$$ x(t) = C\cos\omega_0 t + S\sin\omega_0 t , \qquad C = A\cos\varphi , \quad S = A\sin\varphi . $$ {#eq:sho-cs}
Hai dạng này mô tả cùng một họ chuyển động. Để đi ngược từ $C$ và $S$ về $A$ và $\varphi$, hãy dùng $A = \sqrt{C^2 + S^2}$, và lấy $\varphi$ là góc có $\cos\varphi = C/A$ và $\sin\varphi = S/A$. Quy tắc $\tan\varphi = S/C$ không đủ: nó cho cùng một giá trị với $\varphi$ và với $\varphi + \pi$. Hãy xem dấu của $C$ và $S$ để chọn góc đúng.

Khi đã biết điều kiện ban đầu của chuyển động, dạng thứ hai dễ dùng hơn. Giả sử vật ở $x_0$ với vận tốc $v_0$ tại $t = 0$. Tại $t = 0$, @eq:sho-cs cho $x(0) = C$, và đạo hàm của nó $\dot{x} = -\omega_0 C\sin\omega_0 t + \omega_0 S\cos\omega_0 t$ cho $\dot{x}(0) = \omega_0 S$. Vậy $C = x_0$ và $S = v_0/\omega_0$, và
$$ A = \sqrt{x_0^2 + \left(\frac{v_0}{\omega_0}\right)^2} , \qquad \cos\varphi = \frac{x_0}{A} , \quad \sin\varphi = \frac{v_0}{\omega_0 A} . $$ {#eq:sho-initial}

::: example ex:sho-pull-push (Một cú kéo và một cú đẩy)
Khối của @fig:mass-on-spring, với $m = \qty{0.50}{kg}$ và $k = \qty{20}{N/m}$, được kéo đến $x_0 = \qty{3.0}{cm}$. Tại $t = 0$ nó nhận một cú đẩy ra xa bức tường, sao cho $v_0 = \qty{0.20}{m/s}$. Tìm biên độ, pha ban đầu, và thời điểm khối đến độ dịch chuyển lớn nhất lần đầu tiên.

*Lời giải.* Tần số góc riêng là $\omega_0 = \sqrt{(\qty{20}{N/m})/(\qty{0.50}{kg})} = \qty{6.32}{rad/s}$. Khi đó $S = v_0/\omega_0 = \qty{3.16}{cm}$, và theo @eq:sho-initial
$$ A = \sqrt{(\qty{3.0}{cm})^2 + (\qty{3.16}{cm})^2} = \qty{4.36}{cm} . $$
Cả $C$ và $S$ đều dương, nên $\varphi$ nằm giữa $0$ và $\pi/2$: $\cos\varphi = 3{,}0/4{,}36$ cho $\varphi = \qty{0.812}{rad}$, tức $46{,}5^\circ$. Khối đến $x = A$ tại $t = \varphi/\omega_0 = \qty{0.128}{s}$. @fig:sho-start-data cho thấy chuyển động.

*Kiểm tra.* Năng lượng ban đầu là $\tfrac12 kx_0^2 + \tfrac12 mv_0^2 = \qty{0.0090}{J} + \qty{0.0100}{J} = \qty{0.0190}{J}$. Tại điểm quay lui toàn bộ năng lượng nằm trong lò xo: $\tfrac12 kA^2 = \tfrac12(\qty{20}{N/m})(\qty{0.0436}{m})^2 = \qty{0.0190}{J}$. Cú đẩy ra ngoài đưa khối đi quá điểm xuất phát, nên $A > x_0$, đúng như ta mong đợi.
:::

::: figure fig:sho-start-data {fig=m2-01-start-data width=0.9}
Chuyển động của ví dụ. Dấu chấm là lúc bắt đầu, và đoạn thẳng ngắn qua nó có hệ số góc $v_0$. Đường cong nét đứt là chuyển động bắt đầu từ cùng vị trí mà không có cú đẩy, với $A = x_0$.
:::

## Một điều kiện ban đầu, một chuyển động

M1 đã chỉ ra rằng @eq:sho-solution là một nghiệm. M1 không chỉ ra rằng mọi nghiệm đều có dạng này; hộp Lean của @der:oscillator-solution để lại bước đó cho tập sách này. Ta còn thiếu một chứng minh rằng điều kiện ban đầu xác định chuyển động.

::: derivation der:sho-uniqueness (Một lúc bắt đầu cho một chuyển động)
Giả sử $x_1(t)$ và $x_2(t)$ đều là nghiệm của $m\ddot{x} = -kx$, với $x_1(0) = x_2(0)$ và $\dot{x}_1(0) = \dot{x}_2(0)$. Hiệu của chúng $d = x_1 - x_2$ là nghiệm của cùng phương trình, vì phương trình là tuyến tính: $m\ddot{d} = m\ddot{x}_1 - m\ddot{x}_2 = -kx_1 + kx_2 = -kd$. Tại $t = 0$, $d = 0$ và $\dot{d} = 0$. Bây giờ hãy lập năng lượng của hiệu,
$$ E_d(t) = \tfrac12 m\dot{d}^2 + \tfrac12 k d^2 . $$
Đạo hàm của nó là $\dot{E}_d = m\dot{d}\ddot{d} + kd\dot{d} = \dot{d}\,(m\ddot{d} + kd) = 0$ tại mọi thời điểm. Một hàm có đạo hàm bằng không tại mọi thời điểm là một hằng số, theo [định lí giá trị trung bình]{.idx}. Vậy $E_d(t) = E_d(0) = 0$ với mọi $t$. Nhưng $E_d$ là tổng của hai số hạng không bao giờ âm, và tổng bằng không chỉ khi cả hai bằng không. Vậy $d(t) = 0$ với mọi $t$, và $x_1 = x_2$.
:::

::: lean der:sho-uniqueness
Lean kiểm tra phép suy ra này cho hai chuyển động trên một đường thẳng, với khối lượng $m > 0$ và độ cứng $k > 0$. Mỗi chuyển động có một vị trí, một vận tốc và một gia tốc, mỗi đại lượng là đạo hàm của đại lượng trước nó, và mỗi chuyển động tuân theo định luật 2 với lực $-kx$. Nếu hai chuyển động có cùng vị trí và cùng vận tốc tại $t = 0$, thì Lean chỉ ra $x_1(t) = x_2(t)$ tại mọi thời điểm. Cho bước từ đạo hàm bằng không tới một hàm hằng, Lean dùng một định lí của Mathlib suy ra từ định lí giá trị trung bình.
:::

Từ đó suy ra mọi nghiệm của @eq:sho đều có dạng @eq:sho-solution. Lấy một nghiệm bất kì, và đọc $x_0$ và $v_0$ của nó tại $t = 0$. @eq:sho-initial cho một $A$ và một $\varphi$, và hàm côsin với các số này có cùng điều kiện ban đầu. Theo @der:sho-uniqueness, đó chính là một chuyển động. Trong Math 3.0, ý tưởng này là [định lí duy nhất nghiệm]{.idx key="định lí duy nhất"} cho các phương trình vi phân tuyến tính (math3:N4). Nó cũng là lí do khiến cơ học có thể dự đoán: vị trí và vận tốc lúc này xác định toàn bộ tương lai của dao động tử.

Mặt phẳng pha cho thấy điều này bằng một hình. Hãy biểu diễn trạng thái của dao động tử, cặp $(x, \dot{x})$, bằng một điểm, như trong @fig:sho-phase-plane. Theo thời gian, điểm đó di chuyển. Theo @eq:sho-solution, $x = A\cos(\omega_0 t - \varphi)$ và $\dot{x}/\omega_0 = -A\sin(\omega_0 t - \varphi)$, nên điểm đó chạy trên elip $x^2/A^2 + \dot{x}^2/(\omega_0 A)^2 = 1$, theo chiều kim đồng hồ, mỗi chu kì một vòng. Mỗi trạng thái nằm trên một elip, nên đường đi của hai chuyển động khác nhau không bao giờ cắt nhau. Các elip là các đường năng lượng không đổi, như @sec:sho-energy chỉ ra.

::: figure fig:sho-phase-plane {fig=m2-01-phase-plane width=0.75}
Mặt phẳng pha của khối trong ví dụ: vận tốc theo vị trí. Mỗi elip là một chuyển động, và trạng thái chạy trên nó theo chiều kim đồng hồ. Dấu chấm là lúc bắt đầu của ví dụ, và elip đậm là chuyển động của nó.
:::

## Đường tròn tham chiếu

Hãy dán một viên bi lên mép một mâm xoay, rồi nhìn từ bên cạnh, mắt ngang với mặt mâm. Viên bi chạy vòng tròn, nhưng bạn thấy nó đi qua đi lại trên một đoạn thẳng. Để mô tả điều bạn thấy, cho một điểm $P$ chuyển động ngược chiều kim đồng hồ trên một đường tròn bán kính $A$ với tốc độ góc không đổi $\omega_0$, và cho góc của nó so với trục $x$ là $\omega_0 t - \varphi$. Hình chiếu của $P$ trên trục $x$ ở $x = A\cos(\omega_0 t - \varphi)$, chính là @eq:sho-solution. Đường tròn này là **đường tròn tham chiếu** của chuyển động (@fig:sho-circle). Dao động tử chuyển động như hình chiếu của một điểm trên một đường tròn.

::: figure fig:sho-circle {fig=m2-01-circle width=1 interactive=sho-circle}
(a) Điểm $P$ quay trên đường tròn tham chiếu với tốc độ góc $\omega_0$, và hình chiếu $Q$ của nó chuyển động trên trục $x$. Các mũi tên tại $P$ là vận tốc và gia tốc của nó; các mũi tên tại $Q$ là thành phần của chúng theo $x$. (b) Vị trí của hình chiếu theo thời gian. Trên trang web, bạn đặt $A$, $\omega_0$ và $\varphi$ bằng các thanh trượt, và dời thời gian bằng thanh trượt thứ tư để xem hình chiếu vẽ nên đường cong.
:::

Đường tròn cho vận tốc và gia tốc mà không cần giải tích. Điểm $P$ có tốc độ $A\omega_0$, theo tiếp tuyến của đường tròn. Gia tốc của nó là [gia tốc hướng tâm]{.idx} của Chương 2 của M1, $A\omega_0^2$, hướng về tâm (@eq:centripetal-acceleration). Vận tốc và gia tốc của hình chiếu là thành phần theo $x$ của hai vectơ này:
$$ \dot{x} = -A\omega_0\sin(\omega_0 t - \varphi) , \qquad \ddot{x} = -A\omega_0^2\cos(\omega_0 t - \varphi) = -\omega_0^2 x . $$ {#eq:sho-velocity}
Đây đúng là các đạo hàm của @eq:sho-solution.

## Vận tốc và gia tốc

Viết vận tốc dưới dạng một hàm côsin: $-\sin u = \cos(u + \pi/2)$, nên $\dot{x} = A\omega_0\cos(\omega_0 t - \varphi + \pi/2)$. Vận tốc là một dao động có cùng tần số góc, biên độ $A\omega_0$, và một pha sớm hơn pha của $x$ một lượng $\pi/2$. Nó đến đỉnh sớm hơn $x$ một phần tư chu kì. Hai dao động lệch nhau một phần tư chu kì là [vuông pha]{.idx}. Gia tốc là $-\omega_0^2 x$: nó sớm hơn $x$ một lượng $\pi$, nửa chu kì, nên nó luôn ngược chiều với độ dịch chuyển. @fig:sho-xva cho thấy ba đường cong.

::: figure fig:sho-xva {fig=m2-01-xva width=0.9}
Vị trí, vận tốc và gia tốc của một dao động tử theo thời gian, trên cùng một trục thời gian. Các đường nét đứt đánh dấu một điểm quay lui và một lần đi qua vị trí giữa. Tại một điểm quay lui tốc độ bằng không và gia tốc lớn nhất; ở vị trí giữa tốc độ lớn nhất và gia tốc bằng không.
:::

Tốc độ lớn nhất là $A\omega_0$, khi vật qua vị trí giữa, và gia tốc lớn nhất là $A\omega_0^2$, tại các điểm quay lui. Tại một điểm quay lui tốc độ bằng không, nhưng gia tốc thì không: lò xo kéo mạnh nhất ở đó.

::: example ex:sho-phone-max (Điện thoại lúc nhanh nhất)
Trong bài thực hành của chương này, điện thoại nhún với chu kì $T = \qty{0.60}{s}$ và biên độ $A = \qty{3.0}{cm}$. Tìm tốc độ lớn nhất và gia tốc lớn nhất của nó. Lò xo giãn bao nhiêu khi cân bằng?

*Lời giải.* $\omega_0 = 2\pi/T = \qty{10.5}{rad/s}$. Tốc độ lớn nhất là $A\omega_0 = (\qty{0.030}{m})(\qty{10.47}{rad/s}) = \qty{0.31}{m/s}$, và gia tốc lớn nhất là $A\omega_0^2 = \qty{3.3}{m/s^2}$, bằng một phần ba $g$. Theo @eq:sho-sag độ giãn khi cân bằng là $\Delta = \const{g}/\omega_0^2 = \qty{8.9}{cm}$.

*Kiểm tra.* Khi điện thoại ở điểm cao nhất, lò xo giãn một đoạn $\Delta - A = \qty{5.9}{cm}$, nên nó vẫn kéo. Nếu $A$ lớn hơn $\Delta$, lò xo sẽ chùng ở điểm cao nhất và chuyển động sẽ không còn là dao động điều hòa. Điều kiện $A < \Delta$ tương đương với $A\omega_0^2 < g$. Dây chun không thể đẩy, nên với dây chun điều kiện này luôn phải được thỏa mãn.
:::

::: check chk:sho-solution
1. Một vật chuyển động theo $x = (\qty{5.0}{cm})\cos(4{,}0t - \pi/3)$, với $t$ tính bằng giây. Tìm $A$, $\omega_0$, $T$, $\varphi$, $x(0)$, và thời điểm đầu tiên sau $t = 0$ tại đó $x = A$.
2. Một vật đi qua $x = 0$ tại $t = 0$ và chuyển động theo chiều $-x$. Pha ban đầu của nó là bao nhiêu?
3. Tại những điểm nào của dao động thì tốc độ lớn nhất? Gia tốc bằng không ở đâu?
:::
