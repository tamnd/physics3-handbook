---
title: Đọc một dụng cụ đo
source: content/F2-measurement-and-uncertainty/02-reading-an-instrument/index.md
source_hash: "5dc1d618"
translator: agent
reviewed_by: ""
---

::: figure fig:ins-three-readings {fig=f2-02-opening width=1}
Một đồng xu được đọc bằng ba dụng cụ. (a) Một thước có vạch chia mỗi milimét: mép đồng xu nằm giữa 23 mm và 24 mm, và số đọc là 23 mm. (b) Một thước cặp số hiện 23,25 mm. (c) Một điện thoại hiện 23 mm từ ảnh chụp đồng xu trên một lưới ô vuông. (d) Khoảng giá trị đằng sau mỗi số đọc, vẽ trên cùng một trục độ dài: rộng 1 mm cho thước và điện thoại, rộng 0,01 mm cho thước cặp.
:::

Hãy đo một đồng xu ba lần. Một thước có vạch chia mỗi milimét cho 23 mm. Một thước cặp số cho 23,25 mm. Một ứng dụng điện thoại đo trên ảnh chụp cho 23 mm (@fig:ins-three-readings). Ba số đọc phù hợp với nhau, nhưng chúng không nói cùng một điều. Thước nói rằng mép đồng xu gần vạch 23 mm hơn các vạch bên cạnh; thước cặp nói điều tương tự về 23,25 mm. Đằng sau mỗi số đọc là một khoảng các độ dài đều cho cùng số đọc đó, và độ rộng của các khoảng này khác nhau tới 100 lần.

Một số đọc không phải là độ dài. Nó là một con số mà dụng cụ đã chọn, vì một lí do, từ danh sách các con số mà nó có thể hiện. Chương này biến lí do đó thành một độ bất định chuẩn. Chương hỏi khoảng đằng sau một số đọc rộng bao nhiêu, các giá trị phân bố bên trong nó ra sao, và thông tin nào khác có thể thu hẹp hay dịch chuyển nó. Câu trả lời là một đánh giá loại B (@sec:msr-error-uncertainty): một độ bất định tìm từ những gì bạn biết về dụng cụ, không phải từ độ tản của các số đọc lặp lại.

Chương bắt đầu với độ phân giải của một màn hiển thị, rút ra độ bất định chuẩn của các giá trị trải đều trên một khoảng, và nêu các dạng khác mà người dùng GUM gặp. Chương đọc một giấy chứng nhận hiệu chuẩn và một thông số kĩ thuật. Rồi chương chuyển sang thời gian, đại lượng mà điện thoại đo từ các mẫu được đóng dấu thời gian bởi một đồng hồ thạch anh. Trong bài thực hành, bạn đo thời gian dao động của một điện thoại treo trên lò xo và tìm độ bất định loại B của chu kì.

## Mục tiêu

Sau chương này bạn có thể:

- tìm độ phân giải của một thang đo tương tự và của một màn hiển thị số, và nửa độ rộng của khoảng đằng sau một số đọc;
- rút ra độ bất định chuẩn $a/\sqrt{3}$ của phân bố chữ nhật, và nói khi nào nó áp dụng được;
- chọn một phân bố tam giác, hình chữ U hay chuẩn khi thông tin cho phép, và dùng số chia của nó;
- biến một giấy chứng nhận hiệu chuẩn hay một thông số kĩ thuật thành một số hiệu chính và một độ bất định chuẩn;
- gọi tên các nguồn của một đánh giá loại B, và nói một độ bất định loại B được biết tốt đến đâu;
- tìm độ bất định của thời điểm một đỉnh trong một tín hiệu được lấy mẫu;
- đo chu kì của một điện thoại trên lò xo, và viết bảng ngân sách loại B của chu kì.

## Bạn đã sẵn sàng chưa?

Chương này dùng Chương 1: độ bất định chuẩn, dạng kết quả 23,25(3) mm, và quy tắc cho độ bất định của một tổng hay một hiệu các đại lượng độc lập (@eq:msr-u-difference). Chương cũng dùng diện tích dưới một đồ thị và tích phân của một lũy thừa của $x$ (math3:N1, Chương 10 và 11). Hãy thử trả lời các câu hỏi.

::: check chk:ins-ready
1. Viết 23,25 mm với độ bất định chuẩn 0,03 mm ở dạng ngắn và với dấu $\pm$. (@sec:msr-measurement)
2. Hai độ dài có sai số độc lập, với $u(x_1) = 0{,}3$ mm và $u(x_2) = 0{,}4$ mm. Tìm độ bất định chuẩn của $x_2 - x_1$ và của $x_1 + x_2$. (@sec:msr-measurement)
3. Tìm $\int_{-a}^{a} x^2 \, dx$. (math3:N1, Chương 10 và 11)
4. Một hàm bằng $1/(2a)$ với $-a \le x \le a$ và bằng 0 ở ngoài. Hãy vẽ nó, và tìm diện tích dưới nó. (math3:N1, Chương 10 và 11)
5. Một đồng hồ chạy nhanh 1 s mỗi ngày. Đó là bao nhiêu phần triệu? (S23, phần trăm)
:::

## Dự đoán

::: figure fig:ins-predict {fig=f2-02-predict width=1}
Ba màn hiển thị. (a) Một thước có vạch chia mỗi milimét, với mép một vật nằm giữa các vạch 23 mm và 24 mm. (b) Một nhiệt kế số hiện 21,4 °C. (c) Một đồng hồ bấm giây hiện 9,87 s.
:::

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn về @fig:ins-predict. Với mỗi màn hiển thị, thay đổi nhỏ nhất của đại lượng làm thay đổi số đọc là bao nhiêu? Độ bất định chuẩn của mỗi số đọc là bước nhỏ nhất, một nửa bước, hay một giá trị khác? Đồng hồ bấm giây hiện đến phần trăm giây có đo thời gian một cuộc chạy đua đến phần trăm giây không? @sec:ins-resolution và @sec:ins-rectangular cho câu trả lời, và @exr:ins-predict-check yêu cầu bạn kiểm tra câu trả lời của mình.
