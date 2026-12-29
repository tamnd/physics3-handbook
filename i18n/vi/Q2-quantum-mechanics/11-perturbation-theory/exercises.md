---
title: Bài tập
source: content/Q2-quantum-mechanics/11-perturbation-theory/exercises.md
source_hash: "69f01e2e"
translator: agent
reviewed_by: ""
---

Bài tập mức 1 dùng một ý của một mục, bài tập mức 2 nối hai hay ba ý. Bài tập mức 3 cần một cách làm do bạn tự nghĩ ra. Lời giải ở cuối chương. Mọi hình của bài tập đều là hình tính được.

## Bậc một

::: exercise exr:ptb-tilt (Một cái sàn dốc) {level=1 kind=computation}
Sàn của một cái hộp có chiều dài $L = \qty{2.0}{nm}$ dốc lên đều, từ không ở thành trái đến $\qty{0.10}{eV}$ ở thành phải. (a) Tìm độ dịch bậc một của mức $n = 1$ và của mức $n = 7$. (b) Con số nối trạng thái 1 với trạng thái 2 là $-0{,}180 \times \qty{0.10}{eV}$. Trạng thái 2 đi vào trạng thái thấp nhất với biên độ nào? Cái dốc có phải là một số hạng nhỏ không? (c) Ước tính độ dịch bậc hai của mức thấp nhất.
:::

::: exercise exr:ptb-find-bump (Cái gờ ở đâu?) {level=2 kind=data}
Một cái gờ hẹp nằm ở đâu đó trong một cái hộp có chiều dài $L = \qty{1.00}{nm}$. @fig:ptb-ex-bump cho biết nó nâng bảy mức đầu tiên lên bao nhiêu. (a) Mức 5 cho bạn biết gì về vị trí của cái gờ? Hãy liệt kê mọi vị trí có thể có. (b) Dùng các mức 1 và 2 để chọn trong số đó. (c) Cái gờ rộng $\qty{0.05}{nm}$. Nó cao bao nhiêu? (d) Vẫn còn lại hai vị trí. Độ dịch của các mức cao hơn có phân định được không?
:::

::: figure fig:ptb-ex-bump {fig=q2-11-ex-bump width=0.85}
Độ dịch của bảy mức đầu tiên do một cái gờ hẹp. Dùng cho @exr:ptb-find-bump.
:::

::: exercise exr:ptb-nucleus (Độ lớn của proton) {level=3 kind=derivation}
Proton không phải là một điểm. Giả sử điện tích của nó nằm trên một vỏ cầu mỏng có bán kính $r_\mathrm{p} = \qty{0.84}{fm}$. Bên trong vỏ, thế năng không đổi. (a) Viết số hạng nhỏ, tức là hiệu so với thế năng của một điện tích điểm. (b) Bên trong proton, hàm sóng của electron gần như không đổi. Hãy chứng tỏ rằng một trạng thái s đi lên
$$ E^{(1)} = \frac{e^2}{6\varepsilon_0}\,|\psi(0)|^2\,r_\mathrm{p}^2 = \frac{4E_\mathrm{R}}{3n^3}\left(\frac{r_\mathrm{p}}{a_0}\right)^2 . $$
(c) Tính độ dịch này cho 1s, theo electronvôn và theo megahéc. So nó với phần dư của trạng thái cơ bản trong bài thực hành. (d) Bây giờ thay electron bằng một muon. Mọi độ dài co lại 186 lần, và mọi năng lượng tăng lên theo cùng thừa số ấy. Tìm độ dịch của 2s. (e) Trước năm 2010, phần lớn mọi người lấy bán kính là $\qty{0.88}{fm}$. Độ dịch ở câu (d) thay đổi bao nhiêu? Vì sao muon đã phân định được câu hỏi này?

::: hint
Ở câu (b), hãy đưa $|\psi(0)|^2$ ra ngoài tích phân, rồi cộng các vỏ có thể tích $4\pi r^2\,\mathrm{d}r$ từ tâm đến $r_\mathrm{p}$. Để có dạng thứ hai, dùng $|\psi(0)|^2 = 1/\pi n^3a_0^3$. Ở câu (d), hãy xem độ dịch phụ thuộc vào $E_\mathrm{R}$ và vào $a_0$ như thế nào.
:::
:::

