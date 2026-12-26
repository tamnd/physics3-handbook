---
title: Bài tập
source: content/E3-optics/07-optical-interference/exercises.md
source_hash: "bdcaf12f"
translator: agent
reviewed_by: ""
---

## Hai chùm sáng

::: exercise exr:ifr-visibility {level=1 kind=computation}
Hai chùm sáng từ cùng một nguồn gặp nhau với $I_2 = I_1/9$. (a) Tìm độ rõ của các vân và tỉ số $I_\mathrm{max}/I_\mathrm{min}$. (b) Tỉ số $I_2/I_1$ nào cho các vân có $\mathcal{V} = 0{,}5$?
:::

::: exercise exr:ifr-max-visibility {level=2 kind=derivation}
(a) Từ @eq:ifr-visibility, chứng tỏ rằng $\mathcal{V} \le 1$ với hai chùm bất kì, và $\mathcal{V} = 1$ chỉ khi $I_1 = I_2$. (b) Chứng tỏ rằng trung bình của @eq:ifr-two-beam trong trọn một vòng của $\delta$ là $I_1 + I_2$. Giải thích vì sao điều này nghĩa là vân tối không phá hủy ánh sáng.
:::

::: exercise exr:ifr-crossed {level=2 kind=derivation}
Trường của hai chùm sáng cùng tần số nằm dọc theo hai đường thẳng hợp với nhau góc $\psi$. (a) Độ rọi năng lượng tỉ lệ với trung bình của $\lvert\mathbf{E}_1 + \mathbf{E}_2\rvert^2$. Chứng tỏ rằng $I = I_1 + I_2 + 2\sqrt{I_1I_2}\cos\psi\cos\delta$. (b) Chứng tỏ rằng các trường vuông góc nhau, với $\psi = 90^\circ$, không cho vân. (c) Tìm độ rõ của vân với hai chùm bằng nhau có $\psi = 60^\circ$.
:::

::: exercise exr:ifr-coherence {level=2 kind=computation}
(a) Kính lọc cho qua ánh sáng của ngọn đèn từ 545 tới \qty{555}{nm}. Dùng @eq:ifr-coherence-length để tìm độ dài kết hợp. (b) Trong ánh sáng này, bạn có thể thấy khoảng bao nhiêu vân của hai khe Young, và trong ánh sáng trắng là bao nhiêu? (c) Giả sử laser \qty{632.8}{nm} có độ trải bước sóng chỉ \qty{0.002}{nm}. Tìm độ dài kết hợp của laser.
:::

## Khe và gương

::: exercise exr:ifr-young-measure {level=1 kind=computation}
Một sinh viên chiếu bút laser lên hai khe cách nhau \qty{0.70}{mm}. Trên bức tường cách \qty{3.00}{m}, cô đánh dấu tâm của 11 vân sáng liên tiếp. Dấu đầu và dấu cuối cách nhau \qty{27.0}{mm}. Tìm bước sóng của laser.
:::

::: exercise exr:ifr-young-shift {level=2 kind=context}
Xét các khe và laser ở @ex:ifr-young-slits. (a) Toàn bộ dụng cụ được đặt vào nước có $n = 1{,}333$. Tìm khoảng vân mới, và giải thích sự thay đổi. (b) Trở lại không khí, một tấm thủy tinh dày \qty{10}{\micro m} có $n = 1{,}52$ che một khe. Tìm xem hình ảnh vân dịch đi bao nhiêu vân, và theo hướng nào. Ánh sáng có còn đủ kết hợp không? Dùng độ dài kết hợp của laser ở @sec:ifr-two-beams.
:::

::: exercise exr:ifr-cliff {level=3 kind=context}
Kính thiên văn vô tuyến đặt trên vách đá cao $h = \qty{80}{m}$ so với mặt biển lặng (@fig:ifr-exr-cliff). Kính thu sóng có $\lambda = \qty{1.50}{m}$ từ một nguồn đang mọc lên trên đường chân trời. Mỗi sóng tới chảo ăng-ten trực tiếp và cả qua phản xạ trên mặt biển, nơi $r = -1$ khi tới gần như sát mặt. (a) Chứng tỏ rằng hiệu đường đi là $2h\sin\theta$ với nguồn ở xa có góc ngẩng $\theta$. (b) Tìm tín hiệu ở đường chân trời, và góc ngẩng của cực đại thứ nhất. (c) Tìm độ thay đổi góc ngẩng từ cực đại này sang cực đại kế tiếp. So sánh vách đá với gương Lloyd.

