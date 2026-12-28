---
title: Quay theo các góc
source: content/Q2-quantum-mechanics/07-three-dimensions-and-angular-momentum/04-agm-angles.md
source_hash: "53972e98"
translator: agent
reviewed_by: ""
---

Cái thang để ngỏ một câu hỏi. Nó cho phép những cột có số nửa nguyên, như $l = \frac12$. Nếu một phân tử quay dùng các số ấy, @eq:agm-turning sẽ cho những vạch có tỉ số 3, 5, 7. Kính thiên văn thì thấy 1, 2, 3. Vì sao phân tử bỏ qua các số nửa nguyên? Ba giao hoán tử không trả lời được. Ta phải trở lại với hàm sóng, và xem một phép quay làm gì với chúng.

## Hai góc và một khoảng cách

Với chiếc hộp, các số $x$, $y$ và $z$ là hợp lí. Với phép quay thì tốt hơn nên nói một điểm ở cách bao xa và theo hướng nào. Hai góc cho ta hướng, @fig:agm-angles. Góc $\theta$ đo từ trục $z$ và đi từ 0 đến $180°$. Góc $\phi$ đi một vòng quanh trục, từ 0 đến $360°$. Khi đó
$$ x = r\sin\theta\cos\phi , \qquad y = r\sin\theta\sin\phi , \qquad z = r\cos\theta . $$ {#eq:agm-angles}
Trên quả địa cầu, $\phi$ là kinh độ, còn $\theta$ là quãng đường đi xuống từ cực Bắc. Có hai hướng đặc biệt là hai cực, $\theta = 0$ và $\theta = 180°$. Ở đó $\phi$ không có nghĩa.

::: figure fig:agm-angles {fig=q2-07-angles width=1}
(a) Khoảng cách $r$ và hai góc của một điểm. (b) Một mảnh nhỏ trên quả cầu bán kính 1. Nó dài $\mathrm{d}\theta$ và rộng $\sin\theta\,\mathrm{d}\phi$.
:::

Một mảnh nhỏ trên quả cầu bán kính 1 có diện tích $\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\phi$. Gần hai cực, các mảnh hẹp lại. Bạn cần thừa số này mỗi khi cộng các xác suất theo mọi hướng. Tất cả các hướng cộng lại được $4\pi$.

## Phép quay quanh trục

Viết theo các góc này thì $\hat{L}_z$ trông ra sao? Bạn không phải tính. Một phép quay góc $\varepsilon$ quanh trục $z$ để nguyên $r$ và $\theta$, và cộng $\varepsilon$ vào $\phi$. Giá trị của hàm mới tại $\phi$ là giá trị cũ tại $\phi - \varepsilon$. Khi $\varepsilon$ nhỏ, đó là $\psi - \varepsilon\,\partial\psi/\partial\phi$. So với @eq:agm-small-turn, bạn thấy
$$ \hat{L}_z = -i\hbar\,\frac{\partial}{\partial\phi} . $$ {#eq:agm-lz-angle}
Nó có dạng của động lượng trên đường thẳng. Các hàm có giá trị xác định của nó cũng là sóng:
$$ -i\hbar\,\frac{\partial\psi}{\partial\phi} = m_l\hbar\,\psi \qquad \text{cho} \qquad \psi = \Theta(\theta)\,e^{im_l\phi} . $$ {#eq:agm-phi-wave}
Thừa số $\Theta$ có thể phụ thuộc vào $\theta$ và $r$, nhưng không phụ thuộc vào $\phi$.

Đây là chỗ khác với đường thẳng. Đi dọc một đường thẳng, bạn không bao giờ quay về. Đi quanh trục thì có. Các góc $\phi$ và $\phi + 2\pi$ là cùng một chỗ, mà ở một chỗ hàm sóng chỉ có một giá trị. Vậy $e^{i2\pi m_l}$ phải bằng 1. Điều này chỉ đúng với các số nguyên:
$$ m_l = 0, \pm 1, \pm 2, \dots $$ {#eq:agm-whole}
Sóng phải nối lại được với chính nó, @fig:agm-ring. Khi đó $l$ cũng là số nguyên, vì $l$ là $m_l$ lớn nhất. Các cột có số nửa nguyên đã biến mất.

::: figure fig:agm-ring {fig=q2-07-ring width=1}
Phần thực của $e^{im\phi}$ quanh một vòng tròn, vẽ thành khoảng cách đến vòng tròn chấm chấm. (a) Với $m = 3$ sóng khép kín. (b) Với $m = 2{,}5$ thì không. Sau trọn một vòng, nó mang dấu ngược lại.
:::

::: example ex:agm-benzene (Các electron của một vòng)
Trong phân tử benzen, sáu nguyên tử cacbon làm thành một vòng bán kính $R = \qty{0.1397}{nm}$, @fig:agm-benzene. Sáu electron có thể chạy quanh cả vòng. Hãy tìm năng lượng nâng một trong số chúng lên mức trống kế tiếp.

*Các mức.* Một electron trên vòng có $L_z = mvR$ và năng lượng $L_z^2/(2mR^2)$. Với @eq:agm-whole ta được
$$ E = \frac{\hbar^2 m_l^2}{2mR^2} . $$ {#eq:agm-ring-levels}
Thừa số là $\hbar^2/(2mR^2) = \qty{1.95}{eV}$. Vậy các mức là 0; 1,95 và $\qty{7.81}{eV}$.

*Các trạng thái.* Mức có $m_l = 0$ có một trạng thái. Mọi mức khác có hai, $+m_l$ và $-m_l$, vì electron có thể chạy quanh theo cả hai chiều.

*Xếp electron.* Mỗi trạng thái có chỗ cho hai electron. Đây là một quy tắc của tự nhiên, và Chương 10 nói về nó. Sáu electron lấp đầy các mức có $m_l = 0$ và $\pm 1$.

*Bước nhảy.* Từ $m_l = \pm 1$ lên $\pm 2$ cần $7{,}81 - 1{,}95 = \qty{5.86}{eV}$. Ánh sáng làm được việc ấy có bước sóng $\qty{212}{nm}$, sâu trong vùng tử ngoại.

*So sánh.* Benzen trong như nước, nên nó không hấp thụ ánh sáng nhìn thấy. Nó có ba dải trong vùng tử ngoại, gần 4,9; 6,2 và $\qty{6.9}{eV}$ [@feng2002]. Mô hình cái vòng cho một con số, và số ấy nằm giữa dải thấp nhất và dải cao nhất. Trong mô hình có bốn bước nhảy cùng năng lượng, từ $\pm 1$ lên $\pm 2$. Các electron đẩy nhau, và điều đó tách bốn bước nhảy ra [@platt1949].
:::

::: figure fig:agm-benzene {fig=q2-07-benzene width=1}
Các electron trên một vòng. (a) Benzen: sáu góc là các nguyên tử cacbon, còn vòng tròn chấm chấm là đường đi trong mô hình. (b) Các mức của @eq:agm-ring-levels. Các chấm là sáu electron, và mũi tên là bước nhảy đầu tiên. (c) Ba dải đo được bên cạnh dải của mô hình.
:::

## Bước theo góc kia

Bây giờ đến góc kia. Các toán tử $\hat{L}_+$ và $\hat{L}_-$ quay hàm quanh những trục nằm ngang, nên chúng làm thay đổi cả hai góc.

::: derivation der:agm-ladder-angles (Cái thang viết theo các góc)
$\hat{L}_+$ chỉ chứa đạo hàm bậc nhất. Vậy viết theo các góc, nó là $A\,\partial/\partial\theta + B\,\partial/\partial\phi$ với hai thừa số chưa biết $A$ và $B$. Nó không có đạo hàm theo $r$, vì phép quay không làm thay đổi khoảng cách. Hai hàm thử là đủ để tìm $A$ và $B$.

*Phép thử thứ nhất: $z$.* Từ @eq:agm-components ta có $\hat{L}_x z = -i\hbar\,y$ và $\hat{L}_y z = i\hbar\,x$. Vậy $\hat{L}_+ z = -\hbar\,(x + iy)$. Hãy chia cho $r$ và viết theo các góc. Ở vế trái, $A\,\partial\cos\theta/\partial\theta$ là $-A\sin\theta$, còn ở vế phải là $-\hbar\sin\theta\,e^{i\phi}$. Vậy $A = \hbar\,e^{i\phi}$.

*Phép thử thứ hai: $x + iy$.* Hàm này có $m_l = 1$, và tính như ở phép thử thứ nhất, bạn được $\hat{L}_+(x + iy) = 0$. Viết theo các góc, hàm ấy là $\sin\theta\,e^{i\phi}$, nên $A\cos\theta\,e^{i\phi} + iB\sin\theta\,e^{i\phi} = 0$. Nghĩa là $B = iA\cos\theta/\sin\theta$.
:::

Làm các bước tương tự cho $\hat{L}_-$, kết quả là
$$ \hat{L}_\pm = \hbar\,e^{\pm i\phi}\left(\pm\frac{\partial}{\partial\theta} + i\,\frac{\cos\theta}{\sin\theta}\,\frac{\partial}{\partial\phi}\right) . $$ {#eq:agm-ladder-angles}
Từ hai bước ấy và $\hat{L}_z$, bạn cũng dựng được bình phương, theo @eq:agm-down-up. @exr:agm-square-angles dẫn bạn đi qua từng bước. Kết quả là
$$ \hat{L}^2 = -\hbar^2\left(\frac{1}{\sin\theta}\,\frac{\partial}{\partial\theta}\sin\theta\,\frac{\partial}{\partial\theta} + \frac{1}{\sin^2\theta}\,\frac{\partial^2}{\partial\phi^2}\right) . $$ {#eq:agm-square-angles}

Bạn có thể tìm các hàm có $L^2$ xác định bằng cách giải phương trình này. Cái thang giúp ta làm dễ hơn. Ở bậc trên cùng $\hat{L}_+$ cho không, và $m_l = l$. Vậy $\Theta' = l\,\frac{\cos\theta}{\sin\theta}\,\Theta$, và nghiệm là
$$ \psi_{l,l} \propto \sin^l\theta\;e^{il\phi} . $$ {#eq:agm-top-function}
Khi $l$ lớn, hàm này chỉ sống gần xích đạo, $\theta = 90°$. Đó là điều bạn chờ đợi ở một thứ chạy quanh trục $z$. Mọi hàm khác của cột đều đến từ hàm này, từng bước một, nhờ $\hat{L}_-$.

::: example ex:agm-l-one-functions (Ba hàm có $l = 1$)
Hãy bắt đầu từ trên cùng và đi xuống.

*Trên cùng.* Hàm là $\sin\theta\,e^{i\phi}$. Bình phương của nó, cộng theo mọi hướng, là $2\pi\int_0^\pi \sin^3\theta\,\mathrm{d}\theta = 8\pi/3$. Vậy thừa số chuẩn hoá là $\sqrt{3/8\pi}$. Phần lớn sách đặt một dấu trừ trước nó, và ta cũng làm thế. Dấu ấy không làm thay đổi xác suất nào.

*Xuống một bước.* Theo @eq:agm-ladder-angles
$$ \hat{L}_-\,\bigl(\sin\theta\,e^{i\phi}\bigr) = \hbar\,e^{-i\phi}\,\bigl(-\cos\theta - \cos\theta\bigr)\,e^{i\phi} = -2\hbar\cos\theta . $$
Theo @eq:agm-roots, bước này có thừa số $\hbar\sqrt2$. Chia cho nó, ta được hàm tiếp theo là $2\sqrt{3/8\pi}\,\cos\theta/\sqrt2 = \sqrt{3/4\pi}\,\cos\theta$.

*Thêm một bước.* Cũng như thế, bạn được $\sqrt{3/8\pi}\,\sin\theta\,e^{-i\phi}$. Bước tiếp theo cho không.
$$ \psi_{1,\pm 1} = \mp\sqrt{\frac{3}{8\pi}}\,\sin\theta\,e^{\pm i\phi} , \qquad \psi_{1,0} = \sqrt{\frac{3}{4\pi}}\,\cos\theta . $$ {#eq:agm-l-one}

*Nhìn lại.* Nhân với $r$, đó chính là $x + iy$, $z$ và $x - iy$, chỉ khác một thừa số. Ta đã gặp chúng trong @ex:agm-three-functions, khi chưa có cái thang nào.
:::

## Với một nửa thì hỏng ở đâu

Hãy thử làm như thế với $l = \frac12$. Theo @eq:agm-top-function, hàm trên cùng là $\sqrt{\sin\theta}\,e^{i\phi/2}$. Sau trọn một vòng nó mang dấu ngược lại. Chừng ấy đã đủ để loại nó. Nhưng còn một lí do thứ hai, và lí do này không cần đến trọn một vòng. Hãy bước xuống một lần:
$$ \hat{L}_-\,\bigl(\sqrt{\sin\theta}\,e^{i\phi/2}\bigr) = -\hbar\,\frac{\cos\theta}{\sqrt{\sin\theta}}\,e^{-i\phi/2} . $$ {#eq:agm-half-step}
Theo quy tắc của cái thang, đây phải là bậc dưới cùng, và bước tiếp theo phải cho không. Theo tính đối xứng, bậc dưới cùng là $\sqrt{\sin\theta}\,e^{-i\phi/2}$. Hai hàm này không khớp nhau. Hàm vừa tìm được thậm chí còn tiến ra vô cùng ở cả hai cực. Cái thang gãy ở giữa chừng.

Hai cực cũng quyết định về mọi số khác. Hãy lấy $m_l = 0$ và một số $l$ bất kì trong phương trình của $\hat{L}^2$. Bao giờ bạn cũng tìm được một nghiệm trơn tru ở cực Bắc. Hãy theo nó xuống đến cực Nam. Nếu $l$ là số nguyên, nó đến nơi với một giá trị hữu hạn. Nếu không, nó chạy ra vô cùng, @fig:agm-poles. Các nghiệm này là những hàm Legendre (math3:N4, Chương 8).

::: figure fig:agm-poles {fig=q2-07-poles width=0.85}
Các nghiệm có $m_l = 0$ bắt đầu với giá trị 1 ở cực Bắc, vẽ theo góc $\theta$. Với $l = 1$ và $l = 2$, chúng kết thúc ở $-1$ và $+1$. Với $l = 1{,}2$ và $l = 1{,}8$, chúng tiến ra vô cùng ở cực Nam.
:::

Vậy câu hỏi mở đầu chương đã có lời đáp. Một phân tử trong không gian có $l = 0, 1, 2, 3, \dots$, và không có gì ở giữa. Vạch đầu tiên đi từ $l = 1$ xuống $l = 0$, vạch thứ hai từ 2 xuống 1. Danh sách ngắn vì hai lí do. Các thành phần không giao hoán, và trọn một vòng quay thì đưa ta về chỗ cũ.

::: check chk:agm-angles
1. Một trạng thái có hàm sóng $\sin\theta\cos\theta\,e^{i\phi}$. $L_z$ bằng bao nhiêu? Hãy dùng $\hat{L}_+$ để thử xem nó có phải là bậc trên cùng của một cái thang không.
2. Hàm nào sau đây có thể là hàm sóng trên một cái vòng: $\cos 2\phi$, $\cos\frac{\phi}{2}$, $\sin^2\phi$, $\phi$?
3. Một hạt ở trạng thái $\lvert 1, 0\rangle$. Bạn gặp nó nhiều hơn ở đâu, gần hai cực hay gần xích đạo? Ở đó nó có đứng yên không?
:::
