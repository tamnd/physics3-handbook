---
title: Lời giải
source: content/F2-measurement-and-uncertainty/09-straight-line-fit/solutions.md
source_hash: "6c62d908"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lsq-ready
1. $u(T^2) = 2T\,u(T) = 2 \times 2{,}00 \times 0{,}01 = \qty{0.04}{s^2}$.
2. Giá trị trung bình, $c = 3$. Tổng bằng $4 + 1 + 9 = 14$.
3. Các trọng số là 4 và 1, nên trung bình bằng $(4 \times 4{,}0 + 1 \times 5{,}0)/5 = 4{,}2$, với $u = 1/\sqrt{5} = 0{,}447$.
4. $u^2 = 4 + 9 - 10 = 3$, nên $u(x_1 + x_2) = \sqrt{3} = 1{,}73$.
:::

::: answer chk:lsq-linear-laws
1. Vẽ $h$ theo $t^2$. Hệ số góc bằng $g/2$, và tung độ gốc phải bằng không.
2. $u(T^2) = 2 \times 1{,}00 \times 0{,}004 = \qty{0.008}{s^2}$, độ bất định tương đối 0,8 phần trăm, gấp đôi của $T$.
3. $u(\ln R) = u(R)/R$ tăng từ $2/400 = 0{,}005$ lên $2/25 = 0{,}08$, gấp 16 lần.
:::

::: answer chk:lsq-least-squares
1. $\bar{x} = 1$ và $\bar{y} = 8/3$. Các tổng tính quanh trọng tâm là 3 và 2, nên $B = 1{,}5$ và $A = 8/3 - 1{,}5 = 7/6 = 1{,}1667$.
2. Tại $x = 1$, đường thẳng cho $7/6 + 3/2 = 8/3 = \bar{y}$. Các phần dư là $-1/6$, $+1/3$ và $-1/6$, có tổng bằng không.
3. Khi đó $\sum (x_i - \bar{x})^2 = 0$, nên @eq:lsq-b-centred chia cho không. Mọi đường thẳng qua trọng tâm đều có cùng $S$, và các điểm không chọn được hệ số góc.
:::

::: answer chk:lsq-weighted
1. Trọng số tỉ lệ với $1/u^2$, nên điểm có $u = 0{,}5$ có trọng số gấp 16 lần điểm kia.
2. Một thừa số chung $w$ nhân vào mọi tổng trong @eq:lsq-normal-w, và nó triệt tiêu. Còn lại chính là các phương trình của @eq:lsq-normal.
3. Không. $u$ của một điểm đến từ cách đo nó, không phải từ chỗ nó rơi vào. Chỉ tăng nó khi bạn gọi tên được nguyên nhân, chẳng hạn một lần đọc nhầm, như ở Chương 8.
:::

::: answer chk:lsq-parameter-uncertainty
1. Các trọng số bằng 100, nên $W = 400$, $\bar{x}_\mathrm{w} = 2{,}5$ và $S_{xx} = 500$. Khi đó $u(B) = 1/\sqrt{500} = 0{,}0447$, $u(A) = \sqrt{1/400 + 6{,}25/500} = 0{,}1225$, và $u(A, B) = -2{,}5/500 = -0{,}005$, nên $r(A, B) = -0{,}913$.
2. Với $u(B)$, đặt xa trọng tâm nhất mà định luật còn cho phép, vì thế làm $S_{xx}$ tăng nhiều nhất. Với $u(y_0)$ tại $x_0 = 2{,}5$, đặt ngay tại $x = 2{,}5$: điểm đó làm $W$ tăng và giữ trọng tâm ở $x_0$.
3. Theo @eq:lsq-u-ab, $u(A, B) = -\bar{x}_\mathrm{w}/S_{xx}$, và phép dời gốc làm $\bar{x}_\mathrm{w} = 0$.
:::

