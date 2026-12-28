---
title: Bài tập
source: content/Q2-quantum-mechanics/06-commutators-and-uncertainty/exercises.md
source_hash: "28e2a6fb"
translator: agent
reviewed_by: ""
---

Bài tập mức 1 chỉ dùng một ý trong một mục, còn bài tập mức 2 kết hợp hai hoặc ba ý. Bài tập mức 3 đòi hỏi bạn tự lập kế hoạch giải. Lời giải nằm ở cuối chương. Các tấm phim và các tinh thể là lí tưởng. Mọi số đếm đều được mô phỏng, và sáu nhóm trong @exr:cmt-groups là do ta nghĩ ra.

## Thứ tự của hai mệnh lệnh

::: exercise exr:cmt-half-turns (Quay nửa vòng) {level=1 kind=computation}
Phép quay nửa vòng quanh trục $x$ đưa điểm $(x, y, z)$ đến $(x, -y, -z)$. (a) Phép quay nửa vòng quanh trục $y$ đưa nó đến đâu? (b) Hãy làm cả hai phép quay, theo hai thứ tự. Chúng có giao hoán không? Kết quả là phép quay duy nhất nào? (c) Phép quay một phần tư vòng quanh trục $z$ đưa $(x, y, z)$ đến $(-y, x, z)$. Nó có giao hoán với phép quay nửa vòng quanh $x$ không? Hãy theo dõi điểm $(1, 0, 0)$. (d) Thử lại (b) và (c) với một quyển sách.
:::

::: exercise exr:cmt-two-films (Phim ở 0° và phim ở 30°) {level=1 kind=computation}
Tấm phim ở góc $\theta$ có ma trận
$$ \hat{P}_\theta = \begin{pmatrix} \cos^2\theta & \sin\theta\cos\theta \\ \sin\theta\cos\theta & \sin^2\theta \end{pmatrix} . $$
(a) Viết ma trận ấy cho $30°$. (b) Tìm $[\hat{P}_0, \hat{P}_{30}]$. (c) Các photon có hướng $30°$ gặp hai tấm phim. Bao nhiêu phần đi qua theo mỗi thứ tự? (d) Với những góc $\theta$ nào thì tấm phim giao hoán với tấm phim ở $0°$? Hãy nói bằng lời vì sao.
:::

::: exercise exr:cmt-unknown-films (Hai tấm phim mất dấu) {level=2 kind=data}
Có người làm mất dấu ghi trên hai tấm phim $F$ và $G$. Bạn cho 10000 photon có hướng $0°$ đi qua cả hai, theo hai thứ tự, rồi đếm. @fig:cmt-ex-counts cho các con số. (a) Trục của $F$ có thể làm với $0°$ những góc nào, và trục của $G$ thì sao? (b) Tấm phim thứ hai trong mỗi hàng cho thêm một con số nữa. Hai trục làm với nhau góc nào? Chúng có nằm cùng một phía của $0°$ không? (c) Độ tản của số đếm 1826 lớn bao nhiêu, và góc của $G$ được biết chắc đến mức nào? (d) Với hướng nào của các photon thì số đếm cuối của hai thứ tự bằng nhau? Khi đó hai tấm phim có giao hoán không?
:::

::: figure fig:cmt-ex-counts {fig=q2-06-ex-counts width=1}
Các photon có hướng $0°$ và hai tấm phim, dùng cho @exr:cmt-unknown-films. Các con số là số đếm.
:::

## Vị trí và động lượng

::: exercise exr:cmt-momentum-commutators (Luỹ thừa của động lượng) {level=1 kind=computation}
(a) Tìm $[\hat{x}, \hat{p}^2]$ và $[\hat{x}, \hat{p}^3]$ bằng quy tắc cho một tích. (b) Bạn chờ đợi kết quả gì cho $[\hat{x}, \hat{p}^n]$? (c) Tìm $[\hat{p}, e^{ikx}]$ bằng một hàm thử. (d) Một trạng thái có động lượng xác định $p_0$. Hãy nhân hàm sóng của nó với $e^{ikx}$. Bây giờ nó có động lượng nào? Đọc điều đó từ (c).
:::

