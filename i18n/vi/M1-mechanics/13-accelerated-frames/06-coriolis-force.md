---
title: Lực Coriolis
source: content/M1-mechanics/13-accelerated-frames/06-coriolis-force.md
source_hash: "6bba0246"
translator: agent:m1ch13
reviewed_by: ""
---

Treo một quả cầu nặng trên một sợi dây dài và cho nó dao động dọc theo một vạch kẻ trên sàn. Một giờ sau, hãy quay lại. Trừ khi bạn sống ở xích đạo, quả cầu không còn dao động dọc theo vạch đó nữa, dù bạn không thấy gì đẩy nó sang bên. Làm nó đổi hướng là lực Coriolis $-2m\boldsymbol{\Omega} \times \mathbf{v}'$ của Mục 13.4, lực tác dụng lên một vật chuyển động trên mặt đất. Lực này nhỏ: nhiều nhất là $2\Omega v' = \qty{1.46e-4}{m/s^2}$ cho mỗi mét trên giây của tốc độ. Trong đời sống hằng ngày, ma sát của mặt đường, lực đẩy của bàn tay hay gió lấn át nó. Nhưng nó tác dụng liên tục và luôn về một phía. Qua một lần rơi dài, một chuyến bay dài hay một dao động chậm, nó cộng dồn lại. Mục này tìm hướng của nó trên mặt đất và theo dõi nó trong một hòn đá rơi, trong gió, trong một bồn rửa, trong đường bay của một quả đạn pháo và trong con lắc của Foucault.

## Lực Coriolis trên mặt đất {#sec:coriolis-ground}

Tại một điểm trên mặt đất ở vĩ độ $\lambda$, lấy trục $x$ hướng về phía đông, $y$ về phía bắc và $z$ hướng lên. @fig:coriolis-local-axes cho thấy trục Trái Đất nằm trong mặt phẳng của $y$ và $z$. Nó hướng về phía bắc và lên trên, hợp với đường chân trời một góc $\lambda$, nên

$$ \boldsymbol{\Omega} = \Omega\,(0,\ \cos\lambda,\ \sin\lambda). $$

::: figure fig:coriolis-local-axes {fig=m1-13-coriolis-local-axes width=0.6}
Các trục tại chỗ ở một điểm có vĩ độ $\lambda$: $x$ hướng về phía đông, vào trong trang giấy, $y$ về phía bắc và $z$ hướng lên. Vận tốc góc $\boldsymbol{\Omega}$ của Trái Đất song song với trục đi qua hai cực. Tại điểm đó, nó có thành phần $\Omega\cos\lambda$ dọc theo $y$ và thành phần $\Omega\sin\lambda$ dọc theo $z$.
:::

Viết vận tốc trong hệ quy chiếu mặt đất là $\mathbf{v}' = (v'_x, v'_y, v'_z)$. Tích có hướng cho gia tốc Coriolis:

$$ -2\boldsymbol{\Omega} \times \mathbf{v}' = 2\Omega\,\left(v'_y\sin\lambda - v'_z\cos\lambda,\ \ -v'_x\sin\lambda,\ \ v'_x\cos\lambda\right). $$ {#eq:coriolis-local}

Đọc lần lượt ba thành phần.

- Một vật chuyển động trên mặt đất, với $v'_z = 0$, chịu gia tốc nằm ngang bằng $2\Omega\sin\lambda$ nhân với tốc độ của nó, vuông góc với vận tốc của nó. Ở nửa bắc của Trái Đất, nơi $\sin\lambda > 0$, gia tốc này hướng về bên phải hướng chuyển động. Ở nửa nam, nó hướng về bên trái. Ở xích đạo, nó bằng không.
- Một vật đang rơi, với $v'_z < 0$, chịu một gia tốc hướng về phía đông, có độ lớn $2\Omega\cos\lambda\,|v'_z|$. Một vật đang đi lên bị đẩy về phía tây.
- Một vật chuyển động về phía đông bị đẩy lên, và một vật chuyển động về phía tây bị đẩy xuống. Một con tàu đi về phía đông nhẹ hơn một chút so với một con tàu đi về phía tây. [Eötvös]{.idx key="hiệu ứng Eötvös"} đã giải thích hiệu ứng này trong các phép đo trọng lực trên biển, vào đầu thế kỉ XX.

Thành phần thẳng đứng chỉ làm trọng lượng thay đổi một chút. Các thành phần nằm ngang làm thay đổi đường đi.

