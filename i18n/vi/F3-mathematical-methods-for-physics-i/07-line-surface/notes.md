---
title: Ghi chú
source: content/F3-mathematical-methods-for-physics-i/07-line-surface/notes.md
source_hash: "adeb3d4d"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Ngày 21 tháng 7 năm 1820, Hans Christian Ørsted báo cáo rằng một dây dẫn có dòng điện làm quay kim la bàn, và chiều quay đảo ngược khi đổi chiều dòng điện hay đổi phía của dây dẫn [@oersted1820]. Kim hướng theo vòng quanh dây dẫn chứ không hướng về phía dây dẫn, và đây là dấu hiệu đầu tiên của một trường có lưu số. Trong vài tuần, André-Marie Ampère bắt đầu các thí nghiệm về lực giữa các dòng điện mà ông tổng kết vào năm 1826 [@ampere1826]. Năm 1828, George Green, một chủ cối xay ở Nottingham ít được học hành, tự bỏ tiền in một tiểu luận [@green1828]. Ông đặt tên cho hàm thế, và biến các tích phân trên một miền thành các tích phân trên biên của miền đó, như bạn sẽ làm trong Chương 8. Ít người đọc tiểu luận này cho tới khi William Thomson tìm thấy nó vào năm 1845 và cho in lại. Carl Friedrich Gauss dùng thông lượng của trường hấp dẫn qua một mặt kín vào những năm 1830, và định luật @eq:lsi-gauss mang tên ông. James Clerk Maxwell viết các định luật của điện và từ bằng các tích phân đường và tích phân mặt vào những năm 1860 và 1870, và vật lí dùng ngôn ngữ này từ đó.
:::

## Đi tiếp về đâu

Trong Chương 6 bạn đã gặp hai đạo hàm của một trường vectơ, divergence và rôta. Cả hai đều ẩn trong chương này. Phép thử @eq:lsi-curl-test là thành phần $z$ của rôta, và lưu số trên một đơn vị diện tích của @sec:lsi-circulation là rôta của dòng chảy. Chương 8 làm cho mối liên hệ này thành chính xác. Định lí Green biến lưu số quanh một vòng trong mặt phẳng thành một tích phân của rôta trên diện tích bên trong, và nhờ đó chứng minh được phép thử. Định lí Stokes làm điều tương tự cho một mặt trong không gian, và định lí divergence biến thông lượng ra khỏi một mặt kín thành một tích phân của divergence trên thể tích bên trong. Chương 9 viết các tích phân này trong tọa độ cong. Ngoài tập này, E1 xây dựng điện học và từ học trên định luật Gauss và định luật Ampère, còn cơ học chất lưu mô tả một dòng chảy bằng thông lượng và lưu số của nó.

## Lực nâng của một cánh máy bay

Lưu số của @sec:lsi-circulation cũng giải thích vì sao cánh máy bay có lực nâng. Không khí chảy nhanh hơn ở phía trên cánh so với phía dưới, nên tích phân đường của vận tốc quanh một vòng bao quanh cánh khác không. Một cánh dài trong một dòng chảy ổn định với tốc độ $V$ và khối lượng riêng $\rho$ nhận một lực nâng $\rho V \Gamma$ trên mỗi mét sải cánh, với $\Gamma$ là lưu số quanh cánh. Martin Kutta và Nikolai Zhukovsky tìm ra định luật này vào khoảng năm 1905. Hình dạng của cánh, góc của cánh so với dòng khí và mép sau sắc của cánh quyết định $\Gamma$. Cánh của một máy bay nhỏ, với lực nâng \qty{4000}{N} trên mỗi mét ở \qty{50}{m/s}, trong không khí \qty{1.2}{kg/m^3}, cần $\Gamma = \qty{67}{m^2/s}$. Đường bay cong của một quả bóng xoáy có cùng nguyên nhân: chuyển động xoay kéo không khí đi vòng quanh quả bóng và tạo ra một lưu số.

## Các sách khác

Boas [@boas2006, Chapter 6] trình bày tích phân đường, trường thế và thông lượng qua một mặt, với nhiều bài tập. Riley, Hobson và Bence [@riley2006, Chapter 11] đi xa hơn, và trình bày chi tiết các tích phân trên mặt cong. Schey [@schey2005] viết một cuốn sách ngắn với giọng văn nhẹ nhàng, xây dựng thông lượng và lưu số từ điện trường. Feynman, Leighton và Sands [@feynman1963, Volume I, Chapter 14, and Volume II, Chapter 3] trình bày công của một trường, thông lượng và lưu số trong vài trang. Sứ mệnh đã đo các độ cao của @sec:lsi-paths-data được Farr và các cộng sự mô tả [@farr2007].
