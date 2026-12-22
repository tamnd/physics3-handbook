---
title: Lực cản
source: content/M1-mechanics/04-everyday-forces/06-drag.md
source_hash: "03eb1845"
translator: agent:m1ch04
reviewed_by: ""
---

Thả một hòn đá và một tờ lọc cà phê: hòn đá đã chạm sàn mà tờ lọc vẫn còn lững lờ rơi. Khác nhau là do không khí. Một vật chuyển động trong không khí hay trong nước đẩy chất lưu ra khỏi đường đi của nó, và chất lưu đẩy ngược lại. Lực này là lực cản. Nó ngược chiều với vận tốc của vật so với chất lưu, và nó tăng theo tốc độ. Lực cản quyết định tốc độ lớn nhất của một giọt mưa đang rơi, của một người nhảy dù và của những tờ lọc cà phê trong câu hỏi Dự đoán.

## Hai định luật của lực cản

**Lực cản** $\mathbf{F}_D$ tác dụng lên một vật ngược chiều với vận tốc của vật so với chất lưu. Độ lớn của nó phụ thuộc vào tốc độ $v$, vào kích thước và hình dạng của vật, và vào chất lưu. Không có một công thức duy nhất cho mọi trường hợp, nhưng hai định luật đơn giản bao quát hai đầu của khoảng tốc độ.

