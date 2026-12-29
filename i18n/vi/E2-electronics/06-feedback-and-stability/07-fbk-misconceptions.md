---
title: Những quan niệm sai
source: content/E2-electronics/06-feedback-and-stability/07-fbk-misconceptions.md
source_hash: "c84de253"
translator: agent
reviewed_by: ""
---

Có bốn ý nghĩ sai về hồi tiếp hay gặp. Mỗi ý dưới đây đi kèm bằng chứng bác bỏ nó.

::: misconception mis:fbk-sound-only (Hồi tiếp là một vòng âm thanh)
Trong lời ăn tiếng nói hằng ngày, hồi tiếp là tiếng rít của micrô khi để gần loa. Trong mạch điện, hồi tiếp là mọi đường đưa một phần đầu ra về đầu vào. Mọi bộ khuếch đại ở Chương 5 đều đặt hệ số khuếch đại theo cách ấy, bằng hai điện trở và chẳng có chút âm thanh nào (@sec:fbk-loop). Bóng đèn trong mạch dao động của Hewlett là một vòng thứ hai, chậm, giữ biên độ của hàm sin (@sec:fbk-oscillators). Bên trong một 555, mạch lật giữ được trạng thái vì chính đầu ra của nó cấp cho đầu vào của nó (@sec:fbk-555). Tiếng rú chỉ là một vòng trong rất nhiều vòng, và là vòng đi qua không khí.
:::

::: misconception mis:fbk-positive-bad (Hồi tiếp dương là có hại)
Hồi tiếp dương gây ra tiếng rú, và làm một bộ khuếch đại rung khi độ dự trữ pha của nó nhỏ. Nhưng nhiều mạch cần đến nó. Trigơ Schmitt dùng nó để lật dứt khoát và bỏ qua nhiễu (@sec:fbk-schmitt). Một tín hiệu dốc có nhiễu làm bộ so sánh thường lật 27 lần thì chỉ làm trigơ lật một lần (@fig:fbk-chatter). Mọi mạch dao động trong chương này, từ cầu Wien tới 555, đều chạy bằng hồi tiếp dương được cố ý tạo ra. Hồi tiếp dương chỉ có hại ở chỗ không ai định có nó.
:::

::: misconception mis:fbk-loudest (Tiếng rú nằm ở cao độ to nhất của loa)
Tiếng rú cần hai điều cùng lúc: hệ số khuếch đại vòng lớn hơn 1, và pha bằng một số nguyên vòng. Pha chỉ cho phép một số cao độ, cách nhau bằng nghịch đảo của thời gian trễ của âm thanh. Tiếng rú chọn cao độ được phép có hệ số khuếch đại vòng lớn nhất (@sec:fbk-oscillators). Với dải thông của cả chuỗi có đỉnh ở $\qty{2.5}{kHz}$, tiếng rú ở $\qty{2407}{Hz}$ khi micrô cách $\qty{1.0}{m}$ và ở $\qty{2717}{Hz}$ khi cách $\qty{0.50}{m}$ (@ex:fbk-howl-pitch). Nó còn tùy thuộc vào micrô, bộ khuếch đại và căn phòng, không chỉ vào loa.
:::

::: misconception mis:fbk-stable-quiet (Một vòng ổn định thì không bao giờ rung)
Ổn định chỉ có nghĩa là cuối cùng nhiễu loạn sẽ tắt. Nó tắt theo cách nào là do độ dự trữ pha quyết định. Một vòng có $45^\circ$ là ổn định, vậy mà một bước nhảy vẫn vọt lố 23 % và rung trong một hai chu kì. Với $20^\circ$, nó vọt lố 57 % (@sec:fbk-stability). Bộ khuếch đại điốt quang của Chương 5 khi chưa có tụ điện có $2{,}7^\circ$. Nó rung ở $\qty{47.7}{kHz}$ trong nhiều chu kì sau mỗi lần ánh sáng thay đổi, mà vẫn ổn định (@fig:fbk-tia-ring). Trong một vòng có hai cực, muốn một bước nhảy không bao giờ vọt lố cần độ dự trữ khoảng $76^\circ$.
:::
