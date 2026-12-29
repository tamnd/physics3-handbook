---
title: Bậc hai
source: content/Q2-quantum-mechanics/11-perturbation-theory/03-ptb-second.md
source_hash: "461ce6d3"
translator: agent
reviewed_by: ""
---

Bậc một dùng trạng thái cũ và không dùng gì khác. Nhưng khi có gì quấy rầy, trạng thái sẽ nhường, và việc đó tiết kiệm năng lượng. Bao nhiêu? Với một số bài toán, đây không phải là chuyện nhỏ. Nếu bậc một bằng không, bậc hai là tất cả những gì ta có. Nguyên tử hiđrô trong điện trường là một trường hợp như thế.

## Tổng theo các hàng xóm

Các số hạng có $\eta^2$ trong phương trình của @fig:ptb-orders là
$$ \hat{H}_0\,\lvert n^{(2)}\rangle + \hat{H}'\,\lvert n^{(1)}\rangle = E_n^{(0)}\,\lvert n^{(2)}\rangle + E_n^{(1)}\,\lvert n^{(1)}\rangle + E_n^{(2)}\,\lvert n\rangle . $$

::: derivation der:ptb-second (Độ dịch bậc hai)
Nhân từ bên trái với $\langle n\rvert$. Các số hạng có $\lvert n^{(2)}\rangle$ triệt tiêu nhau vì cùng lí do như trước. Số hạng có $E_n^{(1)}$ bằng không, vì ta đã chọn $\langle n|n^{(1)}\rangle = 0$. Còn lại
$$ E_n^{(2)} = \langle n\rvert\hat{H}'\lvert n^{(1)}\rangle . $$
Thay trạng thái @eq:ptb-state vào. Mỗi số hạng chứa $\langle n\rvert\hat{H}'\lvert m\rangle\langle m\rvert\hat{H}'\lvert n\rangle$, tức là một số nhân với liên hợp của nó.
:::

