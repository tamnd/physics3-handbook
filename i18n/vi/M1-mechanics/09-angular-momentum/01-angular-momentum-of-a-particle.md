---
title: Mômen động lượng của một hạt
source: content/M1-mechanics/09-angular-momentum/01-angular-momentum-of-a-particle.md
source_hash: "84de0245"
translator: agent:m1ch09
reviewed_by: ""
---

Buộc một quả bóng vào sợi dây và quay nó quanh đầu. Tay bạn kéo quả bóng về phía tâm, và quả bóng cứ thế đi vòng tròn. Bây giờ cho một vật trượt lướt trên mặt băng qua một cái cột, cách cột một khoảng $d$. Không có gì làm nó đổi hướng, và nó chuyển động thẳng. Hai chuyển động trông khác nhau, nhưng nhìn từ bàn tay bạn và từ cái cột thì chúng có một điểm chung. Có một vật đi qua ở một phía, cách một khoảng nào đó và mang một động lượng nào đó. Mục này ghép khoảng cách và động lượng thành một đại lượng, gọi là mômen động lượng. Ta sẽ thấy mômen lực làm thay đổi nó giống như lực làm thay đổi động lượng.

## Định nghĩa

@fig:l-of-a-particle vẽ một hạt khối lượng $m$ ở vị trí $\mathbf{r}$ so với một điểm $O$. Hạt chuyển động với vận tốc $\mathbf{v}$, nên động lượng của nó là $\mathbf{p} = m\mathbf{v}$ ([[momentum|động lượng]], Chương 5).

::: figure fig:l-of-a-particle {fig=m1-09-l-of-a-particle width=0.9}
(a) Một hạt ở $\mathbf{r}$ so với điểm $O$, có động lượng $\mathbf{p}$. Hai vectơ $\mathbf{r}$ và $\mathbf{p}$ dựng nên một hình bình hành, và diện tích của nó là độ lớn của $\mathbf{L} = \mathbf{r}\times\mathbf{p}$. Cánh tay đòn $r_\perp$ là khoảng cách từ $O$ đến đường thẳng chứa $\mathbf{p}$. (b) Các vectơ đó trong không gian. $\mathbf{L}$ vuông góc với mặt phẳng chứa $\mathbf{r}$ và $\mathbf{p}$, theo chiều của quy tắc bàn tay phải.
:::

