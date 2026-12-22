---
title: Các phương trình của hai dao động tử liên kết
source: content/M2-oscillations-and-waves/04-coupled-oscillators/01-cpl-equations.md
source_hash: "5fdbfc93"
translator: agent:e1ch02
reviewed_by: ""
---

Hãy kẹp hờ sợi dây chùng giữa hai ngón tay trong khi chai thứ nhất lắc, bạn sẽ thấy dây giật nhẹ ở mỗi lần lắc. Chai thứ hai chỉ nhận được cái giật nhẹ đó. Để hiểu vì sao như thế là đủ, ta bắt đầu với một cặp đơn giản hơn. Vật gắn vào lò xo của Chương 1 có phương trình $m\ddot x = -kx$ (@eq:oscillator) với một ẩn, và nghiệm là một hàm côsin với tần số góc $\omega_0 = \sqrt{k/m}$. Bây giờ ta nối hai dao động tử như thế bằng một lò xo thứ ba. Khi đó lực tác dụng lên mỗi vật phụ thuộc vào vị trí của vật kia, nên ta phải giải đồng thời hai phương trình chuyển động. Ta gọi hai dao động tử đó là các **dao động tử liên kết**.

## Hai vật và ba lò xo

::: model mod:cpl-two-masses (Hai vật và ba lò xo)
Hai vật khối lượng $m$ chuyển động trên một đường ray thẳng nằm ngang giữa hai bức tường cố định (@fig:cpl-three-springs). Một lò xo hằng số $k$ nối mỗi vật với bức tường của nó, và một lò xo hằng số $k_\mathrm{c}$, [lò xo liên kết]{.idx}, nối hai vật với nhau. Ở vị trí cân bằng, không lò xo nào kéo vật. Các giả thiết là:

- mỗi lò xo tuân theo [định luật Hooke]{.idx} (@eq:hooke) với các độ giãn trong chuyển động;
- các lò xo không có khối lượng, và không có ma sát hay lực cản;
- các vật chỉ chuyển động dọc theo đường ray, nên chỉ cần một tọa độ để cho biết vị trí của mỗi vật.
:::

::: figure fig:cpl-three-springs {fig=m2-04-three-springs width=1}
(a) Hai vật khối lượng $m$ giữa hai bức tường, nối với nhau bằng ba lò xo. Hai lò xo ngoài có hằng số $k$, và lò xo giữa có hằng số $k_\mathrm{c}$. Các độ dịch chuyển $x_1$ và $x_2$ được đo từ vị trí cân bằng, đều lấy chiều dương sang phải. (b) Các lực nằm ngang tác dụng lên mỗi vật khi $x_2 > x_1 > 0$. Lò xo giữa bị giãn một đoạn $x_2 - x_1$, và nó kéo hai vật lại gần nhau.
:::

