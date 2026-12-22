---
title: Đáp án bài kiểm tra
source: content/F4-mathematical-methods-for-physics-ii/99-back/01-f4-answers.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án của @sec:f4-are-you-ready ở đầu cuốn sách. Sau mỗi đáp án, phần trong ngoặc nêu chương của F3 Phương pháp toán cho vật lí I dạy kĩ năng đó, và cuốn sách của Math 3.0 chứa chứng minh của nó. Nếu bạn làm sai một câu, hãy đọc chương đó, rồi làm lại câu hỏi.

1. Độ dài là $r = \sqrt{1 + 3} = 2$ và góc là $\theta = \arctan\sqrt{3} = \pi/3$, nên $z = 2e^{i\pi/3}$. Khi đó $z^3 = 8e^{i\pi} = -8$. Bằng cách nhân khai triển, $z^2 = 1 - 3 + 2i\sqrt{3} = -2 + 2i\sqrt{3}$ và $z^3 = (-2 + 2i\sqrt{3})(1 + i\sqrt{3}) = -2 - 6 + i(2\sqrt{3} - 2\sqrt{3}) = -8$. (F3, Chương 1, Số phức; math3:S23.)
2. Biên độ là $\lvert\tilde{x}\rvert = \sqrt{3{,}0^2 + 4{,}0^2} = \qty{5.0}{mm}$, và pha là $\arg\tilde{x} = -\arctan(4{,}0/3{,}0) = \qty{-0.927}{rad}$, tức $-53{,}1^\circ$. Vậy $x(t) = 5{,}0\cos(\omega t - 0{,}927)\,\unit{mm}$. (F3, Chương 1, Dao động như những mũi tên quay.)
3. $\ln(1 + x) = x - x^2/2 + x^3/3 - \cdots$, nên $\ln 1{,}1 \approx 0{,}1 - 0{,}005 + 0{,}000333 = 0{,}095333$. Số hạng đầu tiên bị bỏ đi là $-x^4/4 = -0{,}000025$, và giá trị đúng là $0{,}095310$, khác ước lượng $0{,}000023$. (F3, Chương 2, Chuỗi Taylor và Một chuỗi bị cắt chính xác đến đâu?; math3:N1.)
4. Tổng là $1/(1 - w)$. Với $w = i/2$ nó bằng $1/(1 - i/2) = (1 + i/2)/(1 + 1/4) = 0{,}8 + 0{,}4i$. (F3, Chương 2, Chuỗi Taylor; math3:N1.)
5. Tích phân bằng $\sigma\sqrt{2\pi} = 0{,}50 \times 2{,}5066 = 1{,}2533$. (F3, Chương 3, Tích phân Gauss.)
6. Với $u = t$ và $\mathrm{d}v = e^{-t/\tau}\,\mathrm{d}t$, tích phân bằng $\left[-\tau t\,e^{-t/\tau}\right]_0^\infty + \tau\int_0^\infty e^{-t/\tau}\,\mathrm{d}t = 0 + \tau^2 = \qty{4.0}{s^2}$. (F3, Chương 3, Phép đổi biến và tích phân từng phần.)
7. Trong tọa độ cực phần tử diện tích là $r\,\mathrm{d}r\,\mathrm{d}\varphi$, nên tích phân bằng $2\pi\int_0^\infty e^{-r^2} r\,\mathrm{d}r = 2\pi \times \tfrac12 = \pi = 3{,}1416$. (F3, Chương 4, Tọa độ cực; math3:N2.)
8. $M = \int_0^R \rho_0 (1 - r/R)\,4\pi r^2\,\mathrm{d}r = 4\pi\rho_0\left(R^3/3 - R^3/4\right) = \pi\rho_0 R^3/3 = \pi \times 3000 \times 0{,}0010/3 = \qty{3.14}{kg}$. (F3, Chương 4, Tọa độ trụ và tọa độ cầu; math3:N2.)
9. $\nabla\phi = (2x, -2y)$, bằng $(2, -4)$ tại $(1, 2)$. Toán tử Laplace cho $2 - 2 = 0$. (F3, Chương 5, Gradient, và Chương 9, Toán tử Laplace.)
10. Với $f = r^2$: $r^2\,\mathrm{d}f/\mathrm{d}r = 2r^3$, và $r^{-2}\,\mathrm{d}(2r^3)/\mathrm{d}r = 6$. Với $f = 1/r$: $r^2\,\mathrm{d}f/\mathrm{d}r = -1$, một hằng số, nên $\nabla^2(1/r) = 0$ với $r > 0$. (F3, Chương 9, Toán tử Laplace.)
11. Divergence bằng $1 + 1 + 1 = 3$ và thể tích là $\qty{8}{m^3}$, nên thông lượng là $\qty{24}{m^3}$. Theo từng mặt: trên mỗi mặt trong sáu mặt, thành phần pháp tuyến hướng ra ngoài của $\mathbf{F}$ là $\qty{1}{m}$ và diện tích là $\qty{4}{m^2}$, nên mỗi mặt cho $\qty{4}{m^3}$ và sáu mặt cho $\qty{24}{m^3}$. (F3, Chương 8, Định lí divergence; math3:N2.)
12. $\det(\mathsf{A} - \lambda\mathsf{I}) = (2 - \lambda)^2 - 1 = 0$ cho $\lambda = 3$ với vectơ riêng $(1, 1)$ và $\lambda = 1$ với vectơ riêng $(1, -1)$. Hai vectơ vuông góc với nhau, như với mọi ma trận đối xứng. (F3, Chương 11, Các ma trận đối xứng; math3:A1.)
13. $T = T_\mathrm{room} + (T_0 - T_\mathrm{room})\,e^{-t/\tau} = 20 + 60\,e^{-1} = \qty{42.1}{°C}$. (F3, Chương 12, Phương trình tuyến tính; math3:N4.)
14. $m s^2 + b s + k = 0$ cho $s = -b/(2m) \pm i\sqrt{k/m - b^2/(4m^2)} = -1{,}0 \pm i\sqrt{400 - 1}\,\unit{s^{-1}} = (-1{,}0 \pm 19{,}97i)\,\unit{s^{-1}}$. Sự tắt dần có hằng số thời gian $2m/b = \qty{1.0}{s}$, và dao động có tần số góc $\qty{19.97}{rad/s}$, thấp hơn một chút so với $\sqrt{k/m} = \qty{20}{rad/s}$. (F3, Chương 13, Phương trình vi phân cấp hai; math3:N4.)
15. Biên độ của họa âm $n$ là $4/(n\pi)$ với $n$ lẻ: $4/\pi = 1{,}273$ cho họa âm thứ nhất và $4/(3\pi) = 0{,}424$ cho họa âm thứ ba. (F3, Chương 14, Chuỗi Fourier; math3:N8.)
