---
title: Các mode của phân tử
source: content/M3-analytical-mechanics/06-small-oscillations/04-sml-molecule.md
source_hash: "646c22fe"
translator: agent:m1ch12
reviewed_by: ""
---

Tyndall thấy rằng cacbon điôxit chặn nhiệt hồng ngoại, còn ôxi và nitơ để nó đi qua. Các phương pháp của chương này giải thích cả hai nửa của kết quả đó. Phân tử là vài khối lượng ở gần vị trí cân bằng, và hàm Lagrange của nó chính là hàm Lagrange của @sec:sml-linearize. Các mode cho biết phân tử có thể rung ở những tần số nào, và chuyển động của các điện tích trong mỗi mode cho biết ánh sáng có làm nó rung được hay không. F3 đã tìm hai dao động co giãn của CO$_2$ từ mô hình trên một đường thẳng. Mục này đếm các mode của phân tử bất kì, thêm dao động uốn, và hỏi những mode nào hấp thụ ánh sáng.

## Đếm các dao động

Phân tử gồm $N$ nguyên tử có $3N$ tọa độ, mỗi nguyên tử ba tọa độ, nên $\mathsf{M}$ và $\mathsf{K}$ có $3N$ hàng. Nhưng phân tử tự do có những dạng không tốn năng lượng. Nếu mọi nguyên tử cùng dời đi một bước như nhau thì không liên kết nào đổi độ dài và không góc nào thay đổi, nên $U$ giữ nguyên. Điều đó cũng đúng khi cả phân tử quay một góc nhỏ. Mỗi dạng như vậy có $\mathsf{K}\mathbf{a} = \mathbf{0}$, do đó $\omega = 0$: đó là [[zero-mode]], như F3 đã thấy với mô hình trên một đường thẳng. Có ba phép dời, mỗi phép dọc theo một trục, và ba phép quay, mỗi phép quanh một trục.

Các mode còn lại là dao động. **Số mode dao động** của phân tử gồm $N$ nguyên tử là

