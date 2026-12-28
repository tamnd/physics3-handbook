---
title: Hai hạt trở thành một
source: content/Q2-quantum-mechanics/08-the-hydrogen-atom/01-hyd-one-particle.md
source_hash: "cfdf7529"
translator: agent
reviewed_by: ""
---

Nguyên tử hiđrô có một electron và một proton. Cả hai đều nhỏ và cả hai đều chuyển động được. Vậy hàm sóng có sáu biến: ba cho vị trí của electron và ba cho vị trí của proton. Trông thật vô vọng. Nhưng bạn đã gặp nỗi khổ này trong cơ học. Ở đó Mặt Trời và một hành tinh trở thành một vật chuyển động quanh một tâm cố định. Cách ấy cũng dùng được cho sóng, và nó chính xác tuyệt đối.

## Vị trí của nguyên tử và khoảng cách bên trong nó

Thay cho hai vị trí, ta hãy dùng hai đại lượng khác. Một là khối tâm, nó cho biết nguyên tử ở đâu. Hai là mũi tên từ proton đến electron, nó cho biết bên trong nguyên tử ra sao, @fig:hyd-two-particles.

::: figure fig:hyd-two-particles {fig=q2-08-two-particles width=1}
(a) Electron và proton có hai vị trí, đo từ một gốc O tuỳ ý. (b) Cũng hai vị trí ấy, cho bởi khối tâm C và mũi tên $\mathbf{r}$ từ proton đến electron. Proton nằm gần C hơn trong hình này rất nhiều.
:::

::: derivation der:hyd-two-to-one (Hai động năng trong các biến mới)
Ta chỉ cần làm cho một hướng, vì hai hướng kia cũng như vậy. Electron có khối lượng $m_1$ và ở vị trí $x_1$, proton có $m_2$ và $x_2$. Các biến mới là
$$ X = \frac{m_1x_1 + m_2x_2}{M} , \qquad x = x_1 - x_2 , \qquad M = m_1 + m_2 . $$

*Những bước nhỏ.* Chỉ dời electron một bước nhỏ $\mathrm{d}x_1$. Khi đó $x$ tăng đúng một bước ấy, còn $X$ tăng một phần $m_1/M$ của nó. Chỉ dời proton thì $x$ giảm, còn $X$ tăng theo phần $m_2/M$. Viết bằng đạo hàm:
$$ \frac{\partial}{\partial x_1} = \frac{m_1}{M}\,\frac{\partial}{\partial X} + \frac{\partial}{\partial x} , \qquad \frac{\partial}{\partial x_2} = \frac{m_2}{M}\,\frac{\partial}{\partial X} - \frac{\partial}{\partial x} . $$

*Bình phương.* Động năng cần từng đạo hàm ấy bình phương lên rồi chia cho khối lượng của nó. Các số hạng chéo là $+\frac2M\,\frac{\partial^2}{\partial X\,\partial x}$ từ electron và $-\frac2M\,\frac{\partial^2}{\partial X\,\partial x}$ từ proton. Chúng triệt tiêu nhau.

