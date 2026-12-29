---
title: Tọa độ chuẩn
source: content/M3-analytical-mechanics/06-small-oscillations/03-sml-normal-coordinates.md
source_hash: "d976550f"
translator: agent:m1ch12
reviewed_by: ""
---

Trong thực tế, chuyển động hiếm khi bắt đầu đúng theo một mode. Con lắc bị kéo lệch rồi thả ra, phân tử bị một phân tử khác va vào, và mọi mode cùng khởi động một lúc. Cách giải quyết là tách trạng thái ban đầu thành các mode của nó và để mỗi mode tự chạy riêng. Muốn vậy cần một phép đổi tọa độ làm hàm Lagrange bậc hai tách ra thành các dao động tử riêng rẽ. Mục này xây dựng phép đổi đó cho $\mathsf{M}$ và $\mathsf{K}$ bất kì, và dùng nó cho các con lắc của @ex:sml-pendulums.

## Những tọa độ không liên kết với nhau

Chuẩn hóa mỗi dạng sao cho độ dài có trọng số của nó bằng một, $\mathbf{a}_\alpha^\mathsf{T}\mathsf{M}\,\mathbf{a}_\alpha = 1$, và đặt các dạng cạnh nhau làm các cột của ma trận $\mathsf{A}$. Tính trực giao lo phần còn lại:

