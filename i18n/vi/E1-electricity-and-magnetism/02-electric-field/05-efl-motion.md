---
title: Điện tích trong điện trường
source: content/E1-electricity-and-magnetism/02-electric-field/05-efl-motion.md
source_hash: "09dfcfa8"
translator: agent:e1ch02
reviewed_by: ""
---

Thả một electron giữa hai bản tích điện, nó chuyển động nhanh dần về phía bản dương. Bắn nó vào từ bên cạnh, đường đi của nó cong lại. Đến đây chúng ta đã biết tính điện trường; bây giờ ta dùng điện trường để tìm chuyển động của một điện tích. Giữa hai bản phẳng rộng song song mang điện tích $+\sigma$ và $-\sigma$, điện trường bằng $\sigma/\varepsilon_0$ tại mỗi điểm, và nó hướng từ bản dương sang bản âm (@sec:efl-continuous). Độ lớn và hướng như nhau ở mọi nơi giữa hai bản, trừ gần các mép.

::: definition def:efl-uniform-field (Điện trường đều)
Một **điện trường đều** có cùng độ lớn và cùng hướng tại mỗi điểm của một miền.
:::

## Chuyển động trong điện trường đều

Một điện tích $q$ có khối lượng $m$ trong điện trường đều $\mathbf{E}$ chịu lực không đổi $q\mathbf{E}$. Theo định luật 2 Newton, nó có gia tốc không đổi $\mathbf{a} = q\mathbf{E}/m$. Đây là chuyển động của một quả bóng trong trọng trường đều gần mặt đất (M1, Chương 2), với $q\mathbf{E}/m$ thay cho $\mathbf{g}$. Một điện tích bắt đầu từ trạng thái nghỉ chuyển động trên một đường thẳng theo chiều $\mathbf{E}$ nếu $q > 0$, hoặc ngược chiều $\mathbf{E}$ nếu $q < 0$. Một điện tích đi vào điện trường theo phương vuông góc với nó chuyển động trên một parabol (@fig:efl-parabola).

::: figure fig:efl-parabola {fig=e1-02-parabola width=0.8}
Một điện tích dương đi vào điện trường đều giữa hai bản với tốc độ $v_0$ theo phương vuông góc với $\mathbf{E}$. Lực $q\mathbf{E}$ không đổi, và quỹ đạo là một parabol. Các chấm chỉ vị trí của điện tích sau những khoảng thời gian bằng nhau: theo phương ngang chúng cách đều nhau, còn theo phương của $\mathbf{E}$ chúng rơi ngày càng nhiều. Sau hai bản, điện tích chuyển động thẳng theo góc $\theta$ so với hướng ban đầu.
:::

