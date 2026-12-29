---
title: Tuabin khí
source: content/B2-energy-and-environmental-physics/04-heat-engines-and-power-plants/03-pwp-brayton.md
source_hash: "0aee97c1"
translator: agent
reviewed_by: ""
---

Một nhà máy hơi nước đốt nhiên liệu bên ngoài môi chất. Ngọn lửa đốt nóng các ống, và các ống đốt nóng nước. Một tuabin khí đốt nhiên liệu ngay bên trong môi chất. Không khí bị nén, khí đốt cháy trong đó, và khí nóng làm quay tuabin. Không có ống nào chắn giữa ngọn lửa và các cánh, nên khí có thể nóng hơn hẳn mọi loại hơi nước. Mục này tìm hiệu suất của tuabin khí lí tưởng và hỏi vì sao các tuabin thật chạy nóng đến thế.

## Máy nén, buồng đốt, tuabin

::: figure fig:pwp-gas-turbine {fig=b2-04-gas-turbine width=0.91}
Một tuabin khí cho nhà máy điện. Máy nén nén không khí bên ngoài lên khoảng 20 lần áp suất ban đầu. Khí thiên nhiên cháy trong không khí ấy ở buồng đốt, với áp suất không đổi. Khí nóng giãn nở qua tuabin, và tuabin quay cả máy nén lẫn máy phát trên cùng một trục. Khí thải ra ở khoảng $\qty{600}{°C}$. Các số từ 1 đến 4 đánh dấu các trạng thái giữa các bộ phận.
:::

@fig:pwp-gas-turbine vẽ ba bộ phận trên cùng một trục. Máy nén hút không khí ở trạng thái 1 và nén nó tới trạng thái 2. Trong buồng đốt, nhiên liệu cháy trong không khí ở áp suất không đổi, và khí đạt nhiệt độ cao nhất ở trạng thái 3. Tuabin cho khí giãn nở về áp suất của không khí bên ngoài ở trạng thái 4. Khí thải đi ra không khí.

Tuabin phải quay máy nén trước khi có thể quay máy phát. Đó là điểm khác thứ nhất so với nhà máy hơi nước, nơi máy bơm tốn chưa tới 1 phần trăm công của tuabin. Nén một chất khí tốn công hơn nhiều so với nén một chất lỏng.

::: definition def:pwp-pressure-ratio (Tỉ số áp suất)
**Tỉ số áp suất** $r_p$ của một tuabin khí là áp suất ở cửa ra của máy nén chia cho áp suất ở cửa vào, $r_p = p_2/p_1$.
:::

Động cơ thật là hở. Nó hút không khí mới vào và thải khí thải ra. Để có một mô hình, ta khép kín vòng. Ta coi khí trong suốt chu trình là không khí, một khí lí tưởng có nhiệt dung không đổi. Ta thay khí thải và không khí mới bằng một dòng nhiệt đi ra ở áp suất không đổi.

::: definition def:pwp-brayton-cycle (Chu trình Brayton)
**Chu trình Brayton** là chu trình lí tưởng của một tuabin khí. Một khí lí tưởng bị nén mà không có dòng nhiệt từ trạng thái 1 tới trạng thái 2. Nó nhận nhiệt ở áp suất không đổi tới trạng thái 3. Nó giãn nở mà không có dòng nhiệt tới trạng thái 4, trở về áp suất ban đầu. Nó nhả nhiệt ở áp suất không đổi để về trạng thái 1. Cả bốn bước đều thuận nghịch.
:::

## Hiệu suất của chu trình lí tưởng

::: figure fig:pwp-brayton {fig=b2-04-brayton width=1}
Chu trình Brayton lí tưởng của @ex:pwp-brayton, với $r_p = 20$, không khí ở $\qty{288}{K}$ và khí ra khỏi buồng đốt ở $\qty{1644}{K}$. (a) Trên giản đồ áp suất và thể tích: hai đường đoạn nhiệt nối với nhau bởi hai đường đẳng áp. (b) Trên giản đồ nhiệt độ và entropy: các đường đoạn nhiệt thẳng đứng, còn các đường đẳng áp cong lên. Toàn bộ diện tích dưới đường 2 đến 3, cả phần nhạt lẫn phần đậm, là nhiệt cấp vào. Phần đậm dưới đường 4 đến 1 là nhiệt thải, và phần nhạt bên trong chu trình là công có ích.
:::

