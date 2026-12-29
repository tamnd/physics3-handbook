---
title: Bài tập
source: content/E4-electrodynamics/02-multipoles/exercises.md
source_hash: "fd8b14a9"
translator: agent
reviewed_by: ""
---

## Khai triển theo 1/r

::: exercise exr:mpl-cross {level=1 kind=computation}
Một điện tích $2q$ đặt ở gốc toạ độ và hai điện tích $-q$ ở $(\pm a, 0, 0)$, với $q = e$ và $a = \qty{0.1}{nm}$. (a) Tìm $q$, $\mathbf{p}$ và mọi thành phần của $Q_{ij}$. Tenxơ có phải tenxơ trục không, và trục nào? (b) Tìm thế theo số hạng tứ cực tại điểm cách gốc toạ độ \qty{1}{nm} trên trục $z$ và trên trục $x$, rồi so sánh mỗi giá trị với tổng chính xác của ba thế điểm. (c) Dời gốc toạ độ tới $(0, 0, a)$. Những mômen nào thay đổi?
:::

::: exercise exr:mpl-shift {level=2 kind=derivation}
(a) Suy ra @eq:mpl-shift-q từ @eq:mpl-moments. (b) Cho $q = 0$ và $\mathbf{p} = p\hat{\mathbf{z}}$. Chứng tỏ rằng phép dời một đoạn $\mathbf{a}$ làm thay đổi $Q_{zz}$, $Q_{xz}$ và $Q_{yz}$, còn $Q_{xy}$ và $Q_{xx} - Q_{yy}$ thì giữ nguyên. (c) Tìm phép dời làm cho $Q'_{zz}$, $Q'_{xz}$ và $Q'_{yz}$ bằng không. (d) Giải thích vì sao nói chung không thể chọn cho một vật trung hoà có lưỡng cực một gốc toạ độ mà đối với nó toàn bộ tứ cực bằng không, và cho biết phần nào của tứ cực thuộc về chính vật.
:::

## Lưỡng cực điện

::: exercise exr:mpl-dipole-lines {level=2 kind=derivation}
(a) Chứng tỏ rằng $V = \mathbf{p}\cdot\mathbf{r}/r^3$ thoả mãn phương trình Laplace khi $r \ne 0$, trước hết bằng cách viết nó thành $-\mathbf{p}\cdot\nabla(1/r)$, sau đó bằng cách lấy đạo hàm trực tiếp trong toạ độ Descartes. (b) Từ @eq:mpl-dipole-field, chứng tỏ rằng các đường sức là $r = C\sin^2\theta$. (c) Ở góc $\theta$ nào thì trường vuông góc với $\mathbf{p}$? (d) Dọc theo một đường sức, độ lớn của trường thay đổi thế nào từ mặt phẳng xích đạo, $\theta = 90°$, tới điểm có $r = C/2$?
:::

::: exercise exr:mpl-steam {level=2 kind=computation}
Hơi nước ở \qty{100}{°C} và áp suất một atmôtphe nằm trong điện trường \qty{1}{MV/m}. (a) Tìm số phân tử trong mỗi mét khối. (b) Tìm mômen trung bình của một phân tử dọc theo trường, với $\langle\cos\theta\rangle = pE/(3k_\mathrm{B}T)$ và $p = \qty{6.19e-30}{C.m}$. (c) Mômen lưỡng cực của mỗi mét khối là độ lớn $P$ của vectơ phân cực. Tìm $P$, và tỉ số $P/(\varepsilon_0E)$. (d) Tỉ số này thay đổi thế nào nếu tăng điện trường gấp đôi? Nếu đun nóng hơi nước ở áp suất không đổi từ \qty{100}{°C} lên \qty{200}{°C}?
:::

