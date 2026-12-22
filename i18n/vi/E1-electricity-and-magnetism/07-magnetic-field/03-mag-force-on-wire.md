---
title: Lực tác dụng lên dòng điện
source: content/E1-electricity-and-magnetism/07-magnetic-field/03-mag-force-on-wire.md
source_hash: "42be75ff"
translator: agent
reviewed_by: ""
---

Đặt nhẹ một ngón tay lên màng của một chiếc loa đang phát một nốt trầm, bạn sẽ thấy màng loa rung. Phía sau màng, một cuộn dây mang dòng điện của bản nhạc nằm trong một từ trường, và từ trường đẩy cuộn dây. Lực này cũng làm quay mọi [động cơ điện]{.idx}. Nó không phải là một lực mới: dòng điện trong dây là một dòng các điện tích chuyển động, nên dây chịu tổng các lực tác dụng lên các điện tích đó. [Ampère]{.idx key="Ampère, André-Marie"} đã tìm ra các lực tác dụng lên dòng điện vào mùa thu năm 1820, chỉ vài tuần sau khi có tin về chiếc kim nam châm của Oersted. Mục này tìm lực tác dụng lên một đoạn dây ngắn, rồi lên một dây thẳng, một dây cong và một vòng dây kín.

## Lực tác dụng lên một đoạn dây

Treo một đoạn dây ngắn giữa hai cực của một nam châm, như trong @fig:mag-jumping-wire, và nối hai đầu của nó với một bộ pin. Dây bật sang một bên. Đổi chiều dòng điện, hoặc lật ngược nam châm, thì dây bật sang phía kia. Một dây nằm dọc theo từ trường thì không chuyển động. Lực vuông góc với dây và với từ trường, giống như lực tác dụng lên một điện tích đơn lẻ.

::: figure fig:mag-jumping-wire {fig=e1-07-jumping-wire width=0.9}
Một dây dẫn treo giữa hai cực của một nam châm hình chữ U, nơi từ trường $\mathbf{B}$ hướng từ N tới S, về phía dưới của hình vẽ. (a) Khi không có dòng điện, dây treo thẳng xuống. (b) Với một dòng điện $I$ hướng ra khỏi trang giấy, dây lệch sang phải, theo $I\boldsymbol{\ell}\times\mathbf{B}$. Khi đổi chiều dòng điện, dây lệch sang trái.
:::

