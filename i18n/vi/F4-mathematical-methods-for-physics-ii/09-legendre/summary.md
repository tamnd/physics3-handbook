---
title: Tóm tắt
source: content/F4-mathematical-methods-for-physics-ii/09-legendre/summary.md
source_hash: "5d596e66"
translator: agent
reviewed_by: ""
---

- Trong tọa độ cầu, mặt cầu là $r = a$, tức một tọa độ giữ cố định, nên phương trình Laplace tách biến được. Khi có trục đối xứng, phần góc là phương trình Legendre của Chương 8, theo biến $x = \cos\theta$.
- Thế phải hữu hạn ở cả hai cực. Điều đó chọn ra $\lambda = \ell(\ell + 1)$ và $\Theta = P_\ell(\cos\theta)$; với các giá trị khác, nghiệm tăng như hàm logarit ở một cực.
- Mỗi $P_\ell$ đi cùng hai lũy thừa, $r^\ell$ và $r^{-(\ell+1)}$. Bên trong quả cầu không có điện tích chỉ được dùng $r^\ell$, còn bên ngoài chỉ được dùng $r^{-(\ell+1)}$.
- Vỏ cầu bán kính \qty{10}{cm} mang thế $V_0\cos\theta$, với $V_0 = \qty{10}{V}$, có điện trường đều \qty{100}{V/m} bên trong và một lưỡng cực bên ngoài. Điện tích trên vỏ là $\sigma = 3\varepsilon_0V_0\cos\theta/a$, bằng \qty{2.66e-9}{C/m^2} ở cực.
- Trên mặt cầu, $P_\ell$ có $\ell$ không điểm, cắt mặt cầu thành $\ell + 1$ dải đổi dấu xen kẽ. $P_3$ đổi dấu tại \qty{39.2}{°}, \qty{90}{°} và \qty{140.8}{°}.
- Một điện tích trên trục cho hàm sinh, $(1 - 2xt + t^2)^{-1/2} = \sum P_\ell(x)\,t^\ell$. Với $t = r_</r_>$, hàm sinh khai triển $1/\lvert\mathbf{r} - \mathbf{r}'\rvert$.
- Hệ thức truy hồi $(\ell + 1)P_{\ell+1} = (2\ell + 1)xP_\ell - \ell P_{\ell-1}$ dựng lần lượt từng đa thức, còn công thức Rodrigues cho mỗi đa thức dưới dạng một đạo hàm.
- Các đa thức trực giao, với $\int_{-1}^{1}P_\ell^2\,\mathrm{d}x = 2/(2\ell + 1)$. Một hình thế trên mặt cầu có các trọng số $c_\ell = \tfrac{1}{2}(2\ell + 1)\int fP_\ell\,\mathrm{d}x$.
- Hai nửa $\pm 1$ có $c_1 = 3/2$, $c_3 = -7/8$, $c_5 = 11/16$ và chỉ có số hạng lẻ. Các tổng riêng vọt lố ngay cạnh xích đạo, khoảng \qty{9}{\%} bước nhảy.
- Ở xa một nhóm điện tích, thế là tổng các đa cực, $Q_\ell/r^{\ell+1}$ nhân với $P_\ell$. Mômen khác không đầu tiên thắng ở xa.
- Các điện tích $q$, $-2q$ và $q$ tại $z = d$, $0$ và $-d$ tạo thành một tứ cực. Với \qty{1}{nC} và \qty{1}{cm}, tại \qty{5}{cm} trên trục, giá trị chính xác là \qty{14.979}{V}, số hạng tứ cực \qty{14.380}{V} và tổng tới $\ell = 4$ là \qty{14.955}{V}.
- Chuỗi chỉ hội tụ bên ngoài điện tích xa nhất. Trên trục của tứ cực, mỗi số hạng bằng $(d/r)^2$ lần số hạng trước, và tại $r = d$ các số hạng thôi co lại.
- Hình thế $f(\theta)$ trên mặt cầu đưa mỗi trọng số vào trong thành $c_\ell(r/a)^\ell$ và ra ngoài thành $c_\ell(a/r)^{\ell+1}$. Các dải mịn tắt dần ở cả hai phía, nên thế ở ngoài mặt cầu trơn hơn.
- Quả cầu kim loại trong điện trường đều $E_0$ thêm vào một lưỡng cực $4\pi\varepsilon_0a^3E_0$. Điện trường tại mặt cầu là $3E_0\cos\theta$: gấp ba $E_0$ nơi điện trường đâm thẳng vào, bằng không ở hai bên.
- Quả cầu nối đất gần điện tích $q$ ở khoảng cách $d$ có điện tích ảnh $-qa/d$ tại $a^2/d$, tìm từ chuỗi mà không cần đoán. Với $a = \qty{5}{cm}$ và $d = \qty{10}{cm}$, điện tích ở phía gần dày đặc gấp 27 lần ở phía xa.
- Khi không có trục đối xứng, góc quay quanh trục cũng tách biến, thành $\cos m\varphi$ và $\sin m\varphi$ với $m$ nguyên. Phần góc trở thành $P_\ell^m(\cos\theta)$, và mỗi bậc $\ell$ có $2\ell + 1$ hàm điều hòa cầu thực.
- Hàm điều hòa bậc $\ell$ có $\ell$ đường nút: $\ell - m$ vòng vĩ tuyến và $m$ vòng tròn lớn qua hai cực.
- Địa từ học chia thang các hàm điều hòa theo Schmidt, để mọi hình cùng bậc có bình phương trung bình $1/(2\ell + 1)$. Cơ học lượng tử chia thang $Y_\ell^m$ cho tích phân bằng một; $Y_1^0 = 0{,}489\cos\theta$, trong khi hàm Schmidt là $\cos\theta$.
- IGRF-14 viết từ trường Trái Đất bằng các hệ số Gauss $g_n^m$, $h_n^m$ tới bậc 13, gồm 195 con số. Ba hệ số bậc 1 là một lưỡng cực đặt ở tâm: năm 2025, $B_0 = \qty{29733}{nT}$, mômen \qty{7.69e22}{A.m^2} và độ nghiêng \qty{9.21}{°}.
- Công suất của bậc $n$ là $R_n = (n + 1)\sum\left[(g_n^m)^2 + (h_n^m)^2\right]$. Ở mặt đất lưỡng cực chiếm \qty{92.9}{\%}; tại mặt trên của lõi, các bậc từ 2 tới 13 mang công suất xấp xỉ nhau.
- Chỗ phình của Trái Đất là số hạng đới $J_2 = \qty{1.0826e-3}{}$. Nó làm mặt phẳng quỹ đạo quay với $\dot\Omega = -\tfrac{3}{2}nJ_2(R/a)^2\cos i$, và quỹ đạo ở độ cao \qty{800}{km} giữ nhịp với Mặt Trời khi $i = \qty{98.60}{°}$.
- Tại Hà Nội cuối năm 2026, mô hình cho $F = \qty{45.70}{\mu T}$ và $I = \qty{31.93}{°}$, còn riêng lưỡng cực cho \qty{31.4}{\mu T}. Ba tư thế của điện thoại khử được độ lệch của con chip, và tấm ván nghiêng làm dịch $H$ và $Z$ nhưng không dịch $F$.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $a$ | bán kính của mặt cầu, của Trái Đất hay của quỹ đạo | @sec:lgd-spherical |
| $r$ | khoảng cách tới tâm | @sec:lgd-spherical |
| $\theta$ | góc tính từ trục, góc cực | @sec:lgd-spherical |
| $\varphi$ | góc quay quanh trục, kinh độ đông | @sec:lgd-spherical |
| $V$ | thế, điện thế hay thế từ | @sec:lgd-spherical |
| $x$ | biến $\cos\theta$ | @sec:lgd-spherical |
| $\ell$ | bậc của đa thức Legendre hay hàm điều hòa | @sec:lgd-spherical |
| $P_\ell$ | đa thức Legendre bậc $\ell$ | @sec:lgd-spherical |
| $p$ | mômen lưỡng cực điện | @sec:lgd-spherical |
| $\sigma$ | mật độ điện tích mặt | @sec:lgd-spherical |
| $f(\theta)$ | hình trên mặt cầu | @sec:lgd-polynomials |
| $c_\ell$ | trọng số của $P_\ell$ trong một hình | @sec:lgd-polynomials |
| $Q_\ell$ | mômen trục $\sum_i q_i z_i^\ell$ | @sec:lgd-multipoles |
| $E_0$ | điện trường đều đặt quả cầu vào | @sec:lgd-spheres |
| $m$ | cấp của hàm điều hòa, số lần lặp quanh trục | @sec:lgd-harmonics |
| $P_\ell^m$ | hàm Legendre liên kết | @sec:lgd-harmonics |
| $S_\ell^m$ | hàm bán chuẩn hóa Schmidt | @sec:lgd-harmonics |
| $Y_\ell^m$ | hàm điều hòa cầu phức của cơ học lượng tử | @sec:lgd-harmonics |
| $n$ | bậc trong các bảng IGRF, hay tốc độ góc của vệ tinh | @sec:lgd-earth |
| $g_n^m$ | hệ số Gauss của số hạng cosin | @sec:lgd-earth |
| $h_n^m$ | hệ số Gauss của số hạng sin | @sec:lgd-earth |
| $X$ | thành phần hướng bắc của từ trường Trái Đất | @sec:lgd-earth |
| $Y$ | thành phần hướng đông của từ trường Trái Đất | @sec:lgd-earth |
| $Z$ | thành phần hướng xuống của từ trường Trái Đất | @sec:lgd-earth |
| $F$ | độ lớn của từ trường Trái Đất | @sec:lgd-earth |
| $H$ | thành phần nằm ngang của từ trường Trái Đất | @sec:lgd-earth |
| $D$ | góc từ thiên, góc của $H$ lệch về phía đông so với hướng bắc thật | @sec:lgd-earth |
| $I$ | góc từ khuynh, góc của từ trường dưới mặt phẳng ngang | @sec:lgd-earth |
| $J_2$ | hệ số đới đo độ dẹt của Trái Đất | @sec:lgd-earth |
| $\dot\Omega$ | tốc độ quay của nút quỹ đạo | @sec:lgd-earth |
