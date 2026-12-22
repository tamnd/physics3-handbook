---
title: Các bậc độ lớn trong tự nhiên
source: content/F1-estimation-scaling-and-dimensional-analysis/02-orders-of-magnitude/index.md
source_hash: "736382c9"
translator: agent:f1
reviewed_by: ""
---

::: figure fig:oom-opening {fig=f1-02-opening width=1 interactive=oom-zoom}
Thang độ dài trên một trục logarit, từ proton đến vũ trụ quan sát được. Mỗi bước của trục là một thừa số mười. Một người ở gần giữa, vào khoảng \qty{1}{m}. Các kích thước được làm tròn đến lũy thừa của mười gần nhất, và các hình vẽ không theo tỉ lệ.
:::

Một proton có bề ngang khoảng $10^{-15}$ m. Phần vũ trụ mà ta nhìn thấy có bề ngang khoảng $10^{27}$ m. Giữa hai giá trị đó là 42 thừa số mười, và mọi thứ bạn biết đều nằm trong khoảng ấy: nguyên tử, tế bào, con người, hành tinh, ngôi sao và thiên hà. Một cây thước có các bước bằng nhau không thể cho thấy tất cả chúng. Nếu một proton dài 1 mm trên cây thước đó, cây thước sẽ dài $10^{39}$ m. Vì vậy vật lí dùng một cây thước loại khác, trên đó mỗi bước là một thừa số mười. Trên thước này, proton và vũ trụ nằm vừa trên một trang, như ở @fig:oom-opening.

Cây thước của các lũy thừa của mười là chỗ tự nhiên cho các ước lượng của Chương 1. Một ước lượng đúng trong phạm vi một thừa số vài lần, nên câu hỏi đầu tiên của nó là lũy thừa của mười, không phải các chữ số. Khối lượng không khí trong một phòng là 2 kg, 200 kg hay 20 tấn? Mỗi đáp số là một nấc khác nhau của một cái thang. Chương này dựng các thang của độ dài, thời gian, khối lượng và năng lượng. Chương cũng chỉ cách đọc và vẽ các thang logarit mang chúng.

Một số nấc của các thang không phải do ngẫu nhiên. Kích thước của một nguyên tử suy ra từ ba hằng số: khối lượng của electron, điện tích của nó và hằng số Planck. Các hằng số của hấp dẫn, của ánh sáng và của vật lí lượng tử cùng nhau cho một độ dài, một thời gian và một khối lượng. Chúng đánh dấu nơi các lí thuyết của ta dừng lại. Bạn gặp cả hai điều này trong chương, và phương pháp đằng sau chúng có ở Chương 4. Trong bài thực hành, bạn đo kích thước của Mặt Trời bằng một lỗ kim trên một mảnh giấy nhôm và một cây thước.

Math 3.0 cho các quy tắc của lũy thừa và logarit ở math3:N1, Chương 16. Chương này dùng chúng cho những con số của tự nhiên.

## Mục tiêu

Sau chương này, bạn có thể:

- viết một đại lượng bằng lũy thừa của mười, tìm bậc độ lớn của nó, và dùng các tiền tố SI từ quectô đến quetta;
- đọc và vẽ một thang logarit và một đồ thị log-log, và nhận ra một luật lũy thừa là một đường thẳng trên đó;
- đặt một độ dài, một thời gian, một khối lượng và một năng lượng lên thang của tự nhiên, từ cỡ Planck đến vũ trụ;
- dựng một độ dài, một thời gian và một khối lượng từ các hằng số $G$, $c$ và $\hbar$, và bán kính Bohr từ $\hbar$, $m_\mathrm{e}$ và $e$;
- đo đường kính của Mặt Trời bằng một lỗ kim và một cây thước, và bề dày của một tờ giấy từ một chồng giấy.

## Bạn đã sẵn sàng chưa?

Chương này dùng các lũy thừa của mười và các quy tắc của logarit. Hãy thử làm các câu hỏi. Nếu một câu trả lời sai, hãy đọc lại @sec:fer-bounds, và phần về logarit của math3:N1.

::: check chk:oom-ready
1. Viết $4 \times 10^{3} \times 5 \times 10^{-7}$ dưới dạng một số nhân một lũy thừa của mười.
2. $\log_{10} 1000$ bằng bao nhiêu? $\log_{10} 0.01$ bằng bao nhiêu?
3. Dùng $\log_{10} 2 = 0.301$ để tìm $\log_{10} 20$ và $\log_{10} 5$.
:::

## Dự đoán

::: figure fig:oom-predict {fig=f1-02-predict width=0.8}
Một trục logarit của độ dài từ $10^{-15}$ m đến $10^{27}$ m, với proton ở đầu bên trái và vũ trụ quan sát được ở đầu bên phải. Hãy đánh dấu một người, một nguyên tử, Trái Đất và khoảng cách đến Mặt Trời.
:::

Trước khi đọc tiếp, hãy đánh dấu bốn thứ trên @fig:oom-predict: một người, một nguyên tử, Trái Đất và khoảng cách từ Trái Đất đến Mặt Trời. Xét theo thừa số, một người gần với kích thước của một nguyên tử hơn hay gần với kích thước của vũ trụ hơn? Thừa số nào lớn hơn: Trái Đất so với một người, hay một người so với một nguyên tử? @sec:oom-ladders cho các câu trả lời.
