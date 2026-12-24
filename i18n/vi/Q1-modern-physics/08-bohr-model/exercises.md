---
title: Bài tập
source: content/Q1-modern-physics/08-bohr-model/exercises.md
source_hash: "221474da"
translator: agent
reviewed_by: ""
---

Bài tập mức 1 dùng một ý của một mục, còn bài tập mức 2 kết hợp hai hay ba ý. Bài tập mức 3 cần bạn tự lập kế hoạch giải. Lời giải nằm ở cuối chương.

## Các vạch của hiđrô

::: exercise exr:bhr-hgamma (H-gamma trong chân không) {level=1 kind=computation}
Vạch H-gamma có bước sóng $\qty{434.0472}{nm}$ trong không khí, nơi $n_\mathrm{air} = 1{,}000281$. Tìm bước sóng của nó trong chân không, số sóng tính bằng $\mathrm{cm^{-1}}$, tần số và năng lượng photon tính bằng electronvôn.
:::

::: exercise exr:bhr-balmer-constant (Hằng số Balmer) {level=1 kind=computation}
(a) Chứng tỏ rằng công thức Balmer @eq:cri-balmer chính là @eq:bhr-rydberg với $m = 2$ và $R_\mathrm{H} = 4/B$, nếu $\lambda$ là bước sóng trong chân không. (b) Balmer lấy $B = \qty{364.56}{nm}$ trong không khí. Đổi nó sang chân không với $n_\mathrm{air} = 1{,}000285$ và tìm $R_\mathrm{H}$. (c) So giá trị của bạn với $R_\mathrm{H} = \qty{1.096791e7}{m^{-1}}$ tính từ H-alpha. Chênh lệch có thể đến từ đâu?
:::

::: exercise exr:bhr-lyman-beta (Lyman-beta) {level=1 kind=computation}
Dùng $R_\mathrm{H} = \qty{1.096791e7}{m^{-1}}$ từ H-alpha để dự đoán bước sóng của Lyman-beta, bước nhảy từ $n = 3$ xuống $m = 1$. So nó với giá trị đo được $\qty{102.5728(3)}{nm}$ trong chân không [@kramida2026]. Hai giá trị cách nhau bao nhiêu độ bất định chuẩn?
:::

::: exercise exr:bhr-ritz-halpha (H-alpha từ hai vạch Lyman) {level=1 kind=data}
Lyman-alpha ở $\qty{121.56701(21)}{nm}$ và Lyman-beta ở $\qty{102.5728(3)}{nm}$, cả hai trong chân không [@kramida2026]. (a) Vạch nào có số sóng bằng hiệu số sóng của hai vạch này? (b) Tìm số sóng của nó cùng độ bất định chuẩn, và bước sóng của nó trong chân không. (c) So nó với H-alpha, $\qty{656.460}{nm}$ trong chân không.
:::

::: exercise exr:bhr-overlap (Khi nào hai dãy chồng lên nhau?) {level=2 kind=derivation}
Dãy $m$ của @eq:bhr-rydberg trải từ vạch đầu tiên, với $n = m + 1$, tới giới hạn của nó. (a) Chứng tỏ rằng các dãy $m$ và $m + 1$ chồng lên nhau nếu vạch đầu tiên của dãy $m$ nằm vượt quá giới hạn của dãy $m + 1$. (b) Chứng tỏ rằng điều này xảy ra khi $m > 1 + \sqrt{2}$. (c) Trong năm dãy của bảng, những dãy nào chồng lên nhau?
:::

## Mẫu nguyên tử Bohr

::: exercise exr:bhr-n3-orbit (Quỹ đạo n = 3) {level=1 kind=computation}
Tìm bán kính, tốc độ, năng lượng và chu kì của electron trên quỹ đạo $n = 3$ của mẫu Bohr. Kiểm tra rằng mômen động lượng của nó bằng $3\hbar$.
:::

::: exercise exr:bhr-ionize-from-2 (Ion hoá từ n = 2) {level=1 kind=computation}
(a) Cần bao nhiêu năng lượng để ion hoá một nguyên tử hiđrô ở trạng thái $n = 2$? (b) Bước sóng dài nhất của ánh sáng làm được việc đó là bao nhiêu? (c) So đáp số với giới hạn của dãy Balmer trong chân không, $\qty{364.700}{nm}$. Phần nào của mẫu có thể giải thích chênh lệch này?
:::

