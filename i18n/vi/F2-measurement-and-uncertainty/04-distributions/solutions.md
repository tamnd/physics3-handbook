---
title: Lời giải
source: content/F2-measurement-and-uncertainty/04-distributions/solutions.md
source_hash: "5833f207"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dis-ready
1. Nửa độ rộng là 0,5 g, và độ bất định chuẩn là $\qty{0.5}{g}/\sqrt{3} = \qty{0.29}{g}$.
2. $0{,}012/\sqrt{10} = 0{,}0038$.
3. $\sqrt{3^2 + 4^2} = 5$.
4. $e^{-2} = 0{,}1353$, $4! = 24$, và $16 \times 0{,}1353/24 = 0{,}0902$.
5. Diện tích bằng $x^2$ tại cận trên: 1 từ 0 đến 1, và $1/4$ từ 0 đến $1/2$.
:::

## Mật độ và phân bố Gauss

::: answer exr:dis-predict-check
(a) Dự kiến 0,91; có ít nhất một với xác suất 0,61. (b) 20, với các sự kiện độc lập ở một tốc độ ổn định, được đếm trực tiếp. (c) Gần một hình chuông. (d) Không: các số đếm có giá trị trung bình nhỏ, và các tổng có một sai số áp đảo hoặc một sai số đuôi nặng.
:::

::: solution exr:dis-predict-check
(a) Một số đọc nằm ngoài $2\sigma$ với xác suất 0,0455, nên trung bình 20 số đọc chứa 0,91 số đọc như thế, và có ít nhất một với xác suất $1 - 0{,}9545^{20} = 0{,}606$ (@ex:dis-two-sigma). (b) $u(N) = \sqrt{400} = 20$ theo @eq:dis-sqrt-n, nếu các sự kiện độc lập ở một tốc độ ổn định và ống đếm không bỏ lỡ cũng không nhân tỉ lệ chúng. (c) Các phương sai cộng lại thành $10a^2/3$, và theo định lí giới hạn trung tâm, hình dạng gần với một phân bố Gauss; ba số hạng đã gần rồi (@fig:dis-uniform-sums). (d) Không. Số đếm mỗi giây của một phông yếu, với giá trị trung bình dưới 1, vẫn lệch dù bạn đếm bao nhiêu khoảng thời gian (@fig:dis-opening). Một tổng có một sai số chữ nhật áp đảo giữ một đỉnh phẳng, và các giá trị trung bình của các số đọc Cauchy không bao giờ thành một hình chuông (@fig:dis-no-bell).
:::

::: answer exr:dis-bins
(a) 0,25, 0, 2,00, 5,50, 6,25, 3,50, 4,00, 2,50, 0,75 và 0,25 trên giây; tổng các diện tích bằng 1. (b) 1,8004 s so với 1,7983 s. (c) Khoảng 4.
:::

::: solution exr:dis-bins
(a) Theo @eq:dis-density-estimate, $\hat{f}_j = n_j/(100 \times \qty{0.04}{s})$, nên mỗi số đếm được chia cho 4 s. Các diện tích $\hat{f}_j \times \qty{0.04}{s}$ là các số đếm chia cho 100, và các số đếm có tổng bằng 100. (b) Với các tâm 1,62 s, 1,66 s, và cứ thế, $\sum_j x_j n_j/100 = \qty{1.8004}{s}$. Biểu đồ tần số dời mỗi số đọc về tâm khoảng của nó, tới 0,02 s, và các dịch chuyển này không triệt tiêu nhau chính xác. (c) Một số đếm trong một khoảng gần với một số đếm Poisson, nên nó tản ra khoảng $\sqrt{16} = 4$, một phần tư chính nó.
:::

::: answer exr:dis-fractions
(a) 0,0062. (b) 0,819. (c) 3,1; một số đếm 6 nằm trên 1,6 độ lệch chuẩn, không phải một điều quá bất ngờ.
:::

