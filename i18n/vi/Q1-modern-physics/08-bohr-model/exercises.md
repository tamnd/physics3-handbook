---
title: Bài tập
source: content/Q1-modern-physics/08-bohr-model/exercises.md
source_hash: "acd8d33f"
translator: agent
reviewed_by: ""
---

Bài tập mức 1 dùng một ý của một mục, còn bài tập mức 2 kết hợp hai hay ba ý. Bài tập mức 3 cần bạn tự lập kế hoạch giải. Lời giải nằm ở cuối chương.

## Các vạch của hiđrô

::: exercise exr:bhr-hgamma (H-gamma trong chân không) {level=1 kind=computation}
Vạch H-gamma có bước sóng $\qty{434.0472}{nm}$ trong không khí, nơi $n_\mathrm{air} = 1{,}000281$. Tìm bước sóng của nó trong chân không, số sóng tính bằng $\mathrm{cm^{-1}}$, tần số và năng lượng phôtôn tính bằng electronvôn.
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
(a) Chứng tỏ rằng trên mọi quỹ đạo của mẫu Bohr, động năng là $K_n = -E_n$ và thế năng là $U_n = 2E_n$. (b) Một nguyên tử rơi từ $n = 2$ xuống $n = 1$. Electron chạy nhanh lên hay chậm đi? Động năng của nó thay đổi bao nhiêu, và năng lượng của phôtôn lấy từ đâu? (c) Chứng tỏ rằng cùng tỉ số $U = -2K$ đúng cho mọi quỹ đạo tròn trong một lực giảm theo $1/r^2$.
:::

::: exercise exr:bhr-big-atom (Nguyên tử rộng một micromét) {level=2 kind=computation}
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
Dùng tần số ở @eq:bhr-1s2s. (a) Một phôtôn có tần số này sẽ có bước sóng bao nhiêu? Mỗi phôtôn trong hai phôtôn mà phép đo dùng có bước sóng bao nhiêu? (b) Tìm giá trị $R_\mathrm{H}$ làm cho $\frac{3}{4}R_\mathrm{H}c$ bằng tần số đo được. So nó với $R_\mathrm{H} = R_\infty/(1 + m_\mathrm{e}/m_\mathrm{p}) = \qty{1.0967758e7}{m^{-1}}$.
:::

::: exercise exr:bhr-proton-shift (Kích thước của proton quan trọng đến mức nào?) {level=3 kind=estimation}
Coi proton là một quả cầu tích điện đều bán kính $R$, sao cho bán kính căn quân phương của nó là $r_\mathrm{p} = \sqrt{3/5}\,R$. Ở trạng thái cơ bản, mật độ xác suất của electron gần hạt nhân là $1/(\pi a_0^3)$. (a) Ước lượng kích thước của proton nâng năng lượng của trạng thái cơ bản lên bao nhiêu, tính bằng electronvôn và theo tần số, với $r_\mathrm{p} = \qty{0.8414}{fm}$. (b) Năm 2018, bán kính giảm từ $\qty{0.8768}{fm}$ xuống $\qty{0.8414}{fm}$. Mức 2S dịch đi bằng một phần tám mức 1S. Ước lượng thay đổi tương đối của $R_\infty$ giữ cho tần số 1S-2S bằng giá trị đo được, và so nó với độ dịch ở @ex:bhr-rinf-shift.
:::
