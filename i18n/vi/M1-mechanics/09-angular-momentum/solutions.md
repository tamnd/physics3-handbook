---
title: Lời giải
source: content/M1-mechanics/09-angular-momentum/solutions.md
source_hash: "2ce3d42b"
translator: agent:m1ch09
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ready-angular-momentum
1. $\mathbf{a}\times\mathbf{b} = (0\times0 - 0\times3,\ 0\times1 - 2\times0,\ 2\times3 - 0\times1) = (0, 0, 6)$. Diện tích của hình bình hành bằng độ dài của tích có hướng, tức 6.
2. $\dfrac{\mathrm{d}}{\mathrm{d}t}(\mathbf{a}\times\mathbf{b}) = \dot{\mathbf{a}}\times\mathbf{b} + \mathbf{a}\times\dot{\mathbf{b}}$. Thứ tự là quan trọng: $\mathbf{b}\times\mathbf{a} = -\mathbf{a}\times\mathbf{b}$, nên mỗi thừa số phải giữ nguyên vị trí của nó.
3. $\tau = rF = 0{,}80 \times 20\ \mathrm{N\,m} = \qty{16}{N m}$.
4. $I = \tfrac12 MR^2 = \tfrac12 \times 2{,}0 \times 0{,}30^2\ \mathrm{kg\,m^2} = \qty{0.090}{kg m^2}$.
5. Động lượng toàn phần vẫn bằng không, nên $60v = 2{,}0 \times 5{,}0$, và $v = \qty{0.17}{m/s}$.
:::

::: answer chk:l-particle
1. $\mathbf{L} = \mathbf{r}\times m\mathbf{v} = (x;\ 2{,}0;\ 0)\times(0{,}60;\ 0;\ 0) = (0;\ 0;\ -1{,}2)\ \mathrm{kg\,m^2/s}$, như nhau với mọi $x$: quả bóng đi theo chiều kim đồng hồ quanh gốc tọa độ. Đối với điểm $(0;\ 2{,}0\ \mathrm{m};\ 0)$, $\mathbf{r}$ song song với $\mathbf{v}$, nên $\mathbf{L} = \mathbf{0}$.
2. Đối với tâm, $\mathbf{r}$ vuông góc với $\mathbf{v}$, nên $L = mrv$. Đối với một điểm trên đường tròn, khi hạt ở đầu kia của đường kính, nó cách điểm đó $2r$ và vectơ nối vuông góc với $\mathbf{v}$, nên $L = 2mrv$.
3. Sợi dây kéo về phía cái đinh, nên mômen động lượng đối với cái đinh không đổi: $mrv$ giữ nguyên. Bán kính giảm một nửa thì tốc độ tăng gấp đôi.
4. $\qty{1}{J s} = \qty{1}{N m s} = 1\ (\mathrm{kg\,m/s^2})\,\mathrm{m\,s} = \qty{1}{kg m^2/s}$.
:::

::: answer chk:conservation-of-l
1. $I$ giảm theo $r^2$, tức giảm 4 lần, nên $\omega$ tăng 4 lần.
2. $I\omega$ không đổi và $I \propto R^2$, nên chu kì tỉ lệ với $R^2$: $T = \qty{25}{d}\times(\qty{10}{km}/\const[2]{R_sun})^2 = \qty{4.4e-4}{s}$. Sao neutron quay hơn 2000 vòng mỗi giây.
3. Hai lực của mỗi cặp còn phải nằm trên đường nối hai hạt. Khi đó chúng có cùng cánh tay đòn đối với mọi điểm, và mômen của chúng triệt tiêu nhau.
4. Phần riêng, $\mathbf{L}_{\text{cm}}$. Trọng lực tác dụng như thể đặt tại khối tâm và không gây mômen đối với khối tâm. Phần quỹ đạo thay đổi, vì trọng lực gây mômen đối với bàn tay.
:::

::: answer chk:l-and-energy
1. $L = I\omega = 0{,}50 \times 10\ \mathrm{kg\,m^2/s} = \qty{5.0}{kg m^2/s}$ và $K = \tfrac12 I\omega^2 = \qty{25}{J}$.
2. $L$ vẫn là $\qty{5.0}{kg m^2/s}$ và $I$ tăng gấp đôi, nên $\omega = \qty{5.0}{rad/s}$. $K = L^2/(2I)$ giảm một nửa: còn lại một nửa, tức $\qty{12.5}{J}$.
3. Chậm hơn. Mômen động lượng $mvd$ là $\qty{1.2}{kg m^2/s}$ thay vì $3{,}2$, còn mômen quán tính gần như không đổi, nên $\omega = \qty{0.22}{rad/s}$.
4. Công âm. Hai tay cô duỗi ra trong khi chúng kéo vào phía thân. $K$ giảm, và năng lượng trở lại các cơ bắp của cô, các cơ biến nó thành nhiệt.
:::

