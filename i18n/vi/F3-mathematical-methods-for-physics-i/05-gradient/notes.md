---
title: Ghi chú
source: content/F3-mathematical-methods-for-physics-i/05-gradient/notes.md
source_hash: "e63690c8"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Những đường đồng mức đầu tiên là các đường độ sâu. Vào những năm 1700, thủy thủ và kĩ sư vẽ các đường cùng độ sâu trên bản đồ sông và biển. Các đường cùng độ cao trên bản đồ đất liền được dùng từ những năm 1800. Năm 1817, Alexander von Humboldt vẽ bản đồ đầu tiên có đường đẳng nhiệt, tức các đường cùng nhiệt độ trung bình trên nửa phía bắc của thế giới [@humboldt1817]. Đến giữa thế kỉ đó, các đường đẳng áp xuất hiện trên bản đồ thời tiết. Joseph Fourier viết định luật dẫn nhiệt, $\mathbf{q} = -\lambda \nabla T$ theo kí hiệu của chúng ta, trong cuốn sách về lí thuyết nhiệt năm 1822 [@fourier1822]. Ông dùng định luật này để tìm nhiệt độ bên trong các vật rắn. Kí hiệu $\nabla$ do William Rowan Hamilton đưa ra vào những năm 1840, trong công trình về quaternion. James Clerk Maxwell đưa toán tử này vào vật lí. Vào những năm 1880, Josiah Willard Gibbs và Oliver Heaviside rút gọn quaternion thành giải tích vectơ mà chúng ta dùng ngày nay. Crowe kể lại sự thay đổi này [@crowe1967]. Tên gọi nabla là do một người bạn của Maxwell đặt, theo tên một loại đàn hạc có cùng hình dạng.
:::

## Đi tiếp về đâu

Chương 6 lấy đạo hàm của trường vectơ thay cho trường vô hướng. Divergence đo mức độ trường tỏa ra từ một điểm, còn rôta đo mức độ trường xoáy quanh điểm đó. Chương 7 lấy tổng của lực dọc theo một đường đi. Bạn sẽ thấy công của một lực có thế năng bằng độ giảm của $U$ giữa hai đầu, và như nhau với mọi đường đi. Chương đó cũng có cách thử xem một trường có phải là gradient hay không. Chương 8 liên hệ các tích phân này với các đạo hàm của chương này và của Chương 6. Chương 9 viết gradient trong các tọa độ cực, trụ và cầu, ở đó @eq:grd-gradient có dạng khác. Ngoài tập này, trong E1 điện trường là gradient của điện thế, lấy dấu trừ, và các mặt đẳng thế là các mặt mức. Giáo trình về chất lưu bắt đầu từ lực đẩy $-\nabla p$, còn giáo trình về vật lí nhiệt giải phương trình truyền nhiệt, bắt đầu từ @eq:grd-fourier.

## Gradient của một trường thay đổi theo thời gian

Trong chương này, các trường không thay đổi theo thời gian. Nhiệt độ không khí vào một buổi sáng nắng thì khác: nó tăng dần trong lúc bạn đi. Khi đó, số chỉ của chiếc nhiệt kế bạn mang theo thay đổi vì hai lí do. Bạn di chuyển trong trường, và trường thay đổi tại mỗi điểm. Tốc độ thay đổi của số chỉ là
$$ \frac{\mathrm{d}f}{\mathrm{d}t} = \frac{\partial f}{\partial t} + \mathbf{v} \cdot \nabla f , $$
tổng của độ thay đổi tại một điểm cố định và độ thay đổi của @eq:grd-rate-path. Hãy nghĩ đến một nhiệt kế gắn trên khí cầu trôi theo gió. Nếu không khí mang theo nhiệt độ của mình, không bị thứ gì sưởi nóng hay làm lạnh, thì số chỉ trên khí cầu không đổi. Khi đó, tốc độ thay đổi tại một điểm cố định là $-\mathbf{v} \cdot \nabla T$. Không khí ấm thổi tới làm nhiệt độ ở trạm khí tượng tăng lên, dù chẳng có lò sưởi nào. Các cơ quan khí tượng dùng quy tắc này để dự báo thời tiết, và môn cơ học chất lưu cũng dựa trên nó.

## Các sách khác

Boas [@boas2006, Chapter 4 and Chapter 6] trình bày đạo hàm riêng, quy tắc đạo hàm hàm hợp, gradient và đạo hàm theo hướng, với nhiều bài tập. Riley, Hobson và Bence [@riley2006, Chapter 5 and Chapter 10] đi xa hơn, với nhiều biến hơn và với các tọa độ cong. Schey [@schey2005] đi từ điện trường đến gradient, divergence và rôta, trong một cuốn sách ngắn, viết nhẹ nhàng. Feynman, Leighton và Sands [@feynman1963, Volume II, Chapters 2 and 3] trình bày gradient và dòng nhiệt trong vài trang, dưới con mắt của một nhà vật lí. Farr và các cộng sự mô tả chuyến bay đã đo các độ cao dùng trong @sec:grd-maps [@farr2007].
