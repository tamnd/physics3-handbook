---
title: Đáp ứng và tính nhân quả
source: content/F4-mathematical-methods-for-physics-ii/02-contour/05-ctr-response.md
source_hash: "9dc259ec"
translator: agent
reviewed_by: ""
---

Một vật gắn trên lò xo đáp lại một lực bằng một chuyển động, một môi trường đáp lại điện trường của một sóng ánh sáng bằng một sự phân cực, và một mạch điện đáp lại một hiệu điện thế bằng một dòng điện. Khi sự đáp lại là tuyến tính và hệ không thay đổi theo thời gian, một hàm của tần số mô tả sự đáp lại với mọi lực kích thích dừng, và một hàm của thời gian mô tả sự đáp lại với một cú hích ngắn. Mục này gắn hai hàm đó với nhau, tìm chỗ mà tính nhân quả đặt các cực điểm của hàm thứ nhất, và tính hàm thứ hai từ các cực điểm đó bằng định lí thặng dư.

## Hàm đáp ứng

Lấy dao động tử của F3, Chương 13, một vật khối lượng $m$ có tần số góc riêng $\omega_0$ và tốc độ tắt dần $\gamma$, được kích thích bởi một lực $F(t)$:
$$ \ddot x + 2\gamma\,\dot x + \omega_0^2\,x = \frac{F(t)}{m} . $$ {#eq:ctr-oscillator}
Một lực $\tilde F e^{i\omega t}$ cho sự đáp lại dừng $x = \chi(\omega)\tilde F e^{i\omega t}$, trong đó $\chi$ là biên độ phức của F3, Chương 13, chia cho lực:
$$ \chi(\omega) = \frac{1}{m(\omega_0^2 - \omega^2 + 2i\gamma\omega)} . $$ {#eq:ctr-oscillator-response}
Đây là hàm đáp ứng của dao động tử. Nó có dạng của @eq:ctr-opening-response, với $1/m$ thay cho $\omega_\mathrm{p}^2$. Viết nó dưới dạng $\chi = \chi' - i\chi''$, với các hàm thực
$$ \chi' = \frac{\omega_0^2 - \omega^2}{mD} , \qquad \chi'' = \frac{2\gamma\omega}{mD} , \qquad D = (\omega_0^2 - \omega^2)^2 + 4\gamma^2\omega^2 . $$ {#eq:ctr-oscillator-parts}
Dấu trừ làm cho $\chi''$ dương với $\omega > 0$; @sec:ctr-kramers-kronig chỉ ra rằng $\chi''$ đo công suất mà dao động tử hấp thụ.

Một cú hích, tức một lực tác dụng trong một thời gian ngắn hơn nhiều so với $1/\omega_0$ và $1/\gamma$ và truyền xung lượng $J$, để vật lại ở chỗ cũ với vận tốc $J/m$. Chuyển động sau đó của nó là $x(t) = J\,G(t)$, trong đó $G(t)$ là sự đáp lại với một cú hích có xung lượng đơn vị tại $t = 0$. Mọi lực là một chuỗi các cú hích $F(t')\,\mathrm{d}t'$, và vì @eq:ctr-oscillator tuyến tính nên các sự đáp lại của chúng cộng lại:
$$ x(t) = \int_{-\infty}^{\infty} G(t - t')\,F(t')\,\mathrm{d}t' . $$ {#eq:ctr-superposition}
Với $F = \tilde F e^{i\omega t}$, đặt $\tau = t - t'$; khi đó $x(t) = \tilde F e^{i\omega t}\int G(\tau)\,e^{-i\omega\tau}\,\mathrm{d}\tau$, nên
$$ \chi(\omega) = \int_{-\infty}^{\infty} G(\tau)\,e^{-i\omega\tau}\,\mathrm{d}\tau . $$ {#eq:ctr-chi-from-g}
Hàm đáp ứng là biến đổi Fourier của sự đáp lại với một cú hích. Chương 3 chỉ ra rằng phép biến đổi có thể đảo ngược được,
$$ G(t) = \frac{1}{2\pi}\int_{-\infty}^{\infty}\chi(\omega)\,e^{i\omega t}\,\mathrm{d}\omega , $$ {#eq:ctr-g-from-chi}
nên hai hàm mang cùng một thông tin. Mục này dùng @eq:ctr-g-from-chi và kiểm tra nó trên dao động tử.

## Tính nhân quả như tính giải tích

Vật không thể chuyển động trước khi bị hích, nên $G(\tau) = 0$ với $\tau < 0$, và tích phân @eq:ctr-chi-from-g chỉ chạy từ $0$. Bây giờ cho $\omega = u - iv$ là số phức. Khi đó
$$ e^{-i\omega\tau} = e^{-iu\tau}\,e^{-v\tau} , $$
và với $v > 0$ và $\tau > 0$ thừa số $e^{-v\tau}$ làm cho tích phân hội tụ nhanh hơn so với trên trục thực. Khi đó có thể lấy đạo hàm tích phân theo $\omega$ dưới dấu tích phân, nên $\chi$ giải tích trong toàn bộ nửa mặt phẳng dưới, $\operatorname{Im}\omega < 0$. Ở đó nó cũng tiến về không khi $|\omega|$ tăng: một vật không thể theo kịp một lực đẩy thay đổi nhanh hơn nhiều so với khả năng chuyển động của nó. Một đáp ứng nhân quả không có cực điểm nào trong nửa mặt phẳng dưới.

Các cực điểm của @eq:ctr-oscillator-response là các không điểm của $\omega_0^2 - \omega^2 + 2i\gamma\omega$,
$$ \omega_\pm = \pm\omega_\mathrm{d} + i\gamma , \qquad \omega_\mathrm{d} = \sqrt{\omega_0^2 - \gamma^2} , $$ {#eq:ctr-oscillator-poles}
với $\gamma < \omega_0$, và $\omega = i\bigl(\gamma \pm \sqrt{\gamma^2 - \omega_0^2}\bigr)$ với $\gamma > \omega_0$. Với mọi độ tắt dần dương, cả hai đều nằm trong nửa mặt phẳng trên (@fig:ctr-response). Khi $\gamma$ tăng từ $0$, hai cực điểm rời trục thực tại $\pm\omega_0$ và leo lên theo đường tròn $|\omega| = \omega_0$, vì $\omega_\mathrm{d}^2 + \gamma^2 = \omega_0^2$. Chúng gặp nhau tại $i\omega_0$ khi tắt dần tới hạn rồi tách ra dọc trục ảo, một cực điểm đi lên và một cực điểm đi xuống về phía $0$, điểm mà nó không bao giờ tới. Dao động tử là nhân quả với mọi độ tắt dần, đúng như phải thế.

Các sách viết một sóng dưới dạng $e^{-i\omega t}$ có số phức liên hợp của $\chi$ này. Ở đó một đáp ứng nhân quả giải tích trong nửa mặt phẳng trên và các cực điểm của nó nằm dưới trục. Vật lí vẫn như nhau; chỉ có phía là thay đổi.

::: figure fig:ctr-response {fig=f4-02-response width=1 interactive=response}
(a) Các cực điểm của @eq:ctr-oscillator-response trong mặt phẳng của một $\omega$ phức với $\gamma = 0{,}2\,\omega_0$ (các chấm), và các đường đi mà chúng theo khi $\gamma$ tăng từ $0$ tới $2\omega_0$ (màu mực). Nửa mặt phẳng dưới, nơi $\chi$ giải tích, được tô bóng. (b) Hai phần $m\omega_0^2\chi'$ (màu mực) và $m\omega_0^2\chi''$ (màu nhấn) của @eq:ctr-oscillator-parts theo $\omega/\omega_0$, với cùng độ tắt dần. Trong hình động, các thanh trượt đặt $\omega_0$ và $\gamma$; các cực điểm di chuyển, và $\chi'$, $\chi''$ cùng sự đáp lại với một cú hích đi theo.
:::

## Sự đáp lại với một cú hích bằng thặng dư

Với $t < 0$ thừa số $e^{i\omega t}$ của @eq:ctr-g-from-chi nhỏ trong nửa mặt phẳng dưới: tại $\omega = u - iv$ độ lớn của nó là $e^{vt}$. Khép trục thực ở đó bằng một nửa đường tròn, được đi theo chiều kim đồng hồ (@fig:ctr-impulse). Vì $\chi$ giảm như $1/|\omega|^2$, nửa đường tròn không thêm gì khi bán kính của nó tăng, theo cận của @sec:ctr-residues. Đường đi không bao cực điểm nào, nên $G(t) = 0$ với $t < 0$: định lí thặng dư trả lại tính nhân quả từ vị trí của các cực điểm.

Với $t > 0$, khép đường đi trong nửa mặt phẳng trên, ngược chiều kim đồng hồ, quanh cả hai cực điểm. Với $\omega_0^2 - \omega^2 + 2i\gamma\omega = -(\omega - \omega_+)(\omega - \omega_-)$ và $\omega_+ - \omega_- = 2\omega_\mathrm{d}$, các thặng dư của $\chi e^{i\omega t}$ là $-e^{i\omega_+ t}/(2m\omega_\mathrm{d})$ tại $\omega_+$ và $e^{i\omega_- t}/(2m\omega_\mathrm{d})$ tại $\omega_-$. Vậy
$$ G(t) = \frac{2\pi i}{2\pi}\,\frac{e^{i\omega_- t} - e^{i\omega_+ t}}{2m\omega_\mathrm{d}} = \frac{i\,e^{-\gamma t}\bigl(e^{-i\omega_\mathrm{d}t} - e^{i\omega_\mathrm{d}t}\bigr)}{2m\omega_\mathrm{d}} = \frac{e^{-\gamma t}\sin\omega_\mathrm{d}t}{m\omega_\mathrm{d}} . $$ {#eq:ctr-kick-response}
Phần ảo $\gamma$ của các cực điểm là tốc độ tắt của dao động, và phần thực $\pm\omega_\mathrm{d}$ của chúng là tần số góc của nó. Một cực điểm gần trục thực hơn thì ngân lâu hơn. Trong F3, Chương 13, cùng chuyển động này là nghiệm tự do bắt đầu tại $x = 0$ với vận tốc $J/m$.

::: figure fig:ctr-impulse {fig=f4-02-impulse width=1}
(a) Với $t < 0$ đường đi khép trong nửa mặt phẳng dưới, nơi $e^{i\omega t}$ nhỏ, và không bao cực điểm nào. (b) Với $t > 0$ nó khép trong nửa mặt phẳng trên, quanh cả hai cực điểm $\pm\omega_\mathrm{d} + i\gamma$ (các chấm). (c) Vật của @ex:ctr-kick: vị trí $x$ của nó (màu nhấn) theo thời gian, nằm giữa các đường bao $\pm(J/m\omega_\mathrm{d})\,e^{-\gamma t}$ (nét đứt); nó bằng không trước cú hích tại $t = 0$, và chấm đánh dấu cực đại đầu tiên của nó.
:::

::: example ex:ctr-kick (Một vật bị hích)
Một vật \qty{0.50}{kg} gắn trên một lò xo \qty{12.5}{N/m}, với tốc độ tắt dần $\gamma = \qty{0.40}{s^{-1}}$, nằm yên tại $x = 0$. Tại $t = 0$ một cái búa truyền cho nó xung lượng $J = \qty{0.10}{N s}$. Tìm các cực điểm của đáp ứng của nó, chuyển động của nó và cực đại đầu tiên của nó.

*Ước lượng.* Không có tắt dần, vật sẽ rời đi với \qty{0.20}{m/s} và dao động với $\omega_0 = \qty{5}{s^{-1}}$, nên với biên độ \qty{0.04}{m}, đạt được sau một phần tư chu kì, khoảng \qty{0.31}{s}. Trong thời gian đó sự tắt dần lấy đi khoảng một phần tám. Hãy chờ đợi khoảng \qty{3.5}{cm}.

*Lời giải.* Ở đây $\omega_0 = \sqrt{12{,}5/0{,}50}\,\unit{s^{-1}} = \qty{5}{s^{-1}}$ và $\omega_\mathrm{d} = \sqrt{25 - 0{,}16}\,\unit{s^{-1}} = \qty{4.983974}{s^{-1}}$, nên các cực điểm nằm tại $\omega = \pm 4{,}983974 + 0{,}40\,i$ tính bằng $\unit{s^{-1}}$, trong nửa mặt phẳng trên. Theo @eq:ctr-kick-response, với $t > 0$,
$$ x(t) = \frac{J}{m\omega_\mathrm{d}}\,e^{-\gamma t}\sin\omega_\mathrm{d}t , \qquad \frac{J}{m\omega_\mathrm{d}} = \frac{0.10}{0.50 \times 4.983974}\ \mathrm{m} = \qty{0.0401286}{m} , $$
và $x = 0$ với $t < 0$. Cực đại đầu tiên nằm ở chỗ $\dot x = 0$, nên $\tan\omega_\mathrm{d}t_1 = \omega_\mathrm{d}/\gamma = 12{,}459935$. Điều này cho $\omega_\mathrm{d}t_1 = 1{,}490711$ và $t_1 = \qty{0.299101}{s}$. Tại đó $\sin\omega_\mathrm{d}t_1 = \omega_\mathrm{d}/\omega_0 = 0{,}996795$ và $e^{-\gamma t_1} = e^{-0{,}119640} = 0{,}887239$, nên
$$ x(t_1) = 0.0401286 \times 0.887239 \times 0.996795\ \mathrm{m} = \qty{0.0354896}{m} = \qty{3.549}{cm} . $$

*Kiểm tra.* Vận tốc ngay sau cú hích là $\dot x(0) = 0{,}0401286 \times 4{,}983974\ \unit{m/s} = \qty{0.200000}{m/s} = J/m$, đúng như cú hích đòi hỏi. Dao động tắt còn một nửa sau $\ln 2/\gamma = \qty{1.73}{s}$, khoảng 1,4 chu kì \qty{1.26}{s} (@fig:ctr-impulse).
:::

::: check chk:ctr-response
1. Các cực điểm của $\chi$ nằm ở đâu với $\omega_0 = \qty{5}{s^{-1}}$ và $\gamma = \qty{3}{s^{-1}}$? Và với $\gamma = \qty{13}{s^{-1}}$?
2. Một hàm đáp ứng có một cực điểm tại $\omega = 2 - 0{,}1i$. Nó có thể là đáp ứng của một hệ nhân quả không, theo quy ước $e^{i\omega t}$ của cuốn sách này?
3. Vì sao nửa đường tròn trong nửa mặt phẳng dưới không thêm gì vào @eq:ctr-g-from-chi với $t < 0$, và vì sao không thể dùng nó với $t > 0$?
4. Hai dao động tử có cùng $\omega_0$; các cực điểm của một dao động tử cách trục thực xa gấp đôi các cực điểm của dao động tử kia. Sự đáp lại với một cú hích của chúng khác nhau thế nào?
:::
