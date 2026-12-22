---
title: Thấu kính mỏng
source: content/E3-optics/03-lenses-mirrors/02-lns-thin-lens.md
source_hash: "58a2b5ce"
translator: agent
reviewed_by: ""
---

Kính đeo mắt, kính lúp và thấu kính của máy chiếu đều là một miếng thủy tinh có hai mặt cong. Chúng mỏng so với khoảng cách tới vật và tới ảnh. Khi đó độ dày hầu như không đáng kể. Áp dụng @eq:lns-surface hai lần cho ta một quy tắc đơn giản với mọi thấu kính.

## Công thức người làm thấu kính

Cho thấu kính chiết suất $n$ trong không khí, bán kính mặt thứ nhất là $R_1$ và bán kính mặt thứ hai là $R_2$ (@fig:lns-lensmaker). Mặt thứ nhất tạo ảnh $I_1$ của vật, ở sau mặt đó một khoảng $s_1$, như thể thủy tinh kéo dài mãi:
$$ \frac{1}{s_\mathrm{o}} + \frac{n}{s_1} = \frac{n - 1}{R_1} . $$
Mặt thứ hai gặp các tia trước khi chúng tới $I_1$. Với thấu kính mỏng, mặt thứ hai ở cùng chỗ với mặt thứ nhất, nên $I_1$ là vật ảo của nó, với $s_\mathrm{o} = -s_1$. Ánh sáng đi từ thủy tinh ra không khí, và
$$ -\frac{n}{s_1} + \frac{1}{s_\mathrm{i}} = \frac{1 - n}{R_2} . $$
Cộng hai phương trình. Các số hạng chứa $s_1$ triệt tiêu, và ảnh trung gian biến mất khỏi kết quả:
$$ \frac{1}{s_\mathrm{o}} + \frac{1}{s_\mathrm{i}} = (n - 1)\left(\frac{1}{R_1} - \frac{1}{R_2}\right) . $$

::: figure fig:lns-lensmaker {fig=e3-03-lensmaker width=0.85}
Thấu kính mỏng xem như hai mặt cầu, vẽ dày để thấy rõ hai mặt. Mặt thứ nhất, bán kính $R_1$, sẽ đưa các tia từ vật $O$ tới $I_1$ nếu thủy tinh kéo dài mãi. Mặt thứ hai, bán kính $R_2$, gặp các tia trước điểm đó và đưa chúng tới ảnh cuối cùng $I$. Các tâm $C_1$ và $C_2$ nằm ở hai phía, nên $R_1 > 0$ và $R_2 < 0$.
:::

