---
title: "Năng lượng Gibbs và entanpi"
source: content/T1-thermal-physics/10-free-energies/03-fre-gibbs.md
source_hash: "95f63f81"
translator: agent
reviewed_by: ""
---

Đặt một viên nước đá lên đĩa trong bếp. Nó tan, chẳng cần ai giúp. Thế nhưng xét về năng lượng thì nó đang đi lên dốc: mỗi gam phải nhận \qty{333}{J} mới thành nước. Cho chiếc đĩa vào ngăn đá, nước lại đi xuống dốc và đông lại, cũng tự nó. Vẫn chất ấy, vẫn hai mức năng lượng ấy. Chỉ có nhiệt độ là khác. Một viên bi cứ hôm nào trời ấm lại lăn ngược lên dốc thì ta sẽ rất lạ. Sao nước đá làm thế được?

## Công ở ngoài trời

Viên nước đá nằm ngay giữa không khí. Phần lớn những gì xảy ra trong bếp, trong viên pin hay trong chiếc lá cũng vậy. Nhiệt độ của chúng là nhiệt độ của phòng, áp suất của chúng là áp suất của không khí. Khi thể tích của một hệ như thế tăng thêm $\Delta V$, nó phải đẩy không khí ra, và công $p\,\Delta V$ đi vào việc đó. Chỉ phần còn lại là có ích:
$$ W_\mathrm{use} = W_\mathrm{out} - p\,\Delta V \le -\Delta F - p\,\Delta V = -\Delta\left(F + pV\right) . $$
Ở bước cuối, áp suất không đổi nên đưa được vào trong dấu biến thiên. Ta đã gặp cách làm này ở @sec:cal-cp-cv, khi nó biến $U$ thành entanpi $H = U + pV$.