## Bài tập

::: answer exr:l-two-points
(a) $\qty{5.5}{kg m^2/s}$, ngược chiều kim đồng hồ. (b) $\qty{4.0}{kg m^2/s}$. (c) Các điểm của đường chuyển động, $x + 2y = \qty{11}{m}$.
:::

::: solution exr:l-two-points
Trong mặt phẳng, $L_z = m(xv_y - yv_x)$.

(a) $L_z = 0{,}50\times(3{,}0\times1{,}0 - 4{,}0\times(-2{,}0))\ \mathrm{kg\,m^2/s} = \qty{5.5}{kg m^2/s}$. Giá trị này dương, nên quả bóng đi ngược chiều kim đồng hồ quanh $O$.

(b) Đối với $A$, quả bóng ở $(2{,}0;\ 3{,}0)\ \mathrm{m}$, nên $L_z = 0{,}50\times(2{,}0\times1{,}0 - 3{,}0\times(-2{,}0))\ \mathrm{kg\,m^2/s} = \qty{4.0}{kg m^2/s}$. Mômen động lượng phụ thuộc vào điểm được chọn.

(c) $\mathbf{L}$ bằng không khi $\mathbf{r}$ song song với $\mathbf{v}$, tức tại các điểm của đường chuyển động, $(3{,}0 - 2{,}0s;\ 4{,}0 + 1{,}0s)\ \mathrm{m}$ với mọi số $s$. Trên đường này $x + 2y = \qty{11}{m}$. Cánh tay đòn đối với các điểm này bằng không.
:::

::: answer exr:puck-hole
(b) $\qty{8.0}{m/s}$; $\qty{0.40}{J}$ lúc trước và $\qty{6.4}{J}$ lúc sau. (c) Cả hai đều bằng $\qty{6.0}{J}$. (d) $\qty{1.3e2}{N}$.
:::

::: solution exr:puck-hole
(a) Mặt bàn nhẵn, trọng lượng và phản lực pháp tuyến cân bằng nhau. Lực còn lại duy nhất là lực căng, hướng vào lỗ. Mômen của nó đối với lỗ bằng không, nên $L = mrv$ đối với lỗ không đổi.

(b) $v_2 = r_1v_1/r_2 = 0{,}40\times2{,}0/0{,}10\ \mathrm{m/s} = \qty{8.0}{m/s}$. $K_1 = \tfrac12\times0{,}20\times2{,}0^2\ \mathrm{J} = \qty{0.40}{J}$ và $K_2 = \tfrac12\times0{,}20\times8{,}0^2\ \mathrm{J} = \qty{6.4}{J}$.

(c) Ở bán kính $r$, $v = L/(mr)$, nên $T = mv^2/r = L^2/(mr^3)$. Vật trượt chuyển động vào trong, cùng chiều với lực căng, nên lực căng thực hiện công dương
$$ W = \int_{r_2}^{r_1} \frac{L^2}{mr^3}\,\mathrm{d}r = \frac{L^2}{2m}\left(\frac{1}{r_2^2} - \frac{1}{r_1^2}\right) . $$
Với $L = 0{,}20\times0{,}40\times2{,}0\ \mathrm{kg\,m^2/s} = \qty{0.16}{kg m^2/s}$, $W = (0{,}16^2/0{,}40)\times(100 - 6{,}25)\ \mathrm{J} = \qty{6.0}{J}$, đúng bằng $K_2 - K_1$. Tay bạn cung cấp năng lượng này.

(d) $T = 0{,}20\times8{,}0^2/0{,}10\ \mathrm{N} = \qty{128}{N}$, khoảng $\qty{1.3e2}{N}$: gấp 64 lần giá trị $\qty{2.0}{N}$ lúc đầu.
:::

::: answer exr:hurricane-l
(a) Khoảng $\qty{2e15}{kg}$ và $\qty{6e21}{kg m^2/s}$. (b) Khoảng $\qty{1e-7}{s}$, quá nhỏ để đo được.
:::

