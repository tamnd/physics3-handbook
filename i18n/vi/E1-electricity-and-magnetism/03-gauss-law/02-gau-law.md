---
title: Định luật Gauss
source: content/E1-electricity-and-magnetism/03-gauss-law/02-gau-law.md
source_hash: "9ffad3e3"
translator: agent:e1ch03
reviewed_by: ""
---

Ở @fig:gau-predict bạn đã đếm số đường đi ra trừ số đường đi vào của mỗi đường cong. Bây giờ chúng ta làm như vậy với chính điện trường, và tính thông lượng của một điện tích điểm qua một mặt kín. Đầu tiên mặt là một mặt cầu có điện tích ở tâm. Sau đó mặt có hình dạng bất kì, điện tích nằm ở chỗ bất kì bên trong hoặc bên ngoài mặt, và có nhiều điện tích. Ở mỗi bước, câu trả lời vẫn đơn giản.

## Một điện tích ở tâm của một mặt cầu

::: derivation der:gau-sphere-flux (Thông lượng của một điện tích điểm qua một mặt cầu)
Một điện tích điểm $q$ nằm ở tâm của một mặt cầu bán kính $r$. Theo định luật Coulomb (Chương 1), điện trường của nó tại mỗi điểm của mặt cầu là
$$ \mathbf{E} = \frac{q}{4\pi\varepsilon_0 r^2}\,\hat{\mathbf{r}} . $$
Pháp tuyến hướng ra ngoài của mặt cầu là $\hat{\mathbf{n}} = \hat{\mathbf{r}}$, nên $\mathbf{E}\cdot\hat{\mathbf{n}} = q/(4\pi\varepsilon_0 r^2)$ tại mọi điểm của mặt cầu. Giá trị này như nhau tại mọi điểm, nên có thể đưa nó ra ngoài tích phân, và tích phân của $\mathrm{d}A$ trên mặt cầu là diện tích $4\pi r^2$ của nó:
$$ \Phi_E = \oint_S \mathbf{E}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = \frac{q}{4\pi\varepsilon_0 r^2}\,4\pi r^2 = \frac{q}{\varepsilon_0} . $$ {#eq:gau-sphere-flux}
:::

::: lean der:gau-sphere-flux
Lean kiểm tra bước cuối của phép suy ra này với $\varepsilon_0 \ne 0$ và $r \ne 0$: $q/(4\pi\varepsilon_0r^2)$ nhân với $4\pi r^2$ bằng $q/\varepsilon_0$, như trong @eq:gau-sphere-flux. Điện trường theo định luật Coulomb và tích phân trên mặt cầu không có trong Lean.
:::

Bán kính đã triệt tiêu. @fig:gau-sphere-flux cho thấy lí do. Trên một mặt cầu lớn gấp đôi, điện trường yếu đi bốn lần, nhưng diện tích lớn gấp bốn lần, và tích của chúng không đổi. Trong hình ảnh đường sức, mọi đường đi ra từ điện tích đều đi qua mỗi mặt cầu một lần, và không đường nào bắt đầu hoặc kết thúc giữa hai mặt cầu. Điều này đúng chỉ vì điện trường giảm theo $1/r^2$ và diện tích tăng theo $r^2$. Với một định luật lực $1/r^{2+\epsilon}$, thông lượng sẽ thay đổi theo $r$.

::: figure fig:gau-sphere-flux {fig=e1-03-sphere-flux width=1}
(a) Mặt cắt qua hai mặt cầu bán kính $r$ và $2r$ có điện tích điểm $q$ ở tâm. Trên mặt cầu lớn hơn, điện trường chỉ bằng một phần tư. (b) Theo bán kính: điện trường giảm theo $1/r^2$, diện tích tăng theo $r^2$, và thông lượng, tích của chúng, giữ nguyên ở $q/\varepsilon_0$. Mỗi đại lượng được chia cho giá trị của nó tại $r_0$.
:::

## Góc khối

Để đi từ một mặt cầu đến một mặt bất kì, chúng ta cần một cách đo xem một mặt trông lớn đến đâu khi nhìn từ một điểm. Trong mặt phẳng, một cung có độ dài $s$ trên một đường tròn bán kính $r$ được nhìn từ tâm dưới góc $s/r$, tính bằng radian. Cả đường tròn là $2\pi$. Cùng ý tưởng đó trong không gian cho ta góc khối.

::: definition def:gau-solid-angle (Góc khối)
Một mảnh nhỏ có diện tích $\mathrm{d}A$ ở khoảng cách $r$ đến một điểm $P$, với pháp tuyến hợp góc $\alpha$ với đường thẳng từ $P$, được nhìn từ $P$ dưới **góc khối**
$$ \mathrm{d}\Omega = \frac{\mathrm{d}A\cos\alpha}{r^2} . $$ {#eq:gau-solid-angle}
Đó là diện tích mà hình nón từ $P$ đi qua mép của mảnh cắt ra trên mặt cầu bán kính 1 quanh $P$. Đơn vị của nó là [steradian]{.idx}, $\mathrm{sr}$, một số thuần túy. Toàn bộ mặt cầu quanh $P$ được nhìn dưới $\Omega = 4\pi$.
:::

@fig:gau-solid-angle cho thấy hình nón. Phần nó cắt ra trên mặt cầu bán kính $r$ có diện tích $r^2\,\mathrm{d}\Omega$, vì diện tích tăng theo bình phương của khoảng cách. Một mảnh $\mathrm{d}A$ nghiêng một góc $\alpha$ có diện tích lớn hơn, $r^2\,\mathrm{d}\Omega/\cos\alpha$, với cùng hình nón đó. Vậy $\mathrm{d}A\cos\alpha$ là phần của mảnh đối diện với $P$, và góc khối không phụ thuộc vào độ nghiêng hay vào khoảng cách, mà chỉ phụ thuộc vào hình nón. Math 3.0 coi góc khối là một diện tích trên mặt cầu đơn vị (math3:N2, Chương 14).

::: figure fig:gau-solid-angle {fig=e1-03-solid-angle width=0.9}
Mặt cắt của một hình nón hẹp có đỉnh ở điện tích $q$. Nó cắt ra góc khối $\mathrm{d}\Omega$ trên mặt cầu bán kính 1 và diện tích $r^2\,\mathrm{d}\Omega$ trên mặt cầu bán kính $r$. Nó cũng cắt ra diện tích $\mathrm{d}A$ trên một mảnh có pháp tuyến $\hat{\mathbf{n}}$ hợp góc $\alpha$ với $\hat{\mathbf{r}}$.
:::

## Một điện tích bên trong một mặt kín bất kì

::: derivation der:gau-any-surface (Thông lượng qua một mặt kín bất kì bao quanh một điện tích)
Một điện tích điểm $q$ nằm tại gốc tọa độ bên trong một mặt kín $S$ có hình dạng bất kì. Trên một mảnh $\mathrm{d}A$ của $S$ ở khoảng cách $r$, với pháp tuyến hợp góc $\alpha$ với $\hat{\mathbf{r}}$, điện trường của điện tích cho thông lượng
$$ \mathbf{E}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = \frac{q}{4\pi\varepsilon_0 r^2}\cos\alpha\,\mathrm{d}A = \frac{q}{4\pi\varepsilon_0}\,\mathrm{d}\Omega , $$
theo @eq:gau-solid-angle. Khoảng cách và độ nghiêng đã triệt tiêu: thông lượng qua một mảnh chỉ phụ thuộc vào góc khối của mảnh khi nhìn từ điện tích. Bây giờ hãy cộng các mảnh. Mỗi tia đi ra từ điện tích rời khỏi $S$ ít nhất một lần. Nếu $S$ bị gấp nếp, một tia có thể đi qua nó ba lần: ra, vào rồi ra. Tại chỗ tia đi vào, $\cos\alpha < 0$, và mảnh cho $-\mathrm{d}\Omega$. Vậy ba lần đi qua cho $\mathrm{d}\Omega - \mathrm{d}\Omega + \mathrm{d}\Omega = \mathrm{d}\Omega$, như một lần đi qua. Mỗi hình nón quanh điện tích được tính một lần, và tất cả các hình nón cùng nhau lấp đầy góc khối $4\pi$:
$$ \Phi_E = \frac{q}{4\pi\varepsilon_0}\oint_S \mathrm{d}\Omega = \frac{q}{4\pi\varepsilon_0}\,4\pi = \frac{q}{\varepsilon_0} . $$
:::

## Một điện tích bên ngoài

Bây giờ hãy đặt điện tích bên ngoài mặt kín. Mỗi tia từ điện tích đã gặp mặt thì cắt mặt một số chẵn lần: nó đi vào, rồi phải đi ra. @fig:gau-charge-outside cho thấy một hình nón hẹp. Ở chỗ hình nón đi vào, mảnh $\mathrm{d}A_1$ cho $-q\,\mathrm{d}\Omega/(4\pi\varepsilon_0)$. Ở chỗ nó đi ra, mảnh $\mathrm{d}A_2$ ở xa hơn và lớn hơn, nhưng nó được nhìn dưới cùng góc khối, và cho $+q\,\mathrm{d}\Omega/(4\pi\varepsilon_0)$. Hai phần này triệt tiêu nhau. Vậy một điện tích bên ngoài một mặt kín cho mặt đó thông lượng tổng bằng không.

::: figure fig:gau-charge-outside {fig=e1-03-charge-outside width=0.9}
Mặt cắt của một mặt kín, với một điện tích điểm ở bên ngoài. Mỗi đường sức đi vào mặt rồi lại đi ra. Một hình nón hẹp có đỉnh ở điện tích đi vào qua $\mathrm{d}A_1$ và đi ra qua $\mathrm{d}A_2$. Hai mảnh có diện tích khác nhau và điện trường khác nhau, nhưng chúng được nhìn dưới cùng một góc khối, nên thông lượng của chúng bằng nhau và trái dấu.
:::

Như vậy không có nghĩa là điện trường của điện tích bên ngoài bằng không trên mặt. Nó khác không. Nhưng điện trường đó thêm bao nhiêu thông lượng ở một phần của mặt thì lấy đi bấy nhiêu ở phần khác.

## Nhiều điện tích

Nhiều điện tích $q_1, q_2, \ldots$ tạo ra điện trường $\mathbf{E} = \mathbf{E}_1 + \mathbf{E}_2 + \cdots$, theo nguyên lí chồng chất (Chương 2). Thông lượng là một tích phân của $\mathbf{E}\cdot\hat{\mathbf{n}}$, nên nó là tổng thông lượng của các điện trường riêng lẻ. Mỗi điện tích bên trong thêm $q_i/\varepsilon_0$, và mỗi điện tích bên ngoài thêm không. Một điện tích phân bố trong một thể tích là giới hạn của nhiều điện tích điểm nhỏ, nên điều này cũng đúng với nó. Chúng ta đã suy ra định luật của chương này.

::: law law:gau-gauss (Định luật Gauss) {evidence=xp:gau-williams lean="none: một định luật thực nghiệm; bằng chứng là phép kiểm tra của Williams, Faller và Hill và các phép kiểm tra định luật tỉ lệ nghịch với bình phương khoảng cách"}
Thông lượng điện trường qua một mặt kín $S$ bất kì bằng điện tích được $S$ bao quanh chia cho $\varepsilon_0$:
$$ \oint_S \mathbf{E}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = \frac{q_\text{enc}}{\varepsilon_0} . $$ {#eq:gau-law}
Ở đây $\mathbf{E}$ là điện trường tổng tại mỗi điểm của $S$, do tất cả các điện tích, bên trong và bên ngoài, tạo ra, và $q_\text{enc}$ là tổng các điện tích bên trong $S$, kể cả dấu của chúng.
:::

Đây là **định luật Gauss**, mang tên Carl Friedrich Gauss, người đã dùng nó trong các công trình về lực hấp dẫn và về lực điện và lực từ vào nửa đầu thế kỉ mười chín. Hãy đọc nó cẩn thận. Vế trái chứa điện trường tổng, kể cả điện trường của các điện tích bên ngoài. Các điện tích đó làm thay đổi điện trường trên mặt, nhưng không làm thay đổi thông lượng tổng. Vế phải chỉ chứa các điện tích bên trong. Một điện tích nằm ngay trên mặt là một trường hợp giới hạn mà chúng ta tránh: chúng ta luôn chọn các mặt không đi qua một điện tích điểm.

@fig:gau-lines-count cho thấy định luật với các đường sức điện của hai điện tích, $+2q$ và $-q$. Hình vẽ 8 đường cho mỗi đơn vị điện tích $q$, nên 16 đường đi ra từ $+2q$. Tám đường trong số đó kết thúc trên $-q$, và tám đường đi ra rất xa. Với mỗi đường cong kín, hãy đếm các đường đi ra và các đường đi vào. Số đi ra trừ số đi vào bằng 8 lần điện tích được bao quanh tính theo đơn vị $q$, dù đường cong có hình dạng nào. Chương trình `sims/E1/fieldlines` tính lại các đường đó và đếm chúng: số đi ra trừ số đi vào là 16, $-8$, 8 và 0 cho các đường cong $S_1$ đến $S_4$ của @fig:gau-lines-count. Bây giờ hãy trở lại @fig:gau-predict, hình vẽ 16 đường cho điện tích $+q$ của nó: số đường cho mỗi đơn vị điện tích là do ta chọn, và nó phải giữ nguyên trong một hình. Đường tròn $S_1$ và đường cong lượn sóng $S_2$ bao quanh cùng một điện tích, nên cả hai có cùng hiệu này: tất cả 16 đường đều đi ra. Hình lượn sóng không làm thay đổi con số đó. Đường cong $S_3$ không bao quanh điện tích nào. Mỗi đường đi vào nó đều đi ra trở lại, nên hiệu của nó bằng không.

::: figure fig:gau-lines-count {fig=e1-03-lines-count width=1 interactive=gauss-curve}
Các đường sức điện của $+2q$ và $-q$, tính bằng máy tính, với 8 đường cho mỗi đơn vị điện tích. Với mỗi đường cong kín, nhãn ghi số đường đi ra, trừ số đường đi vào, và hiệu của chúng. $S_1$ bao quanh $+2q$, $S_2$ bao quanh $-q$, $S_3$ bao quanh cả hai, và $S_4$ không bao quanh điện tích nào. Trên trang web, bạn có thể kéo các điểm của một đường cong: hiệu này chỉ thay đổi khi một điện tích đi qua đường cong.
:::

::: example ex:gau-cube-charge (Một điện tích trong hình lập phương)
Một điện tích $q = \qty{1.0}{nC}$ nằm ở tâm của một hình lập phương, @fig:gau-cube-charge (a). Tìm thông lượng qua một mặt. Sau đó dời điện tích đến một đỉnh của hình lập phương, (b), và tìm thông lượng qua mỗi mặt.

*Ước lượng.* Thông lượng tổng là $q/\varepsilon_0$, khoảng $10^{-9} \times 10^{11} = 100$, tính bằng $\mathrm{N\,m^2/C}$, và một mặt nhận khoảng một phần sáu của nó.

*Lời giải.* Thông lượng tổng qua hình lập phương là
$$ \Phi_E = \frac{q}{\varepsilon_0} = \qty{113}{N m^2/C} . $$
Khi điện tích ở tâm, sáu mặt đều giống nhau khi nhìn từ điện tích, nên mỗi mặt nhận một phần sáu:
$$ \Phi_E = \frac{q}{6\varepsilon_0} = \qty{18.8}{N m^2/C} . $$
Khi điện tích ở một đỉnh, tích phân thì khó, nhưng lập luận bằng tính đối xứng thì dễ. Hãy đặt tám hình lập phương bằng nhau quanh đỉnh đó. Chúng cùng nhau tạo thành một hình lập phương lớn có điện tích ở tâm. Mỗi mặt của hình lập phương lớn nhận $q/(6\varepsilon_0)$, và nó gồm bốn mặt nhỏ giống hệt nhau khi nhìn từ điện tích. Mỗi mặt trong ba mặt xa của hình lập phương nhỏ đầu tiên là một trong các mặt đó, nên
$$ \Phi_E = \frac{q}{24\varepsilon_0} = \qty{4.71}{N m^2/C} . $$
Trên ba mặt gặp nhau tại đỉnh đó, điện trường chạy dọc theo mặt, và thông lượng bằng không. Ở đây mặt của hình lập phương nhỏ đi qua điện tích, trường hợp giới hạn mà định luật Gauss tránh. Vì vậy ta tìm thông lượng của mỗi mặt từ hình lập phương lớn, chứ không từ định luật áp dụng cho hình lập phương nhỏ.

*Kiểm tra.* Ba mặt xa cho $3 \times 4{,}71 = 14{,}1$, tính bằng $\mathrm{N\,m^2/C}$, tức một phần tám của $q/\varepsilon_0$. Điện tích ở đỉnh được chia cho tám hình lập phương, và mỗi hình lập phương chứa một phần tám góc khối quanh điện tích. Chương trình `sims/E1/fieldlines` tính tích phân của điện trường trên từng mặt và cho đúng các tỉ lệ này của $q/\varepsilon_0$. Mỗi mặt nhận 1/6 khi điện tích ở tâm, và mỗi mặt xa nhận 1/24 khi điện tích ở một đỉnh.
:::

::: figure fig:gau-cube-charge {fig=e1-03-cube-charge width=1}
(a) Một điện tích $q$ ở tâm của một hình lập phương: mỗi mặt có thông lượng $q/(6\varepsilon_0)$. (b) Điện tích ở một đỉnh: mỗi mặt trong ba mặt xa có $q/(24\varepsilon_0)$, và ba mặt gần có 0. Chương trình của hình kiểm tra cả hai giá trị bằng cách cộng số trên mỗi mặt.
:::

## Định luật được kiểm tra chính xác đến đâu?

Định luật Gauss dựa trên số mũ 2 trong định luật Coulomb. Sự triệt tiêu của @fig:gau-sphere-flux cần đến nó, và sự triệt tiêu cho một điện tích bên ngoài cũng vậy. Vậy một phép kiểm tra định luật Gauss là một phép kiểm tra [định luật tỉ lệ nghịch với bình phương khoảng cách]{.idx key="định luật nghịch đảo bình phương"}. Phép kiểm tra nhạy nhất dùng một hệ quả mà @sec:gau-symmetry suy ra cho một vỏ cầu tích điện và @sec:gau-conductors suy ra cho mọi vật dẫn kín: bên trong không có điện trường. @fig:gau-shell-test cho thấy điều gì xảy ra nếu số mũ thay đổi một chút. Lực đẩy của phần gần và phần xa của vỏ không còn triệt tiêu nhau, và một điện trường xuất hiện bên trong.

::: figure fig:gau-shell-test {fig=e1-03-shell-test width=0.9}
Điện trường bên trong một vỏ cầu tích điện dương dọc theo một đường kính, với định luật lực $1/r^{2+\epsilon}$, được cộng trên 20000 vòng của vỏ. Với $\epsilon = 0$, điện trường bằng không ở mọi chỗ bên trong. Với $\epsilon = +0{,}05$, nó hướng về phía tâm, và với $\epsilon = -0{,}05$, nó hướng ra xa tâm. Một phép kiểm tra thật tìm một điện trường nhỏ hơn thế này rất nhiều.
:::

::: experiment xp:gau-williams (Phép kiểm tra của Williams, Faller và Hill)
Năm 1971, [Williams]{.idx key="Williams, E. R."}, [Faller]{.idx key="Faller, J. E."} và [Hill]{.idx key="Hill, H. A."} chế tạo năm vỏ kim loại lồng vào nhau, mỗi vỏ có dạng một khối hai mươi mặt [@williams1971]. Họ đặt một điện áp tần số vô tuyến, $\qty{4}{MHz}$, giữa hai vỏ ngoài. Nếu lực tỉ lệ nghịch đúng với bình phương khoảng cách, điện tích mà điện áp này đưa lên các vỏ ngoài không tạo ra điện trường nào bên trong, và không có điện áp nào xuất hiện giữa các vỏ trong. Họ đo điện áp giữa hai vỏ trong bằng một bộ tách sóng khóa pha, và gửi số đọc ra ngoài bằng cáp quang, để không có dây dẫn nào mang được điện trường vào trong. Họ không đo được tín hiệu nào. Tính ra độ lệch của số mũ trong $1/r^{2+\epsilon}$, kết quả của họ là $\epsilon = (2{,}7 \pm 3{,}1) \times 10^{-16}$, bằng không trong phạm vi độ bất định của nó.
:::

Chương 1 đã kể lịch sử của các phép kiểm tra này, từ phép kiểm tra đầu tiên của [Cavendish]{.idx key="Cavendish, Henry"} vào khoảng năm 1773. Kết quả của Williams, Faller và Hill có nghĩa là định luật Gauss đúng với sai lệch nhỏ hơn một phần $10^{15}$ ở quy mô phòng thí nghiệm. Định luật Gauss không chỉ là một cách phát biểu lại định luật Coulomb. Nó còn đúng với các điện tích chuyển động, khi định luật Coulomb không còn đúng. Ở Chương 12, nó là phương trình đầu tiên trong [các phương trình Maxwell]{.idx}.

::: check chk:gau-law
1. Một mặt kín bao quanh các điện tích $\qty{3.0}{nC}$ và $\qty{-5.0}{nC}$, và một điện tích $\qty{4.0}{nC}$ nằm bên ngoài nó. Thông lượng qua mặt là bao nhiêu?
2. Thông lượng qua một mặt kín bằng không. Điện trường trên mặt có bằng không không? Hãy cho một ví dụ.
3. Một điện tích điểm nằm ở tâm của một hình lập phương. Bạn thay hình lập phương bằng một mặt cầu đi qua các đỉnh của nó. Thông lượng có thay đổi không?
4. Vì sao định luật Gauss sẽ không còn đúng nếu lực giảm theo $1/r^3$?
:::
