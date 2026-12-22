---
title: Hiệu chuẩn
source: content/F2-measurement-and-uncertainty/02-reading-an-instrument/04-ins-calibration.md
source_hash: "ad888bd2"
translator: agent
reviewed_by: ""
---

Độ phân giải cho biết một dụng cụ đọc mịn đến đâu. Nó không nói gì về việc các số đọc có đúng hay không. Một thước cặp có hàm bị mòn có thể hiện 23,25 mm một cách hoàn toàn tự tin cho một đồng xu 23,22 mm. Để biết điều đó, bạn so sánh dụng cụ với một thứ tốt hơn.

**Hiệu chuẩn** là sự so sánh đó, thực hiện trong các điều kiện đã nêu: nó liên hệ các giá trị của các chuẩn, cùng độ bất định của chúng, với các số đọc của dụng cụ, và dùng mối liên hệ đó để có một kết quả từ một số đọc [@jcgm2012vim]. Một phòng hiệu chuẩn đo các căn mẫu có độ dài đã biết bằng thước cặp. Tại mỗi độ dài, nó báo cáo sai số chỉ thị: số đọc trừ giá trị của chuẩn. Bản báo cáo là giấy chứng nhận hiệu chuẩn (@fig:ins-certificate).

::: figure fig:ins-certificate {fig=f2-02-certificate width=1}
Một giấy chứng nhận hiệu chuẩn của một thước cặp số, được vẽ, không sao chép từ một giấy thật. Một bảng cho số đọc của thước cặp trên một căn mẫu tại các độ dài danh nghĩa 0 mm, 25 mm, 50 mm, 100 mm và 150 mm. Bên cạnh mỗi số đọc là sai số chỉ thị và độ bất định mở rộng của nó, $U = 0{,}02$ mm với $k = 2$. Dòng tại 25 mm, với sai số $+0{,}03$ mm, được đánh dấu. Các mũi tên dẫn từ dòng đó đến số hiệu chính $C = -0{,}03$ mm và đến $u(C) = U/k = 0{,}01$ mm.
:::

## Số hiệu chính