::: exercise exr:mpl-disc-layer {level=2 kind=computation}
Một đĩa phẳng bán kính $R$ mang một lớp lưỡng cực $\mathcal{D}$ đều, với mặt dương quay về phía $+z$ (@fig:mpl-exr-layer). (a) Dùng @eq:mpl-layer để chứng tỏ rằng trên trục $V = (\mathcal{D}/2\varepsilon_0)(1 - z/\sqrt{z^2 + R^2})$ khi $z > 0$, và tìm $V$ khi $z < 0$. (b) Chứng tỏ rằng $V$ nhảy một lượng $\mathcal{D}/\varepsilon_0$ khi đi qua đĩa. (c) Chứng tỏ rằng ở xa đĩa là một lưỡng cực, và tìm mômen của nó. (d) Lấy $\mathcal{D} = \qty{1e-12}{C/m}$ và $R = \qty{1}{cm}$. Tìm bước nhảy, và $V$ tại $z = \qty{1}{mm}$, \qty{1}{cm} và \qty{10}{cm}. Từ đâu thì công thức trường xa ở (c) chính xác tới \qty{1}{\%}?
:::

::: figure fig:mpl-exr-layer {fig=e4-02-exr-layer width=0.8}
Một đĩa bán kính $R$ mang lớp lưỡng cực, mặt dương hướng lên, nhìn từ cạnh. Một điểm trên trục ở độ cao $z$ nhìn thấy đĩa trong hình nón có nửa góc ở đỉnh $\alpha$, với $\cos\alpha = z/\sqrt{z^2 + R^2}$ (màu nhấn). Bên phải: thế trên trục theo $z$, với bước nhảy tại $z = 0$.
:::

## Tứ cực

::: exercise exr:mpl-ion-co2 {level=2 kind=computation}
Một ion dương mang điện tích $e$ nằm cách tâm một phân tử cacbon đioxit \qty{0.5}{nm}, với $\Theta = \qty{-14.31e-40}{C.m^2}$ (@fig:mpl-exr-ion). (a) Chứng tỏ rằng với một tứ cực trục nằm trong trường của một điện tích điểm $Q'$ đặt trên trục của nó, cách nó $R$, năng lượng là $Q'\Theta/(4\pi\varepsilon_0R^3)$. (b) Chứng tỏ rằng nếu điện tích nằm trên mặt phẳng xích đạo, cũng cách $R$, thì năng lượng là $-Q'\Theta/(8\pi\varepsilon_0R^3)$. (c) Tìm cả hai năng lượng theo electronvôn, và hiệu của chúng theo đơn vị $k_\mathrm{B}T$ ở \qty{300}{K}. Phân tử nằm theo cách nào? (d) So sánh với các năng lượng chính xác của mô hình điện tích điểm ở @ex:mpl-co2, và với năng lượng của một phân tử nước hướng vào cùng ion ấy từ cùng khoảng cách.
:::

::: figure fig:mpl-exr-ion {fig=e4-02-exr-ion width=0.8}
Một ion dương và một phân tử cacbon đioxit, khoảng cách giữa ion và nguyên tử cacbon là $R$. (a) Đầu hướng vào: ion nằm trên trục của phân tử. (b) Cạnh hướng vào: ion nằm trên đường thẳng qua nguyên tử cacbon, vuông góc với trục.
:::

::: exercise exr:mpl-spheroid {level=2 kind=derivation}
Một elipxôit tròn xoay tích điện đều $Ze$ có bán trục $a$ dọc theo $z$ và $b$ theo phương vuông góc (@fig:mpl-exr-spheroid). (a) Dùng phép giãn $z = (a/b)z''$, biến nó thành một hình cầu bán kính $b$, để chứng tỏ rằng các giá trị trung bình trên thể tích của nó là $\langle z^2\rangle = a^2/5$ và $\langle x^2\rangle = \langle y^2\rangle = b^2/5$. (b) Chứng tỏ rằng $Q_0 = \tfrac{2}{5}Z(a^2 - b^2)$, theo đơn vị của @eq:mpl-nuclear-q. (c) Với $^{175}\mathrm{Lu}$, có $Q_0 = \qty{7.48}{b}$ và $(a + b)/2 = \qty{6.71}{fm}$, tìm $a$, $b$ và $a/b$. (d) Vì sao cũng công thức ấy lại nói được rất ít về đơtêron?
:::

