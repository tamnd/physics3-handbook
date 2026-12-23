---
title: Nhiễu xạ như một phép biến đổi
source: content/F4-mathematical-methods-for-physics-ii/03-fourier-transform/05-ftr-diffraction.md
source_hash: "efa043f1"
translator: agent
reviewed_by: ""
---

Chương mở đầu bằng sợi tóc trong chùm laser và hàng vết sáng tối trên tường. Vì sao hàng vết ấy lại là biến đổi Fourier? Câu trả lời chỉ cần tổng các sóng và tích phân @eq:ftr-transform, trong đó vị trí ngang chùm tia đóng vai thời gian. E3, Chương 10 xem nhiễu xạ như quang học. Ở đây ta đọc cùng những hình ấy như các biến đổi, và các quy tắc của @sec:ftr-rules cho mỗi hình chỉ trong một hai dòng.

## Trường xa là phép biến đổi

Cho sóng phẳng bước sóng $\lambda$ chiếu tới màn để lọt qua biên độ $a(x)$ tại độ cao $x$. Chẳng hạn khe có $a = 1$ trong chỗ hở và $0$ ở nơi khác. Mỗi dải $\mathrm{d}x$ của chỗ hở gửi sóng tới điểm ở xa theo hướng $\theta$ (@fig:ftr-fraunhofer). Đường đi từ $x$ ngắn hơn đường đi từ $x = 0$ một đoạn $x\sin\theta$, nên với sóng $e^{ikr}$ có $k = 2\pi/\lambda$ ta được thừa số $e^{-ikx\sin\theta}$. Cộng các dải lại:
$$ E(\theta) \propto \int_{-\infty}^{\infty} a(x)\,e^{-ikx\sin\theta}\,\mathrm{d}x = \tilde{a}(k\sin\theta) , \qquad I(\theta) \propto |\tilde{a}(k\sin\theta)|^2 . $$ {#eq:ftr-fraunhofer}
Ánh sáng ở xa là biến đổi của màn, đọc tại số sóng $q = k\sin\theta$. Chi tiết nhỏ trên màn, ứng với số sóng cao, đưa ánh sáng tới góc lớn. Trên bức tường cách xa $L$, vị trí $y = L\tan\theta$ gần bằng $L\sin\theta$ khi góc nhỏ, nên bức tường cho thấy $|\tilde{a}|^2$ tại $q = 2\pi y/(\lambda L)$.

::: figure fig:ftr-fraunhofer {fig=f4-03-fraunhofer width=0.8}
Sóng từ hai dải của màn, ở độ cao $0$ và $x$, đi tới điểm ở xa theo hướng $\theta$. Đường đi từ $x$ ngắn hơn một đoạn $x\sin\theta$ (cạnh ngắn của tam giác tô bóng), nên pha lệch đi $kx\sin\theta$.
:::

Phép cộng coi sóng từ các dải là song song, nên chỉ đúng trên bức tường ở xa: $L \gg d^2/\lambda$ với màn rộng $d$. Với sợi tóc ở phần mở đầu, $d^2/\lambda$ vào khoảng \qty{1}{cm}, nên bức tường cách \qty{2.5}{m} đã đủ xa. Thấu kính đưa trường xa về mặt phẳng tiêu ở mọi khoảng cách, và E3, Chương 11 dựng quang học Fourier trên điều đó.

## Một khe và một sợi tóc

Lỗ mở của khe rộng $d$ là hình chữ nhật, nên theo @eq:ftr-rect
$$ \tilde{a}(q) = d\operatorname{sinc}\frac{qd}{2} , \qquad I(\theta) = I_0\operatorname{sinc}^2\frac{\pi d\sin\theta}{\lambda} . $$ {#eq:ftr-slit}
Chỗ tối nằm ở nơi $\sin\theta = n\lambda/d$ với $n = \pm 1, \pm 2, \dots$, và trên tường chúng cách nhau $\lambda L/d$. Đó là hình của @fig:ftr-opening. Khe càng hẹp thì hình càng rộng, đúng như quy tắc co giãn @eq:ftr-scaling.

Sợi tóc ngược với khe: nó chặn ánh sáng trong một dải rộng $d$ và để phần còn lại của chùm tia đi qua. Nếu chùm tia có dạng $b(x)$ thì sợi tóc để lại $a = b - b\,r$, với $r$ là hình chữ nhật của khe. Chùm tia hầu như không đổi trên bề ngang sợi tóc, nên $b\,r$ gần bằng $b(0)\,r$, và theo tính tuyến tính
$$ \tilde{a}_{\text{hair}}(q) \approx \tilde{b}(q) - b(0)\,d\operatorname{sinc}\frac{qd}{2} . $$ {#eq:ftr-babinet}
Chùm tia rộng, cỡ milimét trở lên, nên $\tilde{b}$ hẹp và chỉ tạo vết sáng ở giữa tường. Xa vết ấy, sợi tóc và khe có cùng $|\tilde{a}|^2$, tức cùng các chỗ tối cách nhau $\lambda L/d$ (@fig:ftr-babinet). Đó là nguyên lí Babinet, và nhờ nó sợi tóc thay được cho khe.

::: figure fig:ftr-babinet {fig=f4-03-babinet width=1}
Khe và sợi tóc cùng bề rộng $d = \qty{80}{\mu m}$ trong chùm Gauss bán kính $w = \qty{0.5}{mm}$, với $\lambda = \qty{650}{nm}$ và $L = \qty{2.5}{m}$. (a) Biên độ lọt qua khe (màu nhấn) và qua sợi tóc (mực) theo bề ngang chùm tia, gần tâm. (b) Ánh sáng trên tường theo thang logarit, theo $y$. Sợi tóc (nét đứt) thêm vết hẹp của chùm tia ở giữa. Xa vết ấy, hai hình nằm chồng lên nhau, với cùng các chỗ tối (chấm).
:::

::: example ex:ftr-hair-width (Bề rộng sợi tóc từ các vết tối)
Bút laser đỏ có bước sóng $\lambda = \qty{650}{nm}$ chiếu qua sợi tóc lên bức tường ở $L = \qty{2.50}{m}$. Hai vết tối thứ tư ở hai bên tâm cách nhau \qty{164}{mm}. Tìm bề rộng sợi tóc, và kiểm tra rằng bức tường nằm trong trường xa.

*Ước lượng.* Các vết cách nhau khoảng \qty{20}{mm}, như ở phần mở đầu, nên sợi tóc phải gần \qty{80}{\mu m}.

*Lời giải.* Từ vết tối thứ tư bên này tới vết tối thứ tư bên kia có tám bước, nên các vết cách nhau $\qty{164}{mm}/8 = \qty{20.5}{mm}$. Theo @eq:ftr-slit và nguyên lí Babinet, bước đó bằng $\lambda L/d$, nên
$$ d = \frac{\lambda L}{\qty{20.5}{mm}} = \frac{\qty{650e-9}{m} \times \qty{2.50}{m}}{\qty{0.0205}{m}} = \qty{79.3}{\mu m} . $$
Trường xa đòi hỏi $L \gg d^2/\lambda = \qty{9.67}{mm}$, và \qty{2.50}{m} lớn hơn chừng 260 lần.

*Kiểm tra.* Vết thứ tư nằm ở góc $\theta = \qty{0.082}{m}/\qty{2.50}{m} = 0{,}0328$, nơi $\tan\theta$ và $\sin\theta$ chênh nhau $0{,}05\,\%$. Dùng $y = L\sin\theta$ không làm mất gì ở độ chính xác này.
:::

## Hai khe

Hai khe rộng $d$ có tâm cách nhau $s$ cho lỗ mở $r(x - s/2) + r(x + s/2)$. Quy tắc dịch @eq:ftr-shift biến mỗi bản sao thành $\tilde{r}$ nhân một pha, và hai pha cộng lại thành cosin:
$$ \tilde{a}(q) = d\operatorname{sinc}\frac{qd}{2}\,\bigl(e^{-iqs/2} + e^{iqs/2}\bigr) = 2d\operatorname{sinc}\frac{qd}{2}\cos\frac{qs}{2} . $$
Vậy hình của hai khe là hình của một khe nhân với vân của hai điểm:
$$ I(\theta) = I_0\operatorname{sinc}^2\frac{\pi d\sin\theta}{\lambda}\,\cos^2\frac{\pi s\sin\theta}{\lambda} . $$ {#eq:ftr-two-slits}
Trên tường các vân cách nhau $\lambda L/s$, còn đường bao của một khe có các điểm không cách nhau $\lambda L/d$. Khi $s/d$ là số nguyên, vân bậc $s/d$ rơi đúng điểm không đầu tiên của đường bao và biến mất (@fig:ftr-two-slits). @exr:ftr-two-pulses đã gặp cùng tích này trong thời gian: hai xung nối tiếp cho phổ có vân nằm dưới đường bao của một xung.

::: figure fig:ftr-two-slits {fig=f4-03-two-slits width=1}
Hai khe rộng $d = \qty{0.10}{mm}$, tâm cách nhau $s = \qty{0.50}{mm}$, với $\lambda = \qty{650}{nm}$ và $L = \qty{2.5}{m}$. (a) Lỗ mở $a(x)$. (b) Ánh sáng trên tường (màu nhấn) dưới đường bao của một khe (nét đứt), theo $y$. Các vân cách nhau \qty{3.25}{mm}, và vân thứ năm ở mỗi bên rơi vào điểm không đầu tiên của đường bao tại \qty{16.25}{mm} (chấm).
:::

Hai khe là một tích chập: một khe chập với hai điểm cách nhau $s$. Ở @sec:ftr-rules tích chập trở thành tích, và ở đây tích ấy là đường bao nhân với vân. Cách tử nhiều khe cũng vậy (@exr:ftr-grating).

## Độ loe của chùm tia

Quy tắc độ rộng @eq:ftr-width-rule cũng đúng trong không gian cho $a(x)$ và $\tilde{a}(q)$: $\Delta x\,\Delta q \ge 1/2$. Do đó chùm tia hẹp theo bề ngang buộc phải loe theo góc, vì $q = k\sin\theta$. Chùm laser có dạng Gauss, dạng loe ít nhất. Nếu cường độ giảm theo $e^{-2x^2/w^2}$ thì biên độ là hàm Gauss với $\sigma = w/\sqrt{2}$, và @eq:ftr-gaussian cho cường độ ở trường xa là $e^{-w^2q^2/2}$. Cường độ này giảm còn $e^{-2}$ so với đỉnh tại $q = 2/w$, nên chùm tia loe theo góc
$$ \theta \approx \frac{\lambda}{\pi w} . $$ {#eq:ftr-beam-spread}
Bút laser có $w = \qty{0.5}{mm}$ ở \qty{650}{nm} loe theo góc $\qty{4.1e-4}{rad}$, nên bán kính vết sáng tăng thêm khoảng \qty{1}{mm} trên bức tường cách \qty{2.5}{m}. Vết ấy là phần sáng giữa của hình sợi tóc trong @fig:ftr-babinet. Chùm tia càng rộng càng ít loe, và @exr:ftr-beam-moon gửi một chùm như thế lên Mặt Trăng.

::: check chk:ftr-diffraction
1. Các vết tối của một khe cách nhau \qty{12}{mm} trên tường. Chúng cách nhau bao nhiêu nếu khe hẹp đi một nửa?
2. Vì sao sợi tóc cho cùng các vết tối như khe cùng bề rộng, nhưng phần giữa lại khác?
3. Hai khe có $s = 3d$. Những vân nào biến mất?
4. Chùm tia được làm rộng gấp đôi. Góc loe thay đổi thế nào?
:::