::: exercise exr:bhr-virial (Động năng và thế năng) {level=2 kind=derivation}
(a) Chứng tỏ rằng trên mọi quỹ đạo của mẫu Bohr, động năng là $K_n = -E_n$ và thế năng là $U_n = 2E_n$. (b) Một nguyên tử rơi từ $n = 2$ xuống $n = 1$. Electron chạy nhanh lên hay chậm đi? Động năng của nó thay đổi bao nhiêu, và năng lượng của photon lấy từ đâu? (c) Chứng tỏ rằng cùng tỉ số $U = -2K$ đúng cho mọi quỹ đạo tròn trong một lực giảm theo $1/r^2$.
:::

::: exercise exr:bhr-big-atom (Nguyên tử rộng một micrômét) {level=2 kind=computation}
(a) Tìm $n$ nhỏ nhất để bán kính quỹ đạo Bohr lớn hơn $\qty{1}{\micro m}$. (b) Với $n$ này, tìm tần số và bước sóng của ánh sáng phát ra khi nhảy từ $n$ xuống $n - 1$, với hạt nhân đứng yên. (c) Tìm tần số quỹ đạo $f_n$, và so nó với tần số của ánh sáng.
:::

## Hằng số Rydberg

::: exercise exr:bhr-circular (Một vòng luẩn quẩn trong các hằng số) {level=2 kind=derivation}
CODATA tìm khối lượng electron từ $m_\mathrm{e} = 2hR_\infty/(\alpha^2c)$, và $\varepsilon_0$ bằng $e^2/(2\alpha hc)$. (a) Thế cả hai vào @eq:bhr-rinf và chứng tỏ rằng bạn nhận lại $R_\infty$ với mọi giá trị của $\alpha$. (b) Điều này cho bạn biết gì về việc tính $R_\infty$ từ các giá trị CODATA của $m_\mathrm{e}$ và $\varepsilon_0$?
:::

::: exercise exr:bhr-bohr-1913 (Các con số của Bohr năm 1913) {level=2 kind=computation}
Trong hệ đơn vị Gauss của năm 1913, @eq:bhr-rinf có dạng $R_\infty c = 2\pi^2me^4/h^3$, với $e$ tính bằng esu và $m$ tính bằng gam. Bohr lấy $e = 4{,}7 \times 10^{-10}$ esu, $e/m = 5{,}31 \times 10^{17}$ esu trên gam và $h = 6{,}5 \times 10^{-27}$ erg giây [@bohr1913]. (a) Tìm $R_\infty c$ từ các con số của ông. (b) Các giá trị hiện đại là $e = 4{,}8032 \times 10^{-10}$ esu, $e/m = 5{,}2728 \times 10^{17}$ esu trên gam và $h = 6{,}6261 \times 10^{-27}$ erg giây. Tìm xem mỗi con số trong ba con số của Bohr làm lôgarit của $R_\infty c$ thay đổi bao nhiêu. Con số nào gây ra phần lớn sai số của ông?
:::

::: exercise exr:bhr-1s2s (Vạch 1S-2S) {level=1 kind=computation}
Dùng tần số ở @eq:bhr-1s2s. (a) Một photon có tần số này sẽ có bước sóng bao nhiêu? Mỗi photon trong hai photon mà phép đo dùng có bước sóng bao nhiêu? (b) Tìm giá trị $R_\mathrm{H}$ làm cho $\frac{3}{4}R_\mathrm{H}c$ bằng tần số đo được. So nó với $R_\mathrm{H} = R_\infty/(1 + m_\mathrm{e}/m_\mathrm{p}) = \qty{1.0967758e7}{m^{-1}}$.
:::

::: exercise exr:bhr-proton-shift (Kích thước của proton quan trọng đến mức nào?) {level=3 kind=estimation}
Coi proton là một quả cầu tích điện đều bán kính $R$, sao cho bán kính căn quân phương của nó là $r_\mathrm{p} = \sqrt{3/5}\,R$. Ở trạng thái cơ bản, mật độ xác suất của electron gần hạt nhân là $1/(\pi a_0^3)$. (a) Ước lượng kích thước của proton nâng năng lượng của trạng thái cơ bản lên bao nhiêu, tính bằng electronvôn và theo tần số, với $r_\mathrm{p} = \qty{0.8414}{fm}$. (b) Năm 2018, bán kính giảm từ $\qty{0.8768}{fm}$ xuống $\qty{0.8414}{fm}$. Mức 2S dịch đi bằng một phần tám mức 1S. Ước lượng thay đổi tương đối của $R_\infty$ giữ cho tần số 1S-2S bằng giá trị đo được, và so nó với độ dịch ở @ex:bhr-rinf-shift.
:::

