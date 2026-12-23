---
title: Hai khe Young
source: content/E3-optics/07-optical-interference/02-ifr-young.md
source_hash: "7ba80ebf"
translator: agent
reviewed_by: ""
---

Hãy cắt hai khe sát nhau trên miếng giấy bạc và chiếu bút laser qua chúng. Một hàng vạch đỏ chạy ngang bức tường ở xa, lần lượt sáng và tối. Năm 1804, Young tách một chùm ánh sáng Mặt Trời bằng tấm bìa mỏng, và các dạng sau này của thí nghiệm dùng hai khe (@sec:itf-split). Các vạch cách nhau bao xa, và khoảng cách đó cho ta biết gì về ánh sáng? Mục này tìm khoảng vân và xem xét các vân trong ánh sáng trắng và với gương. Sau đó mục theo chân Young khi ông biến những số đo cũ thành bước sóng.

::: safety
Dùng bút laser loại 2 hoặc thấp hơn, có công suất dưới \qty{1}{mW}. Không bao giờ nhìn vào chùm tia, và không bao giờ chiếu nó vào người, con vật hay xe cộ. Hãy nhìn vết sáng trên tường, không nhìn bút, và để gương và thủy tinh ngoài đường đi của chùm tia.
:::

## Hai khe

Hai khe ở @fig:ifr-young được chiếu sáng bởi một sóng đến từ khe hẹp duy nhất S. Mỗi khe cho đi qua một phần của cùng một mặt sóng. Hai phần này đến từ một nguồn, nên pha của chúng nhảy cùng nhau, và độ lệch pha của chúng giữ nguyên. Cách tách một sóng theo bề ngang mặt sóng như vậy là **chia mặt sóng**. Sau đó mỗi khe gửi ánh sáng tới mọi phần của màn, nơi hai chùm chồng lên nhau.

::: figure fig:ifr-young {fig=e3-07-young width=1}
Hai khe Young. (a) Sơ đồ, không theo tỉ lệ. Ánh sáng từ khe S tới các khe $S_1$ và $S_2$, cách nhau $d$, cùng nhịp, và màn ở khoảng cách $L$. Ánh sáng tới điểm P ở độ cao $y$ và góc $\theta$ có hiệu đường đi $d\sin\theta$, như tam giác vuông nhỏ cho thấy. (b) Các vân với $d = \qty{0.25}{mm}$, $L = \qty{2.0}{m}$ và $\lambda = \qty{632.8}{nm}$, vẽ thành dải và thành đường cong độ rọi năng lượng, với khoảng vân \qty{5.06}{mm}.
:::