::: solution exr:dis-fractions
(a) $z = (20{,}50 - 20{,}00)/0{,}20 = 2{,}5$, và phân bố Gauss để lại $0{,}0062$ ở trên giá trị đó. (b) Từ $z = -1$ đến $z = 2$: $0{,}34134 + 0{,}47725 = 0{,}8186$. (c) $500 \times 0{,}00621 = 3{,}1$. Số số đọc trên giới hạn là một số đếm các sự kiện hiếm độc lập, nên độ tản của nó vào khoảng $\sqrt{3{,}1} = 1{,}8$. Khi đó 6 nằm trên giá trị kì vọng $(6 - 3{,}1)/1{,}8 = 1{,}6$ độ lệch chuẩn. Một số đếm từ 6 trở lên xảy ra ngẫu nhiên vào khoảng một trong mười bộ 500 số đọc.
:::

::: answer exr:dis-fwhm
(c) Các điểm nửa chiều cao ở 637 keV và 687 keV, nên độ rộng toàn phần là 50 keV và $\sigma = \qty{21}{keV}$.
:::

::: solution exr:dis-fwhm
(a) Đường cong giảm xuống một nửa đỉnh tại chỗ $\exp[-(x - \mu)^2/(2\sigma^2)] = 1/2$, nên $(x - \mu)^2 = 2\sigma^2 \ln 2$ và $x - \mu = \pm\sigma\sqrt{2\ln 2}$. Độ rộng toàn phần là $2\sqrt{2\ln 2}\,\sigma = 2{,}3548\sigma$. (b) Đạo hàm bậc hai của $\exp[-y^2/(2\sigma^2)]$ là $(y^2/\sigma^4 - 1/\sigma^2)\exp[-y^2/(2\sigma^2)]$, đổi dấu tại $y = \pm\sigma$. (c) $\sigma = \qty{50}{keV}/2{,}3548 = \qty{21.2}{keV}$. (d) Các điểm nửa chiều cao nằm ở chỗ đường cong dốc, nên nhiễu trong các số đếm dời chúng rất ít. Các điểm uốn nằm ở chỗ độ cong nhỏ, và đạo hàm bậc hai của dữ liệu có nhiễu thì nhiễu hơn dữ liệu rất nhiều.
:::

::: answer exr:dis-shapes
(a) Bộ (a) lệch về bên phải; bộ (b) gồm hai nhóm. (b) Thời gian phản ứng là lệch, với một ngưỡng dưới và một đuôi dài của các phản ứng chậm; hai học sinh đọc một chiều dài theo hai cách khác nhau cho hai nhóm. (c) Có: xem lời giải.
:::

::: solution exr:dis-shapes
(a) Ở (a), đầu bên phải vượt lên trên đường thẳng, nên các số đọc lớn nằm xa hơn mức mà một phân bố Gauss cho phép. Đầu bên trái nằm phẳng, nên các số đọc nhỏ dồn lại. Đó là độ lệch về bên phải. Ở (b), mỗi nửa nằm trên đường thẳng riêng của nó, lệch nhau một bậc: hai nhóm Gauss có giá trị trung bình khác nhau. (b) Một thời gian phản ứng không thể ngắn hơn khoảng 0,1 s, nhưng một phản ứng chậm có thể lâu hơn nhiều, nên (a) là các thời gian phản ứng. Hai học sinh đọc một thang đo theo hai cách khác nhau, chẳng hạn từ hai mép khác nhau của một vạch, cho hai nhóm của (b). (c) Ở (a), giá trị trung bình nằm trên số đọc hay gặp nhất, và các tỉ lệ Gauss của $\pm 2s$ không còn đúng. Ở (b), giá trị trung bình nằm giữa hai nhóm, nơi có ít số đọc. Còn $s$ chứa cả độ lệch giữa hai học sinh, một sai số cần tìm và hiệu chính, không phải một sai số ngẫu nhiên.
:::

::: answer exr:dis-steps
(a) $\qty{0.002394}{m/s^2}$. (b) Mỗi khoảng chứa hoặc một bước hoặc không bước nào; các độ rộng là bội nguyên của bước tránh được hình răng lược. (c) Thêm 0,30 phần trăm. (d) Vài cột cao, hoặc một cột.
:::

