---
title: Công và thế năng
source: content/E1-electricity-and-magnetism/04-potential/01-pot-work.md
source_hash: "6670781e"
translator: agent
reviewed_by: ""
---

Nâng một quyển sách từ sàn nhà lên một cái kệ. Trọng lực thực hiện cùng một công lên quyển sách, dù bạn nâng nó thẳng lên hay mang nó đi một vòng quanh phòng trước. Ở M1, Chương 6, điều này cho trọng lực một thế năng, $mgh$, và một định luật bảo toàn năng lượng. Lực điện giữa các điện tích đứng yên giảm theo $1/r^2$, giống như trọng lực. Trong mục này, ta chứng tỏ rằng nó có cùng tính chất đó, và ta tìm thế năng của nó.

## Công ở gần một điện tích điểm

Một điện tích $Q$ được giữ cố định tại gốc tọa độ. Một điện tích nhỏ $q$ đi từ một điểm $A$ tới một điểm $B$ theo một đường nào đó. Lực tác dụng lên $q$ là $\mathbf{F} = kqQ\,\hat{\mathbf{r}}/r^2$, trong đó $\hat{\mathbf{r}}$ là vectơ đơn vị hướng từ $Q$ tới $q$. Công của lực này lên $q$ bằng bao nhiêu?

