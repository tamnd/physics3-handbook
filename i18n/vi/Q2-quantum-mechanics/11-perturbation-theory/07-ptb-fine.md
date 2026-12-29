---
title: Cấu trúc tinh tế của hiđrô
source: content/Q2-quantum-mechanics/11-perturbation-theory/07-ptb-fine.md
source_hash: "81295791"
translator: agent
reviewed_by: ""
---

Chương 8 đã bỏ sót điều gì? Hai điều mà bạn vốn đã biết. Electron chuyển động với khoảng một phần trăm tốc độ ánh sáng, nên động năng của Newton hơi sai. Và electron là một nam châm nhỏ, nhưng ta chưa bao giờ hỏi nó cảm thấy từ trường nào. Cả hai hiệu ứng đều bé tí. Bây giờ bạn có công cụ để tính chúng.

## Tốc độ

Với một hạt nhanh, động năng không phải là $p^2/2m$. Thuyết tương đối cho $E^2 = p^2c^2 + m^2c^4$, trong đó năng lượng gồm cả năng lượng nghỉ $mc^2$ (@exr:dbw-fast-limit). Vậy động năng là
$$ T = \sqrt{p^2c^2 + m^2c^4} - mc^2 = \frac{p^2}{2m} - \frac{p^4}{8m^3c^2} + \dots $$ {#eq:ptb-kinetic}
Ở đây $m$ là khối lượng của electron. Số hạng thứ hai là số hạng nhỏ của ta. Nó luôn âm, nên nó kéo mọi mức xuống.

::: derivation der:ptb-speed (Trung bình của luỹ thừa bốn của động lượng)
*Một mẹo.* Ở một trạng thái có năng lượng $E_n$, bạn có $\hat{p}^2/2m = E_n - U$. Vậy $\hat{p}^4/4m^2$ có giá trị trung bình của $(E_n - U)^2$, và
$$ E_\mathrm{speed} = -\frac{1}{2mc^2}\,\langle(E_n - U)^2\rangle = -\frac{1}{2mc^2}\bigl(E_n^2 - 2E_n\langle U\rangle + \langle U^2\rangle\bigr) . $$

*Hai giá trị trung bình.* Từ @eq:hyd-parts, $\langle U\rangle = 2E_n$. Với $U = -2E_\mathrm{R}/\rho$ và @eq:hyd-one-over-square,
$$ \langle U^2\rangle = 4E_\mathrm{R}^2\,\langle1/\rho^2\rangle = \frac{8E_\mathrm{R}^2}{n^3(2l + 1)} . $$

*Ghép lại.* Với $E_n = -E_\mathrm{R}/n^2$ và $E_\mathrm{R} = \frac12\alpha^2mc^2$, kết quả là
$$ E_\mathrm{speed} = -\frac{\alpha^2E_\mathrm{R}}{n^3}\left(\frac{2}{2l + 1} - \frac{3}{4n}\right) . $$ {#eq:ptb-speed}
:::

Cỡ của hiệu ứng là $\alpha^2E_\mathrm{R} = \qty{0.724}{meV}$, trong đó $\alpha = 1/137$ là [[fine-structure-constant|hằng số cấu trúc tinh tế]]. Các trạng thái có $l$ nhỏ đi xuống nhiều nhất. Chúng đến gần proton nhất, và ở đó electron nhanh nhất. Vậy sau bước này, 2s nằm thấp hơn 2p.

Ở đây bạn có được dùng giá trị trung bình đơn giản không? Mức $n$ là mức chung của nhiều trạng thái, nên bạn cần các trạng thái đúng. Số hạng mới giao hoán với $\hat{L}^2$ và $\hat{L}_z$, vì nó không ưu tiên hướng nào. Theo quy tắc của Mục 5, các trạng thái có $l$ và $m_l$ rõ là các trạng thái đúng.

## Nam châm

Bây giờ hãy ngồi lên electron. Nhìn từ đó, proton chạy quanh bạn. Một điện tích chạy vòng tròn là một dòng điện, và dòng điện tạo ra từ trường, @fig:ptb-inner-field. Nó chạy càng nhanh và càng gần thì từ trường càng mạnh. Viết theo mômen động lượng của electron,
$$ \mathbf{B} = \frac{\mu_0}{4\pi}\,\frac{e\,\mathbf{L}}{m\,r^3} . $$ {#eq:ptb-inner-field}

::: figure fig:ptb-inner-field {fig=q2-11-inner-field width=1}
(a) Nhìn từ proton, electron chạy quanh proton. (b) Nhìn từ electron, proton chạy quanh, và dòng điện của nó tạo ra một từ trường $\mathbf{B}$ dọc theo $\mathbf{L}$. (c) Spin có thể đứng cùng chiều với $\mathbf{L}$ hoặc ngược chiều. Hai trường hợp có năng lượng khác nhau.
:::

Spin của electron là một nam châm trong trường này. Năng lượng của nó là $\frac{e}{m}\,\mathbf{S}\cdot\mathbf{B}$. Nhưng kết quả ấy lớn gấp đôi giá trị thật. Một electron đi trên đường cong không đứng yên trong bất cứ hệ quy chiếu nào giữ nguyên hướng các trục. Thuyết tương đối thêm vào một chuyển động quay chậm của các trục, và nó lấy đi đúng một nửa. Llewellyn Thomas chỉ ra điều này năm 1926, và ta lấy thừa số ấy từ ông [@thomas1926]. Số hạng nhỏ là
$$ \hat{H}' = \frac{e^2}{8\pi\varepsilon_0m^2c^2}\,\frac{1}{r^3}\;\hat{\mathbf{L}}\cdot\hat{\mathbf{S}} . $$ {#eq:ptb-spin-orbit}
Đó là **tương tác spin-quỹ đạo**.

Từ trường ấy mạnh đến đâu? Ở một trạng thái 2p, $\langle1/r^3\rangle = 1/24a_0^3$, và $L$ có cỡ $\hbar$. Ta được $\qty{0.52}{T}$, bằng một nam châm vĩnh cửu mạnh ngay trên bề mặt của nó. Từ trường ấy có trong mọi nguyên tử hiđrô ở trạng thái 2p.

## Mômen động lượng toàn phần

Số hạng $\hat{\mathbf{L}}\cdot\hat{\mathbf{S}}$ không giao hoán với $\hat{L}_z$, cũng không giao hoán với $\hat{S}_z$. Hai mũi tên làm nhau quay. Nhưng tổng của chúng thì đứng yên,
$$ \hat{\mathbf{J}} = \hat{\mathbf{L}} + \hat{\mathbf{S}} . $$ {#eq:ptb-j}
Đó là [mômen động lượng toàn phần]{.idx}. Nó cũng là một mômen động lượng, nên nó tuân theo cái thang của Chương 7, với một số $j$ và các giá trị $m_j = -j, \dots, j$. $j$ có thể có những giá trị nào? Thành phần lớn nhất dọc theo $z$ là $l + \frac12$, nên có một cái thang với $j = l + \frac12$. Lấy $2l + 2$ trạng thái của nó ra khỏi $2(2l + 1)$ trạng thái. Còn lại $2l$ trạng thái, tức là một cái thang với $j = l - \frac12$:
$$ j = l + \tfrac12 \quad\text{hoặc}\quad j = l - \tfrac12 , \qquad \text{với } l = 0 \text{ chỉ có } j = \tfrac12 . $$ {#eq:ptb-j-values}
Người ta viết $j$ thành một số nhỏ đi kèm tên mức: $2\mathrm{p}_{3/2}$ có $n = 2$, $l = 1$ và $j = \frac32$.

Bình phương của tổng cho ta độ nối, bằng chính bước đã dùng với hai spin (@eq:spn-scalar):
$$ \hat{\mathbf{L}}\cdot\hat{\mathbf{S}} = \tfrac12\bigl(\hat{\mathbf{J}}^2 - \hat{\mathbf{L}}^2 - \hat{\mathbf{S}}^2\bigr) , \qquad \text{với các giá trị}\quad \tfrac12\hbar^2l \quad\text{và}\quad -\tfrac12\hbar^2(l + 1) $$ {#eq:ptb-ls}
cho $j = l + \frac12$ và $j = l - \frac12$. Các trạng thái có $l$, $j$ và $m_j$ rõ là các trạng thái đúng cho tương tác này, và cho cả số hạng của tốc độ nữa.

Còn thiếu một giá trị trung bình, đó là của $1/r^3$. Bạn có được nó từ sự cân bằng của các lực.

::: derivation der:ptb-cube (Trung bình của một phần r lập phương)
Ở một trạng thái có năng lượng rõ, không giá trị trung bình nào thay đổi theo thời gian. Điều này cũng đúng với động lượng dọc theo $r$. Vậy lực trung bình ra ngoài và vào trong phải triệt tiêu nhau (@eq:cmt-rate). Độ dốc của quả đồi $\hbar^2l(l + 1)/2mr^2$ đẩy ra ngoài với $\hbar^2l(l + 1)/mr^3$. Lực hút kéo vào trong với $e^2/4\pi\varepsilon_0r^2$. Tính bằng đơn vị $a_0$, sự cân bằng là $l(l + 1)\langle1/\rho^3\rangle = \langle1/\rho^2\rangle$. Với @eq:hyd-one-over-square,
$$ \langle1/\rho^3\rangle = \frac{2}{n^3\,l(l + 1)(2l + 1)} \qquad (l \ge 1) . $$ {#eq:ptb-one-over-cube}
:::

Với @eq:ptb-ls và @eq:ptb-one-over-cube, độ dịch do tương tác spin-quỹ đạo là
$$ E_\mathrm{spin} = \frac{\alpha^2E_\mathrm{R}}{n^3}\times\begin{cases} \dfrac{1}{(l + 1)(2l + 1)} & j = l + \frac12 \\[2ex] -\dfrac{1}{l\,(2l + 1)} & j = l - \frac12 \end{cases} $$ {#eq:ptb-spin}

## Tổng của hai phần

Bây giờ cộng hai độ dịch lại. Thử với $l = 1$ và $j = \frac32$: các con số là $-\frac23 + \frac16 = -\frac12$. Với $l = 1$ và $j = \frac12$, chúng là $-\frac23 - \frac13 = -1$. Trong cả hai trường hợp, kết quả là $-1/(j + \frac12)$, và điều này đúng với mọi $l$. Từng độ dịch thì phụ thuộc vào $l$, còn tổng của chúng thì không:
$$ E_\mathrm{fs} = -\frac{\alpha^2E_\mathrm{R}}{n^3}\left(\frac{1}{j + \frac12} - \frac{3}{4n}\right) . $$ {#eq:ptb-fine}
Đó là **cấu trúc tinh tế** của hiđrô.

Với $l = 0$ thì không có tương tác ấy, vì $L = 0$. Nhưng các trạng thái s có một số hạng của riêng mình. Không thể ghim một electron vào một chỗ nhỏ hơn khoảng $\hbar/mc$, nên nó cảm thấy proton hơi nhoè đi. Điều này nâng các trạng thái s lên $\alpha^2E_\mathrm{R}/n^3$. Phương trình của Paul Dirac năm 1928 chứa cả ba trong một: số hạng này, tốc độ và spin [@dirac1928]. Ta lấy độ lớn từ đó. Có nó, @eq:ptb-fine cũng đúng với $l = 0$, khi $j = \frac12$.

::: example ex:ptb-fine (Mức n = 2, từng phần một)
Hãy tìm độ dịch của 2s và 2p. Ở đây $\alpha^2E_\mathrm{R}/n^3 = \qty{90.5}{\micro eV}$.

*Tốc độ.* Với 2s, dấu ngoặc là $2 - \frac38$, và độ dịch là $-\qty{147.1}{\micro eV}$. Với 2p, nó là $\frac23 - \frac38$, và độ dịch là $-\qty{26.4}{\micro eV}$.

*Nam châm và độ nhoè.* 2s đi lên 90,5. Trạng thái $2\mathrm{p}_{3/2}$ đi lên $90{,}5/6 = 15{,}1$, và $2\mathrm{p}_{1/2}$ đi xuống $90{,}5/3 = \qty{30.2}{\micro eV}$.

*Tổng.* Hai trạng thái $2\mathrm{s}_{1/2}$ và $2\mathrm{p}_{1/2}$ đều đến $-\qty{56.6}{\micro eV}$. Trạng thái $2\mathrm{p}_{3/2}$ đến $-\qty{11.3}{\micro eV}$.

*Độ tách.* Khoảng cách là $\alpha^2E_\mathrm{R}/16 = \qty{45.3}{\micro eV}$. Tính theo tần số, đó là $\qty{10.95}{GHz}$, thuộc vùng vi sóng. Giá trị đo được là $\qty{10.97}{GHz}$ [@kramida2026].
:::

::: figure fig:ptb-fine-tree {fig=q2-11-fine-tree width=1 interactive=ptb-fine}
Các mức $n = 1$, 2 và 3 của hiđrô sau mỗi bước của lí thuyết. Từ trái sang phải: Chương 8, thêm tốc độ, thêm tương tác spin-quỹ đạo và độ nhoè. Mỗi mức có thang riêng. Số trạng thái được ghi ở mỗi mức. Trên trang web, bạn bật và tắt từng bước, và các mức dời đến các mức đo được.
:::

Vậy năng lượng chỉ phụ thuộc vào $n$ và $j$. Các trạng thái 2s và 2p chung một mức ở Chương 8 thì vẫn chung mức, nếu chúng có cùng $j$. Vì vậy vạch đỏ trông như vạch đôi. Hai phần mạnh của nó kết thúc ở $2\mathrm{p}_{3/2}$ và ở $2\mathrm{p}_{1/2}$.

::: figure fig:ptb-red-line {fig=q2-11-red-line width=1}
Bảy phần của vạch đỏ của hiđrô. (a) Các bước nhảy giữa các mức, vẽ thành mũi tên. Một bước nhảy làm $l$ đổi 1 và $j$ đổi 0 hoặc 1. (b) Các phần ở đúng bước sóng của chúng. Độ cao cho biết độ mạnh. Đường cong là tổng, khi mỗi phần rộng như trong một ngọn đèn ở nhiệt độ phòng.
:::

Hãy nhìn lại độ lớn. Cấu trúc tinh tế chỉ bằng cỡ $\alpha^2 = 5 \times 10^{-5}$ lần năng lượng của các mức. Tên của $\alpha$ có từ đây. Năm 1916, Sommerfeld tìm ra chính công thức này từ các hình elip và thuyết tương đối, mà không có spin nào [@sommerfeld1916]. Ông không biết đến sóng, cũng không biết đến spin, và đó là một cú trúng may mắn. Và câu chuyện chưa hết. Năm 1947, Willis Lamb và Robert Retherford thấy $2\mathrm{s}_{1/2}$ nằm trên $2\mathrm{p}_{1/2}$ khoảng $\qty{1}{GHz}$ [@lamb1947]. Giá trị ngày nay là $\qty{1.058}{GHz}$. Bạn sẽ thấy điều này trong bài thực hành. Muốn giải thích nó, cần một lí thuyết trong đó chính điện trường cũng tuân theo cơ học lượng tử, và đó là Tập Q4.

::: check chk:ptb-fine
1. Một electron có $l = 3$ có những giá trị $j$ nào? Mỗi giá trị có bao nhiêu trạng thái? Hãy kiểm tra tổng.
2. $n = 3$ tách ra thành bao nhiêu mức? Mức nào nằm cao nhất?
3. Trong ion He⁺, điện tích lớn gấp đôi. Các mức tăng theo $Z^2$, và $(v/c)^2$ cũng vậy. Độ tách của $n = 2$ tăng theo thừa số nào?
:::
