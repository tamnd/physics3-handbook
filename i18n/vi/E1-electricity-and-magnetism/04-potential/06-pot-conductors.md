---
title: Vật dẫn và mũi nhọn
source: content/E1-electricity-and-magnetism/04-potential/06-pot-conductors.md
source_hash: "30d49505"
translator: agent
reviewed_by: ""
---

Cột thu lôi có đầu nhọn, còn vòm của máy phát Van de Graaff lại là một quả cầu nhẵn. Cả hai hình dạng đều xuất phát từ một sự kiện: một vật dẫn ở trạng thái đứng yên có cùng một điện thế ở mọi chỗ. Trong mục này ta xem vì sao lại như vậy, và điều đó có ý nghĩa gì đối với điện trường ở bề mặt. Sau đó một điện trường tính bằng máy cho thấy mũi nhọn gom điện trường quanh nó như thế nào.

## Vật dẫn đứng yên có một điện thế

Vật dẫn chứa các điện tích chuyển động tự do bên trong nó (Chương 1). Khi ta tích điện cho nó, hoặc đưa một điện tích lại gần nó, các điện tích này chuyển động cho tới khi đứng yên. Khi đứng yên chúng không chịu lực nào, nên điện trường bên trong chất dẫn bằng không. Theo @eq:pot-difference, hiệu điện thế giữa hai điểm của vật dẫn là tích phân của $\mathbf{E}$ dọc một đường nối chúng. Hãy chọn một đường nằm trọn trong chất dẫn. Trên suốt đường đó điện trường bằng không, nên hiệu điện thế bằng không. Vậy:

- Toàn bộ vật dẫn, cả bên trong lẫn bề mặt, có một điện thế.
- Bề mặt của nó là một mặt đẳng thế, nên điện trường bên ngoài gặp bề mặt theo góc vuông (@sec:pot-equipotentials).
- Điện tích thừa nằm trên bề mặt. Chương 3 dùng định luật Gauss để chứng tỏ rằng điện trường ở bề mặt là $E = \sigma/\varepsilon_0$, với $\sigma$ là điện tích trên một đơn vị diện tích ở chỗ đó.

Điện thế như nhau trên khắp bề mặt, nhưng $\sigma$ và $E$ thì không nhất thiết như nhau. Chương 5 nghiên cứu đầy đủ vật dẫn ở trạng thái đứng yên. Ở đây ta hỏi điện tích phân bố thế nào trên một bề mặt chỗ thì tròn, chỗ thì nhọn.

## Hai quả cầu nối bằng một dây dẫn

