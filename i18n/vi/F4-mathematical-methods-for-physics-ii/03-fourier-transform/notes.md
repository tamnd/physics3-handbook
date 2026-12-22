---
title: Ghi chú
source: content/F4-mathematical-methods-for-physics-ii/03-fourier-transform/notes.md
source_hash: "4a9d7b52"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Joseph Fourier, trong cuốn *Théorie analytique de la chaleur* năm 1822 [@fourier1822], đã khai triển nhiệt độ của một vật có kích thước hữu hạn thành một chuỗi các hàm sin và cosin, với các hệ số cho dưới dạng tích phân. Với một vật trải ra không giới hạn, một thanh hay một khối chất lấp đầy không gian, không có chu kì nào để dùng, và trong chương thứ chín của cùng cuốn sách ông đã thay tổng theo các họa âm bằng một tích phân theo một tần số liên tục: phép biến đổi và nghịch đảo của nó của @sec:ftr-series-to-transform, đạt được bằng cùng một phép chuyển qua giới hạn.
:::

::: note {for=history}
Dennis Gabor, khi viết về lí thuyết truyền thông năm 1946 [@gabor1946], đã định nghĩa thời lượng và băng thông của một tín hiệu là các bề rộng căn quân phương, như trong @eq:ftr-rms-widths, và chỉ ra rằng tích của chúng có một cận dưới, chỉ một xung Gauss đạt tới. Ông vẽ một tín hiệu như một tập các ô trong một mặt phẳng thời gian và tần số, mỗi ô mang một mẩu thông tin, và chỉ ra rằng hệ thức bất định của cơ học lượng tử là cùng một toán học đó.
:::

## Đi tiếp đến đâu

Phần thứ hai của chương này đưa phép biến đổi sang không gian: trường xa của một lỗ mở là biến đổi của lỗ mở, và tiếp theo là chiếc lược các mẫu và biến đổi rời rạc. Chương 4 mở rộng phép biến đổi cho các phân bố, để một hằng số và một hàm cosin thuần túy cũng có biến đổi, và Chương 5 đổi nó lấy biến đổi Laplace cho các tín hiệu bắt đầu tại một thời điểm cho trước. Ngoài tập này, quy tắc độ rộng trở thành hệ thức bất định của Q2 Cơ học lượng tử, các dạng vạch của @sec:ftr-pulses trở lại trong Q1 và trong quang phổ học nguyên tử, và quy tắc tích chập mô tả mọi dụng cụ làm nhòe một tín hiệu, từ một thấu kính trong E3 Quang học tới một bộ lọc trong một mạch điện.

## Dữ liệu

Chương này không dùng bộ dữ liệu nào. Tốc độ tự nhiên $A$ của vạch D2 của natri trong @ex:ftr-sodium được lấy từ cơ sở dữ liệu NIST Atomic Spectra Database [@kramida2026]. Các phổ của @fig:ftr-exr-filter và @fig:ftr-exr-two-pulses được tính từ các công thức của chương với các giá trị đã nêu, không phải đo.

## Các sách khác

Bracewell [@bracewell2000] trình bày phép biến đổi với nhiều hình vẽ các cặp biến đổi, các quy tắc ở dạng dùng ở đây và một bảng dài các biến đổi; đó là tài liệu tham khảo chuẩn cho kĩ sư và nhà vật lí. Boas [@boas2006, Chapter 7] trình bày phép biến đổi như giới hạn của chuỗi Fourier, với các bài tập ở mức của chương này. Riley, Hobson và Bence [@riley2006, Chapter 13] xét phép biến đổi, quy tắc tích chập và đồng nhất thức Parseval, với hệ thức bất định làm ví dụ. Arfken, Weber và Harris [@arfken2013, Chapter 20] trình bày phép biến đổi ở mức một khóa học sau đại học.