## Bậc hai

::: exercise exr:ptb-cross (Hai mức tránh nhau) {level=2 kind=data}
@fig:ptb-ex-cross vẽ hai mức của một phân tử theo từ trường, tính bằng tần số. Nếu không nối với nhau, hai mức sẽ là hai đường thẳng cắt nhau. (a) Đọc con số $W$ nối hai trạng thái. (b) Ở $\qty{0.10}{T}$, hai đường thẳng ấy cách nhau bao xa? Tính độ đẩy ở đó theo bậc hai, và so nó với độ đẩy chính xác. (c) Ở chỗ nào trên hình, bạn sẽ không dùng bậc hai? (d) Ở $\qty{0.30}{T}$, hai trạng thái là gì?
:::

::: figure fig:ptb-ex-cross {fig=q2-11-ex-cross width=0.85}
Hai mức theo từ trường. Các đường đứt nét là hai mức khi không nối với nhau. Dùng cho @exr:ptb-cross.
:::

::: exercise exr:ptb-spring-field (Một lò xo bị kéo) {level=2 kind=derivation}
Một lực không đổi $F$ kéo hạt trên lò xo của Chương 4. Số hạng nhỏ là $-Fx$. (a) Chứng tỏ rằng bậc một bằng không với mọi mức. (b) Dùng @eq:qho-neighbours để tìm bậc hai. Chứng tỏ rằng nó là $-F^2/2m\omega^2$ với mọi mức. (c) Giải bài toán một cách chính xác: hãy đưa $\frac12m\omega^2x^2 - Fx$ về dạng một bình phương cộng một hằng số. (d) Bạn biết thêm điều gì về mọi bậc cao hơn?
:::

::: exercise exr:ptb-exact-cloud (Cả tổng trong một bước) {level=3 kind=derivation}
Độ phân cực hoá của hiđrô cần một tổng trên mọi trạng thái, kể cả các trạng thái của electron tự do. Có một lối đi vòng. (a) Trong @eq:ptb-order-one, thay đổi của trạng thái là một hàm chưa biết $\chi(\mathbf{r})$. Với trạng thái cơ bản trong một điện trường, phương trình là $(\hat{H}_0 - E_1)\,\chi = -e\mathcal{E}z\,\psi_{1\mathrm{s}}$. Hãy chứng tỏ rằng
$$ \chi = -\frac{e\mathcal{E}}{2E_\mathrm{R}}\,z\left(1 + \frac{r}{2a_0}\right)\psi_{1\mathrm{s}} $$
là nghiệm của nó. (b) Tìm độ dịch bậc hai bằng giá trị trung bình $\langle1\mathrm{s}\rvert e\mathcal{E}z\lvert\chi\rangle$. Bạn cần $\langle z^2\rangle = a_0^2$ và $\langle r^3\rangle = 7{,}5\,a_0^3$. (c) Chứng tỏ rằng $\alpha_\mathrm{pol} = 4{,}5 \times 4\pi\varepsilon_0a_0^3$, và tính giá trị của nó. (d) Trạng thái 2p góp bao nhiêu phần trong đó?

::: hint
Ở câu (a), hãy viết $\chi = f\,\psi_{1\mathrm{s}}$. Khi ấy $\nabla^2(f\psi)$ có ba số hạng, và số hạng có $\nabla^2\psi$ triệt tiêu với thế năng và $E_1$. Dùng $\nabla^2z = 0$ và $\nabla^2(zr) = 4z/r$.
:::
:::

