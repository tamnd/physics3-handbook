---
title: Các vạch của hiđrô
source: content/Q1-modern-physics/08-bohr-model/01-bhr-hydrogen-lines.md
source_hash: "2b40561b"
translator: agent
reviewed_by: ""
---

Công thức Balmer ở Chương 1 khớp bốn vạch nhìn thấy của hiđrô chỉ với một hằng số (@eq:cri-balmer). Đó là một sự khớp may mắn của bốn con số, hay công thức còn đúng cho những vạch mà Balmer chưa từng thấy? Các vạch trong vùng tử ngoại và hồng ngoại trả lời câu hỏi này. Để so sánh chúng, trước hết ta cần một số đo của vạch tốt hơn bước sóng trong không khí.

## Số sóng trong chân không

Trong không khí, ánh sáng đi chậm hơn một chút. Chiết suất của không khí đối với ánh sáng nhìn thấy là $n_\mathrm{air} = 1{,}00028$, nên bước sóng trong không khí ngắn hơn trong chân không đúng thừa số ấy. Vạch đỏ của hiđrô, H-alpha, có bước sóng $\qty{656.279}{nm}$ trong không khí và $\qty{656.460}{nm}$ trong chân không. Hai giá trị khác nhau ở chữ số thứ tư. Các nhà quang phổ đo các vạch nhìn thấy và hồng ngoại trong không khí, còn các vạch dưới $\qty{200}{nm}$ thì cho trong chân không, vì ở đó không khí hấp thụ. Mục 5 cho chiết suất của không khí theo bước sóng.