::: definition def:fre-gibbs (Năng lượng Gibbs)
**Năng lượng Gibbs** $G$ của một hệ là entanpi trừ đi tích của nhiệt độ và entropy,
$$ G = H - TS = U + pV - TS . $$ {#eq:fre-gibbs}
Nó là hàm trạng thái, đo bằng jun. Nó còn được gọi là năng lượng tự do Gibbs.
:::

Cho một hệ bắt đầu và kết thúc ở nhiệt độ $T$ và áp suất $p$ của môi trường, và chỉ trao đổi nhiệt với môi trường ấy. Công có ích mà nó sinh ra nhiều nhất bằng phần giảm của năng lượng Gibbs:
$$ W_\mathrm{use} \le -\Delta G . $$ {#eq:fre-work-g}
Đây là quy tắc dành cho viên pin. Công có ích của pin là công điện mà nó sinh ra trong dây dẫn. Ta sẽ trở lại điều này ở phần sau của chương.

Nếu không có công có ích nào, quy tắc nói rằng năng lượng Gibbs chỉ có thể giảm. Một quá trình ở nhiệt độ và áp suất không đổi chỉ tự chạy nếu
$$ \Delta G = \Delta H - T\,\Delta S \le 0 , $$ {#eq:fre-dg-rule}
và khi $G$ thấp nhất thì không còn gì xảy ra nữa. Số hạng thứ nhất là nhiệt lượng mà quá trình nhận vào. Số hạng thứ hai là cái giá mà căn phòng trả cho entropy của hệ. Dấu của tổng quyết định.

## Nước đá hay nước

Tan ra thì phải nhận nhiệt, nên $\Delta H$ dương và ngăn cản việc tan. Tan ra cũng cho các phân tử tự do hơn, nên $\Delta S$ dương và ủng hộ việc tan. Nhiệt độ quyết định sự ủng hộ ấy nặng bao nhiêu (@fig:fre-ice-water).

::: example ex:fre-ice (Ba nhiệt độ)
Một kilôgam nước đá khi tan nhận \qty{333.4}{kJ}, và entropy của nó tăng \qty{1.2207}{kJ/K} [@feistel2006]. Coi cả hai là không đổi ở gần \qty{0}{°C}. Tìm $\Delta G$ của sự tan ở \qty{-10}{°C}, \qty{0}{°C} và \qty{10}{°C}.

*Giải.* Ở \qty{263.15}{K}, số hạng thứ hai là $263{,}15 \times 1{,}2207 = \qty{321.2}{kJ}$, nên $\Delta G = \qty{+12.2}{kJ}$. Ở \qty{273.15}{K}, nó là \qty{333.4}{kJ}, nên $\Delta G = 0$. Ở \qty{283.15}{K}, nó là \qty{345.6}{kJ}, nên $\Delta G = \qty{-12.2}{kJ}$.

*Kiểm tra.* Trong ngăn đá, tan ra làm $G$ tăng, nên quá trình tự chạy là đông lại. Trong bếp, tan ra làm $G$ giảm, và viên đá tan. Ở \qty{0}{°C} hai trạng thái có cùng $G$, nên nước đá và nước nằm cạnh nhau được hàng giờ. Điểm nóng chảy chính là như thế. Nhiệt dung của nước đá và của nước khác nhau, nên giá trị đúng ở \qty{-10}{°C} nhỏ hơn khoảng ba phần trăm.
:::

::: figure fig:fre-ice-water {fig=t1-10-ice-water width=0.9}
Năng lượng Gibbs của một kilôgam nước đá và của một kilôgam nước theo nhiệt độ, ở áp suất của không khí. Cả hai được tính từ giá trị chung của chúng ở \qty{0}{°C}. Độ dốc của mỗi đường là entropy đổi dấu, nên đường của nước đi xuống nhanh hơn. Đường nằm dưới là đường thắng, và nó được vẽ đậm.
:::

Hình vẽ lại điều ấy bằng hai đường thẳng. Cả hai đi xuống khi nhiệt độ tăng, và đường của nước xuống nhanh hơn, vì nước có nhiều entropy hơn. Hai đường cắt nhau một lần. Bên trái giao điểm, nước đá thấp hơn, còn bên phải thì nước thấp hơn. Vậy là ở trong bếp, viên nước đá quả thật đi xuống dốc. Con dốc ấy là dốc của $G$, và căn phòng ấm lên thì dốc nghiêng sang phía kia.

## Bốn năng lượng, một gia đình

Hai bước đã đưa ta từ năng lượng này sang năng lượng khác. Cộng thêm $pV$ thì được một đại lượng hợp với áp suất không đổi, bớt đi $TS$ thì được một đại lượng hợp với nhiệt độ không đổi. Bạn có thể không làm bước nào, làm một trong hai hoặc làm cả hai, và thế là có bốn năng lượng. Độ biến thiên của chúng suy từ $\mathrm{d}U = T\,\mathrm{d}S - p\,\mathrm{d}V$, như ở @der:fre-df. Với năng lượng Gibbs, hãy cộng $\mathrm{d}(pV) = p\,\mathrm{d}V + V\,\mathrm{d}p$ vào @eq:fre-df:
$$ \mathrm{d}G = -S\,\mathrm{d}T + V\,\mathrm{d}p . $$ {#eq:fre-dg}

| Năng lượng | Biến thiên | Các biến | Phần giảm của nó cho biết |
| --- | --- | --- | --- |
| $U$ | $T\,\mathrm{d}S - p\,\mathrm{d}V$ | $S$, $V$ | công khi không trao đổi nhiệt |
| $H = U + pV$ | $T\,\mathrm{d}S + V\,\mathrm{d}p$ | $S$, $p$ | nhiệt lượng nhả ra khi giữ $p$ |
| $F = U - TS$ | $-S\,\mathrm{d}T - p\,\mathrm{d}V$ | $T$, $V$ | công lớn nhất khi giữ $T$ |
| $G = H - TS$ | $-S\,\mathrm{d}T + V\,\mathrm{d}p$ | $T$, $p$ | công có ích lớn nhất khi giữ $T$ và $p$ |

Mỗi đại lượng trong bốn đại lượng này được gọi là một **thế nhiệt động**. Tên gọi đến từ cơ học, nơi độ dốc của thế năng cho ta lực. Ở đây các độ dốc cho ta $T$, $p$, $S$ và $V$. Điều ấy chỉ đúng khi mỗi thế được viết theo đúng hai biến của nó. Hãy lấy năng lượng của khí lí tưởng theo nhiệt độ, $U = C_VT$. Nó không nói gì về thể tích, nên không ai tìm được áp suất từ nó. Viết theo $S$ và $V$ thì nó chứa mọi thứ, như @exr:ent-energy-of-s đã cho thấy.

Bạn không cần học thuộc bốn dòng ấy. Hình vuông ở @fig:fre-square giữ hộ chúng. Mỗi thế đứng ở một cạnh, giữa hai biến của nó. Muốn biết đại lượng nhân với biến thiên của một biến, hãy đi theo đường chéo tới góc đối diện. Đi xuôi mũi tên thì dấu cộng, đi ngược mũi tên thì dấu trừ.

::: figure fig:fre-square {fig=t1-10-square width=0.6 interactive=fre-square}
Hình vuông của bốn thế. $G$ đứng giữa hai biến của nó là $T$ và $p$. Từ $T$, đường chéo đi ngược mũi tên tới $S$, cho $-S\,\mathrm{d}T$. Từ $p$, nó đi xuôi mũi tên tới $V$, cho $+V\,\mathrm{d}p$.
:::

## Đổi một biến lấy một độ dốc

Trừ đi tích $TS$ mà biến được một hàm của $S$ thành một hàm của $T$, nghe như một mánh khoé. Nhưng một hình vẽ cho thấy vì sao làm được, và vì sao trên đường đi không mất gì.

Hãy vẽ năng lượng của một mol nitơ theo entropy, ở thể tích không đổi (@fig:fre-legendre). Theo @eq:ent-fundamental, độ dốc của đường cong là nhiệt độ. Không cửa hàng nào bán dụng cụ để chỉnh entropy của chất khí. Bộ điều nhiệt thì chỉnh nhiệt độ, nên ta muốn gọi tên một điểm trên đường cong bằng độ dốc của nó. Nhưng chỉ có độ dốc thì chưa đủ để vẽ lại đường cong. Ta còn phải biết mỗi tiếp tuyến nằm cao bao nhiêu.

::: derivation der:fre-legendre (Phép biến đổi Legendre)
Cho $f(x)$ là một đường cong có độ dốc $m = \mathrm{d}f/\mathrm{d}x$ tăng theo $x$. Khi đó mỗi độ dốc ứng với đúng một điểm.

1. Tiếp tuyến tại $x$ có độ dốc $m$. Trên đường lùi từ $x$ về không, nó xuống một đoạn $mx$, nên nó cắt trục đứng ở độ cao
$$ g = f - mx . $$ {#eq:fre-legendre}
2. Chuyển sang một điểm ở sát bên. Khi đó $\mathrm{d}g = \mathrm{d}f - m\,\mathrm{d}x - x\,\mathrm{d}m$, và $\mathrm{d}f = m\,\mathrm{d}x$. Vậy
$$ \mathrm{d}g = -x\,\mathrm{d}m . $$

Độ cao $g$ như thế là một hàm của $m$, và độ dốc của nó trả lại $-x$. Hàm $g(m)$ này là biến đổi Legendre của $f(x)$.
:::

::: lean der:fre-legendre
Lean kiểm tra phép suy ra này ở lân cận một độ dốc $m$ của đường cong. Điểm $x(m)$ có độ dốc đó phải có đạo hàm; đây là giả thiết. Khi đó tiếp tuyến cắt trục đứng tại $f - mx$, và đạo hàm của $g(m) = f - mx$ là $-x$.
:::

Bây giờ hãy đọc $U$ thay cho $f$ và $S$ thay cho $x$. Độ dốc là $T$, và độ cao mà tiếp tuyến cắt trục là $U - TS$. Vậy $F$ là đoạn mà các tiếp tuyến của $U$ cắt trên trục đứng. Ở @fig:fre-legendre, tiếp tuyến ứng với \qty{400}{K} chạm đường cong ở \qty{8.31}{kJ} và cắt trục ở \qty{5.92}{kJ}.

::: figure fig:fre-legendre {fig=t1-10-legendre width=1 interactive=fre-legendre}
Từ $U$ tới $F$ cho một mol nitơ ở thể tích không đổi. Entropy được tính từ trạng thái ở \qty{300}{K}. (a) Năng lượng theo entropy, cùng các tiếp tuyến ứng với \qty{200}{K}, \qty{300}{K} và \qty{400}{K}. (b) Độ cao mà các tiếp tuyến cắt trục, theo độ dốc của chúng. Đây là đường cong $F(T)$.
:::

Có đủ mọi tiếp tuyến là có đường cong, vì nó là đường viền mà chúng chừa ra. Vậy $F(T)$ chứa đúng những gì $U(S)$ chứa. Làm lại y như thế với $F$ thì $U$ quay về. Bước từ $U$ sang $H$ cũng là một phép biến đổi nữa, từ biến $V$ sang độ dốc $-p$, còn $G$ là kết quả của cả hai bước. Cơ học dùng phép biến đổi này để đi từ vận tốc sang động lượng. Phần toán của nó, cùng điều kiện chính xác cho đường cong, có trong Math 3.0 (math3:N2).

::: check chk:fre-gibbs
1. Một phản ứng ở \qty{298}{K} có $\Delta H = \qty{-50}{kJ}$ và $\Delta S = \qty{-100}{J/K}$. Nó có tự chạy không? Tới nhiệt độ nào thì điều này thay đổi?
2. Mỗi trường hợp hợp với thế nào? (a) Một phản ứng trong bình thép hàn kín đặt trong bể nước. (b) Một phản ứng trong cốc hở, cũng đặt trong bể ấy. (c) Khí bị nén trong một xilanh bọc cách nhiệt kín.
3. Đọc $\mathrm{d}H$ từ hình vuông ở @fig:fre-square.
4. Người ta đo năng lượng Gibbs của nước ở \qty{25}{°C} theo áp suất. Độ dốc của đường thu được là gì?
5. Ở áp suất của không khí và \qty{110}{°C}, một kilôgam nước hay một kilôgam hơi nước có $G$ thấp hơn?
:::
