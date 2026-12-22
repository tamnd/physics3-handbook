---
title: Thang đo của Copernicus
source: content/A1-astronomy/03-planets-and-keplers-laws/02-kep-copernicus-scale.md
source_hash: "48c4ce48"
translator: agent:m1ch08
reviewed_by: ""
---

Một hành tinh ở xa bao nhiêu? Khi Trái Đất ở tâm, không có gì xác định được câu trả lời. Một vòng có thể vẽ trên đường tròn nhỏ gần Trái Đất hoặc trên đường tròn lớn ở xa. Cả hai cho cùng các góc trên bầu trời. Khi Mặt Trời ở tâm, quỹ đạo Trái Đất trở thành cây thước đo. Mỗi hành tinh được nhìn từ Trái Đất đang chuyển động, và các góc nhìn ấy xác định kích thước quỹ đạo của hành tinh. Kích thước đó tính theo đơn vị là quỹ đạo Trái Đất. Mục này tìm quỹ đạo các hành tinh trong từ ly giác cực đại của chúng. Quỹ đạo các hành tinh ngoài thì tìm từ thời gian giữa lần xung đối và vị trí vuông góc. Trong mục này các quỹ đạo là đường tròn, và bán kính quỹ đạo Trái Đất là $a_\oplus = \qty{1}{au}$, đơn vị thiên văn.

## Ly giác cực đại của một hành tinh trong

Hành tinh trong có thể ra xa Mặt Trời đến đâu? @fig:kep-venus-elongation theo dõi Sao Kim và Sao Thủy từ giữa năm 2024 đến cuối năm 2027. Sao Kim chậm rãi chuyển từ bầu trời buổi tối sang bầu trời buổi sáng rồi trở lại, mỗi chu kì giao hội 584 ngày một lần. Nó không bao giờ ra xa Mặt Trời quá $\qty{47.2}{°}$. Sao Thủy dao động khoảng ba lần mỗi năm và ở trong phạm vi $\qty{28}{°}$.

::: figure fig:kep-venus-elongation {fig=a1-03-venus-elongation width=1}
Sao Kim và Sao Thủy ra xa bao nhiêu về phía đông và phía tây Mặt Trời, từ tháng 7 năm 2024 đến tháng 12 năm 2027. Các đường cong cho hiệu $\Delta\lambda$ giữa hoàng kinh của hành tinh và của Mặt Trời. Hiệu này dương trên bầu trời buổi tối và âm trên bầu trời buổi sáng. Các ly giác cực đại của Sao Kim được đánh dấu cùng giá trị của chúng. Các vị trí lấy từ JPL Horizons [@horizons2026].
:::

Ly giác của hành tinh trong lớn nhất khi đường ngắm từ Trái Đất chạm vào quỹ đạo hành tinh, @fig:kep-elongation-geometry. Đường thẳng tiếp xúc với đường tròn thì vuông góc với bán kính tại tiếp điểm (math3:S16). Vì thế, trong tam giác Mặt Trời, hành tinh và Trái Đất, góc tại hành tinh là góc vuông.

::: figure fig:kep-elongation-geometry {fig=a1-03-elongation-geometry width=0.8 interactive=elongation}
Ly giác cực đại của Sao Kim, theo tỉ lệ. Ở ly giác cực đại phía đông, đường ngắm từ Trái Đất tiếp xúc với quỹ đạo của Sao Kim. Khi đó tam giác Mặt Trời, Sao Kim và Trái Đất có góc vuông tại Sao Kim. Cạnh huyền của nó là khoảng cách $\qty{1}{au}$ từ Trái Đất đến Mặt Trời. Cạnh đối diện góc $\varepsilon_\mathrm{max}$ là bán kính $a$ của quỹ đạo Sao Kim. Đường nét đứt tiếp xúc với quỹ đạo ở ly giác cực đại phía tây.
:::