::: model mod:drag (Lực cản bậc nhất và bậc hai) {lean="none: two empirical models; the evidence is the raindrop data of Gunn and Kinzer and the filter lab"}
Với một vật nhỏ chuyển động chậm, lực cản tỉ lệ bậc nhất với tốc độ:
$$ F_D = bv. $$ {#eq:drag-linear}
Với một quả cầu đường kính $d$ trong chất lưu có [độ nhớt]{.idx} $\eta$, [Stokes]{.idx key="định luật Stokes"} tìm được $b = 3\pi\eta d$. Với một vật lớn chuyển động nhanh, lực cản tỉ lệ với bình phương tốc độ:
$$ F_D = \tfrac12 C_\mathrm{D}\rho A v^2. $$ {#eq:drag-quadratic}
Ở đây $\rho$ là khối lượng riêng của chất lưu, $A$ là diện tích của vật nhìn từ phía trước, và [hệ số cản]{.idx} $C_\mathrm{D}$ là một con số phụ thuộc vào hình dạng. Với quả cầu $C_\mathrm{D} \approx 0{,}47$, còn với một người đang rơi $C_\mathrm{D}$ vào khoảng 0,6 đến 1. Mô hình giả thiết vật nằm trong một chất lưu đứng yên ở xa vật, với dòng chảy dừng quanh vật.
:::

Hai định luật đến từ hai quá trình khác nhau. [Lực cản bậc nhất]{.idx key="lực cản tuyến tính"} đến từ độ nhớt của chất lưu: các lớp chất lưu gần vật trượt lên nhau, và chúng chống lại sự trượt đó, như mật ong. [Lực cản bậc hai]{.idx} đến từ quán tính của chất lưu: mỗi giây vật đẩy một khối lượng chất lưu $\rho A v$ lên tới tốc độ cỡ $v$, và việc này cần một lực cỡ $\rho A v^2$. @fig:stokes-vs-quadratic so sánh hai định luật cho một quả bóng 1 cm trong không khí.

::: figure fig:stokes-vs-quadratic {fig=m1-04-stokes-vs-quadratic width=0.85}
Lực cản tác dụng lên một quả bóng đường kính 1 cm trong không khí theo tốc độ, trên các trục logarit. Lực cản bậc nhất (Stokes) $3\pi\eta d v$ có hệ số góc 1, còn lực cản bậc hai $\tfrac12 C_\mathrm{D}\rho A v^2$ với $C_\mathrm{D} = 0{,}47$ có hệ số góc 2. Hai lực bằng nhau ở 7,7 cm/s. Trên tốc độ này lực cản bậc hai là lực lớn hơn trong hai lực. Nó chỉ là định luật đúng khi tốc độ lớn hơn khoảng 1,5 m/s, nơi $\mathrm{Re}$ lớn hơn $10^3$.
:::

Khi nào dùng định luật nào? Với quả cầu, tỉ số giữa lực cản bậc hai và lực cản bậc nhất là
$$ \frac{\tfrac12 C_\mathrm{D}\rho\,(\pi d^2/4)\,v^2}{3\pi\eta d v} = \frac{C_\mathrm{D}}{24}\,\frac{\rho v d}{\eta}. $$
Số $\mathrm{Re} = \rho v d/\eta$ là [số Reynolds]{.idx}. Nó không có đơn vị, và nó so sánh quán tính của chất lưu với độ nhớt của nó. Khi $\mathrm{Re}$ nhỏ hơn 1 nhiều, lực cản là bậc nhất. Khi $\mathrm{Re}$ trong khoảng $10^3$ đến $10^5$, lực cản là bậc hai với $C_\mathrm{D}$ gần như không đổi. Ở giữa, không định luật nào đúng hoàn toàn. @fig:reynolds-scale đặt một số vật chuyển động lên thang này. Một con vi khuẩn sống ở $\mathrm{Re} \approx 3 \times 10^{-5}$, nơi quán tính không đáng kể, và nó dừng ngay lập tức khi ngừng bơi. Một người đi xe đạp, một quả bóng và một chiếc ô tô ở $\mathrm{Re}$ từ $10^5$ đến $10^6$, nơi lực cản là bậc hai. Tập M5, về chất lưu, là nơi trình bày đầy đủ số Reynolds và dòng chảy quanh các vật.

::: figure fig:reynolds-scale {fig=m1-04-reynolds-scale width=1.0}
Các vật chuyển động trên thang logarit của số Reynolds $\mathrm{Re} = \rho v d/\eta$. Từ trái sang phải: một con vi khuẩn đang bơi ($3 \times 10^{-5}$), một giọt sương mù ($0{,}016$), một giọt mưa 0,1 mm (1,8), một giọt mưa 2 mm (860). Tiếp theo là một quả bóng quần vợt bay với tốc độ 30 m/s ($1{,}3 \times 10^5$), một người đi xe đạp ($3 \times 10^5$) và một máy bay đang bay ($7 \times 10^7$). Lực cản bậc nhất đúng ở bên trái, lực cản bậc hai ở giữa và bên phải.
:::

## Tốc độ giới hạn

Thả một vật không vận tốc đầu. Lúc đầu nó chậm, nên lực cản nhỏ, và nó rơi với gia tốc $g$. Khi tốc độ tăng, lực cản tăng, và hợp lực nhỏ đi. Vật tiến dần tới tốc độ mà tại đó lực cản bằng trọng lượng. Khi đó hợp lực bằng không, và vật rơi với tốc độ không đổi. Tốc độ này là **tốc độ giới hạn** $v_t$.

Với lực cản bậc hai, $mg = \tfrac12 C_\mathrm{D}\rho A v_t^2$ cho
$$ v_t = \sqrt{\frac{2mg}{C_\mathrm{D}\rho A}}. $$ {#eq:terminal-speed}
Vật nặng có diện tích nhỏ rơi nhanh. Với lực cản bậc nhất, $mg = bv_t$ cho $v_t = mg/b$.

Đây là câu trả lời cho câu hỏi Dự đoán. Một chồng bốn tờ lọc cà phê có trọng lượng gấp bốn một tờ, mà hình dạng và diện tích như nhau. Với lực cản bậc hai, tốc độ giới hạn của chồng tờ lọc lớn gấp $\sqrt{4} = 2$ lần. Các tờ lọc đạt tốc độ giới hạn sớm trong lúc rơi, nên chồng tờ lọc rơi từ độ cao 2 m trong khoảng thời gian chỉ hơn một nửa: mô hình cho 1,07 s so với 1,90 s. @lab:coffee-filters kiểm tra điều này với 1 đến 5 tờ lọc.

## Rơi với lực cản bậc hai

Chọn trục $y$ hướng xuống, để $v > 0$ là tốc độ rơi. Viết lực cản dưới dạng $F_D = Bv^2$ với $B = \tfrac12 C_\mathrm{D}\rho A$, để $v_t = \sqrt{mg/B}$. Định luật 2 Newton cho
$$ m\dot{v} = mg - Bv^2, \qquad \dot{v} = g\left(1 - \frac{v^2}{v_t^2}\right). $$ {#eq:fall-drag}

::: derivation der:fall-quadratic-drag (Rơi không vận tốc đầu với lực cản bậc hai)
Tách biến trong @eq:fall-drag: $\mathrm{d}v/(1 - v^2/v_t^2) = g\,\mathrm{d}t$. Với $u = v/v_t$, vế trái là $v_t\,\mathrm{d}u/(1 - u^2)$, và $\int_0^u \mathrm{d}u'/(1 - u'^2) = \operatorname{artanh} u$ với $0 \le u < 1$. Với $v = 0$ tại $t = 0$, ta được $v_t \operatorname{artanh}(v/v_t) = gt$, nên
$$ v(t) = v_t \tanh\frac{gt}{v_t}. $$ {#eq:fall-tanh}
Đối số $gt/v_t$ không có đơn vị, vì $v_t/g$ là một thời gian. Khi $t$ nhỏ, $\tanh z \approx z$ và $v \approx gt$, tức là rơi tự do. Khi $t$ lớn, $\tanh z \to 1$ và $v \to v_t$.
:::

Thời gian $v_t/g$ đặt thang đo cho chuyển động rơi. Sau $2v_t/g$, tốc độ bằng $\tanh 2 = 96$ phần trăm của $v_t$, và sau $3v_t/g$ nó bằng 99,5 phần trăm. Lấy tích phân thêm một lần, quãng đường rơi được là $y = (v_t^2/g)\ln\cosh(gt/v_t)$. @fig:fall-with-drag vẽ tốc độ của ba chồng tờ lọc cà phê.

::: figure fig:fall-with-drag {fig=m1-04-fall-with-drag width=0.85 interactive=fall-with-drag}
Tốc độ theo thời gian khi rơi không vận tốc đầu với lực cản bậc hai, @eq:fall-tanh, cho các chồng 1, 2 và 4 tờ lọc cà phê với $C_\mathrm{D}A = \qty{0.0135}{m^2}$ và 1,0 g cho mỗi tờ. Các tốc độ giới hạn là 1,10; 1,55 và 2,20 m/s. Đường nét đứt là rơi tự do, $v = gt$. Trong hình động, bạn chọn khối lượng và diện tích, và đường cong cùng tốc độ giới hạn của nó thay đổi theo.
:::

::: simulation sim:drag-fall (Các tờ lọc cà phê, từng bước một) {sim=trajectory}
Chương trình `sims/M1/trajectory` của Chương 2 cũng thả các tờ lọc cà phê. Với $C_\mathrm{D}A = \qty{0.0135}{m^2}$, \qty{1.0}{g} cho mỗi tờ và không khí có khối lượng riêng \qty{1.204}{kg/m^3}, nó cho các tốc độ giới hạn 1,10; 1,55; 1,90; 2,20 và 2,46 m/s với 1 đến 5 tờ. Một lần rơi từ \qty{2}{m} mất \qty{1.90}{s} với một tờ và \qty{1.07}{s} với bốn tờ, và năm tờ chuyển động với 98 phần trăm của $v_t$ sau \qty{1}{m}. Tốc độ của các bước khớp với @eq:fall-tanh đến khoảng $10^{-10}$ m/s. Thay đổi khối lượng bằng cờ `-filter-mass`, diện tích bằng `-cda` và độ cao bằng `-height`.
:::

Với lực cản bậc nhất, cùng phương trình đó với $bv$ thay cho $Bv^2$ cho $v = v_t\,(1 - e^{-t/\tau})$ với $\tau = m/b$ và $v_t = g\tau$. Chương 3 đã giải phương trình này cho một lực không đổi có lực cản bậc nhất.

::: example ex:skydiver (Người nhảy dù và giọt mưa)
Tìm tốc độ giới hạn của một [người nhảy dù]{.idx} 80 kg, kể cả trang bị, rơi ở tư thế nằm sấp với $C_\mathrm{D} = 0{,}60$ và $A = \qty{0.70}{m^2}$, trong không khí có khối lượng riêng $\qty{1.20}{kg/m^3}$. Sau đó tìm tốc độ giới hạn của một giọt mưa có đường kính $d = \qty{2.0}{mm}$, với hệ số cản 0,50. Lấy $g = \const{g}$.

@fig:ex-skydiver-fbd vẽ hai lực khi vật rơi với tốc độ giới hạn: trọng lượng hướng xuống và lực cản hướng lên, có độ lớn bằng nhau. Với người nhảy dù, $C_\mathrm{D}A = 0{,}60 \times \qty{0.70}{m^2} = \qty{0.42}{m^2}$, và @eq:terminal-speed cho
$$ v_t = \sqrt{\frac{2 \times \qty{80}{kg} \times \const{g}}{0.60 \times \qty{1.20}{kg/m^3} \times \qty{0.70}{m^2}}} = \qty{56}{m/s}, $$
khoảng 200 km/h. Thang thời gian là $v_t/g = \qty{5.7}{s}$, nên chị đạt 96 phần trăm của $v_t$ sau 11 s, và lúc đó chị đã rơi khoảng 420 m.

Giọt mưa có khối lượng $m = \rho_\text{water}\pi d^3/6 = \qty{998}{kg/m^3} \times \pi \times (\qty{2.0e-3}{m})^3/6 = \qty{4.18e-6}{kg}$ và diện tích $A = \pi d^2/4 = \qty{3.14e-6}{m^2}$. Khi đó
$$ v_t = \sqrt{\frac{2 \times \qty{4.18e-6}{kg} \times \const{g}}{0.50 \times \qty{1.20}{kg/m^3} \times \qty{3.14e-6}{m^2}}} = \qty{6.6}{m/s}. $$
Các giọt mưa cỡ này đo được rơi với tốc độ 6,5 m/s. Thang thời gian là $v_t/g = \qty{0.67}{s}$, nên một giọt mưa rơi từ đám mây ở độ cao $h = \qty{1}{km}$ gần như rơi suốt quãng đường với tốc độ giới hạn. Nếu không có lực cản, nó sẽ chạm đất với tốc độ $\sqrt{2gh} = \qty{140}{m/s}$.
:::

::: figure fig:ex-skydiver-fbd {fig=m1-04-ex-skydiver-fbd width=0.7}
@ex:skydiver. Các giản đồ lực khi rơi với tốc độ giới hạn, không cùng tỉ lệ. (a) Người nhảy dù nằm sấp, với trọng lượng 785 N và một lực cản bằng nó hướng lên. (b) Giọt mưa 2 mm, với trọng lượng $\qty{4.1e-5}{N}$ và một lực cản bằng nó hướng lên.
:::

## Giọt mưa

Năm 1949, [Ross Gunn và Gilbert Kinzer]{.idx key="Gunn và Kinzer"} đo tốc độ giới hạn của các giọt nước trong không khí lặng, với đường kính từ 0,1 mm đến 5,8 mm [@gunn1949]. Họ tích điện cho từng giọt và đo thời gian nó rơi qua hai vòng cảm ứng điện tích, sau một quãng rơi đủ dài để đạt tốc độ giới hạn. Bảng số liệu của họ đến nay vẫn là số liệu chuẩn. @fig:raindrop-vt so sánh nó với hai định luật lực cản.

::: figure fig:raindrop-vt {fig=m1-04-raindrop-vt width=0.9}
Tốc độ giới hạn của các giọt nước trong không khí lặng ở 20 °C và $\const[4]{atm}$ theo đường kính: 34 giá trị của Gunn và Kinzer [@gunn1949]. Các thanh sai số 0,7 phần trăm thể hiện độ chính xác mà bài báo đưa ra, và phần lớn chúng nhỏ hơn các chấm. Các mô hình: lực cản bậc nhất (Stokes), chỉ khớp dưới 0,1 mm và vọt ra khỏi đồ thị, và lực cản bậc hai với $C_\mathrm{D} = 0{,}5$, khớp trong phạm vi 2 phần trăm từ khoảng 2 mm đến 3 mm. Các giọt lớn hơn bị dẹt lại khi rơi, nên lực cản của chúng tăng nhanh hơn và tốc độ chững lại ở 9,2 m/s.
:::

Số liệu cho thấy cả hai định luật và giới hạn của chúng. Các giọt nhỏ nhất, ở $\mathrm{Re} \approx 2$, rơi chậm hơn một chút so với định luật Stokes, vì quán tính bắt đầu góp thêm vào lực cản. Một giọt 1 mm đã rơi với tốc độ 4,0 m/s, trong khi định luật Stokes cho 30 m/s. Từ khoảng 2 mm đến 3 mm, định luật bậc hai với $C_\mathrm{D} = 0{,}5$ khớp trong phạm vi 2 phần trăm, và $v_t$ tăng theo $\sqrt{d}$, như @eq:terminal-speed cho biết với quả cầu. Các giọt nhỏ hơn có số Reynolds nhỏ hơn và hệ số cản lớn hơn. Ở 1 mm, $C_\mathrm{D}$ vào khoảng 0,67 (@exr:raindrops), và mô hình với $C_\mathrm{D} = 0{,}5$ cho tốc độ cao hơn thực tế 16 phần trăm. Trên 3 mm, các giọt dẹt lại thành hình chiếc bánh bao, diện tích của chúng tăng, và tốc độ chững lại gần 9 m/s. Các giọt lớn hơn 6 mm nhiều thì hiếm, vì chúng vỡ ra khi rơi. Nhiều hình vẽ cho giọt mưa có hình giọt lệ, nhưng vẽ như thế là sai.

::: check chk:drag
1. Một quả bóng rơi với tốc độ giới hạn. Hợp lực tác dụng lên nó bằng bao nhiêu? Nó còn có gia tốc không?
2. Với lực cản bậc hai, tốc độ giới hạn thay đổi bao nhiêu lần khi khối lượng của vật tăng gấp bốn mà hình dạng và kích thước vẫn giữ nguyên?
3. Một quả bóng 1 cm chuyển động trong không khí với tốc độ 10 m/s. Định luật lực cản nào áp dụng, và vì sao?
4. Một người nhảy dù chuyển từ tư thế nằm sấp sang tư thế chúc đầu xuống và giảm diện tích của mình đi một nửa. Tốc độ giới hạn của chị thay đổi bao nhiêu lần, nếu $C_\mathrm{D}$ giữ nguyên?
:::
