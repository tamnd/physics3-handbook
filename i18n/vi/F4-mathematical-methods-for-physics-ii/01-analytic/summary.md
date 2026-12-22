---
title: Tóm tắt
source: content/F4-mathematical-methods-for-physics-ii/01-analytic/summary.md
source_hash: "bcd0eab8"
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
