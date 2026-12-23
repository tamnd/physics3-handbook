---
title: Các quan niệm sai
source: content/M2-oscillations-and-waves/04-coupled-oscillators/07-cpl-misconceptions.md
source_hash: "9e9557a3"
translator: agent:e1ch02
reviewed_by: ""
---

Năm [ý sai]{.idx key="quan niệm sai!về dao động tử liên kết"} về các dao động tử liên kết là phổ biến, kể cả ở những người giải được các bài tập của chương này. Mỗi ý dưới đây đi kèm với bằng chứng bác bỏ nó.

::: misconception mis:cpl-energy-lost (Các con lắc dừng rồi lại chạy vì năng lượng bị mất đi rồi lại có lại)
Khi con lắc 1 đứng yên, năng lượng của nó không mất đi. Nó ở trong con lắc 2, con lắc đang lắc mạnh nhất vào lúc đó. Theo @eq:cpl-beat-energy, tổng $E_1 + E_2$ giữ không đổi trong một chu kì phách, nếu bỏ qua năng lượng nhỏ của liên kết và phần năng lượng mất dần vào không khí (@sec:cpl-beats). Năng lượng của mỗi mode chuẩn cũng không đổi (@eq:cpl-mode-energy). Hãy quan sát cả hai chai trong bài thực hành của @sec:cpl-coupled-pendulums: một chai chỉ đứng yên khi chai kia lắc mạnh nhất.
:::

::: misconception mis:cpl-mode-one-mass (Một mode chuẩn là chuyển động của một vật)
Một mode chuẩn là một chuyển động của cả hệ, trong đó mọi vật dao động với cùng một tần số (@def:cpl-normal-mode). Với hai vật giống nhau, cả hai mode đều làm hai vật dời cùng một đoạn, cùng pha hoặc ngược pha (@sec:cpl-normal-modes). Chuyển động trong đó chỉ một vật chuyển động còn vật kia đứng yên là tổng của hai mode. Đó là lúc bắt đầu của phách, không phải một mode. Chỉ khi ở xa chỗ tránh giao cắt, một mode mới gần như là chuyển động của một vật (@sec:cpl-examples).
:::

::: misconception mis:cpl-weak-no-effect (Một liên kết yếu không có tác dụng gì)
Liên kết yếu có tác dụng chậm, không phải tác dụng nhỏ. Theo @eq:cpl-weak, chu kì phách là $T_0/\varepsilon$, nhưng toàn bộ năng lượng được truyền đi, dù $\varepsilon$ bằng bao nhiêu (@sec:cpl-beats). Hai con lắc dài \qty{1}{m} với liên kết một phần trăm truyền toàn bộ chuyển động sang con lắc kia rồi trở lại trong khoảng \qty{200}{s} (@ex:cpl-pendulums). Một liên kết mà bạn không thấy được trong một dao động sẽ chuyển toàn bộ chuyển động sang con lắc kia sau năm mươi dao động. Giới hạn là ma sát: nếu các dao động tắt trước nửa chu kì phách, sự truyền không thể hoàn tất.
:::

::: misconception mis:cpl-beat-frequency (Phách là một tần số thứ ba trong chuyển động)
Chuyển động của con lắc 1 chỉ chứa hai tần số của mode, $\omega_1$ và $\omega_2$ (@eq:cpl-beats). Biên độ của nó tăng giảm chậm vì hai mode lúc cùng pha, lúc lệch pha. Một tổng của hai tần số gần nhau trông như một dao động nhanh với $\bar\omega$ cùng một đường bao chậm (@sec:cpl-beats). Một [phổ]{.idx} của $x_1(t)$ cho hai đỉnh, ở $\omega_1$ và $\omega_2$, và không có gì ở $\omega_2 - \omega_1$. Với âm thanh, tai nghe thấy đường bao như một nhịp đập, nhưng không khí chỉ mang hai âm (@fig:cpl-sound-beats).
:::

::: misconception mis:cpl-one-frequency (Hai con lắc giống nhau có liên kết thì có một tần số)
Mỗi con lắc trong hai con lắc giống nhau có tần số $\omega_0$ khi bỏ con lắc kia đi. Khi có liên kết, cặp con lắc có hai tần số: $\omega_1$ cho dao động cùng pha và $\omega_2$ cho dao động ngược pha (@sec:cpl-normal-modes). Lò xo liên kết không giãn trong mode 1. Trong mode 2 nó giãn gấp hai lần độ dịch chuyển của mỗi vật, nên mode 2 có lực hồi phục lớn hơn. Trong bài thực hành của @sec:cpl-coupled-pendulums, hai mode khác nhau từ 2 đến 8 phần trăm, và phách cho thấy cả hai đều có mặt.
:::
