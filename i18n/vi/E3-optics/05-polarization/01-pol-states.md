---
title: Các trạng thái phân cực
source: content/E3-optics/05-polarization/01-pol-states.md
source_hash: "2006d343"
translator: agent
reviewed_by: ""
---

Kính phân cực, tinh thể hay màn hình đều có thể thay đổi sự phân cực của ánh sáng. Để theo dõi sự thay đổi đó, ba chữ của E1 là thẳng, tròn và elip chưa đủ. Ta cần vài con số xác định trạng thái, và một quy tắc cho chiều quay của trường.

## Đầu mút của trường

Xét sóng phẳng có một tần số, truyền theo $+z$ về phía người nhận. Trường của sóng nằm trong mặt phẳng chứa $x$ và $y$, và có hai thành phần:
$$ E_x = E_{0x}\cos(\omega t - kz) , \qquad E_y = E_{0y}\cos(\omega t - kz + \delta) . $$ {#eq:pol-components}
Ba con số xác định trạng thái: hai biên độ $E_{0x} \ge 0$ và $E_{0y} \ge 0$, và độ lệch pha $\delta$. Đó là lượng mà thành phần $y$ sớm pha hơn thành phần $x$. Một pha chung của cả hai thành phần chỉ dời gốc thời gian. E1 đặt độ lệch pha trong $\cos(kz - \omega t + \delta)$, cách viết này mô tả cùng ánh sáng đó với $\delta$ trái dấu.

Tại một điểm, chẳng hạn $z = 0$, đầu mút của $\mathbf{E}$ đi hết một đường kín trong mỗi chu kì. Không mắt hay cảm biến nào theo kịp đầu mút, vì chu kì của ánh sáng nhìn thấy chỉ khoảng \qty{2}{fs}. Chúng chỉ thấy tác dụng của đường đi ấy, là một đoạn thẳng, một đường tròn hay một elip (@fig:pol-states).

::: figure fig:pol-states {fig=e3-05-states width=1}
Đường đi của đầu mút $\mathbf{E}$ tại một điểm, do người nhận thấy, với ánh sáng đi ra khỏi trang giấy về phía người đọc. Trục $x$ hướng sang phải và trục $y$ hướng lên. Dấu chấm đánh dấu đầu mút lúc $t = 0$, và mũi tên cho chiều quay. (a) Ánh sáng phân cực thẳng ở $30^\circ$, với $\delta = 0$. (b) Ánh sáng phân cực tròn phải, $E_{0x} = E_{0y}$ và $\delta = +90^\circ$: đầu mút quay theo chiều kim đồng hồ. (c) Ánh sáng phân cực tròn trái, $\delta = -90^\circ$: đầu mút quay ngược chiều kim đồng hồ. (d) Ánh sáng phân cực elip với $E_{0y} = 0{,}6\,E_{0x}$ và $\delta = +60^\circ$. Hình chữ nhật nét đứt có các cạnh $2E_{0x}$ và $2E_{0y}$.
:::

## Ánh sáng phân cực thẳng

Với $\delta = 0$, hai thành phần dao động cùng pha, và $\mathbf{E} = (E_{0x},\ E_{0y})\cos(\omega t - kz)$. Trường dao động qua lại dọc theo đường thẳng cố định, hợp với trục $x$ góc $\theta$ với $\tan\theta = E_{0y}/E_{0x}$. Với $\delta = 180^\circ$, đường thẳng nằm ở góc $-\theta$. Ánh sáng như vậy có **phân cực thẳng**, và đường thẳng đó là hướng phân cực của ánh sáng.

Độ rọi năng lượng của sóng bằng tổng độ rọi năng lượng của hai thành phần, $I = \tfrac12 c\varepsilon_0 (E_{0x}^2 + E_{0y}^2)$, theo @eq:lit-irradiance. Vậy ở ánh sáng phân cực thẳng góc $\theta$, thành phần $x$ mang tỉ lệ $\cos^2\theta$ của độ rọi năng lượng. Thành phần $y$ mang tỉ lệ $\sin^2\theta$. Ánh sáng ở $30^\circ$ có ba phần tư công suất nằm trong thành phần $x$.

## Ánh sáng phân cực tròn

Giờ cho hai thành phần có cùng biên độ, $E_{0x} = E_{0y} = E_0$, và $\delta = +90^\circ$. Tại $z = 0$,
$$ E_x = E_0\cos\omega t , \qquad E_y = E_0\cos(\omega t + 90^\circ) = -E_0\sin\omega t . $$
Độ dài của $\mathbf{E}$ luôn bằng $E_0$, còn hướng của trường quay với tốc độ góc $\omega$. Lúc $t = 0$, đầu mút nằm trên trục $+x$, và một phần tư chu kì sau, nó nằm trên trục $-y$. Người nhận thấy đầu mút quay theo chiều kim đồng hồ. Ánh sáng như vậy có **phân cực tròn**, và với $\delta = -90^\circ$, đầu mút quay theo chiều ngược lại.

Trong hai chiều quay, chiều nào là phải và chiều nào là trái? Sách này gọi tên chiều quay theo cách người nhận thấy khi nhìn ngược vào chùm sáng. Nếu đầu mút quay theo chiều kim đồng hồ, ánh sáng là phân cực tròn phải. Nếu đầu mút quay ngược chiều kim đồng hồ, ánh sáng là phân cực tròn trái. Vậy $\delta = +90^\circ$ cho ánh sáng phân cực tròn phải, và $\delta = -90^\circ$ cho ánh sáng phân cực tròn trái. Các kĩ sư gọi tên theo cách ngược lại, dùng bàn tay phải có ngón cái dọc theo chùm sáng. Sóng tròn tay phải của họ là ánh sáng phân cực tròn trái của ta. Vì vậy, hãy luôn nói rõ bạn dùng quy tắc nào.

Cách gọi tên này có lí do mà bạn thấy được trong không gian. Tại một thời điểm, các đầu mút của $\mathbf{E}$ dọc theo chùm sáng nằm trên một đường xoắn ốc (@fig:pol-handedness). Với ánh sáng phân cực tròn phải, đường xoắn ốc này xoắn như ren phải, giống cái mở nút chai thông thường. Đường xoắn ốc chuyển động dọc theo chùm sáng mà không quay. Tại một điểm cố định, người nhận thấy đầu mút quay theo chiều kim đồng hồ (@exr:pol-helix).

::: figure fig:pol-handedness {fig=e3-05-handedness width=1}
Ánh sáng phân cực tròn phải. (a) Trường tại một thời điểm, ở các điểm dọc theo chùm sáng. Đầu các mũi tên nằm trên đường xoắn ốc phải có bán kính $E_0$ và bước $\lambda$. (b) Người nhận nhìn ngược vào chùm sáng. Khi đường xoắn ốc tiến về phía người nhận mà không quay, trường tại chỗ người nhận quay theo chiều kim đồng hồ.
:::

## Ánh sáng phân cực elip

Với mọi giá trị khác của các biên độ và của $\delta$, đầu mút đi vòng trên một elip. Elip nằm vừa trong hình chữ nhật có các cạnh $2E_{0x}$ và $2E_{0y}$, và tiếp xúc với cả bốn cạnh. Ánh sáng như vậy có **phân cực elip**, và ánh sáng phân cực thẳng hay tròn là các trường hợp riêng. Dấu của $\sin\delta$ cho chiều quay. Với $0 < \delta < 180^\circ$, đầu mút quay theo chiều kim đồng hồ và ánh sáng là phân cực elip phải. Với $-180^\circ < \delta < 0$, ánh sáng là phân cực elip trái (@exr:pol-ellipse-read).

Elip nằm nghiêng. Trục lớn của elip hợp với trục $x$ góc $\psi$, với
$$ \tan 2\psi = \frac{2E_{0x}E_{0y}\cos\delta}{E_{0x}^2 - E_{0y}^2} . $$ {#eq:pol-tilt}
Với $\delta = \pm 90^\circ$, độ nghiêng bằng không, nên các trục của elip nằm dọc theo $x$ và $y$. Với $E_{0x} = E_{0y}$, vế phải có mẫu số bằng không, nên $2\psi = \pm 90^\circ$, và trục lớn nằm ở $45^\circ$ hoặc $-45^\circ$.

::: example ex:pol-identify (Đọc một trạng thái)
Một sóng có $E_x = (\qty{3.0}{V/m})\cos(\omega t - kz)$ và $E_y = (\qty{3.0}{V/m})\cos(\omega t - kz - 90^\circ)$. Mô tả sự phân cực của sóng, và tìm độ rọi năng lượng của sóng.

*Ước lượng.* Hai biên độ bằng nhau và hai thành phần lệch nhau một phần tư chu kì, nên ánh sáng phân cực tròn.

*Lời giải.* $E_{0x} = E_{0y} = \qty{3.0}{V/m}$ và $\delta = -90^\circ$. Ánh sáng phân cực tròn, và vì $\delta < 0$ nên đó là phân cực tròn trái. Người nhận thấy đầu mút quay ngược chiều kim đồng hồ. Độ rọi năng lượng là $\tfrac12 c\varepsilon_0 (3{,}0^2 + 3{,}0^2) = \tfrac12 \times 2{,}998 \times 10^8 \times 8{,}854 \times 10^{-12} \times 18 = \qty{0.024}{W/m^2}$.

*Kiểm tra.* Tại $z = 0$ và $t = 0$, trường là $(3{,}0,\ 0)$, và một phần tư chu kì sau, trường là $(0,\ 3{,}0)$. Đầu mút đi từ $+x$ tới $+y$, tức là ngược chiều kim đồng hồ.
:::

## Ánh sáng không phân cực và ánh sáng phân cực một phần

Ánh sáng của Mặt Trời và của ngọn đèn đến từ một số rất lớn nguyên tử. Mỗi nguyên tử phát ra những đoàn sóng ngắn, mỗi đoàn có trạng thái và pha riêng. Tổng của chúng đổi trạng thái ngẫu nhiên nhiều lần trong một picô giây. Trong thời gian đo của bất kì cảm biến nào, mọi hướng vuông góc với chùm sáng đều nhận phần công suất như nhau. Ánh sáng như vậy gọi là **ánh sáng không phân cực**. Ánh sáng này có trường mạnh như trường của ánh sáng phân cực, nhưng trạng thái không giữ yên đủ lâu để có ý nghĩa.

Phần lớn ánh sáng quanh ta là hỗn hợp, gồm phần không phân cực và phần phân cực. Ánh sáng từ bầu trời xanh và ánh chói trên mặt hồ phân cực một phần theo cách này. Làm sao một cảm biến đo được hỗn hợp này? Hãy xoay kính phân cực trước cảm biến, và ghi lại độ rọi năng lượng lớn nhất và nhỏ nhất. Với hỗn hợp có phần phân cực là phân cực thẳng, độ phân cực là
$$ P = \frac{I_\mathrm{max} - I_\mathrm{min}}{I_\mathrm{max} + I_\mathrm{min}} . $$ {#eq:pol-degree}
Độ phân cực bằng 0 với ánh sáng không phân cực và bằng 1 với ánh sáng phân cực thẳng. Trên bầu trời quang, cách Mặt Trời $90^\circ$, Pust và Shaw đo được tới $P = 0{,}66$ ở \qty{450}{nm} [@pust2008].

::: check chk:pol-states
1. Một sóng có $E_{0x} = 0$ và $E_{0y} = \qty{5}{V/m}$. Mô tả sự phân cực của sóng.
2. Ánh sáng phân cực thẳng ở góc $60^\circ$ so với trục $x$. Bao nhiêu phần độ rọi năng lượng nằm trong thành phần $x$?
3. Một sóng có $E_{0x} = E_{0y}$ và $\delta = +90^\circ$. Người nhận thấy đầu mút quay theo chiều kim đồng hồ hay ngược chiều kim đồng hồ, và sách này gọi sóng đó là gì?
4. Kính phân cực quay trước cảm biến cho các số đọc từ \qty{20}{lx} tới \qty{60}{lx}. Tìm độ phân cực.
:::
