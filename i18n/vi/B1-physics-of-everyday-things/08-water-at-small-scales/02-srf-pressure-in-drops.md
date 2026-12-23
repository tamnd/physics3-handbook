---
title: Áp suất trong giọt và bong bóng
source: content/B1-physics-of-everyday-things/08-water-at-small-scales/02-srf-pressure-in-drops.md
source_hash: "ee9a4a21"
translator: agent
reviewed_by: ""
---

Thổi một bong bóng xà phòng ở đầu một ống hút, rồi rời ống hút khỏi môi và giữ đầu hở của nó gần má. Bạn thấy một làn gió nhẹ, và bong bóng co lại cho tới khi chỉ còn một màng phẳng căng ngang đầu ống. Không ai bóp bong bóng cả. Chính mặt ngoài của nó bóp. Để đẩy được không khí ra, mặt ngoài phải giữ không khí bên trong ở áp suất cao hơn áp suất của căn phòng. Áp suất thêm này lớn bao nhiêu, và vì sao nó quan trọng với giọt nhỏ hơn nhiều so với giọt lớn?

## Sự cân bằng của nửa giọt nước

Lấy một giọt nước bán kính $R$, đủ nhỏ để là một hình cầu. Hãy tưởng tượng cắt nó theo một mặt phẳng qua tâm, và xét các lực lên nửa trên (@fig:srf-half-drop). Nước bên trong ở áp suất $p_\mathrm{in}$, còn không khí bên ngoài ở $p_\mathrm{out}$. Trên mặt cong phía ngoài, không khí đẩy vào trong. Trên mặt phẳng của vết cắt, nửa dưới đẩy lên với $p_\mathrm{in}$.

::: figure fig:srf-half-drop {fig=b1-08-half-drop width=0.7}
Nửa trên của một giọt nước bán kính $R$. Độ chênh áp suất $\Delta p = p_\mathrm{in} - p_\mathrm{out}$ đẩy nó lên trên diện tích phẳng $\pi R^2$ của vết cắt. Mặt ngoài kéo nó xuống dọc theo đường tròn của vết cắt, với $\gamma$ trên mỗi mét của độ dài $2\pi R$. Hai lực cân bằng nhau.
:::

