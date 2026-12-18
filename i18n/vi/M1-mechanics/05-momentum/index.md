---
title: Động lượng
source: content/M1-mechanics/05-momentum/index.md
source_hash: "86b8b0d2"
translator: agent:m1ch05
reviewed_by: ""
---

::: figure fig:opening-cart-momenta {fig=m1-05-opening-cart-momenta width=1}
Hai xe đồ chơi trên một đường ray, quay từ trên xuống với 240 khung hình mỗi giây. Xe A chạy với tốc độ $0{,}80\ \mathrm{m/s}$ về phía xe B đang đứng yên. Lúc $t = 0{,}30\ \mathrm{s}$ hai xe va chạm, dính vào nhau rồi cùng chạy tiếp. Đồ thị cho động lượng $m v$ của mỗi xe và tổng của hai động lượng; mỗi điểm lấy từ một đường khớp qua 12 khung hình. Động lượng của mỗi xe thay đổi, nhưng tổng của chúng nằm ngang trong phạm vi thanh sai số. Bản ghi này được tính từ một mô hình của lần chạy như vậy, với sai số vị trí $1\ \mathrm{mm}$ ở mỗi khung hình; bài thí nghiệm của chương cho bạn một bản ghi của riêng bạn.
:::

Bạn đẩy một xe đồ chơi trên sàn nhẵn về phía một xe thứ hai đang đứng yên. Hai xe va vào nhau, dính lại và lăn tiếp chậm hơn. Điều gì xảy ra trong va chạm? Lực giữa hai xe tăng lên rồi giảm đi trong vài mili giây, và không máy quay nào ghi được dạng của nó. Định luật II Newton cần biết lực đó ở từng thời điểm thì mới dự đoán được chuyển động. Thế nhưng tốc độ sau va chạm lại dễ dự đoán. Hai xe có khối lượng gần bằng nhau, nên chúng chạy tiếp với tốc độ gần bằng một nửa tốc độ ban đầu. @fig:opening-cart-momenta cho thấy lí do. Tích $m v$ của mỗi xe thay đổi, nhưng tổng của hai xe không đổi chút nào.

Chương này giải thích đường nằm ngang đó. Tích $m\mathbf{v}$ là động lượng của một vật. Một lực tác dụng trong một khoảng thời gian làm động lượng thay đổi, và độ biến thiên bằng diện tích dưới đường cong lực theo thời gian. Khi hai vật đẩy nhau, định luật 3 Newton làm cho độ biến thiên động lượng của chúng bằng nhau và ngược chiều, nên tổng động lượng giữ nguyên. Chỉ một quy tắc này đã dự đoán được va chạm, sự giật lùi của súng, đường bay của các mảnh pháo hoa và chuyển động của tên lửa, mà không cần biết các lực bên trong. Cũng quy tắc này xác định ở mỗi vật một điểm, gọi là khối tâm, chuyển động như thể toàn bộ khối lượng và mọi lực bên ngoài đặt tại đó.

## Mục tiêu

Sau chương này, bạn có thể:

- tính xung lượng của một lực từ một bản ghi lực theo thời gian, và tính lực trung bình trong một va chạm từ độ biến thiên động lượng;
- dùng định luật bảo toàn động lượng cho va chạm, sự giật lùi và vụ nổ, và nói được khi nào định luật đúng;
- tìm khối tâm của một vật bằng tổng và bằng tích phân, và dự đoán chuyển động của nó từ các lực bên ngoài;
- suy ra phương trình tên lửa, và kiểm tra nó trên tầng thứ nhất của tên lửa Saturn V trong chuyến bay Apollo 11.

## Bạn đã sẵn sàng chưa?

1. Một lực $6{,}0\ \mathrm{N}$ tác dụng lên một vật có khối lượng $2{,}0\ \mathrm{kg}$. Gia tốc của vật bằng bao nhiêu? Nếu chưa chắc, bạn hãy đọc lại Chương 3, Mục 3.3.
2. Một quyển sách nằm yên trên bàn. Trái Đất kéo quyển sách xuống. Theo định luật 3 Newton, lực nào cặp đôi với lực kéo này, và nó tác dụng lên vật nào? Nếu chưa chắc, bạn hãy đọc lại Chương 3, Mục 3.4.
3. Tính diện tích dưới đồ thị của $f(t) = 3t^2$ từ $t = 0$ đến $t = 2$. Nếu chưa chắc, bạn hãy đọc lại math3:N1, Chương 10.
4. Đạo hàm của $\ln m$ theo $m$ là gì? $\ln 4 - \ln 1$ bằng bao nhiêu? Nếu chưa chắc, bạn hãy đọc lại math3:N1, Chương 16.
5. Viết diện tích của một hình tròn bán kính $R$ dưới dạng tích phân kép trong tọa độ cực. Nếu chưa chắc, bạn hãy đọc lại math3:N2, Chương 10.

## Dự đoán

::: figure fig:predict-skateboard {fig=m1-05-predict-skateboard width=1}
Một người đứng yên trên ván trượt và ném một quả bóng nặng về phía trước. Người đó sẽ ra sao?
:::

Một người đứng yên trên ván trượt trên sàn phẳng và cầm một quả bóng nặng, như trên @fig:predict-skateboard. Người đó ném quả bóng về phía trước. Người đó có chuyển động không? Nếu có thì theo chiều nào? Người đó nhanh hơn hay chậm hơn quả bóng, và chênh nhau bao nhiêu? Câu trả lời có thay đổi không nếu quả bóng nặng hơn? Bạn hãy ghi lại dự đoán của mình trước khi đọc tiếp. @sec:conservation-of-momentum sẽ quay lại câu hỏi này.