::: derivation der:mag-wire-force (Lực tác dụng lên một phần tử dòng điện)
Lấy một đoạn dây ngắn có chiều dài $\mathrm{d}\ell$ và diện tích mặt cắt $A$, trong một từ trường $\mathbf{B}$. Nó chứa $n$ hạt tải điện trong một đơn vị thể tích, mỗi hạt có điện tích $q$, và chúng chuyển động dọc theo dây với vận tốc trung bình $\mathbf{v}_\mathrm{d}$, vận tốc trôi của Chương 6. Tính trung bình, mỗi hạt tải điện chịu lực $q\mathbf{v}_\mathrm{d}\times\mathbf{B}$. Đoạn dây chứa $nA\,\mathrm{d}\ell$ hạt tải điện, nên lực tác dụng lên tất cả chúng là
$$ \mathrm{d}\mathbf{F} = nA\,\mathrm{d}\ell\; q\mathbf{v}_\mathrm{d}\times\mathbf{B} . $$
Cường độ dòng điện trong dây là $I = nqv_\mathrm{d}A$ (Chương 6). Gọi $\mathrm{d}\boldsymbol{\ell}$ là vectơ có độ dài $\mathrm{d}\ell$ dọc theo dây, theo chiều dòng điện. Với các hạt tải điện dương, vectơ này hướng theo $\mathbf{v}_\mathrm{d}$, nên $nAq\,\mathrm{d}\ell\,\mathbf{v}_\mathrm{d} = I\,\mathrm{d}\boldsymbol{\ell}$, và
$$ \mathrm{d}\mathbf{F} = I\,\mathrm{d}\boldsymbol{\ell}\times\mathbf{B} . $$ {#eq:mag-wire-element}
Với các hạt tải điện âm, cả $q$ và $\mathbf{v}_\mathrm{d}$ đều đổi dấu, và $q\mathbf{v}_\mathrm{d}$ không đổi. Vậy @eq:mag-wire-element đúng với hạt tải điện mang dấu nào cũng được.
:::

Lực tác dụng lên các hạt tải điện đang chuyển động. Chúng không thể rời khỏi dây, nên chúng tác dụng lực lên kim loại, và cả sợi dây chuyển động. @eq:mag-wire-element không cho thấy dấu của các hạt tải điện: một dòng electron chạy sang trái và một dòng điện tích dương chạy sang phải chịu cùng một lực. Một mục sau của chương này, về hiệu ứng Hall, tìm ra một hiệu ứng nhỏ cho thấy được dấu đó.

Với một dây thẳng có chiều dài $\ell$ trong một từ trường đều, mọi đoạn nhỏ đều chịu cùng một lực, và các lực cộng lại:
$$ \mathbf{F} = I\,\boldsymbol{\ell}\times\mathbf{B} , \qquad F = I\ell B\sin\theta , $$ {#eq:mag-wire-force}
trong đó vectơ $\boldsymbol{\ell}$ có độ dài bằng chiều dài của dây và có hướng theo chiều dòng điện, còn $\theta$ là góc giữa dây và từ trường (@fig:mag-wire-element). Dạng thứ hai của tesla trong @eq:mag-tesla có từ đây: một dây dài một mét mang dòng điện một ampe, vuông góc với một từ trường một tesla, chịu một lực một niutơn.

::: figure fig:mag-wire-element {fig=e1-07-wire-element width=0.8}
Một dây thẳng có dòng điện $I$ hợp một góc $\theta$ với một từ trường đều $\mathbf{B}$. Mỗi phần tử $\mathrm{d}\boldsymbol{\ell}$ chịu lực $I\,\mathrm{d}\boldsymbol{\ell}\times\mathbf{B}$, ở đây hướng ra khỏi trang giấy. Các lực tác dụng lên mọi phần tử đều bằng nhau, và lực tác dụng lên cả sợi dây là $I\ell B\sin\theta$.
:::

::: example ex:mag-wire-earth (Một dây dẫn trong từ trường của Trái Đất)
Một dây thẳng có chiều dài $\ell = \qty{1.0}{m}$ mang dòng điện $I = \qty{10}{A}$, vuông góc với từ trường của Trái Đất, $B = \qty{50}{\mu T}$. Tìm lực tác dụng lên nó.

Theo @eq:mag-wire-force,
$$ F = I\ell B = \qty{10}{A} \times \qty{1.0}{m} \times \qty{50e-6}{T} = \qty{0.50}{mN} . $$
Đây là trọng lượng của khoảng 50 mg, tức là hai hạt gạo. Một mét dây điện trong nhà có khối lượng vài chục gam, nên bạn không thấy dây chuyển động.
:::

::: example ex:mag-power-line (Một đường dây tải điện)
Một đường dây điện một chiều chạy từ tây sang đông và mang dòng điện $I = \qty{1000}{A}$ về phía đông. Tại vị trí của nó, từ trường của Trái Đất có một phần $B_\mathrm{N} = \qty{20}{\mu T}$ hướng về phía bắc và một phần $B_\mathrm{d} = \qty{45}{\mu T}$ hướng thẳng xuống. Tìm lực tác dụng lên một nhịp dây có chiều dài $\ell = \qty{100}{m}$.

Lấy trục $x$ hướng về phía đông, $y$ về phía bắc và $z$ hướng lên. Khi đó $\boldsymbol{\ell} = \ell\hat{\mathbf{x}}$ và $\mathbf{B} = B_\mathrm{N}\hat{\mathbf{y}} - B_\mathrm{d}\hat{\mathbf{z}}$. Với $\hat{\mathbf{x}}\times\hat{\mathbf{y}} = \hat{\mathbf{z}}$ và $\hat{\mathbf{x}}\times\hat{\mathbf{z}} = -\hat{\mathbf{y}}$,
$$ \mathbf{F} = I\ell B_\mathrm{N}\,\hat{\mathbf{z}} + I\ell B_\mathrm{d}\,\hat{\mathbf{y}} . $$
Phần hướng về phía bắc là $F_\mathrm{N} = I\ell B_\mathrm{d} = \qty{4.5}{N}$, và phần hướng lên là $F_\mathrm{up} = I\ell B_\mathrm{N} = \qty{2.0}{N}$. Nhịp dây có khối lượng vài trăm kilôgam, nên các lực này rất nhỏ so với trọng lượng của nó.
:::

## Một dây dẫn giữa hai cực của một nam châm

Với một chiếc cân nhà bếp, bạn có thể đo từ trường. Đặt một nam châm lên cân, và giữ cố định một dây thẳng trong khe giữa hai cực của nó, vuông góc với từ trường, như trong @fig:mag-balance. Khi có dòng điện chạy qua, từ trường đẩy dây lên hoặc xuống với lực $I\ell B$. Theo định luật 3 Newton, dây đẩy nam châm theo chiều ngược lại với một lực có cùng độ lớn, và số chỉ của cân thay đổi.

::: figure fig:mag-balance {fig=e1-07-balance width=0.85}
Một nam châm đặt trên một chiếc cân, và một dây dẫn được giữ bởi một giá đỡ đi qua khe giữa hai cực của nó, vuông góc với từ trường. (a) Các lực: từ trường đẩy dây lên với $I\boldsymbol{\ell}\times\mathbf{B}$, và dây đẩy nam châm xuống với một lực có cùng độ lớn. (b) Độ thay đổi của số chỉ theo cường độ dòng điện, với $B = \qty{0.20}{T}$ trên một đoạn $\ell = \qty{4.0}{cm}$. Đó là một đường thẳng đi qua gốc.
:::

::: example ex:mag-balance (Đo từ trường bằng một chiếc cân)
Trong cách bố trí của @fig:mag-balance, từ trường bao phủ một đoạn dây dài $\ell = \qty{4.0}{cm}$, và từ trường trong khe là $B = \qty{0.20}{T}$. Một dòng điện $I = \qty{1.5}{A}$ chạy qua. Số chỉ của cân thay đổi bao nhiêu?

Lực tác dụng lên dây là
$$ F = I\ell B = \qty{12}{mN} . $$
Một chiếc cân hiển thị một lực dưới dạng khối lượng có trọng lượng bằng lực đó, nên số chỉ thay đổi $\Delta m = F/g = \qty{1.22}{g}$. Một chiếc cân nhà bếp có độ phân giải $\qty{0.01}{g}$ thấy rõ sự thay đổi này. Ngược lại, khi biết độ thay đổi của số chỉ, cường độ dòng điện và chiều dài, ta tìm được từ trường $B = g\,\Delta m/(I\ell)$.
:::

## Dây dẫn cong và vòng dây kín

Một dây dẫn không nhất thiết phải thẳng. Trong một từ trường đều, cộng các lực @eq:mag-wire-element dọc theo một dây cong từ điểm $a$ tới điểm $b$:
$$ \mathbf{F} = \int_a^b I\,\mathrm{d}\boldsymbol{\ell}\times\mathbf{B} = I\left(\int_a^b \mathrm{d}\boldsymbol{\ell}\right)\times\mathbf{B} = I\,\boldsymbol{\ell}_{ab}\times\mathbf{B} , $$ {#eq:mag-curved-wire}
trong đó $\boldsymbol{\ell}_{ab}$ là vectơ từ $a$ tới $b$. Dòng điện $I$ và từ trường $\mathbf{B}$ như nhau tại mọi đoạn, nên chúng được đưa ra ngoài tích phân. Tổng các bước nhỏ $\mathrm{d}\boldsymbol{\ell}$ dọc theo dây là một bước duy nhất từ $a$ tới $b$. Trong một từ trường đều, một dây cong chịu cùng một lực như một dây thẳng nối cùng hai đầu đó (@fig:mag-curved-wire).

::: figure fig:mag-curved-wire {fig=e1-07-curved-wire width=0.8}
Một dây cong và một dây thẳng nối cùng hai điểm $a$ và $b$ trong một từ trường đều hướng ra khỏi trang giấy, và mang cùng một dòng điện. Các lực tác dụng lên các đoạn nhỏ của dây cong hướng theo nhiều phương khác nhau, nhưng tổng của chúng là lực tác dụng lên dây thẳng, $I\boldsymbol{\ell}_{ab}\times\mathbf{B}$.
:::

Bây giờ khép dây thành một vòng, sao cho $b = a$. Vectơ từ $a$ tới $a$ bằng không.

::: proposition prop:mag-closed-loop (Vòng dây trong từ trường đều không chịu hợp lực)
Một vòng dây kín có dòng điện không đổi $I$, có hình dạng bất kì, đặt trong một từ trường đều $\mathbf{B}$ không chịu hợp lực nào:
$$ \mathbf{F} = I\left(\oint \mathrm{d}\boldsymbol{\ell}\right)\times\mathbf{B} = \mathbf{0} . $$ {#eq:mag-closed-loop}
:::

::: proof
Vòng dây bắt đầu và kết thúc tại cùng một điểm, nên các bước $\mathrm{d}\boldsymbol{\ell}$ cộng lại bằng không, $\oint \mathrm{d}\boldsymbol{\ell} = \mathbf{0}$, và @eq:mag-curved-wire với $\boldsymbol{\ell}_{ab} = \mathbf{0}$ cho $\mathbf{F} = \mathbf{0}$.
:::

Với một vòng dây hình chữ nhật, kết quả này dễ thấy (@fig:mag-loop-uniform). Hai cạnh có dòng điện ngược chiều chịu hai lực bằng nhau và ngược chiều. Trong hình (a), với $\mathbf{B}$ nằm trong mặt phẳng của vòng dây, hai cạnh dọc theo $\mathbf{B}$ không chịu lực, còn hai cạnh kia chịu các lực hướng ra khỏi trang giấy và hướng vào trong trang giấy. Các lực này cộng lại bằng không, nhưng chúng không tác dụng dọc theo cùng một đường thẳng, nên chúng tạo ra một mômen lực làm quay vòng dây. Mục tiếp theo của chương tính mômen lực này, mômen làm quay kim la bàn và động cơ điện. Trong hình (b), với $\mathbf{B}$ vuông góc với vòng dây, cả bốn lực đều nằm trong mặt phẳng của vòng dây và hướng ra ngoài. Chúng kéo căng vòng dây, nhưng không tạo ra hợp lực nào và cũng không tạo ra mômen lực nào.

::: figure fig:mag-loop-uniform {fig=e1-07-loop-uniform width=0.95}
Một vòng dây hình chữ nhật có dòng điện $I$ trong một từ trường đều. (a) $\mathbf{B}$ nằm trong mặt phẳng của vòng dây, hướng sang phải. Các cạnh dọc theo $\mathbf{B}$ không chịu lực. Cạnh trái chịu một lực hướng ra khỏi trang giấy và cạnh phải chịu một lực hướng vào trong trang giấy. Hợp lực bằng không, nhưng hai lực làm quay vòng dây. (b) $\mathbf{B}$ hướng ra khỏi trang giấy, vuông góc với vòng dây. Bốn lực hướng ra ngoài trong mặt phẳng và cộng lại bằng không.
:::

Trong một từ trường không đều, các lực tác dụng lên hai cạnh của một vòng dây không bằng nhau, và còn lại một hợp lực. Đây là cách một nam châm hút một vòng dây, và hút một nam châm khác. Chương 9 dùng điều này để giải thích vì sao một nam châm hút được sắt.

## Loa

Một chiếc [loa]{.idx} biến một dòng điện thành một lực. Một cuộn dây mảnh, gọi là [cuộn dây loa]{.idx}, nằm trong khe hẹp của một nam châm hình vành khuyên (@fig:mag-loudspeaker). Trong khe, tại mỗi điểm của cuộn dây, từ trường hướng ra xa tâm, dọc theo bán kính. Mỗi đoạn của cuộn dây chạy vòng quanh đường tròn, vuông góc với từ trường. Vậy @eq:mag-wire-element cho mỗi đoạn một lực dọc theo trục của cuộn dây, và mọi lực này đều hướng theo cùng một chiều. Với $N$ vòng bán kính $a$, chiều dài dây nằm trong từ trường là $\ell = 2\pi aN$, và lực tác dụng lên cuộn dây là
$$ F = I\ell B = 2\pi a N I B . $$ {#eq:mag-loudspeaker}
Cuộn dây được dán vào một màng loa hình nón nhẹ bằng giấy. Khi dòng điện của bản nhạc thay đổi, lực thay đổi theo, và màng loa đẩy không khí.

::: figure fig:mag-loudspeaker {fig=e1-07-loudspeaker width=0.95}
(a) Một chiếc loa được cắt đôi. Một nam châm hình vành khuyên có lõi sắt tạo ra một từ trường dọc theo bán kính trong một khe hẹp. Cuộn dây loa nằm trong khe và được gắn với màng loa. (b) Cuộn dây nhìn từ phía trước. Từ trường hướng ra ngoài tại mỗi điểm, dòng điện chạy quanh cuộn dây theo chiều kim đồng hồ, và $I\,\mathrm{d}\boldsymbol{\ell}\times\mathbf{B}$ hướng ra khỏi trang giấy tại mọi đoạn. Các lực cộng lại thành một lực dọc theo trục.
:::

::: example ex:mag-loudspeaker (Lực tác dụng lên cuộn dây loa)
Một cuộn dây loa có $N = 50$ vòng bán kính $a = \qty{1.25}{cm}$ trong một khe có $B = \qty{1.0}{T}$. Tìm lực ứng với dòng điện $I = \qty{0.50}{A}$.

Theo @eq:mag-loudspeaker,
$$ F = 2\pi aNIB = \qty{1.96}{N} . $$
Đây là trọng lượng của khoảng $\qty{200}{g}$, nhưng cuộn dây và màng loa chỉ có khối lượng vài gam. Vậy lực này cho chúng một gia tốc lớn, và màng loa có thể chuyển động tới lui hàng nghìn lần mỗi giây.
:::

::: check chk:mag-force-on-wire
1. Một dây dẫn nằm theo hướng bắc nam và mang dòng điện về phía bắc. Từ trường hướng thẳng xuống. Lực tác dụng lên dây hướng về phía nào?
2. Một dây dài $\qty{0.20}{m}$ mang dòng điện $\qty{3.0}{A}$, hợp một góc $30^\circ$ với một từ trường $\qty{0.40}{T}$. Tìm độ lớn của lực.
3. Một dây uốn thành nửa đường tròn bán kính $R$ nối hai điểm cách nhau $2R$. Từ trường đều và vuông góc với mặt phẳng của nửa đường tròn. Tìm lực tác dụng lên dây.
4. Một cuộn dây có hình dạng bất kì mang một dòng điện trong một từ trường đều. Nó có thể chuyển động tịnh tiến theo một đường thẳng không? Nó có thể quay không?
:::
