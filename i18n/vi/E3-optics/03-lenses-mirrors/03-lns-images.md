---
title: Ảnh
source: content/E3-optics/03-lenses-mirrors/03-lns-images.md
source_hash: "55bebae4"
translator: agent
reviewed_by: ""
---

Công thức thấu kính mỏng cho vị trí của ảnh. Người chụp ảnh còn muốn biết độ lớn của ảnh, ảnh có cùng chiều với vật không, và cảm biến có hứng được ảnh không. Cùng một công thức trả lời cả ba câu hỏi. Với nó, ta xét camera và máy chiếu, hai thấu kính làm việc theo hai cách ngược nhau.

## Ảnh thật và ảnh ảo

Hãy đưa vật lại gần thấu kính hội tụ và theo dõi ảnh (@fig:lns-image-distance). Công thức thấu kính mỏng cho $s_\mathrm{i} = s_\mathrm{o} f/(s_\mathrm{o} - f)$. Khi vật ở xa thấu kính, ảnh nằm gần $F'$. Khi vật lại gần, ảnh lùi ra xa thấu kính. Tại $s_\mathrm{o} = 2f$, ảnh ở $s_\mathrm{i} = 2f$, và tại $s_\mathrm{o} = f$ ảnh ra xa vô cùng. Với $s_\mathrm{o} > f$, các tia gặp nhau ở sau thấu kính, và tấm bìa đặt ở đó hứng được ảnh. Đó là **ảnh thật**.

::: figure fig:lns-image-distance {fig=e3-03-image-distance width=0.7}
Khoảng cách ảnh $s_\mathrm{i}$ theo khoảng cách vật $s_\mathrm{o}$ với thấu kính có $f = \qty{100}{mm}$, theo công thức thấu kính mỏng. Với $s_\mathrm{o} > f$, ảnh là ảnh thật, có $s_\mathrm{i} > 0$. Với $s_\mathrm{o} < f$, ảnh là ảnh ảo, có $s_\mathrm{i} < 0$. Các đường chấm là các tiệm cận $s_\mathrm{o} = f$ và $s_\mathrm{i} = f$. Các chấm tròn đánh dấu $s_\mathrm{o} = 300$, 150 và \qty{60}{mm}.
:::

Điều gì xảy ra khi vật vào trong $F$? Khi đó thấu kính không bẻ các tia đủ mạnh để chúng gặp nhau. Chúng ló ra và loe ra, nhưng ít hơn trước, như thể đi ra từ một điểm xa hơn ở trước thấu kính. Công thức cho $s_\mathrm{i} < 0$. Mắt thấy ảnh ở đó, nhưng tấm bìa đặt ở chỗ ấy vẫn tối, vì không có ánh sáng nào tới đó. Đó là **ảnh ảo**. Gương phẳng ở Chương 2 cũng tạo ảnh ảo.

::: example ex:lns-half-lens (Nửa thấu kính)
Hãy trả lời câu hỏi của @fig:lns-predict. Thấu kính chiếu ảnh của ngọn đèn lên tấm bìa, và một bàn tay che nửa trên của thấu kính. Ảnh thay đổi thế nào?

*Ước lượng.* Mỗi điểm của ngọn đèn gửi tia tới mọi phần của thấu kính. Vì vậy mỗi nửa thấu kính đều nhận ánh sáng từ cả ngọn đèn.

*Lời giải.* Xét một điểm ở đỉnh ngọn đèn. Các tia từ điểm đó phủ kín thấu kính, và thấu kính đưa tất cả về một điểm ở đáy của ảnh. Bàn tay chặn các tia tới nửa trên. Các tia qua nửa dưới vẫn tới cùng điểm đó. Điều này đúng với mọi điểm của ngọn đèn. Vậy cả ảnh vẫn còn, ở cùng chỗ và rõ nét như trước. Ảnh tối hơn, vì một nửa ánh sáng bị chặn.

*Kiểm tra.* Hãy vẽ lại @fig:lns-principal-rays, chỉ với các tia qua nửa dưới của thấu kính. Chúng vẫn gặp nhau tại đỉnh của ảnh. Bạn có dự đoán đúng không?
:::

## Số phóng đại

