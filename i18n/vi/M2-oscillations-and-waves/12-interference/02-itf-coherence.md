---
title: Tính kết hợp
source: content/M2-oscillations-and-waves/12-interference/02-itf-coherence.md
source_hash: "ccb4114b"
translator: agent:m1ch13
reviewed_by: ""
---

Hai cây vĩ cầm chơi cùng một nốt trong một hội trường, nhưng không ai tìm thấy các đường âm nhỏ giữa chúng. Hai ngọn đèn chiếu sáng một cái bàn, và mặt bàn không có dải tối nào. Vậy có hai nguồn thôi chưa đủ để tạo ra hình ảnh giao thoa của @sec:itf-two-sources: pha của chúng còn phải luôn giữ nhịp với nhau. Mục này cho thấy điều gì xảy ra với hình ảnh giao thoa khi pha của một nguồn thay đổi, chậm, đều hay ngẫu nhiên. Cuối mục là cách thường dùng để tạo hai nguồn giữ nhịp với nhau: tách một nguồn làm hai.

## Một hình ảnh giao thoa ổn định {#sec:itf-steady}

Cho hai nguồn của @sec:itf-path-difference có các pha ban đầu $\varphi_1$ và $\varphi_2$, sao cho các sóng tại điểm $P$ là

$$ \psi_1 = A\cos(\omega t - kr_1 + \varphi_1), \qquad \psi_2 = A\cos(\omega t - kr_2 + \varphi_2). $$

Các bước của @der:itf-phasor-two vẫn đúng với $\alpha = -kr_1 + \varphi_1$ và $\beta = -kr_2 + \varphi_2$. Độ lệch pha của hai sóng tại $P$ bây giờ là

