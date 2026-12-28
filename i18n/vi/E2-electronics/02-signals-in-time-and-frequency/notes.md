---
title: Ghi chú
source: content/E2-electronics/02-signals-in-time-and-frequency/notes.md
source_hash: "e5fc2a7a"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Joseph Fourier gửi lí thuyết về nhiệt của ông lên Viện Hàn lâm Khoa học Paris năm 1807 và in thành sách năm 1822. Để giải phương trình truyền nhiệt trong một thanh, ông viết nhiệt độ ban đầu bất kì thành một tổng các hàm sin, và khẳng định, bất chấp những hoài nghi của Lagrange, rằng ngay cả một đường cong có bước nhảy cũng viết được như vậy [@fourier1822]. Việc chứng minh khi nào chuỗi của ông hội tụ chiếm gần hết thế kỉ ấy, và chỗ vọt lố gần một bước nhảy được Henry Wilbraham mô tả năm 1848, bị quên đi, rồi được J. Willard Gibbs giải thích lại năm 1899. Các kĩ sư dùng đến các hàm sin một thế kỉ sau Fourier, cùng với điện thoại. Tổn hao của một đường dây dài phải cộng dồn qua nhiều đoạn và nhiều trạm khuếch đại, nên năm 1924 các kĩ sư của hệ thống Bell chọn một đơn vị giúp phép cộng ấy dễ dàng: một phần mười của một lần công suất tăng mười lần. Năm 1929, W. H. Martin công bố tên mới của nó, *đêxiben*, theo tên Alexander Graham Bell [@martin1929]. Hendrik Bode làm việc ở Bell Labs về các bộ khuếch đại có hồi tiếp mà những đường dây dài cần đến. Cuốn sách năm 1945 của ông đưa ra các đồ thị hệ số khuếch đại và độ lệch pha trên trục logarit, các đường phác thẳng, và quy tắc gắn độ dốc của hệ số khuếch đại với độ lệch pha trong một mạng đơn giản [@bode1945]. Đến nay các kĩ sư vẫn vẽ tay những đồ thị của ông, như chính ông đã làm.
:::

## Đi tiếp về đâu

Phần còn lại của chương đặt đáp ứng bậc thang và đáp ứng tần số của cùng một mạch cạnh nhau, chỉ ra khi nào một sợi dây thôi là một sợi dây, và biến card âm thanh của máy tính thành một dụng cụ đo đồ thị Bode. Chương 5 dựng các bộ lọc bằng op-amp, không cần cuộn cảm và không có hiệu ứng tải giữa các tầng. Chương 6 dùng đồ thị Bode để xét một bộ khuếch đại có hồi tiếp có ổn định hay không, và ở đó độ lệch pha, mà chương này coi là chi tiết, trở thành toàn bộ câu hỏi. Chương 7 mô tả nhiễu bằng phổ của nó, và Chương 11 tách một tín hiệu yếu ra khỏi nhiễu bằng một bộ lọc thông dải hẹp đến mức không mạch RLC nào làm được. Chương 12 trở lại sợi cáp ăng-ten ở phần mở đầu.

## Các sách khác

Horowitz và Hill [@horowitz2015, Chương 1] trình bày bộ lọc RC, đêxiben và cách phác đồ thị Bode trong vài trang, kèm những quy tắc kinh nghiệm của người làm mạch. Oppenheim và Willsky [@oppenheim1997] phát triển đáp ứng tần số và chuỗi Fourier bằng ngôn ngữ đầy đủ của tín hiệu và hệ thống, với nhiều bài giải mẫu, cho người đọc muốn biết phần toán đằng sau các đường phác.