Ảnh lớn bao nhiêu? Tia qua tâm thấu kính trả lời câu hỏi này. Nó đi thẳng từ đỉnh vật tới đỉnh ảnh. Cùng với trục, nó tạo thành hai tam giác đồng dạng. Một tam giác có các cạnh $h_\mathrm{o}$ và $s_\mathrm{o}$, tam giác kia có các cạnh $h_\mathrm{i}$ và $s_\mathrm{i}$ (@fig:lns-real-virtual). **Số phóng đại ảnh** là tỉ số giữa hai chiều cao,
$$ m = \frac{h_\mathrm{i}}{h_\mathrm{o}} = -\frac{s_\mathrm{i}}{s_\mathrm{o}} . $$ {#eq:lns-magnification}
Dấu trừ cho biết chiều của ảnh. Ảnh thật, với $s_\mathrm{i} > 0$, có $m < 0$ và bị lộn ngược. Ảnh ảo của vật thật có $m > 0$ và cùng chiều với vật.

::: figure fig:lns-real-virtual {fig=e3-03-real-virtual width=1}
Hai ảnh tạo bởi thấu kính có $f = \qty{100}{mm}$. (a) Vật ở \qty{150}{mm} cho ảnh thật ở \qty{300}{mm}, lộn ngược, với $m = -2$. (b) Vật ở \qty{60}{mm}, trong $F$, cho ảnh ảo ở $-\qty{150}{mm}$, cùng chiều, với $m = +2{,}5$. Mắt ở sau thấu kính nhìn thấy ảnh này. Các tia kéo dài ngược lại vẽ bằng nét đứt.
:::

@fig:lns-image-distance cho ba trường hợp của thấu kính hội tụ. Vật ở ngoài $2f$ cho ảnh thật giữa $f$ và $2f$, nhỏ hơn và lộn ngược, chẳng hạn $m = -0{,}5$ với $s_\mathrm{o} = \qty{300}{mm}$. Vật ở giữa $f$ và $2f$ cho ảnh thật ở ngoài $2f$, lớn hơn và lộn ngược. Vật ở trong $f$ cho ảnh ảo, cùng chiều và lớn hơn. Đó là kính lúp. Trên @fig:lns-real-virtual (b), vật ở \qty{60}{mm} cho ảnh ở trước thấu kính \qty{150}{mm}, với $m = +2{,}5$. Thấu kính phân kì cho ảnh ảo của mọi vật thật, cùng chiều và nhỏ hơn.

## Ảnh của vật ở xa

Với vật ở xa, $s_\mathrm{o} \gg f$, công thức thấu kính mỏng cho $s_\mathrm{i} \approx f$. Ảnh của mọi vật ở xa nằm trên mặt phẳng tiêu, mặt phẳng đi qua $F'$ và vuông góc với trục. Vật trông dưới góc nhỏ $\theta$ cho ảnh cao $f\theta$, vì tia qua tâm không đổi hướng. Thấu kính có $f = \qty{100}{mm}$ tạo ảnh của trăng tròn, rộng khoảng $9{,}0 \times 10^{-3}$ rad, với bề rộng \qty{0.90}{mm}. Thấu kính tiêu cự dài hơn cho ảnh lớn hơn của cùng vật ở xa. Vì vậy người ta dùng ống kính dài để chụp chim và chụp Mặt Trăng.

Camera phải đưa ảnh của vật gần hơn lên cùng cảm biến, nên thấu kính lùi ra xa cảm biến để lấy nét. Nó phải lùi bao xa? Ví dụ sau cho thấy điều này phụ thuộc tiêu cự.

::: example ex:lns-phone (Một người trên camera điện thoại)
Camera điện thoại có thấu kính với $f = \qty{4.25}{mm}$. Một người cao \qty{1.75}{m} đứng cách \qty{3.0}{m}. Ảnh ở đâu, và cao bao nhiêu?

*Ước lượng.* Người ở rất xa so với $f$, nên $s_\mathrm{i} \approx \qty{4.25}{mm}$ và $m \approx -4{,}25/3000 \approx -1{,}4 \times 10^{-3}$. Ảnh cao khoảng \qty{2.5}{mm}.

*Lời giải.* @eq:lns-thin-lens cho $1/s_\mathrm{i} = 1/4{,}25 - 1/3000$, nên $s_\mathrm{i} = \qty{4.2560}{mm}$. Ảnh ở sau mặt phẳng tiêu \qty{6.0}{\micro m}. Theo @eq:lns-magnification, $m = -4{,}2560/3000 = -1{,}419 \times 10^{-3}$. Ảnh cao $1750 \times 1{,}419 \times 10^{-3} = \qty{2.48}{mm}$ và lộn ngược.

*Kiểm tra.* Cảm biến rộng khoảng \qty{6}{mm}. Ở \qty{3.0}{m}, nó chứa một cảnh rộng $6/(1{,}419 \times 10^{-3}) = \qty{4.2}{m}$, cả một bức tường của căn phòng. Để lấy nét từ rất xa tới \qty{3.0}{m}, thấu kính chỉ dịch \qty{6}{\micro m}.
:::

## Camera và máy chiếu

Camera và máy chiếu dùng cùng một thấu kính theo hai cách ngược nhau (@fig:lns-camera). Camera nhận một cảnh lớn ở xa và tạo ảnh thật nhỏ ngay sau thấu kính. Máy chiếu nhận một phim chiếu nhỏ, sáng, đặt sát trước thấu kính, và tạo ảnh thật lớn trên màn ở xa. Trong cả hai, ảnh đều lộn ngược. Vậy làm sao máy chiếu cho hình cùng chiều? Phim chiếu được lắp lộn ngược. Camera đọc cảm biến theo thứ tự ngược lại, nên tấm ảnh chụp có chiều đúng.

::: figure fig:lns-camera {fig=e3-03-camera width=1}
(a) Camera, không theo tỉ lệ. Vật ở xa cho ảnh thật nhỏ gần mặt phẳng tiêu, trên cảm biến. Để lấy nét vật ở gần, thấu kính lùi ra xa cảm biến. (b) Máy chiếu. Phim chiếu đặt hơi ngoài $F$ cho ảnh thật lớn trên màn ở xa. Cả hai ảnh đều lộn ngược.
:::

::: example ex:lns-projector (Máy chiếu phim dương bản)
Máy chiếu có thấu kính với $f = \qty{100}{mm}$ và phim chiếu rộng \qty{36}{mm}. Màn cách thấu kính \qty{3.0}{m}. Phim chiếu phải đặt ở đâu, và hình rộng bao nhiêu?

*Ước lượng.* Màn ở xa, nên $s_\mathrm{o} \approx f = \qty{100}{mm}$ và $m \approx -3000/100 = -30$. Hình rộng khoảng \qty{1.1}{m}.

*Lời giải.* @eq:lns-thin-lens với $s_\mathrm{i} = \qty{3000}{mm}$ cho $1/s_\mathrm{o} = 1/100 - 1/3000$, nên $s_\mathrm{o} = \qty{103.4}{mm}$. Phim chiếu nằm ngoài $F$ \qty{3.4}{mm}. Khi đó $m = -3000/103{,}4 = -29{,}0$, và hình rộng $36 \times 29{,}0 = \qty{1044}{mm}$, tức \qty{1.04}{m}.

*Kiểm tra.* Vai trò của $s_\mathrm{o}$ và $s_\mathrm{i}$ là vai trò ở camera, theo chiều ngược lại. Màn xa gấp đôi cho $m = -59$, nên phim chiếu chỉ dịch \qty{1.8}{mm} để hình rộng gấp đôi.
:::

::: check chk:lns-images
1. Một vật ở trước thấu kính có $f = \qty{0.20}{m}$ một khoảng \qty{0.30}{m}. Tìm khoảng cách ảnh và số phóng đại. Ảnh là thật hay ảo?
2. Vật dời tới cách thấu kính đó \qty{0.10}{m}. Tìm khoảng cách ảnh và số phóng đại. Ảnh có cùng chiều với vật không?
3. Vật phải đặt ở đâu để thấu kính hội tụ cho ảnh thật lớn bằng vật?
4. Thấu kính có $f = \qty{50}{mm}$ tạo ảnh của trăng tròn, rộng $9{,}0 \times 10^{-3}$ rad. Ảnh rộng bao nhiêu?
5. Tấm bìa có hứng được ảnh ảo không? Mắt có nhìn thấy ảnh ảo không?
:::