::: figure fig:mpl-exr-spheroid {fig=e4-02-exr-spheroid width=0.7}
Một elipxôit tròn xoay dạng thuôn với các bán trục $a$ dọc theo $z$ và $b$ theo phương vuông góc, và hình cầu bán kính $b$ mà phép giãn $z = (a/b)z''$ biến thành elipxôit ấy.
:::

::: exercise exr:mpl-gradient-turn {level=2 kind=derivation}
Một tứ cực trục có trục dọc theo vectơ đơn vị $\hat{\mathbf{n}}$, nên $Q_{ij} = \tfrac{1}{2}Q_{zz}(3n_in_j - \delta_{ij})$, trong đó $Q_{zz}$ là giá trị dọc theo trục riêng của nó. Nó nằm trong một gradien điện trường trục với $V_{zz}$ dọc theo $z$. (a) Từ @eq:mpl-energy-series, chứng tỏ rằng $U = \tfrac{1}{4}Q_{zz}V_{zz}P_2(\cos\beta)$, trong đó $\beta$ là góc giữa $\hat{\mathbf{n}}$ và $z$. (b) Tìm mômen lực, và các góc tại đó nó bằng không. Góc nào trong số đó là bền khi $Q_{zz}V_{zz} > 0$? (c) Với đơtêron của @ex:mpl-gradient, tìm năng lượng ở $\beta = 90°$ và hiệu so với $\beta = 0$, viết dưới dạng tần số.
:::

## Mômen cầu

::: exercise exr:mpl-inner-square {level=2 kind=derivation}
Bốn điện tích bằng nhau $q$ đặt ở $(\pm a, 0, 0)$ và $(0, \pm a, 0)$. (a) Dùng @eq:mpl-inside, hoặc tổng của $P_2(\cos\gamma_n)$ theo các điện tích, để tìm các số hạng tới $r^2$ của thế gần tâm, dọc theo $z$ và dọc theo $x$. (b) Kiểm tra rằng ba đạo hàm bậc hai tại tâm cộng lại bằng không. (c) Một điện tích thử dương ở tâm có bị giữ lại trong mặt phẳng không? Dọc theo $z$ thì sao? (d) Các số hạng $\ell = 2$ như nhau dọc theo $x$ và dọc theo đường chéo $x = y$. Bậc $\ell$ đầu tiên có các số hạng phân biệt được hai hướng ấy là bậc nào, và nó mang $m$ nào?
:::

::: exercise exr:mpl-magnet-pair {level=2 kind=derivation}
Hai lưỡng cực từ $+m\hat{\mathbf{z}}$ và $-m\hat{\mathbf{z}}$ đặt ở $x = s/2$ và $x = -s/2$. Ở xa, trường là $\mathbf{B} = -\mu_0\nabla\Phi$, với thế từ của mỗi lưỡng cực là $\Phi = \mathbf{m}\cdot\mathbf{r}/(4\pi r^3)$. (a) Chứng tỏ rằng khi $r \gg s$, cặp lưỡng cực có $\Phi = 3ms\,xz/(4\pi r^5)$. (b) Tìm $\mathbf{B}$ trên trục $x$ và trên trục $z$. Ngay phía trên cặp lưỡng cực, trường hướng theo phương nào? (c) $\Phi$ có những mômen cầu nào? (d) Các đĩa ở phần mở đầu có $m = \qty{0.244}{A.m^2}$, và $s = \qty{1}{cm}$. Tìm trường ở \qty{10}{cm} phía trên điểm giữa của cặp, và so sánh với trường ở \qty{10}{cm} phía trên một đĩa, trên trục của nó. Đối chiếu kết quả của bạn trên trục $x$ với phần mở đầu.
:::

## Mômen từ

::: exercise exr:mpl-earth-current {level=1 kind=estimation}
@ex:lgd-earth-dipole đã tìm mômen lưỡng cực của Trái Đất, $m = \qty{7.69e22}{A.m^2}$. (a) Giả sử mômen ấy do một vòng dòng điện duy nhất ở rìa nhân Trái Đất, bán kính \qty{3480}{km}, tạo ra. Tìm cường độ dòng điện. (b) Sắt có thể được từ hoá tới khoảng $M = \qty{1.7e6}{A/m}$. Cần bao nhiêu thể tích sắt được từ hoá hoàn toàn để có mômen của Trái Đất? Cho bán kính của một quả cầu có thể tích đó. (c) Nhân Trái Đất chủ yếu là sắt. Vì sao nó không phải là một nam châm kiểu ấy?
:::