::: exercise exr:cmt-any-function (Động lượng và một hàm của vị trí) {level=2 kind=derivation}
(a) Chứng minh @eq:cmt-function cho mọi hàm $f(x)$ có đạo hàm. (b) Tìm $[\hat{H}, \hat{p}]$ cho một lò xo có $U = \frac12 kx^2$. (c) Làm như vậy cho một hòn đá ở gần mặt đất, $U = mgx$, với $x$ là độ cao. (d) Hòn đá ở một trạng thái có năng lượng xác định. Động lượng của nó có thể cũng xác định không? Dùng @eq:cmt-one-state. (e) Với lò xo thì có gì khác?
:::

::: exercise exr:cmt-nested (Khi giao hoán tử là một con số) {level=2 kind=derivation}
Giả sử $[\hat{A}, \hat{B}] = c$ là một con số bình thường. (a) Chứng tỏ rằng $[\hat{A}, \hat{B}^2] = 2c\,\hat{B}$ và $[\hat{A}, \hat{B}^3] = 3c\,\hat{B}^2$. (b) Một hàm có chuỗi $f(\hat{B}) = f_0 + f_1\hat{B} + f_2\hat{B}^2 + \dots$ Chứng tỏ rằng $[\hat{A}, f(\hat{B})] = c\,f'(\hat{B})$. (c) Dùng kết quả này cho $[\hat{x}, e^{-i\hat{p}d/\hbar}]$. Hàm mũ ấy là toán tử nào của Mục 2? (d) Với các toán tử bậc thang, $[\hat{a}, \hat{a}^\dagger] = 1$. Tìm $[\hat{a}^\dagger\hat{a}, \hat{a}]$ và $[\hat{a}^\dagger\hat{a}, \hat{a}^\dagger]$. (e) Cho $\hat{a}^\dagger\hat{a}$ tác dụng lên $\hat{a}\,\lvert n\rangle$. Câu (d) nói gì về mức của trạng thái này?
:::

::: exercise exr:cmt-grid (Vị trí và động lượng trên một lưới) {level=2 kind=data}
Một máy tính chỉ biết một hàm tại các điểm $x_j = jh$. Để có đạo hàm, nó lấy hai điểm bên cạnh, nên $(\hat{p}\psi)_j = -i\hbar\,(\psi_{j+1} - \psi_{j-1})/(2h)$. (a) Chứng tỏ rằng khi đó giao hoán tử của $\hat{x}$ và $\hat{p}$ là
$$ \bigl([\hat{x}, \hat{p}]\,\psi\bigr)_j = i\hbar\,\frac{\psi_{j+1} + \psi_{j-1}}{2} . $$
(b) Đọc hàm trong @fig:cmt-ex-grid (a). Giao hoán tử cho gì tại các điểm 0, 1 và 2, theo đơn vị $i\hbar$? So sánh với $\psi$. (c) Làm như vậy cho (b). Giao hoán tử đã trở thành gì? (d) Bảng của giao hoán tử này trông thế nào? Nó có vết bằng bao nhiêu? (e) Làm thế nào để sai số của một hàm trơn nhỏ đi 100 lần?
:::

::: figure fig:cmt-ex-grid {fig=q2-06-ex-grid width=1}
Hai hàm trên một lưới có bước $h = 1$, dùng cho @exr:cmt-grid. Chúng chưa được chuẩn hoá. Ở ngoài hình vẽ, cả hai đều bằng không.
:::

