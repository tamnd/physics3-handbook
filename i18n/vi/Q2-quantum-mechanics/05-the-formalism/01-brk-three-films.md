---
title: Một photon và ba tấm phim
source: content/Q2-quantum-mechanics/05-the-formalism/01-brk-three-films.md
source_hash: "6b0d2dd1"
translator: agent
reviewed_by: ""
---

Ai có kính râm phân cực cũng có thể đặt hai tấm phim bắt chéo nhau, và khi đó người ấy làm việc với chừng $10^{15}$ photon mỗi giây. Bây giờ ta làm lại với từng photon một. Không thể làm một photon đơn lẻ mờ đi một nửa. Từ sự thật nhỏ bé này, các quy tắc của cơ học lượng tử lần lượt hiện ra.

## Làm mờ ánh sáng đến từng photon

Tấm phim có một trục. Ánh sáng có trường dao động dọc theo trục thì đi qua, còn ánh sáng có trường dao động vuông góc với trục thì bị lấy mất. Với hướng ở giữa, @eq:emw-malus cho biết điều gì xảy ra. Khi trường hợp với trục góc $\theta$, tấm phim cho qua phần $\cos^2\theta$ của cường độ. Phim thật còn lấy bớt thêm một chút. Phim trong chương này là phim lí tưởng, trừ khi ta nói khác.

Hãy lấy một bút laser $\qty{1}{mW}$ có bước sóng $\qty{650}{nm}$. Nó phát ra $\qty{3.3e15}{s^{-1}}$ photon. Hãy đặt kính tối trên đường đi của nó, cho đến khi mỗi giây chỉ còn một nghìn photon. Khi đó photon kế tiếp ở cách photon trước $\qty{300}{km}$, nên trong thiết bị không bao giờ có quá một photon. Một máy dò photon đơn báo mỗi photon bằng một tiếng tách. Đây không phải là thí nghiệm tưởng tượng. Sinh viên làm nó trong phòng thực hành [@thorn2004].

Trước hết, các photon đi qua một tấm phim đứng ở $0°$. Tấm này chuẩn bị chúng: phía sau nó, mọi photon có cùng một hướng. Rồi đến tấm phim thứ hai ở góc $\theta$, và sau nó là máy dò. Với $\theta = 45°$, định luật Malus hứa cho qua một nửa ánh sáng. Bạn nghe thấy gì?

Bạn nghe thấy số tiếng tách giảm còn một nửa. Mỗi tiếng vẫn to như trước. Và ánh sáng sau tấm phim vẫn giữ nguyên màu, vậy mỗi photon vẫn có năng lượng $hf$. Chưa ai tìm thấy nửa photon bao giờ. Năm 1986, một nhóm ở Paris cho từng photon đơn lẻ tới một tấm gương chỉ cho qua một nửa ánh sáng. Hai máy dò đặt sau gương kêu cùng lúc hiếm hơn nhiều so với mức mà một ánh sáng chia đôi được phải gây ra [@grangier1986]. Vậy photon đi qua tấm phim nguyên vẹn, hoặc bị chặn lại nguyên vẹn.

Vậy những photon nào đi qua? @fig:brk-clicks cho thấy một danh sách như thế. Nó không có quy luật nào. Thế mà mọi photon này đều được chuẩn bị như nhau. Đặt tấm phim thứ hai ở $0°$, tất cả đều đi qua. Đặt nó ở $90°$, không photon nào qua. Chỉ ở giữa hai góc ấy, ngẫu nhiên mới xen vào. Không ai biết một tính chất nào mà những photon may mắn thì có còn những photon kia thì không. Tập Q5 sẽ hỏi xem có thể có một tính chất như thế đang ẩn giấu hay không.

::: figure fig:brk-clicks {fig=q2-05-clicks width=1}
Bốn mươi photon có cùng hướng, lần lượt được gửi tới một tấm phim. Chấm đặc là photon đi qua, vòng tròn là photon bị chặn. Tấm phim hợp với hướng của photon góc (a) $0°$, (b) $30°$, (c) $45°$, (d) $70°$ và (e) $90°$. Các số ở bên phải là số chấm đặc. Danh sách này được mô phỏng theo quy tắc @eq:brk-pass.
:::

