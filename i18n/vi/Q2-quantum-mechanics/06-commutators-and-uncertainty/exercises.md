---
title: Bài tập
source: content/Q2-quantum-mechanics/06-commutators-and-uncertainty/exercises.md
source_hash: "62e82620"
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
