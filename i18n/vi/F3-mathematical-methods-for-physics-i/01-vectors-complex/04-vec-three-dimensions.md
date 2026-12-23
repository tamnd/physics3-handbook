---
title: Vectơ trong không gian
source: content/F3-mathematical-methods-for-physics-i/01-vectors-complex/04-vec-three-dimensions.md
source_hash: "f76555d9"
translator: agent
reviewed_by: ""
---

Hãy nhìn một trong các dây néo giữ cho một cột cao đứng thẳng. Dây chạy xuống và choãi ra một bên, nên hình vẽ trên một tờ giấy không cho thấy hết dây đi về đâu. Bạn cần biết dây đi bao xa theo ba hướng: đông, bắc và lên trên. Hãy lấy ba trục vuông góc với nhau từng đôi một, $x$, $y$ và $z$, thành một hệ trục thuận như trong @sec:vec-cross-product. Với các vectơ đơn vị $\hat{\mathbf{x}}$, $\hat{\mathbf{y}}$ và $\hat{\mathbf{z}}$, một vectơ trong không gian là
$$ \mathbf{a} = a_x\hat{\mathbf{x}} + a_y\hat{\mathbf{y}} + a_z\hat{\mathbf{z}} , \qquad a = \sqrt{a_x^2 + a_y^2 + a_z^2} . $$ {#eq:vec-space}
Để tìm độ dài, ta dùng định lí Pythagoras hai lần: trước hết trong mặt phẳng $xy$, $\sqrt{a_x^2 + a_y^2}$, rồi với $a_z$ vuông góc với mặt phẳng đó (@fig:vec-axes-3d). Các quy tắc của những mục trước vẫn giữ nguyên trong không gian. Ta cộng các vectơ theo từng thành phần, và @eq:vec-dot-components và @eq:vec-cross-components đã được viết cho ba thành phần ngay từ đầu.

::: figure fig:vec-axes-3d {fig=f3-01-axes-3d width=0.8}
Một vectơ $\mathbf{a}$ trong không gian và ba thành phần của nó theo các trục thuận $x$, $y$ và $z$. Các đường nét đứt đi từ ngọn của $\mathbf{a}$ đến mặt phẳng $xy$ và từ đó đến các trục. Các góc $\alpha$, $\beta$ và $\gamma$ giữa $\mathbf{a}$ và ba trục là các góc chỉ phương của $\mathbf{a}$.
:::

## Các côsin chỉ phương

Trong mặt phẳng, một góc là đủ để xác định hướng. Trong không gian cần hai góc, như vĩ độ và kinh độ của một nơi trên Trái Đất. Một cách khác, đối xử với ba trục như nhau, là dùng các góc $\alpha$, $\beta$ và $\gamma$ giữa vectơ và ba trục. Theo @eq:vec-projection, thành phần theo $x$ là $a_x = \mathbf{a} \cdot \hat{\mathbf{x}} = a\cos\alpha$, và tương tự. Các côsin của ba góc là các côsin chỉ phương của $\mathbf{a}$:
$$ \cos\alpha = \frac{a_x}{a} , \qquad \cos\beta = \frac{a_y}{a} , \qquad \cos\gamma = \frac{a_z}{a} , \qquad \cos^2\alpha + \cos^2\beta + \cos^2\gamma = 1 . $$ {#eq:vec-direction-cosines}
Phương trình cuối là @eq:vec-space chia cho $a^2$. Phương trình này cho thấy ba góc không độc lập với nhau: biết hai góc thì biết côsin của góc thứ ba, sai khác một dấu. Ba côsin chỉ phương là các thành phần của vectơ đơn vị $\hat{\mathbf{a}} = \mathbf{a}/a$.

Ví dụ, một dây néo kéo đỉnh cột với lực $\mathbf{F} = (3,\ 4,\ -12)\ \mathrm{kN}$, với $z$ hướng lên. Độ lớn là $\sqrt{9 + 16 + 144}\ \mathrm{kN} = \qty{13}{kN}$. Các côsin chỉ phương là $3/13$, $4/13$ và $-12/13$, nên dây hợp với ba trục các góc $76{,}7^\circ$, $72{,}1^\circ$ và $157{,}4^\circ$. Dây kéo xuống dưới phương ngang một góc $157{,}4^\circ - 90^\circ = 67{,}4^\circ$, và phần thẳng đứng của lực kéo, \qty{12}{kN}, ép cột xuống đất.

## Tích hỗn tạp

Ba vectơ $\mathbf{a}$, $\mathbf{b}$ và $\mathbf{c}$ từ một điểm là ba cạnh của một hình hộp có các mặt bên xiên (@fig:vec-triple-box). Tích có hướng $\mathbf{a} \times \mathbf{b}$ vuông góc với đáy của hình hộp và có độ dài bằng diện tích đáy. Lấy tích vô hướng của vectơ này với $\mathbf{c}$, ta được diện tích đáy nhân với chiều cao của $\mathbf{c}$ so với đáy. Vì vậy tích hỗn tạp
$$ \mathbf{c} \cdot (\mathbf{a} \times \mathbf{b}) = \pm V $$ {#eq:vec-triple}
là thể tích $V$ của hình hộp, sai khác một dấu. Dấu là $+$ khi $\mathbf{a}$, $\mathbf{b}$ và $\mathbf{c}$, theo thứ tự này, tạo thành một hệ thuận. Khi ba vectơ nằm trong một mặt phẳng, hình hộp dẹt đi và tích hỗn tạp bằng không. Đó là cách thử xem ba vectơ có đồng phẳng không. Khi hoán vị vòng quanh ba vectơ, $\mathbf{a} \to \mathbf{b} \to \mathbf{c} \to \mathbf{a}$, giá trị không đổi, vì vẫn là hình hộp đó với một mặt khác làm đáy. Các chứng minh có trong math3:A1, Chương 1.

::: figure fig:vec-triple-box {fig=f3-01-triple-box width=0.8}
Hình hộp có các cạnh $\mathbf{a}$, $\mathbf{b}$ và $\mathbf{c}$. Vectơ $\mathbf{a} \times \mathbf{b}$ vuông góc với đáy và có độ dài bằng diện tích đáy. Chiều cao của hình hộp là thành phần của $\mathbf{c}$ dọc theo $\mathbf{a} \times \mathbf{b}$.
:::

Trong vật lí, thể tích hình hộp cho biết có bao nhiêu chất lưu đi qua một mặt. Nước chảy với vận tốc đều $\mathbf{v}$ qua một khung phẳng có các cạnh $\mathbf{a}$ và $\mathbf{b}$. Trong một khoảng thời gian $\Delta t$, lượng nước đi qua khung chiếm đầy một hình hộp có các cạnh $\mathbf{a}$, $\mathbf{b}$ và $\mathbf{v}\,\Delta t$. Thể tích đi qua trong mỗi giây là $\mathbf{v} \cdot (\mathbf{a} \times \mathbf{b})$.

::: example ex:vec-net (Nước qua một tấm lưới nghiêng)
Một con sông chảy với $\mathbf{v} = (0{,}80,\ 0,\ 0)\ \mathrm{m/s}$. Một tấm lưới đánh cá trên một khung có các cạnh $\mathbf{a} = (0,\ 2{,}0,\ 0)\ \mathrm{m}$, ngang qua sông, và $\mathbf{b} = (0{,}60,\ 0,\ 1{,}2)\ \mathrm{m}$, nghiêng về phía hạ lưu. Mỗi giây có bao nhiêu mét khối nước đi qua tấm lưới?

*Ước lượng.* Nhìn từ phía dòng nước, tấm lưới cao $\qty{1.2}{m}$ và rộng \qty{2.0}{m}. Nước chảy qua diện tích \qty{2.4}{m^2} với tốc độ \qty{0.80}{m/s}, tức là khoảng \qty{2}{m^3/s}.

*Tích có hướng.* Theo @eq:vec-cross-components,
$$ \mathbf{a} \times \mathbf{b} = \bigl((2.0)(1.2) - 0,\ 0 - 0,\ 0 - (2.0)(0.60)\bigr)\ \mathrm{m^2} = (2.4,\ 0,\ -1.2)\ \mathrm{m^2} . $$
Độ dài của vectơ này, $\sqrt{2{,}4^2 + 1{,}2^2}\ \mathrm{m^2} = \qty{2.68}{m^2}$, là diện tích của tấm lưới.

*Thể tích mỗi giây.* $\mathbf{v} \cdot (\mathbf{a} \times \mathbf{b}) = (0{,}80)(2{,}4)\ \mathrm{m^3/s} = \qty{1.92}{m^3/s}$.

*Kiểm tra.* Lượng nước không ứng với toàn bộ diện tích của tấm lưới, \qty{2.68}{m^2}, mà chỉ ứng với phần vuông góc với dòng chảy, \qty{2.4}{m^2}. Với cùng diện tích, lưới càng nghiêng về phía hạ lưu thì nước đi qua càng ít. Đơn vị là $(\mathrm{m/s})(\mathrm{m^2}) = \mathrm{m^3/s}$. Chương 7 gọi thể tích mỗi giây này là thông lượng của trường vận tốc qua tấm lưới.
:::

## Sự quay của Trái Đất

Một vật quay quanh một trục có vận tốc góc $\boldsymbol{\omega}$, một vectơ dọc theo trục. Độ dài $\omega$ là góc quay được trong mỗi giây. Quy tắc bàn tay phải cho biết hướng: khum các ngón tay theo chiều quay, và ngón cái chỉ theo $\boldsymbol{\omega}$. Một điểm của vật ở vị trí $\mathbf{r}$ tính từ một điểm trên trục chuyển động với vận tốc
$$ \mathbf{v} = \boldsymbol{\omega} \times \mathbf{r} . $$ {#eq:vec-omega-cross-r}
Hãy kiểm tra độ lớn. Góc giữa $\boldsymbol{\omega}$ và $\mathbf{r}$ là $\theta$, nên $v = \omega r\sin\theta$, và $r\sin\theta$ là khoảng cách từ điểm đến trục, tức là bán kính đường tròn mà điểm đó vẽ ra. Hướng của vận tốc vuông góc với trục và với $\mathbf{r}$, dọc theo đường tròn. Các phép quay nhỏ cộng như vectơ, nên các vận tốc góc cũng vậy, và $\boldsymbol{\omega}$ là một đại lượng vectơ theo nghĩa của @sec:vec-adding.

Trái Đất quay một vòng trong một ngày sao, \qty{86164}{s}, từ tây sang đông. Vectơ vận tốc góc hướng từ Nam Cực đến Bắc Cực, và có độ lớn
$$ \omega = \frac{2\pi}{\qty{86164}{s}} = \qty{7.292e-5}{rad/s} . $$ {#eq:vec-earth-omega}
Ngày sao là thời gian của một vòng quay so với các ngôi sao. Ngày sao ngắn hơn ngày mặt trời \qty{86400}{s} khoảng 4 phút, vì trong thời gian đó Trái Đất còn đi được một đoạn trên quỹ đạo quanh Mặt Trời.

::: example ex:vec-earth-speed (Tốc độ của một điểm trên Trái Đất)
Dùng @eq:vec-omega-cross-r, tìm tốc độ của một điểm trên mặt đất ở vĩ độ $\lambda$. Hãy coi Trái Đất là một quả cầu có bán kính $R = \qty{6.371e6}{m}$. Rồi tìm tốc độ ở $45^\circ$, ở xích đạo, và ở nơi bạn đang sống.

*Các vectơ.* Hãy đặt tâm Trái Đất ở gốc tọa độ, và trục $z$ dọc theo trục quay, hướng về Bắc Cực. Chọn trục $x$ sao cho điểm đang xét nằm trong mặt phẳng $xz$: $\boldsymbol{\omega} = (0,\ 0,\ \omega)$ và $\mathbf{r} = (R\cos\lambda,\ 0,\ R\sin\lambda)$ (@fig:vec-earth-omega).

*Tích có hướng.* Theo @eq:vec-cross-components,
$$ \mathbf{v} = \boldsymbol{\omega} \times \mathbf{r} = (0 - 0,\ \omega R\cos\lambda - 0,\ 0 - 0) = (0,\ \omega R\cos\lambda,\ 0) . $$
Vận tốc hướng theo $+y$, về phía đông, với tốc độ $v = \omega R\cos\lambda$.

*Số liệu.* $\omega R = (\qty{7.292e-5}{rad/s})(\qty{6.371e6}{m}) = \qty{464.6}{m/s}$ ở xích đạo. Ở $45^\circ$, $v = (\qty{464.6}{m/s})(0{,}7071) = \qty{328.5}{m/s}$. Ở Hà Nội, $\lambda = 21{,}0^\circ$ và tốc độ là \qty{433.7}{m/s}.

*Kiểm tra.* Tốc độ lớn nhất ở xích đạo và bằng không ở hai cực, nằm trên trục. Một điểm ở xích đạo đi hết một đường tròn $2\pi R = \qty{40030}{km}$ trong \qty{86164}{s}, tức là \qty{464.6}{m/s}. Đơn vị là $(\mathrm{rad/s})(\mathrm{m}) = \mathrm{m/s}$, vì radian là một con số thuần túy.
:::

::: figure fig:vec-earth-omega {fig=f3-01-earth-omega width=0.8}
Trái Đất với vận tốc góc $\boldsymbol{\omega}$ dọc theo trục. Một điểm ở vĩ độ $45^\circ$ có vị trí $\mathbf{r}$ tính từ tâm. Vận tốc $\mathbf{v} = \boldsymbol{\omega} \times \mathbf{r}$ của điểm này hướng về phía đông, dọc theo vĩ tuyến, đường tròn có bán kính $R\cos 45^\circ$.
:::

## Quỹ đạo của Trái Đất

Khi Trái Đất chuyển động quanh Mặt Trời, có một đại lượng không đổi, và tích có hướng cho ta đại lượng đó. Gọi $\mathbf{r}$ là vị trí của Trái Đất tính từ Mặt Trời và $\mathbf{v}$ là vận tốc của Trái Đất. Trong một khoảng thời gian ngắn $\mathrm{d}t$, đường nối Mặt Trời với Trái Đất quét một tam giác mảnh có các cạnh $\mathbf{r}$ và $\mathbf{v}\,\mathrm{d}t$. Diện tích tam giác bằng nửa độ dài của $\mathbf{r} \times \mathbf{v}\,\mathrm{d}t$, theo @sec:vec-cross-product. Vì vậy vectơ
$$ \mathbf{h} = \mathbf{r} \times \mathbf{v} $$ {#eq:vec-specific-angular-momentum}
có độ dài bằng hai lần tốc độ quét diện tích của đường nối, và có hướng là pháp tuyến của mặt phẳng quỹ đạo. Nhân $\mathbf{h}$ với khối lượng, ta được mômen động lượng $\mathbf{L} = m\mathbf{h}$. Lực của Mặt Trời lên Trái Đất hướng theo $-\mathbf{r}$, nên mômen lực $\mathbf{r} \times \mathbf{F}$ đối với Mặt Trời bằng không, và $\mathbf{h}$ không thể thay đổi. Kepler đã tìm ra điều này dưới dạng định luật thứ hai của ông: đường nối Mặt Trời với một hành tinh quét những diện tích bằng nhau trong những khoảng thời gian bằng nhau. Phần vật lí có trong Chương 12 của M1; ở đây số liệu kiểm tra phương pháp.

::: example ex:vec-earth-orbit (Mômen động lượng của Trái Đất từ vị trí trong một năm)
Bộ số liệu `horizons-earth` cho vị trí và vận tốc của Trái Đất trong từng ngày của năm 2025, lấy từ JPL Horizons [@horizons2026; @park2021]. Các vị trí được tính từ Mặt Trời, trong mặt phẳng hoàng đạo, tức mặt phẳng của quỹ đạo, với $z$ hướng về phía bắc. Nói cho chặt chẽ, số liệu là của khối tâm hệ Trái Đất và Mặt Trăng: chính Trái Đất lắc lư quanh điểm đó mỗi tháng một lần. Hãy tính $\mathbf{h} = \mathbf{r} \times \mathbf{v}$ cho từng ngày, và kiểm tra xem $\mathbf{h}$ có giữ nguyên không.

*Một ngày.* Ngày 1 tháng 1 năm 2025, số liệu cho $\mathbf{r} = (-26728815,\ 144654329,\ -8016)\ \mathrm{km}$ và $\mathbf{v} = (-29{,}777930,\ -5{,}524040,\ 0{,}000475)\ \mathrm{km/s}$. Thành phần $z$ của $\mathbf{h}$ là
$$ h_z = x v_y - y v_x = \bigl[(-26728815)(-5.524040) - (144654329)(-29.777930)\bigr]\ \mathrm{km^2/s} = \qty{4.45516e9}{km^2/s} . $$
Các thành phần $x$ và $y$ nhỏ hơn $10^{-4}$ lần $h_z$, nên $\mathbf{h}$ hướng theo $z$, vuông góc với mặt phẳng hoàng đạo.

*Cả năm.* 366 giá trị của $h$ nằm giữa \qty{4.45508e9}{km^2/s} và \qty{4.45516e9}{km^2/s}. Chúng khác nhau chưa đến 2 phần $10^5$, trong khi khoảng cách $r$ thay đổi 3,4 phần trăm và tốc độ $v$ thay đổi 3,4 phần trăm theo chiều ngược lại (@fig:vec-earth-orbit). Giá trị trung bình là $h = \qty{4.4551e15}{m^2/s}$.

*Mômen động lượng.* Khối lượng của Trái Đất và Mặt Trăng gộp lại là $m = \qty{6.0456e24}{kg}$, nên $L = mh = \qty{2.693e40}{kg.m^2/s}$.

*Kiểm tra.* Ở điểm gần nhất, ngày 3 tháng 1, $r = \qty{1.471009e8}{km}$ và $v = \qty{30.2864}{km/s}$, vuông góc với nhau: $rv = \qty{4.45516e9}{km^2/s}$. Ở điểm xa nhất, ngày 5 tháng 7, $r = \qty{1.520893e8}{km}$ và $v = \qty{29.2930}{km/s}$: $rv = \qty{4.45515e9}{km^2/s}$. Tích $rv$ như nhau ở cả hai điểm, đúng như phải có khi $\mathbf{h}$ không đổi. Đơn vị của $h$ là $(\mathrm{m})(\mathrm{m/s}) = \mathrm{m^2/s}$.
:::

::: figure fig:vec-earth-orbit {fig=f3-01-earth-orbit width=1}
Quỹ đạo của Trái Đất năm 2025 từ `horizons-earth`. (a) Quỹ đạo trong mặt phẳng hoàng đạo, với $\mathbf{r}$ và $\mathbf{v}$ vào bốn ngày. Vectơ $\mathbf{h} = \mathbf{r} \times \mathbf{v}$ chỉ ra khỏi trang giấy vào mỗi ngày. (b) Khoảng cách $r$, tốc độ $v$ và độ dài $h$ trong suốt năm, mỗi đại lượng chia cho giá trị trung bình. $r$ và $v$ thay đổi 3,4 phần trăm, còn $h$ luôn nằm trên đường thẳng ở giá trị 1.
:::

::: check chk:vec-three-dimensions
1. Tìm các côsin chỉ phương của $\mathbf{a} = (2,\ -1,\ 2)$, và kiểm tra rằng tổng bình phương của chúng bằng 1.
2. Các vectơ $(1,\ 2,\ 3)$, $(4,\ 5,\ 6)$ và $(7,\ 8,\ 9)$ có nằm trong một mặt phẳng không? Hãy dùng tích hỗn tạp.
3. Tìm tốc độ của một điểm trên mặt đất ở vĩ độ $60^\circ$ Bắc, và hướng vận tốc của nó.
:::
