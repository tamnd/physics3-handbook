---
title: "Lực cản lên một quả cầu"
source: content/F1-estimation-scaling-and-dimensional-analysis/05-pi-theorem/05-bpi-drag.md
source_hash: "b33586a6"
translator: agent:f1
reviewed_by: ""
---

@ex:bpi-repeating đã tìm hai nhóm cho lực cản lên một quả cầu nhẵn. Với hệ số cản của @eq:bpi-cd thay cho nhóm thứ nhất, định luật là
$$ C_\mathrm{D} = f(\mathrm{Re}) . $$ {#eq:bpi-drag-law}
Định luật đúng với một quả cầu nhẵn chuyển động với tốc độ không đổi, xa các thành và xa mặt thoáng của chất lưu, và chậm hơn nhiều so với âm thanh trong chất lưu. Tốc độ âm thanh không có trong danh sách, nên một quả cầu nhanh cần thêm một nhóm. Với các điều kiện đó, năm đại lượng trở thành một đường cong. Một quả bóng trong không khí và một hạt cườm trong dầu có cùng một giá trị $\mathrm{Re}$ thì có cùng một giá trị $C_\mathrm{D}$.

Định lí không cho $f$. Các thí nghiệm cho nó. @fig:bpi-drag-curve cho thấy đường cong từ công thức thực nghiệm của Morrison, một công thức duy nhất được khớp với lực cản đo được của các quả cầu, từ dòng chảy chậm đến $\mathrm{Re} = 10^{6}$ [@morrison2016].

::: figure fig:bpi-drag-curve {fig=f1-05-drag-curve width=1 interactive=bpi-drag-curve}
Hệ số cản của một quả cầu nhẵn theo số Reynolds, trên các trục log-log, từ công thức thực nghiệm của Morrison. Đường nét đứt là định luật Stokes cho dòng chảy chậm. Dấu chấm là quả bóng của @ex:bpi-same-re, trong không khí hoặc trong nước.
:::

## Giới hạn chậm

Khi $\mathrm{Re}$ nhỏ hơn 1 rất nhiều, lực nhớt lớn hơn lực quán tính rất nhiều. Khi đó khối lượng riêng của chất lưu không thể làm thay đổi lực cản, và $\rho$ rời khỏi danh sách. Danh sách $F$, $v$, $D$, $\eta$ có hạng 3 và một nhóm, $F/(\eta v D)$, nên nhóm này là một hằng số: $F = C\eta v D$. Lí thuyết đầy đủ của Stokes cho $C = 3\pi$, nên
$$ F = 3\pi\eta D v , \qquad C_\mathrm{D} = \frac{24}{\mathrm{Re}} . $$ {#eq:bpi-stokes}
Dạng thứ hai suy ra từ @eq:bpi-cd với $A = \pi D^{2}/4$. Trên các trục log-log nó là đường thẳng có độ dốc $-1$ trong @fig:bpi-drag-curve. Tại $\mathrm{Re} = 0.1$ công thức thực nghiệm cho 240,2, và định luật cho 240. Tại $\mathrm{Re} = 1$ định luật thấp hơn 3 %, và tại $\mathrm{Re} = 10$ nó thấp hơn 40 %. Các giọt sương mù, bụi và các hạt cườm rơi chậm trong mật ong nằm trong khoảng này.

## Giới hạn nhanh

Khi $\mathrm{Re}$ lớn, lực nhớt nhỏ so với lực quán tính, và đường cong gần như nằm ngang. Từ $\mathrm{Re} = 10^{3}$ đến $2 \times 10^{5}$ công thức thực nghiệm cho $C_\mathrm{D}$ trong khoảng 0,39 đến 0,48. Nếu $C_\mathrm{D}$ không phụ thuộc vào $\mathrm{Re}$, $\eta$ bị loại ra, và $F = C_\mathrm{D}\frac{1}{2}\rho v^{2} A$. Đó là định luật lực cản của Chương 4, $F = C\rho v^{2} A$, và bây giờ ta biết phạm vi của điều kiện của nó.

Gần $\mathrm{Re} = 3 \times 10^{5}$ đường cong giảm nhanh, xuống 0,173 tại $3 \times 10^{5}$ trong công thức thực nghiệm. Đó là khủng hoảng lực cản: lớp chất lưu mỏng sát bề mặt trở nên rối, và dòng chảy rời khỏi mặt sau của quả cầu muộn hơn. Tập B1 cho thấy các cầu thủ dùng nó với một quả bóng như thế nào. Các nhóm không dự đoán được khủng hoảng. Chúng chỉ nói rằng nó xảy ra tại cùng một giá trị $\mathrm{Re}$ với mọi quả cầu nhẵn.

::: example ex:bpi-same-re (Một quả bóng trong không khí và trong nước)
Một quả bóng nhẵn đường kính 0,10 m chuyển động với tốc độ 15 m/s trong không khí, với $\rho = \qty{1.204}{kg/m^3}$ và $\eta = \qty{1.81e-5}{Pa.s}$. (a) Tìm $\mathrm{Re}$ và lực cản. (b) Ở tốc độ nào trong nước, $\rho = \qty{998}{kg/m^3}$ và $\eta = \qty{1.002e-3}{Pa.s}$, quả bóng có cùng $\mathrm{Re}$? (c) Tìm lực cản trong nước ở tốc độ đó.

*Số Reynolds.* $\mathrm{Re} = 1.204 \times 15 \times 0.10/(1.81 \times 10^{-5}) = 9.98 \times 10^{4}$. Công thức thực nghiệm cho $C_\mathrm{D} = 0.426$.

*Lực cản trong không khí.* $A = \pi (0.05\ \mathrm{m})^{2} = \qty{7.85e-3}{m^2}$. Khi đó $F = 0.426 \times \frac{1}{2} \times 1.204 \times 15^{2} \times 7.85 \times 10^{-3} = \qty{0.453}{N}$.

*Tốc độ trong nước.* Cùng một giá trị $\mathrm{Re}$ cần cùng một giá trị $vD\rho/\eta$. Tỉ số $\eta/\rho$ là $\qty{1.503e-5}{m^2/s}$ với không khí và $\qty{1.004e-6}{m^2/s}$ với nước, nhỏ hơn 15,0 lần. Vậy tốc độ trong nước là $v = \qty{1.002}{m/s}$.

*Lực cản trong nước.* $C_\mathrm{D}$ vẫn là 0,426, nên $F = 0.426 \times \frac{1}{2} \times 998 \times 1.002^{2} \times 7.85 \times 10^{-3} = \qty{1.67}{N}$.

*Kiểm tra.* Tỉ số của hai lực là $\rho v^{2}$ trong nước chia cho $\rho v^{2}$ trong không khí, $3.70$. Quả bóng chậm hơn 15 lần trong nước, nhưng nước đặc hơn 829 lần.
:::

::: example ex:bpi-car-drag (Lực cản lên một ô tô)
Một phép thử ô tô trong hầm gió cho $C_\mathrm{D} = 0.30$ với diện tích chính diện $A = \qty{2.2}{m^2}$. Ô tô dài 4,5 m. (a) Tìm lực cản và công suất chống lại lực cản ở 30 m/s trong không khí của @ex:bpi-same-re. (b) Tìm $\mathrm{Re}$ với chiều dài của ô tô.

*Lực cản.* $F = 0.30 \times \frac{1}{2} \times 1.204 \times 30^{2} \times 2.2 = \qty{358}{N}$.

*Công suất.* $P = F v = 358 \times 30 = \qty{10.7}{kW}$. Nó tăng theo $v^{3}$ khi $C_\mathrm{D}$ không đổi: ở tốc độ gấp đôi, ô tô cần công suất chống lại lực cản gấp 8 lần.

*Số Reynolds.* $\mathrm{Re} = 1.204 \times 30 \times 4.5/(1.81 \times 10^{-5}) = 9.0 \times 10^{6}$.

*Điều kiện.* Giá trị 0,30 đúng ở 30 m/s nếu phép thử trong hầm gió có cùng $\mathrm{Re}$, hoặc nếu $C_\mathrm{D}$ của ô tô không thay đổi theo $\mathrm{Re}$ trong khoảng này. Chương 6 cho thấy một phép thử trên mô hình thỏa mãn điều kiện này như thế nào.
:::

::: check chk:bpi-drag
1. Một giọt nước đường kính 10 µm rơi trong không khí với tốc độ $\qty{3.0e-3}{m/s}$. Tìm $\mathrm{Re}$. Định luật lực cản nào đúng?
2. Trong giới hạn chậm, lực cản thay đổi bao nhiêu lần khi đường kính tăng gấp đôi ở cùng một tốc độ?
3. Hai quả cầu nhẵn có cùng một giá trị $\mathrm{Re}$. Một quả có đường kính gấp đôi quả kia trong cùng một chất lưu. Tìm tỉ số các tốc độ của chúng.
:::
