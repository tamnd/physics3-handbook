---
title: Lực xuyên tâm
source: content/M1-mechanics/12-orbits/02-central-forces.md
source_hash: "b0cadc7b"
translator: agent:m1ch12
reviewed_by: ""
---

Hành tinh chuyển động nhanh nhất ở chỗ gần Mặt Trời nhất. Bạn có thể đoán rằng chính lực hút mạnh ở đó làm cho các diện tích bằng nhau. Nhưng hãy thay lực hấp dẫn bằng một lò xo. Lò xo kéo yếu nhất khi vật ở gần nhất, vậy mà các diện tích vẫn bằng nhau. Định luật 2 Kepler không nói gì về độ lớn của lực. Nó nói về hướng của lực. Mục này chứng tỏ rằng định luật đúng với mọi lực hướng về một tâm cố định. Một lực như vậy còn giữ quỹ đạo trong một mặt phẳng. Trước hết, ta xác định mô hình mà cả chương sử dụng.

## Bài toán Kepler {#sec:kepler-problem}

::: model mod:kepler-problem (Bài toán Kepler)
Một vật khối lượng $m$ chuyển động dưới tác dụng của lực hấp dẫn của một vật khối lượng $M$, vật này đứng yên tại gốc $O$ của một hệ quy chiếu quán tính. Vị trí của vật là $\mathbf{r}$, và phương trình chuyển động của nó là
$$ m\ddot{\mathbf{r}} = -\frac{GMm}{r^3}\,\mathbf{r}. $$ {#eq:kepler-force}
Ta dùng bốn giả thiết. Vật trung tâm không chuyển động, điều này đúng khi $M \gg m$. Cả hai vật là chất điểm hoặc quả cầu đồng chất, nên lực là lực của Chương 11. Không có lực nào khác tác dụng: không có hành tinh nào khác, không có lực cản. Vật không bao giờ ở tại tâm, nên $r > 0$ ở mọi thời điểm.
:::

Vế phải của @eq:kepler-force là lực có độ lớn $GMm/r^2$ theo hướng $-\mathbf{r}/r$, hướng về tâm. Bạn có thể kiểm tra mô hình ở ba chỗ. Số liệu của Mục 12.1 kiểm tra nó với các hành tinh. Mục 12.5 bỏ giả thiết thứ nhất: hai vật có khối lượng bất kì tuân theo @eq:kepler-force đối với khoảng cách giữa chúng, với $GM$ được thay bằng $G(M + m)$. Mục 12.7 xét lực cản của không khí lên một vệ tinh bay thấp.

## Động lượng góc không đổi {#sec:angular-momentum-constant}

::: definition def:central-force (Lực xuyên tâm)
Một lực tác dụng lên một vật là một **lực xuyên tâm** đối với điểm $O$ nếu hai điều kiện được thỏa mãn ở mọi thời điểm. Nó hướng dọc theo đường thẳng nối vật với $O$, và độ lớn của nó chỉ phụ thuộc vào khoảng cách $r$ từ vật đến $O$:
$$ \mathbf{F} = F(r)\,\hat{\mathbf{r}}. $$ {#eq:central-force}
Ở đây $\hat{\mathbf{r}} = \mathbf{r}/r$. Thành phần xuyên tâm $F(r)$ âm với một lực hút.
:::

Lực hấp dẫn trong [bài toán Kepler]{.idx} là lực xuyên tâm, với $F(r) = -GMm/r^2$. Một vật gắn vào một lò xo có đầu kia cố định tại $O$ chịu lực xuyên tâm $F(r) = -kr$ (khi chiều dài tự nhiên của lò xo bằng không). Lực như vậy kéo thẳng về $O$ nên không thể làm vật quay quanh $O$ nhanh lên hay chậm lại: nó không có mômen lực đối với $O$, vì $\mathbf{r} \times \hat{\mathbf{r}} = \mathbf{0}$. Chương 9 đã chứng tỏ rằng mômen lực bằng tốc độ biến thiên của động lượng góc. Vậy động lượng góc không đổi.

::: derivation der:angular-momentum-conservation (Động lượng góc của một vật chịu lực xuyên tâm không đổi)
Xét động lượng góc $\mathbf{L} = \mathbf{r} \times m\mathbf{v}$ đối với $O$ và lấy đạo hàm theo quy tắc đạo hàm của tích:
$$ \frac{\mathrm{d}\mathbf{L}}{\mathrm{d}t} = \mathbf{v} \times m\mathbf{v} + \mathbf{r} \times m\dot{\mathbf{v}}. $$
Số hạng thứ nhất bằng không, vì tích có hướng của một vectơ với chính nó bằng không. Trong số hạng thứ hai, $m\dot{\mathbf{v}} = F(r)\,\hat{\mathbf{r}}$ theo định luật 2 Newton và @eq:central-force, và $\mathbf{r} \times \hat{\mathbf{r}} = \mathbf{0}$. Vậy
$$ \frac{\mathrm{d}\mathbf{L}}{\mathrm{d}t} = \mathbf{0}, $$ {#eq:L-constant}
và $\mathbf{L}$ giữ nguyên độ lớn và hướng của nó mãi mãi.
:::

Vì $\mathbf{L}$ giữ nguyên hướng, quỹ đạo phải nằm trong một mặt phẳng. Vectơ $\mathbf{L} = \mathbf{r} \times m\mathbf{v}$ vuông góc với $\mathbf{r}$, nên $\mathbf{r} \cdot \mathbf{L} = 0$ ở mọi thời điểm. Khi $\mathbf{L}$ cố định, điều này nói rằng $\mathbf{r}$ luôn nằm trong một mặt phẳng: mặt phẳng đi qua $O$ và vuông góc với $\mathbf{L}$. Vận tốc cũng nằm trong mặt phẳng đó. @fig:central-force-plane vẽ mặt phẳng này. Nếu $\mathbf{L} = \mathbf{0}$, vận tốc hướng dọc theo $\mathbf{r}$, và vật chuyển động trên một đường thẳng qua $O$. Đó là một chuyển động rơi hay đi lên, không phải một quỹ đạo, và ta gác nó sang một bên.

::: figure fig:central-force-plane {fig=m1-12-central-force-plane width=0.7 alt="Một mặt phẳng nghiêng nhìn phối cảnh, với tâm O nằm trên đó. Một mũi tên r đi từ O đến vật, một mũi tên v bắt đầu từ vật dọc theo mặt phẳng, và một mũi tên ngắn F chỉ từ vật về phía O. Một mũi tên L dựng lên từ O, vuông góc với mặt phẳng."}
Động lượng góc $\mathbf{L}$ đối với tâm $O$ cố định, nên vị trí $\mathbf{r}$ và vận tốc $\mathbf{v}$ luôn nằm trong mặt phẳng đi qua $O$ và vuông góc với $\mathbf{L}$. Lực $\mathbf{F}$ hướng ngược dọc theo $\mathbf{r}$ và không có mômen đối với $O$.
:::

Vậy mỗi hành tinh chuyển động trong một mặt phẳng cố định đi qua Mặt Trời, và số liệu phù hợp với điều này. Các mặt phẳng ấy không trùng nhau, nhưng gần nhau. Mặt phẳng quỹ đạo của bảy hành tinh còn lại nghiêng so với mặt phẳng quỹ đạo của Trái Đất nhiều nhất 7 độ (Sao Thủy). Từ đây ta làm việc trong mặt phẳng quỹ đạo, với các tọa độ cực $r$ và $\theta$ có gốc tại $O$.

## Các phương trình trong tọa độ cực {#sec:polar-equations}

Trong tọa độ cực, chính hai hướng cũng thay đổi theo vật. Tại vị trí có góc $\theta$, vectơ đơn vị $\hat{\mathbf{r}} = (\cos\theta, \sin\theta)$ hướng ra xa $O$, và vectơ đơn vị $\hat{\boldsymbol\theta} = (-\sin\theta, \cos\theta)$ hướng theo chiều $\theta$ tăng. Khi vật chuyển động, cả hai đều quay. Lấy đạo hàm của chúng theo quy tắc đạo hàm của hàm hợp:
$$ \dot{\hat{\mathbf{r}}} = \dot\theta\,\hat{\boldsymbol\theta}, \qquad \dot{\hat{\boldsymbol\theta}} = -\dot\theta\,\hat{\mathbf{r}}. $$
Vị trí là $\mathbf{r} = r\,\hat{\mathbf{r}}$. Đạo hàm một lần cho vận tốc, và đạo hàm lần thứ hai cho gia tốc:
$$ \mathbf{v} = \dot r\,\hat{\mathbf{r}} + r\dot\theta\,\hat{\boldsymbol\theta}, $$ {#eq:polar-velocity}
$$ \mathbf{a} = \left( \ddot r - r\dot\theta^2 \right) \hat{\mathbf{r}} + \left( 2\dot r\dot\theta + r\ddot\theta \right) \hat{\boldsymbol\theta}. $$ {#eq:polar-acceleration}
Thành phần xuyên tâm của vận tốc, $\dot r$, cho biết vật ra xa $O$ nhanh đến mức nào. Thành phần ngang, $r\dot\theta$, cho biết vật đi vòng quanh $O$ nhanh đến mức nào. Trong gia tốc, số hạng $-r\dot\theta^2$ là gia tốc hướng tâm của Chương 2, và thành phần ngang bằng $(1/r)\,\mathrm{d}(r^2\dot\theta)/\mathrm{d}t$, như bạn có thể kiểm tra bằng quy tắc đạo hàm của tích. @fig:polar-velocity (a) vẽ hai thành phần của $\mathbf{v}$.

::: figure fig:polar-velocity {fig=m1-12-polar-velocity width=0.9 alt="Hai hình. Bên trái: một mũi tên r từ tâm O đến vật ở góc theta, hai mũi tên ngắn tại vật, thành phần xuyên tâm và thành phần ngang của vận tốc v, và v là đường chéo của hình chữ nhật nét đứt mà chúng tạo thành; một mũi tên lực F chỉ về O. Bên phải: một tam giác hẹp tô màu có đỉnh tại O, các cạnh dài r, và một góc nhỏ d theta; cạnh đối diện dài r d theta."}
(a) Vận tốc của vật trong tọa độ cực: thành phần xuyên tâm $\dot r\,\hat{\mathbf{r}}$ và thành phần ngang $r\dot\theta\,\hat{\boldsymbol\theta}$ cộng lại thành $\mathbf{v}$. Lực $\mathbf{F}$ hướng về $O$. (b) Trong một khoảng thời gian ngắn $\mathrm{d}t$, bán kính quay một góc $\mathrm{d}\theta$ và quét một tam giác hẹp có đáy $r$ và chiều cao $r\,\mathrm{d}\theta$, diện tích $\mathrm{d}A = \tfrac12 r^2\,\mathrm{d}\theta$.
:::

Chỉ thành phần ngang của $\mathbf{v}$ góp vào động lượng góc, vì $\hat{\mathbf{r}} \times \hat{\mathbf{r}} = \mathbf{0}$. Độ lớn của nó là
$$ L = m r^2 \dot\theta. $$ {#eq:L-polar}
Với @eq:central-force, định luật 2 Newton trong tọa độ cực có dạng
$$ m\left( \ddot r - r\dot\theta^2 \right) = F(r), \qquad \frac{m}{r}\,\frac{\mathrm{d}}{\mathrm{d}t}\left( r^2\dot\theta \right) = 0. $$ {#eq:polar-newton}
Từ phương trình thứ hai, bạn lại thấy rằng $L = m r^2\dot\theta$ không đổi. Định luật của lực chỉ có mặt trong phương trình thứ nhất. Mục 12.3 và 12.4 giải nó cho lực hấp dẫn.

## Định luật diện tích {#sec:law-of-areas}

::: derivation der:kepler-second-law (Diện tích bằng nhau trong những khoảng thời gian bằng nhau)
Trong khoảng thời gian $\mathrm{d}t$, đoạn thẳng nối $O$ với vật quay một góc $\mathrm{d}\theta = \dot\theta\,\mathrm{d}t$ và quét diện tích $\mathrm{d}A = \tfrac12 r^2\,\mathrm{d}\theta$ của @fig:polar-velocity (b). Vậy tốc độ quét diện tích của nó là
$$ \frac{\mathrm{d}A}{\mathrm{d}t} = \frac12 r^2\dot\theta = \frac{L}{2m}. $$ {#eq:areal-velocity}
Vế phải không đổi theo @eq:L-constant. Lấy tích phân từ $t_0$ đến $t_1$:
$$ A(t_1) - A(t_0) = \frac{L}{2m}\,(t_1 - t_0). $$ {#eq:kepler-second}
Diện tích quét được chỉ phụ thuộc vào độ dài của khoảng thời gian, không phụ thuộc vào thời điểm bắt đầu của khoảng đó.
:::

Đây là định luật 2 Kepler, và nó đúng với mọi lực xuyên tâm, không chỉ với lực hấp dẫn. Ta gọi nó là **định luật diện tích**. @fig:law-of-areas-any-force kiểm tra nó với hai lực ở đầu mục. Với lực hấp dẫn, tâm lực ở một tiêu điểm của elip. Với lực đàn hồi $-k\mathbf{r}$, quỹ đạo cũng là elip, nhưng tâm lực ở tâm của elip. Trong cả hai trường hợp, các hình quạt quét trong những khoảng thời gian bằng nhau có diện tích bằng nhau.

::: figure fig:law-of-areas-any-force {fig=m1-12-law-of-areas-any-force width=1.0 alt="Hai quỹ đạo với các chấm cách nhau những bước thời gian bằng nhau. Bên trái: một elip có tâm lực ở một tiêu điểm gần đầu bên phải; hai hình quạt tô màu xuất phát từ tiêu điểm có cùng diện tích. Bên phải: một elip có tâm lực ở tâm của nó, quỹ đạo của một vật gắn với lò xo; hai hình quạt tô màu xuất phát từ tâm cũng có cùng diện tích."}
Định luật diện tích với hai lực xuyên tâm. Các chấm cách nhau những bước thời gian bằng nhau, mỗi bước bằng một phần mười sáu chu kì, và mỗi hình quạt tô màu ứng với hai bước. (a) Lực hấp dẫn, $F \propto 1/r^2$: tâm lực ở một tiêu điểm. (b) Một lò xo, $F \propto r$: quỹ đạo là một elip có tâm lực ở tâm của nó. Trong mỗi hình, hai hình quạt có diện tích bằng nhau.
:::

Vậy từ các diện tích bằng nhau, bạn chỉ biết được rằng lực tác dụng lên hành tinh hướng về Mặt Trời. Muốn biết lực phụ thuộc vào $r$ như thế nào, bạn phải dùng định luật 1 hoặc định luật 3. Trong thí nghiệm ở nhà của Mục 12.8, bạn thấy trường hợp lò xo ngay trên mặt bàn. Một con lắc được đẩy cho chạy vòng quét những diện tích bằng nhau quanh vị trí cân bằng của nó.

::: lean der:kepler-second-law
Lean kiểm tra định luật diện tích cho một đơn vị khối lượng: với $h = L/m = x v_y - y v_x$ và một diện tích $A$ có tốc độ biến thiên $\dot A = (x v_y - y v_x)/2$, nó chứng tỏ $A(t_1) - A(t_0) = \tfrac12 h\,(t_1 - t_0)$ cho một vật tuân theo @eq:kepler-force. Nó cũng chứng tỏ rằng $h$ không đổi (@der:angular-momentum-conservation). Mô hình của Lean là một chuyển động trong mặt phẳng $x$-$y$ ngay từ đầu, với $\mu = G(M + m)$ thay cho $GM$ và vật không bao giờ ở tại tâm. Vậy bước "quỹ đạo nằm trong một mặt phẳng" là một giả thiết trong Lean, còn mục này suy ra nó.
:::

Định luật này còn cho biết vật đi nhanh ở đâu. Gần điểm cận tâm, $r$ nhỏ, nên $\dot\theta = L/(mr^2)$ lớn: vật chuyển động nhanh. Gần điểm viễn tâm, nó chuyển động chậm. @fig:kepler-ellipse vẽ các hình quạt ứng với những khoảng thời gian bằng nhau ở ba chỗ.

::: figure fig:kepler-ellipse {fig=m1-12-kepler-ellipse width=0.8 interactive=kepler-ellipse alt="Một elip có vật hút ở tiêu điểm bên phải. Ba hình quạt tô màu xuất phát từ tiêu điểm: một hình ngắn và rộng ở đầu gần, một hình ở phía trên, và một hình dài và hẹp ở đầu xa. Mỗi hình quạt được quét trong cùng thời gian và có cùng diện tích. Các chấm trên elip cách nhau những bước thời gian bằng nhau, xa nhau ở gần tiêu điểm và sát nhau ở đầu xa."}
Một quỹ đạo với $e = 0{,}6$ và tiêu điểm $F$. Các chấm cách nhau một phần hai mươi chu kì. Ba hình quạt $A_1$, $A_2$ và $A_3$, mỗi hình được quét trong một phần mười chu kì, và diện tích của chúng bằng nhau: ngắn và rộng ở gần tiêu điểm, dài và hẹp ở xa. Trên trang web, vật chuyển động trên elip với tốc độ theo định luật diện tích, và diện tích quét được lớn dần phía sau nó.
:::

Tại hai đầu của trục lớn, điểm cận tâm và điểm viễn tâm, vận tốc vuông góc với bán kính, như @fig:apsides cho thấy. Tại đó $\dot r = 0$, và độ lớn của $\mathbf{L}$ bằng $m$ nhân với khoảng cách nhân với tốc độ. Vậy
$$ r_p v_p = r_a v_a. $$ {#eq:apsides}
Ở điểm cận tâm, vật nhanh hơn $r_a/r_p = (1 + e)/(1 - e)$ lần.

::: figure fig:apsides {fig=m1-12-apsides width=0.75 alt="Một elip có vật hút ở tiêu điểm bên phải. Tại điểm gần nhất, ở bên phải, một mũi tên dài v_p chỉ thẳng lên; tại điểm xa nhất, ở bên trái, một mũi tên ngắn v_a chỉ thẳng xuống. Các đường nét đứt từ tiêu điểm đánh dấu các khoảng cách r_p và r_a, vuông góc với các mũi tên."}
Một quỹ đạo với $e = 0{,}4$. Tại điểm cận tâm và tại điểm viễn tâm, vận tốc vuông góc với bán kính kẻ từ tiêu điểm $F$, nên $L = m r_p v_p = m r_a v_a$. Độ dài của các mũi tên bằng các tốc độ.
:::

Hãy xét Trái Đất, với $e = 0{,}0167$. Ở điểm cận nhật, vào đầu tháng Một, nó chuyển động nhanh hơn 3,4 phần trăm so với ở điểm viễn nhật, vào đầu tháng Bảy. Bạn có thể tìm thấy sự khác nhau nhỏ này ngay trong tờ lịch, vì nó làm thay đổi độ dài của các mùa.

::: estimate est:seasons (Vì sao mùa hè ở Bắc bán cầu dài hơn mùa đông)
Hai điểm phân chia năm của Trái Đất thành hai nửa bằng một đường thẳng đi qua Mặt Trời. Mùa xuân và mùa hè ở Bắc bán cầu kéo dài từ điểm xuân phân đến điểm thu phân. Hãy ước lượng nửa năm này dài hơn nửa kia bao nhiêu. Dùng $e = 0{,}0167$ và $T = 365{,}26\ \mathrm{d}$; trục lớn của quỹ đạo Trái Đất hợp với đường hai điểm chí một góc $\psi = 13^\circ$.

Một đường thẳng qua tâm của elip sẽ chia nó thành hai phần có diện tích bằng nhau. Nhưng đường hai điểm phân lại đi qua tiêu điểm, cách tâm một khoảng $ae$. Nó lệch khỏi đường song song qua tâm một khoảng $ae\cos\psi$. Giữa hai đường là một dải dài khoảng $2b$, có diện tích khoảng $2abe\cos\psi$. Một nửa quỹ đạo được thêm diện tích này và nửa kia mất đi diện tích này, nên diện tích của hai nửa chênh nhau $4abe\cos\psi$. Theo định luật diện tích, thời gian tỉ lệ với diện tích, và cả quỹ đạo, có diện tích $\pi ab$, mất thời gian $T$. Vậy thời gian của hai nửa chênh nhau
$$ \Delta t \approx \frac{4e\cos\psi}{\pi}\,T, $$
tức là $4 \times 0{,}0167 \times 0{,}974 \times 365{,}26\ \mathrm{d}/\pi = 7{,}6\ \mathrm{d}$. Điểm viễn nhật rơi vào mùa hè của Bắc bán cầu, khi Trái Đất chuyển động chậm, nên nửa năm đó dài hơn. Năm 2025, từ điểm xuân phân đến điểm thu phân mất 186,39 ngày, và từ điểm thu phân đến điểm xuân phân tiếp theo mất 178,85 ngày: chênh nhau 7,54 ngày.
:::

::: check chk:central-forces
1. Những lực nào sau đây là lực xuyên tâm đối với điểm $O$? (a) Lực hút của Mặt Trời lên một sao chổi, với $O$ ở Mặt Trời. (b) Lực căng của sợi dây giữ một đĩa trượt chuyển động tròn trên mặt bàn nhẵn, với $O$ ở cái chốt. (c) Trọng lượng của một quả bóng được ném, với $O$ ở điểm ném.
2. Sao chổi Halley đi qua điểm cận nhật ở 0,575 au với tốc độ 55,1 km/s. Điểm viễn nhật của nó ở 35,3 au. Tìm tốc độ của nó tại đó.
3. Một vật không chịu lực nào chuyển động thẳng đều. Chứng tỏ rằng bán kính kẻ từ một điểm cố định bất kì đến vật quét những diện tích bằng nhau trong những khoảng thời gian bằng nhau.
4. Một vệ tinh có $r_p = 6700\ \mathrm{km}$ và $r_a = 7100\ \mathrm{km}$. Ở điểm cận tâm, nó nhanh hơn ở điểm viễn tâm bao nhiêu phần trăm?
:::
