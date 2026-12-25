---
title: "Thực hành: công suất của bạn trên cầu thang"
source: content/S15-energy-momentum-and-rotation/05-power-and-efficiency/04-pwr-stairs-lab.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Đi chậm lên một tầng cầu thang, rồi đi nhanh lên cùng tầng đó. Bạn nâng cùng một cơ thể lên cùng một độ cao, nên độ tăng thế năng trọng trường như nhau. Nhưng lần leo nhanh tạo ra độ tăng đó trong thời gian ngắn hơn, nên công suất lớn hơn. Trong bài thực hành này, bạn đo công suất mà bạn dùng để nâng chính mình lên một tầng cầu thang. Bạn cũng tìm xem kết quả chắc chắn tới đâu.

Khi leo đều, tốc độ của bạn ở đỉnh gần bằng tốc độ ở chân cầu thang, nên động năng hầu như không đổi. Khi đó năng lượng có ích của lần leo là độ tăng $U_g$, tức $m g \Delta h$ (@eq:kpe-gravity). Chia nó cho thời gian leo, bạn được công suất:
$$ P = \frac{m g \Delta h}{t} . $$ {#eq:pwr-stairs}

## Bài thực hành

::: lab lab:pwr-stairs (Công suất của bạn trên cầu thang) {kind=home kit=phone}
*Mục tiêu.* Tìm công suất khi bạn tự nâng mình lên một tầng cầu thang với nhịp đều, kèm độ bất định.

*Dụng cụ.* Một tầng cầu thang có ít nhất 12 bậc và có tay vịn. Thước dây, cân sức khỏe, và đồng hồ bấm giây hoặc điện thoại có phyphox. Một người bạn bấm giờ cho bạn.

*Lắp đặt.* @fig:pwr-lab-setup vẽ cách lắp đặt. Thống nhất với bạn bấm giờ về lúc bắt đầu và lúc dừng. Đồng hồ bắt đầu chạy khi bàn chân thứ nhất của bạn rời sàn. Đồng hồ dừng khi bàn chân thứ hai đặt lên bậc trên cùng.

::: figure fig:pwr-lab-setup {fig=s15-05-lab-setup width=1}
Cách lắp đặt bài thực hành (không theo tỉ lệ). Bạn leo cầu thang với nhịp đều, trong khi bạn bấm giờ đứng ở chân cầu thang đo thời gian leo. Chiều cao của tầng cầu thang, $\Delta h$, bằng số bậc nhân với chiều cao của một bậc thang.
:::

*Các bước.*

1. Trước khi bắt đầu, hãy ghi dự đoán công suất của bạn, tính bằng oát.
2. Đứng lên cân sức khỏe trong quần áo và giày mà bạn sẽ mang khi leo. Ghi khối lượng $m$ của bạn, tính bằng kilôgam.
3. Đếm số bậc của tầng cầu thang, từ sàn tới bậc trên cùng.
4. Đo chiều cao của một bậc bằng thước dây, chính xác tới milimét. Đo thêm hai bậc nữa để kiểm tra rằng chúng khớp nhau.
5. Tìm chiều cao của tầng cầu thang, $\Delta h$: số bậc nhân với chiều cao của một bậc.
6. Đứng ở chân cầu thang, một tay gần tay vịn. Khi nghe hiệu lệnh "đi", hãy leo với nhịp đều mà bạn giữ được, mỗi lần một bậc.
7. Đi xuống chậm, và nghỉ tới khi hơi thở đều lại. Lặp lại tới khi bạn có năm thời gian với cùng nhịp leo.
8. Tìm thời gian trung bình, khoảng biến thiên và độ bất định, như ở Tập S14 (@sec:msr-how-sure).
9. Tìm công suất của bạn từ @eq:pwr-stairs với thời gian trung bình, và nêu độ bất định của nó.

::: safety
Dùng cầu thang khô có tay vịn, và giữ một tay gần tay vịn. Đi hoặc leo đều: không bao giờ chạy, và không bao giờ bước hai bậc một lúc. Bạn bấm giờ đo thời gian, nên bạn nhìn cầu thang chứ không nhìn màn hình. Dừng lại nếu bạn thấy chóng mặt hoặc khó thở.
:::
:::

Các bậc của một tầng cầu thang không phải lúc nào cũng cao bằng nhau, vì thế bước 4 kiểm tra ba bậc. Nếu chúng khác nhau, hãy đo cả tầng cầu thang từ sàn tới bậc trên cùng. Đo thành hai hoặc ba đoạn, rồi cộng các đoạn lại.

## Kết quả

Các số đọc trong mục này là số đọc mô phỏng. Máy tính đã tạo ra chúng để cho thấy bài thực hành này cho kết quả gì. Mô hình là học sinh \qty{55.0}{kg} leo 16 bậc, mỗi bậc cao \qty{0.170}{m}. Với nhịp đều, mỗi lần leo mất \qty{8.0}{s}. Mỗi thời gian mô phỏng lệch khỏi \qty{8.0}{s} một lượng ngẫu nhiên, thường cỡ \qty{0.25}{s}. Lượng này đại diện cho những thay đổi nhỏ của nhịp leo và của việc bấm giờ bằng tay. Các thời gian được làm tròn tới \qty{0.01}{s}. Số đọc của chính bạn sẽ khác.

@tbl:pwr-lab-times cho năm thời gian, và công suất của mỗi lần leo theo @eq:pwr-stairs.

| Lần leo | Thời gian (s) | Công suất (W) |
| --- | --- | --- |
| 1 | 8,19 | 179 |
| 2 | 8,33 | 176 |
| 3 | 7,81 | 188 |
| 4 | 7,79 | 188 |
| 5 | 8,09 | 181 |

: Năm lần leo mô phỏng, với công suất của mỗi lần tính từ $m = \qty{55.0}{kg}$ và $\Delta h = \qty{2.72}{m}$. {#tbl:pwr-lab-times}

::: example ex:pwr-stairs-result (Công suất từ năm lần leo)
Tìm công suất của học sinh từ năm thời gian ở @tbl:pwr-lab-times, kèm độ bất định.

Dữ kiện: $m = \qty{55.0}{kg}$; $g = \const{g}$; 16 bậc, mỗi bậc cao \qty{0.170}{m}.

Ước lượng: trọng lượng khoảng \qty{550}{N}, độ cao khoảng \qty{2.7}{m} và thời gian khoảng \qty{8}{s}. Vậy $P \approx 550 \times 2{,}7 / 8 = \qty{186}{W}$, gần \qty{190}{W}.

*Độ cao.* $\Delta h = 16 \times \qty{0.170}{m} = \qty{2.72}{m}$.

*Thời gian trung bình.* Trung bình của năm thời gian là
$$ \frac{\qty{8.19}{s} + \qty{8.33}{s} + \qty{7.81}{s} + \qty{7.79}{s} + \qty{8.09}{s}}{5} = \frac{\qty{40.21}{s}}{5} = \qty{8.042}{s} . $$
Khoảng biến thiên là $\qty{8.33}{s} - \qty{7.79}{s} = \qty{0.54}{s}$, và một nửa của nó là \qty{0.27}{s}, làm tròn thành \qty{0.3}{s}. Giá trị trung bình được làm tròn tới cùng hàng, nên thời gian là $\qty{8.0}{s} \pm \qty{0.3}{s}$.

*Năng lượng.* Độ tăng $U_g$ là
$$ \Delta U_g = m g \Delta h = \qty{55.0}{kg} \times \const{g} \times \qty{2.72}{m} = \qty{1467.6}{J} . $$

*Công suất.* Theo @eq:pwr-stairs,
$$ P = \frac{\Delta U_g}{t} = \frac{\qty{1467.6}{J}}{\qty{8.0}{s}} = \qty{183.45}{W} . $$

*Độ bất định.* Độ bất định tỉ đối của thời gian là $\qty{0.3}{s} / \qty{8.0}{s} = 0{,}0375$, tức 3,75 phần trăm. Cân đọc tới \qty{0.5}{kg}, bằng 0,9 phần trăm khối lượng. Mỗi bậc được đo tới \qty{1}{mm}, bằng 0,6 phần trăm chiều cao của bậc. Thời gian đóng góp phần lớn nhất, hơn hẳn các phần khác. Vậy công suất cũng có độ bất định khoảng 3,75 phần trăm, như ở Tập S14 (@ex:msr-speed-figures). Khi đó $0{,}0375 \times \qty{183.45}{W} = \qty{6.88}{W}$, làm tròn thành \qty{7}{W}. Kết quả là
$$ P = \qty{183}{W} \pm \qty{7}{W} . $$

Đơn vị: kilôgam nhân $\mathrm{m/s^2}$ nhân mét là jun, còn jun trên giây là oát.

Kiểm tra: công suất của mỗi lần leo ở @tbl:pwr-lab-times nằm giữa \qty{176}{W} và \qty{190}{W}, tức trong khoảng của kết quả. Học sinh leo nhanh gấp đôi sẽ cần nửa thời gian, và công suất sẽ tăng gấp đôi.
:::

::: figure fig:pwr-lab-plot {fig=s15-05-lab-plot width=1 interactive=pwr-stairs}
Năm lần leo ở @tbl:pwr-lab-times (số đọc mô phỏng). (a) Thời gian của mỗi lần leo. Đường nét đứt đánh dấu giá trị trung bình, \qty{8.042}{s}, và dấu ngoặc đánh dấu khoảng biến thiên, từ \qty{7.79}{s} tới \qty{8.33}{s}. (b) Công suất của mỗi lần leo. Đường nét đứt đánh dấu kết quả, \qty{183}{W}, và dải nhạt đánh dấu độ bất định, \qty{7}{W} về mỗi phía.
:::

Trong hình động của @fig:pwr-lab-plot, bạn đặt nhịp leo, và các thời gian, công suất cùng độ bất định cập nhật theo.

## Bài thực hành cho thấy điều gì

Thời gian là điểm yếu của bài thực hành này. Tay bấm đồng hồ trễ một lượng khác nhau ở mỗi lần bắt đầu và mỗi lần dừng. Chính nhịp leo cũng thay đổi một chút. Để kết quả chắc chắn hơn, hãy đo thời gian một lần leo dài hơn, như hai hoặc ba tầng cầu thang. Độ phân tán do tay bấm gần như giữ nguyên, nên nó thành phần nhỏ hơn của thời gian dài hơn.

Công suất ở @eq:pwr-stairs bỏ qua một phần năng lượng. Khi đi đều lên cầu thang, tốc độ của bạn nhỏ hơn \qty{1}{m/s}. Vậy động năng của bạn ở đỉnh nhỏ hơn $\frac{1}{2} \times \qty{55.0}{kg} \times (\qty{1}{m/s})^2 = \qty{27.5}{J}$. Lượng này dưới 2 phần trăm của \qty{1467.6}{J}, nên hầu như không làm thay đổi kết quả. Chân và tay của bạn cũng đung đưa lên xuống ở mỗi bậc, và năng lượng đó cũng không có trong $m g \Delta h$.

Công suất của bài thực hành là công suất có ích đi ra từ cơ bắp. Cơ thể bạn nhận vào nhiều hơn thế rất nhiều. Cơ bắp khi leo biến khoảng 20 phần trăm năng lượng hóa học của thức ăn thành công (@tbl:pwr-efficiencies). Vậy trên cầu thang, cơ thể học sinh dùng khoảng $\qty{183.45}{W} / 0{,}20 = \qty{917}{W}$, và phần lớn làm ấm cơ thể. @urone2022 cho \qty{685}{W} với cơ thể người leo 116 bậc mỗi phút. Học sinh mô phỏng leo 120 bậc mỗi phút, nên hai giá trị có cùng cỡ.

::: check chk:pwr-stairs-lab
1. Học sinh \qty{50}{kg} leo cầu thang cao \qty{3.0}{m} trong \qty{5.0}{s} với nhịp đều. Tìm công suất.
2. Năm lần leo giống nhau cho các thời gian \qty{6.1}{s}, \qty{6.6}{s}, \qty{6.0}{s}, \qty{6.4}{s} và \qty{6.4}{s}. Viết thời gian kèm độ bất định.
3. Nêu hai lí do vì sao bài thực hành yêu cầu bạn leo đều mà không chạy.
4. Trong bài thực hành mô phỏng, số đọc nào giới hạn kết quả, và làm thế nào để giảm ảnh hưởng của nó?
5. Hai học sinh cùng khối lượng leo cùng một tầng cầu thang. Một bạn mất \qty{6.0}{s}, bạn kia mất \qty{9.0}{s}. So sánh năng lượng mà mỗi bạn nhận được và công suất của mỗi bạn.
:::