::: derivation der:kep-inner-radius (Bán kính quỹ đạo của một hành tinh trong)
Coi các quỹ đạo là các đường tròn quanh Mặt Trời, bán kính $a$ cho hành tinh và $a_\oplus$ cho Trái Đất. Ở ly giác cực đại $\varepsilon_\mathrm{max}$, đường ngắm từ Trái Đất tiếp xúc với quỹ đạo hành tinh. Vì thế góc tại hành tinh là $\qty{90}{°}$. Trong tam giác vuông, cạnh huyền là đường nối Trái Đất với Mặt Trời, có độ dài $a_\oplus$. Cạnh đối diện góc $\varepsilon_\mathrm{max}$ tại Trái Đất là đường nối Mặt Trời với hành tinh, có độ dài $a$. Vậy $\sin\varepsilon_\mathrm{max} = a/a_\oplus$, và
$$ a = a_\oplus \sin\varepsilon_\mathrm{max} . $$ {#eq:kep-inner-radius}
Sin nhỏ hơn 1, nên hành tinh trong luôn ở gần Mặt Trời hơn Trái Đất. Ly giác cực đại của nó nhỏ hơn $\qty{90}{°}$. Chỉ hành tinh trong mới có ly giác cực đại: đường ngắm không thể tiếp xúc với một quỹ đạo bao quanh Trái Đất.
:::

::: example ex:kep-venus-distance (Sao Kim cách Mặt Trời bao xa?)
Ly giác cực đại của Sao Kim vào khoảng $\qty{46}{°}$. Tìm bán kính quỹ đạo của nó.

Theo @eq:kep-inner-radius, $a = \qty{1}{au} \times \sin\qty{46}{°} = \qty{0.72}{au}$. Sao Kim cách Mặt Trời khoảng ba phần tư khoảng cách của Trái Đất. Bốn ly giác cực đại của @fig:kep-venus-elongation, $\qty{47.2}{°}$, $\qty{45.9}{°}$, $\qty{45.9}{°}$ và $\qty{47.0}{°}$, cho $\qty{0.734}{au}$, $\qty{0.718}{au}$, $\qty{0.718}{au}$ và $\qty{0.731}{au}$. 32 ly giác cực đại từ năm 2010 đến năm 2035 cho giá trị trung bình 0,7233, và bán kính quỹ đạo của Sao Kim là $\qty{0.7233}{au}$ [@standish2026].
:::

Vì sao bốn giá trị khác nhau 2 phần trăm? Hai giá trị lớn rơi vào tháng 1, khi Trái Đất ở gần Mặt Trời nhất, cách $\qty{0.983}{au}$. Khi đó Sao Kim trông xa Mặt Trời hơn một chút. Quỹ đạo Sao Kim gần như tròn, còn quỹ đạo Trái Đất kém tròn hơn một chút. Với Sao Thủy hiệu ứng này lớn, @fig:kep-mercury-elongations. 164 ly giác cực đại của nó từ năm 2010 đến năm 2035 trải từ $\qty{17.9}{°}$ đến $\qty{27.8}{°}$. Chính Sao Thủy cách Mặt Trời $\qty{0.307}{au}$ ở điểm gần nhất của quỹ đạo và $\qty{0.467}{au}$ ở điểm xa nhất. Mỗi ly giác cực đại đo khoảng cách của Sao Thủy vào ngày đó. Trung bình của các sin, 0,381, gần với bán kính trung bình của quỹ đạo, $\qty{0.387}{au}$. Một hành tinh có hai khoảng cách khác nhau vào hai ngày khác nhau: đó là dấu hiệu đầu tiên cho thấy quỹ đạo của nó không phải đường tròn quanh Mặt Trời.

::: figure fig:kep-mercury-elongations {fig=a1-03-mercury-elongations width=1}
164 ly giác cực đại của Sao Thủy từ năm 2010 đến năm 2035, theo JPL Horizons [@horizons2026]: phía đông (bầu trời buổi tối) tô đặc, phía tây (bầu trời buổi sáng) để rỗng. Chúng nằm giữa $\qty{17.9}{°}$ và $\qty{27.8}{°}$ (nét đứt). Đó là các giá trị của @eq:kep-inner-radius cho Sao Thủy ở khoảng cách nhỏ nhất đến Mặt Trời, $\qty{0.307}{au}$, và ở khoảng cách lớn nhất, $\qty{0.467}{au}$.
:::

## Một hành tinh ngoài, từ xung đối đến vị trí vuông góc

Với hành tinh ngoài thì dùng gì? Nó không có ly giác cực đại, nhưng có một thời điểm mà góc tại Trái Đất là góc vuông. Thời điểm đó là vị trí vuông góc, khi ly giác là $\qty{90}{°}$. Khi đó hành tinh đứng trên kinh tuyến lúc Mặt Trời lặn (vị trí vuông góc phía đông) hoặc lúc Mặt Trời mọc (vị trí vuông góc phía tây). Hãy bắt đầu ở một lần xung đối, khi Mặt Trời, Trái Đất và hành tinh thẳng hàng. Rồi đếm số ngày $\Delta t$ đến vị trí vuông góc phía đông tiếp theo, @fig:kep-quadrature.

::: figure fig:kep-quadrature {fig=a1-03-quadrature width=0.6}
Bán kính quỹ đạo của một hành tinh ngoài, theo tỉ lệ cho Sao Hỏa. Ở lần xung đối, phía trên, Mặt Trời, Trái Đất và Sao Hỏa thẳng hàng. Trái Đất đi nhanh hơn, và 106 ngày sau góc tại Trái Đất giữa Mặt Trời và Sao Hỏa là một góc vuông. Khi đó Sao Hỏa ở vị trí vuông góc phía đông. Trong khi đó đường nối Mặt Trời với Trái Đất đã vượt lên đường nối Mặt Trời với Sao Hỏa một góc $\theta$, và $\cos\theta = \qty{1}{au}/a$.
:::

::: derivation der:kep-outer-radius (Bán kính quỹ đạo của một hành tinh ngoài)
Coi các quỹ đạo là các đường tròn quanh Mặt Trời, bán kính $a_\oplus$ cho Trái Đất và $a$ cho hành tinh. Ở lần xung đối, các đường nối Mặt Trời với Trái Đất và với hành tinh chỉ cùng một hướng. Theo @der:kep-synodic, đường nối tới Trái Đất vượt lên đường nối tới hành tinh một vòng trong chu kì giao hội $T_\mathrm{syn}$, với tốc độ đều. Vậy sau thời gian $\Delta t$, góc giữa hai đường đó, tại Mặt Trời, là
$$ \theta = \qty{360}{°} \times \frac{\Delta t}{T_\mathrm{syn}} . $$ {#eq:kep-quadrature-angle}
Ở vị trí vuông góc, góc tại Trái Đất giữa Mặt Trời và hành tinh là $\qty{90}{°}$. Trong tam giác vuông này, cạnh huyền là đường nối Mặt Trời với hành tinh, có độ dài $a$. Cạnh kề góc $\theta$ là đường nối Mặt Trời với Trái Đất, có độ dài $a_\oplus$. Vậy
$$ \cos\theta = \frac{a_\oplus}{a} , \qquad a = \frac{a_\oplus}{\cos\theta} . $$ {#eq:kep-outer-radius}
Cosin nhỏ hơn 1, nên $a > a_\oplus$, như phải có với một hành tinh ngoài.
:::

::: example ex:kep-mars-distance (Sao Hỏa cách Mặt Trời bao xa?)
Sao Hỏa đến vị trí vuông góc phía đông khoảng 106 ngày sau một lần xung đối, và chu kì giao hội của nó là 780 ngày. Tìm bán kính quỹ đạo của nó.

Theo @eq:kep-quadrature-angle, $\theta = \qty{360}{°} \times 106/780 = \qty{48.9}{°}$. Theo @eq:kep-outer-radius, $a = \qty{1}{au}/\cos\qty{48.9}{°} = \qty{1}{au}/0{,}657 = \qty{1.52}{au}$. Bán kính quỹ đạo của Sao Hỏa là $\qty{1.524}{au}$ [@standish2026].
:::

106 ngày của ví dụ là giá trị trung bình, và một chu kì riêng lẻ có thể gây nhầm lẫn, @fig:kep-quadrature-times. Sao Hỏa ở xung đối ngày 16 tháng 1 năm 2025 và ở vị trí vuông góc phía đông ngày 21 tháng 4, chỉ 95 ngày sau, cho $\qty{1.39}{au}$. Các chu kì khác từ năm 2010 đến năm 2035 cho bất kì giá trị nào từ $\qty{1.35}{au}$ đến $\qty{2.13}{au}$. Vì sao lại phân tán rộng như vậy? Quỹ đạo Sao Hỏa khác xa đường tròn: khoảng cách đến Mặt Trời trải từ $\qty{1.38}{au}$ đến $\qty{1.67}{au}$, và nó đi nhanh nhất khi ở gần nhất. Trung bình của cả 24 khoảng thời gian, 106,16 ngày, cho $\qty{1.524}{au}$. Với Sao Mộc, thời gian trung bình 87,5 ngày cho $\theta = \qty{78.95}{°}$ và $a = \qty{5.22}{au}$, so với $\qty{5.20}{au}$. Với hành tinh ở xa, $\theta$ tiến gần $\qty{90}{°}$, nơi cosin nhỏ và thay đổi nhanh. Vì thế một sai số nhỏ của $\Delta t$ cho một sai số lớn của $a$: @exr:kep-saturn-quadrature thử với Sao Thổ.

::: figure fig:kep-quadrature-times {fig=a1-03-quadrature-times width=0.8}
Bán kính quỹ đạo của Sao Hỏa từ các chu kì riêng lẻ, theo @eq:kep-outer-radius, cho các lần xung đối từ năm 2010 đến năm 2035. Điểm tô đặc dùng thời gian từ lần xung đối đến vị trí vuông góc phía đông tiếp theo, điểm để rỗng dùng thời gian từ vị trí vuông góc phía tây trước đó đến lần xung đối. Các giá trị riêng lẻ trải từ $\qty{1.35}{au}$ đến $\qty{2.13}{au}$; giá trị trung bình của mọi khoảng thời gian cho $\qty{1.524}{au}$ (nét đứt). Các ngày lấy từ JPL Horizons [@horizons2026].
:::

## Bảng của Copernicus

Chính Copernicus đã tìm các kích thước như thế nào? Ông không đo thời gian đến vị trí vuông góc theo cách này. Ông lấy các đường tròn trong các mô hình hành tinh của Ptolemy, được xây dựng từ nhiều thế kỉ quan sát. Ông thấy rằng trong mỗi mô hình, một đường tròn là quỹ đạo Trái Đất nhìn từ hành tinh. Đó là đường tròn lớn với Sao Thủy và Sao Kim, và đường tròn nhỏ với Sao Hỏa, Sao Mộc và Sao Thổ. Khi đó tỉ số của hai đường tròn là tỉ số của hai quỹ đạo [@copernicus1543; @goldstein2002]. Hình học ở đây là hình học của mục này, và bảng cho các con số ông tìm được, so với các giá trị ngày nay [@standish2026].

| Hành tinh | Chu kì, Copernicus | Chu kì thiên văn, ngày nay | Bán kính, Copernicus (au) | Bán kính, ngày nay (au) |
| --- | --- | --- | --- | --- |
| Sao Thủy | 80 ngày | 88,0 ngày | 0,376 | 0,387 |
| Sao Kim | 9 tháng | 224,7 ngày | 0,719 | 0,723 |
| Trái Đất | 1 năm | 365,26 ngày | 1 | 1 |
| Sao Hỏa | 2 năm | 1,88 năm | 1,520 | 1,524 |
| Sao Mộc | 12 năm | 11,86 năm | 5,219 | 5,203 |
| Sao Thổ | 30 năm | 29,46 năm | 9,174 | 9,537 |

Các khoảng cách chính xác đến 1 phần trăm với mọi hành tinh trừ Sao Thủy và Sao Thổ. Bảng còn cho thấy điều Copernicus coi trọng nhất trong hệ của ông. Thứ tự các hành tinh theo khoảng cách đến Mặt Trời cũng là thứ tự theo chu kì, từ Sao Thủy, nhanh nhất và gần nhất, đến Sao Thổ, chậm nhất và xa nhất. Trong hệ của Ptolemy không có gì gắn chu kì của hành tinh với khoảng cách của nó. Copernicus thấy thứ tự đó nhưng không tìm ra quy luật nối hai con số. Kepler đã tìm ra: bình phương chu kì tính bằng năm bằng lập phương bán kính tính bằng đơn vị thiên văn. Với Sao Hỏa, $1{,}881^2 = 3{,}54$ và $1{,}524^3 = 3{,}54$ (M1, @law:kepler-third-circular).

Kepler muốn nhiều hơn một bán kính trung bình. Độ phân tán của @fig:kep-quadrature-times và dải của @fig:kep-mercury-elongations cho thấy lí do: một đường tròn quanh Mặt Trời không khớp với một hành tinh vào mọi ngày. Kepler lấy các quan sát Sao Hỏa của Tycho Brahe thành từng cặp cách nhau một năm Sao Hỏa. Trong mỗi cặp, Sao Hỏa ở cùng một điểm trên quỹ đạo, còn Trái Đất ở hai điểm trên quỹ đạo của mình. Những tam giác cùng loại như trong mục này khi đó cho ông khoảng cách từ Sao Hỏa đến Mặt Trời ở nhiều điểm. Các điểm đó nằm trên một elip (M1, @xp:tycho-mars).

::: check chk:kep-copernicus-scale
1. Nhìn từ Trái Đất, một hành tinh không bao giờ ra xa Mặt Trời quá $\qty{30}{°}$. Nó cách Mặt Trời bao xa?
2. Vì sao @eq:kep-inner-radius không dùng được cho Sao Hỏa?
3. Một hành tinh ngoài có chu kì giao hội 400 ngày đến vị trí vuông góc phía đông 90 ngày sau lần xung đối. Tìm bán kính quỹ đạo của nó.
4. Một ly giác cực đại của Sao Thủy là $\qty{18}{°}$ và một ly giác cực đại khác là $\qty{27}{°}$. Mỗi giá trị cho bạn biết điều gì?
:::