::: exercise exr:cmt-scale (Một toán tử kéo giãn) {level=3 kind=derivation}
Hãy xét toán tử $\hat{S} = \frac12(\hat{x}\hat{p} + \hat{p}\hat{x})$. (a) Nó có Hermite không? (b) Chứng tỏ rằng $[\hat{S}, \hat{x}] = -i\hbar\,\hat{x}$ và $[\hat{S}, \hat{p}] = i\hbar\,\hat{p}$. (c) Một hạt có năng lượng $\hat{H} = \hat{T} + \hat{U}$ với $\hat{T} = \hat{p}^2/2m$ và $\hat{U} = c\,\hat{x}^n$. Tìm $[\hat{S}, \hat{H}]$. (d) Chứng tỏ rằng ở một trạng thái có năng lượng xác định, giá trị trung bình của $[\hat{S}, \hat{H}]$ bằng không, và tìm xem $\langle T\rangle$ và $\langle U\rangle$ chia nhau năng lượng thế nào. (e) Kiểm tra với dao động tử. Với $U = cx^4$, động năng chiếm bao nhiêu phần?
:::

## Cùng xác định

::: exercise exr:cmt-pairs (Những cặp nào?) {level=1 kind=computation}
Với mỗi cặp, hãy cho biết có cơ sở chung hay không. Nếu không, hãy nêu lí do. (a) Năng lượng và động lượng của một electron trong không gian trống. (b) Năng lượng và vị trí của một electron trong không gian trống. (c) Các tinh thể ở $0°$ và ở $90°$. (d) Tinh thể ở $0°$ và đại lượng $C$ của @eq:cmt-circle. (e) Gương $\hat{M}\,\psi(x) = \psi(-x)$ và vị trí. (f) Gương và bình phương của vị trí.
:::

::: exercise exr:cmt-cube (Tám giếng ở các đỉnh của một hình lập phương) {level=2 kind=data}
Một electron có thể ngồi trong một trong tám giếng giống nhau, ở các đỉnh của một hình lập phương. Nó chui hầm dọc theo các cạnh. Theo đơn vị của Mục 3, toán tử năng lượng cộng biên độ của ba giếng bên cạnh rồi đổi dấu. @fig:cmt-ex-cube cho bốn danh sách biên độ, chưa chuẩn hoá. (a) Kiểm tra rằng cả bốn đều có năng lượng xác định, và tìm năng lượng ấy. (b) Có ba chiếc gương: $M_1$ đổi trái với phải, $M_2$ đổi trên với dưới, $M_3$ đổi trước với sau. Những danh sách nào có giá trị xác định cho cả ba gương? Cho biết các giá trị. (c) Từ ba giá trị ấy suy ra năng lượng thế nào? Mỗi năng lượng có bao nhiêu trạng thái? (d) Bạn biết rằng $E = -1$ và $M_1 = +1$. Có bao nhiêu trạng thái phù hợp? Bạn còn phải đo gì nữa?
:::

::: figure fig:cmt-ex-cube {fig=q2-06-ex-cube width=1}
Bốn danh sách biên độ ở các đỉnh của một hình lập phương, dùng cho @exr:cmt-cube. Dấu cộng là $+1$, dấu trừ là $-1$.
:::

::: exercise exr:cmt-after (Câu hỏi này nối tiếp câu hỏi kia) {level=2 kind=computation}
Một electron ngồi trong giếng trên bên trái của bốn giếng ở @fig:cmt-labels. (a) Viết trạng thái của nó thành tổng của bốn trạng thái chung. (b) Người ta đo năng lượng. Những kết quả nào có thể xảy ra, và mỗi kết quả đến thường xuyên ra sao? (c) Kết quả là 0. Bây giờ trạng thái là gì? Electron có thể ở đâu? (d) Rồi người ta đo gương $M_1$, được kết quả $+1$, và sau đó lại đo năng lượng. Kết quả là gì? Bây giờ trạng thái là gì? (e) Thay vì đo gương, có người tìm electron và thấy nó trong giếng trên bên trái. Năng lượng ra sao?
:::

