---
title: Phối hợp trở kháng
source: content/M2-oscillations-and-waves/07-travelling-waves/05-trw-matching.md
source_hash: "0a35e87e"
translator: agent:m1ch10
reviewed_by: ""
---

Trước khi siêu âm, bác sĩ bôi một lớp gel lên da bạn. Gel không phải là thuốc. Không có nó, âm thanh hầu như không vào được cơ thể. Một sóng chỉ đi qua một chỗ nối mà không có tiếng vọng khi hai trở kháng bằng nhau (@sec:trw-reflection). Ta thường muốn năng lượng đi tiếp: từ một đầu dò vào cơ thể, từ một cây kèn trumpet ra căn phòng, từ một sợi cáp vào một ăng ten. Khi các trở kháng khác nhau, ta vẫn có thể giúp sóng đi qua. **Phối hợp trở kháng** là một thay đổi tại chỗ nối để phần lớn công suất đi tiếp. Trong mục này, ta thử ba cách: một chất đệm có trở kháng gần đúng, một lớp dày một phần tư bước sóng, và một thay đổi từ từ.

## Âm thanh đi vào cơ thể

Âm thanh trong một ống có diện tích mặt cắt $A_\mathrm{c}$ là một sóng dọc. @sec:trw-power đã xét nó với $\mu \to \rho A_\mathrm{c}$ và $F_\mathrm{T} \to YA_\mathrm{c}$. Thay như vậy trong @eq:trw-z, ta được
$$ Z = \sqrt{(YA_\mathrm{c})(\rho A_\mathrm{c})} = \rho v A_\mathrm{c} , $$ {#eq:trw-rho-v}
với $v = \sqrt{Y/\rho}$. Với âm thanh trong không khí hoặc trong nước, $v$ là tốc độ âm thanh trong môi trường đó. Khi một sóng gặp một mặt phân cách phẳng theo phương vuông góc, diện tích ở hai phía là như nhau, nên chỉ [trở kháng trên một đơn vị diện tích]{.idx key="trở kháng!trên một đơn vị diện tích"} $\rho v$ có mặt trong $\mathcal{R}$ và $\mathcal{T}$. Theo @eq:trw-energy, phần công suất đi qua là
$$ \frac{Z_2}{Z_1}\,\mathcal{T}^2 = \frac{4Z_1Z_2}{(Z_1 + Z_2)^2} . $$

::: example ex:trw-ultrasound (Vì sao bác sĩ dùng gel)
Một [đầu dò siêu âm]{.idx key="siêu âm y tế"} gửi âm thanh vào cơ thể. Giữa đầu dò và da là một lớp không khí mỏng hoặc một lớp [gel]{.idx key="gel siêu âm"}. Không khí có $\rho = \qty{1.20}{kg/m^3}$ và $v = \qty{343}{m/s}$. Mô mềm có $\rho = \qty{1.06e3}{kg/m^3}$ và $v = \qty{1540}{m/s}$. Gel chủ yếu là nước, với $\rho = \qty{1.00e3}{kg/m^3}$ và $v = \qty{1480}{m/s}$. Tìm phần công suất đi từ không khí vào da, và từ gel vào da. Âm thanh gặp da theo phương vuông góc với da.

*Lời giải.* Các trở kháng trên một đơn vị diện tích $\rho v$ là \qty{412}{kg/(m^2 s)} với không khí, \qty{1.63e6}{kg/(m^2 s)} với mô và \qty{1.48e6}{kg/(m^2 s)} với gel. Từ không khí vào mô, phần đó là
$$ \frac{4 \times 412 \times 1.63 \times 10^{6}}{(1.63 \times 10^{6} + 412)^2} = 1.01 \times 10^{-3} . $$
Chỉ một phần nghìn đi qua, và phần còn lại quay lại. Từ gel vào mô, phần đó là
$$ \frac{4 \times 1.48 \times 10^{6} \times 1.63 \times 10^{6}}{(1.48 \times 10^{6} + 1.63 \times 10^{6})^2} = 0.998 . $$
Gel cho gần như toàn bộ âm thanh đi qua (@fig:trw-ultrasound-gel). Âm thanh cũng phải đi qua mặt phân cách từ đầu dò vào không khí, nơi mất mát còn lớn hơn, nên nếu có một khe không khí thì hầu như không còn âm thanh nào cho việc chụp.
:::

::: figure fig:trw-ultrasound-gel {fig=m2-07-ultrasound-gel width=1}
Âm thanh từ một đầu dò siêu âm tại da, (a) với một khe không khí và (b) với một lớp gel. Độ rộng của các mũi tên cho thấy các công suất; mũi tên mảnh nhất được vẽ rộng hơn phần thật của nó để có thể nhìn thấy.
:::

## Lớp một phần tư bước sóng

Gel có tác dụng vì trở kháng của nó gần với trở kháng của mô. Khi không có vật liệu như vậy, một [lớp mỏng]{.idx key="lớp một phần tư bước sóng"} giữa hai môi trường vẫn có thể loại bỏ tiếng vọng, cho một tần số. Xét một sóng điều hòa đi tới từ một sợi dây có trở kháng $Z_1$, và một lớp dài $d$ có trở kháng $Z_2$ nằm giữa nó và một sợi dây có trở kháng $Z_3$. Sóng là một đoàn sóng dài, nên các tiếng vọng của nó từ hai đầu của lớp chồng lên nhau.

::: derivation der:trw-quarter (Lớp một phần tư bước sóng)
Chọn $Z_2 = \sqrt{Z_1 Z_3}$. Khi đó $Z_1/Z_2 = Z_2/Z_3$, và @eq:trw-coefficients cho cùng một hệ số phản xạ $r = (Z_1 - Z_2)/(Z_1 + Z_2)$ tại hai chỗ nối, với một sóng đi tới từ bên trái. Một sóng trong lớp quay lại chỗ nối thứ nhất từ bên phải có hệ số $-r$. Các hệ số của chỗ nối thứ nhất là $1 + r$ khi đi vào lớp và $1 - r$ khi đi ra khỏi lớp.

Chọn $d = \lambda_2/4$, một phần tư bước sóng trong lớp. Một lượt đi qua lớp và quay lại có chiều dài $\lambda_2/2$, nên nó làm một sóng điều hòa trễ đi nửa chu kì và lật ngược sóng đó: một thừa số $-1$.

Bây giờ cộng các tiếng vọng trên sợi dây thứ nhất. Tiếng vọng thứ nhất do chỗ nối thứ nhất tạo ra: $r$. Tiếng vọng thứ hai đi vào lớp, phản xạ tại chỗ nối thứ hai và quay ra: $(1 + r)\,r\,(-1)\,(1 - r) = -r(1 - r^2)$. Mỗi tiếng vọng sau đó đi thêm một lượt trong lớp, với thừa số $(-r)\,r\,(-1) = r^2$. Tổng là
$$ r - r(1 - r^2)\left(1 + r^2 + r^4 + \dots\right) = r - r(1 - r^2)\,\frac{1}{1 - r^2} = 0 . $$
:::

::: lean der:trw-quarter
Lean kiểm tra phép suy ra này với $Z_1 > 0$, $Z_3 > 0$ và $Z_2 = \sqrt{Z_1 Z_3}$. Nó chỉ ra rằng hai chỗ nối có cùng hệ số $r$. Với $k_2 d = \pi/2$, trong đó $k_2 = 2\pi/\lambda_2$, nó chỉ ra rằng một lượt đi qua lớp và quay lại biến $\cos\theta$ thành $-\cos\theta$. Với $|r| < 1$, nó chỉ ra bằng chuỗi hình học của Mathlib rằng tổng các tiếng vọng bằng $0$.
:::

Vậy một lớp có
$$ Z_2 = \sqrt{Z_1 Z_3} , \qquad d = \frac{\lambda_2}{4} $$ {#eq:trw-quarter}
không phản xạ gì ở tần số đó. Các tiếng vọng triệt tiêu nhau, nên toàn bộ năng lượng đi tiếp vào sợi dây thứ ba.

::: example ex:trw-layer (Một lớp giữa hai sợi dây)
Một sợi dây \qty{1.0}{g/m} ($Z_1 = \qty{0.100}{kg/s}$) mang một sóng \qty{500}{Hz} về phía một sợi dây \qty{81}{g/m}, cả hai với lực căng \qty{10}{N}. Tìm hệ số phản xạ khi không có lớp. Sau đó tìm mật độ khối lượng dài và chiều dài của một lớp một phần tư bước sóng.

*Lời giải.* $Z_3 = \sqrt{(\qty{10}{N})(\qty{0.081}{kg/m})} = \qty{0.900}{kg/s}$. Khi không có lớp, $\mathcal{R} = (0{,}100 - 0{,}900)/(0{,}100 + 0{,}900) = -0{,}80$, và $0{,}80^2 = 0{,}64$ của năng lượng quay lại. Lớp cần $Z_2 = \sqrt{0{,}100 \times 0{,}900}\ \mathrm{kg/s} = \qty{0.300}{kg/s}$. Từ $Z = \sqrt{F_\mathrm{T}\mu}$,
$$ \mu_2 = \frac{Z_2^2}{F_\mathrm{T}} = \frac{(\qty{0.300}{kg/s})^2}{\qty{10}{N}} = \qty{9.0e-3}{kg/m} . $$
Tốc độ trong lớp là $\sqrt{(\qty{10}{N})/(\qty{9.0e-3}{kg/m})} = \qty{33.33}{m/s}$, nên $\lambda_2 = (\qty{33.33}{m/s})/(\qty{500}{Hz}) = \qty{66.7}{mm}$, và $d = \lambda_2/4 = \qty{16.7}{mm}$.
:::

Chương trình `sims/M2/join` gửi một âm \qty{500}{Hz} qua các sợi dây của @ex:trw-layer. Khi không có lớp, độ phản xạ là 0,8. Với lớp một phần tư bước sóng, nó bằng $4 \times 10^{-13}$ lần sóng tới. Với một lớp dày nửa bước sóng, nó lại bằng 0,8, vì khi đó một lượt đi qua lớp và quay lại mất đúng một chu kì và các tiếng vọng không còn triệt tiêu nhau. @fig:trw-quarter-layer cho thấy độ phản xạ với mỗi độ dày.

::: figure fig:trw-quarter-layer {fig=m2-07-quarter-layer width=1 interactive=trw-matching-layer}
(a) Một sóng gặp một lớp giữa hai sợi dây và tạo ra hai tiếng vọng, mỗi tiếng vọng từ một đầu của lớp. (b) Độ lớn của hệ số phản xạ của @ex:trw-layer theo độ dày của lớp, tính bằng bước sóng của lớp.
:::

Lớp có tác dụng với một tần số, và với các tần số gần nó. Đầu dò của một máy siêu âm gửi các xung ngắn, chứa một dải tần số. Gốm của nó có trở kháng khoảng hai mươi lần trở kháng của mô, nên đầu dò có một [lớp phối hợp]{.idx key="lớp một phần tư bước sóng!trong đầu dò siêu âm"} trên mặt của nó. Với một xung ngắn, lớp đơn tốt nhất có trở kháng gần với trở kháng của cơ thể hơn một chút so với $\sqrt{Z_1Z_3}$, khoảng $(Z_1Z_3^2)^{1/3}$ [@desilets1978]. [Lớp phủ mỏng trên ống kính máy ảnh]{.idx key="lớp phủ chống phản xạ"} hoạt động theo cùng cách đó với ánh sáng.

## Một thay đổi từ từ

Cách thứ ba là tránh một chỗ nối đột ngột. Hãy để [trở kháng thay đổi chậm]{.idx key="trở kháng!thay đổi từ từ"}, trên một bước sóng hoặc hơn. Mỗi bước ngắn của sự thay đổi tạo ra một tiếng vọng nhỏ, và các tiếng vọng của mọi bước tới nơi với đủ mọi pha và triệt tiêu nhau. @fig:trw-gradual (b) cho thấy điều này với một thay đổi từ $Z_1$ tới $9Z_1$ trải trên chiều dài $l$, với tốc độ không đổi dọc theo sự thay đổi, như với âm thanh trong một ống rộng dần. Một bước nhảy, $l = 0$, phản xạ 0,8 của sóng, như trong @ex:trw-layer. Một thay đổi trên một bước sóng hoặc hơn phản xạ ít hơn 0,02.

::: figure fig:trw-gradual {fig=m2-07-gradual width=1}
(a) Loa của một cây kèn trumpet: ống rộng ra từ từ. (b) Độ lớn của hệ số phản xạ tại một thay đổi từ từ của trở kháng với thừa số 9, theo chiều dài của sự thay đổi tính bằng bước sóng.
:::

[Loa của một cây kèn trumpet]{.idx key="kèn trumpet!loa kèn"} là một thay đổi như vậy. Ống rộng ra từ từ về phía căn phòng, nên trở kháng $\rho vA_\mathrm{c}$ của nó tăng chậm. Âm thanh có bước sóng ngắn hơn loa kèn rời khỏi ống với ít tiếng vọng. Âm thanh có bước sóng dài hơn gặp một đầu ống đột ngột và phản xạ trở lại vào ống, và Chương 8 chỉ ra cách các phản xạ tại các đầu của một ống tạo ra các nốt của nó.

Các ý tưởng này cũng đúng cho các tín hiệu điện. Một tín hiệu trong một [cáp đồng trục]{.idx} là một sóng, và Chương 13 của E1 đã tìm ra rằng năng lượng của nó truyền trong khoảng không gian giữa dây dẫn và ống. Một sợi cáp cũng có [trở kháng]{.idx key="cáp đồng trục!trở kháng của"}, đo bằng ôm. Các kĩ sư nối vào cuối sợi cáp một điện trở bằng trở kháng của nó, với cùng lí do như ở bộ giảm chấn có $b = Z$: điện trở nhận sóng như thể sợi cáp còn kéo dài, và không có tiếng vọng nào quay lại.

::: check chk:trw-matching
1. Thép có $\rho v = \qty{3.96e7}{kg/(m^2 s)}$ và nước có \qty{1.48e6}{kg/(m^2 s)}. Tìm phần công suất của một sóng âm trong nước đi vào một bức tường thép theo phương vuông góc với tường.
2. Một lớp phối hợp một sợi dây có $Z_1 = \qty{0.20}{kg/s}$ với một sợi dây có $Z_3 = \qty{0.80}{kg/s}$. Tìm trở kháng của lớp.
3. Lớp của @ex:trw-layer được dùng ở \qty{1000}{Hz}. Bây giờ nó dày bao nhiêu bước sóng của lớp, và nó phản xạ bao nhiêu?
4. Vì sao một thay đổi từ từ của trở kháng có tác dụng với nhiều tần số, còn một lớp một phần tư bước sóng chỉ với một tần số?
:::
