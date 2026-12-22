---
title: Định luật Moseley
source: content/Q1-modern-physics/05-compton-effect/03-xry-moseley.md
source_hash: "c054917f"
translator: agent
reviewed_by: ""
---

Sắt khác đồng ở chỗ nào? Năm 1913, bảng tuần hoàn đã xếp các nguyên tố theo thứ tự, nhưng chưa ai biết thứ tự ấy đếm cái gì. Barkla biết mỗi nguyên tố có tia K và tia L riêng. Cha con Bragg có máy quang phổ để đo bước sóng của chúng. Năm 1913 và 1914, Henry Moseley ghép hai điều ấy lại và đo các vạch K và L của 39 nguyên tố. Tần số của các vạch theo một quy tắc đơn giản. Quy tắc này gán cho mỗi nguyên tố một số nguyên, và hoá ra số đó chính là điện tích hạt nhân. Mục này khớp số liệu của Moseley và so với giá trị ngày nay. Rồi nó đọc ý nghĩa các chỗ trống trong danh sách của ông.

## Phương pháp của Moseley

Moseley làm việc lúc đầu ở Manchester, sau ở Oxford [@moseley1913; @moseley1914]. Ông dùng phương pháp của cha con Bragg, nhưng thay buồng ion hoá bằng kính ảnh. Một tinh thể kali feroxianua duy nhất, với khoảng cách mặt phẳng $d = \qty{0.8454}{nm}$, dùng cho mọi phép đo của ông. Muốn so sánh nhiều nguyên tố, ông cần thay bia thật nhanh. Nên các bia được đặt trên một xe goòng nhỏ bên trong ống tia X. Ông kéo xe qua lại bằng một sợi dây câu bằng tơ, và từng nguyên tố lần lượt đi vào dưới chùm tia catốt. Ông không phải mở ống lần nào. Trên kính ảnh, mỗi vạch của bia để lại một vạch sắc nét ở góc Bragg riêng. Hãy đặt kính ảnh của các nguyên tố liền nhau chồng lên nhau, @fig:xry-moseley-ladder. Từ nguyên tố này sang nguyên tố kế tiếp, các vạch lùi dần về phía bước sóng ngắn như những bậc thang.

::: figure fig:xry-moseley-ladder {fig=q1-05-moseley-ladder width=1 interactive=moseley-ladder}
Các vạch K của Moseley từ canxi đến kẽm, vẽ lại thành các dải giống ảnh chụp của ông [@moseley1914]. Các vạch nằm ở bước sóng ghi trong bảng của ông. Vạch alpha và vạch beta lùi về phía bước sóng ngắn từ nguyên tố này sang nguyên tố kế tiếp. Hình bỏ vạch beta của mangan, vì con số in trong bài không thể đúng. Trong bản động, bạn đi từng bước theo $Z$, và điểm của mỗi nguyên tố được thêm vào đồ thị $\sqrt{\nu}$ theo $Z$.
:::

Bước sóng thay đổi đều đặn từ nguyên tố này sang nguyên tố khác, nhưng các bước không bằng nhau. Có đại lượng nào tăng đúng một bước như nhau mỗi lần không? Moseley tìm ra nó ở căn bậc hai của tần số, $\sqrt{\nu} = \sqrt{c/\lambda}$.

## Căn bậc hai của tần số