::: solution exr:hurricane-l
(a) $M = \rho\pi R^2h \approx 1\times\pi\times(2{,}5\times10^{5})^2\times10^{4}\ \mathrm{kg} \approx \qty{2e15}{kg}$. Một đĩa đồng chất quay như vật rắn có $L = \tfrac12 MR^2\omega = \tfrac12 MRv \approx \tfrac12\times2\times10^{15}\times2{,}5\times10^{5}\times25\ \mathrm{kg\,m^2/s} \approx \qty{6e21}{kg m^2/s}$.

(b) Chuyển động tự quay của Trái Đất có $\qty{5.9e33}{kg m^2/s}$, nên cơn bão lấy đi khoảng $1\times10^{-12}$ của lượng đó. Mômen quán tính của phần rắn của Trái Đất không đổi, nên $\omega$ giảm cùng một tỉ lệ, và ngày dài thêm $10^{-12}\times86\,164\ \mathrm{s} \approx \qty{1e-7}{s}$. Các phép đo tốt nhất của độ dài ngày có độ bất định khoảng $10^{-5}\ \mathrm{s}$, lớn hơn một trăm lần. Toàn bộ khí quyển thì khác: sự thay đổi của gió trong khí quyển làm độ dài ngày thay đổi đến khoảng một mili giây trong một năm.
:::

::: answer exr:disc-drop
(a) $56\ \text{vòng/phút}$ ($55{,}6$). (b) $7{,}4$ phần trăm.
:::

::: solution exr:disc-drop
(a) Bàn xoay có $I = \tfrac12\times8{,}0\times0{,}25^2\ \mathrm{kg\,m^2} = \qty{0.25}{kg m^2}$. Cục đất sét rơi thẳng xuống, nên trước khi chạm đĩa, mômen động lượng của nó đối với trục thẳng đứng bằng không. Sau đó, $I' = 0{,}25 + 2{,}0\times0{,}10^2 = \qty{0.27}{kg m^2}$. $I\omega$ không đổi, nên tốc độ quay trở thành $60\times0{,}25/0{,}27\ \text{vòng/phút} = 56\ \text{vòng/phút}$.

(b) $K = L^2/(2I)$ với cùng $L$, nên $K'/K = I/I' = 0{,}926$. Phần bị mất là $1 - 0{,}926 = 0{,}074$, tức $7{,}4$ phần trăm. Cục đất sét trượt trên bàn xoay trước khi dính vào, và ma sát biến năng lượng này thành nhiệt. Động năng của chuyển động rơi cũng mất đi, nhưng đó là một phần mất mát riêng.
:::

::: answer exr:merry-go-round-child
(a) $\qty{0.57}{rad/s}$. (b) $\qty{171}{J}$, từ $\qty{240}{J}$ xuống $\qty{69}{J}$. (c) $\qty{0.78}{rad/s}$; em nhỏ thực hiện công $\qty{25}{J}$.
:::

::: solution exr:merry-go-round-child
(a) Xét mômen động lượng đối với trục. Ổ trục không ma sát và các lực ở trục quay đi qua trục, nên $L$ không đổi. Trước khi nhảy, $L = mvR = 30\times4{,}0\times2{,}0\ \mathrm{kg\,m^2/s} = \qty{240}{kg m^2/s}$. Sau đó, $I = \tfrac12\times150\times2{,}0^2 + 30\times2{,}0^2 = 300 + 120 = \qty{420}{kg m^2}$, nên $\omega = 240/420\ \mathrm{rad/s} = \qty{0.57}{rad/s}$.

(b) $K = \tfrac12\times30\times4{,}0^2\ \mathrm{J} = \qty{240}{J}$ lúc trước và $L^2/(2I) = 240^2/840\ \mathrm{J} = \qty{69}{J}$ lúc sau. Cú nhảy lên là một va chạm mềm: $\qty{171}{J}$ biến thành nhiệt và đi vào đôi chân của em nhỏ.

(c) $I = 300 + 30\times0{,}50^2 = \qty{307.5}{kg m^2}$, nên $\omega = 240/307{,}5\ \mathrm{rad/s} = \qty{0.78}{rad/s}$, và $K = 240^2/615\ \mathrm{J} = \qty{93.7}{J}$. Em nhỏ thực hiện công $93{,}7 - 68{,}6 = \qty{25}{J}$. Để chuyển động trên một đường tròn nhỏ hơn, em phải tự kéo mình về phía trục, và em chuyển động theo chiều của lực kéo đó, nên công của em dương.
:::