::: solution exr:dis-steps
(a) $\qty{9.80665}{m/s^2}/4096 = \qty{0.002394}{m/s^2}$. (b) Các số đọc chỉ lấy các giá trị trên các bước, cách nhau 2,39 độ rộng khoảng. Phần lớn các khoảng không chứa bước nào và vẫn trống; các khoảng còn lại chứa một bước và mọi số đọc trên bước đó. Một độ rộng khoảng bằng một, hai hay nhiều bước nguyên, với các biên khoảng ở giữa hai bước, cho mọi khoảng cùng một số bước. (c) Sai số làm tròn có nửa độ rộng $a = \qty{0.001197}{m/s^2}$ và phương sai $a^2/3 = \qty{4.78e-7}{(m/s^2)^2}$. So với $0{,}0127^2 = \qty{1.61e-4}{(m/s^2)^2}$, đó là 0,30 phần trăm, nên các bước không làm thay đổi $s$. (d) Với nhiễu nhỏ hơn một bước, hầu như mọi số đọc rơi vào một hoặc hai bước. Khi đó biểu đồ tần số chỉ có một hoặc hai cột, và $s$ do các bước quyết định nhiều hơn do nhiễu. Giá trị trung bình của nhiều số đọc cũng không còn tốt lên theo $1/\sqrt{n}$ (@sec:rep-standard-error).
:::

::: answer exr:dis-two-uniforms
(b) $\sigma = 0{,}8165a$. (c) 0,650 và 0,966, so với 0,577 và 1 của hình chữ nhật, và 0,683 và 0,954 của phân bố Gauss.
:::

::: solution exr:dis-two-uniforms
(a) Với một tổng $x$ cố định, sai số thứ nhất $e_1$ chạy trên phần của $(-a, a)$ mà tại đó $x - e_1$ cũng nằm trong $(-a, a)$. Phần đó có độ dài $2a - |x|$ khi $|x| < 2a$. Mỗi sai số có mật độ $1/(2a)$, nên tổng có mật độ $(2a - |x|)/(4a^2)$, một tam giác có chiều cao $1/(2a)$ tại không. (b) $\sigma^2 = 2\int_0^{2a} x^2 (2a - x)/(4a^2)\,\mathrm{d}x = 2a^2/3$, giống như $a^2/3 + a^2/3$. Vậy $\sigma = a\sqrt{2/3} = 0{,}8165a$. (c) Diện tích bên ngoài $\pm c$ là $(1 - c/(2a))^2$. Với $c = \sigma$, nó bằng $0{,}350$, nên 0,650 nằm bên trong; với $c = 2\sigma$, nó bằng $0{,}034$, nên 0,966 nằm bên trong. Hình tam giác nằm giữa hình chữ nhật và phân bố Gauss.
:::

## Phép đếm

::: answer exr:dis-geiger
(a) 5. (b) 0,0067 và 0,175. (c) 0,40. (d) 30,0(17) mỗi phút.
:::

::: solution exr:dis-geiger
(a) $30/60 \times 10 = 5$ số đếm. (b) $P(0) = e^{-5} = 0{,}00674$ và $P(5) = 5^5 e^{-5}/5! = 0{,}1755$ theo @eq:dis-poisson. (c) $60 \times 0{,}00674 = 0{,}40$, nên phần lớn các bộ 60 khoảng thời gian không có khoảng nào trống. (d) $u(N) = \sqrt{300} = 17{,}3$ số đếm trong 10 min, nên $R = 30{,}0$ mỗi phút với $u(R) = 1{,}73$ mỗi phút.
:::

::: answer exr:dis-cars
(a) 6,0, 22,1 và 3,68. (b) Trên 1 tới 8,5 độ lệch chuẩn. (d) $\sqrt{120} = 11$ so với 21; báo cáo 21.
:::

