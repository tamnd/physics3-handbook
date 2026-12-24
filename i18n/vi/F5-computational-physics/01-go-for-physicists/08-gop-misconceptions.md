---
title: Các quan niệm sai
source: content/F5-computational-physics/01-go-for-physicists/08-gop-misconceptions.md
source_hash: "b78ce844"
translator: agent
reviewed_by: ""
---

Năm ý tưởng sai về chương trình và các con số của nó hay xuất hiện trong mã của sinh viên. Mỗi ý tưởng dưới đây đi kèm với bằng chứng chống lại nó.

::: misconception mis:gop-ran (Chương trình đã chạy, nên các con số của nó đúng)
Một chương trình biên dịch và chạy được mới chỉ qua được các phép kiểm tra của trình biên dịch, vốn không biết gì về vật lí. Phiên bản C của `Land` chạy được và in ra 2,0146200 s cho lần thả từ 20 m với bước 0,01 s. Con số đó gần với giá trị chính xác 2,019620 s (@sec:gop-debugging). Nó chạm đất sớm trong khi phương pháp chạm đất muộn, và chỉ một phép kiểm thử mới cho thấy điều đó. Các chương trình của Mars Climate Orbiter đã chạy suốt chín tháng (@fig:gop-opening).
:::

::: misconception mis:gop-smaller-step (Bước nhỏ hơn luôn cho đáp số tốt hơn)
Bước nhỏ hơn làm giảm sai số của phương pháp, nhưng phải trả giá, và chỉ giảm tới một mức sàn. Sai số của phương pháp Euler giảm tỉ lệ với bước, còn thời gian chạy tăng theo nghịch đảo của nó. Sai số 1 µs cho lần thả từ 20 m tốn khoảng 1 triệu lần lặp, còn 1 ns tốn khoảng 1000 triệu lần (@sec:gop-debugging, @ex:gop-step-cost). Mỗi bước còn thêm một sai số làm tròn của `float64`, và Chương 2 cho thấy các sai số này thắng thế khi bước đủ ngắn. Một phương pháp bậc cao hơn mua độ chính xác rẻ hơn một bước ngắn hơn.
:::

::: misconception mis:gop-passing-test (Một phép kiểm thử qua được chứng tỏ mã đúng)
Một phép kiểm thử chỉ cho thấy rằng các trường hợp nó thử cho đáp số nằm trong dung sai của nó (@sec:gop-tests). Phiên bản C qua được `TestOrder`, `TestLand` và `TestLandTable`, và chỉ thất bại ở cửa sổ và các con số chính xác (@sec:gop-debugging). Một bộ kiểm thử cần các phép kiểm thử thuộc nhiều loại, mỗi loại được chọn để thất bại với một lỗi dễ xảy ra. Một lỗi mà không phép kiểm thử nào thấy được sẽ ở lại trong mã.
:::

::: misconception mis:gop-decimal (Số dấu phẩy động biểu diễn chính xác các số thập phân như 0,1)
Một `float64` lưu một số dưới dạng một số nguyên nhân với một luỹ thừa của 2, mà 0,1 không phải là số như vậy. Số `float64` gần nó nhất là 0,1000000000000000055511151231257827. Cộng 0,1 mười lần cho 0,9999999999999999, không phải 1. Trong các lần thất bại của phiên bản C (@sec:gop-debugging), bước $0{,}2 \times 0{,}37 \times 0{,}37$ của `TestBound` được in ra là `0.027379999999999998`, không phải 0,02738. Vì lí do này, các phép kiểm thử của chương so sánh các con số với một dung sai. Chương 2 cho thấy các chữ số cạn ở đâu.
:::

::: misconception mis:gop-units (Đơn vị dành cho người, không dành cho chương trình)
Một con số không có đơn vị chỉ là một nửa con số, và chương trình đọc nó phải đoán nửa còn lại. Mars Climate Orbiter bị mất vì một chương trình ghi pound-lực giây còn một chương trình khác đọc thành niutơn giây (@fig:gop-opening). Một kiểu tự định nghĩa như `NewtonSecond` để trình biên dịch từ chối cộng hai đại lượng đó (@sec:gop-types-functions). Một dòng tiêu đề như `t_s,y_m,v_m_per_s` giữ đơn vị cùng các con số trong một tệp (@sec:gop-packages-output).
:::