Một áp suất như nhau trên khắp một mặt kín không cho lực tổng hợp nào. Vậy lực đẩy của không khí lên mặt cong, cộng lại, bằng một lực đẩy $p_\mathrm{out}\,\pi R^2$ hướng xuống trên mặt phẳng. Phần còn lại là độ chênh $\Delta p = p_\mathrm{in} - p_\mathrm{out}$ trên diện tích phẳng. Nó đẩy nửa trên lên với lực $\Delta p\,\pi R^2$. Mặt ngoài giữ hai nửa lại với nhau. Dọc theo đường tròn của vết cắt, dài $2\pi R$, nó kéo nửa trên xuống với $\gamma$ trên mỗi mét. Nửa giọt đứng yên, nên $\Delta p\,\pi R^2 = 2\pi R\,\gamma$, và
$$ \Delta p = \frac{2\gamma}{R} . $$ {#eq:srf-laplace}

::: definition def:srf-laplace-pressure (Áp suất Laplace)
**Áp suất Laplace** là độ chênh áp suất qua một mặt cong của chất lỏng. Áp suất cao hơn ở phía lõm, phía có tâm của mặt cong. Với một hình cầu bán kính $R$, nó là $\Delta p = 2\gamma/R$, như trong @eq:srf-laplace.
:::

Một bong bóng xà phòng khác một giọt nước ở một điểm: màng của nó có hai mặt sát nhau, một mặt phía ngoài và một mặt phía trong. Mỗi mặt cho độ chênh $2\gamma/R$, nên áp suất của không khí bên trong bong bóng cao hơn bên ngoài một lượng
$$ \Delta p = \frac{4\gamma}{R} . $$ {#eq:srf-bubble}
Young năm 1805 và Laplace năm 1806 đã tìm ra định luật này cho mọi mặt cong [@young1805; @laplace1806]. Một mặt cong với bán kính $R_1$ theo một chiều và $R_2$ theo chiều kia cho $\gamma(1/R_1 + 1/R_2)$, bằng $2\gamma/R$ với một hình cầu.

::: example ex:srf-drop-bubble (Một giọt nước và một bong bóng)
Hãy tìm độ chênh áp suất qua mặt ngoài của một giọt nước bán kính $\qty{1.0}{mm}$ ở $\qty{20}{°C}$. Rồi tìm độ chênh bên trong một bong bóng xà phòng bán kính $\qty{1.0}{cm}$ với $\gamma = \qty{0.0370}{N/m}$.

*Ước lượng.* Với giọt nước, $\gamma/R$ là vài phần trăm niutơn trên mỗi mét chia cho một phần nghìn mét. Tức là vài chục pascal. Thừa số 2 làm nó thành khoảng một trăm.

*Lời giải.* Theo @eq:srf-laplace, giọt nước có
$$ \Delta p = \frac{2 \times \qty{0.0727}{N/m}}{\qty{1.0e-3}{m}} = \qty{145}{Pa} . $$
Theo @eq:srf-bubble, bong bóng có
$$ \Delta p = \frac{4 \times \qty{0.0370}{N/m}}{\qty{0.010}{m}} = \qty{14.8}{Pa} . $$

*Kiểm tra.* Độ chênh trong giọt nước bằng áp suất dưới $\qty{1.48}{cm}$ nước, và độ chênh trong bong bóng nhỏ hơn khoảng mười lần. Cả hai đều rất nhỏ so với áp suất không khí, $\const{atm}$. Vậy mà $\qty{14.8}{Pa}$ này đủ đẩy ra làn gió mà bạn cảm thấy từ ống hút.
:::

Độ chênh tăng như $1/R$, nên các giọt nhỏ bị bóp mạnh. Một giọt sương mù bán kính $\qty{10}{µm}$ có độ chênh $\qty{14.5}{kPa}$, bằng một phần bảy atmôtphe. Một bọt hơi nước bán kính một micrômét cần thêm khoảng một atmôtphe bên trong để không bị bóp xẹp. Vì thế nước sôi cần những vết xước và hạt bụi để bắt đầu tạo bọt (@sec:bol-boiling-point).

## Hai bong bóng nối với nhau

Thổi hai bong bóng xà phòng có kích thước khác nhau ở hai đầu của một ống, với một van ở giữa. Rồi mở van. Bạn có thể nghĩ không khí sẽ chảy cho tới khi hai bong bóng bằng nhau. Điều ngược lại xảy ra. Bong bóng nhỏ co lại, còn bong bóng lớn phồng thêm (@fig:srf-two-bubbles).

::: figure fig:srf-two-bubbles {fig=b1-08-two-bubbles width=0.85 interactive=srf-bubbles}
Hai bong bóng xà phòng ở hai đầu một ống. Trước: bán kính $\qty{1}{cm}$ và $\qty{2}{cm}$, với độ chênh áp suất $\qty{14.8}{Pa}$ và $\qty{7.4}{Pa}$ theo @eq:srf-bubble, với $\gamma = \qty{0.0370}{N/m}$. Mũi tên chỉ không khí chảy từ bong bóng nhỏ sang bong bóng lớn khi van mở. Sau: bong bóng nhỏ đã thành một chỏm dẹt, cong với cùng bán kính như bong bóng lớn. Trong hình động, các thanh trượt đặt hai bán kính, và mũi tên chỉ từ bong bóng nhỏ hơn sang bong bóng lớn hơn.
:::

@eq:srf-bubble giải thích điều này. Bong bóng $\qty{1}{cm}$ có độ chênh $\qty{14.8}{Pa}$, còn bong bóng $\qty{2}{cm}$ chỉ có $\qty{7.4}{Pa}$. Không khí chảy từ áp suất cao sang áp suất thấp, nên nó rời bong bóng nhỏ. Khi bong bóng nhỏ mất không khí, bán kính của nó giảm và áp suất của nó còn tăng thêm, nên nó xẹp nhanh hơn. Dòng chảy chỉ dừng khi bong bóng nhỏ đã co lại thành một chỏm ở đầu ống của nó. Lúc ấy chỏm cong với cùng bán kính như bong bóng lớn. Khi đó hai áp suất bằng nhau.

Cùng sự mất ổn định ấy rình rập mọi nhóm túi nhỏ dùng chung không khí. Phổi của bạn chứa hàng triệu túi khí nhỏ xíu được lót một màng nước, và các túi nhỏ lẽ ra sẽ xẹp vào các túi lớn. Một chất giống xà phòng do chính phổi tạo ra làm giảm sức căng mặt ngoài của màng, giảm nhiều hơn ở túi nhỏ, và giữ cho mọi túi đều mở.

## Trọng lực chống lại mặt ngoài

Vì sao giọt nhỏ thì tròn còn vũng lớn thì phẳng? Hai áp suất tranh nhau trong một giọt nước nằm trên bàn. Mặt ngoài bóp với áp suất Laplace $2\gamma/R$, và nó cố làm giọt thành hình cầu. Trọng lực thêm áp suất $\rho g h$ ở độ sâu $h$ dưới đỉnh giọt, và nó cố dàn nước ra phẳng. Với một giọt kích thước $R$, áp suất thứ nhất đi như $1/R$, còn áp suất thứ hai đi như $R$. Chúng cùng cỡ khi $R^2$ cỡ $\gamma/(\rho g)$. Điều này đặt ra một độ dài.

::: definition def:srf-capillary-length (Độ dài mao dẫn)
**Độ dài mao dẫn** của một chất lỏng có khối lượng riêng $\rho$ và sức căng mặt ngoài $\gamma$ là
$$ \ell_\mathrm{c} = \sqrt{\frac{\gamma}{\rho g}} . $$ {#eq:srf-capillary-length}
Những giọt nhỏ hơn nhiều so với $\ell_\mathrm{c}$ do mặt ngoài tạo hình và gần như tròn. Những giọt lớn hơn nhiều so với $\ell_\mathrm{c}$ do trọng lực tạo hình và nằm phẳng.
:::

::: example ex:srf-capillary-lengths (Nước và thủy ngân)
Hãy tìm độ dài mao dẫn của nước ở $\qty{20}{°C}$, với $\rho = \qty{998.2}{kg/m^3}$, và của thủy ngân, với $\rho = \qty{13600}{kg/m^3}$ và $\gamma = \qty{0.465}{N/m}$.

*Ước lượng.* Với nước, $\gamma/(\rho g)$ vào khoảng $0{,}07/10^4 = \qty{7e-6}{m^2}$. Căn bậc hai của nó nằm giữa 2 và 3 milimét.

*Lời giải.* Theo @eq:srf-capillary-length, với nước
$$ \ell_\mathrm{c} = \sqrt{\frac{\qty{0.0727}{N/m}}{\qty{998.2}{kg/m^3} \times \qty{9.81}{m/s^2}}} = \qty{2.72e-3}{m} = \qty{2.72}{mm} , $$
và với thủy ngân
$$ \ell_\mathrm{c} = \sqrt{\frac{\qty{0.465}{N/m}}{\qty{13600}{kg/m^3} \times \qty{9.81}{m/s^2}}} = \qty{1.87}{mm} . $$

*Kiểm tra.* Thủy ngân kéo mạnh gấp 6,4 lần nước, nhưng nó đặc gấp 13,6 lần, nên độ dài mao dẫn của nó ngắn hơn. Một giọt thủy ngân $\qty{2}{mm}$ đã bị xệ.
:::

Một giọt lệch khỏi hình tròn bao nhiêu tùy vào bình phương của tỉ số giữa kích thước của nó và $\ell_\mathrm{c}$. Một giọt nước bán kính $\qty{0.1}{mm}$ có $(R/\ell_\mathrm{c})^2 = 0{,}0013$, và trọng lượng làm hình dạng của nó thay đổi khoảng một phần mười phần trăm. Ở $\qty{1}{mm}$ tỉ số là 0,13, và giọt hơi dẹt. Ở $\qty{1}{cm}$ tỉ số là 13, và trọng lực đã thắng. @fig:srf-drop-size cho thấy cả dải ấy.

::: figure fig:srf-drop-size {fig=b1-08-drop-size width=1 interactive=srf-drop-size}
Các giọt nước trên sáp, từ một hạt bán kính $\qty{0.1}{mm}$ đến một vũng rộng $\qty{10}{cm}$. Mỗi ô có thang đo riêng. Độ dài mao dẫn $\ell_\mathrm{c} = \qty{2.72}{mm}$ được đánh dấu. Những giọt nhỏ hơn hẳn $\ell_\mathrm{c}$ thì tròn, những giọt gần cỡ nó thì xệ, và những giọt lớn hơn hẳn nó là những vũng phẳng có cùng một độ dày. Trong hình động, một thanh trượt đặt bán kính của giọt từ $\qty{0.1}{mm}$ đến $\qty{10}{cm}$, và hình dạng đổi từ tròn sang dẹt.
:::

Một vũng nước rộng hơn nhiều so với $\ell_\mathrm{c}$ không dày lên khi bạn đổ thêm nước. Nó loang rộng ra, và độ dày của nó vẫn chỉ vài milimét. Ở mép vũng, mặt nước cong xuống với bán kính gần $\ell_\mathrm{c}$, nên độ dày của nó là một bội nhỏ của $\ell_\mathrm{c}$, như @sec:srf-capillary-rise sẽ tìm ra. Trọng lực cũng đặt ra thang này. Trên Mặt Trăng, nơi $g$ bằng một phần sáu của ta, độ dài mao dẫn của nước là $\qty{6.71}{mm}$, và các giọt vẫn tròn tới kích thước lớn hơn. Trong một trạm vũ trụ, giọt nước cỡ nào cũng trôi lơ lửng thành những quả cầu.

::: check chk:srf-pressure-in-drops
1. Hãy tìm áp suất Laplace trong một giọt nước bán kính $\qty{0.50}{mm}$ ở $\qty{20}{°C}$.
2. Hai bong bóng xà phòng bán kính $\qty{2}{cm}$ và $\qty{5}{cm}$ được nối với nhau. Bong bóng nào phồng lên, và lúc đầu độ chênh áp suất trong mỗi bong bóng là bao nhiêu, với $\gamma = \qty{0.0370}{N/m}$?
3. Theo @eq:srf-capillary-length, nước nóng có độ dài mao dẫn dài hơn hay ngắn hơn nước lạnh? Dùng @tbl:srf-gamma và coi khối lượng riêng như nhau.
:::
