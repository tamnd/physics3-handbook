---
title: Định lí pi Buckingham
source: content/F1-estimation-scaling-and-dimensional-analysis/05-pi-theorem/index.md
source_hash: "dd3a141c"
translator: agent:f1
reviewed_by: ""
---

::: figure fig:bpi-opening {fig=f1-05-opening width=1}
Bốn khung hình của quả cầu lửa trong vụ nổ nguyên tử đầu tiên, vụ thử Trinity năm 1945, vẽ theo cùng một tỉ lệ từ các bán kính và thời điểm mà G. I. Taylor đo trên các bức ảnh của nó. Hãy tìm xem bán kính tăng bao nhiêu lần trong khi thời gian tăng 250 lần.
:::

Tháng Bảy năm 1945, quả bom nguyên tử đầu tiên phát nổ trên sa mạc New Mexico, trong vụ thử Trinity. Năng lượng của nó được giữ bí mật. Sau chiến tranh, các bức ảnh của quả cầu lửa được công bố, mỗi bức có một thang độ dài và thời điểm sau vụ nổ. G. I. Taylor đo bán kính của quả cầu lửa trên các bức ảnh đó [@taylor1950b]. Từ bán kính, thời gian và khối lượng riêng của không khí, cùng với một trang phân tích thứ nguyên, ông tìm ra năng lượng. Ông đã làm điều đó như thế nào?

Chương 4 viết một định luật thành một tích các lũy thừa và tìm các số mũ từ các thứ nguyên. Cách đó dùng được khi danh sách có số đại lượng bằng số đại lượng mà các phương trình xác định được. Phần lớn các danh sách có nhiều đại lượng hơn. Lực cản lên một quả bóng phụ thuộc vào kích thước, tốc độ của nó, khối lượng riêng của không khí và độ nhớt của không khí: tất cả là năm đại lượng. Khi đó phương pháp của Chương 4 để lại một hàm tự do, và chương này cho quy tắc về hàm đó. Bạn gộp các đại lượng thành những tích không có thứ nguyên. Định luật là một hệ thức giữa các tích này, và định lí pi đếm chúng. Bài toán của Taylor có một tích như vậy chứa năng lượng, và tích đó cho năng lượng.

Chương này dùng quy tắc đồng nhất thứ nguyên của Chương 3 và phương pháp Rayleigh của Chương 4. Chương 6 dùng các nhóm để làm mô hình, và Chương 10 tìm lời giải đầy đủ của sóng nổ. Math 3.0 cho hạng của một ma trận, không gian không và định lí hạng và số chiều hạt nhân ở math3:A1, Chương 4 đến 6, và lôgarit của một tích các lũy thừa ở math3:N1.

## Mục tiêu

Sau chương này, bạn có thể:

- lập các nhóm không thứ nguyên của một bài toán, và viết mọi định luật của bài toán thành một hệ thức giữa chúng;
- viết ma trận thứ nguyên của một bài toán, tìm hạng của nó, và đếm các nhóm bằng định lí pi, $k = n - r$;
- phát biểu định lí pi cùng các điều kiện của nó, và nói vì sao các nhóm của một bài toán không duy nhất;
- ước lượng năng lượng của vụ thử Trinity từ các bán kính và thời điểm của Taylor, và so sánh nó với các giá trị đương lượng nổ đã công bố;
- đo thời gian chảy hết của một chai qua các lỗ có bốn cỡ, và tìm số mũ của đường kính lỗ.

## Bạn đã sẵn sàng chưa?

Chương này dùng các thứ nguyên, các phương trình tuyến tính và hạng của một ma trận nhỏ. Hãy thử các câu hỏi. Nếu một câu trả lời sai, hãy đọc lại @sec:dan-rayleigh, và phần về hạng của ma trận trong math3:A1.

::: check chk:bpi-ready
1. Viết thứ nguyên của độ nhớt $\eta$ từ $F = \eta A v/y$, trong đó $F$ là một lực, $A$ là một diện tích, $v$ là một tốc độ và $y$ là một độ dài.
2. Tìm hạng của ma trận có các hàng $(1, 2, 3)$ và $(2, 4, 6)$.
3. Viết $\log(a^{2} b^{-3})$ thành một tổng các lôgarit.
:::

## Dự đoán

Trên các khung hình của Taylor, mặt đầu sóng của quả cầu lửa ở cách tâm 25 m tại thời điểm 0,38 ms. Đến thời điểm nào thì nó ở cách tâm 50 m: 0,76 ms, 1,5 ms, 2 ms hay 3 ms? Hãy viết dự đoán của bạn. @sec:bpi-trinity cho câu trả lời.
