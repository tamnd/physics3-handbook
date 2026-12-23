---
title: Dao động tử cưỡng bức
source: content/F3-mathematical-methods-for-physics-i/13-second-order/03-sod-driven.md
source_hash: "b7db7e83"
translator: agent
reviewed_by: ""
---

Đẩy một đứa trẻ trên xích đu một lần, xích đu sẽ tắt dần. Cứ đẩy đều đặn thì sau một lúc đứa trẻ đu đúng theo nhịp tay bạn, dù lúc đầu xích đu chuyển động thế nào. Những cú đẩy thêm một số hạng vào vế phải của phương trình, đó là lực cưỡng bức. Phần này tách chuyển động thành một phần tắt đi và một phần ở lại, rồi tìm phần ở lại bằng một phép chia số phức.

## Tổng của hai nghiệm

Cho lực $F_0\cos\omega t$ tác dụng lên vật của @eq:sod-damped. Lực có tần số $\omega$ của mình, gọi là tần số cưỡng bức, và ta được phương trình *cưỡng bức*
$$ \ddot x + 2\gamma\,\dot x + \omega_0^2\,x = \frac{F_0}{m}\cos\omega t . $$ {#eq:sod-driven}
Phương trình này tuyến tính nhưng không thuần nhất, nên bạn tách nghiệm như đã làm với phương trình cấp một ở @sec:fod-linear. Giả sử bạn biết một nghiệm $x_\mathrm{p}$ của @eq:sod-driven, và $x$ là một nghiệm khác. Trừ hai phương trình cho nhau thì lực cưỡng bức mất đi. Vậy hiệu $x - x_\mathrm{p}$ là nghiệm của phương trình tự do @eq:sod-damped, mà bạn đã biết cách giải. Do đó mỗi nghiệm của phương trình cưỡng bức là
$$ x(t) = x_\mathrm{p}(t) + e^{-\gamma t}\,(A\cos\omega_\mathrm{d} t + B\sin\omega_\mathrm{d} t) , $$ {#eq:sod-general-driven}
khi cản yếu, trong đó hai hằng số $A$ và $B$ do vị trí và vận tốc ban đầu xác định. Phần tự do tắt đi với tốc độ $\gamma$ và gọi là **đáp ứng chuyển tiếp**. Phần còn lại là một chuyển động ở tần số cưỡng bức, gọi là **đáp ứng ổn định**, và nó không phụ thuộc vào cách chuyển động bắt đầu. Một đứa trẻ được đẩy từ lúc đứng yên, một đứa khác được đẩy khi đang đu, rốt cuộc cả hai có cùng một chuyển động. Chỉ có đoạn đầu là khác nhau (@fig:sod-driven-start).

::: figure fig:sod-driven-start {fig=f3-13-driven-start width=0.8 interactive=driven-start}
Dao động tử của @ex:sod-steady, với $\omega_0 = \qty{20}{s^{-1}}$ và $\gamma = \qty{2}{s^{-1}}$, được cưỡng bức ở $\omega = \qty{16}{s^{-1}}$ từ trạng thái nghỉ tại $x = 0$. Lúc đầu, chuyển động đầy đủ (nét liền) có phách giữa dao động tự do ở $\omega_\mathrm{d} = \qty{19.90}{s^{-1}}$ và lực cưỡng bức. Phần chuyển tiếp tắt với hằng số thời gian $1/\gamma = \qty{0.5}{s}$, và chuyển động hòa vào trạng thái ổn định (nét đứt) có biên độ \qty{12.69}{mm}.
:::

## Biên độ phức

Chỉ cần một nghiệm $x_\mathrm{p}$ là đủ, và số phức tìm ra nó ngay. Lí do là đạo hàm đổi côsin ra sin, nhưng đạo hàm của hàm mũ vẫn là hàm mũ. Lực cưỡng bức là phần thực của $(F_0/m)\,e^{i\omega t}$, nên trước hết ta giải phương trình phức $\ddot z + 2\gamma\dot z + \omega_0^2 z = (F_0/m)\,e^{i\omega t}$. Đoán $z = \tilde x\,e^{i\omega t}$, trong đó *biên độ phức* $\tilde x$ là hằng số. Mỗi lần lấy đạo hàm lại nhân thêm $i\omega$, nên $(-\omega^2 + 2i\gamma\omega + \omega_0^2)\,\tilde x = F_0/m$, và
$$ \tilde x = \frac{F_0/m}{\omega_0^2 - \omega^2 + 2i\gamma\omega} . $$ {#eq:sod-complex-amplitude}
Vì các hệ số là số thực, phần thực của $z$ là nghiệm của phương trình thực @eq:sod-driven. Viết $\tilde x = X e^{-i\varphi}$ với $X \ge 0$, ta được trạng thái ổn định
$$ x_\mathrm{p}(t) = X\cos(\omega t - \varphi) , \qquad X = \frac{F_0/m}{\sqrt{(\omega_0^2 - \omega^2)^2 + 4\gamma^2\omega^2}} , \qquad \tan\varphi = \frac{2\gamma\omega}{\omega_0^2 - \omega^2} , $$ {#eq:sod-steady-state}
với $\varphi$ nằm giữa 0 và $\pi$, vì phần ảo $2\gamma\omega$ của mẫu số là dương. Vật trễ sau lực cưỡng bức một góc $\varphi$. Tất cả công việc chỉ là một phép chia số phức.

Bạn có thể vẽ biên độ phức như mũi tên quay của @sec:vec-oscillations (@fig:sod-phasor). Lực cưỡng bức $(F_0/m)\,e^{i\omega t}$ là một mũi tên quay với tốc độ $\omega$ trong mặt phẳng phức. Đáp ứng $\tilde x\,e^{i\omega t}$ là một mũi tên ngắn hơn hoặc dài hơn, quay cùng và luôn chậm sau đúng một góc $\varphi$. Những gì bạn thấy trong phòng thí nghiệm là bóng của hai mũi tên trên trục thực.

::: figure fig:sod-phasor {fig=f3-13-phasor width=1}
(a) Biên độ phức vẽ thành mũi tên quay, cho dao động tử của @ex:sod-steady. Cả hai mũi tên đã chia cho $F_0/m$ và được vẽ lúc $\omega t = \qty{50}{\degree}$. Mũi tên lực cưỡng bức $e^{i\omega t}$ (màu nhạt) có độ dài 1; mũi tên đáp ứng $k\tilde x\,e^{i\omega t}/F_0$ (màu nhấn) có độ dài $kX/F_0 = 2{,}54$. Chúng quay cùng nhau với tốc độ $\omega$, và đáp ứng luôn chậm sau $\varphi = \qty{23.96}{\degree}$. (b) Bóng của chúng trên trục thực theo thời gian: lực cưỡng bức $\cos\omega t$ (màu nhạt) và đáp ứng $2{,}54\cos(\omega t - \varphi)$ (màu nhấn). Đáp ứng đạt mỗi đỉnh (các chấm) muộn hơn $\varphi/\omega = \qty{26.1}{ms}$.
:::

::: example ex:sod-steady (Trạng thái ổn định bằng biên độ phức)
Một vật \qty{0.20}{kg} gắn vào lò xo \qty{80}{N/m} và bộ cản \qty{0.80}{kg/s} chịu lực cưỡng bức ở tần số góc \qty{16}{s^{-1}}. Lực có biên độ \qty{0.40}{N}. Tìm biên độ và độ trễ pha của trạng thái ổn định, rồi tìm chuyển động khi vật bắt đầu từ trạng thái nghỉ tại $x = 0$.

*Ước lượng.* Một lực không đổi \qty{0.40}{N} sẽ kéo giãn lò xo \qty{5}{mm}. Tần số cưỡng bức chỉ thấp hơn $\omega_0 = 20$ trên giây một ít, nên biên độ dao động sẽ lớn hơn vài lần.

*Các hằng số.* $\omega_0 = \sqrt{80/0{,}20}\,\unit{s^{-1}} = \qty{20}{s^{-1}}$, $\gamma = 0{,}80/(2 \times 0{,}20)\,\unit{s^{-1}} = \qty{2.0}{s^{-1}}$, và $F_0/m = \qty{2.0}{m/s^2}$.

*Biên độ phức.* Mẫu số của @eq:sod-complex-amplitude là $400 - 256 + 2i \times 2 \times 16 = 144 + 64i$ tính bằng $\unit{s^{-2}}$, có môđun $157{,}582$ và góc $\arctan(64/144) = \qty{0.418224}{rad} = \qty{23.962}{\degree}$. Vậy $X = 2{,}0/157{,}582\,\unit{m} = \qty{12.692}{mm}$ và $\varphi = \qty{23.962}{\degree}$.

*Từ trạng thái nghỉ.* Theo @eq:sod-general-driven chuyển động là $X\cos(\omega t - \varphi) + e^{-\gamma t}(A\cos\omega_\mathrm{d}t + B\sin\omega_\mathrm{d}t)$ với $\omega_\mathrm{d} = \sqrt{396}\,\unit{s^{-1}} = \qty{19.8997}{s^{-1}}$. Vị trí tại $t = 0$ cho $A = -X\cos\varphi = \qty{-11.598}{mm}$; vận tốc cho $X\omega\sin\varphi - \gamma A + \omega_\mathrm{d} B = 0$, nên $B = (\gamma A - X\omega\sin\varphi)/\omega_\mathrm{d} = \qty{-5.310}{mm}$. Sau \qty{3}{s} phần chuyển tiếp chỉ còn $e^{-6} = 0{,}0025$ lần lúc đầu, và từ đó chuyển động khác trạng thái ổn định không quá \qty{0.04}{mm}.

*Kiểm tra.* Trong trạng thái ổn định, lực cưỡng bức thực hiện công lên vật với công suất trung bình $\tfrac{1}{2}F_0 X\omega\sin\varphi = \qty{16.49}{mW}$, còn bộ cản làm năng lượng tỏa thành nhiệt với công suất trung bình $\tfrac{1}{2}b(X\omega)^2 = \qty{16.49}{mW}$. Năng lượng của dao động không đổi nên hai giá trị phải bằng nhau, và đúng là chúng bằng nhau. Biên độ bằng 2,54 lần độ giãn tĩnh \qty{5}{mm}, như ước lượng đã dự đoán.
:::

::: check chk:sod-driven
1. Vì sao phần chuyển tiếp không phụ thuộc vào lực cưỡng bức, còn trạng thái ổn định không phụ thuộc vào cách bắt đầu?
2. Tìm biên độ phức của $\ddot x + 2\dot x + 25x = 10\cos 3t$ và độ trễ pha $\varphi$.
3. Mũi tên đáp ứng nằm theo hướng nào khi $\omega$ thấp hơn nhiều so với $\omega_0$?
4. Một dao động tử cưỡng bức có $\gamma = \qty{0.1}{s^{-1}}$. Sau bao lâu thì phần chuyển tiếp của nó nhỏ hơn một phần trăm giá trị ban đầu?
:::
