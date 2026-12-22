---
title: Bài tập
source: content/M1-mechanics/02-motion-in-space/exercises.md
source_hash: "1799ad4d"
translator: agent:m1ch02
reviewed_by: ""
---

Dùng $g = \const{g}$ và bỏ qua không khí, trừ khi đề bài nói khác.

::: exercise exr:hiker-displacement {level=1 kind=computation}
Một người đi bộ đi $\qty{4.0}{km}$ về phía đông trên mặt đất phẳng. Sau đó cô đi $\qty{3.0}{km}$ theo hướng tây lệch bắc 60°, đo trên bản đồ, và trên chặng này cô lên cao $\qty{0.50}{km}$. Lấy $\hat{\mathbf{x}}$ hướng đông, $\hat{\mathbf{y}}$ hướng bắc và $\hat{\mathbf{z}}$ hướng lên.

1. Tìm các thành phần của độ dịch chuyển $\Delta\mathbf{r}$ của cô, và độ lớn của nó.
2. Mỗi chặng là một đường thẳng. Tìm quãng đường cô đi, và so sánh nó với $\lvert\Delta\mathbf{r}\rvert$.
:::

::: exercise exr:range-30-60 {level=1 kind=computation}
Một hòn đá rời mặt đất phẳng với tốc độ $\qty{20}{m/s}$. Tìm thời gian bay, tầm xa và độ cao lớn nhất khi ném theo góc 30° và khi ném theo góc 60°. Những con số nào như nhau với hai góc, và những con số nào khác nhau?
:::

::: exercise exr:velocity-from-position {level=1 kind=computation}
Một drone có vị trí $\mathbf{r}(t) = (1{,}5\,t^2)\,\hat{\mathbf{x}} + (4{,}0\,t)\,\hat{\mathbf{y}} - (0{,}20\,t^3)\,\hat{\mathbf{z}}$ tính bằng mét, với $t$ tính bằng giây.

1. Tìm $\mathbf{v}(t)$ và $\mathbf{a}(t)$.
2. Tìm tốc độ và độ lớn của gia tốc tại $t = \qty{2.0}{s}$.
3. Tại $t = \qty{2.0}{s}$, drone đang nhanh dần hay chậm dần? Dùng dấu của $\mathbf{a} \cdot \mathbf{v}$.
:::

::: exercise exr:air-one-percent {level=1 kind=computation}
Một quả bóng có tốc độ giới hạn $\qty{20}{m/s}$. Dưới lực cản bậc hai, ở những tốc độ nào thì gia tốc do không khí gây ra nhỏ hơn 1 phần trăm của $g$? Nhỏ hơn 10 phần trăm?
:::

::: exercise exr:washing-machine {level=1 kind=computation}
Lồng của một máy giặt có bán kính $\qty{0.25}{m}$ và quay 1400 vòng mỗi phút khi vắt. Tìm $\omega$ và $T$, tốc độ của quần áo ở thành lồng, và gia tốc của chúng tính theo đơn vị $g$.
:::

::: exercise exr:plane-crosswind {level=1 kind=computation}
Một máy bay nhỏ bay với tốc độ $\qty{70}{m/s}$ so với không khí. Gió thổi về phía đông nam với tốc độ $\qty{15}{m/s}$. Phi công muốn bay thẳng về phía bắc đến một thị trấn cách $\qty{300}{km}$. Máy bay phải hướng mũi theo phương nào? Tìm tốc độ của nó so với mặt đất và thời gian bay.
:::

::: exercise exr:clear-the-wall {level=2 kind=computation}
Một quả bóng được sút từ mặt đất với tốc độ $\qty{18}{m/s}$ về phía một bức tường cao $\qty{4.0}{m}$ và cách $\qty{20}{m}$, như trong @fig:exr-wall. Với những góc ném nào thì quả bóng bay qua tường? Coi quả bóng là một chất điểm.
:::

::: figure fig:exr-wall {fig=m1-02-exr-wall width=0.6}
Quả bóng của @exr:clear-the-wall và bức tường, cách $\qty{20}{m}$ và cao $\qty{4.0}{m}$. Đường đi được vẽ với một góc vượt qua được tường.
:::