::: exercise exr:cmt-ring (Một vòng ba giếng) {level=3 kind=derivation}
Ba giếng giống nhau đứng ở ba đỉnh của một tam giác, và electron chui hầm giữa hai giếng bất kì. $\hat{H}$ có các số không trên đường chéo và $-1$ ở mọi chỗ khác. Phép quay $\hat{R}$ biến danh sách $(u, v, w)$ thành $(w, u, v)$. Gương $\hat{M}$ đổi chỗ giếng 1 và giếng 2, và biến nó thành $(v, u, w)$. (a) Chứng tỏ rằng $\hat{H}$ giao hoán với cả hai. (b) Chứng tỏ rằng $\hat{R}$ và $\hat{M}$ không giao hoán, và tìm mọi danh sách mà với chúng thứ tự không quan trọng. (c) Không cần tính, hãy suy ra rằng có một năng lượng phải có nhiều hơn một trạng thái. (d) Tìm các năng lượng và một cơ sở chung cho $\hat{H}$ và $\hat{M}$. (e) Tìm một cơ sở chung cho $\hat{H}$ và $\hat{R}$. $\hat{R}$ cho những con số nào?
:::

## Giới hạn

::: exercise exr:cmt-three-limits (Ba giới hạn) {level=1 kind=computation}
(a) @eq:cmt-robertson nói gì về $x$ và $p^2$? (b) Giới hạn này bằng bao nhiêu ở một trạng thái của chiếc hộp? (c) Một electron chuyển động với vận tốc trung bình $\qty{1.0e6}{m/s}$, và vị trí của nó có độ tản $\qty{1.0}{nm}$. Độ tản của động năng có thể nhỏ đến đâu, tính bằng electronvolt? (d) Một photon có các thành phần $(0{,}6;\ 0{,}8i)$. Tìm $\Delta A$, $\Delta B$ và giới hạn cho các tinh thể ở $0°$ và $45°$.
:::

::: exercise exr:cmt-groups (Sáu bản báo cáo) {level=2 kind=data}
Sáu nhóm, mỗi nhóm đã chuẩn bị các electron ở một trạng thái nào đó. Mỗi nhóm báo cáo độ tản của vị trí và độ tản của động lượng, với sai số 10 %, @fig:cmt-ex-groups. (a) Vẽ đường $\Delta x\,\Delta p = \hbar/2$ vào hình. Vì sao nó thẳng? (b) Bản báo cáo nào không thể đúng? (c) Theo như bạn xét được, những electron nào có hàm sóng Gauss? (d) Nhóm D và nhóm E cho biết họ đã dùng một chiếc hộp, một nhóm dùng trạng thái thấp nhất và nhóm kia dùng trạng thái tiếp theo. Nhóm nào dùng trạng thái nào, và các hộp rộng bao nhiêu? (e) Điểm F nằm dưới đường ấy. Nhóm này có làm sai không?
:::

::: figure fig:cmt-ex-groups {fig=q2-06-ex-groups width=0.85}
Báo cáo của sáu nhóm, dùng cho @exr:cmt-groups. Trên cả hai thang, mỗi bước là nhân lên một số lần như nhau. Các thanh là sai số 10 %.
:::

::: exercise exr:cmt-peak (Hàm sóng có một đỉnh nhọn) {level=2 kind=computation}
Một giếng hẹp giữ một electron ở trạng thái $\psi(x) = \sqrt\kappa\,e^{-\kappa|x|}$. (a) Tìm $\Delta x$. Dùng $\int_0^\infty x^2 e^{-2\kappa x}\,\mathrm{d}x = 1/(4\kappa^3)$. (b) Tìm $\langle p^2\rangle$ từ $\hbar^2\int |\psi'|^2\,\mathrm{d}x$, rồi tìm tích $\Delta x\,\Delta p$. (c) Năng lượng liên kết là $\hbar^2\kappa^2/(2m) = \qty{0.50}{eV}$. Tìm $\Delta x$ và $\Delta p$ bằng số. (d) Một bạn lại lấy trung bình của $-\hbar^2\psi''$, với $\psi'' = \kappa^2\psi$, và được $\langle p^2\rangle = -\hbar^2\kappa^2$. Làm sao thấy ngay là kết quả này sai? Bạn ấy đã bỏ sót điều gì?
:::