::: exercise exr:ptb-attraction (Hai nguyên tử hút nhau) {level=3 kind=estimation}
Hai nguyên tử hiđrô ở trạng thái cơ bản cách nhau một khoảng $R$ lớn hơn $a_0$ nhiều. Lực điện giữa bốn điện tích của chúng cho số hạng nhỏ
$$ \hat{H}' = \frac{e^2}{4\pi\varepsilon_0R^3}\,(x_1x_2 + y_1y_2 - 2z_1z_2) , $$
trong đó trục $z$ nối hai nguyên tử, và vị trí của mỗi electron tính từ proton của chính nó. (a) Chứng tỏ rằng bậc một bằng không. (b) $\hat{H}'$ nối những trạng thái nào của hai nguyên tử với trạng thái cơ bản? Mẫu số nhỏ nhất lớn bao nhiêu? (c) Tìm một cận trên cho độ lớn của bậc hai, như trong @ex:ptb-polarizability. (d) Kết quả chính xác là $-13{,}0\,E_\mathrm{R}(a_0/R)^6$. Hãy so sánh, và tính nó cho $R = \qty{0.53}{nm}$. (e) Vì sao ở khoảng cách lớn, lực giữa hai nguyên tử trung hoà luôn là lực hút?

::: hint
Bình phương của $\hat{H}'$ có giá trị trung bình là một tổng các tích. Mọi số hạng chéo như $\langle x_1y_1\rangle$ đều bằng không.
:::
:::

## Kết quả tốt đến đâu?

::: exercise exr:ptb-when-stop (Dừng lúc nào?) {level=1 kind=data}
@fig:ptb-ex-terms cho độ lớn các số hạng của @eq:ptb-bender với hai giá trị của $b$. (a) Trong mỗi trường hợp, bạn dừng sau bậc nào? (b) Sai số lớn khoảng bao nhiêu? (c) Giá trị $b$ thứ nhất là 0,05 và giá trị thứ hai là 0,03. Bậc tốt nhất tăng gần như $1/b$. Hãy ước tính nó cho $b = 0{,}01$.
:::

::: figure fig:ptb-ex-terms {fig=q2-11-ex-terms width=0.85}
Độ lớn số hạng của mỗi bậc, tính theo đơn vị $\hbar\omega$. Dùng cho @exr:ptb-when-stop.
:::

::: exercise exr:ptb-circuit (Một nguyên tử bằng dây điện) {level=2 kind=computation}
Trong một số máy tính lượng tử, một mạch điện nhỏ không có điện trở đóng vai một nguyên tử. Năng lượng của nó có dạng như @eq:ptb-quartic, với $b$ nhỏ và âm. (a) Dùng @eq:ptb-quartic-first để chứng tỏ rằng ở bậc một, bước từ mức $n$ lên mức kế tiếp là $\hbar\omega\,[1 + 3b(n + 1)]$. (b) Một mạch hấp thụ $\qty{5.00}{GHz}$ ở bước từ 0 lên 1 và $\qty{4.70}{GHz}$ ở bước từ 1 lên 2. Tìm $\omega/2\pi$ và $b$. (c) Ước tính bậc hai cho $n = 0$ theo megahéc. (d) Các kĩ sư chỉ muốn dùng hai mức 0 và 1. Vì sao một mạch có $b = 0$ lại vô dụng với họ?
:::

## Các mức chung

::: exercise exr:ptb-ring (Ba nguyên tử, một mức electron) {level=2 kind=computation}
Ba nguyên tử giống nhau đứng ở ba đỉnh của một tam giác. Một electron có thể ở cùng một trạng thái trên mỗi nguyên tử, và cả ba trạng thái có năng lượng $E_0$. Số hạng nhỏ nối mỗi cặp nguyên tử bằng con số $-W$. (a) Viết bảng số. Chứng tỏ rằng $(1, 1, 1)/\sqrt3$ là một vectơ riêng, và tìm độ dịch của nó. (b) Tìm độ dịch của hai trạng thái trực giao với nó. (c) Bây giờ các nguyên tử đứng thẳng hàng, và chỉ các hàng xóm mới nối với nhau. Tìm ba độ dịch. (d) Hai electron có spin ngược nhau vào trạng thái thấp nhất. Theo ước tính này, dạng nào của phân tử có năng lượng thấp hơn? Ion H₃⁺ là một trường hợp như thế, và nó có nhiều trong các đám mây giữa các ngôi sao.
:::