::: exercise exr:stone-from-cliff {level=2 kind=computation}
Một hòn đá được ném từ đỉnh một vách đá cao $\qty{25}{m}$ với tốc độ $\qty{12}{m/s}$ theo góc 30° phía trên phương ngang, như trên @fig:exr-cliff. Mặt đất bên dưới phẳng.

1. Hòn đá ở trong không khí bao lâu, và nó chạm đất cách chân vách đá bao xa?
2. Tìm tốc độ và hướng vận tốc của nó khi chạm đất.
3. Kiểm tra lại tốc độ bằng hai điều đã biết: $v_x$ không đổi và $v_y^2 = v_{0y}^2 + 2g \times \qty{25}{m}$.
:::

::: figure fig:exr-cliff {fig=m1-02-exr-cliff width=0.55}
Hòn đá của @exr:stone-from-cliff rời đỉnh vách đá cao $\qty{25}{m}$ với tốc độ $\qty{12}{m/s}$ theo góc 30° phía trên phương ngang.
:::

::: exercise exr:curvature-top {level=2 kind=derivation}
Một vật được ném với tốc độ $v_0$ theo góc $\theta$.

1. Dùng @eq:acceleration-parts để chứng tỏ rằng bán kính cong ở đỉnh đường đi là $\rho = v_0^2\cos^2\theta/g$, như trên @fig:exr-curvature-top.
2. Chứng tỏ rằng bán kính cong tại điểm ném là $v_0^2/(g\cos\theta)$.
3. Tính cả hai với tốc độ $\qty{20}{m/s}$ và 60°. Đường đi cong gấp hơn ở đâu?
:::

::: figure fig:exr-curvature-top {fig=m1-02-exr-curvature-top width=0.55}
Một đường đi với tốc độ $\qty{20}{m/s}$ và 60°, theo tỉ lệ, cùng đường tròn khớp nhất với nó ở đỉnh. Ở đỉnh, $\mathbf{v}$ nằm ngang và $\mathbf{g}$ hướng về tâm của đường tròn.
:::

::: exercise exr:galileo-folio {level=2 kind=data}
Dùng các con số của Galilei ở @sec:galileo-folio.

1. Galilei có thể kiểm tra quy luật của ông mà không cần khớp đường. Lấy cặp số đầu làm chuẩn: nếu $d \propto \sqrt{h}$, thì $d = 800\sqrt{h/300}$ punti. Tính giá trị này với bốn độ cao còn lại và so sánh với các khoảng cách đo được. Cho mỗi hiệu số theo phần trăm.
2. Phép khớp cho $A = 47{,}09(26)$ punti$^{1/2}$. Nếu quả cầu lăn không trượt, $A = 2\sqrt{5H/7}$. Phép khớp suy ra chiều cao $H$ của bàn là bao nhiêu? So sánh nó với 828 punti.
3. Để kiểm tra parabol, bạn tin cách nào hơn, phép so sánh ở phần 1 hay phép khớp? Nêu một lí do cho mỗi cách.
:::

::: exercise exr:fire-hose {level=2 kind=context}
Một lính cứu hỏa phải đưa nước qua một cửa sổ đang mở. Cô cầm vòi phun cao $\qty{1.0}{m}$ so với mặt đất, cách tường $\qty{15}{m}$, và bậu cửa sổ cao $\qty{10}{m}$ so với mặt đất (@fig:exr-fire-hose). Nước rời vòi phun với tốc độ $\qty{18}{m/s}$. Bỏ qua không khí. Cô phải hướng vòi theo những góc nào để nước đến được bậu cửa? Góc nào tốt hơn, và vì sao? Hãy xét thời gian nước đi và hướng chuyển động của nước tại cửa sổ.
:::

::: figure fig:exr-fire-hose {fig=m1-02-exr-fire-hose width=0.55}
Bố trí của @exr:fire-hose, theo tỉ lệ: vòi phun cao $\qty{1.0}{m}$ và cách tường $\qty{15}{m}$, và một cửa sổ có bậu cao $\qty{10}{m}$.
:::

