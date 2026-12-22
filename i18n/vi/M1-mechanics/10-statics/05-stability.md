---
title: Tính bền của cân bằng
source: content/M1-mechanics/10-statics/05-stability.md
source_hash: "31ffc517"
translator: agent:m1ch10
reviewed_by: ""
---

Một vật đang cân bằng có thể mất cân bằng chỉ vì một cú đẩy nhẹ. Cây bút chì dựng trên đầu nhọn thì đổ; cũng cây bút chì đó đặt nằm thì lăn một chút rồi dừng; cái hộp bị nghiêng một chút thì ngả trở lại. Ba phương trình của @eq:three-equations không phân biệt được các trường hợp này, vì chúng chỉ mô tả vị trí cân bằng, không mô tả các vị trí lân cận. Để biết điều gì xảy ra sau cú đẩy, hãy xét năng lượng, như trong @sec:energy-diagrams.

## Năng lượng của trọng tâm

Trong một trường đều, thế năng của một vật là $U = Mgy_\mathrm{cg}$, trong đó $y_\mathrm{cg}$ là độ cao của trọng tâm: tổng các $m_i g y_i$ của các phần bằng $Mg$ nhân với độ cao trung bình. Vì vậy, khi bạn làm nghiêng một vật, giản đồ năng lượng của nó là đồ thị độ cao của trọng tâm theo góc nghiêng. Vị trí cân bằng là điểm mà tại đó đồ thị này nằm ngang.

::: definition def:stability-of-equilibrium (Tính bền của cân bằng)
**Tính bền của cân bằng** cho biết điều gì xảy ra với một vật sau một cú đẩy nhỏ. Cân bằng là bền nếu vật trở về phía vị trí cân bằng, [không bền]{.idx key="cân bằng!không bền"} nếu vật đi ra xa nó, và [phiếm định]{.idx key="cân bằng!phiếm định"} nếu vật ở yên tại vị trí mới. Với một vật rắn trong một trường đều, độ cao của trọng tâm quyết định điều này. Cân bằng là bền khi độ cao này có cực tiểu, không bền khi nó có cực đại, và phiếm định khi nó không thay đổi.
:::

Hình nón đứng trên đáy thì cân bằng bền, vì hễ nghiêng là trọng tâm bị nâng lên. Hình nón dựng trên đỉnh thì cân bằng không bền, vì hễ nghiêng là trọng tâm hạ xuống. Hình nón nằm trên mặt bên thì cân bằng phiếm định: nó lăn, còn trọng tâm vẫn ở nguyên một độ cao. Đây là ba trường hợp của @sec:energy-diagrams, với độ cao của trọng tâm đóng vai trò thế năng.

## Góc lật của một cái hộp

Một cái hộp có chiều rộng $b$ và chiều cao $h$, với trọng tâm ở tâm, đứng trên sàn. Làm nghiêng nó một góc $\phi$ quanh cạnh dưới bên phải, như @fig:stability-energy cho thấy. Trọng tâm cách cạnh đó một khoảng $\tfrac12\sqrt{b^2 + h^2}$, trên một đường hợp với phương thẳng đứng một góc $\arctan(b/h)$ khi $\phi = 0$. Vậy độ cao của nó là
$$ y_\mathrm{cg}(\phi) = \frac{h}{2}\cos\phi + \frac{b}{2}\sin\phi . $$
Tại $\phi = 0$ hệ số góc của đồ thị này là $b/2 > 0$: nghiêng đi một chút thì trọng tâm được nâng lên, và hộp ngả trở lại. Độ cao tăng cho đến khi trọng tâm nằm ngay phía trên cạnh, rồi giảm. Hộp lật khi bạn làm nó nghiêng quá điểm đó.