Kết quả là một tổng các bình phương, mỗi bình phương chia cho một khoảng cách giữa hai mức:
$$ E_n^{(2)} = \sum_{m \ne n}\frac{\bigl|\langle m\rvert\hat{H}'\lvert n\rangle\bigr|^2}{E_n^{(0)} - E_m^{(0)}} . $$ {#eq:ptb-second}

::: example ex:ptb-second-step (Lại cái hộp có bậc)
Hãy tìm độ dịch bậc hai của mức thấp nhất trong hộp có bậc.

*Sự nối.* Số hạng nhỏ nối trạng thái 1 với trạng thái 2 bằng $\langle2\rvert\hat{H}'\lvert1\rangle = -\frac{4}{3\pi}V = -0{,}424\,V$. Khoảng cách là $E_1^{(0)} - E_2^{(0)} = -3E_1$. Vậy trạng thái 2 góp $-0{,}0600\,V^2/E_1$.

*Các trạng thái khác.* Trạng thái 3 có cùng tính đối xứng với trạng thái 1 nên không được nối. Trạng thái 4 cho $-0{,}0019$, và phần còn lại còn nhỏ hơn nữa. Cộng mọi số hạng, ta được $-0{,}0625$, tức là $-\frac1{16}$:
$$ E_1 = E_1^{(0)} + \frac{V}{2} - \frac{V^2}{16E_1^{(0)}} + \dots $$

*Kiểm tra.* Với $V = \qty{0.20}{eV}$ và $E_1^{(0)} = \qty{0.3760}{eV}$, số hạng cuối là $-\qty{6.6}{meV}$. Mức nằm ở $\qty{0.4694}{eV}$, khớp hoàn toàn với giá trị chính xác trong @ex:ptb-step.
:::

Ở đây một hàng xóm làm 96 phần trăm công việc. Điều này thường gặp. Muốn ước lượng nhanh, ta lấy mức gần nhất có được nối, và bỏ phần còn lại.

## Các mức đẩy nhau

Hãy nhìn các dấu trong @eq:ptb-second. Bình phương không bao giờ âm, nên dấu là do mẫu số. Một trạng thái $m$ nằm *trên* mức $n$ cho một số hạng âm và đẩy mức ấy xuống. Một trạng thái nằm *dưới* cho một số hạng dương và đẩy nó lên. Hai mức đẩy nhau ra xa, @fig:ptb-push.

::: figure fig:ptb-push {fig=q2-11-push width=1 interactive=ptb-push}
(a) Hai mức cách nhau $D$, trước và sau khi một số hạng nhỏ nối các trạng thái của chúng với con số $W$. (b) Hai mức theo $W$. Đen: chính xác. Đứt nét đỏ: bậc hai. Trên trang web, bạn thay đổi khoảng cách và độ nối, và thấy hai trạng thái trộn vào nhau thế nào.
:::

Sự đẩy là qua lại. Mức 2 làm mức 1 dời đi bao nhiêu thì mức 1 cũng làm mức 2 dời đi bấy nhiêu, theo chiều ngược lại. Và có một mức không có hàng xóm nào ở dưới: trạng thái cơ bản. Mọi hàng xóm của nó đều đẩy từ trên xuống. Vậy ở bậc hai, mức thấp nhất chỉ có thể đi xuống.

::: theorem thm:ptb-ground (Mức thấp nhất đi xuống) {lean="none: a target of the Lean list of Q2 for a finite matrix, not written yet"}
Với mức thấp nhất, $E_1^{(2)} \le 0$, dù số hạng nhỏ là gì.
:::

Với các mức khác, cả hai chiều đều có thể xảy ra. Trong hộp có bậc, mức 2 có tổng $+\frac{3}{64}V^2/E_1$. Mức 1 đẩy nó từ dưới lên mạnh hơn các mức trên đẩy nó xuống. Vì vậy lời đoán trong @ex:ptb-step quá cao với mức này và quá thấp với mức kia.

Bạn thử được quy tắc này trên một bài toán chỉ có hai trạng thái, nơi ta biết đáp số chính xác. Cho hai mức là 0 và $D$, và cho số hạng nhỏ nối hai trạng thái bằng số thực $W$. Bảng số là
$$ \begin{pmatrix} 0 & W \\ W & D \end{pmatrix} , \qquad E_\pm = \frac D2 \pm \sqrt{\frac{D^2}{4} + W^2} . $$ {#eq:ptb-two-levels}
Với $W$ nhỏ, căn bằng $\frac D2 + W^2/D$, sai kém các số hạng có $W^4$. Vậy hai mức là $-W^2/D$ và $D + W^2/D$, đúng như @eq:ptb-second nói. Ở M2, hai dao động tử liên kết có cùng công thức ấy, và ở đó việc hai đường cong rẽ ra gọi là [[avoided-crossing|tránh giao cắt]]. Amoniac trong điện trường cũng tuân theo nó (@eq:brk-ammonia-field).

Và bạn thấy được quy tắc phải hỏng ở đâu. Nếu $D$ thu nhỏ đến cỡ $W$, căn không còn khai triển được như thế nữa. Nếu $D$ bằng không, phân số $W^2/D$ hoàn toàn vô nghĩa. Khi đó đáp số chính xác là $\pm W$. Trường hợp này hay gặp đến mức nó có một mục riêng (@sec:ptb-degenerate).

## Một nguyên tử trong điện trường

Một nguyên tử hiđrô nằm trong điện trường $\mathcal{E}$ hướng theo $z$. Trường kéo electron về một phía và proton về phía kia. Thế năng của electron trong trường là
$$ \hat{H}' = e\,\mathcal{E}\,z , $$ {#eq:ptb-field}
với $z$ tính từ proton. Trường làm gì với trạng thái cơ bản?

Ở bậc một, nó không làm gì. Đám mây 1s là một quả cầu, nên những nơi có $z$ và $-z$ gặp electron như nhau, và trung bình của $z$ bằng không. Một nguyên tử ở trạng thái cơ bản không có [[dipole-moment|mômen lưỡng cực]] của riêng mình.

Ở bậc hai thì có chuyện. Trường nối 1s với các trạng thái p, và một chút của chúng vào trong trạng thái. Đám mây dời sang một phía, @fig:ptb-cloud. Bây giờ nguyên tử *có* mômen lưỡng cực, và chính trường đã tạo ra nó. Với trường yếu, mômen ấy tỉ lệ với trường:
$$ d = \alpha_\mathrm{pol}\,\mathcal{E} , \qquad E_1^{(2)} = -\tfrac12\,\alpha_\mathrm{pol}\,\mathcal{E}^2 . $$ {#eq:ptb-polarizability}
Số $\alpha_\mathrm{pol}$ là [độ phân cực hoá]{.idx} của nguyên tử. Một lưỡng cực $d$ có sẵn sẽ có năng lượng $-d\mathcal{E}$ trong trường (@eq:efl-dipole-energy). Ở đây một nửa năng lượng ấy đã dùng để kéo đám mây ra khỏi dạng của nó.

::: figure fig:ptb-cloud {fig=q2-11-cloud width=1}
Trạng thái cơ bản của hiđrô trong điện trường. (a) Mật độ trong một mặt phẳng đi qua proton, khi không có trường. (b) Cũng mật độ ấy ở bậc một, với trường $\qty{2.6e10}{V/m}$ hướng lên. Electron đi ngược chiều trường. (c) Hiệu của (b) và (a): đỏ ở nơi gặp electron thường xuyên hơn, xám ở nơi gặp ít hơn. Không trường nào trong phòng thí nghiệm tác dụng lên nguyên tử tự do mà mạnh đến thế.
:::

::: example ex:ptb-polarizability (Kẹp giữa hai giới hạn)
Hãy tìm độ phân cực hoá của hiđrô mà không cần tổng chính xác. Trạng thái gần nhất được nối là 2p với $m_l = 0$, và $\langle2\mathrm{p}\rvert z\lvert1\mathrm{s}\rangle = 0{,}745\,a_0$.

*Lập công thức.* Theo @eq:ptb-second và @eq:ptb-polarizability,
$$ \alpha_\mathrm{pol} = 2e^2\sum_m\frac{|\langle m\rvert z\lvert1\mathrm{s}\rangle|^2}{E_m - E_1} . $$

*Ít nhất là bao nhiêu?* Mọi số hạng đều dương. Chỉ lấy số hạng của 2p, với $E_2 - E_1 = \frac34E_\mathrm{R}$. Với $E_\mathrm{R} = e^2/8\pi\varepsilon_0a_0$, bạn được $\alpha_\mathrm{pol} > 2{,}96 \times 4\pi\varepsilon_0a_0^3$.

*Nhiều nhất là bao nhiêu?* Không mẫu số nào nhỏ hơn $\frac34E_\mathrm{R}$. Hãy thay tất cả bằng số này. Khi đó tổng theo mọi trạng thái là $\langle z^2\rangle = a_0^2$ (@eq:brk-closure), và $\alpha_\mathrm{pol} < 5{,}33 \times 4\pi\varepsilon_0a_0^3$.

*Giá trị thật.* Tổng chính xác cho $4{,}5 \times 4\pi\varepsilon_0a_0^3 = \qty{7.42e-41}{C.m^2/V}$. Bạn sẽ tìm ra nó trong @exr:ptb-exact-cloud.

*Các con số.* Một trường mạnh trong phòng thí nghiệm là $\qty{e7}{V/m}$. Nó hạ trạng thái cơ bản xuống $\qty{23}{neV}$. Đám mây dời đi $\alpha_\mathrm{pol}\mathcal{E}/e = \qty{4.6e-15}{m}$. Đó là kích thước của một hạt nhân, bằng một phần 11 000 kích thước của nguyên tử.
:::

Độ phân cực hoá có cỡ của một thể tích, nếu không kể thừa số $4\pi\varepsilon_0$. Nguyên tử lớn thì mềm, nguyên tử nhỏ thì cứng. Con số nhỏ này quyết định vì sao ánh sáng đi trong thuỷ tinh chậm hơn, và vì sao hai nguyên tử trung hoà hút nhau.

::: check chk:ptb-second
1. Mức 3 của hộp có bậc có $E_3^{(2)} = -\frac{1}{144}V^2/E_1$. Những mức nào đẩy nó lên, và những mức nào đẩy nó xuống? Bên nào mạnh hơn?
2. Hai mức cách nhau $\qty{2.0}{eV}$, và $W = \qty{0.10}{eV}$. Mỗi mức dời đi bao xa? Đáp số chính xác là gì?
3. Trong trường $\qty{2e7}{V/m}$, trạng thái cơ bản của hiđrô đi xuống bao nhiêu? Điều gì xảy ra nếu trường đổi chiều?
:::
