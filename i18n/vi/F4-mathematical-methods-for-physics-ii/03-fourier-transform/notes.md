---
title: Ghi chú
source: content/F4-mathematical-methods-for-physics-ii/03-fourier-transform/notes.md
source_hash: "4a58cf18"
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

::: note {for=history}
Năm 1837, Jacques Babinet nhận thấy rằng màn chắn và màn bù của nó cho cùng hình nhiễu xạ ở xa chùm tia thẳng. Khe và dải chắn cùng bề rộng là một cặp như thế. Mười lăm năm trước đó, Fraunhofer đã đo hình nhiễu xạ của khe và cách tử. Cách đọc hình nhiễu xạ như biến đổi của lỗ mở, như trong @sec:ftr-diffraction, trở thành nền móng của quang học Fourier trong thế kỉ hai mươi [@hecht2017].
:::

::: note {for=history}
Claude Shannon đưa ra định lí lấy mẫu và tổng các hàm sinc @eq:ftr-reconstruction năm 1949, trong bài báo về truyền thông khi có nhiễu [@shannon1949]. Ông viết rằng định lí này vốn là hiểu biết chung trong nghề truyền thông. Whittaker đã tìm ra cùng chuỗi ấy năm 1915, còn Nyquist và Kotelnikov tìm ra cùng tần số lấy mẫu. James Cooley và John Tukey công bố biến đổi Fourier nhanh năm 1965 [@cooley1965]. Gauss đã dùng đúng cách tách ấy năm 1805 để tính quỹ đạo các tiểu hành tinh, trong công trình chỉ được in sau khi ông mất.
:::

## Đi tiếp đến đâu

Chương 4 mở rộng phép biến đổi cho các phân bố, để một hằng số và một hàm cosin thuần túy cũng có biến đổi, và Chương 5 đổi nó lấy biến đổi Laplace cho các tín hiệu bắt đầu tại một thời điểm cho trước. Ngoài tập này, quy tắc độ rộng trở thành hệ thức bất định của Q2 Cơ học lượng tử, các dạng vạch của @sec:ftr-pulses trở lại trong Q1 và trong quang phổ học nguyên tử, và quy tắc tích chập mô tả mọi dụng cụ làm nhòe một tín hiệu, từ một thấu kính trong E3 Quang học tới một bộ lọc trong một mạch điện.

## Dữ liệu

Chương này không dùng bộ dữ liệu nào. Các số đọc của bài thực hành trong @sec:ftr-hair-lab là số mô phỏng, như mục ấy đã nói. Tốc độ tự nhiên $A$ của vạch D2 của natri trong @ex:ftr-sodium được lấy từ cơ sở dữ liệu NIST Atomic Spectra Database [@kramida2026]. Các phổ của @fig:ftr-exr-filter và @fig:ftr-exr-two-pulses được tính từ các công thức của chương với các giá trị đã nêu, không phải đo. Các hình nhiễu xạ của @sec:ftr-diffraction cũng vậy.

## Các sách khác

Bracewell [@bracewell2000] trình bày phép biến đổi với nhiều hình vẽ các cặp biến đổi, các quy tắc ở dạng dùng ở đây và một bảng dài các biến đổi; đó là tài liệu tham khảo chuẩn cho kĩ sư và nhà vật lí. Boas [@boas2006, Chapter 7] trình bày phép biến đổi như giới hạn của chuỗi Fourier, với các bài tập ở mức của chương này. Riley, Hobson và Bence [@riley2006, Chapter 13] xét phép biến đổi, quy tắc tích chập và đồng nhất thức Parseval, với hệ thức bất định làm ví dụ. Arfken, Weber và Harris [@arfken2013, Chapter 20] trình bày phép biến đổi ở mức một khóa học sau đại học. Hecht [@hecht2017, Chapters 10 and 11] xét nhiễu xạ và quang học Fourier bằng phép biến đổi của chương này.
