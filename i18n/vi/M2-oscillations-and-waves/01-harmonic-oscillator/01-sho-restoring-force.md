---
title: Lực kéo về tuyến tính
source: content/M2-oscillations-and-waves/01-harmonic-oscillator/01-sho-restoring-force.md
source_hash: "da1e5cf9"
translator: agent:m1ch10
reviewed_by: ""
---

Hãy kéo nhẹ một lò xo mềm, rồi kéo nó giãn gấp đôi. Lần thứ hai bạn phải dùng một lực lớn khoảng gấp đôi. Chương 4 của M1 đã gắn một khối có khối lượng $m$ vào một lò xo như vậy, độ cứng $k$, trên mặt bàn nằm ngang không ma sát (@fig:mass-on-spring). [Định luật Hooke]{.idx key="định luật Hooke"}, @eq:hooke, cho lực $F_x = -kx$ khi lò xo bị giãn một đoạn $x$, và từ định luật 2 Newton ta có @eq:oscillator, $m\ddot{x} = -kx$. @der:oscillator-solution đã chỉ ra rằng $x = A\cos(\omega t - \varphi)$ là nghiệm của phương trình này với mọi $A$ và mọi $\varphi$, với $\omega = \sqrt{k/m}$ (@eq:oscillator-omega). Ta coi các kết quả đó là đã biết, và tìm hiểu xem chúng có nghĩa gì, áp dụng được đến đâu, và liệu còn nghiệm nào khác không.

## Các lực kéo về

