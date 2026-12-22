---
title: Bảo toàn mômen động lượng
source: content/M1-mechanics/09-angular-momentum/02-conservation-of-angular-momentum.md
source_hash: "4413afff"
translator: agent:m1ch09
reviewed_by: ""
---

Một [vận động viên trượt băng]{.idx} dang hai tay và quay chậm. Cô thu tay vào, và cô quay nhanh gấp ba hay bốn lần. Không ai đẩy cô, và mặt băng gần như không tạo ra mômen lực nào. Một [vận động viên nhảy cầu]{.idx} rời ván nhảy khi người còn quay chậm rồi co người lại, và thế là đủ nhanh để lộn hai vòng rưỡi. Cơ thể cô không phải là một hạt mà gồm rất nhiều hạt, và các hạt ấy lúc nào cũng kéo và đẩy lẫn nhau. Mục này cho thấy mọi nội lực đó đều triệt tiêu: chỉ mômen ngoại lực mới làm thay đổi được mômen động lượng toàn phần. Khi không có mômen ngoại lực, mômen động lượng toàn phần giữ nguyên, và vật chỉ có thể quay nhanh hay chậm hơn bằng cách thay đổi hình dạng.

## Hệ nhiều hạt

Xét một hệ gồm $N$ hạt. Hạt $i$ có khối lượng $m_i$, vị trí $\mathbf{r}_i$ và động lượng $\mathbf{p}_i$, tất cả đều tính đối với một điểm $O$ đứng yên trong một hệ quy chiếu quán tính. Mômen động lượng toàn phần đối với $O$ là tổng
$$ \mathbf{L} = \sum_i \mathbf{r}_i\times\mathbf{p}_i . $$ {#eq:l-system}
Như trong Chương 5, mỗi hạt chịu các ngoại lực từ những vật ở ngoài hệ và các nội lực từ những hạt khác. Kí hiệu $\mathbf{F}_i^{\text{ext}}$ là hợp ngoại lực tác dụng lên hạt $i$ và $\mathbf{F}_{ij}$ là lực do hạt $j$ tác dụng lên hạt $i$.

::: derivation der:angular-momentum-conservation-system (Mômen động lượng của một hệ)
Áp dụng @eq:torque-angular-momentum cho từng hạt rồi cộng lại:
$$ \frac{\mathrm{d}\mathbf{L}}{\mathrm{d}t} = \sum_i \mathbf{r}_i\times\mathbf{F}_i^{\text{ext}} + \sum_i\sum_{j\ne i} \mathbf{r}_i\times\mathbf{F}_{ij} . $$
Tổng kép có một số hạng cho mỗi thứ tự của mỗi cặp. Gom hai số hạng của cặp $i$, $j$. Theo định luật 3, $\mathbf{F}_{ji} = -\mathbf{F}_{ij}$, nên
$$ \mathbf{r}_i\times\mathbf{F}_{ij} + \mathbf{r}_j\times\mathbf{F}_{ji} = (\mathbf{r}_i - \mathbf{r}_j)\times\mathbf{F}_{ij} . $$
Bây giờ giả sử hai lực của mỗi cặp nằm trên đường thẳng nối hai hạt. Khi đó $\mathbf{F}_{ij}$ song song với $\mathbf{r}_i - \mathbf{r}_j$, và tích có hướng bằng không. Mỗi cặp cho kết quả bằng không, nên tổng kép bằng không:
$$ \frac{\mathrm{d}\mathbf{L}}{\mathrm{d}t} = \sum_i \mathbf{r}_i\times\mathbf{F}_i^{\text{ext}} = \boldsymbol{\tau}^{\text{ext}} . $$ {#eq:torque-angular-momentum-system}
Tốc độ biến thiên của mômen động lượng toàn phần đối với $O$ bằng tổng mômen ngoại lực đối với $O$. Nếu tổng mômen ngoại lực bằng không, $\mathbf{L}$ không đổi.
:::

::: lean der:angular-momentum-conservation-system
Lean kiểm tra hai phần cho một hệ có hữu hạn chất điểm. Chất điểm $i$ tuân theo định luật 2 Newton với lực tổng hợp $\sum_j \mathbf{F}_{ij} + \mathbf{F}_i^{\text{ext}}$. Các nội lực tuân theo định luật 3 Newton, $\mathbf{F}_{ji} = -\mathbf{F}_{ij}$, và nằm trên đường thẳng nối hai chất điểm, $(\mathbf{r}_i - \mathbf{r}_j)\times\mathbf{F}_{ij} = \mathbf{0}$. Khi đó đạo hàm của $\mathbf{L}$ tại mỗi thời điểm bằng $\sum_i \mathbf{r}_i\times\mathbf{F}_i^{\text{ext}}$. Khi mọi ngoại lực bằng không, $\mathbf{L}$ tại mỗi thời điểm bằng giá trị của nó tại $t = 0$.
:::

@fig:internal-forces-central cho thấy bước then chốt. Hai nội lực của một cặp có cùng giá, nên chúng có cùng cánh tay đòn đối với mọi điểm. Mômen của chúng có độ lớn bằng nhau và ngược chiều, nên chúng triệt tiêu nhau. Lực hấp dẫn, lực của một thanh bị kéo căng và lực tiếp xúc giữa hai vật nhỏ đều nằm trên đường thẳng nối hai vật, như Mục 3.4 đã nói. Với mọi lực trong tập này, các mômen nội lực triệt tiêu nhau.

::: figure fig:internal-forces-central {fig=m1-09-internal-forces-central width=1}
(a) Hai hạt kéo nhau bằng các lực $\mathbf{F}_{12}$ và $\mathbf{F}_{21} = -\mathbf{F}_{12}$, nằm trên đường thẳng nối chúng. Hai lực có cùng cánh tay đòn $r_\perp$ đối với $O$, nên mômen của chúng triệt tiêu nhau. (b) Nếu hai lực bằng nhau và ngược chiều nhưng không cùng giá, chúng tạo thành một ngẫu lực. Khi đó mômen của chúng không triệt tiêu, và cặp hạt có thể tự quay nhanh lên. Trong cơ học, người ta chưa biết lực nào giữa các vật có tính chất như vậy.
:::

Phép suy ra này dẫn ta đến một định luật. Bằng chứng cho định luật là chiếc ghế xoay ở @sec:angular-momentum-lab, và cả mọi quỹ đạo, mọi con quay và mọi vệ tinh.

::: law law:conservation-of-angular-momentum (Bảo toàn mômen động lượng) {evidence=lab:swivel-chair lean="none: an empirical law; the derivation der:angular-momentum-conservation-system carries the Lean tie"}
Khi tổng mômen ngoại lực tác dụng lên một hệ đối với một điểm cố định bằng không, mômen động lượng toàn phần của hệ đối với điểm đó không đổi:
$$ \mathbf{L} = \sum_i \mathbf{r}_i\times\mathbf{p}_i = \text{hằng số} . $$ {#eq:l-conservation}
:::

Đây là định luật **bảo toàn mômen động lượng**. Nó là một định luật cùng loại với định luật bảo toàn động lượng (Chương 5). Các nội lực có thể chuyển mômen động lượng từ phần này sang phần khác của hệ, nhưng không thể thay đổi tổng. Định luật này là một định luật vectơ. Nếu chỉ một thành phần của mômen ngoại lực bằng không, chẳng hạn $\tau_z^{\text{ext}} = 0$, thì chỉ $L_z$ không đổi. Chiếc ghế trong bài thí nghiệm quay quanh một trục thẳng đứng trên một ổ trục tốt. Trọng lượng và lực của sàn nhà tạo ra các mômen đối với những trục nằm ngang, nhưng gần như không tạo ra mômen nào đối với trục thẳng đứng, nên $L_z$ không đổi.

## Mômen động lượng quỹ đạo và mômen động lượng riêng

Một [con quay]{.idx key="con quay (đồ chơi)"} vừa quay vừa trượt trên mặt bàn có hai chuyển động. Khối tâm của nó chuyển động, và con quay quay quanh khối tâm. Mômen động lượng cũng tách ra theo cùng cách đó. Viết vị trí của mỗi hạt dưới dạng $\mathbf{r}_i = \mathbf{R}_\mathrm{cm} + \mathbf{r}_i'$, trong đó $\mathbf{R}_\mathrm{cm}$ là khối tâm của @eq:centre-of-mass và $\mathbf{r}_i'$ là vị trí của hạt đối với khối tâm. Khi đó $\mathbf{v}_i = \mathbf{v}_\mathrm{cm} + \mathbf{v}_i'$. Thay các biểu thức này vào @eq:l-system:
$$ \mathbf{L} = \sum_i m_i(\mathbf{R}_\mathrm{cm} + \mathbf{r}_i')\times(\mathbf{v}_\mathrm{cm} + \mathbf{v}_i') . $$
Hai trong bốn số hạng chứa $\sum_i m_i\mathbf{r}_i'$ hoặc $\sum_i m_i\mathbf{v}_i'$. Các tổng này bằng không, vì đối với chính nó, khối tâm nằm ở $\mathbf{r}' = \mathbf{0}$ và không chuyển động. Với $M = \sum_i m_i$, phần còn lại là
$$ \mathbf{L} = \mathbf{R}_\mathrm{cm}\times M\mathbf{v}_\mathrm{cm} + \sum_i \mathbf{r}_i'\times m_i\mathbf{v}_i' . $$ {#eq:l-orbital-spin}
Số hạng thứ nhất là **mômen động lượng quỹ đạo**: mômen động lượng của một hạt duy nhất có khối lượng $M$ đặt tại khối tâm. Nó phụ thuộc vào điểm $O$. Số hạng thứ hai là **mômen động lượng riêng** $\mathbf{L}_{\text{cm}}$: mômen động lượng của chuyển động đối với khối tâm. Nó như nhau với mọi điểm $O$. @fig:l-orbital-and-spin vẽ hai phần này cho Trái Đất.

::: figure fig:l-orbital-and-spin {fig=m1-09-l-orbital-and-spin width=1}
Mômen động lượng của Trái Đất đối với Mặt Trời là tổng của hai phần. Phần quỹ đạo $\mathbf{R}_\mathrm{cm}\times M\mathbf{v}_\mathrm{cm}$ đến từ chuyển động của tâm Trái Đất quanh Mặt Trời. Phần riêng $\mathbf{L}_{\text{cm}}$ đến từ sự quay của Trái Đất quanh trục của nó, trục này nghiêng $23{,}4^\circ$. Các mũi tên không vẽ theo tỉ lệ: phần quỹ đạo lớn hơn $4{,}5\times10^{6}$ lần.
:::

Phần riêng có định lí của riêng nó. @exr:cm-torque-derivation yêu cầu bạn chứng tỏ rằng
$$ \frac{\mathrm{d}\mathbf{L}_{\text{cm}}}{\mathrm{d}t} = \boldsymbol{\tau}_{\text{cm}}^{\text{ext}} , $$ {#eq:torque-l-cm}
trong đó mômen lực được lấy đối với khối tâm, ngay cả khi khối tâm có gia tốc. Như vậy, chuyển động của một vật bị ném có thể tách thành hai bài toán dễ. Khối tâm chuyển động như một hạt dưới tác dụng của hợp ngoại lực (@der:cm-motion), và mômen động lượng riêng chỉ thay đổi dưới tác dụng của mômen lực đối với khối tâm. Trọng lực trong một trường đều tác dụng như thể đặt tại khối tâm và không tạo ra mômen nào đối với khối tâm. Một vận động viên nhảy cầu, một con mèo hay một cái búa bị ném giữ nguyên mômen động lượng riêng của nó từ lúc rời mặt đất đến lúc chạm đất.

## Vật rắn quay quanh một trục cố định

Chương 8 mô tả chuyển động quay của một vật rắn quanh một trục cố định bằng [[angular-velocity>]] $\omega$ và [[moment-of-inertia]] $I$. Chọn trục quay làm trục $z$. Hạt $i$ ở cách trục một khoảng $d_i$ và chuyển động trên một đường tròn với tốc độ $d_i\omega$, theo phương vuông góc với bán kính của đường tròn. Mômen động lượng của nó đối với trục là $m_i d_i^2\omega$. Cộng theo tất cả các hạt:
$$ L_z = \left(\sum_i m_i d_i^2\right)\omega = I\omega . $$ {#eq:l-i-omega}
Kết hợp với @eq:torque-angular-momentum-system, $\tau_z^{\text{ext}} = \mathrm{d}L_z/\mathrm{d}t = I\,\mathrm{d}\omega/\mathrm{d}t$ khi $I$ không đổi. Đây là định luật của chuyển động quay ở Chương 8, giờ được suy ra từ định luật 2 Newton cho các hạt. @eq:l-i-omega chỉ cho thành phần $z$ của $\mathbf{L}$. Với một vật đối xứng quanh trục của nó, như một bánh xe hay một cái đĩa, các thành phần khác bằng không và $\mathbf{L} = I\boldsymbol{\omega}$. Mục 9.5 đưa ra một vật mà các thành phần đó khác không.

::: example ex:earth-spin-l (Mômen động lượng riêng của Trái Đất)
Mômen quán tính của Trái Đất đối với trục của nó là $I_\mathrm{E} = \qty{8.03e37}{kg m^2}$ [@yoder1995]. Trái Đất quay một vòng trong một [ngày sao]{.idx}, $T = \qty{86164}{s}$. Tìm mômen động lượng riêng của Trái Đất và so sánh với mômen động lượng quỹ đạo ở @ex:earth-orbital-l.

*Ước lượng.* $\omega \approx 2\pi/\qty{9e4}{s} \approx \qty{7e-5}{rad/s}$, nên $L_\mathrm{cm} \approx \qty{8e37}{kg m^2}\times\qty{7e-5}{rad/s} \approx \qty{6e33}{kg m^2/s}$.

*Lời giải.* $\omega = 2\pi/T = \qty{7.292e-5}{rad/s}$, và
$$ L_\mathrm{cm} = I_\mathrm{E}\omega = \qty{8.03e37}{kg m^2}\times\qty{7.292e-5}{rad/s} = \qty{5.86e33}{kg m^2/s} . $$
Tỉ số giữa mômen động lượng quỹ đạo và mômen động lượng riêng là
$$ \frac{\qty{2.66e40}{kg m^2/s}}{\qty{5.86e33}{kg m^2/s}} = 4.5\times10^{6} . $$

*Kiểm tra.* Một quả cầu đồng chất có cùng khối lượng, $M_\mathrm{E} = \qty{5.97e24}{kg}$, và cùng bán kính, $R_\mathrm{E} = \const[3]{R_E_mean}$, sẽ có $\tfrac25 M_\mathrm{E} R_\mathrm{E}^2 = \qty{9.7e37}{kg m^2}$. Trái Đất thật có mômen quán tính nhỏ hơn, $0{,}33\,M_\mathrm{E} R_\mathrm{E}^2$ thay cho $0{,}40\,M_\mathrm{E} R_\mathrm{E}^2$, vì lõi sắt của nó dồn nhiều khối lượng hơn về gần tâm.
:::

## Quay nhanh hơn mà không cần mômen lực

Khi mômen ngoại lực đối với trục quay bằng không, $I\omega$ không đổi. Một vật thay đổi mômen quán tính từ $I_1$ sang $I_2$ sẽ thay đổi vận tốc góc từ $\omega_1$ sang
$$ \omega_2 = \frac{I_1}{I_2}\,\omega_1 . $$ {#eq:i-omega-constant}
Mômen quán tính nhỏ hơn thì vật quay nhanh hơn, như @fig:skater-arms cho thấy với vận động viên trượt băng ở đầu mục.

::: figure fig:skater-arms {fig=m1-09-skater-arms width=1 interactive=skater-arms}
Một vận động viên trượt băng nhìn từ trên xuống khi dang tay (a) và khi thu tay (b), cùng đồ thị vận tốc góc của cô theo thời gian (c). Cô thu tay vào trong khoảng từ $t = \qty{1.0}{s}$ đến $t = \qty{1.5}{s}$. Mômen quán tính của cô giảm từ $\qty{3.5}{kg m^2}$ xuống $\qty{1.2}{kg m^2}$, và vận tốc góc của cô tăng lên cùng một hệ số. Tích $I\omega$, đường màu xám, không thay đổi. Trên trang web, bạn đặt vị trí hai tay của cô, và $\omega$ thay đổi theo.
:::

::: example ex:skater-spin (Vận động viên trượt băng thu tay)
Một vận động viên trượt băng dang tay và quay với tần số $f_1 = \qty{1.5}{Hz}$, tức một vòng rưỡi mỗi giây. Mômen quán tính của cô đối với trục thẳng đứng là $I_1 = \qty{3.5}{kg m^2}$. Cô thu hai tay và một chân vào, và mômen quán tính của cô trở thành $I_2 = \qty{1.2}{kg m^2}$. Tìm tốc độ quay mới của cô.

*Ước lượng.* $I$ giảm khoảng 3 lần, nên tốc độ quay tăng lên khoảng 4,5 vòng mỗi giây.

*Lời giải.* Mặt băng gần như không tạo ra mômen lực nào đối với trục thẳng đứng, nên $I_1\omega_1 = I_2\omega_2$. Vận tốc góc là $\omega = 2\pi f$, nên tần số quay cũng tuân theo cùng quy tắc:
$$ f_2 = \frac{I_1}{I_2}\,f_1 = \frac{\qty{3.5}{kg m^2}}{\qty{1.2}{kg m^2}}\times\qty{1.5}{Hz} = \qty{4.4}{Hz} . $$
*Kiểm tra.* Tốc độ quay tăng khi $I$ giảm, đúng như phải thế. Các vận động viên nhanh nhất đạt khoảng 5 vòng mỗi giây khi xoay người thật gọn.
:::

Một vận động viên nhảy cầu dùng cùng quy tắc đó khi ở trên không, đối với trục nằm ngang đi qua khối tâm của cô. Trọng lực không tạo ra mômen nào đối với khối tâm, nên mômen động lượng riêng được giữ cố định từ lúc chân cô rời ván nhảy. @fig:diver-tuck cho thấy kết quả.

::: estimate est:diver-tuck (Vận động viên nhảy cầu co người)
Mô hình hóa một vận động viên nhảy cầu đang duỗi thẳng, có khối lượng $m = \qty{60}{kg}$ và chiều cao $\ell = \qty{1.7}{m}$, như một thanh mảnh. Đối với trục nằm ngang đi qua tâm, mômen quán tính của cô là $I_1 = \tfrac{1}{12}m\ell^2 = \qty{14}{kg m^2}$. Khi co người thật gọn, cô là một quả cầu bán kính khoảng $r = \qty{0.38}{m}$, và mômen quán tính của cô vào khoảng $I_2 = \tfrac25 m r^2 = \qty{3.5}{kg m^2}$. Việc co người làm cô quay nhanh hơn khoảng $I_1/I_2 = 4$ lần. Một cú nhảy mà khi duỗi thẳng chỉ cho nửa vòng lộn thì khi co người cho hai vòng lộn.
:::

::: figure fig:diver-tuck {fig=m1-09-diver-tuck width=1}
Một vận động viên nhảy cầu rời ván nhảy với một chuyển động quay chậm, co người lại, rồi duỗi ra trước khi xuống nước. Khối tâm của cô, chấm tròn, chuyển động trên một parabol. (a) Đường bay; vận động viên được vẽ bằng 0,4 kích thước thật. (b) Vận tốc góc của cô lớn hơn khoảng bốn lần khi co người. Mômen động lượng riêng $I\omega$ của cô giữ nguyên trong suốt đường bay.
:::

::: check chk:conservation-of-l
1. Hai quả cầu giống nhau gắn trên một thanh nhẹ quay quanh tâm của thanh. Một lò xo kéo chúng từ khoảng cách $\qty{0.40}{m}$ vào khoảng cách $\qty{0.20}{m}$ tính từ tâm. $\omega$ thay đổi bao nhiêu lần?
2. Một ngôi sao có bán kính bằng bán kính Mặt Trời, $\const[2]{R_sun}$, quay một vòng trong 25 ngày. Nó co lại thành một sao neutron bán kính $\qty{10}{km}$ mà không mất khối lượng. Coi cả hai là quả cầu đồng chất. Chu kì mới là bao nhiêu?
3. Các nội lực của một hệ triệt tiêu nhau trong động lượng nhờ định luật 3. Chúng cần thêm điều kiện gì để triệt tiêu nhau trong mômen động lượng?
4. Một cái búa bị ném quay quanh khối tâm của nó, trong khi khối tâm chuyển động trên một parabol. Phần nào của mômen động lượng của nó đối với bàn tay người ném không đổi trong suốt đường bay?
:::
