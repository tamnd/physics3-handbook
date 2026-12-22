---
title: Ghi chú
source: content/F4-mathematical-methods-for-physics-ii/02-contour/notes.md
source_hash: "4e6f98c2"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Augustin-Louis Cauchy trình bày công trình của ông về các tích phân xác định lấy giữa các cận ảo trước Viện Hàn lâm Khoa học ở Paris năm 1825 [@cauchy1825]. Trong đó ông chỉ ra rằng tích phân của một hàm giữa hai điểm của mặt phẳng phức không phụ thuộc đường đi, miễn là hàm vẫn hữu hạn và liên tục trong miền giữa các đường đi, và ông tìm ra bước nhảy mà tích phân tạo ra khi một đường đi vòng sang phía bên kia của một điểm nơi hàm trở thành vô cùng. Năm 1826, trong tập đầu tiên của bộ *Exercices de mathématiques* [@cauchy1826], ông đặt tên thặng dư cho con số xác định bước nhảy đó và xây dựng một phép tính thặng dư để tính các tích phân xác định.
:::

::: note {for=history}
Ralph Kronig, khi viết về sự tán sắc của tia X trên *Journal of the Optical Society of America* năm 1926 [@kronig1926], chỉ ra rằng chiết suất của một môi trường suy ra được từ sự hấp thụ của nó ở mọi tần số. Hendrik Kramers suy ra cùng hệ thức đó trong bài nói của ông về sự tán xạ ánh sáng bởi các nguyên tử tại hội nghị Volta ở Como vào tháng 9 năm 1927 [@kramers1927]. Cả hai đều xuất phát từ mô hình một môi trường là một tập các dao động tử; cách hiểu các hệ thức như một hệ quả của tính nhân quả, không cần mô hình nào của môi trường, qua đáp ứng giải tích của @sec:ctr-response, đến sau, và các sách giáo khoa của Landau và Lifshitz [@landau1984] và của Jackson [@jackson1999] trình bày nó ở dạng đó.
:::

## Đi tiếp đến đâu

Chương 3 gặp lại các tích phân của @sec:ctr-residues dưới dạng các biến đổi Fourier của các dạng vạch, và cặp @eq:ctr-chi-from-g và @eq:ctr-g-from-chi dưới dạng một biến đổi và nghịch đảo của nó. Chương 5 lấy nghịch đảo các biến đổi Laplace bằng định lí thặng dư, và Chương 11 xây dựng sự đáp lại với một cú hích cho các trường trong không gian, hàm Green. Ngoài tập này, các thặng dư của một đáp ứng mang sự tán sắc của ánh sáng trong E3 Quang học và E4 Điện động lực học, và các tính chất giải tích của một biên độ tán xạ theo năng lượng mang các cộng hưởng của Q2 Cơ học lượng tử.

## Dữ liệu

Bài thực hành của @sec:ctr-water-lab và @exr:ctr-lab-prism dùng bộ dữ liệu `water-optical`: bảng chiết suất $n$ và hệ số tắt $\kappa$ của nước lỏng từ \qty{0.034}{\mu m} tới \qty{10}{m} do Segelstein tập hợp [@segelstein1981], như cơ sở dữ liệu refractiveindex.info cung cấp [@polyanskiy2024]. Từ \qty{0.2}{\mu m} tới \qty{200}{\mu m} nó tiếp nối bảng của Hale và Querry [@hale1973]. Bảng ghép các phép đo của nhiều nhóm và không phải là kết quả của một mô hình. Các số đọc của @exr:ctr-mean-potential được tạo ra từ một hàm điều hòa cho trước và làm tròn tới \qty{0.01}{V}.

## Các sách khác

Needham [@needham1997, Chapters 8 to 9] vẽ phép lấy tích phân phức bằng hình ảnh của các đường đi và sự quấn của chúng, và cho định lí Cauchy một ý nghĩa hình học. Boas [@boas2006, Chapter 14] cho các tích phân đường phức và định lí thặng dư với nhiều tích phân giải mẫu. Riley, Hobson và Bence [@riley2006, Chapters 24 and 25] xét cùng nội dung đó với nhiều hơn về cung khép đường đi. Arfken, Weber và Harris [@arfken2013, Chapter 11] cho lí thuyết ở mức một khóa học sau đại học. Stone và Goldbart [@stone2009] gắn các tích phân đường phức với các đáp ứng và sự tán sắc của vật lí. Jackson [@jackson1999, Section 7.10] suy ra các hệ thức Kramers-Kronig cho độ điện thẩm và quy tắc tổng, và Landau, Lifshitz và Pitaevskii [@landau1984] trình bày đầy đủ các tính chất giải tích của độ điện thẩm của một môi trường.