::: answer chk:lsq-residuals
1. Không. Cả sáu điểm nằm trong khoảng $\pm 2$, và dấu đổi ba lần, không có hình vòm hay xu hướng nào. Tổng bình phương của chúng là 3,11 với bốn bậc tự do.
2. $B\,u(x) = \qty{0.03}{V}$, nên $u_\mathrm{eff} = \sqrt{0{,}04^2 + 0{,}03^2} = \qty{0.05}{V}$. Điều kiện không thỏa: $B\,u(x)$ bằng ba phần tư $u(y)$.
3. Phép khớp bị buộc chỉ có một tham số, nên không có thông tin nào dành cho tung độ gốc. Nhưng mô hình của nó sai, và $u$ nhỏ của nó mô tả một hệ số góc sai.
:::

::: answer chk:lsq-millikan
1. $P_\mathrm{s} = -A_1/B_1$ phụ thuộc cả hai tham số. Các số đọc nằm xa $P = 0$, nên sai số của $A_1$ và $B_1$ tương quan gần như hoàn toàn và phần lớn triệt tiêu trong tỉ số. Bỏ hiệp phương sai, $u(P_\mathrm{s})$ ra lớn gấp 10 đến 20 lần với các vạch đầu.
2. Vạch 2535 Å, với $u(P_\mathrm{s}) = \qty{0.034}{V}$, lớn nhất trong sáu vạch. Nó nhận 4,5 phần trăm trọng số.
3. Không. Nó cho thấy chương trình tính đúng các công thức. Đồ thị phần dư và $\chi^2$ của chính dữ liệu của bạn mới kiểm tra mô hình.
:::

## Đường thẳng và bình phương tối thiểu

::: answer exr:lsq-predict-check
(a) Tại trọng tâm có trọng số, $L = \qty{0.737}{m}$, nơi $u(y_0) = \qty{0.00289}{s^2}$; nó bằng $\qty{0.00605}{s^2}$ tại $L = 0$ và $\qty{0.00622}{s^2}$ tại 1,5 m. (b) Giảm 2,3 phần trăm. (c) Phép kiểm tra $A$ so với không, cùng đồ thị phần dư.
:::

::: solution exr:lsq-predict-check
(a) Theo @eq:lsq-band, $u^2(y_0) = 1/W + (x_0 - \bar{x}_\mathrm{w})^2/S_{xx}$ nhỏ nhất tại $x_0 = \bar{x}_\mathrm{w} = \qty{0.737}{m}$, nơi $u = 1/\sqrt{W} = \qty{0.00289}{s^2}$. Các chiều dài ngắn có trọng số lớn nhất, nên trọng tâm nằm bên trái điểm giữa 0,9 m. (b) Mười tám điểm vẫn có trung bình ở 0,9 m, nên $S_{xx}$ tăng từ 1,008 lên 1,055. Khi đó $u(B)$ giảm theo thừa số $\sqrt{1{,}008/1{,}055} = 0{,}977$, chỉ 2,3 phần trăm. (c) Phép khớp tự do cho $A = \qty{0.3268}{s^2}$ với $u = \qty{0.0060}{s^2}$, cách không 54 lần $u$ của nó. Buộc nó bằng không là sai, và @ex:lsq-origin cho thấy hậu quả.
:::

::: answer exr:lsq-linearize
(a) $\ln R$ theo $t$: $A = \ln R_0$, $B = -\lambda$. (b) $1/d_\mathrm{i}$ theo $1/d_\mathrm{o}$: $A = 1/f$, $B = -1$. (c) $T^2$ theo $m$: $B = 4\pi^2/k$, $A = 4\pi^2 m_\mathrm{s}/k$. (d) $\qty{0.022}{m^{-1}}$.
:::

::: solution exr:lsq-linearize
(a) Lấy logarit: $\ln R = \ln R_0 - \lambda t$. (b) $1/d_\mathrm{i} = 1/f - 1/d_\mathrm{o}$, một đường thẳng có hệ số góc $-1$; tung độ gốc của nó cho $f$. (c) Bình phương lên: $T^2 = (4\pi^2/k)\,m + 4\pi^2 m_\mathrm{s}/k$, nên $k = 4\pi^2/B$ và $m_\mathrm{s} = A/B$. (d) $u(1/d) = u(d)/d^2 = 0{,}002/0{,}09 = \qty{0.0222}{m^{-1}}$, độ bất định tương đối 0,67 phần trăm, bằng của $d$.
:::

