---
title: Sai số hệ thống và lịch sử của các hằng số
source: content/F2-measurement-and-uncertainty/12-systematic-errors/index.md
source_hash: "4fb6130b"
translator: agent
reviewed_by: ""
---

::: figure fig:sys-opening {fig=f2-12-opening width=1}
Điện tích nguyên tố $e$ như đã được đo và khuyến nghị từ 1913 đến 2014, lấy từ `codata-history`. (a) Các giá trị đơn lẻ và các bài tổng quan đến 1941, theo đơn vị $10^{-19}$ C. Đó là các giọt dầu của Millikan năm 1913 và 1917, tia X của Bäcklin năm 1928 và bài tổng quan của Birge năm 1929. Tiếp theo là tia X của Bearden năm 1931 và bài tổng quan của Birge năm 1941. Mỗi thanh là độ bất định mà nguồn đã in. Thanh của Millikan là các cận, còn các sai số xác suất của Birge được vẽ thành độ bất định chuẩn. (b) Các bài tổng quan từ 1952 đến 1963 và các lần điều chỉnh từ 1969 đến 2014, với độ bất định chuẩn. Chúng được tính bằng phần triệu của giá trị chính xác năm 2019. Các đường nét đứt đánh dấu giá trị chính xác. Một số thanh dừng lại trước khi chạm tới nó.
:::

Năm 1917 Millikan công bố điện tích của electron với độ bất định một phần nghìn [@millikan1917, tr. 235]. Giá trị mà ngày nay ta coi là đúng nằm cách đó gần sáu lần độ bất định ấy. @fig:sys-opening cho thấy ông không phải trường hợp duy nhất. Các bài tổng quan năm 1955 và 1963 lệch gần bốn lần độ bất định chuẩn của chúng. Giá trị năm 1969 thì nhảy một khoảng lớn hơn bốn lần. Mỗi kết quả này là công trình của những người cẩn thận. Mỗi kết quả đều qua mọi phép thử độ lặp lại mà các Chương 3 đến 10 mô tả.

Lấy trung bình các số đọc lặp lại thì loại bỏ được phần ngẫu nhiên của sai số, và chỉ phần đó. Một sai số như nhau trong mọi số đọc thì ở lại trong giá trị trung bình, dù có bao nhiêu số đọc. GUM yêu cầu hiệu chính cho mỗi hiệu ứng như thế đã được biết. Độ bất định của hiệu chính đi vào bảng ngân sách. Mối nguy là hiệu ứng mà không ai biết, vốn không có dòng nào trong bảng ngân sách. Tốc độ ánh sáng năm 1879 của Michelson, điện tích của Millikan và các giá trị khuyến nghị của các hằng số đều mang những hiệu ứng như thế. Lịch sử của chúng cho thấy điều đó xảy ra thường đến đâu, và các sai số đã được tìm ra như thế nào. Một cách phòng ngừa là **phân tích mù**, trong đó những người phân tích không được thấy kết quả cho tới khi mọi hiệu chính đã được ấn định.

Chúng ta bắt đầu với câu hỏi sai số hệ thống là gì, và một hiệu chính làm gì với độ bất định. Sau đó là các cách tìm ra nó: thay đổi một điều kiện, dùng một phương pháp thứ hai, đo một giá trị đã biết, vẽ theo thời gian. 100 giá trị năm 1879 của Michelson là trường hợp nghiên cứu thứ nhất. Các hằng số đã dịch chuyển từ năm 1929 là trường hợp thứ hai. Thời gian sống của neutron là trường hợp thứ ba: ngày nay hai phương pháp không khớp nhau, và chưa ai biết vì sao. Tiếp theo là phân tích mù, và một bài thực hành đo hai hiệu chính của Chương 5 và Chương 8.

## Mục tiêu

Sau chương này bạn có thể:

- phân biệt một sai số hệ thống với một sai số ngẫu nhiên, và một hiệu chính với độ bất định của hiệu chính đó;
- tìm một sai số hệ thống bằng cách thay đổi một điều kiện, bằng một phương pháp thứ hai, bằng cách đo một giá trị đã biết và bằng cách vẽ các số đọc theo thời gian;
- phân tích 100 giá trị năm 1879 của Michelson, tìm giá trị trung bình và độ bất định của nó, và giải thích vì sao giá trị hiện đại nằm ngoài khoảng của ông;
- đo sự dịch chuyển của một giá trị khuyến nghị theo đơn vị độ bất định cũ của nó, và đọc lịch sử các hằng số như bằng chứng về các hiệu ứng hệ thống chưa biết;
- kiểm tra hai phương pháp đo thời gian sống của neutron với nhau, và giải thích vì sao một khoảng cách giữa hai phương pháp không được giải quyết bằng một giá trị trung bình;
- nói được một phân tích mù bảo vệ chống lại điều gì và không bảo vệ chống lại điều gì;
- đo một hiệu chính bằng cách thay đổi một điều kiện, và kiểm tra hai giá trị đã hiệu chính của $g$ với nhau cùng với hiệp phương sai của chúng.

## Bạn đã sẵn sàng chưa?

Chương này dùng độ bất định chuẩn của giá trị trung bình (@sec:rep-standard-error), phân bố chữ nhật (@sec:ins-rectangular), định luật lan truyền (@sec:prp-law) và tính tương thích của hai kết quả (@sec:cmb-two-results). Chương cũng dùng tỉ số Birge (@sec:cmb-consistency). Hãy thử các câu hỏi.

::: check chk:sys-ready
1. Mười số đọc có $s = \qty{1.5}{mm}$. Tìm độ bất định chuẩn của giá trị trung bình của chúng. (@sec:rep-standard-error)
2. Một hiệu chính nằm ở bất kì đâu giữa 0 và 0,6 ms với khả năng như nhau. Hãy cho ước lượng của nó và độ bất định chuẩn của nó. (@sec:ins-rectangular)
3. Hai kết quả của một chiều dài là $\qty{10.12}{m}$ với $u = \qty{0.03}{m}$ và $\qty{10.00}{m}$ với $u = \qty{0.04}{m}$, và chúng không chung đầu vào nào. Chúng có tương thích không? (@sec:cmb-two-results)
4. Năm kết quả của một đại lượng có $\chi^2 = 20$ quanh giá trị trung bình có trọng số của chúng. Tìm tỉ số Birge. (@sec:cmb-consistency)
:::

## Dự đoán

Trước khi đọc tiếp, hãy viết ra các câu trả lời của bạn. (1) Một cái cân đọc cao hơn 0,25 g. Giá trị trung bình của một nghìn số đọc có loại bỏ sai số đó không? (2) Michelson công bố tốc độ ánh sáng với sai số giới hạn 51 km/s. Khoảng của ông có phủ giá trị hiện đại không? (3) Mỗi giá trị khuyến nghị của các hằng số đều mang một độ bất định chuẩn. Các giá trị về sau có nằm trong một độ bất định như thế khoảng hai lần trong ba không, như phân bố chuẩn dự đoán? (4) Một kết quả cẩn thận khớp với giá trị được chấp nhận. Điều đó có cho thấy nó không có sai số hệ thống không? @sec:sys-what, @sec:sys-michelson, @sec:sys-history và @sec:sys-blind đưa ra câu trả lời, @sec:sys-misconceptions tập hợp chúng lại, và @exr:sys-predict-check yêu cầu bạn kiểm tra câu trả lời của mình.
