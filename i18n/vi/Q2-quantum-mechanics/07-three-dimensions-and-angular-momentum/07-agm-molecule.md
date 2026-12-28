---
title: Những phân tử đang quay
source: content/Q2-quantum-mechanics/07-three-dimensions-and-angular-momentum/07-agm-molecule.md
source_hash: "bf3f13a2"
translator: agent
reviewed_by: ""
---

Kính thiên văn ở phần mở đầu đã nhận được các vạch ở 1, 2, 3 và 4 lần một tần số. Các số $l(l + 1)$ giải thích chúng. Nhưng bức tranh còn thiếu. Hàm sóng của một phân tử đang quay là gì? Vì sao nó không bao giờ nhảy một mạch từ $l = 2$ xuống $l = 0$? Và làm sao một vạch vô tuyến lại cho bạn biết độ dài của một liên kết, hay nhiệt độ của một nơi chưa từng có ai đặt chân tới?

## Một cái que trong không gian

Hãy lấy hai nguyên tử có khối lượng $m_1$ và $m_2$. Trong cơ học, chuyển động của chúng đối với nhau là chuyển động của một hạt. Hạt ấy có khối lượng rút gọn $\mu$ của @eq:reduced-mass, và vị trí của nó là mũi tên đi từ nguyên tử này đến nguyên tử kia. Ở đây cũng vậy. Liên kết kéo và đẩy dọc theo mũi tên ấy, nên năng lượng của nó chỉ phụ thuộc vào khoảng cách. Đây chính là bài toán của @sec:agm-radial.