::: answer exr:rod-hit-end
(a) $\qty{0.45}{m/s}$ ($0{,}455$), theo chiều chuyển động của vật trượt. (b) $\qty{2.1}{rad/s}$ ($2{,}14$). (c) $71$ phần trăm.
:::

::: solution exr:rod-hit-end
(a) Không có ngoại lực nằm ngang nào, nên động lượng được bảo toàn: $V = mv/(M + m) = 0{,}10\times5{,}0/1{,}10\ \mathrm{m/s} = \qty{0.455}{m/s}$.

(b) Khối tâm của thanh và vật trượt ở $x_{\text{cm}} = 0{,}10\times0{,}50/1{,}10\ \mathrm{m} = \qty{0.0455}{m}$ tính từ tâm của thanh, về phía đầu bị va chạm. Trước va chạm, vật trượt đi qua cách điểm này $0{,}50 - 0{,}0455 = \qty{0.4545}{m}$, nên mômen động lượng đối với điểm này là $0{,}10\times5{,}0\times0{,}4545\ \mathrm{kg\,m^2/s} = \qty{0.227}{kg m^2/s}$. Không có mômen ngoại lực nào, nên đây là mômen động lượng riêng sau va chạm. Mômen quán tính đối với khối tâm là
$$ I_{\text{cm}} = \tfrac{1}{12}\times1.0\times1.0^2 + 1.0\times0.0455^2 + 0.10\times0.4545^2 = \qty{0.106}{kg m^2} , $$
theo định lí trục song song cho thanh. Vậy $\omega = 0{,}227/0{,}106\ \mathrm{rad/s} = \qty{2.14}{rad/s}$.

(c) Lúc trước, $K = \tfrac12\times0{,}10\times5{,}0^2\ \mathrm{J} = \qty{1.25}{J}$. Lúc sau, $K = \tfrac12\times1{,}10\times0{,}455^2 + \tfrac12\times0{,}106\times2{,}14^2 = 0{,}114 + 0{,}243 = \qty{0.357}{J}$. Phần bị mất là $1 - 0{,}357/1{,}25 = 0{,}71$.
:::

::: answer exr:helicopter-tail
(a) $\qty{2.0e4}{N m}$. (b) Thân quay theo chiều ngược với cánh quạt. (c) $\qty{2.7}{kN}$.
:::

::: solution exr:helicopter-tail
(a) Công suất là $P = \tau\omega$, nên $\tau = P/\omega = 600\,000/30\ \mathrm{N\,m} = \qty{2.0e4}{N m}$. Khi bay ổn định, lực cản của không khí lên các cánh quạt gây ra một mômen bằng như vậy theo chiều ngược lại, và $\omega$ không đổi.

(b) Động cơ đẩy lên cánh quạt và, theo định luật III, đẩy lên thân với mômen ngược chiều. Không khí gần như không gây mômen lên thân đối với trục thẳng đứng, nên thân sẽ quay theo chiều ngược với cánh quạt. Mômen động lượng toàn phần của cánh quạt và thân đối với trục thẳng đứng sẽ vẫn bằng không.

(c) Cánh quạt đuôi phải gây ra một mômen $\qty{2.0e4}{N m}$ đối với trục của cánh quạt chính: $F = \tau/d = 2{,}0\times10^{4}/7{,}5\ \mathrm{N} = \qty{2.7}{kN}$. Phi công thay đổi lực này bằng bàn đạp để quay trực thăng sang trái hoặc sang phải.
:::

::: answer exr:cm-torque-derivation
$\mathrm{d}\mathbf{L}_{\text{cm}}/\mathrm{d}t = \sum_i \mathbf{r}_i'\times\mathbf{F}_i^{\text{ext}}$, tức mômen ngoại lực đối với khối tâm.
:::