::: answer exr:lsq-normal-derive
(a) Chia phương trình chuẩn thứ nhất cho $n$: $\bar{y} = A + B\bar{x}$. (b) @eq:lsq-b-centred. (c) Phương trình chuẩn thứ nhất nói $\sum d_i = 0$, và phương trình thứ hai nói $\sum x_i d_i = 0$.
:::

::: solution exr:lsq-normal-derive
(a) Phương trình thứ nhất của @eq:lsq-normal là $\sum y_i = nA + B\sum x_i$. Chia cho $n$, nó thành $\bar{y} = A + B\bar{x}$, nên trọng tâm nằm trên đường thẳng. (b) Thay $A = \bar{y} - B\bar{x}$ vào $\sum_i x_i (y_i - A - Bx_i) = 0$: $\sum_i x_i \left[(y_i - \bar{y}) - B(x_i - \bar{x})\right] = 0$. Vì $\sum_i (y_i - \bar{y}) = 0$ và $\sum_i (x_i - \bar{x}) = 0$, bạn có thể thay $x_i$ đứng đầu bằng $x_i - \bar{x}$, và suy ra $B$. (c) Hai phương trình chuẩn là $\partial S/\partial A = -2\sum d_i = 0$ và $\partial S/\partial B = -2\sum x_i d_i = 0$.
:::

::: answer exr:lsq-origin-derive
(a) $B = \sum w_i x_i y_i / \sum w_i x_i^2$. (b) $u(B) = (\sum w_i x_i^2)^{-1/2}$. (c) $\sum w_i x_i^2 = S_{xx} + W\bar{x}_\mathrm{w}^2 \ge S_{xx}$.
:::

::: solution exr:lsq-origin-derive
(a) $\mathrm{d}\chi^2/\mathrm{d}B = -2\sum_i w_i x_i (y_i - Bx_i) = 0$ cho @eq:lsq-origin. (b) $B = \sum_i c_i y_i$ với $c_i = w_i x_i / \sum_k w_k x_k^2$. Khi đó $u^2(B) = \sum_i c_i^2/w_i = \sum_i w_i x_i^2 / (\sum_k w_k x_k^2)^2 = 1/\sum_k w_k x_k^2$. (c) Viết $x_i = (x_i - \bar{x}_\mathrm{w}) + \bar{x}_\mathrm{w}$; số hạng chéo biến mất, nên tổng vượt $S_{xx}$ một lượng $W\bar{x}_\mathrm{w}^2$, và $u(B)$ của đường thẳng bị buộc nhỏ hơn. $u$ đó chỉ đúng khi tung độ gốc thật bằng không. Nếu không, hệ số góc bị buộc sai nhiều hơn hẳn $u$ của nó, như với con lắc.
:::

## Phép khớp có trọng số

::: answer exr:lsq-ohm
(a) $R = \qty{47.20}{\Omega}$ với $u = \qty{0.32}{\Omega}$. (b) $A = \qty{-0.0028}{V}$ với $u = \qty{0.0105}{V}$; có. (c) $\chi^2 = 6{,}53$ với 3 bậc tự do. (d) Không: $u_\mathrm{eff}$ chỉ tăng 2,7 phần trăm.
:::

