---
title: Tóm tắt
source: content/F4-mathematical-methods-for-physics-ii/09-legendre/summary.md
source_hash: "0108f596"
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
