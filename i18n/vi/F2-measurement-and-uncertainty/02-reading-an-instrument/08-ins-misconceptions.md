---
title: Các quan niệm sai
source: content/F2-measurement-and-uncertainty/02-reading-an-instrument/08-ins-misconceptions.md
source_hash: "7ea4ff42"
translator: agent
reviewed_by: ""
---

Sáu ý tưởng sai về việc đọc một dụng cụ đo là phổ biến trong các báo cáo thực hành. Mỗi ý tưởng đi kèm với bằng chứng chống lại nó từ chương này.

::: misconception mis:ins-smallest-division (Độ bất định của một số đọc là độ chia nhỏ nhất)
Độ chia nhỏ nhất là độ phân giải $\delta x$, độ rộng của khoảng mà số đọc để ngỏ. Nó không phải là một độ bất định chuẩn. Số đọc để lại một nửa độ rộng $a = \delta x/2$. Khi không có gì ưu tiên một chỗ trong khoảng, độ bất định chuẩn là $a/\sqrt{3} = \delta x/\sqrt{12}$, khoảng 0,29 của một độ chia (@sec:ins-rectangular). Nêu cả một độ chia là phóng đại nó lên 3,5 lần. Mặt khác, độ phân giải thường không phải là thành phần lớn nhất. Sự hiệu chuẩn của dụng cụ (@sec:ins-calibration), việc chỉnh số không của nó, hay nhiễu của tín hiệu có thể lớn hơn, và khi đó độ chia hoàn toàn không phải là độ bất định.
:::

::: misconception mis:ins-half-division (Độ bất định của một số đọc là nửa độ chia)
Nửa độ chia là nửa độ rộng $a$ của khoảng, tức một biên của sai số, không phải một độ bất định chuẩn. Một độ bất định chuẩn là độ lệch chuẩn của phân bố mà bạn tin. Với một hình chữ nhật có nửa độ rộng $a$, nó là $a/\sqrt{3}$, bằng 0,58 của nửa độ rộng (@eq:ins-rectangular). Sự khác biệt có ý nghĩa khi các thành phần được tổng hợp: một biên cộng với các độ bất định chuẩn cho một tổng không có nghĩa gì. Nửa độ chia cũng quá nhỏ khi bản thân số đọc là một phán đoán giữa các vạch, hoặc khi một số đọc thứ hai đặt số không (@sec:ins-other-shapes).
:::

::: misconception mis:ins-digital-exact (Một màn hiển thị số không có độ bất định nào ngoài chữ số cuối)
Chữ số cuối đặt độ phân giải của màn hiển thị, và không gì khác. Các chữ số đến từ một cảm biến và một bộ chuyển đổi có các sai số riêng, mà bảng dữ liệu hoặc giấy chứng nhận nêu ra. Với một đồng hồ đo rẻ tiền, chúng thường gấp vài lần chữ số cuối (@sec:ins-calibration). Một màn hiển thị cũng có thể cắt bỏ thay vì làm tròn, điều này dời cả khoảng đi nửa chữ số và đòi hỏi một số hiệu chính (@ex:ins-stopwatch). Và người bấm bắt đầu và dừng một đồng hồ bấm giờ thêm một thời gian phản ứng khoảng 0,1 s, mà không màn hiển thị nào cho thấy.
:::

::: misconception mis:ins-type-b-guess (Một độ bất định loại B là một phỏng đoán, nên nó tệ hơn một độ bất định loại A)
Cả hai loại đều là độ lệch chuẩn của các phân bố, và chúng tổng hợp theo cùng một cách; các chữ cái chỉ nói mỗi loại được tìm ra như thế nào (@sec:ins-type-b). Một giá trị loại B từ một giấy chứng nhận dựa trên nhiều phép đo do một phòng thí nghiệm thực hiện với các dụng cụ tốt hơn của bạn. Một giá trị loại A từ năm số đọc dựa trên năm con số, và bản thân nó bất định khoảng 35 phần trăm. Một số thành phần chỉ có thể tìm bằng loại B. Một độ lệch không đổi của một dụng cụ không hiện ra trong bất kì số lần đọc lặp lại nào với dụng cụ đó, và chỉ một phép hiệu chuẩn tìm ra nó.
:::

::: misconception mis:ins-always-normal (Mọi phân bố đều là phân bố chuẩn)
Phân bố chuẩn phổ biến vì những lí do xác đáng, mà Chương 4 trình bày, nhưng phân bố của sai số của một số đọc thường không phải là chuẩn. Phép làm tròn của một màn hiển thị cho một hình chữ nhật, hiệu của hai số đọc như thế cho một hình tam giác, và một đại lượng dao động giữa hai giới hạn cho một hình chữ U (@sec:ins-other-shapes, @fig:ins-shapes). Dạng phân bố đặt hệ số giữa nửa độ rộng và độ bất định chuẩn: $1/\sqrt{3}$, $1/\sqrt{6}$ hoặc $1/\sqrt{2}$. Nếu đọc như một phân bố chuẩn với $a$ là hai độ lệch chuẩn, một hình chữ nhật cho $a/2$, nhỏ quá 13 phần trăm.
:::

::: misconception mis:ins-faster-better (Tần số lấy mẫu nhanh hơn luôn cho kết quả tốt hơn)
Một tần số nhanh hơn cho một chu kì lấy mẫu nhỏ hơn, và khi việc lấy mẫu quyết định, độ bất định của một phép đo thời gian giảm theo $1/f_\mathrm{s}$ (@eq:ins-peak-time). Nhưng nhiễu của một cảm biến tăng theo tần số của nó. Khi nhiễu lớn hơn độ sụt của tín hiệu trong một chu kì lấy mẫu, nhiễu quyết định (@fig:ins-peak-error). Trong các lần chạy mô phỏng của @lab:ins-spring-period, 200 Hz cho một chu kì có độ bất định chuẩn gấp đôi ở 50 Hz. Quá điểm đó, một quy tắc tốt hơn cho đỉnh sẽ có ích, như việc khớp một parabol với các mẫu gần đỉnh.
:::
