---
title: Quan niệm sai
source: content/E1-electricity-and-magnetism/11-inductance-ac/08-lac-misconceptions.md
source_hash: "2dfaa9ee"
translator: agent
reviewed_by: ""
---

Năm quan niệm sai về cuộn dây và mạch điện xoay chiều rất phổ biến, kể cả ở những học sinh giải được các bài tập của chương này. Mỗi quan niệm dưới đây đi kèm bằng chứng chống lại nó.

::: misconception mis:lac-coil-resists-current (Cuộn dây cản trở dòng điện)
Cuộn dây cản trở sự thay đổi của dòng điện, chứ không cản trở dòng điện. Điện áp của nó là $L\,\mathrm{d}I/\mathrm{d}t$ (@eq:lac-inductor-voltage), bằng không với một dòng điện không đổi, nên một cuộn dây lí tưởng cho dòng điện không đổi đi qua như một sợi dây thường (@sec:lac-lr). Chỉ điện trở của dây quấn giới hạn một dòng điện không đổi. Với dòng điện xoay chiều, cảm kháng $\omega L$ tăng theo tần số, nên cuộn dây cản một dao động nhanh mạnh hơn nhiều so với một dao động chậm (@sec:lac-ac).
:::

::: misconception mis:lac-voltages-add (Các điện áp của một mạch xoay chiều nối tiếp cộng với nhau như những con số)
Trong @ex:lac-driven ở $\qty{2.00}{kHz}$, điện trở, cuộn dây và tụ điện có các biên độ $\qty{0.212}{V}$, $\qty{2.66}{V}$ và $\qty{1.69}{V}$. Tổng của chúng là $\qty{4.56}{V}$, nhưng nguồn chỉ có $\qty{1.0}{V}$. Ba điện áp đạt cực đại vào những thời điểm khác nhau, nên các biên độ của chúng không cộng với nhau. Các phasor của chúng cộng như những mũi tên, và mũi tên tổng có độ dài bằng điện áp của nguồn (@fig:lac-phasors, @sec:lac-ac). Định luật Kirchhoff về vòng mạch đúng tại mỗi thời điểm, chứ không đúng cho các biên độ.
:::

::: misconception mis:lac-infinite-current (Khi cộng hưởng, dòng điện là vô hạn)
Khi cộng hưởng, điện áp của cuộn dây và của tụ điện triệt tiêu nhau, và tổng trở bằng $R$, chứ không bằng không. Dòng điện là $V_0/R$ (@sec:lac-ac). Nó lớn khi $R$ nhỏ, nhưng mọi mạch thật đều có điện trở của dây dẫn, và điện trở biến năng lượng thành nhiệt nhanh đúng bằng tốc độ nguồn cung cấp nó. Một $Q$ lớn cho một điện áp lớn ở hai đầu tụ điện, $QV_0$ (@eq:lac-vc-res). Chính điện áp này, chứ không phải một dòng điện vô hạn, có thể làm hỏng tụ điện khi cộng hưởng.
:::

::: misconception mis:lac-power-vi (Công suất của một mạch xoay chiều là $V_\mathrm{rms}I_\mathrm{rms}$)
Công suất trung bình là $V_\mathrm{rms}I_\mathrm{rms}\cos\varphi$ (@eq:lac-power trong @sec:lac-power). Tích $V_\mathrm{rms}I_\mathrm{rms}$ chỉ bằng công suất trung bình khi dòng điện cùng pha với điện áp, như trong một điện trở. Động cơ của @ex:lac-motor nhận $\qty{8.15}{A}$ ở $\qty{230}{V}$, nên $V_\mathrm{rms}I_\mathrm{rms} = \qty{1875}{V.A}$, nhưng công suất trung bình của nó là $\qty{1500}{W}$. Một cuộn dây lí tưởng không nhận chút công suất trung bình nào, dù dòng điện của nó lớn đến đâu.
:::

::: misconception mis:lac-lc-waste (Cuộn dây và tụ điện làm hao phí năng lượng)
Một cuộn dây lí tưởng tích trữ năng lượng trong từ trường của nó, và một tụ điện lí tưởng tích trữ năng lượng trong điện trường của nó. Mỗi linh kiện trả lại toàn bộ năng lượng đó trong một phần tư chu kì tiếp theo (@sec:lac-energy, @fig:lac-power-curves trong @sec:lac-power). Công suất trung bình của chúng bằng không. Chỉ điện trở biến năng lượng điện thành nhiệt: trong một mạch RLC nối tiếp, toàn bộ công suất trung bình là $RI_\mathrm{rms}^2$. Một cuộn dây thật có mất một ít năng lượng, trong điện trở của dây quấn và trong dòng điện Foucault của lõi. Nhưng hao phí đó là một điện trở mắc nối tiếp, không phải một tính chất của độ tự cảm.
:::
