---
title: Đo lần nảy
source: content/B1-physics-of-everyday-things/03-bounces-and-collisions/01-bnc-measuring-e.md
source_hash: "8c6d1e57"
translator: agent
reviewed_by: ""
---

Mỗi môn bóng đều quy định quả bóng của nó được nảy tốt tới mức nào. Luật không dùng từ phục hồi. Luật đưa ra một phép thử thả rơi: thả quả bóng từ một độ cao cố định xuống một mặt cố định, và lần nảy phải đạt một độ cao trong một khoảng. Trong mục này chúng ta biến các phép thử này thành các giá trị của hệ số phục hồi $e$ của M1. Chúng ta tìm độ bất định của $e$ từ một độ cao đo được, và chúng ta thấy rằng không khí làm thay đổi kết quả đối với một quả bóng nhẹ.

## Các phép thử thả rơi của bốn môn thể thao

M1 định nghĩa $e$ là tỉ số giữa tốc độ tách ra và tốc độ lại gần. Với một quả bóng rơi xuống một sàn cố định, khi không có không khí, tốc độ tại sàn là $\sqrt{2gh_0}$ và độ cao nảy lên sau lần nảy là $h_1 = e^2 h_0$, nên $e = \sqrt{h_1/h_0}$ theo @eq:e-from-heights. Bảng cho các phép thử thả rơi của bốn môn thể thao và khoảng giá trị của $e$ mà mỗi phép thử cho phép theo quy tắc này.

| Bóng | Độ cao thả | Mặt | Độ nảy cho phép | Khoảng của $e$ | Nguồn |
| --- | --- | --- | --- | --- | --- |
| quần vợt | 254 cm | bê tông | 134,62 tới 147,32 cm | 0,728 tới 0,762 | [@itf2024] |
| bóng bàn | 305 mm | khối thép | 240 tới 260 mm | 0,887 tới 0,923 | [@ittf2014t3] |
| bóng rổ | 1800 mm | sàn thi đấu | 1035 tới 1085 mm | 0,758 tới 0,776 | [@fiba2024] |
| bóng quần, 23 °C | 254 cm | không nêu | ít nhất 12 % | ít nhất 0,346 | [@wsf2021squashball] |
| bóng quần, 45 °C | 254 cm | không nêu | 25 tới 30 % | 0,500 tới 0,548 | [@wsf2021squashball] |

Quy định của bóng quần là cho quả bóng có hai chấm vàng, quả bóng của các vận động viên hàng đầu, và nó cho độ nảy dưới dạng phần trăm của độ cao thả. Mỗi độ cao trong bảng được đo từ sàn tới đáy của quả bóng. @fig:bnc-ball-rules vẽ các khoảng trên một trục.

::: figure fig:bnc-ball-rules {fig=b1-03-ball-rules width=0.9}
Khoảng của hệ số phục hồi $e$ mà phép thử thả rơi của mỗi môn thể thao cho phép, từ @eq:e-from-heights khi không có không khí. Quả bóng quần ở \qty{23}{°C} chỉ có một giới hạn dưới, được vẽ bằng một mũi tên. Cùng quả bóng quần đó ở \qty{45}{°C} phải nằm trong một dải cao hơn hẳn.
:::

Có ba điều trong bảng cần được bàn thêm.

Thứ nhất, $e$ không phải là một tính chất của riêng quả bóng. Nó thuộc về cặp quả bóng và mặt nảy. Một quả bóng quần vợt trên bê tông giữ lại nhiều năng lượng hơn chính quả bóng đó trên một mặt sân mềm, vì mặt sân cũng biến dạng và không trả lại hết năng lượng của nó. Vì lí do này mỗi quy định đều nêu mặt nảy của nó. Một quả bóng bàn được thử trên một khối thép, gần như không biến dạng, nên phép thử đo quả bóng.