Với vạch K-alpha, Moseley so $\sqrt{\nu}$ với tần số Rydberg của hiđro, $\nu_\mathrm{R} = R_\infty c = \qty{3.28984e15}{Hz}$, và lập ra số
$$
Q_\mathrm{K} = \sqrt{\frac{\nu}{\frac{3}{4}\nu_\mathrm{R}}}.
$$ {#eq:xry-qk}
Với nhôm, $Q_\mathrm{K} = 12{,}05$; với silic, 13,04; với canxi, 19,00; với kẽm, 29,01. Các số tăng đúng một đơn vị từ nguyên tố này sang nguyên tố kế tiếp. Và mỗi số nhỏ hơn số thứ tự của nguyên tố trong bảng tuần hoàn đúng một đơn vị. Nhôm là nguyên tố thứ mười ba, còn kẽm là nguyên tố thứ ba mươi.

Vì sao lại là $\frac{3}{4}$, và vì sao lại nhỏ hơn một đơn vị? Mô hình nguyên tử của Bohr năm 1913 cho câu trả lời, và Chương 8 sẽ suy ra nó. Một electron duy nhất liên kết với hạt nhân điện tích $Ze$ có các mức năng lượng
$$
E_n = -\frac{h\nu_\mathrm{R}Z^2}{n^2}, \qquad n = 1, 2, 3, \ldots,
$$ {#eq:xry-bohr-levels}
trong đó $h\nu_\mathrm{R} = \qty{13.606}{eV}$ là năng lượng Rydberg. Với $Z = 1$, hiệu giữa các mức này cho tần số $\nu_\mathrm{R}(1/2^2 - 1/n^2)$ của các vạch Balmer của hiđro (@eq:cri-balmer). Tạm thời hãy chấp nhận công thức này.

Vạch K-alpha ứng với electron nhảy từ lớp L, $n = 2$, xuống lỗ trống ở lớp K, $n = 1$. Trước khi nhảy, lớp K còn lại một electron. Phần lớn thời gian, electron này nằm giữa hạt nhân và electron L. Nên nó che mất một đơn vị điện tích hạt nhân, và electron đang nhảy chỉ thấy khoảng $(Z - 1)e$. Thay $Z$ bằng $Z - 1$ trong @eq:xry-bohr-levels, ta được
$$
h\nu_{\mathrm{K}\alpha} = h\nu_\mathrm{R}(Z - 1)^2\left(\frac{1}{1^2} - \frac{1}{2^2}\right) = \frac{3}{4}h\nu_\mathrm{R}(Z - 1)^2.
$$ {#eq:xry-moseley}
Tính bằng electronvôn, đó là $E_{\mathrm{K}\alpha} = \qty{10.204}{eV} \times (Z - 1)^2$. Viết theo kiểu Moseley, đó là $\sqrt{\nu} = \sqrt{\frac{3}{4}\nu_\mathrm{R}}\,(Z - 1)$, tức $Q_\mathrm{K} = Z - 1$.

::: law law:xry-moseley (Định luật Moseley) {evidence=xp:xry-moseley lean="none: an empirical law tested by measurement; the screening argument is a model, not a theorem"}
Tần số của một vạch tia X đặc trưng tăng theo số hiệu nguyên tử $Z$ của nguyên tố theo quy luật $\nu = A(Z - b)^2$. Ở đây $A$ và $b$ là các hằng số của vạch. Với K-alpha, $A = \frac{3}{4}\nu_\mathrm{R}$ và $b \approx 1$, @eq:xry-moseley; với L-alpha, $A = \frac{5}{36}\nu_\mathrm{R}$ và $b \approx 7{,}4$. Định luật chỉ đúng gần đúng. Với K-alpha, nó đúng tới 0,6 phần trăm từ kali đến kẽm. Sai số tăng dần với các nguyên tố nhẹ hơn và nặng hơn, tới 2,3 phần trăm ở bạc.
:::

Đây là **định luật Moseley**. Các vạch L cũng theo định luật này. Với L-alpha, Moseley tìm được $\sqrt{\nu/(\frac{5}{36}\nu_\mathrm{R})} \approx N - 7{,}4$ [@moseley1914]. Thừa số $\frac{5}{36} = \frac{1}{2^2} - \frac{1}{3^2}$ ứng với bước nhảy từ $n = 3$ xuống $n = 2$. Electron L rơi xuống bị nhiều electron hơn che chắn, nên $b$ của nó lớn hơn.

::: example ex:xry-fe-cu (Vạch K-alpha của sắt và đồng)
Dùng @eq:xry-moseley để dự đoán năng lượng và bước sóng của vạch K-alpha của sắt, $Z = 26$, và của đồng, $Z = 29$. So với cơ sở dữ liệu NIST.

Với sắt, $E = \qty{10.2043}{eV} \times 25^2 = \qty{6377.7}{eV}$, và $\lambda = hc/E = \qty{1239.84}{eV.nm}/\qty{6377.7}{eV} = \qty{194.40}{pm}$. Với đồng, $E = \qty{10.2043}{eV} \times 28^2 = \qty{8000.1}{eV}$, và $\lambda = \qty{154.98}{pm}$.

Theo cơ sở dữ liệu NIST, K-alpha 1 và K-alpha 2 của sắt ở $\qty{6404.01}{eV}$ và $\qty{6391.03}{eV}$ [@deslattes2003]. Trung bình với trọng số 2 và 1 là $\qty{6399.7}{eV}$. Với đồng, giá trị trung bình là $\qty{8041.2}{eV}$. Vậy định luật cho thấp hơn 0,34 phần trăm với sắt và 0,51 phần trăm với đồng. Che chắn đúng một điện tích cùng các mức của @eq:xry-bohr-levels chưa nói hết mọi chuyện. Nhưng không cần hằng số nào để chỉnh, chúng vẫn cho vạch chính xác tới dưới một phần trăm.
:::

::: example ex:xry-identify (Bia làm bằng nguyên tố nào?)
Một bia cho vạch K-alpha ở $\qty{229.1}{pm}$. Đó là nguyên tố nào?

Năng lượng là $E = \qty{1239.84}{eV.nm}/\qty{0.2291}{nm} = \qty{5411.8}{eV}$. Theo @eq:xry-moseley, $(Z - 1)^2 = 5411{,}8/10{,}2043 = 530{,}35$, nên $Z - 1 = 23{,}03$ và $Z = 24{,}03$. Số hiệu nguyên tử phải là số nguyên, nên $Z = 24$, và bia làm bằng crom. Phần lẻ $0{,}03$ là sai số của định luật, và phép làm tròn đã bỏ nó đi.
:::

## Bậc thang của Moseley

::: experiment xp:xry-moseley (Vạch K và L từ nhôm đến vàng, 1913 và 1914)
Moseley đo vạch K-alpha của 21 nguyên tố, từ nhôm ($N = 13$) đến bạc ($N = 47$) [@moseley1913; @moseley1914]. Ông còn đo vạch L-alpha của 24 nguyên tố, từ zirconi ($N = 40$) đến vàng ($N = 79$). Bảng của ông cho bước sóng theo đơn vị $10^{-8}$ cm, cùng các số $Q_\mathrm{K}$ và $Q_\mathrm{L}$. Ông viết rằng $Q_\mathrm{K} = N - 1$ khá đúng, trừ ở những bước sóng ngắn nhất, nơi các điểm lệch dần khỏi quy tắc. Với vạch L, ông viết $Q_\mathrm{L} = N - 7{,}4$, kèm một độ lệch có hệ thống. Tập dữ liệu `data/Q1/moseley1914` chứa cả hai bảng. Tập dữ liệu `data/Q1/nist-xray` chứa năng lượng của cùng các vạch ấy lấy từ cơ sở dữ liệu NIST [@deslattes2003].
:::

Vẽ $\sqrt{\nu}$ theo $N$ cho mọi vạch, ta thấy chúng nằm trên hai đường thẳng, một cho K và một cho L, @fig:xry-moseley-fit. Moseley xếp thứ tự các nguyên tố theo khối lượng nguyên tử. Chỗ nào đường thẳng cần một vị trí mà chưa có nguyên tố nào, ông để trống. Ông gọi số nguyên $N$ là **số hiệu nguyên tử** của nguyên tố. Đó là số đơn vị điện tích dương trên hạt nhân, và cũng là vị trí của nguyên tố trong bảng tuần hoàn. Rutherford đã tìm ra hạt nhân năm 1911 (Chương 6). Năm 1913, van den Broek đề xuất rằng điện tích hạt nhân, tính theo đơn vị $e$, bằng số thứ tự của nguyên tố trong bảng. Các vạch của Moseley đo được điện tích ấy, cho từng nguyên tố [@moseley1914].

::: figure fig:xry-moseley-fit {fig=q1-05-moseley-fit width=1}
Số liệu của Moseley: căn bậc hai tần số của vạch K-alpha (chấm đặc) và vạch L-alpha (vòng tròn) theo số hiệu nguyên tử [@moseley1914]. Mỗi dãy có đường khớp bình phương tối thiểu riêng. Các đường chấm đánh dấu bốn số trong khoảng từ 13 đến 79 mà năm 1914 chưa có nguyên tố nào được biết.
:::

Bậc thang này cũng phân xử thứ tự các nguyên tố ở những chỗ khối lượng và hoá học mâu thuẫn nhau. Coban có khối lượng nguyên tử 58,93, còn niken 58,69. Nên xếp theo khối lượng thì niken đứng trước, nhưng xét tính chất hoá học thì coban đứng trước. Các vạch của Moseley đặt coban ở 27 và niken ở 28. Nếu xếp theo khối lượng, hai điểm này sẽ lệch khỏi đường thẳng 0,5, mỗi điểm một phía. Mọi điểm khác của dãy K đều lệch không quá 0,16. Cũng vậy, các vạch đặt argon trước kali và telu trước iot, ngược với khối lượng của chúng [@moseley1914].

## Phép khớp

::: lab lab:xry-moseley-fit (Khớp đường thẳng của Moseley và so với giá trị ngày nay) {kind=data data=moseley1914}
*Mục tiêu.* Số liệu của chính Moseley theo định luật của ông tốt đến đâu? Hãy khớp đường thẳng $\sqrt{\nu} = a + bZ$ với các vạch K-alpha của ông. Tìm hệ số góc $b$ và điểm cắt $Z_0 = -a/b$, cùng độ bất định của chúng. Rồi so chúng với @eq:xry-moseley và với giá trị ngày nay.

*Dữ liệu.* Tệp `data/Q1/moseley1914/extract/k-series.csv` cho bước sóng K-alpha của 21 nguyên tố [@moseley1914]. Với $\nu = c/\lambda$, mỗi bước sóng cho một điểm $(Z_i, \sqrt{\nu_i})$; ở đây $\sqrt{\nu}$ tính theo đơn vị $\qty{1e8}{Hz^{1/2}}$. Tệp `data/Q1/nist-xray/extract/xray-energies.csv` cho K-alpha 1 và K-alpha 2 của cùng các nguyên tố đó [@deslattes2003]. Máy quang phổ của Moseley không tách được hai vạch này, nên hãy so với trung bình của chúng theo trọng số 2 và 1. Bảng của ông không ghi độ bất định của bước sóng. Nên phép khớp coi mọi điểm có cùng trọng số, và ước lượng độ tản mạn từ các phần dư.

*Phân tích.*

1. Khớp đường thẳng bằng phương pháp bình phương tối thiểu (math3:P2, Chương 10). Hệ số góc và tung độ gốc có sai số chuẩn $\sigma_b$ và $\sigma_a$. Hiệp phương sai của chúng là $\operatorname{cov}(a, b) = -\bar{Z}\sigma_b^2$, với $\bar{Z}$ là trung bình của các $Z_i$.
2. Điểm cắt $Z_0 = -a/b$ phụ thuộc cả $a$ lẫn $b$. Hai đại lượng này tương quan với nhau, nên phương sai của $Z_0$ là
$$
\sigma_{Z_0}^2 = \frac{\sigma_a^2}{b^2} + \frac{a^2\sigma_b^2}{b^4} + \frac{2a}{b^3}\operatorname{cov}(a, b).
$$ {#eq:xry-z0-var}
3. So $b$ với $\sqrt{\frac{3}{4}\nu_\mathrm{R}} = 0{,}49673$ theo cùng đơn vị, và so $Z_0$ với 1.
4. Làm lại phép khớp, một lần chỉ với mười nguyên tố từ canxi đến kẽm, một lần với giá trị NIST ở cùng 21 giá trị $Z$. Xem phần dư của từng phép khớp.

*Kết quả.* Cả 21 điểm cho $b = 0{,}5042 \pm 0{,}0016$ và $a = -0{,}660 \pm 0{,}049$, với độ lệch chuẩn của phần dư $s = 0{,}075$. Khi đó $Z_0 = 1{,}31 \pm 0{,}09$; nếu bỏ số hạng hiệp phương sai thì độ bất định sẽ là 0,097. Phần dư lớn nhất nằm ở các bước sóng ngắn: molypđen, $-0{,}124$, và ruteni, $+0{,}153$. Mười điểm từ canxi đến kẽm khớp tốt hơn nhiều. Chúng cho $b = 0{,}4983 \pm 0{,}0009$ và $Z_0 = 1{,}08 \pm 0{,}045$, với phần dư không quá 0,018. Hệ số góc này cao hơn hệ số góc của @eq:xry-moseley 0,32 phần trăm, tức 1,7 lần sai số chuẩn. Còn $Z_0$ cao hơn 1 khoảng 1,8 lần sai số chuẩn. Giá trị NIST ở cùng 21 giá trị $Z$ cho $b = 0{,}5040 \pm 0{,}0008$ và $Z_0 = 1{,}26 \pm 0{,}05$. Nhưng phần dư của chúng không tản mạn ngẫu nhiên, @fig:xry-moseley-residuals. Chúng dương ở hai đầu và âm ở giữa: $+0{,}076$ ở nhôm, $-0{,}041$ ở kẽm và $+0{,}064$ ở bạc.

*Những điểm cần nghi ngờ.* Phần dư có quy luật nghĩa là mô hình chưa đúng. Khi đó sai số chuẩn của phép khớp không phản ánh độ bất định thật, vì nó giả thiết các điểm tản mạn ngẫu nhiên. Sai số của giá trị NIST nhỏ hơn các phần dư này rất nhiều, nên độ cong là có thật. Đường thẳng của @eq:xry-moseley chỉ là gần đúng, và hệ số góc của đường khớp tốt nhất tuỳ vào khoảng $Z$ mà bạn chọn. Chính Moseley đã thấy độ cong này. Còn sai số của riêng ông thì sao? Từ nhôm đến kẽm, bước sóng của ông dài hơn giá trị ngày nay từ 0,17 đến 0,59 phần trăm. Trung bình là 0,39 phần trăm. Lệch cùng một dấu ở mọi nguyên tố cho thấy có một sai số chung cho mọi vạch. Khoảng cách $d$ của tinh thể chính là loại sai số như vậy, vì nó nhân vào mọi bước sóng. Từ ytri đến bạc, sai số của ông dao động từ $-1{,}0$ đến $+1{,}4$ phần trăm. Các vạch này phản xạ ở góc nhỏ, nơi sai một chút về góc thành sai nhiều về bước sóng.
:::

::: figure fig:xry-moseley-residuals {fig=q1-05-moseley-residuals width=1}
Phần dư so với một đường thẳng duy nhất, là đường khớp bình phương tối thiểu với giá trị NIST của K-alpha ở 21 nguyên tố của Moseley [@deslattes2003]. Chấm đặc là chính các giá trị NIST, còn vòng tròn là giá trị của Moseley [@moseley1914]. Hình chữ U trơn của các chấm là độ cong của định luật. Độ tản mạn của các vòng tròn ở $Z$ lớn là sai số đo của ông.
:::

## Các chỗ trống

Hãy nhìn lại @fig:xry-moseley-fit: đường thẳng có những chỗ trống. Từ nhôm đến vàng, Moseley thấy mọi số đều có nguyên tố đã biết, trừ ba số. Đó là 43, giữa molypđen và ruteni; 61, giữa neođim và samari; và 75, giữa vonfram và osmi. Ông viết rằng trong khoảng ấy còn đúng ba nguyên tố, không hơn, chưa được tìm thấy [@moseley1914]. Phổ tia X của chúng có thể dự đoán trước. Nguyên tố 75, reni, được tìm thấy năm 1925. Nguyên tố 43 và 61 không có đồng vị bền. Tecneti được tạo ra lần đầu năm 1937, còn prometi được tìm thấy năm 1945 trong các sản phẩm phân hạch.

Còn một chỗ trống thứ tư bị che khuất. Welsbach từng tuyên bố đã tách tuli thành hai nguyên tố, nên Moseley dành cho tuli hai vị trí [@moseley1914]. Các nguyên tố sau tuli bị đẩy lên một bậc, và số 72 tưởng như đã có chủ. Năm 1923, Dirk Coster và George de Hevesy tìm thấy những vạch tia X mới trong quặng zirconi. Các vạch nằm đúng chỗ mà định luật Moseley cho với $Z = 72$. Họ đặt tên nguyên tố mới là hafni [@coster1923]. Định luật đã chỉ ra chỗ trống thì cũng tìm ra nguyên tố lấp chỗ trống ấy.

::: check chk:xry-moseley
1. Dùng @eq:xry-moseley để tìm năng lượng vạch K-alpha của niken, $Z = 28$, tính bằng keV.
2. Một vạch K-alpha có năng lượng $\qty{17.44}{keV}$. Tìm $Z$.
3. Nếu xếp coban và niken theo khối lượng nguyên tử, các điểm của Moseley cho hai nguyên tố này sẽ nằm xa đường thẳng. Vì sao điều đó cho thấy chính $Z$, chứ không phải khối lượng, quyết định phổ tia X?
:::
