---
title: Định luật Moseley
source: content/Q1-modern-physics/05-compton-effect/03-xry-moseley.md
source_hash: "7604fab7"
translator: agent
reviewed_by: ""
---

Barkla biết rằng mỗi nguyên tố có các tia K và L riêng của nó, và cha con Bragg có một máy quang phổ để đo bước sóng của chúng. Năm 1913 và 1914 Henry Moseley kết hợp hai điều đó: ông đo các vạch K và L của 39 nguyên tố, từ nhôm đến vàng. Các tần số tuân theo một quy tắc đơn giản tới mức chúng cho mỗi nguyên tố một số nguyên, và số đó hoá ra là điện tích của hạt nhân của nó. Mục này làm khớp số liệu của Moseley, so sánh chúng với các giá trị ngày nay, và đọc các chỗ trống trong danh sách của ông.

## Phương pháp của Moseley

Moseley làm việc trước ở Manchester rồi ở Oxford [@moseley1913; @moseley1914]. Ông dùng phương pháp của cha con Bragg với một kính ảnh thay cho buồng ion hoá, và một tinh thể kali ferroxyanua cho mọi phép đo của ông, với khoảng cách giữa các mặt phẳng $d = \qty{0.8454}{nm}$. Các bia nằm trên một xe đẩy nhỏ bên trong ống tia X, ông kéo xe tới lui bằng một sợi dây câu bằng tơ, để mỗi nguyên tố lần lượt tới dưới các tia catốt mà không cần mở ống. Trên kính ảnh, mỗi vạch của bia tạo ra một vạch sắc nét tại góc Bragg riêng của nó. Đặt các kính ảnh của các nguyên tố kề nhau chồng lên nhau, và các vạch dịch từng bậc về các bước sóng ngắn hơn từ mỗi nguyên tố sang nguyên tố tiếp theo, như các bậc của một cái thang, @fig:xry-moseley-ladder.

::: figure fig:xry-moseley-ladder {fig=q1-05-moseley-ladder width=1 interactive=moseley-ladder}
Các vạch K của Moseley từ canxi đến kẽm, vẽ lại thành các dải của các bức ảnh của ông, tại các bước sóng trong bảng của ông [@moseley1914]. Các vạch alpha và beta dịch về các bước sóng ngắn hơn từ mỗi nguyên tố sang nguyên tố tiếp theo. Vạch beta của mangan bị bỏ đi, vì giá trị được in không thể đúng. Trong phiên bản động, bạn đi từng bước theo $Z$, và điểm của nguyên tố được thêm vào đồ thị của $\sqrt{\nu}$ theo $Z$.
:::

Các bước sóng thay đổi đều đặn từ nguyên tố này sang nguyên tố khác, nhưng không tỉ lệ với bất kì đại lượng đơn giản nào. Moseley tìm một đại lượng tăng cùng một bước mỗi lần, và ông tìm thấy nó trong căn bậc hai của tần số, $\sqrt{\nu} = \sqrt{c/\lambda}$.

## Căn bậc hai của tần số

