---
title: Vận tốc so với cái gì?
source: content/S14-motion-and-newtons-laws/02-position-and-velocity/05-vel-relative.md
source_hash: "8d9d5354"
translator: agent
reviewed_by: ""
---

Một hành khách ngồi trong một đoàn tàu chạy với \qty{20}{m/s} có vận tốc bằng không so với đoàn tàu và bằng \qty{20}{m/s} so với mặt đất. Cả hai câu trả lời đều đúng. Một vận tốc luôn được đo trong một hệ quy chiếu, giống như một vị trí (@sec:vel-position). Mục này tìm vận tốc của một chuyển động trong hai hệ quy chiếu, trên một đường thẳng.

## Một người đi bộ trên tàu

Một đoàn tàu chạy dọc theo một đường ray thẳng với tốc độ đều \qty{20}{m/s}. Một hành khách đi bộ dọc lối đi về phía cuối tàu với \qty{1.5}{m/s}, theo phép đo của một hành khách đang ngồi. Đối với một người đứng bên cạnh đường ray, người đi bộ chuyển động nhanh đến đâu?

Hãy lấy một đường thẳng dọc theo đường ray và một chiều dương chung cho cả hai hệ quy chiếu: chiều chuyển động của đoàn tàu. Viết $v_\text{WT}$ cho vận tốc của người đi bộ so với đoàn tàu, $v_\text{TG}$ cho vận tốc của đoàn tàu so với mặt đất, và $v_\text{WG}$ cho vận tốc của người đi bộ so với mặt đất. Trong mỗi giây, đoàn tàu mang người đi bộ tiến \qty{20}{m} trên mặt đất, và người đi bộ lùi \qty{1.5}{m} dọc theo đoàn tàu. Vậy người đi bộ tiến \qty{18.5}{m} trên mặt đất trong mỗi giây, @fig:vel-train-walker.

Quy tắc tổng quát: với hai hệ quy chiếu trên một đường thẳng, có cùng chiều dương,
$$ v_\text{WG} = v_\text{WT} + v_\text{TG}. $$
Mỗi vận tốc có dấu của nó. Quy tắc đúng tại mỗi thời điểm, kể cả khi đoàn tàu tăng tốc hoặc giảm tốc. Nó cần cả ba vận tốc nằm dọc theo cùng một đường thẳng, và cả ba đều nhỏ hơn rất nhiều so với tốc độ ánh sáng. Ở các tốc độ gần tốc độ ánh sáng, quy tắc không còn đúng, và thuyết tương đối thay thế nó. Ở Chương 5, cùng quy tắc này được dùng với các mũi tên, cho các chuyển động không nằm trên một đường thẳng.

::: figure fig:vel-train-walker {fig=s14-02-train-walker width=0.9 interactive=vel-train-walker}
Một người đi bộ về phía cuối một đoàn tàu với \qty{1.5}{m/s}, trong khi đoàn tàu chạy về phía trước với \qty{20}{m/s}. Các mũi tên chỉ vận tốc của đoàn tàu so với mặt đất, vận tốc của người đi bộ so với đoàn tàu, và tổng của chúng, vận tốc của người đi bộ so với mặt đất. Các mũi tên không theo tỉ lệ.
:::

::: example ex:vel-train-walker (Một người đi bộ về phía cuối tàu)
Hãy tìm vận tốc của người đi bộ ở @fig:vel-train-walker so với mặt đất, theo m/s và theo km/h.

Chiều dương là chiều chuyển động của đoàn tàu. Người đi bộ chuyển động về phía cuối tàu, nên $v_\text{WT} = \qty{-1.5}{m/s}$, và đoàn tàu có $v_\text{TG} = \qty{20}{m/s}$. Khi đó
$$ v_\text{WG} = v_\text{WT} + v_\text{TG} = \qty{18.5}{m/s}. $$
Tức là $v_\text{WG} = \qty{66.6}{km/h}$, từ $18{,}5 \times 3{,}6$. Người đi bộ tiến về phía trước trên mặt đất, chậm hơn đoàn tàu một chút.

