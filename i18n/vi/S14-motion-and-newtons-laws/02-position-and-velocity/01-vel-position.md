---
title: Vị trí trên một đường thẳng
source: content/S14-motion-and-newtons-laws/02-position-and-velocity/01-vel-position.md
source_hash: "66a1083a"
translator: agent
reviewed_by: ""
---

Một ô tô trên một con đường thẳng, một thang máy trong giếng thang và một người chạy trên đoạn thẳng của đường chạy đều chuyển động dọc theo một đường thẳng. Chương này nghiên cứu loại chuyển động đó. Để mô tả nó, trước hết bạn cần một cách để nói vật ở đâu.

## Gốc và chiều dương

Hãy chọn một điểm của đường thẳng và gọi nó là *gốc*. Sau đó chọn một chiều dọc theo đường thẳng và gọi nó là chiều dương; chiều kia là chiều âm. **Vị trí** $x$ của một vật là khoảng cách của nó tới gốc, với dấu cộng nếu vật ở phía dương và dấu trừ nếu vật ở phía âm. Đơn vị của vị trí là mét. @fig:vel-number-line cho thấy một đường thẳng có gốc và chiều dương.

::: figure fig:vel-number-line {fig=s14-02-number-line width=0.9}
Một đường thẳng với gốc và chiều dương của nó, hướng sang phải. Ba người đứng trên đường thẳng tại A, B và C. A và C cách gốc \qty{3}{m}, ở hai phía đối nhau.
:::

Trong @fig:vel-number-line người ở A có $x = \qty{-3}{m}$, người ở B có $x = +\qty{1}{m}$, và người ở C có $x = +\qty{3}{m}$. A và C cách gốc cùng một khoảng, nhưng vị trí của họ không giống nhau. Dấu cho bạn biết phía. Một vị trí không có dấu, như \qty{3}{m}, có nghĩa là một vị trí dương.

## Hệ quy chiếu

Các con số phụ thuộc vào lựa chọn của bạn. Nếu bạn đặt gốc ở C, thì C ở $x = 0$, B ở \qty{-2}{m} và A ở \qty{-6}{m}. Nếu bạn chọn chiều dương sang trái, mọi dấu đều đổi. Mỗi lựa chọn đều đúng, nhưng bạn phải nêu nó ra, và phải giữ nó cho cả bài toán.

Để đo một chuyển động bạn còn cần một đồng hồ, và thời điểm mà đồng hồ chỉ số không. Gốc, chiều dương và đơn vị độ dài, cùng với đồng hồ và mốc không của nó, tạo thành một **hệ quy chiếu**. Mọi vị trí và mọi thời gian trong sách này đều được cho trong một hệ quy chiếu. Nếu một bài toán không nêu hệ quy chiếu, hãy tự chọn, vẽ nó ra và viết nó xuống.

Một hệ quy chiếu cũng có thể chuyển động, như một hệ gắn với một đoàn tàu. @sec:vel-relative so sánh cùng một chuyển động trong hai hệ trên một đường thẳng. Cho đến đó, mọi hệ đều đứng yên trên mặt đất.

## Một bảng và một đồ thị

Một học sinh đi dọc một hành lang với bước đều. Một người bạn đặt gốc ở cửa ra vào, chọn chiều dương hướng về phía cửa sổ, và bấm một đồng hồ bấm giờ. Cứ mỗi \qty{2}{s} người bạn đánh dấu vị trí của học sinh trên sàn bằng băng dính (số đọc giả định cho ví dụ này).

| $t$ (s) | 0 | 2 | 4 | 6 | 8 |
| --- | --- | --- | --- | --- | --- |
| $x$ (m) | $-3{,}0$ | $-1{,}4$ | $0{,}2$ | $1{,}8$ | $3{,}4$ |

Hai vị trí đầu là âm, vì học sinh bắt đầu ở phía bên kia cửa ra vào so với cửa sổ. Bây giờ hãy vẽ bảng lên đồ thị. Đặt thời gian $t$ trên trục nằm ngang và vị trí $x$ trên trục thẳng đứng, mỗi trục có đơn vị của nó, như trong @sec:msr-graphs. Kết quả là **đồ thị vị trí - thời gian** của chuyển động, @fig:vel-table-graph.

::: figure fig:vel-table-graph {fig=s14-02-table-graph width=1}
Bảng các vị trí của học sinh trong hành lang và đồ thị vị trí - thời gian của nó (số đọc giả định). Gốc ở cửa ra vào, nên các vị trí trước cửa là âm. Trục thời gian được vẽ ở $x = 0$, và năm điểm nằm trên một đường thẳng.
:::

Một đồ thị vị trí - thời gian không phải là một bức tranh của đường đi. Học sinh đi dọc một đường thẳng trên sàn, nhưng đồ thị được vẽ trong mặt phẳng của $t$ và $x$. Độ cao của đồ thị tại một thời điểm là vị trí tại thời điểm đó. Một điểm nằm dưới trục thời gian là một vị trí ở phía âm của gốc.

::: example ex:vel-read-graph (Đọc đồ thị)
Hãy dùng @fig:vel-table-graph. Học sinh ở đâu tại $t = \qty{5.0}{s}$, và khi nào học sinh đi qua cửa ra vào?

Các điểm nằm trên một đường thẳng, nên trong mỗi giây vị trí thay đổi một lượng như nhau. Từ \qty{4}{s} đến \qty{6}{s} vị trí đổi từ \qty{0.2}{m} thành \qty{1.8}{m}, tức là \qty{1.6}{m} trong \qty{2}{s}, hay \qty{0.8}{m} mỗi giây. Tại \qty{5.0}{s}, một giây sau \qty{4}{s}, học sinh ở
$$ x = \qty{0.2}{m} + \qty{0.8}{m} = \qty{1.0}{m}. $$

Học sinh đi qua cửa ra vào khi $x = 0$. Tại \qty{2}{s} học sinh ở \qty{-1.4}{m}, nên còn \qty{1.4}{m} nữa tới cửa. Với \qty{0.8}{m} mỗi giây, việc này mất
$$ \frac{\qty{1.4}{m}}{\qty{0.8}{m/s}} = \qty{1.75}{s}, $$
nên học sinh đi qua cửa lúc $\qty{2}{s} + \qty{1.75}{s} = \qty{3.75}{s}$, khoảng \qty{3.8}{s}.

Kiểm tra: đồ thị cắt trục thời gian giữa \qty{2}{s} và \qty{4}{s}, gần \qty{4}{s} hơn, vì \qty{0.2}{m} gần số không hơn \qty{-1.4}{m}.
:::

::: check chk:vel-position
1. Một hệ quy chiếu có gốc ở một cái cây và chiều dương hướng về phía đông. Một con mèo ngồi cách cây \qty{5}{m} về phía tây. Vị trí của nó là gì?
2. Trong hệ quy chiếu của @fig:vel-table-graph, học sinh ở đâu tại $t = 0$? Học sinh ở phía cửa sổ hay ở phía bên kia của cửa ra vào?
3. Hai học sinh cho vị trí của cùng một điểm. Một em nói $x = +\qty{2}{m}$, em kia nói $x = \qty{-2}{m}$. Cả hai có thể đúng không? Hãy giải thích.
:::
