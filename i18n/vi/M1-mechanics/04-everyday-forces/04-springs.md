---
title: Lò xo
source: content/M1-mechanics/04-everyday-forces/04-springs.md
source_hash: "8972c843"
translator: agent:m1ch04
reviewed_by: ""
---

Ở Chương 3, bạn đo lực bằng lò xo mà không cần định luật nào về lò xo: những lò xo giống nhau, giãn như nhau, cho những lực bằng nhau. Nhưng chỉ một lò xo và một cây thước đã là một dụng cụ đo tiện hơn nhiều, nếu bạn biết lực của nó tăng thế nào theo độ giãn. Quy luật rất đơn giản: khi độ giãn nhỏ, lực tỉ lệ với độ giãn. Đây là một mô hình, và giống mô hình ma sát, nó đúng trong một vùng và sai khi vượt quá một giới hạn.

## Định luật Hooke

Treo một lò xo vào móc và lần lượt treo thêm các quả nặng vào đầu dưới của nó, mỗi lần một quả. Mỗi lần, quả nặng treo đứng yên, nên lò xo kéo nó lên bằng một lực bằng trọng lượng của nó, $mg$. Với mỗi tải, đo độ giãn $x$ của lò xo so với chiều dài tự nhiên. @fig:hooke-data cho một bảng ghi như vậy.

::: figure fig:hooke-data {fig=m1-04-hooke-data width=0.9}
(a) Lực tác dụng lên một lò xo thép theo độ giãn của nó, với các tải từ 0 đến 0,60 kg, mỗi bước 50 g. Đây là một lần chạy mô phỏng, với độ bất định khi đọc là 1 mm cho mỗi độ giãn. Đường thẳng là đường khớp có trọng số với 11 điểm đầu, có hệ số góc $k = 24{,}4 \pm 0{,}1\ \mathrm{N/m}$. Quá khoảng 5 N, lò xo vượt giới hạn đàn hồi, và hai điểm cuối nằm bên phải đường thẳng. (b) Độ giãn trừ đi độ giãn theo đường khớp, tính bằng mm, với các thanh sai số 1 mm. 11 điểm đầu dao động quanh số không, trong phạm vi thanh sai số của chúng.
:::

Cho tới khoảng 5 N, các điểm nằm trên một đường thẳng đi qua gốc tọa độ. Tải gấp đôi thì độ giãn gấp đôi. Đây là quy luật mà [Robert Hooke]{.idx key="Hooke, Robert"} công bố năm 1678.

