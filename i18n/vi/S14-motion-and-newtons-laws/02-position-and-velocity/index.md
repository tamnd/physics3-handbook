---
title: Vận tốc
source: content/S14-motion-and-newtons-laws/02-position-and-velocity/index.md
source_hash: "7829ba0d"
translator: agent
reviewed_by: ""
---

::: figure fig:vel-opening {fig=s14-02-opening width=1}
Hai chiếc ô tô trên một con đường thẳng chạy từ nam lên bắc, nhìn từ bên cạnh (không theo tỉ lệ). Cả hai xe chạy với \qty{50}{km/h}, nhưng theo hai chiều ngược nhau. Các mũi tên rỗng cho thấy vận tốc của chúng. Trục $x$ hướng về phía bắc, nên một vận tốc là dương và vận tốc kia là âm.
:::

Hai chiếc ô tô đi ngang qua nhau trên một con đường thẳng, @fig:vel-opening. Đồng hồ tốc độ của mỗi xe chỉ \qty{50}{km/h}. Trong một giờ mỗi xe đi được \qty{50}{km}, nhưng một xe dừng ở \qty{50}{km} về phía bắc và xe kia ở \qty{50}{km} về phía nam. Sau giờ đó hai xe cách nhau \qty{100}{km}. Con số trên đồng hồ tốc độ không cho bạn biết một chiếc xe sẽ ở đâu, vì bạn còn cần cả chiều của nó.

Câu hỏi của chương này là: một chiếc xe chạy \qty{50}{km/h} về phía bắc có giống một chiếc chạy về phía nam không? Để trả lời, bạn cần một vị trí có dấu, sự thay đổi của vị trí, và tốc độ của sự thay đổi đó, tức là vận tốc. Trên một đường thẳng, chiều của một chuyển động là một dấu, cộng hoặc trừ. Bài thực hành ở cuối chương đo vận tốc của một chiếc ô tô đồ chơi từ một đoạn video.

::: note {for=teachers}
Mục tiêu: vận tốc là độ dốc của một đồ thị vị trí theo thời gian, và nó có dấu. Những ý mà học sinh mang tới: nhiều em đọc một đồ thị như một bức tranh của đường đi [@mcdermott1987], và nhiều em đọc độ cao của đồ thị như độ dốc của nó [@beichner1994]. Cách giúp: cho học sinh đi bộ theo một đồ thị trước một cảm biến chuyển động hoặc một điện thoại có phyphox trước khi các em vẽ đồ thị [@thornton1998]. Sau đó cho xem một đồ thị có một phần cao và nằm ngang và một phần thấp và dốc, rồi hỏi "ở đâu nó nhanh nhất?". Hãy dùng ô Dự đoán dưới đây như một thí nghiệm biểu diễn: mỗi học sinh viết một dự đoán, thảo luận với bạn bên cạnh, rồi xem bước đi.
:::

## Mục tiêu

Sau chương này bạn có thể:

- cho vị trí của một vật trên một đường thẳng tính từ một gốc, có dấu, và vẽ một đồ thị vị trí theo thời gian;
- phân biệt độ dịch chuyển với quãng đường đi được, và vận tốc với tốc độ;
- tính một vận tốc trung bình và một tốc độ trung bình, và đọc vận tốc trung bình như độ dốc của một dây cung;
- đọc vận tốc tức thời như độ dốc của tiếp tuyến với một đồ thị vị trí theo thời gian, và phác đồ thị của một câu chuyện;
- cộng và trừ các vận tốc trên một đường thẳng, như cho một người đi bộ trên một đoàn tàu.

## Bạn đã sẵn sàng chưa?

Chương này dùng số âm, độ dốc của một đường thẳng và việc đổi đơn vị. Hãy thử các câu hỏi. Nếu một câu trả lời sai, hãy đọc lại chỗ được nêu sau câu hỏi.

::: check chk:vel-ready
1. Tìm $3 - 7$, $-2 - 5$ và $4 - (-3)$. (math3:S10)
2. Một đường thẳng đi qua các điểm (1; 6) và (4; 0). Tìm độ dốc của nó. Độ dốc dương hay âm? (math3:S14, Chương 2)
3. Một ô tô đi \qty{150}{km} trong \qty{2.0}{h}. Tìm tốc độ của nó theo km/h. (math3:S9, Chương 4)
4. Đổi \qty{72}{km/h} ra m/s. (@sec:msr-units)
:::

## Dự đoán

Một học sinh đứng ở một bức tường và đi ra xa tường với bước đều. Sau một lúc dừng ngắn, học sinh đi trở về tường với cùng bước đó. Vị trí $x$ của học sinh được đo từ bức tường. Đồ thị nào trong bốn đồ thị của @fig:vel-predict-graphs cho thấy bước đi này? Hãy viết ra câu trả lời của bạn và một lí do trước khi đọc tiếp. @sec:vel-instantaneous cho câu trả lời.

::: figure fig:vel-predict-graphs {fig=s14-02-predict-graphs width=1}
Bốn đồ thị của vị trí $x$ theo thời gian $t$, không có số. Chỉ một trong số chúng cho thấy một bước đi ra xa bức tường, một lần dừng, và một bước đi trở về tường.
:::