::: example ex:car-coriolis (Lực Coriolis tác dụng lên một ô tô)
Một ô tô chạy về phía bắc với $v' = \qty{30}{m/s}$ trên một con đường thẳng và nằm ngang ở vĩ độ $\lambda = 45^\circ$. Tìm gia tốc Coriolis nằm ngang và hướng của nó. Lấy $\Omega = \qty{7.292e-5}{rad/s}$.

*Lời giải.* Ô tô chuyển động dọc theo $y$, nên theo @eq:coriolis-local gia tốc nằm ngang hướng dọc theo $x$, về phía đông:

$$ a_\text{Cor} = 2\Omega v'\sin\lambda = \qty{3.09e-3}{m/s^2}. $$

Đó là $3{,}15 \times 10^{-4}$ của $g$, về bên phải hướng chuyển động. Mặt đường phải đẩy ô tô về phía tây bằng một lực ma sát $m a_\text{Cor}$ để giữ nó trên đường thẳng.

*Kiểm tra.* Không có ma sát, trên mặt băng, ô tô sẽ chuyển động trên một đường tròn về bên phải với bán kính $v'^2/a_\text{Cor} = \qty{291}{km}$. Độ cong này nhỏ hơn rất nhiều so với các khúc cua của bất kì con đường nào. @fig:car-coriolis vẽ hai trường hợp này.
:::

::: figure fig:car-coriolis {fig=m1-13-car-coriolis width=1.0 alt="Hai hình nhìn từ trên xuống, hướng bắc ở phía trên và hướng đông ở bên phải. Bên trái: một ô tô trên một con đường thẳng chạy về phía bắc, với vận tốc v phẩy hướng lên trên trang. Trên ô tô, lực Coriolis m a Cor chỉ về phía đông, sang phải, và lực ma sát của mặt đường, có cùng độ lớn, chỉ về phía tây; a Cor bằng 3,09 nhân 10 mũ trừ 3 mét trên giây bình phương. Bên phải: trên mặt băng, ô tô sẽ rẽ sang phải trên một đường tròn bán kính 291 kilômét, theo chiều kim đồng hồ, vẽ đúng tỉ lệ với một thanh dài 100 kilômét; con đường thẳng là một đường nét đứt dọc theo phần đầu của đường tròn."}
Ô tô của @ex:car-coriolis, chạy về phía bắc với 30 m/s ở vĩ độ $45^\circ$, nhìn từ trên xuống. (a) Trên mặt đường, lực Coriolis $m a_\text{Cor}$ chỉ về phía đông. Lực ma sát của mặt đường chỉ về phía tây và có cùng độ lớn. Các mũi tên không đúng tỉ lệ: $a_\text{Cor} = \qty{3.09e-3}{m/s^2}$. (b) Trên mặt băng, không có ma sát, ô tô sẽ rẽ sang phải trên một đường tròn bán kính 291 km, vẽ đúng tỉ lệ.
:::

## Một hòn đá rơi {#sec:falling-body}

Bây giờ bạn có thể trả lời câu hỏi Dự đoán ở đầu chương. Một hòn đá rơi không vận tốc đầu từ độ cao $H$. Vận tốc thẳng đứng của nó là $v'_z = -g t$, như trong Chương 1. Lực Coriolis chỉ làm vận tốc này thay đổi một chút, nên lấy $v'_z = -gt$ trong @eq:coriolis-local. Gia tốc về phía đông là $2\Omega g t\cos\lambda$. Lấy tích phân hai lần từ trạng thái đứng yên: hòn đá dời về phía đông một đoạn $\tfrac13\Omega g t^3\cos\lambda$. Nó rơi trong thời gian $t = \sqrt{2H/g}$, nên nó chạm đất về phía đông của điểm nằm ngay dưới chỗ thả, cách một đoạn