::: definition def:tipping-angle (Góc lật)
**Góc lật** của một vật đứng trên một mặt nằm ngang là độ nghiêng mà tại đó trọng tâm của nó nằm ngay phía trên cạnh mà nó quay quanh. Với một cái hộp có chiều rộng $b$ và chiều cao $h$ và có trọng tâm ở tâm,
$$ \tan\phi_\text{tip} = \frac{b}{h} . $$ {#eq:tipping-angle}
:::

::: figure fig:stability-energy {fig=m1-10-stability-energy width=1 interactive=stability-energy}
Một cái hộp có chiều rộng $b = \qty{0.40}{m}$ và chiều cao $h = \qty{0.80}{m}$ được làm nghiêng quanh cạnh dưới bên phải. (a) Cái hộp ở các độ nghiêng $0^\circ$, $15^\circ$ và $26{,}6^\circ$, với trọng tâm của nó và đường thẳng đứng đi qua trọng tâm. (b) Độ cao của trọng tâm theo độ nghiêng. Nó tăng từ $\qty{0.40}{m}$ đến cực đại $\qty{0.447}{m}$ tại góc lật $\phi_\text{tip} = 26{,}6^\circ$, rồi giảm. Bên trái cực đại, cái hộp trở lại; bên phải cực đại, cái hộp đổ. Trên trang web, bạn làm nghiêng cái hộp.
:::

Để trọng tâm lên đến điểm cao nhất, cú đẩy phải cung cấp đủ năng lượng vượt qua hàng rào $Mg\,(\tfrac12\sqrt{b^2 + h^2} - \tfrac12 h)$. Hộp rộng và thấp có góc lật lớn và hàng rào cao. Hộp cao và hẹp có góc lật nhỏ, và chỉ một cú đẩy nhẹ cũng làm nó lật. Góc lật chỉ phụ thuộc vào hình dạng, không phụ thuộc vào khối lượng. Hàng rào tăng theo khối lượng, nên một cái hộp nặng cần một cú đẩy lớn hơn để lật, nhưng nó lật ở cùng một góc.

Quy tắc này đúng với mọi vật. **Mặt chân đế** của một vật là phần diện tích trên mặt đất nằm bên trong đường bao quanh các điểm tiếp xúc của nó. Với một cái hộp, đó là diện tích mặt đáy của nó, với một cái ghế đẩu là tam giác tạo bởi các chân của nó, và với một người là phần diện tích của hai bàn chân và mặt đất giữa chúng. Một vật trên một mặt nằm ngang còn đứng vững khi đường thẳng đứng đi qua trọng tâm của nó còn đi qua bên trong mặt chân đế. Nó lật khi đường này vượt qua cạnh, và góc mà tại đó điều này xảy ra là góc lật của nó. Một người xách một cái túi nặng ở một tay thì nghiêng người về phía bên kia để giữ đường này ở bên trong mặt chân đế. Một robot đi bộ chậm giữ điểm nằm dưới trọng tâm của nó ở bên trong diện tích của bàn chân đang đặt trên mặt đất.

::: example ex:bus-tipping (Góc lật của một chiếc xe buýt)
Một chiếc xe buýt có trọng tâm ở cao $\qty{1.2}{m}$ so với mặt đường, ở giữa các bánh xe, và vệt bánh xe, tức khoảng cách giữa các bánh bên trái và bên phải, là $\qty{2.5}{m}$. Đặt trên một bệ nghiêng sang bên, xe lật ở góc nào?

*Lời giải.* Chiếc xe buýt quay quanh đường tiếp xúc của các bánh xe phía thấp, cách trọng tâm của nó $\qty{1.25}{m}$ theo phương ngang. Cũng như cái hộp, nó lật khi trọng tâm nằm phía trên đường đó: $\tan\phi_\text{tip} = 1{,}25/1{,}2 = 1{,}04$, nên $\phi_\text{tip} = 46^\circ$. Một chiếc xe buýt thật lật ở một góc nhỏ hơn. Lò xo và lốp xe để cho thân xe ngả về phía thấp, và trọng tâm dịch về phía cạnh. Vì lí do này, xe buýt được thử trên một bệ như vậy. Hàng hóa trên nóc xe nâng trọng tâm lên và làm giảm góc lật. @fig:tipping-angle (b) cho thấy chiếc xe buýt ở góc lật của nó.
:::

::: figure fig:tipping-angle {fig=m1-10-tipping-angle width=1}
Ba vật ở góc lật của chúng, mỗi vật có trọng tâm nằm ngay phía trên cạnh của mặt đáy. (a) Cái hộp ở @fig:stability-energy, $26{,}6^\circ$. (b) Chiếc xe buýt ở @ex:bus-tipping, $46^\circ$. (c) Tháp Pisa xem như một vật rắn trên nền cứng, với trọng tâm ở cao $\qty{22.6}{m}$ và mặt đáy rộng $\qty{19.6}{m}$, $23^\circ$. Các hình nhỏ không cùng tỉ lệ.
:::

## Một chồng sách

Bạn có thể xếp sách thành chồng sao cho cuốn trên cùng nhô ra quá mép bàn. Với mỗi cuốn sách, trọng tâm chung của tất cả các cuốn ở trên phải nằm phía trên mặt của nó, và trọng tâm của cả chồng phải nằm phía trên mặt bàn. Hãy tính từ trên xuống, như trong ví dụ sau.

::: example ex:book-stack (Độ nhô của một chồng sách)
Bạn có bốn cuốn sách giống nhau dài $\ell = \qty{20}{cm}$. Cuốn trên cùng có thể nhô ra quá mép bàn bao xa?

*Lời giải.* Gọi cuốn trên cùng là cuốn 1. Tại giới hạn, mỗi nhóm $k$ cuốn trên cùng có trọng tâm tại mép của cuốn $k + 1$ ở dưới nó, hoặc của mặt bàn khi $k = 4$. Cuốn 1 nhô ra $\ell/2$ quá cuốn 2. Hai cuốn trên cùng có trọng tâm tại mép của cuốn 3. Đặt gốc tọa độ ở đó. Cuốn 1 có tâm tại $x_1$, cuốn 2 tại $x_2 = x_1 - \ell/2$, và $(x_1 + x_2)/2 = 0$ cho $x_2 = -\ell/4$: cuốn 2 nhô ra $\ell/4$ quá cuốn 3. Theo cách tương tự, cuốn $k$ nhô ra $\ell/(2k)$ quá cuốn sách hoặc mặt bàn ở dưới nó. Lí do là $k - 1$ cuốn có trọng tâm tại mép và một cuốn có tâm nằm vào trong $\ell/2$ phải có trọng tâm chung tại mép mới. Tổng [độ nhô]{.idx} là
$$ \frac{\ell}{2}\left(1 + \frac12 + \frac13 + \frac14\right) = \frac{\ell}{2} \times 2.083 = 1.04\,\ell = \qty{21}{cm} . $$
Với bốn cuốn sách, cuốn trên cùng nằm ra ngoài mép bàn một đoạn dài hơn chính chiều dài của nó. Trong thực tế bạn để lại vài milimét dự trữ ở mỗi cuốn.
:::

Với $n$ cuốn sách, độ nhô là $\tfrac{\ell}{2}\sum_{k=1}^{n} 1/k$. Tổng này tăng không giới hạn khi $n$ tăng, nhưng tăng chậm, giống như $\ln n$ (math3:N1, Chương 4). Vì vậy chồng sách đủ cao thì nhô ra xa bao nhiêu cũng được, nhưng một độ nhô $2\ell$ cần $31$ cuốn sách.

## Tháp Pisa

[Tháp Pisa]{.idx} là một tòa tháp xây bằng đá cao gần $\qty{60}{m}$, trên một móng hình vành khuyên đường kính $\qty{19.6}{m}$. Tháp được khởi công năm 1173, bắt đầu nghiêng ngay trong khi xây, và độ nghiêng tăng dần trong tám thế kỉ. Năm 1993 tòa tháp nặng $\qty{142}{MN}$, trọng tâm của nó ở cao $\qty{22.6}{m}$ so với móng, và nó nghiêng $5{,}5^\circ$ [@burland2009]. Nếu là một vật rắn trên nền cứng, nó sẽ lật ở $\arctan(9{,}8/22{,}6) = 23^\circ$, như @fig:tipping-angle (c) cho thấy. Thế nhưng năm 1990 tòa tháp phải đóng cửa, vì độ nghiêng tăng mỗi năm một nhanh và nền móng đã gần bị phá hủy [@burland2009]. Đất dưới tòa tháp là sét mềm và bùn. Khi tòa tháp nghiêng, áp suất dưới phía nam của nó tăng, đất ở đó lún xuống, và tòa tháp nghiêng thêm. Các kĩ sư gọi đây là sự mất ổn định do nghiêng. Mô hình vật rắn của chương này đặt giới hạn ở $23^\circ$; đất đặt giới hạn thấp hơn nhiều, chỉ cao hơn một chút so với độ nghiêng mà tòa tháp đã đạt tới. @fig:pisa-tower cho thấy tòa tháp, trọng tâm và mặt đáy của nó, và @lab:leaning-tower tính tiếp với các con số này.

::: figure fig:pisa-tower {fig=m1-10-pisa-tower width=1}
Tháp Pisa trong mặt phẳng của độ nghiêng, theo các giá trị đã công bố [@burland2009]. (a) Tòa tháp nghiêng $5{,}5^\circ$, như năm 1993, với trọng tâm ở cao $\qty{22.6}{m}$ so với móng và lệch $\qty{2.2}{m}$ về phía nam so với tâm của mặt đáy, mặt đáy rộng $\qty{19.6}{m}$. (b) Độ nghiêng $23^\circ$ mà tại đó một tòa tháp cứng trên nền cứng sẽ lật. Khi đó đường thẳng đứng đi qua trọng tâm đi qua mép phía nam của mặt đáy.
:::

::: check chk:stability
1. Một cây bút chì tròn đứng trên đầu bằng, nằm trên thân, hoặc dựng trên đầu nhọn. Cân bằng nào là bền, cân bằng nào là phiếm định và cân bằng nào là không bền?
2. Một cái hộp rộng $\qty{0.30}{m}$ và cao $\qty{0.90}{m}$. Góc lật của nó là bao nhiêu? Góc này có thay đổi không nếu bạn đổ cát đầy cái hộp?
3. Một người đứng với hai bàn chân chụm lại, rồi với hai bàn chân dạng ra. Tư thế nào có mặt chân đế lớn hơn, và vì sao một người trên chiếc xe buýt đang chạy đứng dạng hai chân?
4. Năm cuốn sách giống nhau dài $\ell$ được xếp như ở @ex:book-stack. Độ nhô lớn nhất là bao nhiêu?
:::
