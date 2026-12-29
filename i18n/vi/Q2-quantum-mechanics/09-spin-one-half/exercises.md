---
title: Bài tập
source: content/Q2-quantum-mechanics/09-spin-one-half/exercises.md
source_hash: "7ef5ca33"
translator: agent
reviewed_by: ""
---

Bài mức 1 dùng một ý của một mục, còn bài mức 2 nối hai hoặc ba ý. Bài mức 3 cần một kế hoạch của riêng bạn. Lời giải ở cuối chương. Các cột trong @fig:spn-ex-bars và các đường cong trong @fig:spn-ex-rows và @fig:spn-ex-sources là số tính ra. Các điểm trong @fig:spn-ex-levels, @fig:spn-ex-precession và @fig:spn-ex-neutron là số mô phỏng.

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

## Trong từ trường

::: exercise exr:spn-scanner (Trong máy chụp cộng hưởng từ) {level=1 kind=context}
Một máy chụp cộng hưởng từ ở bệnh viện có từ trường $\qty{3.0}{T}$. (a) Tần số nào đưa spin của proton từ mức dưới lên mức trên? (b) Hai mức cách nhau bao nhiêu, tính bằng electronvolt? Sóng vô tuyến này dài bao nhiêu? (c) Trong vật chất ấm, mức trên ít proton hơn một chút. Tỉ số của hai số proton là $e^{-\Delta E/k_\mathrm{B}T}$, và ở nhiệt độ cơ thể, $k_\mathrm{B}T = \qty{0.0267}{eV}$. Trong một triệu proton, mức dưới nhiều hơn mức trên bao nhiêu proton? (d) Vì sao máy vẫn hoạt động được?
:::

::: exercise exr:spn-bl (Bay qua phòng thí nghiệm) {level=1 kind=estimation}
Các neutron có vận tốc $\qty{2200}{m/s}$ bay $\qty{10}{m}$ qua một phòng thí nghiệm. Không ai nghĩ đến từ trường của Trái Đất. Từ trường này là $\qty{50}{\micro T}$ và vuông góc với spin. (a) Trên đường đi, spin quay bao nhiêu vòng? (b) Một neutron chậm hơn một neutron khác 1 phần trăm. Ở cuối đường, hướng spin của chúng lệch nhau góc bao nhiêu? (c) Bạn muốn spin quay chưa đến $5°$ trên cả quãng đường. Từ trường phải yếu đến mức nào?
:::

::: exercise exr:spn-read-precession (Đây là hạt nào?) {level=2 kind=data}
Các hạt có cùng một trạng thái spin đi vào một từ trường $\qty{10}{mT}$ dọc theo $z$. Sau thời gian $t$, một nam châm dọc theo $x$ hỏi chúng. @fig:spn-ex-precession cho tỉ lệ các hạt trả lời $+\frac12\hbar$. (a) Đọc thời gian của một vòng quay. Đó là electron, proton, neutron hay muon? Với muon dương, $\gamma/2\pi = \qty{+135.5}{MHz/T}$. (b) Góc giữa spin và từ trường lớn bao nhiêu? Có hai câu trả lời. (c) Hãy tìm góc $\phi_0$ lúc đầu. Hãy để ý dấu của $\gamma$. (d) Phép đo nào phân xử được giữa hai câu trả lời của câu (b)?
:::

::: figure fig:spn-ex-precession {fig=q2-09-ex-precession width=0.8}
Tỉ lệ các hạt cho $+\frac12\hbar$ dọc theo $x$ sau thời gian $t$ trong một từ trường dọc theo $z$. Dùng cho @exr:spn-read-precession.
:::

::: exercise exr:spn-tilted-field (Từ trường nằm giữa hai trục) {level=2 kind=computation}
Một electron có spin dọc theo $+z$. Người ta bật một từ trường chỉ vào chính giữa $z$ và $x$, tạo góc $45°$ với cả hai. (a) Sau nửa vòng quay quanh từ trường, spin chỉ về đâu? Trước hết hãy nghĩ đến mũi tên. (b) Hãy tìm lại kết quả ấy bằng toán tử của @eq:spn-turn. (c) Bây giờ cho góc giữa từ trường và $z$ là $\beta$. Hãy chỉ ra rằng xác suất của $-\frac12\hbar$ dọc theo $z$ là $\sin^2\beta\,\sin^2\frac{\omega_\mathrm{L}t}{2}$. (d) Với $\beta$ nào thì từ trường lật ngược được spin hoàn toàn?
:::