::: solution exr:lsq-ohm
(a) Mọi trọng số đều bằng $1/0{,}010^2 = \qty{10000}{V^{-2}}$, nên $W = 50000$ và $\bar{I} = \qty{0.030}{A}$. Các tổng tính quanh trọng tâm cho $S_{xx} = \qty{10}{A^2 V^{-2}}$ và $B = 0{,}0472/0{,}001 = \qty{47.2}{\Omega}$, với $u(B) = 1/\sqrt{10} = \qty{0.316}{\Omega}$. (b) $A = 1{,}4132 - 47{,}2 \times 0{,}030 = \qty{-0.0028}{V}$ và $u^2(A) = 1/50000 + 0{,}0009/10$, nên $u(A) = \qty{0.0105}{V}$. $A$ cách không $-0{,}27$ lần $u$ của nó, nên tương thích với không. (c) Tổng 6,53 lớn hơn 3, giá trị kì vọng trung bình, nhưng Chương 10 cho thấy một tổng như vậy không hiếm. (d) $B\,u(I) = 47{,}2 \times 0{,}00005 = \qty{0.00236}{V}$, nên $u_\mathrm{eff} = \sqrt{0{,}010^2 + 0{,}00236^2} = \qty{0.01027}{V}$. Mọi trọng số thay đổi cùng một thừa số, nên $R$ giữ nguyên và $u$ của nó tăng 2,7 phần trăm.
:::

::: answer exr:lsq-cooling
(a) $\tau = \qty{15.083}{min}$ với $u = \qty{0.087}{min}$, và $\theta_0 = 49{,}8$ K. (b) $\tau = \qty{15.022}{min}$, thấp hơn 0,7 lần $u$. (c) Các điểm đầu, nơi $\theta$ lớn nhất.
:::

::: solution exr:lsq-cooling
(a) Độ chênh đi từ 49,6 K xuống 13,0 K, và $u(\ln\theta) = 0{,}2/\theta$ đi từ 0,0040 đến 0,0154. Phép khớp có trọng số cho $B = -1/\tau$, nên $\tau = -1/B = \qty{15.083}{min}$ và $u(\tau) = u(B)/B^2 = \qty{0.087}{min}$. Khi đó $\theta_0 = e^A = 49{,}79$ K. Phép khớp có $\chi^2 = 9{,}63$ với 9 bậc tự do, nên đạt. (b) Trọng số bằng nhau cho $\tau = \qty{15.022}{min}$. Ở đây chênh lệch nhỏ, nhưng trọng số bằng nhau để các điểm cuối, kém chắc chắn nhất, được tính ngang với các điểm đầu. (c) Trọng số tỉ lệ với $\theta^2$, nên điểm đầu tiên có trọng số gấp $(49{,}6/13{,}0)^2 = 14{,}6$ lần điểm cuối.
:::