## Khối lượng rút gọn và hiđrô nặng

::: exercise exr:bhr-muonium (Muonium) {level=1 kind=computation}
Muonium là một electron liên kết với một muon dương, có khối lượng $206{,}7683\,m_\mathrm{e}$ [@mohr2025]. (a) Tìm khối lượng rút gọn của nó theo đơn vị $m_\mathrm{e}$ và năng lượng ion hoá của nó. (b) Tìm bước sóng trong chân không của vạch từ $n = 2$ xuống 1, và so với cùng vạch đó của hiđrô tính từ $R_\mathrm{H}$.
:::

::: exercise exr:bhr-positronium-size (Kích thước của positronium) {level=1 kind=computation}
Trong positronium, electron và positron có cùng khối lượng. (a) Dùng @eq:bhr-ions với $Z = 1$ để tìm khoảng cách giữa hai hạt ở trạng thái cơ bản. (b) Tốc độ tương đối trên quỹ đạo $n$ là $\alpha c/n$ với mọi khối lượng rút gọn. Tìm tốc độ của mỗi hạt quanh khối tâm ở trạng thái cơ bản.
:::

::: exercise exr:bhr-shift-first-order (Độ dịch đồng vị ở bậc nhất) {level=2 kind=derivation}
(a) Từ @eq:bhr-rm, chứng tỏ rằng $R_\mathrm{D}/R_\mathrm{H} - 1 \approx m_\mathrm{e}/m_\mathrm{p} - m_\mathrm{e}/m_\mathrm{d}$ khi cả hai tỉ lệ đều nhỏ. (b) Tính cả hai vế với các khối lượng của mục này. Sai số của phép gần đúng lớn bao nhiêu, và nó so với $m_\mathrm{e}/m_\mathrm{d}$ thế nào?
:::

::: exercise exr:bhr-dd-1s2s (Vạch 1S-2S của đơteri) {level=1 kind=computation}
Trong mẫu Bohr, mỗi vạch của đơteri có tần số bằng $R_\mathrm{D}/R_\mathrm{H}$ lần tần số của cùng vạch đó của hiđrô. (a) Dùng @eq:bhr-1s2s để tìm tần số 1S-2S của đơteri cao hơn bao nhiêu. (b) Phép đo kích thích vạch bằng hai photon có tần số bằng nhau. Phải chỉnh laser đi bao nhiêu để chuyển từ hiđrô sang đơteri?
:::

## Cột mốc: các vạch Balmer so với NIST

::: exercise exr:bhr-hepsilon (H-epsilon) {level=1 kind=data}
Vạch Balmer thứ năm, H-epsilon, đến từ bước nhảy từ $n = 7$ xuống 2. NIST cho $\qty{397.0075(6)}{nm}$ trong không khí [@kramida2026]. (a) Tìm bước sóng trong chân không của nó từ $R_\mathrm{H}$, và bước sóng trong không khí bằng @eq:bhr-edlen. (b) Tìm độ lệch theo phần triệu và theo số lần độ bất định chuẩn. Nó có hợp với khuôn mẫu ở @tbl:bhr-milestone không?
:::

::: exercise exr:bhr-air-dispersion (Một chiết suất cho mọi vạch?) {level=2 kind=computation}
Chiết suất của không khí thay đổi theo bước sóng. (a) Tìm $n_\mathrm{air} - 1$ từ @eq:bhr-edlen cho H-alpha và cho H-delta trong chân không. (b) Chuyển H-delta sang không khí bằng chiết suất của H-alpha thay cho chiết suất của chính nó. Sai số lớn bao nhiêu, tính bằng nanômét, bằng phần triệu và theo đơn vị độ bất định NIST $\qty{0.0006}{nm}$?
:::