::: exercise exr:ptb-where-grain (Tìm hạt cát) {level=2 kind=data}
Một cái trống vuông có mặt trống nặng $\qty{56}{g}$, và các kiểu (2, 1) và (1, 2) của nó kêu ở $\qty{211.0}{Hz}$. Một hạt cát $\qty{0.50}{g}$ dính ở đâu đó trên mặt trống. @fig:ptb-ex-map vẽ các đường mà trên đó $u_{21}^2 + u_{12}^2$ có giá trị cố định. (a) Bạn nghe các âm 211,0 và $\qty{208.2}{Hz}$. Vị trí của hạt cát ứng với giá trị nào? Đánh dấu những nơi nó có thể nằm. (b) Âm thấp nhất mà hạt cát tạo ra được là bao nhiêu, và nó phải nằm ở đâu? (c) Ở những vị trí nào, hạt cát không làm thay đổi âm nào trong hai âm? (d) Âm của kiểu (1, 1) cũng đi xuống. Điều này giúp tìm hạt cát thế nào?
:::

::: figure fig:ptb-ex-map {fig=q2-11-ex-map width=0.62}
Các đường có cùng $u_{21}^2 + u_{12}^2$ trên mặt trống. Các chấm đánh dấu những vị trí có giá trị cao nhất, 4,74. Dùng cho @exr:ptb-where-grain.
:::

::: exercise exr:ptb-fan (Một mức lạ trong điện trường) {level=2 kind=data}
@fig:ptb-ex-fan cho thấy một mức của hiđrô tách ra thế nào trong điện trường. (a) Đó là $n$ nào? Nêu hai lí do, một từ số đường và một từ độ dốc. (b) Không kể spin, mỗi đường ứng với bao nhiêu trạng thái? Kiểm tra tổng. (c) Mức cao hơn kế tiếp nằm trên mức này $\qty{0.31}{eV}$. Vì sao bạn được phép xét riêng mức $n$?
:::

::: figure fig:ptb-ex-fan {fig=q2-11-ex-fan width=0.85}
Độ dịch của một mức của hiđrô theo điện trường. Dùng cho @exr:ptb-fan.
:::

::: exercise exr:ptb-large-atoms (Nguyên tử làm cảm biến) {level=2 kind=estimation}
Lấy hiđrô với $n = 50$. (a) Trong một trường $\qty{1}{V/m}$, trạng thái cao nhất của nó dời đi bao nhiêu? Cho kết quả theo megahéc. (b) So với $n = 2$ trong cùng trường ấy. (c) Từ $n = 50$ đến $n = 51$ bao xa? Ở trường nào, trạng thái cao nhất của $n = 50$ gặp trạng thái thấp nhất của $n = 51$? (d) Ngoài trời, khi thời tiết đẹp, trong không khí có một điện trường khoảng $\qty{100}{V/m}$. Nó sẽ làm mức ấy dời đi bao xa? Bạn rút ra điều gì cho một thí nghiệm với những nguyên tử như thế?
:::

## Cấu trúc tinh tế

::: exercise exr:ptb-deuterium (Hai lí do cho hai vạch) {level=1 kind=computation}
Trong một ngọn đèn chứa hỗn hợp hiđrô và đơteri, vạch đỏ hiện ra hai lần. (a) Với đơteri, $R_\mathrm{D} = \qty{109707.427}{cm^{-1}}$. Vạch A của @tbl:ptb-lines nằm ở đâu trong đơteri? (b) So khoảng cách ấy với độ tách $\qty{0.014}{nm}$ trong một chất khí. (c) Làm sao bạn biết được hai vạch trong một quang phổ là do hai đồng vị hay do cấu trúc tinh tế?
:::

::: exercise exr:ptb-which-line (Hai vạch chưa biết) {level=2 kind=data}
@fig:ptb-ex-lines vẽ hai vạch của hiđrô, đo với những nguyên tử chậm đến mức chúng hầu như không làm nhoè vạch. Cả hai đều kết thúc ở trạng thái cơ bản. (a) Vì sao mỗi vạch có hai phần, và vì sao một phần mạnh hơn phần kia? (b) Đọc hai khoảng cách. (c) Tìm mức trên của mỗi vạch. (d) Phần nào đến từ $j = \frac12$?
:::

