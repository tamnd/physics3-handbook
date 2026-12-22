---
title: "Thực hành: bấm giờ một con lắc"
source: content/F2-measurement-and-uncertainty/03-repeated-measurements/07-rep-pendulum-timing-lab.md
source_hash: "5d651dc8"
translator: agent
reviewed_by: ""
---

Bài thực hành này kiểm tra các khẳng định của chương trên chính ngón tay cái của bạn. Bạn bấm giờ một dao động của một con lắc hai mươi lần và mười dao động hai mươi lần. Bạn tìm một độ bất định loại A cho mỗi cách, và kiểm tra cả hai với chu kì mà chính điện thoại ghi được (@fig:rep-lab-setup). Con lắc điện thoại trở lại trong Chương 5 và 13.

::: figure fig:rep-lab-setup {fig=f2-03-lab-setup width=0.9}
Bố trí của bài thực hành. Một chiếc điện thoại trong túi zip treo vào một cái móc bằng một sợi dây dài khoảng 0,8 m và dao động trong một mặt phẳng. Một dải băng dính trên sàn bên dưới cái móc đánh dấu điểm thấp nhất của dao động. Người đọc cầm một đồng hồ bấm giây, và một hình nhỏ chỉ màn hình của ứng dụng với vận tốc góc của điện thoại theo thời gian.
:::

::: lab lab:rep-pendulum-timing (Bấm giờ một con lắc bằng tay) {kind=home kit=phone}
*Mục tiêu.* Tìm chu kì của một con lắc bằng cách bấm giờ một dao động và bấm giờ mười dao động, mỗi cách hai mươi lần. Tìm độ bất định chuẩn loại A của mỗi cách. So sánh chúng với chu kì từ con quay hồi chuyển của điện thoại.

*Dụng cụ.* Một chiếc điện thoại có ứng dụng ghi con quay hồi chuyển kèm dấu thời gian, như phyphox [@staacks2018]. Một túi zip. Một sợi dây mảnh và chắc, dài khoảng 1 m. Một cái móc hoặc một tay nắm cửa ở cao hẳn trên sàn. Một đồng hồ bấm giây, hoặc một chiếc điện thoại thứ hai hay một đồng hồ đeo tay dùng làm đồng hồ bấm giây. Băng dính.

*Các bước.*

1. Cho điện thoại vào túi và buộc túi vào sợi dây, để tâm của điện thoại treo thấp hơn cái móc khoảng 0,8 m. Dán một dải băng dính trên sàn bên dưới điểm thấp nhất.
2. Bắt đầu ghi con quay hồi chuyển trên điện thoại, tắt màn hình ứng dụng, và cho điện thoại dao động trong một mặt phẳng với góc nhỏ hơn 10° mỗi bên.
3. Bấm giờ một dao động, một chu kì đầy đủ từ một lần đi qua dải băng dính theo một chiều đến lần đi qua tiếp theo theo cùng chiều. Ghi lại thời gian, đặt lại đồng hồ, và lặp lại hai mươi lần.
4. Bấm giờ mười dao động, từ một lần đi qua đến lần đi qua thứ mười sau đó theo cùng chiều. Lặp lại hai mươi lần.
5. Dừng ghi. Từ bản ghi, tìm thời điểm các đỉnh của vận tốc góc, và chu kì trung bình trên chính các dao động mà bạn đã bấm giờ.
6. Vẽ mỗi tập hai mươi lần bấm giờ theo thứ tự và dưới dạng một biểu đồ chấm. Tìm giá trị trung bình, $s$, $s(\bar{q})$ và $\nu$ cho mỗi tập, và chia các kết quả của mười dao động cho 10.