::: figure fig:ifr-exr-cliff {fig=e3-07-exr-cliff width=0.75}
Chảo ăng-ten vô tuyến trên vách đá cao $h$ so với mặt biển. Sóng từ nguồn ở xa có góc ngẩng $\theta$ tới chảo trực tiếp và sau khi phản xạ trên mặt biển.
:::
:::

## Màng mỏng

::: exercise exr:ifr-soap-400 {level=1 kind=computation}
Màng xà phòng có $n = 1{,}333$ dày \qty{400}{nm}, và ánh sáng trắng chiếu lên màng dọc theo pháp tuyến. (a) Màng phản xạ mạnh nhất những bước sóng nhìn thấy nào? (b) Màng hoàn toàn không phản xạ bước sóng nhìn thấy nào? (c) Cho biết màng trông có màu gì, và so sánh với @ex:ifr-soap-300.
:::

::: exercise exr:ifr-oil {level=2 kind=computation}
Lớp dầu có $n = 1{,}47$ nằm trên nước. Nhìn dọc theo pháp tuyến, một điểm của lớp dầu phản xạ mạnh 630 và \qty{450}{nm}, và không phản xạ mạnh bước sóng nào ở giữa hai giá trị đó. (a) Tìm độ dày của lớp dầu tại điểm đó. (b) Giờ bạn nhìn cùng điểm đó dưới góc $30^\circ$ so với pháp tuyến. Tìm hai bước sóng phản xạ mạnh, và cho biết các màu thay đổi thế nào khi bạn nghiêng đầu.
:::

::: exercise exr:ifr-hair {level=2 kind=computation}
Hai lam kính hiển vi dài \qty{75.0}{mm} chạm nhau ở một đầu, và sợi tóc nằm giữa chúng ở đầu kia (@fig:ifr-exr-hair). Trong ánh sáng vàng của đèn natri, \qty{589}{nm}, bạn đếm được 41 vân tối dọc theo lam kính. Vân đầu cách vân cuối \qty{10.0}{mm}. (a) Tìm góc của nêm. (b) Tìm độ dày của sợi tóc. (c) Hình ảnh vân thay đổi thế nào nếu nước lấp đầy nêm?

::: figure fig:ifr-exr-hair {fig=e3-07-exr-hair width=0.75}
Nêm không khí giữa hai lam kính hiển vi, được sợi tóc giữ cách nhau ở một đầu. Nhìn từ trên xuống trong ánh sáng natri, nêm cho thấy các vân tối thẳng.
:::
:::

::: exercise exr:ifr-newton-water {level=2 kind=context}
Trong quan sát thứ mười, Newton để nước thấm vào giữa các tấm kính của ông. Ông thấy đường kính của các vân tròn giảm theo tỉ số khoảng bảy trên tám [@newton1704]. Độ dày của khe hở ở mỗi vân tròn giảm theo tỉ số khoảng ba trên bốn. (a) Chứng tỏ rằng chất lỏng có chiết suất $n$ trong khe hở cho các vân tròn tối ở $r_m = \sqrt{m\lambda R/n}$. (b) Tìm hai tỉ số với nước có $n = 1{,}333$, và so sánh với tỉ số của Newton. (c) Tìm bán kính của vân tròn tối thứ mười ở @ex:ifr-newton khi có nước trong khe hở.
:::

::: exercise exr:ifr-coating-design {level=3 kind=derivation}
Lớp có chiết suất $n_\mathrm{c}$ nằm trên thủy tinh có chiết suất $n_\mathrm{g}$. Tính cả mọi lần nảy bên trong lớp, trường phản xạ khi tới vuông góc là $r = (r_1 + r_2e^{-iD})/(1 + r_1r_2e^{-iD})$, với $D = 4\pi n_\mathrm{c}d/\lambda$. (a) Chứng tỏ rằng lớp một phần tư bước sóng cho @eq:ifr-coating-r. (b) Chỉ giữ hai chùm ở @fig:ifr-film-rays (c), sao cho $r \approx r_1 - r_2$ với lớp một phần tư bước sóng. Tìm $R$ với MgF₂ trên N-BK7 ở \qty{550}{nm}, và so sánh với @ex:ifr-coating. (c) Một lớp MgF₂ duy nhất hợp nhất với loại thủy tinh nào?
:::

## Giao thoa kế Michelson

