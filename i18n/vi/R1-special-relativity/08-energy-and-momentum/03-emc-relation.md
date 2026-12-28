---
title: Hệ thức giữa năng lượng và động lượng, và các hạt có khối lượng bằng không
source: content/R1-special-relativity/08-energy-and-momentum/03-emc-relation.md
source_hash: "45669030"
translator: agent
reviewed_by: ""
---

Động lượng $\gamma_u m\mathbf{u}$ của @eq:emc-momentum và năng lượng $\gamma_u mc^2$ của @eq:emc-energy đều phụ thuộc vào tốc độ qua $\gamma_u$. Khử tốc độ đi, ta còn lại một hệ thức giữa $E$ và $p$, đúng cho mọi hạt, ở mọi tốc độ và trong mọi hệ quy chiếu.

## Hệ thức

::: derivation der:emc-relation (Năng lượng và động lượng không cần tốc độ)
Bình phương năng lượng và tích của động lượng với $c$, rồi lấy hiệu:

$$
E^2 - (pc)^2 = \gamma_u^2 m^2 c^4 - \gamma_u^2 m^2 u^2 c^2 = \gamma_u^2 m^2 c^4 \left( 1 - \frac{u^2}{c^2} \right) .
$$

Tích $\gamma_u^2 (1 - u^2/c^2)$ bằng 1, nên

