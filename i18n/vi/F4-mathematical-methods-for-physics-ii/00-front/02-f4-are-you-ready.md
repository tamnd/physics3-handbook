---
title: Bạn đã sẵn sàng chưa?
source: content/F4-mathematical-methods-for-physics-ii/00-front/02-f4-are-you-ready.md
source_hash: "d82db603"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra các kĩ năng mà cuốn sách dùng từ F3 Phương pháp toán cho vật lí I. Bài có 15 câu hỏi. Hãy làm chúng với một cây bút chì, một máy tính bỏ túi và không có trợ giúp nào khác. Phần lớn mọi người cần khoảng 45 phút. Đáp án ở cuối sách, trong @sec:f4-answers, và mỗi đáp án nêu chương của F3 dạy kĩ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn làm sai một câu, hãy đọc chương của F3 mà đáp án của câu đó nêu, trước khi bạn đến chương của cuốn sách này cần nó. Các Câu 1, 2, 4 và 9 cần từ Chương 1 trở đi. Các Câu 3 và 14 cần cho Chương 2, các Câu 5, 6, 7 và 15 cho Chương 3, Câu 13 cho Chương 5, các Câu 10 và 11 cho Chương 6, Câu 12 cho các Chương 8 và 12, và Câu 8 cho Chương 9.

## Số phức và chuỗi

1. Viết $z = 1 + i\sqrt{3}$ dưới dạng cực, $r e^{i\theta}$. Sau đó tính $z^3$, trước hết ở dạng cực và rồi bằng cách nhân khai triển.
2. Một độ dời là $x(t) = \operatorname{Re}\left(\tilde{x}\,e^{i\omega t}\right)$ với $\tilde{x} = (3{,}0 - 4{,}0i)\,\unit{mm}$. Tìm biên độ và pha của dao động, và viết $x(t)$ bằng một hàm côsin.
3. Viết chuỗi Taylor của $\ln(1 + x)$ quanh $x = 0$ đến số hạng chứa $x^3$. Dùng nó để ước lượng $\ln 1{,}1$, và cho biết số hạng đầu tiên bạn bỏ đi lớn cỡ nào.
4. Tìm tổng của chuỗi hình học $1 + w + w^2 + w^3 + \cdots$ với $\lvert w \rvert < 1$. Tính tổng với $w = i/2$, và viết nó dưới dạng $a + ib$.

## Tích phân

5. Tính $\int_{-\infty}^{\infty} e^{-x^2/(2\sigma^2)}\,\mathrm{d}x$ với $\sigma = 0{,}50$.
6. Một đại lượng giảm theo $e^{-t/\tau}$ với $\tau = \qty{2.0}{s}$. Tính $\int_0^\infty t\,e^{-t/\tau}\,\mathrm{d}t$ bằng tích phân từng phần.
7. Tính $\iint e^{-(x^2 + y^2)}\,\mathrm{d}x\,\mathrm{d}y$ trên toàn mặt phẳng, trong tọa độ cực.
8. Một quả cầu bán kính $R = \qty{0.10}{m}$ có khối lượng riêng $\rho(r) = \rho_0 (1 - r/R)$ với $\rho_0 = \qty{3000}{kg/m^3}$. Tìm khối lượng của nó bằng phần tử thể tích của tọa độ cầu.

## Trường

9. Tìm gradient của $\phi(x, y) = x^2 - y^2$ tại điểm $(1, 2)$, và toán tử Laplace $\nabla^2\phi$.
10. Dùng toán tử Laplace của một hàm chỉ phụ thuộc $r$ trong tọa độ cầu, $\nabla^2 f = r^{-2}\,\mathrm{d}(r^2\,\mathrm{d}f/\mathrm{d}r)/\mathrm{d}r$, để tính $\nabla^2 (r^2)$ và $\nabla^2 (1/r)$ với $r > 0$.
11. Trường $\mathbf{F} = x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}} + z\,\hat{\mathbf{z}}$ lấp đầy không gian. Tìm thông lượng của $\mathbf{F}$ ra khỏi một hình lập phương cạnh $\qty{2}{m}$ có tâm ở gốc tọa độ, trước hết bằng định lí divergence và rồi theo từng mặt.

## Ma trận và phương trình vi phân

12. Tìm các trị riêng và các vectơ riêng của ma trận $\mathsf{A}$ có các hàng $(2, 1)$ và $(1, 2)$. Hai vectơ riêng hợp với nhau một góc bao nhiêu?
13. Một cốc cà phê nguội theo $\mathrm{d}T/\mathrm{d}t = -(T - T_\mathrm{room})/\tau$, với $T_\mathrm{room} = \qty{20}{°C}$, $\tau = \qty{600}{s}$ và $T = \qty{80}{°C}$ tại $t = 0$. Tìm $T$ tại $t = \qty{600}{s}$.
14. Một vật khối lượng $\qty{0.10}{kg}$ gắn trên một lò xo có độ cứng $\qty{40}{N/m}$ chuyển động trong một chất lưu với hằng số cản $b = \qty{0.20}{kg/s}$, sao cho $m\ddot{x} + b\dot{x} + kx = 0$. Thay $x = e^{st}$ vào phương trình và tìm hai giá trị của $s$. Hằng số thời gian của sự tắt dần và tần số góc của dao động bằng bao nhiêu?
15. Một sóng vuông bằng $+1$ khi $0 < t < T/2$ và $-1$ khi $T/2 < t < T$, và lặp lại với chu kì $T$. Chuỗi Fourier của nó chỉ có các hàm sin của các bội lẻ của $\omega = 2\pi/T$. Tìm biên độ của họa âm thứ nhất và họa âm thứ ba.
