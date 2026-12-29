---
title: Phương trình Bernoulli
source: content/S15-energy-momentum-and-rotation/13-fluids-in-motion/04-flu-bernoulli.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Nước đi vào phần hẹp của ống thì chảy nhanh lên, nên động năng tăng. Phải có một lực nào đó thực hiện công lên nước. Lực đó đến từ phần nước phía sau, vì phần nước này đẩy mạnh hơn phần nước phía trước. Mục này biến sự cân bằng năng lượng đó thành một phương trình. Rồi mục dùng phương trình cho tia nước phun ra từ một lỗ và cho cánh máy bay.

## Năng lượng trên một đơn vị thể tích

Xét một lượng nước nhỏ có thể tích $V$ và khối lượng $m = \rho V$. Theo @eq:kpe-kinetic, động năng của lượng nước là $\frac{1}{2} m v^2$, nên động năng trên một mét khối là $\frac{1}{2}\rho v^2$. Tương tự, @eq:kpe-gravity cho thế năng trọng trường trên một mét khối, $\rho g h$. Ở đây $h$ là độ cao so với một mức mà bạn chọn. Cả hai số hạng đều có đơn vị J/m³, và một jun trên mét khối bằng một niutơn trên mét vuông. Vậy chúng có đơn vị của áp suất, paxcan.

Áp suất cũng là công trên một đơn vị thể tích. Xét toàn bộ nước trong ống giữa vị trí 1 và vị trí 2. Tiết diện ở vị trí 1 có diện tích $A_1$, ở vị trí 2 có diện tích $A_2$. Trong một khoảng thời gian ngắn, nước ở vị trí 1 đi thêm được một đoạn ngắn $s_1$. Vậy thể tích $V = A_1 s_1$ đi vào đoạn ống tại đó. Theo @eq:flu-continuity, cùng thể tích đó đi ra tại vị trí 2, nơi nước đi thêm được $s_2$, với $A_2 s_2 = V$. Phần nước phía sau đoạn ống đẩy tại vị trí 1 với lực $p_1 A_1$. Theo @eq:wrk-along, lực này thực hiện công $p_1 A_1 s_1 = p_1 V$. Phần nước phía trước đẩy ngược lại tại vị trí 2 và thực hiện công $-p_2 A_2 s_2 = -p_2 V$. Vậy tổng công lên nước là $(p_1 - p_2) V$.