Lấy hai quả cầu kim loại bán kính $R_1$ và $R_2$, đặt xa nhau, và nối chúng bằng một dây mảnh. Dây biến chúng thành một vật dẫn, nên chúng có chung một điện thế $V$. Mỗi quả cầu ở xa quả kia, nên mỗi quả giống như một quả cầu đứng riêng: điện thế của nó là $kQ/R$ (@eq:pot-shell) và điện trường ở bề mặt là $kQ/R^2 = V/R$. Do đó
$$ \frac{Q_1}{Q_2} = \frac{R_1}{R_2} , \qquad \frac{E_1}{E_2} = \frac{\sigma_1}{\sigma_2} = \frac{R_2}{R_1} . $$ {#eq:pot-two-spheres}
Quả cầu nhỏ giữ điện tích nhỏ hơn, nhưng điện tích đó nằm trên một diện tích nhỏ hơn nhiều. Điện trường ở bề mặt của nó lớn hơn, theo tỉ số của các bán kính, @fig:pot-two-spheres.

::: example ex:pot-two-spheres (Hai quả cầu nối bằng một dây dẫn)
Hai quả cầu kim loại bán kính $R_1 = \qty{8.0}{cm}$ và $R_2 = \qty{2.0}{cm}$ đặt xa nhau và nối bằng một dây mảnh. Cặp quả cầu được tích điện tới $V = \qty{30}{kV}$. Tìm điện tích và điện trường ở bề mặt mỗi quả cầu. Không khí bị đánh thủng ở $E_\mathrm{b} = \qty{3e6}{V/m}$. Tia lửa điện đầu tiên phóng ra ở điện thế nào, và từ quả cầu nào?

Điện tích là $Q = VR/k$:
$$ Q_1 = \frac{\qty{3.0e4}{V} \times \qty{0.080}{m}}{\qty{8.99e9}{N m^2/C^2}} = \qty{267}{nC} , \qquad Q_2 = \qty{66.8}{nC} . $$
Điện trường ở các bề mặt là $E_1 = V/R_1 = \qty{3.75e5}{V/m}$ và $E_2 = V/R_2 = \qty{1.50e6}{V/m}$, lớn gấp bốn. Để kiểm tra, $\sigma_1 = Q_1/(4\pi R_1^2) = \qty{3.32e-6}{C/m^2}$, và $\sigma_1/\varepsilon_0 = \qty{3.75e5}{V/m}$. Quả cầu nhỏ đạt tới $E_\mathrm{b}$ trước, ở $V = E_\mathrm{b}R_2 = \qty{60}{kV}$. Theo @eq:pot-sphere-limit, riêng quả cầu lớn có thể giữ được $E_\mathrm{b}R_1 = \qty{240}{kV}$, nhưng khi nối với quả nhỏ, nó mất điện tích qua các tia lửa của quả nhỏ ở một phần tư giá trị đó.
:::

::: figure fig:pot-two-spheres {fig=e1-04-two-spheres width=0.9}
Hai quả cầu của @ex:pot-two-spheres, bán kính $\qty{8.0}{cm}$ và $\qty{2.0}{cm}$, nối bằng một dây dẫn ở cùng điện thế $V$. Các mũi tên biểu diễn điện trường ở bề mặt, $E = V/R$. Trên quả cầu nhỏ chúng dài gấp bốn. Dây được vẽ ngắn lại: hai quả cầu ở xa nhau so với bán kính của chúng.
:::

## Điện trường ở mũi nhọn

Một mũi nhọn giống như quả cầu nhỏ của @ex:pot-two-spheres, nối với phần còn lại của vật dẫn. Bán kính cong của nó nhỏ, nên điện tích trên một đơn vị diện tích và điện trường ở đó lớn. Quy tắc này chỉ là một chỉ dẫn, vì các phần của một vật không ở xa nhau. Với một vật có hình dạng bất kỳ, ta phải giải tìm điện thế trên một lưới. Chương trình `sims/E1/laplace` làm việc này bằng một phương pháp lặp mà một mục sau của chương này giải thích. @fig:pot-sharp-point cho thấy kết quả của nó với một vật dẫn dài có mũi nhọn.

Vật dẫn là một hình tròn bán kính $R$ với hai cạnh thẳng gặp nhau ở một mũi $45^\circ$, cách tâm $2{,}6R$. Nó được giữ ở điện thế $V$ bên trong một hộp vuông nối đất cạnh $12R$, và lưới có bước $0{,}025R$. Các đường sức bắt đầu ở những bước thông lượng bằng nhau, nên chỗ nào chúng dồn lại thì điện trường mạnh. Trong 26 đường, 14 đường rời hai cạnh và mũi, vốn chỉ là một phần nhỏ của bề mặt. Dọc theo một mặt đẳng thế sát bề mặt, điện trường là $1{,}74\,V/R$ ở mũi và $0{,}49\,V/R$ ở phía sau tròn, nhỏ hơn 3,6 lần. Trên hai cạnh phẳng nó yếu hơn ở phía sau.

Thông lượng của $\mathbf{E}$ qua mặt đẳng thế đó là $3{,}91\,\varepsilon_0V$ trên mỗi đơn vị chiều dài của vật dẫn. Theo định luật Gauss nó bằng $Q/\varepsilon_0$, và điện tích mà lưới tìm được trên vật dẫn là $3{,}92\,\varepsilon_0V$. Đây là một phép kiểm tra cho toàn bộ phép tính.

Giá trị ở mũi cần được đọc cẩn thận. Ở một mũi nhọn thật sự, không có bán kính nào, điện trường không có cận trên. Trên lưới, mũi nhọn chỉ nhọn bằng bước lưới, nên giá trị ở mũi tăng khi bước lưới giảm: nó là $1{,}14\,V/R$ với bước $0{,}05R$ và $1{,}74\,V/R$ với bước $0{,}025R$. Con số này cho thấy xu hướng, không phải một giới hạn. Một mũi nhọn thật có một bán kính cong, và bán kính đó quyết định điện trường.

::: figure fig:pot-sharp-point {fig=e1-04-sharp-point width=1}
Một vật dẫn có mũi nhọn ở điện thế $V$, tính bằng `sims/E1/laplace` trên một lưới có bước $0{,}025R$. Đó là một hình tròn bán kính $R$ với hai cạnh gặp nhau ở một mũi $45^\circ$, cách tâm $2{,}6R$, trong một hộp nối đất cạnh $12R$. (a) Các đường sức bắt đầu ở những bước thông lượng bằng nhau: 14 trong 26 đường rời hai cạnh và mũi, và chúng dồn lại ở mũi. Các mặt đẳng thế nét đứt, từ $0{,}3V$ tới $0{,}9V$, có dạng của vật dẫn khi ở gần nó và tròn dần khi ra xa. (b) Độ lớn của điện trường dọc mặt đẳng thế $0{,}95V$, theo độ dài cung $s$ tính từ mũi. Nó là $1{,}74\,V/R$ ở mũi và $0{,}49\,V/R$ ở phía sau tròn, nhỏ hơn 3,6 lần, và trên hai cạnh thì yếu hơn ở phía sau. Đường nét đứt là giá trị trung bình, $0{,}43\,V/R$. Thông lượng qua đường này, $3{,}91\,\varepsilon_0V$ trên một đơn vị chiều dài, khớp với điện tích trên lưới, $3{,}92\,\varepsilon_0V$.
:::

## Vầng quang, vòm nhẵn và cột thu lôi

Gần một mũi nhọn, điện trường đạt tới điện trường đánh thủng của không khí ở một điện thế thấp. Hãy coi đầu một cây kim bán kính $\qty{0.1}{mm}$ như một quả cầu nhỏ. Theo @eq:pot-sphere-limit, điện trường của nó đạt $E_\mathrm{b}$ ở $\qty{3e6}{V/m} \times \qty{1e-4}{m} = \qty{300}{V}$, @fig:pot-breakdown-radius. Điện thế bắt đầu phóng điện trong thực tế cao hơn. Gần một mũi nhỏ, electron cần một điện trường lớn gấp vài lần $E_\mathrm{b}$ để thu đủ năng lượng trong lớp mỏng có điện trường mạnh, và một cây kim bắt đầu phát sáng ở vài kilôvôn. Con số đó vẫn thấp xa so với $\qty{450}{kV}$ của một vòm máy ở trường học. Trong điện trường mạnh gần mũi, một electron tự do thu đủ năng lượng giữa hai lần va chạm để bứt electron ra khỏi các phân tử không khí. Không khí gần mũi phát sáng mờ và dẫn điện, và điện tích rò vào không khí thành một dòng ion đều đặn. Sự phát sáng này là **phóng điện vầng quang**. Điện trường giảm nhanh khi ra xa mũi, nên vầng sáng chỉ ở trong một lớp mỏng quanh mũi và không lớn lên thành một tia lửa vượt qua khe hở. Các thủy thủ thấy nó trên cột buồm khi có bão và gọi nó là lửa Thánh Elmo.

Các kỹ sư dùng cả hai mặt của quy tắc này. Máy phát Van de Graaff cần giữ điện tích, nên vòm của nó là một quả cầu lớn và nhẵn. Một chỗ lồi hay một hạt bụi trên vòm làm điện trường gần nó vượt quá $E_\mathrm{b}$, và vòm rò điện tích ở đó. Cũng chiếc máy ấy phun điện tích lên dây đai và lấy điện tích ra khỏi dây đai bằng những chiếc lược có răng nhọn, nhờ vầng quang. Cột thu lôi là một thanh nhọn trên mái nhà, nối đất bằng một dây to. Một tia sét đánh gần tòa nhà sẽ đánh vào cột, và dây dẫn mang dòng điện của nó, cỡ vài chục kiloampe [@rakov2003], xuống đất chứ không đi qua tường. Chương 5 trở lại với cột thu lôi.

::: figure fig:pot-breakdown-radius {fig=e1-04-breakdown-radius width=0.9}
Điện thế lớn nhất mà một vật dẫn tròn giữ được trong không khí, $V_\mathrm{max} = E_\mathrm{b}R$ với $E_\mathrm{b} = \qty{3e6}{V/m}$ (@eq:pot-sphere-limit), theo bán kính của nó, trên trục log-log. Mỗi vật được coi như một quả cầu đứng riêng: đầu kim $\qty{0.1}{mm}$ ($\qty{300}{V}$), đốt ngón tay $\qty{1}{cm}$ ($\qty{30}{kV}$), vòm máy ở trường học $\qty{15}{cm}$ ($\qty{450}{kV}$) và một quả cầu của cỗ máy Van de Graaff năm 1933, $\qty{2.29}{m}$ ($\qty{6.9}{MV}$). Một đầu kim thật bắt đầu phóng điện vầng quang ở vài kilôvôn, vì một mũi nhỏ cần điện trường lớn hơn $E_\mathrm{b}$.
:::

::: check chk:pot-conductors
1. Một quả cầu kim loại bán kính $\qty{5.0}{cm}$ ở điện thế $\qty{2.0}{kV}$. Điện thế ở tâm của nó là bao nhiêu?
2. Hai quả cầu bán kính $R$ và $3R$, đặt xa nhau, được nối bằng một dây dẫn và tích điện. Tỉ số điện tích của chúng, và tỉ số điện trường ở bề mặt của chúng, là bao nhiêu?
3. Vì sao một cây kim tích điện mất điện tích trong không khí nhanh hơn một quả cầu tích điện ở cùng điện thế?
:::
