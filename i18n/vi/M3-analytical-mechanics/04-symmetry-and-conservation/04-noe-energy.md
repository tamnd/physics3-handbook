---
title: Thời gian lúc nào cũng như nhau
source: content/M3-analytical-mechanics/04-symmetry-and-conservation/04-noe-energy.md
source_hash: "52c048c2"
translator: agent:m1ch12
reviewed_by: ""
---

Một thí nghiệm làm hôm nay cho cùng kết quả như hôm qua, nếu xung quanh nó không có gì thay đổi. Phép dời trong không gian giữ động lượng, và phép quay giữ mômen động lượng. Một phép dời theo thời gian giữ cái gì? Câu trả lời là một đại lượng gần với năng lượng, nhưng không phải lúc nào cũng bằng nó. Hạt cườm trên vòng quay của @sec:lag-turning-hoop cho thấy sự khác nhau đó.

## Hàm năng lượng

Xét một hàm Lagrange $\mathcal{L}(q, \dot q, t)$ với số tọa độ bất kì, và theo dõi giá trị của nó dọc theo một chuyển động. Theo quy tắc đạo hàm hàm hợp

$$ \frac{\mathrm{d}\mathcal{L}}{\mathrm{d}t} = \sum_j\Bigl(\frac{\partial\mathcal{L}}{\partial q_j}\dot q_j + \frac{\partial\mathcal{L}}{\partial\dot q_j}\ddot q_j\Bigr) + \frac{\partial\mathcal{L}}{\partial t} . $$

Theo @eq:noe-lagrange-p, $\partial\mathcal{L}/\partial q_j = \dot p_j$, nên theo quy tắc đạo hàm của tích, biểu thức trong ngoặc là tốc độ biến thiên của $p_j\dot q_j$. Chuyển nó sang vế trái. Với **hàm năng lượng**

