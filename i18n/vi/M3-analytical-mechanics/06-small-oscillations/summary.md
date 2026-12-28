---
title: Tóm tắt
source: content/M3-analytical-mechanics/06-small-oscillations/summary.md
source_hash: "74725782"
translator: agent:m1ch12
reviewed_by: ""
---

- Tại một vị trí cân bằng $q^0$, mọi lực suy rộng đều bằng không. Với các độ lệch $\eta_j = q_j - q_j^0$, gần đúng dao động nhỏ giữ các số hạng bậc hai: $\mathcal{L}_2 = \tfrac12\dot{\boldsymbol\eta}^\mathsf{T}\mathsf{M}\,\dot{\boldsymbol\eta} - \tfrac12\boldsymbol\eta^\mathsf{T}\mathsf{K}\,\boldsymbol\eta$.
- Ma trận khối lượng $\mathsf{M}$ chứa các hệ số của động năng tại vị trí cân bằng, còn ma trận độ cứng chứa các đạo hàm bậc hai $K_{jk} = \partial^2U/\partial q_j\partial q_k$. Cả hai đều đối xứng, $\mathsf{M}$ xác định dương, và $\mathsf{K}$ xác định dương tại một vị trí cân bằng bền.
- Các phương trình Lagrange cho $\mathsf{M}\ddot{\boldsymbol\eta} + \mathsf{K}\boldsymbol\eta = 0$ trong tọa độ bất kì. Với một con lắc, parabol sai khác $mgl(1 - \cos\theta)$ chưa tới một phần trăm khi góc tới $20^\circ$.
- Con lắc kép bằng thước có $\mathsf{M} = ml^2$ nhân với ma trận có các hàng $(4/3, 1/2)$ và $(1/2, 1/3)$, và $\mathsf{K} = mgl$ nhân với ma trận đường chéo gồm 3/2 và 1/2. Sự liên kết nằm trong $\mathsf{M}$ hay trong $\mathsf{K}$ là tùy theo tọa độ, và các tần số không thay đổi.
- Một mode $\boldsymbol\eta = \mathbf{a}\cos(\omega t - \varphi)$ đòi hỏi $(\mathsf{K} - \omega^2\mathsf{M})\,\mathbf{a} = \mathbf{0}$, nên $\det(\mathsf{K} - \omega^2\mathsf{M}) = 0$. Tại một vị trí cân bằng bền, mọi $\omega^2 = \mathbf{a}^\mathsf{T}\mathsf{K}\mathbf{a}/\mathbf{a}^\mathsf{T}\mathsf{M}\mathbf{a}$ đều thực và dương.
- Hai mode có tần số khác nhau thì trực giao với trọng số $\mathsf{M}$ và với trọng số $\mathsf{K}$. Các dạng mode $(1, 1{,}43)$ và $(1, -2{,}10)$ của con lắc thước hợp với nhau góc $119{,}6^\circ$ trong mặt phẳng các góc, nhưng tích của chúng với trọng số $\mathsf{M}$ bằng không.
- Hai con lắc cùng chiều dài với các quả lắc $m_1$ và $m_2$, nối bằng một lò xo $k$, có các mode $(1, 1)$ ở $\sqrt{g/l}$ và $(m_2, -m_1)$ ở $\sqrt{g/l + k/\mu}$. Với \qty{0.20}{kg}, \qty{0.30}{kg}, \qty{0.50}{m} và \qty{2.0}{N/m}, các giá trị này là 4,43 và \qty{6.02}{rad/s}.
- Thương của một dạng bất kì luôn ít nhất bằng $\omega^2$ thấp nhất. Hai cây thước hàn chặt cho $\omega_1 \le 0{,}866\sqrt{g/l}$, so với giá trị chính xác $0{,}856\sqrt{g/l}$.
- Khi lấy các dạng mode đã chuẩn hóa $\mathbf{a}_\alpha^\mathsf{T}\mathsf{M}\,\mathbf{a}_\alpha = 1$ làm các cột của $\mathsf{A}$, ta có $\mathsf{A}^\mathsf{T}\mathsf{M}\mathsf{A} = \mathsf{I}$ và $\mathsf{A}^\mathsf{T}\mathsf{K}\mathsf{A} = \mathsf{\Omega}^2$. Các tọa độ chuẩn $\boldsymbol\zeta = \mathsf{A}^\mathsf{T}\mathsf{M}\,\boldsymbol\eta$ cho $\mathcal{L}_2 = \sum_\alpha(\tfrac12\dot\zeta_\alpha^2 - \tfrac12\omega_\alpha^2\zeta_\alpha^2)$, và mỗi mode giữ nguyên năng lượng của nó.
- Quả lắc nhẹ bị kéo lệch \qty{4.0}{cm} đặt 26,5 phần trăm năng lượng vào mode thứ nhất và 73,5 phần trăm vào mode thứ hai. Quả lắc nặng dừng lại ở mỗi phách dài \qty{3.94}{s}, và quả lắc nhẹ không bao giờ dao động với biên độ nhỏ hơn \qty{0.8}{cm}.
- Một phân tử gồm $N$ nguyên tử có ba chuyển động tịnh tiến và ba chuyển động quay với $\omega = 0$. Số mode dao động của nó là $3N - 6$, hoặc $3N - 5$ nếu phân tử thẳng: bốn với CO$_2$, ba với nước, một với nitơ.
- Dao động uốn của CO$_2$, với $U = \tfrac12\kappa\delta^2$, có dạng mode $(1, -2m_\mathrm{O}/m_\mathrm{C}, 1)$ vuông góc với trục phân tử và $\omega_\mathrm{b}^2/\omega_\mathrm{a}^2 = 2\kappa/(kl^2)$, không chứa khối lượng nào. Các giá trị đo được 667 và \qty{2349}{cm^-1} cho $\kappa/l^2 = 0{,}040k$.
- Carbon-13 để nguyên dao động co giãn đối xứng, và hạ dao động co giãn phản đối xứng cùng dao động uốn theo cùng một thừa số 0,9715.
- Một mode chỉ hấp thụ ánh sáng hồng ngoại nếu nó làm dịch chuyển điện tích. Dao động co giãn đối xứng của CO$_2$ giữ nguyên đối xứng gương và không làm dịch chuyển điện tích nào, còn dao động co giãn phản đối xứng và các dao động uốn thì có. N$_2$, O$_2$ và Ar không có mode nào như vậy.
- Dao động uốn ở \qty{667}{cm^-1} nằm ngay trên đỉnh phát xạ của mặt đất ở \qty{288}{K}, đỉnh này ở gần \qty{565}{cm^-1}. Dải từ 600 đến \qty{750}{cm^-1} chứa \qty{15.6}{\%} lượng phát xạ đó.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $q^0$ | các tọa độ của một vị trí cân bằng | @sec:sml-linearize |
| $\eta_j$ | độ lệch của tọa độ $q_j$ khỏi giá trị cân bằng của nó | @sec:sml-linearize |
| $\boldsymbol\eta$ | cột các độ lệch | @sec:sml-linearize |
| $\mathsf{M}$ | ma trận khối lượng, lấy từ động năng tại vị trí cân bằng | @sec:sml-linearize |
| $M_{jk}$ | phần tử của $\mathsf{M}$ ở hàng $j$ và cột $k$ | @sec:sml-linearize |
| $\mathsf{K}$ | ma trận độ cứng, các đạo hàm bậc hai của $U$ tại vị trí cân bằng | @sec:sml-linearize |
| $K_{jk}$ | phần tử của $\mathsf{K}$ ở hàng $j$ và cột $k$ | @sec:sml-linearize |
| $\mathcal{L}_2$ | hàm Lagrange bậc hai | @sec:sml-linearize |
| $\mathbf{a}$, $\mathbf{b}$ | dạng mode của hai mode | @sec:sml-modes |
| $\omega_\alpha$ | tần số góc của mode $\alpha$ | @sec:sml-modes |
| $\mu$ | khối lượng rút gọn $m_1m_2/(m_1 + m_2)$ của hai quả lắc | @sec:sml-modes |
| $\mathsf{A}$ | ma trận có các cột là các dạng mode đã chuẩn hóa | @sec:sml-normal-coordinates |
| $\mathsf{\Omega}^2$ | ma trận đường chéo của các giá trị $\omega_\alpha^2$ | @sec:sml-normal-coordinates |
| $\zeta_\alpha$ | tọa độ chuẩn của mode $\alpha$ | @sec:sml-normal-coordinates |
| $N$ | số nguyên tử trong một phân tử | @sec:sml-molecule |
| $\delta$ | góc uốn của CO$_2$ tại nguyên tử carbon | @sec:sml-molecule |
| $\kappa$ | độ cứng ứng với góc đó | @sec:sml-molecule |
| $\omega_\mathrm{a}$, $\omega_\mathrm{b}$ | tần số góc của dao động co giãn phản đối xứng và của dao động uốn | @sec:sml-molecule |