## Hai vòng quay

::: exercise exr:spn-plate (Chiếc đĩa trên bàn tay) {level=1 kind=context}
Lấy một chiếc đĩa nhựa không đựng gì và đặt nó nằm ngang trên lòng bàn tay mở. Hãy xoay đĩa theo một chiều và luôn giữ nó nằm ngang. Ở vòng đầu, đưa đĩa qua dưới cánh tay. (a) Sau một vòng trọn vẹn, cánh tay bạn trông thế nào? (b) Xoay tiếp theo cùng chiều ấy, và đưa đĩa qua phía trên đầu. Sau vòng thứ hai, cánh tay bạn trông thế nào? (c) Ở đây, cái gì đóng vai quyển sách trong @lab:spn-belt, cái gì là thắt lưng, và cái gì là khoá? (d) Trạng thái của một spin một nửa thay đổi thế nào trong hai vòng quay này?
:::

::: exercise exr:spn-which-neutron (Tìm vận tốc từ số đếm) {level=2 kind=data}
Trong một tinh thể hoàn hảo, máy đếm thứ nhất nhận phần $P_1$ của @eq:spn-paths. @fig:spn-ex-neutron cho phần này với các neutron có cùng một vận tốc, theo tích của từ trường và độ dài. (a) Ở giá trị nào thì đường cong lần đầu tiên trở lại như cũ? Khi đó spin đã quay góc bao nhiêu? (b) Hãy tìm vận tốc và bước sóng của các neutron. (c) Một người bạn nói rằng một spin phải trở lại như cũ sau $360°$. Bạn ấy tìm được bước sóng nào? (d) Thí nghiệm thứ hai nào có thể phân xử giữa hai bạn?
:::

::: figure fig:spn-ex-neutron {fig=q2-09-ex-neutron width=0.8}
Phần của máy đếm thứ nhất theo tích $B\ell$ của từ trường và độ dài. Dùng cho @exr:spn-which-neutron.
:::

::: exercise exr:spn-no-repair (Một cái dấu không cách chọn nào bỏ đi được) {level=3 kind=derivation}
Các phép quay nửa vòng quanh $x$, $y$ và $z$ ứng với các toán tử $\hat{U}_x = \lambda_x\hat{\sigma}_x$, $\hat{U}_y = \lambda_y\hat{\sigma}_y$ và $\hat{U}_z = \lambda_z\hat{\sigma}_z$. Trong @eq:spn-turn, cả ba thừa số là $-i$. Một pha chung không làm thay đổi xác suất nào, nên bạn được phép thử những thừa số khác có độ lớn 1. (a) Hãy quay mũi tên $(x, y, z)$ nửa vòng quanh $x$ rồi nửa vòng quanh $y$. Hãy chỉ ra rằng cả hai gộp lại là nửa vòng quanh $z$. (b) Hai lần nửa vòng quanh cùng một trục đưa mọi mũi tên trở về. Bạn muốn trạng thái cũng trở về, với thừa số 1. Khi đó $\lambda_x$, $\lambda_y$ và $\lambda_z$ được nhận những giá trị nào? (c) Bạn còn muốn $\hat{U}_y\hat{U}_x = \hat{U}_z$, như với mũi tên. Hãy chỉ ra rằng không thể có điều này cùng với câu (b). (d) Bạn phải từ bỏ điều gì nếu giữ các thừa số $-i$?
:::

## Hai spin

::: exercise exr:spn-total (Hai spin chưa từng gặp nhau) {level=2 kind=derivation}
Một spin chỉ theo $+z$. Một spin thứ hai, được chuẩn bị ở một nơi khác, chỉ theo một hướng nghiêng góc $\vartheta$ từ $z$ về phía $x$. (a) Hãy viết ra bốn biên độ của cặp. (b) Hãy chỉ ra rằng một phép đo spin toàn phần cho 0 với xác suất $\frac14(1 - \cos\vartheta)$. (c) Với $\vartheta$ nào thì xác suất ấy lớn nhất? Vì sao nó không bao giờ đạt đến 1? (d) Hai nguyên tử đến thẳng từ một cái lò, và mọi hướng đều gặp thường xuyên như nhau. Bao nhiêu phần số cặp như vậy có spin toàn phần bằng 0?
:::

