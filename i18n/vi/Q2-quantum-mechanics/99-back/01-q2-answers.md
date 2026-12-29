---
title: Đáp án bài kiểm tra
source: content/Q2-quantum-mechanics/99-back/01-q2-answers.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án của @sec:q2-are-you-ready ở đầu sách. Phần trong ngoặc sau mỗi đáp án cho biết chỗ dạy kĩ năng ấy. Nếu làm sai một câu, hãy đọc chỗ đó, rồi làm lại câu hỏi.

1. Môđun là $\sqrt{3 + 1} = 2$. Tang của pha là $1/\sqrt3$, và $z$ nằm trong góc phần tư thứ nhất của mặt phẳng, nên $\phi = \pi/6$. Vậy $z = 2e^{i\pi/6}$. Muốn bình phương, hãy bình phương môđun và nhân đôi pha: $z^2 = 4e^{i\pi/3} = 2 + 2\sqrt3\,i$. Số liên hợp là $z^* = \sqrt3 - i$, và $z^*z = 4$, bằng bình phương của môđun. (M2, @sec:sho-complex.)
2. $|1 + e^{i\delta}|^2 = (1 + e^{i\delta})(1 + e^{-i\delta}) = 2 + e^{i\delta} + e^{-i\delta} = 2 + 2\cos\delta = 4\cos^2(\delta/2)$. Nó lớn nhất, bằng 4, tại $\delta = 0, \pm2\pi, \ldots$ Nó bằng không tại $\delta = \pm\pi, \pm3\pi, \ldots$ Đây là hình ảnh giao thoa của hai khe. (M2, @sec:sho-complex và @sec:itf-two-sources.)
3. $AB = \begin{pmatrix}0&-1\\1&0\end{pmatrix}$ và $BA = \begin{pmatrix}0&1\\-1&0\end{pmatrix}$, nên $AB - BA = \begin{pmatrix}0&-2\\2&0\end{pmatrix}$. Thứ tự có quan trọng. Chương 6 cho thấy điều đó có nghĩa gì với các phép đo. (math3:A1.)
4. Điều kiện $(2 - \lambda)^2 - 1 = 0$ cho $\lambda = 3$ và $\lambda = 1$. Các vectơ riêng là $(1, 1)$ và $(1, -1)$. Tích vô hướng của chúng là $1 - 1 = 0$, nên chúng vuông góc. (M2, @sec:cpl-eigenvalues; math3:A1.)
5. Hai hình dạng là $\sin(\pi x/L)$, một nhịp cong, và $\sin(2\pi x/L)$, hai nhịp cong với một nút ở giữa. Hình thứ nhất giống nhau ở hai bên điểm giữa, còn hình thứ hai đổi dấu. Vì vậy mỗi mẩu của tích ở bên trái triệt tiêu một mẩu ở bên phải. Nếu tính ra, tích ấy là $\frac12\left[\cos(\pi x/L) - \cos(3\pi x/L)\right]$, và tích phân của cả hai số hạng đều bằng không. (M2, @sec:stw-string-modes và @sec:stw-fourier-series.)
6. Năng lượng sang rồi trở về với tần số bằng hiệu của hai tần số, $\qty{0.02}{Hz}$. Vậy con lắc thứ nhất lại có toàn bộ năng lượng sau $1/\qty{0.02}{Hz} = \qty{50}{s}$, và con lắc thứ hai có nó ở giữa chừng, sau $\qty{25}{s}$. (M2, @sec:cpl-beats.)
7. Trên sợi dây nặng, sóng chỉ nhanh bằng một nửa, vì tốc độ tỉ lệ nghịch với căn bậc hai của khối lượng trên mỗi mét. Biên độ quay về bằng $(v_2 - v_1)/(v_2 + v_1) = (1 - 2)/(1 + 2) = -\frac13$ biên độ ban đầu. Dấu trừ nói rằng xung bị lộn ngược. Năng lượng tỉ lệ với bình phương biên độ, nên $\frac19$ quay về và $\frac89$ đi tiếp. (M2, @sec:trw-reflection.)
8. Từ $E = \hbar^2k^2/(2m_\mathrm{e})$, bạn có $k = \sqrt{150/0{,}0381}\ \mathrm{nm^{-1}} = \qty{62.7}{nm^{-1}}$. Bước sóng là $\lambda = 2\pi/k = \qty{0.100}{nm}$, cỡ kích thước của một nguyên tử. (Q1, @sec:dbw-de-broglie.)
9. $\int_0^{L/4}\frac2L\sin^2\frac{\pi x}{L}\,\mathrm{d}x = \frac14 - \frac{1}{2\pi} = 0{,}091$. Con số này nhỏ hơn một phần tư, vì hàm sóng nhỏ ở gần tường. (Q1, @sec:sch-born và @sec:sch-box.)
10. $E_1 = \pi^2 \times \qty{0.0381}{eV.nm^2}/(\qty{1.00}{nm})^2 = \qty{0.376}{eV}$, và $E_2 = 4E_1 = \qty{1.504}{eV}$. Photon có $3E_1 = \qty{1.128}{eV}$, nên bước sóng của nó là $1239{,}8/1{,}128 = \qty{1099}{nm}$, trong vùng hồng ngoại. (Q1, @sec:sch-box.)
11. Hệ thức Heisenberg cho $\Delta p \ge \hbar/(2\Delta x)$. Động lượng trung bình bằng không, nên trung bình của $p^2$ là $(\Delta p)^2$. Động năng nhỏ nhất là $\hbar^2/(8m_\mathrm{e}\,\Delta x^2) = \frac14 \times 0{,}0381/0{,}010 = \qty{0.95}{eV}$. (Q1, @sec:wpk-heisenberg.)
12. Bộ lọc thứ hai cho một nửa qua, và bộ lọc thứ ba cho một nửa của phần ấy: $\frac14$ qua được cả hai. Không có bộ lọc thứ hai thì không gì qua được, vì một nguyên tử của chùm $+z$ không bao giờ được tìm thấy trong $-z$. Với bộ lọc nghiêng, phần qua được là $\cos^2 30° = \frac34$. (Q1, @sec:stg-filters.)
13. Độ tản mát là căn bậc hai của số đếm trung bình, $\sqrt{400} = 20$, hay 5 phần trăm. Muốn có 1 phần trăm, bạn cần $1/\sqrt N = 0{,}01$, nên $N = 10\,000$. (Q1, @sec:dcy-poisson.)
14. $U_\mathrm{eff} = \dfrac{L^2}{2mr^2} - \dfrac{C}{r}$. Độ dốc của nó bằng không khi $L^2/(mr^3) = C/r^2$, tức là tại $r = L^2/(mC)$. Một vật có $r$ đứng yên ở đó thì giữ nguyên khoảng cách: quỹ đạo là một đường tròn. (M1, @sec:central-forces và @sec:effective-potential.)
15. $\mu = \dfrac{1{,}0 \times 3{,}0}{1{,}0 + 3{,}0}\ \mathrm{kg} = \qty{0.75}{kg}$. Khi đó $\omega = \sqrt{3{,}0/0{,}75}\ \mathrm{s^{-1}} = \qty{2.0}{s^{-1}}$, và chu kì là $2\pi/\omega = \qty{3.1}{s}$. (M1, @sec:centre-of-mass-frame; M2, @sec:sho-solution.)
