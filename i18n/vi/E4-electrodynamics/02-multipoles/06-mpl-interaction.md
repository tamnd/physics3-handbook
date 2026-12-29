---
title: Các mômen trong trường
source: content/E4-electrodynamics/02-multipoles/06-mpl-interaction.md
source_hash: "dadaf666"
translator: agent
reviewed_by: ""
---

@eq:mpl-energy-series đã cho năng lượng của một hệ điện tích trong một trường biến thiên chậm trên phạm vi của hệ. Điện tích cảm nhận thế, lưỡng cực cảm nhận trường, còn tứ cực cảm nhận gradien của trường. Mục này dùng chuỗi ấy hai lần. Trước hết, mục này đặt một lưỡng cực trong trường của một lưỡng cực khác, và đó là lí do hai đĩa ở phần mở đầu sập vào nhau. Sau đó mục này chuyển sang hấp dẫn, nơi cùng chuỗi ấy cho ra thủy triều và sự quay chậm của trục Trái Đất.

## Hai lưỡng cực

Đặt một lưỡng cực $\mathbf{p}_1$ ở gốc toạ độ và một lưỡng cực $\mathbf{p}_2$ ở $\mathbf{r}$. Năng lượng của $\mathbf{p}_2$ trong trường của $\mathbf{p}_1$ là $-\mathbf{p}_2\cdot\mathbf{E}_1$, và @eq:mpl-dipole-field cho
$$ U = \frac{1}{4\pi\varepsilon_0}\,\frac{\mathbf{p}_1\cdot\mathbf{p}_2 - 3(\mathbf{p}_1\cdot\hat{\mathbf{r}})(\mathbf{p}_2\cdot\hat{\mathbf{r}})}{r^3} . $$ {#eq:mpl-two-dipoles}
Biểu thức này đối xứng đối với hai lưỡng cực, như năng lượng của một cặp phải thế. Với hai lưỡng cực từ, đặt $\mu_0/4\pi$ vào chỗ của $1/4\pi\varepsilon_0$ và $\mathbf{m}$ vào chỗ của $\mathbf{p}$. Bốn cách đặt cho thấy năng lượng này thay đổi đến đâu (@fig:mpl-pairs). Khi thẳng hàng và cùng chiều, đầu nối đuôi, $U = -2p_1p_2/4\pi\varepsilon_0r^3$, năng lượng thấp nhất trong mọi cách đặt, và hai lưỡng cực hút nhau. Khi thẳng hàng và ngược chiều nhau, dấu đổi và chúng đẩy nhau. Khi đặt cạnh nhau và cùng chiều, $U = +p_1p_2/4\pi\varepsilon_0r^3$, và chúng đẩy nhau. Khi đặt cạnh nhau và ngược chiều, dấu lại đổi và chúng hút nhau. Lực bằng $-\mathrm{d}U/\mathrm{d}r$ khi giữ nguyên các hướng, nên nó giảm theo $1/r^4$, nhanh hơn trường một bậc.

::: figure fig:mpl-pairs {fig=e4-02-pairs width=1}
Hai lưỡng cực bằng nhau cách nhau $r$, với năng lượng của mỗi cặp tính theo đơn vị $p^2/4\pi\varepsilon_0r^3$. (a) Thẳng hàng, đầu nối đuôi: $-2$, hút nhau. (b) Thẳng hàng, đầu đối đầu: $+2$, đẩy nhau. (c) Cạnh nhau, cùng chiều: $+1$, đẩy nhau. (d) Cạnh nhau, ngược chiều: $-1$, hút nhau. Hai đĩa ở phần mở đầu nằm như ở (d).
:::

Hai nam châm trên mặt bàn tự tìm tới cách đặt có năng lượng thấp nhất. Hai thanh nam châm đặt nối tiếp nhau xếp thành hàng, đầu nối đuôi. Hai đĩa đặt cạnh nhau quay sao cho một đĩa có cực bắc hướng lên và đĩa kia có cực nam hướng lên, như ở phần mở đầu. Trong một tinh thể gồm các phân tử có lưỡng cực, như nước đá, cũng năng lượng ấy, cộng trên nhiều phân tử lân cận, góp phần quyết định cách các phân tử xếp chồng lên nhau.

::: example ex:mpl-snap (Vì sao hai đĩa sập vào nhau)
Hai đĩa ở phần mở đầu nằm cạnh nhau, một đĩa cực bắc hướng lên và một đĩa cực nam hướng lên, hai tâm cách nhau \qty{2}{cm}. Mỗi đĩa có mômen $m = \qty{0.244}{A.m^2}$ (@ex:mpl-disc-moment). Tìm lực hút giữa chúng, và so sánh lực ấy với trọng lượng của một đĩa, biết khối lượng riêng $\rho = \qty{7500}{kg/m^3}$ và thể tích $V = \qty{2.36e-7}{m^3}$.

*Ước lượng.* Trường của một đĩa tại chỗ đĩa kia cỡ $\mu_0m/4\pi r^3 = \qty{1e-7}{T.m/A} \times \qty{0.24}{A.m^2}/\qty{8e-6}{m^3} = \qty{3e-3}{T}$. Năng lượng $mB$ cỡ \qty{7e-4}{J}, và trên quãng đường \qty{2}{cm}, năng lượng ấy ứng với một lực cỡ vài phần trăm niutơn.

*Lời giải.* Khi đặt cạnh nhau và ngược chiều, $U = -\mu_0m^2/4\pi r^3$, và lực hút bằng $-\mathrm{d}U/\mathrm{d}r$. Với $r = \qty{0.02}{m}$,
$$ F = \frac{3\mu_0m^2}{4\pi r^4} = \qty{0.112}{N} . $$
Trọng lượng của một đĩa là $W = \rho Vg = \qty{0.0174}{N}$, nên lực hút bằng 6,4 lần trọng lượng. Lực hút bằng trọng lượng khi $r^4 = 3\mu_0m^2/4\pi W$, tức ở $r = \qty{0.032}{m}$.

*Kiểm tra.* Lực giảm theo $1/r^4$, nên ở \qty{1}{cm} nó lớn gấp 16 lần, tức \qty{1.8}{N}, bằng trọng lượng của một túi đường \qty{180}{g}. Khi hai đĩa gần nhau hơn khoảng hai lần đường kính, công thức lưỡng cực chỉ còn là một chỉ dẫn, và lực hút thật lúc hai đĩa chạm nhau còn lớn hơn nữa. Vì thế hai đĩa nhảy vào nhau từ cách vài xentimét và kẹp vào ngón tay nào chắn giữa đường.
:::

## Hấp dẫn cũng có các mômen

Thế hấp dẫn có cùng chuỗi với thế của điện tích, với khối lượng riêng thay cho mật độ điện tích và $-G$ thay cho $1/4\pi\varepsilon_0$. Có một điểm khác. Khối lượng không bao giờ âm, nên mômen lưỡng cực của nó đối với khối tâm bằng không, theo chính định nghĩa của khối tâm. Chuỗi đi thẳng từ đơn cực tới tứ cực:
$$ \Phi = -G\left(\frac{M}{r} + \frac{Q_{ij}\,x_ix_j}{2r^5} + \cdots\right) , \qquad Q_{ij} = \int\rho\left(3x_ix_j - r^2\delta_{ij}\right)\mathrm{d}V . $$ {#eq:mpl-gravity}
Trái Đất quay quanh $z$ và bị dẹt ở hai cực. Các mômen quán tính của nó là $C$ đối với trục quay và $A$ đối với một đường thẳng bất kì nằm trong mặt phẳng xích đạo. Nhờ tính đối xứng, $\int\rho x^2\,\mathrm{d}V = \int\rho y^2\,\mathrm{d}V = C/2$ và $\int\rho z^2\,\mathrm{d}V = A - C/2$. Vậy
$$ Q_{zz} = \int\rho\left(2z^2 - x^2 - y^2\right)\mathrm{d}V = -2(C - A) . $$
Trái Đất dẹt có $C > A$ và $Q_{zz} < 0$, giống các hạt nhân dạng dẹt ở @sec:mpl-quadrupole. F4 đã viết cùng số hạng này với $J_2 = (C - A)/MR^2$ và dùng nó để làm quay quỹ đạo của các vệ tinh (@eq:lgd-j2).

## Thủy triều

Mặt Trăng, có khối lượng $M'$ và ở khoảng cách $d$, kéo từng phần của Trái Đất. Khai triển thế của nó quanh tâm Trái Đất. Số hạng biến thiên đầu tiên là một trường đều $GM'/d^2$ hướng về Mặt Trăng, bằng \qty{3.32e-5}{m/s^2}. Trường này kéo mọi phần của Trái Đất như nhau, nên Trái Đất rơi quanh khối tâm chung, và một vật trên Trái Đất không cảm nhận được nó. Phần còn lại là gradien của trường, tức trường thủy triều. Ở khoảng cách $R$ tính từ tâm Trái Đất, trên đường thẳng tới Mặt Trăng, trường này bằng $2GM'R/d^3$, hướng ra xa tâm ở cả hai phía. Theo phương vuông góc với đường thẳng đó, nó bằng $GM'R/d^3$, hướng vào trong (@fig:mpl-tide). Dạng này là trường của một tứ cực, tức các đạo hàm bậc hai của thế của Mặt Trăng. Ở mặt đất, nó bằng \qty{1.10e-6}{m/s^2} dọc theo đường thẳng, bằng một phần ba mươi trường kéo đều.

::: figure fig:mpl-tide {fig=e4-02-tide width=1}
Trường thủy triều của Mặt Trăng trên Trái Đất, nhìn từ phía trên cực. (a) Lực kéo của Mặt Trăng tại các điểm của Trái Đất (mũi tên màu xám), mạnh hơn ở phía gần, với Mặt Trăng được vẽ gần hơn thực tế rất nhiều. (b) Như (a), nhưng đã trừ đi lực kéo tại tâm: đó là trường thủy triều, hướng ra ngoài dọc theo đường thẳng tới Mặt Trăng ở cả hai phía và hướng vào trong theo phương vuông góc. Đại dương bị kéo dài được vẽ phóng đại rất nhiều (màu nhấn). Trái Đất quay bên dưới hai chỗ phình, và một bờ biển gặp hai lần nước lớn trong mỗi vòng quay.
:::

Trường thủy triều kéo dài các đại dương dọc theo đường thẳng tới Mặt Trăng thành hai chỗ phình. Trái Đất quay bên dưới chúng mỗi ngày một vòng trong khi Mặt Trăng tiếp tục di chuyển, nên phần lớn các bờ biển có hai lần nước lớn trong khoảng 24 giờ 50 phút. Mặt Trời cũng tạo ra một trường thủy triều, \qty{5.05e-7}{m/s^2}, bằng 0,46 lần trường của Mặt Trăng. Khối lượng của Mặt Trời lớn hơn nhiều, nhưng nó ở xa hơn nhiều, và trường thủy triều giảm theo $1/d^3$. Vào lúc trăng non và trăng tròn, hai trường cùng phương và thủy triều lớn; vào lúc trăng thượng huyền và hạ huyền, chúng vuông góc với nhau và thủy triều nhỏ.

## Trục quay của Trái Đất

Chỗ phình ở xích đạo là một tứ cực, và Mặt Trời cùng Mặt Trăng kéo nó. Trong @eq:mpl-energy-series, viết thế năng hấp dẫn, với $\Phi$ thay cho $V_\mathrm{e}$ và khối lượng thay cho điện tích. Phần đều làm cả Trái Đất chuyển động, và số hạng tiếp theo là $\tfrac{1}{6}Q_{ij}\,\partial_i\partial_j\Phi$. Một khối lượng $M'$ ở khoảng cách $d$ theo hướng $\hat{\mathbf{d}}$ có $\partial_i\partial_j\Phi = -GM'(3\hat{d}_i\hat{d}_j - \delta_{ij})/d^3$ tại tâm Trái Đất. Vết của $Q_{ij}$ bằng không, nên $\delta_{ij}$ không còn đóng góp, và với một tenxơ trục, $Q_{ij}\hat{d}_i\hat{d}_j = Q_{zz}P_2(\cos\beta)$, với $\beta$ là góc giữa trục và $\hat{\mathbf{d}}$. Năng lượng là
$$ U = -\frac{GM'\,Q_{zz}}{2d^3}\,P_2(\cos\beta) = \frac{GM'(C - A)}{d^3}\,P_2(\cos\beta) . $$
Năng lượng thấp nhất ở $\beta = 90°$, khi chỗ phình hướng về phía thiên thể. Vậy Mặt Trời tìm cách quay xích đạo về trùng với mặt phẳng quỹ đạo, với mômen lực $-\partial U/\partial\beta = 3GM'(C - A)\sin\beta\cos\beta/d^3$. Trong một năm, Mặt Trời đi một vòng trong mặt phẳng quỹ đạo, còn trục Trái Đất vẫn nghiêng so với pháp tuyến của mặt phẳng đó một góc $\varepsilon = \qty{23.44}{°}$. Mômen lực trung bình là $\tfrac{3}{2}(GM'/d^3)(C - A)\sin\varepsilon\cos\varepsilon$, và nó hướng dọc theo giao tuyến của mặt phẳng xích đạo với mặt phẳng quỹ đạo.

Trái Đất đang quay không bị lật dưới tác dụng của mômen lực này. Giống một con quay (@fig:mpl-precession), mômen động lượng $C\omega$ dọc theo trục của nó quay quanh pháp tuyến của quỹ đạo, với tốc độ làm cho $\mathrm{d}\mathbf{L}/\mathrm{d}t$ bằng mômen lực:
$$ \Omega_\mathrm{p} = \frac{\text{mômen lực}}{C\omega\sin\varepsilon} = \frac{3}{2}\,\frac{GM'}{d^3}\,\frac{C - A}{C}\,\frac{\cos\varepsilon}{\omega} . $$ {#eq:mpl-precession}
Các điểm mà xích đạo cắt đường đi của Mặt Trời, tức các điểm phân, quay theo trục, nên chuyển động quay này được gọi là tuế sai của các điểm phân.

::: figure fig:mpl-precession {fig=e4-02-precession width=1}
Tuế sai của các điểm phân. (a) Trái Đất với chỗ phình được vẽ phóng đại rất nhiều và Mặt Trời được vẽ gần hơn thực tế rất nhiều, nghiêng một góc $\varepsilon$ so với pháp tuyến của quỹ đạo. Mặt Trời kéo nửa gần của chỗ phình mạnh hơn, và mômen lực tìm cách quay xích đạo về trùng với mặt phẳng quỹ đạo. (b) Mômen động lượng $C\omega$ quay quanh pháp tuyến của quỹ đạo trên một mặt nón có nửa góc ở đỉnh bằng $\varepsilon$, mỗi vòng mất khoảng 25 800 năm.
:::

::: example ex:mpl-equinoxes (Tuế sai của các điểm phân)
Tìm tốc độ theo @eq:mpl-precession do Mặt Trời gây ra, rồi do Mặt Trăng gây ra, tính bằng giây cung mỗi năm. Trái Đất có $(C - A)/C = H = 3{,}273795 \times 10^{-3}$ và quay với $\omega = \qty{7.292115e-5}{rad/s}$ [@petit2010], với $\varepsilon = \qty{23.44}{°}$. Với Mặt Trời, $GM'/d^3 = n^2$, trong đó $n = \qty{1.991e-7}{rad/s}$ là tốc độ góc trên quỹ đạo. Với Mặt Trăng, $GM' = \qty{4.903e12}{m^3/s^2}$ và $d = \qty{3.844e8}{m}$.

*Ước lượng.* Tốc độ cỡ $n^2H/\omega = \qty{4e-14}{s^{-2}} \times 0{,}003 / \qty{7e-5}{rad/s} \approx \qty{2e-12}{rad/s}$. Một năm là \qty{3e7}{s}, nên con số đó cỡ $6 \times 10^{-5}$ radian mỗi năm, khoảng mười giây cung.

*Lời giải.* Với Mặt Trời,
$$ \Omega_\mathrm{p} = \frac{3n^2H\cos\varepsilon}{2\omega} = \qty{2.449e-12}{rad/s} . $$
Trong một năm dài \qty{3.156e7}{s}, con số đó là \qty{7.73e-5}{rad}, tức 15,9 giây cung. Với Mặt Trăng, $GM'/d^3 = \qty{8.632e-14}{s^{-2}}$, bằng 2,18 lần $n^2$. Mặt Trăng nhỏ, nhưng nó ở gần. Tốc độ do nó gây ra bằng 2,18 lần tốc độ do Mặt Trời gây ra, tức 34,7 giây cung mỗi năm. Quỹ đạo của Mặt Trăng nghiêng \qty{5.1}{°} so với quỹ đạo của Trái Đất, làm phần của nó giảm 1,2 %, và quỹ đạo ấy không hẳn là một đường tròn, làm phần ấy tăng 0,5 %, còn 34,5 giây cung. Cộng lại, hai thiên thể cho 50,4 giây cung mỗi năm.

*Kiểm tra.* Tuế sai đo được là 50,29 giây cung mỗi năm [@capitaine2003], và lực kéo của các hành tinh giải thích một phần mười giây cung trong độ chênh lệch. Một vòng trọn 1 296 000 giây cung mất khoảng 25 800 năm. Hipparchus đã phát hiện sự dịch chuyển của các ngôi sao so với các điểm phân cách đây khoảng 2100 năm, một độ dịch khoảng hai độ. Ông tìm ra nó bằng cách so các vị trí ông đo với vị trí do các nhà thiên văn 150 năm trước ông ghi lại.
:::

::: check chk:mpl-interaction
1. Một la bàn đặt ở \qty{20}{cm} về phía chính đông của một nam châm đĩa có $m = \qty{0.244}{A.m^2}$, ở cùng độ cao với đĩa, tại nơi Trái Đất có từ trường nằm ngang \qty{40}{\micro T}. Đĩa nằm phẳng với cực bắc hướng lên. Kim la bàn có quay không? Nó quay bao nhiêu nếu đĩa dựng đứng trên mép với cực bắc hướng về phía đông?
2. Hai phân tử nước, mỗi phân tử có $p = \qty{6.2e-30}{C.m}$, cách nhau \qty{0.3}{nm}, thẳng hàng và đầu nối đuôi. Tìm năng lượng của chúng từ @eq:mpl-two-dipoles và so sánh với $k_\mathrm{B}T$ ở \qty{300}{K}.
3. Mặt Trăng kéo chỗ phình của Trái Đất mạnh hơn Mặt Trời. Tuế sai sẽ nhanh hơn hay chậm hơn nếu Trái Đất quay nhanh gấp đôi, với cùng chỗ phình?
:::