$$ \phi = k\Delta + \varphi_1 - \varphi_2, $$ {#eq:itf-phase-sources}

và @eq:itf-two-intensity cho cường độ với $\phi$ này. Hình ảnh giao thoa đứng yên một chỗ khi $\phi$ tại mỗi điểm không đổi. Điều này cần hai điều kiện. Hai nguồn có cùng tần số, và hiệu $\varphi_1 - \varphi_2$ không đổi. Hai nguồn thỏa mãn các điều kiện này là hai nguồn kết hợp. **Tính kết hợp** là tính chất này: một quan hệ cố định giữa pha của hai sóng, trong suốt thời gian đo. Chỉ các nguồn kết hợp mới cho một hình ảnh ổn định của các chỗ âm to và âm nhỏ.

## Độ lệch pha của các nguồn {#sec:itf-source-phase}

Một độ lệch pha cố định của các nguồn làm dịch chuyển hình ảnh giao thoa nhưng giữ nguyên hình dạng của nó. Theo @eq:itf-phase-sources, một đường âm to có $k\Delta + \varphi_1 - \varphi_2 = 2\pi n$, nên

$$ \Delta = n\lambda - \frac{\varphi_1 - \varphi_2}{2\pi}\,\lambda. $$

Mỗi đường dịch tới một giá trị $\Delta$ mới, cùng một phần của bước sóng. Các đường vẫn là hypebol, và ở xa chúng vẫn là các hướng.

Một ví dụ là hai loa được một bộ khuếch đại điều khiển, với hai dây của một loa bị đấu ngược. Màng của loa đó đi ra trong khi màng loa kia đi vào, nên $\varphi_1 - \varphi_2 = \pi$. Bây giờ các đường âm to có $\Delta = (n + \frac{1}{2})\lambda$, và các đường âm nhỏ có $\Delta = n\lambda$. Đường trung trực, $\Delta = 0$, trở thành một đường âm nhỏ, như @fig:itf-opposite cho thấy. Điều này quan trọng nhất với các nốt trầm. Khi $\lambda$ dài hơn $d$ nhiều, mọi điểm có $|\Delta| \le d \ll \lambda/2$, nên ngoài trời hai sóng gần như triệt tiêu nhau theo mọi hướng, và âm trầm yếu đi ở khắp nơi.

::: figure fig:itf-opposite {fig=m2-12-opposite width=1}
Hai loa ngược pha. (a) Hãy so sánh bản đồ với @fig:itf-two-sources: mỗi đường âm to đã trở thành một đường âm nhỏ, và đường ở giữa bây giờ có âm nhỏ. (b) Ở xa, mỗi đỉnh của đường cong này nằm tại một cực tiểu của đường cong kia.
:::

## Hai âm khác nhau {#sec:itf-two-tones}

Bây giờ cho hai nguồn phát hai tần số hơi khác nhau, $f_1$ và $f_2$. Độ lệch pha của hai sóng tại $P$ tăng đều theo thời gian. Viết $\omega_2 t = \omega_1 t + 2\pi(f_2 - f_1)t$. Khi đó sóng thứ hai là một sóng có tần số $f_1$ với pha ban đầu $\varphi_2 + 2\pi(f_2 - f_1)t$. Khi $f_2 - f_1$ nhỏ, pha này thay đổi chậm, và @eq:itf-phase-sources cho

$$ \phi(t) = k\Delta - 2\pi(f_2 - f_1)\,t, $$ {#eq:itf-two-tones}

với $\varphi_1 = \varphi_2$ tại $t = 0$. Hai số sóng cũng khác nhau một chút. Với hai tần số âm gần nhau, sự khác nhau này nhỏ ở gần các nguồn, và ta bỏ qua nó. Hình ảnh giao thoa của @eq:itf-two-intensity vẫn có ở mỗi thời điểm, nhưng nó dịch chuyển. Một đường âm to có $\Delta = n\lambda + (f_2 - f_1)\lambda t$. Trong thời gian $1/|f_2 - f_1|$, mỗi đường âm to dịch tới chỗ của đường kế tiếp. Tại một điểm cố định, âm đi từ to sang nhỏ rồi trở lại $|f_2 - f_1|$ lần mỗi giây. Đó là hiện tượng [phách]{.idx key="phách!trong hình giao thoa"} của @eq:cpl-beats, giờ được thấy tại mỗi điểm của hình ảnh giao thoa. @sec:dsp-two-waves đã trình bày cùng tổng của hai tần số gần nhau dưới dạng một hình ảnh dịch chuyển dọc một đường thẳng.

::: example ex:itf-violins (Hai cây vĩ cầm không cho hình ảnh giao thoa ổn định)
Hai người chơi vĩ cầm đứng cách nhau $\qty{2.0}{m}$ trong một hội trường lớn. Cả hai lên dây theo $\qty{440}{Hz}$, nhưng người thứ hai chơi $\qty{441}{Hz}$. Lấy $v = \qty{343}{m/s}$, và bỏ qua tiếng vọng của hội trường. Hãy mô tả hình ảnh giao thoa, và tìm cường độ trung bình mà một người nghe nghe được.

*Lời giải.* Bước sóng là $\lambda = (\qty{343}{m/s})/(\qty{440}{Hz}) = \qty{0.7795}{m}$. Tại $t = 0$ hai cây vĩ cầm cùng pha, và ở xa các đường âm to là các đường của @eq:itf-far-angles. Hai đường đầu tiên ở $\theta = 0$ và ở $\sin\theta = \lambda/d = 0{,}3898$, $\theta = \qty{22.9}{°}$. Theo @eq:itf-two-tones, đường âm to ở $\theta = 0$ dịch tới $\qty{22.9}{°}$ trong $1/(\qty{1}{Hz}) = \qty{1}{s}$, về phía $S_1$, cây vĩ cầm có nốt thấp hơn (@fig:itf-two-tones). Một người nghe ngồi yên một chỗ nghe âm to lên rồi nhỏ đi mỗi giây một lần. Qua nhiều giây, $\cos\phi$ nhận mọi giá trị của nó thường xuyên như nhau, nên giá trị trung bình của nó bằng không. Theo @eq:itf-two-general, người nghe nghe được trung bình $I_1 + I_2$.

*Kiểm tra.* Hai số sóng khác nhau $2\pi(\qty{1}{Hz})/(\qty{343}{m/s}) = \qty{0.018}{rad/m}$. Trên một quãng đường $\qty{10}{m}$, điều này làm $\phi$ lệch đi $\qty{0.18}{rad}$, một phần nhỏ của một chu kì, nên ta có thể bỏ qua nó. Người chơi thật còn lệch cao độ và đổi pha với mỗi lần kéo vĩ, nên trong một hội trường thật hình ảnh giao thoa còn trôi đi một cách ngẫu nhiên.
:::

::: figure fig:itf-two-tones {fig=m2-12-two-tones width=1}
Cường độ trung bình của hai cây vĩ cầm tại ba thời điểm. Hãy đi theo đường âm to liền nét từ hình này sang hình sau, và quan sát người nghe $P$ đi từ một chỗ âm to sang một chỗ âm nhỏ.
:::

## Pha ngẫu nhiên {#sec:itf-random-phases}

Pha của một nguồn thật luôn trôi. Nếu độ lệch pha của hai nguồn nhảy một cách ngẫu nhiên nhiều lần trong khi đo, hình ảnh giao thoa dịch tới một chỗ mới sau mỗi lần nhảy. Micro hay tai lấy trung bình trên tất cả các hình ảnh này.

::: derivation der:itf-incoherent (Cường độ của các nguồn không kết hợp cộng với nhau)
Cho độ lệch pha của hai sóng tại $P$ là $\phi = \phi_P + \chi$, trong đó $\phi_P$ không đổi và $\chi$ thay đổi ngẫu nhiên. Cho mọi giá trị của $\chi$ trong một vòng trọn vẹn có cùng khả năng xảy ra. Giá trị trung bình của côsin theo $\chi$ là
$$ \langle\cos(\phi_P + \chi)\rangle = \frac{1}{2\pi}\int_0^{2\pi}\cos(\phi_P + \chi)\,\mathrm{d}\chi = \frac{\sin(\phi_P + 2\pi) - \sin\phi_P}{2\pi} = 0. $$
Khi đó giá trị trung bình của @eq:itf-two-general là
$$ \langle I\rangle = I_1 + I_2. $$ {#eq:itf-incoherent}
:::

Hai nguồn có độ lệch pha thay đổi ngẫu nhiên theo cách này là hai nguồn [không kết hợp]{.idx key="nguồn!không kết hợp"}. Với các nguồn không kết hợp, các cường độ cộng với nhau, tại mọi điểm. @fig:itf-incoherent cho thấy bốn hình ảnh giao thoa của hai loa trong @ex:itf-two-speakers, mỗi hình ứng với một [độ lệch pha ngẫu nhiên]{.idx key="độ lệch pha!ngẫu nhiên"} của các nguồn, và giá trị trung bình của nhiều hình như vậy. Mỗi hình có các góc âm to và âm nhỏ riêng, nhưng giá trị trung bình thì phẳng.

::: figure fig:itf-incoherent {fig=m2-12-incoherent width=1}
Các nguồn không kết hợp. (a) Bốn hình ảnh giao thoa, mỗi hình ứng với một độ lệch pha ngẫu nhiên của các nguồn: các cực tiểu dịch chuyển. (b) Giá trị trung bình của chúng trên nhiều pha: hãy so sánh mức của nó với đường $I/I_1 = 2$.
:::

Đó là lí do các nguồn trong đời sống hằng ngày không cho đường âm nhỏ nào. Hai cây vĩ cầm không bao giờ được lên dây đúng cùng một tần số, và pha của mỗi cây thay đổi khi người chơi kéo vĩ. Hai người nói chuyện dùng các tần số khác nhau, và các tần số này thay đổi từ âm này sang âm khác. Một ngọn đèn phát ánh sáng từ một số rất lớn nguyên tử. Mỗi nguyên tử phát một chuỗi sóng ngắn với pha riêng của nó. Vì vậy pha của ánh sáng từ một ngọn đèn thay đổi ngẫu nhiên, nhanh hơn nhiều so với khả năng theo dõi của mắt hay máy ảnh. Hai ngọn đèn luôn là hai nguồn không kết hợp. Cường độ của chúng cộng với nhau, và mặt bàn sáng đều.

## Tách một nguồn làm hai {#sec:itf-split}

Cách tạo hai nguồn kết hợp là lấy một nguồn và tách nó ra. Một điện thoại điều khiển hai loa qua một dây chia. Mỗi thay đổi về pha hay tần số của điện thoại tới cả hai loa cùng một lúc, nên $\varphi_1 - \varphi_2$ không đổi. Khi đó các đường âm nhỏ của @ex:itf-two-speakers đứng yên một chỗ. Hai điện thoại phát cùng một tệp âm thanh thì gần như kết hợp, nhưng không hoàn toàn. Mỗi điện thoại có đồng hồ riêng, và hai đồng hồ không bao giờ khớp nhau hoàn toàn. Hai tần số khác nhau một chút, và hình ảnh giao thoa trôi chậm qua căn phòng, như trong @sec:itf-two-tones. Một bài tập ở cuối chương đo sự trôi này.

[Thomas Young]{.idx key="Young, Thomas"} đã dùng cùng ý tưởng đó cho ánh sáng [@young1804]. Ông cho một chùm ánh sáng mặt trời hẹp đi vào một căn phòng tối và đặt một tấm bìa mỏng vào chùm sáng. Ánh sáng đi qua hai bên tấm bìa có cùng một nguồn, nên hai phần đó kết hợp. Trong bóng của tấm bìa, Young thấy các dải sáng và tối. Khi ông chặn ánh sáng ở một bên tấm bìa, các dải biến mất. Các dạng sau này của thí nghiệm chiếu sáng hai khe hẹp, hay hai lỗ nhỏ gần nhau, từ cùng một nguồn. Với ánh sáng đỏ có $\lambda = \qty{633}{nm}$, hai khe cách nhau $\qty{0.50}{mm}$ và một màn ở xa $\qty{2.0}{m}$, @eq:itf-far-angles cho các dải cách nhau $\lambda L/d = \qty{2.5}{mm}$, trong đó $L$ là khoảng cách tới màn và các góc nhỏ. Ánh sáng của hai ngọn đèn riêng rẽ không cho dải nào, vì lí do đã nêu ở @sec:itf-random-phases. Tập E3 Quang học trình bày thí nghiệm của Young và tính kết hợp của ánh sáng.

::: check chk:itf-coherence
1. Một bộ khuếch đại điều khiển hai loa, và hai dây của một loa bị đấu ngược. Ở xa trên đường trung trực, âm to hay nhỏ?
2. Hai âm thoa $\qty{256}{Hz}$ và $\qty{258}{Hz}$ cùng rung gần nhau. Một điểm cố định cần bao lâu để đi từ âm to sang âm nhỏ rồi trở lại âm to?
3. Tại một điểm, mỗi nguồn trong hai nguồn cho $I_1$ khi nguồn kia tắt. Cường độ trung bình tại điểm đó bằng bao nhiêu khi hai nguồn không kết hợp? Bằng bao nhiêu khi chúng kết hợp và cùng pha tại điểm đó?
4. Young tách một chùm ánh sáng mặt trời bằng một tấm bìa. Vì sao ánh sáng của hai ngọn đèn riêng rẽ, mỗi ngọn ở một bên tấm bìa, không cho dải nào?
:::