::: exercise exr:bhr-chi-square (Phép khớp tốt đến đâu?) {level=2 kind=data}
@fig:bhr-milestone cho độ lệch của bốn vạch và độ bất định của chúng. (a) Tính $\chi^2$, tổng bình phương các độ lệch theo đơn vị độ bất định của chúng, cho các vạch của Bohr và cho tâm của cấu trúc tinh tế. (b) Với bốn vạch độc lập có độ bất định đúng, trung bình $\chi^2$ gần bằng 4. Xác suất để nó vượt một giá trị $x$ là $e^{-x/2}(1 + x/2)$. Hai giá trị này cho bạn biết gì?
:::

## Các ion giống hiđrô và giới hạn của mẫu

::: exercise exr:bhr-moseley-iron (Vạch K-alpha của sắt) {level=1 kind=data}
(a) Dùng định luật Moseley ở Mục 6 để tìm năng lượng và bước sóng của vạch K-alpha của sắt, $Z = 26$. (b) NIST cho $\qty{6404.006}{eV}$ với K-alpha 1 và $\qty{6391.026}{eV}$ với K-alpha 2 [@deslattes2003]. Với mỗi vạch, định luật cho giá trị thấp hơn bao nhiêu phần trăm?
:::

::: exercise exr:bhr-muonic-lead (Một muon quanh chì) {level=2 kind=estimation}
Một muon âm rơi vào trạng thái cơ bản của một nguyên tử chì, $Z = 82$. Bỏ qua chuyển động của hạt nhân. (a) Tìm bán kính quỹ đạo và năng lượng từ @eq:bhr-ions, với khối lượng muon $206{,}7683\,m_\mathrm{e}$. (b) So bán kính này với bán kính hạt nhân chì 208 theo @eq:rth-radius-law, với $r_0 = \qty{1.2248}{fm}$. (c) Tìm tốc độ $Z\alpha c$ của muon. Những giả thiết nào của mẫu không còn đúng, và độ lớn của năng lượng thật lớn hơn hay nhỏ hơn?
:::

::: exercise exr:bhr-lithium-ring (Vòng hai electron trong Li⁺) {level=2 kind=data}
Làm lại @ex:bhr-helium-ring cho ion Li⁺, gồm hai electron quanh một hạt nhân đứng yên có $Z = 3$. (a) Tìm điện tích mà mỗi electron cảm nhận và năng lượng của vòng. (b) Tìm năng lượng cần để bứt một electron. (c) NIST cho $\qty{75.6401}{eV}$ là năng lượng ion hoá của Li⁺ và $\qty{122.4544}{eV}$ là năng lượng ion hoá của Li²⁺ [@kramida2026]. So sánh như trong ví dụ. Với Li⁺, vòng có tốt hơn so với heli không?
:::

## Các vạch trong Mặt Trời và trong ngọn lửa

::: exercise exr:bhr-na-uv-pair (Cặp vạch tử ngoại của natri) {level=1 kind=data}
NIST đặt các mức 4p của natri cao hơn mức cơ bản $\qty{30266.99}{cm^{-1}}$ và $\qty{30272.58}{cm^{-1}}$, còn hai mức 3p ở $\qty{16956.17}{cm^{-1}}$ và $\qty{16973.37}{cm^{-1}}$ [@kramida2026]. (a) Tìm bước sóng trong chân không của hai vạch từ 4p xuống 3s. NIST liệt kê chúng trong không khí tại $\qty{330.2369}{nm}$ và $\qty{330.2979}{nm}$. Các hiệu số cho chiết suất của không khí bằng bao nhiêu? (b) Tìm $N_\mathrm{4p}/N_\mathrm{3p}$ trong ngọn lửa ở $\qty{1700}{K}$, lấy năng lượng trung bình của mỗi cặp mức có trọng số là số trạng thái. Vì sao ngọn lửa rắc muối cho thấy các vạch D mà hầu như không có ánh sáng ở $\qty{330}{nm}$?
:::

::: exercise exr:bhr-lithium-defects (Độ hụt lượng tử của liti) {level=2 kind=data}
Liti có ba electron, hai trong số đó tạo thành lõi quanh hạt nhân. Năng lượng ion hoá của liti là $\qty{5.391715}{eV}$, và vạch đỏ tại $\qty{670.8}{nm}$ kết thúc ở mức cơ bản 2s. Vạch này bắt đầu từ mức 2p, có hai phần nằm trên 2s các khoảng $\qty{14903.66}{cm^{-1}}$ và $\qty{14904.00}{cm^{-1}}$, lần lượt với 2 và 4 trạng thái [@kramida2026]. (a) Tìm $R_\mathrm{Li}$ cho liti 7, với khối lượng nguyên tử $\qty{7.016003}{u}$ [@wang2021]. (b) Tìm $n^*$ và $\delta$ cho 2s và cho 2p. (c) So với natri trong @tbl:bhr-sodium-defects. Vì sao độ hụt của liti nhỏ hơn?
:::