Một sai số chỉ thị mà giấy chứng nhận nêu ra là một sai số hệ thống đã biết, và bạn loại bỏ nó. **Hiệu chính**, hay số hiệu chính, là giá trị cộng vào một số đọc để bù cho một sai số hệ thống đã biết [@jcgm2012vim]: ở đây nó bằng trừ sai số chỉ thị. Kết quả đã hiệu chính là
$$ y = r + C , \qquad u^2(y) = u^2(r) + u^2(C) . $$ {#eq:ins-corrected}
Giấy chứng nhận cho $u(C)$ là $U/k$ (@eq:ins-normal). Quy tắc cho $u(y)$ là quy tắc cho tổng của hai đại lượng độc lập, nên nó có điều kiện của @eq:msr-u-difference: sai số của số đọc và sai số của phép hiệu chuẩn phải độc lập. Hai điều kiện nữa thuộc về chính số hiệu chính. Nó đúng tại độ dài mà nó được đo, hoặc giữa hai điểm hiệu chuẩn nếu sai số thay đổi đều đặn. Và nó chỉ đúng khi dụng cụ vẫn như cũ: một thước cặp đã bị rơi kể từ lần hiệu chuẩn cần được hiệu chuẩn lại.

Một số hiệu chính không phải là một độ bất định. Bỏ qua một số hiệu chính đã biết $-0{,}03$ mm và thay vào đó cộng 0,03 mm vào độ bất định sẽ cho một giá trị sai với một khoảng bị nhòe. GUM yêu cầu mọi hiệu ứng hệ thống đáng kể đã biết đều được hiệu chính, và chỉ độ bất định của số hiệu chính ở lại trong bảng ngân sách [@jcgm2008gum].

::: example ex:ins-certificate (Một thước cặp có giấy chứng nhận)
Thước cặp của @fig:ins-certificate chỉ 25,04 mm trên một cái chốt. Độ phân giải của nó là 0,01 mm. Tìm độ dài đã hiệu chính và độ bất định chuẩn của nó.

*Ước lượng.* Số hiệu chính dịch giá trị đi 0,03 mm. Giấy chứng nhận cho 0,01 mm, và độ phân giải cho khoảng 0,003 mm, nên giấy chứng nhận chi phối.

*Số hiệu chính.* Sai số chỉ thị tại 25 mm là $+0{,}03$ mm, nên $C = -0{,}03$ mm và $u(C) = 0{,}02/2 = 0{,}01$ mm.

*Số đọc.* Màn hiển thị làm tròn, nên $a = 0{,}005$ mm và $u(r) = 0{,}005/\sqrt{3} = 0{,}002\,89$ mm.

*Kết quả.* Theo @eq:ins-corrected, $y = 25{,}04 - 0{,}03 = 25{,}01$ mm và
$$ u(y) = \sqrt{(\qty{0.01}{mm})^2 + (\qty{0.00289}{mm})^2} = \qty{0.0104}{mm} , $$
nên $y$ = 25,010(10) mm.

*Kiểm tra.* Độ phân giải chỉ thêm 4 phần trăm, như phần ước lượng đã đoán: một thành phần nhỏ hơn một phần ba thành phần lớn nhất làm tổng bình phương thay đổi ít.
:::

## Cấp chính xác và thông số kĩ thuật

Phần lớn các dụng cụ không có giấy chứng nhận riêng, chỉ có một phát biểu cho cả một cấp. Một thước cuộn bán trong Liên minh châu Âu để dùng trong thương mại mang một dấu cấp chính xác. **Sai số cho phép lớn nhất** của cấp đó là sai số lớn nhất, dấu nào cũng được, mà luật cho phép [@jcgm2012vim]. Với thước cuộn, nó là $\pm(a_0 + b_0 L)$ mm. Ở đây $L$ là độ dài tính bằng mét làm tròn lên đến mét nguyên kế tiếp, còn $a_0 = 0{,}3$ mm và $b_0 = 0{,}2$ mm trên mét cho cấp II [@eu2014mid]. Tại 2 m, nó là $\pm 0{,}7$ mm.

Sai số cho phép lớn nhất là một giới hạn cho mọi thước cuộn của cấp đó, không phải một phép đo thước của bạn. Nó không cho số hiệu chính nào, vì dấu của sai số của thước bạn không được biết. Khi không biết gì khác, hãy lấy một hình chữ nhật với $a = 0{,}7$ mm, nên $u = 0{,}7/\sqrt{3} = 0{,}40$ mm, và thêm phần làm tròn của số đọc. Điều tương tự đúng cho một thông số kĩ thuật của nhà sản xuất, như "$\pm 0{,}5$ phần trăm của số đọc" cho một vôn kế. Đó là một biên cho sai số của mọi đồng hồ thuộc mẫu đó, trong các điều kiện nhà sản xuất nêu.

Một cái thước rẻ tiền không có dấu cấp chính xác nào. Bạn có thể tự kiểm tra nó với một dụng cụ tốt hơn. @fig:ins-ruler-caliper và bảng cho các số đọc mô phỏng, không phải một phép đo: sáu vật được đo bằng một thước 30 cm, đọc đến nửa milimét, và bằng một thước cặp, đọc đến 0,01 mm.

| Vật | Thước cặp (mm) | Thước (mm) | Thước trừ thước cặp (mm) |
| --- | --- | --- | --- |
| 1 | 23,25 | 23,0 | $-0{,}25$ |
| 2 | 41,30 | 41,0 | $-0{,}30$ |
| 3 | 53,98 | 54,0 | $+0{,}02$ |
| 4 | 85,60 | 85,5 | $-0{,}10$ |
| 5 | 112,45 | 112,0 | $-0{,}45$ |
| 6 | 148,70 | 148,0 | $-0{,}70$ |

Mỗi độ dài đo bằng thước là hiệu của hai số đọc với $a = 0{,}25$ mm, nên theo @eq:ins-triangular độ bất định chuẩn của nó là $0{,}5/\sqrt{6} = 0{,}20$ mm. Các hiệu trôi xuống khi độ dài tăng, đến $-0{,}70$ mm tại 149 mm, tức là 3,4 độ bất định chuẩn. Thước đọc thiếu: các vạch của nó được in hơi xa nhau một chút. Một đường thẳng qua gốc khớp với các hiệu với hệ số góc $-3{,}8$ phần nghìn (Chương 9 cho thấy cách khớp nó). Cách khắc phục là một số hiệu chính tỉ lệ với độ dài.

::: figure fig:ins-ruler-caliper {fig=f2-02-ruler-caliper width=0.8}
Một cái thước được kiểm tra với một thước cặp, với các số đọc mô phỏng. Hiệu, thước trừ thước cặp, cho sáu vật từ 23 mm đến 149 mm, mỗi hiệu có một thanh bằng một độ bất định chuẩn, 0,20 mm. Một đường nét đứt qua gốc với hệ số góc $-3{,}8$ phần nghìn chạy giữa các điểm.
:::

::: check chk:ins-calibration
1. Một giấy chứng nhận cho sai số chỉ thị của một cái cân tại 200 g là $-0{,}012$ g, với $U = 0{,}004$ g và $k = 2$. Cân chỉ 199,993 g. Hãy cho khối lượng đã hiệu chính và độ bất định chuẩn của số hiệu chính.
2. Vì sao một sai số cho phép lớn nhất không cho số hiệu chính nào?
3. Tìm sai số cho phép lớn nhất của một thước cuộn 5 m cấp II, và độ bất định chuẩn mà nó cho với một hình chữ nhật.
:::
