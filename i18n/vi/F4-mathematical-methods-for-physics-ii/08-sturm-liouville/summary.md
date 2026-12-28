---
title: Tóm tắt
source: content/F4-mathematical-methods-for-physics-ii/08-sturm-liouville/summary.md
source_hash: "cca4a7cc"
translator: agent
reviewed_by: ""
---

- Sợi dây có hai mật độ, sợi xích treo và thanh có tiết diện thay đổi đều tách biến về cùng một dạng, $(pX')' - qX + \lambda wX = 0$, với một điều kiện ở mỗi đầu. Hàm trọng $w$ chứa quán tính, chẳng hạn khối lượng trên đơn vị chiều dài.
- Trên sợi dây có hai mật độ, mode là một hàm sin trên mỗi đoạn dây, nối tại chỗ nối với cùng giá trị và cùng độ dốc. Sợi dây dài \qty{1.0}{m}, căng \qty{4.0}{N}, với hai nửa \qty{1.0}{g/m} và \qty{4.0}{g/m}, dao động ở \qty{19.232}{Hz}, \qty{44.013}{Hz} và \qty{63.246}{Hz}, theo tỉ số $1 : 2{,}289 : 3{,}289$.
- Sợi xích treo có lực căng $\mu g x$, tăng từ không ở đầu dưới. Các mode của nó là $S(\lambda x)$ với $S(z) = \sum(-z)^k/(k!)^2$, và cái móc đòi hỏi $S(\lambda L) = 0$, tại $\lambda L = 1{,}4458$, $7{,}6178$ và $18{,}7218$.
- Sợi xích dài \qty{80}{cm} lắc ở \qty{0.6701}{Hz}, \qty{1.5382}{Hz} và \qty{2.4115}{Hz}, bất kể khối lượng. Điểm đứng yên của mode 2 cách đầu dưới \qty{15.18}{cm}.
- Toán tử $-(pX')' + qX$ đối xứng: với các điều kiện ở hai đầu, $\int v\,\mathcal{L}u\,\mathrm{d}x = \int u\,\mathcal{L}v\,\mathrm{d}x$. Cũng như ma trận đối xứng, các giá trị riêng của nó là thực.
- Hai mode có giá trị riêng khác nhau thì trực giao có trọng số, $\int w X_m X_n\,\mathrm{d}x = 0$. Trên sợi dây có hai mật độ, hai nửa cho \qty{0.19148}{g} và \qty{-0.19148}{g} với mode 1 và mode 2, còn tích phân chồng không có hàm trọng là \qty{0.14361}{m}.
- Năng lượng của các mode cộng được với nhau, vì các số hạng chéo của động năng là tích phân chồng có trọng số.
- Mode ứng với giá trị riêng thứ $n$ có $n - 1$ không điểm bên trong. Trên sợi xích, các không điểm dồn về phía đầu dưới, nơi sóng chạy chậm.
- Mọi dạng đều là tổng các mode, với $c_n = \int w f X_n\,\mathrm{d}x/N_n$ và chuẩn $N_n = \int w X_n^2\,\mathrm{d}x$. Với mỗi số mode, các hệ số này cho sai số bình phương trung bình nhỏ nhất.
- Sợi xích buông ra từ dạng nghiêng thẳng giữ \qty{95.68}{\%} năng lượng trong mode 1. Một mode để lại \qty{0.73}{\%} bình phương trung bình, nhưng trong năng lượng các mode cao có trọng số lớn hơn.
- Các mode là đầy đủ: sai số bình phương trung bình của các tổng riêng tiến tới không với mọi dạng có $\int w f^2\,\mathrm{d}x$ hữu hạn.
- Thương Rayleigh $R[Y] = \int(pY'^2 + qY^2)\,\mathrm{d}x/\int wY^2\,\mathrm{d}x$ của mọi dạng thử triệt tiêu ở các đầu bị giữ thì không nhỏ hơn $\lambda_1$. Sai số của nó là vô cùng bé bậc hai theo sai số của dạng.
- Dạng thử thẳng cho sợi xích, tức thanh cứng, cho $\lambda_1 L \le 1{,}5$, và \qty{0.6826}{Hz} so với \qty{0.6701}{Hz}. Dạng thử $(1 - u)(1 - 0{,}39u)$ cho $1{,}44603$, chỉ cao hơn \qty{0.016}{\%}.
- Các đa thức Legendre, Hermite và Laguerre là các mode của những bài toán Sturm-Liouville với $p = 1 - x^2$, $p = w = e^{-x^2}$ và $p = x\,e^{-x}$, $w = e^{-x}$. Giá trị riêng của chúng là $n(n + 1)$, $2n$ và $n$, và mỗi họ trực giao với hàm trọng riêng.
- Một toán tử giữ nguyên bậc của đa thức thì có các mode là đa thức. Làm cho $1$, $x$, $x^2$, $\dots$ trực giao theo hàm trọng dựng ra đúng họ ấy, nên hàm trọng quyết định họ.
- Phép bắn tìm được các mode của mọi sợi xích: đi từng bước $X' = Z/p$, $Z' = (q - \lambda w)X$ từ một đầu bằng Runge-Kutta, và đổi $\lambda$ tới khi điều kiện ở đầu xa được thoả. Chia đôi theo độ lệch cho $\lambda_1 L = 1{,}4458$ với sợi xích trơn và $1{,}1160$ khi có một hạt nặng bằng sợi xích.
- Số không điểm của một phát bắn cho biết khoảng kẹp chứa mode nào. Runge-Kutta bậc bốn với $20$ bước chính xác tới $4 \times 10^{-6}$, còn Euler với $160$ bước vẫn lệch $0{,}012$.
- Bài thực hành quay video một sợi xích bi ở năm chiều dài. Chu kì theo đúng $T = \qty{1.6684}{s/m^{1/2}} \times \sqrt{L}$, cho $g$ chính xác tới chừng \qty{0.05}{\%}, và nút của mode 2 nằm ở $\lambda_1/\lambda_2 = 0{,}1898$ chiều dài.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mu$ | khối lượng trên đơn vị chiều dài của dây hay xích | @sec:stl-form |
| $u$ | độ lệch ngang của dây, về sau là độ cao $x/L$ | @sec:stl-form |
| $F_\mathrm{T}$ | lực căng của dây hay xích | @sec:stl-form |
| $X(x)$ | hình dạng của một mode, hàm riêng | @sec:stl-form |
| $\omega$ | tần số góc của mode | @sec:stl-form |
| $k$ | số sóng $\omega\sqrt{\mu/F_\mathrm{T}}$ của dây | @sec:stl-form |
| $L$ | chiều dài của dây hay xích | @sec:stl-form |
| $\lambda$ | giá trị riêng, bằng $\omega^2/g$ với sợi xích | @sec:stl-form |
| $S(z)$ | chuỗi luỹ thừa cho các mode của sợi xích | @sec:stl-form |
| $z_n$ | không điểm thứ $n$ của $S$ | @sec:stl-form |
| $A$ | diện tích tiết diện của thanh | @sec:stl-form |
| $p(x)$ | hàm lực căng hay độ dẫn trong dạng Sturm-Liouville | @sec:stl-form |
| $q(x)$ | số hạng lò xo trong dạng Sturm-Liouville | @sec:stl-form |
| $w(x)$ | hàm trọng, chứa quán tính của bài toán | @sec:stl-form |
| $s$ | độ cứng trên mỗi đơn vị chiều dài của lớp lò xo | @sec:stl-form |
| $\mathcal{L}$ | toán tử Sturm-Liouville $-(pX')' + qX$ | @sec:stl-eigen |
| $f(x)$ | hình dạng khai triển theo các mode | @sec:stl-expansion |
| $c_n$ | hệ số của mode $n$ trong khai triển | @sec:stl-expansion |
| $N_n$ | chuẩn của mode $n$ | @sec:stl-expansion |
| $E_N$ | sai số bình phương trung bình sau $N$ mode | @sec:stl-expansion |
| $R[Y]$ | thương Rayleigh của dạng thử $Y$ | @sec:stl-rayleigh |
| $P_n$ | đa thức Legendre bậc $n$ | @sec:stl-polynomials |
| $H_n$ | đa thức Hermite bậc $n$ | @sec:stl-polynomials |
| $L_n$ | đa thức Laguerre bậc $n$ | @sec:stl-polynomials |
| $Z$ | tích $pX'$, lực kéo ngang chia cho $\mu g$ | @sec:stl-shooting |
| $\Lambda$ | giá trị riêng của sợi xích nhân với chiều dài, $\lambda L$ | @sec:stl-shooting |
| $T_1$ | chu kì của mode thứ nhất của sợi xích | @sec:stl-chain-lab |
| $C$ | hệ số $2\pi/\sqrt{g\lambda_1 L}$ trong $T_1 = C\sqrt{L}$ | @sec:stl-chain-lab |
