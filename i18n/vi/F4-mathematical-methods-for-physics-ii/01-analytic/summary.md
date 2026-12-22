---
title: Tóm tắt
source: content/F4-mathematical-methods-for-physics-ii/01-analytic/summary.md
source_hash: "aaaa285f"
translator: agent
reviewed_by: ""
---

- Một hàm phức $w = f(z)$ là một cặp hàm thực $u(x, y)$ và $v(x, y)$, vẽ như một ánh xạ của một lưới. Qua $z^2$, các đường $x = c$ đi tới các parabol $u = c^2 - v^2/4c^2$, và đường $x = 1$ cắt trục ảo tại $\pm 2i$. Qua $1/z$, các đường thẳng đi tới các đường tròn qua $0$. Qua $e^z$, các đường thẳng đứng đi tới các đường tròn và các đường nằm ngang đi tới các tia, và dải $-\pi < y \le \pi$ phủ mặt phẳng trừ $0$ đúng một lần.
- Hàm lôgarit $\ln z = \ln|z| + i(\theta + 2\pi k)$ có nhiều giá trị. Giá trị chính của nó lấy $-\pi < \theta \le \pi$ và nhảy $2\pi$ qua lát cắt dọc nửa trục thực âm: $\ln(-1 \pm 0{,}01i)$ có các phần ảo $\pm 3{,}131593$. Căn bậc hai có hai nhánh, và một vòng đi quanh điểm rẽ nhánh $0$ đổi chỗ chúng.
- Đạo hàm phức là giới hạn của thương sai phân khi $h \to 0$ từ mọi hướng. Với $z^2$ thương là $2z_0 + h$; với $\bar{z}$ nó là $e^{-2i\alpha}$, phụ thuộc vào hướng, nên $\bar{z}$ không có đạo hàm.
- Một đạo hàm đòi hỏi các phương trình Cauchy-Riemann $u_x = v_y$, $v_x = -u_y$. Với các đạo hàm riêng liên tục trong một miền, chúng cũng là đủ, và $f' = u_x + iv_x$. Một hàm có đạo hàm khắp một miền mở là giải tích ở đó. Hàm $|z|^2$ chỉ có đạo hàm tại $0$, và không giải tích ở đâu cả.
- Gần một điểm nơi $f' \ne 0$, $f(z_0 + h) \approx f(z_0) + f'(z_0)h$: một ánh xạ giải tích quay mỗi hình vuông nhỏ một góc $\arg f'$ và giãn nó theo hệ số $|f'|$, nên nó giữ nguyên các góc. Với $z^2$ tại $1 + 0{,}5i$, hệ số giãn là $2{,}236$ và góc quay là $26{,}57^\circ$; với $e^z$ tại $1 + i$, chúng là $e$ và \qty{1}{rad}. Hàm liên hợp lật gương hình vuông.
- Phần thực và phần ảo của một hàm giải tích là điều hòa, và các gradient của chúng vuông góc với nhau với cùng độ dài $|f'|$, nên các đường mức của chúng cắt nhau theo góc vuông. Bạn đồng hành của $x^3 - 3xy^2$ là $3x^2y - y^3$.
- Thế phức $\Phi = \phi + i\psi$ của một trường trong mặt phẳng có thế là phần thực, và các đường sức là các đường mức của phần ảo. Điện trường là $E_x + iE_y = -\overline{\Phi'}$, có độ lớn $|\Phi'|$, và thông lượng qua một đường cong từ $A$ tới $B$ là $\psi(A) - \psi(B)$.
- Một điện tích dây có $\Phi = -(\lambda/2\pi\varepsilon_0)\ln z$. Bước nhảy $\lambda/\varepsilon_0$ của $\psi$ qua lát cắt là định luật Gauss. Một cặp $\pm\lambda$ tại $\mp a$ có $\Phi = (\lambda/2\pi\varepsilon_0)\ln\bigl((z - a)/(z + a)\bigr)$, với các đường tròn Apollonius là các mặt đẳng thế và các cung qua cả hai điện tích là các đường sức. Với \qty{2.0}{nC/m} và $a = \qty{5.0}{cm}$, tại $(3, 4)\,\unit{cm}$ thế là \qty{-24.9188}{V} và điện trường là $(719{,}004; -539{,}253)\,\unit{V/m}$, \qty{898.755}{V/m}.
- Một dòng chảy lí tưởng trong mặt phẳng cũng có một thế phức, với $v_x - iv_y = \Phi'$ và tốc độ $q = |\Phi'|$. Một dòng chảy đều là $Uz$, một nguồn $(m/2\pi)\ln z$, một xoáy $-(i\Gamma/2\pi)\ln z$, và tổng của chúng là các dòng chảy. Dòng chảy qua một hình trụ bán kính $a$ là $U(z + a^2/z)$: tốc độ trên thành là $2U|\sin\theta|$, áp suất $p - p_\infty = \tfrac{1}{2}\rho U^2(1 - 4\sin^2\theta)$ như nhau ở phía trước và phía sau, và lực tổng hợp bằng không (d'Alembert). Với \qty{0.50}{m/s} trong nước, đỉnh của hình trụ thấp hơn áp suất ở xa \qty{375}{Pa}. Lưu số dời các điểm dừng tới $\sin\theta = -\Gamma/(4\pi Ua)$ và cho lực nâng $\rho U\Gamma$ trên một đơn vị chiều dài.
- Một ánh xạ giải tích mang một nghiệm của phương trình Laplace tới một nghiệm. Ánh xạ $z^2$ mở một góc vuông thành một nửa mặt phẳng, nên $\Phi = Az^2$ là dòng chảy vào góc, với các đường dòng $xy = \text{const}$ và tốc độ $2A|z|$. Ánh xạ Joukowski $z + a^2/z$ ép đường tròn $|z| = a$ thành đoạn $[-2a, 2a]$, một đường tròn lớn hơn thành một elip, và một đường tròn lệch tâm đi qua $a$ thành một cánh.
- Tại một góc của một vật dẫn có số đo $\alpha$, trường tăng như $s^{\pi/\alpha - 1}$: nó giảm về không trong một góc mở nhỏ hơn $180^\circ$ và tăng không giới hạn ở một mép, như $s^{-1/2}$ ở mép của một tấm mỏng. Một dải có nửa bề rộng $c = \qty{1.0}{cm}$ với \qty{1.0}{nC/m} có \qty{3922.49}{V/m} ở \qty{1}{mm} bên ngoài mép và \qty{1788.59}{V/m} ở cùng khoảng cách phía trên giữa dải. Ánh xạ $\ln z$ biến khe của một cáp đồng trục thành một hình chữ nhật và cho $C' = 2\pi\varepsilon_0\varepsilon_r/\ln(b/a)$, \qty{105.741}{pF/m} với $a = \qty{0.45}{mm}$, $b = \qty{1.47}{mm}$ và $\varepsilon_r = 2{,}25$.
- Một lớp chì tô giữa một đĩa giấy nhôm và một vành giấy nhôm mang thế $A + B\ln r$. Các số đọc mô phỏng cho $B = \qty{-3.114(37)}{V}$, so với \qty{-3.1356}{V} mà hai số đọc ở các điện cực dự đoán.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $z$ | một điểm của mặt phẳng của biến, $z = x + iy$ | @sec:anf-maps |
| $w$ | một điểm của mặt phẳng của các giá trị, $w = u + iv$ | @sec:anf-maps |
| $u$ | phần thực của một hàm | @sec:anf-maps |
| $v$ | phần ảo của một hàm | @sec:anf-maps |
| $\ln z$ | giá trị chính của hàm lôgarit | @sec:anf-maps |
| $f'(z)$ | đạo hàm phức | @sec:anf-derivative |
| $h$ | một bước phức | @sec:anf-derivative |
| $\Phi$ | thế phức | @sec:anf-potentials |
| $\phi$ | thế, phần thực của $\Phi$ | @sec:anf-potentials |
| $\psi$ | phần ảo của $\Phi$, không đổi trên một đường sức | @sec:anf-potentials |
| $\lambda$ | mật độ điện tích dài | @sec:anf-potentials |
| $q$ | tốc độ của dòng chảy | @sec:anf-flows |
| $U$ | tốc độ của dòng chảy ở xa | @sec:anf-flows |
| $m$ | thể tích mà một nguồn phát ra trên một đơn vị thời gian và trên một đơn vị chiều sâu | @sec:anf-flows |
| $\Gamma$ | lưu số quanh một đường cong khép kín | @sec:anf-flows |
| $\rho$ | khối lượng riêng, khối lượng trên một đơn vị thể tích | @sec:anf-flows |
| $c$ | nửa bề rộng của một dải | @sec:anf-edges |
| $C'$ | điện dung trên một đơn vị chiều dài | @sec:anf-edges |