::: figure fig:ptb-ex-lines {fig=q2-11-ex-lines width=0.95}
Hai vạch của hiđrô kết thúc ở 1s. Tần số được tính từ phần mạnh hơn. Dùng cho @exr:ptb-which-line.
:::

::: exercise exr:ptb-no-spin (Một nguyên tử không có spin) {level=2 kind=computation}
Trước khi tìm ra phương trình của mình, Schrödinger đã thử một phương trình có thuyết tương đối nhưng không có spin. Ông không công bố nó, vì nó cho độ tách sai với hiđrô. (a) Chỉ lấy tốc độ. Tìm độ dịch của 2s và 2p. (b) Độ tách lớn bao nhiêu, tính bằng gigahéc? So nó với giá trị đo được. (c) Pion là một hạt không có spin. Một pion âm có thể thay chỗ electron trong nguyên tử. Bạn dùng công thức nào cho các mức của nó? Bạn đặt gì vào chỗ của $E_\mathrm{R}$?
:::

::: exercise exr:ptb-middle (Điểm giữa đứng yên) {level=2 kind=derivation}
Tương tác spin-quỹ đạo tách một mức có $l \ge 1$ làm hai. (a) Nhân mỗi độ dịch trong @eq:ptb-spin với số trạng thái của nó, rồi cộng lại. Bạn được gì? (b) Giải thích kết quả bằng đường chéo của một bảng số: dùng các trạng thái có $m_l$ và $m_s$ rõ. (c) Trong một ngọn đèn, độ tách của một vạch nào đó nhỏ quá nên không thấy được. Tương tác ấy có còn làm điểm giữa của vạch dời đi không? Còn số hạng của tốc độ?
:::

## Trong từ trường

::: exercise exr:ptb-inner (Trường bên trong mạnh đến đâu?) {level=1 kind=computation}
Ở 2p, với $L = \hbar$, electron cảm thấy một trường $\qty{0.52}{T}$. (a) Dùng @eq:ptb-one-over-cube để tìm trường ở 3p, với cùng $L$. (b) Tìm trường ở 3d với $L = 2\hbar$. (c) $\xi$ của 3p lớn bao nhiêu? Ở trường ngoài nào thì mức 3p ở giữa yếu và mạnh?
:::

::: exercise exr:ptb-strong (Hiđrô trong một nam châm mạnh) {level=1 kind=computation}
Các nguyên tử hiđrô ở mức 2p nằm trong một từ trường $\qty{5.0}{T}$. (a) So $\mu_\mathrm{B}B$ với $\xi = \qty{30.2}{\micro eV}$. Đây là trường hợp nào? (b) Tính độ dịch của cả sáu trạng thái bằng @eq:ptb-strong. (c) Nếu bỏ $\xi$, bạn mắc sai số lớn bao nhiêu?
:::

::: exercise exr:ptb-sodium (Hai vạch vàng) {level=2 kind=data}
Hai vạch vàng của natri xuất phát từ các mức $3\mathrm{p}_{3/2}$ và $3\mathrm{p}_{1/2}$, và cả hai kết thúc ở $3\mathrm{s}_{1/2}$. Các số $g_j$ giống như với $n = 2$ trong hiđrô. Trong một bước nhảy, $m_j$ đổi 0 hoặc 1. @fig:ptb-ex-sodium vẽ hai vạch trong một từ trường. (a) Tìm vị trí mọi phần của hai vạch, theo đơn vị $\mu_\mathrm{B}B/h$. (b) Hình nào thuộc về vạch nào? (c) Từ trường mạnh bao nhiêu? (d) Hai mức cách nhau $\qty{515}{GHz}$. Trường này có yếu không?
:::

::: figure fig:ptb-ex-sodium {fig=q2-11-ex-sodium width=0.95}
Hai vạch vàng của natri trong một từ trường. Tần số được tính từ vị trí khi không có trường. Dùng cho @exr:ptb-sodium.
:::
