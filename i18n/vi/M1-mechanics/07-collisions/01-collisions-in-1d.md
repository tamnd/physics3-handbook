---
title: Va chạm trong một chiều
source: content/M1-mechanics/07-collisions/01-collisions-in-1d.md
source_hash: "4028b38e"
translator: agent:m1ch07
reviewed_by: ""
---

Hai xe lăn về phía nhau trên một đường ray thẳng rồi va vào nhau. Bạn biết mỗi xe lao tới nhanh bao nhiêu. Sau va chạm, mỗi xe rời đi nhanh bao nhiêu? Chương 5 đã cho một quy luật của [va chạm]{.idx sub="một chiều"}: động lượng toàn phần như nhau trước và sau va chạm. Nhưng bạn phải tìm hai tốc độ, mà một phương trình thì không đủ để tìm hai ẩn số. Bạn cần biết thêm điều gì đó về cách hai xe va vào nhau. Mục này bổ sung quy luật thứ hai cho hai trường hợp: hai xe dính vào nhau, hoặc hai xe tách ra mà động năng không mất đi chút nào.

## Mô hình va chạm ngắn

::: model mod:short-collision (Va chạm ngắn) {lean="none: a model of the time scales of a collision; it gives no equation to prove"}
Hai vật chuyển động dọc theo một đường thẳng, trục $x$. Trước va chạm, mỗi vật chuyển động với một vận tốc không đổi, và sau va chạm, mỗi vật lại chuyển động với một vận tốc không đổi. Mô hình đưa ra ba giả thiết.

1. Thời gian tiếp xúc ngắn. Trong thời gian tiếp xúc, các vật đẩy nhau bằng những nội lực lớn, còn các ngoại lực dọc theo $x$, chẳng hạn lực ma sát của sàn, chỉ truyền một xung lượng nhỏ.
2. Các vật không dịch chuyển xa trong thời gian tiếp xúc. Vì vậy ta có thể nói rằng va chạm xảy ra tại một nơi và tại một thời điểm.
3. Các vật không quay, và chúng chỉ chuyển động dọc theo $x$. Mỗi vật là một chất điểm có khối lượng của vật, như trong Chương 5.
:::