::: exercise exr:hammer-release {level=2 kind=computation}
Trong vòng quay cuối cùng trước khi buông, quả tạ xích chuyển động trên một đường tròn bán kính $\qty{2.0}{m}$ với 2,2 vòng mỗi giây. Coi đường tròn là nằm ngang. @fig:exr-hammer cho thấy nó nhìn từ trên xuống.

1. Nhìn từ trên xuống, quả tạ đi theo đường nào, A, B hay C, sau khi được buông? Nêu lí do.
2. Tìm tốc độ và gia tốc của quả tạ ngay trước khi buông.
3. Gia tốc của quả tạ ngay sau khi buông là bao nhiêu? Bỏ qua không khí.
:::

::: figure fig:exr-hammer {fig=m1-02-exr-hammer width=0.5}
Đường tròn của quả tạ trong @exr:hammer-release, nhìn từ trên xuống, và ba đường đi bắt đầu từ điểm buông R.
:::

::: exercise exr:roundabout {level=2 kind=computation}
Một ô tô đi quanh một vòng xuyến ngược chiều kim đồng hồ với tốc độ $\qty{12}{m/s}$. Gia tốc của nó có độ lớn $\qty{4.0}{m/s^2}$ và hợp với đường thẳng từ ô tô đến tâm một góc 40°, lệch về phía sau ô tô, như trong @fig:exr-roundabout. Tìm bán kính của vòng xuyến và độ biến thiên $\mathrm{d}v/\mathrm{d}t$ của tốc độ theo thời gian. Ô tô đang nhanh dần hay chậm dần?
:::

::: figure fig:exr-roundabout {fig=m1-02-exr-roundabout width=0.5}
Ô tô của @exr:roundabout, với vận tốc và gia tốc của nó. Đường nét đứt đi đến tâm của vòng xuyến.
:::

::: exercise exr:linear-drag-top {level=2 kind=derivation}
Dùng @eq:linear-drag-position cho một vật chịu lực cản tuyến tính.

1. Chứng tỏ rằng độ cao lớn nhất là $y_\text{max} = (v_t/g)\,\bigl(v_{0y} - v_t\ln(1 + v_{0y}/v_t)\bigr)$.
2. Chứng tỏ rằng $y_\text{max} \to v_{0y}^2/(2g)$ khi $v_t \to \infty$, kết quả trong chân không.
3. Với $v_{0y} = \qty{10}{m/s}$ và $v_t = \qty{10}{m/s}$, tìm thời gian lên đến đỉnh và $y_\text{max}$, rồi so sánh chúng với các giá trị trong chân không.
:::

::: exercise exr:polar-acceleration {level=2 kind=derivation}
Một vật chuyển động trong một mặt phẳng, và $r(t)$, $\theta(t)$ là các tọa độ cực của nó.

1. Lấy đạo hàm @eq:velocity-polar để chứng tỏ rằng $\mathbf{a} = (\ddot{r} - r\dot{\theta}^2)\,\hat{\mathbf{r}} + (r\ddot{\theta} + 2\dot{r}\dot{\theta})\,\hat{\boldsymbol{\theta}}$.
2. Kiểm tra rằng kết quả này cho @eq:circular-acceleration khi $r$ không đổi.
3. Một hạt cườm trượt ra ngoài dọc theo một thanh thẳng với tốc độ không đổi $\dot{r} = u$, và thanh quay trong một mặt phẳng ngang với vận tốc góc không đổi $\omega$. Tìm gia tốc của hạt cườm. Giải thích vì sao nó có một phần dọc theo $\hat{\boldsymbol{\theta}}$, dù $\omega$ không đổi.
:::

::: exercise exr:rain-streaks {level=2 kind=data}
Bạn ngồi trên một đoàn tàu chạy trên đường ray bằng phẳng với tốc độ $\qty{15.0}{m/s}$ và chụp ảnh cửa kính bên trong mưa. Không có gió. Các vệt của giọt mưa trên kính xiên về phía sau một góc $\beta = 66^\circ$ so với phương thẳng đứng, như trên @fig:exr-rain-streaks.

