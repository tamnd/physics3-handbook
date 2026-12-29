---
title: Gia tốc riêng không đổi và đường hypebol
source: content/R1-special-relativity/12-towards-gravity/01-eqv-acceleration.md
source_hash: "1243d785"
translator: agent
reviewed_by: ""
---

Gia tốc kế trên một tên lửa chỉ gia tốc riêng của tên lửa (M1, @sec:accelerometer). Phi hành đoàn cảm nhận nó như trọng lượng. Chương 4 đã theo dõi một tên lửa có gia tốc kế luôn chỉ $g$, và tìm đường đi của nó bằng độ nhanh (@sec:lrt-rapidity). Mục này tìm xem số chỉ của gia tốc kế liên hệ thế nào với gia tốc trong một hệ quy chiếu quán tính, theo phương chuyển động và theo phương vuông góc với nó. Sau đó mục này vẽ đường đi của tên lửa, và tìm một đường ở phía sau tên lửa mà không tín hiệu nào từ bên kia vượt qua được để tới tên lửa.

## Gia tốc kế chỉ gì ở tốc độ cao

Cho một vật chuyển động với tốc độ $v$ dọc theo $x$ trong hệ quy chiếu quán tính $S$, với gia tốc $a = dv/dt$. Gia tốc riêng $a_0$ của nó là gia tốc của nó trong hệ quy chiếu quán tính $S'$ mà vật đứng yên ở thời điểm đó. Ở xa mọi khối lượng thì không có hấp dẫn, và gia tốc kế chỉ $a_0$. Ở tốc độ thấp, $a_0$ và $a$ như nhau. Ở tốc độ cao chúng khác nhau, và độ chênh lệch theo phương chuyển động khác với theo phương vuông góc.

::: derivation der:eqv-proper-acceleration (Gia tốc riêng theo phương chuyển động và theo phương vuông góc)
Cho $S'$ chuyển động với tốc độ $v$ dọc theo $x$, sao cho vật đứng yên trong $S'$ ở thời điểm $t$. Sau một khoảng thời gian ngắn $dt'$ theo các đồng hồ của $S'$, vật có vận tốc nhỏ $du'_x$ dọc theo $x$ và $du'_y$ dọc theo $y$ trong $S'$. Gia tốc riêng của nó có các thành phần $du'_x/dt'$ và $du'_y/dt'$.

Hãy tìm vận tốc trong $S$ bằng @eq:lrt-add-across, với $u'_x = du'_x$ và $u'_y = du'_y$. Dọc theo $x$, ta giữ bậc nhất của đại lượng nhỏ $du'_x$:

$$
u_x = \frac{v + du'_x}{1 + v\,du'_x/c^2} = v + \left( 1 - \frac{v^2}{c^2} \right) du'_x = v + \frac{du'_x}{\gamma^2} .
$$

Vậy tốc độ dọc theo $x$ tăng thêm $du_x = du'_x/\gamma^2$. Theo phương vuông góc, mẫu số của @eq:lrt-add-across bằng $\gamma$ ở bậc nhất, và $du_y = du'_y/\gamma$.

Vật đứng yên trong $S'$, nên $dt'$ là thời gian trên đồng hồ của chính nó. Trong $S$, cùng khoảng ấy kéo dài $dt = \gamma\,dt'$ (@eq:tdl-dilation). Chia mỗi độ biến thiên vận tốc cho $dt$:

$$
\frac{du_x}{dt} = \frac{1}{\gamma^3}\,\frac{du'_x}{dt'} , \qquad \frac{du_y}{dt} = \frac{1}{\gamma^2}\,\frac{du'_y}{dt'} .
$$

Do đó gia tốc riêng là

