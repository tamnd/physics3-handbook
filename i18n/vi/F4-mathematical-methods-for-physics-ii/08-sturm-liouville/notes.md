---
title: Ghi chú
source: content/F4-mathematical-methods-for-physics-ii/08-sturm-liouville/notes.md
source_hash: "34815847"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Sợi xích treo có trước phương trình sóng. Trong một bài báo in năm 1738, Daniel Bernoulli xét một sợi chỉ xâu các hạt, rồi một sợi xích treo từ một đầu [@bernoulli1738]. Với sợi xích, ông tìm ra dạng của mỗi mode là chuỗi $S$ của @eq:stl-chain-series, và tần số thấp nhất từ không điểm đầu tiên của chuỗi ấy. Đó là lần đầu xuất hiện hàm mà Chương 10 viết là $J_0$. Ông cũng thấy rằng sợi chỉ có $n$ hạt thì có $n$ mode.
:::

::: note {for=history}
Charles Sturm và Joseph Liouville đi tới dạng tổng quát qua bài toán nhiệt. Fourier đã giải phương trình truyền nhiệt trong một thanh đồng đều. Sturm xét một thanh có tiết diện và độ dẫn nhiệt thay đổi dọc theo thanh, và từ đó đi tới phương trình $(py')' + (\lambda w - q)y = 0$. Năm 1836 ông chỉ ra các không điểm của nghiệm dịch chuyển ra sao khi $\lambda$ tăng, và từ đó có cách đếm số không điểm trong @sec:stl-eigen [@sturm1836]. Trong cùng tập của tạp chí mới do chính Liouville sáng lập, Liouville chỉ ra cách khai triển một hàm theo các mode này, với các tích phân chồng có trọng số [@liouville1836]. Lützen kể lại câu chuyện các bài báo của hai ông [@lutzen1984].
:::

::: note {for=history}
Lord Rayleigh tìm tần số từ năng lượng [@rayleigh1877]. Ông đoán dạng của chuyển động, cho động năng lớn nhất bằng thế năng lớn nhất, rồi giải ra tần số. Ông chứng minh rằng kết quả không bao giờ quá thấp, và dùng phương pháp này cho dây đàn, thanh và lò xo mang tải. Về sau Walther Ritz biến nó thành cách chỉnh một dạng thử có các tham số tự do, như $a$ trong @fig:stl-rayleigh.
:::

## Đi tiếp đến đâu

Chương 9 dùng các mode Legendre trên mặt cầu, còn Chương 10 dùng các mode Bessel của mặt trống, trong đó có chuỗi $S$ của sợi xích. Ở Q1 và Q2, phương trình Schrödinger không phụ thuộc thời gian có dạng Sturm-Liouville, với năng lượng là giá trị riêng, nên các trạng thái của hạt trực giao và năng lượng của chúng là thực. Thương Rayleigh trở thành phương pháp biến phân, cho cận trên của năng lượng trạng thái cơ bản của nguyên tử. F5, Vật lí tính toán, bàn về việc tích phân phương trình từng bước, và phép bắn của @sec:stl-shooting là một ứng dụng.

## Dữ liệu

Sợi xích trong bài là lí tưởng: mềm hoàn toàn, không có độ cứng và không có lực cản của không khí. Loại xích bi dùng cho nút bồn tắm gần với lí tưởng, vì các viên bi quay tự do trên mắt xích. Sợi xích có mắt cứng, chẳng hạn xích dây chuyền nhỏ, có tần số cao hơn một chút. Các sợi dây của sợi dây có hai mật độ lấy giá trị tròn cho một sợi dây bện nhẹ và một sợi nặng hơn. Các số khung hình của bài thực hành được dựng từ mô hình, như bài thực hành đã nói. Khi đủ sáng, điện thoại quay với tốc độ khung hình gần con số trên nhãn, nhưng một số máy để tốc độ trôi đi khi thiếu sáng, vì thế bài thực hành kiểm tra nó bằng đồng hồ bấm giờ. Giá trị $g = \qty{9.81}{m/s^2}$ và $D = \qty{1.16e-4}{m^2/s}$ của đồng lấy như ở Chương 7.

## Các sách khác

Boas [@boas2006, Chương 12] trình bày dạng Sturm-Liouville, tính trực giao có trọng số và chuỗi các hàm đặc biệt, với nhiều bài giải mẫu. Riley, Hobson và Bence [@riley2006, Chương 17] trình bày các toán tử tự liên hợp, khai triển theo hàm riêng và phương pháp Rayleigh-Ritz. Arfken, Weber và Harris [@arfken2013, Chương 8] trình bày lí thuyết Sturm-Liouville cùng ước lượng biến phân. Press, Teukolsky, Vetterling và Flannery [@press2007, Chương 9, 17 và 18] trình bày phép chia đôi và quy tắc cát tuyến, bước Runge-Kutta và phương pháp bắn, kèm mã chương trình. Phương trình loa kèn của Webster [@webster1919] là bài toán Sturm-Liouville của @exr:stl-horn. math3:N12 cho các chứng minh, còn math3:N9 cho định lí phổ đứng sau chúng.
