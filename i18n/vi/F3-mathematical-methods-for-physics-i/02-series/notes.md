---
title: Ghi chú
source: content/F3-mathematical-methods-for-physics-i/02-series/notes.md
source_hash: "6d465f9a"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Năm 1638 Galileo viết rằng một con lắc thực hiện dao động lớn hay dao động nhỏ đều mất cùng một thời gian [@galilei1638, First Day], và với một dao động nhỏ, quy tắc của ông đúng khá tốt. Năm 1673 Huygens nhận thấy quy tắc đó không chính xác với một quả nặng chuyển động trên đường tròn: các dao động lớn chậm hơn. Ông chứng minh rằng một quả nặng chuyển động trên một đường cycloid có cùng chu kì với mọi biên độ, và ông chế tạo các đồng hồ có những tấm cong bên cạnh sợi dây để buộc quả nặng đi theo đường cong đó [@huygens1986]. Những tấm cong lại gây ra các sai số mới của riêng chúng, và chẳng bao lâu những người thợ đồng hồ ưa chuộng một dao động nhỏ, ổn định trên đường tròn hơn. Năm 1715 Brook Taylor công bố chuỗi tổng quát mang tên ông [@taylor1715]. Gregory và Newton đã dùng những chuỗi như vậy trước ông, và sau đó Lagrange đưa ra dạng của phần dư mà @sec:ser-error dùng. Năm 1799 Gauss tìm ra rằng trung bình cộng-nhân cho tích phân eliptic đầy đủ, chính là tích phân của chu kì con lắc [@cox1984]. Công thức dạng đóng cho trọng lực trên một ellipsoid quay là của Somigliana, và Hệ Trắc địa Thế giới 1984 dùng nó [@nima2000].
:::

## Đi tiếp về đâu

Mọi chương sau của cuốn sách này đều khai triển theo một tham số nhỏ. Chương 3 tìm công thực hiện lên một sợi dây chun dưới dạng một tích phân, và các quy tắc tính tích phân bằng máy tính của nó là quy tắc điểm giữa mà @sec:ser-pendulum đã dùng cho tích phân của chu kì. Chương 5 hỏi nhiệt truyền trong một căn phòng như thế nào. Nó viết thay đổi của nhiệt độ qua một bước nhỏ bằng gradient nhân với bước, tức là chuỗi Taylor trong ba chiều ở bậc nhất. Chương 11 tìm các chuyển động riêng của một tháp thước kẻ; phương trình $\mathsf{M}\ddot{\mathbf{x}} = -\mathsf{K}\mathbf{x}$ của nó là gần đúng điều hoà của @sec:ser-equilibrium với nhiều tọa độ. Chương 12 làm nguội một cốc cà phê bằng định luật tốc độ của @sec:ser-rates. Chương 13 cưỡng bức dao động tử điều hoà của @sec:ser-equilibrium trong một mạch RLC, và Chương 14 thay các lũy thừa của một chuỗi Taylor bằng các hàm sin và côsin. Ngoài cuốn sách này, M2 xây dựng lí thuyết dao động trên gần đúng điều hoà, và mọi phương pháp nhiễu loạn của cơ học lượng tử là một chuỗi theo một tham số nhỏ.

## Những chuỗi không hội tụ

Một số chuỗi trong vật lí hoàn toàn không hội tụ, nhưng các số hạng đầu của chúng vẫn có ích. Chuỗi của điện động lực học lượng tử theo hằng số cấu trúc tinh tế $\alpha \approx 1/137$ không thể hội tụ [@dyson1952]. Thế nhưng năm số hạng đầu của nó cho mômen từ của electron đến khoảng một phần $10^{12}$ [@fan2023]. Một chuỗi loại này được gọi là chuỗi tiệm cận. Với một số số hạng cố định, sai số tiến về không khi tham số nhỏ tiến về không. Với một tham số nhỏ cố định, thêm số hạng chỉ giúp ích đến một mức nào đó. Quy tắc của @sec:ser-error, rằng số hạng đầu tiên bị bỏ đi ước lượng sai số, vẫn đúng đến mức đó. Hãy dừng ở chỗ các số hạng thôi giảm.

## Các sách khác

Feynman, Leighton và Sands [@feynman1963, Chapter 22] dựng hàm mũ và hàm lôgarit từ chuỗi và tính chúng bằng tay. Nelson và Olsson [@nelson1986] cho các hiệu chỉnh mà một con lắc cần để đo $g$ tốt, trong đó có hiệu chỉnh biên độ của @sec:ser-pendulum, kích thước của quả nặng, khối lượng của sợi dây và không khí. Báo cáo của Hệ Trắc địa Thế giới [@nima2000] cho trọng lực chuẩn của @exr:ser-wgs84 với đầy đủ các hằng số của nó. Staacks và các cộng sự [@staacks2018] mô tả phyphox, có đồng hồ bấm giờ âm thanh mà bài thực hành có thể dùng.
