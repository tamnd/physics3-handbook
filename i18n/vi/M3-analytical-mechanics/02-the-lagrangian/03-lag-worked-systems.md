---
title: Những hệ mà Newton làm cho dài dòng
source: content/M3-analytical-mechanics/02-the-lagrangian/03-lag-worked-systems.md
source_hash: "fe0dd6f2"
translator: agent:m1ch12
reviewed_by: ""
---

Một cần trục cổng ở cảng chạy xe con dọc theo đường ray cao phía trên cầu tàu, và một công-te-nơ treo dưới xe con bằng dây cáp. Khi xe con khởi động, tải đu ngược lại; khi tải đu, nó kéo theo xe con. Người lái cần biết một điều: cặp này dao động nhanh đến đâu? Các định luật Newton cần lực căng của dây cáp và lực đẩy của đường ray. Phương trình Lagrange không cần cả hai. Mục này giải ba hệ như vậy theo quy trình của @sec:lag-recipe. Đó là một máy Atwood có ròng rọc nặng, một con lắc trên giá trượt, và con lắc kép bằng thước ở đầu chương.

## Ròng rọc có khối lượng

Ròng rọc của một máy Atwood thật có khối lượng, và nó cũng phải được làm cho quay nhanh dần như hai vật nặng. Chương 1 tìm ra ảnh hưởng của nó bằng một mômen lực quán tính trong @exr:cns-atwood-pulley. Cách của Lagrange chỉ cần thêm một số hạng trong $K$.

::: example ex:lag-atwood-heavy (Máy Atwood có ròng rọc nặng)
*Bài toán.* Máy trong @fig:cns-atwood mang $m_1 = \qty{1.0}{kg}$ và $m_2 = \qty{1.5}{kg}$. Ròng rọc của nó là một đĩa đồng chất khối lượng $M = \qty{0.40}{kg}$ và bán kính $r$, và dây không trượt trên ròng rọc. Hãy tìm gia tốc và lực căng ở mỗi bên.

*Lời giải.* Tọa độ là độ cao $y$ của vật 1, như trong @sec:lag-recipe. Dây không trượt, nên vành ròng rọc chuyển động với tốc độ $\dot y$ và ròng rọc quay với tốc độ góc $\dot y/r$. Mômen quán tính của nó là $\tfrac12 Mr^2$, và
$$ K = \tfrac12 (m_1 + m_2)\,\dot y^2 + \tfrac12\Bigl(\tfrac12 Mr^2\Bigr)\frac{\dot y^2}{r^2} = \tfrac12\Bigl(m_1 + m_2 + \tfrac12 M\Bigr)\dot y^2 . $$
Ròng rọc không lên không xuống, nên $U = (m_1 - m_2)\,g y$ như trước. Phương trình Lagrange cho
$$ \ddot y = \frac{(m_2 - m_1)\,g}{m_1 + m_2 + \tfrac12 M} = \frac{0.5}{2.7}\,g = \qty{1.82}{m/s^2} . $$
Bán kính bị triệt tiêu. Nếu bạn muốn biết lực căng, định luật II Newton cho từng vật sẽ cho chúng: $T_1 = m_1(g + \ddot y) = \qty{11.63}{N}$ và $T_2 = m_2(g - \ddot y) = \qty{11.99}{N}$.

*Kiểm tra.* Một ròng rọc nhẹ, $M \to 0$, cho @eq:atwood-a và $\qty{1.96}{m/s^2}$. Một ròng rọc rất nặng, $M \to \infty$, gần như không quay, và $\ddot y \to 0$. Hai lực căng chênh nhau $\qty{0.36}{N}$, đúng bằng $\tfrac12 M\ddot y$: hiệu này, đặt ở vành, cho mômen lực $(T_2 - T_1)r = I\ddot y/r$ làm ròng rọc quay nhanh dần.
:::

Ròng rọc nặng cộng một nửa khối lượng của nó vào các khối lượng chuyển động. Mỗi bánh xe, tang trống hay bánh răng quay theo chuyển động đều thêm vào $K$ một số hạng cùng loại, $\tfrac12 I(\dot q\,\partial\phi/\partial q)^2$. Quy trình đưa nó vào mà không cần một lực nào giữa dây và bánh xe.

