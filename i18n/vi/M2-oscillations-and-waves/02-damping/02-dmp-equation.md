---
title: Dao động tử tắt dần
source: content/M2-oscillations-and-waves/02-damping/02-dmp-equation.md
source_hash: "874d2f73"
translator: agent
reviewed_by: ""
---

Cho một vật gắn lò xo chuyển động trong dầu, các dao động của nó nhỏ dần. Để biết chúng nhỏ dần thế nào, ta thêm lực cản bậc nhất của @eq:dmp-linear-drag vào các lực tác dụng lên vật và giải phương trình chuyển động mới. Phương pháp này, [thử một hàm mũ]{.idx key="nghiệm thử dạng hàm mũ"} có số mũ phức, dùng được cho mọi phương trình tuyến tính của tập này.

## Phương trình chuyển động

@fig:dmp-dashpot-fbd cho thấy mô hình. Một khối khối lượng $m$ trượt trên mặt bàn không ma sát. Một lò xo độ cứng $k$ kéo nó về vị trí cân bằng, và một [bộ giảm chấn]{.idx}, tức là một pít-tông trong một xi lanh dầu, cho lực cản $-b\dot{x}$. Khi khối ở bên phải vị trí cân bằng và đang chuyển động sang phải, cả hai lực đều hướng sang trái.

::: figure fig:dmp-dashpot-fbd {fig=m2-02-dashpot-fbd width=1}
(a) Một khối khối lượng $m$ nối với tường bằng một lò xo $k$ và một bộ giảm chấn $b$ đặt cạnh nhau; $x$ là độ dời của nó khỏi vị trí cân bằng. (b) Giản đồ lực của nó dọc theo mặt bàn, khi $x > 0$ và $v > 0$: lực lò xo $-kx$ và lực cản $-bv$. Trọng lực và phản lực pháp tuyến triệt tiêu nhau.
:::

