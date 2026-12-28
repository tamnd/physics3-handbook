---
title: Chuỗi phải dừng lại
source: content/Q2-quantum-mechanics/08-the-hydrogen-atom/03-hyd-series.md
source_hash: "0662bcea"
translator: agent
reviewed_by: ""
---

Tích của hai đầu cho ta một trạng thái ứng với mỗi $l$. Công thức của Bohr thì có nhiều mức hơn thế, với $n = 1$, 2, 3 và cứ thế tiếp tục. Với $l = 0$, ta mới có mức đầu tiên. Các mức khác ở đâu? Bạn đã biết cách làm từ dao động tử (@sec:qho-series). Giữ nguyên hai đầu, đặt một chuỗi luỹ thừa vào giữa, rồi xem ở rất xa nó làm gì.

## Lại từng bước một

Hãy viết hàm dưới dạng hai đầu nhân với một chuỗi luỹ thừa mà ta chưa biết:
$$ u = \rho^{\,l + 1}\,e^{-\kappa\rho}\,\bigl(c_0 + c_1\rho + c_2\rho^2 + c_3\rho^3 + \dots\bigr) . $$ {#eq:hyd-series}

::: derivation der:hyd-recursion (Quy tắc cho các hệ số)
*Phương trình cho chuỗi.* Gọi dấu ngoặc là $g$. Lấy đạo hàm hai lần của $u = \rho^{\,l + 1}\,e^{-\kappa\rho}\,g$ rồi đặt vào @eq:hyd-unitless. Các số hạng chứa $l(l+1)/\rho^2$ và chứa $\kappa^2$ triệt tiêu, như trong @der:hyd-top. Chia cho hai đầu rồi nhân với $\rho$:
$$ \rho\,g'' + 2\,(l + 1 - \kappa\rho)\,g' + 2\,\bigl(1 - \kappa(l + 1)\bigr)\,g = 0 . $$

*Các số hạng chứa $\rho^k$.* Đạo hàm hạ luỹ thừa xuống một bậc. Vậy $\rho g''$ cho $(k + 1)k\,c_{k+1}$, và $2(l + 1)\,g'$ cho $2(l + 1)(k + 1)\,c_{k+1}$. Số hạng $-2\kappa\rho g'$ cho $-2\kappa k\,c_k$, và số hạng cuối cho $2\,(1 - \kappa(l + 1))\,c_k$.

*Gộp lại.* Với mỗi $k$, tổng phải bằng không. Hai số hạng chứa $c_{k+1}$ có thừa số chung là $k + 1$. Vậy
$$ (k + 1)(k + 2l + 2)\,c_{k+1} = 2\,\bigl[\kappa\,(k + l + 1) - 1\bigr]\,c_k . $$ {#eq:hyd-recursion}
:::

Cỗ máy này đơn giản hơn cỗ máy của dao động tử. Mỗi hệ số cho hệ số kế tiếp. Bắt đầu với $c_0 = 1$, chọn $\kappa$, và mọi hệ số khác theo sau, @fig:hyd-recursion.

::: figure fig:hyd-recursion {fig=q2-08-recursion width=1}
Các hệ số với $l = 0$, cho ba giá trị của $\kappa$. Trong mỗi hàng, con số trên mũi tên là thừa số để đi từ hệ số này sang hệ số kế tiếp. (a) Với $\kappa = 1$, thừa số đầu tiên bằng không. (b) Với $\kappa = \frac12$, thừa số thứ hai bằng không. (c) Với $\kappa = 0{,}6$, không thừa số nào bằng không.
:::

::: example ex:hyd-second-level (Hai trạng thái từ một cỗ máy)
Lấy $\kappa = \frac12$, tức là $\varepsilon = -\frac14$. Hãy tìm các trạng thái có $l = 0$ và có $l = 1$.

*Với $l = 0$.* Khi $k = 0$, quy tắc là $1 \times 2\,c_1 = 2\,[\frac12 - 1]\,c_0$, nên $c_1 = -\frac12$. Khi $k = 1$, dấu ngoặc là $\frac12 \times 2 - 1 = 0$, nên $c_2 = 0$. Mọi hệ số về sau cũng bằng không. Trạng thái là
$$ u = \rho\,\bigl(1 - \tfrac12\rho\bigr)\,e^{-\rho/2} . $$
Nó có một nút tại $\rho = 2$.

*Với $l = 1$.* Khi $k = 0$, dấu ngoặc đã là $\frac12 \times 2 - 1 = 0$. Chuỗi chỉ có $c_0$ và không còn gì khác, nên $u = \rho^2\,e^{-\rho/2}$. Đó là trạng thái của @eq:hyd-top.

*So sánh.* Hai trạng thái có cùng năng lượng, $-\frac14E_\mathrm{R} = -\qty{3.40}{eV}$. Một trạng thái có một nút và không có mômen động lượng. Trạng thái kia không có nút và có $l = 1$.
:::

## Dây xích không có điểm cuối

Thường thì dấu ngoặc trong @eq:hyd-recursion không bao giờ bằng không, và dây xích kéo dài mãi. Khi đó $u$ làm gì ở rất xa? Ở đó các luỹ thừa cao mới đáng kể. Với $k$ lớn, quy tắc gần như là $c_{k+1} = (2\kappa/k)\,c_k$. Chuỗi của $e^{2\kappa\rho}$ cũng có thói quen ấy: các hệ số của nó cũng thay đổi theo một thừa số cỡ $2\kappa/k$. Vậy $g$ lớn lên như $e^{2\kappa\rho}$, và
$$ u \sim e^{2\kappa\rho}\,e^{-\kappa\rho} = e^{+\kappa\rho} . $$
Ta đã đến đây một lần rồi. Ta đã đuổi nghiệm này ra ở đầu phía xa, và nó quay lại qua cửa của chuỗi.

::: figure fig:hyd-runaway {fig=q2-08-runaway width=1 interactive=hyd-tail}
Những nghiệm của @eq:hyd-unitless với $l = 0$, tất cả đều khởi đầu như nhau ở proton. Các con số là giá trị của $\varepsilon$. Với $\varepsilon = -1$ (màu đen), đường cong kết thúc bằng một cái đuôi. Ít năng lượng hơn một chút thì nó chạy lên, nhiều hơn một chút thì nó chạy xuống. Trong hình động, hãy đổi năng lượng và xem cái đuôi lật ở mỗi mức.
:::

@fig:hyd-runaway vẽ một số đường cong ấy. Năng lượng sai 1 % thì từ khoảng $\rho = 3$ trở đi đã nhìn thấy. Sai một phần triệu thì đường cong cầm cự được đến khoảng $\rho = 14$, rồi nó cũng chạy mất. Một electron hầu như chắc chắn ở xa vô tận thì không thuộc về nguyên tử nào cả. Vậy chuỗi phải dừng lại, và điều đó chỉ xảy ra với những năng lượng đặc biệt.

## Các mức

Dây xích dừng sau $c_k$ nếu $\kappa\,(k + l + 1) = 1$. Cả $k$ và $l$ đều là số nguyên từ không trở lên. Vậy $k + l + 1$ cũng là số nguyên, và nó ít nhất bằng 1. Hãy gọi nó là
$$ n = k + l + 1 , \qquad n = 1, 2, 3, \dots $$ {#eq:hyd-n}
Khi đó $\kappa = 1/n$, và năng lượng là $-\kappa^2$ theo đơn vị $E_\mathrm{R}$.

::: theorem thm:hyd-levels (Các mức của hiđrô) {lean="none: a target of the Lean list of Q2, not written yet"}
Các trạng thái liên kết của một electron và một proton hút nhau bằng lực Coulomb có năng lượng
$$ E_n = -\frac{E_\mathrm{R}}{n^2} = -\frac{\mu}{2\hbar^2}\left(\frac{e^2}{4\pi\varepsilon_0}\right)^2\frac{1}{n^2} , \qquad n = 1, 2, 3, \dots $$ {#eq:hyd-levels}
Với một mức $n$, số $l$ có thể là $0, 1, \dots, n - 1$. Hàm $u$ của trạng thái có $n - l - 1$ nút.
:::

Số $n$ gọi là **số lượng tử chính**. Nó quyết định năng lượng, và ngoài nó ra không gì quyết định. Các mức đầu tiên là $-13{,}60$, $-3{,}40$, $-1{,}51$, $-0{,}85$ và $-\qty{0.54}{eV}$. Hãy so @eq:hyd-levels với kết quả của Bohr trong @eq:bhr-energy. Khi có khối lượng rút gọn ở trong, đó là cùng một công thức, không khác một chữ.

Nhưng ý nghĩa của $n$ thì khác. Với Bohr, $n$ là mômen động lượng theo đơn vị $\hbar$, và ông phải áp đặt rằng nó là số nguyên. Ở đây $n$ là $k + l + 1$. Hai thứ đã được đếm gộp: $l$ đếm những đường bằng không trên quả cầu, còn $k$ đếm các nút trên đường đi ra. Cả hai là số nguyên vì không ai có được nửa cái nút. Chẳng ai tự tay đưa chúng vào.

Vì sao $l$ không thể lớn hơn $n - 1$? Công thức nói rằng khi đó $k = n - l - 1$ sẽ âm. Những cái bát của @fig:hyd-wells nói điều ấy bằng hình vẽ. Với $l = n$, đáy bát ở $-1/n(n + 1)$. Nó cao hơn mức $-1/n^2$, mà một trạng thái nằm dưới đáy giếng của mình thì không thể có.

::: figure fig:hyd-ladder {fig=q2-08-ladder width=1}
Các mức của hiđrô, mỗi $l$ một cột. Con số bên cạnh mỗi vạch đếm các giá trị của $m_l$, tức là số trạng thái nằm ở đó. Phía trên mức không, năng lượng nào cũng được phép. Các vạch của dãy Balmer kết thúc ở mức thứ hai.
:::

@fig:hyd-ladder vẽ mọi mức đến $n = 5$. Tên của chúng là các chữ s, p, d và f của Chương 7, có một con số đứng trước. Trong nguyên tử, con số ấy là $n$. Trạng thái có $n = 3$ và $l = 1$ là 3p. Điều này khác với giếng tròn, nơi con số đứng trước đếm các mức trong một cột. Vậy nguyên tử hiđrô không có 1p và không có 2d.

## Phía trên mức không

Nếu năng lượng dương thì sao? Khi đó @eq:hyd-kappa không cho $\kappa$ thực nào, và ở xa thì phương trình là $u'' = -\varepsilon u$. Các nghiệm của nó là sóng. Dù năng lượng là bao nhiêu, chúng cũng không lớn lên mãi, nên không cần gì phải dừng lại. Mọi năng lượng dương đều được phép. Electron từ xa đến, đi ngang qua proton rồi lại ra đi. Nguyên tử đã bị tách ra, và electron được tự do.

Vậy phổ có hai phần. Các mức chen chúc nhau ngay dưới mức không, còn trên mức không thì không có khe nào. Nếu bạn dùng một photon để đưa $\qty{10.2}{eV}$ cho một nguyên tử hiđrô ở trạng thái cơ bản thì nó lên mức thứ hai. Với $\qty{11}{eV}$ thì không có gì xảy ra, vì ở chỗ ấy không có mức nào. Với $\qty{15}{eV}$ thì electron rời đi và mang theo $\qty{1.4}{eV}$.

::: check chk:hyd-series
1. Một trạng thái có $n = 4$ và $l = 1$. Hàm $u$ có bao nhiêu nút? Luỹ thừa cao nhất trong chuỗi là bao nhiêu?
2. Trong @fig:hyd-recursion, các hệ số với $\kappa = 0{,}6$ trở nên nhỏ. Vì sao hàm ấy vẫn không phải là một trạng thái?
3. Một sinh viên viết "mức 3f có năng lượng $-\qty{1.51}{eV}$". Sai ở đâu?
:::