Vậy với một photon, định luật Malus trở thành một phát biểu về xác suất. Xác suất để photon đi qua là
$$ P = \cos^2\theta . $$ {#eq:brk-pass}
Với nhiều photon, ta lại có định luật của sóng.

::: example ex:brk-count (Một số đếm chính xác đến đâu?)
Một nghìn photon có hướng $0°$ gặp một tấm phim ở $30°$. Bạn chờ đợi bao nhiêu tiếng tách?

Xác suất là $\cos^2 30° = 0{,}75$, nên bạn chờ đợi 750. Nhưng mỗi photon tự quyết định, như một đồng xu. Độ tản mạn của một số đếm như thế là $\sqrt{NP(1 - P)} = \sqrt{1000 \times 0{,}75 \times 0{,}25} = 13{,}7$. Vậy những số đếm từ 736 đến 764 là bình thường. Một số đếm duy nhất bằng 748 nói rằng $P$ vào khoảng 0,75, và nó không nói gì hơn thế.

Với chính chiếc bút laser, $N$ vào khoảng $10^{15}$ mỗi giây. Khi đó độ tản mạn chừng $10^7$ photon, tức là chỉ bằng $10^{-8}$ số đếm. Vì thế suốt hơn một trăm năm, không ai nhận ra sự ngẫu nhiên trong định luật Malus.
:::

## Hai biên độ

Bình phương trong $\cos^2\theta$ trông quen thuộc. Theo quy tắc Born, xác suất là bình phương của một [[probability-amplitude|biên độ xác suất]] (@eq:dbw-born). Vậy photon phải có một biên độ cho "nó đi qua" và một biên độ cho "nó bị chặn". Định luật Malus cho ta biết cả hai:
$$ \cos\theta \quad\text{(nó đi qua)} , \qquad \sin\theta \quad\text{(nó bị chặn)} . $$ {#eq:brk-two}
Tổng hai bình phương bằng 1, và phải như thế. Một trong hai điều ấy sẽ xảy ra.

@fig:brk-one-photon (a) vẽ lại điều này. Photon là một mũi tên có độ dài 1. Hình chiếu của nó lên trục của phim là biên độ để đi qua. Hình chiếu lên hướng vuông góc là biên độ để bị chặn. Hình vẽ giống hình của trường trong E1, nhưng ý nghĩa thì mới. Trường bị tách ra, và một phần của nó đi tiếp. Mũi tên của photon thì không phải là một vật bị cắt đôi. Nó là một danh sách các khả năng, mỗi cách xoay tấm phim ứng với một danh sách.

::: figure fig:brk-one-photon {fig=q2-05-one-photon width=1}
Mũi tên của một photon. (a) Mũi tên dài bằng 1, và trục của tấm phim hợp với nó góc $\theta$. Hình chiếu của mũi tên lên trục của phim là biên độ để đi qua, phần còn lại là biên độ để bị chặn. (b) Sau tấm phim, photon có một mũi tên mới. Nó lại dài bằng 1, và chỉ dọc theo trục của phim.
:::

## Tấm phim tạo ra một trạng thái mới

Một photon vừa đi qua tấm phim ở $45°$ thì có hướng nào? Bạn có thể hỏi nó. Hãy đặt thêm một tấm phim nữa ở $45°$ sau tấm thứ nhất. Phép đo trả lời rằng mọi photon đều đi qua. Xoay tấm cuối này đến một góc bất kì khác, các photon đi qua như thể chúng chưa từng có hướng nào khác ngoài $45°$.

Vậy photon không nhớ mũi tên cũ của mình. Nó có một mũi tên mới dọc theo trục của phim, và mũi tên này lại dài bằng 1, @fig:brk-one-photon (b). Tấm phim không tìm ra một hướng đã có sẵn từ trước. Nó đặt một câu hỏi mà photon không có câu trả lời chắc chắn, và bây giờ photon ở trong trạng thái ứng với câu trả lời. Ở phần sau của chương, điều này trở thành quy tắc cho mọi phép đo.

## Tấm phim thứ ba

Bây giờ mọi thứ đã sẵn sàng. Tấm thứ nhất đứng ở $0°$, tấm cuối ở $90°$, còn tấm giữa ở một góc $\theta$ nằm giữa hai góc ấy.

::: derivation der:brk-third (Ba tấm phim)
Sau tấm thứ nhất, photon có hướng $0°$. Nó đi qua tấm giữa với xác suất $\cos^2\theta$. Nếu đi qua, nó có hướng $\theta$.

Trục của tấm cuối cách hướng này một góc $90° - \theta$. Vậy photon đi qua tấm cuối với xác suất $\cos^2(90° - \theta) = \sin^2\theta$.

Cả hai điều phải cùng xảy ra, nên ta nhân hai xác suất. Với $2\sin\theta\cos\theta = \sin 2\theta$, tích là
$$ \cos^2\theta\,\sin^2\theta = \tfrac14\,(2\sin\theta\cos\theta)^2 = \tfrac14\sin^2 2\theta . $$
:::

Một photon đã ra khỏi tấm thứ nhất đi qua hai tấm kia với xác suất
$$ P = \tfrac14\sin^2 2\theta . $$ {#eq:brk-third}
@fig:brk-third vẽ xác suất này. Ở $45°$, nó bằng $\frac14$. Ở $20°$, nó bằng 0,10, vậy ánh sáng qua được ít hơn. Ở $0°$, không có gì qua được. Khi đó tấm giữa lặp lại tấm thứ nhất, và các photon giữ đúng cái hướng mà tấm cuối chặn lại. Trong ánh sáng từ cửa sổ, tấm thứ nhất cho qua một nửa. Vậy vùng sáng trong ô vuông ở @fig:brk-opening (b) có một phần tám ánh sáng của cửa sổ.

::: figure fig:brk-third {fig=q2-05-third width=1 interactive=brk-films}
Ba tấm phim. (a) Hai bước khi $\theta = 30°$: từ hướng $0°$ tới tấm giữa, rồi từ đó tới tấm cuối. Các phần đứt nét bị giữ lại ở các tấm phim. (b) Xác suất đi qua tấm giữa và tấm cuối, theo góc của tấm giữa.
:::

Bây giờ bạn thấy câu "tấm phim chỉ lấy bớt ánh sáng" sai ở đâu. Nó đúng với số photon. Nhưng tấm phim còn thay đổi những photon mà nó cho qua. Ta quen với những cái sàng. Cái sàng phân loại các vật theo một tính chất mà chúng đã có sẵn. Giả sử các tấm phim là những cái sàng. Khi đó, một photon lọt qua cả ba tấm cũng sẽ lọt qua tấm đầu và tấm cuối khi không có tấm giữa. Vậy tấm thứ ba chỉ có thể làm cho tối hơn. Nhưng mắt bạn thấy rõ là sáng hơn. Tấm phim không phải là cái sàng.

Một tấm ở giữa cứu được một phần tư ánh sáng. Nhiều tấm hơn với những bước nhỏ hơn cứu được nhiều hơn, @fig:brk-row.

::: figure fig:brk-row {fig=q2-05-row width=1}
Phần ánh sáng sau tấm thứ nhất đi qua được một dãy phim dẫn tới $90°$. Dãy có $N$ bước bằng nhau. Với một bước, hai tấm phim bắt chéo nhau; hai bước là trường hợp của @fig:brk-opening; chín bước là dãy phim trong @ex:brk-row.
:::

::: example ex:brk-row (Một dãy phim)
Hãy đặt tám tấm phim vào giữa hai tấm bắt chéo, sao cho tấm nào cũng xoay thêm $10°$ so với tấm trước. Photon ra khỏi tấm thứ nhất còn phải qua chín tấm nữa. Mỗi tấm cho nó qua với xác suất $\cos^2 10° = 0{,}9698$. Cả chín tấm cho
$$ (\cos^2 10°)^9 = 0.9698^9 = 0.759 . $$
Ba phần tư số photon đi qua, và trên đường đi chúng đã quay $90°$. Với các bước $1°$ thì có 90 tấm, và kết quả là $(\cos^2 1°)^{90} = 0{,}973$. Bằng cách này, bạn có thể dẫn một trạng thái đến bất cứ đâu, qua nhiều câu hỏi nhỏ. Phim thật sẽ làm hỏng trò chơi, vì tấm nào cũng lấy bớt thêm ánh sáng (@exr:brk-real-films).
:::

::: check chk:brk-three-films
1. Một photon đi qua tấm phim ở $0°$ rồi gặp tấm phim ở $60°$. Hãy tìm biên độ và xác suất để nó đi qua. Sau tấm phim, nó có hướng nào?
2. Tấm giữa trong ba tấm đứng ở giữa $0°$ và $90°$, và bạn cho nó quay trọn một vòng. Ánh sáng hiện ra rồi mất đi bao nhiêu lần?
3. Một người bạn nói: "Tấm giữa quay các photon để chúng vừa với tấm cuối." Lời giải thích này quên mất những photon nào?
:::