::: exercise exr:mpl-cube-loop {level=2 kind=derivation}
Một dây dẫn mang dòng điện $I$ chạy vòng qua sáu cạnh của một hình lập phương cạnh $L$, qua các đỉnh $(0, 0, 0)$, $(L, 0, 0)$, $(L, L, 0)$, $(L, L, L)$, $(0, L, L)$, $(0, 0, L)$ rồi quay về (@fig:mpl-exr-cube). Vòng dây không phẳng. (a) Chứng tỏ rằng diện tích vectơ $\mathbf{a} = \tfrac{1}{2}\oint\mathbf{r}'\times\mathrm{d}\mathbf{l}'$ của một vòng kín bất kì không phụ thuộc vào gốc toạ độ. (b) Chứng tỏ rằng với một vòng phẳng, nó bằng diện tích nhân với vectơ pháp tuyến đơn vị. (c) Tìm $\mathbf{a}$ của vòng dây trên hình lập phương, và chứng tỏ rằng nó bằng tổng các diện tích vectơ của ba mặt gặp nhau ở đỉnh $(L, 0, L)$. (d) Lấy $L = \qty{2}{cm}$ và $I = \qty{1}{A}$. Tìm mômen, hướng của nó, và từ trường ở cách \qty{1}{m} dọc theo hướng ấy.
:::

::: figure fig:mpl-exr-cube {fig=e4-02-exr-cube width=0.6}
Một vòng dòng điện chạy qua sáu cạnh của một hình lập phương (màu nhấn, có mũi tên). Vòng dây là biên của ba mặt gặp nhau ở đỉnh xa $(L, 0, L)$ (tô bóng), và mômen của nó bằng tổng các diện tích vectơ của ba mặt ấy (mũi tên màu mực).
:::

::: exercise exr:mpl-muonium {level=2 kind=computation}
Muonium là một nguyên tử gồm một electron quay quanh một muon dương. Muon có mômen $\mu_\mu = \qty{4.4904e-26}{J/T}$ và khối lượng $m_\mu = 206{,}768\,m_\mathrm{e}$, và chưa phép đo nào cho thấy nó có kích thước. (a) Tìm tần số siêu tinh tế của muonium từ @eq:mpl-hyperfine, với $\mu_\mathrm{e} = \qty{9.2848e-24}{J/T}$ và thừa số $(1 + m_\mathrm{e}/m_\mu)^{-3}$ cho mật độ của đám mây electron tại muon. (b) Tần số đo được là \qty{4463.302765}{MHz} [@liu1999]. Công thức lệch đi bao nhiêu phần? (c) Với hiđro, công thức lệch $6 \times 10^{-5}$ (@ex:mpl-hydrogen). Vì sao muonium là phép thử sạch hơn cho số hạng tiếp xúc?
:::

## Mômen trong trường ngoài

::: exercise exr:mpl-two-turn {level=2 kind=derivation}
Hai lưỡng cực bằng nhau $p$ nằm trên trục $x$, cách nhau một khoảng cố định $r$, và mỗi lưỡng cực có thể quay trong mặt phẳng $xy$. Góc của chúng so với trục $x$ là $\theta_1$ và $\theta_2$. (a) Từ @eq:mpl-two-dipoles, chứng tỏ rằng $U = (p^2/4\pi\varepsilon_0r^3)(\sin\theta_1\sin\theta_2 - 2\cos\theta_1\cos\theta_2)$. (b) Tìm các cách sắp xếp mà ở đó không lưỡng cực nào chịu mômen lực. Chứng tỏ rằng cách nối đuôi nhau là cực tiểu, còn cách nằm cạnh nhau và ngược chiều là một điểm yên ngựa: có một cách quay cả hai lưỡng cực làm năng lượng giảm. (c) Hai nam châm đĩa nhẹ trên bàn hút sập vào nhau, nằm cạnh nhau, một cái cực bắc hướng lên và một cái cực nam hướng lên. Đôi khi chúng lật dựng đứng trên cạnh và tạo thành một chuỗi ngắn. Giải thích vì sao, và cho biết cái gì giữ một cặp nặng hơn nằm phẳng. (d) Với các đĩa của @ex:mpl-snap, có $m = \qty{0.244}{A.m^2}$ và tâm cách nhau \qty{1}{cm}, tìm năng lượng của hai cách sắp xếp trong gần đúng lưỡng cực.
:::

