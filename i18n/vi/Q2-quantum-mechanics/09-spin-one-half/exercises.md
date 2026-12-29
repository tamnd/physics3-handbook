---
title: Bài tập
source: content/Q2-quantum-mechanics/09-spin-one-half/exercises.md
source_hash: "0529e01e"
translator: agent
reviewed_by: ""
---

Bài mức 1 dùng một ý của một mục, còn bài mức 2 nối hai hoặc ba ý. Bài mức 3 cần một kế hoạch của riêng bạn. Lời giải ở cuối chương. Các cột trong @fig:spn-ex-bars và các đường cong trong @fig:spn-ex-rows là số tính ra, còn các điểm trong @fig:spn-ex-levels là số mô phỏng.

## Hai con số

::: exercise exr:spn-two-lists (Đọc hai danh sách) {level=1 kind=computation}
Hai spin có các danh sách $(0{,}6;\ 0{,}8)$ và $(0{,}6;\ -0{,}8i)$. (a) Nam châm dọc theo $z$ cho thấy gì với mỗi spin? (b) Nam châm dọc theo $x$ cho thấy gì? (c) Còn nam châm dọc theo $y$? (d) Nếu có nhiều nguyên tử của mỗi loại, bạn có phân biệt được hai spin bằng một nam châm mà bạn xoay tuỳ ý không?
:::

::: exercise exr:spn-bars (Từ các cột đến danh sách) {level=2 kind=data}
@fig:spn-ex-bars cho xác suất của $+\frac12\hbar$ dọc theo ba trục, với ba chùm. (a) Hãy tìm danh sách cho chùm A. (b) Hãy tìm danh sách cho chùm B. (c) Hãy chỉ ra rằng không danh sách nào ứng với chùm C. (d) Các nguyên tử đi thẳng từ lò ra cho 0,5 dọc theo mỗi trục. Có danh sách nào cho chúng không? Điều đó cho bạn biết gì về chùm từ lò?
:::

::: figure fig:spn-ex-bars {fig=q2-09-ex-bars width=1}
Xác suất của $+\frac12\hbar$ trong các nam châm dọc theo $x$, $y$ và $z$, với ba chùm. Dùng cho @exr:spn-bars.
:::

::: exercise exr:spn-fourth-axis (Có chỗ cho trục thứ tư không?) {level=2 kind=derivation}
Ba cặp $\pm x$, $\pm y$ và $\pm z$ có một tính chất đặc biệt. Một trạng thái của cặp này cho câu trả lời bỏ ngỏ, với xác suất $\frac12$, ở cả hai cặp kia. (a) Hãy tìm một cặp thứ tư cho $\frac12$ ở cả ba cặp. Viết trạng thái thứ nhất của nó là $(1, e^{i\phi})/\sqrt2$, và chỉ ra rằng không góc $\phi$ nào dùng được. (b) Vì sao chỉ cần xét các danh sách có dạng này? (c) Có bao nhiêu cặp như thế nếu chỉ được dùng số thực? (d) Hãy nói kết quả của câu (a) bằng lời, về các hướng trong không gian.
:::

## Các ma trận Pauli

::: exercise exr:spn-read-table (Đọc một bảng) {level=1 kind=computation}
Một đại lượng có bảng với các hàng $(2, 3 - 4i)$ và $(3 + 4i, 2)$. (a) Hãy tìm con số $c_0$ và mũi tên $\mathbf{c}$. (b) Phép đo có thể cho những giá trị nào? (c) Hãy tìm trạng thái ứng với giá trị lớn hơn. (d) Một nguyên tử có spin dọc theo $+z$. Trung bình của nhiều phép đo là bao nhiêu?
:::

::: exercise exr:spn-two-arrows (Tích của hai mũi tên) {level=2 kind=derivation}
Viết $\mathbf{a}\cdot\hat{\boldsymbol{\sigma}}$ thay cho $a_x\hat{\sigma}_x + a_y\hat{\sigma}_y + a_z\hat{\sigma}_z$. (a) Dùng @eq:spn-products, hãy chứng tỏ rằng
$$ (\mathbf{a}\cdot\hat{\boldsymbol{\sigma}})(\mathbf{b}\cdot\hat{\boldsymbol{\sigma}}) = \mathbf{a}\cdot\mathbf{b} + i\,(\mathbf{a}\times\mathbf{b})\cdot\hat{\boldsymbol{\sigma}} . $$
(b) Bạn được gì khi $\mathbf{a} = \mathbf{b}$? (c) Với hai hướng nào thì các toán tử giao hoán? (d) Với hai hướng nào thì đổi thứ tự chỉ làm đổi dấu?
:::

::: exercise exr:spn-circuit (Một mạch điện có hai trạng thái) {level=2 kind=data}
Trong một vòng siêu dẫn nhỏ, dòng điện có thể chạy theo hai chiều. Hai trạng thái trộn vào nhau nhờ hiệu ứng đường hầm, nên vòng ấy là một hệ hai trạng thái. Một dòng điện khác, $x$, trong một sợi dây gần đó làm cho một chiều được ưu tiên hơn chiều kia. Bảng của năng lượng là $c_0 + c_x\hat{\sigma}_x + c_z\hat{\sigma}_z$, trong đó $c_z$ tăng tỉ lệ với $x$. @fig:spn-ex-levels cho khoảng cách giữa hai mức, chia cho $h$. (a) Hãy viết khoảng cách này qua $c_x$ và $c_z$. (b) Đọc $2|c_x|/h$ từ đồ thị. (c) Mỗi micrôampe làm $2c_z/h$ tăng bao nhiêu? (d) Ở $x$ nào thì hai phần của mũi tên dài bằng nhau? (e) Ở $x = 0$, vòng ở trạng thái dưới. Bạn đo chiều của dòng điện. Bạn thấy gì?
:::