::: definition def:angular-momentum (Mômen động lượng của một hạt)
Một hạt có động lượng $\mathbf{p}$ ở vị trí $\mathbf{r}$ so với một điểm $O$ có **mômen động lượng** đối với $O$ là
$$ \mathbf{L} = \mathbf{r}\times\mathbf{p} = m\,\mathbf{r}\times\mathbf{v} . $$ {#eq:angular-momentum}
Đơn vị SI của nó là $\mathrm{kg\,m^2/s}$.
:::

Tích có hướng (math3:A1, Chương 1) cho $\mathbf{L}$ một độ lớn và một hướng. Độ lớn của nó là
$$ L = r p \sin\phi = r_\perp\, p , $$ {#eq:l-lever-arm}
trong đó $\phi$ là góc giữa $\mathbf{r}$ và $\mathbf{p}$. Độ dài $r_\perp = r\sin\phi$ là [[lever-arm|cánh tay đòn]] của động lượng: khoảng cách từ $O$ đến đường thẳng mà hạt chuyển động trên đó. Đó cũng là cánh tay đòn của lực ở Chương 8, chỉ khác là động lượng thay cho lực. Khum các ngón tay phải từ $\mathbf{r}$ sang $\mathbf{p}$. Khi đó ngón cái chỉ hướng của $\mathbf{L}$, vuông góc với cả hai vectơ. Một hạt đi quanh $O$ ngược chiều kim đồng hồ khi nhìn từ trên xuống thì có $\mathbf{L}$ hướng lên.

Định nghĩa luôn phải nêu rõ một điểm, vì mômen động lượng đối với điểm này không giống mômen động lượng đối với điểm khác. Khi hạt chuyển động trong mặt phẳng $x$-$y$, $\mathbf{r} = (x, y, 0)$ và $\mathbf{p} = (p_x, p_y, 0)$. Khi đó $\mathbf{L}$ chỉ có thành phần $z$:
$$ L_z = x\,p_y - y\,p_x . $$ {#eq:l-plane}
$L_z$ dương ứng với chuyển động ngược chiều kim đồng hồ quanh $O$, và $L_z$ âm ứng với chuyển động cùng chiều kim đồng hồ.

## Vật không cần quay

Vật trượt ở đầu mục chuyển động thẳng với vận tốc không đổi. Nó có mômen động lượng đối với cái cột không? Cánh tay đòn của nó đối với cột là khoảng cách $d$ từ cột đến đường chuyển động, và khoảng cách đó không đổi. Vậy $L = d\,p$, và độ lớn cũng như hướng của $\mathbf{L}$ giữ nguyên trên suốt đường thẳng. @fig:l-straight-line cho thấy ý nghĩa của điều này. Đoạn thẳng nối $O$ với vật trượt quét nên các tam giác. Trong những khoảng thời gian bằng nhau, vật đi được những quãng đường bằng nhau trên đường thẳng, nên mọi tam giác có cùng đáy và cùng chiều cao $d$. Vậy các tam giác có diện tích bằng nhau.

::: figure fig:l-straight-line {fig=m1-09-l-straight-line width=1 interactive=l-straight-line}
Một vật trượt chuyển động thẳng với vận tốc không đổi, cách điểm $O$ một khoảng $d$. Các vị trí của nó sau bốn khoảng thời gian bằng nhau được đánh dấu. Đoạn thẳng từ $O$ đến vật trượt quét nên bốn tam giác có cùng đáy và cùng chiều cao $d$, nên chúng có diện tích bằng nhau. Trên trang web, bạn kéo vật trượt dọc theo đường thẳng, tam giác và giá trị của $L = d\,p$ thay đổi theo: $L$ giữ nguyên.
:::

Như vậy, một vật không cần quay mới có mômen động lượng. Nó chỉ cần đi qua điểm đó ở một khoảng cách nào đó. Đối với một điểm nằm trên đường chuyển động, cánh tay đòn bằng không, và $\mathbf{L}$ cũng bằng không.

Các tam giác trên @fig:l-straight-line chứa một quy luật đúng với mọi chuyển động. Trong một khoảng thời gian ngắn $\mathrm{d}t$, hạt dời đi $\mathbf{v}\,\mathrm{d}t$. Đoạn thẳng từ $O$ quét nên một tam giác mảnh có hai cạnh $\mathbf{r}$ và $\mathbf{v}\,\mathrm{d}t$. Diện tích của nó bằng một nửa diện tích hình bình hành dựng trên hai cạnh đó, $\mathrm{d}A = \tfrac12\lvert\mathbf{r}\times\mathbf{v}\rvert\,\mathrm{d}t$. Theo @eq:angular-momentum,
$$ \frac{\mathrm{d}A}{\mathrm{d}t} = \frac{L}{2m} . $$ {#eq:area-rate}
Tốc độ quét diện tích của đoạn thẳng từ $O$ bằng mômen động lượng đối với $O$ chia cho $2m$. @fig:area-swept vẽ tam giác mảnh đó trên một đường cong. Khi $L$ không đổi, đoạn thẳng [quét được những diện tích bằng nhau trong những khoảng thời gian bằng nhau]{.idx key="định luật diện tích!từ mômen động lượng"}. Kepler đã tìm ra quy luật này cho các hành tinh, như Chương 12 trình bày ([[law-of-areas>|định luật diện tích]]).

::: figure fig:area-swept {fig=m1-09-area-swept width=0.8}
Một hạt trên đường cong dời đi $\mathbf{v}\,\mathrm{d}t$ trong khoảng thời gian ngắn $\mathrm{d}t$. Đoạn thẳng từ $O$ quét nên tam giác mảnh được tô đậm, có hai cạnh $\mathbf{r}$ và $\mathbf{v}\,\mathrm{d}t$. Diện tích của nó là $\tfrac12\lvert\mathbf{r}\times\mathbf{v}\rvert\,\mathrm{d}t = (L/2m)\,\mathrm{d}t$.
:::

::: example ex:earth-orbital-l (Mômen động lượng của Trái Đất trên quỹ đạo)
Trái Đất, khối lượng $M_\mathrm{E} = \qty{5.97e24}{kg}$, chuyển động quanh Mặt Trời trên một quỹ đạo gần tròn bán kính $r = \const[4]{au}$ với tốc độ $v = \qty{29.78}{km/s}$. Tìm mômen động lượng của nó đối với Mặt Trời.

*Ước lượng.* Làm tròn khối lượng thành $\qty{6e24}{kg}$ và tốc độ thành $\qty{3e4}{m/s}$. Khi đó $L \approx \qty{6e24}{kg}\times\qty{3e4}{m/s}\times\qty{1}{au} \approx \qty{3e40}{kg m^2/s}$.

*Lời giải.* Trên đường tròn, vận tốc vuông góc với bán kính, nên $\phi = 90^\circ$ và $L = M_\mathrm{E} v r$:
$$ L = M_\mathrm{E} v r = \qty{5.97e24}{kg}\times\qty{2.978e4}{m/s}\times\qty{1}{au} = \qty{2.66e40}{kg m^2/s} . $$
Nhìn xuống mặt phẳng quỹ đạo từ phía bắc, Trái Đất chuyển động ngược chiều kim đồng hồ. Vậy $\mathbf{L}$ hướng về phía bắc của mặt phẳng đó.

*Kiểm tra.* Đơn vị là kg nhân m/s nhân m, tức là $\mathrm{kg\,m^2/s}$. Quỹ đạo là một elip có $e = 0{,}017$, và công thức chính xác ở Chương 12 cho cùng giá trị đến ba chữ số.
:::

## Mômen lực làm thay đổi mômen động lượng

Chương 5 đã chỉ ra rằng lực làm thay đổi động lượng, $\mathrm{d}\mathbf{p}/\mathrm{d}t = \mathbf{F}$. Chương 8 đã định nghĩa [[torque|mômen lực]] của một lực $\mathbf{F}$ tác dụng tại điểm $\mathbf{r}$ đối với $O$: $\boldsymbol{\tau} = \mathbf{r}\times\mathbf{F}$. Mômen lực làm thay đổi mômen động lượng theo cùng một cách.

::: derivation der:torque-angular-momentum (Tốc độ biến thiên của mômen động lượng)
Một hạt khối lượng $m$ chuyển động trong một hệ quy chiếu quán tính dưới tác dụng của hợp lực $\mathbf{F}$. Xét mômen động lượng của nó đối với một điểm $O$ đứng yên trong hệ quy chiếu, $\mathbf{L} = \mathbf{r}\times m\mathbf{v}$. Lấy đạo hàm theo quy tắc đạo hàm của tích có hướng (math3:N2, Chương 3). Quy tắc này giữ nguyên thứ tự các thừa số, vì $\mathbf{a}\times\mathbf{b} = -\mathbf{b}\times\mathbf{a}$:
$$ \frac{\mathrm{d}\mathbf{L}}{\mathrm{d}t} = \frac{\mathrm{d}\mathbf{r}}{\mathrm{d}t}\times m\mathbf{v} + \mathbf{r}\times m\frac{\mathrm{d}\mathbf{v}}{\mathrm{d}t} . $$
$O$ đứng yên, nên $\mathrm{d}\mathbf{r}/\mathrm{d}t = \mathbf{v}$. Số hạng thứ nhất là $\mathbf{v}\times m\mathbf{v}$, tích có hướng của hai vectơ song song, nên bằng không. Trong số hạng thứ hai, $m\,\mathrm{d}\mathbf{v}/\mathrm{d}t = \mathbf{F}$ theo định luật 2 Newton. Vậy
$$ \frac{\mathrm{d}\mathbf{L}}{\mathrm{d}t} = \mathbf{r}\times\mathbf{F} = \boldsymbol{\tau} . $$ {#eq:torque-angular-momentum}
:::

::: lean der:torque-angular-momentum
Lean kiểm tra @eq:torque-angular-momentum cho một chất điểm có khối lượng $m$ chuyển động trên một đường $\mathbf{r}(t)$ khả vi hai lần trong không gian, với $O$ đứng yên trong một hệ quy chiếu quán tính. Tại mỗi thời điểm $t$, đạo hàm của $\mathbf{L} = \mathbf{r}\times m\mathbf{v}$ là $\mathbf{r}\times m\mathbf{a}$. Khi chất điểm tuân theo định luật 2 Newton, $m\mathbf{a} = \mathbf{F}$, đạo hàm này là mômen lực $\mathbf{r}\times\mathbf{F}$.
:::

Ta gọi @eq:torque-angular-momentum là **định lí mômen động lượng**: mômen lực đối với một điểm cố định bằng tốc độ biến thiên của mômen động lượng đối với chính điểm đó. Định lí không chứa vật lí mới. Nó là định luật 2 Newton, được nhân có hướng với $\mathbf{r}$ từ bên trái. Nhưng nó đưa định luật 2 về một dạng phù hợp với chuyển động quay, như @fig:torque-changes-l cho thấy. Trong một khoảng thời gian ngắn $\mathrm{d}t$, mômen lực cộng thêm vectơ nhỏ $\mathrm{d}\mathbf{L} = \boldsymbol{\tau}\,\mathrm{d}t$ vào $\mathbf{L}$. Mômen lực cùng chiều với $\mathbf{L}$ làm $\mathbf{L}$ dài ra. Mômen lực vuông góc với $\mathbf{L}$ làm $\mathbf{L}$ quay mà không đổi độ lớn. Mục 9.4 dùng trường hợp thứ hai này để giải thích bánh xe ở @fig:predict-wheel.

::: figure fig:torque-changes-l {fig=m1-09-torque-changes-l width=1}
Trong mỗi khoảng thời gian ngắn, mômen lực cộng $\mathrm{d}\mathbf{L} = \boldsymbol{\tau}\,\mathrm{d}t$ vào $\mathbf{L}$, giống như lực cộng $\mathbf{F}\,\mathrm{d}t$ vào động lượng. (a) Mômen lực cùng chiều $\mathbf{L}$ làm $\mathbf{L}$ dài ra: hạt quay nhanh hơn. (b) Mômen lực ngược chiều $\mathbf{L}$ làm nó ngắn lại. (c) Mômen lực vuông góc với $\mathbf{L}$ làm $\mathbf{L}$ quay và, đến bậc nhất theo $\mathrm{d}t$, giữ nguyên độ lớn.
:::

Có hai điều kiện của phép chứng minh cần lưu ý. Điểm $O$ đứng yên trong một hệ quy chiếu quán tính, và mômen lực cùng mômen động lượng được lấy đối với cùng một điểm. Mục 9.2 chỉ ra rằng khối tâm của một vật là một điểm thứ hai mà định lí vẫn đúng, ngay cả khi khối tâm có gia tốc. Với các điểm chuyển động khác, định lí có thêm một số hạng.

## Lực xuyên tâm

Một lực luôn hướng dọc theo đường thẳng từ hạt đến $O$ thì không có cánh tay đòn đối với $O$. Mômen của nó đối với $O$ bằng không, vì $\mathbf{r}\times\mathbf{F} = \mathbf{0}$ khi $\mathbf{F}$ song song với $\mathbf{r}$. Vậy mômen động lượng đối với $O$ giữ nguyên. Lực hút của Mặt Trời lên một hành tinh và lực kéo của sợi dây lên một quả bóng quay quanh một cái đinh cố định là những lực như vậy. Chương 12 gọi chúng là [lực xuyên tâm]{.idx key="lực xuyên tâm!và mômen động lượng"} và rút ra kết quả này cho chúng ở @der:angular-momentum-conservation. Vì $\mathbf{L}$ cố định và $\mathbf{r}$ luôn vuông góc với $\mathbf{L}$, quỹ đạo nằm trong một mặt phẳng. Vì $L$ không đổi, đoạn thẳng từ Mặt Trời quét được những diện tích bằng nhau trong những khoảng thời gian bằng nhau, theo @eq:area-rate. @fig:kepler-areas-teaser cho thấy các diện tích bằng nhau trên quỹ đạo của một sao chổi.

::: figure fig:kepler-areas-teaser {fig=m1-09-kepler-areas-teaser width=1}
Quỹ đạo của sao chổi Halley, vẽ theo đúng tỉ lệ từ các tham số quỹ đạo, với các vị trí của nó sau mười hai khoảng thời gian bằng nhau. Mỗi hình quạt tô đậm được quét trong cùng một khoảng thời gian, và các hình quạt có diện tích bằng nhau: dài và mảnh khi xa Mặt Trời, ngắn và rộng khi gần Mặt Trời. Ở điểm gần nhất, sao chổi chuyển động nhanh gấp khoảng 61 lần so với ở điểm xa nhất. Chương 12 rút ra hình dạng của quỹ đạo.
:::

::: example ex:halley-speeds (Điểm nhanh nhất và điểm chậm nhất của một sao chổi)
[Sao chổi Halley]{.idx key="sao chổi!Halley"} đến cách Mặt Trời $r_\mathrm{p} = \qty{0.575}{au}$ ở điểm gần nhất và ra xa đến $r_\mathrm{a} = \qty{35.3}{au}$ ở điểm xa nhất [@sbdb2026]. Ở điểm gần nhất, nó chuyển động nhanh gấp bao nhiêu lần so với ở điểm xa nhất?

*Ước lượng.* Sao chổi đến gần Mặt Trời hơn khoảng 60 lần, nên nó chuyển động nhanh hơn khoảng 60 lần.

*Lời giải.* Ở điểm gần nhất và điểm xa nhất, sao chổi chuyển động vuông góc với đường thẳng nối nó với Mặt Trời, nên $\phi = 90^\circ$ và $L = m r v$. Lực hút của Mặt Trời là lực xuyên tâm, nên $L$ ở hai điểm bằng nhau:
$$ m\,r_\mathrm{p}v_\mathrm{p} = m\,r_\mathrm{a}v_\mathrm{a} , \qquad \frac{v_\mathrm{p}}{v_\mathrm{a}} = \frac{r_\mathrm{a}}{r_\mathrm{p}} = \frac{35.3}{0.575} = 61.4 . $$
*Kiểm tra.* Tỉ số không có đơn vị, và khối lượng của sao chổi bị triệt tiêu. Năng lượng ở Chương 12 cho chính các tốc độ, $\qty{55.1}{km/s}$ và $\qty{0.898}{km/s}$, và tỉ số của chúng là 61,4.
:::

Định luật bảo toàn mômen động lượng cho tỉ số các tốc độ, nhưng không cho chính các tốc độ. Để tìm chúng, bạn cần một định luật bảo toàn thứ hai, năng lượng ở Chương 6, và biểu thức của lực.

::: check chk:l-particle
1. Một quả bóng $\qty{0.20}{kg}$ chuyển động với tốc độ $\qty{3.0}{m/s}$ theo chiều $+x$ dọc theo đường thẳng $y = \qty{2.0}{m}$. Tìm $\mathbf{L}$ đối với gốc tọa độ, và đối với điểm $(0, \qty{2.0}{m}, 0)$.
2. Một hạt chuyển động trên đường tròn bán kính $r$ với tốc độ không đổi $v$. Độ lớn mômen động lượng của nó đối với tâm bằng bao nhiêu? Đối với một điểm trên đường tròn, $L$ bằng bao nhiêu khi hạt ở đầu kia của đường kính?
3. Một hòn đá buộc vào sợi dây quay trên một đường tròn nằm ngang quanh một cái đinh. Bạn để sợi dây trượt quanh đinh và kéo từ từ, sao cho bán kính giảm một nửa. Tốc độ thay đổi bao nhiêu lần?
4. Chứng tỏ rằng đơn vị $\mathrm{kg\,m^2/s}$ của mômen động lượng cũng là $\mathrm{J\,s}$.
:::
