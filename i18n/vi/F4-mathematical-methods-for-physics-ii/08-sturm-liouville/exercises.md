---
title: Bài tập
source: content/F4-mathematical-methods-for-physics-ii/08-sturm-liouville/exercises.md
source_hash: "237d1f36"
translator: agent
reviewed_by: ""
---

## Phần mở đầu

::: exercise exr:stl-predict-check {level=1 kind=computation}
Hãy quay lại @fig:stl-predict và dự đoán của bạn. Sợi dây là sợi dây của @ex:stl-two-densities. (a) Tần số $f_1 = \qty{19.232}{Hz}$ gần với tần số thứ nhất của sợi dây toàn bằng dây nhẹ hay toàn bằng dây nặng hơn? (b) Trên nửa nặng, mode thứ nhất là $C_1\sin\bigl(2\theta_1(L - x)/a\bigr)$. Tìm chỗ nó lớn nhất, và cho biết hình nào trong A, B và C là đúng. (c) So sánh độ lệch lớn nhất với độ lệch tại chỗ nối. (d) Vì sao cái bướu nghiêng về phía ấy?
:::

::: exercise exr:stl-chain-series {level=1 kind=computation}
(a) Cộng năm số hạng đầu của chuỗi $S(z)$ trong @eq:stl-chain-series tại $z = 1{,}4$ và tại $z = 1{,}5$. (b) Nối hai giá trị bằng một đường thẳng, và tìm chỗ nó cắt trục không. So sánh với không điểm $1{,}4458$. (c) Tổng đầy đủ là $S(1{,}4) = 0{,}02009$ và $S(1{,}5) = -0{,}02297$. Làm lại (b) với hai giá trị này. (d) Tìm tần số thấp nhất của sợi xích dài \qty{1.20}{m}.
:::

## Một dạng cho nhiều bài toán

::: exercise exr:stl-cone {level=2 kind=derivation}
Một thanh đồng được tiện thành hình nón mảnh cụt ở cả hai đầu, nên tiết diện tăng theo $A \propto x^2$ từ $x_0 = \qty{0.10}{m}$ tới $x_1 = \qty{0.30}{m}$, đo từ đỉnh của hình nón đầy đủ (@fig:stl-exr-cone). Thanh được bọc xốp, và hai đầu nhúng trong nước đá. Đồng có $D = \qty{1.16e-4}{m^2/s}$. (a) Viết phương trình mode của @sec:stl-form, rồi đặt $X = Y/x$ để chứng tỏ rằng $Y'' + (\lambda/D)\,Y = 0$. (b) Chứng tỏ rằng các mode là $X_n = \sin\bigl(n\pi(x - x_0)/\ell\bigr)/x$, với $\ell = x_1 - x_0$, và tìm $\tau_1 = 1/\lambda_1$ cùng $\tau_2$. (c) Mode thứ nhất đạt đỉnh ở đâu? (d) Chứng tỏ rằng $X_1$ và $X_2$ trực giao với hàm trọng $x^2$, và tìm tích phân chồng của chúng khi bỏ hàm trọng.
:::

::: figure fig:stl-exr-cone {fig=f4-08-exr-cone width=0.8}
Hình nón bằng đồng của @exr:stl-cone, với tiết diện tăng theo $x^2$ từ $x = \qty{0.10}{m}$ tới $x = \qty{0.30}{m}$ và hai đầu nhúng nước đá. (a) Thanh. (b) Mode thứ nhất (màu nhấn), với đỉnh tại $x = \qty{0.178}{m}$, gần đầu mảnh hơn là điểm giữa (nét đứt).
:::