::: derivation der:efl-parabola (Quỹ đạo của điện tích trong điện trường đều)
Lấy trục $x$ theo vận tốc ban đầu $v_0$ và trục $y$ theo $\mathbf{E}$, và bắt đầu tính thời gian khi điện tích đi vào điện trường tại gốc tọa độ. Các phương trình chuyển động là $m\ddot{x} = 0$ và $m\ddot{y} = qE$, với $x = y = 0$, $\dot{x} = v_0$ và $\dot{y} = 0$ tại $t = 0$. Nghiệm của chúng là $x = v_0 t$ và $y = qEt^2/(2m)$ (math3:N1, Chương 17). Thay $t = x/v_0$ vào $y$:
$$ y = \frac{qE}{2mv_0^2}\,x^2 . $$ {#eq:efl-parabola}
Sau hai bản có chiều dài $l$, tại thời điểm $t = l/v_0$, điện tích có tốc độ theo phương $y$ là $v_y = qEl/(mv_0)$. Vận tốc của nó hợp với trục $x$ góc $\theta$, với
$$ \tan\theta = \frac{v_y}{v_0} = \frac{qEl}{mv_0^2} . $$ {#eq:efl-deflection}
:::

::: lean der:efl-parabola
Lean kiểm tra phép suy ra này với $m \ne 0$ và $v_0 \ne 0$. Nó chỉ ra rằng $x = v_0t$ có đạo hàm $v_0$, $y = qEt^2/(2m)$ có đạo hàm $qEt/m$, và vận tốc này có đạo hàm $qE/m$, nên $m\ddot{y} = qE$. Nó chỉ ra rằng $t = x/v_0$ cho @eq:efl-parabola, và $v_y = qE(l/v_0)/m$ cho @eq:efl-deflection. Lean chỉ ra rằng chuyển động này là nghiệm của các phương trình chuyển động, nhưng không chỉ ra rằng đó là nghiệm duy nhất.
:::

Độ lệch tăng theo $q/m$ và giảm theo $1/v_0^2$: một hạt nhanh hoặc nặng bị lệch ít hơn. Với động năng $K = \tfrac12 mv_0^2$, @eq:efl-deflection trở thành $\tan\theta = qEl/(2K)$: ở cùng một động năng, khối lượng không còn xuất hiện trong công thức. Sau hai bản, quỹ đạo là đường thẳng, và đường thẳng này, kéo dài ngược lại, cắt trục $x$ tại $x = l/2$, điểm giữa của hai bản. Trọng lực không đóng vai trò gì: với một electron trong điện trường $10^4\ \mathrm{N/C}$, lực $eE$ lớn khoảng $2 \times 10^{14}$ lần trọng lượng của nó.

## Ống tia âm cực

Màn hình của [dao động kí]{.idx} kiểu cũ vẽ các đường cong nhờ chuyển động này. Một súng electron ở một đầu của ống thủy tinh cho các electron tốc độ vài lần $10^7\ \mathrm{m/s}$. Chùm tia đi giữa hai [bản làm lệch]{.idx} và đập vào một màn hình phát sáng tại nơi các electron đến. Một cặp bản thứ hai đặt vuông góc dịch chuyển vết sáng theo phương kia.

::: example ex:efl-crt (Độ lệch của electron giữa hai bản)
Các electron rời súng với $v_0 = \qty{3.0e7}{m/s}$. Chúng đi giữa hai bản dài \qty{2.0}{cm}, với điện trường $E = \qty{2.0e4}{N/C}$ giữa hai bản, rồi đi tiếp \qty{20}{cm} đến màn hình. Chúng đập vào màn hình cách trục bao xa?

Gia tốc là $a = eE/m_e = \qty{1.76e11}{C/kg} \times \qty{2.0e4}{N/C} = \qty{3.5e15}{m/s^2}$. Các electron ở giữa hai bản trong thời gian $t = l/v_0 = 0{,}020/(3{,}0 \times 10^7)\ \mathrm{s} = \qty{6.7e-10}{s}$. Chúng rời hai bản ở cách trục $\tfrac12 at^2 = \qty{0.78}{mm}$, với
$$ \tan\theta = \frac{eEl}{m_e v_0^2} = \frac{1.76 \times 10^{11} \times 2.0 \times 10^4 \times 0.020}{(3.0 \times 10^7)^2} = 0.078 . $$
Trên \qty{20}{cm} tiếp theo, chúng dịch thêm $\qty{0.20}{m} \times 0{,}078 = \qty{15.6}{mm}$, nên chúng đập vào màn hình cách trục $\qty{16.4}{mm}$ (@fig:efl-crt). Gần như toàn bộ khoảng cách này có được từ đoạn bay thẳng sau hai bản, nên một ống dài giúp ta dễ thấy một góc lệch nhỏ.
:::

::: figure fig:efl-crt {fig=e1-02-crt width=1 interactive=crt-beam}
Hai bản và chùm tia của @ex:efl-crt, đúng tỉ lệ. Chùm tia cong về phía bản dương khi ở giữa hai bản, rồi đi thẳng tới màn hình cách \qty{20}{cm}, nơi nó đến điểm cao hơn trục \qty{16.4}{mm}. Kéo dài ngược lại, chùm tia thẳng cắt trục tại điểm giữa của hai bản.
:::

## Máy in phun

Một [máy in phun]{.idx} liên tục, loại in ngày tháng lên chai và lon, dùng cùng vật lí này với các hạt nặng hơn. Một vòi phun chia một tia mực thành hàng chục nghìn giọt mỗi giây. Một điện cực vòng tích điện cho mỗi giọt, nhiều hay ít tùy theo máy in muốn, và các giọt đi qua một điện trường cố định giữa hai bản. Mỗi giọt bị lệch một lượng tỉ lệ với điện tích của nó, như @eq:efl-deflection cho biết, và đến đúng chỗ trên giấy mà máy in đã chọn. Các giọt không cần in thì không được tích điện: chúng bay thẳng vào một máng hứng, và máy in dùng lại mực của chúng. @exr:efl-inkjet tính số liệu cho một giọt.

## Thomson đo e/m

Năm 1897 chưa ai biết [tia âm cực]{.idx} là gì. Một số nhà vật lí cho rằng chúng là một sóng trong ête, số khác cho rằng chúng là các hạt mang điện. [J. J. Thomson]{.idx key="Thomson, J. J."} làm lệch tia bằng một điện trường giữa hai bản bên trong ống, như trong @fig:efl-thomson [@thomson1897]. Những lần thử trước đó không thấy tia bị lệch, vì khí còn lại trong ống trở thành vật dẫn và chắn điện trường. Thomson hút ống tới chân không tốt hơn, và tia bị lệch về phía bản dương, như các điện tích âm.

::: figure fig:efl-thomson {fig=e1-02-thomson-setup width=0.8}
Ống của Thomson (theo Hình 2 của ông, không đúng tỉ lệ). Tia từ catôt C đi qua các khe ở anôt A và nút B, rồi đi giữa hai bản D và E. Khi chỉ có điện trường, tia cong về phía bản dương (nét đứt). Các cuộn dây bên ngoài ống thêm một từ trường $\mathbf{B}$ trên cùng chiều dài đó, được chỉnh để tia lại đi thẳng.
:::

Độ lệch @eq:efl-deflection cho $\theta \approx (e/m)El/v^2$ với góc nhỏ, nhưng Thomson không biết $v$. Vì vậy ông thêm một từ trường trên cùng chiều dài đó, và chỉnh nó cho đến khi vết sáng trở về giữa. Chương 7 cho thấy một từ trường $B$ vuông góc với tia tác dụng lên tia một lực $evB$. Khi hai lực cân bằng, $eE = evB$ và $v = E/B$. Thay $v$ này vào độ lệch:
$$ \frac{m}{e} = \frac{B^2 l}{E\theta} . $$ {#eq:efl-thomson}
Thomson tìm được tốc độ khoảng $\qty{3e7}{m/s}$ và $m/e \approx \qty{1.3e-11}{kg/C}$, với cùng một giá trị khi trong ống có không khí, hiđrô hay cacbon điôxit. Giá trị hiện nay là $\qty{5.69e-12}{kg/C}$. Kết quả của ông lớn gấp 2,3 lần giá trị này, nhưng có đúng bậc độ lớn. Ion hiđrô trong điện phân có $m/e = \qty{1.04e-8}{kg/C}$, lớn hơn khoảng một nghìn lần. Thomson kết luận rằng tia gồm những hạt nhẹ hơn nhiều so với nguyên tử, hoặc có điện tích lớn hơn nhiều, và chúng như nhau trong mọi chất khí. Những hạt này là electron. @exr:efl-thomson dùng bảng số liệu của ông.

::: check chk:efl-motion
1. Một proton và một electron bắt đầu từ trạng thái nghỉ trong cùng một điện trường đều. So sánh độ lớn và hướng của gia tốc của chúng.
2. Trong @ex:efl-crt điện trường tăng gấp đôi. Độ lệch của vết sáng trên màn hình thay đổi bao nhiêu lần?
3. Trong @ex:efl-crt các electron có động năng gấp đôi. Độ lệch của vết sáng thay đổi bao nhiêu lần?
4. Tại sao phương pháp của Thomson cần một trường thứ hai để tìm $m/e$?
:::
