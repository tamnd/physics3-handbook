---
title: Kính lọc và gương
source: content/E3-optics/09-fabry-perot/03-fpi-filters-mirrors.md
source_hash: "6baed7b4"
translator: agent
reviewed_by: ""
---

Etalon cần gương phản xạ tốt và ít hấp thụ. Gương bạc hấp thụ vài phần trăm ở mỗi lần phản xạ, còn nhôm chỉ phản xạ khoảng 92 phần trăm ánh sáng nhìn thấy. @sec:fpi-many-beams đã cho thấy sự mất mát này giới hạn đỉnh. Thủy tinh và titan điôxit hầu như không hấp thụ gì, nhưng mặt trần của chúng chỉ phản xạ vài phần trăm. Làm sao một chồng lớp trong suốt lại phản xạ tốt hơn mọi kim loại? Câu trả lời lại là nhiều chùm, lần này tất cả đều cùng pha.

## Chồng lớp một phần tư bước sóng

Đặt các màng mỏng chồng lên nhau, lần lượt có chiết suất cao $n_\mathrm{H}$ và chiết suất thấp $n_\mathrm{L}$. Cho mỗi màng dày một phần tư bước sóng trong chính vật liệu làm màng, như ở @eq:ifr-quarter-wave,
$$ d_\mathrm{H} = \frac{\lambda_0}{4n_\mathrm{H}} , \qquad d_\mathrm{L} = \frac{\lambda_0}{4n_\mathrm{L}} , $$ {#eq:fpi-layers}
trong đó $\lambda_0$ là bước sóng trong chân không mà chồng lớp được thiết kế cho. Một chồng như vậy là chồng lớp một phần tư bước sóng (@fig:fpi-stack (a)).

Hãy theo ánh sáng phản xạ ở mỗi mặt phân cách, với bước sóng $\lambda_0$. Ở mặt trước, ánh sáng đi từ không khí vào chiết suất cao, nên khi phản xạ nó đổi dấu, tức pha thay đổi nửa vòng. Ở mặt kế tiếp, ánh sáng đi từ chiết suất cao sang thấp, và phản xạ không đổi dấu. Nhưng ánh sáng này đã đi qua màng thứ nhất hai lần, tức nửa bước sóng đường đi, cũng là nửa vòng. Vậy chùm phản xạ thứ hai đi ra cùng pha với chùm thứ nhất.

Mặt thứ ba đi từ chiết suất thấp sang cao, nên phản xạ ở đó đổi dấu. Ánh sáng phản xạ ở đó đã đi qua hai màng hai lần, tức một bước sóng, và một vòng trọn không thay đổi gì. Vậy nó cũng đi ra với nửa vòng, cùng pha với các chùm kia. Mọi mặt phân cách đều như vậy. Mọi chùm phản xạ cộng lại, và chồng lớp đủ nhiều lớp phản xạ gần như toàn bộ ánh sáng.

::: figure fig:fpi-stack {fig=e3-09-stack width=1}
Chồng lớp một phần tư bước sóng gồm titan điôxit, $n_\mathrm{H} = 2{,}35$, và silica, $n_\mathrm{L} = 1{,}46$, trên thủy tinh có $n_\mathrm{s} = 1{,}52$, thiết kế cho $\lambda_0 = \qty{550}{nm}$. (a) Các lớp dày \qty{58.5}{nm} và \qty{94.2}{nm}. Các chùm phản xạ ở mọi mặt phân cách đi ra cùng pha. (b) Độ phản xạ ở \qty{550}{nm} theo số cặp lớp $N$. Thủy tinh trần phản xạ 0,043, còn 1, 2, 5 và 10 cặp phản xạ 0,354; 0,675; 0,978 và 0,9998.
:::

Cộng nhiều chùm cần cẩn thận, vì mỗi chùm còn phản xạ đi lại bên trong chồng lớp. Sau đây là cách gọn để theo dõi mọi lần phản xạ.

::: derivation der:fpi-quarter (Độ phản xạ của chồng lớp một phần tư bước sóng)
Xét ánh sáng tới vuông góc. Ở mỗi mặt phẳng trong chồng lớp, trường tổng là $E$ và từ trường là $B$, cả hai đều nằm dọc mặt phẳng. Viết tỉ số của chúng là $y = cB/E$.

Sóng đi về phía trước trong vật liệu chiết suất $n$ có $cB = nE$, như ở @sec:frs-boundary. Sóng đi về phía sau có $cB = -nE$, vì từ trường chỉ theo chiều ngược lại. Vậy trong thủy tinh chỉ có sóng truyền qua, $y = n_\mathrm{s}$.

Giờ xét mặt trước, với không khí ở phía trước. Ở đó trường tới $E_\mathrm{i}$ và trường phản xạ $E_\mathrm{r}$ cộng lại, nên $E = E_\mathrm{i} + E_\mathrm{r}$ và $cB = E_\mathrm{i} - E_\mathrm{r}$. Cả $E$ và $B$ dọc theo mặt đều như nhau ở hai phía của mặt (@eq:frs-boundary). Vậy tỉ số $y$ ngay sau mặt cũng đúng ngay trước mặt. Khi đó $y = (E_\mathrm{i} - E_\mathrm{r})/(E_\mathrm{i} + E_\mathrm{r})$, giải ra được
$$ r = \frac{E_\mathrm{r}}{E_\mathrm{i}} = \frac{1 - y}{1 + y} . $$
Đây là hệ số phản xạ của một mặt trần có chiết suất $y$. Vậy dù phía sau mặt là gì, mặt cũng phản xạ như một mặt duy nhất có chiết suất $y$.

Tiếp theo xét một màng có chiết suất $n$ và độ dày $\lambda_0/(4n)$. Bên trong màng có sóng $a$ đi về phía trước và sóng $b$ đi về phía sau. Đo pha từ mặt trước của màng. Ở mặt trước, $E = a + b$ và $cB = n(a - b)$. Qua màng, mỗi sóng thêm một phần tư vòng, tức thừa số $e^{i\pi/2} = i$ với sóng đi tới và $-i$ với sóng đi lui. Vậy ở mặt sau, $E = i(a - b)$ và $cB = in(a + b)$.

So sánh hai mặt. Trường $E$ ở mặt sau bằng $i/n$ lần $cB$ ở mặt trước. Trường $cB$ ở mặt sau bằng $in$ lần $E$ ở mặt trước. Vậy các tỉ số ở mặt trước (front) và mặt sau (back) tuân theo
$$ y_\text{front} = \frac{n^2}{y_\text{back}} . $$ {#eq:fpi-quarter-rule}
Màng một phần tư bước sóng biến giá trị $y$ phía sau nó thành $n^2/y$.

Hãy dựng chồng lớp từ thủy tinh đi ra. Thủy tinh cho $y = n_\mathrm{s}$. Màng L biến giá trị này thành $n_\mathrm{L}^2/n_\mathrm{s}$, và màng H bên trên biến tiếp thành $n_\mathrm{H}^2 n_\mathrm{s}/n_\mathrm{L}^2$. Vậy mỗi cặp, với H ở ngoài, nhân $y$ với $(n_\mathrm{H}/n_\mathrm{L})^2$. Sau $N$ cặp,
$$ Y_N = n_\mathrm{s}\left(\frac{n_\mathrm{H}}{n_\mathrm{L}}\right)^{2N} , \qquad R = \left(\frac{Y_N - 1}{Y_N + 1}\right)^2 . $$ {#eq:fpi-stack}
:::

Một màng có chiết suất $n_\mathrm{c}$ trên thủy tinh cho $Y = n_\mathrm{c}^2/n_\mathrm{s}$. Khi đó @eq:fpi-stack cho lại độ phản xạ của lớp phủ, tức @eq:ifr-coating-r. Màng chiết suất thấp làm $Y$ gần 1, và mặt phản xạ ít hơn. Màng chiết suất cao ở ngoài làm $Y$ lớn, và mặt phản xạ nhiều hơn. Mỗi cặp nâng $Y$ lên cùng một thừa số. Vì vậy $1 - R$, gần bằng $4/Y_N$, giảm theo thừa số này sau mỗi cặp.

::: example ex:fpi-ten-pairs (Gương mười cặp lớp)
Chồng mười cặp lớp titan điôxit, $n_\mathrm{H} = 2{,}35$, và silica, $n_\mathrm{L} = 1{,}46$, nằm trên thủy tinh có $n_\mathrm{s} = 1{,}52$. Chồng được thiết kế cho $\lambda_0 = \qty{550}{nm}$. Tìm độ dày của mỗi màng, độ dày của cả chồng, và độ phản xạ ở \qty{550}{nm}.

*Ước lượng.* Tỉ số $n_\mathrm{H}/n_\mathrm{L}$ vào khoảng 1,6, và bình phương tỉ số khoảng 2,6. Hai mươi thừa số như vậy cho khoảng $10^4$, nên $1 - R$ cỡ vài phần $10^4$.

*Lời giải.* @eq:fpi-layers cho $d_\mathrm{H} = \qty{550}{nm}/(4 \times 2{,}35) = \qty{58.5}{nm}$ và $d_\mathrm{L} = \qty{550}{nm}/(4 \times 1{,}46) = \qty{94.2}{nm}$. Mười cặp dày $10 \times \qty{152.7}{nm} = \qty{1.53}{\micro m}$. Tỉ số là $2{,}35/1{,}46 = 1{,}6096$, và $1{,}6096^{20} = 13\,624$. Vậy @eq:fpi-stack cho
$$ Y_{10} = 1.52 \times 13\,624 = 20\,708 , \qquad R = \left(\frac{20\,707}{20\,709}\right)^2 = 0.99981 . $$

*Kiểm tra.* Với $1 - R \approx 4/Y_{10} = 1{,}9 \times 10^{-4}$, ta được cùng giá trị. Gương mất khoảng hai phần mười nghìn, ít hơn nhôm bốn mươi lần.
:::

@fig:fpi-stack (b) cho thấy độ phản xạ tăng nhanh thế nào theo số cặp. Hai cặp đã phản xạ hai phần ba ánh sáng, và năm cặp phản xạ 97,8 phần trăm. Một chồng như vậy là **gương điện môi**. Các gương laser trong phòng thí nghiệm, và các gương của LIGO, đều là những chồng lớp loại này.

## Dải chắn

Các màng chỉ dày đúng một phần tư bước sóng ở $\lambda_0$. Ở các bước sóng khác, các chùm phản xạ dần lệch pha, và chồng lớp phản xạ ít hơn. Một phép tính dài hơn, theo phương pháp của @der:fpi-quarter cho màng có độ dày bất kì, cho bề rộng của dải phản xạ cao. Theo tần số, độ rộng toàn phần của dải là
$$ \frac{\Delta\nu}{\nu_0} = \frac{4}{\pi}\arcsin\frac{n_\mathrm{H} - n_\mathrm{L}}{n_\mathrm{H} + n_\mathrm{L}} , $$ {#eq:fpi-stop-band}
với $\nu_0 = c/\lambda_0$. Dải này là dải chắn (@fig:fpi-mirror).

Với titan điôxit và silica, phân số dưới dấu arcsin là $0{,}89/3{,}81 = 0{,}234$. Arcsin của phân số này bằng 0,236, nên $\Delta\nu/\nu_0 = 0{,}300$. Dải trải từ $0{,}85\,\nu_0$ tới $1{,}15\,\nu_0$, tức từ khoảng 478 tới \qty{647}{nm} với $\lambda_0 = \qty{550}{nm}$. Thêm cặp làm mép dải dốc hơn, nhưng không làm dải rộng hơn. Chỉ độ chênh chiết suất lớn hơn mới làm được điều đó.

::: figure fig:fpi-mirror {fig=e3-09-mirror width=1 interactive=fpi-stack}
Độ phản xạ của các chồng lớp một phần tư bước sóng gồm titan điôxit và silica trên thủy tinh, thiết kế cho \qty{550}{nm}, theo bước sóng. Các đường cong được tính cho 2, 5 và 10 cặp. Dải tô bóng là dải chắn của @eq:fpi-stop-band, từ 478 tới \qty{647}{nm}. Đường nét đứt là nhôm, gần 0,92. Trong hình động, người đọc đặt số cặp và hai chiết suất.
:::

@fig:fpi-mirror cho thấy dải chắn. Trên phần lớn dải, mười cặp phản xạ hơn 99 phần trăm. Ngoài dải, độ phản xạ giảm và dao động lên xuống thành các búp phụ. Gương lục loại này cho ánh sáng đỏ và lam đi qua. Vì vậy chồng lớp có thể tách ánh sáng trắng theo màu, và nhiều máy chiếu và máy ảnh dùng cách này.

## Kính lọc giao thoa

Đặt hai gương điện môi đối diện nhau, với một lớp đệm trong suốt ở giữa. Đây là etalon dựng từ các màng, với khe chỉ dày cỡ một bước sóng. Một chồng như vậy là **kính lọc giao thoa**. Nó cho đi qua một dải hẹp quanh một bước sóng và phản xạ phần còn lại.

@fig:fpi-filter (a) cho một thiết kế cho \qty{532}{nm}, màu lục của nhiều bút laser. Mỗi gương có năm cặp và thêm một màng chiết suất cao, tổng cộng mười một màng. Giữa hai gương là lớp đệm silica dày nửa bước sóng. Cả kính lọc có 23 màng và dày khoảng \qty{1.8}{\micro m}.

Lớp đệm có $2n_\mathrm{L}d = \lambda_0$, nên kính lọc có đỉnh bậc $m = 1$ ở $\lambda_0$ (@eq:fpi-peaks). Theo @eq:fpi-stack, hai gương phản xạ khoảng 99 phần trăm. Khi đó @eq:fpi-finesse cho độ mịn gần 300. Với @eq:fpi-resolving, độ rộng của đỉnh vào khoảng $\lambda_0/(m\mathcal{F}) \approx \qty{1.7}{nm}$.

Phép tính đầy đủ ở @fig:fpi-filter (b) cho đỉnh 0,96 và độ rộng chỉ \qty{0.74}{nm}. Vì sao đỉnh hẹp hơn ước lượng? Pha của ánh sáng do chồng lớp phản xạ thay đổi theo bước sóng. Sự thay đổi này cộng thêm vào sự thay đổi pha trong lớp đệm, như khe dài hơn. Ước lượng của ta coi các gương là mỏng. Vì vậy nó cho đúng cỡ độ lớn nhưng không cho đúng độ rộng.

::: figure fig:fpi-filter {fig=e3-09-filter width=1}
Kính lọc giao thoa cho \qty{532}{nm}, tính cho 23 màng titan điôxit và silica trên thủy tinh. (a) Thiết kế: hai gương, mỗi gương mười một màng, và giữa chúng là lớp đệm silica dày nửa bước sóng. (b) Độ truyền qua từ 420 tới \qty{680}{nm}: một đỉnh hẹp trong dải chắn, và các búp phụ bên ngoài dải. (c) Đỉnh vẽ rộng ra: nó cho đi qua 96 phần trăm và rộng \qty{0.74}{nm}. Đỉnh nét đứt là cùng kính lọc nghiêng $10^\circ$, làm đỉnh dời tới \qty{529.1}{nm}.
:::

Ngoài dải chắn, các gương không còn tác dụng, và kính lọc cho nhiều ánh sáng đi qua, như @fig:fpi-filter (b) cho thấy. Vì vậy kính lọc thật có thêm phần thứ hai để chặn các dải bên này. Phần đó thường là thủy tinh màu, hoặc một chồng lớp có dải chắn rộng.

Đỉnh cũng dịch theo góc. @eq:fpi-delta có thừa số $\cos\theta$, nên tia xiên gặp mỗi màng với pha ngắn hơn. Đỉnh dời về phía bước sóng ngắn hơn. Nghiêng $10^\circ$ làm đỉnh dời \qty{2.9}{nm}, gấp bốn lần độ rộng đỉnh. Vì vậy kính lọc phải đặt vuông góc với chùm, và nghiêng nhẹ có thể dùng để chỉnh nó.

## Màu của loài cánh cứng

Nhiều loài cánh cứng có màu lục hoặc vàng óng, và màu của chúng thay đổi khi ta xoay chúng. Vỏ của chúng không chứa sắc tố lục nào. Dưới kính hiển vi điện tử, lớp ngoài của vỏ có nhiều lớp mỏng, lần lượt có chiết suất hơi khác nhau. Họ bọ cánh cứng Buprestidae là một trường hợp được nghiên cứu kĩ [@seago2009]. Màu đến từ các phản xạ của một chồng lớp một phần tư bước sóng.

Xét một mô hình đơn giản gồm mười cặp lớp, với chiết suất 1,7 và 1,5, thiết kế cho \qty{530}{nm}. @eq:fpi-stack cho độ phản xạ 0,81 ở bước sóng này. Độ chênh chiết suất nhỏ, nên @eq:fpi-stop-band cho dải chắn hẹp, tám phần trăm của tần số. Đỉnh tính được ở @fig:fpi-beetle (b) rộng \qty{70}{nm}, một màu lục thuần.

::: figure fig:fpi-beetle {fig=e3-09-beetle width=1}
Màu của loài cánh cứng như một chồng lớp một phần tư bước sóng. (a) Mặt cắt qua vỏ ngoài: các lớp mỏng của hai chiết suất xen kẽ, trên phần thân sẫm màu hơn ở dưới. (b) Độ phản xạ của mô hình mười cặp với chiết suất 1,7 và 1,5 trên nền 1,56, thiết kế cho \qty{530}{nm}. Khi tới vuông góc, đỉnh bằng 0,81 ở \qty{530}{nm} và rộng \qty{70}{nm}. Ở $45^\circ$, với ánh sáng không phân cực, đỉnh dời tới \qty{475}{nm} và giảm còn 0,76.
:::

Nhìn xiên, các lớp hoạt động như kính lọc bị nghiêng. Ở $45^\circ$, mô hình phản xạ mạnh nhất ở \qty{475}{nm}, nên màu lục chuyển thành lam. Sự đổi màu theo góc này gọi là ánh ngũ sắc. Nó giúp phân biệt chồng lớp với sắc tố, vì màu của sắc tố giữ nguyên ở mọi góc. Sắc tố hấp thụ các màu mà nó không gửi trở lại. Còn chồng lớp cho các màu đó đi qua, vào phần thân sẫm màu bên dưới.

::: check chk:fpi-filters-mirrors
1. Tìm độ dày của màng silica một phần tư bước sóng, $n = 1{,}46$, cho ánh sáng hồng ngoại \qty{1064}{nm}.
2. Tìm $Y_3$ và độ phản xạ của ba cặp titan điôxit và silica trên thủy tinh, với các chiết suất ở @ex:fpi-ten-pairs.
3. Gương điện môi cho \qty{550}{nm} phản xạ 99,98 phần trăm ánh sáng lục. Hãy giải thích vì sao nó phản xạ ánh sáng \qty{750}{nm} ít hơn nhiều.
4. Kính lọc giao thoa bị nghiêng khỏi phương vuông góc với chùm. Đỉnh dời về phía bước sóng dài hơn hay ngắn hơn?
5. Hãy giải thích cách phân biệt màu của vỏ cánh cứng với màu của sơn lục bằng cách xoay cả hai.
:::