Tần số của vạch không đổi trong không khí, nên quy tắc cho các vạch nên viết theo tần số $\nu$. Đơn giản hơn nữa là viết theo *số sóng*
$$
\tilde{\nu} = \frac{1}{\lambda_\mathrm{vac}} = \frac{\nu}{c},
$$ {#eq:bhr-wave-number}
tức số bước sóng trong chân không trên một đơn vị độ dài. Đơn vị của nó là $\mathrm{m^{-1}}$; các nhà quang phổ hay dùng $\mathrm{cm^{-1}}$. H-alpha có $\tilde{\nu} = 1/\qty{656.460}{nm} = \qty{15233.2}{cm^{-1}}$.

::: experiment xp:bhr-lines (Các vạch của hiđrô trong cơ sở dữ liệu NIST)
Cơ sở dữ liệu Phổ nguyên tử của NIST liệt kê các vạch đo được của nguyên tử hiđrô từ nhiều nguồn [@kramida2026]. Tệp `data/Q1/nist-h-lines/extract/h-lines.csv` giữ 83 vạch nguyên có bước sóng đo được. Trong đó, 11 vạch nằm trong vùng tử ngoại xa, từ $\qty{91.8}{nm}$ đến $\qty{121.6}{nm}$, với bước sóng trong chân không. Tiếp đến, 35 vạch chạy từ $\qty{656.279}{nm}$ ở vùng đỏ tới $\qty{365.7}{nm}$. Thêm 37 vạch nữa chạy từ $\qty{1875.13}{nm}$ trong vùng hồng ngoại tới $\qty{825.0}{nm}$. Bước sóng của các vạch này là bước sóng trong không khí. Độ bất định từ $\qty{0.0002}{nm}$ đến $\qty{0.1}{nm}$. Mỗi nhóm trong ba nhóm đều dồn về một bờ ở phía sóng ngắn.
:::

## Công thức Rydberg

Năm 1890, Johannes Rydberg xếp các vạch của nhiều nguyên tố thành dãy [@rydberg1890]. Ông viết mỗi dãy theo số sóng, dưới dạng một hằng số trừ đi một số hạng giảm theo một số nguyên. Với hiđrô, công thức Balmer trở thành $\tilde{\nu} = (4/B)(1/2^2 - 1/n^2)$. Con số 2 trong đó gợi ý rằng những số nguyên khác có thể thế chỗ nó. **Quang phổ vạch của hiđrô** trong @xp:bhr-lines, với các vạch tử ngoại và hồng ngoại, cho thấy đúng là như vậy.

::: law law:bhr-rydberg (Công thức Rydberg cho hiđrô) {evidence=xp:bhr-lines lean="none: an empirical law tested by measurement; Section 2 derives it from Bohr's model"}
Mỗi vạch của nguyên tử hiđrô có số sóng trong chân không
$$
\tilde{\nu} = R_\mathrm{H}\left(\frac{1}{m^2} - \frac{1}{n^2}\right), \qquad m = 1, 2, 3, \ldots, \quad n = m + 1, m + 2, \ldots,
$$ {#eq:bhr-rydberg}
với cùng một hằng số $R_\mathrm{H}$ cho mọi vạch. Công thức đúng tới khoảng một phần $10^5$. Các vạch có cùng $m$ hợp thành một dãy.
:::

Định luật này là **công thức Rydberg**. Lấy $R_\mathrm{H}$ từ H-alpha, vạch có $m = 2$ và $n = 3$. Khi đó $R_\mathrm{H} = 36/(5 \times \qty{656.4603}{nm}) = \qty{1.096791e7}{m^{-1}}$. Chỉ một con số này cho mọi vạch khác. H-beta, H-gamma, H-delta và H-epsilon tính ra lệch không quá 9 phần triệu so với các vạch đo trong không khí. Vạch hồng ngoại có $m = 3$ và $n = 5$ tính ra $\qty{1281.798}{nm}$ trong không khí, còn NIST cho $\qty{1281.8072(8)}{nm}$. Vậy công thức đúng xa hơn nhiều so với bốn vạch mà Balmer đã khớp, tới năm chữ số hoặc hơn.

::: example ex:bhr-lyman-alpha (Bước sóng của Lyman-alpha)
Dự đoán vạch mạnh nhất của hiđrô, có $m = 1$ và $n = 2$, từ $R_\mathrm{H} = \qty{1.096791e7}{m^{-1}}$.

Theo @eq:bhr-rydberg, $\tilde{\nu} = R_\mathrm{H}(1 - 1/4) = \frac{3}{4}R_\mathrm{H} = \qty{8.2259e6}{m^{-1}}$. Vậy $\lambda = 4/(3R_\mathrm{H}) = \qty{121.567}{nm}$, trong vùng tử ngoại xa. NIST cho $\qty{121.56701(21)}{nm}$ trong chân không. Một hằng số lấy từ vạch đỏ dự đoán được một vạch ngắn hơn năm lần, sai lệch không quá 3 phần triệu.
:::

## Các dãy

Mỗi giá trị của $m$ cho một họ vạch, và mỗi họ mang tên người tìm ra nó. Các vạch có $m = 1$ là dãy Lyman, trong vùng tử ngoại xa. Dãy Balmer có $m = 2$, còn dãy Paschen, với $m = 3$, nằm trong vùng hồng ngoại. Các dãy Brackett ($m = 4$) và Pfund ($m = 5$) nằm xa hơn trong vùng hồng ngoại, @fig:bhr-series. Mỗi dãy bắt đầu bằng bước sóng dài nhất của nó, vạch có $n = m + 1$. Khi $n$ tăng, $1/n^2$ giảm về 0, và các vạch dồn về *giới hạn của dãy* $\tilde{\nu} = R_\mathrm{H}/m^2$.

| Dãy | $m$ | Năm tìm ra | Vùng | Vạch đầu (chân không) | Giới hạn (chân không) |
| --- | --- | --- | --- | --- | --- |
| Lyman | 1 | 1906 | tử ngoại xa | $\qty{121.57}{nm}$ | $\qty{91.175}{nm}$ |
| Balmer | 2 | 1885 | nhìn thấy | $\qty{656.46}{nm}$ | $\qty{364.70}{nm}$ |
| Paschen | 3 | 1908 | hồng ngoại | $\qty{1875.6}{nm}$ | $\qty{820.58}{nm}$ |
| Brackett | 4 | 1922 | hồng ngoại | $\qty{4052.2}{nm}$ | $\qty{1458.8}{nm}$ |
| Pfund | 5 | 1924 | hồng ngoại | $\qty{7459.8}{nm}$ | $\qty{2279.4}{nm}$ |

Các bước sóng trong bảng lấy từ @eq:bhr-rydberg với $R_\mathrm{H}$ từ H-alpha. Ba dãy Lyman, Balmer và Paschen không chồng lên nhau. Từ $m = 3$ trở đi, mỗi dãy lấn sang dãy kế tiếp: các vạch Brackett bắt đầu ở $\qty{4052}{nm}$ và kết thúc ở $\qty{1459}{nm}$, bên trong khoảng của dãy Paschen (@exr:bhr-overlap).

::: figure fig:bhr-series {fig=q1-08-series width=1}
Năm dãy của hiđrô với $m = 1$ đến 5 trên cùng một trục lôgarit của bước sóng trong chân không, tính từ @eq:bhr-rydberg với $n$ tới 30. Mỗi dãy dồn về giới hạn của nó (nét đứt). Chỉ dãy Balmer nằm trong vùng nhìn thấy (tô bóng); từ $m = 3$ trở đi các dãy chồng lên nhau.
:::

::: example ex:bhr-balmer-limit (Giới hạn của dãy Balmer)
Tìm giới hạn của dãy Balmer trong chân không và trong không khí.

Với $m = 2$ và $n \to \infty$, @eq:bhr-rydberg cho $\tilde{\nu} = R_\mathrm{H}/4$, nên $\lambda = 4/R_\mathrm{H} = \qty{364.700}{nm}$ trong chân không. Ở bước sóng này $n_\mathrm{air} = 1{,}000285$, nên giới hạn trong không khí là $\qty{364.700}{nm}/1{,}000285 = \qty{364.596}{nm}$. Chương 1 đã tìm được hằng số Balmer $B = \qty{364.599}{nm}$ trong không khí từ H-alpha (@fig:cri-balmer). Giới hạn chính là $B$, vì $B = 4/R_\mathrm{H}$. Hai giá trị lệch nhau $\qty{0.003}{nm}$, vì chiết suất của không khí ở $\qty{365}{nm}$ lớn hơn một chút so với ở $\qty{656}{nm}$.
:::

## Nguyên lí tổ hợp Ritz

Năm 1908, Walther Ritz nhận ra một quy tắc đúng cho các vạch của nhiều nguyên tử [@ritz1908]. Hãy viết mỗi vạch thành hiệu của hai *số hạng*. Với hiđrô, các số hạng là $T_n = R_\mathrm{H}/n^2$, và mỗi vạch là $\tilde{\nu} = T_m - T_n$. Nếu hai vạch có chung một số hạng, hiệu của chúng lại là hiệu của hai số hạng. Vì thế hiệu của hai vạch thường cũng là một vạch. Đó là **nguyên lí tổ hợp Ritz**:
$$
\tilde{\nu}_{mn} = T_m - T_n = (T_k - T_n) - (T_k - T_m) = \tilde{\nu}_{kn} - \tilde{\nu}_{km},
$$ {#eq:bhr-ritz}
với $k < m < n$. Ở đây $\tilde{\nu}_{mn}$ là vạch giữa hai số hạng $m$ và $n$, @fig:bhr-ritz. Cùng năm ấy, Friedrich Paschen tìm thấy hai vạch hồng ngoại của hiđrô, gần $\qty{1875}{nm}$ và $\qty{1282}{nm}$ [@paschen1908]. Đó là hai vạch đầu tiên có $m = 3$.

::: example ex:bhr-ritz-paschen (Paschen-alpha từ hai vạch Balmer)
Dự đoán vạch Paschen đầu tiên từ các vạch đo được H-alpha, $\qty{656.279(3)}{nm}$ trong không khí, và H-beta, $\qty{486.135(5)}{nm}$ trong không khí.

Trước hết đổi sang chân không: H-alpha ở $\qty{656.460}{nm}$ và H-beta ở $\qty{486.271}{nm}$, nên $\tilde{\nu}_\alpha = \qty{15233.21}{cm^{-1}}$ và $\tilde{\nu}_\beta = \qty{20564.67}{cm^{-1}}$. H-alpha là $T_2 - T_3$ và H-beta là $T_2 - T_4$, nên hiệu của chúng là $T_3 - T_4 = \qty{5331.46}{cm^{-1}}$. Từ đó $\lambda = \qty{1875.66}{nm}$ trong chân không, hay $\qty{1875.15}{nm}$ trong không khí với $n_\mathrm{air} = 1{,}000273$. Độ bất định của hai vạch cộng theo bình phương, được $\qty{0.22}{cm^{-1}}$, tức $\qty{0.08}{nm}$. NIST cho $\qty{1875.13(10)}{nm}$ trong không khí, lệch $\qty{0.02}{nm}$.
:::

::: figure fig:bhr-ritz {fig=q1-08-ritz width=1}
Nguyên lí tổ hợp Ritz với ba vạch của hiđrô. Số sóng của H-beta bằng tổng số sóng của H-alpha và của Paschen-alpha, vì mỗi vạch là hiệu của hai số hạng (@eq:bhr-ritz).
:::

Nguyên lí này làm một quang phổ đơn giản đi nhiều. Hiđrô có ít số hạng, mỗi số nguyên $n$ một số hạng, và các vạch là hiệu của chúng. Bảng số hạng ngắn hơn bảng vạch rất nhiều. Nhưng năm 1908 chưa ai biết số hạng là gì. Mục 2 cho thấy một số hạng là một năng lượng của nguyên tử chia cho $hc$.

::: check chk:bhr-hydrogen-lines
1. Một vạch có bước sóng $\qty{500.000}{nm}$ trong không khí, nơi $n_\mathrm{air} = 1{,}000279$. Bước sóng của nó trong chân không là bao nhiêu, và số sóng tính bằng $\mathrm{cm^{-1}}$ là bao nhiêu?
2. Bước sóng dài nhất của dãy Lyman là bao nhiêu, và vì sao không có vạch Lyman nào ở $\qty{150}{nm}$?
3. Hai vạch H-alpha và H-beta có chung số hạng $T_2$. Vạch nào có số sóng $T_3 - T_4$, và nó thuộc dãy nào?
:::
