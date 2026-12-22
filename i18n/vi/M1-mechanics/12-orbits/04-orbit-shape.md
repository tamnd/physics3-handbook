---
title: Hình dạng của quỹ đạo
source: content/M1-mechanics/12-orbits/04-orbit-shape.md
source_hash: "ed6f8dbe"
translator: agent:m1ch12
reviewed_by: ""
---

Hãy vẽ hai đường tròn cùng tâm, rồi vẽ một đường đi chạm mỗi đường tròn một lần trong mỗi vòng. Hình quả trứng làm được điều đó. Elip cũng được, và cả một hình bầu dục chưa ai đặt tên cũng được. Thế năng hiệu dụng cho bạn hai đường tròn, nhưng không cho hình dạng của đường đi ở giữa. Để có hình dạng, ta cần $r$ là hàm của góc $\theta$, không phải của thời gian. Một phép đổi biến biến phương trình xuyên tâm thành phương trình của một dao động tử, mà bạn đã biết cách giải. Nghiệm là một đường conic có tâm lực ở một tiêu điểm. Đó là định luật 1 Kepler.

## Phương trình Binet {#sec:binet}

Hai bước làm đơn giản phương trình xuyên tâm của @eq:polar-newton. Thứ nhất, dùng $\theta$ thay cho $t$ làm biến, với quy tắc đạo hàm của hàm hợp $\mathrm{d}/\mathrm{d}t = \dot\theta\,\mathrm{d}/\mathrm{d}\theta$ và $\dot\theta = L/(mr^2)$. Thứ hai, dùng $u = 1/r$ thay cho $r$. Bước thứ hai trông có vẻ lạ, nhưng nó làm lực hấp dẫn, $-GMm u^2$, triệt tiêu với thừa số $u^2$ mà quy tắc đạo hàm của hàm hợp đưa vào.

