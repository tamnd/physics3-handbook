---
title: Nhiều chùm
source: content/E3-optics/09-fabry-perot/01-fpi-many-beams.md
source_hash: "4f1dc2b6"
translator: agent
reviewed_by: ""
---

Bản thủy tinh trần phản xạ khoảng 4 phần trăm ánh sáng ở mỗi mặt. Ánh sáng đi vào bản sẽ phản xạ đi lại bên trong. Nhưng mỗi lượt đi về chỉ giữ lại 4 phần trăm của 4 phần trăm. Trong ánh sáng đi qua, chùm thứ hai yếu hơn chùm thứ nhất hơn 600 lần. Hai chùm mang gần như toàn bộ ánh sáng, và Chương 7 đã cộng chúng. Giờ hãy phủ cả hai mặt sao cho mỗi mặt phản xạ 90 phần trăm. Khi đó ánh sáng phản xạ nhiều lần rồi mới tắt dần, và mỗi lần phản xạ thêm một chùm. Mục này cộng tất cả các chùm đó cùng lúc, bằng tổng của một cấp số nhân.

## Các chùm giữa hai gương

Lấy hai gương phẳng, song song với nhau và cách nhau $d$, với môi trường chiết suất $n$ ở giữa. Mỗi gương phản xạ phần $R$ của độ rọi năng lượng và cho đi qua phần $T$. Ánh sáng bước sóng $\lambda$ gặp gương thứ nhất. Trong khe, ánh sáng đi theo góc $\theta$ so với pháp tuyến, và lại tách ra ở mỗi gương. Một phần đi ra qua gương thứ hai, phần còn lại quay về cho một lượt đi về nữa (@fig:fpi-beams).

::: figure fig:fpi-beams {fig=e3-09-beams width=1}
Nhiều chùm giữa hai gương song song, vẽ xiên để tách chúng ra. Chùm có trường $E_0$ đi vào từ bên trái. Ở mỗi gương, một phần ánh sáng phản xạ và một phần đi qua. Các chùm đi ra bên phải có trường $TE_0$, $TRE_0$, $TR^2E_0$, và cứ thế. Mỗi chùm chậm hơn chùm trước một lượt đi về. Các chùm đi ra bên trái được vẽ mờ.
:::

Chùm thứ nhất đi ra bên phải đã qua cả hai gương, mỗi gương một lần. Khi tới vuông góc, trường của chùm này là $TE_0$. Lí do là các hệ số của trường khi vào và khi ra khỏi một mặt nhân với nhau thành $T$. Với mặt giữa hai chiết suất $n_1$ và $n_2$, hai hệ số đó là $2n_1/(n_1 + n_2)$ và $2n_2/(n_1 + n_2)$. Tích của chúng là $T$ của @eq:frs-normal-rt. Gương có lớp phủ cũng tuân theo quy tắc này.

