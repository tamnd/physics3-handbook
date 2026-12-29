---
title: Quang sai và hiệu ứng đèn pha
source: content/R1-special-relativity/10-light-and-doppler/03-dop-aberration.md
source_hash: "ebdfad5f"
translator: agent
reviewed_by: ""
---

Một phép chuyển hệ làm thay đổi năng lượng của một photon, và nó cũng làm thay đổi hướng của photon. Phần không gian của động lượng bốn chiều chỉ theo đường đi của ánh sáng, và phép chuyển hệ trộn phần đó với năng lượng. Mục này tìm góc của một tia sáng trong hai hệ quy chiếu, rồi xem điều đó làm gì với ánh sáng của một nguồn chuyển động nhanh.

## Góc của một tia sáng trong hai hệ quy chiếu

Lấy các hệ quy chiếu của @sec:dop-any-angle: máy thu đứng yên trong $S$, nguồn đứng yên trong $S'$, và $S'$ chuyển động với tốc độ $\beta c$ dọc theo trục $x$ của $S$. Một photon đi theo góc $\theta'$ so với trục $x$ trong $S'$ và theo góc $\theta$ trong $S$.

::: derivation der:dop-aberration (Góc của một tia sáng trong hai hệ quy chiếu)
Trong $S'$ photon có năng lượng $E'$, và động lượng bốn chiều của nó là

$$
P' = \frac{E'}{c} \left( 1,\ \cos\theta',\ \sin\theta',\ 0 \right) .
$$

Phép chuyển hệ từ $S'$ sang $S$ có $-\beta$ thay cho $\beta$ (@eq:lrt-inverse). Hai dòng đầu của nó cho năng lượng và động lượng dọc theo $x$ trong $S$:

$$
\frac{E}{c} = \gamma\,\frac{E'}{c}\,(1 + \beta\cos\theta') ,
\qquad
p_x = \gamma\,\frac{E'}{c}\,(\cos\theta' + \beta) .
$$

