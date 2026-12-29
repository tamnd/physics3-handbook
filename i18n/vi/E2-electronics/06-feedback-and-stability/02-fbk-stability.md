---
title: Tính ổn định
source: content/E2-electronics/06-feedback-and-stability/02-fbk-stability.md
source_hash: "0d2c848b"
translator: agent
reviewed_by: ""
---

Mục trước coi hệ số khuếch đại vòng $L$ là một số dương lớn. Điều đó chỉ đúng ở tần số thấp. Mọi khối thật đều làm tín hiệu trễ đi một chút, và độ trễ biến thành một góc pha tăng theo tần số. Đến một tần số nào đó, tín hiệu hồi tiếp về muộn nửa chu kì. Khi đó nút, vốn trừ nó khỏi đầu vào, thực ra lại cộng nó vào. Mục này tìm xem khi nào một vòng như thế vẫn êm, khi nào nó rung, và khi nào nó bật thành dao động. Cuối mục là bộ khuếch đại điốt quang của Chương 5, mạch đã rung cho tới khi được thêm một tụ điện nhỏ.

## Hồi tiếp cộng vào

Một hàm sin quay về muộn nửa chu kì thì đã bị lật ngược. Pha của nó là $-180^\circ$, mà nút lại trừ nó đi, nên nó cộng vào đầu vào. Trong @eq:fbk-loop, đó là một hệ số khuếch đại vòng bằng một số thực âm. Mẫu số $1 + L$ nhỏ lại, và gần $L = -1$ vòng kín có hệ số khuếch đại lớn hơn khối thuận rất nhiều.

::: definition def:fbk-positive (Hồi tiếp dương)
Một vòng có **hồi tiếp dương** ở một tần số khi tín hiệu quay về cộng thêm vào sự thay đổi đã gây ra nó. Trên @fig:fbk-block điều này xảy ra ở chỗ pha của hệ số khuếch đại vòng $L$ bằng $\pm 180^\circ$.
:::

Điều gì xảy ra với một tín hiệu nhỏ đi vòng quanh một vòng như thế? Nếu $\lvert L\rvert < 1$, mỗi lượt làm nó nhỏ đi, và nó tắt dần. Nếu đúng $\lvert L\rvert = 1$ thì $1 + L = 0$, và tín hiệu quay về y nguyên sau mỗi lượt. Khi đó vòng cho ra tín hiệu mà không cần đầu vào nào. Với các vòng trong cuốn sách này, nếu $\lvert L\rvert > 1$ thì tín hiệu lớn lên sau mỗi lượt cho tới khi một bộ phận nào đó trong vòng bị xén. Đó là một mạch dao động, và @sec:fbk-oscillators sẽ cố ý dựng vài mạch như vậy. Trong một bộ khuếch đại, đó là một lỗi.

Hồi tiếp dương không phải lúc nào cũng là lỗi. Một vòng có $\lvert L\rvert > 1$ ở tần số không sẽ nhảy về một đầu trong khoảng làm việc của nó và nằm luôn ở đó. Một mạch nhớ một bit làm việc theo cách này. Chương này cần trường hợp kia: một vòng định làm hồi tiếp âm nhưng lại thành dương ở tần số cao.

## Độ dự trữ pha

Harry Nyquist tìm ra phép thử cho một vòng như thế vào năm 1932 [@nyquist1932]. Với các vòng trong cuốn sách này, có độ lớn chỉ giảm khi tần số tăng, phép thử có dạng đơn giản trên đồ thị Bode. Có những vòng mà độ lớn lại tăng lên ở tần số cao hơn. Chúng có thể ổn định dù $\lvert L\rvert > 1$ ở chỗ pha bằng $-180^\circ$, và cần đến phép thử đầy đủ. Hãy tìm tần số mà tại đó độ lớn của hệ số khuếch đại vòng giảm qua 1. Nếu pha ở đó vẫn còn trên $-180^\circ$ thì vòng ổn định. Khoảng cách tới $-180^\circ$ cho biết vòng êm đến đâu.