$$ \mathsf{A}^\mathsf{T}\mathsf{M}\,\mathsf{A} = \mathsf{I} , \qquad \mathsf{A}^\mathsf{T}\mathsf{K}\,\mathsf{A} = \mathsf{\Omega}^2 , $$ {#eq:sml-diagonal}

trong đó $\mathsf{\Omega}^2$ là ma trận chéo của các giá trị $\omega_\alpha^2$. Phần tử ở hàng $\alpha$ và cột $\beta$ của $\mathsf{A}^\mathsf{T}\mathsf{M}\,\mathsf{A}$ là $\mathbf{a}_\alpha^\mathsf{T}\mathsf{M}\,\mathbf{a}_\beta$, bằng 1 khi $\alpha = \beta$ và bằng 0 trong các trường hợp còn lại. Với $\mathsf{K}$, cùng phần tử đó là $\omega_\beta^2\,\mathbf{a}_\alpha^\mathsf{T}\mathsf{M}\,\mathbf{a}_\beta$, theo @eq:sml-mode. Vậy một ma trận đưa cả hai dạng toàn phương về dạng chéo cùng một lúc. F3 đã làm điều này qua hai bước cho các khối lượng trên đường chéo, với $\mathsf{M}^{-1/2}$ trong @eq:eig-mass-weighted. Các cột của $\mathsf{A}$ làm việc đó chỉ trong một bước, dù có số hạng chéo hay không.

Bây giờ viết các độ lệch thành tổng của các dạng, $\boldsymbol\eta = \mathsf{A}\boldsymbol\zeta$. Các tọa độ mới $\zeta_\alpha$ là các [[normal-coordinate|tọa độ chuẩn]].

::: derivation der:sml-normal-lagrangian (Hàm Lagrange trong tọa độ chuẩn)
Ma trận $\mathsf{A}$ không đổi, nên $\dot{\boldsymbol\eta} = \mathsf{A}\dot{\boldsymbol\zeta}$. Thế cả hai vào @eq:sml-quadratic và dùng @eq:sml-diagonal:
$$ \tfrac12\,\dot{\boldsymbol\eta}^\mathsf{T}\mathsf{M}\,\dot{\boldsymbol\eta} = \tfrac12\,\dot{\boldsymbol\zeta}^\mathsf{T}\mathsf{A}^\mathsf{T}\mathsf{M}\,\mathsf{A}\,\dot{\boldsymbol\zeta} = \tfrac12\,\dot{\boldsymbol\zeta}^\mathsf{T}\dot{\boldsymbol\zeta} , \qquad \tfrac12\,\boldsymbol\eta^\mathsf{T}\mathsf{K}\,\boldsymbol\eta = \tfrac12\,\boldsymbol\zeta^\mathsf{T}\mathsf{\Omega}^2\boldsymbol\zeta . $$
Cả hai đều là tổng các bình phương, không có số hạng chéo:
$$ \mathcal{L}_2 = \sum_\alpha \left(\tfrac12\dot\zeta_\alpha^2 - \tfrac12\omega_\alpha^2\zeta_\alpha^2\right) . $$ {#eq:sml-normal-lagrangian}
Phương trình Lagrange cho $\zeta_\alpha$ chỉ chứa các số hạng của $\zeta_\alpha$: $\ddot\zeta_\alpha + \omega_\alpha^2\zeta_\alpha = 0$.
:::

Mỗi tọa độ chuẩn là một dao động tử có khối lượng đơn vị, độc lập với các tọa độ khác. Chuyển động tổng quát là

$$ \zeta_\alpha(t) = \zeta_\alpha(0)\cos\omega_\alpha t + \frac{\dot\zeta_\alpha(0)}{\omega_\alpha}\sin\omega_\alpha t , $$

và năng lượng là tổng $E = \sum_\alpha \tfrac12(\dot\zeta_\alpha^2 + \omega_\alpha^2\zeta_\alpha^2)$. Mỗi số hạng của tổng này không đổi, theo phương trình của chính tọa độ ứng với nó. M2 đã tìm ra điều này cho hai khối bằng nhau, với $x_1 + x_2$ và $x_1 - x_2$ trong @eq:cpl-mode-energy. Nó đúng với mọi hệ ở gần vị trí cân bằng bền.

Cách chuẩn hóa $\mathsf{A}$ quyết định đơn vị. Nếu các độ lệch là độ dài, một dạng có $\mathbf{a}^\mathsf{T}\mathsf{M}\,\mathbf{a} = 1$ có đơn vị là một chia cho căn bậc hai của khối lượng. Vậy $\zeta_\alpha$ là độ dài nhân với căn bậc hai của khối lượng, và $\tfrac12\dot\zeta_\alpha^2$ là một năng lượng.

## Tách trạng thái ban đầu

Để tách trạng thái ban đầu thành các mode, ta cần tìm $\boldsymbol\zeta$ từ $\boldsymbol\eta$. Việc này trông như phải nghịch đảo một ma trận, nhưng trọng số cho ngay kết quả mà không tốn công. Nhân bên trái $\boldsymbol\eta = \mathsf{A}\boldsymbol\zeta$ với $\mathsf{A}^\mathsf{T}\mathsf{M}$, và dùng @eq:sml-diagonal:

$$ \boldsymbol\zeta = \mathsf{A}^\mathsf{T}\mathsf{M}\,\boldsymbol\eta , \qquad \zeta_\alpha = \mathbf{a}_\alpha^\mathsf{T}\mathsf{M}\,\boldsymbol\eta . $$ {#eq:sml-project}

Mỗi tọa độ chuẩn là tích có trọng số của độ lệch với một dạng. Điều tương tự cũng đúng với các tốc độ biến thiên, $\dot\zeta_\alpha = \mathbf{a}_\alpha^\mathsf{T}\mathsf{M}\,\dot{\boldsymbol\eta}$.

::: example ex:sml-start (Khởi động một con lắc)
*Bài toán.* Lấy hai con lắc của @ex:sml-pendulums. Giữ quả lắc nặng đứng yên, kéo quả lắc nhẹ lệch $\qty{4.0}{cm}$, rồi thả cả hai không vận tốc đầu. Tìm phần năng lượng của mỗi mode, và chuyển động của mỗi quả lắc.

*Lời giải.* Các dạng là $(1, 1)$ và $(m_2, -m_1)$. Bình phương có trọng số của chúng là $m_1 + m_2 = \qty{0.50}{kg}$ và $m_1m_2(m_1 + m_2) = \qty{0.030}{kg^3}$, nên
$$ \mathbf{a}_1 = \frac{(1, 1)}{\sqrt{\qty{0.50}{kg}}} , \qquad \mathbf{a}_2 = \frac{(0.30, -0.20)\,\mathrm{kg}}{\sqrt{\qty{0.030}{kg^3}}} . $$
Trạng thái ban đầu là $\boldsymbol\eta = (0{,}040, 0)$ tính bằng mét, và @eq:sml-project cho
$$ \zeta_1 = \frac{m_1 \times 0.040}{\sqrt{0.50}} = 0.01131 , \qquad \zeta_2 = \frac{m_1m_2 \times 0.040}{\sqrt{0.030}} = 0.01386 , $$
cả hai đều tính bằng $\mathrm{m\,kg^{1/2}}$. Các tốc độ biến thiên bằng không. Vậy năng lượng của các mode là $\tfrac12\omega_1^2\zeta_1^2 = \qty{1.256}{mJ}$ và $\tfrac12\omega_2^2\zeta_2^2 = \qty{3.484}{mJ}$, tức $26{,}5$ và $73{,}5$ phần trăm.

Mỗi mode giữ phần năng lượng của mình và dao động với tần số riêng của nó. Nhân ngược trở lại, $\boldsymbol\eta = \mathbf{a}_1\zeta_1\cos\omega_1 t + \mathbf{a}_2\zeta_2\cos\omega_2 t$:
$$ x_1 = \qty{1.6}{cm}\,\cos\omega_1 t + \qty{2.4}{cm}\,\cos\omega_2 t , \qquad x_2 = \qty{1.6}{cm}\,\cos\omega_1 t - \qty{1.6}{cm}\,\cos\omega_2 t . $$

*Kiểm tra.* Lúc đầu chỉ quả lắc nhẹ bị kéo lệch và chưa có gì chuyển động. Năng lượng là $\tfrac12(m_1g/l + k)(\qty{0.040}{m})^2 = \qty{4.739}{mJ}$, bằng tổng hai phần. Các vị trí tại $t = 0$ là $x_1 = \qty{4.0}{cm}$ và $x_2 = 0$.
:::

::: figure fig:sml-start {fig=m3-06-start interactive=sml-modes width=1}
Chuyển động bắt đầu như trong @ex:sml-start, trong \qty{8}{s}. (a) Độ lệch của quả lắc nhẹ: nó tạo phách giữa \qty{0.8}{cm} và \qty{4.0}{cm}, và không bao giờ dừng. (b) Độ lệch của quả lắc nặng: nó tạo phách giữa không và \qty{3.2}{cm}. Chu kì phách là \qty{3.94}{s}.
:::

Trong bản động của @fig:sml-start, bạn chọn cách bắt đầu và lò xo. Bắt đầu theo một mode, và các quả lắc giữ nguyên dạng của chúng, không có phách nào. Chỉ kéo quả lắc nhẹ ra, và quả lắc nặng dừng lại ở mỗi phách với lò xo bất kì.

Mỗi quả lắc là tổng của hai hàm cosin, nên nó tạo phách, như trong @sec:cpl-beats, với chu kì $2\pi/(\omega_2 - \omega_1) = \qty{3.94}{s}$. @fig:sml-start cho thấy điểm mới. Trong M2 hai quả lắc bằng nhau, và dao động truyền trọn vẹn từ quả này sang quả kia. Ở đây quả lắc nặng bắt đầu từ không, nên hai hàm cosin của nó triệt tiêu nhau tại $t = 0$. Chúng có biên độ bằng nhau, và quả lắc nặng dừng lại ở mỗi phách. Hai hàm cosin của quả lắc nhẹ có biên độ 1,6 và \qty{2.4}{cm}, nên dao động của nó không bao giờ nhỏ hơn \qty{0.8}{cm}. Năng lượng của các mode giữ nguyên, còn chuyển động của các quả lắc trao qua trao lại, và chỉ trao một phần.

::: check chk:sml-normal-coordinates
1. Trong @ex:sml-start, cả hai quả lắc được kéo lệch \qty{4.0}{cm} theo cùng một hướng rồi thả ra. Tìm $\zeta_1$ và $\zeta_2$.
2. Chứng tỏ rằng $\tfrac12(\dot\zeta_\alpha^2 + \omega_\alpha^2\zeta_\alpha^2)$ không đổi, chỉ từ phương trình của $\zeta_\alpha$.
3. Một trạng thái ban đầu cho $\zeta_2(0) = 0$ và $\dot\zeta_2(0) = 0$. Điều đó cho biết gì về trạng thái ban đầu?
4. Khởi động các con lắc của @ex:sml-start theo cách ngược lại: kéo quả lắc nặng lệch ra, giữ quả lắc nhẹ ở không, rồi thả. Quả lắc nào dừng lại ở mỗi phách?
:::