Giả thiết thứ nhất là giả thiết quan trọng. Trong một vụ va chạm của hai ô tô, thời gian tiếp xúc kéo dài khoảng \qty{0.1}{s}, và tốc độ của mỗi xe thay đổi vài mét trên giây. Trong cùng \qty{0.1}{s} đó, lực ma sát của mặt đường với hệ số 0,7 chỉ có thể làm tốc độ thay đổi nhiều nhất $0{,}7 \times \const{g} \times \qty{0.1}{s} = \qty{0.7}{m/s}$, và ít hơn nhiều khi bánh xe lăn. Với hai quả bi-a, thời gian tiếp xúc kéo dài khoảng \qty{0.2}{ms}, và ma sát của mặt nỉ hầu như không thay đổi gì. Trong mô hình này, động lượng toàn phần của hai vật như nhau trước và sau va chạm (@der:momentum-conservation). Với các vận tốc $v$ dọc theo $x$, chỉ số $\mathrm{i}$ dành cho các giá trị ban đầu, trước va chạm, và $\mathrm{f}$ dành cho các giá trị cuối, sau va chạm,
$$ m_1 v_{1\mathrm{i}} + m_2 v_{2\mathrm{i}} = m_1 v_{1\mathrm{f}} + m_2 v_{2\mathrm{f}} . $$ {#eq:momentum-1d}
Mỗi vận tốc có một dấu: dương khi hướng sang phải, âm khi hướng sang trái.

Động năng thì khác. @fig:collision-1d-cases cho thấy ba va chạm của cùng hai xe với cùng các vận tốc trước va chạm. Động lượng sau va chạm như nhau trong cả ba trường hợp. Động năng thì không.

::: figure fig:collision-1d-cases {fig=m1-07-collision-1d-cases width=1}
Ba va chạm của hai xe \qty{1.0}{kg}. Trước mỗi va chạm, xe A chuyển động với tốc độ \qty{2.0}{m/s} và xe B đứng yên. (a) Các xe có lò xo ở tấm cản: A dừng lại và B tiếp tục chuyển động với tốc độ \qty{2.0}{m/s}. (b) Tấm cản bằng cao su cứng: A tiếp tục chuyển động với tốc độ \qty{0.5}{m/s} và B với tốc độ \qty{1.5}{m/s}. (c) Tấm cản có dính đất sét và hai xe dính vào nhau: cả hai chuyển động với tốc độ \qty{1.0}{m/s}. Các cột bên phải cho động lượng toàn phần và động năng toàn phần sau mỗi va chạm. Động lượng lần nào cũng là $\qty{2.0}{kg m/s}$. Động năng là \qty{2.0}{J}, \qty{1.25}{J} và \qty{1.0}{J}.
:::

::: definition def:elastic-collision (Va chạm đàn hồi)
Một va chạm là một **va chạm đàn hồi** khi động năng toàn phần của các vật như nhau trước và sau va chạm.
:::

::: definition def:inelastic-collision (Va chạm không đàn hồi)
Một va chạm là một **va chạm không đàn hồi** khi động năng toàn phần của các vật sau va chạm nhỏ hơn trước va chạm. Phần động năng bị mất trở thành nội năng của các vật, âm thanh và dao động.
:::

::: definition def:perfectly-inelastic-collision (Va chạm mềm)
Một va chạm là một **va chạm mềm** khi các vật dính vào nhau và chuyển động với cùng một vận tốc sau va chạm.
:::

Từ "đàn hồi" không có nghĩa là các vật mềm hay co giãn được. Một viên bi thép rơi trên một tấm thép nảy lên gần như cao bằng độ cao nó đã rơi, và va chạm của nó gần như đàn hồi. Một cục bột nhào mềm hoàn toàn không nảy lên. Trong mỗi va chạm thực của các vật lớn, một phần động năng bị mất. Va chạm đàn hồi là một giới hạn mà một số va chạm tiến gần đến. Va chạm của các nguyên tử khí hiếm ở nhiệt độ phòng là đàn hồi. Năng lượng của một va chạm như vậy quá nhỏ để thay đổi trạng thái của các electron trong nguyên tử, và nguyên tử không có chuyển động bên trong nào khác.

Động năng cũng có thể tăng lên trong một va chạm. Điều này xảy ra khi các vật có năng lượng tích trữ mà sự tiếp xúc giải phóng ra, như một lò xo bị nén đặt giữa hai xe. Một va chạm như vậy có phần giống một vụ nổ. Ta không xét loại này ở đây, nhưng @eq:momentum-1d vẫn đúng với nó.

## Các vật dính vào nhau

Trong một va chạm mềm, $v_{1\mathrm{f}} = v_{2\mathrm{f}} = v_\mathrm{f}$. Khi đó @eq:momentum-1d chỉ còn một ẩn số, và
$$ v_\mathrm{f} = \frac{m_1 v_{1\mathrm{i}} + m_2 v_{2\mathrm{i}}}{m_1 + m_2} . $$ {#eq:sticky}
Đây là vận tốc của khối tâm của hai vật (@eq:p-equals-mv). Khối tâm chuyển động với vận tốc không đổi qua suốt va chạm (@eq:cm-motion), và sau va chạm, hai vật chuyển động cùng với nó.

Khi vật 2 đứng yên trước va chạm, $v_\mathrm{f} = m_1 v_{1\mathrm{i}}/(m_1 + m_2)$. Tỉ số của động năng sau và trước va chạm là
$$ \frac{K_\mathrm{f}}{K_\mathrm{i}} = \frac{\tfrac12 (m_1 + m_2) v_\mathrm{f}^2}{\tfrac12 m_1 v_{1\mathrm{i}}^2} = \frac{m_1}{m_1 + m_2} . $$ {#eq:sticky-energy-ratio}
Vậy phần $m_2/(m_1 + m_2)$ của động năng bị mất. Một ô tô đâm vào một con ruồi đang bay hầu như không mất chút động năng nào, vì chỉ tốc độ của con ruồi thay đổi nhiều. Khi một ô tô đâm vào một xe tải nhỏ cùng khối lượng đang đỗ, một nửa động năng bị mất. Một viên đạn dừng lại trong một khối gỗ nặng mất gần như toàn bộ động năng, và viên đạn cùng phần gỗ quanh nó nóng lên. @fig:sticky-loss-vs-mass-ratio cho thấy phần động năng bị mất với mọi tỉ số khối lượng.

::: figure fig:sticky-loss-vs-mass-ratio {fig=m1-07-sticky-loss-vs-mass-ratio width=1}
Phần động năng mà một va chạm mềm biến thành các dạng khác, theo tỉ số khối lượng $m_2/m_1$ trên thang logarit. Vật 2 đứng yên trước va chạm. Đường cong là $m_2/(m_1 + m_2)$. Nó bằng một nửa khi hai khối lượng bằng nhau và tiến tới 1 khi một vật nhẹ va vào một vật nặng.
:::

::: example ex:sticky-cars (Một ô tô đâm vào một ô tô đang đỗ)
Một ô tô \qty{1200}{kg} chuyển động với tốc độ \qty{15.0}{m/s} (\qty{54}{km/h}) và đâm từ phía sau vào một ô tô \qty{1500}{kg} đang đỗ. Các tấm cản móc vào nhau và hai xe cùng chuyển động tiếp. Tìm tốc độ của chúng ngay sau va chạm, và phần động năng mà va chạm biến thành các dạng khác.

*Ước lượng.* Khối lượng toàn phần lớn hơn hai lần khối lượng của xe đang chạy một chút, nên tốc độ giảm xuống còn ít hơn một nửa một chút: khoảng \qty{7}{m/s}. Hơn một nửa động năng một chút bị mất.

*Lời giải.* Theo @eq:sticky,
$$ v_\mathrm{f} = \frac{1200 \times 15.0}{1200 + 1500}\,\mathrm{m/s} = \qty{6.67}{m/s} . $$
Động năng trước va chạm là $\tfrac12 \times 1200 \times 15{,}0^2\,\mathrm{J} = \qty{135}{kJ}$, và sau va chạm là $\tfrac12 \times 2700 \times 6{,}667^2\,\mathrm{J} = \qty{60.0}{kJ}$. Va chạm biến $\qty{75.0}{kJ}$ thành các dạng khác. Đó là phần $1500/2700 = 5/9$ của @eq:sticky-energy-ratio.

*Kiểm tra.* Động lượng trước va chạm là $\qty{18\,000}{kg m/s}$ và sau va chạm là $2700 \times 6{,}67\,\mathrm{kg\,m/s} = \qty{18\,000}{kg m/s}$. Không có động lượng nào bị mất. Phần năng lượng \qty{75}{kJ} làm biến dạng kim loại của cả hai xe, sinh ra nhiệt và âm thanh. @fig:car-crash-sticky so sánh động lượng và động năng trước và sau va chạm.
:::

::: figure fig:car-crash-sticky {fig=m1-07-car-crash-sticky width=1}
Va chạm của @ex:sticky-cars. Bên trái: ô tô \qty{1200}{kg} chạy với tốc độ \qty{15.0}{m/s} và ô tô đang đỗ trước va chạm, và hai xe móc vào nhau chuyển động với tốc độ \qty{6.67}{m/s} sau va chạm. Bên phải: các cột động lượng và động năng trước và sau va chạm. Cột động lượng giữ nguyên chiều cao, $\qty{18\,000}{kg m/s}$. Cột động năng giảm từ \qty{135}{kJ} xuống \qty{60}{kJ}, và phần tô bóng, \qty{75}{kJ}, trở thành sự biến dạng kim loại, nhiệt và âm thanh.
:::

Trong một va chạm mềm, động lượng không bị mất. Chính động năng mới bị mất. Cả hai phát biểu đều xuất phát từ cùng các nội lực: chúng đẩy hai vật bằng những lực bằng nhau và ngược chiều, nên xung lượng của chúng triệt tiêu nhau. Nhưng các vật dịch chuyển những quãng đường khác nhau trong lúc đẩy nhau, và chúng bị biến dạng, nên công của các lực không triệt tiêu nhau.

## Va chạm đàn hồi

Trong một va chạm đàn hồi, động năng cho phương trình thứ hai. Ta tìm các vận tốc sau va chạm.

::: derivation der:elastic-1d (Va chạm đàn hồi trong một chiều)
Viết @eq:momentum-1d và đẳng thức của các động năng sao cho các số hạng của mỗi vật nằm ở một vế:
$$ m_1 (v_{1\mathrm{i}} - v_{1\mathrm{f}}) = m_2 (v_{2\mathrm{f}} - v_{2\mathrm{i}}) , $$
$$ m_1 (v_{1\mathrm{i}}^2 - v_{1\mathrm{f}}^2) = m_2 (v_{2\mathrm{f}}^2 - v_{2\mathrm{i}}^2) . $$
Phân tích các hiệu bình phương ở dòng thứ hai thành nhân tử: $m_1 (v_{1\mathrm{i}} - v_{1\mathrm{f}})(v_{1\mathrm{i}} + v_{1\mathrm{f}}) = m_2 (v_{2\mathrm{f}} - v_{2\mathrm{i}})(v_{2\mathrm{f}} + v_{2\mathrm{i}})$. Một nghiệm là $v_{1\mathrm{f}} = v_{1\mathrm{i}}$ và $v_{2\mathrm{f}} = v_{2\mathrm{i}}$: các vật không chạm nhau. Với mỗi nghiệm khác, chia dòng thứ hai cho dòng thứ nhất. Ta được $v_{1\mathrm{i}} + v_{1\mathrm{f}} = v_{2\mathrm{f}} + v_{2\mathrm{i}}$, hay
$$ v_{2\mathrm{f}} - v_{1\mathrm{f}} = -(v_{2\mathrm{i}} - v_{1\mathrm{i}}) . $$ {#eq:relative-velocity-reverses}
Phương trình này là tuyến tính. Cùng với @eq:momentum-1d, nó cho một nghiệm:
$$ v_{1\mathrm{f}} = \frac{(m_1 - m_2)\,v_{1\mathrm{i}} + 2m_2 v_{2\mathrm{i}}}{m_1 + m_2} , \qquad v_{2\mathrm{f}} = \frac{(m_2 - m_1)\,v_{2\mathrm{i}} + 2m_1 v_{1\mathrm{i}}}{m_1 + m_2} . $$ {#eq:elastic-1d}
Vậy hai định luật bảo toàn có đúng hai nghiệm: các vật không chạm nhau, hoặc chúng va chạm như @eq:elastic-1d cho biết.
:::

::: lean der:elastic-1d
Lean kiểm tra kết quả của phép suy ra này trên một đường thẳng, với các khối lượng $m_1 > 0$ và $m_2 > 0$. Các vận tốc cuối có động lượng và động năng của lúc đầu khi và chỉ khi $v_{1\mathrm{f}} = v_{1\mathrm{i}}$ và $v_{2\mathrm{f}} = v_{2\mathrm{i}}$, hoặc các vận tốc cuối là các vận tốc của @eq:elastic-1d. Vậy trong Lean, hai định luật bảo toàn cũng có đúng hai nghiệm, và cả hai nghiệm đều tuân theo hai định luật đó.
:::

@eq:relative-velocity-reverses là dạng đáng nhớ. Trong một va chạm đàn hồi, vận tốc tương đối của các vật đổi chiều: sau va chạm, chúng rời xa nhau cũng nhanh như khi chúng lại gần nhau trước va chạm. @fig:relative-velocity-reverses cho thấy điều này trên đồ thị vị trí theo thời gian.

@fig:elastic-energy-ellipse biểu diễn hai nghiệm bằng hình vẽ. Mỗi cặp vận tốc cuối $(v_{1\mathrm{f}}, v_{2\mathrm{f}})$ là một điểm của một mặt phẳng. Định luật bảo toàn động lượng cho phép các điểm của một đường thẳng, và định luật bảo toàn năng lượng cho phép các điểm của một elip. Đường thẳng cắt elip tại hai điểm. Một điểm là trạng thái ban đầu, và điểm kia là kết quả của va chạm.

::: figure fig:elastic-energy-ellipse {fig=m1-07-elastic-energy-ellipse width=1}
Mặt phẳng của các vận tốc cuối cho một xe \qty{2.0}{kg} chuyển động với tốc độ \qty{3.0}{m/s} va vào một xe \qty{1.0}{kg} đang đứng yên. Các điểm trên đường thẳng có động lượng của trạng thái ban đầu, $\qty{6.0}{kg m/s}$. Các điểm trên elip có động năng của trạng thái ban đầu, \qty{9.0}{J}. Đường thẳng cắt elip tại $(3{,}0, 0)$, nơi các xe không chạm nhau, và tại $(1{,}0, 4{,}0)$, kết quả của va chạm đàn hồi. Điểm $(2{,}0, 2{,}0)$ bên trong elip là va chạm mềm, với động năng nhỏ hơn.
:::

::: example ex:elastic-two-carts (Một va chạm đàn hồi của hai xe)
Một xe \qty{2.0}{kg} chuyển động với tốc độ \qty{3.0}{m/s} và va vào một xe \qty{1.0}{kg} đang đứng yên. Các tấm cản có lò xo, và va chạm là đàn hồi. Tìm các vận tốc sau va chạm.

*Ước lượng.* Xe thứ nhất nặng hơn, nên nó tiếp tục chuyển động về phía trước, nhưng chậm hơn. Xe nhẹ rời đi nhanh hơn tốc độ xe nặng lao tới, vì vận tốc tương đối đổi chiều.

*Lời giải.* Với $v_{2\mathrm{i}} = 0$, @eq:elastic-1d cho
$$ v_{1\mathrm{f}} = \frac{2.0 - 1.0}{2.0 + 1.0} \times 3.0\,\mathrm{m/s} = \qty{1.0}{m/s} , \qquad v_{2\mathrm{f}} = \frac{2 \times 2.0}{2.0 + 1.0} \times 3.0\,\mathrm{m/s} = \qty{4.0}{m/s} . $$

*Kiểm tra.* Động lượng trước va chạm là $\qty{6.0}{kg m/s}$ và sau va chạm là $(2{,}0 \times 1{,}0 + 1{,}0 \times 4{,}0)\,\mathrm{kg\,m/s} = \qty{6.0}{kg m/s}$. Động năng trước va chạm là \qty{9.0}{J} và sau va chạm là $(1{,}0 + 8{,}0)\,\mathrm{J} = \qty{9.0}{J}$. Vận tốc tương đối trước va chạm là $-\qty{3.0}{m/s}$ và sau va chạm là $+\qty{3.0}{m/s}$. @fig:elastic-example-bars cho thấy phần của mỗi xe.
:::

::: figure fig:elastic-example-bars {fig=m1-07-elastic-example-bars width=1}
Động lượng và động năng của hai xe trong @ex:elastic-two-carts, trước và sau va chạm. Mỗi cột được chia thành phần của xe 1 và phần của xe 2. Xe nặng truyền $\qty{4.0}{kg m/s}$ động lượng và \qty{8.0}{J} động năng của nó cho xe nhẹ. Các tổng không thay đổi.
:::

::: figure fig:relative-velocity-reverses {fig=m1-07-relative-velocity-reverses width=1}
Vị trí của các xe trong @ex:elastic-two-carts theo thời gian. Trước va chạm, khoảng cách giữa hai xe thu hẹp với tốc độ \qty{3.0}{m/s}. Sau va chạm, khoảng cách đó nới rộng với tốc độ \qty{3.0}{m/s}. Đường nét đứt là khối tâm, chuyển động với tốc độ \qty{2.0}{m/s} trong suốt thời gian.
:::

## Ba trường hợp đặc biệt

Đặt $v_{2\mathrm{i}} = 0$ trong @eq:elastic-1d. Với tỉ số khối lượng $q = m_2/m_1$,
$$ \frac{v_{1\mathrm{f}}}{v_{1\mathrm{i}}} = \frac{1 - q}{1 + q} , \qquad \frac{v_{2\mathrm{f}}}{v_{1\mathrm{i}}} = \frac{2}{1 + q} . $$ {#eq:elastic-at-rest}
@fig:elastic-1d-solution vẽ đồ thị của cả hai. Có ba trường hợp đáng ghi nhớ.

- *Khối lượng bằng nhau*, $q = 1$. Vật đang chuyển động dừng lại, còn vật đang đứng yên nhận trọn vận tốc đó. Hai vật trao đổi vận tốc cho nhau. Một cú đánh trực diện trong bi-a và các tiếng lách cách của [con lắc Newton]{.idx} diễn ra theo cách này.
- *Một vật nặng va vào một vật nhẹ*, $q \to 0$. Vật nặng tiếp tục chuyển động gần như trước, và vật nhẹ bay đi với tốc độ gần bằng $2v_{1\mathrm{i}}$. Một quả bóng bowling va vào một quả bóng bàn đang đứng yên làm quả bóng bàn bay đi với tốc độ gần gấp đôi tốc độ của quả bóng bowling.
- *Một vật nhẹ va vào một vật nặng*, $q \to \infty$. Vật nặng hầu như không chuyển động, và vật nhẹ nảy ngược lại với gần như toàn bộ tốc độ của nó. Quả bóng đập vào tường là trường hợp này.

::: figure fig:elastic-1d-solution {fig=m1-07-elastic-1d-solution width=1 interactive=elastic-1d-solution}
Các vận tốc sau một va chạm đàn hồi, tính theo đơn vị là vận tốc $v_{1\mathrm{i}}$ của vật 1, khi vật 2 đứng yên trước va chạm. Tỉ số khối lượng $m_2/m_1$ được vẽ trên thang logarit. Vật 1 tiếp tục chuyển động khi $m_2 < m_1$, dừng lại khi hai khối lượng bằng nhau, và nảy ngược lại khi $m_2 > m_1$. Vật 2 luôn chuyển động về phía trước, với tốc độ từ 0 đến hai lần $v_{1\mathrm{i}}$.
:::

Trong một va chạm đàn hồi, một vật nặng hơn va vào một vật nhẹ hơn đang đứng yên luôn tiếp tục chuyển động về phía trước, còn một vật nhẹ hơn thì nảy ngược lại. Như vậy vật nặng không "thắng" vì đẩy mạnh hơn. Các lực tác dụng lên hai vật bằng nhau và ngược chiều tại mỗi thời điểm. Chỉ gia tốc của chúng là khác nhau.

::: check chk:collisions-1d
1. Một xe \qty{2.0}{kg} chuyển động với tốc độ \qty{3.0}{m/s} va vào một xe \qty{1.0}{kg} đang đứng yên, và hai xe dính vào nhau. Tìm tốc độ của chúng sau va chạm và phần động năng mà va chạm biến thành các dạng khác.
2. Một quả bóng \qty{0.10}{kg} chuyển động với tốc độ \qty{4.0}{m/s} va trực diện vào một quả bóng cùng khối lượng đang đứng yên. Va chạm là đàn hồi. Các vận tốc sau va chạm bằng bao nhiêu?
3. Hai vật chuyển động về phía nhau với tốc độ tương đối \qty{5.0}{m/s} và va chạm đàn hồi. Chúng rời xa nhau nhanh bao nhiêu?
4. Một quả bóng bàn va trực diện vào một quả bóng bowling đang đứng yên với tốc độ \qty{10}{m/s}, và va chạm là đàn hồi. Quả bóng bàn nảy ngược lại với tốc độ khoảng bao nhiêu?
:::