::: answer exr:lsq-centring
(a) Đường thẳng sau khi dời gốc về trọng tâm đi qua $(0, \bar{y})$. (b) $u(A') = \qty{0.627}{mm}$. (c) $u(A) = \qty{1.471}{mm}$, như trước.
:::

::: solution exr:lsq-centring
(a) Khi $m'$ được đo từ $\bar{m}$, đường thẳng qua trọng tâm cắt $m' = 0$ tại $\bar{y} = \qty{0.3972}{m}$, và $u(A', B) = -\bar{x}'s^2/S_{xx} = 0$ vì $\bar{x}' = 0$. (b) $u(A') = s/\sqrt{n} = 1{,}402/\sqrt{5} = \qty{0.627}{mm}$. (c) $A = A' - B\bar{m}$, với $A'$ và $B$ độc lập, nên $u^2(A) = 0{,}627^2 + (0{,}300 \times 4{,}435)^2 = 0{,}393 + 1{,}770$ mm², và $u(A) = \qty{1.471}{mm}$.
:::

::: answer exr:lsq-design
(a) Cách bố trí trải đều có $u(B)$ gấp 1,46 lần cách bố trí dồn ở hai đầu. (b) Chỉ các điểm trải ra mới cho thấy được định luật là một đường thẳng.
:::

::: solution exr:lsq-design
(a) Với cùng một $u$, $u(B) \propto 1/\sqrt{S_{xx}}$. Cách trải đều có $S_{xx} = 2(0{,}6^2 + 0{,}36^2 + 0{,}12^2) = \qty{1.008}{m^2}$, còn cách dồn ở hai đầu có $6 \times 0{,}6^2 = \qty{2.16}{m^2}$. Tỉ số là $\sqrt{2{,}16/1{,}008} = 1{,}46$. (b) Hai cụm điểm khớp với mọi đường cong cũng tốt như với đường thẳng, nên phần dư của chúng không kiểm tra được mô hình. Các điểm nằm giữa hai đầu có thể cho thấy một đường cong mà đường thẳng không theo được. Một số hạng trơn như kích thước của điện thoại ở @exr:lsq-phone-size vẫn ẩn vào đường thẳng ngay cả khi đó, nên hãy hiệu chính nó trước khi khớp.
:::

## Phần dư và mô hình

::: answer exr:lsq-residual-plots
(a) Không có gì sai. (b) Mô hình sai. (c) $u$ của các điểm bên phải quá nhỏ. (d) Cần xem lại một điểm.
:::

::: solution exr:lsq-residual-plots
(a) Độ tản ngẫu nhiên trong khoảng $\pm 2$ chính là điều một mô hình đúng với $u$ đúng sinh ra. (b) Hình chữ U nói rằng dữ liệu cong còn đường thẳng thì không; hãy thử một cách tuyến tính hóa khác, như với $T$ theo $L$. (c) Hình phễu nói rằng $u$ tăng theo $x$; hãy tìm nguyên nhân, và cho mỗi điểm $u$ riêng của nó. (d) Một điểm ở $+6$ hiếm đến mức không thể là ngẫu nhiên. Hãy xem lại ghi chép của nó để tìm nguyên nhân; chỉ bỏ nó khi tìm thấy nguyên nhân, và dù thế nào cũng phải báo cáo.
:::

::: answer exr:lsq-eye
(a) Gần $B = 0{,}8$ và $A = 1{,}4$, tùy người đọc. (b) $A = 1{,}45 \pm 0{,}31$ và $B = 0{,}779 \pm 0{,}062$. (c) Với phần lớn người đọc, trong vòng một $u(B)$.
:::

::: solution exr:lsq-eye
(b) Với các trọng số bằng nhau $1/0{,}40^2$, phép khớp cho $A = 1{,}449$ với $u = 0{,}312$, $B = 0{,}7786$ với $u = 0{,}0617$, và $\chi^2 = 9{,}74$ với 6 bậc tự do. Các điểm được tạo từ đường thẳng $1{,}20 + 0{,}85x$, cách cả hai giá trị trong khoảng $1{,}2\,u$. (c) Với các điểm sạch, một đường kẻ bằng mắt thường gần đến mức này, nhưng nó không có $u$, và hai người đọc kẻ ra hai đường.
:::

::: answer exr:lsq-effective-variance
(a) $u^2(d_i) = u^2(y_i) + B^2 u^2(x_i)$. (b) $u_\mathrm{eff} = \qty{0.00550}{s^2}$, cao hơn $u(T^2)$ 7,4 phần trăm. (c) Sai số của nó như nhau ở mọi điểm.
:::

::: solution exr:lsq-effective-variance
(a) Hệ số nhạy của $d_i$ là $+1$ theo $y_i$ và $-B$ theo $x_i$, và các sai số độc lập. (b) $B\,u(L) = 4{,}022 \times 0{,}0005 = \qty{0.00201}{s^2}$, nên $u_\mathrm{eff} = \sqrt{0{,}00512^2 + 0{,}00201^2} = \qty{0.00550}{s^2}$. (c) Một sai số chung cho mọi điểm thì không độc lập. Thước dây ngắn đi 1 mm làm mọi $L$ dịch 1 mm; phép khớp hấp thụ nó vào $c$, và $g$ không đổi.
:::

::: answer exr:lsq-phone-size
(a) $r_\mathrm{g} = \qty{0.0510}{m}$. (b) Khoảng $\qty{0.0276}{s^2}$ tại 0,380 m và $\qty{0.0066}{s^2}$ tại 1,580 m. (c) Điểm ngắn nhất nhô lên 5,0 lần $u_\mathrm{eff}$ của nó, nhưng không phần dư nào dịch đi quá 0,55 lần $u_\mathrm{eff}$ của nó. Phép khớp giấu số hạng này trong $A$ và $B$. (d) Trừ $(4\pi^2/g)\,r_\mathrm{g}^2/\ell$ khỏi mỗi $T^2$ trước khi khớp, với $\ell = L + c$.
:::

::: solution exr:lsq-phone-size
(a) $r_\mathrm{g}^2 = (0{,}160^2 + 0{,}075^2)/12 = \qty{0.002602}{m^2}$, nên $r_\mathrm{g} = \qty{0.0510}{m}$. (b) Với $g = \qty{9.81}{m/s^2}$, số hạng thêm ở chiều dài ngắn nhất là $(4\pi^2/g)\,r_\mathrm{g}^2/\ell = 39{,}478 \times 0{,}002602/(9{,}81 \times 0{,}380) = \qty{0.0276}{s^2}$. Tại 1,580 m, nó bằng $\qty{0.0066}{s^2}$. (c) Tỉ số $0{,}0276/0{,}0055$ bằng 5,0, nên điểm ngắn nhất sẽ nằm cao hơn đường thẳng cũ năm lần độ bất định chuẩn. Nhưng số hạng này giảm trơn theo $\ell$, và một đường thẳng theo được phần lớn của nó. Hãy cộng nó vào sáu giá trị $T^2$ của bài thực hành và khớp lại với cùng các trọng số. Khi đó $g$ tăng $\qty{0.045}{m/s^2}$, gấp 2,5 lần $u(g)$, và $c$ tăng 7,9 mm. Không phần dư nào dịch đi quá 0,55 lần $u_\mathrm{eff}$ của nó, nên đồ thị phần dư không thể cho thấy số hạng này. (d) Trừ $(4\pi^2/g)\,r_\mathrm{g}^2/\ell$ khỏi mỗi $T^2$ trước khi khớp. Lấy $\ell = L + c$, với $c$ tìm được bằng cách đặt túi thăng bằng trên một chiếc bút chì, như ở Chương 5. Số hạng này nhỏ, nên dùng $g = \qty{9.81}{m/s^2}$ trong nó là đủ tốt. Tấm cứng cũng chỉ là một mô hình. Trên một sợi chỉ mềm, túi xoay nhiều hơn sợi chỉ một chút, và số hạng thật lớn hơn vài phần trăm: 0,0295 so với 0,0276 s² tại 0,380 m, và 0,0068 so với 0,0066 s² tại 1,580 m.
:::

::: hint exr:lsq-phone-size
$r_\mathrm{g}^2 = (0{,}160^2 + 0{,}075^2)/12 = \qty{0.00260}{m^2}$. Phần $T^2$ thêm vào là $(4\pi^2/g)\,r_\mathrm{g}^2/\ell$; nó vào khoảng $\qty{0.028}{s^2}$ tại 0,380 m. Với (c), hãy cộng số hạng này vào sáu giá trị $T^2$ của bài thực hành, khớp lại, rồi so sánh các phần dư.
:::

## Millikan, Norris và bài thực hành

::: answer exr:lsq-millikan-five
(a) $h/e = (4{,}159 \pm 0{,}051) \times 10^{-15}$ V s. (b) $(4{,}170 \pm 0{,}107) \times 10^{-15}$ V s. (c) $u$ của phép khớp không trọng số, tăng gấp đôi.
:::

::: solution exr:lsq-millikan-five
(a) Hệ số góc có trọng số hầu như không đổi, từ 4,1588 thành $4{,}1590 \times 10^{-15}$ V s, vì vạch 2535 Å chỉ có 4,5 phần trăm trọng số. $u$ của nó tăng từ 0,043 lên 0,051 vì các tần số giờ trải hẹp hơn. (b) Với trọng số bằng nhau, hệ số góc đi từ 4,171 thành $4{,}170 \times 10^{-15}$ V s, và $u$ tăng từ 0,057 lên 0,107. Vạch cuối tạo nên một phần ba khoảng trải của $\nu$, và trọng số bằng nhau tính đủ cho nó. (c) Cả hai hệ số góc vẫn nằm trong vòng một $u$ quanh giá trị chính xác $4{,}1357 \times 10^{-15}$ V s.
:::

::: answer exr:lsq-norris
(a) Các giá trị của @sec:lsq-millikan. (b) Từ 13,3 đến 14,4 chữ số với các công thức tính quanh trọng tâm. (c) Các tổng không tính quanh trọng tâm chỉ giữ được 8,9 chữ số của hệ số góc; phép khớp tính quanh trọng tâm giữ được 14,0.
:::

::: solution exr:lsq-norris
(a) $A = -0{,}262323073774$, $B = 1{,}00211681802045$, $u(A) = 0{,}232818234301$, $u(B) = 0{,}000429796848200$ và $s = 0{,}884796396144$. (b) Một chương trình tốt tái tạo mọi giá trị được chứng nhận đến ít nhất 13 chữ số. (c) Phép dịch cộng $10^6$ vào mọi $x$, nên $\sum x^2$ vào khoảng $3{,}6 \times 10^{13}$, và $n\sum x^2 - (\sum x)^2$ là hiệu nhỏ của hai số khổng lồ. Khoảng năm chữ số bị mất. Các tổng tính quanh trọng tâm không bao giờ tạo ra các số khổng lồ, nên chúng giữ được các chữ số.
:::

::: answer exr:lsq-seconds
(a) $L_\mathrm{s} = \qty{0.91318}{m}$. (b) $\qty{0.00081}{m}$ khi có hiệp phương sai và $\qty{0.00234}{m}$ khi không có. (c) $L_\mathrm{s}$ nằm giữa các điểm, xa $L = 0$.
:::

::: solution exr:lsq-seconds
(a) $L_\mathrm{s} = (4 - A)/B = (4 - 0{,}327035)/4{,}022173 = \qty{0.913179}{m}$. (b) Các hệ số nhạy là $-1/B$ theo $A$ và $-L_\mathrm{s}/B$ theo $B$, nên $u^2(L_\mathrm{s}) = [u^2(A) + L_\mathrm{s}^2 u^2(B) + 2L_\mathrm{s}\,u(A, B)]/B^2$. Ba số hạng bằng $4{,}104 \times 10^{-5}$, $4{,}728 \times 10^{-5}$ và $-7{,}765 \times 10^{-5}$ s⁴, còn lại $1{,}067 \times 10^{-5}$ s⁴. Vậy $u(L_\mathrm{s}) = \qty{0.00081}{m}$, và $\qty{0.00234}{m}$ khi bỏ số hạng cuối. (c) $A$ là giá trị của đường thẳng tại $L = 0$, xa các điểm. Sai số của nó chủ yếu là sai số của hệ số góc nhân với khoảng cách. Gần trọng tâm, hai sai số này triệt tiêu nhau, và chỉ hiệp phương sai biết điều đó.
:::

::: answer exr:lsq-lab-own
Các đáp số phụ thuộc vào số đọc của bạn. Một báo cáo tốt cho $g$ và $c$ cùng $u$ và $r(g, c)$, một đồ thị phần dư, và một dự đoán kèm $\zeta$.
:::

::: solution exr:lsq-lab-own
Làm theo @sec:lsq-pendulum-lengths-lab. Với sáu chiều dài, hãy chờ $u(g)$ vào khoảng $\qty{0.02}{m/s^2}$ và $r(g, c)$ vào khoảng $+0{,}9$. Hãy trừ số hạng kích thước của điện thoại trước khi khớp (@exr:lsq-phone-size), vì các phần dư sẽ không cho thấy nó. Dự đoán đạt nếu $\lvert\zeta\rvert \le 2$.
:::