::: definition def:fbk-phase-margin (Độ dự trữ pha)
**Độ dự trữ pha** $\varphi_\mathrm{m}$ của một vòng bằng $180^\circ$ cộng với pha của hệ số khuếch đại vòng tại tần số cắt của vòng $f_\mathrm{x}$, nơi $\lvert L\rvert = 1$. Một vòng có $\varphi_\mathrm{m} > 0$ thì ổn định; độ dự trữ càng nhỏ, vòng kín của nó càng rung nhiều.
:::

Một thừa số $1/(1 + \mathrm{i}f/f_\mathrm{c})$, bộ lọc thông thấp của @eq:sig-lowpass, được gọi là một *cực* tại $f_\mathrm{c}$. Trên $f_\mathrm{c}$, độ lớn của nó giảm theo $1/f$, còn pha của nó tiến tới $-90^\circ$ nhưng không bao giờ vượt quá. MCP6002 có một cực, ở $\qty{2.5}{Hz}$, nên trên đó $A = f_\mathrm{GBW}/(\mathrm{i}f)$, theo @eq:opa-bandwidth. Khi khối hồi tiếp chỉ có điện trở, $\beta_\mathrm{f}$ không có pha, nên độ dự trữ là $90^\circ$. Một vòng có một cực không bao giờ dao động được. Vì thế các hãng sản xuất cố ý cho bộ khuếch đại thuật toán một cực chậm. Mọi mạch của Chương 5 đều an toàn vì lẽ đó.

Chỉ cần thêm một cực thứ hai là đủ gây rắc rối. Mỗi cực thêm tối đa $-90^\circ$, nên hai cực đưa pha tới gần $-180^\circ$ ở tần số cao. Xét vòng $L = (f_\mathrm{u}/\mathrm{i}f)/(1 + \mathrm{i}f/f_2)$. Thừa số đầu là bộ khuếch đại thuật toán trên cực của nó, và nếu đứng riêng, độ lớn của nó sẽ cắt 1 tại $f_\mathrm{u}$. Thừa số thứ hai là một cực tại $f_2$. @fig:fbk-margin vẽ vòng này.

::: figure fig:fbk-margin {fig=e2-06-margin width=1 interactive=fbk-margin}
Một vòng có hai cực, $L = (f_\mathrm{u}/\mathrm{i}f)/(1 + \mathrm{i}f/f_2)$, với $f_2 = 0{,}71f_\mathrm{u}$; tần số tính theo đơn vị $f_\mathrm{u}$. (a) Độ lớn của $L$ giảm theo $1/f$, rồi theo $1/f^2$ trên $f_2$ (nét đứt), và cắt 1 tại $f_\mathrm{x} = 0{,}71f_\mathrm{u}$. (b) Pha giảm từ $-90^\circ$ về phía $-180^\circ$. Tại $f_\mathrm{x}$ pha bằng $-135^\circ$, để lại độ dự trữ pha $\varphi_\mathrm{m} = 45^\circ$. Trong hình động, bạn dời cực thứ hai và đọc độ dự trữ, hệ số phẩm chất của vòng kín và độ vọt lố của nó.
:::

