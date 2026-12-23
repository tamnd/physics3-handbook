---
title: Sự dâng mao dẫn
source: content/B1-physics-of-everyday-things/08-water-at-small-scales/03-srf-capillary-rise.md
source_hash: "528e3425"
translator: agent
reviewed_by: ""
---

Hãy nhìn mép nước trong một cái cốc thủy tinh sạch. Chỗ nước gặp thủy tinh, nó không nằm phẳng mà cong lên thành cốc vài milimét. Trong một nhiệt kế thủy ngân kiểu cũ, sợi bạc cong theo chiều ngược lại, cong xuống ở thành ống. Đặt một ống thủy tinh mảnh vào nước, và nước bên trong leo lên cao hơn hẳn mức nước bên ngoài. Cả ba đều đến từ một chỗ gặp: đường mà chất lỏng, chất rắn và không khí chạm nhau. Điều xảy ra trên đường ấy quyết định một chất lỏng leo lên trong ống hay bị đẩy xuống, và đi xa tới đâu.

## Góc tiếp xúc

Ở chỗ mặt nước gặp một chất rắn, nó gặp chất rắn ấy dưới một góc xác định. Trên thủy tinh sạch, nước bò lên thành và gặp nó gần như dọc theo thành. Trên sáp, một giọt nước ngồi lên như một hạt cườm và gặp sáp dưới một góc dốc (@fig:srf-contact-angle). Mỗi cặp chất lỏng và chất rắn có góc riêng của nó.

::: definition def:srf-contact-angle (Góc tiếp xúc)
**Góc tiếp xúc** $\theta_\mathrm{c}$ là góc giữa mặt của một chất lỏng và mặt của một chất rắn ở chỗ chúng gặp nhau. Nó được đo xuyên qua chất lỏng. Một chất lỏng *dính ướt* một chất rắn khi $\theta_\mathrm{c}$ nhỏ hơn $\qty{90}{°}$, và không dính ướt nó khi $\theta_\mathrm{c}$ lớn hơn $\qty{90}{°}$.
:::

::: figure fig:srf-contact-angle {fig=b1-08-contact-angle width=1}
Góc tiếp xúc $\theta_\mathrm{c}$, đo xuyên qua chất lỏng. (a) Nước trên thủy tinh sạch loang ra, với $\theta_\mathrm{c}$ gần $\qty{0}{°}$. (b) Nước trên sáp parafin nằm thành giọt, với $\theta_\mathrm{c} = \qty{107}{°}$. (c) Trên một chiếc lá phủ sáp có những u nhỏ, nước đậu trên đầu các u với không khí ở giữa, và $\theta_\mathrm{c}$ lớn hơn $\qty{150}{°}$. Hình vẽ không theo tỉ lệ.
:::

