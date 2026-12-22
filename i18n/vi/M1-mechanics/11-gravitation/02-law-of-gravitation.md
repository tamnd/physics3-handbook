---
title: Định luật hấp dẫn
source: content/M1-mechanics/11-gravitation/02-law-of-gravitation.md
source_hash: "3da8646e"
translator: agent:m1ch11
reviewed_by: ""
---

Quả táo rơi vì Trái Đất hút nó. Theo định luật 3 Newton, quả táo cũng hút Trái Đất, với một lực có cùng độ lớn. Nhận xét này dễ bị bỏ qua, nhưng nó chứa một nửa của định luật hấp dẫn. Nửa kia là kết quả của @sec:moon-test: gia tốc hướng về Trái Đất giảm theo $1/r^2$. Bây giờ ta ghép hai nửa lại, trước hết cho hai vật, rồi cho nhiều vật.

## Từ gia tốc đến lực

Ba điều sau đây quyết định dạng của lực.

1. Gần mặt đất, mọi vật rơi với cùng một gia tốc $g$ khi không khí không đáng kể. Khi đó một vật khối lượng $m$ chịu lực $mg$. Vậy lực hút của Trái Đất lên một vật tỉ lệ với khối lượng của vật.
2. Phép thử Mặt Trăng cho thấy gia tốc hướng về Trái Đất là $C/r^2$, với một hằng số $C$ như nhau cho mọi vật. Vậy lực hút của Trái Đất lên một vật khối lượng $m$ ở khoảng cách $r$ đến tâm Trái Đất là $mC/r^2$, tỉ lệ với $m/r^2$.
3. Theo định luật 3 Newton, vật hút Trái Đất bằng một lực có cùng độ lớn. Newton không thấy lí do gì để Trái Đất đóng một vai trò đặc biệt. Nếu lực hút của Trái Đất tỉ lệ với khối lượng của vật, thì lực hút của vật phải tỉ lệ với khối lượng của Trái Đất.

Vậy độ lớn của lực giữa hai vật tỉ lệ với tích các khối lượng của chúng và với nghịch đảo bình phương khoảng cách giữa chúng. Sau đó Newton đi một bước lớn nhất. Ông nói rằng điều này đúng cho mọi cặp vật trong vũ trụ, không chỉ cho Trái Đất và các vật ở gần nó.