::: definition def:dmp-damped-oscillator (Dao động tử tắt dần)
Một **dao động tử tắt dần** là một vật khối lượng $m$ gắn với một lò xo độ cứng $k$, chịu một lực cản $-b\dot{x}$ tỉ lệ với vận tốc của nó. Theo định luật 2 Newton,
$$ m\ddot{x} + b\dot{x} + kx = 0 . $$ {#eq:dmp-equation}
Chia cho $m$ và viết $\omega_0 = \sqrt{k/m}$, tần số góc của dao động tử khi không có tắt dần, và
$$ \gamma = \frac{b}{m} . $$ {#eq:dmp-gamma}
Khi đó
$$ \ddot{x} + \gamma\dot{x} + \omega_0^2 x = 0 . $$ {#eq:dmp-standard}
Hằng số $\gamma$ là **hệ số tắt dần**. Đơn vị của nó là $\unit{1/s}$.
:::

Phương trình này tuyến tính: nếu $x_1(t)$ và $x_2(t)$ là nghiệm thì $C_1x_1 + C_2x_2$ cũng là nghiệm với mọi hằng số. Nó là phương trình cấp hai, nên một nghiệm được xác định bởi vị trí và vận tốc tại một thời điểm, như trong Chương 1. Ta cần hai nghiệm độc lập, và mọi chuyển động là một tổng của chúng.

## Thử một hàm mũ

Đạo hàm của $e^{st}$ là $se^{st}$, chính hàm đó nhân với một hằng số. Vì vậy một hàm mũ có thể là nghiệm của một phương trình cộng một hàm và các đạo hàm của nó lại với các hệ số không đổi.

::: derivation der:dmp-roots (Các nghiệm của dao động tử tắt dần)
Thử $x = Ce^{st}$ trong @eq:dmp-standard, với $C$ là một độ dài không đổi và $s$ là một hằng số có thể là số phức. Khi đó $\dot{x} = sCe^{st}$ và $\ddot{x} = s^2Ce^{st}$, và
$$ (s^2 + \gamma s + \omega_0^2)\,Ce^{st} = 0 . $$
Hàm mũ không bao giờ bằng không, nên với $C \ne 0$ hàm $Ce^{st}$ là nghiệm khi và chỉ khi
$$ s^2 + \gamma s + \omega_0^2 = 0 . $$ {#eq:dmp-characteristic}
Đây là [phương trình đặc trưng]{.idx} của dao động tử. Các nghiệm của nó là
$$ s_\pm = -\frac{\gamma}{2} \pm \sqrt{\frac{\gamma^2}{4} - \omega_0^2} . $$ {#eq:dmp-roots}
Khi hai nghiệm khác nhau, mọi nghiệm của phương trình chuyển động là $x = C_+e^{s_+t} + C_-e^{s_-t}$, với $C_\pm$ được xác định bởi $x(0)$ và $\dot{x}(0)$.
:::

::: lean der:dmp-roots
Lean kiểm tra phép suy ra này với số phức. Với $\gamma$ và $\omega_0$ thực, một số phức $C \ne 0$ và một số phức $s$, nó chỉ ra rằng $x(t) = Ce^{st}$ là nghiệm của @eq:dmp-standard tại mọi thời điểm thực đúng khi $s^2 + \gamma s + \omega_0^2 = 0$. Lean lấy đạo hàm của chính $x$. Nó không kiểm tra câu cuối, rằng mọi nghiệm là tổng của hai hàm mũ.
:::

Dấu của biểu thức dưới căn chia chuyển động thành ba trường hợp. Nếu $\gamma < 2\omega_0$, dao động tắt dần yếu, và các nghiệm là số phức. Nếu $\gamma > 2\omega_0$, sự tắt dần mạnh, và cả hai nghiệm đều thực và âm. Nếu $\gamma = 2\omega_0$, hai nghiệm bằng nhau. @sec:dmp-regimes xét cả ba trường hợp. Ở đây ta xét trường hợp yếu, trường hợp của chiếc xích đu và cây đàn guitar.

## Tắt dần yếu

Với $\gamma < 2\omega_0$, viết các nghiệm dưới dạng $s_\pm = -\gamma/2 \pm i\omega_\mathrm{d}$, với
$$ \omega_\mathrm{d} = \sqrt{\omega_0^2 - \frac{\gamma^2}{4}} . $$ {#eq:dmp-omega-d}
Một nghiệm phức $\tilde{C}e^{s_+t}$ có phần thực cũng là một nghiệm, vì các hệ số của @eq:dmp-standard là số thực. Với $\tilde{C} = Ae^{-i\varphi}$, như trong Chương 1,
$$ \operatorname{Re}\left(Ae^{-i\varphi}e^{(-\gamma/2 + i\omega_\mathrm{d})t}\right) = Ae^{-\gamma t/2}\cos(\omega_\mathrm{d}t - \varphi) . $$
Vậy chuyển động là
$$ x(t) = Ae^{-\gamma t/2}\cos(\omega_\mathrm{d}t - \varphi) . $$ {#eq:dmp-underdamped}
Hai hằng số $A$ và $\varphi$ được xác định bởi trạng thái ban đầu, như trong Chương 1. Khối dao động với tần số góc $\omega_\mathrm{d}$, thấp hơn $\omega_0$ một chút, và biên độ của nó nhỏ dần giữa hai đường cong $\pm Ae^{-\gamma t/2}$. Một cặp đường cong kẹp một dao động ở giữa và chạm vào nó gần mỗi điểm quay lui là **đường bao** của dao động đó. @fig:dmp-underdamped cho thấy chuyển động và đường bao của nó khi $\gamma = \omega_0/8$.

::: figure fig:dmp-underdamped {fig=m2-02-underdamped width=1}
Chuyển động của @eq:dmp-underdamped khi $\gamma = \omega_0/8$, được thả không vận tốc đầu từ $x_0$, trong sáu chu kì. Các đường cong nét đứt $\pm Ae^{-\gamma t/2}$ là đường bao. Thời gian giữa hai cực đại là chu kì $T_\mathrm{d} = 2\pi/\omega_\mathrm{d}$ của chuyển động tắt dần.
:::

Hai con số mô tả chuyển động. Chu kì là $T_\mathrm{d} = 2\pi/\omega_\mathrm{d}$, thời gian giữa hai cực đại. Biên độ giảm đi $e$ lần trong thời gian $2/\gamma$, nên sau mỗi chu kì nó được nhân với $e^{-\gamma T_\mathrm{d}/2}$, lần nào cũng cùng một thừa số. Đây là tỉ lệ cố định của @fig:dmp-swing-peaks, và đường thẳng $\ln A$ theo $t$ có hệ số góc $-\gamma/2$.

Khi thả không vận tốc đầu từ $x_0$, đặt $t = 0$ trong $x$ và trong $\dot{x}$:
$$ A\cos\varphi = x_0 , \qquad A\left(-\tfrac{\gamma}{2}\cos\varphi + \omega_\mathrm{d}\sin\varphi\right) = 0 , $$
nên $\tan\varphi = \gamma/(2\omega_\mathrm{d})$ và $A = x_0/\cos\varphi$. Đường bao bắt đầu ở trên $x_0$ một chút, và vận tốc là $\dot{x} = -(\omega_0^2/\omega_\mathrm{d})\,x_0e^{-\gamma t/2}\sin\omega_\mathrm{d}t$. Nó bằng không tại $t = 0, T_\mathrm{d}/2, T_\mathrm{d}, \dots$, nên cứ sau nửa chu kì lại có một điểm quay lui, như khi không có tắt dần.

## Các nghiệm trong mặt phẳng phức

Nhìn vị trí của hai nghiệm trong mặt phẳng phức, bạn đọc được chuyển động. Phần thực của chúng, $-\gamma/2$, là tốc độ giảm của đường bao, và phần ảo của chúng, $\pm\omega_\mathrm{d}$, là tần số góc. Khi tắt dần yếu
$$ |s_\pm|^2 = \frac{\gamma^2}{4} + \omega_\mathrm{d}^2 = \omega_0^2 , $$
nên khi $\gamma$ tăng từ 0, các nghiệm đi từ $\pm i\omega_0$ vòng theo một đường tròn bán kính $\omega_0$, @fig:dmp-root-locus. Chúng gặp nhau trên trục thực tại $-\omega_0$ khi $\gamma = 2\omega_0$. Khi tắt dần mạnh hơn, chúng tách ra dọc theo trục thực, một nghiệm về phía 0 và nghiệm kia đi xa về bên trái.

::: figure fig:dmp-root-locus {fig=m2-02-root-locus width=0.85}
Các nghiệm $s_\pm$ của @eq:dmp-characteristic trong mặt phẳng phức, theo đơn vị $\omega_0$, khi $\gamma$ tăng. Các chấm đánh dấu $\gamma = 0$, $\omega_0$, $2\omega_0$ và $3\omega_0$. Cho tới $\gamma = 2\omega_0$, các nghiệm đi vòng theo đường tròn $|s| = \omega_0$. Quá giá trị đó chúng là số thực: tại $\gamma = 3\omega_0$ chúng bằng $-0{,}382\,\omega_0$ và $-2{,}618\,\omega_0$.
:::

## Sự tắt dần thay đổi chu kì bao nhiêu?

Theo @eq:dmp-omega-d, $\omega_\mathrm{d} = \omega_0\sqrt{1 - \gamma^2/4\omega_0^2}$. Khi tắt dần yếu, căn bậc hai gần bằng 1, và với $\sqrt{1 - u} \approx 1 - u/2$,
$$ \frac{\omega_\mathrm{d}}{\omega_0} \approx 1 - \frac{\gamma^2}{8\omega_0^2} . $$ {#eq:dmp-shift}
Độ thay đổi này là bậc hai theo $\gamma$, trong khi độ giảm của biên độ là bậc nhất. Vì thế, khi tắt dần yếu, bạn thấy nó trong biên độ từ lâu trước khi đo được nó trong chu kì.

::: example ex:dmp-frequency-shift (Một dao động tử tắt dần nhanh vẫn giữ chu kì của nó)
Một dao động tử có $\gamma = \omega_0/5$. Chu kì của nó dài hơn bao nhiêu so với khi không có tắt dần, và nó giữ lại bao nhiêu biên độ sau mỗi chu kì?

Theo @eq:dmp-omega-d, $\omega_\mathrm{d}/\omega_0 = \sqrt{1 - 1/100} = 0{,}99499$, nên chu kì dài hơn $1/0{,}99499 = 1{,}00504$ lần, tức là 0,504 %. @eq:dmp-shift cho $1/200 = 0{,}5\,\%$. Trong một chu kì, biên độ được nhân với
$$ e^{-\gamma T_\mathrm{d}/2} = \exp\left(-\frac{\pi}{5 \times 0.99499}\right) = 0.532 . $$
Dao động tử mất gần một nửa biên độ sau mỗi chu kì, còn chu kì của nó thay đổi nửa phần trăm. Với một chiếc xích đu chỉ giảm một nửa biên độ sau 10 lần đưa, chu kì chỉ dài hơn khoảng sáu phần trong $10^5$ phần. Nghe một nốt đàn guitar, bạn không nhận ra sự tắt dần qua độ cao, chỉ nhận ra nó qua độ to.
:::

::: check chk:dmp-equation
1. Một vật $\qty{0.20}{kg}$ gắn với một lò xo $\qty{80}{N/m}$ chuyển động trong dầu với $b = \qty{0.40}{kg/s}$. Tìm $\omega_0$, $\gamma$ và $\omega_\mathrm{d}$.
2. Chứng tỏ rằng $\gamma = b/m$ có đơn vị $\unit{1/s}$.
3. Các nghiệm của một dao động tử là $s = (-0{,}5 \pm 3i)\,\unit{1/s}$. Tìm $\gamma$, $\omega_\mathrm{d}$ và $\omega_0$.
:::
