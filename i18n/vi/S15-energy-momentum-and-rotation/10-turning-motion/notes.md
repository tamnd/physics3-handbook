---
title: Ghi chú
source: content/S15-energy-momentum-and-rotation/10-turning-motion/notes.md
source_hash: "ad82842d"
translator: agent
reviewed_by: ""
---

## Lịch sử

Theo tiểu sử Roger Cotes (1682 đến 1716) trên MacTutor, nhà toán học ở Cambridge này đã nghĩ ra cách đo góc bằng radian [@oconnor2005]. Chữ radian thường được cho là của James Thomson, anh trai của Lord Kelvin. Chữ này được in lần đầu ngày 5 tháng 6 năm 1873, trong các câu hỏi thi do ông ra ở Queen's College, Belfast. Năm 1869, nhà toán học Thomas Muir đã cân nhắc các tên rad, radial và radian, rồi chọn radian vào năm 1874 [@mactutor-words-r]. Ngày nay hệ SI ghi radian là đơn vị nhất quán của góc phẳng, với định nghĩa như ở @eq:rot-radian [@bipm2019].

## Ứng dụng ngày nay

Nhà sản xuất cho biết động cơ điện, máy khoan và động cơ ô tô quay nhanh đến đâu bằng rpm. Đồng hồ xe đạp đếm số vòng quay của bánh xe và nhân số vòng với chu vi, như ở @sec:rot-angle. Quy ước IERS cho vận tốc góc trung bình của Trái Đất là \qty{7.292115e-5}{rad/s} [@petit2010]. Con quay hồi chuyển trong điện thoại đo vận tốc góc của máy quanh ba trục, theo rad/s. Chiều quay ngược chiều kim đồng hồ được lấy là dương [@android-motion-sensors]. Android xây dựng cảm biến vectơ quay trên con quay hồi chuyển. Trong số các ứng dụng của cảm biến này, Android nêu trò chơi, thực tế tăng cường, la bàn và chống rung cho camera. Con quay hồi chuyển thô cho số đọc có nhiễu và trôi chậm. Vì vậy ứng dụng phải ước lượng độ trôi này rồi trừ nó đi [@android-motion-sensors]. Ứng dụng miễn phí phyphox hiển thị các số đọc thô theo rad/s [@phyphox-gyroscope].

## Học sinh nghĩ gì

Nhiều học sinh nghĩ rằng mọi điểm của bánh xe đang quay chuyển động với cùng một tốc độ. Cả bánh xe có chung một vận tốc góc, nhưng mỗi điểm có tốc độ riêng. Điểm ở xa trục quay đi trên cung dài hơn trong cùng một thời gian. Câu hỏi về hai điểm A và B ở đầu chương kiểm tra ý này, và @eq:rot-speed cho câu trả lời dứt khoát.

## Sách khác

- Sách OpenStax College Physics miễn phí đưa vào radian và $v = r\omega$ ở Mục 6.1, "Rotation Angle and Angular Velocity" [@urone2022]. Mục 10.1 của sách trình bày gia tốc góc. Mục 10.2 trình bày bốn phương trình khi gia tốc góc không đổi.
- Sách OpenStax University Physics miễn phí nêu các đại lượng góc ở Mục 10.1, "Rotational Variables" [@ling2016]. Mục 10.2 của sách trình bày chuyển động quay có gia tốc góc không đổi. Mục 10.3 liên hệ các đại lượng góc với các đại lượng dài.
- Monteiro và các cộng sự gắn một điện thoại lên mâm quay ở sân chơi. Họ dùng con quay hồi chuyển để ghi lại vận tốc góc của mâm [@monteiro2014]. Họ cho mâm quay theo cả hai chiều và đặt điện thoại ở nhiều khoảng cách khác nhau tới tâm. Bài báo ngắn của họ cũng liên hệ $\omega$ với gia tốc hướng vào tâm, chủ đề của Tập S17.

## Tiếp theo

Chương 11 cho thấy mômen lực tổng gây ra gia tốc góc như thế nào, đưa vào mômen quán tính, và xét bánh xe lăn. Ở Tập S17, một điểm chuyển động tròn với tốc độ không đổi vẫn có gia tốc, hướng vào tâm. Ở trình độ đại học, Tập M1 Cơ học coi vận tốc góc là vectơ dọc theo trục quay, ở Chương 2 và Chương 8.
