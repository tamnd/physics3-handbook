---
title: Neutron của Shull đi qua một khe
source: content/Q1-modern-physics/12-wave-packets/06-wpk-neutron-slit.md
source_hash: "5567b031"
translator: agent
reviewed_by: ""
---

Mục 3 đã cho thấy một khe rộng $a$ làm động lượng của các hạt đi qua nó trải ra cỡ $h/a$ (@eq:wpk-slit). Với ánh sáng, đó là sự loe ra quen thuộc của chùm sáng sau một khe. Năm 1969, Clifford Shull công bố một phép thử quy tắc này với neutron, những hạt có khối lượng mà trong đời thường không ai gọi là sóng. Các góc chỉ cỡ vài giây cung, và muốn đo chúng phải có một máy quang phổ đặc biệt. Mục này kể lại phép thử của ông và một phép thử sau đó với neutron chậm hơn.

## Các góc cần đo

Một neutron có bước sóng $\lambda$ đi qua một khe rộng $a$ sẽ bay ra theo các hướng trải trên những góc cỡ $\lambda/a$. Với neutron chậm từ lò phản ứng, $\lambda$ cỡ vài phần mười nanômét. Khó làm được một khe hẹp hơn vài micrômét, nên $\lambda/a$ cỡ $10^{-4}$ rad. Một giây cung, viết là $1''$, bằng $1/3600$ độ, tức là $\qty{4.848e-6}{rad}$. Như vậy độ trải cỡ vài chục giây cung.

::: example ex:wpk-neutron-slit (Neutron qua một khe rộng 5 micrômét)
Các neutron có $\lambda = \qty{0.443}{nm}$ đi qua một khe rộng $a = \qty{5.0}{\micro m}$. Tìm tốc độ của chúng, góc của những chỗ tối đầu tiên và độ trải của tốc độ theo phương ngang.

Tốc độ là $v = h/(m_\mathrm{n}\lambda) = \qty{6.626e-34}{J.s}/(\qty{1.675e-27}{kg} \times \qty{4.43e-10}{m}) = \qty{893}{m/s}$. Theo @eq:wpk-slit, những chỗ tối đầu tiên nằm ở
$$
\theta_1 = \frac{\lambda}{a} = \frac{\qty{4.43e-10}{m}}{\qty{5.0e-6}{m}} = \qty{8.86e-5}{rad} = 18.3''.
$$
Động lượng theo phương ngang trải ra cỡ $p\theta_1 = h/a$, nên tốc độ theo phương ngang trải ra cỡ $h/(m_\mathrm{n}a) = \qty{0.079}{m/s}$. Một neutron bay dọc chùm với tốc độ 893 m/s nhận thêm một tốc độ ngang cỡ 8 cm/s do khe gây ra. Cách khe một mét, hai chỗ tối cách nhau $2\theta_1 \times \qty{1}{m} = \qty{0.18}{mm}$.
:::

Một chùm được làm song song bằng hai khe đặt cách nhau một mét không thể cho thấy điều này. Các hướng của chính chùm ấy đã trải trên nhiều giây cung, trừ khi hai khe hẹp bằng khe cần thử, và khi đó gần như không neutron nào lọt qua. Thay vào đó, Shull dùng sự phản xạ neutron trên các tinh thể hoàn hảo, cách này chọn hướng sắc nét hơn nhiều.

## Máy quang phổ của Shull

Một tinh thể silic hoàn hảo chỉ phản xạ neutron có một bước sóng khi chúng tới lệch góc Bragg không quá vài giây cung, @eq:xry-bragg. Hai tinh thể như vậy với các mặt mạng song song tạo thành một máy quang phổ hai tinh thể, @fig:wpk-shull-setup. Tinh thể thứ nhất gửi đi một chùm có các hướng nằm trong phạm vi vài giây cung. Tinh thể thứ hai chỉ phản xạ một neutron vào đầu dò nếu hướng của nó khớp với vị trí đặt tinh thể, sai lệch không quá vài giây cung. Xoay tinh thể thứ hai những góc nhỏ $\varepsilon$ và đếm ở mỗi vị trí, ta được độ trải của các hướng trong chùm.

::: figure fig:wpk-shull-setup {fig=q1-12-shull-setup width=1}
Máy quang phổ hai tinh thể của Shull, nhìn từ trên xuống, không theo tỉ lệ. Tinh thể silic thứ nhất phản xạ một chùm neutron có $\lambda = \qty{0.443}{nm}$, với các hướng sắc nét tới vài giây cung. Khe đặt giữa hai tinh thể làm chùm loe ra. Tinh thể thứ hai, xoay một góc nhỏ $\varepsilon$, chỉ phản xạ những neutron có một hướng vào đầu dò. Hình quạt sau khe được vẽ rộng hơn thực tế rất nhiều.
:::

Khi không có khe trên đường đi của chùm, số đếm theo $\varepsilon$ tạo thành một đỉnh hẹp, đó là độ rộng của dụng cụ. Một khe đặt giữa hai tinh thể làm đỉnh rộng ra, và phần rộng thêm chính là độ trải do khe gây ra. Tinh thể thứ hai đo hướng, nên nó đọc trực tiếp phân bố của $p_y$. Không cần một màn đặt xa phía sau khe.

