---
title: Đồng hồ trong tên lửa và trên tháp
source: content/R1-special-relativity/12-towards-gravity/03-eqv-clocks.md
source_hash: "9e94aae0"
translator: agent
reviewed_by: ""
---

Hãy đặt hai đồng hồ giống nhau trong một tên lửa có gia tốc riêng $g$, một chiếc trên sàn và một chiếc ở độ cao $h$ phía trên. Mỗi đồng hồ giữ đúng thời gian của chính nó. Thế nhưng hai đồng hồ không khớp nhau. Mục này tìm xem chúng lệch nhau bao nhiêu, trước hết trong tên lửa bằng thuyết tương đối hẹp, rồi trên một tòa tháp bằng nguyên lí tương đương. Mục này kết thúc với tòa tháp mà Pound và Rebka đã dùng để đo hiệu ứng năm 1960.

## Tín hiệu đi lên và đi xuống trong tên lửa {#sec:eqv-rocket-signals}

Cho đồng hồ trên sàn phát một chớp sáng ở mỗi tiếng tích tắc, và cho đồng hồ ở trên đếm các chớp sáng. Tên lửa ở xa mọi khối lượng. Hãy coi tên lửa là một hộp cứng có chiều cao $h$, và chỉ giữ bậc nhất của số nhỏ $gh/c^2$.

::: derivation der:eqv-rocket-shift (Độ dịch tần số đi lên và đi xuống trong tên lửa)
Lấy hệ quy chiếu quán tính $S$ mà tên lửa đứng yên trong đó ở thời điểm một đỉnh sóng ánh sáng rời sàn. Trong $S$, đỉnh sóng có tần số $f_0$ của đồng hồ trên sàn. Ở bậc nhất, nó tới đỉnh tên lửa sau thời gian $h/c$. Trong thời gian đó, đỉnh tên lửa dịch đi $\tfrac{1}{2}g(h/c)^2$. Độ dịch này chỉ làm thay đổi thời gian ở bậc hai.

Trong thời gian $h/c$, tên lửa đạt thêm tốc độ $v = gh/c$ trong $S$. Vậy đỉnh tên lửa nhận đỉnh sóng trong khi nó đang rời xa nơi đỉnh sóng được phát. Với một máy thu rời xa với tốc độ $v$, @eq:dop-series với $\beta = -v/c$ cho thừa số $1 - v/c$ ở bậc nhất. Đồng hồ ở trên đo được

$$
f_\text{top} = f_0 \left( 1 - \frac{v}{c} \right) = f_0 \left( 1 - \frac{gh}{c^2} \right) .
$$

Đỉnh sóng tiếp theo rời sàn muộn hơn một chút. Lấy hệ quy chiếu quán tính mà tên lửa đứng yên trong đó ở thời điểm ấy. Tên lửa có cùng gia tốc riêng, nên các bước như trên cho cùng thừa số. Mọi đỉnh sóng tới đỉnh tên lửa với tần số $f_0(1 - gh/c^2)$.

Với một đỉnh sóng phát xuống từ đỉnh tên lửa với tần số $f_0$, sàn chuyển động về phía nơi đỉnh sóng được phát. Khi đỉnh sóng tới, tốc độ của sàn là $gh/c$. Thừa số là $1 + v/c$, và