Thứ hai, phần động năng mà một quả bóng giữ lại là $e^2 = h_1/h_0$, tỉ số của các độ cao. Một quả bóng bàn đạt phép thử giữ lại $79$ tới $85$ phần trăm năng lượng của nó ở một lần nảy. Một quả bóng quần vợt giữ lại $53$ tới $58$ phần trăm. Một quả bóng quần lạnh có thể chỉ giữ lại $12$ phần trăm, và quy định không yêu cầu gì hơn. Phần còn lại đi đâu là chủ đề của @sec:bnc-where-energy-goes.

Thứ ba, quy định của bóng quần có hai nhiệt độ, và quả bóng ấm phải nảy cao khoảng gấp đôi quả bóng lạnh. Không quả bóng nào khác trong bảng có một quy định như vậy. Một quả bóng quần được làm để chậm khi nó lạnh, và người chơi làm ấm nó bằng cách đánh nó trước một trận đấu. @sec:bnc-where-energy-goes giải thích vì sao nhiệt độ của nó quan trọng đến thế.

## Độ bất định của e từ hai độ cao

Trong một phép thử thả rơi bạn đọc hai độ cao, $h_0$ và $h_1$, và mỗi độ cao có một độ bất định. Độ cao thả được đặt bằng một cây thước và được biết rõ. Đỉnh của lần nảy chỉ kéo dài một khoảnh khắc, và một khung hình video hoặc mắt tìm ra nó với một sai số lớn hơn. Nếu hai số đọc có các sai số độc lập $\sigma_0$ và $\sigma_1$, quy tắc cho một tích các luỹ thừa trong M1 cho, với $e = (h_1/h_0)^{1/2}$,
$$ \frac{\sigma_e}{e} = \frac12\,\sqrt{\left(\frac{\sigma_1}{h_1}\right)^2 + \left(\frac{\sigma_0}{h_0}\right)^2} . $$ {#eq:bnc-e-heights-unc}

Thừa số $\frac12$ đến từ căn bậc hai: một sai số tương đối $2$ phần trăm của tỉ số các độ cao cho $1$ phần trăm của $e$. Một thước dây đọc dài hơn $1$ phần trăm làm cả hai độ cao lớn hơn $1$ phần trăm, và sai số triệt tiêu trong tỉ số. Một sai số thang đo như vậy là chung cho cả hai số đọc, nên nó không đi vào @eq:bnc-e-heights-unc. Chỉ có các sai số khi đọc mỗi độ cao đi vào, và chúng độc lập.

## Không khí trong phép thử thả rơi

@eq:e-from-heights bỏ qua không khí. Với một quả bóng nhỏ và nặng, điều này ít ảnh hưởng, nhưng một quả bóng bàn thì nhẹ và lớn. Tốc độ giới hạn của nó chỉ là $v_t = \qty{8.38}{m/s}$ (@sec:kck-flight-without-air), nên trên đường rơi nó tới sàn chậm hơn $\sqrt{2gh_0}$, và trên đường lên nó dừng thấp hơn $v^2/(2g)$. Cả hai hiệu ứng làm lần nảy trông kém hơn thực tế.

::: derivation der:bnc-drag-drop (Sự rơi và sự đi lên khi có lực cản)
Lấy lực cản của @eq:kck-drag-length, với $v_t^2 = g L_\mathrm{D}$ theo @eq:kck-drag-length-vt. Trên đường rơi, lực cản hướng lên và trọng lực hướng xuống, nên $\mathrm{d}v/\mathrm{d}t = g(1 - v^2/v_t^2)$, với $v$ là tốc độ hướng xuống. Viết $\mathrm{d}v/\mathrm{d}t = v\,\mathrm{d}v/\mathrm{d}y$, với $y$ là quãng đường đã rơi, và lấy tích phân từ trạng thái nghỉ ở $y = 0$ tới tốc độ $v$ ở $y = h_0$. Quả bóng tới sàn với tốc độ
$$ v^2 = v_t^2\left(1 - \mathrm{e}^{-2gh_0/v_t^2}\right) . $$ {#eq:bnc-fall-drag}
Trên đường lên, cả hai lực đều hướng xuống, nên $\mathrm{d}v/\mathrm{d}t = -g(1 + v^2/v_t^2)$. Lấy tích phân theo cùng cách từ tốc độ $v'$ tại sàn tới tốc độ $0$ ở đỉnh. Quả bóng lên tới
$$ h_1 = \frac{v_t^2}{2g}\,\ln\!\left(1 + \frac{v'^2}{v_t^2}\right) . $$ {#eq:bnc-rise-drag}
Với các tốc độ nhỏ hơn nhiều so với $v_t$, hàm mũ và hàm lôgarit gần với các số hạng đầu của chúng, và hai kết quả trở thành $v^2 = 2gh_0$ và $h_1 = v'^2/(2g)$, chuyển động khi không có không khí.
:::

Lần nảy biến tốc độ $v$ thành $v' = ev$. Để tìm $e$ từ một phép thử có lực cản, hãy tìm $v$ từ $h_0$ theo @eq:bnc-fall-drag, giải @eq:bnc-rise-drag để tìm tốc độ $v'$ cho ra $h_1$ đo được, và lấy tỉ số $v'/v$.

::: example ex:bnc-pingpong-test (Phép thử thả rơi của một quả bóng bàn)
Một quả bóng bàn được thả từ $h_0 = (305 \pm 1)\ \mathrm{mm}$ xuống một khối thép, và một video cho đỉnh của lần nảy ở $h_1 = (250 \pm 3)\ \mathrm{mm}$. (a) Tìm $e$ khi không có không khí và độ bất định của nó. (b) Tìm $e$ với lực cản của một quả bóng có tốc độ giới hạn $v_t = \qty{8.38}{m/s}$. Thay đổi có lớn hơn độ bất định không?

*Ước lượng.* Tỉ số các độ cao vào khoảng $0{,}82$, nên $e$ vào khoảng $0{,}9$. Quả bóng chỉ đạt khoảng $\qty{2.4}{m/s}$, gần một phần ba $v_t$. Khi đó lực cản bằng khoảng $(2{,}4/8{,}38)^2 = 0{,}08$ trọng lượng, không nhỏ; chúng ta chờ đợi một thay đổi vài phần trăm của $e$.

*Lời giải.* (a) Theo @eq:e-from-heights, $e = \sqrt{250/305} = 0{,}9054$. Các sai số tương đối của các độ cao là $3/250 = 0{,}0120$ và $1/305 = 0{,}0033$, nên theo @eq:bnc-e-heights-unc
$$ \frac{\sigma_e}{e} = \frac12\sqrt{0.0120^2 + 0.0033^2} = 0.0062 , \qquad e = 0.905 \pm 0.006 . $$
(b) Ở đây $v_t^2 = \qty{70.22}{m^2/s^2}$ và $2gh_0/v_t^2 = 0{,}0852$. Theo @eq:bnc-fall-drag quả bóng tới khối thép ở
$$ v = \qty{8.38}{m/s} \times \sqrt{1 - \mathrm{e}^{-0.0852}} = \qty{2.395}{m/s} , $$
nhỏ hơn một chút so với $\sqrt{2gh_0} = \qty{2.446}{m/s}$. Giải @eq:bnc-rise-drag để tìm $v'$: $v' = v_t\sqrt{\mathrm{e}^{2gh_1/v_t^2} - 1}$. Với $2gh_1/v_t^2 = 0{,}0698$ điều này cho $v' = \qty{2.254}{m/s}$, lớn hơn $\qty{2.215}{m/s}$, tốc độ sẽ đạt tới $\qty{250}{mm}$ khi không có không khí. Khi đó
$$ e = \frac{v'}{v} = \frac{\qty{2.254}{m/s}}{\qty{2.395}{m/s}} = 0.941 . $$
Lực cản làm $e$ tăng thêm $0{,}036$, gấp sáu lần độ bất định của phần (a).

*Kiểm tra.* Với $e = 0{,}941$ và không có lực cản trên đường lên, quả bóng sẽ lên tới $v'^2/(2g) = \qty{259}{mm}$. Lực cản trên đường lên lấy đi $\qty{9}{mm}$ trong số này, và lực cản trên đường rơi lấy đi phần còn lại của chênh lệch so với $\qty{305}{mm} \times 0{,}941^2 = \qty{270}{mm}$.
:::

Như vậy khoảng $240$ tới $\qty{260}{mm}$ của ITTF có nghĩa là $e$ từ $0{,}921$ tới $0{,}960$ trên thép, không phải $0{,}887$ tới $0{,}923$. @fig:bnc-drag-test cho thấy độ cao nảy theo $e$ khi có và khi không có không khí. Một quả bóng rổ thả từ $\qty{1.8}{m}$ có giá trị của $2gh_0/v_t^2$ gần với giá trị của quả bóng bàn, nên phép thử thả rơi của nó cần cẩn thận như vậy. Một quả bóng quần vợt đạt tốc độ cao hơn, nhưng tốc độ giới hạn của nó cũng cao hơn; các bài tập yêu cầu bạn kiểm tra không khí làm thay đổi $e$ của nó bao nhiêu.

::: figure fig:bnc-drag-test {fig=b1-03-drag-test width=0.8}
Độ cao nảy của một quả bóng bàn thả từ $\qty{305}{mm}$, theo $e$, khi không có không khí và với lực cản của một quả bóng có tốc độ giới hạn $\qty{8.38}{m/s}$. Dải tô màu là khoảng $240$ tới $\qty{260}{mm}$ mà luật cho phép. Các đường nét đứt cho thấy một lần nảy tới $\qty{250}{mm}$ có nghĩa là $e = 0{,}905$ khi không có không khí và $e = 0{,}941$ khi có lực cản.
:::

## Độ cao hay thời gian

M1 đo $e$ theo một cách khác, từ thời gian giữa các tiếng gõ của các lần nảy (@lab:bounce-restitution). Hai phương pháp không đo cùng một thứ. Phép thử thả rơi cho một giá trị của $e$, ở tốc độ của va chạm đầu tiên. Các tiếng gõ cho một giá trị ở mỗi lần nảy, mỗi lần ở một tốc độ thấp hơn, và vì vậy chúng cho thấy $e$ thay đổi như thế nào theo tốc độ va chạm. Với một quả bóng nhẹ, thời gian giữa các tiếng gõ cũng có một sai số do không khí, vì @eq:e-from-intervals giả thiết các lần bay không có lực cản; sai số nhỏ hơn ở các lần nảy sau, chậm hơn.

Hai phương pháp có các sai số khác nhau. Một độ cao đọc từ một video có sai số vài milimét, và đây là một phần lớn của một lần nảy nhỏ. Một thời điểm tiếng gõ từ một chiếc điện thoại có sai số khoảng $\qty{1}{ms}$, và các khoảng thời gian của những lần nảy đầu là vài phần mười giây. Với một quả bóng nảy nhiều lần, các tiếng gõ cho $e$ chính xác hơn. Với một quả bóng gần như không nảy, như một quả bóng quần lạnh, các khoảng thời gian trở nên ngắn ngay lập tức, và cả tiếng gõ lẫn độ cao đều cần cẩn thận. Bài thực hành của @sec:bnc-sound-lab dùng các tiếng gõ.

::: check chk:bnc-measuring-e
1. Một quả bóng rổ thả từ $\qty{1800}{mm}$ nảy lên tới $\qty{1060}{mm}$. Bỏ qua không khí. $e$ bằng bao nhiêu, và nó giữ lại phần nào của động năng của nó?
2. Các độ cao của một phép thử thả rơi được đọc với sai số tương đối $2$ phần trăm cho $h_1$ và $0{,}5$ phần trăm cho $h_0$. Sai số tương đối của $e$ là bao nhiêu?
3. Lực cản của không khí làm $\sqrt{h_1/h_0}$ lớn hơn hay nhỏ hơn $e$ thật? Vì sao?
:::
