---
title: Khối lượng rút gọn và hiđrô nặng
source: content/Q1-modern-physics/08-bohr-model/04-bhr-reduced-mass.md
source_hash: "8f0889a7"
translator: agent
reviewed_by: ""
---

Vạch H-alpha của Bohr ngắn hơn thực tế 5 phần $10^4$, và tỉ lệ ấy gần bằng $m_\mathrm{e}/m_\mathrm{p}$. Sự trùng hợp này không phải ngẫu nhiên. Ở Mục 2 proton đứng yên, nhưng electron kéo proton mạnh đúng bằng proton kéo electron, nên cả hai cùng chuyển động. Chính tỉ lệ nhỏ ấy đã giải quyết một cuộc tranh luận về heli năm 1913. Năm 1932 nó làm lộ ra một loại hiđrô thứ hai.

## Hai vật quay quanh khối tâm

Electron và hạt nhân cùng quay quanh khối tâm chung của chúng, @fig:bhr-two-body. M1 giải bài toán hai vật này cho lực hấp dẫn (@eq:two-body-relative). Lực Coulomb cũng giảm theo $1/r^2$, nên kết quả vẫn dùng được. Khoảng cách $r$ biến đổi như một vật duy nhất chịu cùng lực ấy, với khối lượng rút gọn ở Chương 7 của M1 (@eq:reduced-mass):
$$
\mu = \frac{m_\mathrm{e}M}{m_\mathrm{e} + M}.
$$ {#eq:bhr-reduced-mass}
Ở đây $M$ là khối lượng hạt nhân. Electron quay cách khối tâm một khoảng $rM/(m_\mathrm{e} + M)$, còn hạt nhân quay ở khoảng $rm_\mathrm{e}/(m_\mathrm{e} + M)$, phía bên kia.

::: figure fig:bhr-two-body {fig=q1-08-two-body width=1}
Hai vật được lực Coulomb giữ lại quay quanh khối tâm chung (dấu chữ thập) với cùng chu kì. (a) Hiđrô: proton quay cách khối tâm $1/1837$ khoảng cách $r$; ở đây đường tròn của nó được vẽ lớn gấp 100 lần so với đúng tỉ lệ. (b) Positronium: electron và positron có khối lượng bằng nhau, nên chúng chung một đường tròn, ở hai phía đối diện.
:::

Quy tắc của Bohr về mômen động lượng giờ áp dụng cho cả nguyên tử. Hai vật quay với cùng tốc độ góc $\omega$, nên mômen động lượng quanh khối tâm là $\mu r^2\omega = \mu rv$, trong đó $v = r\omega$ là tốc độ tương đối. Động năng là $\frac{1}{2}\mu v^2$, và định luật lực có dạng $\mu v^2/r = e^2/(4\pi\varepsilon_0r^2)$. Vì vậy mỗi bước ở Mục 2 vẫn đúng khi thay $m_\mathrm{e}$ bằng $\mu$. Các bán kính tăng theo hệ số $m_\mathrm{e}/\mu = 1 + m_\mathrm{e}/M$, và mọi năng lượng giảm theo nghịch đảo của hệ số ấy. Hằng số của các vạch của một nguyên tử có hạt nhân khối lượng $M$ là
$$
R_M = \frac{\mu}{m_\mathrm{e}}R_\infty = \frac{R_\infty}{1 + m_\mathrm{e}/M}.
$$ {#eq:bhr-rm}
Với hiđrô, $M = m_\mathrm{p}$ và $R_\mathrm{H} = \qty{1.0967758e7}{m^{-1}}$. Vạch H-alpha ở Mục 1 cho $\qty{1.096791e7}{m^{-1}}$. Hai giá trị giờ chỉ lệch nhau 1,4 phần $10^5$, trong khi mẫu đầu tiên của Bohr sai 5,3 phần $10^4$.

::: example ex:bhr-ionization-mu (Năng lượng ion hoá với khối lượng rút gọn)
Cần bao nhiêu năng lượng để giải phóng electron của hiđrô khỏi trạng thái cơ bản? So sánh kết quả với giá trị của NIST.

Theo @eq:bhr-rm, năng lượng ấy là $hcR_\mathrm{H} = hcR_\infty/(1 + m_\mathrm{e}/m_\mathrm{p})$. Với $hcR_\infty = \qty{13.605693}{eV}$ từ @ex:bhr-rinf-value và $m_\mathrm{e}/m_\mathrm{p} = 5{,}446170 \times 10^{-4}$, ta được $\qty{13.598287}{eV}$. NIST cho $\qty{13.598434599702}{eV}$ [@kramida2026]. Mẫu giờ thấp hơn $\qty{0.000147}{eV}$, tức 1,1 phần $10^5$. Khi proton đứng yên, mẫu cao hơn $\qty{0.00726}{eV}$, tệ hơn 49 lần. Mục 5 cho thấy phần còn lại đến từ thuyết tương đối và điện động lực học lượng tử.
:::

Tỉ lệ $m_\mathrm{e}/M$ trải trên một khoảng rộng, @fig:bhr-rydberg-mass. Với các hạt nhân nặng nhất, nó gần $10^{-6}$, và $R_M$ gần bằng $R_\infty$. Với một hạt nhân nhẹ như electron, tỉ lệ bằng 1 và $R_M = R_\infty/2$.

::: figure fig:bhr-rydberg-mass {fig=q1-08-rydberg-mass width=1 interactive=reduced-mass}
Mỗi vạch của một nguyên tử có một electron dài hơn bao nhiêu so với khi hạt nhân đứng yên, theo khối lượng $M$ của hạt nhân. Theo @eq:bhr-rm, tỉ lệ ấy là $(\lambda_M - \lambda_\infty)/\lambda_\infty = m_\mathrm{e}/M$. Ps là positronium, Mu là muonium (electron liên kết với một muon dương), còn H, D và T là ba đồng vị của hiđrô. Bản động cho phép bạn đặt $M$, và nó vẽ hai vật cùng vạch H-alpha.
:::

## Hiđrô nặng

Vì $R_M$ phụ thuộc khối lượng hạt nhân, hai đồng vị của cùng một nguyên tố có các vạch hơi khác nhau. Hạt nhân gồm một proton và một neutron (Chương 6) có khối lượng $m_\mathrm{d} = 3670{,}48\,m_\mathrm{e}$ [@mohr2025]. Nguyên tử có hạt nhân này là **đơteri**, hiđrô có số khối 2, kí hiệu D. Theo @eq:bhr-rm, hằng số của nó là $R_\mathrm{D} = \qty{1.0970743e7}{m^{-1}}$. Một vạch của đơteri có bước sóng $\lambda_\mathrm{D} = \lambda_\mathrm{H}R_\mathrm{H}/R_\mathrm{D}$, nên mỗi vạch ngắn hơn vạch tương ứng của hiđrô theo cùng một tỉ lệ:
$$
\frac{\lambda_\mathrm{H} - \lambda_\mathrm{D}}{\lambda_\mathrm{H}} = 1 - \frac{R_\mathrm{H}}{R_\mathrm{D}} = 2.720 \times 10^{-4}.
$$ {#eq:bhr-isotope-shift}
Giá trị này gần bằng $m_\mathrm{e}/m_\mathrm{p} - m_\mathrm{e}/m_\mathrm{d}$, vì cả hai tỉ lệ đều nhỏ.

::: example ex:bhr-dalpha (Độ dịch của D-alpha)
Vạch H-alpha của hiđrô nằm ở $\qty{656.279}{nm}$ trong không khí. D-alpha nằm ở đâu, và cần năng suất phân giải bao nhiêu để tách hai vạch?

Theo @eq:bhr-isotope-shift, độ dịch là $\qty{656.279}{nm} \times 2{,}72025 \times 10^{-4} = \qty{0.17852}{nm}$, nên D-alpha nằm ở $\qty{656.100}{nm}$. Chiết suất của không khí ở hai bước sóng này như nhau tới một phần $10^9$. Vì vậy tỉ lệ trên đúng trong không khí cũng như trong chân không. Để tách hai vạch, máy quang phổ cần năng suất phân giải $\lambda/\Delta\lambda = 3676$. Một cách tử tốt làm được điều đó. Cái khó là vạch rất mờ: trong hiđrô thường, cứ vài nghìn nguyên tử mới có chừng một nguyên tử đơteri.
:::

## Các kính ảnh của Urey năm 1932

Năm 1931, Raymond Birge và Donald Menzel so sánh nguyên tử khối của hiđrô đo bằng hoá học với giá trị đo bằng khối phổ kế. Họ đề xuất một đồng vị có số khối 2, cứ 4500 nguyên tử có một [@kragh2011]. Harold Urey, George Murphy và Ferdinand Brickwedde đi tìm các vạch của nó [@urey1932]. Một nguyên tử số khối 2 giữa hàng nghìn nguyên tử cho một vạch quá mờ, không thấy được. Vì thế trước hết Brickwedde làm tăng tỉ lệ của đồng vị nặng. Ông cho hiđrô lỏng bay hơi dần và giữ lại phần khí của xentimét khối cuối cùng. Mẫu thứ nhất lấy từ sáu lít cho bay hơi ở áp suất khí quyển, mẫu thứ hai từ bốn lít gần điểm ba.

Các phân tử nặng hơn bay hơi chậm hơn, nên phần còn lại giàu chúng hơn. Urey và Murphy cho khí phóng điện trong một ống và chụp ánh sáng của nó bằng một cách tử dài 21 foot, ở bậc hai. Thời gian phơi sáng của họ dài gấp 4500 lần mức mà các vạch của hiđrô thường cần. Các vạch mờ hiện ra đúng ở những chỗ đã tính, cạnh H-beta, H-gamma và H-delta, ngay cả trong hiđrô thường. Ở mẫu thứ hai chúng đậm hơn nhiều, và D-alpha cũng xuất hiện. @fig:bhr-urey cho thấy các độ dịch mà họ đo được.

::: figure fig:bhr-urey {fig=q1-08-urey width=1}
Độ dịch của các vạch của số khối 2 so với các vạch Balmer của hiđrô, do Urey, Brickwedde và Murphy đo năm 1932 (bộ dữ liệu `urey1932`). Mỗi độ dịch được chia cho bước sóng của hiđrô trong không khí lấy từ NIST. Mỗi lần đọc chính xác cỡ $\qty{0.002}{nm}$, vẽ thành một thanh. Các vạch ngắn: độ dịch mà các tác giả tính với các hằng số của năm 1931. Đường ngang: @eq:bhr-isotope-shift với các hằng số ngày nay.
:::

Các vạch này không phải vạch phân tử, cũng không phải bóng ma của các vạch mạnh. Cường độ của chúng so với các bóng ma thay đổi từ mẫu này sang mẫu khác [@urey1932]. Urey ước tính hiđrô thường chứa chừng một nguyên tử số khối 2 trong 4000 hoặc ít hơn, còn mẫu thứ hai chừng một trong 800. Urey được trao giải Nobel Hoá học năm 1934 vì đã khám phá ra hiđrô nặng.

::: lab lab:bhr-urey (Cân hạt nhân đơteri bằng máy quang phổ) {kind=data data=urey1932}
*Mục tiêu.* Tìm khối lượng hạt nhân của đồng vị mới từ chín độ dịch mà Urey, Brickwedde và Murphy đã đo.

*Dữ liệu.* Bảng trong bức thư năm 1932 (bộ dữ liệu `urey1932`) gồm bốn độ dịch tính toán và chín độ dịch trung bình quan sát được $\Delta\lambda$ của ba mẫu. Đơn vị là $\qty{0.1}{nm}$. Lấy bước sóng $\lambda_\mathrm{H}$ của hiđrô trong không khí từ bộ dữ liệu `nist-h-lines`.

*Phân tích.*

1. Với mỗi lần đọc, tính tỉ lệ $\epsilon = \Delta\lambda/\lambda_\mathrm{H}$.
2. Giải @eq:bhr-rm để tìm khối lượng chưa biết. Với $R_M/R_\mathrm{H} = 1/(1 - \epsilon)$, ta được $m_\mathrm{e}/M = (1 - \epsilon)(1 + m_\mathrm{e}/m_\mathrm{p}) - 1$.
3. Tính $M/m_\mathrm{p}$ cho mỗi lần đọc. Rồi tìm giá trị trung bình, độ lệch chuẩn và sai số chuẩn của giá trị trung bình.

*Kết quả.* Chín giá trị của $M/m_\mathrm{p}$ là 2,035; 2,043; 2,053; 2,011; 1,900; 1,976; 2,039; 1,988 và 1,991. Trung bình của chúng là 2,004, với độ lệch chuẩn 0,048 và sai số chuẩn 0,016. Hạt nhân này nặng gấp đôi proton. Tỉ số ngày nay $m_\mathrm{d}/m_\mathrm{p} = 1{,}9990$ chỉ cách giá trị trung bình 0,3 sai số chuẩn. Một hạt nhân số khối 3 sẽ làm H-alpha dịch $\qty{0.238}{nm}$ thay vì $\qty{0.179}{nm}$, nằm xa ngoài dữ liệu.

*Những điểm cần nghi ngờ.* Một lần đọc sai $\qty{0.002}{nm}$ làm $M/m_\mathrm{p}$ thay đổi 0,023 với H-alpha và 0,036 với H-delta. Độ phân tán 0,048 lớn hơn thế, nên sai số đọc mà các tác giả nêu là lạc quan. Ba lần đọc trong hiđrô thường đều cao, đúng ở nơi các vạch mờ nhất. Giá trị 1,119 của H-gamma trong mẫu thứ nhất thấp hơn các giá trị khác ba lần sai số đọc. Nó bằng đúng độ dịch tính toán của H-delta, nên có thể là lỗi in. Bỏ nó đi thì trung bình là 2,017 với sai số chuẩn 0,010, cao hơn tỉ số ngày nay 1,7 sai số chuẩn.
:::

## Các vạch Pickering của heli ion hoá

Một ion có một electron và hạt nhân điện tích $Ze$ cũng tuân theo các quy tắc ấy. Mục 6 cho thấy hằng số của nó trở thành $Z^2R_M$. Với heli chỉ còn một electron, He⁺, $Z = 2$, và các vạch là $\tilde{\nu} = 4R_\mathrm{He}(1/n_f^2 - 1/n_i^2)$. Dãy kết thúc ở $n_f = 4$ khi đó là $R_\mathrm{He}(1/4 - 4/n_i^2)$. Mỗi $n_i = 2k$ chẵn cho $R_\mathrm{He}(1/4 - 1/k^2)$, gần như một vạch Balmer. Mỗi $n_i$ lẻ cho một vạch nằm giữa hai vạch Balmer, @fig:bhr-pickering.

::: figure fig:bhr-pickering {fig=q1-08-pickering width=1}
Các vạch Balmer của hiđrô và các vạch Pickering của He⁺, từ $n_i = 6$ đến 12 xuống $n_f = 4$. Bước sóng trong không khí tính theo @eq:bhr-rm với $Z^2 = 4$. Các vạch có $n_i$ chẵn ngắn hơn một vạch Balmer 4 phần $10^4$, cỡ $\qty{0.27}{nm}$ với H-alpha. Vạch có $n_i = 5$ nằm trong vùng hồng ngoại, ở $\qty{1012.4}{nm}$.
:::

Năm 1896 Edward Pickering đã thấy các vạch lẻ trong ánh sáng của một ngôi sao nóng, và Alfred Fowler tạo ra chúng trong phòng thí nghiệm. Phần lớn các nhà quang phổ học cho rằng đó là vạch của hiđrô. Mẫu của Bohr gán chúng cho heli. Fowler liền phản bác rằng các vạch không khớp đúng với 4 lần hằng số của hiđrô [@fowler1913]. Bohr trả lời bằng khối lượng rút gọn [@bohr1913b]. Hạt nhân heli nặng gần gấp bốn lần proton, nên $4R_\mathrm{He}/R_\mathrm{H} = 4{,}00163$. Hệ số nhỏ này khớp với các vạch mà Fowler đã đo.

::: example ex:bhr-heplus (Vạch từ n = 3 xuống 2 của He⁺)
Tính bước sóng của bước nhảy từ $n = 3$ xuống $n = 2$ trong He⁺. Khối lượng hạt nhân heli là $m_\alpha = 7294{,}30\,m_\mathrm{e}$ [@mohr2025].

Theo @eq:bhr-rm, $R_\mathrm{He} = R_\infty/(1 + m_\mathrm{e}/m_\alpha) = \qty{1.0972227e7}{m^{-1}}$. Số sóng là $4R_\mathrm{He}(1/4 - 1/9) = \qty{6.095682e6}{m^{-1}}$, nên $\lambda = \qty{164.0506}{nm}$, trong chân không. Vạch nằm trong vùng tử ngoại, gần một phần tư bước sóng của H-alpha, vì $Z^2 = 4$.
:::

## Positronium

Hạt nhân nhẹ nhất có thể có là positron, phản hạt của electron (@sec:xry-pair-production). Electron và positron có thể liên kết thành một nguyên tử, positronium, với $M = m_\mathrm{e}$ và $\mu = m_\mathrm{e}/2$. Hằng số của nó là $R_\infty/2$, nên trạng thái cơ bản nằm ở $\qty{-6.803}{eV}$, còn vạch từ $n = 2$ xuống 1 nằm ở $\qty{243.005}{nm}$. Martin Deutsch tìm ra positronium năm 1951 bằng cách hãm positron trong một chất khí [@deutsch1951]. Nó sống chưa tới một micrô giây rồi hai hạt huỷ nhau thành tia gamma.

::: check chk:bhr-reduced-mass
1. Chứng tỏ rằng mômen động lượng của electron và proton quanh khối tâm của chúng là $\mu rv$.
2. Hạt nhân triti có khối lượng $5496{,}92\,m_\mathrm{e}$. Vạch H-alpha của nó ngắn hơn hay dài hơn vạch của đơteri, và chênh lệch cỡ bao nhiêu?
3. Vì sao các vạch của He⁺ với $n_i$ chẵn không trùng khít với các vạch Balmer?
:::