*Cộng lại.* Các số hạng chứa $X$ cộng thành $(m_1 + m_2)/M^2$, tức là $1/M$. Các số hạng chứa $x$ cộng thành $1/m_1 + 1/m_2$. Vậy
$$ -\frac{\hbar^2}{2m_1}\,\frac{\partial^2}{\partial x_1^2} - \frac{\hbar^2}{2m_2}\,\frac{\partial^2}{\partial x_2^2} = -\frac{\hbar^2}{2M}\,\frac{\partial^2}{\partial X^2} - \frac{\hbar^2}{2\mu}\,\frac{\partial^2}{\partial x^2} , \qquad \frac1\mu = \frac{1}{m_1} + \frac{1}{m_2} . $$ {#eq:hyd-split}
:::

Khối lượng $\mu$ là khối lượng rút gọn của @eq:reduced-mass. Với hiđrô, nó bằng $0{,}99946\,m_\mathrm{e}$.

Năng lượng của lực hút phụ thuộc vào khoảng cách $r$ và không vào gì khác. Vậy hàm Hamilton là tổng của hai phần không biết gì về nhau. Từ chiếc hộp ba chiều, bạn đã biết điều này có nghĩa gì (@sec:agm-box). Hàm sóng là một tích, còn các năng lượng thì cộng lại:

- Thừa số của khối tâm là sóng của một hạt tự do có khối lượng $M$. Cả nguyên tử bay qua căn phòng như mọi hạt khác.
- Thừa số của $\mathbf{r}$ thuộc về một hạt có khối lượng $\mu$. Nó chuyển động quanh một tâm cố định, và tâm ấy hút nó bằng lực Coulomb.

Thừa số thứ hai là thứ ta muốn. Từ đây $\psi(\mathbf{r})$ là thừa số này, và "electron" là tên gọi tắt của hạt duy nhất có khối lượng $\mu$ ấy. Proton được coi là một điểm. Bán kính thật của nó là $\qty{0.84}{fm}$, và Chương 11 sẽ xem điều đó thay đổi những gì.

::: example ex:hyd-proton-moves (Đám mây kia)
Proton có đứng yên không? Nếu cả nguyên tử đứng yên thì vùng mà bạn gặp proton rộng bao nhiêu?

*Các vị trí.* Hãy đo từ khối tâm. Khi đó electron ở $(m_2/M)\,\mathbf{r}$ và proton ở $-(m_1/M)\,\mathbf{r}$. Với $m_2/m_1 = 1836$, thừa số của proton là $1/1837$.

*Đám mây.* Vậy proton cũng có một đám mây cùng dạng với đám mây của electron, nhưng nhỏ hơn 1837 lần. Lấy kích thước đám mây của electron là $\qty{53}{pm}$, theo @fig:hyd-opening. Khi đó đám mây của proton có kích thước $\qty{53}{pm}/1837 = \qty{29}{fm}$.

*So sánh.* Proton có bán kính $\qty{0.84}{fm}$. Vậy vùng này rộng gấp khoảng 34 lần chính proton. Proton không đứng yên. Nếu đo bằng kích thước của chính nó thì nó đi khá xa.
:::

## Phương trình cho khoảng cách

Năng lượng của một proton và một electron ở khoảng cách $r$ là $-e^2/4\pi\varepsilon_0r$. Nó chỉ phụ thuộc vào khoảng cách, nên ta dùng được mọi thứ trong Mục 6 của Chương 7. Trạng thái là $\frac{u(r)}{r}\,Y_l^{m_l}$, và @eq:agm-radial trở thành
$$ -\frac{\hbar^2}{2\mu}\,u'' + \left(\frac{\hbar^2\,l(l + 1)}{2\mu r^2} - \frac{e^2}{4\pi\varepsilon_0r}\right)u = E\,u , \qquad u(0) = 0 . $$ {#eq:hyd-radial}

Trong dòng này có bốn hằng số: $\hbar$, $\mu$, $e$ và $\varepsilon_0$. Với dao động tử, bạn đã bỏ hết các hằng số nhờ một đơn vị độ dài chọn khéo (@eq:qho-unitless). Ở đây ta làm y như thế. Gọi $a$ là một độ dài mà lát nữa ta mới chọn, và đo khoảng cách bằng độ dài ấy, $r = a\rho$. Khi đó động năng đi theo từng bước $\hbar^2/2\mu a^2$, còn lực hút theo từng bước $e^2/4\pi\varepsilon_0a$. Hãy chọn $a$ sao cho lượng thứ hai đúng bằng hai lần lượng thứ nhất:
$$ a = \frac{4\pi\varepsilon_0\hbar^2}{\mu e^2} , \qquad E_\mathrm{R} = \frac{\hbar^2}{2\mu a^2} . $$ {#eq:hyd-units}
Chia cả phương trình cho $E_\mathrm{R}$. Mọi hằng số biến mất:
$$ -u'' + \left(\frac{l(l + 1)}{\rho^2} - \frac2\rho\right)u = \varepsilon\,u , \qquad \varepsilon = \frac{E}{E_\mathrm{R}} . $$ {#eq:hyd-unitless}
Ở đây $u''$ là đạo hàm bậc hai theo $\rho$.

Hai đơn vị ấy là gì? Hãy thay số vào. Độ dài là $a = \qty{52.95}{pm}$, và năng lượng là $E_\mathrm{R} = \qty{13.598}{eV}$. Bạn biết cả hai. Số thứ nhất là bán kính của đường tròn nhỏ nhất của Bohr, có khối lượng rút gọn ở trong. Số thứ hai là năng lượng cần để kéo electron ra khỏi nguyên tử. Nhưng ta đã giải được gì đâu, và cũng chưa hề dùng đường tròn nào. Từ các hằng số $\hbar$, $e^2/4\pi\varepsilon_0$ và một khối lượng, chỉ có một cách ghép ra một độ dài, và với năng lượng cũng thế. Lí thuyết của Bohr chứa đúng những hằng số ấy. Vậy sai khác nếu có cũng chỉ là một thừa số cỡ 2 hay $\pi$, còn độ dài thì nó buộc phải tìm ra như vậy. Đó là phần thứ nhất của lời giải cho câu đố.

Nếu hạt nhân hoàn toàn không chuyển động thì $\mu$ là $m_\mathrm{e}$. Khi đó độ dài là bán kính Bohr $a_0 = \qty{52.918}{pm}$ trong các bảng, và năng lượng là $\qty{13.606}{eV}$. Hai bên chỉ khác nhau một phần 1836. Trong chương này, điều đó chỉ đáng kể khi ta so với những vạch phổ sắc nét.

@eq:hyd-unitless còn một điều bất ngờ nữa. Giếng hữu hạn có một con số chỉ độ mạnh của nó, và các giếng có con số khác nhau thì cho những bức tranh khác nhau (@sec:sst-finite-well). Ở đây không còn con số nào như vậy. Mọi nguyên tử có một electron đều có chung một bức tranh. Chỉ thang độ dài và thang năng lượng là khác.

## Một quả đồi trước mặt proton

::: figure fig:hyd-wells {fig=q2-08-wells width=1}
Dấu ngoặc của @eq:hyd-unitless với $l = 0$, 1, 2 và 3. Với $l = 0$, đường cong đi xuống mãi không cùng. Các đường khác có một quả đồi trước mặt proton và một chỗ thấp nhất, đánh dấu bằng một chấm. Các chấm nằm ở $\rho = 2$, 6 và 12, với các năng lượng $-\frac12$, $-\frac16$ và $-\frac{1}{12}$. Đường đứt nét là năng lượng đo được của trạng thái cơ bản.
:::

Dấu ngoặc trong @eq:hyd-unitless là thế năng hiệu dụng, @fig:hyd-wells. Với $l \ge 1$, hàng rào li tâm chặn đường đến proton, và còn lại một cái bát. Đáy bát ở đâu? Đạo hàm của $l(l+1)/\rho^2 - 2/\rho$ bằng không tại $\rho = l(l + 1)$, và năng lượng ở đó là
$$ \varepsilon_\text{đáy} = -\frac{1}{l(l + 1)} . $$ {#eq:hyd-bottom}

Từ đây suy ra được một điều mà không cần tính gì thêm. Phải tốn $\qty{13.6}{eV}$ mới kéo được electron ra khỏi một nguyên tử hiđrô ở trạng thái cơ bản. Vậy trạng thái cơ bản có $\varepsilon = -1$. Một trạng thái phải nằm cao hơn đáy bát của nó, vì nó cần có một ít động năng. Với $l = 1$, đáy ở $-\frac12$, tức là $-\qty{6.8}{eV}$. Với $l$ lớn hơn, đáy còn cao hơn nữa. Không có cái bát nào trong số đó đủ sâu. Vậy trạng thái cơ bản phải có $l = 0$.

Câu hỏi ở phần mở đầu đã có lời đáp. Electron ở trạng thái cơ bản không có mômen động lượng, và chính năng lượng đo được nói lên điều đó. Với $l = 0$ thì không có đồi. Giếng cũng chẳng có đáy: càng đến gần, nó càng xuống sâu, không bao giờ hết. Ở đó cái gì chặn electron lại? Đó là chuyện của mục sau.

::: check chk:hyd-one-particle
1. Vì sao ta được phép giải bài toán cho một hạt, dù có hai hạt chuyển động?
2. Giả sử $\hbar$ lớn gấp đôi. Kích thước của nguyên tử sẽ thay đổi thế nào, và các năng lượng của nó thì sao?
3. Một nguyên tử ở trạng thái có năng lượng $-\qty{1.51}{eV}$. @eq:hyd-bottom loại bỏ những giá trị nào của $l$?
:::
