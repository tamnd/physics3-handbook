---
title: Ghi chú
source: content/M2-oscillations-and-waves/04-coupled-oscillators/notes.md
source_hash: "e0d81a90"
translator: agent:e1ch02
reviewed_by: ""
---

## Lịch sử

Tháng Hai năm 1665, Christiaan Huygens bị ốm nằm trên giường, với hai chiếc đồng hồ quả lắc mới của ông treo cạnh nhau trên cùng một xà ngang trong phòng. Ông thấy rằng sau một thời gian, hai quả lắc luôn dao động theo hai hướng ngược nhau, và chúng trở lại chuyển động này khi ông làm xáo trộn một trong hai. Ông gọi đó là một sự "đồng cảm" lạ, và thấy rằng hai đồng hồ mất sự đồng cảm này khi ông treo chúng xa nhau. Xà ngang dịch chuyển một chút theo mỗi lần lắc, và như vậy nó liên kết hai đồng hồ. Chuyển động theo hai hướng ngược nhau là mode 2 của @sec:cpl-normal-modes. Các đồng hồ còn có sự tắt dần và lực duy trì, và chính chúng chọn ra mode này. Oliveira và Melo đã làm lại thí nghiệm với hai đồng hồ trên một bức tường và đưa ra một mô hình của nó [@oliveira2015].

Năm 1877, Lord Rayleigh, trong cuốn sách The Theory of Sound, đưa ra phương pháp của @sec:cpl-eigenvalues cho mọi hệ ở gần trạng thái cân bằng: viết động năng và thế năng, tìm các tọa độ chuẩn, và xem mỗi tọa độ như một dao động tử. Năm 1894, Lionel Wilberforce ở Cambridge mô tả con lắc lò xo của @sec:cpl-examples, với các đai ốc nhỏ để điều chỉnh nó [@wilberforce1894].

## Ứng dụng ngày nay

Một cảm biến khí cacbon điôxit trong lớp học chiếu ánh sáng hồng ngoại qua một ống chứa không khí và đo phần ánh sáng mà khí hấp thụ ở \qty{4.26}{\mu m}. Đây là dao động co giãn phản đối xứng của @ex:cpl-co2. Các bảng tần số phân tử [@shimanouchi1972] cho phép một nhà hóa học nhận ra một chất khí từ các vạch trong phổ của nó.

Một máy thu thanh chọn một đài bằng các bộ lọc làm từ các mạch cộng hưởng. Hai mạch giống nhau với liên kết yếu có hai tần số chuẩn gần nhau, nên chúng cho qua một dải tần có độ rộng do liên kết quyết định, với hai sườn dốc. Một tòa nhà cao hay một cây cầu có thể mang một khối lượng lớn trên các lò xo, được chỉnh theo một mode của công trình; Chương 3 gọi nó là bộ giảm chấn khối lượng điều hưởng. Đó là một dao động tử liên kết: mode của tòa nhà tách thành hai mode, và năng lượng của sự đung đưa truyền sang khối lượng, nơi một bộ giảm chấn lấy nó đi.

## Sách khác

French dành trọn một chương cho các dao động tử liên kết, từ hai con lắc đến các chuỗi, với ảnh chụp các hệ thật [@french1971waves, Chapter 5]. Georgi xây dựng toàn bộ phần sóng trên các mode chuẩn và tính đối xứng, dùng ma trận ngay từ đầu [@georgi1993]. Fitzpatrick trình bày đầy đủ các dao động tử liên kết và giới hạn dẫn tới phương trình sóng, ở cùng trình độ với chương này [@fitzpatrick2018].

## Thảo luận

- Trong hiện tượng phách, năng lượng truyền từ con lắc này sang con lắc kia, còn năng lượng của mỗi mode không đổi. Vậy có sự truyền năng lượng hay không? Câu trả lời có phụ thuộc vào các tọa độ mà bạn dùng không?
- Hai con lắc với liên kết một phần triệu sẽ trao đổi chuyển động sau khoảng một triệu lần lắc. Liệu có thể đo được một liên kết yếu như vậy trong thực tế không? Điều gì sẽ ngăn cản việc đó?
- Mô hình $\mathrm{CO_2}$ cho tỉ số các tần số sai không quá \qty{9}{\%}, mà không khớp số nào ngoài một độ cứng lò xo. Đó là một mô hình tốt hay kém? Bạn cần biết gì để quyết định?
- Các đồng hồ của Huygens lắc theo hai hướng ngược nhau, không lắc cùng nhau. Mode 1 cũng là một mode chuẩn. Tại sao sự tắt dần và lực duy trì của các đồng hồ có thể ưu tiên mode 2?

## Đi tiếp đến đâu

Chương 5 nối $N$ vật giống nhau thành một chuỗi. Phương pháp của @sec:cpl-eigenvalues cho $N$ mode, với các dạng là hàm sin và các tần số nằm trên một đường cong có một tần số cao nhất. Chương 6 cho $N$ tăng mãi và tìm ra phương trình sóng, với các mode là các sóng dừng trên một sợi dây. Chương 8 dùng tính trực giao của các mode để tìm các hệ số Fourier. M3 Cơ học giải tích viết các ma trận $\mathsf{K}$ và $\mathsf{M}$ từ các năng lượng của mọi hệ ở gần một vị trí cân bằng bền. Hai mạch LC (@sec:lac-lc) dùng chung một tụ điện, hoặc có hai cuộn dây với hệ số hỗ cảm (@def:lac-mutual), liên kết với nhau bằng cùng phần toán học này. Q1 Vật lí hiện đại gặp lại hiện tượng tránh giao cắt trong các mức năng lượng của hai trạng thái lượng tử liên kết.
