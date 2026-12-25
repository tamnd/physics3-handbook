---
title: Ghi chú
source: content/F4-mathematical-methods-for-physics-ii/10-bessel/notes.md
source_hash: "3fc99263"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Các hàm này xuất hiện lần đầu ở sợi xích treo và mặt trống, từ lâu trước khi có tên. Daniel Bernoulli tìm ra chuỗi của @eq:stl-chain-series cho sợi xích đung đưa vào năm 1738 [@bernoulli1738], và Euler gặp lại chuỗi ấy trong dao động của một màng tròn. Fourier cần $J_0$ cho sự nguội đi của một hình trụ đặc, và ông lập luận rằng mọi nghiệm của nó đều thực [@fourier1822].
:::

::: note {for=history}
Bessel đến với chúng từ thiên văn học. Viết vị trí của một hành tinh thành chuỗi theo thời gian, thông qua phương trình Kepler, sẽ cho các hệ số là tích phân có dạng của $J_n$. Năm 1824, trong một nghiên cứu về các nhiễu loạn hành tinh sinh ra từ chuyển động của Mặt Trời, ông khảo sát riêng các tích phân này [@bessel1824]. Chuyên khảo của Watson năm 1922 gom lại những gì đã biết một thế kỉ sau, và tới nay vẫn là tài liệu tham khảo chuẩn [@watson1944].
:::

## Đi tiếp đến đâu

Nửa sau của chương này chuyển sang mặt cầu và ánh sáng. Hàm Bessel cầu cho âm thanh trong một căn phòng tròn và sóng của nguyên tử trong Q2. Hình Airy của một thấu kính tròn đặt ra góc nhỏ nhất mà kính thiên văn hay kính hiển vi phân giải được. Hàm Bessel còn mô tả các mode của sợi quang, trường của cáp đồng trục, và dòng điện xoay chiều dồn ra bề mặt dây dẫn, tức hiệu ứng bề mặt.

## Dữ liệu

Mặt trống của @ex:bsl-head-tension là phim polyester dày \qty{0.19}{mm}, độ dày thường gặp ở mặt trống, với khối lượng riêng của polyester, \qty{1390}{kg/m^3}. Lực căng \qty{2.0e3}{N/m} của nó là con số mà phép ấn trong ví dụ ấy cho; mặt trống thật trải trên một khoảng rộng, tùy cách lên dây. Hệ số khuếch tán nhiệt của thực phẩm nghiền trong @ex:bsl-can, \qty{1.5e-7}{m^2/s}, gần với của nước, như phần lớn thực phẩm chứa nhiều nước. Một lon rộng \qty{7.4}{cm}, cao \qty{11.3}{cm} gần với một cỡ lon rau thường gặp. Các tỉ số của trống timpani, 1, 1,50 và 1,98 cho các mode $(1, 1)$, $(2, 1)$ và $(3, 1)$, lấy từ các phép đo trên trống thật [@fletcher1998]. Các không điểm trong @tbl:bsl-zeros khớp với các bảng của [@olver2026].

## Các sách khác

Boas [@boas2006, Chương 12 và 13] dựng các hàm Bessel từ chuỗi của chúng và giải bài toán trống và hình trụ, với nhiều bài giải mẫu. Riley, Hobson và Bence [@riley2006, Chương 16, 18 và 21] xử lí phương trình Bessel bằng phương pháp chuỗi và tách biến phương trình sóng trong hình trụ. Arfken, Weber và Harris [@arfken2013, Chương 14] trình bày đầy đủ các hàm Bessel, với các hệ thức truy hồi, các không điểm và dạng xa của chúng. Rayleigh [@rayleigh1877] giải bài toán màng tròn, còn Fletcher và Rossing [@fletcher1998, Chương 18] đưa nó tới trống thật. math3:N23 cho các chứng minh.