## Con lắc trên giá trượt

Cần trục ở đầu mục là một con lắc treo dưới một khối trượt. Động năng của nó đã được tìm trong @exr:cns-sliding-support. Ở đây quy trình biến nó thành hai phương trình chuyển động, và một trong hai là một định luật bảo toàn.

::: example ex:lag-sliding-support (Con lắc trên một khối trượt)
*Bài toán.* Một quả nặng khối lượng $m = \qty{0.50}{kg}$ treo trên một thanh nhẹ dài $l = \qty{0.40}{m}$ dưới một khối khối lượng $M = \qty{2.0}{kg}$. Khối trượt không ma sát trên một đường ray nằm ngang, và con lắc dao động trong mặt phẳng của đường ray (@fig:lag-sliding-support). Hãy tìm các phương trình chuyển động và chu kì của dao động nhỏ.

*Lời giải.* Các tọa độ là vị trí $x$ của khối và góc $\theta$ của thanh. Với $K$ của @exr:cns-sliding-support và $U = -mgl\cos\theta$,
$$ \mathcal{L} = \tfrac12 (M + m)\,\dot x^2 + ml\cos\theta\,\dot x\dot\theta + \tfrac12 ml^2\dot\theta^2 + mgl\cos\theta . $$
Tọa độ $x$ không có mặt trong $\mathcal{L}$, chỉ có $\dot x$. Vậy $\partial\mathcal{L}/\partial x = 0$, và phương trình Lagrange cho $x$ nói rằng
$$ p_x = \frac{\partial\mathcal{L}}{\partial\dot x} = (M + m)\,\dot x + ml\cos\theta\,\dot\theta $$
không đổi. Với $\theta$, $\partial\mathcal{L}/\partial\dot\theta = ml\cos\theta\,\dot x + ml^2\dot\theta$ và $\partial\mathcal{L}/\partial\theta = -ml\sin\theta\,\dot x\dot\theta - mgl\sin\theta$. Các số hạng chứa $\dot x\dot\theta$ triệt tiêu nhau, và sau khi chia cho $ml$,
$$
l\ddot\theta + \cos\theta\,\ddot x + g\sin\theta = 0 .
$$ {#eq:lag-sliding-support}
Với dao động nhỏ bắt đầu với $p_x = 0$, phương trình thứ nhất cho $(M + m)\,\ddot x = -ml\ddot\theta$ ở bậc một. Thay vào @eq:lag-sliding-support với $\cos\theta \approx 1$ và $\sin\theta \approx \theta$:
$$ \frac{M}{M + m}\,l\ddot\theta + g\theta = 0 , \qquad \omega^2 = \frac{g}{l}\,\frac{M + m}{M} . $$
Với các số liệu trên, $\omega = \qty{5.54}{rad/s}$ và chu kì là $\qty{1.13}{s}$. Trên một giá cố định, cùng con lắc đó có $\omega_0 = \qty{4.95}{rad/s}$ và chu kì $\qty{1.27}{s}$.

*Kiểm tra.* Một khối rất nặng, $M \to \infty$, đứng yên, và $\omega^2 \to g/l$, đúng con lắc cố định. Đại lượng $p_x$ là động lượng theo phương ngang của khối và quả nặng, $M\dot x + m(\dot x + l\cos\theta\,\dot\theta)$. Không có lực ngang nào từ bên ngoài tác dụng lên cặp này, nên các định luật Newton cũng giữ nó không đổi.
:::

::: figure fig:lag-sliding-support {fig=m3-02-sliding-support width=0.6}
Một con lắc dài $l$ trên một khối khối lượng $M$ trượt trên đường ray nhẵn, với các tọa độ $x$ và $\theta$. Khối tâm của cặp, đánh dấu bằng hình tròn chia bốn, nằm trên thanh, cách quả nặng $lM/(M + m)$. Nó luôn nằm trên một đường thẳng đứng, và quả nặng dao động quanh nó.
:::

Con lắc trên khối trượt dao động nhanh hơn trên giá cố định, và @fig:lag-sliding-support cho thấy vì sao. Hãy coi khối như một điểm ở đầu trên của thanh. Khi đó khối tâm của khối và quả nặng nằm trên thanh, cách quả nặng một khoảng $l_\mathrm{e} = lM/(M + m)$, ở đây là \qty{0.32}{m}. Khi $p_x = 0$ nó chỉ có thể đi lên xuống, trên một đường thẳng đứng. Với dao động nhỏ, chuyển động ấy là bậc hai, nên quả nặng dao động quanh nó như quanh một điểm cố định. Một con lắc dài $l_\mathrm{e}$ có $\omega = \sqrt{g/l_\mathrm{e}} = \qty{5.54}{rad/s}$, đúng như đã tìm. Với cần trục, tải nặng hơn xe con nhiều, và $\omega$ tăng lên xa trên $\sqrt{g/l}$ nếu bộ truyền động không giữ xe con lại.

Một tọa độ không có mặt trong $\mathcal{L}$ luôn cho một đại lượng bảo toàn theo cách này. Ở đây đó là động lượng dọc theo đường ray. Trong @ex:lag-polar đó là mômen động lượng. Chương 4 biến điều này thành một quy tắc và nối nó với các đối xứng của $\mathcal{L}$.

## Con lắc kép bằng thước

Bây giờ đến món đồ chơi của @fig:lag-opening. Hai thước đồng chất giống nhau, mỗi thước khối lượng $m$ và dài $l$, treo thước này dưới thước kia. Thước trên quay quanh một cái đinh xuyên qua đầu trên của nó, và thước dưới treo vào một cái chốt xuyên qua đầu dưới của thước trên. Các góc $\theta_1$ và $\theta_2$ của hai thước được đo từ phương thẳng đứng hướng xuống (@fig:lag-rulers).

::: figure fig:lag-rulers {fig=m3-02-rulers width=0.5}
Con lắc kép gồm hai thước giống nhau, với các góc $\theta_1$ và $\theta_2$ tính từ phương thẳng đứng hướng xuống. Khối tâm $C_1$ của thước trên cách đinh $l/2$, và khối tâm $C_2$ của thước dưới nằm dưới chốt $l/2$.
:::

::: example ex:lag-rulers (Các phương trình của con lắc kép bằng thước)
*Bài toán.* Hãy tìm hàm Lagrange của con lắc kép bằng thước và hai phương trình chuyển động của nó.

*Lời giải.* Thước trên quay quanh đinh cố định, nên động năng của nó là $\tfrac16 ml^2\dot\theta_1^2$, như trong @ex:lag-ruler. Thước dưới vừa chuyển động vừa quay. Khối tâm của nó ở
$$ \mathbf{r}_2 = l(\sin\theta_1, -\cos\theta_1) + \tfrac12 l(\sin\theta_2, -\cos\theta_2) , $$
và bình phương vận tốc của nó là $l^2\dot\theta_1^2 + \tfrac14 l^2\dot\theta_2^2 + l^2\cos(\theta_1 - \theta_2)\,\dot\theta_1\dot\theta_2$, như với các chất điểm của @eq:cns-double-pendulum-k. Thêm $\tfrac12\bigl(\tfrac{1}{12}ml^2\bigr)\dot\theta_2^2$ cho chuyển động quay của nó quanh khối tâm. Với độ cao của $C_1$ và $C_2$ trong $U$,
$$
\mathcal{L} = \tfrac23 ml^2\dot\theta_1^2 + \tfrac16 ml^2\dot\theta_2^2 + \tfrac12 ml^2\cos(\theta_1 - \theta_2)\,\dot\theta_1\dot\theta_2 + \tfrac32 mgl\cos\theta_1 + \tfrac12 mgl\cos\theta_2 .
$$ {#eq:lag-rulers-lagrangian}
Đặt $\Delta = \theta_1 - \theta_2$. Khi đó $\partial\mathcal{L}/\partial\dot\theta_1 = \tfrac43 ml^2\dot\theta_1 + \tfrac12 ml^2\cos\Delta\,\dot\theta_2$. Đạo hàm theo thời gian của nó chứa $\ddot\theta_1$, $\ddot\theta_2$ và một số hạng $-\tfrac12 ml^2\sin\Delta\,(\dot\theta_1 - \dot\theta_2)\,\dot\theta_2$. Đạo hàm $\partial\mathcal{L}/\partial\theta_1$ là $-\tfrac12 ml^2\sin\Delta\,\dot\theta_1\dot\theta_2 - \tfrac32 mgl\sin\theta_1$. Các số hạng chứa $\dot\theta_1\dot\theta_2$ triệt tiêu nhau. Làm tương tự cho $\theta_2$, rồi nhân cả hai phương trình với $6/(ml^2)$:
$$ \begin{aligned} 8\ddot\theta_1 + 3\cos\Delta\,\ddot\theta_2 + 3\sin\Delta\,\dot\theta_2^2 + 9\,\frac{g}{l}\sin\theta_1 &= 0 , \\ 3\cos\Delta\,\ddot\theta_1 + 2\ddot\theta_2 - 3\sin\Delta\,\dot\theta_1^2 + 3\,\frac{g}{l}\sin\theta_2 &= 0 . \end{aligned} $$ {#eq:lag-rulers}

*Kiểm tra.* Mỗi số hạng có đơn vị $\mathrm{s^{-2}}$. Hãy hàn cứng chốt, sao cho $\theta_1 = \theta_2 = \theta$ và $\Delta = 0$. Khi đó $\mathcal{L}$ trở thành $\tfrac43 ml^2\dot\theta^2 + 2mgl\cos\theta$, hàm Lagrange của một thước khối lượng $2m$ và dài $2l$, theo @ex:lag-ruler.
:::

Đó là toàn bộ công việc. Không có lực nào ở chốt hay ở đinh xuất hiện, và sáu phương trình theo cách của Newton rút lại còn hai. Các số hạng chứa $\dot\theta^2$ là phần hướng tâm của các gia tốc, mà cách của Newton phải phân tích dọc theo từng thước.

## Hai mode

Với dao động nhỏ, $\cos\Delta \approx 1$, $\sin\theta \approx \theta$, và các số hạng chứa $\sin\Delta\,\dot\theta^2$ là bậc ba. Khi đó @eq:lag-rulers trở thành tuyến tính, với ma trận khối lượng và ma trận độ cứng của M2, Chương 4. Vậy hai thước có dao động như một thước hàn liền không? Không hẳn: chốt cho chúng chia nhau chuyển động theo hai cách, hai mode chuẩn.

::: example ex:lag-ruler-modes (Các mode chuẩn của hai thước)
*Bài toán.* Hãy tìm hai tần số góc chuẩn của con lắc kép bằng thước, và dạng của mỗi mode, với $l = \qty{0.30}{m}$.

*Lời giải.* Ở bậc một, @eq:lag-rulers có dạng
$$ \begin{pmatrix} 8 & 3 \\ 3 & 2 \end{pmatrix}\begin{pmatrix} \ddot\theta_1 \\ \ddot\theta_2 \end{pmatrix} + \frac{g}{l}\begin{pmatrix} 9 & 0 \\ 0 & 3 \end{pmatrix}\begin{pmatrix} \theta_1 \\ \theta_2 \end{pmatrix} = 0 . $$
Thử $\theta_j = A_j\cos\omega t$, và viết $\omega^2 = \beta g/l$. Điều kiện @eq:cpl-det trở thành
$$ (9 - 8\beta)(3 - 2\beta) - 9\beta^2 = 7\beta^2 - 42\beta + 27 = 0 , $$
với các nghiệm $\beta = 3 \mp 6/\sqrt7$, tức $0{,}732$ và $5{,}268$. Với $\sqrt{g/l} = \qty{5.72}{rad/s}$, hai mode có
$$ \omega_1 = \qty{4.89}{rad/s} , \qquad \omega_2 = \qty{13.1}{rad/s} , $$
các chu kì là $\qty{1.28}{s}$ và $\qty{0.479}{s}$. Hàng thứ hai cho dạng mode, $A_2/A_1 = 3\beta/(3 - 2\beta)$: $1{,}43$ ở mode chậm và $-2{,}10$ ở mode nhanh.

*Kiểm tra.* Một con lắc kép bị hàn cứng là một thước dài $2l$, với $\omega^2 = 3g/(4l)$ theo @ex:lag-ruler, tức $\qty{4.95}{rad/s}$. Mode chậm gần với nó, với hai thước quay cùng chiều và thước dưới quay hơn một chút. Một chốt tự do cho hệ thêm một cách chuyển động, và mode chậm dùng nó để dao động chậm hơn thước hàn cứng một chút.
:::

::: figure fig:lag-modes {fig=m3-02-modes width=0.75}
Hai mode chuẩn của con lắc kép bằng thước, vẽ ở vị trí lệch xa nhất về mỗi bên. (a) Mode chậm, $\omega_1 = 0{,}856\sqrt{g/l}$: hai thước nghiêng cùng phía, với $\theta_2 = 1{,}43\,\theta_1$. (b) Mode nhanh, $\omega_2 = 2{,}30\sqrt{g/l}$: hai thước nghiêng ngược phía, với $\theta_2 = -2{,}10\,\theta_1$, và thước dưới quay quanh một điểm gần giữa nó.
:::

@fig:lag-modes vẽ hai dạng mode. Ở mode nhanh, thước dưới quay quanh một điểm gần giữa nó, nên chốt và đầu dưới chuyển động ngược chiều nhau một khoảng gần bằng nhau. Mọi dao động nhỏ là tổng của hai mode, như trong M2. Các chất điểm của M2 cho $0{,}765$ và $1{,}848$ lần $\sqrt{g/l}$ theo @eq:cpl-double-pendulum. Hai thước cho $0{,}856$ và $2{,}30$, vì một phần khối lượng của chúng nằm gần các điểm treo, nơi nó chuyển động ít hơn.

## Cú đẩy trong câu hỏi dự đoán

Hàm Lagrange cũng trả lời câu hỏi của @fig:lag-predict. Một ngón tay đẩy đầu dưới của hai thước đang treo sang ngang với một lực nhỏ $F$. Lực này không đến từ thế năng nào, nên nó ở lại vế phải, dưới dạng $Q_j$ trong @eq:lag-lagrange-k, còn các trọng lực đi vào $\mathcal{L}$.

Đầu dưới ở $x = l\sin\theta_1 + l\sin\theta_2$, nên theo @eq:cns-generalized-force $Q_1 = Fl\cos\theta_1$ và $Q_2 = Fl\cos\theta_2$, cả hai bằng $Fl$ khi đứng yên. Ở thời điểm đầu tiên, mọi góc và tốc độ đều bằng không, và @eq:lag-rulers với các lực này cho
$$ 8\ddot\theta_1 + 3\ddot\theta_2 = \frac{6F}{ml} , \qquad 3\ddot\theta_1 + 2\ddot\theta_2 = \frac{6F}{ml} , $$
$$ \ddot\theta_1 = -\frac67\,\frac{F}{ml} , \qquad \ddot\theta_2 = +\frac{30}{7}\,\frac{F}{ml} . $$
Thước dưới quay theo cú đẩy, và quay nhanh. Thước trên quay theo chiều ngược lại, nên chốt bắt đầu chuyển động ngược chiều ngón tay, với gia tốc $l\ddot\theta_1 = -6F/(7m)$ (@fig:lag-push).

::: figure fig:lag-push {fig=m3-02-push width=0.55}
Chuyển động đầu tiên của con lắc kép bằng thước dưới một cú đẩy $F$ ở đầu dưới, từ trạng thái đứng yên. Các mũi tên chỉ các gia tốc: đầu dưới chuyển động theo ngón tay, còn chốt chuyển động ngược lại.
:::

Một giới hạn làm kết quả này đáng tin. Nếu thước trên không có khối lượng, chốt có thể trượt ngang tự do, và thước dưới sẽ bắt đầu như một thước tự do bị đẩy ở một đầu. Một thước tự do bị đẩy ở một đầu có khối tâm tăng tốc với gia tốc $F/m$ và quay với gia tốc góc $\tfrac12 Fl/\bigl(\tfrac{1}{12}ml^2\bigr) = 6F/(ml)$. Đầu kia của nó chuyển động lùi với gia tốc $3F/m - F/m = 2F/m$. Thước trên, nhờ có khối lượng, cản chuyển động lùi đó, và giảm nó từ $2F/m$ xuống $6F/(7m)$.

## Dao động lớn

Ở góc lớn, @eq:lag-rulers không có nghiệm dưới dạng công thức, nhưng máy tính giải nó trong chớp mắt. @fig:lag-parting cho thấy hai lần chạy bắt đầu với cả hai thước nằm ngang bằng đinh, đứng yên. Ở lần thứ nhất, thước dưới bắt đầu ở $90^\circ$; ở lần thứ hai, ở $91^\circ$. Trong giây đầu tiên hai đường cong trùng lên nhau. Đến $\qty{2.6}{s}$ chúng chênh nhau hơn $30^\circ$, và sau đó chúng không còn gì chung.

::: figure fig:lag-parting {fig=m3-02-parting interactive=lag-double-pendulum width=0.85}
Góc $\theta_2$ của thước dưới theo thời gian, từ @eq:lag-rulers với $l = \qty{0.30}{m}$, cho hai lần bắt đầu từ đứng yên: $\theta_1 = \theta_2 = 90^\circ$ (đường liền), và $\theta_1 = 90^\circ$, $\theta_2 = 91^\circ$ (nét đứt). Hai lần chạy tách nhau sau khoảng hai giây, và ở lần chạy thứ hai thước dưới vượt qua đỉnh lúc \qty{4.3}{s}.
:::

Trong phiên bản chuyển động của @fig:lag-parting, các thanh trượt đặt hai góc lúc bắt đầu và thời gian. Một bóng mờ màu xám bắt đầu lệch $0{,}1^\circ$ ở thước dưới, và hình cho biết hai lần chạy đã trôi xa nhau bao nhiêu. Từ góc nhỏ, bóng mờ bám theo các thước; từ góc lớn, nó rời khỏi chúng trong vài giây.

Các phương trình là chính xác và điểm xuất phát chỉ khác nhau một độ. Lần chạy không làm mất năng lượng: $K + U$ tính được thay đổi ít hơn một phần tỉ của $mgl$. Sự tách nhau đến từ chính chuyển động, vốn khuếch đại những khác biệt nhỏ ở điểm xuất phát. Đây là hỗn loạn, và đó là lí do bài thí nghiệm của chương này chỉ so sánh giây đầu tiên của một dao động lớn với các phương trình. Hàm Lagrange cho ngay các phương trình đúng. Còn nghiệm của chúng làm gì thì vẫn có thể khó.

::: check chk:lag-worked-systems
1. Hãy tìm gia tốc của máy Atwood trong @ex:lag-atwood-heavy nếu ròng rọc của nó là một vành mỏng khối lượng \qty{0.40}{kg}, với toàn bộ khối lượng ở vành.
2. Trong @ex:lag-sliding-support, quả nặng được kéo lệch sang một bên rồi thả ra khi khối đứng yên. Khối dịch chuyển bao xa trong khi quả nặng đi từ $10^\circ$ ở một bên sang $10^\circ$ ở bên kia?
3. Cả hai thước đứng yên, nhưng thước trên bị quay một góc nhỏ $\theta_1$ và thước dưới thẳng đứng. Dùng @eq:lag-rulers để tìm $\ddot\theta_1$ và $\ddot\theta_2$ ở thời điểm đó.
4. Một con lắc kép bằng thước dài \qty{0.30}{m} dao động ở mode chậm. Nó thực hiện bao nhiêu dao động trong mười giây?
:::
