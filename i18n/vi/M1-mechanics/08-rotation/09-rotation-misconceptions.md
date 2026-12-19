---
title: Những quan niệm sai về chuyển động quay
source: content/M1-mechanics/08-rotation/09-rotation-misconceptions.md
source_hash: "e0d883cf"
translator: agent:m1ch08
reviewed_by: ""
---

Chuyển động quay trông giống chuyển động của một vật trên đường thẳng, và mỗi khái niệm của chuyển động thẳng có một khái niệm tương ứng trong chuyển động quay. Nhưng các cặp tương ứng đó không hành xử giống nhau, và những sinh viên thuộc công thức vẫn thường giữ những ý mà công thức không ủng hộ. Một nghiên cứu về sinh viên trong các khoá học cơ học thấy rằng nhiều người trong số họ nhầm lẫn lực với mômen lực. Ít người trong số họ nêu được tốc độ của các điểm trên một bánh xe đang lăn, hay hướng của lực ma sát tác dụng lên nó [@rimoldini2005]. Mỗi khung nêu tên một quan niệm, nói vì sao nó sai và chỉ ra chỗ trong bài giải quyết nó.

::: misconception mis:heavier-rolls-faster (Vật nặng hơn lăn xuống nhanh hơn)
"Một quả cầu nặng thắng một quả cầu nhẹ trong cuộc đua." Với một vật lăn không trượt, @eq:rolling-acceleration cho $a = g\sin\theta/(1 + I_\mathrm{cm}/MR^2)$. Khối lượng và bán kính triệt tiêu nhau: chỉ còn lại tỉ số $I_\mathrm{cm}/MR^2$, và tỉ số đó chỉ phụ thuộc vào hình dạng. Mọi quả cầu đặc, lớn hay nhỏ, nặng hay nhẹ, đều về đích cùng lúc, và mọi vành mỏng cùng về đích sau chúng. @fig:misconception-heavier-rolls-faster cho thấy bốn cuộc đua như vậy. Vật thắng là vật giữ khối lượng của nó gần trục. Quan niệm này có vẻ đúng vì một vật nặng rơi trong không khí nhanh hơn một chiếc lông chim nhẹ. Nhưng điều đó là do lực cản của không khí, không phải do trọng lượng. Xem @sec:rolling và @lab:rolling-race.
:::

::: figure fig:misconception-heavier-rolls-faster {fig=m1-08-misconception-heavier-rolls-faster width=1}
Thời gian lăn $\qty{1}{m}$ xuống một dốc $\qty{10}{°}$ của các quả cầu đặc và các vành mỏng có khối lượng và bán kính khác nhau. Thời gian không thay đổi theo khối lượng hay bán kính. Nó chỉ thay đổi theo hình dạng: mọi quả cầu đều mất $\qty{1.28}{s}$ và mọi vành đều mất $\qty{1.53}{s}$.
:::

::: misconception mis:inertia-fixed (Một vật có một mômen quán tính)
"Mômen quán tính của thanh này là $\tfrac1{12}ML^2$." Khối lượng của một vật là một con số, nhưng mômen quán tính của nó thì không. Nó phụ thuộc vào trục: cùng một thanh có $\tfrac1{12}ML^2$ đối với trục qua tâm và $\tfrac13ML^2$ đối với trục qua một đầu, lớn gấp bốn lần. Một câu nói về mômen quán tính phải nêu tên trục. Định lí trục song song liên hệ các giá trị đối với những trục song song, và giá trị đối với trục đi qua khối tâm là nhỏ nhất trong số đó. Xem @sec:moment-of-inertia và @thm:parallel-axis.
:::

::: misconception mis:contact-point-slides (Điểm thấp nhất của bánh xe đang lăn chuyển động về phía trước)
"Mọi điểm của bánh xe đều chuyển động về phía trước cùng chiếc ô tô." Tâm bánh xe chuyển động với tốc độ $v_\mathrm{cm}$. Nhưng điểm chạm mặt đường đứng yên ở thời điểm đó, và điểm cao nhất chuyển động với tốc độ $2v_\mathrm{cm}$. Vận tốc của một điểm là tổng của vận tốc của tâm và vận tốc của chuyển động quay, và ở điểm thấp nhất hai vận tốc này triệt tiêu nhau. Vì vậy ảnh chụp một chiếc xe đạp đang chạy cho thấy các nan hoa ở dưới thì rõ nét còn các nan hoa ở trên thì nhoè. Xem @sec:rolling và @fig:rolling-contact-point.
:::

::: misconception mis:torque-is-energy (Mômen lực là một năng lượng)
"Mômen lực là $\qty{50}{N m}$, vậy động cơ cho 50 jun." Mômen lực và công có cùng đơn vị, niutơn mét, nhưng chúng là những thứ khác nhau. Mômen lực là tích của một lực với một cánh tay đòn, ở một thời điểm, không cần chuyển động. Công thì cần một chuyển động quay: nó bằng mômen lực nhân với góc tính bằng radian, theo @eq:work-torque. Một cờ lê giữ một bulông bị kẹt với $\qty{50}{N m}$ không sinh công lên bulông. Ta viết mômen lực bằng $\mathrm{N\,m}$ và năng lượng bằng jun, để hai đại lượng không bị lẫn với nhau. Xem @sec:work-in-rotation.
:::

::: misconception mis:friction-always-slows (Ma sát luôn làm chậm một vật đang lăn)
"Lực ma sát lên một quả cầu lăn xuống dốc hướng ra sau và làm nó chậm lại." Với một vật lăn không trượt xuống dốc, lực ma sát nghỉ hướng lên dốc. Nó có làm chậm chuyển động của khối tâm, nhưng nó cũng cho mômen lực làm vật quay nhanh hơn. Nó không sinh công, vì điểm đặt của nó đứng yên. Với một quả bóng trượt trên đường lăn, lực ma sát trượt làm chậm tâm nhưng làm chuyển động quay nhanh lên. Với một ô tô đang tăng tốc, lực ma sát của mặt đường lên các bánh xe chủ động hướng về phía trước, như @fig:misconception-friction-direction cho thấy: đó là lực làm ô tô chạy. Hướng của lực ma sát nghỉ là hướng ngăn sự trượt ở điểm tiếp xúc. Xem @sec:rolling và @sec:translation-and-rotation.
:::

::: figure fig:misconception-friction-direction {fig=m1-08-misconception-friction-direction width=1}
Hướng của lực ma sát của mặt đất lên ba vật đang lăn. (a) Một quả cầu lăn xuống dốc: lực ma sát hướng lên dốc. (b) Một bánh xe chủ động của ô tô đang tăng tốc: lực ma sát hướng về phía trước. (c) Một quả bóng trượt trên đường lăn và quay quá chậm: lực ma sát trượt hướng ra sau và làm chuyển động quay nhanh lên.
:::
