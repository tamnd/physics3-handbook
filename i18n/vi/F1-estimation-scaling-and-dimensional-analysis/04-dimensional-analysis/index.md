---
title: Phân tích thứ nguyên
source: content/F1-estimation-scaling-and-dimensional-analysis/04-dimensional-analysis/index.md
source_hash: "992c27c2"
translator: agent:f1
reviewed_by: ""
---

::: figure fig:dan-opening {fig=f1-04-opening width=1}
Bốn con lắc: hai độ dài của sợi chỉ, mỗi độ dài có một quả nặng nhẹ và một quả nặng khối lượng lớn. Hai con lắc ngắn có cùng một chu kì, và hai con lắc dài có cùng một chu kì, dài gấp đôi. Hãy tìm xem thay đổi nào làm chu kì khác đi.
:::

Treo một đai ốc vào một sợi chỉ và để nó dao động. Nó đi tới đi lui theo một nhịp đều, đó là chu kì $T$. Điều gì quyết định chu kì? Độ dài $L$ của sợi chỉ có thể có ảnh hưởng, và cả khối lượng $m$ của đai ốc và sức kéo của trọng lực, $g$. Câu trả lời đầy đủ cần phương trình chuyển động của con lắc. Nhưng một phần lớn của câu trả lời không cần phương trình nào cả. Chu kì là một thời gian, và cách duy nhất để tạo ra một thời gian từ $L$, $m$ và $g$ là $\sqrt{L/g}$. Vậy $T$ là một số thuần túy nhân với $\sqrt{L/g}$, và khối lượng không có vai trò gì trong đó.

Chương này biến lập luận đó thành một phương pháp. Bạn liệt kê các đại lượng mà một kết quả có thể phụ thuộc vào. Bạn viết kết quả thành một tích các lũy thừa của chúng. Sau đó quy tắc đồng nhất thứ nguyên của Chương 3 cho một phương trình tuyến tính cho mỗi thứ nguyên cơ bản, và các phương trình cho các số mũ. Phương pháp tìm ra dạng của một định luật. Nó cho biết chu kì của con lắc tăng theo độ dài ra sao, và năm của hành tinh tăng theo khoảng cách đến Mặt Trời ra sao. Nó cũng cho biết tốc độ của sóng nước tăng theo bước sóng ra sao. Nó không tìm ra số thuần túy đứng trước, và @sec:dan-limits nói nó còn không tìm ra được điều gì nữa.

Chương 3 cho các thứ nguyên và quy tắc đồng nhất thứ nguyên, và chương này dùng cả hai trên mỗi trang. Chương 5 biến phương pháp thành định lí pi. Math 3.0 cho các hệ phương trình tuyến tính ở math3:A1, Chương 2, và các hàm lũy thừa ở math3:N1.

## Mục tiêu

Sau chương này, bạn có thể:

- liệt kê các biến của một bài toán, viết định luật thành một tích các lũy thừa của chúng, và tìm các số mũ từ các thứ nguyên (phương pháp Rayleigh);
- tìm dạng của chu kì con lắc, tốc độ âm trong chất khí, chu kì quỹ đạo, và tốc độ của sóng trên mặt nước và trên sợi dây;
- nói điều mà phân tích thứ nguyên không cho được: hằng số không thứ nguyên, một hàm của một biến không thứ nguyên, và ảnh hưởng của một biến mà bạn bỏ ra ngoài;
- đo chu kì của một con lắc ở năm độ dài, tìm số mũ từ một phép khớp log-log, và so sánh nó với giá trị 1/2 mà phân tích thứ nguyên cho.

## Bạn đã sẵn sàng chưa?

Chương này dùng các thứ nguyên và hai phương trình tuyến tính hai ẩn. Hãy thử các câu hỏi. Nếu một câu trả lời sai, hãy đọc lại @sec:dim-dimensions, và phần về hệ phương trình tuyến tính trong math3:A1.

::: check chk:dan-ready
1. Viết thứ nguyên của một lực và của một áp suất thành tích các lũy thừa của $\mathsf{L}$, $\mathsf{M}$ và $\mathsf{T}$.
2. Giải $x + y = 1$ và $x - 2y = 0$.
3. Trên các trục log-log, một đường thẳng đi lên 3 khi nó đi ngang 2. Viết luật lũy thừa mà nó biểu diễn.
:::

## Dự đoán

Hai con lắc có sợi chỉ cùng độ dài. Một con lắc có quả nặng 50 g và con lắc kia có quả nặng 200 g. Bạn thả chúng cùng lúc từ cùng một góc nhỏ. Con lắc nào dao động nhanh hơn, hay chúng giữ cùng nhịp? Hãy viết dự đoán của bạn. @sec:dan-pendulum cho câu trả lời.
