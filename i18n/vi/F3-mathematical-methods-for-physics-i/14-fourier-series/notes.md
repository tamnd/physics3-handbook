---
title: Ghi chú
source: content/F3-mathematical-methods-for-physics-i/14-fourier-series/notes.md
source_hash: "66ba1c40"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Năm 1807, Joseph Fourier gửi Viện Hàn lâm Paris một công trình về sự truyền nhiệt trong vật rắn. Ông khẳng định rằng mỗi hàm trên một khoảng, kể cả hàm có góc và bước nhảy, là một tổng các hàm sin và cosin. Lagrange và Laplace nghi ngờ khẳng định này, và Fourier in công trình trong cuốn sách năm 1822 của ông [@fourier1822]. Năm 1848, Henry Wilbraham, một sinh viên trẻ ở Cambridge, tính các tổng riêng của sóng vuông và tìm ra độ vọt lố tại bước nhảy [@wilbraham1848]. Ít người đọc bài báo của ông. Năm 1898, Albert Michelson chế tạo một máy phân tích hoạ âm, một cỗ máy gồm 80 lò xo và đòn bẩy để cộng các hoạ âm. Trên tạp chí *Nature*, ông hỏi làm sao một tổng các đường cong trơn có thể tạo ra một bước nhảy. J. Willard Gibbs trả lời vào năm 1899, và trong một bản đính chính cùng năm, ông mô tả độ vọt lố của các tổng riêng [@gibbs1899]. Hiện tượng này mang tên ông. Trong những năm 1860, Hermann von Helmholtz tách âm của các nhạc cụ thành các hoạ âm bằng các bộ cộng hưởng đã chỉnh, và ông thấy rằng tai nghe được biên độ của chúng nhưng gần như không nghe được pha của chúng [@helmholtz1885]. Năm 1958, Charles David Keeling bắt đầu chuỗi số liệu khí cacbon điôxit ở Mauna Loa, và chu kì hằng năm của @sec:fsr-seasons là một trong những kết quả đầu tiên của nó [@keeling1976].
:::

## Chứng minh và Lean

Kế hoạch của tập sách nêu ba mục tiêu Lean cho chương này. Mục tiêu thứ nhất là tính trực giao $\int_0^{2\pi}\sin mx\,\sin nx\,\mathrm{d}x = \pi\,\delta_{mn}$ với $m, n \ge 1$, bước của @eq:fsr-orthogonality. Mục tiêu thứ hai là các hệ số của sóng vuông, $4/(n\pi)$ với $n$ lẻ và 0 với $n$ chẵn, như trong @ex:fsr-square-coefficients. Mục tiêu thứ ba là đẳng thức Parseval @eq:fsr-parseval, mà Mathlib có cho chuỗi Fourier trên đường tròn dưới tên `tsum_sq_fourierCoeff`, cùng với tổng $\pi^2/8$ của @ex:fsr-square-power suy ra từ nó. Chưa có nhãn nào của chương này được gắn với một khai báo Lean. Math 3.0 cho các chứng minh về sự hội tụ của một chuỗi Fourier và về giới hạn của độ vọt lố Gibbs trong math3:N8. Chuỗi hàm và hội tụ đều nằm trong math3:N1, Chương 14.

## Đi tiếp về đâu

M2, Chương 8 dùng chuỗi sin cho các mode của một sợi dây, và M2, Chương 9 đi từ chuỗi tới biến đổi Fourier của một tín hiệu không lặp lại. Các hệ số từ mẫu của @eq:fsr-sampled-coefficients là biến đổi Fourier rời rạc, mà một điện thoại tính bằng biến đổi Fourier nhanh trong bài thực hành của chương này. Phương pháp tách biến viết nhiệt độ trong một thanh hay chuyển động của một mặt trống thành một chuỗi các mode, mỗi mode là một hoạ âm trong không gian. Trong cơ học lượng tử, các trạng thái của một hạt trong hộp là chính các hàm sin đó, và tính trực giao trở thành tính trực giao của các trạng thái.

## Các sách khác

Boas [@boas2006, Chapter 7] và Riley, Hobson và Bence [@riley2006, Chapter 12] trình bày chuỗi Fourier cho các ngành khoa học vật lí, với nhiều bài toán có lời giải. Chaigne và Kergomard [@chaigne2016] trình bày chi tiết phổ của các nhạc cụ, và Fletcher và Rossing [@fletcher1998] mô tả các hoạ âm của dây, ống và chuông. Chuỗi số liệu hằng tháng của khí cacbon điôxit của @sec:fsr-seasons lấy từ Phòng thí nghiệm Giám sát Toàn cầu của NOAA [@noaagml2026].