Góc đến từ ba lực kéo tại đường tiếp xúc. Mặt nước kéo với $\gamma$ dọc theo chính nó. Mặt phân cách giữa chất rắn và không khí kéo đường ấy ra ngoài với sức căng riêng $\gamma_\mathrm{sg}$ của nó. Mặt phân cách giữa chất rắn và chất lỏng kéo nó vào trong với $\gamma_\mathrm{sl}$. Dọc theo chất rắn, ba lực phải cân bằng, nên
$$ \gamma_\mathrm{sg} = \gamma_\mathrm{sl} + \gamma\cos\theta_\mathrm{c} . $$ {#eq:srf-young}
Young đã viết sự cân bằng này năm 1805 [@young1805]. Nếu chất rắn giữ chất lỏng mạnh hơn giữ không khí, $\gamma_\mathrm{sl}$ nhỏ, $\cos\theta_\mathrm{c}$ gần 1, và chất lỏng dính ướt. Trên sáp nước bị giữ yếu, $\gamma_\mathrm{sl}$ lớn, và $\cos\theta_\mathrm{c}$ âm. @tbl:srf-contact liệt kê vài góc đo được.

: Góc tiếp xúc của một số chất lỏng trên một số chất rắn [@urone2022]. {#tbl:srf-contact}

| Chất lỏng và chất rắn | $\theta_\mathrm{c}$ (°) |
|:---|---:|
| nước và thủy tinh | 0 |
| rượu etylic và thủy tinh | 0 |
| dầu hỏa và thủy tinh | 26 |
| nước và bạc | 90 |
| nước và sáp parafin | 107 |
| thủy ngân và thủy tinh | 140 |

Có những chiếc lá còn hơn cả sáp. Trên lá sen, sáp nằm trên những u rất nhỏ, và giọt nước đậu trên đầu các u với không khí ở giữa. Góc vượt quá $\qty{150}{°}$, và các giọt lăn đi, mang theo bụi [@degennes2004].

Góc tiếp xúc cũng đặt ra độ dày của một vũng rộng, điều mà @sec:srf-pressure-in-drops còn để ngỏ. Lấy một mét mép của một vũng dày $e$, và tìm các lực nằm ngang lên phần nước gần mép. Áp suất của nước đẩy nó ra ngoài với $\rho g e^2/2$, tức là áp suất trung bình $\rho g e/2$ trên chiều cao $e$. Mặt nước phía trên kéo nó vào trong với $\gamma$. Ở chất rắn, hai mặt phân cách kéo ra ngoài với $\gamma_\mathrm{sg} - \gamma_\mathrm{sl} = \gamma\cos\theta_\mathrm{c}$, theo @eq:srf-young. Sự cân bằng là $\rho g e^2/2 = \gamma(1 - \cos\theta_\mathrm{c})$, nên
$$ e = 2\ell_\mathrm{c}\sin\frac{\theta_\mathrm{c}}{2} , $$ {#eq:srf-puddle}
với độ dài mao dẫn của @eq:srf-capillary-length. Một vũng nước trên sáp dày $2 \times \qty{2.72}{mm} \times \sin\qty{53.5}{°} = \qty{4.37}{mm}$. Trên thủy tinh sạch, với $\theta_\mathrm{c}$ gần không, nước loang thành một lớp mỏng hơn nhiều so với một milimét.

## Định luật Jurin

Bây giờ dựng một ống thủy tinh hẹp có bán kính trong $r$ vào nước. Nước dính ướt thủy tinh, nên gần thành ống mặt nước cong lên. Trong một ống hẹp hơn $\ell_\mathrm{c}$, cả mặt nước ngang qua ống cong thành một chỗ lõm, gọi là *mặt khum*. Mặt nước kéo thành ống xuống dọc khắp đường tiếp xúc, và ngược lại thành ống kéo nước lên. Nước leo lên cho tới khi trọng lượng của cột nước cân bằng với lực kéo này (@fig:srf-tubes).

::: figure fig:srf-tubes {fig=b1-08-tubes width=1 interactive=srf-capillary}
Sự dâng mao dẫn trong ba ống thủy tinh có bán kính trong khác nhau. Nước đứng cao nhất trong ống hẹp nhất. Bên phải: các lực lên cột nước được nâng lên, bán kính $r$ và chiều cao $h$. Ở thành ống, cột nước bị kéo lên với $\gamma\cos\theta_\mathrm{c}$ trên mỗi mét của đường tiếp xúc dài $2\pi r$. Trọng lượng $\rho g\,\pi r^2 h$ kéo xuống. Chiều rộng không vẽ theo tỉ lệ. Trong hình động, các thanh trượt đặt bán kính, góc tiếp xúc và chất lỏng, và cột dâng lên hoặc tụt xuống.
:::

Đường tiếp xúc chạy vòng bên trong ống, dài $2\pi r$. Trên mỗi mét của nó, mặt nước kéo với $\gamma$ dọc theo chính nó. Mặt nước rời thành ống dưới góc $\theta_\mathrm{c}$, nên phần hướng lên của lực mà thành ống kéo nước là $\gamma\cos\theta_\mathrm{c}$. Cột nước phía trên mức bên ngoài có thể tích $\pi r^2 h$ và trọng lượng $\rho g\,\pi r^2 h$. Khi đứng yên, hai lực bằng nhau: $2\pi r\,\gamma\cos\theta_\mathrm{c} = \rho g\,\pi r^2 h$. Vậy chiều cao dâng lên là
$$ h = \frac{2\gamma\cos\theta_\mathrm{c}}{\rho g r} = \frac{2\ell_\mathrm{c}^2\cos\theta_\mathrm{c}}{r} . $$ {#eq:srf-jurin}
Năm 1718 Jurin tìm ra rằng chiều cao tỉ lệ nghịch với bán kính của ống [@jurin1718], và @eq:srf-jurin mang tên ông. Áp suất Laplace cho cùng đáp số. Mặt khum là một phần của mặt cầu bán kính $r/\cos\theta_\mathrm{c}$. Theo @eq:srf-laplace, nước ngay dưới nó có áp suất thấp hơn áp suất không khí một lượng $2\gamma\cos\theta_\mathrm{c}/r$. Lực hút ấy đỡ một cột nước có $\rho g h$ bằng nó.

::: definition def:srf-capillary-rise (Sự dâng mao dẫn)
**Sự dâng mao dẫn** là sự leo lên của một chất lỏng trong một ống hẹp hay một khe hẹp, cao hơn mức chất lỏng bên ngoài. Lực kéo của mặt chất lỏng, ở chỗ nó dính ướt thành, làm chất lỏng leo lên. Với một ống tròn bán kính $r$ nhỏ hơn nhiều so với $\ell_\mathrm{c}$, sạch và đứng yên, chiều cao cho bởi @eq:srf-jurin. Một chất lỏng không dính ướt thành thì bị đẩy xuống, và $h$ âm.
:::

Các điều kiện là quan trọng. Ống phải hẹp hơn nhiều so với $\ell_\mathrm{c}$, nếu không mặt khum không còn là một phần mặt cầu, và chính nước trong mặt khum thêm trọng lượng. Thành ống phải sạch và ướt, vì dầu mỡ làm tăng $\theta_\mathrm{c}$. Chiều cao được đo từ mức bên ngoài tới đáy mặt khum, sau khi nước đã đứng yên.

::: example ex:srf-tube (Một ống thủy tinh và một cây cao)
Nước ở $\qty{20}{°C}$ leo lên cao bao nhiêu trong một ống thủy tinh sạch có bán kính trong $\qty{0.50}{mm}$? Bán kính nào sẽ nâng nó lên $\qty{100}{m}$?

*Ước lượng.* Theo @eq:srf-jurin, $h = 2\ell_\mathrm{c}^2/r$ với $\ell_\mathrm{c}$ gần $\qty{3}{mm}$. Điều đó cho $2 \times 9/0{,}5 = 36$ milimét, vài xentimét.

*Lời giải.* Nước dính ướt thủy tinh, nên $\cos\theta_\mathrm{c} = 1$, và
$$ h = \frac{2 \times \qty{0.0727}{N/m}}{\qty{998.2}{kg/m^3} \times \qty{9.81}{m/s^2} \times \qty{5.0e-4}{m}} = \qty{0.0297}{m} = \qty{2.97}{cm} . $$
Chiều cao đi như $1/r$. Để được $\qty{100}{m}$, bán kính phải nhỏ hơn $\qty{100}{m}/\qty{0.0297}{m} = 3370$ lần, nên
$$ r = \frac{2\gamma}{\rho g h} = \frac{2 \times \qty{0.0727}{N/m}}{\qty{998.2}{kg/m^3} \times \qty{9.81}{m/s^2} \times \qty{100}{m}} = \qty{1.48e-7}{m} = \qty{0.148}{µm} . $$

*Kiểm tra.* Ống $\qty{0.50}{mm}$ bằng khoảng một phần năm $\ell_\mathrm{c}$, đủ hẹp cho @eq:srf-jurin. Một ống $\qty{0.148}{µm}$ mảnh hơn một sợi tóc vài trăm lần.
:::

Kết quả này cũng trả lời hai câu hỏi ở đầu chương. Nước đứng cao nhất trong ống hẹp nhất, còn trong một ống rộng bằng ngón tay nó hầu như không dâng. Một giọt nước rửa bát hạ $\gamma$ xuống khoảng một nửa, và nước trong mỗi ống hẹp tụt xuống còn khoảng một nửa chiều cao.

Thủy ngân làm điều ngược lại. Nó không dính ướt thủy tinh, với $\theta_\mathrm{c} = \qty{140}{°}$, và mặt khum của nó phồng lên ở giữa. Trong một ống thủy tinh bán kính $\qty{0.50}{mm}$, @eq:srf-jurin cho $h = 2 \times \qty{0.465}{N/m} \times \cos\qty{140}{°}/(\qty{13600}{kg/m^3} \times \qty{9.81}{m/s^2} \times \qty{5.0e-4}{m}) = \qty{-1.07}{cm}$. Thủy ngân đứng thấp hơn mức bên ngoài $\qty{1.07}{cm}$.

@fig:srf-jurin-log vẽ @eq:srf-jurin trên các trục lôgarit. Ở đó quan hệ tỉ lệ nghịch với bán kính là một đường thẳng: chiều cao giảm mười lần khi bán kính tăng mười lần. Đường ấy đúng khi $r$ nhỏ hơn hẳn $\ell_\mathrm{c}$. Gần $\ell_\mathrm{c}$ sự dâng lên thôi bám theo nó, và giảm xuống thành chỗ cong nhỏ ở thành của một cái cốc rộng.

::: figure fig:srf-jurin-log {fig=b1-08-jurin-log width=0.85}
Chiều cao của sự dâng mao dẫn của nước ở $\qty{20}{°C}$ trong một ống thủy tinh sạch theo bán kính trong của ống, trên các trục lôgarit, theo @eq:srf-jurin. Chiều cao giảm mười lần khi bán kính tăng mười lần. Các vạch chỉ một ống $\qty{0.5}{mm}$, một mạch gỗ của cây $\qty{25}{µm}$, và bán kính $\qty{0.13}{µm}$ mà cây cao nhất sẽ cần. Dải tô màu gần $\ell_\mathrm{c} = \qty{2.72}{mm}$ là nơi @eq:srf-jurin thôi đúng.
:::

## Nước giữa hai tấm kính

Hai tấm kính phẳng đặt đối mặt nhau với một khe hẹp $d$ cư xử như một cái ống, nhưng với đường tiếp xúc thẳng. Lấy một mét dọc theo hai tấm. Nước bị kéo lên với $\gamma\cos\theta_\mathrm{c}$ dọc theo một đường trên mỗi tấm, nên tổng cộng là $2\gamma\cos\theta_\mathrm{c}$. Phần nước được nâng lên là một lớp dày $d$ và cao $h$, có trọng lượng $\rho g\,d h$ cho mỗi mét. Sự cân bằng cho
$$ h = \frac{2\gamma\cos\theta_\mathrm{c}}{\rho g d} , $$ {#eq:srf-plates}
tức là chiều cao trong một ống tròn bán kính $d$. Một khe $\qty{0.20}{mm}$ nâng nước lên $\qty{7.42}{cm}$.

Bây giờ cho hai tấm chạm nhau dọc theo một mép đứng. Kẹp một đồng xu dày $d_0$ giữa chúng, ở khoảng cách $x_0$ tính từ mép ấy (@fig:srf-wedge). Khe hở tăng tỉ lệ với khoảng cách $x$ tính từ mép, $d = d_0 x/x_0$. Đặt điều này vào @eq:srf-plates, và
$$ h\,x = \frac{2\gamma\cos\theta_\mathrm{c}\,x_0}{\rho g d_0} . $$ {#eq:srf-wedge}
Tích của chiều cao và khoảng cách như nhau dọc khắp hai tấm, nên đường mực nước là một hypebol. Với đồng xu $\qty{1.5}{mm}$ ở $x_0 = \qty{10}{cm}$, tích ấy là $\qty{9.90}{cm^2}$. Nước đứng cao $\qty{0.99}{cm}$ ở chỗ đồng xu, $\qty{1.98}{cm}$ ở $\qty{5}{cm}$ và $\qty{4.95}{cm}$ ở $\qty{2}{cm}$. Gần mép chạm nhau, nó leo tới tận đỉnh hai tấm.

::: figure fig:srf-wedge {fig=b1-08-wedge width=0.85}
Hai tấm kính chạm nhau dọc theo mép trái và được tách ra bởi một đồng xu dày $d_0 = \qty{1.5}{mm}$ ở $x_0 = \qty{10}{cm}$. Nước pha màu giữa chúng dâng lên theo hypebol $h x = \qty{9.90}{cm^2}$ của @eq:srf-wedge. Hình nhỏ cho thấy hai tấm nhìn từ trên xuống, với khe $d$ tăng tỉ lệ với $x$.
:::

@eq:srf-wedge cần khe hẹp hơn nhiều so với $\ell_\mathrm{c}$. Ở chỗ đồng xu, khe rộng $\qty{1.5}{mm}$, hơn một nửa $\ell_\mathrm{c}$, nên đường mực nước ở đó thấp hơn hypebol một chút. Gần mép chạm nhau, khe rất nhỏ, và nước lấp đầy nó.

## Khăn giấy, đất và cây

Một tờ khăn giấy là một mớ sợi rối, với các khe giữa chúng rộng vài chục micrômét. Theo @eq:srf-jurin, một lỗ rỗng bán kính $\qty{25}{µm}$ sẽ nâng nước lên $\qty{0.59}{m}$, hơn cả chiều dài của tờ giấy. Trong một phút, nước trong khăn chẳng bao giờ đi xa được như vậy. Nước phải chảy qua những khe hẹp như thế, và phần ướt càng dài thì nó bò càng chậm. Đất giữ nước theo cùng cách. Trong sỏi thô có lỗ rỗng $\qty{1}{mm}$, nước dâng $\qty{1.5}{cm}$ trên mực nước ngầm. Những lỗ rỗng $\qty{10}{µm}$ trong bùn mịn sẽ nâng nó lên $\qty{1.5}{m}$. Lượng nước ấy nằm trong tầm với của rễ cây giữa hai cơn mưa.

Sự dâng mao dẫn cũng có thể mang nước lên tới ngọn cây không? Các mạch dẫn nước trong gỗ có bán kính xuống tới khoảng $\qty{25}{µm}$ [@urone2022], và theo @eq:srf-jurin chúng chỉ nâng nước lên $\qty{0.59}{m}$. Cây cao nhất từng được biết cao $\qty{112.7}{m}$ [@koch2004]. Theo @eq:srf-jurin nó sẽ cần những mạch $\qty{0.13}{µm}$, và nước khó mà chảy qua những ống mảnh như thế. Cây nâng nước theo một cách khác. Nước bay hơi khỏi lá, và nước phía sau trong các mạch bị kéo lên để thế chỗ. Nước bám vào nhau đủ chặt để bị kéo như một sợi dây thừng, miễn là nó lấp đầy các mạch mà không có bọt khí [@urone2022]. Ở ngọn cây cao nhất, áp suất của nước thấp hơn ở gốc ít nhất $\rho g h = \qty{1.10}{MPa}$.

::: check chk:srf-capillary-rise
1. Nước ở $\qty{20}{°C}$ leo lên cao bao nhiêu trong một ống thủy tinh có bán kính trong $\qty{1.0}{mm}$?
2. Nước dâng lên $\qty{3.0}{cm}$ trong một ống. Trong một ống có bán kính bằng một nửa, nó dâng lên cao bao nhiêu?
3. Theo @tbl:srf-contact, nước dâng lên hay hạ xuống trong một ống bạc hẹp? Vì sao?
:::