::: hint exr:cm-torque-derivation
Lấy đạo hàm phần quỹ đạo: $\mathrm{d}(\mathbf{R}_\mathrm{cm}\times M\mathbf{v}_\mathrm{cm})/\mathrm{d}t = \mathbf{v}_\mathrm{cm}\times M\mathbf{v}_\mathrm{cm} + \mathbf{R}_\mathrm{cm}\times M\dot{\mathbf{v}}_\mathrm{cm} = \mathbf{R}_\mathrm{cm}\times\mathbf{F}^{\text{ext}}$. Tách mômen ngoại lực đối với $O$ bằng $\mathbf{r}_i = \mathbf{R}_\mathrm{cm} + \mathbf{r}_i'$: $\sum_i \mathbf{r}_i\times\mathbf{F}_i^{\text{ext}} = \mathbf{R}_\mathrm{cm}\times\mathbf{F}^{\text{ext}} + \sum_i \mathbf{r}_i'\times\mathbf{F}_i^{\text{ext}}$. Trừ phương trình thứ nhất khỏi @eq:torque-angular-momentum-system. Chỉ còn lại các vị trí và vận tốc đối với khối tâm; điểm $O$ và gia tốc của khối tâm đã biến mất.
:::

::: answer exr:chair-lab-result
(a) $k = 2{,}07$. (b) $\qty{7.2}{J}$ lúc trước và $\qty{14.0}{J}$ lúc sau. (c) $\qty{6.8}{J}$, lấy từ năng lượng hóa học của các cơ bắp.
:::

::: solution exr:chair-lab-result
(a) Các chai thêm vào $I_\mathrm{b,out} = 2\times1{,}0\times0{,}70^2 = \qty{0.98}{kg m^2}$ và $I_\mathrm{b,in} = 2\times1{,}0\times0{,}20^2 = \qty{0.080}{kg m^2}$. Vậy $k = (I_0 + I_\mathrm{a} + I_\mathrm{b,out})/(I_0 + I_\mathrm{b,in}) = (2{,}30 + 1{,}64 + 0{,}98)/(2{,}30 + 0{,}080) = 2{,}07$.

(b) Với các chai $\qty{0.50}{kg}$, $I_{\text{out}} = 2{,}30 + 1{,}64 + 0{,}563 = \qty{4.50}{kg m^2}$ và $I_{\text{in}} = 2{,}30 + 0{,}040 = \qty{2.34}{kg m^2}$. $K_1 = \tfrac12\times4{,}50\times1{,}792^2\ \mathrm{J} = \qty{7.2}{J}$ và $K_2 = \tfrac12\times2{,}34\times3{,}457^2\ \mathrm{J} = \qty{14.0}{J}$.

(c) $W = K_2 - K_1 = \qty{6.8}{J}$. Hai tay bạn kéo các chai vào trong trong khi các chai chuyển động vào trong, nên công dương. Năng lượng đến từ các cơ bắp của bạn, như trong @ex:skater-energy. Mômen động lượng trước và sau gần như bằng nhau: $I_{\text{out}}\omega_1 = 8{,}07$ và $I_{\text{in}}\omega_2 = \qty{8.09}{kg m^2/s}$.
:::

::: answer exr:spinup-program
(a) $k = 2{,}343$; $2{,}332$; $2{,}299$ và $2{,}243$. (b) Công thức cho cùng các giá trị đó. (c) Khoảng $0{,}9$ phần trăm.
:::

::: solution exr:spinup-program
(a) Một vòng lặp với bước $\qty{1e-4}{s}$ cho $k = 2{,}343$ với $T = \qty{0.2}{s}$, $2{,}332$ với $\qty{0.4}{s}$, $2{,}299$ với $\qty{1.0}{s}$ và $2{,}243$ với $\qty{2.0}{s}$. Nếu không có ma sát, $k$ sẽ là $5{,}65/2{,}40 = 2{,}354$.

(b) Mômen lực không đổi, nên $L$ giảm tuyến tính dù $I(t)$ thay đổi thế nào: $L(\qty{4.0}{s} + T) = L_4 - \tau_f T$. Khi đó $\omega(\qty{4.0}{s}) = L_4/I_{\text{out}}$ và $\omega(\qty{4.0}{s} + T) = (L_4 - \tau_f T)/I_{\text{in}}$, và tỉ số của chúng chính là công thức trên. Ở đây $L_4 = 5{,}65\times2{,}05 - 0{,}25\times4{,}0 = \qty{10.58}{kg m^2/s}$. Công thức cho cùng bốn giá trị như chương trình.

(c) $\tau_f T/L_4 = 0{,}25\times0{,}4/10{,}58 = 0{,}0095$, nên ma sát làm tỉ số giảm khoảng $0{,}9$ phần trăm. Con số này cỡ độ phân tán của các lần đo trong bài thực hành, nên thu tay nhanh là điều quan trọng.
:::