::: exercise exr:ifr-michelson-count {level=1 kind=computation}
(a) Giao thoa kế Michelson được chiếu bằng laser xanh lục \qty{532}{nm}. Tìm quãng đường M2 dịch chuyển trong khi 250 vân đi qua tâm. (b) Với laser khác, dịch chuyển \qty{50.0}{\micro m} làm 158 vân đi qua. Tìm bước sóng của laser này.
:::

::: exercise exr:ifr-gas-cell {level=2 kind=computation}
Bình thủy tinh dài \qty{5.00}{cm}, có hai cửa sổ phẳng, đặt trong một nhánh của giao thoa kế Michelson chiếu ở \qty{632.8}{nm} (@fig:ifr-exr-gas-cell). Lúc đầu bình chứa đầy không khí. Khi bơm hút dần không khí ra, 43 vân đi qua tâm. (a) Giải thích vì sao quang lộ của nhánh thay đổi $2(n - 1)L$, với $L$ là chiều dài của bình. (b) Tìm chiết suất $n$ của không khí. (c) Trong ánh sáng vàng của natri, \qty{589}{nm}, sẽ có bao nhiêu vân đi qua? Lấy cùng chiết suất.

::: figure fig:ifr-exr-gas-cell {fig=e3-07-exr-gas-cell width=0.75}
Giao thoa kế Michelson với bình thủy tinh chiều dài $L$ trong nhánh của M2. Bơm hút không khí ra khỏi bình trong khi cảm biến ánh sáng đếm các vân ở tâm.
:::
:::

::: exercise exr:ifr-tilt {level=2 kind=derivation}
Giao thoa kế Michelson được chiếu bằng ánh sáng \qty{632.8}{nm}, và hai nhánh bằng nhau. Nhưng M1 nghiêng góc nhỏ $\varepsilon$ so với vị trí song song với M2′ (@fig:ifr-exr-tilt). (a) Chứng tỏ rằng màn cho các vân thẳng, cách nhau $\lambda/(2\varepsilon)$ trên gương. (b) Các vân trên gương cách nhau \qty{2.0}{mm}. Tìm $\varepsilon$. (c) Mô tả các vân khi M2 dịch chuyển $\lambda/2$.

::: figure fig:ifr-exr-tilt {fig=e3-07-exr-tilt width=0.75}
Gương M1 nghiêng góc $\varepsilon$ so với ảnh M2′, không theo tỉ lệ. Hai gương tạo thành nêm không khí, và màn cho các vân thẳng.
:::
:::

::: exercise exr:ifr-compensator {level=2 kind=computation}
Lá kính mỏng dày \qty{0.150}{mm}, với $n = 1{,}52$, được đặt vào một nhánh của giao thoa kế Michelson theo pháp tuyến (@fig:ifr-exr-compensator). Ánh sáng là laser \qty{632.8}{nm}. (a) Tìm quang lộ thêm vào do lá kính, và số vân ứng với quang lộ này. (b) Các vân ánh sáng trắng đã biến mất. Tìm quãng đường và chiều mà M2 phải dịch chuyển để đưa chúng trở lại. Lấy chiết suất như nhau với mọi màu. (c) Thực ra chiết suất của thủy tinh thay đổi theo màu. Giải thích vì sao lá kính thứ hai trong nhánh kia cho vân ánh sáng trắng tốt hơn so với việc dịch chuyển M2.

::: figure fig:ifr-exr-compensator {fig=e3-07-exr-compensator width=0.75}
Lá kính độ dày $t$ và chiết suất $n$ trong nhánh của M1. Ánh sáng đi qua lá kính hai lần, một lần lúc đi ra và một lần lúc quay về.
:::
:::

::: exercise exr:ifr-ligo {level=3 kind=context}
Mỗi nhánh của LIGO dài $L = \qty{4.0}{km}$, và laser của nó có bước sóng \qty{1064}{nm} (@fig:ifr-exr-ligo). Sóng hấp dẫn có biến dạng $h = 1{,}0 \times 10^{-21}$ làm một nhánh dài thêm $hL/2$ và nhánh kia ngắn đi $hL/2$. (a) Tìm độ thay đổi $\Delta L$ của hiệu hai nhánh. Sau đó tìm độ thay đổi của độ lệch pha $\delta$ trong giao thoa kế Michelson thường có các nhánh này. (b) Trong LIGO, ánh sáng đi khoảng 300 vòng khứ hồi trong mỗi nhánh trước khi trở về bản chia chùm. Tìm độ thay đổi của $\delta$ lúc này. (c) Hai chùm bằng nhau cho $I = 2I_1(1 + \cos\delta)$. Giả sử máy dò nằm giữa sáng và tối, ở $\delta = \pi/2$. Tìm độ thay đổi tương đối $\Delta I/I$ của độ rọi năng lượng mà sóng gây ra.