::: exercise exr:mpl-tide-height {level=2 kind=derivation}
(a) Chứng tỏ rằng phần thủy triều của thế do một khối lượng $M'$ ở khoảng cách $d$ gây ra là $\Phi_\mathrm{t} = -(GM'r^2/d^3)P_2(\cos\theta)$ ở gần tâm Trái Đất, với $\theta$ là góc tính từ đường nối tới thiên thể. (b) Mặt của một đại dương phủ kín Trái Đất là một mặt có thế toàn phần không đổi. Chứng tỏ rằng thủy triều nâng mặt ấy lên một độ cao $h = (M'/M)(R^4/d^3)P_2(\cos\theta)$, trong đó $M$ và $R$ là khối lượng và bán kính của Trái Đất, và $g = GM/R^2$. (c) Tìm hiệu độ cao giữa nước lớn và nước ròng do Mặt Trăng, với $M'/M = 0{,}0123$ và $d = \qty{3.844e8}{m}$, và do Mặt Trời, với $GM_\odot = \const{GM_sun}$, $GM = \const{GM_E}$ và $d = \const{au}$. Lấy $R = \const{R_E_mean}$. (d) Thủy triều ở một số vịnh lên tới mười mét. Mô hình ở (b) đã bỏ qua những gì?
:::

::: exercise exr:mpl-mars {level=2 kind=computation}
Sao Hoả có $H = (C - A)/C = 0{,}00537$, tự quay một vòng trong \qty{24.623}{h}, có trục nghiêng \qty{25.19}{°} so với pháp tuyến của quỹ đạo, và quay quanh Mặt Trời trong \qty{686.98}{d}. (a) Tìm tốc độ tuế sai của nó từ @eq:mpl-precession, theo giây cung mỗi năm, và thời gian của một vòng. (b) Vệ tinh Phobos của nó có $GM' = \qty{7.09e5}{m^3/s^2}$ và quay ở $d = \qty{9376}{km}$, gần như trong mặt phẳng xích đạo của Sao Hoả. Tìm $GM'/d^3$ và so sánh với $n^2$ của Mặt Trời. Vì sao Phobos hầu như không góp gì vào tuế sai?
:::

## Bài thực hành

::: exercise exr:mpl-lab-offset {level=2 kind=derivation}
Trong @lab:mpl-magnet-quadrupole, dấu đánh vị trí cảm biến bị lệch, nên khoảng cách thật là $r + \delta$ khi thước chỉ $r$. (a) Chứng tỏ rằng với một đĩa, độ dốc cục bộ của $\ln|B_z|$ theo $\ln r$ là $-3r/(r + \delta)$. (b) Lấy $\delta = \qty{3}{mm}$. Tìm độ dốc cục bộ ở 3 và \qty{15}{cm}. Một đường bình phương tối thiểu qua chín khoảng cách của bài thực hành cho độ dốc $-2{,}86$, còn qua sáu khoảng cách từ 5 tới \qty{15}{cm} cho $-2{,}90$. Giải thích vì sao các điểm gần kéo độ dốc lệch xa $-3$ hơn. (c) Chứng tỏ rằng $|B_z|^{-1/3}$ là một đường thẳng theo $r$, và cho biết giao điểm của nó với trục cho ta $\delta$ như thế nào. (d) Cùng độ lệch ấy làm hỏng độ dốc của cặp đĩa nhiều hơn hay ít hơn?
:::
