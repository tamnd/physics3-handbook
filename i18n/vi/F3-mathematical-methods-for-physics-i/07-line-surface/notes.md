---
title: Ghi chú
source: content/F3-mathematical-methods-for-physics-i/07-line-surface/notes.md
source_hash: "f43bbc4e"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Ngày 21 tháng 7 năm 1820, Hans Christian Oersted báo cáo rằng một dây dẫn có dòng điện làm quay một kim la bàn, và chiều quay đổi theo dòng điện và theo phía của dây dẫn [@oersted1820]. Kim chỉ vòng quanh dây dẫn, không chỉ về phía nó, và đây là dấu hiệu đầu tiên của một trường có lưu số. Trong vài tuần, André-Marie Ampère bắt đầu các thí nghiệm về lực giữa các dòng điện mà ông tổng kết vào năm 1826 [@ampere1826]. Năm 1828, George Green, một người xay bột ở Nottingham học hành ít, tự bỏ tiền in một tiểu luận [@green1828]. Ông đặt tên cho hàm thế, và ông biến các tích phân trên một miền thành các tích phân trên biên của nó, bước mà Chương 8 thực hiện. Ít người đọc tiểu luận này cho tới khi William Thomson tìm thấy nó vào năm 1845 và cho in lại. Carl Friedrich Gauss dùng thông lượng của trường hấp dẫn qua một mặt kín vào những năm 1830, và định luật @eq:lsi-gauss mang tên ông. James Clerk Maxwell viết các định luật của điện và từ bằng các tích phân đường và tích phân mặt vào những năm 1860 và 1870, và vật lí dùng ngôn ngữ này từ đó.
:::

## Đi tiếp về đâu

Chương 6 cho các đạo hàm của một trường vectơ tại một điểm: divergence và rôta. Phép thử @eq:lsi-curl-test là thành phần $z$ của rôta, và lưu số trên một đơn vị diện tích của @sec:lsi-circulation là rôta của dòng chảy. Chương 8 nối các tích phân của chương này với các đạo hàm đó. Định lí Green biến lưu số quanh một vòng trong mặt phẳng thành một tích phân của curl trên diện tích bên trong, và cho một chứng minh của phép thử. Định lí Stokes làm điều tương tự cho một mặt trong không gian, và định lí divergence biến thông lượng ra khỏi một mặt kín thành một tích phân của divergence trên thể tích bên trong. Chương 9 viết các tích phân này trong các tọa độ cong. Ngoài tập này, E1 xây dựng điện và từ trên định luật Gauss và định luật Ampère, và một giáo trình về chất lưu đo một dòng chảy bằng thông lượng và lưu số của nó.

## Lực nâng của một cánh máy bay

Lưu số của @sec:lsi-circulation cũng giải thích vì sao một cánh máy bay nâng lên. Không khí chảy nhanh hơn ở phía trên cánh so với phía dưới, nên tích phân đường của vận tốc quanh một vòng bao quanh cánh khác không. Martin Kutta và Nikolai Zhukovsky chứng minh điều này vào khoảng năm 1905. Một cánh dài trong một dòng chảy ổn định với tốc độ $V$ và khối lượng riêng $\rho$ nhận một lực nâng $\rho V \Gamma$ trên mỗi mét sải cánh, với $\Gamma$ là lưu số quanh cánh. Hình dạng của cánh và mép sau sắc của nó quyết định $\Gamma$. Một cánh của một máy bay nhỏ nâng \qty{4000}{N} trên mỗi mét ở \qty{50}{m/s}, trong không khí \qty{1.2}{kg/m^3}, cần $\Gamma = \qty{67}{m^2/s}$. Đường cong của một quả bóng xoáy có cùng nguyên nhân: chuyển động xoay kéo không khí quanh quả bóng và cho nó một lưu số.

## Các sách khác

Boas [@boas2006, Chapter 6] trình bày tích phân đường, trường thế và thông lượng qua một mặt, với nhiều bài tập. Riley, Hobson và Bence [@riley2006, Chapter 11] đi xa hơn, với các tích phân mặt trên mặt cong một cách chi tiết. Schey [@schey2005] xây dựng thông lượng và lưu số từ điện trường, trong một cuốn sách ngắn với giọng văn nhẹ nhàng. Feynman, Leighton và Sands [@feynman1963, Volume I, Chapter 14, and Volume II, Chapter 3] trình bày công của một trường, thông lượng và lưu số trong vài trang. Sứ mệnh đã đo các độ cao của @sec:lsi-paths-data được Farr và các cộng sự mô tả [@farr2007].
