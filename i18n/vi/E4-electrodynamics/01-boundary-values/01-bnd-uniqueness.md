---
title: Hai định lí duy nhất
source: content/E4-electrodynamics/01-boundary-values/01-bnd-uniqueness.md
source_hash: "bcd2e8b4"
translator: agent
reviewed_by: ""
---

Với khay nước ở @fig:bnd-opening, ta biết ba điều. Các lá nhôm có thế đã biết, không có dòng điện nào thoát qua thành khay, và lon nhận vào bao nhiêu dòng thì nhả ra bấy nhiêu. Ta không biết điện trường ở điểm nào cả. Mục này chỉ ra rằng ba điều đó xác định điện trường, nên bất kì thế nào thoả mãn chúng, dù tìm ra bằng cách nào, cũng là thế đúng. E1 đã chứng minh một phần điều này từ giá trị trung bình của hàm điều hoà (@sec:pot-laplace), và F4 đã chứng minh nó cho nhiệt độ bằng lập luận năng lượng (@sec:pde-conditions). Tĩnh điện học cần thêm một loại biên nữa, đó là vật dẫn biết điện tích nhưng chưa biết thế, và cần cả những miền có thể trải ra tới vô cùng.

## Bài toán và biên của nó

Xét miền $\mathcal{V}$ giới hạn bởi một mặt kín $S$, mặt này có thể gồm nhiều mảnh: mặt trong của các thành hộp, mặt các vật dẫn bên trong hộp, một mặt cầu lớn ở rất xa. Mật độ $\rho$ của điện tích tự do trong $\mathcal{V}$ đã cho. Khi đó thế tuân theo phương trình Poisson, @eq:pot-poisson, tại mọi điểm của $\mathcal{V}$. Trên mỗi mảnh của $S$ ta được cho biết một trong ba điều.

1. Thế $V$ trên mảnh đó, như trên một vật dẫn nối với pin hoặc nối đất.
2. Đạo hàm theo pháp tuyến $\partial V/\partial n$ trên mảnh đó, tức là điện trường pháp tuyến $-E_n$. Trên mặt một vật dẫn, điều này tương đương với việc cho mật độ điện tích mặt, vì $\sigma = \varepsilon_0 E_n$ theo @eq:gau-conductor-surface.
3. Một vật dẫn chưa biết thế, mang tổng điện tích $Q$ đã biết. Mặt của nó là một mặt đẳng thế, nhưng không ai cho ta biết là mặt nào.

F4 gọi loại thứ nhất là điều kiện Dirichlet và loại thứ hai là điều kiện Neumann. Loại thứ ba là loại mới. Đó là trường hợp thường gặp với một vật cô lập: ta biết đã đặt lên nó bao nhiêu điện tích, còn thế của nó thì phải giải bài toán mới biết.

Khay nước cũng là bài toán ấy, chỉ khác là có dòng điện thay cho điện tích. Ở trạng thái dừng, mật độ dòng $\mathbf{J} = \sigma_\mathrm{w}\mathbf{E}$ có divergence bằng không, và khi độ dẫn điện $\sigma_\mathrm{w}$ như nhau ở mọi nơi thì $\nabla\cdot\mathbf{E} = 0$, nên $V$ tuân theo phương trình Laplace, @eq:pot-laplace. Các lá nhôm cho điều kiện 1. Thành khay, đáy khay và mặt nước không để dòng điện đi qua, nên ở đó $\partial V/\partial n = 0$, điều kiện 2. Lon quấn băng dính cũng cho điều kiện 2. Lon để trần là một mặt đẳng thế với dòng điện tổng đi vào bằng không, tức là điều kiện 3, với dòng điện qua mặt lon thay cho điện tích.

## Chứng minh bằng năng lượng

Giả sử hai thế $V_1$ và $V_2$ cùng tuân theo phương trình Poisson với cùng một $\rho$ và cùng thoả mãn các điều kiện trên $S$. Hiệu của chúng $W = V_1 - V_2$ tuân theo phương trình Laplace, vì các điện tích triệt tiêu nhau. Đồng nhất thức $\nabla\cdot(W\nabla W) = \lvert\nabla W\rvert^2 + W\nabla^2W$ và định lí divergence, @thm:gau-div-theorem, cho hệ thức mà F4 đã dùng cho nhiệt:

::: derivation der:bnd-uniqueness (Năng lượng của hiệu) {lean="none: the Dirichlet energy argument needs the Laplacian and the divergence theorem in Mathlib, which the pin does not have; it is asked for"}
Với $\nabla^2 W = 0$ trong $\mathcal{V}$ và $\mathbf{n}$ là pháp tuyến hướng ra ngoài $\mathcal{V}$,
$$ \int_{\mathcal{V}} \lvert\nabla W\rvert^2\,\mathrm{d}V = \oint_S W\,\frac{\partial W}{\partial n}\,\mathrm{d}A . $$ {#eq:bnd-energy-identity}
Vế trái bằng $2/\varepsilon_0$ nhân với năng lượng của trường $-\nabla W$. Trên mảnh loại 1, $W = 0$. Trên mảnh loại 2, $\partial W/\partial n = 0$. Trên vật dẫn loại 3, $W$ có cùng một giá trị $W_k$ trên toàn mặt, nên tích phân trên mặt đó bằng $W_k\oint\partial W/\partial n\,\mathrm{d}A$. Tích phân này bằng trừ thông lượng của trường $-\nabla W$ đi ra khỏi $\mathcal{V}$, tức là thông lượng đi vào vật dẫn. Theo định luật Gauss, nó được xác định bởi điện tích của vật dẫn trong bài toán cho $W$, và điện tích đó bằng $Q - Q = 0$. Vậy mỗi mảnh cho kết quả không, và $\lvert\nabla W\rvert^2$, vốn không thể âm, bằng không ở mọi nơi trong $\mathcal{V}$.
:::

Vậy $\nabla W = 0$: hai trường như nhau, còn hai thế khác nhau nhiều nhất một hằng số. Nếu $V$ được cho trên một mảnh nào đó của $S$ thì hằng số bằng không ở đó, nên bằng không ở mọi nơi. Một miền trải ra tới vô cùng cần thêm một bước. Cho $S$ chứa một mặt cầu bán kính $R$, và cho $V \to 0$ ở xa. Khi đó $W$ giảm ít nhất như $1/R$ và $\partial W/\partial n$ giảm ít nhất như $1/R^2$, còn diện tích tăng như $R^2$. Tích phân trên mặt cầu giảm ít nhất như $1/R$ và tiến tới không khi $R \to \infty$. Ta đã chứng minh được hai kết quả, mỗi kết quả được gọi là một **định lí duy nhất** của tĩnh điện học.

::: theorem thm:bnd-first (Định lí duy nhất thứ nhất) {lean="none: the Dirichlet energy argument needs the Laplacian and the divergence theorem in Mathlib, which the pin does not have; it is asked for"}
Trong một miền có mật độ điện tích đã cho, thế được xác định bởi các giá trị của nó trên biên. Nếu trên một phần của biên người ta cho đạo hàm theo pháp tuyến thay cho giá trị, thì điện trường vẫn được xác định, còn thế được xác định sai khác một hằng số, hằng số này bằng không nếu giá trị của thế được cho ở bất kì chỗ nào.
:::

::: theorem thm:bnd-second (Định lí duy nhất thứ hai) {lean="none: the Dirichlet energy argument needs the Laplacian and the divergence theorem in Mathlib, which the pin does not have; it is asked for"}
Trong một miền giới hạn bởi các vật dẫn và bởi một mặt ở rất xa nơi $V \to 0$, với mật độ điện tích giữa các vật dẫn đã cho, điện trường được xác định bởi tổng điện tích của mỗi vật dẫn.
:::

Các định lí không cho ta biết cách tìm thế. Chúng cho biết mọi phương pháp đều được phép. Một phép đoán khớp, một bộ điện tích đặt ngoài miền, một tổng các nghiệm tách biến hay một lưới trên máy tính: nếu kết quả tuân theo phương trình và các điều kiện, thì nó là đáp số, và không có đáp số nào khác. Phần còn lại của chương dựa vào sự cho phép đó.

::: example ex:bnd-cube (Hình lập phương có một mặt nóng)
Một hình lập phương rỗng bằng kim loại gồm sáu tấm, cách điện với nhau dọc theo các cạnh. Một tấm được giữ ở thế $V_0$, năm tấm còn lại nối đất. Tìm thế tại tâm hình lập phương.

*Ước lượng.* Tấm nóng là một trong sáu tấm, và tâm cách đều mọi tấm, nên một phần sáu của $V_0$ là phép đoán tự nhiên.

*Lời giải.* Gọi $V_k$ là thế khi tấm $k$ ở $V_0$ và các tấm khác nối đất. Cộng sáu bài toán lại. Tổng $V_1 + \cdots + V_6$ tuân theo phương trình Laplace và bằng $V_0$ trên mọi tấm. Hằng số $V_0$ cũng vậy, nên theo @thm:bnd-first tổng bằng $V_0$ ở mọi nơi bên trong. Một phép quay hình lập phương đưa tấm bất kì tới tấm bất kì khác mà vẫn giữ nguyên tâm, nên sáu bài toán cho tâm cùng một thế. Mỗi bài toán cho $V_0/6$.

*Kiểm tra.* @sec:bnd-slots tìm $V_1$ tại mọi điểm dưới dạng chuỗi. Tại tâm, số hạng đầu bằng $0{,}1738\,V_0$, và tổng của chuỗi bằng $0{,}16667\,V_0$.
:::

Phép đoán ở đây đúng, nhưng chỉ vì có tính duy nhất đứng sau. Cũng lập luận ấy cho một kết quả sắc hơn về giá trị trung bình. Trên một mặt cầu vẽ trong không gian trống, trung bình của thế bằng giá trị của nó tại tâm (@sec:pot-laplace). Hình lập phương là cùng quy tắc ấy với hình lập phương thay cho mặt cầu, nhưng chỉ đúng tại tâm, nhờ tính đối xứng.

## Màn chắn và thùng đá

E1 đã dùng đường sức để chỉ ra rằng một hốc rỗng trong vật dẫn không có điện trường bên trong (@fig:gau-empty-cavity). Tính duy nhất cho cùng kết quả ấy chỉ trong một dòng, với hốc có hình dạng bất kì. Bên trong hốc, thế $V$ bằng thế của vật dẫn tuân theo phương trình Laplace và thoả mãn điều kiện 1 trên thành hốc. Theo @thm:bnd-first nó chính là thế, nên điện trường trong hốc đúng bằng không. Không chỗ nào trong lập luận phụ thuộc vào độ dày của thành. Một lá kim loại dày \qty{10}{\micro m} chặn trường tĩnh tốt như một tấm dày \qty{1}{cm}. Trường biến thiên theo thời gian thì đi vào được thành mỏng, và Chương 6 tìm xem nó vào sâu bao nhiêu.

E1 cũng phát biểu rằng một điện tích $q$ trong hốc làm điện tích ở mặt ngoài phân bố như thể không có hốc (@fig:gau-cavity). Giờ ta có thể chứng minh điều đó. Lấy miền là không gian bên ngoài vật dẫn. Miền này giới hạn bởi mặt ngoài, mang tổng điện tích $Q + q$ của vật dẫn và của điện tích trong hốc, và bởi một mặt cầu ở rất xa. Theo @thm:bnd-second, điện trường bên ngoài được xác định bởi $Q + q$ và bởi hình dạng mặt ngoài. Vị trí của $q$ trong hốc không có mặt trong kết quả. Vì thế thùng đá của Faraday cho cùng một số đo dù quả cầu treo ở đâu (@fig:gau-ice-pail). Thùng không kín, và miệng thùng làm lập luận sai lệch ở gần vành, nên E1 thu được 84 phần trăm ở đó và toàn bộ điện tích khi thả sâu hơn.

## Định lí Earnshaw

Một điện tích $q$ nằm ở một điểm không có điện tích nào khác, trong trường của các điện tích cố định và các vật dẫn. Năng lượng của nó là $U = qV$. Để cân bằng bền, lực phải bằng không và $U$ phải có cực tiểu, nên cả ba đạo hàm bậc hai $\partial^2U/\partial x^2$, $\partial^2U/\partial y^2$ và $\partial^2U/\partial z^2$ phải dương. Tổng của chúng bằng $q\nabla^2V = 0$, theo phương trình Laplace. Ba số có tổng bằng không thì không thể cùng dương. Vậy có ít nhất một hướng dẫn ra xa, và một cú đẩy nhỏ theo hướng đó sẽ lớn dần. Điều ấy cũng đúng cho một số bất kì điện tích được giữ bởi chính lực điện giữa chúng, vì mỗi điện tích nằm trong trường của các điện tích kia. Đó là **định lí Earnshaw**: không hệ điện tích nào nằm yên ở cân bằng bền khi chỉ chịu lực tĩnh điện. Samuel Earnshaw chứng minh định lí năm 1842 cho mọi lực giảm theo nghịch đảo bình phương khoảng cách [@earnshaw1842].

Trọng lực không giúp được gì: trọng lượng đều thêm vào $U$ một số hạng bậc nhất theo $z$, mà số hạng đó không có độ cong. Lối thoát là các trường biến thiên theo thời gian, từ trường, và phép điều khiển phản hồi đo vị trí rồi chỉnh lại trường. Bản thân vật chất bền vì một lí do nằm ngoài vật lí cổ điển, như các tập về lượng tử cho thấy.

Trường đơn giản nhất có điểm cân bằng là một yên ngựa. Bốn thanh dài song song với trục $z$, cách trục một khoảng $r_0$, cặp thanh trên trục $x$ mang thế $+V_0/2$ và cặp trên trục $y$ mang $-V_0/2$. Gần trục, thế bằng
$$ V = \frac{V_0}{2r_0^2}\left(x^2 - y^2\right) , $$ {#eq:bnd-saddle}
thế này tuân theo phương trình Laplace và nhận đúng giá trị của các thanh tại $x = \pm r_0$ và $y = \pm r_0$. Nếu các thanh có dạng các hypebol $x^2 - y^2 = \pm r_0^2$ thì @eq:bnd-saddle đúng ở mọi nơi giữa chúng, theo @thm:bnd-first. Một ion dương trên trục bị đẩy trở lại trục theo phương $x$ và bị đẩy ra xa trục theo phương $y$ (@fig:bnd-paul (a)).

::: figure fig:bnd-paul {fig=e4-01-paul width=1}
Yên ngựa của bốn thanh và bẫy Paul. (a) Các đường đẳng thế của @eq:bnd-saddle giữa bốn thanh ở thế $\pm V_0/2$, nhìn dọc theo trục, cùng lực lên một ion dương tại bốn điểm: hướng vào trục theo phương $x$, hướng ra xa trục theo phương $y$. (b) Vị trí $x$ của một ion theo thời gian tính bằng chu kì $2\pi/\Omega$ của điện áp, với $q_\mathrm{M} = 0{,}367$, từ phương trình chuyển động (màu mực) và từ giả thế của @eq:bnd-pseudo (nét đứt). Rung động nhanh chồng lên một dao động chậm với tần số $\Omega/7{,}7$.
:::

## Bẫy Paul

Giờ cho điện áp trên các thanh dao động, $V_0\cos\Omega t$. Yên ngựa lật ngược hai lần trong mỗi chu kì: nửa thời gian phương $x$ là phương bền, nửa thời gian còn lại là phương $y$. Vào thập niên 1950, Wolfgang Paul phát hiện rằng một ion có thể ở lại gần trục của một trường như vậy [@paul1990]. Điện trường tại $\mathbf{r}$ có biên độ $\mathbf{E}_0(\mathbf{r})$, ở đây $E_0 = V_0 r/r_0^2$, và nó đẩy một ion khối lượng $m$, điện tích $e$ vào một rung động nhanh $\boldsymbol{\xi} = -e\mathbf{E}_0\cos\Omega t/(m\Omega^2)$, ngược pha với lực. Trong nửa chu kì rung động đưa ion ra xa, điện trường ở đó mạnh hơn và hướng vào trong. Lấy trung bình qua một chu kì, lực đẩy về mạnh hơn sẽ thắng. Chuyển động chậm $\mathbf{R}$ của tâm rung động chịu lực trung bình ứng với thế năng
$$ U_\mathrm{eff} = \frac{e^2E_0^2}{4m\Omega^2} , $$ {#eq:bnd-pseudo}
gọi là giả thế. Ion bị đẩy về nơi điện trường dao động yếu nhất. Trong bẫy bốn thanh, nơi đó là trục, với $U_\mathrm{eff} = e^2V_0^2(x^2 + y^2)/(4m\Omega^2r_0^4) = \tfrac{1}{2}m\omega^2(x^2 + y^2)$, nên ion dao động quanh trục với tần số góc thế kỉ, tức tần số góc của chuyển động chậm,
$$ \omega = \frac{eV_0}{\sqrt{2}\,m\Omega r_0^2} = \frac{q_\mathrm{M}\,\Omega}{2\sqrt{2}} , \qquad q_\mathrm{M} = \frac{2eV_0}{m r_0^2\Omega^2} . $$ {#eq:bnd-secular}
Số $q_\mathrm{M}$ là tham số của phương trình Mathieu, phương trình mà chuyển động tuân theo một cách chính xác. Phép lấy trung bình đúng khi rung động nhỏ so với dao động chậm, điều này đòi $q_\mathrm{M}$ dưới khoảng 0,4. Khi $q_\mathrm{M}$ vượt quá 0,908 thì không ion nào ở lại được. Dọc theo trục, hai điện cực ở hai đầu với một điện áp tĩnh nhỏ khép bẫy lại. Định lí Earnshaw cho phép điều đó: trường tĩnh giữ ion theo phương $z$ và đẩy nó ra ngoài một chút, còn giả thế mạnh hơn nhiều.

::: example ex:bnd-paul (Một ion canxi trong bẫy)
Một bẫy bốn thanh với $r_0 = \qty{1.00}{mm}$ mang điện áp $V_0 = \qty{300}{V}$ ở tần số $\Omega/2\pi = \qty{10.0}{MHz}$. Bẫy giữ một ion $^{40}\mathrm{Ca}^+$ có khối lượng $m = \qty{6.64e-26}{kg}$. Tìm $q_\mathrm{M}$, tần số thế kỉ và độ sâu của bẫy tại các thanh.

*Ước lượng.* Các bẫy loại này giữ ion với tần số thế kỉ cỡ \qty{1}{MHz}, một phần mười tần số kích thích, và độ sâu từ vài electronvôn trở lên.

*Lời giải.* Theo @eq:bnd-secular,
$$ q_\mathrm{M} = \frac{2 \times \qty{1.602e-19}{C} \times \qty{300}{V}}{\qty{6.64e-26}{kg} \times (\qty{1.00e-3}{m})^2 \times (2\pi \times \qty{1.00e7}{s^{-1}})^2} = 0.367 , $$
và $\omega/2\pi = 0{,}367 \times \qty{10.0}{MHz}/(2\sqrt{2}) = \qty{1.30}{MHz}$. Tại các thanh, $r = r_0$, @eq:bnd-pseudo cho $U_\mathrm{eff} = e^2V_0^2/(4m\Omega^2r_0^2) = q_\mathrm{M}\,eV_0/8 = \qty{13.8}{eV}$.

*Kiểm tra.* Rung động bằng $q_\mathrm{M}/2 = 0{,}18$ lần khoảng cách tới trục, đủ nhỏ để lấy trung bình, và @fig:bnd-paul (b) khớp với chuyển động chính xác. Một ion ở nhiệt độ phòng có năng lượng nhiệt gần \qty{0.025}{eV}, chỉ bằng khoảng một phần năm trăm độ sâu, nên trong chân không tốt nó ở lại được nhiều ngày. Các bẫy thật làm lạnh ion bằng laser cho tới khi ion nằm cách trục không quá một micrômét.
:::

Bẫy Penning giữ điện tích bằng một yên ngựa tĩnh cùng một từ trường đều mạnh dọc theo trục. Lực từ uốn chuyển động trôi ra ngoài thành một vòng tròn, nên một lần nữa đây không chỉ là tĩnh điện. Bẫy của cả hai loại đều giữ được từng ion riêng lẻ và từng electron riêng lẻ, và các phép đo chính xác nhất mômen từ của electron đã được thực hiện trong bẫy Penning.

::: check chk:bnd-uniqueness
1. Một quả cầu kim loại mang điện tích $Q$ và không có gì khác ở gần. Không cần tính toán, vì sao điện tích của nó phải phân bố đều?
2. Thành khay nước được sơn một lớp sơn dẫn điện, các phần sơn nối với nhau nhưng không nối với gì khác. Bây giờ thành khay cho điều kiện nào, và đáp số có còn duy nhất không?
3. Tìm thế tại tâm của một hộp kín có dạng tứ diện đều, với một mặt ở thế $V_0$ và ba mặt nối đất.
4. Trong @ex:bnd-paul, tần số kích thích được tăng lên \qty{20}{MHz} với cùng $V_0$. Khi đó $q_\mathrm{M}$ và tần số thế kỉ thay đổi thế nào?
:::