::: law law:gravitation (Định luật hấp dẫn của Newton) {evidence=xp:moon-test lean="none: an empirical law; the evidence is the Moon test, the orbits of Chapter 12 and the Cavendish experiment"}
Hai chất điểm $m_1$ và $m_2$ ở cách nhau một khoảng $r$ hút nhau. Gọi $\hat{\mathbf{r}}$ là vectơ đơn vị hướng từ vật 1 đến vật 2. Lực do vật 1 tác dụng lên vật 2 là
$$ \mathbf{F}_\text{1 lên 2} = -\frac{G m_1 m_2}{r^2}\,\hat{\mathbf{r}} , $$ {#eq:gravitation}
và lực do vật 2 tác dụng lên vật 1 là $\mathbf{F}_\text{2 lên 1} = -\mathbf{F}_\text{1 lên 2}$. Hằng số $G$ như nhau cho mọi cặp vật.
:::

Phát biểu này là **định luật vạn vật hấp dẫn**. Hãy để ý dấu trừ: lực tác dụng lên vật 2 hướng ngược về vật 1, vì lực hấp dẫn luôn là lực hút. Hai lực trên @fig:force-pair-gravity là một cặp lực tương tác của định luật 3 Newton: cùng độ lớn, ngược chiều, nằm trên đường thẳng nối hai vật, và đặt vào hai vật khác nhau.

::: figure fig:force-pair-gravity {fig=m1-11-force-pair-gravity width=0.8}
Định luật hấp dẫn cho hai chất điểm. Vectơ đơn vị $\hat{\mathbf{r}}$ hướng từ vật 1 đến vật 2. Lực của 1 lên 2 ngược hướng với $\hat{\mathbf{r}}$, tức là hướng về vật 1. Lực của 2 lên 1 có cùng độ lớn và ngược chiều.
:::

Hằng số $G$ là **hằng số hấp dẫn**. Giá trị của nó ngày nay là
$$ G = \const{G} , $$
theo bộ giá trị CODATA năm 2022 [@mohr2025]. @sec:cavendish kể cách đo nó, và vì sao nó là hằng số cơ bản được biết kém chính xác nhất. Hãy kiểm tra đơn vị: $Gm_1m_2/r^2$ có đơn vị $\mathrm{m^3\,kg^{-1}\,s^{-2}} \times \mathrm{kg^2}/\mathrm{m^2} = \mathrm{kg\,m/s^2}$, tức là niutơn.

Phát biểu như trên, định luật áp dụng cho các chất điểm. Một vật thật có kích thước, và mỗi phần nhỏ của nó hút mỗi phần của vật kia. Hãy xét một quả cầu có khối lượng riêng chỉ phụ thuộc vào khoảng cách đến tâm. @sec:shell-theorem chứng tỏ rằng nó hút một vật ở bên ngoài như thể toàn bộ khối lượng tập trung ở tâm. Vì thế với Trái Đất, Mặt Trăng và Mặt Trời, $r$ là khoảng cách giữa các tâm.

::: example ex:two-balls (Lực hút giữa hai quả cầu nhỏ)
Hai quả cầu thép $m_1 = \qty{1.00}{kg}$ và $m_2 = \qty{1.00}{kg}$ có tâm cách nhau $r = \qty{0.100}{m}$. Tìm lực giữa chúng và so sánh với trọng lượng của một quả cầu.

*Lời giải.* Với $G = \const[3]{G}$, @eq:gravitation cho
$$ F = \frac{G m_1 m_2}{r^2} = \qty{6.67e-9}{N} . $$
Trọng lượng của một quả cầu vào khoảng \qty{9.8}{N}, lớn hơn lực này hơn một tỉ lần.

*Kiểm tra.* Lực này bằng trọng lượng của một hạt bụi khoảng $\qty{6.8e-10}{kg}$, chưa đến một micrôgam. Bạn không thể cảm nhận được nó. Cavendish đã đo những lực chỉ lớn hơn lực này khoảng 20 lần, bằng chiếc cân của @sec:cavendish.
:::

Lực hấp dẫn là lực yếu nhất mà bạn biết, thế mà nó lại chi phối chuyển động của các hành tinh và các ngôi sao. Có hai lí do. Mỗi khối lượng hút mọi khối lượng khác, nên lực hút của tất cả các phần của một vật lớn cộng dồn lại. Còn điện tích thì khác: điện tích tổng cộng của các vật lớn gần như bằng không, nên các lực điện giữa các phần của chúng, tuy mạnh hơn nhiều, lại triệt tiêu nhau.

## Nhiều vật: tổng các lực

Mặt Trăng chịu lực hút của Trái Đất, và cả lực hút của Mặt Trời. Khi nhiều vật cùng hút một vật, mỗi lực hút tuân theo @eq:gravitation như thể các vật kia không có mặt. Hợp lực là tổng vectơ của các lực hút. Đó là [nguyên lí chồng chất]{.idx}. Điều này do thí nghiệm và quan sát cho biết, chứ không suy ra được bằng lôgic: lực hút của Mặt Trời lên Mặt Trăng không thay đổi khi Trái Đất ở gần. @fig:superposition-three-masses vẽ tổng này cho ba chất điểm.

::: figure fig:superposition-three-masses {fig=m1-11-superposition-three-masses width=0.85}
Ba chất điểm $m$, $2m$ và $3m$ hút một khối lượng thử tại P. Mỗi mũi tên là lực hút của một khối lượng, có độ lớn $Gm_im_P/d_i^2$ và hướng về khối lượng đó. Ở bên phải, ba mũi tên được đặt nối tiếp nhau, gốc mũi tên sau ở ngọn mũi tên trước. Hợp lực đi từ gốc của mũi tên đầu tiên đến ngọn của mũi tên cuối cùng.
:::

Với một vật khối lượng $m$ ở vị trí $\mathbf{r}$ và các chất điểm $m_i$ ở các vị trí $\mathbf{r}_i$, hợp lực là
$$ \mathbf{F} = -\sum_i \frac{G m_i m\,(\mathbf{r} - \mathbf{r}_i)}{|\mathbf{r} - \mathbf{r}_i|^3} . $$ {#eq:gravitation-sum}
Mỗi số hạng là @eq:gravitation với $\hat{\mathbf{r}} = (\mathbf{r} - \mathbf{r}_i)/|\mathbf{r} - \mathbf{r}_i|$. Với một vật có khối lượng phân bố liên tục, tổng trở thành một tích phân theo các phần nhỏ $\mathrm{d}m$ của nó. @sec:shell-theorem tính tích phân đó cho một vỏ cầu.

## Trường hấp dẫn

Mỗi số hạng của @eq:gravitation-sum tỉ lệ với khối lượng $m$ của vật chịu lực. Vì thế lực chia cho $m$ chỉ phụ thuộc vào vị trí của vật và vào các khối lượng khác. Thương số ấy là một tính chất của nơi đặt vật.

::: definition def:gravitational-field (Trường hấp dẫn)
**Trường hấp dẫn** tại một điểm là lực hấp dẫn tác dụng lên một vật thử nhỏ đặt tại điểm đó, chia cho khối lượng của vật thử:
$$ \mathbf{g}(\mathbf{r}) = \frac{\mathbf{F}}{m} . $$ {#eq:gravitational-field}
Đơn vị của nó là $\mathrm{N/kg}$, cũng chính là $\mathrm{m/s^2}$.
:::

Vì sao vật thử phải nhỏ? Một vật lớn sẽ làm các khối lượng khác dịch chuyển. Trường của một chất điểm $M$ đặt ở gốc tọa độ là
$$ \mathbf{g}(\mathbf{r}) = -\frac{GM}{r^2}\,\hat{\mathbf{r}} , $$ {#eq:field-point-mass}
trong đó $\hat{\mathbf{r}}$ hướng từ gốc tọa độ đến điểm đang xét. Trường hướng về khối lượng và giảm theo $1/r^2$. @fig:field-arrows-earth vẽ trường này quanh Trái Đất. Gần mặt đất, trong phạm vi vài kilômét, trường gần như giống nhau tại mọi điểm. Đó là trường đều $g$ của các Chương 1 đến 10.

::: figure fig:field-arrows-earth {fig=m1-11-field-arrows-earth width=0.9}
Trường hấp dẫn của Trái Đất. (a) Tại mỗi điểm của một lưới, mũi tên hướng về tâm Trái Đất, và độ dài của nó giảm theo $1/r^2$. (b) Trong một hộp rộng \qty{10}{km} ở mặt đất, các mũi tên gần như song song và dài bằng nhau: trường gần như đều. Ở hai cạnh của hộp, chúng chỉ nghiêng vào trong khoảng $0{,}05^\circ$.
:::

Khi rơi tự do, mọi vật có gia tốc $\mathbf{g}$, dù khối lượng bằng bao nhiêu. Nếu Trái Đất là một quả cầu, độ lớn của trường ở bề mặt của nó là $GM_\oplus/R_\oplus^2$. Vì thế giá trị $g$ đo được và bán kính Trái Đất cho tích $GM_\oplus$, sau những hiệu chỉnh nhỏ do sự quay và hình dạng của Trái Đất (@sec:g-on-the-earth). Muốn có riêng khối lượng $M_\oplus$, bạn cần biết $G$, và đó là việc của thí nghiệm Cavendish ở @sec:cavendish.

Trường của nhiều khối lượng là tổng các trường của chúng. Gần Trái Đất và Mặt Trăng, trên đường thẳng nối hai vật, hai trường hướng ngược chiều nhau, và tại một điểm chúng triệt tiêu nhau. @fig:field-lines-two-bodies vẽ trường của cặp vật này.

::: figure fig:field-lines-two-bodies {fig=m1-11-field-lines-two-bodies width=1 interactive=field-lines-two-bodies}
Trường của Trái Đất và Mặt Trăng. (a) Hướng của trường trong mặt phẳng chứa hai vật; các vật được vẽ lớn hơn so với tỉ lệ. Phần lớn các mũi tên hướng về Trái Đất. Gần Mặt Trăng, chúng quay về phía Mặt Trăng. (b) Thành phần $g_x$ của trường trên đường thẳng từ Trái Đất đến Mặt Trăng, tính bằng $\mathrm{mm/s^2}$, với $x$ tính theo đơn vị khoảng cách $d$. Nó bằng không tại $x = 0{,}900\,d$.
:::

::: example ex:zero-field (Nơi lực hút của Trái Đất và Mặt Trăng triệt tiêu nhau)
Khối lượng của Trái Đất bằng 81,30 lần khối lượng của Mặt Trăng, và khoảng cách giữa tâm của chúng là $d = \qty{3.844e8}{m}$. Tìm điểm trên đường thẳng nối hai vật tại đó trường bằng không.

*Lời giải.* Gọi $x$ là khoảng cách đến tâm Trái Đất, $M$ là khối lượng của Trái Đất và $m$ là khối lượng của Mặt Trăng. Hai trường có cùng độ lớn khi
$$ \frac{GM}{x^2} = \frac{Gm}{(d - x)^2} , \quad\text{so}\quad \frac{d - x}{x} = \sqrt{\frac{m}{M}} . $$
Vậy
$$ x = \frac{1}{1 + 1/\sqrt{81.30}}\,d = \qty{3.46e8}{m} . $$
Điểm này nằm ở 0,900 quãng đường từ Trái Đất đến Mặt Trăng, cách tâm Mặt Trăng $d - x = \qty{3.84e7}{m}$.

*Kiểm tra.* Tỉ số khoảng cách $x/(d - x)$ phải bằng $\sqrt{81{,}30} = 9{,}02$. Ở đây nó bằng $346/38{,}4 = 9{,}01$, như nhau trong phạm vi độ chính xác của các số đã làm tròn.
:::

Một tàu vũ trụ trên đường đến Mặt Trăng chậm dần cho đến khi đi qua điểm này, rồi rơi về phía Mặt Trăng. Ở phía bên kia của điểm này, trường đổi dấu. Tàu vũ trụ không thể đứng yên mãi ở điểm này: Trái Đất và Mặt Trăng chuyển động, và điểm này chuyển động theo chúng. Chương 12 xét chuyển động trong trường của hai vật.

Trường ở các phần khác nhau của cùng một vật cũng không hoàn toàn như nhau, và sự chênh lệch đó có hệ quả. Mặt Trăng hút phía Trái Đất hướng về nó mạnh hơn hút tâm một chút, và hút tâm mạnh hơn hút phía bên kia một chút. Sự chênh lệch này kéo giãn các đại dương dọc theo đường thẳng hướng về Mặt Trăng. Chương 13 cho thấy nó gây ra [[tidal-force>|thủy triều]].

## Khối lượng hấp dẫn và khối lượng quán tính

Trong chuyển động của một vật rơi, cùng một chữ $m$ làm hai việc khác nhau. Trong định luật hấp dẫn, $m$ cho biết Trái Đất hút vật mạnh đến đâu. Trong định luật 2 Newton, $\mathbf{F} = m\mathbf{a}$, $m$ cho biết vật khó thay đổi vận tốc đến đâu. Khối lượng thứ nhất là khối lượng hấp dẫn, khối lượng thứ hai là khối lượng quán tính. Không có gì trong lôgic của cơ học nói rằng hai khối lượng này bằng nhau. Nếu chúng không bằng nhau, gia tốc của một vật rơi sẽ là $(m_\text{grav}/m_\text{inert})\,g$. Khi đó các vật làm bằng những chất khác nhau sẽ rơi nhanh chậm khác nhau.

Mọi thí nghiệm đều cho thấy chúng bằng nhau. Newton đo thời gian dao động của các con lắc có quả nặng làm bằng chín chất: vàng, bạc, chì, thủy tinh, cát, muối, gỗ, nước và lúa mì. Ông thấy chu kì của chúng như nhau, đến một phần nghìn [@newton1999, Quyển 3, Mệnh đề 6]. Vệ tinh MICROSCOPE so sánh sự rơi của titan và platin trên quỹ đạo, và không thấy khác biệt nào, đến vài phần $10^{15}$ [@touboul2022]. Ta gọi điều này là **sự bằng nhau của khối lượng hấp dẫn và khối lượng quán tính**. Với nó, gia tốc của một vật trong trường $\mathbf{g}$ là $\mathbf{g}$ đối với mọi vật, và $m$ biến mất khỏi phương trình chuyển động. @fig:equivalence-teaser cho thấy kết quả này ở nơi không bị không khí che lấp.

::: figure fig:equivalence-teaser {fig=m1-11-equivalence-teaser width=0.5}
Một cái búa và một chiếc lông chim cùng rơi ở nơi không có không khí, như trên Mặt Trăng năm 1971. Các hình cách nhau \qty{0.4}{s}, trong trường của Mặt Trăng, \qty{1.62}{m/s^2}. Tại mỗi thời điểm, hai vật ở cùng một độ cao.
:::

Einstein lấy sự bằng nhau này làm điểm xuất phát của một lí thuyết hấp dẫn mới. Chương 13 phát biểu nó dưới dạng [[equivalence-principle>]] và trình bày các phép kiểm tra nó.

## Khẩu pháo của Newton

Newton nối sự rơi của quả táo và quỹ đạo của Mặt Trăng trong một hình ảnh. Đặt một [khẩu pháo]{.idx key="khẩu pháo của Newton"} trên một ngọn núi cao và bắn một viên đạn theo phương ngang. Giả sử không có không khí. Viên đạn rơi về phía Trái Đất trong khi nó chuyển động. Một viên đạn nhanh hơn rơi xuống đất ở xa hơn. Ở một tốc độ nào đó, mặt đất cong xuống bên dưới cũng nhanh đúng như viên đạn rơi, và viên đạn không bao giờ chạm đất. Nó đi vòng quanh Trái Đất trên một đường tròn: nó ở trên quỹ đạo. @fig:newtons-cannon vẽ các đường đi ứng với năm tốc độ, được tính bằng định luật hấp dẫn.

::: figure fig:newtons-cannon {fig=m1-11-newtons-cannon width=0.85 interactive=newtons-cannon}
Khẩu pháo của Newton trên một ngọn núi cao hơn nhiều so với mọi ngọn núi thật, để dễ thấy các đường đi. Các đường đi ứng với năm tốc độ bắn, tính theo đơn vị tốc độ $v_\text{c}$ của quỹ đạo tròn ở đỉnh núi. Ở $0{,}6\,v_\text{c}$ và $0{,}8\,v_\text{c}$, viên đạn chạm đất. Ở $v_\text{c}$, nó đi vòng quanh trên một đường tròn. Ở $1{,}1\,v_\text{c}$, đường đi là một elip. Ở $1{,}5\,v_\text{c}$, viên đạn thoát ra xa.
:::

Với một quỹ đạo tròn sát trên mặt đất, trường $g$ cung cấp gia tốc hướng tâm: $v^2/R_\oplus = g$. Vậy $v = \sqrt{gR_\oplus}$, khoảng \qty{7.9}{km/s}, và một vòng quỹ đạo mất $2\pi R_\oplus/v$, khoảng 84 phút. Trên @fig:newtons-cannon, trong các đường không chạm đất, có một đường tròn, một elip và một đường cong không khép kín. Chương 12 suy ra các hình dạng này từ định luật hấp dẫn. Còn @sec:gravitational-potential-energy tìm xem viên đạn phải nhanh hơn tốc độ nào thì không quay lại nữa.

::: check chk:law-of-gravitation
1. Bạn tăng gấp đôi khối lượng của mỗi vật trong hai vật, và cũng tăng gấp đôi khoảng cách giữa chúng. Lực giữa chúng thay đổi như thế nào?
2. Trái Đất hút một quả táo \qty{0.10}{kg} bằng một lực khoảng \qty{1.0}{N}. Quả táo hút Trái Đất bằng một lực bao nhiêu? Lực này truyền cho Trái Đất gia tốc bao nhiêu?
3. Chứng tỏ rằng đơn vị $\mathrm{N/kg}$ của trường hấp dẫn cũng chính là $\mathrm{m/s^2}$.
4. Điểm giữa Trái Đất và Mặt Trăng tại đó trường bằng không ở gần Trái Đất hơn hay gần Mặt Trăng hơn? Vì sao?
:::
