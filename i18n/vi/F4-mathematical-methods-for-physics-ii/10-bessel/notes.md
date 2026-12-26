---
title: Ghi chú
source: content/F4-mathematical-methods-for-physics-ii/10-bessel/notes.md
source_hash: "3f6a8d7d"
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

::: note {for=history}
Người ta thấy các vòng quanh một ngôi sao từ lâu trước khi hiểu chúng. Năm 1835, Airy tính ảnh của một ngôi sao trong kính thiên văn có vật kính tròn [@airy1835]. Khi ấy chưa có hàm Bessel để dùng, nên ông cộng chuỗi của tích phân bằng tay và lập bảng độ sáng. Kết quả là đĩa sáng với các vòng mờ, và vòng tối đầu tiên nằm đúng chỗ @eq:bsl-rayleigh chỉ ra.
:::

::: note {for=history}
Rayleigh đến với cùng câu hỏi ấy từ kính quang phổ, nơi người ta hỏi khi nào hai vạch sát nhau được thấy là hai. Năm 1879, ông coi hai ảnh là vừa tách được khi chỗ sáng nhất của ảnh này rơi vào chỗ tối đầu tiên của ảnh kia [@rayleigh1879]. Ông chọn quy tắc ấy vì nó đơn giản, và ghi chú rằng thế nào là thấy tách nhau thì tự nó đã hơi mơ hồ.
:::

## Đi tiếp đến đâu

Hàm Bessel cầu trở lại trong Q2, ở sóng của một hạt trong hộp cầu và ở sự tán xạ của sóng trên một quả cầu nhỏ. Hình nhiễu xạ Airy đặt giới hạn phân giải cho mọi thấu kính và gương tròn, từ mắt người tới các kính thiên văn trong A1, và cùng phép toán ấy cho chùm âm của một loa tròn hay một đầu dò siêu âm. Hàm Bessel còn mô tả các mode của sợi quang, trường của cáp đồng trục, và dòng điện xoay chiều dồn ra bề mặt dây dẫn, tức hiệu ứng bề mặt.

## Dữ liệu

Mặt trống của @ex:bsl-head-tension là phim polyester dày \qty{0.19}{mm}, độ dày thường gặp ở mặt trống, với khối lượng riêng của polyester, \qty{1390}{kg/m^3}. Lực căng \qty{2.0e3}{N/m} của nó là con số mà phép ấn trong ví dụ ấy cho; mặt trống thật trải trên một khoảng rộng, tùy cách lên dây. Hệ số khuếch tán nhiệt của thực phẩm nghiền trong @ex:bsl-can, \qty{1.5e-7}{m^2/s}, gần với của nước, như phần lớn thực phẩm chứa nhiều nước. Một lon rộng \qty{7.4}{cm}, cao \qty{11.3}{cm} gần với một cỡ lon rau thường gặp. Các tỉ số của trống định âm, 1, 1,50 và 1,98 cho các mode $(1, 1)$, $(2, 1)$ và $(3, 1)$, lấy từ các phép đo trên trống thật [@fletcher1998]. Các không điểm trong @tbl:bsl-zeros khớp với các bảng của [@olver2026]. Tiếng ngân của quả bóng rổ trong @ex:bsl-basketball là phổ của Russell [@russell2010]: quả bóng cầm trên tay, gõ bằng một thanh kim loại, ghi âm cách bề mặt \qty{1}{cm}, lấy trung bình mười cú gõ, với độ phân giải \qty{1}{Hz}. Ông liệt kê 24 cộng hưởng đầu tiên, cùng các nhóm mode bị tách. Các tỉ số của trống định âm trong @sec:bsl-drum-lab, cho một trống \qty{66}{cm}, là các số do Scott và Morrison dẫn ra [@scott2022]. Bài thực hành không có bộ dữ liệu riêng: chiếc trống của mỗi người đọc cho các đỉnh của riêng nó.

## Các sách khác

Boas [@boas2006, Chương 12 và 13] dựng các hàm Bessel từ chuỗi của chúng và giải bài toán trống và hình trụ, với nhiều bài giải mẫu. Riley, Hobson và Bence [@riley2006, Chương 16, 18 và 21] xử lí phương trình Bessel bằng phương pháp chuỗi và tách biến phương trình sóng trong hình trụ. Arfken, Weber và Harris [@arfken2013, Chương 14] trình bày đầy đủ các hàm Bessel, với các hệ thức truy hồi, các không điểm và dạng xa của chúng. Hecht [@hecht2017, Chương 10] suy ra hình nhiễu xạ Airy của một lỗ tròn và năng suất phân giải của một thấu kính. Rayleigh [@rayleigh1877] giải bài toán màng tròn, còn Fletcher và Rossing [@fletcher1998, Chương 18] đưa nó tới trống thật. math3:N23 cho các chứng minh.