::: exercise exr:cmt-sum-of-squares (Một giới hạn không bao giờ ngủ) {level=3 kind=derivation}
Với các photon có hướng cố định, hệ thức bất định của các tinh thể ở $0°$ và $45°$ không nói gì cả. (a) Chứng tỏ rằng với hai đại lượng bất kì, $(\Delta A)^2 + (\Delta B)^2 \ge |\langle[\hat{A}, \hat{B}]\rangle|$. (b) Chứng tỏ rằng mọi photon đều thoả mãn $\langle A\rangle^2 + \langle B\rangle^2 + \langle C\rangle^2 = 1$. (c) Từ đó tìm $(\Delta A)^2 + (\Delta B)^2$. Nó có thể nhỏ đến đâu? (d) Kiểm tra kết quả cho các photon có hướng $0°$ và $22{,}5°$. (e) Với những photon nào thì nó lớn nhất?
:::

::: exercise exr:cmt-stronger (Không vứt đi gì cả) {level=3 kind=derivation}
Ở bước 3 của chứng minh, ta đã vứt đi phần thực của $z$. (a) Hãy giữ nó lại, và chứng tỏ rằng
$$ (\Delta A)^2\,(\Delta B)^2 \ge \Bigl(\tfrac12\bigl|\langle[\hat{A}, \hat{B}]\rangle\bigr|\Bigr)^2 + \Bigl(\tfrac12\langle\hat{A}\hat{B} + \hat{B}\hat{A}\rangle - \langle A\rangle\langle B\rangle\Bigr)^2 . $$
(b) Kiểm tra cho photon trong @fig:cmt-proof. (c) Với photon, đây luôn là một đẳng thức. Vì sao? (d) Chứng tỏ rằng số hạng mới bằng không cho vị trí và động lượng, nếu $\psi$ là hàm thực. Vậy bước nào của chứng minh làm cho chiếc hộp mất đi một phần?
:::

## Độ tản nhỏ nhất

::: exercise exr:cmt-atom-beam (Những nguyên tử cần ở gần nhau) {level=2 kind=computation}
Một đám nguyên tử rubiđi lạnh chuyển động tự do trong $\qty{0.10}{s}$. Mỗi nguyên tử có khối lượng $\qty{1.44e-25}{kg}$. (a) Lúc đầu, vị trí của một nguyên tử có độ tản $\qty{1.0}{\micro m}$. Đến cuối, độ tản có thể nhỏ đến đâu? (b) Nếu muốn độ tản lúc đầu và lúc cuối bằng nhau, nó có thể nhỏ đến đâu? (c) Lấy một bó sóng Gauss hẹp nhất ở giữa chặng, với độ tản $s$ tại đó. Dùng công thức ở phía trên @eq:wfn-doubling để tìm $s$ tốt nhất. Bó sóng này có chạm tới giới hạn của câu (b) không? (d) Với một electron thì câu (b) thay đổi thế nào?
:::

::: exercise exr:cmt-breathing (Ba ion đang thở) {level=2 kind=data}
Ba ion giống nhau dao động trong ba cái bẫy giống nhau. Vị trí trung bình của ion nào cũng đứng yên ở giữa bẫy. @fig:cmt-ex-breathing cho biết độ tản của vị trí thay đổi theo thời gian thế nào, tính theo đơn vị $x_0$. (a) Tần số của các bẫy là bao nhiêu? (b) Đọc độ tản nhỏ nhất và lớn nhất của ion A và ion B. Lúc $\Delta x$ nhỏ nhất thì độ tản của động lượng bằng bao nhiêu? (c) Lúc ấy ion nào nằm ở giới hạn $\hbar/2$? Nó có ở đó mọi lúc không? (d) Những ion nào ở trạng thái nén? (e) Tìm năng lượng trung bình của A và của B theo đơn vị $\hbar\omega$. (f) Đường của C nằm ngang. Ion này có thể ở trạng thái nào?
:::

::: figure fig:cmt-ex-breathing {fig=q2-06-ex-breathing width=1}
Độ tản của vị trí của ba ion, dùng cho @exr:cmt-breathing.
:::

## Không đổi hay thay đổi

