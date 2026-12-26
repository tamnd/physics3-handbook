---
title: Các phân bố
source: content/F2-measurement-and-uncertainty/04-distributions/index.md
source_hash: "1326ed8b"
translator: agent
reviewed_by: ""
---

::: figure fig:dis-opening {fig=f2-04-opening width=1}
Hai biểu đồ tần số của các số đọc lặp lại, cả hai đều mô phỏng. (a) 10 000 số đọc gia tốc theo phương thẳng đứng của một chiếc điện thoại nằm yên, lấy ở 100 Hz, với nhiễu theo bảng dữ liệu của nó: một hình chuông có tâm gần 9,806 m/s². (b) Số đếm của một ống đếm Geiger ở xa mọi nguồn, trong 600 khoảng thời gian 1 s. Phần lớn các khoảng thời gian không có số đếm nào, một số có một hoặc hai, và biểu đồ tần số không phải hình chuông.
:::

Đặt một chiếc điện thoại nằm phẳng trên bàn và ghi gia tốc kế của nó trong 100 s, mỗi giây 100 số đọc. Các số đọc của trục thẳng đứng không phải tất cả đều là 9,806 m/s². Chúng tản ra khoảng 0,013 m/s², đúng bằng nhiễu mà bảng dữ liệu của cảm biến nêu (@sec:ins-clock-sampling). Vẽ 10 000 số đọc thành một biểu đồ tần số, và bạn thấy một hình chuông (@fig:dis-opening, hình (a)).

Bây giờ đặt một ống đếm Geiger ở xa mọi nguồn và đếm số tiếng tách của nó trong mỗi giây, suốt mười phút. Các số đếm là số nguyên, phần lớn là 0 hoặc 1, thỉnh thoảng là 2 hoặc 3. Biểu đồ tần số của chúng trong hình (b) hoàn toàn không phải hình chuông: nó cao nhất ở số không và giảm dần về một phía.

Chương 3 mô tả một tập số đọc bằng hai con số, giá trị trung bình và độ lệch chuẩn thực nghiệm. Bây giờ ta nhìn vào toàn bộ hình dạng. Một hình dạng là một phân bố, và một biểu đồ tần số là ước lượng của ta cho nó. Ba phân bố làm phần lớn công việc trong phép đo. Đó là phân bố Gauss, hay phân bố chuẩn, của hình chuông; phân bố chữ nhật của một số đọc được làm tròn, đã gặp ở Chương 2; và phân bố Poisson của các số đếm. Định lí giới hạn trung tâm giải thích vì sao rất nhiều sai số cho một hình chuông, và khi nào thì không. Cuối chương, ta cùng Rutherford và Geiger đếm các hạt alpha như hai ông đã làm năm 1910, và trong bài thực hành bạn dựng cả hai biểu đồ tần số của @fig:dis-opening.

## Mục tiêu

Sau chương này bạn có thể:

- đọc một biểu đồ tần số như một ước lượng của một mật độ xác suất, và tìm xác suất dưới dạng diện tích dưới mật độ;
- dùng phân bố Gauss, với các tỉ lệ 68,3, 95,4 và 99,7 phần trăm trong $\pm\sigma$, $\pm 2\sigma$ và $\pm 3\sigma$, và đánh giá một số đọc nằm ở đuôi;
- dùng phân bố chữ nhật như một mật độ, và tìm phương sai của một tổng các sai số chữ nhật;
- dùng phân bố Poisson, với quy tắc phương sai bằng giá trị trung bình, để nêu độ bất định chuẩn của một số đếm và của tốc độ đếm đã trừ phông, cùng các điều kiện của mỗi kết quả;
- phát biểu định lí giới hạn trung tâm với các điều kiện của nó, thấy nó hoạt động trong các mô phỏng, và thấy nó thất bại khi một sai số chiếm ưu thế hoặc khi đuôi nặng;
- kiểm tra định luật Poisson trên các số đếm của Rutherford, Geiger và Bateman và trên các số đếm của chính bạn.

## Bạn đã sẵn sàng chưa?

Chương này dùng Chương 2, phân bố chữ nhật của một số đọc được làm tròn (@sec:ins-rectangular), và Chương 3, giá trị trung bình, độ lệch chuẩn thực nghiệm và độ lệch chuẩn của giá trị trung bình (@sec:rep-standard-error). Chương cũng dùng hàm mũ, giai thừa, và diện tích dưới một đường cong dưới dạng tích phân (math3:P1, Chương 5 và 6). Hãy thử trả lời các câu hỏi.

::: check chk:dis-ready
1. Một cái cân hiện gam nguyên và làm tròn. Nửa độ rộng của phân bố chữ nhật của một số đọc là bao nhiêu, và độ bất định chuẩn của nó là bao nhiêu? (@sec:ins-rectangular)
2. Mười số đọc có $s = 0{,}012$. Độ lệch chuẩn của giá trị trung bình của chúng là bao nhiêu? (@sec:rep-standard-error)
3. Hai sai số độc lập có độ lệch chuẩn 3 và 4. Độ lệch chuẩn của tổng của chúng là bao nhiêu? (@sec:rep-standard-error)
4. Tìm $e^{-2}$, $4!$ và $2^4 e^{-2}/4!$. (math3:P1, Chương 5)
5. Tìm diện tích dưới $f(x) = 2x$ từ $x = 0$ đến $x = 1$, và từ $x = 0$ đến $x = 1/2$. (math3:P1, Chương 6)
:::

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. (1) Trong 20 số đọc có sai số theo phân bố Gauss, bạn chờ đợi bao nhiêu số đọc cách giá trị trung bình hơn hai độ lệch chuẩn? (2) Một ống đếm cho 400 số đếm trong 100 s. Độ bất định chuẩn của số đếm là bao nhiêu, nếu không lặp lại phép đo? (3) Bạn cộng mười sai số nhỏ độc lập, mỗi sai số theo một phân bố chữ nhật. Biểu đồ tần số của tổng là phẳng, tam giác hay hình chuông? (4) Có phải mọi biểu đồ tần số của nhiều số đọc đều là hình chuông, nếu bạn lấy đủ số đọc? @sec:dis-gaussian, @sec:dis-poisson và @sec:dis-clt cho câu trả lời, và @exr:dis-predict-check yêu cầu bạn kiểm tra câu trả lời của mình.