$$
a_{0\parallel} = \gamma^3 a_\parallel , \qquad a_{0\perp} = \gamma^2 a_\perp ,
$$ {#eq:eqv-proper-acceleration}

với $a_\parallel$ và $a_\perp$ là các thành phần của gia tốc trong $S$ dọc theo vận tốc và vuông góc với vận tốc.
:::

Một vật gần tốc độ ánh sáng tăng tốc chậm trong $S$ dù bị đẩy mạnh đến đâu, vì tốc độ của nó phải luôn nhỏ hơn $c$. Hệ số $\gamma^3$ cho biết nó chậm đến mức nào. Trong hệ của chính nó, vật tăng tốc đúng như gia tốc kế của nó chỉ.

Các muon trong vòng lưu trữ của @sec:tdl-storage-ring chuyển động trên một đường tròn, nên gia tốc của chúng hoàn toàn vuông góc với chuyển động. Trong phòng thí nghiệm, gia tốc ấy bằng $v^2/r = \qty{1.3e16}{m/s^2}$. Với $\gamma = 29{,}3$, @eq:eqv-proper-acceleration cho gia tốc riêng $29{,}3^2 \times 1{,}3 \times 10^{16} = \qty{1.1e19}{m/s^2}$, vào khoảng $10^{18}\,g$. Đó là hệ số mà @sec:tdl-storage-ring đã hứa, và các muon vẫn đếm thời gian đúng ở gia tốc ấy.

## Đường hypebol

Bây giờ cho gia tốc riêng hướng theo chuyển động và luôn bằng $g$, như tên lửa của Chương 4. Tốc độ biến thiên của $\gamma v$ là $d(\gamma v)/dt = (d(\gamma v)/dv)\,a$. Đạo hàm của $\gamma v = v/\sqrt{1 - v^2/c^2}$ là $\gamma^3$, nên @eq:eqv-proper-acceleration cho

$$
\frac{d(\gamma v)}{dt} = \gamma^3 a = g .
$$

Bắt đầu từ trạng thái đứng yên lúc $t = 0$, ta có $\gamma v = gt$. Động lượng $\gamma m v$ của tên lửa tăng đều với tốc độ $mg$, như dưới tác dụng của lực không đổi ở @eq:emc-constant-force. Giải theo $v$:

$$
v = \frac{gt}{\sqrt{1 + g^2t^2/c^2}} .
$$ {#eq:eqv-speed}

Ở thời gian nhỏ, $v = gt$, đúng như theo Newton. Ở thời gian lớn, $v$ tiến gần tới $c$ mà không bao giờ đạt tới. Lấy tích phân $v$ kể từ lúc đứng yên tại $x = 0$. Đạo hàm của $\sqrt{1 + g^2t^2/c^2}$ là $(g^2t/c^2)/\sqrt{1 + g^2t^2/c^2}$, nên

$$
x = \frac{c^2}{g}\left( \sqrt{1 + \frac{g^2t^2}{c^2}} - 1 \right) .
$$

Cộng $c^2/g$ vào hai vế rồi bình phương. Với $X = x + c^2/g$ là khoảng cách tính từ một điểm nằm sau điểm xuất phát một đoạn $c^2/g$,

$$
X^2 - c^2t^2 = \left( \frac{c^2}{g} \right)^2 .
$$ {#eq:eqv-hyperbola}

Đường vũ trụ là một đường hypebol trong mặt phẳng của $X$ và $ct$, chính là đường mà Chương 4 tìm được bằng độ nhanh (@eq:lrt-rocket). Nó là một trong các đường hypebol của @fig:std-hyperbolas, vẽ quanh sự kiện $X = 0$, $t = 0$. Đó là đường cong đi qua các vạch ở khoảng cách $c^2/g$ trên trục không gian của mọi hệ có gốc tại sự kiện ấy. Một tên lửa có $g = \qty{9.81}{m/s^2}$ thì có $c/g = 0{,}9684$ năm và $c^2/g = 0{,}9684$ năm ánh sáng.

::: example ex:eqv-09c (Thời gian để đạt tới 0,9c)
*Bài toán.* Một tên lửa xuất phát từ trạng thái đứng yên và giữ gia tốc riêng $g = \qty{9.81}{m/s^2}$. (a) Theo đồng hồ của Trái Đất, nó cần bao lâu để đạt tới $0{,}9c$? (b) Lúc đó nó cách Trái Đất bao xa? (c) Theo đồng hồ của phi hành đoàn, nó cần bao lâu?

*Lời giải.* (a) Ở $0{,}9c$, ta có $\gamma = 1/\sqrt{1 - 0{,}81} = 2{,}2942$ và $\gamma\beta = 2{,}0647$. Từ $\gamma v = gt$ suy ra $t = (c/g)\gamma\beta = 0{,}9684 \times 2{,}0647 = 1{,}999$ năm.

(b) Căn bậc hai trong công thức của $x$ là $\sqrt{1 + (gt/c)^2} = \sqrt{1 + \gamma^2\beta^2} = \gamma$. Vậy $x = (c^2/g)(\gamma - 1) = 0{,}9684 \times 1{,}2942 = 1{,}253$ năm ánh sáng.

(c) Theo @der:lrt-rocket, tốc độ sau thời gian $\tau$ của phi hành đoàn là $c\tanh(g\tau/c)$. Vậy $g\tau/c = \operatorname{artanh} 0{,}9 = \tfrac{1}{2}\ln 19 = 1{,}4722$, và $\tau = 0{,}9684 \times 1{,}4722 = 1{,}426$ năm.

*Kiểm tra.* Theo quy tắc $v = gt$ của Newton, tên lửa sẽ đạt tới $0{,}9c$ sau $0{,}9 \times 0{,}9684 = 0{,}872$ năm. Theo đồng hồ của Trái Đất, tên lửa tương đối tính cần thời gian dài hơn gấp đôi. Phi hành đoàn của nó già thêm 1,43 năm, ít hơn 2,00 năm của Trái Đất.
:::

Cùng quy tắc ấy đưa một phi hành đoàn đi rất xa. Cho một tên lửa giữ $g$ trong nửa đầu của một chuyến đi dài \num{26000} năm ánh sáng tới tâm thiên hà, rồi giảm tốc với $g$ trong nửa sau. Mỗi nửa dài \num{13000} năm ánh sáng, nên $\gamma - 1 = 13\,000/0{,}9684$ và $\gamma = 13\,425$ ở điểm giữa. Theo @der:lrt-rocket, với mỗi nửa ta có $g\tau/c = \operatorname{arcosh}\gamma = \ln(2\gamma) = 10{,}198$. Phi hành đoàn già thêm $2 \times 0{,}9684 \times 10{,}198 = 19{,}8$ năm. Trên Trái Đất, mỗi nửa kéo dài $(c/g)\gamma\beta = 13\,001$ năm, nên ở đó chuyến đi mất \num{26002} năm.

## Chân trời

@fig:eqv-hyperbola vẽ đường vũ trụ của tên lửa. Ở thời gian lớn, nó tiến gần tới đường $X = ct$, đường đi của một chớp sáng xuất phát tại sự kiện $X = 0$, $t = 0$. Tên lửa không bao giờ chạm tới đường ấy, nhưng nó luôn đi trước mọi chớp sáng xuất phát trên đường ấy hoặc phía sau nó. Một chớp sáng như thế luôn tiến gần thêm tới tên lửa, vì tên lửa chậm hơn ánh sáng, nhưng không bao giờ bắt kịp nó. Vậy không sự kiện nào trên đường $X = ct$ hoặc ở bên trái nó gửi được tín hiệu tới tên lửa. Đường ấy là chân trời của tên lửa.

::: figure fig:eqv-hyperbola {fig=r1-12-hyperbola width=1 interactive=eqv-rocket}
Đường vũ trụ của một tên lửa có gia tốc riêng không đổi $g$, trong hệ quy chiếu của Trái Đất, với $x$ và $ct$ tính bằng năm ánh sáng. Tên lửa xuất phát từ trạng thái đứng yên tại Trái Đất, ở thời điểm không. Đường vũ trụ của nó (màu nhấn) là một đường hypebol tiến gần tới đường nét đứt $x = ct - c^2/g$, chân trời của nó. Đường vũ trụ của Trái Đất là trục thẳng đứng. Một chớp sáng gửi từ Trái Đất lúc $0{,}5$ năm tới được tên lửa. Một chớp sáng gửi lúc $c/g = 0{,}968$ năm chạy dọc theo chân trời và không bao giờ tới được tên lửa. Các chấm trên đường vũ trụ của tên lửa đánh dấu mỗi nửa năm theo đồng hồ của chính nó.
:::

Chân trời cắt đường vũ trụ của Trái Đất tại $x = 0$, $ct = c^2/g$, tức là lúc $c/g = 0{,}968$ năm sau khi xuất phát. Một thông điệp gửi từ Trái Đất trước thời điểm ấy tới được tên lửa, mỗi lúc một muộn hơn. Một thông điệp gửi sau thời điểm ấy thì không bao giờ tới, dù lúc đó tên lửa chỉ cách xa 0,40 năm ánh sáng và chuyển động với tốc độ $0{,}71c$. Tên lửa vẫn nhìn thấy Trái Đất, nhờ ánh sáng mà Trái Đất phát ra trước thời điểm ấy. Nó thấy đồng hồ của Trái Đất chậm dần rồi đứng lại ở 0,968 năm.

Chân trời cũng có một vị trí trong hệ của tên lửa. Ở mỗi thời điểm $\tau$ trên đồng hồ của nó, đường gồm các sự kiện mà tên lửa coi là đồng thời với thời điểm ấy đi qua sự kiện $X = 0$, $t = 0$. Lúc đó, trong hệ của chính nó, tên lửa cách sự kiện ấy một khoảng $c^2/g$. Vậy theo thước của tên lửa, chân trời luôn ở sau một tên lửa có gia tốc $g$ một khoảng 0,97 năm ánh sáng. @exr:eqv-simultaneity chứng minh điều này, và @sec:eqv-clocks dùng chính sự kiện ấy để xác định nhịp của các đồng hồ ở hai đầu một tên lửa.

::: check chk:eqv-acceleration
1. Một proton chuyển động với tốc độ $0{,}6c$ và tăng tốc theo phương chuyển động với gia tốc \qty{1.0e15}{m/s^2} trong phòng thí nghiệm. Gia tốc riêng của nó bằng bao nhiêu?
2. Một electron chuyển động trên một đường tròn với tốc độ $0{,}8c$, có gia tốc \qty{1.0e17}{m/s^2} hướng vào tâm trong phòng thí nghiệm. Một gia tốc kế chuyển động cùng nó chỉ bao nhiêu?
3. Trong @ex:eqv-09c, hãy tìm tốc độ của tên lửa sau một năm theo đồng hồ của Trái Đất.
4. Một tên lửa giữ gia tốc riêng $10g$. Bao lâu sau khi xuất phát thì Trái Đất mất cơ hội gửi thông điệp cho nó?
:::