::: solution exr:dis-cars
(a) Các số đếm có tổng 120, nên giá trị trung bình là 6,0. Các bình phương độ lệch có tổng 420, nên $s^2 = 420/19 = 22{,}105$ và tỉ số là 3,684. (b) $\sqrt{2/20} = 0{,}316$, và $(3{,}684 - 1)/0{,}316 = 8{,}5$: quá lớn đối với các số đếm Poisson. (c) Đèn cho ô tô đi qua theo từng nhóm, nên các ô tô không phải là các sự kiện độc lập. Tốc độ cũng không ổn định: nó cao khi đèn xanh và thấp khi đèn đỏ. (d) Tổng là $20\bar{k}$, nên từ độ tản $u = 20 \times s/\sqrt{20} = \sqrt{20 \times 22{,}105} = 21$. Giá trị $\sqrt{120} = 11$ giả định định luật Poisson mà dữ liệu bác bỏ, và nó quá nhỏ theo hệ số 1,9. Hãy báo cáo 21.
:::

::: answer exr:dis-split
(b) $t_\mathrm{s} = \qty{667}{s}$ và $t_\mathrm{b} = \qty{333}{s}$, $u(R) = \qty{0.0671}{s^{-1}}$, so với $\qty{0.0707}{s^{-1}}$ khi hai thời gian bằng nhau.
:::

::: solution exr:dis-split
(a) Với các phép gần đúng đó, $u(R)^2 = R_\mathrm{s}/t_\mathrm{s} + R_\mathrm{b}/t_\mathrm{b}$. Cho đạo hàm theo $t_\mathrm{s}$, với $t_\mathrm{b} = T - t_\mathrm{s}$, bằng không: $-R_\mathrm{s}/t_\mathrm{s}^2 + R_\mathrm{b}/t_\mathrm{b}^2 = 0$, nên $t_\mathrm{s}/t_\mathrm{b} = \sqrt{R_\mathrm{s}/R_\mathrm{b}}$. (b) Tỉ số là $\sqrt{4} = 2$, nên $t_\mathrm{s} = 2T/3 = \qty{667}{s}$ và $t_\mathrm{b} = \qty{333}{s}$. Khi đó $u(R)^2 = 2{,}0/666{,}7 + 0{,}5/333{,}3 = \qty{0.00450}{s^{-2}}$ và $u(R) = \qty{0.0671}{s^{-1}}$. Với mỗi lần đếm 500 s, $u(R)^2 = 2{,}5/500 = \qty{0.00500}{s^{-2}}$ và $u(R) = \qty{0.0707}{s^{-1}}$. Cách chia tốt nhất lợi 5 phần trăm, bằng với việc đếm lâu hơn 11 phần trăm.
:::

::: answer exr:dis-dead-time
(a) $\qty{909}{s^{-1}}$. (b) 0,826. (c) Quá lớn, theo hệ số 1,10.
:::

::: solution exr:dis-dead-time
(a) Trong một thời gian $t$, ống đếm ghi $mt$ số đếm và chết trong $mt\tau$. Nó sống trong $t(1 - m\tau)$, trong thời gian đó có $nt(1 - m\tau)$ sự kiện đến, và mỗi sự kiện đều được đếm. Vậy $m = n(1 - m\tau)$, cho $m = n/(1 + n\tau) = 1000/1{,}1 = \qty{909}{s^{-1}}$. (b) Thời gian giữa hai số đếm có giá trị trung bình $\tau + 1/n = \qty{1.1}{ms}$ và độ lệch chuẩn $1/n = \qty{1.0}{ms}$, vì hằng số $\tau$ không thêm độ trải nào. Tỉ số là $1/1{,}1$, và bình phương của nó là 0,826. (c) Các số đếm đều đặn hơn các số đếm Poisson, vì không có hai số đếm nào gần nhau hơn $\tau$. Độ lệch chuẩn của chúng là $\sqrt{0{,}826N} = 0{,}909\sqrt{N}$, nên $\sqrt{N}$ quá lớn theo hệ số 1,10. Tốc độ cũng phải được hiệu chính theo (a): nó thấp 9 phần trăm, một sai số lớn hơn nhiều so với độ bất định của số đếm.
:::