Mỗi chùm sau đã đi thêm một lượt đi về trong khe. Trên đường đi, chùm phản xạ hai lần, mỗi gương một lần. Hai lần phản xạ nhân trường với $r^2 = R$. Lượt đi về cũng thêm quang lộ $2nd\cos\theta$ như trong màng mỏng (@eq:ifr-film-path), và quang lộ này cho pha
$$ \delta = \frac{4\pi nd\cos\theta}{\lambda} . $$ {#eq:fpi-delta}
Pha mà hai lần phản xạ thêm vào cũng được tính trong $\delta$. Vậy các trường đi ra bên phải là $TE_0$, $TE_0Re^{i\delta}$, $TE_0R^2e^{2i\delta}$, và cứ thế. Mỗi trường bằng trường trước nhân với cùng một số phức $Re^{i\delta}$.

::: derivation der:fpi-airy (Hàm truyền qua Airy)
Các trường tạo thành cấp số nhân với công bội $x = Re^{i\delta}$. Môđun $R$ của công bội nhỏ hơn 1, nên chuỗi có tổng, $1 + x + x^2 + \ldots = 1/(1 - x)$ (math3:N1). Trường tổng đi ra là
$$ E_\mathrm{t} = TE_0\left(1 + Re^{i\delta} + R^2e^{2i\delta} + \ldots\right) = \frac{TE_0}{1 - Re^{i\delta}} . $$ {#eq:fpi-sum}
Độ rọi năng lượng tỉ lệ với bình phương môđun của trường. Bình phương môđun của $1 - Re^{i\delta}$ là tích của số này với số phức liên hợp của nó:
$$ \left(1 - Re^{i\delta}\right)\left(1 - Re^{-i\delta}\right) = 1 - 2R\cos\delta + R^2 . $$
Dùng $\cos\delta = 1 - 2\sin^2(\delta/2)$. Khi đó $1 - 2R + R^2 + 4R\sin^2(\delta/2) = (1 - R)^2 + 4R\sin^2(\delta/2)$. Chia cả tử và mẫu cho $(1 - R)^2$:
$$ \frac{I_\mathrm{t}}{I_0} = \left(\frac{T}{1 - R}\right)^2\frac{1}{1 + F\sin^2(\delta/2)} , \qquad F = \frac{4R}{(1 - R)^2} . $$ {#eq:fpi-airy}
:::

Gương không hấp thụ gì có $R + T = 1$, nên thừa số thứ nhất bằng 1. Khi đó phần ánh sáng đi qua được là
$$ \frac{I_\mathrm{t}}{I_0} = \frac{1}{1 + F\sin^2(\delta/2)} . $$ {#eq:fpi-airy-lossless}
Đây là **hàm truyền qua Airy**, mang tên George Airy. Số $F$ là **hệ số độ mịn**, và nó chỉ phụ thuộc vào độ phản xạ của các gương. Khi không có hấp thụ, ánh sáng không đi qua thì bị phản xạ, nên $I_\mathrm{r}/I_0 = F\sin^2(\delta/2)/[1 + F\sin^2(\delta/2)]$.

## Đường xoắn ốc của các phasor

Vì sao nhiều chùm lại cho đỉnh sắc nét hơn hai chùm nhiều đến thế? Hãy vẽ mỗi chùm đi ra thành một phasor, như ở Chương 7 (@fig:ifr-phasors). Mỗi phasor ngắn hơn phasor trước theo thừa số $R$, và quay đi góc $\delta$. Đặt chúng nối đuôi nhau. Độ rọi năng lượng là bình phương độ dài từ đầu tới cuối chuỗi (@fig:fpi-phasors).

::: figure fig:fpi-phasors {fig=e3-09-phasors width=1}
Các phasor của những chùm đi ra khỏi cặp gương có $R = 0{,}80$, nối đuôi nhau, theo đơn vị $E_0$. Phasor thứ nhất có độ dài $T = 0{,}20$. (a) Ở $\delta = 0$, chúng nằm trên một đường thẳng, và tổng có độ dài 1. (b) Ở $\delta = 20^\circ$, chuỗi cuộn lại thành đường xoắn ốc, và tổng có độ dài 0,54, nên 29 phần trăm ánh sáng đi qua. (c) Ở $\delta = 180^\circ$, chúng lần lượt chỉ về phía trước và phía sau, và tổng có độ dài 0,11.
:::

Ở $\delta = 0$, hoặc ở mọi số nguyên vòng, mọi phasor chỉ cùng một hướng. Độ dài của chúng cộng lại thành $T/(1 - R)$, bằng 1 với gương không hấp thụ gì. Ra xa chỗ đó, chuỗi cuộn lại thành đường xoắn ốc. Các chùm có đóng góp là khoảng $1/(1 - R)$ chùm đầu tiên, vì sau đó $R^k$ đã nhỏ. Với $R = 0{,}80$, khoảng năm chùm có đóng góp. Mỗi chùm quay $20^\circ$ so với chùm trước, nên năm chùm này làm chuỗi quay khoảng $100^\circ$, và tổng giảm còn một nửa. Với $R = 0{,}99$, khoảng một trăm chùm có đóng góp. Khi đó chỉ cần vài độ giữa hai chùm liền nhau là đường xoắn ốc khép lại. Càng nhiều chùm có đóng góp, chỉ cần $\delta$ thay đổi càng ít là chúng hết khớp pha.

## Đỉnh sắc nét

@fig:fpi-airy vẽ @eq:fpi-airy-lossless với ba độ phản xạ. Ở chỗ $\delta$ là một số nguyên vòng, $\sin(\delta/2) = 0$ và toàn bộ ánh sáng đi qua, dù $R$ bằng bao nhiêu. Ở giữa hai đỉnh, tại $\delta = \pi$, độ truyền qua giảm tới giá trị nhỏ nhất $1/(1 + F) = (1 - R)^2/(1 + R)^2$.

::: figure fig:fpi-airy {fig=e3-09-airy width=1 interactive=fpi-airy}
Hàm truyền qua Airy $I_\mathrm{t}/I_0$ của hai gương không hấp thụ gì, theo pha $\delta$ của một lượt đi về, với $R = 0{,}04$, 0,50 và 0,90. Các hệ số độ mịn là $F = 0{,}17$, 8,0 và 360. Thủy tinh trần cho gợn sóng nhẹ, còn gương tốt cho các đỉnh hẹp với gần như không có ánh sáng giữa chúng. Trong hình động, hãy đặt độ phản xạ và pha, rồi xem các đỉnh nhọn dần và đường xoắn ốc của các phasor khép lại.
:::

Đỉnh rộng bao nhiêu? Gần đỉnh ở $\delta = 2\pi m$, đặt $\delta = 2\pi m + x$ với $x$ nhỏ. Khi đó $\sin^2(\delta/2) = \sin^2(x/2)$, gần bằng $x^2/4$. Độ truyền qua bằng nửa giá trị đỉnh ở chỗ $Fx^2/4 = 1$, tức tại $x = \pm 2/\sqrt{F}$. Vậy độ rộng toàn phần của đỉnh ở nửa chiều cao là
$$ \varepsilon = \frac{4}{\sqrt{F}} = \frac{2(1 - R)}{\sqrt{R}} . $$ {#eq:fpi-width}
Bước gần đúng $\sin(x/2) \approx x/2$ cần $x$ nhỏ. Vì vậy công thức này đúng tốt với $F$ trên khoảng 10, tức $R$ trên khoảng 0,5. Với $R = 0{,}90$, công thức cho $\varepsilon = \qty{0.21}{rad}$, bằng một phần ba mươi khoảng cách $2\pi$ giữa hai đỉnh liền nhau.

Thủy tinh trần hành xử khác hẳn. Với $R = 0{,}04$, hệ số là $F = 0{,}17$, và độ truyền qua chỉ dao động từ 1 xuống 0,85. Đó là các vân yếu của hai chùm mà Chương 7 đã tìm thấy trong bản thủy tinh. Nhiều chùm chỉ quan trọng khi các gương phản xạ tốt.

::: example ex:fpi-two-mirrors (Hai gương 99 phần trăm)
Hai gương không hấp thụ gì, mỗi gương phản xạ 99 phần trăm ánh sáng đỏ \qty{633}{nm}. Chúng đặt đối diện nhau trong không khí, vuông góc với chùm. Tìm độ truyền qua ở đỉnh và ở giữa hai đỉnh. Tìm cả độ thay đổi của khe làm đỉnh giảm còn một nửa.

*Ước lượng.* Một gương cho 1 phần trăm đi qua. Vậy ánh sáng lọt qua cả hai gương phải vào khoảng 1 phần trăm của 1 phần trăm, tức $10^{-4}$, trừ khi các chùm cộng lại cùng pha.

*Lời giải.* $F = 4 \times 0{,}99/0{,}01^2 = 39\,600$. Ở đỉnh, @eq:fpi-airy-lossless cho $I_\mathrm{t}/I_0 = 1$, tức toàn bộ ánh sáng. Ở giữa hai đỉnh, nó cho $1/39\,601 = 2{,}5 \times 10^{-5}$. Độ rộng của đỉnh là $\varepsilon = 4/\sqrt{39\,600} = \qty{0.0201}{rad}$. Với $\theta = 0$, @eq:fpi-delta cho $\delta = 4\pi d/\lambda$. Vậy khi khe thay đổi $\Delta d$, $\delta$ thay đổi $4\pi\,\Delta d/\lambda$. Độ truyền qua còn một nửa khi lượng này bằng $\varepsilon/2$:
$$ \Delta d = \frac{\lambda\varepsilon}{8\pi} = \frac{\qty{633}{nm} \times 0.0201}{8\pi} = \qty{0.51}{nm} . $$

*Kiểm tra.* Ước lượng $10^{-4}$ nằm giữa hai đáp số, $2{,}5 \times 10^{-5}$ và 1. Các chùm cùng pha làm độ truyền qua lớn hơn ước lượng mười nghìn lần. Các chùm lệch pha làm nó nhỏ hơn bốn lần.
:::

Đây là câu trả lời cho câu hỏi ở @fig:fpi-predict. Máy đo có thể đọc bất kì giá trị nào từ 0,0025 phần trăm tới 100 phần trăm của chùm. Khe thay đổi nửa nanômét là đủ đưa số đọc từ đỉnh xuống một nửa. Ở đỉnh, các chùm phản xạ triệt tiêu nhau, nên không có ánh sáng quay lại. Ánh sáng còn dồn lại giữa hai gương. Hãy xét khe không khí giữa hai gương mỏng. Trường đi vào khe là $\sqrt{T}E_0$, và sóng chạy về phía trước trong khe có trường $\sqrt{T}E_0/(1 - Re^{i\delta})$. Ở đỉnh, độ rọi năng lượng của sóng này bằng $T/(1 - R)^2 = 1/(1 - R)$ lần độ rọi năng lượng của chùm tới. Với $R = 0{,}99$, ánh sáng trong khe sáng gấp 100 lần chùm nuôi nó.

## Gương có hấp thụ

Màng bạc mỏng phản xạ tốt, nhưng cũng hấp thụ một phần ánh sáng. Cho mỗi gương hấp thụ phần $A$, sao cho $R + T + A = 1$. Ở đỉnh, thừa số thứ nhất của @eq:fpi-airy là $[T/(1 - R)]^2 = [T/(T + A)]^2$, nhỏ hơn 1. Màng bạc có $R = 0{,}90$, $T = 0{,}05$ và $A = 0{,}05$ chỉ cho đỉnh $(0{,}05/0{,}10)^2 = 0{,}25$. Ánh sáng dồn lại trong khe bị hấp thụ một ít ở mỗi lần phản xạ. Vì vậy màng bạc dày hơn cho đỉnh hẹp hơn, nhưng ít ánh sáng hơn ở đỉnh. @sec:fpi-filters-mirrors dựng các gương hầu như không hấp thụ gì.

::: check chk:fpi-many-beams
1. Hai gương không hấp thụ gì, mỗi gương phản xạ 70 phần trăm. Tìm $F$ và độ truyền qua nhỏ nhất.
2. Vì sao toàn bộ ánh sáng đi qua ở đỉnh, dù các gương phản xạ tốt đến đâu?
3. Tìm độ rộng toàn phần $\varepsilon$ của đỉnh với $R = 0{,}90$, theo độ.
4. Mỗi gương có $R = 0{,}80$ và $T = 0{,}15$. Tìm độ truyền qua ở đỉnh.
:::