$$
f_\text{floor} = f_0 \left( 1 + \frac{gh}{c^2} \right) .
$$ {#eq:eqv-rocket-shift}
:::

Ánh sáng phát lên trong tên lửa tới nơi với tần số thấp hơn, còn ánh sáng phát xuống tới nơi với tần số cao hơn. Độ dịch không đến từ một chuyển động của đồng hồ ở trên trong tên lửa. Trong hệ quy chiếu của tên lửa, cả hai đồng hồ đều đứng yên, và khoảng cách giữa chúng không đổi. Độ dịch đến từ gia tốc của tên lửa trong lúc ánh sáng đang bay.

## Các đồng hồ không khớp nhau

Cho đồng hồ trên sàn phát một chớp sáng sau mỗi giây theo thời gian của chính nó. Theo @eq:eqv-rocket-shift, đồng hồ ở trên đếm được $1 + gh/c^2$ giây của nó giữa hai chớp sáng. Không có gì thay đổi từ chớp sáng này sang chớp sáng sau, nên các chớp sáng không dồn lại trên đường đi. Thời gian bay của mỗi chớp sáng là như nhau. Vậy khi đồng hồ trên sàn đã phát \num{1000000} chớp sáng, đồng hồ ở trên đã đếm được $1\,000\,000\,(1 + gh/c^2)$ giây giữa lần tới đầu tiên và lần tới cuối cùng.

Hai đồng hồ cũng có thể so sánh bằng các chớp sáng phát xuống. Khi đó đồng hồ trên sàn đếm được $1 - gh/c^2$ giây của nó giữa hai chớp sáng từ trên xuống, và đi tới cùng kết luận. Đồng hồ ở trên chạy nhanh. Trong một thời gian $\tau_0$ của đồng hồ trên sàn, đồng hồ ở trên đếm được

$$
\tau_h = \tau_0 \left( 1 + \frac{gh}{c^2} \right) .
$$ {#eq:eqv-clock-rate}

Cả hai đồng hồ đều đồng ý về kết quả này. Điều đó khác với sự giãn thời gian của hai đồng hồ chuyển động đều, khi mỗi đồng hồ thấy đồng hồ kia chạy chậm (@sec:tdl-time-dilation). Hai đầu của tên lửa không ngang hàng nhau: đỉnh ở phía trước theo hướng của gia tốc, còn sàn ở phía sau. @fig:eqv-rocket-clocks vẽ các đường vũ trụ của hai đầu và các chớp sáng giữa chúng.

::: figure fig:eqv-rocket-clocks {fig=r1-12-rocket-clocks width=1}
Các đường vũ trụ của sàn và đỉnh của một tên lửa giữ nguyên chiều dài, trong một hệ quy chiếu quán tính, với $x$ và $ct$ tính theo đơn vị $c^2/g$ của sàn. Tên lửa bắt đầu từ trạng thái nghỉ ở thời điểm không. Chiều cao được vẽ bằng nửa $c^2/g$, lớn hơn rất xa so với mọi tên lửa thật, để hiệu ứng hiện rõ. Các chấm trên mỗi đường vũ trụ đánh dấu những thời gian bằng nhau theo đồng hồ của chính nó. Đồng hồ trên sàn phát một chớp sáng (nét đứt) ở mỗi dấu của nó. Các chớp sáng tới đỉnh cách nhau những khoảng, theo đồng hồ ở đỉnh, dài hơn một dấu của đồng hồ trên sàn.
:::

Hình vẽ một tên lửa có chiều cao không đổi theo các thước của tên lửa. Một tên lửa như thế không thể có cùng gia tốc riêng ở cả hai đầu. Mỗi điểm ở khoảng cách $X$ tính từ sự kiện của @sec:eqv-acceleration có gia tốc riêng $c^2/X$, nên đỉnh có gia tốc nhỏ hơn sàn. Nhịp của mỗi đồng hồ tỉ lệ với $X$. Gọi $g$ là gia tốc riêng của sàn. Khi đó đỉnh chạy nhanh theo thừa số $1 + gh/c^2$, không có số hạng bậc cao hơn. @exr:eqv-long-rocket chỉ ra điều đó.

## Hấp dẫn và đồng hồ

Bây giờ hãy đặt hai đồng hồ trên Trái Đất, một chiếc trên sàn và một chiếc ở độ cao $h$ phía trên. Hấp dẫn bằng $g$, và $h$ đủ nhỏ để $g$ như nhau ở cả hai đồng hồ. Theo nguyên lí tương đương của @sec:eqv-principle, căn phòng là một tên lửa có gia tốc riêng $g$. Vậy ánh sáng leo lên độ cao $h$ tới nơi với tần số bị giảm đi một phần

$$
\frac{\Delta f}{f} = -\frac{gh}{c^2} ,
$$ {#eq:eqv-shift}

còn ánh sáng rơi xuống độ cao $h$ tới nơi với tần số cao hơn. Sự thay đổi tần số của ánh sáng leo lên trong một trường hấp dẫn là **dịch chuyển đỏ do hấp dẫn**. Cùng phương trình ấy cho @eq:eqv-clock-rate đối với các đồng hồ. Một đồng hồ ở thấp hơn trong trường hấp dẫn chạy chậm so với một đồng hồ ở cao hơn, chậm đi $gh/c^2$. Đây là **sự giãn thời gian do hấp dẫn**. Khác với sự giãn thời gian của Chương 3, nó không phụ thuộc vào một tốc độ nào, và cả hai đồng hồ đều đồng ý về nó.

Cụm từ "chạy chậm" cần được hiểu cẩn thận. Mỗi đồng hồ giữ đúng thời gian của chính nó, và một nguyên tử ở sàn dao động giống hệt một nguyên tử ở đỉnh. Chỉ phép so sánh giữa các đồng hồ ở những độ cao khác nhau mới cho thấy sự khác biệt. Trên Trái Đất, nó bằng $gh/c^2 = 1{,}09 \times 10^{-16}$ cho mỗi mét độ cao. Năm 2010, Chou và các cộng sự nâng một trong hai đồng hồ ion nhôm lên \qty{33}{cm}. Đồng hồ được nâng chạy nhanh hơn $(4{,}1 \pm 1{,}6) \times 10^{-17}$, trong khi dự đoán là $3{,}6 \times 10^{-17}$ [@chou2010].

Độ dịch của ánh sáng cũng suy ra được từ năng lượng. Hãy thả một vật khối lượng $m$ từ độ cao $h$. Ở sàn, nó có năng lượng $mc^2 + mgh$. Hãy biến toàn bộ năng lượng ấy thành ánh sáng, theo @sec:emc-energy, và phát ánh sáng lên trên. Nếu ánh sáng tới đỉnh với toàn bộ năng lượng của nó, nó có thể tạo ra ở đó một vật khối lượng $m(1 + gh/c^2)$. Mỗi vòng sẽ thu thêm năng lượng $mgh$ từ hư không. Vậy ánh sáng phải mất một phần $gh/c^2$ năng lượng của nó trên đường đi lên. Năng lượng của một photon bằng hằng số Planck nhân với tần số của nó. Vì thế tần số của nó giảm đi cùng một phần như vậy, đúng như @eq:eqv-shift nói. Ánh sáng hành xử như thể nó có khối lượng $E/c^2$ và leo lên chống lại trọng lượng của nó.

## Tòa tháp của Pound và Rebka

Năm 1960, Robert Pound và Glen Rebka phát tia gamma lên và xuống một tòa tháp cao \qty{22.5}{m} ở Harvard (@fig:eqv-tower) [@pound1960]. Độ dịch mà họ tìm là $gh/c^2 = 2{,}5 \times 10^{-15}$. Thời ấy chưa có nguồn sáng nào có tần số sắc nét đến vậy. Họ dùng tia gamma \qty{14.4}{keV} từ hạt nhân sắt 57. Trong một tinh thể, một phần các tia này được phát ra và hấp thụ mà không bị giật lùi. Đó là hiệu ứng mà Rudolf Mössbauer tìm ra năm 1958. Vạch của các tia này có bề rộng chỉ bằng $3{,}2 \times 10^{-13}$ lần tần số của chúng.

::: figure fig:eqv-tower {fig=r1-12-tower width=1 interactive=eqv-tower}
Thí nghiệm của Pound và Rebka, không vẽ theo tỉ lệ. (a) Tòa tháp, cao \qty{22.5}{m}. Một nguồn tia gamma \qty{14.4}{keV} ở chân tháp đặt trên màng của một loa, màng loa đưa nó lên xuống chậm rãi. Một chất hấp thụ bằng sắt 57 ở đỉnh tháp cho ít tia đi qua hơn khi tần số của chúng khớp với tần số của nó. Một máy đếm phía trên chất hấp thụ đếm các tia đi qua. (b) Tỉ lệ các tia đi qua, theo tốc độ của nguồn, gần đáy của vạch hấp thụ. Nếu không có hấp dẫn, chỗ trũng sẽ nằm ở tốc độ không. Hấp dẫn làm giảm tần số của các tia leo lên, và chỗ trũng dời tới tốc độ $gh/c$ hướng về chất hấp thụ. Với tòa tháp này, tốc độ ấy là \qty{0.74}{\micro m/s}. Độ dời trong (b) được vẽ lớn hơn thực tế rất nhiều: chỗ trũng thật chỉ dời khoảng $1/130$ bề rộng của vạch.
:::

Một chất hấp thụ bằng cùng loại sắt ở đầu kia của tòa tháp chỉ hấp thụ mạnh các tia khi tần số của chúng khớp với vạch của nó. Độ dịch do hấp dẫn làm tần số dời đi khoảng $1/130$ bề rộng của vạch. Để đo nó, Pound và Rebka cho nguồn chuyển động nhờ màng của một loa. Theo @eq:dop-series, một tốc độ $v$ hướng về chất hấp thụ làm tần số tăng thêm một phần $v/c$. Tốc độ bù trừ được độ dịch do hấp dẫn là tốc độ mà ở đó chất hấp thụ nhận nhiều tia nhất (@fig:eqv-tower). Họ cũng đặt nguồn ở đỉnh và chất hấp thụ ở chân tháp, rồi lấy hiệu của hai lần đo. Hiệu ấy bằng hai lần độ dịch.

::: example ex:eqv-tower (Độ dịch qua 22,5 m của tòa tháp)
*Bài toán.* Tia gamma \qty{14.4}{keV} leo lên \qty{22.5}{m} của tòa tháp. (a) Tìm độ dịch tỉ đối của tần số. (b) Năng lượng của mỗi tia thay đổi bao nhiêu? (c) Nguồn phải chuyển động với tốc độ nào, theo chiều nào, để bù trừ độ dịch? (d) Hai lần đo lên và xuống cho hiệu bằng bao nhiêu?

*Lời giải.* (a) Theo @eq:eqv-shift,

$$
\frac{\Delta f}{f} = -\frac{gh}{c^2} = -\frac{9.81 \times 22.5}{8.988 \times 10^{16}} = -2.46 \times 10^{-15} .
$$

(b) Năng lượng thay đổi cùng một phần như vậy, tức $14{,}4 \times 10^3 \times 2{,}46 \times 10^{-15} = \qty{3.5e-11}{eV}$, mất đi trên đường leo lên.

(c) Nguồn phải làm tần số tăng thêm một phần $2{,}46 \times 10^{-15}$. Theo @eq:dop-series, nó phải chuyển động về phía chất hấp thụ, tức là đi lên, với tốc độ $v = 2{,}46 \times 10^{-15} \times 2{,}998 \times 10^8 = \qty{7.4e-7}{m/s}$, hay \qty{0.74}{\micro m/s}.

(d) Các tia rơi xuống tăng thêm $2{,}46 \times 10^{-15}$, còn các tia leo lên mất đi đúng chừng ấy. Hiệu của hai lần đo là $4{,}9 \times 10^{-15}$.

*Kiểm tra.* Tốc độ ở (c) là $gh/c = 9{,}81 \times 22{,}5/(2{,}998 \times 10^8) = \qty{7.4e-7}{m/s}$. Đó là tốc độ mà một vật đạt được khi rơi tự do trong thời gian $h/c = \qty{75}{ns}$, thời gian các tia cần để leo lên tòa tháp. Ánh sáng leo lên trong lúc hệ quy chiếu rơi tự do của @sec:eqv-principle đạt được tốc độ ấy so với tòa tháp.
:::

Kết quả khớp với $2gh/c^2$ trong khoảng 10 phần trăm. Năm 1964, Pound và Snider lặp lại thí nghiệm và nâng độ khớp lên khoảng 1 phần trăm [@pound1964]. Ánh sáng quả thật mất tần số khi leo lên, đúng bằng lượng mà một tên lửa có gia tốc riêng $g$ dự đoán.

::: check chk:eqv-clocks
1. Trong một tên lửa có gia tốc riêng $g$, một laser ở đỉnh phát ánh sáng \qty{4.74e14}{Hz} xuống sàn, ở phía dưới \qty{30}{m}. Sàn nhận được tần số bao nhiêu?
2. Đầu của bạn cao hơn bàn chân khoảng \qty{1.7}{m}. Trong 80 năm, một đồng hồ ở đầu bạn chạy nhanh hơn một đồng hồ ở chân bạn bao nhiêu?
3. Một đồng hồ ở sàn của một căn phòng được mang lên đỉnh một tòa nhà cao \qty{300}{m} trong 10 ngày, rồi mang về. Nó chạy nhanh hơn một đồng hồ ở lại bao nhiêu?
4. Trong thí nghiệm của Pound và Rebka, khi các tia leo lên, vì sao nguồn chuyển động về phía chất hấp thụ chứ không phải ra xa nó?
:::
