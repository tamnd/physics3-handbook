---
title: Nhiễu xạ
source: content/M2-oscillations-and-waves/12-interference/04-itf-diffraction.md
source_hash: "c516bc29"
translator: agent:m1ch13
reviewed_by: ""
---

Bạn nghe được một người nói chuyện ở phòng bên qua một cánh cửa mở, nhưng bạn không nhìn thấy người đó. Sóng biển vào một [bến cảng]{.idx} qua cửa cảng rồi tới được các cầu tàu phía sau [đê chắn sóng]{.idx}. Ánh sáng từ cửa sổ tạo trên sàn một vệt sáng có mép sắc nét. Cả ba là sóng đi qua một khe hở. Chúng xử sự khác nhau vì bước sóng của chúng so với khe hở khác nhau. Mục này coi một khe hở là một dãy gồm rất nhiều nguồn, và dùng kết quả của @sec:itf-many-sum để tìm xem sóng lan rộng bao nhiêu phía sau khe.

## Nguyên lí Huygens {#sec:itf-huygens}

Năm 1690, [Christiaan Huygens]{.idx key="Huygens, Christiaan"} đưa ra một quy tắc dựng mỗi mặt sóng mới từ mặt sóng trước nó [@huygens1690]. **Nguyên lí Huygens** phát biểu: mỗi điểm của một mặt sóng đóng vai trò một nguồn nhỏ. Nó phát về phía trước một sóng cầu nhỏ, gọi là [sóng con]{.idx key="nguyên lí Huygens!sóng con"}, có tần số và pha của sóng tại điểm đó (@sec:wsp-spherical-waves). Sau thời gian $t$, mỗi sóng con có bán kính $vt$. Mặt sóng mới là mặt tiếp xúc với mọi sóng con, tức là đường bao của chúng.

@fig:itf-huygens-gap vẽ quy tắc này cho một mặt sóng phẳng trong không gian mở. Sóng con của mọi điểm có cùng bán kính, nên đường bao của chúng là một mặt phẳng, xa thêm một đoạn $vt$. Sóng đi thẳng, và không lan sang hai bên. Một sóng con riêng lẻ lan ra mọi phía. Về phía bên, mỗi sóng con bị các sóng con của những điểm bên cạnh triệt tiêu, vì chúng tới với đủ mọi pha.

Bây giờ đặt một bức tường có một khe hở trên đường đi của sóng phẳng. Bức tường chặn phần mặt sóng đập vào nó. Chỉ các điểm trong khe gửi sóng con về phía trước. Ở giữa khe, đường bao vẫn phẳng. Ở mỗi mép, sóng con của điểm cuối cùng không có điểm bên cạnh ở phía tường để triệt tiêu nó. Vì vậy đường bao uốn quanh mép khe, đi vào vùng phía sau tường.

::: figure fig:itf-huygens-gap {fig=m2-12-huygens-gap width=1}
Cách dựng Huygens. Nhìn đường bao của các sóng con: trong không gian mở nó là một mặt phẳng, còn phía sau một khe hở nó uốn quanh các mép khe.
:::

Quy tắc của Huygens, như đã phát biểu, có một chỗ sai. Một sóng con lan cả về phía sau lẫn phía trước, nhưng trong không gian mở không có sóng nào chạy ngược lại từ một mặt sóng. Ta chỉ dùng nửa phía trước của mỗi sóng con. Lí thuyết đầy đủ của [Fresnel]{.idx key="Fresnel, Augustin-Jean"} và [Kirchhoff]{.idx key="Kirchhoff, Gustav"}, trong Tập E3 (Quang học), loại bỏ sóng ngược và cho độ mạnh của mỗi sóng con theo từng hướng. Ở đây ta coi mỗi sóng con mạnh như nhau theo mọi hướng về phía trước. Lí thuyết đầy đủ làm độ mạnh này thay đổi chậm theo góc, và không làm dịch chuyển các số không tìm được dưới đây.

## Khe hở như nhiều nguồn {#sec:itf-gap}

