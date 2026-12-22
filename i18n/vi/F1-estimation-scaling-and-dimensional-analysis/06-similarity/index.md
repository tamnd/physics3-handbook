---
title: Đồng dạng và mô hình
source: content/F1-estimation-scaling-and-dimensional-analysis/06-similarity/index.md
source_hash: "a9f3aee6"
translator: agent:f1
reviewed_by: ""
---

::: figure fig:smy-opening {fig=f1-06-opening width=1}
Một tàu container và mô hình của nó trong một bể kéo, vẽ với cùng chiều dài. Mô hình chạy ở tốc độ làm cho các con sóng dọc thân của nó có cùng hình dạng với các con sóng dọc thân tàu. Hai hàng không vẽ theo cùng một tỉ lệ.
:::

Trước khi một xưởng đóng tàu đóng một tàu container dài 300 m, nó thử một mô hình của thân tàu trong một bể kéo. Một xe kéo chạy trên đường ray kéo mô hình qua nước đứng yên và đo lực tác dụng lên nó. Mô hình dài 6,0 m, ngắn hơn con tàu 50 lần, và con tàu sẽ chạy với tốc độ 12 m/s. Mô hình phải chạy nhanh bao nhiêu? Lực tác dụng lên mô hình cho công suất của con tàu như thế nào? Và vì sao câu trả lời không bao giờ chính xác?

Chương 5 cho thấy một định luật vật lí là một hệ thức giữa các nhóm không thứ nguyên. Chương này dùng điều đó để làm mô hình. Một mô hình và vật có kích thước thật có cùng cách chuyển động khi tất cả các nhóm của chúng có cùng giá trị. Với một con tàu, các nhóm là số Reynolds, so sánh quán tính với độ nhớt, và số Froude, so sánh quán tính với trọng lực. Một mô hình nhỏ trong nước không thể khớp cả hai cùng lúc. Từ những năm 1870, các bể kéo dùng phương pháp của William Froude, chia lực cản thành hai phần, mỗi phần cho một nhóm.

Các nhóm đó cũng áp dụng cho các sinh vật. Một vi khuẩn và một người bơi chuyển động trong cùng một loại nước, nhưng số Reynolds của chúng khác nhau hơn $10^{10}$ lần. Con người chuyển từ đi bộ sang chạy tại khoảng một giá trị của số Froude, trên Trái Đất và trong các phép thử với trọng lực yếu hơn một chút. Trên Mặt Trăng quy tắc này sai, và chỗ sai cho thấy một đại lượng mà danh sách đã bỏ sót. Một thuyền có tám người chèo nhanh hơn một thuyền có một người chèo, và một mô hình chỉ cần một dòng đại số cho tỉ số đó.

Chương này dùng định lí pi của Chương 5 và tốc độ của sóng trên mặt nước của Chương 4. Tập M5 Cơ học chất lưu cho các phương trình của những dòng chảy mà các mô hình sao chép. Math 3.0 cho các hàm lũy thừa và đồ thị của chúng trên các trục logarit ở math3:N1.

## Mục tiêu

Sau chương này, bạn có thể:

- phát biểu ba kiểu đồng dạng, và định luật đồng dạng cùng các điều kiện của nó;
- tìm số Reynolds và số Froude của một dòng chảy, và nói lực nào thắng;
- tìm tốc độ của một mô hình để có cùng số Froude hoặc cùng số Reynolds, và nói vì sao một mô hình trong nước không thể có cả hai;
- chuyển lực cản của một mô hình tàu sang kích thước thật bằng phương pháp của Froude;
- dự đoán tốc độ của một thuyền chèo tăng theo số người chèo như thế nào, và kiểm tra dự đoán bằng các thời gian tốt nhất thế giới;
- đo tốc độ giới hạn của các cốc giấy lồng vào nhau, và tìm xem nó tăng theo số cốc như thế nào.

## Bạn đã sẵn sàng chưa?

Chương này dùng các nhóm của Chương 5 và các lũy thừa với số mũ phân số. Hãy thử các câu hỏi. Nếu một câu trả lời sai, hãy đọc lại @sec:bpi-choosing, và phần về lũy thừa trong math3:N1.

::: check chk:smy-ready
1. Viết thứ nguyên của $\eta/\rho$, độ nhớt của một chất lưu chia cho khối lượng riêng của nó.
2. Chứng tỏ rằng $v^{2}/(gL)$ là một nhóm không thứ nguyên, trong đó $v$ là một tốc độ, $g$ là một gia tốc và $L$ là một độ dài.
3. Tìm $50^{1/2}$, $50^{3/2}$ và $8^{1/9}$.
:::

## Dự đoán

Một mô hình của con tàu ngắn hơn con tàu 50 lần. Nó phải chạy nhanh hơn con tàu, cùng tốc độ, hay chậm hơn? Gấp bao nhiêu lần? Hãy viết dự đoán của bạn. @sec:smy-model-tests cho câu trả lời.
