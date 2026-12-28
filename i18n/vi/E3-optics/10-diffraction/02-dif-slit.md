---
title: Nhiễu xạ qua một khe
source: content/E3-optics/10-diffraction/02-dif-slit.md
source_hash: "027529f0"
translator: agent
reviewed_by: ""
---

M2 đã tìm cách âm thanh loe ra sau một cánh cửa. M2 coi ô cửa như một hàng gồm nhiều nguồn, cộng chúng như một cấp số nhân, rồi cho số nguồn tăng lên (M2, Chương 12, @eq:itf-gap-intensity). Ánh sáng qua một khe tuân theo cùng định luật đó. Trong trường xa, tổng của @sec:dif-huygens-fresnel trở thành một tích phân ngắn, và một chuỗi phasor cho thấy hình dạng của kết quả. Mục này tìm ảnh nhiễu xạ của khe theo cả hai cách. Sau đó mục trả lời câu hỏi của @fig:dif-predict.

## Tổng trên khe

Xét một khe dài có độ rộng $a$, được chiếu vuông góc bằng ánh sáng bước sóng $\lambda$, và nhìn ở xa, nơi $N_\mathrm{F} \ll 1$. Một điểm trên màn nằm theo hướng $\theta$ tính từ giữa khe. Sóng con từ điểm $x'$ của khe có đường đi ngắn hơn, $r = r_0 - x'\sin\theta$, trong đó $r_0$ là đường đi từ giữa khe. Mọi thừa số khác của @eq:dif-huygens-fresnel như nhau với mọi sóng con. Nên trường tại màn bằng một hằng số $C$ nhân với một tích phân:
$$ E(\theta) = C\int_{-a/2}^{a/2} e^{ikx'\sin\theta}\,\mathrm{d}x' . $$
Tích phân của hàm mũ bằng chính hàm mũ chia cho thừa số đứng trước $x'$:
$$ \int_{-a/2}^{a/2} e^{ikx'\sin\theta}\,\mathrm{d}x' = \frac{e^{ika\sin\theta/2} - e^{-ika\sin\theta/2}}{ik\sin\theta} = \frac{2\sin(ka\sin\theta/2)}{k\sin\theta} . $$
Kí hiệu $\beta$ là góc $ka\sin\theta/2$. Khi đó tích phân bằng $a\sin\beta/\beta$. Ở phía thẳng trước $\beta = 0$, và tích phân bằng $a$, nên trường ở đó là $E(0) = Ca$. Độ rọi năng lượng tỉ lệ với bình phương của trường, và
$$ I = I_0\left(\frac{\sin\beta}{\beta}\right)^2 , \qquad \beta = \frac{\pi a\sin\theta}{\lambda} . $$ {#eq:dif-slit}
Ở đây $I_0$ là độ rọi năng lượng ở phía thẳng trước. Ảnh của @eq:dif-slit là **ảnh nhiễu xạ qua một khe**. Đó là định luật của M2 với $\Phi = 2\beta$, giờ tìm được chỉ trong một bước.

Tích phân này không chỉ là một mẹo tính. Nó cộng trường của lỗ với pha $e^{ikx'\sin\theta}$, pha này tăng tỉ lệ với $x'$. Tổng này là biến đổi Fourier của trường trong lỗ (math3:N8). Nên ảnh nhiễu xạ xa của mọi lỗ là biến đổi Fourier của trường trong lỗ, và với một khe thì trường có dạng hình hộp. Chương 11 xây dựng cả một nhánh của quang học trên điều này.

## Cung phasor

Vì sao ảnh nhiễu xạ giảm về không ở một số góc? Chia khe thành nhiều dải hẹp có độ rộng bằng nhau. Mỗi dải gửi một sóng con có cùng độ mạnh, tức là một phasor ngắn. Theo hướng $\theta$, mỗi dải ở xa màn hơn dải bên cạnh một chút, cùng một lượng như nhau. Nên mỗi phasor quay so với phasor trước nó cùng một góc nhỏ. Đặt chúng nối đuôi nhau, và chúng uốn thành một cung tròn (@fig:dif-slit-phasors).

::: figure fig:dif-slit-phasors {fig=e3-10-slit-phasors width=1 interactive=dif-slit}
Các phasor của các dải của một khe, nối đuôi nhau, với tổng vẽ từ đầu chuỗi tới cuối chuỗi. Độ dài của chuỗi là $E_0$, trường ở phía thẳng trước. (a) Tại $\beta = \pi/2$, chuỗi là nửa đường tròn, và tổng có độ dài $0{,}637E_0$. (b) Tại $\beta = \pi$, chuỗi khép thành một đường tròn đầy đủ, và tổng bằng không. (c) Tại $\beta = 3\pi/2$, chuỗi cuộn được một vòng rưỡi, và tổng có độ dài $0{,}212E_0$. Trong hình động, hãy đặt độ rộng của khe và góc, rồi xem chuỗi cuộn lại khi ảnh nhiễu xạ loe rộng ra.
:::

Ở phía thẳng trước, mọi phasor cùng chỉ một hướng. Chuỗi của chúng thẳng, có độ dài $E_0$. Ở góc khác, chuỗi giữ độ dài $E_0$ nhưng bị uốn cong. Các dải ở hai mép có đường đi chênh nhau $a\sin\theta$. Nên từ phasor đầu tới phasor cuối, chuỗi quay một góc $ka\sin\theta = 2\beta$. Một cung có độ dài $s$ quay một góc $\phi$ thì có bán kính $s/\phi$. Dây cung thẳng nối hai đầu cung có độ dài $2(s/\phi)\sin(\phi/2)$. Thay $s = E_0$ và $\phi = 2\beta$:
$$ E = \frac{2E_0}{2\beta}\sin\beta = E_0\,\frac{\sin\beta}{\beta} . $$
Đây lại là trường của @eq:dif-slit, giờ tìm được từ một hình vẽ.

Hình vẽ cho thấy các điểm không từ đâu ra. Khi chuỗi quay đủ một vòng, $2\beta = 2\pi$, chuỗi khép thành đường tròn và tổng bằng không. Một cách khác để thấy điều này là ghép các dải thành cặp. Ở góc này, hai mép có đường đi chênh nhau một bước sóng. Khi đó mỗi dải ở nửa trên của khe có một bạn cặp thấp hơn $a/2$, với đường đi chênh nửa bước sóng. Hai dải này triệt tiêu nhau, và mọi cặp khác cũng vậy. Hai, ba hay nhiều vòng đầy đủ lại khép chuỗi. Nên các điểm không nằm ở chỗ
$$ a\sin\theta = m\lambda , \qquad m = \pm 1, \pm 2, \ldots $$ {#eq:dif-slit-zeros}
Trường hợp $m = 0$ không phải điểm không, vì ở đó chuỗi thẳng.

## Điểm không và vân sáng phụ

@fig:dif-sinc vẽ @eq:dif-slit theo $\beta/\pi$. Vân sáng giữa trải từ $\beta = -\pi$ tới $\beta = \pi$. Các vân sáng phụ nằm giữa các điểm không, và mỗi vân rộng bằng nửa vân sáng giữa. Chúng yếu. Ở đỉnh của vân sáng phụ thứ nhất, chuỗi đã cuộn khoảng một vòng rưỡi. Tổng của chuỗi chỉ bằng đường kính của một đường tròn nhỏ. Vân sáng phụ thứ nhất có 4,7 phần trăm độ rọi năng lượng ở tâm, và vân thứ hai có 1,6 phần trăm.

::: figure fig:dif-sinc {fig=e3-10-sinc width=1}
Ảnh nhiễu xạ qua một khe, @eq:dif-slit, theo $\beta/\pi$, (a) trên thang tuyến tính và (b) trên thang cao gấp mười lần để thấy các vân sáng phụ. Các điểm không nằm ở các số nguyên. Hai vân sáng phụ đầu tiên đạt 0,047 và 0,016 của tâm, tại $\beta = 1{,}430\pi$ và $2{,}459\pi$, hơi lệch vào trong so với điểm giữa của hai điểm không.
:::

Đỉnh của các vân sáng phụ nằm gần tâm hơn một chút so với điểm giữa của hai điểm không. Ở đó thừa số giảm dần $1/\beta^2$ kéo đỉnh vào trong. Các đỉnh nằm ở chỗ độ dốc của $\sin\beta/\beta$ bằng không, tại $\tan\beta = \beta$ (@exr:dif-side-maxima). Phần lớn ánh sáng ở lại trong vân sáng giữa. Lấy tổng của @eq:dif-slit trên mọi góc thì thấy 90 phần trăm ánh sáng qua khe rơi vào giữa hai điểm không đầu tiên. Chương 7 vẽ vân của hai khe như thể mỗi khe không có độ rộng. Khe thật có độ rộng, và vân của hai khe được nhân với ảnh nhiễu xạ của một khe, như @exr:dif-double-slit tính ra.

## Khe hẹp, vân rộng

Giờ quay lại bức tường. Khe rộng hơn nhiều so với bước sóng làm ánh sáng loe ra theo những góc nhỏ, nên $\sin\theta \approx \theta$. Một điểm ở độ cao $y$ trên bức tường cách khoảng $L$ nằm ở $\theta = y/L$. Hai điểm không thứ nhất, $m = \pm 1$, nằm ở $y = \pm\lambda L/a$. Độ rộng của vân sáng giữa giữa hai điểm đó là
$$ W = \frac{2\lambda L}{a} . $$ {#eq:dif-band-width}
Khe càng hẹp thì vân càng rộng.

::: example ex:dif-slit-band (Vân sáng giữa của một khe)
Bút laser đỏ \qty{650}{nm} chiếu vào một khe rộng \qty{0.10}{mm}. Tìm độ rộng của vân sáng giữa trên bức tường cách \qty{2.0}{m}.

*Ước lượng.* Chương 1 cho độ loe khoảng $\lambda/a$ mỗi bên, ở đây là $6{,}5 \times 10^{-3}$ rad. Ở \qty{2.0}{m}, độ loe này vào khoảng \qty{13}{mm} mỗi phía, nên vân phải rộng khoảng \qty{26}{mm}.

*Lời giải.* Trước hết kiểm tra rằng bức tường nằm trong trường xa. Với $b = \qty{0.050}{mm}$, @eq:dif-fresnel-number cho $N_\mathrm{F} = (5{,}0 \times 10^{-5})^2/(650 \times 10^{-9} \times 2{,}0) = 1{,}9 \times 10^{-3}$, nhỏ hơn 1 rất nhiều. Khi đó @eq:dif-band-width cho
$$ W = \frac{2 \times 650 \times 10^{-9}\,\mathrm{m} \times 2.0\,\mathrm{m}}{1.0 \times 10^{-4}\,\mathrm{m}} = \qty{26.0}{mm} . $$

*Kiểm tra.* Góc $6{,}5 \times 10^{-3}$ rad nhỏ, nên bước $\sin\theta \approx \theta$ sai ít hơn một phần $10^5$. M2 tìm được \qty{25}{mm} cho cùng khe đó trong ánh sáng \qty{633}{nm}, khớp với kết quả này. Vân rộng gấp 260 lần khe.
:::

Điều này trả lời câu hỏi của @fig:dif-predict. Khi hai lưỡi dao khép từ 0,10 xuống \qty{0.05}{mm}, vân sáng giữa rộng ra từ 26 lên \qty{52}{mm} (@fig:dif-slit-widths). Vân cũng tối đi nhiều. Trường ở phía thẳng trước là $Ca$, nên độ rọi năng lượng ở tâm tỉ lệ với $a^2$. Độ rộng giảm một nửa thì cho qua một nửa ánh sáng, và trải phần đó ra gấp đôi độ rộng. Nên tâm giảm còn một phần tư.

::: figure fig:dif-slit-widths {fig=e3-10-slit-widths width=1}
Ảnh nhiễu xạ trên bức tường cách \qty{2.0}{m} sau một khe, trong ánh sáng đỏ \qty{650}{nm}, với các khe rộng 0,20; 0,10 và \qty{0.05}{mm}. Các vân sáng giữa rộng 13, 26 và \qty{52}{mm}. Cả ba đường cong lấy độ rọi năng lượng ở tâm của khe rộng nhất làm đơn vị. Mỗi lần khe hẹp đi một nửa, tâm giảm còn một phần tư.
:::

## Lỗ chữ nhật

Lỗ chữ nhật có độ rộng $a_x$ và chiều cao $a_y$ là một khe theo cả hai hướng cùng lúc. Pha của sóng con giờ phụ thuộc vào cả hai tọa độ, $x'$ theo chiều ngang và $y'$ theo chiều lên. Lấy $\theta_x$ và $\theta_y$ là các góc của điểm xa sang bên và lên trên. Khi đó thừa số pha là $e^{ikx'\sin\theta_x}e^{iky'\sin\theta_y}$, và tích phân trên hình chữ nhật tách thành tích của hai tích phân khe. Vậy
$$ I = I_0\left(\frac{\sin\beta_x}{\beta_x}\right)^2\left(\frac{\sin\beta_y}{\beta_y}\right)^2 , \qquad \beta_x = \frac{\pi a_x\sin\theta_x}{\lambda} , \quad \beta_y = \frac{\pi a_y\sin\theta_y}{\lambda} . $$ {#eq:dif-rectangle}
Ảnh nhiễu xạ là một lưới đốm sáng, các đốm sáng nhất nằm dọc theo hai trục (@fig:dif-rectangle). Cạnh hẹp của lỗ cho độ loe rộng. Lỗ rộng và thấp cho ảnh nhiễu xạ hẹp và cao.

::: figure fig:dif-rectangle {fig=e3-10-rectangle width=1}
(a) Lỗ chữ nhật rộng \qty{0.20}{mm} và cao \qty{0.10}{mm}. (b) Ảnh nhiễu xạ xa của lỗ trên bức tường cách \qty{2.0}{m} trong ánh sáng đỏ \qty{650}{nm}, tính từ @eq:dif-rectangle và tô bóng theo thang logarit. Đốm sáng giữa rộng \qty{13}{mm} và cao \qty{26}{mm}, xoay một góc vuông so với hình dạng của lỗ.
:::

::: check chk:dif-slit
1. Trên bức tường cách \qty{2.0}{m}, hai điểm không thứ nhất của một khe nằm cách tâm \qty{10}{mm} mỗi bên trong ánh sáng \qty{650}{nm}. Tìm độ rộng của khe.
2. Vì sao điểm không thứ nhất nằm ở chỗ hai mép có đường đi chênh nhau một bước sóng, chứ không phải nửa bước sóng?
3. Tìm độ rọi năng lượng của @eq:dif-slit tại $\beta = \pi/2$, và góc mà tại đó nó giảm tới giá trị này với khe của @ex:dif-slit-band.
4. Một khe được làm rộng gấp ba. Độ rộng của vân sáng giữa và độ rọi năng lượng ở tâm vân thay đổi bao nhiêu lần?
:::
