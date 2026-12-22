---
title: Định luật Biot-Savart
source: content/E1-electricity-and-magnetism/08-sources-of-field/01-bsv-biot-savart.md
source_hash: "1e83d6f4"
translator: agent:e1ch08
reviewed_by: ""
---

Xoay kim la bàn lệch đi một chút rồi thả ra. Kim dao động qua lại trước khi đứng yên, và nơi nào từ trường mạnh hơn thì kim dao động nhanh hơn. Vậy bạn có thể đo từ trường bằng một cái kim và một chiếc đồng hồ. Tháng Tư năm 1820, [Hans Christian Oersted]{.idx key="Oersted, Hans Christian"} đã thấy dòng điện làm quay kim [la bàn]{.idx sub="bị dòng điện làm quay"}. Tháng Mười, [Jean-Baptiste Biot]{.idx key="Biot, Jean-Baptiste"} và [Félix Savart]{.idx key="Savart, Félix"} treo một nam châm nhỏ gần một dây dẫn dài thẳng đứng và đo thời gian dao động của nó ở nhiều khoảng cách. Họ thấy rằng từ trường của một dây dài giảm theo $1/r$, trong đó $r$ là khoảng cách đến dây [@biot1820]. Sau đó [Laplace]{.idx key="Laplace, Pierre-Simon"} hỏi: mỗi đoạn dây nhỏ phải tuân theo định luật nào để khi cộng các đoạn lại ta được $1/r$? Mục này phát biểu định luật đó, **định luật Biot-Savart**, rồi cộng các đoạn cho một dây thẳng và cho một vòng dây.

## Định luật

Muốn cộng từ trường của cả dây, trước hết ta cần từ trường của một đoạn nhỏ. Dòng điện $I$ trong một dây mảnh chạy dọc theo dây. Hãy cắt dây thành những đoạn ngắn. Mỗi đoạn có độ dài $\mathrm{d}\ell$ ứng với vectơ $\mathrm{d}\boldsymbol{\ell}$, hướng dọc theo dây theo chiều của dòng điện. Tích $I\,\mathrm{d}\boldsymbol{\ell}$ là **phần tử dòng điện**. Nó đóng vai trò như điện tích nhỏ $\mathrm{d}q$ trong định luật Coulomb.

