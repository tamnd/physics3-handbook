---
title: Nguyên tử Thomson và những gì mô hình tiên đoán
source: content/Q1-modern-physics/06-nucleus/01-rth-thomson-atom.md
source_hash: "d829fab9"
translator: agent
reviewed_by: ""
---

Muốn nhìn vào bên trong một vật quá nhỏ đối với kính hiển vi, ta có thể bắn những vật khác vào nó rồi xem chúng bay ra thế nào. Năm 1909, thứ tốt nhất để bắn là hạt alpha phát ra từ nguồn phóng xạ. Vì vậy, trước khi nói đến các thí nghiệm, ta hãy xem nguyên tử Thomson tác động lên hạt alpha ra sao. Một nguyên tử làm hạt lệch chưa tới một phần trăm độ. Một nghìn nguyên tử xếp thành hàng làm hạt lệch vài phần mười độ, và hầu như không bao giờ quá vài độ.

## Bánh pudding nhân mận

Đến năm 1904, các nhà vật lí đã biết rằng mọi nguyên tử đều chứa electron, và xét cả nguyên tử thì nó trung hoà về điện. Vậy trong nguyên tử phải có thứ gì đó mang điện tích dương bằng điện tích của các electron. J. J. Thomson đề xuất rằng điện tích dương này lấp đầy một quả cầu có kích thước bằng nguyên tử, và các electron nằm bên trong quả cầu đó, @fig:rth-thomson-atom [@thomson1904]. Đây là **mẫu nguyên tử Thomson**, đôi khi còn gọi là mô hình bánh pudding nhân mận. Mô hình không có phần nào nhỏ và cứng: điện tích dương trải đều khắp thể tích nguyên tử. Chương 1 đã dùng mô hình này để ước lượng tần số của ánh sáng mà nguyên tử phát ra (@sec:cri-atoms).

::: figure fig:rth-thomson-atom {fig=q1-06-thomson-atom width=0.8}
Hạt alpha đi qua nguyên tử vàng theo mô hình Thomson, sơ đồ. Điện tích dương $+Ze$ lấp đầy quả cầu có kích thước bằng nguyên tử, và các electron nằm bên trong. Góc $\theta$ được vẽ lớn hơn thực tế nhiều lần.
:::

Hạt dùng để thăm dò là hạt alpha, loại hạt mà Rutherford tìm thấy trong tia phóng xạ của urani năm 1899 (@sec:cri-new-rays) [@rutherford1899]. Hạt alpha là nguyên tử heli đã mất hai electron. Hạt mang điện tích $+2e$, và có khối lượng gấp 7294 lần khối lượng electron. Các nguồn phóng xạ hồi 1909 phát ra hạt alpha có động năng từ khoảng $\qty{5}{MeV}$ đến $\qty{7.7}{MeV}$. Ở $\qty{7.7}{MeV}$, hạt alpha chuyển động với tốc độ bằng 6,4 phần trăm tốc độ ánh sáng. Năng lượng của hạt chỉ lệch 0,3 phần trăm so với $\frac{1}{2}mv^2$, nên cơ học Newton là đủ dùng cho chương này.

## Kích thước nguyên tử

Mô hình cần biết bán kính của quả cầu. Hãy lấy một lá vàng và chia đều thể tích cho các nguyên tử. Vàng có khối lượng riêng $\rho = \qty{19.32}{g/cm^3}$ và khối lượng mol $M = \qty{196.97}{g/mol}$. Số nguyên tử trong một đơn vị thể tích là