::: derivation der:pot-path-independence (Công của lực do một điện tích điểm gây ra)
Chia đường đi thành những bước nhỏ $\mathrm{d}\mathbf{l}$. Trên một bước, lực thực hiện công
$$ \mathrm{d}W = \mathbf{F}\cdot\mathrm{d}\mathbf{l} = \frac{kqQ}{r^2}\,\hat{\mathbf{r}}\cdot\mathrm{d}\mathbf{l} . $$
Tích $\hat{\mathbf{r}}\cdot\mathrm{d}\mathbf{l}$ là phần của bước nằm dọc theo đường thẳng đi ra từ $Q$, tức là độ biến thiên $\mathrm{d}r$ của khoảng cách tới $Q$. Một bước đi ngang qua đường thẳng đó, trên một vòng tròn quanh $Q$, không làm thay đổi $r$, và lực không thực hiện công trên bước đó. Vậy $\mathrm{d}W = kqQ\,\mathrm{d}r/r^2$. Cộng các bước từ $r_A$, khoảng cách từ $A$ tới $Q$, đến $r_B$:
$$ W_{AB} = \int_{r_A}^{r_B} \frac{kqQ}{r^2}\,\mathrm{d}r = kqQ\left[-\frac{1}{r}\right]_{r_A}^{r_B} = kqQ\left(\frac{1}{r_A} - \frac{1}{r_B}\right) . $$ {#eq:pot-work-point}
Trong kết quả chỉ có hai khoảng cách $r_A$ và $r_B$. Hình dạng của đường đi không xuất hiện ở đó.
:::

::: lean der:pot-path-independence
Lean kiểm tra tích phân của phép suy ra này với $r_A > 0$ và $r_B > 0$. Với tích phân của Mathlib, nó chỉ ra @eq:pot-work-point: tích phân của $kqQ/r^2$ từ $r_A$ tới $r_B$ bằng $kqQ(1/r_A - 1/r_B)$. Bước từ $\hat{\mathbf{r}}\cdot\mathrm{d}\mathbf{l}$ tới $\mathrm{d}r$ không có trong Lean.
:::

@fig:pot-paths cho thấy vì sao. Mọi đường đi đều gần với một bậc thang gồm những bước nhỏ theo phương bán kính và những bước nhỏ dọc theo các vòng tròn quanh $Q$. Các bước dọc theo vòng tròn không sinh công. Các bước theo phương bán kính của hai đường khác nhau giữa $A$ và $B$ đi qua cùng những khoảng cách tới $Q$, nên chúng sinh cùng một công.

::: figure fig:pot-paths {fig=e1-04-paths width=1}
Hai đường đi từ $A$ tới $B$ ở gần một điện tích cố định $Q$. (a) Một đường thẳng và một đường vòng dài. (b) Đường vòng được thay bằng một bậc thang gồm các bước theo phương bán kính và các bước dọc theo các vòng tròn quanh $Q$ (nét đứt). Lực không sinh công trên các bước dọc theo vòng tròn, còn các bước theo phương bán kính cộng lại thành cùng một độ biến thiên của $r$ trên cả hai đường.
:::

## Nhiều điện tích và các vòng kín

Bây giờ cho $q$ chuyển động ở gần nhiều điện tích cố định $Q_1$, $Q_2$, v.v. Theo nguyên lí chồng chất (@law:chg-superposition), lực tác dụng lên $q$ là tổng các lực của từng điện tích, nên công là tổng các công của chúng. Mỗi công chỉ phụ thuộc vào hai đầu của đường đi, nên tổng cũng vậy. Một vật tích điện liên tục là giới hạn của nhiều điện tích nhỏ, và điều đó cũng đúng với nó. Vậy với mọi điện tích đứng yên, công của lực điện lên một điện tích đi từ $A$ tới $B$ không phụ thuộc vào đường đi.

Đi từ $A$ tới $B$ theo một đường và quay về $A$ theo một đường khác. Công trên đường về bằng trừ công trên đường đi, nên tổng công trên vòng kín bằng không. Với $\mathbf{F} = q\mathbf{E}$, trong đó $\mathbf{E}$ là điện trường của Chương 2, và sau khi chia cho $q$,
$$ \oint \mathbf{E}\cdot\mathrm{d}\mathbf{l} = 0 \quad \text{với mọi vòng kín.} $$ {#eq:pot-loop}
Một lực có công trên mọi vòng kín bằng không là một lực thế (M1, Chương 6). Trọng lực và lực đàn hồi của lò xo là lực thế; lực ma sát thì không. Vậy lực điện của các điện tích đứng yên cũng là lực thế.

@eq:pot-loop có một dạng cục bộ. Theo [định lí Stokes]{.idx} (math3:N2, Chương 15), tích phân của $\mathbf{E}$ trên một vòng nhỏ bằng thành phần của rôta $\nabla\times\mathbf{E}$ theo pháp tuyến của vòng, nhân với diện tích của vòng. Vì tích phân đó bằng không với mọi vòng nhỏ theo mọi hướng,
$$ \nabla\times\mathbf{E} = \mathbf{0} . $$ {#eq:pot-curl}
Một trường có rôta bằng không thì không có xoáy: các đường sức của nó không bao giờ khép kín. Các đường sức của Chương 2 bắt đầu trên điện tích dương và kết thúc trên điện tích âm, đúng như điều này nói. Chương 10 cho thấy một từ trường biến thiên tạo ra một điện trường có các đường sức khép kín. Khi đó @eq:pot-loop không còn đúng, và công trên một đơn vị điện tích trên một vòng kín là điện áp của một máy phát điện. Trong chương này, mọi điện tích đều đứng yên.

## Thế năng của hai điện tích

Vì công không phụ thuộc vào đường đi, ta có thể định nghĩa một thế năng $U$, như ở M1. Công của lực từ $A$ tới $B$ bằng độ giảm của thế năng, $W_{AB} = U_A - U_B$. So sánh với @eq:pot-work-point: $U = kqQ/r$, cộng với một hằng số bất kì. Ta chọn hằng số sao cho $U = 0$ khi hai điện tích ở rất xa nhau. Với hai điện tích điểm $q_1$ và $q_2$ cách nhau $r$,
$$ U = \frac{k q_1 q_2}{r} . $$ {#eq:pot-pair-energy}
Đây là **thế năng điện** của cặp điện tích: công mà lực điện thực hiện khi hai điện tích đi từ khoảng cách $r$ ra xa nhau vô cùng. Nó thuộc về cả cặp, không thuộc về riêng một điện tích nào.

Dấu của $U$ cho biết hai điện tích hút hay đẩy nhau, @fig:pot-pair-energy. Với hai điện tích cùng dấu, $U > 0$, và $U$ tăng khi chúng lại gần nhau: bạn phải đẩy chúng lại với nhau, và chúng trả lại năng lượng đó khi bay ra xa nhau. Với hai điện tích trái dấu, $U < 0$, và $U$ giảm khi chúng lại gần nhau: chúng kéo nhau lại, và bạn phải sinh công để tách chúng ra. Một cặp có $U < 0$ mà động năng quá nhỏ để thoát ra thì bị liên kết. Một nguyên tử hiđrô là một cặp như vậy.

::: figure fig:pot-pair-energy {fig=e1-04-pair-energy width=0.8}
Thế năng của hai điện tích theo khoảng cách $r$ giữa chúng, tính theo đơn vị $k|q_1 q_2|/r_0$, trong đó $r_0$ là một khoảng cách quy chiếu. Hai điện tích cùng dấu (đường liền) có $U > 0$, và đường cong đi xuống khi chúng ra xa nhau: lực đẩy chúng ra xa. Hai điện tích trái dấu (nét đứt) có $U < 0$, và đường cong đi lên về phía không: lực kéo chúng lại gần. Lực bằng trừ hệ số góc của đường cong.
:::

Lực bằng trừ hệ số góc của đồ thị $U$, như với mọi lực thế trong một chiều: $F_r = -\mathrm{d}U/\mathrm{d}r = kq_1q_2/r^2$, chính là định luật Coulomb. Một $F_r$ dương đẩy hai điện tích ra xa nhau.

::: example ex:pot-bead-work (Di chuyển một hạt cườm ở gần một quả cầu tích điện)
Một quả cầu nhỏ có $Q = \qty{50}{nC}$ được giữ cố định trên một giá cách điện. Bạn mang một hạt cườm có $q = \qty{2.0}{nC}$ thật chậm từ $\qty{0.30}{m}$ tới $\qty{0.10}{m}$ cách tâm quả cầu. Lực điện thực hiện bao nhiêu công lên hạt cườm, và bạn thực hiện bao nhiêu công?

Theo @eq:pot-work-point, lực điện thực hiện công
$$ W = kqQ\left(\frac{1}{r_A} - \frac{1}{r_B}\right) = \qty{8.99e9}{N m^2/C^2} \times \qty{2.0e-9}{C} \times \qty{5.0e-8}{C} \times \left(\frac{1}{\qty{0.30}{m}} - \frac{1}{\qty{0.10}{m}}\right) = \qty{-6.0e-6}{J} $$
lên hạt cườm. Công này âm vì lực hướng ra xa quả cầu còn hạt cườm đi về phía nó. Bạn di chuyển hạt cườm thật chậm, nên động năng của nó gần như bằng không, và tổng công lên nó bằng không. Tay bạn thực hiện một công dương $\qty{6.0}{\mu J}$ lên hạt cườm. Thế năng của cặp tăng thêm $\qty{6.0}{\mu J}$, từ $\qty{3.0}{\mu J}$ lên $\qty{9.0}{\mu J}$. @fig:pot-bead-work cho thấy các lực, các công và các thế năng. Đường đi không quan trọng: kết quả vẫn như vậy nếu trước đó bạn mang hạt cườm đi một vòng quanh quả cầu.
:::

::: figure fig:pot-bead-work {fig=e1-04-bead-work width=1}
Hạt cườm của @ex:pot-bead-work. (a) Hạt cườm đi thật chậm từ $A$, cách quả cầu $\qty{0.30}{m}$, tới $B$, cách quả cầu $\qty{0.10}{m}$. Lực điện $\mathbf{F}_E$ hướng ra xa quả cầu và tay đẩy hạt cườm về phía quả cầu bằng một lực có cùng độ lớn. (b) Lực điện thực hiện công $\qty{-6.0}{\mu J}$ và tay thực hiện công $\qty{+6.0}{\mu J}$. Công của tay chuyển thành thế năng của cặp, tăng từ $\qty{3.0}{\mu J}$ lên $\qty{9.0}{\mu J}$.
:::

::: example ex:pot-two-protons (Hai proton trong một hạt nhân)
Trong một hạt nhân, hai proton cách nhau khoảng $\qty{2.0}{fm}$ ($\qty{1}{fm} = \qty{1e-15}{m}$). Thế năng điện của chúng bằng bao nhiêu? Nếu không có gì khác giữ chúng lại, chúng sẽ bay ra xa nhau nhanh đến mức nào?

Với $e = \const[4]{e}$,
$$ U = \frac{ke^2}{r} = \frac{\qty{8.99e9}{N m^2/C^2} \times (\const[4]{e})^2}{\qty{2.0e-15}{m}} = \qty{1.15e-13}{J} . $$
Với hai phân tử nước nằm sát nhau, năng lượng của liên kết giữa chúng vào khoảng $\qty{4e-20}{J}$. Năng lượng của hai proton lớn hơn một triệu lần. [Lực hạt nhân mạnh]{.idx key="lực hạt nhân mạnh"}, lực kéo các proton lại với nhau ở những khoảng cách này, phải còn mạnh hơn nữa.

Nếu các proton được thả ra, năng lượng này sẽ trở thành động năng. Do tính đối xứng, mỗi proton nhận một nửa, $\qty{5.75e-14}{J}$, và khi đã ở xa nhau, mỗi proton có tốc độ
$$ v = \sqrt{\frac{2 \times \qty{5.75e-14}{J}}{\const[4]{m_p}}} = \qty{8.3e6}{m/s} , $$
khoảng 3 % tốc độ ánh sáng, nên cơ học Newton là đủ tốt.
:::

Thế năng hấp dẫn của hai proton là $-Gm_\mathrm{p}^2/r = \qty{-9.3e-50}{J}$, nhỏ hơn $10^{36}$ lần, như trong @ex:chg-electric-gravity.

::: check chk:pot-work
1. Một điện tích đi hết một vòng trên một đường tròn có tâm là một điện tích điểm cố định. Lực điện thực hiện bao nhiêu công lên nó?
2. Hai electron cách nhau $\qty{1.0}{nm}$. Thế năng của chúng dương hay âm? Nó tăng hay giảm khi chúng ra xa nhau?
3. Một proton và một electron cách nhau $\qty{0.10}{nm}$. Tìm thế năng của chúng theo jun.
:::