::: experiment xp:wpk-shull (Khe đơn cho neutron của Shull, 1969)
Clifford Shull cho neutron có $\lambda = \qty{0.443}{nm}$ đi qua các khe rộng từ $\qty{4.1}{\micro m}$ đến $\qty{21}{\micro m}$ [@shull1969]. Mép các khe làm bằng gađolini, chất hấp thụ mạnh neutron chậm, nên không neutron nào lọt qua mép. Hai tinh thể là silic hoàn hảo, phản xạ trên các mặt (111). Ông thấy mỗi khe đều làm chùm rộng ra, tới cỡ $20''$ với khe hẹp nhất, và phần rộng thêm khớp với độ rộng tính theo lí thuyết nhiễu xạ.
:::

## Độ rộng theo bề rộng của khe

Với góc nhỏ, một khe đặt trong sóng phẳng cho hình ảnh ở xa của F4 (@eq:ftr-slit),
$$
I(\theta) = I_0\left(\frac{\sin u}{u}\right)^2, \qquad u = \frac{\pi a\theta}{\lambda},
$$ {#eq:wpk-slit-pattern}
với các điểm không đầu tiên tại $\theta = \pm\lambda/a$. Bề rộng toàn phần ở nửa chiều cao của đỉnh trung tâm là
$$
\Delta\theta = 0.886\,\frac{\lambda}{a}.
$$ {#eq:wpk-slit-width}
Quy tắc này đúng với góc nhỏ, với khe rộng hơn $\lambda$, và với sóng tới phẳng trên toàn bộ bề rộng của khe. Với các khe của Shull, nó cho $\Delta\theta = 3{,}9''$ ở khe $\qty{21}{\micro m}$ và $19{,}7''$ ở khe $\qty{4.1}{\micro m}$, @fig:wpk-shull-widths. Khe hẹp nhất cho độ trải lớn nhất, cỡ $20''$ như Shull đã đo.

::: figure fig:wpk-shull-widths {fig=q1-12-shull-widths width=1}
Độ trải tính được của neutron có $\lambda = \qty{0.443}{nm}$ sau một khe đơn, @eq:wpk-slit-width. (a) Hình ảnh nhiễu xạ theo góc với khe hẹp nhất và khe rộng nhất của Shull, mỗi đường được chia tỉ lệ để đỉnh bằng 1. (b) Bề rộng toàn phần ở nửa chiều cao theo bề rộng của khe. Hai chấm đánh dấu hai đầu của dải bề rộng các khe của Shull.
:::

Tích của hai độ rộng không phụ thuộc vào khe. Với $p_y = p\theta$ và $p = h/\lambda$, @eq:wpk-slit-width trở thành
$$
a\,\Delta p_y = 0.886\,h,
$$
trong đó $\Delta p_y$ là bề rộng toàn phần ở nửa chiều cao của đỉnh trung tâm của $p_y$. Khe hẹp đi một nửa thì độ trải rộng gấp đôi. Đây là các bề rộng toàn phần ở nửa chiều cao, không phải các độ lệch chuẩn của @thm:wpk-heisenberg. Độ lệch chuẩn của hình ảnh @eq:wpk-slit-pattern là vô hạn, vì các đỉnh phụ chỉ giảm theo $1/\theta^2$. Vì vậy khe kiểm tra sự đánh đổi giữa hai độ rộng, chứ không kiểm tra hằng số $\hbar/2$.

Mép bằng gađolini quyết định ý nghĩa của phép thử. Neutron nào chạm mép đều bị hấp thụ, nên những neutron tới được đầu dò đã đi qua mà không va chạm. Độ trải không đến từ những cú đẩy của hai má khe. Nó đến từ bề rộng của sóng trong khe. Ngay cả hình ảnh của khe rộng nhất cũng cho thấy sóng của mỗi neutron kết hợp trên ít nhất $\qty{21}{\micro m}$ [@shull1969].

## Neutron chậm hơn, hình ảnh rộng hơn

Góc tăng theo bước sóng. Trong những năm 1980, Roland Gähler, Anton Zeilinger, Shull và các cộng sự dùng neutron có bước sóng cỡ $\qty{2}{nm}$ từ nguồn lạnh của lò phản ứng thuộc Viện Laue-Langevin ở Grenoble [@zeilinger1988]. Một khe rộng $\qty{20}{\micro m}$ xác định chùm. Khe cần thử đặt cách đó $\qty{5}{m}$, và một khe thứ hai rộng $\qty{20}{\micro m}$, đặt sau nó $\qty{5}{m}$, được dịch ngang qua hình ảnh. Khi đó một khe rộng $\qty{0.1}{mm}$ cho những chỗ tối đầu tiên cách giữa $\lambda L/a = \qty{0.1}{mm}$, gấp năm lần bề rộng của khe quét.

Họ đo hình ảnh của các khe đơn và của một khe kép, với đầy đủ các đỉnh phụ và vân. Các hình ảnh khớp đến từng chi tiết với phép tính theo lí thuyết sóng [@zeilinger1988]. Sự đánh đổi giữa bề rộng của khe và độ trải của động lượng sau khe đúng với neutron như với ánh sáng, chủ đề của bài thí nghiệm ở Mục 7.

::: check chk:wpk-neutron-slit
1. Shull thay một khe $\qty{21}{\micro m}$ bằng một khe $\qty{4.1}{\micro m}$. Độ trải tính được tăng lên bao nhiêu lần?
2. Vì sao Shull đo hướng bằng một tinh thể thay vì một màn đặt sau khe?
3. Vì sao khe kiểm tra tích của hai độ rộng nhưng không kiểm tra hằng số $\hbar/2$?
:::
