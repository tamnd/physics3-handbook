---
title: Bài tập
source: content/A1-astronomy/06-distances-to-the-stars/exercises.md
source_hash: "d39a6743"
translator: agent:m1ch12
reviewed_by: ""
---

Ghi mỗi đáp số với số chữ số có nghĩa của dữ liệu. Lấy khoảng cách của một ngôi sao là $d = 1/\varpi$, với $d$ tính bằng parsec và $\varpi$ tính bằng giây cung, và $M_{V,\odot} = 4{,}81$ cho Mặt Trời. Bỏ qua sự làm mờ do bụi trừ khi bài tập yêu cầu.

## Độ sáng thật của một ngôi sao

::: exercise exr:dst-vega (Vega) {level=1 kind=computation}
Vega có $m_V = 0{,}03$ [@esa1997] và thị sai $\varpi = \qty{0.13023}{″} \pm \qty{0.00036}{″}$ [@vanleeuwen2007]. (a) Tìm khoảng cách của nó theo parsec và theo năm ánh sáng. (b) Tìm môđun khoảng cách và cấp sao tuyệt đối của nó. (c) Vega phát ra ánh sáng trong dải $V$ gấp bao nhiêu lần Mặt Trời?
:::

::: exercise exr:dst-sun-limit (Ta có thể thấy Mặt Trời từ xa đến đâu?) {level=1 kind=computation}
Lấy giới hạn của mắt trên bầu trời tối là $m_V = 6$. (a) Từ khoảng cách nào thì Mặt Trời ở đúng giới hạn của mắt? (b) Mặt Trời có cấp sao bao nhiêu khi nhìn từ Proxima Centauri, cách $\qty{1.30}{pc}$? (c) Nó có cấp sao bao nhiêu khi nhìn từ Deneb, cách khoảng $\qty{433}{pc}$? Một con mắt ở đó có thấy nó không? @fig:dst-exr-sun-limit vẽ bài toán.
:::

::: figure fig:dst-exr-sun-limit {fig=a1-06-exr-sun-limit width=0.8}
Cấp sao biểu kiến của Mặt Trời trong dải $V$ theo khoảng cách trên thang lôgarit, từ 0,1 pc đến 1000 pc, các cấp sao mờ hơn ở phía trên (@exr:dst-sun-limit). Đường đứt nét là giới hạn của mắt, $m_V = 6$. Các đường chấm đánh dấu khoảng cách của Proxima Centauri [@reyle2021] và của Deneb [@vanleeuwen2007].
:::

::: exercise exr:dst-alpha-cen (Hai ngôi sao của Alpha Centauri) {level=2 kind=computation}
Trong @ex:tel-double-star, Alpha Centauri A có $m_V = -0{,}01$ và B có $m_V = 1{,}33$ [@hoffleit1991], và cả cặp có $m_V = -0{,}29$. Hai sao có chung thị sai $\varpi = \qty{0.7430}{″}$ [@reyle2021]. (a) Tìm khoảng cách và môđun khoảng cách của cặp sao. (b) Tìm cấp sao tuyệt đối của A và B. (c) Mỗi sao phát ra ánh sáng trong dải $V$ gấp bao nhiêu lần Mặt Trời? Tỉ số của A với B là bao nhiêu? (d) Tìm cấp sao tuyệt đối của cặp sao theo hai cách: từ cấp sao biểu kiến của nó, và từ cấp sao tuyệt đối của A và B với @eq:tel-sum.
:::

::: exercise exr:dst-antares (Khoảng cách của Antares) {level=2 kind=data}
Trong danh mục Hipparcos, Antares có $m_V = 1{,}06$ [@esa1997] và thị sai $\varpi = \qty{0.00589}{″} \pm \qty{0.00100}{″}$ [@vanleeuwen2007]. (a) Tìm khoảng cách từ $\varpi$, và các khoảng cách từ $\varpi$ cộng và trừ sai số của nó. (b) Khoảng khoảng cách có đối xứng quanh giá trị giữa không? Dùng @fig:dst-exr-antares để giải thích vì sao. (c) Tìm cấp sao tuyệt đối ứng với mỗi khoảng cách trong ba khoảng cách. (d) So sánh độ trải của (c) với quy tắc $2{,}17\, \sigma_\varpi / \varpi$ ở @sec:dst-luminosity. Vì sao quy tắc này kém hơn ở đây so với sao Thiên Lang?
:::

::: figure fig:dst-exr-antares {fig=a1-06-exr-antares width=0.8}
Khoảng cách $d = 1/\varpi$ theo thị sai, cho Antares (@exr:dst-antares). Dải tô màu là thị sai $\qty{0.00589}{″}$ cộng và trừ sai số $\qty{0.00100}{″}$ của nó [@vanleeuwen2007], và các đường đứt nét đưa hai đầu và điểm giữa của nó sang trục khoảng cách.
:::

::: exercise exr:dst-dust (Bụi và môđun khoảng cách) {level=3 kind=derivation}
Quang phổ của một ngôi sao cho biết cấp sao tuyệt đối của nó, và ngôi sao có $m_V - M_V = 10{,}0$. (a) Nó ở cách bao xa, nếu không có bụi làm mờ ánh sáng của nó? (b) Bụi giữa chúng ta và ngôi sao làm nó mờ đi $A_V = 1{,}0$ cấp sao. Tìm khoảng cách của nó lúc này. Đáp số của (a) sai bao nhiêu lần? (c) Giả sử thay vào đó bụi làm mờ ánh sáng $a = 1{,}0$ cấp sao cho mỗi kiloparsec đường đi, sao cho $A_V = a\,d$. Chứng tỏ rằng khoảng cách thỏa mãn $5 \log_{10}(d/\qty{10}{pc}) + a\,d = 10{,}0$, và giải nó bằng cách thử đến ba chữ số. @fig:dst-exr-dust vẽ cả hai vế.
:::

::: figure fig:dst-exr-dust {fig=a1-06-exr-dust width=0.8}
Hiệu $m_V - M_V$ theo khoảng cách trên thang lôgarit, từ 100 pc đến 2000 pc (@exr:dst-dust). Nét liền: không gian không có bụi, @eq:dst-distance-modulus. Nét đứt: bụi làm mờ ánh sáng 1 cấp sao cho mỗi kiloparsec. Đường ngang đánh dấu $m_V - M_V = 10$.
:::