::: safety
Treo điện thoại thấp phía trên một bề mặt mềm, và giữ dao động nhỏ, để một nút buộc bị tuột không ném điện thoại bay qua phòng.
:::
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc của mục này là số đọc mô phỏng, không phải một phép đo. Chúng được tính cho một con lắc có chu kì, theo bản ghi của điện thoại, là 1,7952 s. Mỗi cú bấm của ngón tay cái được gán một sai số độc lập theo phân bố chuẩn với độ lệch chuẩn 0,05 s, và mỗi lần bấm giờ được làm tròn đến 0,01 s.

@fig:rep-lab-timings cho thấy hai tập hai mươi lần bấm giờ, với các lần bấm mười dao động chia cho 10 để cả hai đều là chu kì trên cùng một thang. Bảng cho phân tích loại A.

| Cách | $n$ | Giá trị trung bình | $s(q_k)$ | $s(\bar{q})$ | $T$ | $u(T)$ | $\nu$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Một dao động | 20 | 1,7965 s | 0,0727 s | 0,0163 s | 1,797 s | 0,016 s | 19 |
| Mười dao động | 20 | 17,9735 s | 0,0633 s | 0,0141 s | 1,7974 s | 0,0014 s | 19 |

::: figure fig:rep-lab-timings {fig=f2-03-lab-timings width=1}
Các lần bấm giờ mô phỏng của bài thực hành, dưới dạng chu kì. (a) Hai mươi lần bấm giờ một dao động, theo thứ tự đã lấy. (b) Hai mươi lần bấm giờ mười dao động chia cho 10, theo thứ tự đã lấy, trên cùng một thang. (c) Cả hai tập dưới dạng biểu đồ chấm, với giá trị trung bình của mỗi tập và dải $\pm s(\bar{q})$ của nó; một đường nét đứt đánh dấu chu kì từ điện thoại, 1,7952 s.
:::

Hai giá trị của $s(q_k)$ gần nhau, 0,073 s và 0,063 s. Một lần bấm giờ mười dao động không tản nhiều hơn một lần bấm giờ một dao động, như mô hình hai cú bấm của @ex:rep-ten-swings dự đoán. Chia cho 10, độ tản đó làm chu kì từ mười dao động chính xác hơn 11,5 lần, với cùng hai mươi lần bấm giờ.

Điện thoại cho phép kiểm tra. Từ các đỉnh của vận tốc góc trên cùng các dao động, chu kì là 1,7952 s, với độ bất định chuẩn 0,0002 s từ việc lấy mẫu ở 100 Hz (@eq:ins-peak-time). Hiệu với các lần bấm giờ mười dao động là
$$ 1.79735\ \mathrm{s} - 1.7952\ \mathrm{s} = 0.0022\ \mathrm{s}, \qquad u = \sqrt{0.00141^2 + 0.0002^2}\ \mathrm{s} = 0.0014\ \mathrm{s} , $$
nên hiệu bằng 1,5 lần độ bất định chuẩn của nó. Hai kết quả tương thích (@sec:msr-error-uncertainty). Các lần bấm giờ một dao động chênh với điện thoại 0,0013 s, nhỏ hơn nhiều so với độ bất định 0,016 s của chính chúng.

Hãy so sánh trên cùng các dao động: một dao động 10° có chu kì dài hơn một dao động nhỏ khoảng 0,2 phần trăm, và dao động nhỏ dần trong khi bạn bấm giờ.

Độ bất định loại A chỉ bao gồm các sai số đã thay đổi giữa các lần bấm. Nếu bạn có xu hướng bắt đầu muộn và dừng muộn cùng một lượng, các độ trễ triệt tiêu nhau. Nhưng nếu bạn bấm dừng sớm theo dự đoán nhiều hơn lúc bắt đầu, mọi lần bấm đều ngắn đi cùng một lượng, và không số lần lặp lại nào cho thấy điều đó. Phép so sánh với điện thoại là phép kiểm tra duy nhất cho một sai số chung như vậy trong bài thực hành này. @exr:rep-lab-bias hỏi kết quả của bạn cho phép một sai số chung lớn đến đâu.