::: figure fig:ifr-exr-ligo {fig=e3-07-exr-ligo width=0.75}
Máy dò sóng hấp dẫn nhìn từ trên xuống, không theo tỉ lệ. Hai nhánh chiều dài $L$ vuông góc nhau, với gương ở mỗi đầu. Sóng đi qua kéo dài nhánh này và ép ngắn nhánh kia.
:::
:::

## Michelson và Morley

::: exercise exr:ifr-mm-modern {level=1 kind=computation}
Giao thoa kế có các nhánh gấp lại thành $L = \qty{30}{m}$ và được chiếu bằng laser \qty{633}{nm}. (a) Tìm độ dịch của @eq:ifr-mm-shift với $v = \qty{30}{km/s}$. (b) Cảm biến ánh sáng đọc được dao động của các vân với biên độ 0,001 vân. Tìm tốc độ đi qua ête cho biên độ này.
:::

::: exercise exr:ifr-mm-times {level=2 kind=derivation}
(a) Trong hệ quy chiếu của ête, gương của nhánh vuông góc với chuyển động tiếp tục chuyển động. Vậy ánh sáng đi theo đường xiên tới gương rồi trở lại. Dùng định lí Pythagoras để tìm $t_\perp$ của @der:ifr-mm-times. (b) Chứng tỏ rằng hiệu đường đi chính xác là $c(t_\parallel - t_\perp) = L\beta^2(1 + \tfrac54\beta^2 + \ldots)$. Tìm độ chênh của nó so với $L\beta^2$ khi $L = \qty{11}{m}$ và $\beta = 10^{-4}$. (c) Giả sử nhánh dọc theo chuyển động co lại theo thừa số $\sqrt{1 - \beta^2}$. Chứng tỏ rằng khi đó hai thời gian bằng nhau.
:::

::: exercise exr:ifr-mm-speed {level=2 kind=computation}
Dùng các giá trị trung bình của @tbl:ifr-mm-fits. (a) Lấy $A + 2\sigma$ làm biên độ lớn nhất mà các số đọc buổi trưa cho phép, với $\sigma$ là sai số của $A$. Tìm tốc độ lớn nhất đi qua ête mà điều này cho phép, với biên độ dự kiến 0,20 vân ở \qty{29.8}{km/s}. (b) Làm như vậy với các số đọc buổi tối. (c) Michelson và Morley viết rằng độ dịch nhỏ hơn một phần hai mươi của 0,4 vân, và có lẽ nhỏ hơn một phần bốn mươi. Chứng tỏ rằng các giá trị này cho tốc độ khoảng một phần tư và một phần sáu tốc độ quỹ đạo.
:::

## Bài thực hành

::: exercise exr:ifr-lab-metals {level=2 kind=computation}
Dùng bài thực hành của @sec:ifr-michelson-lab, với $\lambda = \qty{652}{nm}$ và thanh dài $L = \qty{100}{mm}$. (a) Thanh thép với $\alpha = \qty{12e-6}{K^{-1}}$ nguội từ 60 xuống \qty{25}{°C}. Tìm số vân đi qua. (b) Thanh đồng cho 127 vân khi nguội đi \qty{25}{K}. Tìm $\alpha$ của đồng.
:::

::: exercise exr:ifr-lab-air {level=2 kind=context}
Chiết suất của không khí lấy từ @exr:ifr-gas-cell: $n - 1 = 2{,}72 \times 10^{-4}$ ở \qty{20}{°C}. Ở áp suất không đổi, $n - 1$ tỉ lệ với khối lượng riêng của không khí, và do đó với $1/T$. (a) Chứng tỏ rằng $n$ giảm khoảng $0{,}93 \times 10^{-6}$ cho mỗi kelvin gần nhiệt độ phòng. (b) Trong bài thực hành, thanh ấm làm nóng \qty{10}{cm} không khí trong nhánh thêm \qty{5}{K}. Tìm số vân mà điều này làm dịch đi, với $\lambda = \qty{652}{nm}$. (c) So sánh với 7 vân cho mỗi kelvin của thanh, và cho biết không khí ấm có đáng kể hay không.
:::