::: exercise exr:cmt-which-constant (Cái gì được giữ nguyên?) {level=1 kind=computation}
Trong ba đại lượng năng lượng, động lượng và tính chẵn lẻ, đại lượng nào được bảo toàn? Tính chẵn lẻ ở đây ứng với cái gương đặt tại $x = 0$. (a) Một electron tự do. (b) Một ion trên lò xo có điểm giữa ở $x = 0$. (c) Một electron trong điện trường không đổi. (d) Một electron trong chiếc hộp từ $x = 0$ đến $x = a$. (e) Một electron trong hai cái giếng giống nhau ở $x = \pm b$. (f) Trong câu (b), ion ở mức $n = 3$. Lúc này những giá trị trung bình nào không đổi?
:::

::: exercise exr:cmt-wells-in-time (Ba cái giếng và một chiếc đồng hồ) {level=2 kind=data}
Lúc 0, một electron ngồi trong giếng trái của ba cái giếng ở @ex:cmt-three-wells. @fig:cmt-ex-wells vẽ xác suất của ba giếng. (a) Lúc nào electron chắc chắn ở trong giếng phải? (b) Trạng thái đầu là tổng của ba trạng thái trong @fig:cmt-three-wells. Tìm xác suất của ba năng lượng. (c) Các bậc giữa những năng lượng này bằng nhau. Từ thời gian ở câu (a), tìm độ lớn của một bậc theo electronvolt. (d) Cho $X$ bằng $-1$, 0 và $+1$ ở ba giếng. Đọc $\langle X\rangle$ và $\Delta X$ lúc $\qty{5}{ps}$. (e) Lúc này $\langle X\rangle$ tăng với nhịp $\pi/(\qty{10}{ps})$. Tìm $t_X$ và tích $\Delta E\,t_X$. (f) Trung bình của cái gương $\hat{M}$ lúc đầu bằng bao nhiêu, và lúc $\qty{7}{ps}$ bằng bao nhiêu?
:::

::: figure fig:cmt-ex-wells {fig=q2-06-ex-wells width=1}
Xác suất tìm thấy electron trong từng giếng, dùng cho @exr:cmt-wells-in-time.
:::

::: exercise exr:cmt-falling-packet (Một bó sóng hình dạng tuỳ ý đang rơi) {level=3 kind=derivation}
Một lực $F$ không đổi tác dụng lên một hạt, nên $\hat{H} = \hat{p}^2/2m - F\hat{x}$. (a) Hãy để cho các toán tử chuyển động. Chứng tỏ rằng $\hat{p}_t = \hat{p} + Ft$ và $\hat{x}_t = \hat{x} + \hat{p}\,t/m + Ft^2/2m$. (b) Chứng tỏ rằng với mọi bó sóng, $\Delta x_t$ không phụ thuộc vào lực. (c) Chứng tỏ rằng
$$ (\Delta x_t)^2 = (\Delta x)^2 + \frac{2t}{m}\,K + \Bigl(\frac{\Delta p\,t}{m}\Bigr)^2 , \qquad K = \tfrac12\langle\hat{x}\hat{p} + \hat{p}\hat{x}\rangle - \langle x\rangle\langle p\rangle . $$
(d) Nếu $K$ âm thì điều gì xảy ra với bó sóng? Khi ấy lúc nào nó hẹp nhất? (e) Một neutron rơi trong $\qty{1.0}{s}$. Lúc đầu, độ cao của nó có độ tản $\qty{10}{\micro m}$. Lúc cuối, độ tản nhỏ nhất có thể là bao nhiêu? Nó đã rơi được bao xa?
:::

## Năng lượng và thời gian

::: exercise exr:cmt-widths (Thời gian sống và độ rộng) {level=1 kind=computation}
Dùng $\Gamma = \hbar/\tau$. (a) Hạt $\Delta(1232)$ có độ rộng $\qty{117}{MeV}$ [@navas2024]. Nó sống được bao lâu? Trong thời gian ấy, ánh sáng đi được bao xa? (b) Một muon sống $\qty{2.2}{\micro s}$. Năng lượng nghỉ $\qty{105.7}{MeV}$ của nó có độ rộng bao nhiêu? (c) Mức 2s của hiđrô sống $\qty{0.12}{s}$, vì nó chỉ có thể phân rã bằng cách phát hai photon. Tính độ rộng của nó theo hertz. (d) Trong ba trường hợp, trường hợp nào bạn sẽ đo thời gian sống bằng đồng hồ, trường hợp nào bạn sẽ đo độ rộng?
:::

