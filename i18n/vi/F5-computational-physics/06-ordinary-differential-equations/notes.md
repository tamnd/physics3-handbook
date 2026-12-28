---
title: Ghi chú
source: content/F5-computational-physics/06-ordinary-differential-equations/notes.md
source_hash: "193d6d24"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Phép tính của những năm 1757 và 1758 được chia cho ba người. Lalande và Nicole-Reine Lepaute tính vị trí của Sao Mộc và Sao Thổ theo từng bước, còn Clairaut tính lực hút của chúng lên sao chổi. Cuốn sách của Clairaut về sao chổi không nhắc tên Lepaute, và về sau chính Lalande đã ghi lại phần đóng góp của bà. Grier [@grier2005] kể câu chuyện của ba người, và của những "máy tính người" đã làm công việc ấy suốt hai thế kỉ sau họ.
:::

::: note {for=history}
Năm 1895, Carl Runge lấy độ dốc ở giữa bước [@runge1895]. Năm 1900, Karl Heun bổ sung các phương pháp bậc 3. Năm 1901, Wilhelm Kutta viết ra các điều kiện cho bậc 4 và tìm được phương pháp mà nay ta gọi là RK4 [@kutta1901]. Hairer, Nørsett và Wanner lần theo các bước này, cùng với lí thuyết về điều kiện bậc bằng cây do John Butcher xây dựng sau đó [@hairer1993].
:::

::: note {for=history}
Sao chổi nay mang tên Encke đã được nhìn thấy vào các năm 1786, 1795, 1805 và 1818. Năm 1819, Johann Encke chứng minh rằng đó là cùng một sao chổi, với chu kì 3,3 năm. Ông cũng nhận thấy mỗi lần nó đều trở lại sớm, và cho rằng nguyên nhân là một môi trường loãng cản chuyển động của nó. Năm 1950, mô hình nhân băng của Whipple [@whipple1950] thay môi trường ấy bằng các luồng khí phụt, đẩy sao chổi như một tên lửa. Marsden, Sekanina và Yeomans đưa lực đẩy này về dạng đơn giản mà JPL đến nay vẫn dùng để khớp quỹ đạo của các sao chổi [@marsden1973].
:::

::: note {for=history}
Năm 1980, John Dormand và Peter Prince công bố cặp công thức bậc 4 và bậc 5 của họ [@dormand1980]. Cặp này trở thành phương pháp mặc định của nhiều thư viện, trong đó có hàm giải `ode45` của MATLAB và `RK45` của SciPy. Các chương trình này còn cho giá trị giữa các bước bằng nội suy, nhờ đó không cần cắt ngắn một bước dài chỉ để báo kết quả tại một thời điểm cho trước.
:::

## Đi tiếp về đâu

Các mục sau của chương này bàn về những phương trình có hai thang thời gian cách xa nhau. Chúng cũng theo dõi sao chổi Encke cùng Mặt Trời và các hành tinh, rồi so với dữ liệu. Chương 7 trở lại với quỹ đạo, bằng những phương pháp giữ cho năng lượng không trôi dạt qua hàng triệu bước. Chương 9 dùng các bộ tích phân của chương này để "bắn" tới các điều kiện biên. Chương 11 biến một phương trình đạo hàm riêng thành một hệ lớn có dạng @eq:ode-system. Chương 14 tính từng bước chuyển động của nhiều nguyên tử. Định lí tồn tại và duy nhất nghiệm được chứng minh ở math3:N1, còn các phương pháp của chương này cùng sai số và tính ổn định của chúng được trình bày ở math3:C10.

## Các sách khác

Cuốn sách của Hairer, Nørsett và Wanner [@hairer1993] là tài liệu chuẩn về các phương pháp Runge-Kutta, với điều kiện bậc, cách ước lượng sai số và các chương trình. Press và các đồng tác giả [@press2007] đưa ra các chương trình thực dụng ở Chương 17 của họ, với bước thích nghi và cặp công thức của Dormand và Prince. Newman [@newman2013] trình bày phương trình vi phân ở Chương 8 của ông, với các chương trình Python ngắn và bước thích nghi theo phép chia đôi bước.