## Tổng và các số đếm năm 1910

::: answer exr:dis-two-dice
(a) 0,1667. (b) 7 và 2,415. (c) 0,1640, thấp 1,6 phần trăm.
:::

::: solution exr:dis-two-dice
(a) Sáu trong 36 lần gieo đồng khả năng có tổng bằng 7: (1, 6), (2, 5), (3, 4) và các cặp đảo ngược của chúng, nên $P = 6/36 = 0{,}1667$. (b) Giá trị trung bình là $2 \times 3{,}5 = 7$ và phương sai là $2 \times 35/12 = 5{,}833$, nên $\sigma = 2{,}415$. (c) Lấy 7 là khoảng từ 6,5 đến 7,5, tức $z$ từ $-0{,}207$ đến $0{,}207$: phân bố Gauss cho 0,1640. Ngay cả hai con xúc xắc cũng đã gần, vì hình tam giác đối xứng và có đuôi ngắn.
:::

::: answer exr:dis-skew
(b) $2/\sqrt{n}$ cho 2,0, 1,0, 0,63, 0,40 và 0,20; các giá trị mô phỏng nằm trong khoảng vài phần trăm quanh các giá trị này. (c) Khoảng 100 số hạng.
:::

::: solution exr:dis-skew
(a) và (b) Lũy thừa bậc ba của các độ lệch cộng lại đối với các sai số độc lập, như các phương sai. Một sai số hàm mũ có $\sigma = 1$ và trung bình lập phương độ lệch bằng 2. Tổng của $n$ sai số có $\sigma^3 = n^{3/2}$ và trung bình lập phương bằng $2n$, nên độ xiên là $2n/n^{3/2} = 2/\sqrt{n}$. Một chương trình với 100 000 tổng tìm được các giá trị trong khoảng vài phần trăm quanh 2,0, 1,0, 0,63, 0,40 và 0,20, độ tản lớn dần với độ xiên lớn của $n$ nhỏ. (c) $2/\sqrt{n} = 0{,}2$ cho $n = 100$. Một sai số lệch cần nhiều số hạng hơn một sai số đối xứng khoảng ba mươi lần thì tổng của nó mới giống một hình chuông.
:::

::: answer exr:dis-rutherford-classes
(a) 210,3, 407,1, 508,4 và 11,3. (b) $-0{,}50$, $-1{,}19$, $+1{,}04$ và $-0{,}39$. (c) Dự đoán 17,1 so với 16 đếm được.
:::

::: solution exr:dis-rutherford-classes
(a) $P(k) = 3{,}8715^k e^{-3{,}8715}/k!$ cho 0,08063, 0,15608, 0,19496 và 0,004342; nhân với 2608, chúng là 210,3, 407,1, 508,4 và 11,3. (b) $(203 - 210{,}3)/\sqrt{210{,}3} = -0{,}50$, và tương tự $-1{,}19$, $+1{,}04$ và $-0{,}39$, tất cả đều nằm trong độ tản của một số đếm. (c) Xác suất Poisson của 10 trở lên là $1 - \sum_{k=0}^{9} P(k) = 0{,}00656$, tức 17,1 khoảng thời gian. Số 16 đếm được nằm cách nó $-1{,}1/\sqrt{17{,}1} = -0{,}27$ độ lệch chuẩn.
:::

::: hint exr:dis-dead-time
Ở (a), chỉ tính thời gian sống. Ở (b), thời gian chờ ngẫu nhiên có phân bố hàm mũ, và độ lệch chuẩn của một thời gian chờ hàm mũ bằng giá trị trung bình của nó.
:::

::: hint exr:dis-skew
Hãy tạo các số hàm mũ bằng bộ sinh số ngẫu nhiên của ngôn ngữ bạn dùng, với một hạt giống cố định. Ở (b), trung bình lập phương độ lệch của các sai số độc lập cộng lại, giống như các phương sai.
:::