$$ 3N - 6 \text{ nếu phân tử không thẳng,} \qquad 3N - 5 \text{ nếu phân tử thẳng.} $$ {#eq:sml-count}

Phân tử thẳng có ít hơn một phép quay. Nếu các nguyên tử là những điểm nằm trên trục, phép quay quanh chính trục của phân tử không dời nguyên tử nào, nên đó hoàn toàn không phải là chuyển động. Nước có $N = 3$ và có dạng gấp khúc, nên có ba dao động. Cacbon điôxit có $N = 3$ và có dạng thẳng, nên có bốn. Phân tử nitơ có $N = 2$ và một dao động, là dao động co giãn của liên kết. Nguyên tử argon có ba phép dời và không có dao động nào. @fig:sml-count phân loại chín chuyển động của CO$_2$.

::: figure fig:sml-count {fig=m3-06-count width=1}
Chín cách chuyển động của phân tử CO$_2$, mỗi nguyên tử ba cách. Hàng trên: ba phép dời cả phân tử. Hàng giữa: hai phép quay quanh hai trục cắt ngang phân tử, và phép quay quanh chính trục của phân tử, phép này không dời nguyên tử nào. Hàng dưới: bốn dao động, gồm dao động co giãn đối xứng, dao động co giãn phản đối xứng và hai dao động uốn vuông góc với nhau.
:::

Hai dao động uốn có cùng tần số, vì nhìn từ phía nào quanh trục thì phân tử cũng như nhau. Một dao động uốn nằm trong mặt phẳng trang giấy, dao động kia nằm ngoài mặt phẳng đó. Hai mode có tần số bằng nhau được gọi là suy biến. Mọi tổng của hai mode đó lại là một mode, nên dao động uốn trong mặt phẳng bất kì đi qua trục là một mode, và dao động uốn có mặt phẳng quay quanh trục cũng vậy.

## Dao động uốn

F3 đã tìm các dao động co giãn từ những lò xo đặt dọc theo đường thẳng. Dao động uốn cần một loại lò xo khác, chống lại sự thay đổi của góc ở nguyên tử cacbon. Cho ba nguyên tử nằm trên trục $x$, cách nhau một khoảng $l$, và cho chúng dời theo phương vuông góc với trục các đoạn $y_1$, $y_2$ và $y_3$, tất cả trong cùng một mặt phẳng (@fig:sml-bend). Góc mà phân tử bị uốn ở nguyên tử cacbon là

$$ \delta = \frac{y_1 - y_2}{l} + \frac{y_3 - y_2}{l} = \frac{y_1 - 2y_2 + y_3}{l} $$

khi các độ lệch nhỏ, và thế năng đơn giản nhất là $U = \tfrac12\kappa\delta^2$. Hằng số $\kappa$ là độ cứng của góc, tính bằng jun trên radian bình phương.

::: figure fig:sml-bend {fig=m3-06-bend width=0.85}
Dao động uốn của CO$_2$. (a) Các nguyên tử dời vuông góc với đường thẳng các đoạn $y_1$, $y_2$ và $y_3$, và đường thẳng bị gập một góc $\delta$ ở nguyên tử cacbon. (b) Dạng của dao động uốn: cả hai nguyên tử ôxi dời về một phía, còn nguyên tử cacbon dời về phía kia, xa gấp $2m_\mathrm{O}/m_\mathrm{C}$ lần. Khối tâm đứng yên và phân tử không quay.
:::

::: derivation der:sml-bend (Tần số của dao động uốn)
Ma trận khối lượng có $m_\mathrm{O}$, $m_\mathrm{C}$ và $m_\mathrm{O}$ trên đường chéo. Với $\mathbf{v} = (1, -2, 1)$, góc là $\delta = \mathbf{v}^\mathsf{T}\mathbf{y}/l$, nên
$$ U = \frac{\kappa}{2l^2}\,(\mathbf{v}^\mathsf{T}\mathbf{y})^2 , \qquad \mathsf{K} = \frac{\kappa}{l^2}\,\mathbf{v}\mathbf{v}^\mathsf{T} . $$
Mọi dạng có $\mathbf{v}^\mathsf{T}\mathbf{y} = 0$ đều có $\mathsf{K}\mathbf{y} = \mathbf{0}$. Phép dời $(1, 1, 1)$ và phép quay $(1, 0, -1)$ là hai dạng như vậy, chính là hai mode không trong mặt phẳng này. Dao động uốn trực giao với cả hai, với trọng số $\mathsf{M}$. Phép quay cho $m_\mathrm{O}(a_1 - a_3) = 0$, nên $\mathbf{a} = (1, c, 1)$. Phép dời cho $2m_\mathrm{O} + m_\mathrm{C}c = 0$, nên $c = -2m_\mathrm{O}/m_\mathrm{C}$. Khi đó $\mathbf{v}^\mathsf{T}\mathbf{a} = 2(1 + 2m_\mathrm{O}/m_\mathrm{C})$, và @eq:sml-quotient cho
$$ \omega_\mathrm{b}^2 = \frac{(\kappa/l^2)\cdot 4(1 + 2m_\mathrm{O}/m_\mathrm{C})^2}{2m_\mathrm{O}(1 + 2m_\mathrm{O}/m_\mathrm{C})} = \frac{2\kappa}{m_\mathrm{O}l^2}\left(1 + \frac{2m_\mathrm{O}}{m_\mathrm{C}}\right) . $$ {#eq:sml-bend}
:::

Dao động uốn có dạng $(1, -2m_\mathrm{O}/m_\mathrm{C}, 1)$, giống dao động co giãn phản đối xứng, nhưng theo phương vuông góc với đường thẳng thay vì dọc theo nó. Hai tần số cũng có chung thừa số chứa các khối lượng. F3 đã tìm được $\omega_\mathrm{a}^2 = (k/m_\mathrm{O})(1 + 2m_\mathrm{O}/m_\mathrm{C})$, nên

$$ \frac{\omega_\mathrm{b}^2}{\omega_\mathrm{a}^2} = \frac{2\kappa}{kl^2} , $$ {#eq:sml-bend-ratio}

hoàn toàn không chứa khối lượng. Các số sóng đo được, 667 và \qty{2349}{cm^-1} [@herzberg1945; @cccbdb2022], cho $\omega_\mathrm{b}^2/\omega_\mathrm{a}^2 = (667/2349)^2 = 0{,}0806$. Vậy $\kappa/l^2 = 0{,}040k$. Một lực đẩy ngang lên nguyên tử ôxi gặp một lò xo mềm hơn liên kết khoảng 25 lần, và đó là lí do dao động uốn có tần số thấp nhất trong ba dao động.

Giờ câu hỏi dự đoán đã có lời giải. Đặt cacbon-13 vào giữa thì $m_\mathrm{C}$ tăng từ 12,000 lên \qty{13.003}{u}. Dao động co giãn đối xứng không làm nguyên tử cacbon chuyển động, nên tần số của nó giữ nguyên. Dao động co giãn phản đối xứng và dao động uốn đều mang thừa số $1 + 2m_\mathrm{O}/m_\mathrm{C}$, thừa số này giảm từ 3,666 xuống 3,460. Cả hai tần số giảm theo hệ số $\sqrt{3{,}460/3{,}666} = 0{,}9715$. Vậy hai trong ba dải dịch chuyển, và chúng dịch cùng một tỉ lệ. F3 đã so sánh dao động co giãn phản đối xứng với kết quả đo trong @exr:eig-co2-isotope, và @exr:sml-isotope-bend làm điều đó cho dao động uốn.

## Những mode nào hấp thụ ánh sáng

Điện trường của ánh sáng hồng ngoại đẩy các điện tích dương và âm của phân tử theo hai hướng ngược nhau. Nó chỉ kích thích được một mode nếu chuyển động của mode đó đưa điện tích từ phía này sang phía kia. Theo ngôn ngữ của E1, mode đó phải làm thay đổi lưỡng cực điện của phân tử. Nếu một mode để nguyên lưỡng cực, điện trường không tác động được vào nó, và ánh sáng ở tần số của mode đó đi qua.

Với CO$_2$, đối xứng quyết định điều này mà không cần con số nào. Trong dao động co giãn đối xứng, hai nguyên tử ôxi tách xa rồi lại gần nhau, và phân tử giữ nguyên qua phép phản xạ gương đổi chỗ hai đầu của nó. Phép phản xạ đó biến một lưỡng cực dọc theo đường thẳng thành lưỡng cực ngược hướng. Vậy một lưỡng cực dọc theo đường thẳng mà không đổi qua phép phản xạ phải bằng không, ở mọi thời điểm của dao động co giãn. Trong dao động co giãn phản đối xứng, nguyên tử cacbon dời về một phía của điểm giữa còn các nguyên tử ôxi dời về phía kia, và đối xứng gương đó mất đi. Trong dao động uốn, nguyên tử cacbon dời ra khỏi đường thẳng, còn các nguyên tử ôxi dời theo hướng ngược lại.

::: figure fig:sml-dipole {fig=m3-06-dipole interactive=sml-co2 width=1}
Điện tích của CO$_2$ trong ba dao động, với điện tích $-\epsilon$ trên mỗi nguyên tử ôxi và $+2\epsilon$ trên nguyên tử cacbon. (a) Dao động co giãn đối xứng: các điện tích chuyển động thành từng cặp triệt tiêu nhau, và lưỡng cực luôn bằng không. (b) Dao động co giãn phản đối xứng: lưỡng cực dao động dọc theo đường thẳng. (c) Dao động uốn: lưỡng cực dao động vuông góc với đường thẳng.
:::

Trong bản động của @fig:sml-dipole, bạn chọn mode và nguyên tử cacbon ở giữa. Với cacbon-13, dao động co giãn phản đối xứng và dao động uốn cùng hạ xuống 2,85 phần trăm, còn dao động co giãn đối xứng ở lại \qty{1333}{cm^-1}.

Một mô hình điện tích đơn giản cho thấy độ lớn. Gán cho mỗi nguyên tử ôxi điện tích $-\epsilon$ và cho nguyên tử cacbon điện tích $+2\epsilon$, để phân tử trung hòa, rồi dời các nguyên tử những bước nhỏ $\mathbf{s}_i$. Lưỡng cực thay đổi một lượng $\sum_i \epsilon_i\mathbf{s}_i$, trong đó $\epsilon_i$ là điện tích của nguyên tử $i$. Với dao động co giãn đối xứng, có các bước $(a, 0, -a)$ dọc theo đường thẳng, lượng này là $-\epsilon a + 0 + \epsilon a = 0$. Với dao động co giãn phản đối xứng, có các bước $(a, ca, a)$, nó là $-2\epsilon a(1 - c) = -2\epsilon a(1 + 2m_\mathrm{O}/m_\mathrm{C})$, dọc theo đường thẳng. Dao động uốn có cùng các bước đó nhưng vuông góc với đường thẳng, nên lượng thay đổi của nó cũng như vậy, theo phương vuông góc với đường thẳng (@fig:sml-dipole). Các mode không chẳng thay đổi gì: phép dời thêm vào $\sum_i \epsilon_i = 0$ lần bước dời, còn phép quay chỉ quay một lưỡng cực vốn bằng không.

Nitơ và ôxi gồm hai nguyên tử giống nhau. Hai nguyên tử dùng chung electron một cách đều nhau, nên không nguyên tử nào mang điện tích, và dao động co giãn của liên kết không đưa điện tích nào từ đầu này sang đầu kia. Argon hoàn toàn không có dao động. Vậy các khí chiếm phần lớn không khí không có mode nào mà ánh sáng hồng ngoại kích thích được, đúng như Tyndall đã thấy. Cacbon điôxit có ba mode mà ánh sáng kích thích được: dao động co giãn phản đối xứng và hai dao động uốn.

## Vị trí của dao động uốn

Mode nào quan trọng đối với nhiệt của mặt đất? Mặt đất ở \qty{288}{K} tỏa nhiệt gần như một vật đen, và tính theo mỗi đơn vị số sóng, bức xạ của nó cực đại ở gần \qty{565}{cm^-1}. Dao động co giãn phản đối xứng ở \qty{2349}{cm^-1} nằm xa ngoài phần đuôi, nơi mặt đất hầu như không bức xạ gì. Dao động uốn ở \qty{667}{cm^-1} nằm cao hơn đỉnh một chút. Dải từ 600 đến \qty{750}{cm^-1} mang \qty{15.6}{\%} bức xạ của vật đen ở \qty{288}{K}. Pierrehumbert viết rằng đặc điểm này trong phổ của Trái Đất "sinh ra từ các mode dao động uốn của phân tử ba nguyên tử thẳng" [@pierrehumbert2011, p. 34]. Nhìn từ không gian, ánh sáng của Trái Đất có "cái rãnh khoét vào phổ Planck ở gần 667 cm−1" [@pierrehumbert2011, p. 37].

Mode thấp nhất làm việc này vì nó mềm nhất. Tần số của nó thấp vì $\kappa/l^2$ nhỏ so với $k$, và đó là một sự thật về góc ở nguyên tử cacbon, ở đây tìm ra từ hai số sóng đo được. Dải này tác động thế nào đến nhiệt độ của một hành tinh là câu hỏi về cách ánh sáng truyền qua không khí, thuộc về B2.

::: check chk:sml-molecule
1. Hiđrô xianua, HCN, là phân tử thẳng. Nó có bao nhiêu dao động?
2. Trong @der:sml-bend, dạng của dao động uốn không phụ thuộc vào $\kappa$. Tại sao?
3. Cacbon monoxit, CO, có một dao động. Nó có hấp thụ được ánh sáng hồng ngoại không?
4. Ozon, O$_3$, có dạng gấp khúc, với nguyên tử ở giữa nằm ở đỉnh góc. Lập luận về phép phản xạ gương có cấm dao động co giãn đối xứng của nó hấp thụ ánh sáng không?
:::