::: derivation der:ifr-spacing (Khoảng vân)
Cho các khe hẹp và được chiếu sáng cùng nhịp, và cho màn ở xa, $L \gg d$. Hiệu đường đi tới P là $\Delta = d\sin\theta$, như M2 đã tìm được (@eq:itf-far-delta), và P ở độ cao $y = L\tan\theta$. Với góc nhỏ, $\sin\theta \approx \tan\theta \approx y/L$, nên $\Delta \approx dy/L$, và trong không khí @eq:ifr-phase cho
$$ \delta = \frac{2\pi d y}{\lambda L} . $$
Vân sáng nằm ở chỗ $\Delta$ bằng một số nguyên $m$ lần bước sóng, tại $y_m = m\lambda L/d$. Vậy hai vân sáng kề nhau cách nhau
$$ \Delta y = \frac{\lambda L}{d} $$ {#eq:ifr-spacing}
và các vân tối nằm ở giữa chúng. Với hai chùm bằng nhau, @eq:ifr-two-beam trở thành
$$ I = 4I_1\cos^2\frac{\pi d y}{\lambda L} . $$ {#eq:ifr-young}
:::

Khoảng vân tăng theo bước sóng và theo khoảng cách tới màn, và giảm khi hai khe dời xa nhau. Khe thật có bề rộng, và riêng mỗi khe đã làm ánh sáng loe ra do nhiễu xạ (@sec:itf-light). Khi đó các vân mờ dần khi ra xa giữa màn, bên trong ảnh nhiễu xạ của một khe mà Chương 10 sẽ tìm. Ở đây ta coi các khe hẹp đến mức mỗi khe chiếu sáng toàn bộ vùng mà ta quan sát.

::: example ex:ifr-young-slits (Hai khe cách nhau 0,25 mm)
Ánh sáng của laser heli-neon, $\lambda = \qty{632.8}{nm}$, chiếu lên hai khe hẹp cách nhau $d = \qty{0.25}{mm}$, và màn ở cách $L = \qty{2.0}{m}$. Tìm khoảng vân và góc giữa hai vân sáng kề nhau. Sau đó tìm khoảng vân với laser lục \qty{532}{nm}.

*Ước lượng.* Góc vào khoảng $\lambda/d \approx 0{,}6/250 \approx 2{,}5 \times 10^{-3}$, và ở \qty{2}{m} góc này cho khoảng \qty{5}{mm}.

*Lời giải.* @eq:ifr-spacing cho
$$ \Delta y = \frac{\qty{632.8e-9}{m} \times \qty{2.0}{m}}{\qty{0.25e-3}{m}} = \qty{5.06}{mm} . $$
Góc là $\lambda/d = \qty{2.53}{mrad}$, tức $0{,}145^\circ$. Với ánh sáng lục, khoảng vân giảm tỉ lệ với bước sóng, còn $\Delta y = \qty{4.26}{mm}$.

*Kiểm tra.* Vân sáng thứ năm ở $y = \qty{25.3}{mm}$, nơi $\theta = 0{,}0127$. Ở đó $\sin\theta$ và $\tan\theta$ chênh nhau ít hơn một phần $10^4$, nên phép gần đúng góc nhỏ không gây hại gì.
:::

Giờ hãy trở lại @fig:ifr-predict, nơi riêng mỗi chùm cho $I_1$ trên tường. Khi mở cả hai khe, các vân sáng có $4I_1$ và các vân tối có độ rọi năng lượng bằng không. Tấm bìa che một khe để lại $I_1$ ở mọi chỗ gần giữa bức tường. Vậy những chỗ tối sáng lên, từ không tới $I_1$, còn những chỗ sáng giảm còn một phần tư độ rọi năng lượng. Bỏ đi ánh sáng của một khe lại làm một số chỗ sáng hơn.

## Vân trong ánh sáng trắng

Ngọn đèn phát mọi màu cùng lúc, và mỗi màu tạo ra các vân riêng, với khoảng vân riêng $\lambda L/d$. Ở $y = 0$, hai đường đi bằng nhau, và mọi màu đều có vân sáng ở đó, nên vân trung tâm màu trắng. Bên cạnh vân trung tâm, các vân của ánh sáng lam đến trước, các vân của ánh sáng đỏ đến sau cùng. Vì vậy vân sáng thứ nhất có mép trong màu lam và mép ngoài màu đỏ (@fig:ifr-white-fringes).

::: figure fig:ifr-white-fringes {fig=e3-07-white-fringes width=1}
Vân Young với $d = \qty{0.25}{mm}$ và $L = \qty{2.0}{m}$, với các màu tính từ phổ. (a) Ánh sáng đỏ \qty{632.8}{nm} cho các vân đều nhau, cách nhau \qty{5.06}{mm}. (b) Ánh sáng trắng có công suất bằng nhau từ 380 tới \qty{780}{nm} cho vân trung tâm $m = 0$ màu trắng. Vài vân có màu đậm nằm bên cạnh, và xa hơn thì các màu nhạt dần.
:::

Xa hơn nữa, các vân sáng của màu này rơi vào các vân tối của màu khác. Sau hai hay ba vân, các màu trộn lẫn và nhạt dần, và xa hơn nữa màn trông như được chiếu sáng đều. Điều này phù hợp với độ dài kết hợp của ánh sáng trắng, khoảng \qty{1}{\micro m} (@sec:ifr-two-beams). Hiệu đường đi $dy/L$ đạt \qty{1}{\micro m} ở $y = \qty{8}{mm}$, chưa tới hai vân tính từ giữa. Vân trung tâm màu trắng đánh dấu chỗ hai đường đi bằng nhau. Nửa sau của chương dùng vân này để chỉnh hai đường đi bằng nhau trong giao thoa kế.

## Gương Lloyd

Năm 1834, Humphrey Lloyd tạo ra vân bằng một khe và một gương [@lloyd1837]. Ánh sáng từ khe hẹp S lướt trên tấm thủy tinh phẳng và phản xạ gần như sát mặt (@fig:ifr-lloyd). Ánh sáng phản xạ dường như đến từ ảnh S′ của khe, nằm dưới bề mặt một khoảng bằng khoảng S nằm trên bề mặt. Vậy ánh sáng đi thẳng và ánh sáng phản xạ hoạt động như hai khe cách nhau $2h$. Chúng đến từ một khe, nên @eq:ifr-spacing cho khoảng vân
$$ \Delta y = \frac{\lambda L}{2h} . $$ {#eq:ifr-lloyd}

::: figure fig:ifr-lloyd {fig=e3-07-lloyd width=1}
Gương Lloyd. (a) Sơ đồ, không theo tỉ lệ. Khe S ở độ cao $h$ phía trên gương thủy tinh phẳng, và ảnh S′ của khe ở độ sâu $h$ phía dưới gương. Tia đi thẳng và tia phản xạ gặp nhau tại P trên màn. (b) Độ rọi năng lượng phía trên mặt phẳng gương với $h = \qty{0.50}{mm}$, $L = \qty{1.0}{m}$ và $\lambda = \qty{632.8}{nm}$. Vân ở gương, $y = 0$, là vân tối, và khoảng vân là \qty{0.633}{mm}.
:::

Ở mặt phẳng gương, hai đường đi bằng nhau, nên ta chờ đợi một vân sáng ở đó, nhưng Lloyd lại thấy vân tối. Nguyên nhân là sự phản xạ: khi tới gần như sát mặt, hệ số phản xạ $r_\mathrm{s}$ tiến tới $-1$ (@sec:frs-coefficients), nên trường phản xạ bị đổi dấu. Khi đó S′ hoạt động như một nguồn lệch nhịp nửa vòng so với S. Ánh sáng có phân cực p ở đây cũng hành xử như vậy, vì khi tới sát mặt, hai mũi tên quy chiếu chỉ gần như ngược chiều nhau. Vậy độ lệch pha ở độ cao $y$ là
$$ \delta = \frac{2\pi\,(2h)\,y}{\lambda L} + \pi , $$
và các vân tối nằm ở $y = 0$, $\lambda L/(2h)$, $2\lambda L/(2h)$, và cứ thế tiếp tục. Với $h = \qty{0.50}{mm}$, $L = \qty{1.0}{m}$ và ánh sáng đỏ \qty{632.8}{nm}, các vân tối nằm ở $y = 0$; 0,633 và \qty{1.27}{mm}. Vân tối của Lloyd cho thấy trực tiếp nửa vòng pha do phản xạ, và @sec:ifr-films dùng cũng nửa vòng đó cho màng mỏng.

## Phép đo bước sóng của Young

Làm sao ai đó có thể đo độ dài nửa micrômét vào năm 1801? Young không dùng khe cho việc này. Trong Bài giảng Bakerian năm 1801, ông dùng các số đo của Newton về màu của những lớp không khí mỏng giữa hai tấm kính [@young1802]. Newton đã tìm xem lớp không khí dày bao nhiêu ở chỗ mỗi màu sáng nhất. Young hiểu các độ dày này là giao thoa, và từ đó ông tính độ dài của một gợn sóng cho mỗi màu.

@sec:ifr-films cho thấy vân tròn sáng thứ nhất của một màu nằm ở chỗ lớp không khí dày bằng một phần tư bước sóng của màu đó. Newton cho độ dày của lớp không khí ở phần sáng nhất của vân tròn thứ nhất là $1/178000$ inch [@newton1704]. Gấp bốn lần giá trị này là $1/44500$ inch, tức \qty{571}{nm}. Bảng của Young cho màu vàng giá trị 0,0000227 inch, tức \qty{577}{nm}. Màu đỏ của ông là \qty{650}{nm}, màu lục \qty{536}{nm} và màu tím \qty{442}{nm}. Hai đầu bảng của ông, mà ông gọi là đỏ tận cùng và tím tận cùng, ở 676 và \qty{424}{nm}.

@fig:ifr-young-table đặt các số của Young lên đường cong hiện đại của độ nhạy của mắt. Ở \qty{424.2}{nm}, mắt có 0,7 phần trăm độ nhạy cực đại, và ở \qty{675.6}{nm} mắt có 2,2 phần trăm. Vậy hai đầu tận cùng của Young nằm ở chỗ mắt chỉ vừa đủ thấy màu. Với hai tấm kính và cây thước, Newton và Young đã tìm ra độ dài của sóng ánh sáng, gần với các giá trị ngày nay.

::: figure fig:ifr-young-table {fig=e3-07-young-table width=1}
Các bước sóng năm 1802 của Young so với độ nhạy của mắt. Đường cong là hàm hiệu suất sáng $V(\lambda)$ của người quan sát chuẩn CIE, lấy từ bộ dữ liệu `cie-vlambda`. Các chấm là 15 độ dài trong bảng của Young, đổi từ inch sang nanômét, kèm tên màu mà ông đặt. Các đường chấm đánh dấu hai đầu tận cùng của ông, 424,2 và \qty{675.6}{nm}.
:::

::: check chk:ifr-young
1. Hai khe cách nhau $\qty{0.50}{mm}$ được chiếu bằng ánh sáng lục \qty{532}{nm}. Tìm khoảng vân trên màn cách \qty{1.5}{m}.
2. Bạn dời hai khe lại gần nhau hơn. Các vân sít lại gần nhau hơn hay giãn xa nhau hơn?
3. Trong ánh sáng trắng, vân trung tâm có màu gì, và màu nào nằm ở mép trong của vân sáng thứ nhất?
4. Hai đường đi trong gương Lloyd bằng nhau ở mặt phẳng gương. Vì sao vân ở đó là vân tối?
5. Đổi màu tím của Young, 0,0000174 inch, sang nanômét.
:::
