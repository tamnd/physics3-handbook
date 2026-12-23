---
title: Độ xoáy và góc
source: content/B1-physics-of-everyday-things/03-bounces-and-collisions/03-bnc-spin-and-angle.md
source_hash: "7cd8788b"
translator: agent
reviewed_by: ""
---

Trong một trận đấu, quả bóng hiếm khi chạm đất theo phương thẳng đứng. Một quả bóng quần vợt rơi xuống sân dưới một góc nhỏ, và nó thường xoáy. Hệ số phục hồi cho chúng ta biết điều gì xảy ra với tốc độ theo pháp tuyến, đường vuông góc với mặt đất. Nó không nói gì về tốc độ dọc theo mặt đất hay về độ xoáy. Để biết những điều này chúng ta cần ma sát tại chỗ tiếp xúc.

## Lần nảy xiên

Lấy một quả bóng khối lượng $m$ và bán kính $R$ chạm vào một sàn phẳng. Cho $x$ hướng dọc theo sàn theo chiều chuyển động và $y$ hướng lên. Ngay trước lúc tiếp xúc, quả bóng có tốc độ $v_x$ dọc theo sàn, tốc độ $v_y$ hướng xuống, và vận tốc góc $\omega$. Chúng ta tính $\omega$ dương với xoáy lên, độ xoáy của một quả bóng lăn về phía trước, và âm với xoáy xuống. Viết $a = R\omega$ cho tốc độ của một điểm trên mép đối với tâm. Khi đó đáy của quả bóng chuyển động dọc theo sàn với tốc độ
$$ u = v_x - a . $$ {#eq:bnc-slip-speed}
Một quả bóng lăn có $u = 0$, theo @eq:rolling-condition. Một quả bóng có $u > 0$ trượt về phía trước trên sàn, và một quả bóng có $u < 0$ trượt về phía sau.

::: figure fig:bnc-oblique {fig=b1-03-oblique width=0.8}
Một quả bóng không xoáy chạm sàn theo một góc. Lực pháp tuyến $N$ tác dụng hướng lên qua tâm. Lực ma sát $f$ tác dụng tại điểm tiếp xúc, dọc theo sàn và ngược chiều trượt của đáy quả bóng. Nó làm tâm chậm lại và làm quả bóng xoáy về phía trước.
:::

Trong lúc tiếp xúc sàn cho hai xung lượng (@fig:bnc-oblique). Xung lượng pháp tuyến $J_y$ biến tốc độ $v_y$ hướng xuống thành tốc độ $e v_y$ hướng lên, nên $J_y = m(1 + e)v_y$ theo @eq:impulse-momentum. Xung lượng ma sát $J_x$ tác dụng tại điểm tiếp xúc, ngược chiều trượt. Nếu quả bóng trượt trong suốt lần tiếp xúc, ma sát bằng $\mu N$ tại mỗi thời điểm, trong đó $\mu$ là hệ số ma sát trượt, nên $J_x = \mu J_y$. Nếu đáy quả bóng ngừng trượt trong lúc tiếp xúc, ma sát cũng ngừng tại đó.

Ma sát làm hai việc cùng lúc. Nó làm chậm tâm của quả bóng, và qua mômen lực của nó đối với tâm nó thay đổi độ xoáy. Tổng của hai tác dụng có một dạng đơn giản. Cả lực pháp tuyến lẫn ma sát đều tác dụng tại điểm tiếp xúc, nên không lực nào có mômen đối với điểm đó. Trọng lực của quả bóng cũng tác dụng, nhưng trong một lần tiếp xúc vài mili giây xung lượng của nó nhỏ so với xung lượng của sàn. Vậy mômen động lượng của quả bóng đối với điểm tiếp xúc sau lần tiếp xúc bằng trước lần tiếp xúc (@eq:l-conservation). Với một quả bóng đặc, có $I = \frac25 mR^2$ theo @eq:i-ball, mômen động lượng này là $mR\,(v_x + \frac25 a)$.

::: derivation der:bnc-roll-speed (Tốc độ của một quả bóng lăn khi rời sàn)
Giả sử quả bóng lăn khi rời sàn, sao cho $v_x' = a'$, trong đó dấu phẩy trên đánh dấu các giá trị sau lần nảy. Mômen động lượng đối với điểm tiếp xúc trước và sau bằng nhau:
$$ v_x + \tfrac25 a = v_x' + \tfrac25 a' = \tfrac75 v_x' . $$
Vậy
$$ v_x' = a' = \frac{5v_x + 2a}{7} . $$ {#eq:bnc-roll-speed}
Với một quả bóng không xoáy, $a = 0$, điều này cho $v_x' = \frac57 v_x$. Xung lượng ma sát cần cho điều này là $J_x = m(v_x - v_x') = \frac27 m(v_x - a) = \frac27 m u$.
:::

Kết quả cho một quả bóng không xoáy là quy tắc 5/7: một quả bóng đặc tới không xoáy và lăn khi rời sàn giữ lại $5/7$ tốc độ dọc theo sàn của nó. Quy tắc không phụ thuộc vào $\mu$ hay $e$. Một quả bóng có $\mu$ lớn hơn ngừng trượt sớm hơn, nhưng trạng thái cuối của nó vẫn như vậy.

Quy tắc chỉ đúng nếu quả bóng thật sự bắt đầu lăn trước khi rời sàn. Sàn có thể cho nhiều nhất xung lượng ma sát $\mu J_y = \mu m(1 + e)v_y$. Quả bóng lăn khi rời sàn nếu xung lượng cần thiết $\frac27 m |u|$ không lớn hơn:
$$ |u| \le \frac72\,\mu\,(1 + e)\,v_y . $$ {#eq:bnc-roll-condition}
Điều này đúng với một lần nảy dốc, khi $v_y$ lớn, và với một quả bóng có $u$ gần không. Một quả bóng chạm sàn dưới một góc nhỏ, với $u$ lớn, trượt trong suốt lần tiếp xúc. Khi đó nó rời sàn với
$$ v_x' = v_x - \mu(1 + e)v_y , \qquad a' = a + \tfrac52\,\mu(1 + e)v_y , $$ {#eq:bnc-slide}
khi $u > 0$; khi $u < 0$ hãy đổi dấu các số hạng ma sát.

Một quả bóng không đặc có một số khác thay cho $5/7$. Viết $I = \kappa mR^2$. Cùng lập luận cho $v_x' = (v_x + \kappa a)/(1 + \kappa)$, nên một quả bóng không xoáy giữ lại phần $1/(1 + \kappa)$. Với một quả bóng đặc $\kappa = 0{,}4$ và phần đó là $0{,}714$. Một quả bóng rỗng có vỏ mỏng có $\kappa = 2/3$ và giữ lại $0{,}6$. Một quả bóng bàn gần với trường hợp này.

## Xoáy lên, xoáy xuống và cú bật

Độ xoáy mà quả bóng mang tới sàn làm thay đổi $u$, và do đó làm thay đổi lần nảy. @fig:bnc-three-spins cho thấy ba quả bóng tới với cùng vận tốc, $v_x = \qty{20}{m/s}$ và $v_y = \qty{6}{m/s}$, không xoáy, xoáy lên và xoáy xuống. Quả bóng mô hình là quả bóng đặc, với $e = 0{,}75$ và $\mu = 0{,}6$. Đây là các giá trị mô hình, không phải số đo của một quả bóng. Theo @eq:bnc-roll-condition quả bóng lăn khi rời sàn nếu $|u| \le \frac72 \times 0{,}6 \times 1{,}75 \times \qty{6}{m/s} = \qty{22.05}{m/s}$.

::: figure fig:bnc-three-spins {fig=b1-03-three-spins width=1 interactive=bnc-oblique}
Ba lần nảy của một quả bóng đặc mô hình với $e = 0{,}75$ và $\mu = 0{,}6$, đều tới với $v_x = \qty{20}{m/s}$ và $v_y = \qty{6}{m/s}$, một góc $16{,}7^\circ$ so với sàn. Bên trái: không xoáy; nó rời sàn với $\qty{14.29}{m/s}$ dọc theo sàn, ở góc $17{,}5^\circ$. Ở giữa: xoáy lên với $a = \qty{30}{m/s}$; nó rời sàn với $\qty{22.86}{m/s}$, ở góc $11{,}1^\circ$, nhanh hơn và thấp hơn. Bên phải: xoáy xuống với $a = \qty{-20}{m/s}$; nó trượt suốt lần tiếp xúc và rời sàn với $\qty{13.70}{m/s}$, ở góc $18{,}2^\circ$. Các mũi tên quanh mỗi quả bóng cho thấy độ xoáy trước và sau. Trong hình động, các thanh trượt đặt tốc độ đi xuống, và cùng với nó là góc tới, độ xoáy và hệ số ma sát. Lần nảy thay đổi theo.
:::

- *Không xoáy.* Ở đây $u = \qty{20}{m/s}$, nên quả bóng lăn khi rời sàn, và @eq:bnc-roll-speed cho $v_x' = \qty{14.29}{m/s}$. Tốc độ hướng lên là $0{,}75 \times \qty{6}{m/s} = \qty{4.5}{m/s}$, nên quả bóng rời sàn ở góc $17{,}5^\circ$ so với sàn, dốc hơn một chút so với lúc tới.
- *Xoáy lên.* Với $a = \qty{30}{m/s}$ đáy quả bóng chuyển động về phía sau trên sàn, $u = \qty{-10}{m/s}$. Bây giờ ma sát đẩy quả bóng về phía trước. Nó lăn khi rời sàn, với $v_x' = (5 \times 20 + 2 \times 30)/7\ \mathrm{m/s} = \qty{22.86}{m/s}$. Quả bóng rời sàn dọc theo sàn nhanh hơn lúc tới, ở góc chỉ $11{,}1^\circ$. Người chơi gọi đây là cú bật của một cú đánh xoáy lên.
- *Xoáy xuống.* Với $a = \qty{-20}{m/s}$, $u = \qty{40}{m/s}$, và giá trị này lớn hơn $\qty{22.05}{m/s}$. Quả bóng trượt suốt lần tiếp xúc. Theo @eq:bnc-slide nó mất $0{,}6 \times 1{,}75 \times \qty{6}{m/s} = \qty{6.3}{m/s}$ dọc theo sàn và rời sàn với $\qty{13.70}{m/s}$, với độ xoáy xuống ít hơn, $a' = \qty{-4.25}{m/s}$.

Một quả bóng thật không tuân theo mô hình này một cách chính xác. Đáy của quả bóng bị uốn cong trong lúc tiếp xúc. Nó có thể bám vào sàn, tích một phần năng lượng trong lớp cao su bị uốn dọc theo sàn, rồi bật trở lại. Các phép đo trên nhiều loại bóng cho thấy một quả bóng có thể rời sàn với độ xoáy lên nhiều hơn một quả bóng lăn, sao cho đáy của nó chuyển động về phía sau khi rời sàn [@cross2002]. Mô hình lăn của @eq:bnc-roll-speed cho hiệu ứng chính, và sự bám làm thay đổi các con số vài phần trăm.

## Quả bóng siêu nảy

Một quả bóng siêu nảy là một quả bóng nhỏ bằng cao su cứng, đàn hồi. Nó bám sàn tốt và mất ít năng lượng. Garwin đã lập một mô hình của nó [@garwin1969]. Trong mô hình của ông quả bóng không mất năng lượng. Ở cuối lần tiếp xúc, đáy quả bóng chuyển động dọc theo sàn với tốc độ nó có trước đó, nhưng theo chiều ngược lại: $u' = -u$. Lớp cao su bị uốn ở chỗ tiếp xúc tích năng lượng của sự trượt và trả nó lại.

::: derivation der:bnc-superball (Lần nảy của một quả bóng siêu nảy không xoáy)
Mômen động lượng đối với điểm tiếp xúc cho $v_x + \frac25 a = v_x' + \frac25 a'$, như trước. Quy tắc của Garwin cho $v_x' - a' = -(v_x - a)$. Với một quả bóng không xoáy, $a = 0$:
$$ v_x' + \tfrac25 a' = v_x , \qquad v_x' - a' = -v_x . $$
Lấy phương trình thứ nhất trừ phương trình thứ hai: $\frac75 a' = 2v_x$. Vậy
$$ a' = \frac{10}{7}\,v_x , \qquad v_x' = \frac37\,v_x . $$ {#eq:bnc-superball}
:::

Quả bóng chỉ giữ lại $3/7$ tốc độ dọc theo sàn của nó, và nó rời sàn với một độ xoáy lên nhanh. Không có năng lượng nào bị mất: động năng dọc theo sàn đi vào độ xoáy. Hãy kiểm tra: $\frac12 m v_x^2 \left(\frac{9}{49} + \frac25 \times \frac{100}{49}\right) = \frac12 m v_x^2$.

::: figure fig:bnc-superball {fig=b1-03-superball width=0.9}
Một quả bóng siêu nảy được ném không xoáy vào gầm bàn, trong mô hình của Garwin. Nó nảy trên sàn, trên mặt dưới của bàn và lại trên sàn. Sau lần nảy thứ nhất nó đi về phía trước với $\frac37$ tốc độ dọc theo sàn của nó, có xoáy lên. Bàn đảo chiều chuyển động của nó: nó đi ngược lại với $\frac{31}{49}$ tốc độ ban đầu. Sau lần nảy thứ ba nó đi ra về phía người ném với $\frac{333}{343}$, hay $0{,}97$, tốc độ ban đầu.
:::

Độ xoáy biến quả bóng siêu nảy thành một trò chơi. Ném nó không xoáy, xuống dưới và về phía trước, vào gầm một cái bàn (@fig:bnc-superball). Sau khi chạm sàn nó xoáy về phía trước. Ở mặt dưới của bàn, đỉnh của quả bóng chạm vào, và ở đó độ xoáy làm cao su chuyển động về phía trước với một tốc độ lớn hơn tốc độ của tâm. Quy tắc $u' = -u$ áp dụng tại mặt bàn đẩy quả bóng ngược lại. Sau một lần nảy nữa trên sàn nó đi ra khỏi gầm bàn về phía bạn. Một quả bóng siêu nảy thật mất một ít năng lượng và bám kém hơn mô hình, nhưng nó vẫn quay trở lại [@garwin1969].

::: example ex:bnc-skid (Sự trượt của một quả bóng bi-a snooker)
Một người chơi đánh một quả bóng snooker ở độ cao của tâm, để nó bắt đầu chạy trên mặt nỉ với $v_0 = \qty{2.0}{m/s}$ và không xoáy. Quả bóng có bán kính $R = \qty{26.25}{mm}$ [@wpbsa2022], và hệ số ma sát trượt trên mặt nỉ là $\mu = 0{,}2$, trong khoảng mà Mathavan và các cộng sự đã đo [@mathavan2009]. Quả bóng chuyển động nhanh bao nhiêu khi nó bắt đầu lăn, nó xoáy nhanh bao nhiêu, và nó trượt bao xa?

*Ước lượng.* Cuối cùng quả bóng lăn, nên quy tắc 5/7 phải đúng: khoảng $\qty{1.4}{m/s}$. Ma sát làm nó chậm lại với gia tốc $\mu g \approx \qty{2}{m/s^2}$, và nó mất $\qty{0.6}{m/s}$, nên nó trượt trong khoảng $\qty{0.3}{s}$ và khoảng nửa mét.

*Lời giải.* Trên bàn, ma sát tác dụng trong một thời gian dài, không phải trong một lần tiếp xúc ngắn, nhưng lập luận vẫn như vậy. Lực pháp tuyến và ma sát tác dụng tại điểm tiếp xúc, và trọng lực tác dụng qua tâm, ngay phía trên điểm đó, nên không lực nào có mômen đối với điểm tiếp xúc. Theo @eq:bnc-roll-speed với $a = 0$, quả bóng lăn với
$$ v = \frac57\,v_0 = \qty{1.429}{m/s} , \qquad \omega = \frac{v}{R} = \frac{\qty{1.429}{m/s}}{\qty{0.02625}{m}} = \qty{54.4}{rad/s} . $$
Trong khi nó trượt, ma sát $\mu mg$ làm tâm chậm lại với gia tốc $\mu g = \qty{1.962}{m/s^2}$. Quả bóng mất $\frac27 v_0$, nên sự trượt kéo dài
$$ t = \frac{2v_0}{7\mu g} = \frac{2 \times \qty{2.0}{m/s}}{7 \times \qty{1.962}{m/s^2}} = \qty{0.2912}{s} , $$
và quả bóng đi được $v_0 t - \frac12 \mu g t^2 = \qty{0.5825}{m} - \qty{0.0832}{m} = \qty{0.499}{m}$.

*Kiểm tra.* Tốc độ trung bình của sự trượt là $\frac12(2{,}0 + 1{,}429)\ \mathrm{m/s} = \qty{1.714}{m/s}$, và $\qty{1.714}{m/s} \times \qty{0.2912}{s} = \qty{0.499}{m}$. Kết quả không phụ thuộc vào khối lượng của quả bóng.
:::

@fig:bnc-skid-roll cho thấy tốc độ của tâm và tốc độ của mép trong sự trượt của @ex:bnc-skid. Hai đường gặp nhau tại thời điểm quả bóng bắt đầu lăn.

::: figure fig:bnc-skid-roll {fig=b1-03-skid-roll width=0.7}
Sự trượt của @ex:bnc-skid. Tốc độ $v$ của tâm giảm và tốc độ mép $R\omega$ tăng, cả hai với tốc độ thay đổi không đổi, cho tới khi chúng gặp nhau tại $t = \qty{0.291}{s}$ ở $\qty{1.43}{m/s}$, bằng $5/7$ tốc độ ban đầu. Từ đó trở đi quả bóng lăn.
:::

::: check chk:bnc-spin-and-angle
1. Một quả bóng đặc không xoáy chạm sàn với $v_x = \qty{7.0}{m/s}$ dọc theo sàn, đủ dốc để lăn khi rời sàn. Nó rời sàn dọc theo sàn nhanh bao nhiêu, và độ xoáy của nó bằng bao nhiêu nếu $R = \qty{3.0}{cm}$?
2. Vì sao quy tắc 5/7 không phụ thuộc vào hệ số ma sát?
3. Một quả bóng tới với xoáy lên và $u = 0$. Ma sát làm gì trong lần nảy?
4. Trong mô hình của Garwin, một quả bóng siêu nảy không xoáy chạm sàn với $\qty{3.5}{m/s}$ dọc theo sàn. Nó rời sàn dọc theo sàn nhanh bao nhiêu?
:::
