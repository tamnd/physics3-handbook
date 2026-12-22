---
title: Ghi chú
source: content/M2-oscillations-and-waves/07-travelling-waves/notes.md
source_hash: "59c23932"
translator: agent:m1ch10
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Từ trở kháng bắt nguồn từ lí thuyết mạch điện. Oliver Heaviside dùng nó năm 1886 để gọi tỉ số giữa hiệu điện thế và cường độ dòng điện trong một mạch điện xoay chiều. Năm 1919 Arthur Gordon Webster đưa ý tưởng này sang âm thanh. Ông định nghĩa một trở kháng âm học là tỉ số giữa áp suất và lưu lượng không khí, và dùng nó để tìm cách một cái loa kèn truyền âm thanh từ một nguồn nhỏ ra một căn phòng [@webster1919]. Trở kháng cơ học của chương này là ý tưởng đó áp dụng cho một sợi dây: tỉ số giữa lực và vận tốc. Nhờ có một từ chung cho cả ba trường hợp, các kĩ sư có thể đưa các phương pháp của một lĩnh vực sang các lĩnh vực khác. Lớp phối hợp của một đầu dò siêu âm và điện trở phối hợp ở cuối một sợi cáp giải cùng một bài toán.
:::

## Đi tiếp về đâu

Chương này gửi các sóng dọc theo một sợi dây có một đầu hoặc một chỗ nối. Chương 8 đặt một đầu cố định ở mỗi bên của sợi dây. Khi đó một sóng phản xạ qua lại, và chỉ những sóng vừa với chiều dài còn tồn tại, dưới dạng sóng dừng. Năng lượng của chúng không truyền dọc theo sợi dây, mà chuyển qua lại bên trong mỗi bụng sóng, với các mật độ năng lượng dài $u_K$ và $u_U$ của chương này. Chương 10 xét các môi trường trong đó tốc độ phụ thuộc vào bước sóng, và ở đó năng lượng không còn chuyển động với tốc độ của các đỉnh sóng. Chương 11 đưa cường độ sóng vào hai và ba chiều, nơi một sóng lan ra từ một nguồn và cường độ của nó giảm theo khoảng cách. Chương 13 của E1 tìm dòng năng lượng của một sóng điện từ, và trở kháng của một sợi cáp là một phần của lí thuyết mạch điện trong các tập sau.

## Năng lượng tại một chỗ nối trên máy tính

Chương trình `sims/M2/join` của @sim:trw-join kiểm tra cả năng lượng lẫn các độ cao. Năng lượng trên hai sợi dây, cộng với nhiệt trong bộ giảm chấn ở đầu xa, không đổi tới $7 \times 10^{-15}$ giá trị của nó trong khi âm của @ex:trw-layer đi qua lớp. Đây là một phép thử chặt chẽ đối với lưới tại nút: một sai số trong lực tác dụng lên nút sẽ tạo ra hoặc làm mất năng lượng ở mỗi bước. Với $b = Z/4$ và $b = 4Z$, bộ giảm chấn ở đầu của sợi dây thứ nhất lấy 0,64 của năng lượng, như $1 - \mathcal{R}^2$ dự đoán.

## Các sách khác

French [@french1971waves] trình bày năng lượng của một sóng trên sợi dây, trở kháng, và sự phản xạ tại một chỗ nối, ở trình độ của tập này. Georgi [@georgi1993] trình bày trở kháng và sự phản xạ tại một mặt phân cách bằng ngôn ngữ của các mode. Pierce [@pierce2019] là một giáo trình âm học ở trình độ cao hơn, với trở kháng của âm thanh trong ống, sự phản xạ tại một mặt phân cách, và loa kèn.
