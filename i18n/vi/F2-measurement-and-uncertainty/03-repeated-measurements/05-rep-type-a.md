---
title: Đánh giá loại A
source: content/F2-measurement-and-uncertainty/03-repeated-measurements/05-rep-type-a.md
source_hash: "462661c8"
translator: agent
reviewed_by: ""
---

Một **đánh giá loại A** của độ bất định tìm một độ bất định chuẩn bằng phân tích thống kê các giá trị đo được lấy trong các điều kiện đã nêu [@jcgm2012vim]. TCVN 6165:2009 gọi nó là *đánh giá độ không đảm bảo đo loại A*. Trường hợp đơn giản nhất của nó là giá trị trung bình của các số đọc lặp lại, và nó gồm ba bước.

1. Lấy $n$ số đọc độc lập trong điều kiện lặp lại, và vẽ chúng theo thứ tự và dưới dạng một biểu đồ chấm.
2. Lấy giá trị trung bình $\bar{q}$ làm ước lượng (@eq:rep-mean).
3. Lấy $u(\bar{q}) = s(\bar{q}) = s(q_k)/\sqrt{n}$ làm độ bất định chuẩn của nó (@eq:rep-standard-error), với $\nu = n - 1$ bậc tự do.

Các điều kiện là những điều kiện của @sec:rep-standard-error: các số đọc độc lập, một phân bố, và độ tản lớn so với độ phân giải. Hãy ghi lại những gì bạn đã giữ cố định và những gì bạn để thay đổi. Độ bất định loại A chỉ bao gồm các sai số đã thay đổi trong khi bạn lặp lại.

Một độ bất định loại A không thật hơn một độ bất định loại B. Cả hai đều là độ lệch chuẩn của một phân bố mô tả những gì bạn biết. Trong một đánh giá loại A, hiểu biết đó đến từ độ tản của các số đọc. Trong một đánh giá loại B, nó đến từ một giấy chứng nhận, một thông số kĩ thuật hay độ phân giải (@sec:ins-type-b). Một kết quả đầy đủ thường cần cả hai. Mười lần bấm giờ một dao động có một thành phần loại A từ các cú bấm. Chúng cũng có một thành phần loại B cho bất cứ điều gì chung cho mọi lần bấm, chẳng hạn một đồng hồ bấm giây chạy nhanh.

## $u$ được biết tốt đến đâu

Một độ bất định loại A đến từ một tập hữu hạn số đọc, nên bản thân nó cũng bất định. Theo @eq:rep-rel-s, độ bất định chuẩn tương đối của nó vào khoảng $1/\sqrt{2\nu}$ với $\nu = n - 1$, nếu các sai số gần với phân bố chuẩn. Bảng cho các giá trị.

| $n$ | 2 | 3 | 5 | 10 | 20 | 50 |
| --- | --- | --- | --- | --- | --- | --- |
| $\nu = n - 1$ | 1 | 2 | 4 | 9 | 19 | 49 |
| $1/\sqrt{2\nu}$ | 0,71 | 0,50 | 0,35 | 0,24 | 0,16 | 0,10 |

Với năm số đọc, độ bất định được biết đến khoảng một phần ba của chính nó. Hãy nêu nó với một chữ số có nghĩa, hoặc hai nếu chữ số đầu là 1 hay 2.

::: example ex:rep-five-readings (Một độ bất định từ năm số đọc)
Năm lần bấm giờ mười dao động bằng đồng hồ bấm giây là 17,96, 18,05, 17,99, 18,00 và 17,83 s (số đọc mô phỏng). Tìm chu kì, độ bất định chuẩn loại A của nó, và độ bất định đó được biết tốt đến đâu.

*Ước lượng.* Các lần bấm trải trên khoảng 0,2 s, nên $s$ gần 0,08 s, $s(\bar{q})$ gần 0,04 s, và chu kì bất định khoảng 4 ms.

*Giá trị trung bình và $s$.* Giá trị trung bình là $\bar{q} = 17{,}966$ s. Các độ lệch là $-0{,}006$, $0{,}084$, $0{,}024$, $0{,}034$ và $-0{,}136$ s, với tổng bình phương $0{,}027\,32\ \mathrm{s}^2$. Vậy $s(q_k) = \sqrt{0{,}02732/4}\ \mathrm{s} = 0{,}0826$ s.

*Giá trị trung bình của chu kì.* $s(\bar{q}) = \qty{0.08264}{s}/\sqrt{5} = \qty{0.0370}{s}$ cho mười dao động, nên $T = \qty{1.7966}{s}$ với $u(T) = \qty{0.00370}{s}$.

*Được biết tốt đến đâu.* Với $\nu = 4$, $u(T)$ bất định khoảng $1/\sqrt{8} = 35$ phần trăm: bất cứ giá trị nào từ khoảng 2,4 ms đến 5 ms cũng không đáng ngạc nhiên. Viết $T = 1{,}797(4)$ s.

*Kiểm tra.* Giá trị của $u$ gần với 0,0707 s/10 = 7 ms của một lần bấm giờ mười dao động chia cho $\sqrt{5}$, tức là 3,2 ms (@ex:rep-ten-swings).
:::

Số bậc tự do ít của một $n$ nhỏ quan trọng nhất khi bạn biến $u$ thành một khoảng có xác suất đã nêu. Chương 13 làm việc đó với phân bố $t$: với $\nu = 4$, khoảng chứa 95 phần trăm là $\pm 2{,}78\,u$, không phải $\pm 1{,}96\,u$. Nếu số đọc ít nhưng bạn có một tập lớn hơn lấy trước đó trong cùng điều kiện, GUM cho phép bạn lấy $s$ từ tập trước, với $\nu$ lớn hơn của nó [@jcgm2008gum]. $s$ gộp đó chỉ có hiệu lực nếu các điều kiện thực sự như nhau.