::: figure fig:spn-ex-levels {fig=q2-09-ex-levels width=0.8}
Khoảng cách giữa hai mức của một vòng siêu dẫn, viết thành tần số, theo dòng điện trong một sợi dây gần đó. Dùng cho @exr:spn-circuit.
:::

## Các hướng

::: exercise exr:spn-there-and-back (Đi rồi về) {level=1 kind=computation}
(a) Hãy tìm danh sách của một spin có $\theta = 90°$ và $\phi = 60°$. (b) Hãy tìm hướng ứng với danh sách $(0{,}6;\ -0{,}8)$. (c) Hãy tìm hướng ứng với danh sách $(i, 1)/\sqrt2$. (d) Hãy tìm danh sách của hướng ngược với hướng ở câu (a), và kiểm tra rằng hai trạng thái trực giao.
:::

::: exercise exr:spn-globe (Trái Đất làm quả cầu trạng thái) {level=1 kind=context}
Hãy coi quả cầu trong @fig:spn-ball là Trái Đất, với $\lvert{+z}\rangle$ ở Bắc Cực. Góc $\phi$ là kinh độ, đếm về phía đông. Hà Nội ở $21°$ bắc và $106°$ đông, còn Paris ở $49°$ bắc và $2°$ đông. (a) Hãy tìm $\theta$ của hai thành phố và viết ra hai trạng thái. (b) Các trạng thái có $P_+ = \frac12$ trong nam châm dọc theo $z$ nằm ở đâu? (c) Hãy tìm góc giữa hai hướng từ tích vô hướng. (d) Một nguyên tử có spin dọc theo "Hà Nội". Xác suất của $+\frac12\hbar$ trong nam châm dọc theo "Paris" là bao nhiêu?
:::

## Các bộ lọc

::: exercise exr:spn-three-rows (Ba hàng) {level=1 kind=computation}
Mọi tỉ lệ đều tính từ các nguyên tử ra khỏi bộ lọc đầu. Hãy tìm tỉ lệ qua được bộ lọc cuối của các hàng (a) $0°$, $30°$, $60°$, $90°$, (b) $0°$, $90°$, $180°$, và (c) $0°$, $180°$, $360°$. (d) Bao nhiêu phần số nguyên tử từ lò qua được hàng (a)?
:::

::: exercise exr:spn-which-row (Đây là hàng nào?) {level=2 kind=data}
Các nguyên tử ra khỏi bộ lọc đầu dọc theo $z$. Bộ lọc thứ hai nghiêng góc $\beta$, và bộ lọc cuối có hướng cố định. @fig:spn-ex-rows cho tỉ lệ sau bộ lọc cuối theo $\beta$, với ba hướng của bộ lọc cuối: $0°$, $90°$ và $180°$. (a) Đường cong nào ứng với hướng nào? (b) Hãy viết công thức cho mỗi đường cong. (c) Đọc góc $\beta$ tốt nhất từ đường cong của $90°$, và nêu lí do cho góc ấy. (d) Với bộ lọc cuối ở $120°$, góc $\beta$ nào là tốt nhất, và bao nhiêu phần đi qua?
:::

::: figure fig:spn-ex-rows {fig=q2-09-ex-rows width=0.8}
Tỉ lệ nguyên tử sau bộ lọc cuối của ba bộ lọc, theo góc $\beta$ của bộ lọc ở giữa. Dùng cho @exr:spn-which-row.
:::

::: exercise exr:spn-real-filters (Bộ lọc có hao hụt) {level=2 kind=estimation}
Trong @eq:spn-many, phần mất đi tiến về không khi số bước $N$ tăng. (a) Hãy chỉ ra rằng với $N$ lớn, phần mất đi vào khoảng $\pi^2/4N$. (b) Cần bao nhiêu bước để chỉ mất 1 phần trăm? (c) Bộ lọc thật còn làm mất một ít nguyên tử tốt, chẳng hạn 1 phần trăm ở mỗi bước. Hãy ước lượng số bước tốt nhất. (d) Khi đó bao nhiêu phần đến nơi?
:::

::: exercise exr:spn-longer-way (Một con đường dài hơn) {level=3 kind=derivation}
Các nguyên tử ở $\lvert{+z}\rangle$ đi vào một nam châm dọc theo $x$, và một nam châm thứ hai nhập hai chùm lại, như trong @fig:spn-joined (b). Nhưng đường của chùm $-x$ dài hơn một chút. Phần của nó trở về với hệ số pha $e^{i\delta}$. (a) Hãy viết trạng thái sau nam châm thứ hai thành một danh sách. (b) Hãy tìm xác suất để nam châm cuối cho $-z$. Với $\delta$ nào thì mọi nguyên tử đều đến đó? Con đường ấy phải dài hơn bao nhiêu, so với bước sóng? (c) Hãy tìm hướng của spin sau nam châm thứ hai với $0 \le \delta \le 180°$. Đầu mũi tên chạy trên đường nào khi $\delta$ tăng? (d) Bước sóng của các nguyên tử khác nhau, và con đường dài hơn nhiều bước sóng. Khi đó $\delta$ của mỗi nguyên tử một khác, và mọi giá trị đều gặp thường xuyên như nhau. Nam châm cuối cho thấy gì? Hãy so sánh với thí nghiệm (c) trong @fig:spn-joined.
:::
