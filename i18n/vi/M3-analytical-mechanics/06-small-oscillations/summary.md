---
title: Tóm tắt
source: content/M3-analytical-mechanics/06-small-oscillations/summary.md
source_hash: "8e66a84b"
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
- Cacbon-13 để nguyên dao động co giãn đối xứng, và hạ dao động co giãn phản đối xứng cùng dao động uốn theo cùng một thừa số 0,9715.
- Một mode chỉ hấp thụ ánh sáng hồng ngoại nếu nó làm dịch chuyển điện tích. Dao động co giãn đối xứng của CO$_2$ giữ nguyên đối xứng gương và không làm dịch chuyển điện tích nào, còn dao động co giãn phản đối xứng và các dao động uốn thì có. N$_2$, O$_2$ và Ar không có mode nào như vậy.
- Dao động uốn ở \qty{667}{cm^-1} nằm cao hơn một chút so với đỉnh phát xạ của mặt đất ở \qty{288}{K}, đỉnh này ở gần \qty{565}{cm^-1}. Dải từ 600 đến \qty{750}{cm^-1} chứa \qty{15.6}{\%} lượng phát xạ đó.
- Một phép đối xứng của $U$ dọc theo một cột $\mathbf{a}$ cho $\mathsf{K}\mathbf{a} = \mathbf{0}$, tức một mode không. Tọa độ chuẩn $\zeta_0$ của nó là tọa độ cyclic và trôi với tốc độ không đổi, và động lượng của nó là động lượng toàn phần hoặc mômen động lượng.
- Một con lắc trên một xe tự do có $\omega^2 = (g/l)(1 + m/M)$ bên cạnh $\omega = 0$. Với \qty{0.50}{kg}, \qty{0.20}{kg} và \qty{0.50}{m}, dao động có tần số \qty{5.24}{rad/s}. Một cú búng vào xe đưa tỉ phần $M/(M + m)$ năng lượng của nó, ở đây là 71,4 phần trăm, vào chuyển động trôi.
- Một vị trí cân bằng là bền nếu mọi $\omega^2$ đều lớn hơn không, và chỉ một giá trị nhỏ hơn không cũng làm nó không bền. Giá trị bằng không được để cho các số hạng bậc cao hơn quyết định. Một giá trị $\omega^2 = -\gamma^2$ làm độ lệch tăng như $\mathrm{e}^{\gamma t}$, và số giá trị như vậy đếm số hướng rơi.
- Ở đáy một vòng quay với tốc độ $1{,}5\,\Omega_\mathrm{c}$, $\gamma = 1{,}118\,\Omega_\mathrm{c}$. Trên một vòng bán kính \qty{0.12}{m}, một độ lệch \qty{1.0}{mm} đạt \qty{0.2}{rad} sau \qty{0.38}{s}. Các vị trí cân bằng nghiêng ở $63{,}6^\circ$ dao động với \qty{12.15}{rad/s}.
- Gần một chỗ rẽ nhánh có đối xứng gương, $\omega^2 = \Omega_\mathrm{c}^2 - \Omega^2$ ở đáy và $\omega^2 \approx 2(\Omega^2 - \Omega_\mathrm{c}^2)$ ở các vị trí cân bằng mới. Tại chỗ rẽ nhánh thế năng là bậc bốn, và chu kì $10{,}49/(A\Omega_\mathrm{c})$ tăng khi biên độ giảm.
- Rung nhanh điểm treo có thể giữ một con lắc đứng thẳng nếu $a^2\omega_\mathrm{d}^2 > 2gl$. Hàm Lagrange phụ thuộc thời gian thì không có $\mathsf{K}$ cố định, và điều này cần lấy trung bình theo các lần rung.
- Con lắc Wilberforce, với tọa độ nhân $\sqrt m$ và $\sqrt I$, có ma trận độ cứng gồm $\omega_z^2$, $\omega_\theta^2$ và hệ số liên kết $\beta$. Các mode của nó là $\omega_\pm^2 = \bar\omega^2 \pm \sqrt{\Delta^2 + \beta^2}$, và nhiều nhất $\beta^2/(\beta^2 + \Delta^2)$ năng lượng đến được chuyển động quay.
- Tại điểm chỉnh khớp $T_\mathrm{b} \approx 2\pi\bar\omega/\beta$: một phách \qty{20.0}{s} ở \qty{7.07}{rad/s} cho $\beta = \qty{2.22}{s^-2}$. Lệch 2 phần trăm, phách kéo dài \qty{18.1}{s} và chuyển động quay nhận nhiều nhất 0,83 năng lượng.
- Các đai ốc chỉnh chuyển động quay: $1/\omega_\theta^2$ tăng theo một đường thẳng của $r^2$, đường này gặp $1/\omega_z^2$ tại điểm chỉnh khớp. Tỉ phần giảm còn một nửa ở chỗ $\Delta = \beta$.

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
| $\delta$ | góc uốn của CO$_2$ tại nguyên tử cacbon | @sec:sml-molecule |
| $\kappa$ | độ cứng ứng với góc đó | @sec:sml-molecule |
| $\omega_\mathrm{a}$, $\omega_\mathrm{b}$ | tần số góc của dao động co giãn phản đối xứng và của dao động uốn | @sec:sml-molecule |
| $\mathbf{a}_0$ | dạng đã đổi thang của một mode không | @sec:sml-zero-modes |
| $\zeta_0$ | tọa độ chuẩn của một mode không | @sec:sml-zero-modes |
| $M$ | khối lượng của xe | @sec:sml-zero-modes |
| $\gamma$ | tốc độ tăng của một mode không bền | @sec:sml-stability |
| $\Omega$ | tốc độ quay của vòng | @sec:sml-stability |
| $\Omega_\mathrm{c}$ | tốc độ $\sqrt{g/R}$ mà trên nó đáy vòng không bền | @sec:sml-stability |
| $\theta_\mathrm{b}$ | góc của vị trí nằm yên nghiêng trên vòng quay | @sec:sml-stability |
| $u_2$ | hệ số của $\tfrac12\theta^2$ trong thế năng hiệu dụng gần chỗ rẽ nhánh | @sec:sml-stability |
| $u_4$ | hệ số của $\tfrac14\theta^4$ trong thế năng hiệu dụng gần chỗ rẽ nhánh | @sec:sml-stability |
| $A$ | biên độ | @sec:sml-stability |
| $a$ | biên độ rung của điểm treo | @sec:sml-stability |
| $\omega_\mathrm{d}$ | tần số góc rung của điểm treo | @sec:sml-stability |
| $z$ | độ cao của quả nặng so với vị trí nằm yên | @sec:sml-wilberforce-lab |
| $I$ | mômen quán tính của quả nặng đối với trục lò xo | @sec:sml-wilberforce-lab |
| $k_\theta$ | độ cứng xoắn của lò xo | @sec:sml-wilberforce-lab |
| $\epsilon$ | hệ số liên kết giữa dao động nảy và chuyển động quay | @sec:sml-wilberforce-lab |
| $\omega_z$ | tần số góc của dao động nảy khi giữ yên chuyển động quay | @sec:sml-wilberforce-lab |
| $\omega_\theta$ | tần số góc của chuyển động quay khi giữ yên dao động nảy | @sec:sml-wilberforce-lab |
| $\beta$ | hệ số liên kết $\epsilon/(2\sqrt{mI})$ trong ma trận độ cứng đã đổi thang | @sec:sml-wilberforce-lab |
| $\omega_\pm$ | tần số góc của hai mode của con lắc Wilberforce | @sec:sml-wilberforce-lab |
| $\bar\omega$ | căn bậc hai của trung bình cộng của $\omega_z^2$ và $\omega_\theta^2$ | @sec:sml-wilberforce-lab |
| $\Delta$ | một nửa hiệu $\omega_z^2 - \omega_\theta^2$ | @sec:sml-wilberforce-lab |
| $T_\mathrm{b}$ | chu kì phách | @sec:sml-wilberforce-lab |
| $I_0$ | mômen quán tính của quả nặng và thanh ren, chưa kể các đai ốc | @sec:sml-wilberforce-lab |
| $m_\mathrm{nut}$ | khối lượng của một cặp đai ốc khóa chặt | @sec:sml-wilberforce-lab |
| $r$ | khoảng cách từ một cặp đai ốc tới trục | @sec:sml-wilberforce-lab |