$$ x = \tfrac13\Omega g t^3\cos\lambda = \tfrac13\Omega\sqrt{8H^3/g}\,\cos\lambda. $$ {#eq:eastward-deflection}

::: example ex:tower-drop (Một hòn đá thả từ một tháp cao 100 m)
Một hòn đá rơi không vận tốc đầu từ đỉnh một tháp cao $H = \qty{100}{m}$. Tìm độ lệch ở xích đạo và ở vĩ độ $45^\circ$. Bỏ qua không khí, và lấy $g = \const{g}$ và $\Omega = \qty{7.292e-5}{rad/s}$.

*Lời giải.* Thời gian rơi là

$$ t = \sqrt{\frac{2H}{g}} = \qty{4.515}{s}. $$

Ở xích đạo, $\cos\lambda = 1$, và @eq:eastward-deflection cho

$$ x = \tfrac13\Omega g t^3 = \qty{22.0}{mm}, $$

về phía đông. Ở $45^\circ$, độ lệch phải nhân với $\cos 45^\circ$: 15,5 mm.

*Kiểm tra.* Trong hệ quy chiếu của các ngôi sao, đỉnh tháp xa trục Trái Đất hơn chân tháp 100 m, nên nó chuyển động về phía đông nhanh hơn $\Omega H = \qty{7.29}{mm/s}$. Hòn đá bắt đầu với tốc độ của đỉnh tháp, nên nó phải vượt lên trước chân tháp. Câu trả lời cho phần Dự đoán là: về phía đông, khoảng 2,2 cm.
:::

Phần kiểm tra của ví dụ cho hướng nhưng không cho con số chính xác. Trong hệ quy chiếu của các ngôi sao, trọng lực hướng về tâm Trái Đất, nên nó không gây mômen quanh trục, và hòn đá giữ nguyên mômen động lượng quanh trục (Chương 9). Khi rơi, nó đến gần trục hơn, nên nó phải quay nhanh hơn, như một người trượt băng thu tay lại thì quay nhanh hơn. Nó quay nhanh hơn cái tháp, và nó vượt lên trước về phía đông. Lập luận này, làm cẩn thận, lại cho @eq:eastward-deflection. @fig:coriolis-falling-body vẽ hai cách nhìn.

::: figure fig:coriolis-falling-body {fig=m1-13-coriolis-falling-body width=1.0}
Một hòn đá rơi từ một cái tháp ở xích đạo. (a) Trong hệ quy chiếu mặt đất, lực Coriolis đẩy nó về phía đông, và nó chạm đất về phía đông của chân dây dọi. (b) Trong hệ quy chiếu của các ngôi sao, nhìn từ phía trên Cực Bắc, cái tháp quay cùng Trái Đất. Hòn đá giữ nguyên mômen động lượng, quay nhanh hơn cái tháp khi rơi, và vượt lên trước. Không theo tỉ lệ: độ lệch là 2,2 cm với một tháp cao 100 m.
:::

[Ferdinand Reich]{.idx key="Reich, Ferdinand"} đã đo hiệu ứng này vào năm 1831. Ông thả các quả cầu rơi 158,5 m xuống một giếng mỏ ở Freiberg, xứ Sachsen, ở vĩ độ $50{,}9^\circ$. @eq:eastward-deflection cho 27,6 mm ở đó. Các lần thả riêng lẻ phân tán vài xentimét, vì không khí trong giếng, nên ông lấy trung bình của nhiều lần thả. Giá trị trung bình là khoảng 28 mm về phía đông. Một hiệu ứng thứ hai, nhỏ hơn nhiều, làm hòn đá lệch một chút về phía nam ở nửa bắc của Trái Đất. Nó có bậc $\Omega^2$, và ta bỏ qua nó.

## Gió quanh một vùng áp thấp {#sec:winds}

Không khí chảy từ nơi áp suất cao tới nơi áp suất thấp. Ở nửa bắc của Trái Đất, lực Coriolis làm nó rẽ sang phải. Vì thế không khí không chảy thẳng vào một [vùng áp thấp]{.idx key="gió!quanh một vùng áp thấp"}. Nó rẽ sang bên phải đường đi của nó và đi quanh vùng áp thấp ngược chiều kim đồng hồ khi nhìn từ trên xuống, như trong @fig:coriolis-winds. Ở nửa nam, không khí đi quanh một vùng áp thấp theo chiều kim đồng hồ. Đó là chiều xoáy của mỗi cơn bão trên bản đồ thời tiết.

::: figure fig:coriolis-winds {fig=m1-13-coriolis-winds width=1.0}
Không khí chảy về một vùng áp thấp ở nửa bắc của Trái Đất. (a) Nếu không có sự quay, không khí sẽ chảy thẳng vào, theo lực đẩy của áp suất (các mũi tên xám). (b) Lực Coriolis làm mỗi dòng rẽ sang phải. Không khí đi quanh vùng áp thấp ngược chiều kim đồng hồ và từ từ xoắn ốc vào trong. Gần mặt đất, ma sát làm nó xoắn vào nhanh hơn. Các đường đẳng áp là những đường tròn.
:::

Khi nào lực Coriolis quan trọng? So sánh nó với gia tốc mà một dòng chảy cần để rẽ. Không khí với tốc độ $v$ trên một đường cong có kích thước $L$ cần gia tốc $v^2/L$. Lực Coriolis cho $2\Omega v\sin\lambda$. Tỉ số là

$$ \frac{v^2/L}{2\Omega v\sin\lambda} = \frac{v}{2\Omega L\sin\lambda}, $$ {#eq:rossby-number}

[số Rossby]{.idx}. Với gió quanh một vùng áp thấp ở $45^\circ$, với $v = \qty{10}{m/s}$ và $L = \qty{1000}{km}$, tỉ số là 0,097. Lực Coriolis lớn gấp mười lần gia tốc rẽ của dòng chảy. Vì thế gió không thể chảy vào vùng áp thấp: nó thổi gần như dọc theo các đường đẳng áp, với lực đẩy của áp suất về phía vùng áp thấp cân bằng với lực Coriolis hướng ra xa nó. Sự cân bằng này đúng cho hầu hết các luồng gió phía trên mặt đất và cho các dòng hải lưu lớn.

## Chuyện hoang đường về bồn rửa {#sec:sink-myth}

Có thể bạn đã nghe nói rằng nước trong [bồn rửa]{.idx} chảy xuống theo chiều ngược kim đồng hồ ở nửa bắc của Trái Đất và theo chiều kim đồng hồ ở nửa nam. Áp dụng @eq:rossby-number cho một bồn rửa. Nước chuyển động với tốc độ khoảng $v = \qty{0.1}{m/s}$ trên kích thước $L = \qty{0.3}{m}$, nên tỉ số khoảng 3200 ở $45^\circ$. Gia tốc Coriolis vào khoảng $\qty{1e-5}{m/s^2}$. Nước trong bồn vẫn còn chuyển động do lúc đổ nước vào, lòng bồn không tròn, và lỗ thoát không ở tâm. Mỗi điều đó cho những gia tốc lớn hơn hàng trăm hay hàng nghìn lần. @fig:sink-myth-numbers so sánh các độ lớn. Chiều xoáy trong một bồn rửa là do cách bạn đổ nước vào, và nó có thể là chiều nào cũng được.

::: figure fig:sink-myth-numbers {fig=m1-13-sink-myth-numbers width=1.0}
Các gia tốc trong một bồn rửa và trong thời tiết, trên thang logarit, tính bằng m/s². Với bồn rửa, nước chuyển động 0,1 m/s trên 0,3 m; với thời tiết, gió 10 m/s quanh một vùng áp thấp rộng 1000 km; cả hai ở vĩ độ $45^\circ$. Trong bồn rửa, gia tốc $v^2/L$ của chỗ rẽ của dòng chảy lớn gấp 3200 lần gia tốc Coriolis. Trong thời tiết, gia tốc Coriolis lớn gấp mười lần $v^2/L$.
:::

Hiệu ứng có thật, nhưng phải mất công mới thấy được. Năm 1962, Ascher Shapiro ở MIT đổ nước vào một bể tròn rộng khoảng 1,8 m và để nước lắng yên trong một ngày. Sau đó ông mở một lỗ nhỏ ở tâm. Về cuối lúc nước chảy hết, nước xoáy ngược chiều kim đồng hồ, lần nào cũng vậy [@shapiro1962]. Năm 1965, một nhóm ở Sydney làm cùng thí nghiệm và tìm thấy chiều xoáy theo chiều kim đồng hồ của nửa nam Trái Đất [@trefethen1965]. Một ngày để yên làm các chuyển động do đổ nước tắt đi, và việc tháo nước chậm cho lực Coriolis thời gian để tác dụng.

## Đạn pháo tầm xa {#sec:long-range-shells}

Một quả đạn của [khẩu pháo tầm xa]{.idx key="đạn pháo tầm xa"} bay khoảng một phút qua hàng chục kilômét. Lực Coriolis tác dụng lên nó suốt thời gian đó. Vận tốc nằm ngang hàng trăm mét trên giây cho một lực đẩy sang ngang, theo @eq:coriolis-local. Vận tốc thẳng đứng cho một lực đẩy về phía tây khi đi lên và về phía đông khi đi xuống. Với một quả đạn bay 60 s qua 20 km, chúng cộng lại thành hàng chục mét, và @exr:cannon-ball tìm được 44 m. Pháo thủ phải ngắm bù cho điều đó.

## Con lắc Foucault {#sec:foucault}

Năm 1851, Léon Foucault treo một quả cầu 28 kg trên một sợi dây dài 67 m từ mái vòm của điện [Panthéon]{.idx} ở Paris. Nó dao động với chu kì 16,4 s, và trong một giờ mặt phẳng dao động của nó quay khoảng $11^\circ$, theo chiều kim đồng hồ khi nhìn từ trên xuống. Một **con lắc Foucault** là một con lắc dài có thể dao động trong bất kì mặt phẳng thẳng đứng nào. Mặt phẳng dao động của nó quay chậm so với mặt đất, vì mặt đất quay.

Bắt đầu ở Cực Bắc. Trong hệ quy chiếu của các ngôi sao, các lực tác dụng lên quả cầu, trọng lượng của nó và lực căng của sợi dây, đều nằm trong mặt phẳng dao động. Vì thế không có gì làm mặt phẳng quay: nó đứng yên so với các ngôi sao, và Trái Đất quay bên dưới nó. Trong hệ quy chiếu mặt đất, mặt phẳng quay theo chiều kim đồng hồ, một vòng trong một ngày sao, với $15{,}04^\circ$ mỗi giờ. Ở xích đạo, trục Trái Đất nằm ngang. Thành phần nằm ngang của lực Coriolis trong @eq:coriolis-local bằng không ở đó, và mặt phẳng không quay. Ở vĩ độ $\lambda$, chỉ thành phần thẳng đứng $\Omega\sin\lambda$ của sự quay tác dụng lên dao động nằm ngang. Mặt phẳng quay theo chiều kim đồng hồ ở bắc bán cầu và ngược chiều kim đồng hồ ở nam bán cầu, với tốc độ

$$ \Omega\sin\lambda. $$ {#eq:foucault-rate}

Các phương trình của dao động cho thấy điều này một cách chi tiết. Với dao động nhỏ, quả cầu chuyển động trong mặt phẳng nằm ngang, và theo @eq:coriolis-local

$$ \ddot x = -\omega_0^2 x + 2\Omega\sin\lambda\,\dot y, \qquad \ddot y = -\omega_0^2 y - 2\Omega\sin\lambda\,\dot x, $$ {#eq:foucault-equations}

với $\omega_0 = \sqrt{g/L}$, trong đó $L$ là độ dài của sợi dây, như với mọi con lắc (Chương 6). Trong một hệ quy chiếu quay với tốc độ $\Omega\sin\lambda$ cùng mặt phẳng, hai số hạng Coriolis triệt tiêu nhau, và quả cầu dao động như một con lắc thường, dọc theo một đường thẳng đi qua tâm. @exr:foucault-equations chứng minh điều này. @fig:foucault-path vẽ đường đi từ mô phỏng `foucault`, chương trình lấy tích phân @eq:foucault-equations cho con lắc của điện Panthéon.

::: figure fig:foucault-path {fig=m1-13-foucault-path width=1.0 interactive=foucault-pendulum alt="Hai hình. Bên trái: quỹ đạo của quả nặng nhìn từ trên xuống trong 8 chu kì, với chuyển động quay của Trái Đất lớn gấp 200 lần. Quả nặng dao động qua tâm rồi trở lại, và mỗi lần dao động quay một chút theo chiều kim đồng hồ so với lần trước, nên quỹ đạo là một ngôi sao gồm các cánh mảnh có một đầu nhọn ở mỗi đầu, nằm trong một đường tròn bán kính 3 m. Bên phải: góc của mặt phẳng dao động theo thời gian trong 24 giờ. Một đường nét đứt cho cực đi lên đến 361 độ, các chấm cho Paris nằm trên một đường đi lên đến 272 độ, và đường cho xích đạo nằm ở không."}
Dao động của con lắc ở điện Panthéon, dài 67 m ở vĩ độ $48{,}85^\circ$, nhìn từ trên xuống trong hệ quy chiếu mặt đất, từ mô phỏng `foucault`. (a) Đường đi trong 8 chu kì 16,42 s, với sự quay của Trái Đất được làm lớn gấp 200 lần để thấy được chỗ quay. Quả cầu dừng lại ở mỗi đầu của dao động, nên đường đi có một đỉnh nhọn ở đó. Với sự quay thật, mặt phẳng chỉ quay $0{,}05^\circ$ trong mỗi chu kì. (b) Góc của mặt phẳng dao động trong 24 h với sự quay thật. Các điểm của mô phỏng nằm trên đường $11{,}33^\circ$ mỗi giờ, giữa cực ($15{,}04^\circ$ mỗi giờ) và xích đạo (0).
:::

::: example ex:foucault-paris (Con lắc ở Paris)
Tìm tốc độ quay của mặt phẳng dao động của con lắc ở điện Panthéon, ở vĩ độ $\lambda = 48{,}85^\circ$. Nó cần bao lâu để quay hết một vòng? Trong một chu kì 16,42 s, mặt phẳng quay được bao nhiêu, và đầu của một dao động dài 3 m dời đi bao xa?

*Lời giải.* Ở cực, mặt phẳng quay một vòng trong một ngày sao dài 86164 s, với $\qty{15.041}{°/h}$. Theo @eq:foucault-rate, tốc độ ở Paris là

$$ \Omega\sin\lambda = \qty{15.041}{°/h} \times \sin 48.85^\circ = \qty{11.33}{°/h}. $$

Một vòng đầy đủ mất $360/11{,}33 = 31{,}8$ giờ. Trong một chu kì, mặt phẳng quay $0{,}0517^\circ$, và đầu của một dao động dài 3 m dời đi $\qty{2.7}{mm}$ dọc theo cung của nó.

*Kiểm tra.* Một vòng đầy đủ của mặt phẳng ở vĩ độ $\lambda$ mất một ngày sao chia cho $\sin\lambda$: một ngày sao ở hai cực, lâu hơn ở mọi vĩ độ khác, và không bao giờ hết ở xích đạo. Foucault đặt một vòng cát ở hai đầu của dao động. Một chiếc kim dưới quả cầu vạch vào cát ở mỗi lần đi qua, và trong mỗi chu kì vết vạch dời đi khoảng 3 mm.
:::

@fig:foucault-rate-vs-latitude vẽ @eq:foucault-rate cho mọi vĩ độ. Ở Hà Nội, ở $21{,}03^\circ$, mặt phẳng quay $5{,}40^\circ$ mỗi giờ và cần 66,7 giờ để quay một vòng. Ở Thành phố Hồ Chí Minh, ở $10{,}78^\circ$, nó quay $2{,}81^\circ$ mỗi giờ, một vòng trong khoảng 128 giờ. Ở Sydney, ở $33{,}9^\circ$ nam, nó quay ngược chiều kim đồng hồ với $8{,}39^\circ$ mỗi giờ.

::: figure fig:foucault-rate-vs-latitude {fig=m1-13-foucault-rate-vs-latitude width=0.7}
Tốc độ quay của mặt phẳng dao động của một con lắc Foucault, $\Omega\sin\lambda$ tính bằng độ mỗi giờ, theo vĩ độ. Nó bằng $15{,}04^\circ$ mỗi giờ ở hai cực và bằng không ở xích đạo. Tốc độ dương là theo chiều kim đồng hồ khi nhìn từ trên xuống. Các điểm đánh dấu Paris, Hà Nội, Thành phố Hồ Chí Minh và Sydney.
:::

Mô phỏng `foucault` cho bạn đặt vĩ độ, độ dài dây và biên độ dao động, và tắt số hạng Coriolis. @exr:foucault-no-coriolis hỏi khi đó còn lại gì.

::: simulation sim:foucault (Con lắc Foucault) {sim=foucault}
Chương trình lấy tích phân @eq:foucault-equations bằng phương pháp Runge-Kutta bậc 4 và ghi lại đường đi của quả cầu và góc của mặt phẳng dao động. Phép thử của nó là mặt phẳng quay với tốc độ $\Omega\sin\lambda$: $11{,}33^\circ$ mỗi giờ ở Paris, $15{,}04^\circ$ ở cực, 0 ở xích đạo, và chiều ngược lại ở nam bán cầu. Bạn đặt vĩ độ, độ dài của sợi dây, biên độ dao động và một hệ số làm sự quay của Trái Đất lớn hơn.
:::

::: check chk:coriolis-force
1. Một đoàn tàu chạy về phía nam với 40 m/s ở vĩ độ $30^\circ$ bắc. Lực Coriolis đẩy nó về phía nào, và gia tốc lớn bao nhiêu?
2. Một hòn đá được thả từ một cái tháp ở Cực Bắc. Đến bậc nhất theo $\Omega$, nó chạm đất ở đâu?
3. Gió đi quanh một vùng áp thấp trên nước Úc theo chiều nào?
4. Một con lắc Foucault treo ở xích đạo. Vì sao mặt phẳng dao động của nó không quay?
:::
