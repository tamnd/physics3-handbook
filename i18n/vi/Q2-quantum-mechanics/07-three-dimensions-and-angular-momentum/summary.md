---
title: Tóm tắt
source: content/Q2-quantum-mechanics/07-three-dimensions-and-angular-momentum/summary.md
source_hash: "89b6bd06"
translator: agent
reviewed_by: ""
---

- Trong không gian, hàm sóng phụ thuộc vào ba số, và $|\psi|^2$ là xác suất trên một đơn vị thể tích (@eq:agm-density). Mỗi phương có toán tử động lượng của riêng nó (@eq:agm-momenta).
- Nếu thế năng là tổng của các phần theo $x$, $y$ và $z$, phương trình tách ra được. Khi đó các trạng thái là những tích, và các năng lượng cộng lại (@der:agm-product, @eq:agm-box).
- Những trạng thái khác nhau có thể có cùng năng lượng. Độ suy biến của một mức là số trạng thái cần có để mọi trạng thái khác của mức là tổng của chúng.
- Nhiều trạng thái chung một mức là do một tính đối xứng. Nếu bạn làm hỏng tính đối xứng, mức tách ra (@fig:agm-cube-levels).
- Số trạng thái dưới một năng lượng gần bằng thể tích của một phần tám quả cầu, $N \approx \frac{\pi}{6}R^3$ (@eq:agm-count). Nó phụ thuộc vào thể tích của hộp chứ không phụ thuộc hình dạng.
- Các thành phần của mômen động lượng là $\hat{L}_z = \hat{x}\hat{p}_y - \hat{y}\hat{p}_x$, và cứ thế xoay vòng (@eq:agm-components). Chúng có đơn vị của $\hbar$.
- Chúng không giao hoán: $[\hat{L}_x, \hat{L}_y] = i\hbar\,\hat{L}_z$, và cứ thế xoay vòng (@eq:agm-algebra).
- Mômen động lượng là toán tử của một phép quay nhỏ (@eq:agm-small-turn). Hai phép quay nhỏ làm theo hai thứ tự thì khác nhau một phép quay góc $\varepsilon^2$ quanh trục thứ ba (@fig:agm-turns).
- $\hat{L}^2$ giao hoán với từng thành phần (@thm:agm-square). Vậy độ dài của mũi tên và một thành phần có thể cùng xác định.
- Cả ba thành phần chỉ cùng xác định khi không có mômen động lượng nào hết.
- Nếu lực hướng về một tâm, năng lượng tương thích với $L^2$ và $L_z$. Ba giá trị ấy là tên của các trạng thái (@fig:agm-compatible).
- $\hat{L}_+$ và $\hat{L}_-$ làm $L_z$ thay đổi một $\hbar$ và để nguyên $L^2$ (@der:agm-step).
- Thang có hai đầu, trên và dưới. Vậy $L^2 = l(l + 1)\hbar^2$ và $L_z = m_l\hbar$ với $m_l$ đi từ $-l$ đến $l$ (@thm:agm-values). Số $l$ là số nguyên hoặc nửa nguyên.
- Mũi tên dài hơn thành phần lớn nhất của nó. Số $l$ thêm vào trong $l(l + 1)$ là độ tản nhỏ nhất mà hệ thức bất định cho phép (@eq:agm-top-spreads).
- Một phân tử quay có các năng lượng $\hbar^2l(l + 1)/2I$ (@eq:agm-turning). Các bậc của chúng tỉ lệ với 1, 2, 3, 4, và đó là tỉ số của các vạch vô tuyến.
- Nếu $L_z$ xác định, phép đo $L_x$ cho một trong chính các giá trị ấy, với những xác suất mà bạn tính được (@ex:agm-l-one). Khi $l$ lớn, các kết quả dồn lại quanh số không (@fig:agm-sideways).
- Viết theo các góc thì $\hat{L}_z = -i\hbar\,\partial/\partial\phi$ (@eq:agm-lz-angle). Các hàm của nó là $e^{im_l\phi}$.
- Trọn một vòng quay đưa ta về chỗ cũ. Vậy $m_l$ và $l$ là số nguyên với một hạt trong không gian (@eq:agm-whole).
- Trên một cái vòng, các năng lượng tỉ lệ với $m_l^2$, và mỗi mức ở trên mức thấp nhất có hai trạng thái (@eq:agm-ring-levels).
- Hàm trên cùng của mỗi cột là $\sin^l\theta\,e^{il\phi}$ (@eq:agm-top-function). Mọi hàm khác đến từ nó nhờ $\hat{L}_-$.
- Với $l = \frac12$, cái thang của các hàm bị gãy (@eq:agm-half-step). Các số nửa nguyên thuộc về spin chứ không thuộc về một chuyển động trong không gian.
- Các hàm điều hoà cầu $Y_l^{m_l}$ là các hàm của hướng có $L^2$ và $L_z$ xác định (@tbl:agm-harmonics). Bình phương của chúng là xác suất cho mỗi đơn vị góc khối, và nó không phụ thuộc vào $\phi$.
- Phần thực của $Y_l^{m_l}$ có $l$ vòng tròn không. Trong đó $|m_l|$ vòng đi qua hai cực (@fig:agm-nodes). Sang phía đối diện, dấu là $(-1)^l$ (@eq:agm-parity).
- Trong trường của một tâm, $\psi = \frac{u(r)}{r}\,Y_l^{m_l}$. Hàm $u$ tuân theo phương trình của một hạt trên đường thẳng, với $u = 0$ ở tâm và cộng thêm hàng rào li tâm $\hbar^2l(l + 1)/2mr^2$ (@eq:agm-radial).
- Năng lượng không phụ thuộc vào $m_l$. Ở gần tâm, $\psi$ tỉ lệ với $r^l$, nên chỉ những trạng thái có $l = 0$ mới có mặt ở đó (@eq:agm-near-centre).
- Trong chất khí lạnh, phân tử là một quay tử cứng. Các vạch của nó nằm ở $h\nu = \hbar^2l/I$, cách đều nhau (@eq:agm-rotor-line). Một vạch cho biết độ dài của liên kết (@ex:agm-co-size).
- Ánh sáng làm $l$ thay đổi một đơn vị, vì chỉ những cặp trạng thái như thế mới làm điện tích đung đưa (@der:agm-one-step). Một phân tử có hai đầu giống nhau thì không có vạch nào thuộc loại này.
- Phần phân tử ở một mức tỉ lệ với $(2l + 1)$ nhân thừa số Boltzmann (@eq:agm-population). Hai vạch cho biết nhiệt độ.
- Tổng của các trạng thái có $l = 1$ cho những quả tạ dọc theo $x$, $y$, $z$ hay bất kì trục nào khác (@eq:agm-any-axis).
- Các mật độ của một cột đầy cộng lại thành một quả cầu, $(2l + 1)/4\pi$ (@eq:agm-full).
- Phía sau một nam châm nghiêng góc $\beta$, một chùm có $m_l = 1$ tách ra theo các xác suất của @eq:agm-tilted.
- Một phân tử quay nhanh hơn thì dài ra một chút. Từ hiệu ứng nhỏ này trong các vạch vô tuyến, bạn tìm được tần số dao động của nó (@eq:agm-lab-line).

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $n_1$, $n_2$, $n_3$ | số thứ tự của các sóng theo $x$, $y$ và $z$ | @sec:agm-box |
| $\hat{p}_x$, $\hat{p}_y$, $\hat{p}_z$ | toán tử của ba thành phần động lượng | @sec:agm-box |
| $\varepsilon_0$ | đơn vị năng lượng của hình lập phương | @sec:agm-box |
| $R$ | bán kính của quả cầu trong không gian của ba số, của một cái vòng, hoặc của một giếng tròn | @sec:agm-box |
| $N$ | số trạng thái dưới một năng lượng | @sec:agm-box |
| $\hat{L}_x$, $\hat{L}_y$, $\hat{L}_z$ | toán tử của ba thành phần mômen động lượng | @sec:agm-operators |
| $\varepsilon$ | góc của một phép quay nhỏ | @sec:agm-operators |
| $\hat{L}^2$ | toán tử của bình phương mômen động lượng | @sec:agm-operators |
| $\lambda$ | giá trị của $\hat{L}^2$ theo đơn vị $\hbar^2$ | @sec:agm-ladder |
| $\hat{L}_+$, $\hat{L}_-$ | bước lên và bước xuống trên cái thang của $L_z$ | @sec:agm-ladder |
| $l$ | số lượng tử quỹ đạo | @sec:agm-ladder |
| $m_l$ | số lượng tử từ | @sec:agm-ladder |
| $\lvert l, m_l\rangle$ | trạng thái có $L^2$ và $L_z$ xác định | @sec:agm-ladder |
| $I$ | mômen quán tính | @sec:agm-ladder |
| $E_l$ | năng lượng của một phân tử đang quay | @sec:agm-ladder |
| $\theta$, $\phi$ | góc tính từ trục $z$, và góc quanh trục ấy | @sec:agm-angles |
| $\Theta$ | phần của hàm sóng phụ thuộc vào $\theta$ | @sec:agm-angles |
| $Y_l^{m_l}$ | hàm điều hoà cầu có các số $l$ và $m_l$ | @sec:agm-harmonics |
| $u$ | khoảng cách $r$ nhân với phần của hàm sóng phụ thuộc vào nó | @sec:agm-radial |
| $k$ | số sóng trong giếng tròn; trong bài thực hành là độ cứng của liên kết | @sec:agm-radial |
| $\mu$ | khối lượng rút gọn | @sec:agm-molecule |
| $r_0$ | độ dài của liên kết | @sec:agm-molecule |
| $p_l$ | phần phân tử ở mức $l$ | @sec:agm-molecule |
| $T$ | nhiệt độ của chất khí | @sec:agm-molecule |
| $p_x$, $p_y$, $p_z$ | trạng thái có $l = 1$ và quả tạ dọc theo $x$, $y$ hoặc $z$ | @sec:agm-sum |
| $p_{\mathbf{n}}$ | trạng thái có $l = 1$ và quả tạ dọc theo $\mathbf{n}$ | @sec:agm-sum |
| $\beta$ | góc nghiêng của nam châm thứ hai | @sec:agm-sum |
| $P_+$, $P_0$, $P_-$ | xác suất của ba chùm phía sau một nam châm nghiêng | @sec:agm-sum |
| $a$, $b$ | cạnh của chiếc hộp; trong bài thực hành là giá trị của $\nu/l$ tại $l = 0$ và độ giảm của nó cho mỗi đơn vị của $l^2$ | @sec:agm-carbon-monoxide-lab |
