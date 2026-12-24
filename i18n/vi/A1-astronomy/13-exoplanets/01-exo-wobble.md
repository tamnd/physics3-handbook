---
title: Sự lắc lư
source: content/A1-astronomy/13-exoplanets/01-exo-wobble.md
source_hash: 00000000
translator: agent:m1ch08
reviewed_by: ""
---

Một hành tinh quá mờ để thấy được bên cạnh ngôi sao của nó, nhưng nó không giấu được lực hút của mình. Nhìn từ $\qty{10}{pc}$, Sao Mộc sẽ mờ hơn Mặt Trời một tỉ lần, và chỉ cách nó nửa giây cung. Thế nhưng Sao Mộc kéo Mặt Trời đi quanh một đường tròn nhỏ sau mỗi 12 năm. Dao động ấy hiện ra trong quang phổ của ngôi sao, và nhờ nó người ta tìm ra hành tinh đầu tiên của một ngôi sao giống Mặt Trời.

## Ngôi sao cũng chuyển động

Một hành tinh quay quanh một ngôi sao khác Mặt Trời là một **ngoại hành tinh**. Hành tinh không quay quanh một ngôi sao đứng yên. Cả ngôi sao lẫn hành tinh đều quay quanh khối tâm của chúng, như hai ngôi sao của một hệ sao đôi ở Chương 8. Theo @eq:hrd-orbit-ratio, khoảng cách của chúng đến khối tâm tỉ lệ nghịch với khối lượng. Nếu hành tinh khối lượng $m$ quay ở khoảng cách $a$ quanh một ngôi sao khối lượng $M$, thì ngôi sao quay trên đường tròn bán kính
$$ a_\star = \frac{m}{M + m}\, a . $$ {#eq:exo-barycentre}
Với Sao Mộc, $m/M$ vào khoảng 1/1000, và $a = \qty{5.20}{au}$. Mặt Trời quay ở cách khối tâm $\qty{7.42e8}{m}$, lớn hơn bán kính của chính nó một chút (@fig:exo-barycentre). Khối tâm của Hệ Mặt Trời nằm ngay bên ngoài bề mặt Mặt Trời. Ngôi sao đi hết đường tròn nhỏ của nó trong cùng chu kì $P$ mà hành tinh đi hết đường tròn lớn.

::: figure fig:exo-barycentre {fig=a1-13-barycentre width=0.8}
Mặt Trời và Sao Mộc quay quanh khối tâm của chúng (dấu chữ thập) trong 11,86 năm. Các mũi tên cho vận tốc của chúng tại một thời điểm, ngược hướng nhau. Bên trái: quỹ đạo của Sao Mộc, với đường tròn của Mặt Trời quá nhỏ để thấy. Bên phải: đường tròn của Mặt Trời, phóng to, nằm ngay bên ngoài bề mặt của nó.
:::

Ngôi sao chuyển động trên đường tròn của nó với tốc độ $v_\star = 2\pi a_\star/P$. Ta chỉ thấy phần tốc độ ấy dọc theo hướng nhìn, nhờ dịch chuyển Doppler của @eq:spc-radial-velocity. Gọi $i$ là độ nghiêng giữa mặt phẳng quỹ đạo và mặt phẳng bầu trời, sao cho $i = \qty{90}{°}$ nghĩa là quỹ đạo được nhìn từ cạnh. Với quỹ đạo tròn, vận tốc xuyên tâm của ngôi sao dao động theo hình sin,
$$ v_\mathrm{r}(t) = \gamma + K \sin \frac{2\pi (t - t_0)}{P} , \qquad K = \frac{2\pi a_\star \sin i}{P} , $$ {#eq:exo-velocity-curve}
trong đó $\gamma$ là vận tốc của khối tâm và $t_0$ là một thời điểm ngôi sao đi qua $\gamma$ trên đường ra xa. Nửa dao động $K$ là *bán biên độ*. Tìm hành tinh từ một dao động như thế trong quang phổ của ngôi sao là **phương pháp vận tốc xuyên tâm**. @fig:exo-velocity-curve cho bạn chọn hành tinh và quỹ đạo, và xem đường cong thay đổi.

::: figure fig:exo-velocity-curve {fig=a1-13-velocity-curve width=1 interactive=exo-wobble}
Vận tốc xuyên tâm của một ngôi sao có một hành tinh trên quỹ đạo tròn, qua hai chu kì. Đường cong dao động $\pm K$ quanh vận tốc $\gamma$ của khối tâm, và lặp lại sau chu kì $P$. Trong hình động, người đọc chọn khối lượng và quỹ đạo của hành tinh.
:::

## Bán biên độ

Từ đường cong ta đọc được $P$ và $K$, và ta muốn biết khối lượng của hành tinh. Định luật thứ ba Kepler, @eq:kep-mass, cho kích thước quỹ đạo từ chu kì, $a^3 = G(M + m)P^2/(4\pi^2)$. Đưa $a$ vào @eq:exo-barycentre, rồi đưa $a_\star$ vào $K$:
$$ K = \left( \frac{2\pi G}{P} \right)^{1/3} \frac{m \sin i}{(M + m)^{2/3}} . $$ {#eq:exo-k}
Hành tinh nặng hơn cho dao động lớn hơn, chu kì ngắn hơn cũng vậy. Vì thế các hành tinh ở gần ngôi sao của chúng là dễ tìm nhất bằng phương pháp này.

::: example ex:exo-sun-k (Sự lắc lư của chính Mặt Trời)
Tìm bán biên độ dao động của Mặt Trời nhìn từ cạnh, chỉ do Sao Mộc và chỉ do Trái Đất.

Sao Mộc có $m = \qty{1.898e27}{kg}$ ở $a = \qty{5.204}{au} = \qty{7.785e11}{m}$, và $P = \qty{11.86}{yr} = \qty{3.743e8}{s}$. Với $M = \qty{1.989e30}{kg}$, @eq:exo-barycentre cho
$$ a_\star = \frac{\qty{1.898e27}{kg}}{\qty{1.991e30}{kg}} \times \qty{7.785e11}{m} = \qty{7.42e8}{m} , \qquad K = \frac{2\pi \times \qty{7.42e8}{m}}{\qty{3.743e8}{s}} = \qty{12.5}{m/s} . $$
Trái Đất có $m = \qty{5.972e24}{kg}$ ở $\qty{1.496e11}{m}$, nên $a_\star = \qty{4.49e5}{m}$. Trong một năm, $\qty{3.156e7}{s}$, điều đó cho $K = \qty{0.089}{m/s}$. Sao Mộc kéo Mặt Trời đi với tốc độ của một chiếc xe đạp nhanh, Trái Đất với tốc độ của một con kiến.
:::

## Khối lượng tối thiểu

Dao động cho $m \sin i$, không cho $m$. Một hành tinh trên quỹ đạo nhìn gần như chính diện kéo ngôi sao của nó đi ngang bầu trời, không về phía ta, và hầu như không gây dịch chuyển. Với hành tinh nhẹ hơn nhiều so với ngôi sao, $M + m \approx M$, và @eq:exo-k cho
$$ m \sin i = K \left( \frac{P}{2\pi G} \right)^{1/3} M^{2/3} . $$ {#eq:exo-min-mass}
Khối lượng của ngôi sao suy ra từ loại phổ và vị trí của nó trên biểu đồ HR ở Chương 8. Vì $\sin i \le 1$, khối lượng thật ít nhất bằng $m \sin i$, được gọi là **khối lượng tối thiểu**.

Khối lượng thật lớn hơn mức tối thiểu bao nhiêu? Với các quỹ đạo định hướng ngẫu nhiên trong không gian, xác suất để $i$ nhỏ hơn một góc $i_0$ là $1 - \cos i_0$. Một nửa số quỹ đạo có $i > \qty{60}{°}$, tức $\sin i > 0,87$, và khối lượng thật của chúng không vượt quá mức tối thiểu 15 phần trăm. Chỉ $1 - \cos \qty{30}{°} = 13$ phần trăm có $\sin i < 0,5$, với khối lượng thật hơn gấp đôi mức tối thiểu. @fig:exo-inclination vẽ điều này. Một lần đi qua, @sec:exo-transits, xác định $i$ cho số ít hành tinh có lần đi qua.

::: figure fig:exo-inclination {fig=a1-13-inclination width=0.8}
Bên trái: một quỹ đạo nhìn ở độ nghiêng $i$. Chỉ phần $v_\star \sin i$ của tốc độ ngôi sao nằm dọc theo hướng nhìn. Bên phải: tỉ lệ các quỹ đạo định hướng ngẫu nhiên có khối lượng thật vượt khối lượng tối thiểu theo một hệ số cho trước.
:::

## 51 Pegasi b

Dấu hiệu đầu tiên của một hành tinh từ sự lắc lư đến vào năm 1988. Bruce Campbell, Gordon Walker và Stephenson Yang thấy một dao động chậm ở sao $\gamma$ Cephei, nhưng họ không thể chắc chắn về nó [@campbell1988]. Hành tinh ấy mãi đến năm 2003 mới được xác nhận. Năm 1995, Michel Mayor và Didier Queloz ở Genève tìm thấy một dao động $\qty{59}{m/s}$ ở sao 51 Pegasi, với chu kì chỉ 4,23 ngày [@mayor1995]. Chỉ vài tuần sau, Geoffrey Marcy và Paul Butler thấy cùng dao động ấy từ California [@marcy1997]. Mayor và Queloz cùng nhận Giải Nobel Vật lí năm 2019 cho phát hiện này. @fig:exo-51peg cho thấy một bản ghi sau này của cùng ngôi sao, với đường sin của @eq:exo-velocity-curve.

::: figure fig:exo-51peg {fig=a1-13-51peg width=1}
Vận tốc xuyên tâm của 51 Pegasi theo pha của quỹ đạo, với đường sin khớp có $K = \qty{56}{m/s}$ và $P = \qty{4.2308}{d}$. Mỗi điểm có thanh sai số của nó. Máy quang phổ lần lượt dùng ba đầu thu, và phép khớp cho mỗi đầu thu một điểm không riêng. Dữ liệu: Đài thiên văn Lick, 1995 đến 2011 [@fischer2014].
:::

::: example ex:exo-51peg (Khối lượng tối thiểu của 51 Pegasi b)
51 Pegasi có khối lượng $M = 1.11\,M_\odot = \qty{2.21e30}{kg}$ [@butler2006]. Hành tinh của nó cho $K = \qty{56}{m/s}$ với $P = \qty{4.23}{d} = \qty{3.655e5}{s}$. Tìm khối lượng tối thiểu của hành tinh và bán kính quỹ đạo của nó.

Theo @eq:exo-min-mass,
$$ m \sin i = \qty{56}{m/s} \times \left( \frac{\qty{3.655e5}{s}}{2\pi \times \qty{6.674e-11}{N.m^2/kg^2}} \right)^{1/3} \times (\qty{2.21e30}{kg})^{2/3} = \qty{9.07e26}{kg} . $$
Đó là $0.48$ khối lượng Sao Mộc, hay 152 khối lượng Trái Đất. Theo @eq:hrd-third-law, quỹ đạo có $a = (1.11 \times (4.23/365.25)^2)^{1/3}\ \mathrm{au} = \qty{0.053}{au}$. Tức là gần ngôi sao của nó gấp bảy lần so với Sao Thủy gần Mặt Trời. Ở khoảng cách ấy, hành tinh hẳn bị nung nóng tới hơn $\qty{1000}{K}$.
:::

Không ai ngờ có một thế giới như vậy. Một hành tinh khổng lồ có khối lượng cỡ Sao Mộc, trên quỹ đạo vài ngày, là một **Sao Mộc nóng**. Trong Hệ Mặt Trời, các hành tinh khổng lồ nằm ở xa, ngoài $\qty{5}{au}$. Các mô hình về sự hình thành hành tinh đặt các hành tinh khổng lồ ở đó, nơi băng có thể đông lại. Vậy nhiều khả năng các Sao Mộc nóng đã hình thành ở xa rồi sau đó dời vào trong. Ở phần sau của chương này, ta sẽ hỏi chúng phổ biến đến đâu.

## Một mét trên giây

Một máy quang phổ có thể đo dịch chuyển nhỏ đến đâu? Tốc độ $\qty{1}{m/s}$ dịch một vạch đi $1/c = 3.3 \times 10^{-9}$ bước sóng của nó. Ở $\qty{550}{nm}$, đó là $\qty{1.8e-6}{nm}$. Máy quang phổ HARPS, bắt đầu hoạt động ở Chile năm 2003, có mỗi điểm ảnh ứng với khoảng $\qty{800}{m/s}$ [@mayor2003]. Nó đạt tới $\qty{1}{m/s}$ nhờ hai cách. Nó giữ thiết bị trong chân không ở nhiệt độ ổn định, và nó lấy trung bình dịch chuyển của hàng nghìn vạch. Máy kế nhiệm của nó, ESPRESSO, nhắm tới $\qty{0.1}{m/s}$ [@pepe2021].

@fig:exo-sun-wobble đặt dao động của Mặt Trời cạnh các giới hạn này. Con số $\qty{12.5}{m/s}$ của Sao Mộc vượt xa chúng. Con số $\qty{0.09}{m/s}$ của Trái Đất còn thấp hơn cả mục tiêu của ESPRESSO. Chính ngôi sao là một giới hạn tệ hơn thiết bị. Bề mặt của nó sôi sục, các vết đen của nó quay cùng nó, và cả hai làm dịch các vạch khoảng $\qty{1}{m/s}$. Một Trái Đất quanh một ngôi sao giống Mặt Trời vẫn nằm ngoài tầm của phương pháp vận tốc xuyên tâm.

::: figure fig:exo-sun-wobble {fig=a1-13-sun-wobble width=1}
Vận tốc xuyên tâm của Mặt Trời nhìn từ cạnh trong 24 năm. Trên: chỉ do Sao Mộc. Dưới: chỉ do Trái Đất, và cùng dao động ấy vẽ lớn gấp 10 lần. Các đường nét đứt đánh dấu $\pm\qty{1}{m/s}$, gần độ chính xác tốt nhất của HARPS, và $\pm\qty{0.1}{m/s}$, mục tiêu của ESPRESSO.
:::

::: check chk:exo-wobble
1. Một ngôi sao một khối lượng Mặt Trời có một hành tinh 10 khối lượng Trái Đất ở $\qty{1}{au}$. Tìm $K$ với quỹ đạo nhìn từ cạnh, bằng cách lấy tỉ lệ từ con số $\qty{0.089}{m/s}$ của Trái Đất.
2. Hai hành tinh cùng khối lượng quay quanh cùng một ngôi sao với chu kì 4 ngày và 400 ngày. Tìm tỉ số bán biên độ của chúng.
3. Một hành tinh có $m \sin i = 2$ khối lượng Sao Mộc. Quỹ đạo của nó có $i = \qty{30}{°}$. Tìm khối lượng thật của nó.
4. Vì sao đo được vận tốc xuyên tâm $\qty{1}{m/s}$, khi một điểm ảnh của máy quang phổ ứng với khoảng $\qty{800}{m/s}$?
:::
