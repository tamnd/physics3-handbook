---
title: Bộ lọc tích cực
source: content/E2-electronics/05-operational-amplifiers/05-opa-filters.md
source_hash: "e7c32a58"
translator: agent
reviewed_by: ""
---

Các bộ lọc của Chương 2 chỉ gồm điện trở, tụ điện và cuộn cảm. Trừ khi ở gần một cộng hưởng, không bộ lọc nào trong số đó có hệ số khuếch đại lớn hơn 1, và mỗi bộ lọc làm tải cho tầng đứng trước nó. Một cuộn cảm cho tần số thấp lại to và nặng. Bộ khuếch đại thuật toán gỡ cả ba rắc rối cùng một lúc. Mục này dựng một bộ lọc bậc một có khuếch đại chỉ trong một tầng, rồi một bộ lọc thông thấp bậc hai không cần cuộn cảm nào.

Cũng như ở @sec:opa-integrator, bộ khuếch đại thuật toán chạy bằng một nguồn $\qty{5}{V}$, với mức chuẩn $V_\mathrm{ref} = \qty{2.5}{V}$, và mọi hiệu điện thế đều đo từ mức chuẩn.

::: figure fig:opa-active-filters {fig=e2-05-active-filters width=1}
Hai bộ lọc tích cực. (a) Một bộ lọc thông dải bậc một có khuếch đại: bộ khuếch đại đảo có $C_\mathrm{in}$ mắc nối tiếp với $R_\mathrm{in}$ và $C_\mathrm{f}$ mắc song song với $R_\mathrm{f}$. (b) Bộ lọc thông thấp Sallen-Key có hệ số khuếch đại 1. Hai điện trở $R$ mắc nối tiếp, $C_1$ đi từ điểm giữa của chúng tới đầu ra, và $C_2$ đi từ đầu vào không đảo xuống đất. Bộ khuếch đại thuật toán ở (b) là một bộ lặp điện áp.
:::

## Bộ lọc bậc một có khuếch đại

Hãy bắt đầu từ bộ khuếch đại đảo của @eq:opa-inverting, và cho phép cả hai điện trở của nó là tổng trở. Cách tính ở @sec:opa-amplifiers chỉ dùng đất ảo và quy tắc rằng các đầu vào không nhận dòng điện. Nó cũng đúng với phasor, nên hệ số khuếch đại là $H = -Z_\mathrm{f}/Z_\mathrm{in}$.

Mắc một tụ $C_\mathrm{f}$ song song với $R_\mathrm{f}$, như ở @fig:opa-active-filters(a). Ở tần số thấp, tụ gần như không mang dòng điện nào, và hệ số khuếch đại là $-R_\mathrm{f}/R_\mathrm{in}$. Ở tần số cao, tụ nối tắt mạch hồi tiếp, và hệ số khuếch đại giảm. Mắc một tụ $C_\mathrm{in}$ nối tiếp với $R_\mathrm{in}$, và các tần số thấp cũng bị cắt.