::: exercise exr:stl-horn {level=3 kind=derivation}
Trong một cái loa kèn có tiết diện $A(x)$ tăng chậm, âm thanh với áp suất $P(x)\cos\omega t$ tuân theo phương trình loa kèn Webster $(AP')' + (\omega/c)^2 A P = 0$. Xét loa kèn hàm mũ, $A = A_0 e^{x/\ell}$, và $c = \qty{343}{m/s}$. (a) Chỉ ra $p$, $q$, $w$ và $\lambda$ của @eq:stl-form. (b) Chứng tỏ rằng $P'' + P'/\ell + (\omega/c)^2 P = 0$, rồi giải bằng $P = e^{sx}$. (c) Chứng tỏ rằng âm thanh chỉ truyền dọc loa kèn thành sóng khi tần số cao hơn tần số cắt $f_\mathrm{c} = c/(4\pi\ell)$. (d) Tìm $f_\mathrm{c}$ cho loa kèn có tiết diện tăng gấp đôi sau mỗi \qty{10}{cm}.
:::

## Các mode thực và trực giao

::: exercise exr:stl-orth-1-3 {level=2 kind=computation}
Làm lại @ex:stl-orthogonal-knot cho mode 1 và mode 3 của sợi dây có hai mật độ. Mode 3 có $\theta_3 = \pi$, nên nó là $\sin(\pi x/a)$ trên nửa nhẹ và $\tfrac{1}{2}\sin\bigl(2\pi(L - x)/a\bigr)$ trên nửa nặng. (a) Tìm tích phân chồng có trọng số trên mỗi nửa, và chứng tỏ rằng chúng triệt tiêu nhau. (b) Tìm tích phân chồng khi bỏ hàm trọng. (c) Vì sao $C_3 = \tfrac{1}{2}$?
:::

::: exercise exr:stl-nodes {level=1 kind=computation}
Các không điểm của $S$ là $1{,}4458$, $7{,}6178$, $18{,}7218$ và $34{,}7601$. (a) Tìm ba điểm đứng yên của mode 4 trên sợi xích dài \qty{80}{cm}. (b) Kiểm tra rằng giữa hai điểm đứng yên liền nhau của mode 4 có một điểm đứng yên của mode 3, tại \qty{6.18}{cm} và \qty{32.55}{cm}. (c) Tìm $f_4$.
:::

::: exercise exr:stl-springs {level=2 kind=derivation}
Sợi dây \qty{1.0}{g/m} của @ex:stl-two-densities, dài \qty{1.0}{m} và căng \qty{4.0}{N}, được buộc dọc theo chiều dài vào một lớp lò xo mềm với $s = \qty{40}{N/m^2}$, như hàng cuối của bảng trong @sec:stl-form. (a) Chứng tỏ rằng các mode vẫn là $\sin(n\pi x/L)$, với $\omega_n^2 = \bigl(F_\mathrm{T}(n\pi/L)^2 + s\bigr)/\mu$. (b) Tìm $f_1$, $f_2$ và $f_3$, cùng tỉ số giữa chúng. (c) Dùng thương Rayleigh của @sec:stl-rayleigh để chứng tỏ rằng $\omega^2 > 0$ với mọi mode khi $s \ge 0$. (d) Giá trị $s$ âm có nghĩa là gì, và sợi dây sẽ ra sao nếu $\omega_1^2 < 0$?
:::

## Khai triển theo các mode

::: exercise exr:stl-tilt-energy {level=2 kind=computation}
Kiểm tra hệ số thứ nhất của dạng nghiêng trong @sec:stl-expansion. (a) Lấy tích phân chuỗi của $S$ theo từng số hạng để chứng tỏ rằng $\int_0^1 (1 - u)\,S(zu)\,\mathrm{d}u = \sum_k (-z)^k/\bigl((k!)^2(k + 1)(k + 2)\bigr)$. (b) Tính tổng chuỗi tại $z = 1{,}4458$, và dùng $N_1/L = 0{,}26951$ để tìm $c_1$. (c) Tìm phần của bình phương trung bình $\int f^2\,\mathrm{d}u$ nằm trong mode 1, và phần năng lượng $z_1 c_1^2 N_1/(L/2)$.
:::

::: exercise exr:stl-knot-pluck {level=2 kind=derivation}
Sợi dây của @ex:stl-two-densities được kéo lệch \qty{5}{mm} tại chỗ nối rồi buông ra (@fig:stl-exr-knot-pluck). (a) Dùng $F_\mathrm{T}X_n'' = -\omega_n^2\mu X_n$ và lấy tích phân từng phần hai lần để chứng tỏ rằng $\int_0^L \mu f X_n\,\mathrm{d}x = F_\mathrm{T}\,\Delta\,X_n(a)/\omega_n^2$, trong đó $\Delta = h/a + h/(L - a)$ là độ thay đổi độ dốc của $f$ tại chỗ nối. (b) Tìm $c_1$, với $N_1 = \qty{1.0}{g}$. (c) Vì sao $c_3$ bằng không? (d) Công của lực kéo là $\tfrac{1}{2}F_\mathrm{T}\int f'^2\,\mathrm{d}x$. Bao nhiêu phần của nó đi vào mode 1?
:::

::: figure fig:stl-exr-knot-pluck {fig=f4-08-exr-knot-pluck width=0.8}
Sợi dây có hai mật độ bị kéo lệch tại chỗ nối, như trong @exr:stl-knot-pluck. (a) Dạng lúc đầu (màu nhấn) và tổng hai mode đầu (nét đứt). (b) Phần năng lượng trong các mode 1 tới 5: \qty{73.0}{\%}, \qty{13.9}{\%}, $0$, \qty{4.0}{\%} và \qty{2.3}{\%}.
:::

## Thương Rayleigh

::: exercise exr:stl-rayleigh-knot {level=1 kind=computation}
Dùng dạng thử $Y = \sin(\pi x/L)$ trong @eq:stl-rayleigh cho sợi dây của @ex:stl-two-densities. (a) Tìm thương, và tần số mà nó cho. (b) Chứng tỏ rằng đó là tần số của sợi dây đồng đều có mật độ bằng mật độ trung bình. (c) Nó cao hơn $f_1 = \qty{19.232}{Hz}$ bao nhiêu phần trăm?
:::

::: exercise exr:stl-trials {level=2 kind=computation}
Tính tay thương Rayleigh $RL$ của sợi xích treo với các dạng thử (a) $(1 - u)^2$, (b) $1 - u^2$ và (c) $1 - \sqrt{u}$, trong đó $u = x/L$ (@fig:stl-exr-trials). (d) Cho tần số của sợi xích dài \qty{80}{cm} ứng với mỗi dạng thử. (e) Dạng thử $1 - \sqrt{u}$ có độ dốc vô hạn ở đầu dưới, vậy mà thương của nó bằng thương của đường thẳng. Vì sao nó vẫn được phép dùng?
:::

::: figure fig:stl-exr-trials {fig=f4-08-exr-trials width=0.8}
Các dạng thử cho sợi xích treo của @exr:stl-trials, với độ cao hướng lên phía trên trang: mode thứ nhất (màu nhấn), $(1 - u)^2$ (nét đứt), $1 - u^2$ (nét chấm) và $1 - \sqrt{u}$ (nét mảnh). Dạng nào cũng bằng không tại móc.
:::

::: exercise exr:stl-bead {level=3 kind=derivation}
Một hạt có khối lượng $M = m\,\mu L$ treo ở đầu dưới sợi xích (@fig:stl-exr-bead). (a) Chứng tỏ rằng lực căng là $\mu g(x + mL)$, và hạt áp cho đầu dưới điều kiện $X'(0) = -\lambda X(0)$. (b) Giờ thương tính cả hạt ở mẫu số: $R = \int_0^L (x + mL)\,Y'^2\,\mathrm{d}x/\bigl(\int_0^L Y^2\,\mathrm{d}x + mL\,Y(0)^2\bigr)$. Chứng tỏ rằng dạng thử thẳng cho $RL = (1/2 + m)/(1/3 + m)$. (c) Giá trị chính xác của $\lambda_1 L$ là $1{,}18083$, $1{,}11603$, $1{,}06807$ và $1{,}01593$ với $m = 0{,}5$, $1$, $2$ và $10$. Hãy so sánh. (d) Khi hạt nặng, cả hai tiến tới giá trị nào, và vì sao?
:::

::: figure fig:stl-exr-bead {fig=f4-08-exr-bead width=0.8}
Sợi xích treo có một hạt ở đầu dưới, như trong @exr:stl-bead. (a) Mode thứ nhất khi $m = 1$ (màu nhấn) và dạng thử thẳng (nét đứt). (b) Giá trị chính xác của $\lambda_1 L$ (màu nhấn) và cận theo dạng thử thẳng $(1/2 + m)/(1/3 + m)$ (nét đứt) theo tỉ số khối lượng $m$ từ $0$ tới $10$; cả hai giảm dần về $1$, tức con lắc đơn.
:::

## Các mode đa thức

::: exercise exr:stl-legendre-p3 {level=1 kind=computation}
(a) Thay $P_3 = \tfrac{1}{2}(5x^3 - 3x)$ vào @eq:stl-legendre và tìm giá trị riêng của nó. (b) Tìm ba không điểm của $P_3$, và kiểm tra rằng chúng nằm xen giữa các không điểm $\pm 0{,}3400$ và $\pm 0{,}8611$ của $P_4$. (c) Chứng tỏ rằng $P_3$ và $P_1$ trực giao với hàm trọng $1$.
:::

::: exercise exr:stl-laguerre {level=1 kind=computation}
(a) Kiểm tra rằng $L_2 = \tfrac{1}{2}(x^2 - 4x + 2)$ là nghiệm của $xX'' + (1 - x)X' + \lambda X = 0$ với $\lambda = 2$. (b) Chứng tỏ rằng $L_1$ và $L_2$ trực giao với hàm trọng $e^{-x}$ trên $0 < x < \infty$. Dùng $\int_0^\infty x^n e^{-x}\,\mathrm{d}x = n!$. (c) Tìm hai không điểm của $L_2$.
:::

::: exercise exr:stl-gram-legendre {level=2 kind=derivation}
(a) Làm cho $x^3$ trực giao với $1$, $x$ và $x^2$ theo hàm trọng $1$ trên $-1 < x < 1$, như trong @ex:stl-gram. Tích phân chồng nào bằng không nhờ tính đối xứng? (b) Nhân kết quả với một hệ số để nó bằng $1$ tại $x = 1$, rồi so với $P_3$. (c) Làm lại (a) với hàm trọng $e^{-x^2}$ trên cả trục số, rồi so với $H_3$. (d) Vì sao hai đáp số chỉ khác nhau ở hệ số của $x$?
:::

## Phép bắn

::: exercise exr:stl-secant {level=2 kind=computation}
Quy tắc cát tuyến thay phép chia đôi bằng không điểm của đường thẳng đi qua hai phát bắn gần nhất (@fig:stl-exr-secant). (a) Với sợi xích trơn, phát bắn lệch $+0{,}11543$ tại $\Lambda = 1{,}2$ và $-0{,}10041$ tại $\Lambda = 1{,}7$. Tìm $\Lambda$ kế tiếp. (b) Các phát bắn sau đó cho $1{,}443777$ và $1{,}445812$, với độ lệch $8{,}7 \times 10^{-4}$ và $-6{,}5 \times 10^{-6}$. Sai số giảm bao nhiêu lần sau mỗi bước? (c) Cần bao nhiêu bước cát tuyến, và bao nhiêu lần chia đôi, để sai số xuống dưới $10^{-8}$? (d) Khi nào quy tắc cát tuyến có thể hỏng ở chỗ phép chia đôi không hỏng?
:::

::: figure fig:stl-exr-secant {fig=f4-08-exr-secant width=0.8}
Quy tắc cát tuyến của @exr:stl-secant cho sợi xích trơn. Độ lệch $X(1)$ theo $\Lambda$ từ $1{,}1$ đến $1{,}8$ (màu nhấn), hai phát bắn tại $1{,}2$ và $1{,}7$ (chấm tròn), và đường thẳng qua chúng (nét đứt), cắt trục không tại $1{,}4674$. Giá trị riêng thật $1{,}4458$ nằm hơi lệch về bên trái.
:::

::: exercise exr:stl-shoot-bead {level=3 kind=computation}
Xét sợi xích của @ex:stl-shoot-bead, với hạt nặng bằng cả sợi xích. (a) Các phát bắn tại $\Lambda = 10$ và $\Lambda = 20$ cắt trục không một lần và hai lần trên sợi xích. Điều đó cho biết gì về $\lambda_2 L$? (b) Phép chia đôi cho $\lambda_2 L = 16{,}660$. Tìm $f_2$ khi $L = \qty{80}{cm}$, và tỉ số $f_2/f_1$. (c) Ở mode 2, sợi xích đung đưa rộng gấp tới $3{,}75$ lần hạt, và nút của nó nằm cao hơn hạt \qty{4.85}{cm}. Giải thích vì sao hạt gần như đứng yên. (d) Vì sao tỉ số $f_2/f_1$ lớn hơn nhiều so với sợi xích trơn?
:::

## Bài thực hành

::: exercise exr:stl-lab-g {level=2 kind=computation}
Dùng các số khung hình mẫu của @sec:stl-chain-lab. (a) Khớp đường thẳng $T^2 = sL + b$ với năm điểm, để tung độ gốc $b$ tự do. Tìm $g$ từ $s$ với $\lambda_1 L = 1{,}4458$. (b) Một bạn dùng định luật con lắc $T = 2\pi\sqrt{L/g}$ với cùng hệ số góc. Bạn ấy được $g$ bằng bao nhiêu, và vì sao giá trị đó sai đúng $1{,}4458$ lần? (c) Mỗi chiều dài đều bị đo ngắn đi \qty{5}{mm}. Trong $s$ và $b$, đại lượng nào thay đổi, và giá trị $g$ nào vẫn đáng tin?
:::

::: exercise exr:stl-lab-node {level=2 kind=computation}
Các không điểm của mode $n$ trên sợi xích nằm ở chỗ $\lambda_n x$ bằng một trong các giá trị riêng nhỏ hơn $\lambda_k L$ (@fig:stl-exr-node). (a) Chứng minh điều này từ dạng $S(\lambda_n x)$ và điều kiện tại móc. (b) Tìm hai nút của mode 3 trên sợi xích dài \qty{80}{cm}. (c) Tìm $f_3$, và nhịp đặt cho máy đếm nhịp để tay đẩy mỗi nhịp một lần mà dựng được mode 3. (d) Vì sao quay mode 3 khó hơn mode 2?
:::

::: figure fig:stl-exr-node {fig=f4-08-exr-node width=0.8}
Các nút của sợi xích trong @exr:stl-lab-node, với độ cao hướng lên trên trang. Mode 2 (nét đứt) cắt trục không tại $0{,}1898\,L$, còn mode 3 (màu nhấn) tại $0{,}0772\,L$ và $0{,}4069\,L$. Mỗi nút của một mode nằm ở chỗ $\lambda_n x$ bằng một giá trị riêng nhỏ hơn.
:::
