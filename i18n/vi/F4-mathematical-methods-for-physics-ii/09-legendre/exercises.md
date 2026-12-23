---
title: Bài tập
source: content/F4-mathematical-methods-for-physics-ii/09-legendre/exercises.md
source_hash: "abc478e4"
translator: agent
reviewed_by: ""
---

## Phần mở đầu

::: exercise exr:lgd-predict-check {level=1 kind=computation}
Hãy quay lại @fig:lgd-predict và dự đoán của bạn. (a) Dùng @eq:lgd-ball-sigma để tìm điện trường ngay sát bên ngoài quả cầu kim loại tại P và tại Q, theo bội số của $E_0$. (b) Nước chảy qua một quả cầu với tốc độ ở xa là $U$ có vận tốc $\nabla\phi$, với $\phi = U\bigl(r + a^3/(2r^2)\bigr)\cos\theta$. Chứng tỏ rằng $\nabla^2\phi = 0$ và vận tốc không có thành phần xuyên tâm tại $r = a$. (c) Tìm tốc độ tại P và tại Q. (d) Vì sao hai đáp án đổi chỗ cho nhau?
:::

::: exercise exr:lgd-earth-ratio {level=1 kind=computation}
Một lưỡng cực đặt tại tâm Trái Đất cho từ trường $B = B_0\sqrt{1 + 3\cos^2\theta}$ trên mặt đất, với $\theta$ đo từ trục lưỡng cực. (a) Chứng tỏ rằng từ trường tại hai cực của lưỡng cực gấp đôi từ trường trên xích đạo của nó. (b) Với $B_0 = \qty{29.733}{\mu T}$, phần bậc 1 của mô hình năm 2025, tìm từ trường yếu nhất và mạnh nhất của lưỡng cực. (c) Toàn bộ mô hình trải từ \qty{22.094}{\mu T} tới \qty{66.644}{\mu T}. Tìm tỉ số của hai giá trị này, và mỗi đầu lệch khỏi lưỡng cực bao nhiêu phần trăm. (d) Lưỡng cực sai nhiều hơn ở đầu nào?
:::

## Phương trình Laplace trong tọa độ cầu

::: exercise exr:lgd-cartesian {level=1 kind=computation}
(a) Viết $r^3P_3(\cos\theta)$ theo $x$, $y$ và $z$. (b) Chứng tỏ rằng toán tử Laplace của nó bằng không. (c) Chứng tỏ rằng $\cos\theta/r^2 = -\partial(1/r)/\partial z$, rồi dùng đẳng thức này giải thích vì sao thế lưỡng cực thỏa mãn phương trình Laplace ở mọi nơi ngoài tâm.
:::

::: exercise exr:lgd-shell {level=2 kind=computation}
Một vỏ cầu mỏng bán kính $a = \qty{10}{cm}$ giữ điện thế $V_0\cos^2\theta$ trên mặt, với $V_0 = \qty{10}{V}$, và ngoài vỏ không có điện tích (@fig:lgd-exr-shell). (a) Viết $\cos^2\theta$ thành tổng của $P_0$ và $P_2$. (b) Tìm điện thế bên trong và bên ngoài. (c) Tìm mật độ điện tích trên vỏ từ bước nhảy của $E_r$, cùng giá trị của nó tại một cực và trên xích đạo. (d) Tìm tổng điện tích trên vỏ, rồi đối chiếu với điện thế ở xa.
:::

::: figure fig:lgd-exr-shell {fig=f4-09-exr-shell width=0.8}
Vỏ cầu của @exr:lgd-shell, mang điện thế $V_0\cos^2\theta$, trong mặt phẳng chứa trục. Bên trong, các đường đẳng thế là của $\tfrac{1}{3}V_0 + \tfrac{2}{3}V_0(r/a)^2P_2$; bên ngoài, chúng rời vỏ và uốn ngược về trục, và chỉ ở thật xa, ngoài khung hình, đơn cực $\tfrac{1}{3}V_0\,a/r$ mới làm chúng tròn lại. Các giá trị tính theo vôn.
:::