Gọi $x_1$ và $x_2$ là độ dịch chuyển của hai vật khỏi vị trí cân bằng, đều lấy chiều dương sang phải. Lò xo trái bị giãn một đoạn $x_1$, và nó kéo vật 1 về bên trái với lực $-kx_1$. Lò xo giữa bị giãn một đoạn $x_2 - x_1$. Nó kéo vật 1 về bên phải với lực $k_\mathrm{c}(x_2 - x_1)$, và kéo vật 2 về bên trái với lực có cùng độ lớn ([định luật 3 Newton]{.idx}). Lò xo phải bị nén một đoạn $x_2$, và nó đẩy vật 2 về bên trái với lực $-kx_2$. Áp dụng định luật 2 Newton cho mỗi vật, ta được
$$ m\ddot x_1 = -kx_1 + k_\mathrm{c}(x_2 - x_1), \qquad m\ddot x_2 = -kx_2 - k_\mathrm{c}(x_2 - x_1). $$ {#eq:cpl-equations}

Đây là các phương trình chuyển động của hệ. Gia tốc của vật 1 phụ thuộc vào $x_2$, và gia tốc của vật 2 phụ thuộc vào $x_1$, qua các số hạng chứa $k_\mathrm{c}$. Khi $k_\mathrm{c} = 0$, mỗi phương trình lại là @eq:oscillator, và mỗi vật dao động với $\omega_0 = \sqrt{k/m}$, bất kể vật kia chuyển động ra sao.

Các dấu trong @eq:cpl-equations không chỉ đúng cho trường hợp vẽ trong @fig:cpl-three-springs. Nếu $x_2 < x_1$, lò xo giữa bị nén, $x_2 - x_1$ âm, và chính các số hạng đó đẩy hai vật ra xa nhau. Chỉ hiệu $x_2 - x_1$ có mặt trong lực của lò xo liên kết. Khi cả hai vật dời đi cùng một khoảng, lò xo liên kết giữ nguyên chiều dài, và không tác dụng lực.

::: check chk:cpl-forces
Hai vật của @mod:cpl-two-masses có $k = \qty{20}{N/m}$ và $k_\mathrm{c} = \qty{5.0}{N/m}$. (a) Vật 1 ở $x_1 = \qty{2.0}{cm}$, và vật 2 ở $x_2 = 0$. Tìm lực tác dụng lên vật 2. (b) Cả hai vật ở \qty{1.0}{cm}. Tìm lực của lò xo giữa tác dụng lên mỗi vật.
:::

## Hai con lắc và một sợi dây

Các chai trong phần mở đầu là các con lắc, không phải các vật gắn vào lò xo. Nhưng khi dao động nhỏ, chúng tuân theo đúng các phương trình trên. Một con lắc chiều dài $L$ với quả nặng khối lượng $m$, bị dời ngang một đoạn $x$, chịu một lực nằm ngang $-mg\sin\theta \approx -(mg/L)\,x$ từ trọng lực và sợi dây của nó (Chương 1). Đây là một lực Hooke với hằng số $mg/L$. Vậy với dao động nhỏ, con lắc là một dao động tử lò xo với
$$ k \to \frac{mg}{L}, \qquad \omega_0 = \sqrt{\frac{g}{L}}. $$

Khi đó hai con lắc giống nhau nối bằng một lò xo yếu hằng số $k_\mathrm{c}$ (@fig:cpl-spring-pendulums a) tuân theo @eq:cpl-equations với $k = mg/L$. Sợi dây chùng của phần mở đầu (@fig:cpl-spring-pendulums b) cũng tác dụng như vậy, tuy nó không phải là một lò xo thật. Khi chai 1 lắc sang phải, sợi chỉ của nó kéo sợi dây sang phải tại nút buộc. Sợi dây khi đó kéo nút buộc của sợi chỉ 2 sang phải một chút, và đầu trên của con lắc thứ hai dịch đi. Tác dụng lên chai 2 là một lực nằm ngang nhỏ, tăng theo $x_1 - x_2$. Vậy sợi dây đóng vai một lò xo liên kết, với hằng số $k_\mathrm{c}$ nhỏ khi sợi dây dài và chùng. Ta không tính $k_\mathrm{c}$ của sợi dây. Bài thực hành của chương này (@sec:cpl-coupled-pendulums) đo nó qua chu kì phách.

::: figure fig:cpl-spring-pendulums {fig=m2-04-spring-pendulums width=1}
Ba cặp liên kết có cùng các phương trình. (a) Hai con lắc nối với nhau bằng một lò xo yếu. (b) Hai chai treo bằng chỉ trên một sợi dây chùng: khi một chai lắc, nó kéo sợi dây, và sợi dây kéo sợi chỉ kia sang ngang. (c) Mô hình chung của cả hai: hai vật, với một lò xo ngoài $k = mg/L$ cho mỗi con lắc và một lò xo liên kết $k_\mathrm{c}$.
:::

Trong mọi trường hợp của @fig:cpl-spring-pendulums, liên kết là yếu khi $k_\mathrm{c} \ll k$. Khi đó, trong một lần lắc, mỗi dao động tử chuyển động gần như khi chỉ có một mình nó, và tác dụng của liên kết chỉ hiện ra sau nhiều lần lắc. Các chai trong phần mở đầu có [liên kết yếu]{.idx key="liên kết!yếu"}. Các vật trong các ví dụ sau có liên kết mạnh hơn, để các hiệu ứng dễ thấy trên đồ thị.

::: check chk:cpl-pendulum-k
Một quả nặng \qty{0.30}{kg} treo trên một sợi chỉ dài \qty{0.80}{m}. Tìm hằng số lò xo $mg/L$ của con lắc này với dao động nhỏ, và tần số góc của nó.
:::

## Điều ta phải tìm

@eq:cpl-equations là một hệ hai phương trình tuyến tính với hệ số không đổi. Thử một nghiệm dạng $x_1 = A\cos\omega_0 t$ cho vật 1 thì không được, vì lực tác dụng lên vật 1 còn phụ thuộc vào $x_2(t)$, mà ta chưa biết. Ta cần một phương pháp xử lí cả hai phương trình cùng lúc. @sec:cpl-normal-modes tìm ra phương pháp đó từ tính đối xứng của hệ, và @sec:cpl-eigenvalues biến nó thành một phương pháp cho hai dao động tử liên kết bất kì.