Kiểm tra: nếu người đi bộ đứng yên, $v_\text{WG}$ sẽ là \qty{20}{m/s} của đoàn tàu. Đi bộ về phía cuối tàu bớt đi tốc độ đi bộ, nên câu trả lời nhỏ hơn \qty{20}{m/s}. Một người đi bộ về phía đầu tàu sẽ chuyển động với $\qty{20}{m/s} + \qty{1.5}{m/s} = \qty{21.5}{m/s}$.
:::

Một băng chuyền đi bộ ở sân bay hoạt động theo cùng cách. Một hành khách đứng trên băng chuyển động với tốc độ của băng, và một hành khách đi bộ trên băng theo cùng chiều chuyển động với tốc độ đi bộ cộng tốc độ của băng. Một hành khách đi ngược chiều băng chuyển động với hiệu của hai tốc độ, và không đi được đến đâu nếu hai tốc độ bằng nhau.

## Hai ô tô trên một con đường

Hai ô tô trên một con đường thẳng chạy về phía nhau. Trong hệ quy chiếu gắn với con đường, mỗi xe có vận tốc riêng. Trong hệ quy chiếu gắn với một xe, xe đó đứng yên, và xe kia tiến về phía nó với *tốc độ tiến lại gần*. Với hai vật chuyển động về phía nhau trên một đường thẳng, tốc độ tiến lại gần là tổng các tốc độ của chúng. Với hai vật chuyển động cùng chiều, nó là hiệu các tốc độ.

::: example ex:vel-cars-meet (Khi nào hai ô tô gặp nhau?)
Ô tô A rời một thị trấn với \qty{20}{m/s}. Cùng lúc đó, ô tô B ở cách \qty{900}{m} trên cùng con đường thẳng và chạy về phía A với \qty{25}{m/s}. Khi nào và ở đâu hai xe gặp nhau?

Đặt gốc ở thị trấn, với chiều dương hướng về phía B. Khi đó $v_\text{A} = \qty{20}{m/s}$ và $v_\text{B} = \qty{-25}{m/s}$, và khoảng cách ban đầu là $d = \qty{900}{m}$. So với ô tô B, ô tô A chuyển động với
$$ v_\text{A} - v_\text{B} = \qty{45}{m/s}, $$
nên khoảng cách giảm \qty{45}{m} trong mỗi giây. Hai xe gặp nhau sau
$$ t = \frac{d}{v_\text{A} - v_\text{B}} = \qty{20}{s}. $$
Trong thời gian đó ô tô A đi được $x = v_\text{A} t = \qty{400}{m}$ từ thị trấn, nên hai xe gặp nhau cách thị trấn \qty{400}{m}.

Kiểm tra: ô tô B đi $\qty{25}{m/s} \times \qty{20}{s} = \qty{500}{m}$ về phía thị trấn, từ \qty{900}{m} đến \qty{400}{m}, cùng một chỗ. Lúc gặp nhau hai xe có cùng vị trí, nhưng vận tốc của chúng khác nhau, \qty{20}{m/s} và \qty{-25}{m/s}.
:::

@fig:vel-cars-meet cho thấy hai ô tô trên cùng một đồ thị vị trí - thời gian. Điểm mà hai đường thẳng cắt nhau cho thời điểm và chỗ gặp nhau.

::: figure fig:vel-cars-meet {fig=s14-02-cars-meet width=0.9}
Vị trí của ô tô A và ô tô B ở @ex:vel-cars-meet theo thời gian. Hai đường thẳng cắt nhau tại \qty{20}{s} và \qty{400}{m}, nơi hai xe gặp nhau. Đường A dốc lên và đường B dốc xuống: tại giao điểm hai xe có cùng vị trí và vận tốc khác nhau.
:::

::: check chk:vel-relative
1. Một hành khách đi bộ về phía đầu một xe buýt với \qty{1.0}{m/s}, và xe buýt chạy với \qty{12}{m/s}. Hãy tìm vận tốc của hành khách so với mặt đường. Vận tốc đó là bao nhiêu nếu hành khách đi bộ về phía cuối xe?
2. Hai người chạy cách nhau \qty{90}{m} và chạy về phía nhau với \qty{4}{m/s} và \qty{5}{m/s}. Sau bao lâu thì họ gặp nhau?
:::