Động lượng theo phương vuông góc với chuyển động không đổi, nên $p_y = (E'/c)\sin\theta'$. Trong $S$ photon vẫn có $|\mathbf{p}| = E/c$, nên côsin của góc của nó ở đó là $p_x/(E/c)$. Các thừa số $\gamma E'/c$ triệt tiêu nhau:

$$
\cos\theta = \frac{\cos\theta' + \beta}{1 + \beta\cos\theta'} .
$$ {#eq:dop-aberration}

Sin của góc đó suy ra từ $p_y$ theo cùng cách, $\sin\theta = p_y/(E/c)$:

$$
\sin\theta = \frac{\sin\theta'}{\gamma\,(1 + \beta\cos\theta')} .
$$ {#eq:dop-aberration-sin}
:::

Bạn đã gặp @eq:dop-aberration trong @exr:lrt-light-any-angle, từ công thức cộng vận tốc. Ở đây nó đến từ chính phép chuyển hệ đã cho hệ số Doppler. Sự thay đổi hướng của một tia sáng từ hệ quy chiếu này sang hệ quy chiếu khác là **quang sai tương đối tính**. Để đi từ $S$ về $S'$, hãy đổi chỗ các dấu phẩy và đổi dấu của $\beta$: $\cos\theta' = (\cos\theta - \beta)/(1 - \beta\cos\theta)$.

Mọi tia sáng đều nghiêng về hướng chuyển động của $S'$, trừ hai tia dọc theo trục $x$. Ở $\theta' = 0$ côsin vẫn bằng 1, và ở $\theta' = 180°$ nó vẫn bằng $-1$. Một tia ở $\theta' = 90°$ có $\cos\theta = \beta$. Ở $0{,}6c$, góc đó là $53{,}1°$, như @exr:lrt-light-any-angle đã tìm ra.

## Lại nói về quang sai của ánh sao

Chương 1 đã coi độ nghiêng của kính thiên văn như mưa rơi xuống một người đi bộ, và tìm được $\tan\alpha = \beta$ (@eq:gal-aberration). Bây giờ cho ánh sáng của một ngôi sao rơi thẳng xuống trong hệ quy chiếu $S$ của Mặt Trời, và cho kính thiên văn chuyển động cùng Trái Đất với tốc độ $\beta c$ dọc theo $x$. Kính thiên văn đứng yên trong $S'$.

Ánh sáng rơi thẳng xuống trong $S$, nên $\cos\theta = 0$. Công thức ngược của @eq:dop-aberration cho hướng của nó trong hệ quy chiếu của kính thiên văn:

$$
\cos\theta' = \frac{0 - \beta}{1 - 0} = -\beta .
$$

Trong $S'$ ánh sáng có một phần $-\beta c$ dọc theo $x$: nó đến xiên từ phía trước. Kính thiên văn phải nghiêng về phía trước một góc $\alpha$ so với phương thẳng đứng, với

$$
\sin\alpha = \beta .
$$ {#eq:dop-starlight}

Quy tắc Galilei cho $\tan\alpha = \beta$. Với Trái Đất, $\beta = 0{,}994 \times 10^{-4}$, và cả hai quy tắc đều cho 20,5 giây cung. Chúng chênh nhau khoảng $\beta^3/2$, tức $5 \times 10^{-13}$ rad, nhỏ hơn rất xa mức mà bất kì kính thiên văn nào đo được.

Hai quy tắc cho cùng một con số, nhưng chúng không kể cùng một câu chuyện. Ở Chương 1, ánh sáng là một sóng trong ête, và độ nghiêng đòi hỏi ête đó phải đứng yên trong khi Trái Đất chuyển động xuyên qua nó (@sec:gal-ways-out). Ở đây không có ête. Hướng của một tia sáng phụ thuộc vào hệ quy chiếu, cũng như tần số của nó, và phép biến đổi Lorentz xác định cả hai. Độ nghiêng chỉ phụ thuộc vào vận tốc của kính thiên văn đối với hệ quy chiếu trong đó ánh sáng rơi thẳng xuống. Trong một năm, vận tốc của Trái Đất thay đổi khoảng \qty{60}{km/s}, và ngôi sao vạch nên hình elip nhỏ mà Bradley đã thấy [@bradley1729].

## Hiệu ứng đèn pha

Cho nguồn phát ánh sáng đều theo mọi hướng trong hệ quy chiếu $S'$ của nó. Khi đó một nửa số photon của nó rời đi với $\theta'$ nhỏ hơn $90°$, về phía trước. Trong $S$, theo @eq:dop-aberration, tia ở $\theta' = 90°$ đi với $\cos\theta = \beta$, và theo @eq:dop-aberration-sin, sin của góc đó là $1/\gamma$. Mọi tia của nửa phía trước trong $S'$ đều bị kéo lại gần trục hơn. Vì vậy trong $S$, một nửa số photon của nguồn đi trong một hình nón quanh vận tốc của nó, với nửa góc $\theta_\mathrm{h}$ cho bởi

$$
\sin\theta_\mathrm{h} = \frac{1}{\gamma} .
$$ {#eq:dop-headlight}

Nửa góc đó là $53{,}1°$ ở $0{,}6c$, là $25{,}8°$ ở $0{,}9c$, và là $8{,}1°$ ở $0{,}99c$. Khi $\gamma$ lớn, $\theta_\mathrm{h} \approx 1/\gamma$ tính bằng radian. Ánh sáng của một nguồn nhanh bị hắt về phía trước như chùm sáng của đèn pha, và @fig:dop-headlight cho thấy các tia dồn về phía trước thế nào.

::: figure fig:dop-headlight {fig=r1-10-headlight width=1 interactive=dop-headlight}
Mười hai tia sáng mà một nguồn phát cách nhau $30°$ trong hệ quy chiếu của nó, vẽ trong hai hệ quy chiếu. (a) Hệ quy chiếu của nguồn: các tia tỏa đều, và hai tia ở $90°$ so với trục $x$, vẽ bằng màu nhấn, chia các photon thành nửa trước và nửa sau. (b) Hệ quy chiếu trong đó nguồn chuyển động sang phải với tốc độ $0{,}8c$: mỗi tia quay về phía chuyển động theo @eq:dop-aberration. Hai tia từ $90°$ bây giờ nằm ở $36{,}9°$ so với chuyển động, nơi $\sin\theta_\mathrm{h} = 1/\gamma = 0{,}6$, và hình nón tô màu giữa chúng chứa nửa trước của các photon. Các tia ở $0°$ và $180°$ giữ nguyên hướng.
:::

Chùm sáng còn sáng hơn so với số tia cho thấy. Theo @eq:dop-angle-source, ánh sáng phát về phía trước còn tới nơi với tần số cao hơn, nên mỗi photon trong hình nón mang nhiều năng lượng hơn so với trong $S'$. Ở $0{,}8c$, một photon phát thẳng về phía trước có năng lượng nhân lên $\gamma(1 + \beta) = 3$ lần, còn một photon phát thẳng về phía sau có năng lượng nhân với $1/3$. Trên nửa trước của $S'$, thừa số $1 + \beta\cos\theta'$ có giá trị trung bình $1 + \beta/2$, còn trên nửa sau là $1 - \beta/2$. Vì vậy các photon trong hình nón mang phần $(1 + \beta/2)/2$ của năng lượng: 70 phần trăm ở $0{,}8c$, và gần ba phần tư ở tốc độ cao.

Cùng quy tắc đó tác động lên một người du hành nhìn ra ngoài. Cho các ngôi sao đứng yên trong $S$, và cho một con tàu đi qua giữa chúng với tốc độ $\beta c$. Một ngôi sao ở $90°$ trong $S$ gửi tới ánh sáng đi trong $S$ với $\cos\theta = 0$. Trong hệ quy chiếu của con tàu, ánh sáng đó có $\cos\theta' = -\beta$, nên nó đến từ một hướng có côsin bằng $+\beta$ về phía trước. Toàn bộ nửa bầu trời phía trước con tàu trong $S$ dồn vào hình nón của @eq:dop-headlight quanh hướng chuyển động. Ở $0{,}9c$, hình nón đó có nửa góc $25{,}8°$. Các ngôi sao trong đó cũng trông xanh hơn: theo hệ số $\gamma$ ở rìa hình nón, và theo hệ số của @eq:dop-factor ở thẳng phía trước.

::: example ex:dop-synchrotron (Chùm sáng của một vành lưu trữ)
*Bài toán.* Một vành lưu trữ giữ các electron ở \qty{6}{GeV} trên một đường tròn. Mỗi electron bức xạ khi nó đổi hướng. Trong hệ quy chiếu của nó, electron phát ánh sáng theo nhiều hướng, còn trong phòng thí nghiệm phần lớn ánh sáng nằm trong hình nón đèn pha. Hãy tìm nửa góc của hình nón, và bề rộng của chùm sáng ở cách vành \qty{30}{m}.

*Lời giải.* Năng lượng nghỉ của electron là \qty{0.511}{MeV}, nên

$$
\gamma = \frac{E}{mc^2} = \frac{6000}{0.511} = 11\,742 .
$$

Khi đó $\beta$ gần 1 tới mức $\sin\theta_\mathrm{h} = 1/\gamma$ rất nhỏ, và góc tính bằng radian bằng sin của nó:

$$
\theta_\mathrm{h} = \frac{1}{11\,742} = 8.5 \times 10^{-5}\ \mathrm{rad} = \qty{85}{\micro rad} .
$$

Hình nón rộng $2\theta_\mathrm{h} = \qty{170}{\micro rad}$. Ở cách \qty{30}{m}, bề rộng của nó là $30 \times 1{,}7 \times 10^{-4} = \qty{5.1e-3}{m}$, tức khoảng \qty{5}{mm}.

*Kiểm tra.* Trong mặt phẳng của vành, chùm sáng quét vòng theo electron, nên trong mặt phẳng đó nó rộng. Theo phương vuông góc với mặt phẳng, nó chỉ dày vài milimét. Vì thế các nguồn sáng synchrotron cho những chùm tia X hẹp như vậy.
:::

::: check chk:dop-aberration
1. Một nguồn ở $0{,}6c$ phát một tia ở $\theta' = 60°$ trong hệ quy chiếu của nó. Tia đó đi theo góc nào trong phòng thí nghiệm?
2. Hãy tìm nửa góc của hình nón đèn pha ở $\gamma = 100$, tính bằng độ và bằng radian.
3. Một người bạn nói rằng quang sai của ánh sao cho thấy Trái Đất chuyển động xuyên qua ête. Bạn trả lời thế nào?
:::