::: exercise exr:bhr-hotter-flame (Ngọn lửa nóng hơn) {level=1 kind=computation}
Mức 2p của liti nằm trên mức cơ bản 2s một khoảng $\qty{1.848}{eV}$ và có 6 trạng thái, so với 2 trạng thái của 2s. (a) Tìm tỉ lệ $N_\mathrm{2p}/N_\mathrm{2s}$ trong ngọn nến ở $\qty{1700}{K}$ và trong ngọn lửa axetilen ở $\qty{2500}{K}$. (b) Với cùng số nguyên tử liti, vạch đỏ trong ngọn lửa axetilen sáng gấp bao nhiêu lần?
:::

::: exercise exr:bhr-balmer-stars (Khi nào các vạch Balmer đậm nhất) {level=2 kind=computation}
Trong @ex:bhr-who-absorbs, ở $\qty{5772}{K}$ có 5 trong $10^9$ nguyên tử hiđrô ở mức $n = 2$. (a) Ở nhiệt độ nào thì $N_2/N_1 = 10^{-5}$? (b) Các vạch Balmer tối nhất ở những ngôi sao gần $\qty{10000}{K}$, chứ không phải ở các sao nóng nhất. Điều gì xảy ra với các nguyên tử hiđrô của một ngôi sao nóng hơn nhiều?
:::

::: exercise exr:bhr-lamp-width (Bề rộng vạch của đèn natri) {level=1 kind=computation}
Đèn natri áp suất thấp của đèn đường giữ hơi natri ở khoảng $\qty{530}{K}$. (a) Tìm tốc độ điển hình $v$ của các nguyên tử natri và bề rộng Doppler của D2 theo @eq:bhr-doppler-width. (b) Khoảng cách giữa D1 và D2 lớn hơn bề rộng ấy bao nhiêu lần? (c) Quang phổ kế điện thoại, với độ phân giải khoảng $\qty{1}{nm}$, có thấy được điều nào trong hai điều đó không?
:::

## Thực hành: ánh nắng và ngọn nến rắc muối

::: exercise exr:bhr-lab-rydberg (Điện thoại có phân biệt được hai hằng số Rydberg không?) {level=2 kind=data}
(a) Tìm $R_\infty - R_\mathrm{H}$ theo @eq:bhr-rm, với $R_\infty = \const[8]{R_inf}$ và $m_\mathrm{p}/m_\mathrm{e} = 1836{,}1527$. (b) Bản ghi mẫu của @lab:bhr-sun-and-flame cho $R_\mathrm{H} = \qty{1.09713(47)e7}{m^{-1}}$. Hiệu số trên bằng bao nhiêu độ lệch chuẩn của bản ghi? Bản ghi gần $R_\mathrm{H}$ hay gần $R_\infty$ hơn, và điều đó có quyết định được gì không? (c) Trong độ bất định $\qty{0.28}{nm}$ tại H$\alpha$, phần do đường khớp là $\qty{0.17}{nm}$. Giả sử bạn lấy trung bình nhiều ảnh Mặt Trời với cùng một phép chuẩn hoá. Hai hằng số cách nhau tối đa bao nhiêu độ lệch chuẩn?
:::

::: exercise exr:bhr-lab-d-pair (Vì sao các vạch D vẫn là một) {level=1 kind=computation}
Trong bản ghi mẫu, các vạch D rơi vào $X = 2142\ \mathrm{px}$, với $X_\mathrm{c} = 1600\ \mathrm{px}$ và các hệ số của đường khớp bậc ba. (a) Tìm độ dốc $\mathrm{d}\lambda/\mathrm{d}X$ tại đó. (b) D1 và D2 cách nhau bao nhiêu điểm ảnh? (c) Camera mô hình làm nhoè mỗi vạch thành bề rộng $6\ \mathrm{px}$ tại nửa chiều cao. Bề rộng ấy bằng bao nhiêu nanômét, và phải thay đổi gì để hai vạch hiện ra tách biệt?
:::
