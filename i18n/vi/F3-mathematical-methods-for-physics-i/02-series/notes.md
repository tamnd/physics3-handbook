---
title: Ghi chú
source: content/F3-mathematical-methods-for-physics-i/02-series/notes.md
source_hash: "6d465f9a"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Năm 1638 Galileo viết rằng con lắc dao động rộng hay hẹp cũng mất cùng một thời gian [@galilei1638, First Day], và với dao động nhỏ, quy tắc của ông khá đúng. Năm 1673 Huygens nhận thấy quy tắc đó không chính xác khi quả nặng chuyển động trên đường tròn: dao động càng rộng càng chậm. Ông chứng minh rằng một quả nặng chuyển động trên một đường cycloid có cùng chu kì với mọi biên độ, và ông làm những chiếc đồng hồ có hai tấm cong kẹp bên sợi dây để buộc quả nặng đi theo đường cong đó [@huygens1986]. Nhưng các tấm cong lại gây ra sai số mới, và chẳng bao lâu thợ đồng hồ chuyển sang dùng dao động nhỏ, ổn định trên đường tròn. Năm 1715 Brook Taylor công bố chuỗi tổng quát mang tên ông [@taylor1715]. Gregory và Newton đã dùng những chuỗi như vậy trước ông, và về sau Lagrange đưa ra dạng phần dư dùng trong @sec:ser-error. Năm 1799 Gauss phát hiện rằng từ trung bình cộng-nhân tính được tích phân eliptic đầy đủ, chính là tích phân của chu kì con lắc [@cox1984]. Công thức dạng đóng của trọng lực trên một ellipsoid quay là của Somigliana, và Hệ Trắc địa Thế giới 1984 dùng nó [@nima2000].
:::

## Đi tiếp về đâu

Chương nào sau đây trong cuốn sách này cũng khai triển theo một tham số nhỏ. Chương 3 dùng tích phân để tìm công kéo giãn một sợi dây chun. Chương đó cũng dạy cách tính tích phân bằng máy tính, trong đó có quy tắc điểm giữa mà @sec:ser-pendulum đã dùng cho tích phân của chu kì. Chương 5 hỏi nhiệt truyền trong một căn phòng như thế nào. Ở đó, độ thay đổi nhiệt độ qua một bước nhỏ bằng gradient nhân với bước, tức là chuỗi Taylor ba chiều ở bậc nhất. Chương 11 tìm các chuyển động riêng của một tháp thước kẻ; phương trình $\mathsf{M}\ddot{\mathbf{x}} = -\mathsf{K}\mathbf{x}$ ở chương đó là gần đúng điều hòa của @sec:ser-equilibrium với nhiều tọa độ. Chương 12 theo dõi một cốc cà phê nguội dần, dùng tốc độ biến thiên của @sec:ser-rates. Chương 13 cho dao động tử điều hòa của @sec:ser-equilibrium chịu cưỡng bức, trong một mạch RLC, và Chương 14 thay các lũy thừa của một chuỗi Taylor bằng các hàm sin và côsin. Ngoài cuốn sách này, M2 xây dựng lí thuyết dao động trên gần đúng điều hòa, và mọi phương pháp nhiễu loạn của cơ học lượng tử là một chuỗi theo một tham số nhỏ.

## Những chuỗi không hội tụ

Trong vật lí có những chuỗi hoàn toàn không hội tụ, nhưng vài số hạng đầu vẫn có ích. Chuỗi của điện động lực học lượng tử theo hằng số cấu trúc tinh tế $\alpha \approx 1/137$ không thể hội tụ [@dyson1952]. Thế nhưng chỉ với năm số hạng đầu, ta đã tính được mômen từ của electron chính xác đến khoảng một phần $10^{12}$ [@fan2023]. Một chuỗi loại này được gọi là chuỗi tiệm cận. Với một số số hạng cố định, sai số tiến về không khi tham số nhỏ tiến về không. Với một tham số nhỏ cố định, thêm số hạng chỉ có ích đến một mức nào đó. Đến mức đó, quy tắc của @sec:ser-error vẫn đúng: số hạng đầu tiên bị bỏ đi cho ta ước lượng sai số. Hãy dừng ở chỗ các số hạng thôi giảm.

## Các sách khác

Feynman, Leighton và Sands [@feynman1963, Chapter 22] dựng hàm mũ và hàm lôgarit từ chuỗi và tính chúng bằng tay. Nelson và Olsson [@nelson1986] trình bày các hiệu chỉnh cần thiết để đo $g$ chính xác bằng con lắc, gồm hiệu chỉnh biên độ của @sec:ser-pendulum, kích thước của quả nặng, khối lượng của sợi dây và không khí. Báo cáo của Hệ Trắc địa Thế giới [@nima2000] có công thức trọng lực chuẩn của @exr:ser-wgs84 cùng đầy đủ các hằng số. Staacks và các cộng sự [@staacks2018] mô tả phyphox, ứng dụng có đồng hồ bấm giờ âm thanh dùng được trong bài thực hành.
