---
title: Ghi chú
source: content/E2-electronics/07-noise/notes.md
source_hash: "c6d83350"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Năm 1918, Walter Schottky tiên đoán hai loại nhiễu trong mạch của một đèn điện tử [@schottky1918]. Loại thứ nhất đến từ các electron riêng lẻ của dòng điện, hiệu ứng bắn. Loại thứ hai đến từ chuyển động nhiệt của các điện tích trong mạch, và ông cho rằng hiệu ứng bắn sẽ che lấp nó. Chín năm sau, John B. Johnson đo được loại nhiễu thứ hai ấy ở Phòng thí nghiệm Điện thoại Bell [@johnson1928]. Ông thấy nó thường là phần lớn hơn hẳn trong nhiễu của một bộ khuếch đại tốt. Đồng nghiệp của ông, Harry Nyquist, đưa ra lí thuyết trong vài trang của cùng tập Physical Review [@nyquist1928]. Nyquist viết lập luận của mình cho một đường dây dài có sóng chạy trong đó. Ông lưu ý rằng lí thuyết lượng tử làm thay đổi kết quả ở những tần số gần $k_\mathrm{B}T/h$. Năm 1925, Johnson cũng đã tìm thấy một loại nhiễu của đèn điện tử tăng dần về phía tần số thấp. Năm sau, Schottky giải thích nó bằng những thay đổi chậm của bề mặt catốt. Ông gọi nó là hiệu ứng nhấp nháy, và từ đó nhiễu $1/f$ có tên gọi thứ hai.
:::

::: note {for=history}
Harald T. Friis ở Phòng thí nghiệm Điện thoại Bell cho hệ số nhiễu dạng của nó vào năm 1944 [@friis1944]. Ông định nghĩa nó cho một máy thu vô tuyến là tỉ số giữa tỉ số tín hiệu trên nhiễu của nguồn và tỉ số ấy ở đầu ra. Nhờ thế nó là một tính chất của máy thu và nguồn của nó, không phải của dải hay của người nghe. Trong cùng bài báo ngắn ấy, ông chỉ ra các hệ số nhiễu của các tầng trong một chuỗi kết hợp với nhau ra sao: mỗi tầng sau được tính sau khi chia cho hệ số khuếch đại đứng trước nó. Quy tắc ấy vẫn dẫn đường cho việc thiết kế mọi máy thu, từ một kính thiên văn vô tuyến tới một chiếc điện thoại.
:::

## Đi tiếp về đâu

Nhiễu của chương này đặt giới hạn ở phần còn lại của tập sách. Chương 9 gặp nhiễu của một bộ chuyển đổi, các bậc của các mức của nó, cư xử như thêm một nhiễu trắng nữa. Chương 11 dựng một bộ khuếch đại khóa pha, dời một tín hiệu chậm lên trên tần số gãy $1/f$ và làm cho dải của nó chỉ còn một phần nhỏ của một héc. Hệ số nhiễu và quy tắc Friis đặt giới hạn cho một kính thiên văn vô tuyến, một cảm biến máy ảnh và các máy dò sóng hấp dẫn.

## Các sách khác

Horowitz và Hill dành một chương dài cho thiết kế ít nhiễu [@horowitz2015, Chương 8]. Chương ấy bao gồm nhiễu Johnson và nhiễu bắn, nhiễu $1/f$, nhiễu của tranzito và bộ khuếch đại thuật toán, và một bảng lớn các bộ khuếch đại đã được đo. Phần về can nhiễu, màn chắn và vòng đất của hai ông cũng nằm trong chương ấy.
