---
title: Ghi chú
source: content/F5-computational-physics/06-ordinary-differential-equations/notes.md
source_hash: "be5dec81"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Phép tính của những năm 1757 và 1758 được chia cho ba người. Lalande và Nicole-Reine Lepaute tính vị trí của Sao Mộc và Sao Thổ theo từng bước, còn Clairaut tính lực hút của chúng lên sao chổi. Cuốn sách của Clairaut về sao chổi không nhắc tên Lepaute, và về sau chính Lalande đã ghi lại phần đóng góp của bà. Grier [@grier2005] kể câu chuyện của ba người, và của những "máy tính người" đã làm công việc ấy suốt hai thế kỉ sau họ.
:::

::: note {for=history}
Năm 1895, Carl Runge lấy độ dốc ở giữa bước [@runge1895]. Năm 1900, Karl Heun bổ sung các phương pháp dùng hai và ba độ dốc, có bậc 2 và bậc 3 [@heun1900]. Năm 1901, Wilhelm Kutta viết ra các điều kiện cho bậc 4 và tìm được phương pháp mà nay ta gọi là RK4 [@kutta1901]. Hairer, Nørsett và Wanner lần theo các bước này, cùng với lí thuyết về điều kiện bậc bằng cây do John Butcher xây dựng sau đó [@hairer1993].
:::

::: note {for=history}
Sao chổi nay mang tên Encke đã được nhìn thấy vào các năm 1786, 1795, 1805 và 1818. Năm 1819, Johann Encke chứng minh rằng đó là cùng một sao chổi, với chu kì 3,3 năm. Ông cũng nhận thấy mỗi lần nó đều trở lại sớm, và cho rằng nguyên nhân là một môi trường loãng cản chuyển động của nó. Năm 1950, mô hình nhân băng của Whipple [@whipple1950] thay môi trường ấy bằng các luồng khí phụt, đẩy sao chổi như một tên lửa. Marsden, Sekanina và Yeomans đưa lực đẩy này về dạng đơn giản mà JPL đến nay vẫn dùng để khớp quỹ đạo của các sao chổi [@marsden1973].
:::

::: note {for=history}
Năm 1980, John Dormand và Peter Prince công bố cặp công thức bậc 4 và bậc 5 của họ [@dormand1980]. Cặp này trở thành phương pháp mặc định của nhiều thư viện, trong đó có hàm giải `ode45` của MATLAB và `RK45` của SciPy. Các chương trình này còn cho giá trị giữa các bước bằng nội suy, nhờ đó không cần cắt ngắn một bước dài chỉ để báo kết quả tại một thời điểm cho trước.
:::

::: note {for=history}
Charles Curtiss và Joseph Hirschfelder gặp các phương trình cứng khi nghiên cứu động học của phản ứng hoá học, và đặt tên cho chúng vào năm 1952 [@curtiss1952]. Họ lấy độ dốc ở cuối bước, và từ đó xây dựng các công thức vi phân lùi. Năm 1963, Germund Dahlquist định nghĩa tính ổn định A [@dahlquist1963]. Ông chứng minh rằng không phương pháp đa bước hiện nào có tính chất này, và một phương pháp đa bước ổn định A có bậc không quá 2. Các chương trình giải hệ cứng ra đời sau đó đều phát triển từ những ý tưởng này. Hairer và Wanner kể lại câu chuyện ấy [@hairer1996].
:::

## Đi tiếp về đâu

Phương trình cứng sẽ trở lại ở Chương 11. Phương trình truyền nhiệt trên một lưới mịn có những mode tắt dần càng nhanh khi lưới càng mịn. Các bước ẩn cho phép giải nó với bước do độ chính xác quyết định. Chương 7 trở lại với quỹ đạo, bằng những phương pháp giữ cho năng lượng không trôi dạt qua hàng triệu bước. Chương 9 dùng các bộ tích phân của chương này để "bắn" tới các điều kiện biên. Chương 11 biến một phương trình đạo hàm riêng thành một hệ lớn có dạng @eq:ode-system, và giải các hệ tuyến tính trong những bước ẩn của nó. Chương 14 tính từng bước chuyển động của nhiều nguyên tử. Định lí tồn tại và duy nhất nghiệm được chứng minh ở math3:N1, còn các phương pháp của chương này cùng sai số và tính ổn định của chúng được trình bày ở math3:C10.

## Các sách khác

Cuốn sách của Hairer, Nørsett và Wanner [@hairer1993] là tài liệu chuẩn về các phương pháp Runge-Kutta, với điều kiện bậc, cách ước lượng sai số và các chương trình. Press và các đồng tác giả [@press2007] đưa ra các chương trình thực dụng ở Chương 17 của họ, với bước thích nghi và cặp công thức của Dormand và Prince. Hairer và Wanner [@hairer1996], tập thứ hai của cùng bộ sách, trình bày phương trình cứng, miền ổn định và các phương pháp ẩn. Newman [@newman2013] trình bày phương trình vi phân ở Chương 8 của ông, với các chương trình Python ngắn và bước thích nghi theo phép chia đôi bước.
