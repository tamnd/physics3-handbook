---
title: Hệ thức Heisenberg
source: content/Q1-modern-physics/12-wave-packets/03-wpk-heisenberg.md
source_hash: "14d629d9"
translator: agent
reviewed_by: ""
---

Mục 2 tìm ra một giới hạn cho mọi sóng và biến đổi Fourier của nó. Với sóng vật chất, số sóng chính là động lượng, và giới hạn ấy trở thành một khẳng định về hạt. Mục này phát biểu nó cùng các điều kiện, nói rõ hai độ rộng có nghĩa gì, rồi áp dụng nó cho một hạt đi qua một khe.

## Từ số sóng sang động lượng

Một sóng phẳng có số sóng $k$ thì có động lượng $p_x = \hbar k$ theo trục $x$ (@eq:wpk-hbar). Vậy mật độ $|\phi(k)|^2$ là phân bố của động lượng, và độ lệch chuẩn của nó là $\Delta p_x = \hbar\,\Delta k$. Nhân hai vế của @eq:wpk-width-bound với $\hbar$.

::: theorem thm:wpk-heisenberg (Hệ thức bất định giữa vị trí và động lượng) {lean="none: follows from the width relation with p = hbar k; the general form for two observables is a target of Q2 that is not written yet"}
Chuẩn bị nhiều bản sao của một hạt ở cùng một trạng thái $\psi$. Đo vị trí $x$ trên một số bản sao, và đo động lượng $p_x$ theo cùng trục ấy trên các bản sao còn lại. Độ lệch chuẩn của hai tập kết quả thoả mãn
$$
\Delta x\,\Delta p_x \geq \frac{\hbar}{2},
$$ {#eq:wpk-heisenberg}
dấu bằng chỉ xảy ra với một bó sóng Gauss. Điều tương tự đúng cho $y$ với $p_y$ và cho $z$ với $p_z$.
:::

Đây là **hệ thức bất định giữa vị trí và động lượng**. Các điều kiện của nó rất quan trọng. Hai độ rộng là độ lệch chuẩn, không phải nửa độ rộng hay sai số của một đồng hồ đo. Chúng thuộc về một trạng thái, được chuẩn bị nhiều lần theo cùng một cách. Chúng nói về cùng một phương. Không có giới hạn nào cho $\Delta x\,\Delta p_y$: một hạt có thể đồng thời có vị trí sắc nét theo $x$ và động lượng sắc nét theo $y$.

E. H. Kennard chứng minh hệ thức ở dạng này vào năm 1927, với độ lệch chuẩn và hằng số $\hbar/2$ [@kennard1927]. Vài tháng trước đó, Heisenberg đã viết nó dưới dạng $\Delta x\,\Delta p \sim h$, với các độ rộng mà ông không định nghĩa chính xác [@heisenberg1927]. Năm 1929, H. P. Robertson mở rộng nó cho hai đại lượng bất kì mà thứ tự đo chúng có ảnh hưởng tới kết quả [@robertson1929]. **Nguyên lí bất định** là phát biểu tổng quát: một số cặp đại lượng, như $x$ và $p_x$, không thể cùng có giá trị sắc nét trong bất kì trạng thái nào. Q2 suy ra dạng của Robertson, còn Mục 5 gặp cặp năng lượng và thời gian.

::: example ex:wpk-atom-electron (Một electron trong nguyên tử)
Một nguyên tử có kích thước khoảng $\qty{0.1}{nm}$. Lấy $\Delta x = \qty{0.10}{nm}$ cho một electron trong đó. Tìm độ trải nhỏ nhất của động lượng và của tốc độ của nó.

Theo @eq:wpk-heisenberg,
$$
\Delta p_x \geq \frac{\hbar}{2\Delta x} = \frac{\qty{1.0546e-34}{J.s}}{2 \times \qty{1.0e-10}{m}} = \qty{5.27e-25}{kg.m/s}.
$$
Tốc độ trải ra ít nhất $\Delta p_x/m_\mathrm{e} = \qty{5.8e5}{m/s}$, khoảng 600 km/s. Electron trên quỹ đạo thứ nhất của Bohr chuyển động với tốc độ $\alpha c = \qty{2.19e6}{m/s}$, chưa đến bốn lần lớn hơn. Trung bình của $p_x^2$ ít nhất bằng $(\Delta p_x)^2$, nên động năng theo $x$ ít nhất là $(\Delta p_x)^2/(2m_\mathrm{e}) = \qty{0.95}{eV}$. Một electron bị giữ trong nguyên tử phải chuyển động, với năng lượng cỡ một electronvolt. Mục 5 biến điều này thành một ước lượng kích thước của nguyên tử hiđrô.
:::

## Các độ rộng có nghĩa gì

Hệ thức này thường được hiểu như một khẳng định về sai số: ta không thể đo vị trí mà không đẩy hạt đi. @eq:wpk-heisenberg không nói như vậy. Mỗi lần đo $x$ riêng lẻ có thể sắc nét đến mức máy dò cho phép. Một máy dò có độ phân giải $\qty{0.001}{nm}$ xác định mỗi vị trí với độ chính xác ấy. Với một bó sóng có $\Delta x = \qty{0.1}{nm}$, các kết quả của nó vẫn phân tán cỡ $\qty{0.1}{nm}$ từ bản sao này sang bản sao khác. Sự phân tán thuộc về trạng thái, không thuộc về máy dò.

Vậy $\Delta x$ và $\Delta p_x$ là độ trải trên nhiều bản sao của một trạng thái. Hệ thức nói rằng không trạng thái nào, dù được chuẩn bị thế nào, có cả hai độ trải đều nhỏ. Một trạng thái có vị trí trải hẹp thì có động lượng trải rộng, cũng như một bó sóng ngắn có dải số sóng rộng. Trong cơ học lượng tử, giữa hai lần đo hạt không có vị trí và động lượng chính xác. Liệu có những giá trị chính xác ẩn bên dưới mà ta không biết không? Các phép kiểm tra bất đẳng thức Bell, được trình bày trong một tập sau, loại bỏ một lớp rộng các giá trị ẩn như thế.

## Kính hiển vi Heisenberg

Năm 1927, Heisenberg không lập luận bằng bó sóng. Ông hình dung một kính hiển vi quan sát một electron bằng ánh sáng có bước sóng ngắn $\lambda$, @fig:wpk-microscope [@heisenberg1927]. Một thấu kính mà từ electron nhìn vành của nó dưới nửa góc mở $\alpha$ phân giải được các chi tiết cỡ $\lambda/(2\sin\alpha)$ (so sánh với @eq:opi-microscope-limit). Vậy nó xác định vị trí theo $x$ tới cỡ
$$
\Delta x \approx \frac{\lambda}{2\sin\alpha}.
$$
Muốn được nhìn thấy, electron phải tán xạ ít nhất một photon vào thấu kính. Photon có động lượng $h/\lambda$, và nó có thể đi vào thấu kính ở bất cứ chỗ nào trong góc $\pm\alpha$. Vì thế động lượng của nó theo $x$ sau tán xạ không biết được, với độ bất định cỡ $2(h/\lambda)\sin\alpha$. Theo định luật bảo toàn động lượng, độ giật lùi của electron cũng bất định đúng bằng chừng ấy:
$$
\Delta p_x \approx \frac{2h\sin\alpha}{\lambda}, \qquad \Delta x\,\Delta p_x \approx h.
$$ {#eq:wpk-microscope}
Bước sóng ngắn hơn làm ảnh sắc nét hơn nhưng cú hích lớn hơn. Thấu kính rộng hơn cũng vậy. Tích của chúng vẫn ở gần $h$.

::: figure fig:wpk-microscope {fig=q1-12-microscope width=0.8}
Kính hiển vi của Heisenberg năm 1927, như ông hình dung. Một photon bước sóng $\lambda$ tán xạ trên electron rồi đi vào thấu kính, ở chỗ nào đó trong nửa góc mở $\alpha$. Thấu kính xác định $x$ tới cỡ $\lambda/(2\sin\alpha)$, nhưng hướng của photon, và do đó độ giật lùi của electron, chỉ biết được trong khoảng $\pm\alpha$.
:::

Lập luận ấy làm cho hệ thức trở nên cụ thể đối với Heisenberg và những người đọc ông. Nhưng nó cũng trộn lẫn hai ý. Niels Bohr chỉ cho Heisenberg thấy rằng giới hạn đến từ độ mở của thấu kính và từ các sóng trong đó. Heisenberg đã thêm một ghi chú vào bài báo của mình. Kính hiển vi mô tả cú hích mà một lần đo gây ra. @eq:wpk-heisenberg mô tả độ trải của một trạng thái, và nó đúng trước cả khi tiến hành bất kì phép đo nào. Mục 8 sẽ quay lại sự khác biệt này.

## Khe hẹp

Một khe hẹp cho thấy hệ thức hoạt động ra sao. Một chùm hạt có động lượng $p$ chuyển động theo trục $z$ tới một khe có độ rộng $a$ theo phương $y$, @fig:wpk-single-slit. Ngay sau khe, mỗi hạt đã đi qua nằm đâu đó trong bề rộng $a$, nên vị trí của nó theo $y$ được biết tới cỡ $a$. Trước khe, $p_y$ bằng không. Sau khe, các hạt toả ra thành một hình nhiễu xạ, với các chỗ tối đầu tiên ở $\sin\theta_1 = \lambda/a$ (@eq:ftr-slit). Phần lớn các hạt rơi vào đỉnh trung tâm, giữa $-\theta_1$ và $\theta_1$. Vì thế động lượng của chúng theo $y$ trải ra trong khoảng cỡ
$$
p_y \approx p\sin\theta_1 = \frac{h}{\lambda}\,\frac{\lambda}{a} = \frac{h}{a}, \qquad a\,p_y \approx h.
$$ {#eq:wpk-slit}
Khe hẹp hơn xác định $y$ tốt hơn nhưng làm động lượng trải rộng hơn. Bước sóng bị triệt tiêu, nên cùng một quy tắc đúng cho electron, neutron và photon.

::: figure fig:wpk-single-slit {fig=q1-12-single-slit width=1 interactive=wpk-slit}
Một khe hẹp có độ rộng $a$. (a) Một sóng phẳng của các hạt có động lượng $p$ đi qua khe và toả ra. Hình nhiễu xạ trên màn có các chỗ tối đầu tiên ở góc $\theta_1$, với $\sin\theta_1 = \lambda/a$. (b) Một hạt đi tới mép của đỉnh trung tâm có động lượng $p_y = p\sin\theta_1 = h/a$ theo bề rộng của khe.
:::

Với một khe có mép sắc, độ lệch chuẩn của $p_y$ bằng vô cùng. Các thuỳ bên của hình nhiễu xạ giảm theo $1/p_y^2$, giống như biến đổi Fourier của bó sóng vuông trong @sec:wpk-widths. Đó là lí do @eq:wpk-slit đo độ trải bằng chỗ tối đầu tiên, và vì sao nó có $h$ chứ không phải $\hbar/2$. Hằng số phụ thuộc vào thước đo độ rộng, còn sự đánh đổi thì không.

::: example ex:wpk-laser-slit (Ánh sáng laser qua một khe)
Một bút laser đỏ $\qty{650}{nm}$ chiếu qua một khe rộng $\qty{0.10}{mm}$ lên một bức tường cách xa $\qty{2.0}{m}$. Tìm động lượng của một photon, độ trải của $p_y$ theo @eq:wpk-slit, và khoảng cách giữa hai chỗ tối đầu tiên.

Động lượng là $p = h/\lambda = \qty{1.02e-27}{kg.m/s}$. Độ trải là $p_y \approx h/a = \qty{6.63e-30}{kg.m/s}$, tức là bằng $\lambda/a = 0{,}0065$ lần $p$. Các chỗ tối đầu tiên nằm ở $\theta_1 = \qty{6.5}{mrad}$ về hai phía. Trên tường, chúng cách nhau $2 \times \qty{2.0}{m} \times 0{,}0065 = \qty{26}{mm}$. Một khe hẹp bằng một nửa sẽ làm khoảng cách này tăng gấp đôi.
:::

::: check chk:wpk-heisenberg
1. Một electron có $\Delta x = \qty{1.0}{nm}$. Độ trải nhỏ nhất của tốc độ của nó bằng bao nhiêu?
2. Một hạt đi qua một khe hẹp theo phương $x$. Hệ thức có ngăn ta biết chính xác động lượng của nó theo $y$ không?
3. Một khe được thu hẹp từ $\qty{0.20}{mm}$ xuống $\qty{0.10}{mm}$. Bề rộng của đỉnh trung tâm trên tường thay đổi thế nào?
:::
