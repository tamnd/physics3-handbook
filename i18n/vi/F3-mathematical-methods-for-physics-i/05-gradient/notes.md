---
title: Ghi chú
source: content/F3-mathematical-methods-for-physics-i/05-gradient/notes.md
source_hash: "835cf643"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Các bản đồ có đường cùng độ sâu xuất hiện trước. Các thủy thủ và kĩ sư đã vẽ những đường cùng độ sâu trên hải đồ của sông và biển vào những năm 1700. Các đường cùng độ cao trên bản đồ đất liền được dùng từ những năm 1800. Năm 1817, Alexander von Humboldt vẽ bản đồ đường đẳng nhiệt đầu tiên, các đường có cùng nhiệt độ trung bình trên nửa phía bắc của thế giới [@humboldt1817]. Các đường đẳng áp theo sau trên các bản đồ thời tiết vào giữa thế kỉ đó. Joseph Fourier viết định luật dẫn nhiệt, $\mathbf{q} = -\lambda \nabla T$ theo kí hiệu của chúng ta, trong cuốn sách năm 1822 của ông về lí thuyết nhiệt [@fourier1822]. Ông dùng nó để tìm nhiệt độ bên trong các vật rắn. Kí hiệu $\nabla$ đến từ William Rowan Hamilton vào những năm 1840, trong công trình của ông về quaternion. James Clerk Maxwell cho toán tử này một vị trí trong vật lí. Vào những năm 1880, Josiah Willard Gibbs và Oliver Heaviside rút gọn quaternion thành giải tích vectơ mà chúng ta dùng. Crowe kể lại câu chuyện của sự thay đổi này [@crowe1967]. Tên gọi nabla, theo tên một cây đàn hạc có cùng hình dạng, đến từ một người bạn của Maxwell.
:::

## Đi tiếp về đâu

Chương 6 lấy đạo hàm của một trường vectơ thay cho một trường vô hướng. Divergence đo mức một trường tỏa ra từ một điểm, và rôta đo mức nó xoay quanh điểm đó. Chương 7 cộng một lực dọc theo một đường đi, và chứng tỏ rằng công của một lực suy ra từ thế năng bằng độ giảm của $U$ giữa hai đầu, như nhau với mọi đường đi. Chương đó cũng cho một phép thử để biết một trường có là một gradient hay không. Chương 8 liên hệ các tích phân này với các đạo hàm của chương này và của Chương 6. Chương 9 viết gradient trong các tọa độ cực, trụ và cầu, nơi @eq:grd-gradient thay đổi dạng. Ngoài tập này, E1 xây dựng điện trường bằng trừ gradient của điện thế, với các mặt đẳng thế là các mặt mức. Một giáo trình về chất lưu bắt đầu từ lực đẩy $-\nabla p$, và một giáo trình về vật lí nhiệt giải phương trình truyền nhiệt mà @eq:grd-fourier mở đầu.

## Gradient của một trường thay đổi theo thời gian

Trong chương này, mỗi trường đứng yên. Một trường thay đổi theo thời gian, như nhiệt độ của không khí vào một buổi sáng nắng, có số đọc dọc theo một đường đi thay đổi vì hai lí do. Đầu dò chuyển động qua trường, và trường thay đổi tại mỗi điểm. Tốc độ thay đổi của số đọc khi đó là
$$ \frac{\mathrm{d}f}{\mathrm{d}t} = \frac{\partial f}{\partial t} + \mathbf{v} \cdot \nabla f , $$
tổng của độ thay đổi tại một điểm cố định và độ thay đổi của @eq:grd-rate-path. Một nhiệt kế trên một khí cầu trôi theo gió dùng tổng này. Nếu không khí mang nhiệt độ của nó theo, và không có gì làm nóng hay làm lạnh nó, số đọc trên khí cầu không thay đổi. Khi đó độ thay đổi tại một điểm cố định là $-\mathbf{v} \cdot \nabla T$. Không khí ấm thổi tới làm tăng nhiệt độ tại một trạm khí tượng, mà không cần lò sưởi nào. Các cơ quan khí tượng dự báo thời tiết bằng quy tắc này, và một giáo trình về chất lưu được xây dựng trên nó.

## Các sách khác

Boas [@boas2006, Chapter 4 and Chapter 6] trình bày đạo hàm riêng, quy tắc đạo hàm hàm hợp, gradient và đạo hàm theo hướng, với nhiều bài tập. Riley, Hobson và Bence [@riley2006, Chapter 5 and Chapter 10] đi xa hơn, với cùng các công cụ đó cho nhiều biến hơn và trong các tọa độ cong. Schey [@schey2005] xây dựng gradient, divergence và rôta từ điện trường, trong một cuốn sách ngắn với giọng văn nhẹ nhàng. Feynman, Leighton và Sands [@feynman1963, Volume II, Chapters 2 and 3] trình bày gradient và dòng nhiệt trong vài trang, với con mắt của một nhà vật lí. Sứ mệnh đã đo các độ cao của @sec:grd-maps được Farr và các cộng sự mô tả [@farr2007].