::: model mod:hooke (Định luật Hooke) {lean="none: an empirical model of a spring; the evidence is the record of fig:hooke-data"}
**Định luật Hooke**: một lò xo có đầu tự do bị dời đi một đoạn $x$ khỏi vị trí tự nhiên sẽ kéo đầu đó trở lại bằng lực
$$ F_x = -kx. $$ {#eq:hooke}
**Độ cứng** $k > 0$ là một tính chất của lò xo, đo bằng N/m. Mô hình giả thiết rằng lò xo không có khối lượng, nằm trong [giới hạn đàn hồi]{.idx}, và đứng yên hoặc thay đổi chậm.
:::

Dấu trừ cho biết chiều của lực. Kéo giãn lò xo ($x > 0$) thì nó kéo ngược về phía $-x$. Nén nó ($x < 0$) thì nó đẩy ra phía $+x$. Trong cả hai trường hợp, lực hướng về vị trí tự nhiên. Lò xo cứng có $k$ lớn, lò xo mềm có $k$ nhỏ. Đường khớp trong @fig:hooke-data cho lò xo đó $k = 24{,}4 \pm 0{,}1\ \mathrm{N/m}$: lực tăng thêm 24,4 N cho mỗi mét độ giãn, tức là 0,244 N cho mỗi xentimét.

Vì sao định luật này đúng? Ở chiều dài tự nhiên, lò xo ở trạng thái cân bằng: lực của nó ở đó bằng không. Với mọi lực thay đổi trơn theo $x$, số hạng đầu tiên trong [chuỗi Taylor]{.idx} của nó quanh vị trí cân bằng là $F_x \approx F_x'(0)\,x$. Vậy khi đủ gần vị trí cân bằng, mọi lực trơn đều là một lực Hooke, với $k = -F_x'(0)$. Lập luận này cũng đúng cho liên kết giữa các nguyên tử, cho một sợi dây chun bị kéo căng và cho một cái thước bị uốn cong. Đó là lí do định luật Hooke xuất hiện ở rất nhiều nơi, và cũng là lí do nó chỉ đúng với những độ dời nhỏ.

*Giới hạn đàn hồi.* Quá giới hạn đàn hồi, thép của các vòng lò xo bắt đầu chảy dẻo. Độ giãn tăng nhanh hơn lực, và lò xo không trở về chiều dài tự nhiên khi bạn bỏ tải ra. Lực kế chỉ dùng được dưới giới hạn này, và một lực kế tốt có một chốt chặn để giữ nó ở dưới giới hạn.

## Lực kế

[Lực kế]{.idx key="lực kế"} là một lò xo gắn với một kim chỉ và một thước chia độ, như trong @fig:spring-scale. Lò xo kéo vật nặng, và theo định luật 3 Newton, vật nặng kéo móc của lò xo bằng một lực có cùng độ lớn. Vật nặng treo đứng yên, nên lực này bằng trọng lượng của nó. Định luật Hooke làm các vạch chia trên thước cách đều nhau, nên bạn có thể chuẩn lực kế bằng hai vật nặng rồi kẻ các vạch còn lại bằng thước.

::: figure fig:spring-scale {fig=m1-04-spring-scale width=0.6}
(a) Một lực kế có $k = \qty{100}{N/m}$ và một vật nặng 0,50 kg. Các vạch cách nhau 1 cm, mỗi vạch ứng với một niutơn, và kim chỉ ở 4,9 N. (b) Giản đồ lực của vật nặng: trọng lượng $\mathbf{F}_g$ và lực kéo của lò xo $\mathbf{F}_\text{spring}$ bằng nhau và ngược chiều.
:::

Lực kế đo lực tác dụng lên móc của nó, không đo khối lượng. Một lực kế chia vạch theo kilôgam chia lực đó cho $g = \qty{9.81}{m/s^2}$, như cái cân sức khỏe ở @sec:weight-and-normal-force. Trong một thang máy đang tăng tốc, hay trên Mặt Trăng, cùng một khối lượng cho số chỉ khác.

## Lò xo mắc nối tiếp và mắc song song

Hai lò xo có thể chia nhau một tải theo hai cách, như trong @fig:springs-series-parallel. [Mắc nối tiếp]{.idx key="lò xo!mắc nối tiếp"} thì lò xo này treo vào lò xo kia. [Mắc song song]{.idx key="lò xo!mắc song song"} thì chúng treo cạnh nhau và cùng giữ một thanh.

::: figure fig:springs-series-parallel {fig=m1-04-springs-series-parallel width=0.9}
(a) Hai lò xo mắc nối tiếp giữ một vật nặng: cả hai chịu toàn bộ lực $F$, và độ giãn của chúng cộng lại. (b) Hai lò xo mắc song song giữ một thanh luôn nằm ngang: cả hai có cùng độ giãn $x$, và lực của chúng cộng lại. Trong mỗi trường hợp, cặp lò xo hoạt động như một lò xo duy nhất có độ cứng $k$ ghi bên dưới.
:::

*Mắc nối tiếp.* Chỗ nối giữa hai lò xo không có khối lượng, nên hợp lực tác dụng lên nó phải bằng không. Lò xo dưới kéo nó xuống bằng lực $F$, nên lò xo trên kéo nó lên bằng lực $F$. Cả hai lò xo chịu toàn bộ lực. Độ giãn của chúng là $F/k_1$ và $F/k_2$, và độ giãn tổng là tổng của chúng:
$$ \frac{F}{k} = \frac{F}{k_1} + \frac{F}{k_2}, \qquad \frac{1}{k} = \frac{1}{k_1} + \frac{1}{k_2}. $$ {#eq:springs-series}
Cặp lò xo mềm hơn từng lò xo. Hai lò xo giống nhau mắc nối tiếp có độ cứng bằng một nửa độ cứng của một lò xo. Một lò xo dài mềm hơn một lò xo ngắn cùng loại vòng, vì nó là nhiều lò xo ngắn mắc nối tiếp.

*Mắc song song.* Thanh luôn nằm ngang, nên hai lò xo có cùng độ giãn $x$. Lực của chúng cộng lại: $F = k_1 x + k_2 x$, nên
$$ k = k_1 + k_2. $$ {#eq:springs-parallel}
Cặp lò xo cứng hơn từng lò xo. Một chiếc ô tô tựa trên bốn lò xo mắc song song, mỗi bánh xe một lò xo.

::: example ex:springs-series (Hai lò xo mắc nối tiếp)
Một lò xo có $k_1 = \qty{200}{N/m}$ treo vào một cái móc. Lò xo thứ hai có $k_2 = \qty{300}{N/m}$ treo vào lò xo thứ nhất, và một vật 2,0 kg treo đứng yên ở lò xo thứ hai. Tìm độ giãn của từng lò xo và độ cứng của cặp lò xo.

@fig:ex-springs-series vẽ các giản đồ lực. Vật đứng yên, nên lò xo dưới kéo nó lên bằng lực $F = mg = \qty{2.0}{kg} \times \const{g} = \qty{19.62}{N}$. Chỗ nối không có khối lượng, nên lò xo trên cũng chịu 19,62 N. Các độ giãn là
$$ x_1 = \frac{\qty{19.62}{N}}{\qty{200}{N/m}} = \qty{9.81}{cm}, \qquad x_2 = \frac{\qty{19.62}{N}}{\qty{300}{N/m}} = \qty{6.54}{cm}. $$
Độ giãn tổng là 16,35 cm. @eq:springs-series cho $1/k = 1/200 + 1/300 = 1/120$, nên $k = \qty{120}{N/m}$, và ta lại có $\qty{19.62}{N} / \qty{120}{N/m} = \qty{16.35}{cm}$. Lò xo mềm hơn giãn nhiều hơn, và cặp lò xo mềm hơn từng lò xo.
:::

::: figure fig:ex-springs-series {fig=m1-04-ex-springs-series width=0.8}
@ex:springs-series. (a) Hai lò xo mắc nối tiếp với một vật 2,0 kg. (b) Giản đồ lực của vật: trọng lượng 19,6 N và lực kéo của lò xo dưới. (c) Giản đồ lực của chỗ nối, một điểm không có khối lượng: hai lò xo kéo nó bằng hai lực bằng nhau.
:::

## Vật gắn với lò xo

Đặt một khối gỗ khối lượng $m$ trên một mặt bàn nằm ngang không ma sát, và nối nó với tường bằng một lò xo, như trong @fig:mass-on-spring. Kéo khối gỗ ra rồi thả tay. Trọng lượng và phản lực pháp tuyến triệt tiêu nhau, và lực nằm ngang duy nhất là lực lò xo. Với $x$ đo từ vị trí tự nhiên, định luật 2 Newton cho
$$ m\ddot{x} = -kx. $$ {#eq:oscillator}
Bạn đã gặp phương trình này ở trường phổ thông, là phương trình của [dao động điều hòa]{.idx} (S17). Nghiệm của nó là một hàm côsin.

::: derivation der:oscillator-solution (Chuyển động của vật gắn với lò xo)
Thử $x(t) = A\cos(\omega t - \varphi)$, với các hằng số $A$, $\omega$ và $\varphi$. Các đạo hàm của nó là $\dot{x} = -A\omega\sin(\omega t - \varphi)$ và $\ddot{x} = -A\omega^2\cos(\omega t - \varphi) = -\omega^2 x$. Thay vào @eq:oscillator: $-m\omega^2 x = -kx$ với mọi $t$. Điều này đúng khi
$$ \omega = \sqrt{\frac{k}{m}}. $$ {#eq:oscillator-omega}
Vậy $x(t) = A\cos(\omega t - \varphi)$ là nghiệm của $m\ddot{x} = -kx$ với mọi [biên độ]{.idx} $A$ và mọi pha $\varphi$. Vị trí và vận tốc tại $t = 0$ xác định $A$ và $\varphi$. Chuyển động lặp lại sau [chu kì]{.idx sub="của vật gắn lò xo"} $T = 2\pi/\omega = 2\pi\sqrt{m/k}$.
:::

::: lean der:oscillator-solution
Lean kiểm tra phép suy ra này cho một vật khối lượng $m > 0$ gắn với lò xo có $k > 0$ và $\omega = \sqrt{k/m}$: với mọi biên độ $A$ và mọi pha $\varphi$, chuyển động $x(t) = A\cos(\omega t - \varphi)$ thỏa mãn $m\ddot{x} = -kx$ tại mọi thời điểm $t$. Lean cũng chứng minh chuyển động này thỏa mãn phương trình chuyển động của dao động tử điều hòa trong Physlib (ClassicalMechanics.HarmonicOscillator). Lean không chứng minh rằng mọi nghiệm đều có dạng này; bước đó cần tính duy nhất của nghiệm với một điều kiện đầu cho trước, mà tập M2 sẽ bàn đến.
:::

::: derivation der:oscillator-units (Đơn vị của tần số góc)
Độ cứng có đơn vị $\mathrm{N/m} = \mathrm{kg\,m\,s^{-2}/m} = \mathrm{kg\,s^{-2}}$. Vậy $k/m$ có đơn vị $\mathrm{s^{-2}}$, và $\omega = \sqrt{k/m}$ có đơn vị $\mathrm{s^{-1}}$. Khi đó $\omega t$ không có đơn vị, đúng như đối số của một hàm côsin phải thế, và $T = 2\pi/\omega$ là một thời gian.
:::

::: lean der:oscillator-units
Lean kiểm tra thứ nguyên bằng các thứ nguyên của Physlib: $k$ có thứ nguyên $MT^{-2}$ của một lực chia cho một độ dài, nên $\omega = \sqrt{k/m}$ có thứ nguyên $T^{-1}$, và pha $\omega t$ không có thứ nguyên.
:::

::: figure fig:mass-on-spring {fig=m1-04-mass-on-spring width=1.0}
(a) Một khối gỗ trên mặt bàn không ma sát, nối với tường bằng một lò xo, cùng giản đồ lực tại độ giãn $x$: trọng lượng, phản lực pháp tuyến và lực lò xo $-kx$. (b) Vị trí theo thời gian với $m = \qty{0.50}{kg}$, $k = \qty{20}{N/m}$, thả không vận tốc đầu tại $x = \qty{5}{cm}$: $x = A\cos\omega t$ với $\omega = \qty{6.32}{s^-1}$ và $T = \qty{0.99}{s}$.
:::

Chu kì không phụ thuộc vào biên độ. Khối gỗ nặng dao động chậm, lò xo cứng dao động nhanh, đúng như $T = 2\pi\sqrt{m/k}$ cho biết. Với khối gỗ trong @fig:mass-on-spring, $\omega = \sqrt{20/0{,}50}\ \mathrm{s^{-1}} = \qty{6.32}{s^-1}$ và $T = \qty{0.99}{s}$. Một vật treo vào lò xo thẳng đứng dao động với cùng chu kì quanh vị trí cân bằng mới của nó, thấp hơn một đoạn $mg/k$. Tập M2 nghiên cứu đầy đủ về dao động: dao động tắt dần, dao động cưỡng bức, cộng hưởng và sóng.

::: check chk:springs
1. Một lò xo giãn 4,0 cm dưới tải 0,20 kg. Tìm độ cứng của nó.
2. Bạn cắt lò xo này thành hai nửa bằng nhau. Độ cứng của mỗi nửa là bao nhiêu?
3. Hai nửa lò xo treo cạnh nhau và cùng giữ một thanh. Độ cứng của cặp lò xo là bao nhiêu?
4. Một vật 0,20 kg dao động trên cả lò xo. Tìm chu kì.
:::