Với vạch K-alpha, Moseley so sánh $\sqrt{\nu}$ với tần số Rydberg của hiđro, $\nu_\mathrm{R} = R_\infty c = \qty{3.28984e15}{Hz}$, và lập số
$$
Q_\mathrm{K} = \sqrt{\frac{\nu}{\frac{3}{4}\nu_\mathrm{R}}}.
$$ {#eq:xry-qk}
Với nhôm, $Q_\mathrm{K} = 12{,}05$; với silic, 13,04; với canxi, 19,00; với kẽm, 29,01. Mỗi nguyên tố cho một số nhỏ hơn một đơn vị so với vị trí của nó trong bảng tuần hoàn: nhôm là nguyên tố thứ mười ba, kẽm là nguyên tố thứ ba mươi. Các số tăng từng đơn vị từ mỗi nguyên tố sang nguyên tố tiếp theo.

Thừa số $\frac{3}{4}$ có một ý nghĩa mà mô hình nguyên tử của Bohr cho năm 1913 và Chương 8 suy ra. Một electron duy nhất liên kết với một hạt nhân có điện tích $Ze$ có các mức năng lượng
$$
E_n = -\frac{h\nu_\mathrm{R}Z^2}{n^2}, \qquad n = 1, 2, 3, \ldots,
$$ {#eq:xry-bohr-levels}
trong đó $h\nu_\mathrm{R} = \qty{13.606}{eV}$ là năng lượng Rydberg. Với $Z = 1$, các hiệu của các mức này cho các tần số $\nu_\mathrm{R}(1/2^2 - 1/n^2)$ của các vạch Balmer của hiđro (@eq:cri-balmer). Hiện giờ hãy chấp nhận công thức này.

Vạch K-alpha là bước nhảy của một electron từ lớp L, $n = 2$, vào một lỗ trống trong lớp K, $n = 1$. Trước bước nhảy, còn lại một electron trong lớp K. Phần lớn thời gian nó nằm giữa hạt nhân và electron L, và nó che đi một đơn vị điện tích của hạt nhân: electron nhảy thấy khoảng $(Z - 1)e$. Với $Z - 1$ thay cho $Z$ trong @eq:xry-bohr-levels,
$$
h\nu_{\mathrm{K}\alpha} = h\nu_\mathrm{R}(Z - 1)^2\left(\frac{1}{1^2} - \frac{1}{2^2}\right) = \frac{3}{4}h\nu_\mathrm{R}(Z - 1)^2.
$$ {#eq:xry-moseley}
Tính bằng electronvôn, biểu thức này là $E_{\mathrm{K}\alpha} = \qty{10.204}{eV} \times (Z - 1)^2$, và theo dạng của Moseley là $\sqrt{\nu} = \sqrt{\frac{3}{4}\nu_\mathrm{R}}\,(Z - 1)$, tức là $Q_\mathrm{K} = Z - 1$.

::: law law:xry-moseley (Định luật Moseley) {evidence=xp:xry-moseley lean="none: an empirical law tested by measurement; the screening argument is a model, not a theorem"}
Tần số của một vạch tia X đặc trưng của một nguyên tố tăng theo số hiệu nguyên tử $Z$ của nó như $\nu = A(Z - b)^2$, trong đó $A$ và $b$ là các hằng số của vạch. Với K-alpha, $A = \frac{3}{4}\nu_\mathrm{R}$ và $b \approx 1$, @eq:xry-moseley; với L-alpha, $A = \frac{5}{36}\nu_\mathrm{R}$ và $b \approx 7{,}4$. Định luật là gần đúng. Với K-alpha nó đúng trong khoảng 0,6 phần trăm từ kali đến kẽm, và sai số tăng với các nguyên tố nhẹ hơn và nặng hơn, tới 2,3 phần trăm ở bạc.
:::

Đây là **định luật Moseley**. Với vạch L-alpha, Moseley tìm được $\sqrt{\nu/(\frac{5}{36}\nu_\mathrm{R})} \approx N - 7{,}4$, với thừa số $\frac{5}{36} = \frac{1}{2^2} - \frac{1}{3^2}$ của một bước nhảy từ $n = 3$ xuống $n = 2$ [@moseley1914]. Electron L rơi xuống bị nhiều electron hơn chắn, nên $b$ của nó lớn hơn.

::: example ex:xry-fe-cu (Các vạch K-alpha của sắt và đồng)
Dùng @eq:xry-moseley để tiên đoán năng lượng và bước sóng của vạch K-alpha của sắt, $Z = 26$, và của đồng, $Z = 29$. So sánh với cơ sở dữ liệu NIST.

Với sắt, $E = \qty{10.2043}{eV} \times 25^2 = \qty{6377.7}{eV}$, và $\lambda = hc/E = \qty{1239.84}{eV.nm}/\qty{6377.7}{eV} = \qty{194.40}{pm}$. Với đồng, $E = \qty{10.2043}{eV} \times 28^2 = \qty{8000.1}{eV}$, và $\lambda = \qty{154.98}{pm}$.

Cơ sở dữ liệu NIST cho K-alpha 1 và K-alpha 2 của sắt tại $\qty{6404.01}{eV}$ và $\qty{6391.03}{eV}$, với giá trị trung bình $\qty{6399.7}{eV}$ theo các trọng số 2 và 1, và với đồng giá trị trung bình $\qty{8041.2}{eV}$ [@deslattes2003]. Định luật thấp 0,34 phần trăm với sắt và thấp 0,51 phần trăm với đồng. Sự chắn bởi đúng một điện tích và các mức của @eq:xry-bohr-levels chưa phải là toàn bộ câu chuyện, nhưng chúng cho vạch với sai số nhỏ hơn một phần trăm mà không có hằng số điều chỉnh nào.
:::

::: example ex:xry-identify (Bia là nguyên tố nào?)
Một bia cho một vạch K-alpha tại $\qty{229.1}{pm}$. Đó là nguyên tố nào?

Năng lượng là $E = \qty{1239.84}{eV.nm}/\qty{0.2291}{nm} = \qty{5411.8}{eV}$. Theo @eq:xry-moseley, $(Z - 1)^2 = 5411{,}8/10{,}2043 = 530{,}35$, nên $Z - 1 = 23{,}03$ và $Z = 24{,}03$. Số hiệu nguyên tử là một số nguyên, nên $Z = 24$: bia là crom. Phần lẻ $0{,}03$ là sai số của định luật, phép làm tròn hấp thụ nó.
:::

## Cái thang của Moseley

::: experiment xp:xry-moseley (Các vạch K và L từ nhôm đến vàng, 1913 và 1914)
Moseley đo các vạch K-alpha của 21 nguyên tố, từ nhôm ($N = 13$) đến bạc ($N = 47$), và các vạch L-alpha của 24 nguyên tố, từ zirconi ($N = 40$) đến vàng ($N = 79$) [@moseley1913; @moseley1914]. Các bảng của ông cho các bước sóng theo đơn vị $10^{-8}$ cm và các số $Q_\mathrm{K}$ và $Q_\mathrm{L}$. Ông viết rằng $Q_\mathrm{K} = N - 1$ với một mức gần đúng tốt, trừ các bước sóng ngắn nhất, các bước sóng này lệch dần khỏi quy tắc đó, và rằng $Q_\mathrm{L} = N - 7{,}4$ với một độ lệch hệ thống. Bộ số liệu `data/Q1/moseley1914` chứa cả hai bảng, và `data/Q1/nist-xray` chứa năng lượng của cùng các vạch đó từ cơ sở dữ liệu NIST [@deslattes2003].
:::

Vẽ $\sqrt{\nu}$ theo $N$ cho mọi vạch, và chúng nằm trên hai đường thẳng, một cho K và một cho L, @fig:xry-moseley-fit. Moseley lấy thứ tự của các nguyên tố từ khối lượng nguyên tử của chúng, và ông để một chỗ trống ở bất cứ đâu đường thẳng cần một chỗ trống. Ông gọi số nguyên $N$ là **số hiệu nguyên tử** của nguyên tố: số đơn vị điện tích dương trên hạt nhân của nó, và vị trí của nó trong bảng tuần hoàn. Rutherford đã tìm ra hạt nhân năm 1911 (Chương 6), và năm 1913 van den Broek đã đề xuất rằng điện tích của nó theo đơn vị $e$ là vị trí của nguyên tố trong bảng. Các vạch của Moseley đo điện tích đó, từng nguyên tố một [@moseley1914].

::: figure fig:xry-moseley-fit {fig=q1-05-moseley-fit width=1}
Số liệu của Moseley: căn bậc hai của tần số của vạch K-alpha (các chấm) và của vạch L-alpha (các vòng tròn) theo số hiệu nguyên tử [@moseley1914], với đường thẳng bình phương tối thiểu của mỗi dãy. Các đường chấm đánh dấu bốn số từ 13 đến 79 chưa có nguyên tố nào được biết năm 1914.
:::

Cái thang xác định thứ tự của các nguyên tố. Coban có khối lượng nguyên tử 58,93 và niken 58,69, nên thứ tự của khối lượng đặt niken trước; hoá học của hai nguyên tố đặt coban trước. Các vạch của Moseley đặt coban ở 27 và niken ở 28. Với thứ tự của khối lượng, hai điểm sẽ nằm cách đường thẳng 0,5, ở hai phía đối nhau, trong khi mọi điểm khác của dãy K nằm cách nó trong khoảng 0,16. Cũng như vậy, các vạch đặt argon trước kali và tellua trước iốt, ngược với khối lượng của chúng [@moseley1914].

## Phép khớp

::: lab lab:xry-moseley-fit (Làm khớp đường thẳng của Moseley và so sánh nó với các giá trị ngày nay) {kind=data data=moseley1914}
*Mục tiêu.* Làm khớp một đường thẳng $\sqrt{\nu} = a + bZ$ với các vạch K-alpha của Moseley, tìm hệ số góc $b$ và điểm cắt $Z_0 = -a/b$ cùng các độ bất định của chúng, và so sánh chúng với @eq:xry-moseley và với các giá trị ngày nay.

*Dữ liệu.* Tệp `data/Q1/moseley1914/extract/k-series.csv` cho bước sóng của K-alpha với 21 nguyên tố [@moseley1914]. Với $\nu = c/\lambda$, mỗi bước sóng cho một điểm $(Z_i, \sqrt{\nu_i})$; đơn vị của $\sqrt{\nu}$ ở đây là $\qty{e8}{Hz^{1/2}}$. Tệp `data/Q1/nist-xray/extract/xray-energies.csv` cho K-alpha 1 và K-alpha 2 của cùng các nguyên tố [@deslattes2003]; máy quang phổ của Moseley không tách được hai vạch, nên hãy so sánh với giá trị trung bình của chúng theo các trọng số 2 và 1. Tệp không cho độ bất định của các bước sóng của Moseley, nên phép khớp cho mọi điểm cùng một trọng số và lấy độ phân tán từ các phần dư.

*Phân tích.*

1. Làm khớp đường thẳng bằng bình phương tối thiểu (math3:P2, Chương 10). Hệ số góc và tung độ gốc có các sai số chuẩn $\sigma_b$ và $\sigma_a$, và hiệp phương sai của chúng là $\operatorname{cov}(a, b) = -\bar{Z}\sigma_b^2$, trong đó $\bar{Z}$ là giá trị trung bình của các $Z_i$.
2. Điểm cắt $Z_0 = -a/b$ phụ thuộc vào cả $a$ và $b$, hai đại lượng này tương quan với nhau, nên phương sai của nó là
$$
\sigma_{Z_0}^2 = \frac{\sigma_a^2}{b^2} + \frac{a^2\sigma_b^2}{b^4} + \frac{2a}{b^3}\operatorname{cov}(a, b).
$$ {#eq:xry-z0-var}
3. So sánh $b$ với $\sqrt{\frac{3}{4}\nu_\mathrm{R}} = 0{,}49673$ theo cùng đơn vị, và $Z_0$ với 1.
4. Làm lại phép khớp chỉ với mười nguyên tố từ canxi đến kẽm, và với các giá trị NIST tại cùng 21 giá trị của $Z$. Xem các phần dư của mỗi phép khớp.

*Kết quả.* Cả 21 điểm cho $b = 0{,}5042 \pm 0{,}0016$, $a = -0{,}660 \pm 0{,}049$ và độ lệch chuẩn $s = 0{,}075$ của các phần dư. Khi đó $Z_0 = 1{,}31 \pm 0{,}09$; nếu không có số hạng hiệp phương sai, độ bất định sẽ là 0,097. Các phần dư lớn nhất là của molypđen, $-0{,}124$, và ruteni, $+0{,}153$, ở các bước sóng ngắn. Mười điểm từ canxi đến kẽm cho $b = 0{,}4983 \pm 0{,}0009$ và $Z_0 = 1{,}08 \pm 0{,}045$, với các phần dư không lớn hơn 0,018. Hệ số góc này cao hơn hệ số góc của @eq:xry-moseley 0,32 phần trăm, tức là 1,7 sai số chuẩn, và $Z_0$ cao hơn 1 một lượng 1,8 sai số chuẩn. Các giá trị NIST tại cùng 21 giá trị của $Z$ cho $b = 0{,}5040 \pm 0{,}0008$ và $Z_0 = 1{,}26 \pm 0{,}05$. Các phần dư của chúng không phân tán ngẫu nhiên: chúng dương ở cả hai đầu và âm ở giữa, $+0{,}076$ ở nhôm, $-0{,}041$ ở kẽm và $+0{,}064$ ở bạc, @fig:xry-moseley-residuals.

*Những điểm cần nghi ngờ.* Một quy luật trong các phần dư nghĩa là mô hình không đúng, và khi đó các sai số chuẩn của phép khớp, vốn giả thiết một độ phân tán ngẫu nhiên, không cho độ bất định thật. Sai số của các giá trị NIST nhỏ hơn rất nhiều so với các phần dư này, nên độ cong là thật: đường thẳng của @eq:xry-moseley là một phép gần đúng, và hệ số góc của đường thẳng tốt nhất phụ thuộc vào khoảng $Z$ mà bạn làm khớp. Chính Moseley đã thấy độ cong này. Từ nhôm đến kẽm, các bước sóng của ông dài hơn các giá trị ngày nay từ 0,17 đến 0,59 phần trăm, với giá trị trung bình 0,39 phần trăm. Một độ lệch cùng một dấu ở mọi nguyên tố chỉ ra một sai số chung cho mọi vạch của ông, như khoảng cách $d$ của tinh thể của ông, đại lượng này đi vào mọi bước sóng như một thừa số. Từ ytri đến bạc, sai số của ông từ $-1{,}0$ đến $+1{,}4$ phần trăm: các vạch này phản xạ tại các góc nhỏ, nơi một sai số nhỏ của góc là một sai số lớn của bước sóng.
:::

::: figure fig:xry-moseley-residuals {fig=q1-05-moseley-residuals width=1}
Các phần dư so với đường thẳng bình phương tối thiểu được làm khớp với các giá trị NIST của K-alpha tại 21 nguyên tố của Moseley [@deslattes2003]: chính các giá trị NIST (các chấm) và các giá trị của Moseley (các vòng tròn) [@moseley1914]. Hình chữ U trơn của các chấm là độ cong của định luật; sự phân tán của các vòng tròn ở $Z$ lớn là sai số của các phép đo của ông.
:::

## Các chỗ trống

Phép khớp có các chỗ trống. Từ nhôm đến vàng, Moseley tìm thấy các nguyên tố đã biết ở mọi số trừ ba số: 43, giữa molypđen và ruteni; 61, giữa neođim và samari; và 75, giữa vonfram và osimi. Ông viết rằng ba nguyên tố, và chỉ ba, vẫn phải tồn tại trong khoảng đó, và rằng có thể tiên đoán phổ tia X của chúng [@moseley1914]. Nguyên tố 75, rheni, được tìm thấy năm 1925. Các nguyên tố 43 và 61 không có đồng vị bền; tecneti được tạo ra lần đầu năm 1937, và prometi được tìm thấy năm 1945 trong các sản phẩm của phân hạch.

Một chỗ trống thứ tư bị che khuất. Welsbach đã tuyên bố tách tuli thành hai nguyên tố, và Moseley cho tuli hai vị trí [@moseley1914]. Các nguyên tố sau tuli dịch lên một vị trí, và số 72 có vẻ đã có nguyên tố. Năm 1923 Dirk Coster và George de Hevesy tìm thấy các vạch tia X mới trong các quặng zirconi, tại các vị trí mà định luật Moseley cho với $Z = 72$. Họ đặt tên nguyên tố là hafni [@coster1923]. Định luật đã cho thấy chỗ trống cũng tìm ra nguyên tố lấp chỗ trống đó.

::: check chk:xry-moseley
1. Dùng @eq:xry-moseley để tìm năng lượng của vạch K-alpha của niken, $Z = 28$, tính bằng keV.
2. Một vạch K-alpha có năng lượng $\qty{17.44}{keV}$. Tìm $Z$.
3. Các điểm của Moseley cho coban và niken sẽ nằm xa đường thẳng nếu hai nguyên tố theo thứ tự của khối lượng nguyên tử của chúng. Vì sao điều đó cho thấy rằng $Z$, chứ không phải khối lượng, quyết định phổ tia X?
:::