$$
n = \frac{\rho N_\mathrm{A}}{M} = \qty{5.907e28}{m^{-3}}.
$$ {#eq:rth-number-density}

Mỗi nguyên tử chiếm thể tích $1/n = \qty{1.693e-29}{m^3}$. Quả cầu có thể tích này có bán kính

$$
R = \left(\frac{3}{4\pi n}\right)^{1/3} = \qty{0.1593}{nm}.
$$ {#eq:rth-atom-radius}

Chương này dùng $R$ để chỉ bán kính quả cầu Thomson của nguyên tử vàng. Trong chất rắn, các nguyên tử chạm vào các nguyên tử bên cạnh, nên bán kính thật gần với giá trị này, sai khác trong phạm vi vài chục phần trăm.

## Điện trường bên trong quả cầu

Cú đẩy lên hạt alpha đến từ điện trường của quả cầu, nên ta bắt đầu từ đó. Quả cầu tích điện đều, điện tích $Q$ và bán kính $R$, tạo ra điện trường hướng ra xa tâm. Theo định luật Gauss (@sec:gau-symmetry), độ lớn của điện trường ở khoảng cách $r$ tính từ tâm là

$$
E(r) = \frac{Q}{4\pi\varepsilon_0}\,\frac{r}{R^3} \quad (r \leq R), \qquad E(r) = \frac{Q}{4\pi\varepsilon_0}\,\frac{1}{r^2} \quad (r \geq R).
$$ {#eq:rth-ball-field}

Bên trong quả cầu, điện trường tăng tỉ lệ với $r$, như ở @eq:gau-ball-inside, còn bên ngoài thì giảm theo $1/r^2$, @fig:rth-sphere-field. Vì sao điện trường lớn nhất ở bề mặt? Ở bên trong, điện tích nằm trong bán kính $r$ tăng theo $r^3$, còn diện tích mặt cầu chỉ tăng theo $r^2$. Ở bên ngoài, điện tích không tăng thêm nữa, nhưng diện tích mặt cầu vẫn tiếp tục tăng. Với vàng, $Q = 79e$, và điện trường ở bề mặt là $E(R) = \qty{4.48e12}{V/m}$.

::: figure fig:rth-sphere-field {fig=q1-06-sphere-field width=0.8}
Điện trường của quả cầu tích điện đều theo khoảng cách từ tâm, @eq:rth-ball-field. Điện trường tăng tuyến tính bên trong quả cầu và giảm theo $1/r^2$ bên ngoài. Nó lớn nhất ở bề mặt.
:::

Trong nguyên tử trung hoà, các electron mang điện trái dấu triệt tiêu điện trường của quả cầu ở bên ngoài, và triệt tiêu một phần ở bên trong. Ở đây ta bỏ qua electron khi tính cú đẩy của quả cầu. Làm vậy ta được cú đẩy lớn nhất mà mô hình cho phép, nên cách tính không thiệt cho mô hình.

## Cú đẩy của một nguyên tử

Hạt alpha có điện tích $+2e$, khối lượng $m$ và tốc độ $v$ bay qua quả cầu theo một đường thẳng. Đường thẳng này cách tâm một khoảng $b$, gọi là [[impact-parameter]] (@sec:collisions-in-2d). Tại một điểm trên đường thẳng, cách tâm một khoảng $r$, điện trường có độ lớn cho bởi @eq:rth-ball-field. Thành phần vuông góc với đường thẳng của điện trường là $E(r)\,b/r$. Vậy lực vuông góc với đường thẳng là

$$
F_\perp = 2e\,\frac{Ze}{4\pi\varepsilon_0}\,\frac{r}{R^3}\,\frac{b}{r} = \frac{2Ze^2}{4\pi\varepsilon_0}\,\frac{b}{R^3}.
$$ {#eq:rth-thomson-force}

Biến $r$ bị triệt tiêu, nên lực vuông góc với đường thẳng như nhau tại mọi điểm bên trong quả cầu. Lực dọc theo đường thẳng làm hạt chậm lại khi đi vào và nhanh trở lại khi đi ra, nên tác dụng của nó tự bù trừ. Dây cung nằm trong quả cầu dài $2\sqrt{R^2 - b^2}$, và hạt đi hết dây cung trong thời gian $2\sqrt{R^2 - b^2}/v$. Cú đẩy theo phương vuông góc bằng lực nhân với thời gian đó. Góc lệch bằng cú đẩy chia cho động lượng $mv$, với $K = \frac{1}{2}mv^2$:

$$
\theta(b) = \frac{2Ze^2}{4\pi\varepsilon_0 K R}\,\frac{b}{R}\sqrt{1 - \frac{b^2}{R^2}}, \qquad b \leq R.
$$ {#eq:rth-thomson-deflection}

Kết quả này coi đường đi là thẳng và tốc độ không đổi. Điều đó chỉ đúng khi góc lệch nhỏ, và góc lệch hoá ra rất nhỏ. Thừa số $(b/R)\sqrt{1 - b^2/R^2}$ bằng không ở tâm và ở mép, và đạt giá trị lớn nhất $\frac{1}{2}$ tại $b = R/\sqrt{2}$, @fig:rth-one-atom. Vậy trong mô hình này, không nguyên tử nào làm hạt alpha lệch quá

$$
\theta_\mathrm{max} = \frac{Ze^2}{4\pi\varepsilon_0 K R}.
$$ {#eq:rth-thomson-max}

::: figure fig:rth-one-atom {fig=q1-06-one-atom width=0.8}
Góc mà quả cầu Thomson làm lệch hạt alpha, theo tham số va chạm, @eq:rth-thomson-deflection. Đường đi qua tâm không bị bẻ cong, đường sượt qua mép cũng vậy. Góc lớn nhất $\theta_\mathrm{max}$ ứng với $b = R/\sqrt{2}$.
:::

Để tính ra số, ta cần tổ hợp $e^2/(4\pi\varepsilon_0) = \qty{1.440}{MeV.fm}$, đại lượng mà chương này sẽ dùng nhiều lần. Một femtômét bằng $\qty{1e-15}{m}$, nên bán kính nguyên tử vàng là $R = \qty{1.593e5}{fm}$.

::: example ex:rth-thomson-largest (Góc lệch lớn nhất do một nguyên tử vàng gây ra)
Hạt alpha $\qty{5.0}{MeV}$ đi qua một nguyên tử vàng theo mô hình Thomson. Tìm góc lớn nhất mà quả cầu có thể làm hạt lệch. So sánh góc này với góc lớn nhất mà một electron có thể làm hạt lệch.

Theo @eq:rth-thomson-max, $\theta_\mathrm{max} = 79 \times \qty{1.440}{MeV.fm}/(\qty{5.0}{MeV} \times \qty{1.593e5}{fm}) = \qty{1.43e-4}{rad}$, tức $0{,}0082°$. Electron đứng yên nhẹ hơn hạt alpha 7294 lần. Vật nặng va vào vật nhẹ đang đứng yên chỉ lệch tối đa một góc có sin bằng tỉ số hai khối lượng (@exr:rth-heavy-light). Ở đây góc đó là $1/7294 = \qty{1.37e-4}{rad}$, tức $0{,}0079°$. Cả hai góc đều vào cỡ một phần trăm độ. Ở $\qty{7.7}{MeV}$, quả cầu chỉ cho $0{,}0053°$, vì $\theta_\mathrm{max}$ giảm theo $1/K$.
:::

## Nhiều cú đẩy nhỏ

Lá kim loại dày nhiều lớp nguyên tử. Lá vàng mà Rutherford dùng năm 1911 dày khoảng $t = \qty{0.4}{\micro m}$ [@rutherford1911]. Hạt alpha gặp một nguyên tử khi đường đi của hạt cách tâm nguyên tử chưa tới $R$. Mỗi nguyên tử chắn trước hạt một đĩa diện tích $\pi R^2$, nên trên đường xuyên qua lá, hạt gặp

$$
N = n\pi R^2 t = \frac{3t}{4R}
$$ {#eq:rth-atoms-crossed}

nguyên tử; dạng thứ hai dùng @eq:rth-atom-radius. Với lá vàng của Rutherford, $N = 1883$.

Mỗi nguyên tử làm hạt lệch một góc nhỏ. Cú đẩy nằm trong mặt phẳng chứa đường đi và tâm nguyên tử, nên hướng của cú đẩy quanh trục chùm tia là ngẫu nhiên. Khi đó góc lệch của hạt là một vectơ nhỏ vuông góc với chùm tia, bằng tổng của $N$ vectơ nhỏ có hướng ngẫu nhiên, @fig:rth-random-walk. Đây là bài toán bước ngẫu nhiên. Các vectơ triệt tiêu nhau một phần, nên tổng tăng chậm hơn $N$. Với các bước độc lập, các trung bình bình phương cộng lại: trung bình bình phương của tổng bằng $N$ lần trung bình bình phương của một bước.

::: figure fig:rth-random-walk {fig=q1-06-random-walk width=1}
Mô phỏng góc lệch của tám hạt alpha $\qty{7.7}{MeV}$ trong lá vàng gồm các nguyên tử Thomson. Đồ thị cho thấy một thành phần của góc lệch theo phương vuông góc với chùm tia. Mỗi bước là cú đẩy của một nguyên tử, @eq:rth-thomson-deflection, với tham số va chạm ngẫu nhiên và hướng ngẫu nhiên. Các đường đứt biểu diễn căn quân phương của một thành phần, $\theta_0/\sqrt{2}$, tăng theo $\sqrt{N}$.
:::

Ta còn cần trung bình bình phương của một bước. Tham số va chạm phân bố ngẫu nhiên trên đĩa của nguyên tử, nên $u = b^2/R^2$ phân bố đều từ 0 đến 1. Theo @eq:rth-thomson-deflection, bình phương góc lệch là $4\theta_\mathrm{max}^2\,u(1 - u)$. Trung bình của $u(1 - u)$ trên khoảng này là $\frac{1}{2} - \frac{1}{3} = \frac{1}{6}$. Vậy trung bình bình phương của một bước là $\frac{2}{3}\theta_\mathrm{max}^2$, và sau $N$ nguyên tử, trung bình bình phương của góc lệch là

$$
\theta_0^2 = \frac{2}{3}N\theta_\mathrm{max}^2.
$$ {#eq:rth-thomson-width}

Với hạt alpha $\qty{7.7}{MeV}$ trong lá vàng của Rutherford, $\theta_0 = \sqrt{1255{,}6} \times 0{,}00531° = 0{,}188°$.

Tổng của nhiều bước nhỏ độc lập có phân bố chuẩn theo mỗi thành phần vuông góc với chùm tia. Khi đó độ lớn $\theta$ của góc lệch tuân theo phân bố Rayleigh. Tỉ lệ hạt bị lệch quá $\theta$ là

$$
P(>\theta) = \exp\left(-\frac{\theta^2}{\theta_0^2}\right).
$$ {#eq:rth-rayleigh}

Phân bố này đúng khi $N$ lớn, các bước độc lập với nhau và mỗi bước đều nhỏ. Góc lệch có xác suất lớn nhất là $\theta_0/\sqrt{2}$, ở đây bằng $0{,}133°$. Các electron góp thêm những cú đẩy riêng, cũng nhỏ cỡ như vậy, nên chúng làm nón lệch rộng ra một chút nhưng không làm nón đổi dạng.

Năm 1910, Geiger đã đo nón này [@geiger1910]. Ông đếm các hạt alpha đi qua những lá kim loại mỏng ở từng góc nhỏ. Với lá vàng dày bằng lá của Rutherford, góc có xác suất lớn nhất vào khoảng $0{,}87°$ [@rutherford1911]. Góc này lớn hơn giá trị mà mô hình cho, nhưng vẫn chưa tới một độ.

## Xác suất lệch 90°

Phân bố Rayleigh giảm rất nhanh, vì góc lệch có mặt trong số mũ dưới dạng bình phương. Hãy cho mô hình cái nón mà Geiger đã đo: góc có xác suất lớn nhất $0{,}87°$ nghĩa là $\theta_0 = \sqrt{2} \times 0{,}87° = 1{,}23°$. Khi đó, theo @eq:rth-rayleigh, tỉ lệ hạt lệch quá $3°$ là $2{,}6 \times 10^{-3}$. Tỉ lệ lệch quá $5°$ là $6{,}7 \times 10^{-8}$, và quá $10°$ là $10^{-28{,}7}$, @fig:rth-angle-tail. Với góc lệch quá $90°$, số mũ là $-(90/1{,}23)^2 = -5351$, và tỉ lệ là

$$
P(>90°) = \mathrm{e}^{-5351} = 10^{-2324}.
$$ {#eq:rth-thomson-90}

Đây không phải là xác suất nhỏ, mà là hoàn toàn không có khả năng. Mỗi gam radi trong nguồn alpha phát ra khoảng $10^{11}$ hạt mỗi giây. Ngay cả một nguồn đã hoạt động từ thuở vũ trụ mới hình thành cũng không cho nổi một hạt lệch quá $90°$. Thế nhưng số liệu của Geiger và Marsden cho thấy lá vàng dày cỡ đó làm khoảng một trong 20 000 hạt alpha lệch đi trung bình $90°$ [@rutherford1911]. Vậy các góc lệch lớn phải đến từ một cú đẩy lớn duy nhất, chứ không từ nhiều cú đẩy nhỏ. Mục tiếp theo sẽ đi theo ý tưởng này.

::: figure fig:rth-angle-tail {fig=q1-06-angle-tail width=1}
Tỉ lệ hạt alpha bị nhiều cú đẩy nhỏ làm lệch quá $\theta$, @eq:rth-rayleigh, trên thang logarit. Độ rộng lấy theo giá trị mà Geiger đo cho vàng, ứng với góc có xác suất lớn nhất $0{,}87°$. Ở $90°$, tỉ lệ là $10^{-2324}$, thấp hơn đồ thị rất xa.
:::

::: check chk:rth-thomson-atom
1. Nhôm có khối lượng riêng $\qty{2.70}{g/cm^3}$ và khối lượng mol $\qty{26.98}{g/mol}$. Tìm bán kính nguyên tử nhôm theo mô hình Thomson, và góc lớn nhất mà nguyên tử này làm lệch hạt alpha $\qty{7.7}{MeV}$.
2. Vì sao góc lệch của hạt sau $N$ nguyên tử tăng theo $\sqrt{N}$ chứ không theo $N$?
3. Bạn tăng gấp đôi bề dày lá kim loại. $\theta_0$ thay đổi bao nhiêu lần? Tỉ lệ hạt lệch quá $5°$ sẽ ra sao, nếu trước đó tỉ lệ này là $6{,}7 \times 10^{-8}$?
:::