Dòng chảy ổn định, nên sau khoảng thời gian ngắn đó, nước giữa hai vị trí trông giống hệt như trước. Năng lượng chỉ thay đổi như thể lượng nước thể tích $V$, khối lượng $\rho V$, đã được chuyển đi. Lượng nước này đi từ vị trí 1, với $v_1$ và $h_1$, tới vị trí 2, với $v_2$ và $h_2$. Khi không có ma sát, tổng công bằng độ biến thiên của động năng và thế năng này:
$$ (p_1 - p_2) V = \frac{1}{2}\rho V (v_2^2 - v_1^2) + \rho V g (h_2 - h_1) . $$
Chia cho $V$, rồi đưa các số hạng của vị trí 1 sang vế trái, của vị trí 2 sang vế phải. Kết quả là **phương trình Bernoulli** [@ling2016, Section 14.6]:
$$ p_1 + \frac{1}{2}\rho v_1^2 + \rho g h_1 = p_2 + \frac{1}{2}\rho v_2^2 + \rho g h_2 . $$ {#eq:flu-bernoulli}

Vậy tổng $p + \frac{1}{2}\rho v^2 + \rho g h$ như nhau tại mọi điểm trên cùng một đường dòng. Đường dòng là đường đi của một phần tử nhỏ của chất lưu. Phương trình chỉ đúng khi có đủ bốn điều kiện. Dòng chảy phải ổn định, và chất lưu không có ma sát (không có độ nhớt). Chất lưu không bị nén, và các điểm nằm trên cùng một đường dòng. Phương trình này là sự cân bằng năng lượng ở @sec:cen-mechanical-energy, viết cho mỗi mét khối của chất lưu chuyển động [@urone2022, Section 12.2]. Với chất lưu đứng yên, $v_1 = v_2 = 0$, và phương trình lại cho @eq:flu-depth.

::: figure fig:flu-bars {fig=s15-13-bars width=0.9}
Nước chảy qua một ống thu hẹp còn một nửa diện tích, rồi rộng trở lại như lúc đầu và đi lên cao. Ba cột, mỗi cột ở một vị trí, cho biết ba số hạng của phương trình Bernoulli. Đó là phần áp suất vượt quá áp suất không khí, $\frac{1}{2}\rho v^2$ và $\rho g h$. Các cột cao bằng nhau.
:::

Ở @fig:flu-bars, số hạng động năng tăng ở phần hẹp, và áp suất giảm đúng một lượng như thế. Chỗ ống đi lên, số hạng thế năng tăng, và áp suất lại giảm. Tổng giữ nguyên, nên các cột vẫn cao bằng nhau.

## Nước nhanh hơn, áp suất thấp hơn

Trong ống nằm ngang của @ex:flu-pipe, $h_1 = h_2$, nên các số hạng $\rho g h$ triệt tiêu nhau. Với $v_1 = \qty{0.50}{m/s}$ và $v_2 = \qty{2.0}{m/s}$, áp suất ở phần hẹp thấp hơn một lượng
$$ p_1 - p_2 = \frac{1}{2}\rho (v_2^2 - v_1^2) = \frac{1}{2} \times \qty{1000}{kg/m^3} \times \left( (\qty{2.0}{m/s})^2 - (\qty{0.50}{m/s})^2 \right) = \qty{1875}{Pa} , $$
khoảng \qty{1.9}{kPa}. Theo @eq:flu-depth, đó là áp suất dưới một cột nước cao $\qty{1875}{Pa} / (\qty{1000}{kg/m^3} \times \const{g}) = \qty{0.19}{m}$. Vậy nước ở ống đứng thứ hai của @fig:flu-pipe thấp hơn khoảng 19 cm.

Vậy nước chảy nhanh hơn có áp suất thấp hơn, chứ không phải cao hơn. Nước chảy nhanh lên khi đi vào phần hẹp. Theo @eq:snd-second-law ở Tập S14, phải có một hợp lực đẩy nước về phía trước. Lực đó đến từ áp suất cao hơn ở phía sau.

## Nước phun ra từ một lỗ

::: derivation der:flu-torricelli (Tốc độ của nước phun ra từ một lỗ)
Một bình rộng, hở miệng, chứa chất lỏng có khối lượng riêng $\rho > 0$. Một lỗ nhỏ nằm ở độ sâu $h > 0$ dưới mặt thoáng. Dòng chảy ổn định, chất lỏng không bị nén và không có ma sát. Bình rộng, nên mặt thoáng hạ xuống chậm, và tốc độ của mặt thoáng gần bằng không.

Đi theo một đường dòng từ mặt thoáng tới lỗ. Chọn mốc thế năng tại lỗ, khi đó mặt thoáng ở độ cao $h$. Tại mặt thoáng, áp suất là áp suất không khí $p_0$, và tốc độ bằng không. Ngay bên ngoài lỗ, tia chất lỏng ở ngoài không khí, nên áp suất lại là $p_0$, và tốc độ là $v$. Theo @eq:flu-bernoulli,
$$ p_0 + 0 + \rho g h = p_0 + \frac{1}{2}\rho v^2 + 0 . $$
Trừ $p_0$ ở hai vế, rồi chia cho $\frac{1}{2}\rho$, một số dương:
$$ v^2 = 2 g h . $$
Tốc độ là căn bậc hai dương (math3:S15, Chương 2):
$$ v = \sqrt{2 g h} . $$ {#eq:flu-torricelli}
:::

Đây là kết quả của Torricelli [@urone2022, Section 12.3]. Ở đây $h$ là độ sâu của lỗ dưới mặt thoáng. Nước ra khỏi lỗ với tốc độ của vật rơi tự do không vận tốc đầu qua độ cao $h$. Tốc độ đó cho bởi @eq:ffa-fall-speed ở Tập S14. Khối lượng riêng triệt tiêu. Vậy mọi chất lỏng không có ma sát đều ra khỏi lỗ với tốc độ này, dù khối lượng riêng lớn hay nhỏ. Lỗ lớn hơn cho nhiều nước hơn mỗi giây, nhưng không cho tia nước nhanh hơn.

::: example ex:flu-hole (Một lỗ trên chai)
Một chai nước rộng có một lỗ nhỏ ở \qty{0.20}{m} dưới mặt nước. Tìm tốc độ của tia nước.

Dữ kiện: $h = \qty{0.20}{m}$, độ sâu của lỗ dưới mặt nước; $g = \const{g}$.

Ước lượng: $2 g h$ vào khoảng $2 \times 10 \times 0{,}2 = 4$, nên $v$ vào khoảng \qty{2}{m/s}.

*Tốc độ.* Theo @eq:flu-torricelli,
$$ v = \sqrt{2 g h} = \sqrt{2 \times \const{g} \times \qty{0.20}{m}} = \qty{1.98}{m/s} . $$

Đơn vị: $\sqrt{(\mathrm{m/s^2}) \times \mathrm{m}} = \sqrt{\mathrm{m^2/s^2}} = \mathrm{m/s}$.

Kiểm tra: hòn đá rơi không vận tốc đầu qua \qty{0.20}{m} cũng đạt \qty{1.98}{m/s}. Lỗ ở ngay mặt nước, $h = 0$, không cho tia nước nào. Lỗ sâu gấp bốn lần cho tốc độ gấp đôi.
:::

::: example ex:flu-jet (Tia nước đi xa bao nhiêu)
Chai ở @ex:flu-hole đặt trên một cái hộp, và lỗ ở độ cao \qty{0.45}{m} so với sàn. Tia nước ra khỏi lỗ theo phương ngang. Tia nước chạm sàn ở cách lỗ bao xa?

Dữ kiện: $v = \qty{1.98}{m/s}$; $H = \qty{0.45}{m}$, độ cao của lỗ so với sàn; $h = \qty{0.20}{m}$; $g = \const{g}$.

Ước lượng: nước rơi mất khoảng $\sqrt{2 \times 0{,}45/10}$, tức \qty{0.3}{s}, nên tia nước đi được khoảng $2 \times 0{,}3 = \qty{0.6}{m}$.

*Thời gian.* Tia nước ra khỏi lỗ theo phương ngang, nên đây là cú ném ngang, như ở @sec:tdm-horizontal-launch của Tập S14. Mỗi phần tử nước rơi qua độ cao $H$, nên @eq:ffa-fall-time ở Tập S14 cho
$$ t = \sqrt{\frac{2 H}{g}} = \sqrt{\frac{2 \times \qty{0.45}{m}}{\const{g}}} = \qty{0.303}{s} . $$

*Tầm xa.* Theo @eq:tdm-range ở Tập S14, $R = v t = \qty{1.98}{m/s} \times \qty{0.303}{s} = \qty{0.60}{m}$.

Đơn vị: $\sqrt{\mathrm{m}/(\mathrm{m/s^2})} = \mathrm{s}$, và $(\mathrm{m/s}) \times \mathrm{s} = \mathrm{m}$.

Kiểm tra: với $v = \sqrt{2 g h}$ và $t = \sqrt{2H/g}$, $g$ triệt tiêu, và $R = 2\sqrt{h H} = 2\sqrt{\qty{0.20}{m} \times \qty{0.45}{m}} = \qty{0.60}{m}$. Lỗ ở sát sàn, $H = 0$, cho tầm xa bằng không.
:::

::: figure fig:flu-torricelli {fig=s15-13-torricelli width=0.8 interactive=flu-torricelli}
Chai ở @ex:flu-jet, vẽ theo tỉ lệ. Lỗ ở 0,20 m dưới mặt nước và 0,45 m trên sàn. Tia nước chạm sàn ở cách đó 0,60 m.
:::

Khi chai cạn dần, $h$ giảm, nên tia nước chậm lại và chạm sàn gần hơn. Trong hình động, bạn có thể xem tia nước ngắn dần khi mực nước hạ xuống, @fig:flu-torricelli.

## Cánh máy bay

Cánh máy bay nâng máy bay lên vì cánh làm không khí đi lệch xuống dưới. Theo định luật 3 Newton, @eq:trd-third-law ở Tập S14, không khí khi đó đẩy cánh lên [@urone2022, Section 12.2]. Dòng khí đi theo đường cong của cánh và rời cánh theo hướng chếch xuống, @fig:flu-wing. Áp suất phía trên cánh thấp hơn áp suất không khí xung quanh, còn áp suất phía dưới cánh cao hơn [@babinsky2003]. Theo một câu chuyện phổ biến, không khí phía trên cánh phải gặp lại không khí phía dưới ở mép sau. Vì thế nó phải chuyển động nhanh hơn. Câu chuyện đó sai: khói trong ống khí động cho thấy không khí phía trên cánh tới mép sau sớm hơn [@babinsky2003].

::: figure fig:flu-wing {fig=s15-13-wing width=0.9}
Không khí chảy từ bên trái qua một cánh máy bay. Các đường dòng uốn cong qua cánh và rời cánh theo hướng chếch xuống. Áp suất phía trên cánh thấp hơn và phía dưới cánh cao hơn, nên không khí đẩy cánh lên.
:::

::: check chk:flu-bernoulli
1. Nước chảy trong một ống nằm ngang với tốc độ \qty{1.0}{m/s}, rồi với \qty{3.0}{m/s} ở một phần hẹp. Áp suất ở phần hẹp thấp hơn bao nhiêu?
2. Đặt $v = 0$ ở mọi chỗ trong phương trình Bernoulli. Bạn nhận được phương trình nào của chương này?
3. Một lỗ ở \qty{0.80}{m} dưới mặt nước trong một bể rộng. Tìm tốc độ của tia nước.
4. Lỗ phải sâu gấp bao nhiêu lần để tia nước nhanh gấp đôi?
5. Nêu bốn điều kiện để phương trình Bernoulli đúng.
:::