$$ h = \sum_j \dot q_j\frac{\partial\mathcal{L}}{\partial\dot q_j} - \mathcal{L} , $$ {#eq:noe-energy-function}

kết quả là

$$ \frac{\mathrm{d}h}{\mathrm{d}t} = -\frac{\partial\mathcal{L}}{\partial t} . $$ {#eq:noe-energy-rate}

Nếu thời gian không có mặt trong $\mathcal{L}$, thì $h$ không đổi. Đây là sự giống nhau của thời gian: một hàm Lagrange không chứa $t$ cho cùng các phương trình bất kể chuyển động bắt đầu lúc nào.

## Khi hàm năng lượng là năng lượng

Với một hạt trong tọa độ Descartes, $\mathcal{L} = \tfrac12 m\dot x^2 - U(x)$ cho $h = m\dot x^2 - \tfrac12 m\dot x^2 + U = \tfrac12 m\dot x^2 + U$, là năng lượng. Điều này cũng đúng trong mọi hệ tọa độ, miễn là các liên kết không chuyển động. Khi đó mỗi vận tốc là một tổng các số hạng, mỗi số hạng chứa một $\dot q_j$, và $K$ gồm các tích của hai tốc độ biến thiên: $K = \tfrac12\sum_{jk} a_{jk}(q)\,\dot q_j\dot q_k$. Nhân đôi mọi tốc độ biến thiên thì $K$ lớn gấp bốn, và điều này cho $\sum_j \dot q_j\,\partial K/\partial\dot q_j = 2K$ (@exr:noe-euler-k). Vậy

$$ h = 2K - (K - U) = K + U \qquad \text{(liên kết cố định)} . $$

Khi một liên kết chuyển động, vị trí $\mathbf{r}$ phụ thuộc cả $t$ lẫn $q$. Khi đó vận tốc có một phần không chứa $\dot q$, và $K$ tách thành ba mảnh: $K_2$ chứa hai tốc độ biến thiên, $K_1$ chứa một, và $K_0$ không chứa cái nào. Cùng lập luận đó cho

$$ h = K_2 - K_0 + U . $$ {#eq:noe-h-split}

Số hạng $K_1$ biến mất, còn $K_0$ đi vào với dấu trừ. Hàm năng lượng là năng lượng chỉ khi $K_1$ và $K_0$ bằng không.

## Hạt cườm trên vòng quay

Với hạt cườm của @eq:lag-hoop, $K_2 = \tfrac12 mR^2\dot\theta^2$ và $K_0 = \tfrac12 mR^2\Omega^2\sin^2\theta$, do chuyển động quay. Vậy

$$ h = \tfrac12 mR^2\dot\theta^2 - \tfrac12 mR^2\Omega^2\sin^2\theta - mgR\cos\theta = \tfrac12 mR^2\dot\theta^2 + U_\mathrm{eff}(\theta) , $$ {#eq:noe-hoop-h}

là hằng số mà @sec:lag-turning-hoop đã tìm từ phương trình chuyển động. Thời gian không có mặt trong @eq:lag-hoop, dù vòng quay, nên $h$ được giữ. Năng lượng $E = K + U$ có $+K_0$ ở chỗ $h$ có $-K_0$:

$$ E - h = mR^2\Omega^2\sin^2\theta = \Omega L_z , $$ {#eq:noe-hoop-e-h}

với $L_z = mR^2\Omega\sin^2\theta$ là mômen động lượng của hạt cườm đối với trục. Khi hạt cườm leo ra xa trục, $L_z$ tăng. Động cơ phải cung cấp một mômen lực để giữ tốc độ quay, và nó sinh công $\Omega\,\Delta L_z$, làm $E$ tăng.

::: example ex:noe-hoop-energy (Năng lượng do động cơ đưa vào)
*Bài toán.* Một hạt cườm \qty{5.0}{g} nằm trên một vòng bán kính $R = \qty{0.12}{m}$ quay với tốc độ góc $\Omega = \qty{12}{rad/s}$ quanh đường kính thẳng đứng của nó. Nó được thả không vận tốc trên vòng ở góc $20^\circ$ tính từ đáy. Tìm $h$, góc mà nó quay đầu, năng lượng ở cả hai góc, và công động cơ sinh ra trong khoảng đó.

*Lời giải.* Ở đây $\tfrac12 mR^2\Omega^2 = \qty{5.18}{mJ}$ và $mgR = \qty{5.89}{mJ}$. Lúc đầu $\dot\theta = 0$, nên @eq:noe-hoop-h cho $h = -(\qty{5.18}{mJ})\sin^2 20^\circ - (\qty{5.89}{mJ})\cos 20^\circ = \qty{-6.14}{mJ}$. Hạt cườm quay đầu ở chỗ $\dot\theta = 0$ lần nữa, tại góc kia mà ở đó $U_\mathrm{eff} = h$. Giải ra được $78{,}7^\circ$, gần ngang tâm vòng. Năng lượng là $E = h + mR^2\Omega^2\sin^2\theta$: ở $20^\circ$ nó bằng \qty{-4.92}{mJ}, và ở $78{,}7^\circ$ nó bằng \qty{+3.83}{mJ}. Động cơ đưa vào \qty{8.76}{mJ} trên đường đi ra, và lấy lại lượng đó trên đường đi vào.

*Kiểm tra.* Tốc độ quay lớn hơn $\Omega_\mathrm{c} = \sqrt{g/R} = \qty{9.04}{rad/s}$, nên hõm của $U_\mathrm{eff}$ ở $\cos\theta_\mathrm{b} = g/(R\Omega^2)$, $\theta_\mathrm{b} = 55{,}4^\circ$. Hạt cườm dao động quanh nó, giữa $20^\circ$ và $78{,}7^\circ$, đúng như phải thế. Tại $\theta_\mathrm{b}$, $h = \tfrac12 mR^2\dot\theta^2 + U_\mathrm{eff}(\theta_\mathrm{b})$ cho $\dot\theta = \qty{4.46}{rad/s}$, tức tốc độ \qty{0.54}{m/s} dọc theo dây.
:::

::: figure fig:noe-hoop-energy {fig=m3-04-hoop-energy interactive=noe-hoop width=0.97}
Hạt cườm của @ex:noe-hoop-energy, tính bằng máy trong \qty{1.6}{s}. (a) Góc $\theta$ của nó, dao động giữa $20^\circ$ và $78{,}7^\circ$ trong \qty{0.79}{s}. (b) Hàm năng lượng $h$, nằm ngang ở \qty{-6.14}{mJ}, và năng lượng $E$, leo lên \qty{3.83}{mJ} rồi rơi trở lại khi động cơ sinh công rồi lấy công đó lại.
:::

Trong phiên bản chuyển động của @fig:noe-hoop-energy, bạn đặt tốc độ góc của vòng. Dưới \qty{9.18}{rad/s} hạt cườm dao động qua đáy, còn trên \qty{9.33}{rad/s} nó leo ra xa trục. Ở giữa hai mức đó nó trượt vào phía trục. Trong mọi trường hợp $h$ giữ nguyên còn $E$ thay đổi.

Quy tắc của @sec:noe-cyclic và quy tắc này trông khác nhau, nhưng chúng có chung một dạng. Ở đó một tọa độ vắng mặt trong $\mathcal{L}$, và động lượng của nó được giữ. Ở đây thời gian vắng mặt, và $h$ được giữ. Chương 9 làm cho sự giống nhau này chính xác: $h$ viết theo các động lượng là hàm Hamilton, và thời gian đi cặp với nó như $q_j$ đi cặp với $p_j$.

## Cách chọn tọa độ là quan trọng

Thời gian có mặt trong $\mathcal{L}$ hay không phụ thuộc vào tọa độ, như với tọa độ cyclic. Một hạt tự do nhìn từ một hệ chuyển động với vận tốc không đổi $\mathbf{u}$ có $\mathbf{r} = \mathbf{r}' + \mathbf{u}t$. Trong tọa độ chuyển động, $\mathcal{L} = \tfrac12 m(\dot{\mathbf{r}}' + \mathbf{u})^2$, không chứa $t$, nên $h' = \tfrac12 m\dot{\mathbf{r}}'^2 - \tfrac12 mu^2$ được giữ. Năng lượng trong hệ mặt đất, $\tfrac12 m\dot{\mathbf{r}}^2$, cũng được giữ. Hai hằng số này khác nhau, và không cái nào sai: mỗi cái là hàm năng lượng của hệ tọa độ của nó.

Khi $t$ có mặt, $h$ thay đổi với tốc độ @eq:noe-energy-rate. Một con lắc có điểm treo do động cơ đẩy lên đẩy xuống có $t$ trong hàm Lagrange, và dao động của nó có thể lớn dần, như khi một đứa trẻ nhún xích đu. Khi đó cả $h$ lẫn năng lượng đều không được giữ.

::: check chk:noe-energy
1. Tìm $h$ với $\mathcal{L} = \tfrac12 ml^2\dot\theta^2 + mgl\cos\theta$. Nó có phải là năng lượng không?
2. Với một hạt trong tọa độ cực, $\mathcal{L} = \tfrac12 m(\dot r^2 + r^2\dot\phi^2) - U(r)$. Chứng tỏ rằng $h = K + U$.
3. Một hạt cườm trên vòng của @ex:noe-hoop-energy nằm yên trên vòng tại $\theta_\mathrm{b} = 55{,}4^\circ$. Tìm $h$ và $E$. Cái nào thay đổi nếu hạt cườm bị đẩy nhẹ?
4. Với vòng quay, cái nào trong $K_1$, $K_0$ khác không? Mỗi cái có nghĩa gì?
:::
