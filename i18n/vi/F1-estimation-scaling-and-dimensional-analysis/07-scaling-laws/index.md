---
title: Các định luật tỉ lệ
source: content/F1-estimation-scaling-and-dimensional-analysis/07-scaling-laws/index.md
source_hash: "7b4970fa"
translator: agent:f1
reviewed_by: ""
---

::: figure fig:scl-opening {fig=f1-07-opening width=1}
Một người nhỏ, một người và một người khổng lồ có cùng một hình dạng, vẽ với cùng chiều cao trên trang. Dưới mỗi người là mặt cắt của xương đùi cho cùng một ứng suất trong xương. Chiều cao thật nằm dưới các hình.
:::

Một con kiến có thể mang một vật nặng gấp nhiều lần trọng lượng của nó, và một con bọ cánh cứng có thể rơi từ một cái bàn mà không bị hại. Một con ngựa rơi từ một độ cao tương xứng với kích thước của nó thì gãy chân. Các câu chuyện kể về những người khổng lồ cao bằng một ngôi nhà, có hình dạng của một người. Một người khổng lồ như vậy có thể đứng được không? Vì sao chuột nhắt và chuột chù ăn nhiều như vậy so với kích thước của chúng, và vì sao một củ khoai tây lớn cần lâu như vậy để chín?

Chương 6 giữ hình dạng của một vật và thay đổi kích thước của nó, và tìm những nhóm nào phải giữ nguyên để mô hình chuyển động giống vật. Chương này hỏi câu hỏi ngược lại. Khi một vật giữ hình dạng và vật liệu của nó, nhưng kích thước của nó thay đổi, những tính chất nào của nó thay đổi, và theo lũy thừa nào của kích thước? Các câu trả lời là các định luật tỉ lệ. Diện tích tăng theo bình phương của kích thước, còn thể tích và trọng lượng tăng theo lập phương. Nhiều định luật khác suy ra từ hai lũy thừa này, cho độ bền của một cái chân, thời gian để nguội, độ cao của một cú nhảy và cao độ của một nốt nhạc. Mỗi định luật có các điều kiện, và chương này nói mỗi định luật dừng ở đâu.

Bạn kiểm tra hai định luật bằng các con số. Các kỉ lục thế giới của môn cử tạ kiểm tra định luật về độ bền, và một cây thước dao động ở mép bàn kiểm tra định luật về tần số của một thanh.

Chương này dùng các thứ nguyên của Chương 3 và các lũy thừa với số mũ phân số của Chương 5. Nó dùng độ dốc của một đường thẳng trên các trục logarit của Chương 2, và phép khớp đường thẳng đó bằng bình phương tối thiểu từ bài thí nghiệm của Chương 4. Math 3.0 cho các hàm lũy thừa và đồ thị của chúng trên các trục logarit ở math3:N1.

## Mục tiêu

Sau chương này, bạn có thể:

- phát biểu định luật bình phương-lập phương cùng các điều kiện của nó, và tìm một số mũ tỉ lệ từ hai kích thước hoặc từ một phép khớp;
- tìm ứng suất trong một cái chân tăng theo kích thước như thế nào, và nói vì sao các động vật lớn và các tháp cao có giới hạn;
- kiểm tra định luật về độ bền bằng các kỉ lục thế giới của môn cử tạ;
- tìm sự mất nhiệt và thời gian để nguội thay đổi theo kích thước như thế nào, và nói định luật nào áp dụng;
- nói vì sao các động vật có kích thước rất khác nhau nhảy cao gần bằng nhau, và quy tắc đó sai ở đâu;
- tìm tần số của một sợi dây và của một thanh thay đổi theo kích thước của chúng như thế nào, và đo định luật của một thanh bằng một cây thước và một điện thoại.

## Bạn đã sẵn sàng chưa?

Chương này dùng các lũy thừa với số mũ phân số và các phép khớp trên các trục logarit. Hãy thử các câu hỏi. Nếu một câu trả lời sai, hãy đọc lại @sec:oom-log-scales, và phần về lũy thừa trong math3:N1.

::: check chk:scl-ready
1. Tìm $10^{3/2}$, $8^{2/3}$ và $1000^{-1/3}$.
2. $y = 3x^{2}$. Khi $x$ tăng 5 lần thì $y$ tăng bao nhiêu lần?
3. Hai điểm của một định luật lũy thừa là $(x, y) = (2, 12)$ và $(8, 96)$. Tìm số mũ.
:::

## Dự đoán

Một người khổng lồ có hình dạng của một người và cao hơn 10 lần. Người khổng lồ đứng trên một chân. Ứng suất trong xương đùi bằng ứng suất ở một người, lớn hơn 10 lần, lớn hơn 100 lần hay lớn hơn 1000 lần? Hãy viết dự đoán của bạn. @sec:scl-strength cho câu trả lời.