::: derivation der:pwp-brayton (Hiệu suất của chu trình Brayton lí tưởng)
Với một quá trình đoạn nhiệt của khí lí tưởng, $T V^{\gamma - 1}$ không đổi (T1, @eq:cal-adiabat-temp). Với $V = nRT/p$, hệ thức này trở thành
$$ T\,p^{(1 - \gamma)/\gamma} = \text{hằng số} . $$ {#eq:pwp-adiabat-p}
Máy nén và tuabin làm việc với cùng một tỉ số áp suất. Vì vậy
$$ \frac{T_2}{T_1} = \frac{T_3}{T_4} = r_p^{(\gamma - 1)/\gamma} . $$
Buồng đốt và đường thải làm việc ở áp suất không đổi. Với nhiệt dung $c_p$ cho mỗi kilôgam, nhiệt cấp vào là $q_\mathrm{in} = c_p (T_3 - T_2)$ và nhiệt thải là $q_\mathrm{out} = c_p (T_4 - T_1)$. Vì $T_3 = T_2 T_4/T_1$, ta có $T_3 - T_2 = (T_2/T_1)(T_4 - T_1)$. Khi đó theo T1, @eq:eng-efficiency,
$$ \eta = 1 - \frac{T_4 - T_1}{T_3 - T_2} = 1 - \frac{T_1}{T_2} = 1 - r_p^{(1 - \gamma)/\gamma} . $$ {#eq:pwp-brayton}
:::

Hiệu suất của chu trình lí tưởng chỉ phụ thuộc vào tỉ số áp suất. Nhiệt độ cao nhất không có mặt trong đó. Biểu thức có cùng dạng với chu trình Otto của T1 (T1, @eq:eng-otto), với tỉ số áp suất thay cho tỉ số thể tích. Trong cả hai, hiệu suất được quyết định bởi mức nóng lên của khí khi bị nén, $1 - T_1/T_2$.

::: example ex:pwp-brayton (Tỉ số áp suất bằng 20)
Một chu trình Brayton lí tưởng hút không khí ở $\qty{288.15}{K}$ và nén nó với $r_p = 20$, với $\gamma = 1{,}4$. Tìm nhiệt độ sau máy nén và hiệu suất.

*Ước lượng.* Số mũ là $0{,}4/1{,}4 = 0{,}29$. Vì $20^{0{,}25} \approx 2{,}1$ và $20^{0{,}33} \approx 2{,}7$, nhiệt độ tăng lên khoảng 2,4 lần, và hiệu suất vào khoảng $1 - 1/2{,}4 = 0{,}58$.

*Lời giải.* Theo @der:pwp-brayton, $T_2/T_1 = 20^{0{,}2857} = 2{,}354$, nên
$$ T_2 = \qty{288.15}{K} \times 2.354 = \qty{678}{K} , $$
vào khoảng $\qty{405}{°C}$. Theo @eq:pwp-brayton, $\eta = 1 - 1/2{,}354 = 0{,}575$.

*Kiểm tra.* Tính từ các nhiệt độ, $1 - T_1/T_2 = 1 - 288{,}15/678 = 0{,}575$, đúng như trên. T1 tìm được $\gamma = 1{,}401$ cho nitơ ở $\qty{300}{K}$ (T1, @fig:cal-gas-heat-capacities), nên $\gamma = 1{,}4$ hợp với không khí.
:::

Một cỗ máy thật cỡ này đạt kém hơn. Tuabin OGT5-4000F của Omterra, trước đây là SGT5-4000F của Siemens Energy, là một tuabin khí lớn cho nhà máy điện. Nó có tỉ số áp suất 20,1 và hiệu suất 41 phần trăm ở công suất đầy đủ $\qty{329}{MW}$ [@omterra2026ogt5]. Chu trình lí tưởng với cùng tỉ số cho 0,576. Khí thải của nó ra ở $\qty{599}{°C}$.

## Vì sao tuabin khí chạy nóng

Hiệu suất lí tưởng không phụ thuộc vào nhiệt độ cao nhất. Thế nhưng các nhà chế tạo vẫn đẩy nhiệt độ ấy lên cao tới mức các cánh chịu được. Một tuabin khí lớn loại F của năm 2008 đốt ở trên $\qty{1371}{°C}$ [@netl2019, p. 71]. Vì sao phải nhọc công như vậy?

Lí do thứ nhất là công của máy nén. Tỉ số giữa công của máy nén và công của tuabin là
$$ \frac{w_\mathrm{c}}{w_\mathrm{t}} = \frac{T_2 - T_1}{T_3 - T_4} = \frac{T_2}{T_3} , $$
vì $T_2/T_1 = T_3/T_4$. Lấy $r_p = 20$ và khí ở $T_3 = \qty{1644}{K}$, gần $\qty{1371}{°C}$. Khi đó $T_2 = \qty{678}{K}$, và máy nén tốn 41 phần trăm công của tuabin. Trong nhà máy hơi nước, máy bơm tốn chưa tới 1 phần trăm.

Công nén lớn khiến tuabin khí dễ tổn thương. Giả sử máy nén và tuabin mỗi cái mất 10 phần trăm, một giá trị giả định. Khi đó máy nén cần $1/0{,}9$ công lí tưởng của nó, và tuabin chỉ sinh 0,9 công lí tưởng của nó. Hiệu suất giảm từ 0,575 xuống 0,453, và khí thải ra ở $\qty{793}{K}$, vào khoảng $\qty{520}{°C}$. Với $T_3$ thấp hơn, hai công tiến lại gần nhau, và cùng những tổn thất ấy ăn mất một phần lớn hơn nhiều của hiệu số. Một $T_3$ cao giữ công của tuabin cao hơn hẳn công của máy nén.

Lí do thứ hai là công thu được từ mỗi kilôgam không khí. Công có ích của chu trình lí tưởng là $w = c_p \left[(T_3 - T_4) - (T_2 - T_1)\right]$. Với một $T_3$ cho trước, công này lớn nhất ở một tỉ số áp suất. @exr:pwp-best-ratio chỉ ra rằng điều đó xảy ra khi $T_2 = T_4 = \sqrt{T_1 T_3}$, tức là ở
$$ r_p = \left(\frac{T_3}{T_1}\right)^{\gamma/(2(\gamma - 1))} . $$ {#eq:pwp-best-ratio}
Với $T_1 = \qty{288}{K}$, tỉ số tốt nhất là 12,1 khi khí đạt $\qty{1200}{K}$, 15,4 ở $\qty{1373}{K}$ và 21,1 ở $\qty{1644}{K}$. Khí nóng hơn cho phép tỉ số áp suất cao hơn, mà theo @eq:pwp-brayton nghĩa là hiệu suất cao hơn. Nó cũng cho nhiều công hơn từ mỗi kilôgam không khí, nên một cỗ máy nhỏ hơn cho cùng công suất.

Ở tỉ số tốt nhất, hiệu suất của @eq:pwp-brayton là $1 - T_1/T_2 = 1 - \sqrt{T_1/T_3}$. Đó chính là căn bậc hai trong hiệu suất thuận nghịch trong của Mục 1, với không khí và khí nóng nhất là hai vật.

::: figure fig:pwp-brayton-eta {fig=b2-04-brayton-eta width=0.82 interactive=pwp-brayton}
Hiệu suất của một tuabin khí theo tỉ số áp suất, với không khí ở $\qty{288}{K}$ và $\gamma = 1{,}4$. Đường liền là chu trình lí tưởng, @eq:pwp-brayton. Đường nét đứt ứng với máy nén và tuabin mỗi cái mất 10 phần trăm, một giá trị giả định, với khí ở $\qty{1644}{K}$. Chấm là tuabin OGT5-4000F, với tỉ số áp suất 20,1 và hiệu suất 41 phần trăm [@omterra2026ogt5]. Trong hình động, người đọc chọn tỉ số áp suất, nhiệt độ cao nhất và tổn thất của các cỗ máy.
:::

## Khí thải nóng

Tuabin OGT5-4000F biến 41 phần trăm nhiệt của nhiên liệu thành công. Ở $\qty{329}{MW}$ nó đốt nhiên liệu với công suất $\qty{329}{MW}/0{,}41 = \qty{802}{MW}$, nên $\qty{473}{MW}$ không biến thành công. Gần như toàn bộ phần ấy đi ra theo khí thải, $\qty{724}{kg/s}$ khí ở $\qty{599}{°C}$ [@omterra2026ogt5].

Khí thải chủ yếu là nitơ. Làm nguội nitơ từ $\qty{599}{°C}$ xuống $\qty{15}{°C}$ nhả ra khoảng $\qty{629}{kJ/kg}$, theo các bảng JANAF [@chase1998]. Với $\qty{724}{kg/s}$, con số đó là $\qty{455}{MW}$, gần bằng phần nhiệt không biến thành công.

Khí thải ấy nóng ngang hơi nước của một nhà máy than. Một tuabin khí chạy riêng thì vứt bỏ nó. Mục 4 dùng nó để chạy một chu trình hơi nước, và cho thấy cặp máy này có thể đạt trên 60 phần trăm.

::: check chk:pwp-brayton
1. Tìm hiệu suất của một chu trình Brayton lí tưởng với $r_p = 10$ và $\gamma = 1{,}4$.
2. Hiệu suất của chu trình Brayton lí tưởng có phụ thuộc vào nhiệt độ cao nhất của khí không?
3. Trong một chu trình Brayton lí tưởng, $T_2 = \qty{600}{K}$ và $T_3 = \qty{1500}{K}$. Bao nhiêu phần công của tuabin dùng để quay máy nén?
4. Tìm tỉ số áp suất tốt nhất của @eq:pwp-best-ratio cho $T_3 = 4T_1$ và $\gamma = 1{,}4$.
:::