Lực của lò xo luôn hướng về vị trí $x = 0$, nơi khối có thể đứng yên, và độ lớn của nó tăng tỉ lệ với khoảng cách đến vị trí đó. Một lực đẩy một vật trở về một vị trí cân bằng là một **lực kéo về**. Khi độ lớn của nó tỉ lệ với độ dịch chuyển, nó là một [lực kéo về tuyến tính]{.idx key="lực kéo về!tuyến tính"}. Chuyển động do một lực kéo về tuyến tính tạo ra là **dao động điều hòa**. Chia @eq:oscillator cho $m$:
$$ \ddot{x} = -\omega_0^2 x , \qquad \omega_0 = \sqrt{\frac{k}{m}} . $$ {#eq:sho}
Phương trình nói rằng gia tốc tỉ lệ với độ dịch chuyển và ngược chiều với nó. Hằng số $\omega_0$ là [tần số góc riêng]{.idx} của dao động tử, tức là tần số góc của nó khi không có lực nào cưỡng bức. M1 kí hiệu đại lượng này là $\omega$. Tập sách này viết $\omega_0$, vì trong Chương 3 dao động tử bị cưỡng bức ở những tần số góc khác, và ở đó $\omega$ là tần số góc của lực cưỡng bức.

Trong thực tế ít có lực nào tuyến tính hoàn toàn. Nhưng gần một vị trí cân bằng bền, hầu như mọi lực kéo về đều gần tuyến tính. @der:small-oscillations trong Chương 6 của M1 đã chỉ ra lí do. Gần một cực tiểu $x_0$ của thế năng $U$, đồ thị của $U$ gần với một parabol, nên lực $-\mathrm{d}U/\mathrm{d}x$ gần với một đường thẳng qua $x_0$. Độ cong của thế năng tại cực tiểu đóng vai trò của $k$. Vì vậy @eq:sho mô tả các chuyển động nhỏ của hầu như mọi hệ gần một vị trí cân bằng bền. Đó là lí do chương này là chương đầu tiên của một tập sách về dao động và sóng.

Hãy so sánh ba lực kéo về của @fig:sho-force-curves. Lực của lò xo thép bám theo đường thẳng của nó cả khi độ giãn đã lớn. [Dây chun]{.idx key="dây chun"} cứng lên khi bị kéo giãn nhiều, nên lực của nó tăng nhanh hơn đường thẳng. Con lắc thì mềm đi: lực kéo về của nó là $mg\sin\theta$, tăng chậm hơn $\theta$. Gần gốc, cả ba đồ thị đều là đường thẳng, nên các chuyển động nhỏ của cả ba hệ đều là dao động điều hòa.

::: figure fig:sho-force-curves {fig=m2-01-force-curves width=1}
Lực kéo về theo độ dịch chuyển cho ba hệ: một lò xo thép, một dây chun treo một vật nặng, và trọng lượng của quả nặng con lắc dọc theo cung của nó. Mỗi lực được chia cho hệ số góc của nó tại không, nên ba đường cong có cùng tiếp tuyến tại đó (nét đứt). Hãy xem mỗi đường cong rời khỏi tiếp tuyến ở đâu, và theo hướng nào.
:::

## Lò xo treo thẳng đứng

Trong bài thực hành của chương này, điện thoại treo vào lò xo, nên trọng lực cũng tác dụng (@fig:sho-hanging-spring). Trọng lực có làm thay đổi chuyển động không?

::: figure fig:sho-hanging-spring {fig=m2-01-hanging-spring width=1}
(a) Lò xo không có tải; đầu dưới của nó ở $y = 0$. (b) Một vật khối lượng $m$ treo ở trạng thái cân bằng; lò xo bị giãn một đoạn $\Delta = mg/k$. (c) Vật được nâng lên một đoạn $x$ so với vị trí cân bằng mới của nó. Các giản đồ lực cho thấy hai lực tác dụng lên vật trong (b) và (c).
:::

::: derivation der:sho-hanging (Một vật trên một lò xo thẳng đứng)
Cho trục $y$ hướng lên, với $y = 0$ tại đầu dưới của lò xo khi không có tải, như trong @fig:sho-hanging-spring. Một vật khối lượng $m$ trên lò xo chịu lực lò xo $-ky$ và trọng lượng $-mg$ của nó. Từ định luật 2 Newton ta có
$$ m\ddot{y} = -ky - mg . $$
Vật có thể đứng yên tại nơi vế phải bằng không, tại $y_\text{eq} = -mg/k$. Khi đó lò xo bị giãn một đoạn $\Delta = mg/k$. Bây giờ hãy đo vị trí từ điểm cân bằng này: $x = y - y_\text{eq}$, nên $y = x - mg/k$ và $\ddot{y} = \ddot{x}$. Khi đó
$$ m\ddot{x} = -k\left(x - \frac{mg}{k}\right) - mg = -kx . $$
Đây lại là @eq:oscillator. Trọng lực dời vị trí cân bằng xuống một đoạn $\Delta$, nhưng không làm thay đổi phương trình chuyển động quanh vị trí đó.
:::

::: lean der:sho-hanging
Lean kiểm tra phép suy ra này cho mọi chuyển động trên một đường thẳng tuân theo định luật 2 với lực $-ky - mg$, với $k \ne 0$ và mọi $m$ và $g$ thực. Nó chỉ ra rằng lực bằng không tại $y_\text{eq} = -mg/k$. Nó cũng chỉ ra rằng chuyển động có vị trí $x = y + mg/k$, với cùng vận tốc và gia tốc, tuân theo định luật 2 với lực $-kx$.
:::

Độ giãn khi cân bằng cho biết chu kì mà không cần đồng hồ. Từ $\Delta = mg/k$ ta có $k/m = g/\Delta$, nên
$$ \omega_0 = \sqrt{\frac{g}{\Delta}} , \qquad T = 2\pi\sqrt{\frac{\Delta}{g}} . $$ {#eq:sho-sag}
Một vật làm lò xo giãn \qty{25}{cm} sẽ nhún với chu kì \qty{1.0}{s}. Cũng vật đó, treo vào một lò xo cứng chỉ giãn \qty{1}{mm}, nhún nhanh hơn 16 lần.

::: example ex:sho-car (Một ô tô trên các lò xo của nó)
Một ô tô khối lượng \qty{1200}{kg} đặt trên bốn lò xo có độ cứng tổng cộng $k = \qty{80}{kN/m}$, như trong @fig:sho-car. Tìm chu kì của chuyển động lên xuống của nó, các lò xo bị nén bao nhiêu khi đỡ ô tô, và chu kì khi có một người lái \qty{80}{kg} trong xe.

*Lời giải.* Theo @eq:sho, $\omega_0 = \sqrt{k/m} = \sqrt{(\qty{8.0e4}{N/m})/(\qty{1200}{kg})} = \qty{8.16}{rad/s}$, nên $T = 2\pi/\omega_0 = \qty{0.770}{s}$ và $f = 1/T = \qty{1.30}{Hz}$. Các lò xo bị nén một đoạn $\Delta = mg/k = (\qty{1200}{kg})(\const{g})/(\qty{8.0e4}{N/m}) = \qty{0.147}{m}$. Khi có người lái, $T = 2\pi\sqrt{(\qty{1280}{kg})/(\qty{8.0e4}{N/m})} = \qty{0.795}{s}$.

*Kiểm tra.* @eq:sho-sag cho $T = 2\pi\sqrt{(\qty{0.1472}{m})/\const{g}} = \qty{0.770}{s}$, như trên. Người lái làm khối lượng tăng 7 phần trăm và chu kì tăng khoảng 3 phần trăm, vì $T$ tăng theo $\sqrt{m}$. Chiếc ô tô mô hình này nảy mãi sau một cú xóc. Một ô tô thực có một [bộ giảm xóc]{.idx key="bộ giảm xóc"} ở mỗi bánh xe, bộ phận này lấy đi năng lượng; Chương 2 nói về những sự mất mát như vậy.
:::

::: figure fig:sho-car {fig=m2-01-car width=0.9}
(a) Một ô tô trên các lò xo của nó. (b) Mô hình của ví dụ: một vật trên một lò xo có độ cứng của cả bốn lò xo. Dưới ô tô các lò xo ngắn hơn một đoạn $\Delta$ so với khi không có tải.
:::

## Vì sao chu kì không phụ thuộc vào biên độ

Trong câu hỏi (a) của @fig:sho-predict, hai chuyển động mất thời gian như nhau. Có thể bạn thấy lạ, vì dao động lớn phải đi quãng đường dài gấp đôi. Nhưng ở mỗi giai đoạn của dao động lớn, lò xo cũng kéo mạnh gấp đôi. Hai lập luận ngắn sau đây chứng tỏ chu kì không đổi, và mỗi lập luận cho ta hiểu thêm một điều.

Lập luận thứ nhất dùng dạng của @eq:sho. Giả sử $x(t)$ là một nghiệm của nó. Nhân $x$ với một hằng số $\lambda$. Khi đó $\ddot{x}$ cũng được nhân với $\lambda$, và $\lambda\ddot{x} = -\omega_0^2(\lambda x)$ vẫn đúng. Vậy $\lambda x(t)$ cũng là một nghiệm. Kéo xa gấp đôi thì được một đường cong cùng dạng, cao gấp đôi và cắt trục không tại đúng các thời điểm cũ (@fig:sho-scaling). Chu kì không đổi. Lập luận này dùng được vì phương trình là tuyến tính: mỗi số hạng chứa $x$ hoặc một đạo hàm của nó một lần, với lũy thừa bậc một.

::: figure fig:sho-scaling {fig=m2-01-scaling width=0.85}
Hai chuyển động của cùng một dao động tử, được thả không vận tốc đầu tại $x = A$ và tại $x = 2A$. Đường cong lớn là đường cong nhỏ được kéo giãn theo chiều đứng; nó cắt trục không tại cùng các thời điểm.
:::

Lập luận thứ hai dùng [đơn vị]{.idx key="phân tích thứ nguyên"}. Chu kì chỉ có thể phụ thuộc vào $m$, $k$ và biên độ $A$. Đơn vị của $k$ là $\mathrm{N/m} = \mathrm{kg/s^2}$. Tích duy nhất của các lũy thừa của $m$ và $k$ có đơn vị thời gian là $\sqrt{m/k}$. Biên độ là đại lượng duy nhất có đơn vị mét, nên không tích lũy thừa nào chứa nó có thể là một thời gian. Vậy $T = C\sqrt{m/k}$, trong đó $C$ là một số thuần túy; nghiệm của M1 cho $C = 2\pi$.

Cả hai lập luận đều không dùng được cho con lắc, và ta nên xem chúng hỏng ở đâu. Phương trình của con lắc chứa $\sin\theta$, không tuyến tính theo $\theta$. Biên độ của con lắc là một góc, một số thuần túy, và một số thuần túy có thể đi vào chu kì qua bất kì hàm nào. Với một lò xo có lực $-k_3 x^3$, lập luận đơn vị cũng cho một câu trả lời. Hằng số $k_3$ có đơn vị $\mathrm{kg/(m^2\,s^2)}$, và thời gian duy nhất mà $m$, $k_3$ và $A$ tạo ra là $\sqrt{m/k_3}/A$. Với một lò xo như vậy, dao động càng lớn thì chu kì càng ngắn.

::: check chk:sho-restoring-force
1. Một lò xo giãn \qty{4.0}{cm} khi một vật treo vào nó ở trạng thái cân bằng. Tìm chu kì của vật trên lò xo.
2. Lực nào trong các lực sau cho dao động điều hòa quanh một vị trí nào đó: $F_x = -5x$, $F_x = -5x + 2$, $F_x = -5x^3$, $F_x = 5x$ (tính bằng niutơn, với $x$ tính bằng mét)?
3. Một lò xo bị cắt thành hai nửa bằng nhau. Độ cứng thay đổi thế nào, và chu kì của cùng vật đó trên một nửa lò xo thay đổi thế nào?
:::
