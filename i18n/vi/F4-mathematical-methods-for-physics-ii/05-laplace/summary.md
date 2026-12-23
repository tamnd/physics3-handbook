---
title: Tóm tắt
source: content/F4-mathematical-methods-for-physics-ii/05-laplace/summary.md
source_hash: "7efa2ab9"
translator: agent
reviewed_by: ""
---

- Biến đổi Laplace $F(s) = \int_{0^-}^{\infty} f(t)\,e^{-st}\,\mathrm{d}t$ nhân tín hiệu với hàm mũ tắt dần và chỉ nhìn về phía trước từ $t = 0$. Với $s$ thực, nó là một diện tích: $\sin t$ tại $s = 0{,}5$ cho $0{,}8$. Biến $s$ là một tốc độ, tính bằng $\unit{s^{-1}}$.
- Hàm tắt dần $e^{-at}$ biến thành $1/(s + a)$, một cực tại $s = -a$. Hằng số biến thành $1/s$, $t^n$ thành $n!/s^{n + 1}$, $\cos\omega t$ thành $s/(s^2 + \omega^2)$ và $\sin\omega t$ thành $\omega/(s^2 + \omega^2)$. Hàm delta biến thành $1$.
- Thừa số $e^{-at}$ dịch $s$ thành $s + a$, còn thừa số $t$ cho $-F'(s)$. Vậy $t\,e^{-at}$ biến thành $1/(s + a)^2$, bằng $1/9 = 0{,}111111$ tại $a = 2$ và $s = 1$.
- Biến đổi tồn tại trên nửa mặt phẳng nằm bên phải cực ngoài cùng bên phải: $e^{at}$ cần $\operatorname{Re}s > a$. Sau đó công thức dùng được trên cả mặt phẳng. Chỉ tín hiệu tăng nhanh hơn mọi hàm mũ, như $e^{t^2}$, mới không có biến đổi. Trên trục ảo, $F(i\omega)$ là biến đổi Fourier của tín hiệu bắt đầu tại $t = 0$.
- Đạo hàm trở thành phép nhân: $f'$ biến thành $sF - f(0)$, và $f''$ thành $s^2 F - sf(0) - f'(0)$. Phương trình tuyến tính hệ số hằng trở thành đại số, chứa sẵn các giá trị ban đầu.
- Tụ điện \qty{1.0}{\mu F} ở \qty{1.0}{V}, được nối qua \qty{10}{k\Omega} vào \qty{5.0}{V}, có $V = 5/s - 4/(s + 1/\tau)$. Vậy $v = 5 - 4e^{-t/\tau}$ vôn với $\tau = \qty{10}{ms}$, bằng \qty{3.5285}{V} sau một hằng số thời gian, và đạt \qty{4.0}{V} tại \qty{13.863}{ms}.
- Dao động tự do của mạch có cùng mẫu số với mọi điều kiện ban đầu. Điều kiện ban đầu quyết định tử số, còn mạch quyết định các cực, ở đây là $(-1000 \pm 3000i)\,\unit{s^{-1}}$ với \qty{200}{\Omega}, \qty{100}{mH} và \qty{1.0}{\mu F}.
- Phân thức đơn giản đưa tỉ số các đa thức về miền thời gian, mỗi lần một cực. Hệ số của cực đơn là giới hạn che $P(p)/Q'(p)$, tức thặng dư ở Chương 2. Cực bậc $m$ thêm các số hạng từ $t\,e^{pt}$ đến $t^{m - 1}e^{pt}/(m - 1)!$.
- Cực phức đi theo cặp liên hợp và cho tiếng ngân tắt dần. Bậc thang \qty{5.0}{V} đặt vào mạch ở phần mở đầu cho $v_C = 5\bigl[1 - e^{-\alpha t}(\cos\omega_\mathrm{d}t + \tfrac{1}{3}\sin\omega_\mathrm{d}t)\bigr]$ vôn. Điện áp đạt đỉnh \qty{6.7546}{V} tại \qty{1.0472}{ms}, vượt quá bậc thang một phần $e^{-\pi/3} = 0{,}35092$.
- Mỗi cực $\sigma + i\omega$ là một mode $e^{\sigma t}$ ngân ở $\omega$. Các cực quyết định hình dạng, các thặng dư quyết định độ lớn, và cực xa nhất về bên phải thắng ở thời điểm muộn.
- Hệ đứng yên có $Y(s) = H(s)\,X(s)$. Hàm truyền $H$ là biến đổi của đáp ứng xung, và không phụ thuộc vào đầu vào. Tích chập theo thời gian là phép nhân theo $s$.
- Các cực của đáp ứng là nghiệm của mẫu số của $H$. Hệ ổn định khi và chỉ khi mọi cực nằm ở nửa mặt phẳng trái. Cây gậy dựng thăng bằng trên một đầu, $\theta'' = 4\theta$, có cực tại $+2$, và góc nghiêng tăng từ \qty{1}{mrad} lên \qty{100}{mrad} trong \qty{2.6491}{s}.
- Đáp ứng bậc thang là $H(s)/s$. Khi mọi cực của $sY$ nằm bên trái, giá trị cuối là $\lim_{s \to 0} sY = H(0)$, và giá trị lúc đầu là $\lim_{s \to \infty} sY$. Trong mạch ở phần mở đầu, tụ điện kết thúc ở \qty{5}{V}, còn điện trở đạt đỉnh \qty{2.0854}{V} tại \qty{0.416}{ms} rồi về không.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $s$ | biến phức của biến đổi Laplace | @sec:lpl-transform |
| $\sigma$ | phần thực của $s$ hay của một cực | @sec:lpl-transform |
| $\omega$ | phần ảo của $s$ hay của một cực, một tần số góc | @sec:lpl-transform |
| $F(s)$ | biến đổi Laplace của $f(t)$ | @sec:lpl-transform |
| $\mathcal{L}$ | phép biến đổi Laplace | @sec:lpl-transform |
| $V(s)$ | biến đổi của điện áp $v(t)$ | @sec:lpl-transform |
| $\tau$ | hằng số thời gian $RC$ của mạch RC | @sec:lpl-derivatives |
| $R$ | điện trở | @sec:lpl-derivatives |
| $L$ | độ tự cảm của cuộn dây | @sec:lpl-derivatives |
| $C$ | điện dung | @sec:lpl-derivatives |
| $\alpha$ | tốc độ tắt dần $R/2L$ của mạch RLC | @sec:lpl-derivatives |
| $\omega_0$ | tần số góc $1/\sqrt{LC}$ của mạch LC | @sec:lpl-derivatives |
| $\omega_\mathrm{d}$ | tần số góc của dao động tắt dần | @sec:lpl-derivatives |
| $v_C$ | điện áp trên tụ điện | @sec:lpl-partial-fractions |
| $H(s)$ | hàm truyền | @sec:lpl-transfer |
| $h(t)$ | đáp ứng xung | @sec:lpl-transfer |
| $X(s)$ | biến đổi của đầu vào $x(t)$ | @sec:lpl-transfer |
| $Y(s)$ | biến đổi của đầu ra $y(t)$ | @sec:lpl-transfer |