Riêng khoảng cách thì dễ. Liên kết là một lò xo cứng, và một bậc dao động của nó tốn gấp 557 lần vạch đầu tiên ở phần mở đầu. Trong một đám mây lạnh, không phân tử nào trả nổi. Vậy khoảng cách ở yên tại giá trị $r_0$ của trạng thái thấp nhất. Chỉ còn lại hướng. Một vật như thế gọi là **quay tử cứng**: một cái que có độ dài cố định, chỉ về hướng nào cũng được. Năng lượng của nó là
$$ \hat{H} = \frac{\hat{L}^2}{2I} , \qquad I = \mu r_0^2 . $$ {#eq:agm-rotor}

Vậy các trạng thái của cái que là các hàm điều hoà cầu. Những quả cầu của @fig:agm-harmonics có thêm một ý nghĩa mới. Chỗ đậm trên quả cầu là hướng mà trục phân tử hay chỉ tới. Với $l = 0$, cái que chỉ về mọi hướng với cùng xác suất, và không có gì ở nó cho thấy là nó đang quay. Các năng lượng là những năng lượng của @eq:agm-turning, và mỗi mức chứa $2l + 1$ trạng thái.

Mỗi vạch ứng với một bước từ $l$ xuống $l - 1$. Hãy trừ hai năng lượng cho nhau:
$$ h\nu = \frac{\hbar^2}{2I}\,\bigl[\,l(l + 1) - (l - 1)\,l\,\bigr] = \frac{\hbar^2}{I}\,l . $$ {#eq:agm-rotor-line}
Các mức thì cách nhau mỗi lúc một xa, còn các vạch thì cách đều, @fig:agm-rotor-levels. Trong sách về phân tử, số lượng tử này thường được viết là $J$.

::: figure fig:agm-rotor-levels {fig=q2-07-rotor-levels width=1 interactive=agm-rotor}
(a) Các mức của cacbon monoxit, bên phải là độ suy biến. Mỗi mũi tên là một bước nhảy phát ra một vạch. (b) Tần số đo được của các vạch ấy [@pickett1998]. Trong hình động, bạn chọn độ dài của liên kết và hai khối lượng, sao cho các vạch của bạn trùng với các vạch đo được.
:::

::: example ex:agm-co-size (Một cây thước bằng sóng vô tuyến)
Vạch đầu tiên của cacbon monoxit nằm ở $\qty{115.271}{GHz}$. Hai nguyên tử cách nhau bao xa?

*Mômen quán tính.* @eq:agm-rotor-line với $l = 1$ và $\hbar = h/2\pi$ cho $I = h/(4\pi^2\nu) = \qty{1.456e-46}{kg.m^2}$.

*Khối lượng rút gọn.* Hai đồng vị thường gặp có 12,000 và 15,995 đơn vị khối lượng nguyên tử. Vậy $\mu = 12{,}000 \times 15{,}995/27{,}995 = 6{,}856$ đơn vị, tức là $\qty{1.1385e-26}{kg}$.

*Khoảng cách.* $r_0 = \sqrt{I/\mu} = \qty{1.131e-10}{m}$, hay $\qty{113.1}{pm}$.

*So sánh.* Từ nhiều dải phổ của phân tử, người ta biết điểm thấp nhất của giếng. Nó nằm ở $\qty{112.8}{pm}$ [@huber1979]. Giá trị của ta lớn hơn 0,3 pm, và đó không phải là lỗi của kính thiên văn. Ngay ở trạng thái thấp nhất, phân tử vẫn dao động, mà phía ngoài của giếng thì rộng hơn.
:::

Đám khí ở xa hơn một nghìn năm ánh sáng. Vậy mà bạn biết độ dài của liên kết với sai số chưa đến một phần trăm.

## Cái gì không quay

Một cái que còn có thể xoay quanh chính trục của nó, như mũi khoan. Vì sao ta bỏ qua chuyển động này? Hai hạt nhân nằm ngay trên trục. Chỉ các electron mới có khoảng cách đến trục, mà chúng thì nhẹ. Vậy mômen quán tính của kiểu quay này nhỏ hơn $I$ vài nghìn lần. Theo @eq:agm-rotor-line, bậc đầu tiên khi đó lớn hơn vài nghìn lần, tức là cỡ vài electronvôn. Một sóng vô tuyến hay một va chạm trong chất khí lạnh không làm nổi việc ấy.

Lập luận này cũng đúng cho một nguyên tử đơn lẻ. Trong chất khí ở nhiệt độ phòng, không ai thấy nguyên tử nào quay cả khối, và bây giờ bạn biết vì sao. Mômen quán tính nhỏ thì bậc năng lượng lớn. Vật lí cổ điển không trả lời được điều này. Vì nó mà lượng nhiệt một chất khí chứa được đã là một câu đố suốt mấy chục năm.

## Vì sao mỗi bước chỉ là một bậc

Nếu nhảy từ $l = 2$ xuống $l = 0$, photon sẽ có năng lượng gấp ba lần vạch đầu tiên. Không có vạch nào bắt đầu ở $l = 2$ và kết thúc ở $l = 0$. Cái gì cấm nó?

Hãy xem phân tử như một cây ăng-ten. Oxi và cacbon chia nhau các electron không đều, nên một đầu phân tử hơi dương và đầu kia hơi âm. Nếu trục đung đưa lên xuống thì điện tích đung đưa lên xuống, và như thế thì phát ra sóng. Một trạng thái có năng lượng xác định thì không đung đưa (@sec:sst-motion). Cần có hai trạng thái như thế. Hãy lấy $l = 0$ và $l = 1$ với hai phần bằng nhau, @fig:agm-light. Mật độ là
$$ \Bigl|\tfrac{1}{\sqrt2}\bigl(Y_0^0 + Y_1^0\,e^{-2\pi i\nu t}\bigr)\Bigr|^2 = \frac{1}{8\pi}\bigl(1 + 3\cos^2\theta + 2\sqrt3\,\cos\theta\,\cos 2\pi\nu t\bigr) . $$ {#eq:agm-swing}
Số hạng cuối dương ở một phía và âm ở phía kia. Vậy trục phần nhiều chỉ lên, nửa chu kì sau thì phần nhiều chỉ xuống, rồi cứ thế. Nó đung đưa với tần số $\nu$, đúng bằng tần số của vạch.

::: figure fig:agm-light {fig=q2-07-light width=1}
Mật độ theo các hướng của hai tổng, bây giờ và nửa chu kì sau. (a) và (b): $l = 0$ và $l = 1$ với hai phần bằng nhau. Đầu dương phần nhiều chỉ lên, rồi phần nhiều chỉ xuống. (c) và (d): $l = 0$ và $l = 2$ với hai phần bằng nhau. Hình khối thay đổi, nhưng phía trên và phía dưới luôn bằng nhau.
:::

Với $l = 0$ và $l = 2$, hình khối phình ra rồi co lại, nhưng không có gì đung đưa. Lúc nào phía trên và phía dưới cũng bằng nhau, nên các điện tích luôn cân bằng. Bây giờ đến hai trạng thái bất kì.

::: derivation der:agm-one-step (Những cặp nào đung đưa?)
Giá trị trung bình của $\cos\theta$ cho biết trục nghiêng về phía $+z$ nhiều đến đâu. Trong một tổng của hai trạng thái $l$ và $l'$, phần đung đưa của giá trị trung bình này chứa tích phân của $Y_{l'}^*\cos\theta\,Y_l$ trên mọi hướng. Với những cặp nào thì nó bằng không?

*$\cos\theta$ làm gì.* $Y_l$ là một tổng các tích của $l$ thừa số $x$, $y$, $z$, chia cho $r^l$. Thừa số $\cos\theta = z/r$ thêm vào một thừa số nữa. Những hàm dựng được từ nhiều nhất $l + 1$ thừa số đều là tổng của các hàm điều hoà cầu có số không quá $l + 1$. Vậy $\cos\theta\,Y_l$ không chứa gì vượt quá $l + 1$. Tích phân lọc ra phần có số $l'$, và nó bằng không nếu $l' > l + 1$.

*Đi theo chiều ngược lại.* Tích phân vẫn thế nếu $\cos\theta$ tác dụng lên $Y_{l'}$. Vậy nó cũng bằng không nếu $l > l' + 1$. Còn lại $l' = l - 1$, $l$ và $l + 1$.

*Tấm gương.* Sang phía bên kia của tâm, $\cos\theta$ đổi dấu. Nếu $l' = l$ thì hai hàm có cùng tính chẵn lẻ (@eq:agm-parity), và cả tích đổi dấu. Mỗi hướng khử mất hướng đối diện. Vậy $l' = l$ cũng bị loại.
:::

Còn lại $l' = l \pm 1$. Một quy tắc kiểu này gọi là *quy tắc chọn lọc*. Ở đây ta đã lấy trục $z$, nhưng với $x$ và $y$ thì các bước vẫn thế. Ánh sáng cũng đi được theo chiều ngược lại: một sóng đi qua đẩy hai đầu về hai phía ngược nhau, và nâng phân tử từ $l$ lên $l + 1$. Quy tắc này còn hợp với một sự thật về ánh sáng. Mỗi photon mang theo mômen động lượng.

Quy tắc đòi hỏi hai đầu phải khác nhau. Ở một phân tử hiđrô, nitơ hay oxi, hai đầu giống nhau. Bạn quay nó thế nào thì cũng không có điện tích đung đưa, và không có vạch nào thuộc loại này. Phần lớn một đám mây tối là hiđrô, mà hiđrô thì im lặng. Vì thế các nhà thiên văn lắng nghe cacbon monoxit.

## Một nhiệt kế ở rất xa

Độ mạnh của một vạch cho biết có bao nhiêu phân tử ở mức trên. Và điều này cho biết nhiệt độ. Trong một chất khí đã cân bằng, mỗi *trạng thái* có năng lượng $E$ nhận thừa số Boltzmann của @eq:stt-factor. Nhưng một mức có $2l + 1$ trạng thái. Vậy phần phân tử ở mức $l$ là
$$ p_l \propto (2l + 1)\,e^{-E_l/k_\mathrm{B}T} . $$ {#eq:agm-population}
Một thừa số tăng theo $l$ còn thừa số kia giảm. Vì thế mức thấp nhất thường không phải là mức đông nhất, @fig:agm-population.

::: figure fig:agm-population {fig=q2-07-population width=1}
Phần phân tử cacbon monoxit ở mỗi mức, tại ba nhiệt độ. Các con số tính từ @eq:agm-population.
:::

::: example ex:agm-cloud-thermometer (Đám mây lạnh đến đâu?)
Hãy so sánh hai mức $l = 1$ và $l = 2$ của cacbon monoxit ở 10 và ở $\qty{30}{K}$.

*Năng lượng.* Bước từ 0 lên 1 là $E_1 = h\nu_1$. Chia cho $k_\mathrm{B}$ thì được $\qty{5.53}{K}$. Mức 2 có năng lượng gấp ba, nên $E_2/k_\mathrm{B} = \qty{16.6}{K}$.

*Tỉ số.* Theo đơn vị ấy, bước giữa hai mức là $\qty{11.06}{K}$. Vậy
$$ \frac{p_2}{p_1} = \frac53\,e^{-11.06/T} . $$
Với $T$ tính bằng kelvin, ta được 0,55 ở $\qty{10}{K}$ và 1,15 ở $\qty{30}{K}$.

*Đi ngược lại.* Nhà thiên văn đo hai vạch, tìm tỉ số, rồi giải ra $T$. Bằng cách ấy, người ta thấy các đám mây tối có khoảng $\qty{10}{K}$.

*Kiểm tra.* Ở nhiệt độ cao, tỉ số tiến đến $\frac53$. Đó là tỉ số của số trạng thái, đúng như phải thế.
:::

Phương pháp này có một điều kiện. Ánh sáng của vạch thứ nhất phải thoát được ra ngoài. Trong những đám mây dày, nó bị các phân tử cùng loại nuốt mất trên đường đi. Khi đó người ta dùng một đồng vị hiếm, có những vạch riêng nằm hơi lệch so với các vạch thường. @exr:agm-isotope cho thấy lệch bao nhiêu.

::: check chk:agm-molecule
1. Bạn thay nguyên tử oxi bằng một đồng vị nặng hơn. Liên kết vẫn như cũ. Các vạch dời lên hay dời xuống?
2. Nitơ và oxi chiếm phần lớn không khí, và cả hai đều không có những vạch như của cacbon monoxit. Nước thì có nhiều. Điều này cho bạn biết gì về hai loại phân tử?
3. Mức thấp nhất có thừa số Boltzmann lớn nhất. Vì sao một mức khác lại có thể chứa nhiều phân tử hơn?
:::