Vế phải chỉ phụ thuộc thấu kính. Với các tia song song, $s_\mathrm{o} \to \infty$, ảnh nằm sau thấu kính một khoảng $f$, với
$$ \frac{1}{f} = (n - 1)\left(\frac{1}{R_1} - \frac{1}{R_2}\right) . $$ {#eq:lns-lensmaker}
Đây là công thức người làm thấu kính, và $f$ là **tiêu cự** của thấu kính. Nhờ nó, kết quả trên trở thành **công thức thấu kính mỏng**,
$$ \frac{1}{s_\mathrm{o}} + \frac{1}{s_\mathrm{i}} = \frac{1}{f} . $$ {#eq:lns-thin-lens}
Thấu kính dày ở giữa hơn ở rìa có $f > 0$ và là thấu kính hội tụ. Thấu kính mỏng ở giữa hơn có $f < 0$ và là thấu kính phân kì. Các tia song song gặp nhau tại tiêu điểm $F'$, ở sau thấu kính hội tụ một khoảng $f$. Các tia đi ra từ tiêu điểm $F$, ở trước thấu kính một khoảng $f$, ló ra song song. Tiêu cự ở hai phía có bằng nhau không? Đường đi của tia sáng có thể đảo ngược, nên hai tiêu cự bằng nhau, kể cả khi hai mặt khác nhau.

::: example ex:lns-plano-convex (Thấu kính phẳng lồi)
Một thấu kính bằng thủy tinh crown, có $n = 1{,}52$, có một mặt phẳng và một mặt bán kính \qty{50}{mm}. Tìm tiêu cự. Tiêu cự có thay đổi khi lật ngược thấu kính không?

*Ước lượng.* Với $n - 1 \approx 0{,}5$ và một mặt cong, $1/f \approx 0{,}5/R$, nên $f \approx 2R = \qty{100}{mm}$.

*Lời giải.* Khi mặt cong hướng về phía ánh sáng, $R_1 = +\qty{50}{mm}$ và $R_2 = \infty$. @eq:lns-lensmaker cho $1/f = 0{,}52 \times (1/50 - 0) = \qty{0.0104}{mm^{-1}}$, nên $f = \qty{96.2}{mm}$. Khi lật ngược, mặt phẳng đứng trước, nên $R_1 = \infty$. Mặt cong giờ là mặt thứ hai, có tâm ở bên trái, nên $R_2 = -\qty{50}{mm}$. Khi đó $1/f = 0{,}52 \times (0 + 1/50)$, như trước, và $f = \qty{96.2}{mm}$.

*Kiểm tra.* Thấu kính có hai mặt cong bán kính \qty{50}{mm}, với $R_1 = +50$ và $R_2 = -\qty{50}{mm}$, bẻ tia mạnh gấp đôi. Tiêu cự $f = \qty{48.1}{mm}$ bằng nửa giá trị trên.
:::

## Độ tụ

Vì sao người làm kính nói tới điôp chứ không nói tới tiêu cự? Thấu kính bẻ tia càng mạnh thì tiêu cự càng ngắn, nên họ dùng nghịch đảo của tiêu cự. **Độ tụ** của thấu kính là
$$ P = \frac{1}{f} , $$ {#eq:lns-power}
đo bằng điôp, $\mathrm{D} = \mathrm{m}^{-1}$. Thấu kính có $f = \qty{0.25}{m}$ có $P = +4{,}0\ \mathrm{D}$, và thấu kính phẳng lồi của @ex:lns-plano-convex có $+10{,}4\ \mathrm{D}$. Thấu kính phân kì có độ tụ âm. Đơn kính thuốc được ghi theo điôp. Kính đọc sách $+2{,}5\ \mathrm{D}$ có $f = \qty{0.40}{m}$, còn kính của người cận thị có độ tụ âm.

Độ tụ còn có một ưu điểm nữa: độ tụ của các thấu kính mỏng ghép sát nhau thì cộng lại. Thấu kính thứ nhất tạo ảnh tại $s_1$, với $1/s_\mathrm{o} + 1/s_1 = P_1$. Ảnh đó là vật ảo của thấu kính thứ hai, với $s_\mathrm{o} = -s_1$, nên $-1/s_1 + 1/s_\mathrm{i} = P_2$. Tổng là
$$ \frac{1}{s_\mathrm{o}} + \frac{1}{s_\mathrm{i}} = P_1 + P_2 . $$ {#eq:lns-contact}
Vậy hai thấu kính $+5{,}0\ \mathrm{D}$ ghép sát nhau tác dụng như một thấu kính $+10{,}0\ \mathrm{D}$, với $f = \qty{0.10}{m}$. Mắt có độ tụ khoảng $+60\ \mathrm{D}$, và một thấu kính đặt trước mắt thêm vào hay bớt đi vài điôp.

## Các tia đặc biệt

Ảnh của một vật không phải là điểm trên trục thì nằm ở đâu? Có ba tia từ đỉnh vật dễ vẽ, và hai tia bất kì trong số đó đủ để tìm đỉnh của ảnh (@fig:lns-principal-rays).

1. Tia song song với trục đi qua tiêu điểm $F'$ ở sau thấu kính.
2. Tia qua tâm thấu kính đi thẳng.
3. Tia qua tiêu điểm $F$ ở trước thấu kính ló ra song song với trục.

Tia thứ nhất và tia thứ ba suy ra từ ý nghĩa của các tiêu điểm. Tia thứ hai đi thẳng vì hai mặt của thấu kính song song với nhau ở tâm. Ở đó thấu kính là một bản mỏng, làm tia dịch đi một chút (@eq:rfr-plate) nhưng không làm tia đổi hướng.

::: figure fig:lns-principal-rays {fig=e3-03-principal-rays width=1}
Các tia đặc biệt từ đỉnh vật $O$. (a) Thấu kính hội tụ có $f > 0$. Tia song song với trục đi qua $F'$, tia qua tâm đi thẳng, và tia qua $F$ ló ra song song. Ba tia gặp nhau tại đỉnh của ảnh thật $I$, lộn ngược. (b) Thấu kính phân kì có $f < 0$. Tia song song với trục ló ra như thể đi từ $F'$, giờ nằm ở trước thấu kính. Tia hướng tới $F$, ở sau thấu kính, ló ra song song. Kéo dài ngược lại (nét đứt), các tia gặp nhau tại đỉnh của ảnh ảo $I$, cùng chiều và nhỏ hơn vật.
:::

Với thấu kính phân kì, các tiêu điểm đổi phía. Tia song song với trục ló ra như thể đi từ $F'$, nay nằm ở trước thấu kính. Tia hướng tới $F$, ở sau thấu kính, ló ra song song với trục. Các tia ló ra khỏi thấu kính loe ra, nên không bao giờ gặp nhau. Kéo dài ngược lại, chúng như đi ra từ một ảnh ở trước thấu kính. Công thức thấu kính mỏng cho cùng kết quả với $f < 0$.

::: check chk:lns-thin-lens
1. Một thấu kính có $n = 1{,}50$, $R_1 = +\qty{100}{mm}$ và $R_2 = -\qty{100}{mm}$. Tìm tiêu cự.
2. Một thấu kính có $P = -4{,}0\ \mathrm{D}$. Nó là thấu kính hội tụ hay phân kì, và tiêu cự bằng bao nhiêu?
3. Hai thấu kính $+5{,}0\ \mathrm{D}$ và $-2{,}0\ \mathrm{D}$ ghép sát nhau. Tìm tiêu cự của hệ.
4. Tia đặc biệt nào đi qua thấu kính mỏng mà không đổi hướng, và vì sao?
5. Một kính lúp có $f = \qty{0.10}{m}$ hội tụ ánh nắng lên tờ giấy. Tờ giấy cách thấu kính bao xa?
:::