::: exercise exr:lgd-non-integer {level=3 kind=derivation}
Bài này cho thấy vì sao @eq:lgd-eigen chỉ cho phép $\ell$ nguyên. (a) Đặt $u = (1 - x)/2$, chạy từ $0$ tại cực bắc tới $1$ tại cực nam, và chứng tỏ rằng phương trình góc của @eq:lgd-separated với $\lambda = \nu(\nu + 1)$ trở thành $u(1 - u)\Theta'' + (1 - 2u)\Theta' + \nu(\nu + 1)\Theta = 0$. (b) Thử $\Theta = \sum a_k u^k$ với $a_0 = 1$, và chứng tỏ rằng $a_{k+1}/a_k = (k - \nu)(k + \nu + 1)/(k + 1)^2$. (c) Chứng tỏ rằng chuỗi dừng lại thành đa thức chỉ khi $\nu$ là số nguyên. Kiểm tra rằng $\nu = 2$ cho $P_2$. (d) Với $\nu = 2{,}2$, tìm $a_1$ tới $a_4$. Chứng tỏ rằng khi $k$ lớn tỉ số gần bằng $1 - 1/k$, nên $a_k$ chỉ giảm như $1/k$. Chuỗi ra sao tại $u = 1$?
:::

## Các đa thức Legendre

::: exercise exr:lgd-rodrigues {level=1 kind=computation}
(a) Tìm $P_3$ từ @eq:lgd-rodrigues. (b) Tìm $P_4$ từ @eq:lgd-recurrence với $\ell = 3$, và kiểm tra rằng $P_4(1) = 1$. (c) Kiểm tra $\int_{-1}^{1}P_2^2\,\mathrm{d}x = 2/5$ bằng cách tính tích phân trực tiếp.
:::

::: exercise exr:lgd-generating-check {level=2 kind=derivation}
Dùng hàm sinh của @eq:lgd-generating. (a) Đặt $x = -1$ và chứng tỏ rằng $P_\ell(-1) = (-1)^\ell$. (b) Đặt $x = 0$, khai triển $(1 + t^2)^{-1/2}$, rồi tìm $P_2(0)$, $P_4(0)$ và $P_6(0)$. Vì sao các $P_\ell(0)$ với $\ell$ lẻ bằng không? (c) Lấy đạo hàm theo $x$, đặt $x = 1$, và chứng tỏ rằng $P_\ell'(1) = \ell(\ell + 1)/2$.
:::

::: exercise exr:lgd-abs {level=2 kind=computation}
Một mặt cầu giữ điện thế $V_0\,|\cos\theta|$: bằng $V_0$ tại hai cực và $0$ trên xích đạo (@fig:lgd-exr-abs). (a) Vì sao chỉ có các $\ell$ chẵn? (b) Dùng @eq:lgd-coefficients để tìm $c_0$, $c_2$ và $c_4$ cho $f = |x|$. (c) Dùng @eq:lgd-parseval để tìm phần bình phương trung bình của $f$ mà các tổng tới $\ell = 0$, $2$ và $4$ bỏ sót. (d) So sánh với hàm bậc thang của @ex:lgd-step. Vì sao các trọng số ở đây giảm nhanh hơn?
:::

::: figure fig:lgd-exr-abs {fig=f4-09-exr-abs width=1}
Hình $|x|$ của @exr:lgd-abs (nét đứt) và các tổng của nó tới $\ell = 0$, $2$ và $4$, tổng cuối màu nhấn, theo $x = \cos\theta$. Tổng tới $\ell = 4$ bám sát ở mọi nơi trừ chỗ gãy tại xích đạo.
:::

## Các đa cực

::: exercise exr:lgd-axis-charges {level=1 kind=computation}
Một điện tích $q$ nằm tại $z = d$ và một điện tích $-q$ tại $z = -d$. (a) Tìm $Q_0$ tới $Q_3$ của @eq:lgd-axial-moments. Những mômen nào triệt tiêu, và vì sao? (b) Trên trục tại $r = 3d$, tìm điện thế theo đơn vị $kq/d$: giá trị chính xác, giá trị chỉ từ lưỡng cực, và giá trị khi cộng thêm bát cực. (c) Cả ba cho kết quả gì trên xích đạo?
:::