::: derivation der:binet-equation (Phương trình Binet) {lean="none: physics3-lean does not state the Binet equation; the orbit is tied through der:kepler-first-law"}
Với $r = 1/u$ và $\dot\theta = Lu^2/m$, tốc độ xuyên tâm là
$$ \dot r = -\frac{1}{u^2}\,\frac{\mathrm{d}u}{\mathrm{d}\theta}\,\dot\theta = -\frac{L}{m}\,\frac{\mathrm{d}u}{\mathrm{d}\theta}. $$
Lấy đạo hàm theo thời gian một lần nữa:
$$ \ddot r = -\frac{L}{m}\,\frac{\mathrm{d}^2u}{\mathrm{d}\theta^2}\,\dot\theta = -\frac{L^2u^2}{m^2}\,\frac{\mathrm{d}^2u}{\mathrm{d}\theta^2}. $$
Số hạng hướng tâm là $r\dot\theta^2 = L^2u^3/m^2$. Thay cả hai vào phương trình xuyên tâm $m(\ddot r - r\dot\theta^2) = F(r)$ của @eq:polar-newton, với $F = -GMm u^2$ cho lực hấp dẫn:
$$ -\frac{L^2u^2}{m}\left( \frac{\mathrm{d}^2u}{\mathrm{d}\theta^2} + u \right) = -GMm\,u^2. $$
Chia cho $-L^2u^2/m$:
$$ \frac{\mathrm{d}^2u}{\mathrm{d}\theta^2} + u = \frac{GMm^2}{L^2}. $$ {#eq:binet}
:::

@eq:binet là **phương trình Binet** cho lực hấp dẫn. Nó tuyến tính, và vế phải của nó là một hằng số. Đó là phương trình của một vật gắn vào lò xo có thêm một lực không đổi, như ở Chương 4, với $\theta$ thay cho thời gian và tần số góc bằng 1. Lực không đổi dời tâm dao động từ $u = 0$ đến $u = GMm^2/L^2$. Với một lực xuyên tâm khác $F(r)$, cũng các bước ấy cho $u'' + u = -m F(1/u)/(L^2u^2)$. Chỉ với định luật nghịch đảo bình phương thì vế phải mới là một hằng số. @fig:binet-substitution vẽ nghiệm theo biến $u$ và trong mặt phẳng.

::: figure fig:binet-substitution {fig=m1-12-binet-substitution width=0.9 alt="Hai hình. Bên trái: đồ thị u theo theta từ 0 đến 2 pi, một sóng côsin quanh một đường nét đứt ở 1/p, cao nhất tại theta = 0 và 2 pi và thấp nhất tại pi. Bên phải: elip tương ứng có tiêu điểm ở gốc tọa độ, điểm gần nhất ở bên phải tại theta = 0 và điểm xa nhất ở bên trái tại theta = pi."}
Quỹ đạo theo biến $u = 1/r$. (a) $u$ theo $\theta$ với $e = 0{,}5$: một hàm côsin chu kì $2\pi$ quanh giá trị trung bình $1/p$, nghiệm của $u'' + u = 1/p$. (b) Cũng quỹ đạo đó trong mặt phẳng. Chỗ $u$ lớn nhất thì $r$ nhỏ nhất: điểm cận tâm ở $\theta = 0$ và điểm viễn tâm ở $\theta = \pi$.
:::

## Quỹ đạo là một đường conic {#sec:conic}

::: derivation der:kepler-first-law (Phương trình quỹ đạo)
Đặt $1/p = GMm^2/L^2$. Nghiệm tổng quát của $u'' + u = 1/p$ là một nghiệm riêng, hằng số $1/p$, cộng với nghiệm tổng quát của $u'' + u = 0$, là $C\cos(\theta - \varpi)$ với hai hằng số $C$ và $\varpi$ (math3:N4, Chương 2). Chọn dấu của $C$ sao cho $C \ge 0$, và viết $C = e/p$. Khi đó $u = (1 + e\cos(\theta - \varpi))/p$, hay
$$ r\left( 1 + e\cos(\theta - \varpi) \right) = p, \qquad p = \frac{L^2}{GMm^2}. $$ {#eq:orbit}
:::

So sánh @eq:orbit với @eq:ellipse-polar. Chúng là cùng một đường cong, với góc được đo từ hướng $\varpi$. Với $e < 1$, quỹ đạo là một elip có tâm lực ở một tiêu điểm, với [tham số tiêu]{.idx} $p$ và tâm sai $e$. Điểm cận tâm nằm theo hướng $\theta = \varpi$, nơi côsin bằng 1. Vậy các quỹ đạo liên kết của bài toán Kepler là những elip có Mặt Trời ở một tiêu điểm. Đó là định luật 1 Kepler, @law:kepler-first, giờ được suy ra từ định luật 2 Newton và định luật vạn vật hấp dẫn.

Trong ba hằng số, $p$ chỉ do động lượng góc quyết định. Hai hằng số còn lại, $e$ và $\varpi$, do điều kiện ban đầu quyết định: $e$ quyết định hình dạng, còn $\varpi$ xoay quỹ đạo trong mặt phẳng của nó.

::: lean der:kepler-first-law
Lean kiểm tra @eq:orbit cho một đơn vị khối lượng, dưới dạng $r(1 + e\cos(\theta - \varpi)) = h^2/\mu$ với $h = L/m$ và $\mu = G(M + m)$. Nó không đi qua phương trình Binet. Nó lấy $e$ và $\varpi$ là độ lớn và hướng của vectơ tâm sai của @der:eccentricity-vector, và suy ra phương trình từ tính không đổi của vectơ đó, theo con đường của phép suy luận tiếp theo. Chuyển động được giả thiết là nằm trong một mặt phẳng, và vật không bao giờ ở tại tâm.
:::

Có một cách thứ hai để tìm quỹ đạo, hoàn toàn không cần phương trình vi phân. Quỹ đạo liên kết khép kín, nên điểm cận tâm luôn nằm theo cùng một hướng. Điều đó gợi ý rằng còn một vectơ bảo toàn nữa, hướng về điểm cận tâm.

::: derivation der:eccentricity-vector (Vectơ tâm sai không đổi)
Định nghĩa vectơ
$$ \mathbf{e} = \frac{\mathbf{v} \times \mathbf{L}}{GMm} - \hat{\mathbf{r}}. $$ {#eq:eccentricity-vector}
$\mathbf{L}$ không đổi, nên $\mathrm{d}(\mathbf{v} \times \mathbf{L})/\mathrm{d}t = \dot{\mathbf{v}} \times \mathbf{L}$. Với @eq:kepler-force và $\mathbf{L} = m\,\mathbf{r} \times \mathbf{v}$,
$$ \dot{\mathbf{v}} \times \mathbf{L} = -\frac{GMm}{r^3}\,\mathbf{r} \times (\mathbf{r} \times \mathbf{v}) = -\frac{GMm}{r^3}\left( (\mathbf{r} \cdot \mathbf{v})\,\mathbf{r} - r^2\,\mathbf{v} \right) = GMm\left( \frac{\mathbf{v}}{r} - \frac{\dot r\,\mathbf{r}}{r^2} \right). $$
Biểu thức trong ngoặc ở vế phải là đạo hàm của $\hat{\mathbf{r}} = \mathbf{r}/r$. Vậy $\mathrm{d}(\mathbf{v} \times \mathbf{L})/\mathrm{d}t = GMm\,\mathrm{d}\hat{\mathbf{r}}/\mathrm{d}t$, và $\mathrm{d}\mathbf{e}/\mathrm{d}t = \mathbf{0}$.
:::

Các sách khác dùng vectơ $GMm^2\,\mathbf{e}$ và gọi nó là [vectơ Laplace-Runge-Lenz]{.idx}. Nó nằm trong mặt phẳng quỹ đạo. Bây giờ lấy tích vô hướng của $\mathbf{r}$ với @eq:eccentricity-vector. Ở vế trái, $\mathbf{r} \cdot \mathbf{e} = re\cos(\theta - \varpi)$, trong đó $\varpi$ là hướng của $\mathbf{e}$. Ở vế phải, $\mathbf{r} \cdot (\mathbf{v} \times \mathbf{L}) = (\mathbf{r} \times \mathbf{v}) \cdot \mathbf{L} = L^2/m$, và $\mathbf{r} \cdot \hat{\mathbf{r}} = r$. Vậy $re\cos(\theta - \varpi) = L^2/(GMm^2) - r$, lại chính là @eq:orbit. Độ lớn của $\mathbf{e}$ là tâm sai, và hướng của nó là hướng của điểm cận tâm. Một lực không đúng bằng $1/r^2$ vẫn giữ $\mathbf{L}$ không đổi nhưng làm $\mathbf{e}$ quay chậm: quỹ đạo [tuế sai]{.idx key="tuế sai!của một quỹ đạo"}, như trên @fig:precession.

::: figure fig:precession {fig=m1-12-precession width=1 alt="Hai hình. Bên trái: đường đi của một vật quanh Mặt Trời S trong 12 vòng quỹ đạo. Mỗi vòng gần như một elip, nhưng mỗi vòng quay đi một chút so với vòng trước, nên đường đi tạo thành một hình hoa hồng, và các chấm của 13 điểm cận nhật nằm trên một cung quay 112 độ. Bên phải: góc của điểm cận nhật theo số thứ tự của vòng. Các chấm của mô phỏng nằm trên một đường thẳng từ 0 đến 112 độ, đường của quỹ đạo chính xác, cho 9,35 độ mỗi vòng."}
Một quỹ đạo không khép kín. Lực là lực tỉ lệ nghịch với bình phương khoảng cách cộng với một lực phụ nhỏ giảm theo $1/r^3$. Quỹ đạo có $e = 0{,}5$, và lực phụ bằng 5 phần trăm lực chính tại khoảng cách $L^2/(GMm^2)$ (chương trình sims/M1/precession). (a) Mười hai vòng: mỗi vòng gần như một elip, nhưng điểm cận nhật quay, và 13 điểm cận nhật nằm trên một cung $112^\circ$. (b) Góc của điểm cận nhật theo số thứ tự $n$ của vòng. Các chấm của mô phỏng nằm trên đường chính xác, tăng $360^\circ(1/0{,}974\,68 - 1) = 9{,}35^\circ$ mỗi vòng.
:::

## Elip, parabol và hypebol {#sec:conic-kinds}

@eq:orbit cho phép mọi $e \ge 0$. Với $e < 1$, mẫu số $1 + e\cos(\theta - \varpi)$ dương với mọi góc, và đường cong khép kín. Với $e \ge 1$, nó bằng không tại những góc có $\cos(\theta - \varpi) = -1/e$, và tại đó $r$ tiến ra vô cùng. Mỗi nghiệm của bài toán Kepler là một **quỹ đạo conic**: một đường tròn ($e = 0$), một elip ($0 < e < 1$), một parabol ($e = 1$) hoặc một nhánh của hypebol ($e > 1$), luôn có tâm lực ở một tiêu điểm. @fig:conic-family vẽ mỗi loại một đường với cùng $p$, tức là với cùng động lượng góc.

::: figure fig:conic-family {fig=m1-12-conic-family width=0.85 interactive=conic-family alt="Năm đường cong quanh một chấm, tiêu điểm: một đường tròn, hai elip vươn ngày càng xa về bên trái, một parabol mở, và một nhánh hypebol mở rộng hơn. Tất cả đều đi qua hai điểm ngay phía trên và phía dưới tiêu điểm, ở khoảng cách p."}
Các quỹ đạo $r = p/(1 + e\cos\theta)$ có cùng $p$ và tiêu điểm $F$: đường tròn $e = 0$, các elip $e = 0{,}5$ và $e = 0{,}8$, parabol $e = 1$ và hypebol $e = 1{,}5$. Tất cả đều đi qua hai điểm cách $F$ một khoảng $p$ ở phía trên và phía dưới. Trên trang web, bạn chọn $e$ bằng một thanh trượt và quan sát quỹ đạo chuyển qua cả bốn loại.
:::

Cắt một mặt nón bằng một mặt phẳng như trong @fig:conic-sections, bạn được bốn đường cong này. Người Hi Lạp nghiên cứu chúng như những giao tuyến như thế, và đó là nguồn gốc của tên gọi conic. Apollonius viết một cuốn sách về chúng vào khoảng năm 200 trước Công nguyên. Mười tám thế kỉ sau, người ta thấy chúng chính là quỹ đạo của các hành tinh và sao chổi.

::: figure fig:conic-sections {fig=m1-12-conic-sections width=1.0 alt="Bốn hình vẽ cùng một mặt nón kép, hai mặt nón nối với nhau đỉnh chạm đỉnh. Trong mỗi hình, một mặt phẳng cắt mặt nón. Một mặt phẳng nằm ngang cho một đường tròn, một mặt phẳng nghiêng cho một elip, một mặt phẳng dốc bằng sườn của mặt nón cho một parabol, và một mặt phẳng thẳng đứng cho một hypebol có một phần trên nửa nón trên và một phần trên nửa nón dưới."}
Bốn đường conic là giao tuyến của một mặt nón kép với một mặt phẳng. (a) Một mặt phẳng vuông góc với trục cho một đường tròn. (b) Một mặt phẳng nghiêng ít hơn đường sinh của mặt nón cho một elip. (c) Một mặt phẳng song song với một đường sinh cho một parabol. (d) Một mặt phẳng dốc hơn cắt cả hai nửa của mặt nón và cho hai nhánh của một hypebol.
:::

Một vật đi theo loại nào trong bốn loại? Theo Mục 12.3, năng lượng quyết định vật có bị giữ lại hay không. Vậy $e$ phải phụ thuộc vào $E$.

::: derivation der:eccentricity-energy (Tâm sai từ năng lượng và động lượng góc)
Tại điểm cận tâm, $r_p = p/(1 + e)$ và vận tốc vuông góc với bán kính, nên $\dot r = 0$ và $E = U_\text{eff}(r_p)$. Với $L^2/m = GMm\,p$ từ @eq:orbit,
$$ E = \frac{L^2}{2mr_p^2} - \frac{GMm}{r_p} = \frac{GMm}{2p}\left( (1 + e)^2 - 2(1 + e) \right) = \frac{GMm}{2p}\left( e^2 - 1 \right). $$
Giải ra $e^2$ và thay lại $p = L^2/(GMm^2)$:
$$ e^2 = 1 + \frac{2EL^2}{G^2M^2m^3}. $$ {#eq:eccentricity-energy}
:::

Vậy $e < 1$ khi $E < 0$, $e = 1$ khi $E = 0$, và $e > 1$ khi $E > 0$, như @fig:e-from-energy cho thấy. Các quỹ đạo liên kết của Mục 12.3 là các elip, còn các [quỹ đạo không liên kết]{.idx key="quỹ đạo!không liên kết"} là các parabol và hypebol. Năng lượng nhỏ nhất với một $L$ cho trước là $E_\text{min} = -G^2M^2m^3/(2L^2)$, ứng với $e = 0$: đường tròn của @eq:circular-radius.

::: figure fig:e-from-energy {fig=m1-12-e-from-energy width=0.6 alt="Đồ thị tâm sai theo năng lượng. Nó bắt đầu từ không ở năng lượng nhỏ nhất, tăng đến một ở năng lượng bằng không và tiếp tục tăng lên trên một. Dưới một các quỹ đạo là elip, tại một là parabol, trên một là hypebol."}
Tâm sai theo năng lượng với một giá trị của động lượng góc, $e = \sqrt{1 + E/\lvert E_\text{min}\rvert}$. Đường tròn ở $E = E_\text{min}$. Các elip lấp đầy khoảng $E_\text{min} < E < 0$, parabol ở $E = 0$, và các hypebol có $E > 0$.
:::

Các sao chổi cho thấy toàn bộ khoảng giá trị này. [Sao chổi Halley]{.idx key="sao chổi!Halley"} có $e = 0{,}968$: nó vào gần Mặt Trời đến $q = 0{,}575\ \mathrm{au}$, bên trong quỹ đạo của Sao Kim, và ra xa đến $Q = 35{,}3\ \mathrm{au}$, bên ngoài Sao Hải Vương [@sbdb2026]. @fig:halley vẽ quỹ đạo của nó theo đúng tỉ lệ. Thiên thể 1I/'Oumuamua, được phát hiện năm 2017, có $e = 1{,}20$: nó đến từ bên ngoài Hệ Mặt Trời, đi qua Mặt Trời một lần trên một hypebol, rồi rời đi.

::: figure fig:halley {fig=m1-12-halley width=0.85 alt="Một elip dài và hẹp, trải từ hơi bên trong quỹ đạo của Trái Đất, ở bên phải, đến bên ngoài quỹ đạo của Sao Hải Vương, ở bên trái. Các đường tròn cho quỹ đạo của Trái Đất, Sao Hỏa, Sao Mộc, Sao Thổ, Sao Thiên Vương và Sao Hải Vương có tâm tại Mặt Trời, gần đầu bên phải của elip."}
Quỹ đạo của sao chổi 1P/Halley, $e = 0{,}968$, từ các yếu tố quỹ đạo của Cơ sở dữ liệu Thiên thể nhỏ của JPL [@sbdb2026], cùng với quỹ đạo của các hành tinh từ Trái Đất đến Sao Hải Vương để so sánh kích thước. Khoảng cách cận nhật là $q = 0{,}575\ \mathrm{au}$ và khoảng cách viễn nhật là $Q = 35{,}3\ \mathrm{au}$. Quỹ đạo của Halley nghiêng $162^\circ$ so với mặt phẳng quỹ đạo của Trái Đất, nên hình vẽ thể hiện đúng kích thước, nhưng không thể hiện đúng các chỗ giao nhau.
:::

## Phóng vào quỹ đạo {#sec:launch}

Newton tưởng tượng một khẩu đại bác trên ngọn núi cao bắn theo phương ngang, mỗi phát một mạnh hơn, cho đến khi viên đạn không rơi xuống đất nữa. Giờ đây bạn tính được từng phát bắn. Đặt một vật ở khoảng cách $r_0$ tính từ tâm và phóng nó vuông góc với bán kính với tốc độ $k v_c$. Ở đây $v_c = \sqrt{GM/r_0}$ là tốc độ quỹ đạo tròn của @eq:circular-speed, và số $k$ cho biết tốc độ phóng bằng bao nhiêu lần tốc độ quỹ đạo tròn. Động lượng góc là $L = m r_0 k v_c$, nên $p = L^2/(GMm^2) = k^2r_0$. Năng lượng là $E = \tfrac12 m k^2 v_c^2 - GMm/r_0 = (GMm/r_0)(k^2/2 - 1)$. Khi đó @eq:eccentricity-energy cho $e^2 = 1 + (k^2 - 2)k^2 = (k^2 - 1)^2$, và do đó
$$ e = \lvert k^2 - 1 \rvert, \qquad a = \frac{p}{1 - e^2} = \frac{r_0}{2 - k^2}. $$ {#eq:launch-orbit}
Với $k < 1$, điểm phóng là điểm viễn tâm, và vật rơi vào bên trong đường tròn. Với $k = 1$, quỹ đạo là đường tròn. Với $1 < k < \sqrt2$, điểm phóng là điểm cận tâm, và elip vươn ra xa ở phía bên kia. Tại $k = \sqrt2$, tức là với tốc độ phóng $\sqrt2\,v_c$, năng lượng bằng không và quỹ đạo là một parabol: đây là tốc độ thoát của Chương 11. @fig:launch-family vẽ năm lần phóng.

::: figure fig:launch-family {fig=m1-12-launch-family width=0.75 interactive=orbit-launch alt="Năm quỹ đạo cùng đi qua một điểm phóng ở phía trên một chấm ở tâm, nơi vận tốc nằm ngang. Lần phóng chậm nhất cho một elip nhỏ đi xuống gần tâm, tốc độ quỹ đạo tròn cho một đường tròn, các lần phóng nhanh hơn cho các elip lớn hơn vươn xa xuống dưới tâm, và một đường cong mở nét đứt là parabol thoát ở tốc độ bằng căn bậc hai của hai nhân tốc độ quỹ đạo tròn."}
Các quỹ đạo được phóng theo phương ngang tại khoảng cách $r_0$ tính từ tâm với tốc độ $k v_c$, với $k = 0{,}7$, 0,85, 1, 1,15 và 1,25. Đường đậm là đường tròn, $k = 1$. Đường nét đứt là parabol $k = \sqrt2$, tốc độ thoát nhỏ nhất. Trên trang web, một thanh trượt chọn $k$ từ 0,5 đến 1,5, và các ô hiển thị cho $e = \lvert k^2 - 1\rvert$, $a = r_0/(2 - k^2)$ và chu kì $T$.
:::

::: example ex:launch-orbit (Một vệ tinh được phóng quá nhanh)
Tầng trên của một tên lửa đưa một vệ tinh đến độ cao 300 km so với mặt đất, chuyển động theo phương ngang với tốc độ 8,5 km/s. Tìm tâm sai của quỹ đạo, độ cao của điểm viễn tâm và chu kì của nó. Dùng $GM_\oplus = \const{GM_E}$ và $R_\oplus = \const[5]{R_E}$.

Khoảng cách phóng là $r_0 = 6678{,}1\ \mathrm{km}$, và tốc độ quỹ đạo tròn ở đó là $v_c = \sqrt{GM_\oplus/r_0} = 7{,}7258\ \mathrm{km/s}$. Vậy $k = 8{,}5/7{,}7258 = 1{,}1002$ và $k^2 = 1{,}2105$. Theo @eq:launch-orbit, $e = k^2 - 1 = 0{,}2105$ và $a = r_0/(2 - k^2) = 6678{,}1\ \mathrm{km}/0{,}789\,53 = 8458\ \mathrm{km}$. Điểm phóng là điểm cận tâm. Điểm viễn tâm ở $r_a = a(1 + e) = 10\,238\ \mathrm{km}$, tức là ở độ cao 3860 km so với mặt đất. Thay $r$ bằng $a$ trong @law:kepler-third-circular, chu kì là $T = 2\pi\sqrt{a^3/GM_\oplus} = 7741\ \mathrm{s} = 129{,}0\ \mathrm{min}$, so với 90,5 phút của quỹ đạo tròn ở độ cao 300 km. Vậy tốc độ thừa mười phần trăm nâng phía xa của quỹ đạo lên hơn 3500 km.
:::

::: check chk:orbit-shape
1. Chứng tỏ bằng cách thay vào rằng $u = (1 + e\cos\theta)/p$ là nghiệm của @eq:binet.
2. Một quỹ đạo quanh Trái Đất có $p = 9100\ \mathrm{km}$ và $e = 0{,}3$. Tìm $r_p$, $r_a$ và $a$.
3. Một vật được phóng theo phương ngang với $k = 0{,}9$. Tìm $e$, và khoảng cách nhỏ nhất của quỹ đạo tính theo $r_0$. Nó có chạm vào Trái Đất không nếu $r_0$ ở độ cao 300 km so với mặt đất?
4. Một vật đi theo loại conic nào nếu tốc độ của nó tại một điểm nào đó đúng bằng $\sqrt{2GM/r}$? Vì sao hướng của vận tốc không quan trọng?
:::