$$
E^2 = (pc)^2 + (mc^2)^2 .
$$ {#eq:emc-relation}
:::

@sec:fvc-four-momentum đã tìm ra cùng hệ thức này dưới dạng chuẩn của động lượng bốn chiều (@eq:fvc-energy-momentum). Ở đây nó suy ra từ hai công thức mà các va chạm đã cho. Động lượng và năng lượng cũng cho ta vận tốc. Chia @eq:emc-momentum cho @eq:emc-energy, $\gamma_u$ bị triệt tiêu: $\mathbf{p}/E = \mathbf{u}/c^2$, hay

$$
\mathbf{u} = \frac{\mathbf{p}c^2}{E} .
$$ {#eq:emc-velocity}

## Tam giác

@eq:emc-relation có dạng của định lí Pythagoras. Năng lượng nghỉ $mc^2$ và $pc$ là hai cạnh góc vuông của một tam giác vuông, còn $E$ là cạnh huyền (@fig:emc-triangle). Gọi $\theta$ là góc giữa cạnh huyền và cạnh $mc^2$. Khi đó $\sin\theta = pc/E = \beta_u$ theo @eq:emc-velocity, và $\cos\theta = mc^2/E = 1/\gamma_u$. Khi hạt đứng yên, cạnh $pc$ bằng không, và tam giác co lại thành cạnh thẳng đứng, $E = mc^2$. Khi tốc độ tăng, $\theta$ mở dần về phía góc vuông và $pc$ tăng không giới hạn. Cạnh $mc^2$ giữ nguyên, nên $E$ và $pc$ tiến lại gần nhau: $E - pc = (mc^2)^2/(E + pc)$.

::: figure fig:emc-triangle {fig=r1-08-triangle width=1 interactive=emc-triangle}
Năng lượng, động lượng và khối lượng của một electron. (a) Tam giác vuông của một electron có $K = \qty{1}{MeV}$: hai cạnh góc vuông $mc^2 = \qty{0.511}{MeV}$ và $pc = \qty{1.422}{MeV}$, cạnh huyền $E = \qty{1.511}{MeV}$, và góc $\theta = 70{,}2°$, với $\sin\theta = \beta_u = 0{,}941$. (b) Năng lượng theo động lượng $pc$ của electron, nét liền, và của một hạt có khối lượng bằng không, $E = pc$, nét đứt. Dấu chấm đánh dấu electron của (a). Năng lượng của Newton $E = mc^2 + p^2/2m$, chấm chấm, nằm trên đường liền, và tại giá trị $pc$ của dấu chấm nó cho \qty{2.49}{MeV}.
:::

::: example ex:emc-electron-mev (Một electron 1 MeV)
Một electron có động năng \qty{1}{MeV}. Tìm năng lượng, động lượng và tốc độ của nó.

*Lời giải.* Theo @eq:emc-energy, $E = K + mc^2 = 1 + 0{,}51100 = \qty{1.51100}{MeV}$. Theo @eq:emc-relation,

$$
pc = \sqrt{1.51100^2 - 0.51100^2} = \sqrt{2.28312 - 0.26112} = \sqrt{2.02200} = 1.42197 ,
$$

nên $p = \qty{1.42197}{MeV}/c$. Theo @eq:emc-velocity, tốc độ là $u/c = pc/E = 1{,}42197/1{,}51100 = 0{,}94108$. Biểu thức $\tfrac{1}{2}mu^2 = \qty{1}{MeV}$ của Newton sẽ cho $u/c = \sqrt{2/0{,}51100} = 1{,}978$.

*Kiểm tra.* Hệ số Lorentz là $E/mc^2 = 1{,}51100/0{,}51100 = 2{,}9569$, và $\sqrt{1 - 1/2{,}9569^2} = 0{,}94108$, đúng tốc độ trên. @exr:fvc-electron-energy đã tìm ra cùng những con số này từ động lượng bốn chiều.
:::

Với một hạt có $E \gg mc^2$, khoảng cách giữa tốc độ của nó và $c$ là nhỏ. Theo @eq:emc-velocity và tam giác,

$$
1 - \beta_u = \frac{E - pc}{E} = \frac{(mc^2)^2}{E\,(E + pc)} \approx \frac{1}{2}\left( \frac{mc^2}{E} \right)^2 .
$$ {#eq:emc-gap}

Các proton của Máy va chạm Hadron Lớn có $E = \qty{6.8}{TeV}$. Khoảng cách của chúng là $\tfrac{1}{2}(0{,}938272/6800)^2 = 9{,}52 \times 10^{-9}$, nên chúng chuyển động chậm hơn ánh sáng \qty{2.85}{m/s}.

## Các hạt có khối lượng bằng không

Với một hạt có khối lượng bằng không, @eq:emc-relation cho $E = pc$, và @eq:emc-velocity cho $u = c$. Một hạt như vậy chuyển động với tốc độ $c$ trong mọi hệ quy chiếu. Nó không có hệ quy chiếu nghỉ, vì khi đứng yên nó sẽ không có cả động lượng lẫn năng lượng. Điều ngược lại cũng đúng: một hạt chuyển động với tốc độ $c$ có $E = pc$ theo @eq:emc-velocity, và khi đó $m = 0$. Tam giác của một hạt như vậy bị dẹt, với $\theta = 90°$.

Photon là một hạt như vậy, và ánh sáng mang động lượng $E/c$. Một chùm sáng bị một bề mặt hấp thụ truyền cho bề mặt ấy động lượng với tốc độ bằng công suất chia cho $c$. Ánh sáng Mặt Trời ở khoảng cách 1 au mang \qty{1361}{W/m^2}, nên nó đẩy một bề mặt đen hướng về Mặt Trời với áp suất $1361/c = \qty{4.54e-6}{Pa}$. Một tấm gương gửi ánh sáng trở lại và nhận động lượng gấp đôi. Cánh buồm của IKAROS, phóng về phía Sao Kim năm 2010, là một hình vuông cạnh 14 m [@tsuda2011]. Nếu là một tấm gương hoàn hảo hướng về Mặt Trời ở 1 au, 196 mét vuông của nó sẽ chịu lực $2 \times 1361 \times 196/c = \qty{1.78e-3}{N}$. Đó là trọng lượng của một phần năm gam, nhưng trong không gian không có gì giữ cánh buồm lại.

Khối lượng của mọi hạt suy ra từ năng lượng và động lượng của nó, $mc^2 = \sqrt{E^2 - (pc)^2}$. Mọi hệ quy chiếu đều tìm ra cùng một giá trị, đúng như phải thế đối với khối lượng bất biến của hạt.

::: check chk:emc-relation
1. Một proton có $pc = \qty{938.272}{MeV}$, bằng năng lượng nghỉ của nó. Tìm năng lượng và tốc độ của nó.
2. Một hạt có $E = \qty{5}{GeV}$ và $pc = \qty{4}{GeV}$. Tìm khối lượng và tốc độ của nó.
3. Có hệ quy chiếu nào trong đó photon đứng yên không?
4. Với những hạt nào thì tam giác của @fig:emc-triangle bị dẹt?
:::