Nguyên lí Huygens biến một khe hở thành một dãy nguồn. Xét một khe rộng $a$ trên một bức tường mỏng. Ở đây $a$ là bề rộng của khe; trong Chương 5 cũng chữ này là khoảng cách giữa các vật của một chuỗi. Một sóng phẳng tới thẳng góc, nên mọi điểm của khe nằm trên một mặt sóng và cùng pha. Khe dài hơn rất nhiều so với bề rộng, tức là một khe hẹp, và ta xét mặt phẳng vuông góc với chiều dài của nó. Ta nhìn ở rất xa phía sau khe.

Mỗi điểm của khe là một nguồn, và các nguồn xếp sát nhau không có khoảng trống. Vì vậy ta lấy $N$ nguồn với khoảng cách $d = a/N$ rồi cho $N$ tăng không giới hạn. Khi đó bước pha của @eq:itf-many-step nhỏ dần, còn tổng các bước pha qua khe giữ không đổi:

$$ \Phi = N\phi = k a\sin\theta . $$ {#eq:itf-gap-phase}

$\Phi$ là độ lệch pha qua cả khe, giữa các sóng từ hai mép của nó.

::: derivation der:itf-gap (Cường độ phía sau một khe hở)
Lấy $N$ nguồn với khoảng cách $d = a/N$, bước pha $\phi = kd\sin\theta = \Phi/N$. Khe cho qua một lượng sóng cố định, nên tổng biên độ của các nguồn, $A_0 = N A_1$, giữ nguyên khi $N$ tăng. Theo @eq:itf-many-sum, biên độ ở xa là

$$ |\tilde{\psi}| = \frac{A_0}{N} \left| \frac{\sin(\Phi/2)}{\sin(\Phi/(2N))} \right| = A_0 \left| \frac{\sin(\Phi/2)}{N\sin(\Phi/(2N))} \right| . $$

Khi $N$ tăng, góc $\Phi/(2N)$ nhỏ dần, và $\sin(\Phi/(2N)) \approx \Phi/(2N)$. Vậy $N\sin(\Phi/(2N)) \to \Phi/2$, và $|\tilde{\psi}| \to A_0|\sin(\Phi/2)/(\Phi/2)|$. Ở phía thẳng trước, $\Phi = 0$ và biên độ bằng $A_0$. Gọi $I_0$ là cường độ ở phía thẳng trước, cùng khoảng cách tới khe. Cường độ tỉ lệ với bình phương biên độ, nên

$$ I = I_0 \left[ \frac{\sin(\Phi/2)}{\Phi/2} \right]^2 , \qquad \Phi = k a\sin\theta . $$ {#eq:itf-gap-intensity}
:::

Cường độ bằng không ở chỗ $\Phi/2$ là một bội khác không của $\pi$, tức là ở chỗ $k a\sin\theta = 2\pi m$ với $m = \pm 1, \pm 2, \ldots$ Các số không đầu tiên ở

$$ \sin\theta = \frac{\lambda}{a} . $$ {#eq:itf-gap-zero}

Theo cách nhìn đa giác, rất nhiều mũi tên ngắn của khe tạo thành một cung trơn. Tại số không đầu tiên, cung khép lại thành một đường tròn đầy đủ: các sóng từ hai mép lệch nhau đúng một bước sóng.

Sự lan của sóng ra ngoài các mép của một khe hay một vật cản, vào vùng mà các tia thẳng để lại trong bóng tối, là **nhiễu xạ**. @eq:itf-gap-zero đo mức nhiễu xạ. Phía sau một khe rộng vài bước sóng, sóng tạo thành một chùm, và chùm lan ra tới góc cỡ $\lambda/a$ mỗi bên. Bên ngoài chùm trung tâm có các đỉnh phụ. Đỉnh cao nhất trong số đó có cường độ bằng $0{,}047$ cường độ của [đỉnh trung tâm]{.idx key="nhiễu xạ!đỉnh trung tâm"}.

Một khe hẹp hơn một bước sóng xử sự theo cách khác. Khi $a < \lambda$, @eq:itf-gap-zero cần $\sin\theta > 1$, nên không có số không nào. Khi đó sóng lan ra mọi hướng phía sau khe. Với $a = 0{,}5\lambda$, tại $\theta = \qty{90}{°}$, $\Phi/2 = \pi/2$ và @eq:itf-gap-intensity cho $I = (2/\pi)^2 I_0 = 0{,}41 I_0$. Một khe nhỏ không chặn được sóng: nó biến khe thành một nguồn mới phát ra một sóng lan rộng. @fig:itf-gap-pattern so sánh ba trường hợp.

::: figure fig:itf-gap-pattern {fig=m2-12-gap-pattern width=0.9 interactive=itf-gap}
Cường độ ở xa phía sau một khe theo hướng, với ba bề rộng của khe. Theo dõi đỉnh trung tâm hẹp lại khi khe rộng ra, và thấy rằng khe hẹp nhất không có số không nào.
:::

Các kết quả này đúng ở xa khe. Ở gần khe, hiệu đường đi từ khe không tăng tỉ lệ với $\sin\theta$, và hình ảnh có dạng khác. Hình ảnh của @eq:itf-gap-intensity hình thành ở khoảng cách lớn hơn cỡ $a^2/\lambda$.

## Âm qua cửa, sóng trong bến cảng {#sec:itf-door-harbour}

Một cánh cửa là một khe cao cỡ $\qty{2}{m}$ và rộng dưới $\qty{1}{m}$. Với một lỗ hình chữ nhật ở xa, hình ảnh trong mặt phẳng nằm ngang đi qua điểm giữa của lỗ tuân theo @eq:itf-gap-intensity, với $a$ bằng bề rộng. Bước sóng của tiếng nói và âm nhạc trong không khí từ vài xentimét đến vài mét, cùng cỡ với cánh cửa.

::: example ex:itf-door (Âm qua một cánh cửa)
Một cánh cửa rộng $a = \qty{0.90}{m}$ mở trên tường của một căn phòng. Âm từ hành lang tới cửa dưới dạng sóng phẳng, thẳng góc. Trong mặt phẳng nằm ngang, tìm xem âm lan ra trong phòng thế nào ở $f = \qty{200}{Hz}$ và ở $f = \qty{5.0}{kHz}$. Lấy $v = \qty{343}{m/s}$ [@cramer1993].

*Lời giải.* Ở $f = \qty{200}{Hz}$ bước sóng là $\lambda = v/f = \qty{1.715}{m}$. Bước sóng này dài hơn bề rộng cửa, nên @eq:itf-gap-zero sẽ cần $\sin\theta = \lambda/a = 1{,}715/0{,}90 = 1{,}91$. Không có số không nào, và âm lấp đầy căn phòng phía sau cửa. Ở $f = \qty{5.0}{kHz}$, $\lambda = v/f = \qty{0.0686}{m}$, và

$$ \sin\theta = \frac{\lambda}{a} = \frac{\qty{0.0686}{m}}{\qty{0.90}{m}} = 0.0762, \qquad \theta = \qty{4.4}{°} . $$

Các nốt cao đi qua cửa thành một chùm hẹp, lệch $\qty{4.4}{°}$ về mỗi bên của đường thẳng.

*Kiểm tra.* Hình ảnh ở xa hình thành ngoài khoảng $a^2/\lambda$. Ở $\qty{200}{Hz}$ khoảng này là $(\qty{0.90}{m})^2/\qty{1.715}{m} = \qty{0.47}{m}$, nằm trong mọi căn phòng. Ở $\qty{5.0}{kHz}$ nó là $(\qty{0.90}{m})^2/\qty{0.0686}{m} = \qty{11.8}{m}$. Một căn phòng bình thường ngắn hơn thế, nên gần cửa các nốt cao tạo thành một chùm rộng cỡ cánh cửa, như @fig:itf-door cho thấy. Cả hai kết quả bỏ qua các bức tường của phòng, vốn phản xạ âm và làm âm lan rộng thêm. Trong một căn phòng thật, bạn vẫn nghe được các nốt cao từ bên cạnh, nhưng ở đó chúng yếu hơn các nốt trầm.
:::

::: figure fig:itf-door {fig=m2-12-door width=1}
Âm trong một căn phòng phía sau cánh cửa, tính từ các sóng con trong khung cửa, tô màu theo cường độ so với cường độ lớn nhất ở cùng khoảng cách tới cửa. So sánh hai tần số: âm trầm lấp đầy căn phòng, còn âm cao ở lại trong một dải trước cửa.
:::

Cùng hiện tượng vật lí đó tác động lên sóng nước. Một bến cảng che chở tàu thuyền phía sau một đê chắn sóng có cửa cảng. Sóng đi qua cửa cảng lan vào trong cảng do nhiễu xạ.

::: example ex:itf-harbour (Sóng lừng qua cửa cảng)
Một con sóng lừng có chu kì $T = \qty{10}{s}$ tới thẳng góc một đê chắn sóng thẳng có cửa cảng rộng $a = \qty{200}{m}$. Nước sâu $h = \qty{10}{m}$ ở mọi nơi. Tìm bước sóng và góc của các số không đầu tiên phía sau cửa cảng.

*Lời giải.* Bước sóng suy ra từ hệ thức tán sắc của sóng nước, @eq:dsp-water. Với sóng dài như vậy, số hạng sức căng mặt ngoài nhỏ hơn một phần $10^7$ của số hạng trọng lực, nên $\omega^2 = gk\tanh(kh)$, với $\omega = 2\pi/T = \qty{0.628}{rad/s}$. Phương trình này không có nghiệm dạng đóng cho $k$. Máy tính cho $k = \qty{0.0680}{rad/m}$, nên $kh = 0{,}680$ và $\lambda = 2\pi/k = \qty{92.4}{m}$. Ở nước sâu, cùng chu kì sẽ cho bước sóng $gT^2/(2\pi) = \qty{156}{m}$, nên ở đây độ sâu có ảnh hưởng. Theo @eq:itf-gap-zero,

$$ \sin\theta = \frac{\lambda}{a} = \frac{\qty{92.4}{m}}{\qty{200}{m}} = 0.462, \qquad \theta = \qty{27.5}{°} . $$

*Kiểm tra.* $\sqrt{gk\tanh(kh)} = \sqrt{\const{g} \times \qty{0.0680}{rad/m} \times \tanh(0{,}680)} = \qty{0.628}{rad/s}$, đúng bằng $\omega$. Hình ảnh ở xa hình thành ngoài khoảng $a^2/\lambda = (\qty{200}{m})^2/\qty{92.4}{m} = \qty{433}{m}$, nên các số không ở $\qty{27.5}{°}$ mô tả bến cảng ở xa hơn khoảng nửa kilômét. Gần cửa cảng hơn, @fig:itf-harbour cho thấy một chùm rộng với sóng yếu hơn ở hai bên. Mô hình cũng cần độ sâu đồng đều và tường, bờ không phản xạ. Bến cảng thật không có cả hai điều này, và các kĩ sư kiểm tra thiết kế bằng mô hình máy tính và mô hình trong bể.
:::

::: figure fig:itf-harbour {fig=m2-12-harbour width=1}
Sóng phía sau một cửa cảng tại một thời điểm, tính từ các sóng con trong cửa cảng. Theo dõi các đỉnh sóng từ biển khơi qua cửa cảng: chúng chuyển thành các cung, và độ đậm của chúng cho thấy chỗ sóng mạnh.
:::

## Mép và bóng {#sec:itf-edges}

Nhiễu xạ cũng xảy ra ở một mép đơn lẻ, ví dụ mép của một toà nhà hay một quả đồi. Theo nguyên lí Huygens, các điểm của mặt sóng gần mép không có điểm bên cạnh ở một phía. Sóng con của chúng lan vào vùng bóng. Vì vậy mép của một cái bóng không sắc nét. Có thể ước lượng bề rộng của nó. Xét một điểm ở khoảng cách $L$ phía sau mép. Một điểm của mặt sóng cách mép một đoạn $s$ thì xa điểm đó hơn chính cái mép khoảng $s^2/(2L)$, khi $s \ll L$. Sóng con của các điểm có $s$ nhỏ hơn cỡ $\sqrt{\lambda L}$ tới nơi lệch nhau không quá nửa bước sóng, nên chúng cộng vào nhau mà không triệt tiêu. Sáng và tối chuyển tiếp trên một bề rộng cỡ $\sqrt{\lambda L}$ ở mép của bóng.

Với âm $\qty{1}{kHz}$, $\lambda = \qty{0.343}{m}$, ở $L = \qty{10}{m}$ phía sau một bức tường, $\sqrt{\lambda L} = \qty{1.9}{m}$. Mép của bóng âm là một chuyển tiếp rộng và mềm. Với ánh sáng đỏ $\qty{633}{nm}$ ở $L = \qty{2.0}{m}$ phía sau một mép, $\sqrt{\lambda L} = \qty{1.1}{mm}$. Mép của bóng ánh sáng trông sắc nét với mắt, nhưng thực ra không phải vậy.

## Cùng hình ảnh với ánh sáng {#sec:itf-light}

Ánh sáng cũng là sóng, với bước sóng từ khoảng $\qty{0.4}{\mu m}$ đến $\qty{0.7}{\mu m}$. Năm 1804, Thomas Young mô tả các vân sáng và tối bên trong và bên cạnh bóng của một tấm bìa hẹp, và ông giải thích chúng bằng giao thoa [@young1804]. Các khe hở trong đời sống hằng ngày, một cửa sổ hay một cánh cửa, rộng hơn các bước sóng này khoảng một triệu lần. Vì vậy theo @eq:itf-gap-zero, ánh sáng đi qua chúng với độ lan cỡ một phần triệu radian, và nó có vẻ truyền theo đường thẳng. Để thấy nhiễu xạ của ánh sáng, ta cần một khe chỉ rộng vài bước sóng.

Lấy một khe rộng $a = \qty{0.10}{mm}$ và ánh sáng đỏ của một [laser]{.idx}, $\lambda = \qty{633}{nm}$. Ánh sáng tới khe dưới dạng sóng phẳng, thẳng góc. Một màn đặt cách khe $L = \qty{2.0}{m}$, xa hơn rất nhiều so với $a^2/\lambda = \qty{1.6}{cm}$. Các chỗ tối đầu tiên ở

$$ \sin\theta = \frac{\lambda}{a} = \frac{\qty{633}{nm}}{\qty{0.10}{mm}} = 0.00633, \qquad \theta = \qty{0.363}{°} . $$

Với góc nhỏ này $\tan\theta \approx \sin\theta$, nên trên màn chúng cách điểm giữa $L\tan\theta = \qty{2.0}{m} \times 0{,}00633 = \qty{12.7}{mm}$. Vân trung tâm rộng $\qty{25}{mm}$, rộng gấp 250 lần khe. @fig:itf-slit-light vẽ hình ảnh này. Nó có cùng dạng với âm qua cánh cửa và sóng lừng qua cửa cảng. Chỉ có tỉ lệ là khác. Tập E3 (Quang học) tiếp tục từ đây, với các khe, cách tử và độ nét của ảnh tạo bởi thấu kính và mắt.

::: figure fig:itf-slit-light {fig=m2-12-slit-light width=1}
Ánh sáng đỏ qua một khe hẹp, trên một màn ở xa. Dải màn được tô theo một thang nén để các vân bên yếu hiện ra. So sánh nó với đồ thị bên dưới, vẽ theo cường độ thật.
:::

::: check chk:itf-diffraction
1. Một sóng phẳng đi qua một khe rộng bốn bước sóng, thẳng góc. Ở xa, số không đầu tiên ở góc nào?
2. Tại sao bạn nghe được một người ở sau mép một cánh cửa mở, nhưng không nhìn thấy người đó?
3. Bạn giảm bề rộng của một khe cho ánh sáng đi một nửa. Bề rộng của vân trung tâm trên một màn ở xa thay đổi thế nào?
4. Theo nguyên lí Huygens, mọi điểm của một mặt sóng phẳng gửi sóng con ra mọi phía. Tại sao sóng phẳng trong không gian mở không lan sang hai bên?
:::
