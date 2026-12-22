---
title: Điện thế
source: content/E1-electricity-and-magnetism/04-potential/02-pot-potential.md
source_hash: "52711a30"
translator: agent
reviewed_by: ""
---

Giữ một điện tích nhỏ tại một điểm gần một quả cầu tích điện, rồi thay nó bằng một điện tích lớn gấp đôi tại cùng điểm đó. Theo @eq:pot-pair-energy, thế năng cũng lớn gấp đôi. Chia mỗi thế năng cho điện tích tương ứng, bạn được cùng một con số, và con số này thuộc về vị trí. Ở Chương 2, ta cũng chia như vậy lực tác dụng lên một điện tích thử cho điện tích của nó và được điện trường.

## Năng lượng trên một đơn vị điện tích

::: definition def:pot-potential (Điện thế)
Đặt một điện tích thử nhỏ $q_0$ tại một điểm, các điện tích khác được giữ cố định. Thế năng điện của nó tại đó là $U$. **Điện thế** tại điểm đó là
$$ V = \frac{U}{q_0} . $$ {#eq:pot-potential}
Hiệu điện thế giữa hai điểm $A$ và $B$ bằng trừ công của điện trường trên một đơn vị điện tích dọc theo một đường bất kì từ $A$ tới $B$:
$$ V_B - V_A = -\int_A^B \mathbf{E}\cdot\mathrm{d}\mathbf{l} . $$ {#eq:pot-difference}
:::

Điện thế, cũng như điện trường, là một tính chất của vị trí, do các điện tích khác tạo ra. Nó không phụ thuộc vào $q_0$. Khác với điện trường, nó là một con số không có hướng, nên dễ tính và dễ vẽ hơn. Chỉ hiệu của $V$ mới có ý nghĩa: ta có thể cộng cùng một hằng số vào $V$ ở mọi nơi mà không lực nào thay đổi. Việc chọn điểm có $V = 0$ là việc chọn gốc của điện thế. Với các điện tích nằm trong một vùng hữu hạn, ta chọn $V = 0$ ở rất xa. Trong một mạch điện, ta chọn $V = 0$ tại một dây, gọi là dây nối đất.

Đơn vị SI của điện thế là **vôn**, $\qty{1}{V} = \qty{1}{J/C}$. Một hiệu điện thế còn được gọi là một [điện áp]{.idx}. Giờ ta có thể viết đơn vị của điện trường, N/C, thành V/m: $\qty{1}{N/C} = \qty{1}{N m/(C m)} = \qty{1}{J/(C m)} = \qty{1}{V/m}$. Từ nay ta cho điện trường theo V/m.

Bây giờ ta có thể trả lời câu hỏi của chương. Con số "1,5 V" trên một viên pin là hiệu điện thế giữa hai cực của nó. Mỗi culông điện tích đi qua một bóng đèn từ cực dương tới cực âm nhận $\qty{1.5}{J}$ từ lực điện, và bóng đèn biến năng lượng đó thành ánh sáng và nhiệt. Bên trong viên pin, các phản ứng hóa học đẩy mỗi culông trở lên cực dương và lại cho nó $\qty{1.5}{J}$. Vậy con số trên một cục [pin]{.idx} là một năng lượng trên một đơn vị điện tích. Một viên pin lớn và một viên pin nhỏ cho cùng một năng lượng trên mỗi culông, vì cùng một phản ứng hóa học vận hành cả hai. Viên pin lớn có thể đưa được nhiều culông hơn trước khi hết điện.

Khi một điện tích $q$ đi từ $A$ tới $B$, thế năng của nó thay đổi một lượng
$$ \Delta U = q\,(V_B - V_A) . $$ {#eq:pot-energy-change}
Nếu chỉ có lực điện sinh công lên nó, động năng của nó thay đổi đúng một lượng như vậy nhưng ngược dấu, nên
$$ K + qV = \text{hằng số} . $$ {#eq:pot-energy-conservation}
Một điện tích dương chạy nhanh lên khi nó đi về phía điện thế thấp hơn, như một quả bóng chạy nhanh lên khi nó lăn xuống dốc. Một điện tích âm chạy nhanh lên khi nó đi về phía điện thế cao hơn.

## Electronvôn

Một electron đi qua một hiệu điện thế $\qty{1}{V}$, từ điện thế thấp tới điện thế cao, nhận được động năng $e \times \qty{1}{V}$. Lượng này là một đơn vị năng lượng, **electronvôn**:
$$ \qty{1}{eV} = e \times \qty{1}{V} = \const[full]{e} \times \qty{1}{V} = \qty{1.602176634e-19}{J} . $$ {#eq:pot-electronvolt}
Từ năm 2019, điện tích nguyên tố là chính xác, nên giá trị này cũng chính xác. Electronvôn hợp với năng lượng của nguyên tử và phân tử. Cùng với các bội số keV, MeV, GeV và TeV, nó cũng hợp với hạt nhân và các hạt cơ bản. @fig:pot-electronvolt đặt một số năng lượng trên cùng một thang.

::: figure fig:pot-electronvolt {fig=e1-04-electronvolt width=1}
Các năng lượng tính bằng electronvôn trên một thang lũy thừa của mười. Từ trái sang phải: năng lượng nhiệt $k_\mathrm{B}T$ ở nhiệt độ phòng, các photon của ánh sáng nhìn thấy, và năng lượng để giải phóng electron của nguyên tử hiđrô. Tiếp theo là electron được tăng tốc qua $\qty{100}{V}$ trong @ex:pot-electron-gun, và năng lượng của một ống tia X. Bên phải: năng lượng nghỉ $mc^2$ của electron, năng lượng của sự phân hạch một hạt nhân urani và năng lượng nghỉ của proton.
:::

::: example ex:pot-electron-gun (Một electron được tăng tốc qua 100 V)
Trong một [súng electron]{.idx}, @fig:pot-electron-gun, các electron rời một catốt nóng với tốc độ gần như bằng không. Chúng được tăng tốc về phía một anốt có điện thế cao hơn catốt $\qty{100}{V}$, và một số đi qua một lỗ trên anốt. Chúng chạy nhanh đến mức nào? Một proton sẽ chạy nhanh đến mức nào sau cùng một hiệu điện thế, đi từ anốt tới catốt?

Electron có điện tích $-e$, và nó đi từ $V = 0$ tới $V = \qty{100}{V}$. Theo @eq:pot-energy-conservation, động năng của nó tăng thêm $e \times \qty{100}{V} = \qty{100}{eV} = \qty{1.602e-17}{J}$. Khi đó
$$ v = \sqrt{\frac{2K}{m_\mathrm{e}}} = \sqrt{\frac{2 \times \qty{1.602e-17}{J}}{\const[4]{m_e}}} = \qty{5.93e6}{m/s} . $$
Tốc độ này bằng 1,98 % tốc độ ánh sáng. Động năng là $\qty{100}{eV}$ còn năng lượng nghỉ của electron là $m_\mathrm{e}c^2 = \qty{511}{keV}$, nên tỉ số của chúng là $2{,}0 \times 10^{-4}$, và công thức Newton cho $K$ đúng tới vài phần $10^4$.

Proton nhận cùng một năng lượng, $\qty{100}{eV}$, vì điện tích của nó có cùng độ lớn. Khối lượng của nó lớn hơn 1836 lần, nên tốc độ của nó nhỏ hơn $\sqrt{1836} = 42{,}85$ lần, tức là $\qty{1.38e5}{m/s}$. Cùng một điện áp cho hai hạt cùng một năng lượng, nhưng không cho cùng một tốc độ.
:::

::: figure fig:pot-electron-gun {fig=e1-04-electron-gun width=1}
(a) Một súng electron: các electron rời catốt nóng ở $V = 0$ và bị kéo về phía anốt ở $V = \qty{100}{V}$. (b) Dọc theo khe, điện thế tăng và thế năng $-eV$ của một electron giảm. Động năng tăng đúng một lượng như vậy, nên tổng vẫn bằng không.
:::

## Điện thế của một điện tích điểm

Một điện tích điểm $q$ tại gốc tọa độ và một điện tích thử $q_0$ ở khoảng cách $r$ có năng lượng $U = kqq_0/r$ theo @eq:pot-pair-energy, với $U = 0$ khi chúng ở xa nhau. Chia cho $q_0$:
$$ V = \frac{kq}{r} = \frac{1}{4\pi\varepsilon_0}\frac{q}{r} . $$ {#eq:pot-point}
Quanh một điện tích dương, điện thế dương, và nó tăng không giới hạn khi ta lại gần. Quanh một điện tích âm, điện thế âm. Cả hai đều tiến về không ở rất xa, @fig:pot-point-surface. Độ lớn của chúng giảm theo $1/r$, chậm hơn điện trường, vốn giảm theo $1/r^2$.

::: figure fig:pot-point-surface {fig=e1-04-point-surface width=1 interactive=potential-surface}
Điện thế $V = kq/r$ của một điện tích điểm dương, vẽ thành độ cao trên mặt phẳng, với các đường đồng mức của $V$ ở bên dưới. Mặt được cắt ở một độ cao lớn nhất gần điện tích, nơi $V$ tăng không giới hạn. Mặt càng dốc thì điện trường càng mạnh.
:::

Với nhiều điện tích điểm, các điện thế cộng lại với nhau, vì các năng lượng cộng lại:
$$ V = \sum_i \frac{kq_i}{r_i} , $$ {#eq:pot-superposition}
trong đó $r_i$ là khoảng cách từ điểm đang xét tới $q_i$. Đây là một tổng của những con số có dấu, không phải của các vectơ. Điều đó làm cho điện thế dễ tính hơn điện trường rất nhiều.

::: example ex:pot-hydrogen (Năng lượng của electron trong nguyên tử hiđrô)
Trong mô hình đơn giản nhất của nguyên tử hiđrô, electron chuyển động trên một đường tròn bán kính $a_0 = \const[4]{a_0}$ quanh proton. Tìm điện thế của proton tại chỗ electron, thế năng của electron, động năng của nó và năng lượng toàn phần của nó, theo electronvôn.

Điện thế của proton ở khoảng cách $a_0$ là
$$ V = \frac{ke}{a_0} = \frac{\qty{8.988e9}{N m^2/C^2} \times \const[4]{e}}{\const[4]{a_0}} = \qty{27.2}{V} . $$
Electron có điện tích $-e$, nên thế năng của nó là $U = -e \times \qty{27.2}{V} = \qty{-27.2}{eV}$, tức là $\qty{-4.36e-18}{J}$. Trên đường tròn, lực hút đóng vai trò lực hướng tâm: $m_\mathrm{e}v^2/a_0 = ke^2/a_0^2$, nên $K = \tfrac12 m_\mathrm{e}v^2 = ke^2/(2a_0) = -U/2 = \qty{13.6}{eV}$. Năng lượng toàn phần là $K + U = \qty{-13.6}{eV}$. Để giải phóng electron, bạn phải cho nó $\qty{13.6}{eV}$, @fig:pot-hydrogen. Năng lượng đo được để giải phóng electron của một [nguyên tử hiđrô]{.idx sub="năng lượng ion hóa của"} là $\qty{13.6}{eV}$. Tập Q1 giải thích vì sao mô hình này, vốn sai ở hình ảnh quỹ đạo, lại cho đúng năng lượng.
:::

::: figure fig:pot-hydrogen {fig=e1-04-hydrogen width=0.8}
Các năng lượng của electron trong nguyên tử hiđrô theo mô hình đường tròn, tính bằng eV. Thế năng là $-27{,}2$ eV, động năng là $+13{,}6$ eV, và tổng của chúng là $-13{,}6$ eV (nét đứt). Một năng lượng 13,6 eV đưa electron tới $E = 0$, ở rất xa và đứng yên.
:::

## Lưỡng cực

Một lưỡng cực gồm một điện tích $+q$ và một điện tích $-q$ cách nhau $d$ (@sec:efl-dipole). Đặt lưỡng cực dọc theo trục $x$ với tâm tại gốc tọa độ. Tại một điểm $x > d/2$ trên trục, @eq:pot-superposition cho
$$ V = \frac{kq}{x - d/2} - \frac{kq}{x + d/2} = \frac{kqd}{x^2 - d^2/4} . $$ {#eq:pot-dipole-axis-exact}
Ở xa, khi $x \gg d$, $V \approx kp/x^2$, với mômen lưỡng cực $p = qd$. Tại một điểm ở khoảng cách $r \gg d$ theo một hướng hợp với trục một góc $\theta$, đo từ phía $+q$, hai khoảng cách chênh nhau khoảng $d\cos\theta$, và các bước tương tự cho
$$ V \approx \frac{kp\cos\theta}{r^2} . $$ {#eq:pot-dipole}
Điện thế của một lưỡng cực giảm theo $1/r^2$, nhanh hơn một bậc so với điện thế của một điện tích, vì hai điện tích gần như triệt tiêu nhau. Trên đường trung trực, $\theta = 90^\circ$, $V = 0$ ở mọi khoảng cách.

::: example ex:pot-dipole-axis (Điện thế trên trục của một lưỡng cực)
Một lưỡng cực có $q = \qty{1.0}{nC}$ và $d = \qty{4.0}{cm}$. Tìm điện thế trên trục của nó, cách tâm $\qty{10}{cm}$, về phía $+q$. So sánh với công thức cho vùng xa.

Điểm này cách $+q$ một khoảng $\qty{8.0}{cm}$ và cách $-q$ một khoảng $\qty{12}{cm}$:
$$ V = \qty{8.99e9}{N m^2/C^2} \times \qty{1.0e-9}{C} \times \left(\frac{1}{\qty{0.080}{m}} - \frac{1}{\qty{0.120}{m}}\right) = \qty{37.5}{V} . $$
Công thức cho vùng xa cho $kp/x^2 = \qty{8.99e9}{N m^2/C^2} \times \qty{4.0e-11}{C m}/(\qty{0.10}{m})^2 = \qty{36.0}{V}$, thấp hơn 4 %. Theo @eq:pot-dipole-axis-exact, tỉ số của hai giá trị là $1 - d^2/(4x^2) = 0{,}96$. @fig:pot-axis-potential cho thấy điện thế đúng và điện thế vùng xa dọc theo cả trục.
:::

::: figure fig:pot-axis-potential {fig=e1-04-axis-potential width=0.8}
Điện thế dọc theo trục của lưỡng cực trong @ex:pot-dipole-axis, với $+q$ tại $x = 2$ cm và $-q$ tại $x = -2$ cm. Điện thế đúng (đường liền) tiến tới $\pm\infty$ tại các điện tích và bằng không tại tâm. Công thức cho vùng xa $kp/x^2$ kèm theo dấu của nó (nét đứt) khớp với điện thế đúng khi cách xa hơn khoảng 10 cm. Điểm chấm đánh dấu ví dụ.
:::

## Điện áp lớn đến mức nào?

Điện áp lớn nhất mà một vật tích điện có thể giữ được trong không khí bị giới hạn bởi sự đánh thủng của không khí, vào khoảng $E_\mathrm{b} = \qty{3e6}{V/m}$ (@sec:efl-field) [@purcell2013]. Một quả cầu kim loại bán kính $R$ mang điện tích $Q$, ở xa các điện tích khác, ở bên ngoài, giống như một điện tích điểm đặt tại tâm của nó (Chương 3). Vậy điện thế của nó là $V = kQ/R$, và điện trường tại bề mặt của nó là $E = kQ/R^2 = V/R$. Không khí bị đánh thủng khi $V/R$ đạt tới $E_\mathrm{b}$, nên điện thế lớn nhất là
$$ V_\mathrm{max} = E_\mathrm{b}R . $$ {#eq:pot-sphere-limit}
Một quả cầu lớn giữ được một điện áp lớn, còn một mũi nhọn gần như không giữ được gì.

::: estimate est:pot-knuckle (Điện áp của cơ thể bạn trước khi có tia lửa điện)
@est:efl-spark đã thấy rằng một khớp ngón tay bán kính $\qty{1}{cm}$ phóng tia lửa khi điện tích của nó đạt khoảng $\qty{30}{nC}$. Theo @eq:pot-sphere-limit, điện thế của nó khi đó vào khoảng $\qty{3e6}{V/m} \times \qty{0.01}{m} = \qty{3e4}{V}$. Một tia lửa nhảy qua một khe $\qty{3}{mm}$ cần một điện trường $E_\mathrm{b}$ trên khe đó, tức là một điện áp gần $\qty{3e6}{V/m} \times \qty{0.003}{m} = \qty{9}{kV}$. Cả hai ước lượng đều nói rằng bạn cao hơn tay nắm cửa vài nghìn vôn. Thế nhưng tia lửa không làm hại bạn. Năng lượng của nó cỡ $QV$, ở đây là $\qty{3e-8}{C} \times \qty{3e4}{V} \approx \qty{1}{mJ}$, và nó kéo dài một micrô giây hoặc ngắn hơn. Một điện thế cao tự nó không nguy hiểm: điều quan trọng là năng lượng và dòng điện mà nó có thể tạo ra (Chương 6).
:::

::: estimate est:pot-van-de-graaff (Máy phát Van de Graaff)
Một [máy phát Van de Graaff]{.idx} ở trường học có một vòm kim loại bán kính khoảng $R = \qty{0.15}{m}$. Theo @eq:pot-sphere-limit, nó có thể đạt tới
$$ V_\mathrm{max} = \qty{3e6}{V/m} \times \qty{0.15}{m} = \qty{4.5e5}{V} , $$
khoảng $\qty{450}{kV}$, với điện tích $Q = V_\mathrm{max}R/k = \qty{7.5}{\mu C}$ trên vòm. Năm 1933, Robert Van de Graaff, Karl Compton và Lester Van Atta mô tả một máy cho $\qty{10}{MV}$ với hai quả cầu nhôm đường kính 15 feet ($\qty{4.6}{m}$), để tăng tốc các hạt hạt nhân [@vandegraaff1933]. Một quả cầu được tích điện dương và quả kia tích điện âm, nên điện áp giữa chúng khoảng gấp đôi điện thế của một quả cầu. Với $R = \qty{2.29}{m}$, ước lượng của ta cho $\qty{6.9}{MV}$ cho mỗi quả cầu trong không khí khô, khoảng $\qty{14}{MV}$ giữa hai quả cầu. Các quả cầu thật có mối nối và bụi, nên bị đánh thủng sớm hơn, và không khí ẩm cũng bị đánh thủng sớm hơn. Vì thế các máy về sau được đặt trong những bồn thép chứa đầy khí ở áp suất cao, loại khí bị đánh thủng ở một điện trường cao hơn nhiều.
:::

::: estimate est:pot-lightning (Điện áp và năng lượng của tia sét)
Những quả bóng thám không bay lên xuyên qua các [cơn dông]{.idx key="cơn dông!điện thế trong"} mang theo dụng cụ đo điện trường trên đường đi lên. Theo @eq:pot-difference, tích phân của điện trường dọc theo đường đi cho điện thế. [Marshall]{.idx key="Marshall, Thomas C."} và [Stolzenburg]{.idx key="Stolzenburg, Maribeth"} đã đo được các điện thế từ $\qty{-102}{MV}$ đến $\qty{+94}{MV}$ bên trong các cơn dông, và hiệu điện thế từ 20 đến 130 MV giữa các lớp tích điện của một cơn dông [@marshall2001]. Một [tia sét]{.idx} đánh xuống đất mang khoảng $\qty{20}{C}$ [@rakov2003]. Nếu điện tích này đi qua khoảng $\qty{100}{MV}$, năng lượng theo @eq:pot-energy-change là
$$ |\Delta U| = Q\,\Delta V \approx \qty{20}{C} \times \qty{1e8}{V} = \qty{2e9}{J} . $$
[Rakov]{.idx key="Rakov, Vladimir A."} và [Uman]{.idx key="Uman, Martin A."} cho từ 1 đến 10 GJ cho một tia sét [@rakov2003], phù hợp với ước lượng này. Đây là năng lượng khi đốt khoảng 40 kg xăng, được giải phóng trong chưa đầy một giây. Trong một cơn dông ở Ấn Độ năm 2014, sự thay đổi của số hạt muon tia vũ trụ tới mặt đất cho một điện thế $\qty{1.3}{GV}$, nhưng đây là một phép đo gián tiếp [@hariharan2019].
:::

@fig:pot-voltage-scale đặt các điện áp này trên cùng một thang, từ một viên pin tới một đám mây dông.

::: figure fig:pot-voltage-scale {fig=e1-04-voltage-scale width=1}
Các điện áp trên một thang lũy thừa của mười. Trong đời sống: một viên pin $\qty{1.5}{V}$, một cổng USB ($\qty{5}{V}$), một pin $\qty{9}{V}$ và điện lưới ($\qty{230}{V}$). Tia lửa và máy móc: tia lửa từ một khớp ngón tay (khoảng $\qty{10}{kV}$), một máy phát Van de Graaff ở trường học ($\qty{450}{kV}$) và thiết kế của máy Van de Graaff năm 1933 ($\qty{10}{MV}$). Cơn dông: hiệu điện thế lớn nhất đo bằng bóng thám không ($\qty{130}{MV}$) và điện thế của một đám mây dông suy ra từ các hạt muon ($\qty{1.3}{GV}$).
:::

::: check chk:pot-potential
1. Một proton đi từ một điểm có điện thế $\qty{200}{V}$ tới một điểm có điện thế $\qty{50}{V}$. Động năng của nó tăng hay giảm, và thay đổi bao nhiêu electronvôn, nếu chỉ có lực điện tác dụng?
2. Tìm điện thế cách một điện tích $\qty{-3.0}{nC}$ một khoảng $\qty{0.50}{m}$.
3. Một điện tích $+q$ và một điện tích $-q$ nằm tại hai đỉnh kề nhau của một hình vuông cạnh $a$. Tìm điện thế tại tâm hình vuông và tại mỗi đỉnh còn trống.
:::
