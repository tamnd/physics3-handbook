---
title: Các quan niệm sai
source: content/M2-oscillations-and-waves/02-damping/07-dmp-misconceptions.md
source_hash: "05a88a17"
translator: agent
reviewed_by: ""
---

Có năm [quan niệm sai]{.idx key="quan niệm sai!về sự tắt dần"} về sự tắt dần hay gặp, cả ở những học sinh giải được các bài tập của chương này. Mỗi quan niệm dưới đây đi kèm bằng chứng chống lại nó.

::: misconception mis:dmp-period-changes (Sự tắt dần làm chu kì dài hơn nhiều)
Sự tắt dần làm các lần đưa nhỏ đi, nhưng hầu như không làm chúng chậm đi. Theo @eq:dmp-shift, chu kì chỉ tăng thêm một phần $1/8Q^2$: 0,1 % với $Q = 10$, và 3 % ngay cả với $Q = 2$ (@sec:dmp-equation). Ma sát khô hoàn toàn không làm thay đổi chu kì, vì mỗi nửa lần dao động là nửa chu kì của dao động tử tự do (@sec:dmp-friction-laws). Chu kì chỉ tăng nhiều khi gần tắt dần tới hạn, nơi hầu như không còn lần đưa nào để đo thời gian. Trong bài thực hành của @sec:dmp-decay-lab, chu kì trong nước dài hơn trong không khí 80 %, nhưng nguyên nhân là lực đẩy Archimedes và khối lượng kèm theo của nước. Sự tắt dần chỉ thêm khoảng nửa phần trăm.
:::

::: misconception mis:dmp-heavy-bob (Quả nặng nặng hơn dừng sớm hơn vì nó chịu nhiều ma sát hơn)
Lực cản của một chất lưu phụ thuộc kích thước, hình dạng và tốc độ của vật, không phụ thuộc khối lượng của nó. Với cùng hằng số cản $b$, hệ số tắt dần là $\gamma = b/m$ (@eq:dmp-gamma, @sec:dmp-equation). Một quả nặng có khối lượng gấp đôi có hệ số tắt dần bằng một nửa và $Q$ gấp đôi, nên nó dao động lâu gấp đôi. Năng lượng của nó ở cùng biên độ lớn gấp đôi, và cùng lực cản đó lấy năng lượng đi với cùng tốc độ. Lực cản bậc hai cũng vậy, vì $\kappa = 4B\omega_0/3\pi m$ (@eq:dmp-kappa). Một chai đầy cát dao động nhiều phút; một chai rỗng cùng hình dạng dừng lại trong chưa đầy một phút.
:::

::: misconception mis:dmp-critical-strongest (Tắt dần tới hạn là sự tắt dần mạnh nhất)
Tắt dần tới hạn là ranh giới giữa các chuyển động có và không có dao động, $\gamma = 2\omega_0$, chứ không phải độ tắt dần lớn nhất có thể (@sec:dmp-regimes). Một dao động tử có thể có độ tắt dần bất kì lớn hơn nó. Khi tắt dần mạnh hơn, nó bò về chậm hơn, với tốc độ $\omega_0^2/\gamma$ khi $\gamma \gg \omega_0$, như @fig:dmp-return-time cho thấy. Chữ "tới hạn" có nghĩa là "ở ranh giới", như [điểm tới hạn]{.idx key="điểm tới hạn của chất lỏng"} của một chất lỏng. Điều đặc biệt của tắt dần tới hạn là nó cho sự trở về trạng thái nghỉ nhanh nhất mà không vọt lố.
:::

::: misconception mis:dmp-same-amount (Trong mọi hệ, biên độ giảm cùng một lượng sau mỗi lần đưa)
Điều đó chỉ đúng với ma sát khô, khi mỗi nửa lần dao động lấy đi $2F_\mathrm{f}/k$ (@eq:dmp-coulomb-step). Lực cản bậc nhất lấy đi cùng một tỉ lệ sau mỗi lần đưa, nên lượng mất đi nhỏ dần khi lần đưa nhỏ lại. Lực cản bậc hai lấy đi một tỉ lệ mà chính tỉ lệ đó cũng nhỏ dần (@sec:dmp-friction-laws). Ba định luật cho đường thẳng trên ba đồ thị khác nhau, $A$, $\ln A$ và $1/A$ theo thời gian, và đó là cách một bản ghi tắt dần phân biệt chúng (@fig:dmp-friction-tests).
:::

::: misconception mis:dmp-q-material (Q chỉ là tính chất của vật liệu)
$Q$ thuộc về cả dao động tử: vật liệu của nó, hình dạng của nó, cách nó được giữ, chất lưu quanh nó và, trừ khi sự mất năng lượng là bậc nhất, biên độ của nó (@sec:dmp-energy-q). Một âm thoa thạch anh có $Q$ gần $10^4$ trong chân không và gần $10^3$ trong không khí [@friedt2007]. Cái chai của bài thực hành có $Q \approx 620$ trong không khí và từ 2,5 đến 20 trong nước, với cùng cát và cùng nhựa (@sec:dmp-decay-lab). Vật liệu đặt một giới hạn trên qua ma sát trong của nó. Phần còn lại của dao động tử quyết định nó đến gần giới hạn đó đến đâu.
:::
