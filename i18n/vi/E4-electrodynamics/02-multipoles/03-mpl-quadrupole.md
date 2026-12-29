---
title: Tứ cực
source: content/E4-electrodynamics/02-multipoles/03-mpl-quadrupole.md
source_hash: "be7630f7"
translator: agent
reviewed_by: ""
---

Khi điện tích và lưỡng cực đều bằng không, số hạng thứ ba của @eq:mpl-expansion dẫn đầu, và theo @thm:mpl-first-moment nó không còn phụ thuộc vào gốc toạ độ. Mục này tìm các trục của tenxơ $Q_{ij}$, trường của nó, và năng lượng của nó trong một điện trường biến thiên. Sau đó các tứ cực đo được của một phân tử và của hai hạt nhân cho biết điện tích của chúng bị kéo dài theo hướng nào.

## Tenxơ và các trục của nó

Tenxơ $Q_{ij}$ của @eq:mpl-moments là thực và đối xứng. Khi quay các trục, các thành phần của nó thay đổi theo quy tắc của F4, $Q'_{ij} = R_{ik}R_{jl}Q_{kl}$ (@eq:tns-tensor-rule), và vết vẫn bằng không. Giống tenxơ quán tính (@sec:tns-inertia), nó có ba trục chính vuông góc với nhau, và trong hệ trục ấy nó là ma trận chéo:
$$ Q = \begin{pmatrix} Q_1 & 0 & 0 \\ 0 & Q_2 & 0 \\ 0 & 0 & Q_3 \end{pmatrix} , \qquad Q_1 + Q_2 + Q_3 = 0 . $$ {#eq:mpl-principal}
Năm con số của $Q_{ij}$ nay là ba góc xác định vị trí các trục và hai giá trị chính. Một vật có trục đối xứng dọc theo $z$ có $Q_1 = Q_2 = -Q_3/2$, nên chỉ một con số, $Q_{zz}$, là đủ nói hết. Nếu $Q_{zz} > 0$, điện tích bị kéo dài dọc theo trục, hoặc điện tích dương nằm ở hai đầu trục. Nếu $Q_{zz} < 0$, điện tích bị ép dẹt về phía mặt phẳng $z = 0$, hoặc điện tích âm nằm ở hai đầu.

Sự giống nhau với tenxơ quán tính còn sâu hơn chuyện dùng chung một phương pháp. Với một hệ khối lượng, $\sum m(3x_ix_j - r^2\delta_{ij}) = I_{kk}\delta_{ij} - 3I_{ij}$, như các định nghĩa cho thấy chỉ trong một dòng. Vậy tứ cực khối lượng của một vật có cùng các trục với tenxơ quán tính của nó. Độ dẹt của Trái Đất, cho ra hệ số $J_2$ của F4 (@eq:lgd-j2), là hiệu của hai mômen quán tính chính.

@fig:mpl-quads cho thấy hai tứ cực đơn giản. Tứ cực thẳng có $q$ ở $z = \pm d$ và $-2q$ ở gốc toạ độ, nên $Q_{zz} = 2(qd^2 + qd^2) = 4qd^2$ và $Q_{xx} = Q_{yy} = -2qd^2$. Tứ cực vuông có $q$ ở $(\pm a, 0, 0)$ và $-q$ ở $(0, \pm a, 0)$. Khi đó $Q_{xx} = 2q(3a^2 - a^2) - 2q(-a^2) = 6qa^2$, $Q_{yy} = -6qa^2$ và $Q_{zz} = 0$. Nó không có trục đối xứng, và các giá trị chính của nó là $6qa^2$, $-6qa^2$ và $0$. Quay chính hình vuông ấy một góc $45°$ quanh $z$, thì trong hệ trục cũ tenxơ chỉ còn $Q_{xy} = Q_{yx} = 6qa^2$. Một tenxơ chỉ có các thành phần ngoài đường chéo là một tứ cực vuông nhìn dưới một góc.

::: figure fig:mpl-quads {fig=e4-02-quads width=1}
Các đường sức (màu mực) và đường đẳng thế (màu xám) trong một mặt phẳng chứa các điện tích. (a) Tứ cực thẳng, $q$, $-2q$, $q$ trên trục $z$: trường đi ra từ hai đầu và quay về dọc theo mặt phẳng xích đạo. (b) Tứ cực vuông, $+q$ trên trục $x$ và $-q$ trên trục $y$: các đường sức chạy từ mỗi điện tích dương tới hai điện tích âm bên cạnh nó. Đường đẳng thế $V = 0$ là cặp đường chéo.
:::

## Trường của một tứ cực

Ở xa, thế là số hạng thứ ba của @eq:mpl-expansion, $V = Q_{ij}x_ix_j/(8\pi\varepsilon_0r^5)$. Nó giảm theo $1/r^3$, còn trường giảm theo $1/r^4$. Với một tứ cực trục, thế bằng $Q_{zz}P_2(\cos\theta)/(8\pi\varepsilon_0r^3)$, và gradien của nó cho
$$ E_r = \frac{3Q_{zz}}{8\pi\varepsilon_0r^4}\,P_2(\cos\theta) , \qquad E_\theta = \frac{3Q_{zz}}{8\pi\varepsilon_0r^4}\,\cos\theta\sin\theta . $$ {#eq:mpl-quad-field}
Trên trục, trường bằng $3Q_{zz}/(8\pi\varepsilon_0r^4)$, hướng ra ngoài khi $Q_{zz} > 0$. Trên mặt phẳng xích đạo, trường bằng một nửa giá trị đó và hướng vào trong. Ở góc $45°$ so với trục, nơi $P_2$ bằng $1/4$, thành phần vuông góc với bán kính lớn nhất.

::: example ex:mpl-linear (Tứ cực thẳng)
Lấy $q = \qty{1}{nC}$ và $d = \qty{1}{cm}$ trong tứ cực thẳng của @fig:mpl-quads (a). Tìm trường trên trục, cách điểm giữa \qty{5}{cm}, từ số hạng tứ cực và tính chính xác.

*Ước lượng.* $Q_{zz} = 4qd^2 = \qty{4e-13}{C.m^2}$. Độ lớn của trường cỡ $Q_{zz}/(4\pi\varepsilon_0r^4) = \qty{575}{V/m}$, nhân với một thừa số cỡ 1.

*Lời giải.* @eq:mpl-quad-field trên trục cho
$$ E = \frac{3Q_{zz}}{8\pi\varepsilon_0r^4} = \frac{3 \times \qty{4e-13}{C.m^2} \times \qty{8.988e9}{N.m^2/C^2}}{2 \times (\qty{0.05}{m})^4} = \qty{863}{V/m} . $$
Trường chính xác là tổng của ba trường điểm, $q/(4\pi\varepsilon_0)\,[1/(r - d)^2 + 1/(r + d)^2 - 2/r^2] = \qty{924}{V/m}$. Số hạng tứ cực thấp hơn \qty{6.6}{\%}.

*Kiểm tra.* Thế của ba điện tích thẳng hàng này chính là thế ở F4 (@ex:lgd-three-charges): ở đó là $2q\,d^2P_2/(4\pi\varepsilon_0r^3)$, ở đây là $Q_{zz}P_2/(8\pi\varepsilon_0r^3)$ với $Q_{zz} = 4qd^2$. Số hạng tiếp theo là thập lục cực, $\ell = 4$, và trên trục nó cộng thêm $(d/r)^2$ nhân với $5/3$ trường tứ cực, tức \qty{6.7}{\%}.
:::

Cặp nam châm ngược chiều ở phần mở đầu cũng là một vật cùng loại, chỉ khác là gồm các lưỡng cực từ. Hai lưỡng cực $+\mathbf{m}$ và $-\mathbf{m}$ cách nhau $s$ tạo thành một tứ cực có mômen cỡ $ms$, và trường của nó là hiệu của hai trường lưỡng cực đặt cách nhau $s$. Trên đường thẳng qua hai tâm, hiệu đó bằng $s$ nhân với đạo hàm của $\mu_0m/(4\pi x^3)$, tức là $3\mu_0ms/(4\pi x^4)$. Vậy trường của cặp nam châm bằng trường của một đĩa nhân với $3s/x$. Đây là câu trả lời cho câu hỏi ở phần Dự đoán. Khi hai đĩa cách nhau \qty{2}{cm} thay vì \qty{1}{cm}, số đọc ở \qty{15}{cm} tăng gấp đôi. Công thức trường xa cho \qty{1.44}{\micro T} và \qty{2.89}{\micro T}, còn tổng chính xác của hai trường lưỡng cực cho \qty{1.45}{\micro T} và \qty{2.93}{\micro T}. Hai lưỡng cực ngược chiều không triệt tiêu nhau. Chúng để lại một tứ cực, lớn dần khi khoảng cách giữa chúng tăng.

## Cacbon điôxit

Phân tử cacbon điôxit thẳng, O=C=O, với nguyên tử cacbon ở giữa và các liên kết dài \qty{116.0}{pm}. Tính đối xứng của nó triệt tiêu lưỡng cực, nên mômen đầu tiên của nó là tứ cực, và mômen này không phụ thuộc vào gốc toạ độ. Người ta đã đo nó qua hiện tượng lưỡng chiết mà một gradien điện trường gây ra trong chất khí, một hiệu ứng mà Buckingham và Disch lần đầu dùng để đo đại lượng này [@buckingham1963]. Một giá trị mới là $\Theta = (-14{,}31 \pm 0{,}74) \times 10^{-40}\ \unit{C.m^2}$ [@chetty2011].

::: example ex:mpl-co2 (Các điện tích của cacbon điôxit)
Mô hình hoá phân tử bằng $-\delta$ trên mỗi nguyên tử oxy ở $z = \pm b$ và $+2\delta$ trên nguyên tử cacbon ở gốc toạ độ, với $b = \qty{116.0}{pm}$. Tìm $\delta$ từ giá trị $\Theta$ đo được, và trường trên trục, cách phân tử \qty{1}{nm}.

*Ước lượng.* Mô hình là tứ cực thẳng với $q = -\delta$ và $d = b$, nên $Q_{zz} = -4\delta b^2$ và $\Theta = Q_{zz}/2 = -2\delta b^2$. Với $\delta = e$, $\Theta$ sẽ bằng $\qty{-4.3e-39}{C.m^2}$, gấp ba giá trị đo được.

*Lời giải.* Dấu là âm, nên hai đầu oxy mang điện âm, đúng như mô hình. Về độ lớn,
$$ \delta = \frac{\lvert\Theta\rvert}{2b^2} = \frac{\qty{14.31e-40}{C.m^2}}{2 \times (\qty{116.0e-12}{m})^2} = \qty{5.32e-20}{C} = 0.332\,e . $$
Trên trục, @eq:mpl-quad-field với $Q_{zz} = 2\Theta$ cho độ lớn $3\lvert\Theta\rvert/(4\pi\varepsilon_0r^4) = \qty{3.9e7}{V/m}$ ở \qty{1}{nm}, hướng vào phân tử. Một phân tử nước cho \qty{1.1e8}{V/m} ở cùng khoảng cách trên trục của nó (@ex:efl-water-field), gấp ba, và trường của nó giảm chậm hơn một bậc.

*Kiểm tra.* Các điện tích tính ra gần một phần ba $e$, như với nước ở @ex:mpl-water. Giá trị đầu tiên của Buckingham, $-4{,}1 \times 10^{-26}$ theo đơn vị tĩnh điện cũ của điện tích nhân với xentimét vuông, bằng $\qty{-13.7e-40}{C.m^2}$, nằm trong sai số của giá trị mới.
:::

Tứ cực của cacbon điôxit là lí do khí này bám vào một số bề mặt mà không bám vào các bề mặt khác. Một ion dương trong thành của một chất rắn xốp hút các đầu âm của phân tử, và phân tử nằm yên với một đầu hướng vào ion. @exr:mpl-ion-co2 tìm năng lượng của hai cách nằm ấy.

## Tứ cực của hạt nhân

Ở trạng thái cơ bản, hạt nhân không có mômen lưỡng cực điện, vì những lí do đối xứng mà cơ học lượng tử chỉ ra. Mômen đầu tiên của nó sau điện tích là tứ cực. Vật lí hạt nhân cho giá trị của nó dưới dạng một diện tích,
$$ Q = \frac{1}{e}\int\rho\,(3z^2 - r^2)\,\mathrm{d}V = \frac{Q_{zz}}{e} , $$ {#eq:mpl-nuclear-q}
lấy ở trạng thái có spin hướng gần trục $z$ nhất mà cơ học lượng tử cho phép. Đơn vị là barn, $\qty{1}{b} = \qty{1e-28}{m^2} = \qty{100}{fm^2}$. $Q$ dương nghĩa là hạt nhân bị kéo dài dọc theo spin, giống quả bóng bầu dục, gọi là dạng thuôn. $Q$ âm nghĩa là hạt nhân bị ép dẹt dọc theo spin, giống hạt đậu lăng, gọi là dạng dẹt (@fig:mpl-nuclei).

::: figure fig:mpl-nuclei {fig=e4-02-nuclei width=1}
Hình dạng ứng với dấu của $Q$, vẽ thành các elipxoit tròn xoay tích điện đều quanh trục của spin (nét đứt). (a) Dạng thuôn, $Q > 0$: dài hơn dọc theo trục. (b) Hình cầu, $Q = 0$. (c) Dạng dẹt, $Q < 0$: ngắn hơn dọc theo trục. Hình (a) được vẽ cho $^{175}\mathrm{Lu}$, có các bán trục trong hệ riêng của nó khoảng \qty{7.7}{fm} và \qty{5.7}{fm} (@exr:mpl-spheroid).
:::

Deuteron, gồm một proton và một neutron, có $Q = \qty{0.286}{fm^2}$: nó hơi thuôn, trong khi một deuteron hình cầu sẽ có $Q = 0$. Con số nhỏ ấy cho thấy vào năm 1939 rằng lực giữa proton và neutron phụ thuộc vào hướng spin của chúng so với đường thẳng nối chúng [@krane1988]. Phần lớn các hạt nhân nhẹ có mômen bằng một phần mười barn hoặc nhỏ hơn. Hạt nhân $^{17}\mathrm{O}$ có khoảng $-0{,}026$ b và có dạng dẹt. Giữa các lớp vỏ đóng của proton và neutron, các mômen trở nên lớn. Bảng của Stone cho $Q = \qty{+3.49}{b}$ với $^{175}\mathrm{Lu}$, đồng vị phổ biến nhất của luteti [@stone2021].

Luteti bị kéo dài đến mức nào? Một elipxoit tròn xoay tích điện đều $Ze$, có bán trục $a$ dọc theo trục đối xứng và $b$ theo phương vuông góc, có $Q_0 = \tfrac{2}{5}Z(a^2 - b^2)$ trong hệ riêng của nó (@exr:mpl-spheroid). $Q$ đo được nhỏ hơn $Q_0$: spin $I$ không thể hướng đúng theo $z$, nên trục của hạt nhân lắc quanh $z$ và mômen bị trung bình hoá cho nhỏ đi. Với một hạt nhân biến dạng ở trạng thái thấp nhất, thừa số này là $I(2I - 1)/((I + 1)(2I + 3))$ [@krane1988], bằng $7/15$ khi $I = 7/2$. Khi đó $Q_0 = \qty{7.48}{b}$ và $a^2 - b^2 = 5Q_0/2Z = \qty{26.3}{fm^2}$. Lấy $(a + b)/2$ bằng bán kính $1{,}2A^{1/3}\ \unit{fm} = \qty{6.71}{fm}$. Khi đó $a - b = \qty{26.3}{fm^2}/\qty{13.42}{fm} = \qty{1.96}{fm}$, khoảng \qty{29}{\%} bán kính.

## Năng lượng trong một gradien điện trường

Đưa khai triển của @eq:mpl-dipole-energy thêm một bước. Số hạng tiếp theo là $\tfrac{1}{2}\sum_n q_n\,x_{n,i}x_{n,j}\,\partial_i\partial_jV_\mathrm{e}$. Thế ngoài có nguồn ở nơi khác, nên $\partial_i\partial_iV_\mathrm{e} = 0$, và ta có thể trừ $\tfrac{1}{6}\sum_n q_n r_n^2\,\delta_{ij}$ khỏi mômen bậc hai mà không làm tổng thay đổi. Phần còn lại là $Q_{ij}$:
$$ U = q\,V_\mathrm{e} - p_i\,E_i - \frac{1}{6}\,Q_{ij}\,\partial_iE_j + \cdots , $$ {#eq:mpl-energy-series}
với trường và các đạo hàm của nó lấy tại gốc toạ độ. Điện trường đều tác dụng lên điện tích và lên lưỡng cực. Tứ cực chỉ cảm nhận gradien của trường, và gradien ấy làm nó quay và đẩy nó đi.

Với một tứ cực trục nằm trong một gradien có cùng trục, viết $V_{zz} = \partial^2V_\mathrm{e}/\partial z^2 = -\partial E_z/\partial z$. Vì gradien không có vết, $V_{xx} = V_{yy} = -V_{zz}/2$, và tổng $Q_{ij}V_{ij}$ bằng $Q_{zz}V_{zz}(1 + \tfrac{1}{4} + \tfrac{1}{4})$. Năng lượng là
$$ U = \frac{Q_{zz}\,V_{zz}}{4} . $$ {#eq:mpl-quad-energy}
Năng lượng này thay đổi khi trục của tứ cực quay lệch khỏi trục của gradien. Với một hạt nhân, năng lượng này phụ thuộc vào hướng của spin, nên nó tách các mức spin ra những khoảng nhỏ mà sóng vô tuyến đo được.

::: example ex:mpl-gradient (Deuteron ở gần một điện tích)
Một deuteron nằm cách điện tích điểm $e$ một khoảng \qty{0.1}{nm}, với spin dọc theo đường thẳng nối chúng. Tìm gradien điện trường, năng lượng theo @eq:mpl-quad-energy, và tần số $U/h$.

*Ước lượng.* Gradien của trường một điện tích cỡ $e/(4\pi\varepsilon_0a^3) = \qty{1.4e21}{V/m^2}$, và $eQ$ cỡ \qty{5e-50}{C.m^2}. Với thừa số $1/2$ từ $V_{zz}/4$, năng lượng phải cỡ vài lần $10^{-29}$ J.

*Lời giải.* Dọc theo đường thẳng xuất phát từ điện tích, $V_\mathrm{e} = e/(4\pi\varepsilon_0\lvert z - a\rvert)$, và tại deuteron $V_{zz} = 2e/(4\pi\varepsilon_0a^3) = \qty{2.88e21}{V/m^2}$. Với $Q_{zz} = eQ = \qty{1.602e-19}{C} \times \qty{0.286e-30}{m^2}$,
$$ U = \frac{eQ\,V_{zz}}{4} = \qty{3.3e-29}{J} , \qquad \frac{U}{h} = \qty{50}{kHz} . $$

*Kiểm tra.* Năng lượng dương. Điện tích dương đẩy hai đầu dương của deuteron dạng thuôn mạnh hơn là hút phần eo của nó, nên deuteron thích nằm vuông góc với đường thẳng hơn. Tần số vài chục kilôhéc là tần số vô tuyến, và các khoảng tách loại này được đo bằng cộng hưởng từ hạt nhân trong phân tử và tinh thể.
:::

::: check chk:mpl-quadrupole
1. Các điện tích $q$ ở $(\pm a, 0, 0)$ và $(0, \pm a, 0)$, và $-4q$ ở gốc toạ độ. Tìm $Q_{ij}$. Nó có phải tứ cực trục không, và trục nào?
2. Một tứ cực nằm trong điện trường đều. Có mômen lực tác dụng lên nó không? Có lực không?
3. Trong câu hỏi ở phần Dự đoán, công thức trường xa cho giá trị bao nhiêu ở \qty{15}{cm} khi hai đĩa cách nhau \qty{3}{cm}, và vì sao khi đó nó bắt đầu kém chính xác?
:::