::: exercise exr:spn-three-sources (Ba nguồn) {level=2 kind=data}
Ba nguồn gửi các cặp spin đến hai bộ lọc. Nguồn thứ nhất gửi các singlet, nguồn thứ hai gửi các cặp ở trạng thái $\lvert 1, 0\rangle$. Nguồn thứ ba tung một đồng xu cho mỗi cặp rồi gửi $\lvert{+}{-}\rangle$ hoặc $\lvert{-}{+}\rangle$. (a) Cả hai bộ lọc đều chỉ theo $z$. Mỗi nguồn cho thấy gì? (b) Bây giờ bộ lọc bên trái chỉ theo $x$. Bộ lọc bên phải nghiêng góc $\beta$ từ $z$ về phía $x$. @fig:spn-ex-sources cho xác suất để cả hai spin đều đi qua. Đường cong nào ứng với nguồn nào? (c) Hãy tính ba giá trị ở $\beta = 90°$. (d) Một người bạn nói: "Trong một singlet, một spin hướng lên và spin kia hướng xuống, chỉ là ta không biết spin nào." Lời này mô tả nguồn nào?
:::

::: figure fig:spn-ex-sources {fig=q2-09-ex-sources width=0.8}
Xác suất để cả hai spin của một cặp đều đi qua, với ba nguồn. Bộ lọc bên trái chỉ theo $x$, còn bộ lọc bên phải nghiêng góc $\beta$ từ $z$ về phía $x$. Dùng cho @exr:spn-three-sources.
:::

## Không gian và spin

::: exercise exr:spn-short-arrow (Một mũi tên quá ngắn) {level=2 kind=computation}
Một nguyên tử có hai hàm sóng $\psi_+ = 0{,}6\,f$ và $\psi_- = 0{,}8\,g$. Cả $f$ và $g$ đều đã chuẩn hoá, và tích phân của $f^*g$ là một số thực $s$ nằm giữa 0 và 1. (a) Xác suất để spin hướng lên dọc theo $z$ là bao nhiêu? (b) Hãy tìm giá trị trung bình của $S_x$, $S_y$ và $S_z$. (c) Mũi tên của ba giá trị trung bình dài bao nhiêu khi $s = 1$, khi $s = 0{,}5$ và khi $s = 0$? (d) Mục 3 nói rằng spin nào cũng chỉ về một hướng nào đó. Với $s$ nào thì điều này vẫn đúng? Trong các trường hợp khác, điều gì đã xảy ra?
:::

::: exercise exr:spn-overlap (Câu trả lời theo phương ngang mất đi thế nào) {level=3 kind=derivation}
Các nguyên tử ở $\lvert{+x}\rangle$ đi vào một nam châm dọc theo $z$. Cho mật độ của chùm theo độ cao là một đường cong hình chuông có độ rộng $\sigma$, và gọi $g(z)$ là căn bậc hai dương của nó. (a) Trước hết chỉ xét sự rời nhau: $\psi_\pm = g(z \mp \frac{d}{2})/\sqrt2$. Hãy chỉ ra rằng $\langle S_x\rangle = \frac12\hbar\,e^{-d^2/8\sigma^2}$. (b) Bây giờ chỉ xét chuyển động quay: $\psi_\pm = g(z)\,e^{\mp i\kappa z/2}/\sqrt2$, với $\kappa = |\gamma|Gt$. Hãy chỉ ra rằng $\langle S_x\rangle = \frac12\hbar\,e^{-\kappa^2\sigma^2/2}$. (c) Với bạc, cho $G = \qty{1000}{T/m}$ và $\sigma = \qty{10}{\micro m}$. Hai bó sóng cách nhau $d = at^2$ với $a = \qty{5.2e4}{m/s^2}$. Sau thời gian nào thì $\kappa\sigma = 1$? Khi đó $d/\sigma$ lớn bao nhiêu? Trong hai tác dụng, tác dụng nào làm mất câu trả lời? (d) Một nam châm thứ hai xoá đi hoàn toàn chuyển động quay, nhưng hai bó sóng vẫn còn cách nhau $d$. Khoảng cách này được phép lớn đến đâu, nếu muốn một nam châm dọc theo $x$ cho $+\frac12\hbar$ trong 99 trên 100 trường hợp?
:::