::: derivation der:opa-bandpass (Bộ lọc thông dải dùng một bộ khuếch đại thuật toán)
Mạch hồi tiếp gồm $R_\mathrm{f}$ và $C_\mathrm{f}$ mắc song song, $Z_\mathrm{f} = R_\mathrm{f}/(1 + \mathrm{i}\omega\tau_\mathrm{f})$ với $\tau_\mathrm{f} = R_\mathrm{f}C_\mathrm{f}$. Đầu vào gồm $R_\mathrm{in}$ và $C_\mathrm{in}$ mắc nối tiếp, $Z_\mathrm{in} = (1 + \mathrm{i}\omega\tau_\mathrm{in})/(\mathrm{i}\omega C_\mathrm{in})$ với $\tau_\mathrm{in} = R_\mathrm{in}C_\mathrm{in}$. Chia hai tổng trở cho nhau, rồi nhân cả tử lẫn mẫu với $R_\mathrm{in}$:
$$ H(\omega) = -\frac{R_\mathrm{f}}{R_\mathrm{in}}\cdot\frac{\mathrm{i}\omega\tau_\mathrm{in}}{1 + \mathrm{i}\omega\tau_\mathrm{in}}\cdot\frac{1}{1 + \mathrm{i}\omega\tau_\mathrm{f}} . $$ {#eq:opa-bandpass}
Thừa số ở giữa là bộ lọc thông cao RC của @sec:sig-frequency-response, có tần số gãy $f_\mathrm{in} = 1/(2\pi\tau_\mathrm{in})$, và thừa số cuối là bộ lọc thông thấp RC có tần số gãy $f_\mathrm{f} = 1/(2\pi\tau_\mathrm{f})$.
:::

Hệ số khuếch đại của @eq:opa-bandpass là chuỗi bộ lọc của @fig:sig-cascade nhân với $-R_\mathrm{f}/R_\mathrm{in}$, được dựng chỉ trong một tầng. Hai thừa số RC không làm tải cho nhau, vì đất ảo đứng giữa chúng. Đầu ra lấy thẳng từ bộ khuếch đại thuật toán, nên tầng sau cũng không làm tải cho nó được.

::: definition def:opa-active-filter (Bộ lọc tích cực)
**Bộ lọc tích cực** là một bộ lọc được dựng quanh một bộ khuếch đại, ở đây là một bộ khuếch đại thuật toán, với các điện trở và tụ điện ở mạch hồi tiếp hoặc ở đầu vào của nó. Hệ số khuếch đại trong dải thông của nó có thể lớn hơn 1, và đầu ra của nó có thể cấp cho tầng sau mà không đổi dạng.
:::

::: example ex:opa-band (Một dải cho tiếng nói)
*Bài toán.* Tầng ở @fig:opa-active-filters(a) có $R_\mathrm{in} = \qty{10}{kΩ}$, $C_\mathrm{in} = \qty{100}{nF}$, $R_\mathrm{f} = \qty{100}{kΩ}$ và $C_\mathrm{f} = \qty{470}{pF}$. Tìm hai tần số gãy, hệ số khuếch đại ở giữa dải, và hệ số khuếch đại ở $\qty{1}{kHz}$.

*Lời giải.* $\tau_\mathrm{in} = \qty{1.0}{ms}$, nên $f_\mathrm{in} = \qty{159}{Hz}$. $\tau_\mathrm{f} = \qty{47}{µs}$, nên $f_\mathrm{f} = \qty{3.39}{kHz}$. Giữa hai tần số ấy, hệ số khuếch đại gần bằng $R_\mathrm{f}/R_\mathrm{in} = 10$, tức $20$ dB, và dấu trừ làm tín hiệu bị đảo. Ở $\qty{1}{kHz}$, hai thừa số của @eq:opa-bandpass có độ lớn $6{,}28/\sqrt{1 + 6{,}28^2} = 0{,}988$ và $1/\sqrt{1 + 0{,}295^2} = 0{,}959$, nên $\lvert H\rvert = 9{,}47$, tức $19{,}5$ dB.

*Kiểm tra.* Hai tần số gãy chỉ cách nhau $21$ lần, nên trong dải không thừa số nào đạt tới 1. Hệ số khuếch đại lớn nhất là $9{,}55$, ở $\qty{734}{Hz}$, trung bình nhân của hai tần số gãy, như trên @fig:opa-filter-gain(a).
:::

Với một nguồn, tụ $C_\mathrm{in}$ còn làm thêm một việc. Nó chặn phần không đổi của đầu vào, nên đầu vào có thể nằm ở mức bất kì, ở đất hay ở $V_\mathrm{ref}$. Ở tần số không, hệ số khuếch đại bằng 0, và đầu ra nằm yên ở $V_\mathrm{ref}$, giữa dải của nó.

Điện trở vào của tầng ít nhất bằng $R_\mathrm{in}$, vì đầu kia của $R_\mathrm{in}$ là đất ảo. Nó bằng $\qty{10}{kΩ}$ trong dải, và tăng lên ở tần số thấp, nơi $C_\mathrm{in}$ chiếm ưu thế. Một nguồn tín hiệu cỡ vài trăm ôm, như card âm thanh, cấp cho nó dễ dàng.

## Bộ lọc thông thấp Sallen-Key

Một bộ lọc thông thấp bậc hai giảm $40$ dB mỗi đêcac, nhanh gấp đôi mạch RC. @sec:sig-second-order đã dựng một bộ lọc như thế từ một cuộn cảm và một tụ điện. Với $C = \qty{100}{nF}$, muốn có tần số gãy ở $\qty{100}{Hz}$ thì cần một cuộn cảm $L = 1/(\omega_0^2C) = \qty{25}{H}$. Đó là một cuộn cảm nặng, tự nó đã có điện trở lớn. Mạch ở @fig:opa-active-filters(b) cho cùng đáp ứng ấy chỉ với hai điện trở, hai tụ điện và một bộ lặp điện áp. Mạch được công bố năm 1955, như một cách làm bộ lọc dốc ở tần số thấp mà không cần cuộn cảm [@sallen1955].

Ở tần số thấp, cả hai tụ gần như không mang dòng điện nào, và bộ lặp cho đầu vào đi qua với hệ số khuếch đại 1. Ở tần số cao, $C_2$ nối tắt đầu vào không đảo xuống đất. Gần tần số gãy, $C_1$ đưa một phần đầu ra trở về nút giữa. Hồi tiếp này quyết định hình dạng của chỗ gãy.

::: derivation der:opa-sallen-key (Hệ số khuếch đại của bộ lọc thông thấp Sallen-Key)
Gọi hai điện trở là $R_1$, nối với đầu vào, và $R_2$; gọi hiệu điện thế ở nút giữa của chúng là $v_\mathrm{m}$. Bộ lặp làm cho $v_+ = v_\mathrm{out}$, và $v_+$ không nhận dòng điện. Vậy toàn bộ dòng điện của $R_2$ đi vào $C_2$: $(v_\mathrm{m} - v_\mathrm{out})/R_2 = \mathrm{i}\omega C_2 v_\mathrm{out}$, và $v_\mathrm{m} - v_\mathrm{out} = \mathrm{i}\omega R_2C_2v_\mathrm{out}$. Ở nút giữa, dòng điện của $R_1$ chia cho $R_2$ và $C_1$, hai linh kiện cùng kết thúc ở $v_\mathrm{out}$:
$$ \frac{v_\mathrm{in} - v_\mathrm{m}}{R_1} = (v_\mathrm{m} - v_\mathrm{out})\left(\frac{1}{R_2} + \mathrm{i}\omega C_1\right) . $$
Thay $v_\mathrm{m} - v_\mathrm{out}$ vào rồi giải ra tỉ số:
$$ H(\omega) = \frac{1}{1 - \omega^2R_1R_2C_1C_2 + \mathrm{i}\omega C_2(R_1 + R_2)} . $$ {#eq:opa-sallen-key}
Đây là @eq:sig-lowpass2 với $x = \omega/\omega_0$, trong đó
$$ \omega_0 = \frac{1}{\sqrt{R_1R_2C_1C_2}} , \qquad Q = \frac{\sqrt{R_1R_2C_1C_2}}{C_2(R_1 + R_2)} . $$ {#eq:opa-sallen-key-q}
Với $R_1 = R_2 = R$, các biểu thức trở thành $\omega_0 = 1/(R\sqrt{C_1C_2})$ và $Q = \tfrac{1}{2}\sqrt{C_1/C_2}$.
:::

Hệ số phẩm chất chỉ phụ thuộc vào tỉ số của hai tụ. Hai tụ bằng nhau cho $Q = 0{,}5$, một chỗ gãy mềm. $C_1 = 2C_2$ cho $Q = 1/\sqrt{2}$, đáp ứng phẳng của bộ lọc Butterworth ở @sec:sig-second-order. Một tỉ số lớn hơn cho một đỉnh, như mạch RLC có điện trở nhỏ.

::: example ex:opa-sallen-key (Một bộ lọc thông thấp Sallen-Key ở 1 kHz)
*Bài toán.* Một bộ lọc thông thấp Sallen-Key có $R_1 = R_2 = \qty{10}{kΩ}$, $C_1 = \qty{22}{nF}$ và $C_2 = \qty{10}{nF}$. Tìm tần số gãy và $Q$ của nó, rồi so sánh hệ số khuếch đại của nó ở $\qty{10}{kHz}$ với hệ số khuếch đại của một bộ lọc thông thấp RC có cùng tần số gãy.

*Lời giải.* $\sqrt{C_1C_2} = \qty{14.8}{nF}$, nên $f_0 = 1/(2\pi R\sqrt{C_1C_2}) = \qty{1.07}{kHz}$. $Q = \tfrac{1}{2}\sqrt{2{,}2} = 0{,}742$, cao hơn giá trị Butterworth một chút. Ở $\qty{10}{kHz}$, $x = 9{,}32$, và @eq:opa-sallen-key cho $\lvert H\rvert = 0{,}0115$, tức $-38{,}8$ dB. Bộ lọc thông thấp RC cho $1/\sqrt{1 + 9{,}32^2} = 0{,}107$, tức $-19{,}4$ dB.

*Kiểm tra.* Cao hơn tần số gãy một đêcac, bộ lọc bậc hai thấp hơn bộ lọc bậc một khoảng $20$ dB, đúng như hai độ dốc cho biết. Theo @eq:sig-peak, đỉnh chỉ là $1{,}004$, tức $+0{,}04$ dB: dải thông phẳng trong phạm vi dung sai của linh kiện.
:::

::: figure fig:opa-filter-gain {fig=e2-05-filter-gain width=1}
Đồ thị Bode của hệ số khuếch đại của các bộ lọc ở @fig:opa-active-filters. (a) Bộ lọc thông dải của @ex:opa-band, với đường phác bằng các đoạn thẳng vẽ nét đứt. Đường phác nằm phẳng ở $20$ dB từ $\qty{159}{Hz}$ tới $\qty{3.39}{kHz}$ và dốc $20$ dB mỗi đêcac ở mỗi bên. Đường thật đạt đỉnh ở $19{,}6$ dB. (b) Bộ lọc thông thấp Sallen-Key của @ex:opa-sallen-key (nét liền) và một bộ lọc thông thấp RC có cùng tần số gãy, $\qty{1.07}{kHz}$ (nét đứt). Cao hơn tần số gãy một đêcac, bộ lọc Sallen-Key thấp hơn $19$ dB.
:::

Tụ $\qty{22}{nF}$ là giá trị gần nhất trong dãy E12 với tụ $\qty{20}{nF}$ của đáp ứng Butterworth, và nó đủ gần. Linh kiện có dung sai $5$ % làm tần số gãy và $Q$ dịch đi vài phần trăm, điều mà một đồ thị theo đêxiben gần như không thấy.

## Các tầng nối thành chuỗi, và các giới hạn

Đầu ra của một bộ lọc tích cực lấy từ bộ khuếch đại thuật toán, nên một chuỗi các tầng tích cực nhân các đáp ứng của chúng với nhau mà không làm tải cho nhau. Hai tầng Sallen-Key nối tiếp nhau tạo thành một bộ lọc bậc bốn, giảm $80$ dB mỗi đêcac. Đặt bộ lọc thông dải của @ex:opa-band trước bộ lọc thông thấp của @ex:opa-sallen-key. Chuỗi này cho qua một dải từ $\qty{159}{Hz}$ tới khoảng $\qty{1}{kHz}$, với hệ số khuếch đại 10 và một sườn trên dốc. Tầng Sallen-Key cho mức không đổi của đầu vào đi qua, nên nó phải đứng sau bộ lọc thông dải, vốn có đầu ra nằm yên ở $V_\mathrm{ref}$.

Hai quy tắc vàng chỉ đúng khi bộ khuếch đại thuật toán còn dư hệ số khuếch đại, mà hệ số khuếch đại của nó giảm theo tần số, như @sec:opa-real cho thấy. Một bộ lọc có tần số gãy gần tích hệ số khuếch đại và dải thông của bộ khuếch đại thuật toán sẽ không có tần số gãy lẫn $Q$ đúng. Ở xa phía trên tần số gãy, một bộ lọc Sallen-Key thật cũng ngừng giảm. Tín hiệu rò thẳng qua $C_1$ tới đầu ra, nơi bộ khuếch đại thuật toán giữ kém chắc hơn khi hệ số khuếch đại của nó cạn dần. Với các tần số gãy của mục này, gần $\qty{1}{kHz}$, MCP6002 còn dư hệ số khuếch đại khoảng một nghìn lần.

::: check chk:opa-filters
1. Một tầng thông dải như ở @fig:opa-active-filters(a) có $R_\mathrm{in} = \qty{4.7}{kΩ}$, $C_\mathrm{in} = \qty{1.0}{\mu F}$, $R_\mathrm{f} = \qty{47}{kΩ}$ và $C_\mathrm{f} = \qty{1.0}{nF}$. Tìm hai tần số gãy và hệ số khuếch đại ở giữa dải, tính bằng dB.
2. Một bộ lọc thông thấp Sallen-Key có $R_1 = R_2 = \qty{10}{kΩ}$ và $C_1 = C_2 = \qty{10}{nF}$. Tìm $f_0$ và $Q$. Chỗ gãy của nó sắc hơn hay mềm hơn chỗ gãy của bộ lọc Butterworth?
3. Với $C_2 = \qty{4.7}{nF}$, tụ $C_1$ nào cho đáp ứng Butterworth? Bạn sẽ lấy giá trị nào trong dãy E12, và nó cho $Q$ bằng bao nhiêu?
4. Vì sao có thể nối hai tầng tích cực thành chuỗi mà đáp ứng của tầng này không bị tầng kia làm thay đổi, còn hai bộ lọc RC thì không?
:::
