---
title: "Thực hành: chu kì của một lò xo"
source: content/F2-measurement-and-uncertainty/02-reading-an-instrument/07-ins-spring-lab.md
source_hash: "f81321de"
translator: agent
reviewed_by: ""
---

Một chiếc điện thoại treo trên một lò xo nhún lên xuống với một chu kì mà gia tốc kế của nó có thể đo được. Bài thực hành này đo chu kì từ các đỉnh của gia tốc ở hai tần số lấy mẫu. Nó lập bảng ngân sách loại B của mỗi kết quả từ việc lấy mẫu, nhiễu và đồng hồ (@fig:ins-spring-lab-setup). Chương 3 lặp lại bài này với nhiều lần chạy.

::: figure fig:ins-spring-lab-setup {fig=f2-02-lab-setup width=0.9}
Bố trí của bài thực hành. Một chiếc điện thoại trong túi zip treo vào một lò xo, hoặc một sợi dây cao su chắc, buộc vào một giá đỡ vững như tay nắm của một cái tủ, phía trên một tấm đệm mềm. Một mũi tên chỉ chuyển động lên xuống, và một hình nhỏ chỉ màn hình của ứng dụng với gia tốc theo phương thẳng đứng theo thời gian.
:::

::: lab lab:ins-spring-period (Đo chu kì của một lò xo) {kind=home kit=phone}
*Mục tiêu.* Tìm chu kì của một chiếc điện thoại nhún trên một lò xo từ thời điểm các đỉnh gia tốc của nó, ở hai tần số lấy mẫu, cùng với độ bất định chuẩn loại B của mỗi kết quả.

*Dụng cụ.* Một chiếc điện thoại có ứng dụng ghi gia tốc kế kèm dấu thời gian và xuất được dữ liệu, như phyphox [@staacks2018]. Một túi zip. Một lò xo mềm hoặc một sợi dây cao su chắc, giãn 10 cm đến 20 cm dưới sức nặng của điện thoại. Một giá đỡ vững, và một tấm đệm dưới điện thoại.

*Các bước.*

1. Cho điện thoại vào túi, đóng túi lại, và treo nó vào lò xo.
2. Trong ứng dụng, tìm tần số lấy mẫu. Đặt nó gần 50 Hz nếu ứng dụng cho phép; nếu không, ghi lại tần số mà nó dùng.
3. Kéo điện thoại xuống 4 cm đến 6 cm, thả ra, và lùi lại. Bắt đầu ghi sau vài dao động đầu, khi chuyển động là lên xuống gọn gàng, và ghi trong 20 s.
4. Lặp lại ở tần số cao nhất mà ứng dụng có.
5. Xuất mỗi bản ghi. Vẽ gia tốc theo phương thẳng đứng theo các dấu thời gian. Tìm thời điểm $t_0$ của mẫu lớn nhất gần một đỉnh và thời điểm $t_{20}$ của mẫu lớn nhất gần đỉnh 20 chu kì sau đó.
6. Tính $T = (t_{20} - t_0)/20$. Cũng tìm 20 chu kì đơn, tức thời gian giữa các đỉnh liền nhau.
7. Với mỗi bản ghi, tìm chu kì lấy mẫu từ các dấu thời gian, biên độ $A$ của gia tốc từ đồ thị, và nhiễu $\sigma$ từ vài giây của bản ghi khi điện thoại đứng yên. Kiểm tra điều kiện thứ nhất của @eq:ins-peak-time, và lập bảng ngân sách như dưới đây.

::: safety
Buộc lò xo vào một vật không thể đổ, và giữ mặt bạn tránh xa đường của một sợi dây cao su đang căng, vì nó có thể bật ngược lại. Một chiếc điện thoại rơi một mét xuống sàn cứng có thể vỡ; hãy giữ tấm đệm ở dưới nó.
:::
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc của mục này là số đọc mô phỏng, không phải một phép đo. Chúng được tính cho một khối lượng 0,200 kg trên một lò xo 12,0 N/m, có chu kì 0,8112 s, với biên độ gia tốc 3,0 m/s². Nhiễu của mỗi mẫu được lấy từ bảng dữ liệu của một gia tốc kế điện thoại [@bosch2020bmi160]: 0,9 mg ở 50 Hz và 1,8 mg ở 200 Hz.

