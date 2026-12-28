---
title: Ghi chú
source: content/F6-data-analysis-for-physicists/01-probability-for-data/notes.md
source_hash: "49dde43a"
translator: agent:m1ch08
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Thomas Bayes, một mục sư người Anh, đã tìm ra cách suy luận từ các lần đạt và trượt quan sát được ngược về một xác suất chưa biết. Ông không công bố nó. Sau khi Bayes mất, bạn ông là Richard Price gửi bài luận tới Hội Hoàng gia, và nó được in năm 1763 [@stigler1986]. Pierre-Simon Laplace tự mình tìm ra cùng quy tắc ấy năm 1774 và dùng nó rộng rãi hơn nhiều, cho số trẻ trai và trẻ gái sinh ra ở Paris và cho khối lượng các hành tinh. Cái mà ngày nay gọi là định lí Bayes gần với dạng của Laplace hơn.
:::

::: note {for=history}
Siméon Denis Poisson công bố giới hạn của phân bố nhị thức năm 1837, trong một cuốn sách về xác suất của các phán quyết của bồi thẩm đoàn [@stigler1986]. Suốt sáu mươi năm, nó ít được chú ý. Năm 1898, Ladislaus Bortkiewicz chỉ ra rằng nó khớp với các sự kiện hiếm được đếm trên nhiều đơn vị, như số lính Phổ chết vì bị ngựa đá. Các nhà vật lí gặp lại nó năm 1910, khi Rutherford và Geiger đếm các hạt alpha, như @sec:dis-rutherford kể lại.
:::

::: note {for=history}
Các bài báo về phát hiện năm 2012 [@chatrchyan2012; @aad2012] dùng các công cụ của chương này ở quy mô lớn hơn. Mỗi bài kết hợp nhiều kênh phân rã, như @eq:prb-poisson-sum gộp các số đếm. Mỗi bài mô hình hoá phông của mình và báo cáo xác suất đuôi bằng số độ lệch chuẩn Gauss. Giới vật lí đã thống nhất chỉ gọi một kết quả là phát hiện khi đạt năm độ lệch chuẩn, tức một đuôi cỡ $3 \times 10^{-7}$. Cả hai thí nghiệm đều đạt ngưỡng đó nhờ kết hợp các kênh, dù không kênh riêng lẻ nào đạt được.
:::

::: note {for=history}
GW150914 tới vào lúc 09:50:45 UTC ngày 14 tháng 9 năm 2015 [@abbott2016], vài ngày trước khi đợt quan sát đầu tiên của Advanced LIGO dự kiến bắt đầu. Sóng tới Livingston trước Hanford khoảng 7 ms. Một chương trình tìm các loạt tín hiệu ngắn đã đánh dấu nó trong vòng ba phút. Sau đó các nhóm mất năm tháng để kiểm tra, và phần lớn công việc ấy là nghiên cứu nhiễu và các nhiễu đột biến mà @sec:prb-gaussian đã bắt đầu.
:::

## Đi tiếp về đâu

Chương 2 thay phông phẳng bằng một hình dạng khớp với toàn bộ phổ, thông qua hàm hợp lí. Chương 4 dùng mức độ tin tưởng một cách triệt để và trả lời câu hỏi mà xác suất đuôi không trả lời: với dữ liệu đã có, khả năng có tín hiệu là bao nhiêu. Chương 7 biến xác suất đuôi thành một phép kiểm định với một mức đã nêu trước. Chương 8 đưa độ bất định của $b$ vào kết quả, thay vì đặt nó bên cạnh kết quả như @fig:prb-tail-vs-b. Chương 9 tính cái giá của việc nhìn vào nhiều khoảng và chọn cửa sổ sau khi đã nhìn. Chương 11 xây dựng bộ lọc phối hợp tìm ra GW150914 trong nhiễu của @fig:prb-ligo-noise. Chương 12 gỡ bỏ sự nhoè do độ phân giải của máy dò, tức bước đi từ vạch tự nhiên tới vạch đo được trong @fig:prb-z-peak.

Các quy tắc xác suất, các phân bố nhị thức và Poisson và định lí Bayes được trình bày như toán học trong math3:P1. Ước lượng một tỉ lệ và các khoảng của nó nằm trong math3:P2. Định lí giới hạn trung tâm và mật độ của một hàm của biến ngẫu nhiên nằm trong math3:P1.

## Các sách khác

Sivia và Skilling [@sivia2006] dạy xác suất như một mức độ tin tưởng, từ các quy tắc của chương này đến việc phân tích dữ liệu, trong một cuốn sách ngắn và dễ đọc. Gregory [@gregory2005] trình bày cùng nội dung dài hơn, cho các nhà vật lí và thiên văn. Cowan [@cowan1998] là giáo trình thống kê chuẩn cho các nhà vật lí hạt; Chương 2 của ông bàn về các phân bố nhị thức và Poisson. Behnke và các đồng tác giả [@behnke2013] giải thích hiệu suất, phép gắn thẻ và thăm dò, và các phương pháp tìm kiếm phát hiện như cách chúng được dùng ở các máy va chạm. Các bài tổng quan về thống kê của Particle Data Group [@navas2024] tóm tắt các phương pháp trong vài trang cô đọng, được cập nhật hai năm một lần.