::: derivation der:fbk-two-pole (Vòng kín của một vòng có hai cực) {lean="none: physics3-lean does not state the closed loop of two poles yet; it is asked for, with its quality factor and the phase margin"}
Với vòng của @fig:fbk-margin, vòng kín nhìn từ khối hồi tiếp là
$$ \beta_\mathrm{f}G = \frac{L}{1 + L} = \frac{1}{1 + 1/L} = \frac{1}{1 + \mathrm{i}f/f_\mathrm{u} - f^2/(f_\mathrm{u}f_2)} . $$
Biểu thức này có dạng bộ lọc thông thấp hai cực của @eq:sig-lowpass2, $1/(1 - x^2 + \mathrm{i}x/Q)$ với $x = f/f_\mathrm{n}$. So sánh hai số hạng ta được
$$ f_\mathrm{n} = \sqrt{f_\mathrm{u}f_2} , \qquad Q = \sqrt{\frac{f_\mathrm{u}}{f_2}} . $$ {#eq:fbk-two-pole}
Tần số cắt là nghiệm của $\lvert L\rvert = 1$, và ở đó pha bằng $-90^\circ - \arctan(f_\mathrm{x}/f_2)$, nên $\varphi_\mathrm{m} = 90^\circ - \arctan(f_\mathrm{x}/f_2)$.
:::

Cực thứ hai càng thấp thì $Q$ càng lớn. Chương 2 đã cho thấy điều đó nghĩa là gì: một đỉnh trong hệ số khuếch đại và một bước nhảy rung trong khoảng $Q$ chu kì. Bảng dưới đây nối độ dự trữ với sự rung, cùng độ vọt lố của bước nhảy tính theo @eq:sig-step2.

| $f_2/f_\mathrm{u}$ | $f_\mathrm{x}/f_\mathrm{u}$ | $\varphi_\mathrm{m}$ | $Q$ | Độ vọt lố |
| --- | --- | --- | --- | --- |
| 4 | 0,97 | $76^\circ$ | 0,50 | không có |
| 2 | 0,91 | $66^\circ$ | 0,71 | 4,3 % |
| 1,5 | 0,87 | $60^\circ$ | 0,82 | 8,8 % |
| 1 | 0,79 | $52^\circ$ | 1,00 | 16 % |
| 0,71 | 0,71 | $45^\circ$ | 1,19 | 23 % |
| 0,125 | 0,34 | $20^\circ$ | 2,83 | 57 % |

Người thiết kế đòi độ dự trữ ít nhất $45^\circ$, và $60^\circ$ ở nơi cần một bước nhảy gọn. Dưới $45^\circ$, bước nhảy vọt lố từ một phần tư trở lên. Độ dự trữ chỉ vài độ cho một vòng rung nhiều chu kì sau mỗi cú hích.

Độ dự trữ còn cho biết vòng kín có đỉnh cao bao nhiêu. Tại $f_\mathrm{x}$ hệ số khuếch đại vòng có độ lớn 1 và pha $\varphi_\mathrm{m} - 180^\circ$, nên $L = -\mathrm{e}^{\mathrm{i}\varphi_\mathrm{m}}$ và $\lvert 1 + L\rvert = 2\sin(\varphi_\mathrm{m}/2)$. Vì $G = (L/\beta_\mathrm{f})/(1 + L)$,
$$ \lvert G(f_\mathrm{x})\rvert = \frac{1/\beta_\mathrm{f}}{2\sin(\varphi_\mathrm{m}/2)} . $$ {#eq:fbk-peak}
Với $60^\circ$, hệ số khuếch đại tại $f_\mathrm{x}$ vẫn bằng giá trị lí tưởng $1/\beta_\mathrm{f}$. Với $45^\circ$ nó gấp 1,31 lần, và với $2{,}7^\circ$ nó gấp 21 lần.

## Bộ khuếch đại điốt quang bị rung

Chương 5 dựng một bộ khuếch đại điốt quang với $R_\mathrm{f} = \qty{1}{MΩ}$ và mắc $\qty{10}{pF}$ song song với điện trở. Vì sao cần tụ điện ấy? Chương 5 để dành lí do cho sau này. BPW34 có điện dung $C_\mathrm{d} = \qty{70}{pF}$ ở $\qty{0}{V}$ [@vishay2011bpw34], và chính điện dung này là cực thứ hai.

::: example ex:fbk-tia (Bộ khuếch đại điốt quang không có tụ điện)
*Bài toán.* Một MCP6002 có $R_\mathrm{f} = \qty{1}{MΩ}$ nối từ đầu ra về đầu vào đảo, và một BPW34 có $C_\mathrm{d} = \qty{70}{pF}$ nối từ đầu vào đó xuống mức tham chiếu. Tìm hệ số khuếch đại vòng, tần số cắt và độ dự trữ pha của nó. Đầu ra đáp lại một bước nhảy ánh sáng ra sao?

*Lời giải.* Khối hồi tiếp là cầu chia của $R_\mathrm{f}$ và $C_\mathrm{d}$:
$$ \beta_\mathrm{f} = \frac{1}{1 + \mathrm{i}f/f_\mathrm{p}} , \qquad f_\mathrm{p} = \frac{1}{2\pi R_\mathrm{f}C_\mathrm{d}} = \qty{2274}{Hz} . $$
Trên $\qty{2.5}{Hz}$, bộ khuếch đại thuật toán cho $A = f_\mathrm{GBW}/(\mathrm{i}f)$, nên $L = A\beta_\mathrm{f}$ là vòng hai cực với $f_\mathrm{u} = \qty{1}{MHz}$ và $f_2 = \qty{2274}{Hz}$. Vì $f_2 \ll f_\mathrm{u}$, tần số cắt ở gần $\sqrt{f_\mathrm{u}f_2} = \qty{47.7}{kHz}$. Pha ở đó là $-90^\circ - \arctan(47{,}7/2{,}27) = -177{,}3^\circ$, nên độ dự trữ là $2{,}7^\circ$. Theo @eq:fbk-two-pole, $Q = \sqrt{10^6/2274} = 21$. Một bước nhảy ánh sáng lẽ ra đẩy đầu ra đi $\qty{1.5}{V}$ lại làm nó nhảy tới $\qty{2.89}{V}$, quá 93 %. Sau đó nó rung ở $\qty{47.7}{kHz}$, và sau $2Q/(2\pi f_\mathrm{n}) = \qty{0.14}{ms}$ dao động mới chỉ còn $1/\mathrm{e}$.

*Kiểm tra.* Với độ dự trữ nhỏ, @eq:fbk-peak cho đỉnh $1/(2\sin 1{,}35^\circ) = 21$, bằng đúng $Q$. Dao động ở tần số $f_\mathrm{n}$, gần $f_\mathrm{x}$, như ở mọi vòng có ít độ dự trữ. Bộ khuếch đại này đã gần thành một mạch dao động.
:::

::: figure fig:fbk-tia-ring {fig=e2-06-tia-ring width=1}
Đầu ra của bộ khuếch đại điốt quang sau khi dòng quang tăng vọt $\qty{1.5}{\mu A}$, theo một mô hình của vòng với MCP6002 và $C_\mathrm{d} = \qty{70}{pF}$. (a) Không có tụ điện song song với $R_\mathrm{f}$, đầu ra nhảy tới $\qty{2.89}{V}$ và rung ở $\qty{47.7}{kHz}$, vẫn còn thấy rõ ở cuối khoảng $\qty{200}{\mu s}$ được vẽ. (b) Với $C_\mathrm{f} = \qty{2}{pF}$ (nét đứt) nó vọt lố 35 %. Với $\qty{5}{pF}$ (nét màu) nó vọt lố 2,9 % và ổn định trong phạm vi 1 % sau $\qty{23}{\mu s}$. Với $\qty{10}{pF}$ (nét mực) nó tăng lên mà không vọt lố và ổn định sau $\qty{42}{\mu s}$.
:::

Một tụ điện $C_\mathrm{f}$ song song với $R_\mathrm{f}$ chữa được vòng. Khối hồi tiếp trở thành
$$ \beta_\mathrm{f} = \frac{1 + \mathrm{i}f/f_\mathrm{z}}{1 + \mathrm{i}f/f_\mathrm{p}'} , \qquad f_\mathrm{z} = \frac{1}{2\pi R_\mathrm{f}C_\mathrm{f}} , \quad f_\mathrm{p}' = \frac{1}{2\pi R_\mathrm{f}(C_\mathrm{f} + C_\mathrm{d})} . $$
Trên $f_\mathrm{z}$, khối hồi tiếp là cầu chia của hai tụ điện, không có pha, và vòng trở lại chỉ còn một cực. Đặt $f_\mathrm{z}$ tại tần số cắt, $\sqrt{f_\mathrm{GBW}f_\mathrm{p}'}$, rồi giải ra tụ điện. Khi $C_\mathrm{f}$ nhỏ so với $C_\mathrm{d}$, ta được
$$ C_\mathrm{f} \approx \sqrt{\frac{C_\mathrm{d}}{2\pi R_\mathrm{f}f_\mathrm{GBW}}} = \qty{3.3}{pF} , $$ {#eq:fbk-cf}
và độ dự trữ $53^\circ$. Tụ điện lớn hơn cho nhiều độ dự trữ hơn, nhưng phải trả bằng dải thông của tín hiệu. Bảng dưới cho các con số của vòng và của @fig:fbk-tia-ring.

| $C_\mathrm{f}$ | $f_\mathrm{x}$ | $\varphi_\mathrm{m}$ | Độ vọt lố | Dải thông của tín hiệu |
| --- | --- | --- | --- | --- |
| 0 | $\qty{47.7}{kHz}$ | $2{,}7^\circ$ | 93 % | rung |
| $\qty{2}{pF}$ | $\qty{51.3}{kHz}$ | $35^\circ$ | 35 % | có đỉnh |
| $\qty{3.3}{pF}$ | $\qty{58.4}{kHz}$ | $53^\circ$ | 16 % | $\qty{48}{kHz}$ |
| $\qty{5}{pF}$ | $\qty{72.7}{kHz}$ | $68^\circ$ | 2,9 % | $\qty{32}{kHz}$ |
| $\qty{10}{pF}$ | $\qty{126}{kHz}$ | $84^\circ$ | không có | $\qty{15.9}{kHz}$ |

Dải thông của tín hiệu là $1/(2\pi R_\mathrm{f}C_\mathrm{f})$, tần số gãy của @eq:sig-corner. Chương 5 chọn $\qty{10}{pF}$, một giá trị an toàn với độ dự trữ rộng, và dải thông $\qty{15.9}{kHz}$, thừa đủ cho một ngọn đèn. Người thiết kế cần tốc độ sẽ lấy $\qty{5}{pF}$, ổn định trong một nửa thời gian.

Câu chuyện ấy lặp lại ở bất cứ đâu có một điện dung treo trên vòng. Một sợi cáp dài ở đầu ra của bộ lặp điện áp thêm một cực. Đầu vào của tầng sau, hay phần chậm của một cảm biến, cũng vậy. Phép thử bao giờ cũng thế: tìm $f_\mathrm{x}$ và đọc pha ở đó.

::: check chk:fbk-stability
1. Một vòng có độ dự trữ pha $60^\circ$. Hệ số khuếch đại vòng kín của nó tại $f_\mathrm{x}$ lớn bao nhiêu so với $1/\beta_\mathrm{f}$?
2. Một bộ lặp điện áp dùng MCP6002 kéo một sợi cáp, cáp này thêm vào vòng một cực ở $\qty{500}{kHz}$. Tìm $f_\mathrm{x}$, độ dự trữ pha và độ vọt lố của một bước nhảy.
3. Vì sao một vòng gồm một bộ khuếch đại thuật toán có một cực và một khối hồi tiếp bằng điện trở không bao giờ dao động được?
4. Bộ khuếch đại điốt quang có $C_\mathrm{f} = \qty{5}{pF}$. Dải thông của tín hiệu là bao nhiêu, và vì sao nó ổn định nhanh hơn so với khi dùng $\qty{10}{pF}$?
:::