| Tần số | $\Delta t$ | Nhiễu $\sigma$ | Độ sụt trong $\Delta t$ | Đỉnh do | $u$, một chu kì | Độ tản của 20 chu kì | $T$ từ 20 chu kì | $u(T)$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 50 Hz | 20 ms | 0,0088 m/s² | 0,036 m/s² | lấy mẫu | 8,2 ms | 10,2 ms | 0,8110 s | 0,41 ms |
| 200 Hz | 5 ms | 0,0177 m/s² | 0,0023 m/s² | nhiễu | 16,2 ms | 13,0 ms | 0,8115 s | 0,81 ms |

Ở 50 Hz, độ sụt của tín hiệu trong một chu kì lấy mẫu tính từ đỉnh, $\tfrac12 A\omega^2 \Delta t^2$ với $\omega = 2\pi/T$, bằng 4,1 lần nhiễu. Điều kiện thứ nhất được thỏa mãn, nửa độ rộng của một thời điểm đỉnh là $\Delta t/2 = 10$ ms, và @eq:ins-peak-time cho $u(T) = 20/(20\sqrt{6}) = 0{,}41$ ms. Hai mươi chu kì đơn chỉ nhận hai giá trị, 800 ms và 820 ms, vì mỗi chu kì là một số nguyên mẫu (@fig:ins-spring-lab-record). Ở 200 Hz, độ sụt bằng 0,13 lần nhiễu, và nhiễu quyết định. Phán đoán của @sec:ins-clock-sampling cho $\delta = 19{,}8$ ms. Khi đó một chu kì có $u = 2\delta/\sqrt{6} = 16{,}2$ ms và 20 chu kì có 0,81 ms. Lấy mẫu nhanh gấp bốn lần đã làm kết quả tệ đi 2 lần.

::: figure fig:ins-spring-lab-record {fig=f2-02-lab-record width=1}
Số đọc mô phỏng của bài thực hành. (a) 2,5 s đầu của gia tốc theo phương thẳng đứng ở 50 Hz, dưới dạng các điểm nối bằng một đường, với mẫu lớn nhất của mỗi đỉnh được đánh dấu. (b) Như vậy ở 200 Hz. Các hình nhỏ phóng to 60 ms quanh đỉnh thứ hai; ở 200 Hz, nhiễu hiện rõ ở đó. (c) Hai mươi chu kì đơn của mỗi bản ghi, dưới dạng các điểm, với chu kì từ 20 chu kì vẽ thành một đường cho mỗi tần số. Ở 50 Hz, các điểm chỉ nhận các giá trị 800 ms và 820 ms.
:::

Độ tản của 20 chu kì đơn là một phép kiểm tra loại A đầu tiên cho các giá trị loại B. Nó là 10,2 ms ở 50 Hz, so với 8,2 ms, và 13,0 ms ở 200 Hz, so với 16,2 ms. Phán đoán thô về nửa độ rộng do nhiễu lộ ra, nhưng nó vẫn nằm trong hệ số mà một phán đoán có giá trị (@sec:ins-type-b).

Đồng hồ thêm rất ít. Khi không có bảng dữ liệu cho đồng hồ, hãy lấy $\pm 50$ ppm, một dung sai thông thường của tinh thể thạch anh. Một hình chữ nhật cho $u = 0{,}8112\ \text{s} \times 5 \times 10^{-5}/\sqrt{3} = 23$ μs trên chu kì, bằng một phần hai mươi thành phần lấy mẫu. Vậy các kết quả là $T$ = 0,8110(4) s ở 50 Hz và $T$ = 0,8115(8) s ở 200 Hz. Chúng chênh nhau 0,5 ms, với độ bất định chuẩn của hiệu là 0,91 ms: chúng tương thích. Chu kì thật của mô phỏng, 0,8112 s, nằm trong một độ bất định chuẩn của mỗi kết quả.