::: law law:bsv-biot-savart (Định luật Biot-Savart) {evidence=xp:bsv-oscillations lean="none: an empirical law; the evidence is the field of wires and coils, measured since 1820"}
Một phần tử dòng điện $I\,\mathrm{d}\boldsymbol{\ell}$ tại điểm $\mathbf{r}'$ tạo ra tại điểm $\mathbf{r}$ từ trường
$$ \mathrm{d}\mathbf{B} = \frac{\mu_0}{4\pi}\,\frac{I\,\mathrm{d}\boldsymbol{\ell} \times \hat{\mathbf{r}}}{r^2} , $$ {#eq:bsv-element}
trong đó $r$ là khoảng cách từ phần tử đến điểm đó và $\hat{\mathbf{r}}$ là vectơ đơn vị hướng từ phần tử đến điểm đó. Từ trường của cả một mạch điện là tổng từ trường của các phần tử của nó:
$$ \mathbf{B} = \frac{\mu_0}{4\pi}\oint \frac{I\,\mathrm{d}\boldsymbol{\ell} \times \hat{\mathbf{r}}}{r^2} . $$ {#eq:bsv-law}
Hằng số $\mu_0$ là **hằng số từ**, $\mu_0 = \const{mu_0}$ [@mohr2025].
:::

::: figure fig:bsv-element {fig=e1-08-element width=0.9 interactive=biotsavart}
(a) Một phần tử dòng điện $I\,\mathrm{d}\boldsymbol{\ell}$ trên một dây, vectơ $\mathbf{r}$ từ phần tử đến điểm P, và từ trường $\mathrm{d}\mathbf{B}$ tại P. Từ trường vuông góc với cả $\mathrm{d}\boldsymbol{\ell}$ và $\mathbf{r}$, ở đây hướng vào trang giấy. (b) Độ lớn của $\mathrm{d}B$ tại khoảng cách $r$, theo góc $\theta$ giữa $\mathrm{d}\boldsymbol{\ell}$ và $\mathbf{r}$. Nó lớn nhất theo phương vuông góc với dây và bằng không dọc theo dây. Trên trang web, bạn di chuyển một điểm và xem từ trường của các phần tử của một dây cộng lại.
:::

@fig:bsv-element cho thấy vị trí và hướng của các vectơ. Hãy so sánh định luật này với điện trường của một điện tích nhỏ, $\mathrm{d}\mathbf{E} = k\,\mathrm{d}q\,\hat{\mathbf{r}}/r^2$. Cả hai đều giảm theo $1/r^2$, và cả hai đều cộng theo nguyên lí chồng chất. Nhưng có ba điểm khác nhau.

- Nguồn là một vectơ, $I\,\mathrm{d}\boldsymbol{\ell}$, chứ không phải một con số. Từ trường phụ thuộc vào hướng của phần tử.
- Từ trường $\mathrm{d}\mathbf{B}$ vuông góc với phần tử và với $\hat{\mathbf{r}}$, theo tích có hướng. Nó không hướng về phía phần tử hay ra xa phần tử. Nó đi vòng quanh phần tử.
- Độ lớn của nó, $\mathrm{d}B = (\mu_0/4\pi)\,I\,\mathrm{d}\ell\,\sin\theta/r^2$, bằng không trên đường thẳng chứa phần tử và lớn nhất theo phương vuông góc với nó.

Một phần tử dòng điện không thể tồn tại riêng lẻ. Điện tích chạy vào một đoạn dây ngắn phải chạy ra lại, nếu không điện tích sẽ dồn lại ở hai đầu đoạn dây. Vì vậy định luật chỉ được kiểm tra qua tổng của nó trên các mạch kín, @eq:bsv-law. Có nhiều định luật cho phần tử dòng điện dẫn đến cùng một tổng. Dạng Biot-Savart là dạng đơn giản nhất, và là dạng phù hợp với định luật Ampère của @sec:bsv-ampere.

Giá trị của $\mu_0$ rất gần $4\pi \times 10^{-7}\ \mathrm{N/A^2}$, và trước năm 2019 nó đúng bằng con số đó, theo định nghĩa của ampe. @sec:bsv-parallel-wires kể câu chuyện này. Khi tính toán, bạn có thể dùng
$$ \frac{\mu_0}{4\pi} = \qty{1.0e-7}{N/A^2} , $$
giá trị này chỉ sai khoảng một phần $10^9$. Đơn vị $\mathrm{N/A^2}$ giống đơn vị $\mathrm{T\,m/A}$, vì tesla là $\mathrm{N/(A\,m)}$ (Chương 7).

## Một dây thẳng

::: derivation der:bsv-finite-wire (Từ trường của một đoạn dây thẳng)
Một dây thẳng nằm trên trục $y$ từ $y = y_1$ đến $y = y_2$, với dòng điện $I$ theo chiều $+y$. Hãy tìm từ trường tại điểm P cách dây một khoảng $x$, tại chân $y = 0$, như trong @fig:bsv-finite-wire. Một phần tử tại $y$ có $\mathrm{d}\boldsymbol{\ell} = \mathrm{d}y\,\hat{\mathbf{y}}$, và khoảng cách từ nó đến P là $r = \sqrt{x^2 + y^2}$. Sin của góc giữa $\mathrm{d}\boldsymbol{\ell}$ và $\mathbf{r}$ là $x/r$. Mọi phần tử đều cho một từ trường cùng hướng, vuông góc với mặt phẳng chứa dây và P, nên ta cộng các độ lớn:
$$ B = \frac{\mu_0 I}{4\pi}\int_{y_1}^{y_2} \frac{x\,\mathrm{d}y}{(x^2 + y^2)^{3/2}} . $$
Đặt $y = x\tan\beta$, khi đó $\mathrm{d}y = x\,\mathrm{d}\beta/\cos^2\beta$ và $x^2 + y^2 = x^2/\cos^2\beta$. Biểu thức dưới dấu tích phân trở thành $\cos\beta\,\mathrm{d}\beta/x$, và
$$ B = \frac{\mu_0 I}{4\pi x}\left(\sin\beta_2 - \sin\beta_1\right) , $$ {#eq:bsv-finite-wire}
trong đó $\beta_1$ và $\beta_2$ là các góc mà từ P nhìn thấy hai đầu dây, đo từ đường vuông góc với dây, với $\sin\beta = y/\sqrt{x^2 + y^2}$.
:::

::: figure fig:bsv-finite-wire {fig=e1-08-finite-wire width=0.9}
Một dây thẳng từ $y_1$ đến $y_2$ và một điểm P ở khoảng cách $x$. Các góc $\beta_1$ và $\beta_2$ được đo từ đường vuông góc PO. Một phần tử $\mathrm{d}y$ ở góc $\beta$ có khoảng cách $r = x/\cos\beta$. Ở đây $\beta_1$ âm, vì đầu dưới nằm dưới O.
:::

Với một dây dài, $\beta_1 \to -90^\circ$ và $\beta_2 \to +90^\circ$, nên biểu thức trong ngoặc của @eq:bsv-finite-wire tiến đến 2. Điều này cho từ trường của một [dây thẳng dài]{.idx key="dây thẳng!từ trường của dây dài"}.

::: derivation der:bsv-long-wire (Từ trường của một dây thẳng dài)
Tại khoảng cách $r$ đến một dây thẳng dài có dòng điện $I$,
$$ B = \frac{\mu_0 I}{2\pi r} . $$ {#eq:bsv-wire}
Các đường sức từ là những đường tròn quanh dây, nằm trong các mặt phẳng vuông góc với dây. Chiều của từ trường theo [quy tắc bàn tay phải]{.idx sub="cho dòng điện"}: hướng ngón cái của bàn tay phải theo dòng điện, các ngón tay khum lại theo chiều của $\mathbf{B}$.
:::

::: experiment xp:bsv-oscillations (Dao động của một nam châm gần một dây dẫn)
Biot và Savart treo một kim nhiễm từ ngắn trên một sợi chỉ, để nó có thể quay trong một mặt phẳng nằm ngang, gần một dây dẫn dài thẳng đứng. Một nam châm bị quay lệch một chút khỏi hướng của từ trường sẽ dao động qua lại, và bình phương tần số dao động của nó tỉ lệ với từ trường tại đó. Trước hết họ đếm số dao động trong một khoảng thời gian cố định khi không có dòng điện, và biết được từ trường của riêng Trái Đất. Sau đó họ đếm khi có dòng điện, ở vài khoảng cách đến dây. Họ trừ đi phần của Trái Đất, và thấy rằng bình phương tần số giảm theo $1/r$ [@biot1820]. Sau đó Biot uốn dây thành hình chữ V và tìm ra từ trường phụ thuộc vào góc của dây như thế nào. Laplace chỉ ra rằng cả hai kết quả đều suy ra từ một định luật cho một phần tử, @eq:bsv-element.
:::

Đây là quy luật $1/r$ mà Biot và Savart đã đo. @fig:bsv-wire-circles cho thấy các đường tròn và quy tắc đó. Điện trường của một đường điện tích dài cũng giảm theo $1/r$ (Chương 3), vì cùng một lí do: các phần tử của một đường dài cộng lại thành $1/r$ khi mỗi phần tử cho $1/r^2$. Nhưng điện trường hướng ra xa đường thẳng, còn từ trường đi vòng quanh nó.

::: figure fig:bsv-wire-circles {fig=e1-08-wire-circles width=1}
(a) Một dây dài có dòng điện $I$ đi ra khỏi trang giấy. Các đường sức từ là những đường tròn. Khoảng cách giữa chúng tăng theo $r$, để từ trường giảm theo $1/r$: các đường tròn được vẽ tại các bán kính ứng với những bước bằng nhau của $\ln r$, với các mũi tên có độ dài $\propto B$. (b) Quy tắc bàn tay phải: ngón cái theo $I$, các ngón tay theo $\mathbf{B}$.
:::

Một dây thật không dài vô hạn. @fig:bsv-wire-loglog cho thấy từ trường tại điểm giữa của một dây dài $L$, từ @eq:bsv-finite-wire với $\sin\beta_2 = -\sin\beta_1 = (L/2)/\sqrt{r^2 + L^2/4}$. Gần dây, khi $r \ll L$, dây trông như dài vô hạn và $B \propto 1/r$. Xa dây, khi $r \gg L$, dây trông như một phần tử dài $L$, và $B \approx \mu_0 I L/(4\pi r^2)$. Ở giữa hai vùng đó, hệ số góc trên đồ thị log-log đổi từ $-1$ sang $-2$. Một quy tắc dễ nhớ: cho đến $r = L/4$, từ trường của một dây dài $L$ sai khác với @eq:bsv-wire không quá khoảng 10 phần trăm.

::: figure fig:bsv-wire-loglog {fig=e1-08-wire-loglog width=0.9}
Từ trường tại điểm giữa của một dây thẳng dài $L$, theo đơn vị $\mu_0 I/(2\pi L)$, theo $r/L$ trên hệ trục log-log. Các đường mảnh là từ trường của dây dài $\mu_0 I/(2\pi r)$, hệ số góc $-1$, và từ trường của một phần tử, $\mu_0 I L/(4\pi r^2)$, hệ số góc $-2$. Đường cong rời đường thứ nhất ở khoảng $r = L/4$.
:::

::: example ex:bsv-wire-compass (Một dây dẫn phía trên la bàn)
Một dây thẳng dài chạy theo hướng bắc nam, cao \qty{5.0}{cm} phía trên một chiếc la bàn, và mang dòng điện \qty{10}{A} về phía bắc. Thành phần nằm ngang của từ trường Trái Đất là \qty{20}{\mu T} về phía bắc, như ở Trung Âu. Kim la bàn chỉ hướng nào?

*Ước lượng.* $\mu_0/(2\pi)$ bằng $2 \times 10^{-7}$ theo đơn vị SI. Với $I/r = 200$, từ trường của dây vào khoảng $4 \times 10^{-5}\ \mathrm{T}$, gấp đôi từ trường của Trái Đất, nên kim quay hơn $45^\circ$.

*Lời giải.* Phía dưới dây, từ trường của dây nằm ngang và vuông góc với dây, nên nó hướng về phía đông hoặc phía tây. Hướng ngón cái phải về phía bắc theo dòng điện. Bên dưới dây, các ngón tay chỉ về phía tây. Độ lớn là
$$ B_w = \frac{\mu_0 I}{2\pi r} = \frac{\const{mu_0} \times \qty{10}{A}}{2\pi \times \qty{0.050}{m}} = \qty{4.0e-5}{T} . $$
Kim la bàn nằm theo từ trường nằm ngang tổng, $\qty{20}{\mu T}$ về phía bắc cộng $\qty{40}{\mu T}$ về phía tây. Góc của nó tính từ hướng bắc về phía tây là
$$ \theta = \arctan\frac{40}{20} = 63^\circ . $$

*Kiểm tra.* Chiều quay phù hợp với điều Oersted đã thấy: kim quay để nằm ngang qua dây. Khi đảo chiều dòng điện, kim quay $63^\circ$ về phía đông. @fig:bsv-wire-compass cho thấy các vectơ.
:::

::: figure fig:bsv-wire-compass {fig=e1-08-wire-compass width=0.9}
(a) Dây dẫn phía trên la bàn, nhìn từ bên cạnh. (b) Nhìn từ trên xuống: từ trường Trái Đất $\mathbf{B}_E$ hướng về phía bắc, từ trường của dây $\mathbf{B}_w$ hướng về phía tây, và kim nằm theo tổng của chúng, lệch $63^\circ$ về phía tây so với hướng bắc.
:::

## Một vòng dây tròn trên trục của nó

::: derivation der:bsv-loop-axis (Từ trường trên trục của một vòng dây tròn)
Một vòng dây bán kính $R$ nằm trong mặt phẳng $xy$ với tâm tại gốc tọa độ, và mang dòng điện $I$ ngược chiều kim đồng hồ khi nhìn từ phía $+z$. Hãy tìm từ trường tại điểm P trên trục $z$. Mọi phần tử của vòng dây đều cách P cùng một khoảng $r = \sqrt{R^2 + z^2}$, và mọi phần tử đều vuông góc với vectơ $\mathbf{r}$ của nó, nên mỗi phần tử cho
$$ \mathrm{d}B = \frac{\mu_0}{4\pi}\,\frac{I\,\mathrm{d}\ell}{R^2 + z^2} . $$
Từ trường $\mathrm{d}\mathbf{B}$ vuông góc với $\mathbf{r}$ và nằm trong mặt phẳng chứa $\mathbf{r}$ và trục, như @fig:bsv-loop-axis cho thấy. Thành phần vuông góc với trục triệt tiêu với thành phần của phần tử ở phía bên kia vòng dây. Thành phần dọc theo trục là $\mathrm{d}B\,\sin\alpha$, với $\sin\alpha = R/\sqrt{R^2 + z^2}$, và các thành phần này đều hướng theo $+z$. Tổng trên vòng dây cho $\oint \mathrm{d}\ell = 2\pi R$:
$$ B_z = \frac{\mu_0 I}{4\pi}\,\frac{2\pi R}{R^2 + z^2}\,\frac{R}{\sqrt{R^2 + z^2}} = \frac{\mu_0 I R^2}{2\left(R^2 + z^2\right)^{3/2}} . $$ {#eq:bsv-loop-axis}
:::

::: figure fig:bsv-loop-axis {fig=e1-08-loop-axis width=1}
Một vòng dây bán kính $R$ nhìn từ bên cạnh, và một điểm P trên trục của nó. Các phần tử ở đỉnh và ở đáy vòng dây cho các từ trường $\mathrm{d}\mathbf{B}_1$ và $\mathrm{d}\mathbf{B}_2$, mỗi từ trường vuông góc với vectơ $\mathbf{r}$ của chính nó. Các thành phần vuông góc với trục của chúng triệt tiêu nhau, còn các thành phần dọc theo trục cộng lại. Góc $\alpha$ là góc giữa $\mathbf{r}$ và trục.
:::

Tại tâm, $z = 0$, vòng dây cho từ trường lớn nhất của nó,
$$ B_0 = \frac{\mu_0 I}{2R} . $$ {#eq:bsv-loop-centre}
Một cuộn dây gồm $N$ vòng quấn sát nhau cho từ trường gấp $N$ lần từ trường của một vòng. Chiều của từ trường theo một quy tắc bàn tay phải thứ hai: khum các ngón tay theo dòng điện, ngón cái chỉ chiều của $\mathbf{B}$ tại tâm.

::: example ex:bsv-loop-centre (Tâm của một vòng dây)
Một vòng dây bán kính \qty{10}{cm} mang dòng điện \qty{1.0}{A}. Hãy tìm từ trường tại tâm của nó. Dòng điện phải lớn bao nhiêu để có từ trường bằng từ trường Trái Đất, khoảng \qty{50}{\mu T}?

*Lời giải.* Theo @eq:bsv-loop-centre,
$$ B_0 = \frac{\mu_0 I}{2R} = \frac{\const{mu_0} \times \qty{1.0}{A}}{2 \times \qty{0.10}{m}} = \qty{6.3e-6}{T} . $$
Đó là $\qty{6.3}{\mu T}$, khoảng một phần tám từ trường Trái Đất. Từ trường tỉ lệ với dòng điện, nên một từ trường $\qty{50}{\mu T}$ cần khoảng $\qty{8}{A}$ trong một vòng, hoặc $\qty{0.08}{A}$ trong một cuộn dây 100 vòng.

*Kiểm tra.* Một vòng dây bán kính $R$ cho tại tâm của nó từ trường gấp $\pi$ lần từ trường của một dây dài tại khoảng cách $R$, $\mu_0 I/(2\pi R)$. Mọi phần tử của vòng dây đều cách tâm một khoảng $R$ và vuông góc với bán kính, còn phần lớn các phần tử của một dây dài thì ở xa.
:::

@fig:bsv-loop-axis-plot cho thấy @eq:bsv-loop-axis dọc theo trục. Từ trường giảm còn một nửa giá trị tại tâm ở $z = 0{,}77R$, và còn $0{,}35$ giá trị đó ở $z = R$.

::: example ex:bsv-coil-axis (Một cuộn dây 100 vòng)
Một cuộn dây dẹt 100 vòng có bán kính \qty{10}{cm} và mang dòng điện \qty{1.0}{A}. Hãy tìm từ trường tại tâm của nó, và trên trục của nó cách tâm \qty{10}{cm}.

*Lời giải.* Từ trường tại tâm gấp 100 lần từ trường của @ex:bsv-loop-centre: $B_0 = N\mu_0 I/(2R) = \qty{628}{\mu T}$. Tại $z = R$, @eq:bsv-loop-axis cho
$$ B = B_0\,\frac{R^3}{\left(R^2 + R^2\right)^{3/2}} = \frac{B_0}{2^{3/2}} = 0.354\,B_0 = \qty{222}{\mu T} . $$

*Kiểm tra.* Tại $z = R$, khoảng cách đến mỗi phần tử gấp $\sqrt{2}$ lần khoảng cách từ tâm, nên từ trường của nó giảm 2 lần, và chỉ phần $\sin 45^\circ = 1/\sqrt{2}$ của nó nằm dọc theo trục. Hai thừa số đó cho $1/2^{3/2}$.
:::

::: figure fig:bsv-loop-axis-plot {fig=e1-08-loop-axis-plot width=0.9}
Từ trường trên trục của một vòng dây, @eq:bsv-loop-axis, theo đơn vị giá trị tại tâm $B_0 = \mu_0 I/(2R)$, theo $z/R$. Các chấm là tổng trên 48 đoạn thẳng của vòng dây, tính bằng @eq:bsv-finite-wire. Đường mảnh là từ trường ở xa $B_0 R^3/|z|^3$ của @eq:bsv-dipole-axis, sai khác với đường cong chính xác không quá 10 phần trăm khi $|z| > 4R$.
:::

## Từ trường ở xa một vòng dây

Ở xa vòng dây, khi $|z| \gg R$, số hạng $R^2$ trong ngoặc của @eq:bsv-loop-axis nhỏ so với $z^2$, và
$$ B_z \approx \frac{\mu_0 I R^2}{2|z|^3} = \frac{\mu_0}{4\pi}\,\frac{2m}{|z|^3} , $$ {#eq:bsv-dipole-axis}
với $m = I\pi R^2$, là dòng điện nhân với diện tích của vòng dây. Chương 7 gọi $\mathbf{m} = I A\,\hat{\mathbf{n}}$ là mômen từ của vòng dây. Hãy so sánh với điện trường của một lưỡng cực điện trên trục của nó, $E_z \approx 2kp/z^3$ (Chương 2): cùng một dạng, với $\mu_0/4\pi$ thay cho $k$ và $m$ thay cho $p$. Sự tương ứng này cũng đúng ngoài trục. Một phép cộng theo @eq:bsv-law trên vòng dây, tại một điểm ở xa theo góc $\theta$ so với trục, cho
$$ \mathbf{B} = \frac{\mu_0}{4\pi}\,\frac{m}{r^3}\left(2\cos\theta\,\hat{\mathbf{r}} + \sin\theta\,\hat{\boldsymbol{\theta}}\right) , $$ {#eq:bsv-dipole}
là từ trường của một [lưỡng cực]{.idx key="lưỡng cực từ!từ trường của"}. Một vòng dòng điện nhỏ là một lưỡng cực từ, và ở xa chỉ có mômen là quan trọng, còn hình dạng thì không: một vòng dây vuông có cùng $I A$ cho cùng từ trường ở xa. @fig:bsv-loop-dipole so sánh các đường sức gần vòng dây với các đường sức của một lưỡng cực.

::: figure fig:bsv-loop-dipole {fig=e1-08-loop-dipole width=1}
(a) Các đường sức từ của một vòng dây tròn, cắt qua trục của nó, được tính từ định luật Biot-Savart. Gần dây, chúng gần như là những đường tròn quanh dây. (b) Các đường sức của một lưỡng cực từ điểm có cùng mômen, @eq:bsv-dipole. Từ khoảng $2R$ trở ra, khó phân biệt hai hình. Bên trong vòng dây, các đường sức của (a) khép kín qua vòng dây, còn các đường sức của (b) gặp nhau tại một điểm.
:::

Có một chỗ mà lưỡng cực điện và lưỡng cực từ khác nhau. Giữa hai điện tích của một lưỡng cực điện, điện trường hướng từ $+q$ đến $-q$, ngược chiều $\mathbf{p}$. Bên trong một [vòng dòng điện]{.idx sub="từ trường bên trong"}, từ trường hướng theo $\mathbf{m}$. Các đường sức của $\mathbf{B}$ đi qua vòng dây và khép kín ở bên ngoài. @sec:bsv-differential chỉ ra rằng đây là quy luật chung: các đường sức của $\mathbf{B}$ không bao giờ kết thúc.

::: check chk:bsv-biot-savart
1. Một phần tử dòng điện hướng theo $+x$. Từ trường của nó tại một điểm trên trục $+y$ có hướng nào? Tại một điểm trên trục $+x$?
2. Ở khoảng cách bao xa đến một dây dài mang dòng điện \qty{1.0}{A} thì từ trường bằng \qty{1.0}{\mu T}?
3. Một vòng dây bán kính $R$ và một dây dài ở khoảng cách $R$ mang cùng một dòng điện. Cái nào cho từ trường mạnh hơn tại tâm vòng dây, và mạnh hơn bao nhiêu lần?
4. Bạn tăng gấp đôi bán kính của một vòng dây và giữ nguyên dòng điện. Từ trường tại tâm thay đổi bao nhiêu lần? Ở xa trên trục thì sao?
:::