1. Tìm tốc độ rơi của các giọt mưa.
2. Bạn đọc được $\beta$ trên ảnh với sai số $\pm 2^\circ$. Tìm khoảng tốc độ rơi mà điều này cho phép.
3. Trong không khí lặng, các giọt đường kính 1,8; 2,0; 2,2 và $\qty{2.4}{mm}$ rơi với 6,09; 6,49; 6,90 và $\qty{7.27}{m/s}$ [@gunn1949]. Các giọt mưa lớn cỡ nào?
:::

::: figure fig:exr-rain-streaks {fig=m1-02-exr-rain-streaks width=0.6}
Cửa kính bên của đoàn tàu trong @exr:rain-streaks. Tàu chạy với $\mathbf{v}_\mathrm{T}$, và các vệt mưa xiên về phía sau một góc $\beta$ so với phương thẳng đứng.
:::

::: exercise exr:spinner-limit {level=2 kind=data}
Hệ số góc của $a$ theo $\omega^2$ trong @lab:salad-spinner cho khoảng cách $r$ từ cảm biến đến trục. Trong bản ghi mẫu, nó bằng $\qty{0.0848}{m}$. Cảm biến của một số điện thoại không đo được quá $\qty{30}{m/s^2}$.

1. Tìm tốc độ quay lớn nhất, tính bằng radian trên giây và bằng vòng mỗi giây, mà ở đó một cảm biến như vậy vẫn nằm trong giới hạn đo của nó.
2. Ở tốc độ này, tìm gia tốc của một lá rau diếp ở thành rổ, cách trục $\qty{0.11}{m}$.
3. Làm lại như vậy với hệ số góc trong bản ghi của chính bạn.
:::

::: exercise exr:envelope {level=3 kind=derivation}
Đường bao của các đường đi với một tốc độ, @eq:safety-envelope, là $y = v_0^2/(2g) - gx^2/(2v_0^2)$.

1. Chứng tỏ rằng tiêu điểm của parabol này là điểm ném.
2. Chứng tỏ rằng đường đi theo góc $\theta$ chạm đường bao tại một điểm, và tìm tọa độ $x$ của điểm đó.
3. Chứng tỏ rằng tại điểm này, vận tốc của vật vuông góc với vận tốc lúc ném.
:::

::: exercise exr:best-angle-height {level=3 kind=derivation}
Một vận động viên đẩy tạ cho quả tạ rời tay ở độ cao $h$ so với mặt đất phẳng với tốc độ $v_0$.

1. Chứng tỏ rằng tầm xa lớn nhất khi $\tan\theta = v_0/\sqrt{v_0^2 + 2gh}$, và tầm xa lớn nhất là $(v_0/g)\sqrt{v_0^2 + 2gh}$.
2. Với $v_0 = \qty{13}{m/s}$ và $h = \qty{2.0}{m}$, tìm góc tốt nhất và tầm xa lớn nhất. Ném theo góc 45° thì mất bao nhiêu tầm xa?
:::

::: exercise exr:river-least-drift {level=3 kind=derivation}
Một chiếc thuyền chuyển động với tốc độ $v'$ so với nước của một con sông rộng $d$. Nước chảy với tốc độ $u$, lớn hơn $v'$, như nhau tại mọi điểm.

1. Chứng tỏ rằng thuyền không thể qua sông vuông góc với bờ.
2. Chứng tỏ rằng thuyền cập bờ ở điểm xuôi dòng gần nhất khi vận tốc của nó so với nước vuông góc với vận tốc của nó so với mặt đất. Tìm khoảng cách đó.
3. Lấy $d = \qty{60}{m}$, $u = \qty{2.0}{m/s}$ và $v' = \qty{1.2}{m/s}$. Tìm hướng của thuyền, độ trôi nhỏ nhất và thời gian qua sông.
:::