::: exercise exr:cmt-line-shape (Hai vạch phổ rộng bằng nhau) {level=2 kind=data}
@fig:cmt-ex-line vẽ hai vạch phổ cao bằng nhau và rộng bằng nhau. Một vạch là của những nguyên tử đứng yên. Vạch kia là của một chất khí ấm gồm những nguyên tử sống lâu, và ở đó bề rộng do chuyển động của các nguyên tử gây ra. (a) Đọc bề rộng ở nửa chiều cao. (b) Đọc cả hai vạch ở chỗ cách điểm giữa $\qty{3}{MHz}$. Vạch nào là của các nguyên tử đứng yên? (c) Tìm thời gian sống của những nguyên tử này. (d) Với vạch @eq:cmt-line, trung bình của bình phương $E - E_0$ trong một cửa sổ từ $-W$ đến $+W$ vào khoảng $\Gamma W/\pi$. Ở đây $W$ phải lớn hơn $\Gamma$ nhiều. Điều này nói gì về độ lệch chuẩn? (e) Từ vạch kia, bạn có tìm được thời gian sống của các nguyên tử trong chất khí ấm không?
:::

::: figure fig:cmt-ex-line {fig=q2-06-ex-line width=1}
Hai vạch phổ, dùng cho @exr:cmt-line-shape. Tần số được tính từ điểm giữa của các vạch.
:::

::: exercise exr:cmt-speed-limit (Tốc độ tối đa của mọi trạng thái) {level=3 kind=derivation}
Một trạng thái có thể trở thành một trạng thái khác nhanh đến đâu? Gọi $P(t)$ là xác suất để bạn tìm lại trạng thái ban đầu. (a) $P$ là giá trị trung bình của phép chiếu $\hat{A} = \lvert\psi(0)\rangle\langle\psi(0)\rvert$. Chứng tỏ rằng $\Delta A = \sqrt{P(1 - P)}$. (b) Chứng tỏ rằng $|\mathrm{d}P/\mathrm{d}t| \le (2\,\Delta E/\hbar)\sqrt{P(1 - P)}$. (c) Viết $P = \cos^2\varphi$, rồi suy ra rằng $\varphi$ không thể tăng nhanh hơn $\Delta E/\hbar$. Đó là đường đứt nét trong @fig:cmt-needs-time (b). (d) Ít nhất phải mất bao lâu để trạng thái trở nên vuông góc với trạng thái ban đầu? (e) So sánh với nguyên tử nitơ, và với electron của @exr:cmt-wells-in-time. (f) Một máy tính lật một bit với $\Delta E = \qty{1.0}{eV}$. Trong một giây, nó làm được việc này nhiều nhất bao nhiêu lần?
:::

::: exercise exr:cmt-loan (Câu chuyện về năng lượng đi vay) {level=2 kind=computation}
Nhiều quyển sách kể câu chuyện này: "Hai proton trao đổi một pion. Năng lượng nghỉ $\qty{140}{MeV}$ của nó được vay trong thời gian $\hbar/\Delta E$. Trong thời gian ấy nó không thể đi xa hơn ánh sáng, và đó là tầm của lực." (a) Tính tầm này. (b) Câu nào trong câu chuyện trái với @eq:cmt-rate? (c) Kể câu chuyện ấy cho một electron đi vào bức tường cao hơn năng lượng của nó $\qty{1.0}{eV}$. Lấy thời gian là $\hbar/(2\,\Delta E)$ và lấy tốc độ ứng với $\qty{1.0}{eV}$. Nó vào sâu đến đâu? (d) Bây giờ hãy dùng điều bạn biết từ Chương 3: trong tường, sóng giảm như $e^{-\kappa x}$. Tính $1/\kappa$. (e) Vì sao một câu chuyện sai lại cho độ dài đúng?
:::