::: exercise exr:lgd-magnet-phone {level=2 kind=computation}
Điện thoại có một chip từ kế đọc từ trường theo ba trục. Một thanh nam châm nhỏ có mômen lưỡng cực $m = \qty{0.1}{A.m^2}$ nằm trên một trục của chip, với mômen dọc theo trục đó. Trên trục, lưỡng cực cho $B = \mu_0 m/(2\pi r^3)$, với $r$ đo từ nam châm tới chip, không phải tới giữa điện thoại. (a) Tìm $B$ tại \qty{10}{cm}, \qty{15}{cm}, \qty{20}{cm} và \qty{30}{cm}. (b) Chip cũng đọc từ trường Trái Đất, khoảng \qty{46}{\mu T} ở Hà Nội, cùng một độ lệch cố định do chính các linh kiện của điện thoại. Làm sao loại bỏ cả hai? (c) Trên đồ thị log-log, các số đọc có hệ số góc bao nhiêu, và làm sao tìm $m$ từ đồ thị? (d) Coi nam châm là hai cực cách nhau \qty{2}{cm}. Khi đó từ trường trên trục bằng giá trị lưỡng cực nhân với $(1 - \ell_\mathrm{m}^2/(4r^2))^{-2}$, với $\ell_\mathrm{m} = \qty{2}{cm}$. Gần hơn khoảng cách nào thì từ trường vượt giá trị lưỡng cực hơn \qty{5}{\%} (@fig:lgd-exr-magnet)?
:::

::: figure fig:lgd-exr-magnet {fig=f4-09-exr-magnet width=1}
Nam châm của @exr:lgd-magnet-phone trên trục của chip, trên thang logarit. Từ trường lưỡng cực (màu nhấn) giảm với hệ số góc $-3$ qua bốn khoảng cách của câu (a), vẽ bằng chấm. Mô hình hai cực cách nhau \qty{2}{cm} (nét đứt) vượt lên trên nó ở khoảng cách ngắn. Từ trường Trái Đất ở Hà Nội, \qty{46}{\mu T} (đường mảnh), lớn hơn từ trường của nam châm khi xa hơn khoảng \qty{7.6}{cm}.
:::

## Quả cầu trong điện trường

::: exercise exr:lgd-sphere-charge {level=2 kind=computation}
Quả cầu của @ex:lgd-ball, bán kính \qty{5}{cm} trong điện trường \qty{100}{V/m}, nay mang điện tích $Q$. (a) Cộng điện thế của $Q$ vào @eq:lgd-ball và tìm $\sigma(\theta)$. (b) Tìm $Q$ nhỏ nhất để $\sigma$ không âm ở bất kì đâu. (c) Không khí bị đánh thủng ở khoảng \qty{3}{MV/m}. Điện trường bên ngoài phải mạnh bao nhiêu thì quả cầu không mang điện mới phóng tia lửa, và vì sao tia lửa xuất hiện ở P trước?
:::

::: exercise exr:lgd-image-force {level=3 kind=computation}
Quả cầu nối đất của @ex:lgd-image hút điện tích $q$. (a) Tìm lực bằng điện tích ảnh, rồi so sánh với cách đoán đặt ảnh $-qa/d$ tại tâm. (b) Chứng tỏ rằng ở xa cả hai đều tỉ lệ với $1/d^3$. (c) Nay cho quả cầu cách điện và trung hòa. Tìm lực, và cho biết lực giảm thế nào ở xa (@fig:lgd-exr-force).
:::

::: figure fig:lgd-exr-force {fig=f4-09-exr-force width=1}
Lực hút của quả cầu bán kính \qty{5}{cm} lên điện tích \qty{1}{nC} cách tâm khoảng $d$, trên thang logarit, như trong @exr:lgd-image-force. Quả cầu nối đất (màu nhấn) và quả cầu cách điện trung hòa (nét đứt). Ở xa chúng giảm như $1/d^3$ và $1/d^5$ (đường mảnh). Gần quả cầu cả hai tăng không giới hạn.
:::
