---
title: Những quan niệm sai về lực xiên góc
source: content/S15-energy-momentum-and-rotation/01-forces-at-an-angle/07-fan-misconceptions.md
source_hash: "15419877"
translator: agent
reviewed_by: ""
---

Lực xiên góc buộc bạn phải tách nó ra, và mỗi lần tách lại dễ dẫn tới một ý sai. Mỗi khung dưới đây nêu một ý sai thường gặp. Rồi khung đưa ra bằng chứng phản bác từ chương này, và chỉ tới mục giải quyết nó.

::: misconception mis:fan-third-force (Thành phần là thêm một lực nữa)
"Sợi dây kéo xe trượt tuyết, và phần hướng về phía trước cùng phần hướng lên của nó cũng kéo nữa." Hai thành phần thay thế lực (@sec:fan-components). Chúng không tác dụng bên cạnh lực. Nếu tính cả ba, tổng sẽ sai. Ở @ex:fan-sledge, sợi dây kéo với lực \qty{120}{N} ở góc \qty{30}{°}, và thành phần hướng lên của nó là \qty{60}{N}. Khi đó mặt tuyết đẩy lên với lực \qty{185.25}{N}. Nếu tính lực nâng hai lần, một lần trong sợi dây và một lần trong thành phần, phản lực pháp tuyến giảm xuống \qty{125.25}{N}. Lực kế lò xo nối vào sợi dây chỉ \qty{120}{N}, độ lớn của một lực, không phải của ba lực.
:::

::: misconception mis:fan-normal-mg (Phản lực pháp tuyến luôn bằng $m g$)
"Mặt đất đỡ trọng lượng, nên phản lực pháp tuyến luôn bằng $m g$." Điều này chỉ đúng trên mặt đất nằm ngang. Khi đó cũng không được có lực nào khác vuông góc với mặt đất. Trên mặt dốc, @eq:fan-normal cho $F_N = F_g\cos\theta$, nhỏ hơn trọng lượng. Quyển sách ở @sec:fan-slopes có trọng lượng \qty{19.62}{N}, nhưng tấm ván đẩy nó với lực \qty{15.7}{N}. Dưới xe trượt tuyết ở @ex:fan-sledge, mặt tuyết đẩy lên với lực \qty{185.25}{N}, không bằng trọng lượng \qty{245.25}{N}. Lực nâng của sợi dây gánh phần còn lại. Trong số đọc mô phỏng ở @sec:fan-tilt-lab, số đọc vuông góc với tấm ván giảm từ 9,79 xuống \qty{8.96}{m/s^2} khi tấm ván nghiêng dần.
:::

::: misconception mis:fan-45-best (Cú ném ở góc \qty{45}{°} luôn đi xa nhất)
"Muốn ném xa nhất, hãy luôn nhắm ở góc \qty{45}{°}." Tầm xa của @eq:fan-range chỉ lớn nhất ở \qty{45}{°} với hai điều kiện. Quả bóng chạm đất ở cùng độ cao với điểm xuất phát, và không khí không làm nó chậm lại. Quả tạ rời tay ở độ cao khoảng \qty{2}{m} so với mặt đất. Ở @sec:fan-launch-angle, quả tạ như vậy ném với \qty{14}{m/s} đi xa nhất ở gần \qty{42}{°}, không phải ở \qty{45}{°}. Lực cản còn làm góc tốt nhất thấp hơn nữa, như @fig:fan-drag phác họa. Quả bóng nhẹ như quả bóng bàn đi xa nhất ở khoảng \qty{35}{°}.
:::

::: misconception mis:fan-cosine-along (Thành phần dọc theo mặt dốc nhận côsin)
"Mặt dốc là cạnh dài nằm kề góc, nên nó nhận côsin." Côsin thuộc về thành phần vuông góc với mặt dốc (@sec:fan-slopes, @fig:fan-slope-weight). Góc của mặt dốc nằm giữa trọng lượng và đường vuông góc với mặt dốc, không phải đường dọc theo mặt dốc. Vậy thành phần dọc theo mặt dốc là $F_g\sin\theta$ (@eq:fan-slope-parts). Sàn nằm ngang là phép thử cho quy tắc. Ở \qty{0}{°}, không có gì kéo vật dọc theo sàn, và chỉ có $\sin\qty{0}{°} = 0$ cho kết quả này. Số đọc mô phỏng của bài thực hành ở @sec:fan-tilt-lab cũng đồng ý. Trên tấm ván nằm ngang, số đọc dọc theo tấm ván là \qty{0.03}{m/s^2}, gần bằng không. Ở \qty{23.1}{°}, số đọc dọc theo tấm ván là \qty{3.90}{m/s^2}, gần với $g\sin\theta = \qty{3.85}{m/s^2}$. Giá trị $g\cos\theta = \qty{9.02}{m/s^2}$ thuộc về số đọc vuông góc với tấm ván.
:::

::: misconception mis:fan-top-at-rest (Quả bóng ở đỉnh đường bay không có vận tốc)
"Ở đỉnh, quả bóng dừng lại một lát rồi mới rơi." Ở đó chỉ thành phần thẳng đứng của vận tốc bằng không (@sec:fan-launch-angle). Không có gì đẩy quả bóng theo phương ngang, nên thành phần nằm ngang giữ bằng $v_{0x} = v_0\cos\theta$ suốt chuyến bay. Quả bóng ở @ex:fan-kick vẫn chuyển động với \qty{17.3}{m/s} ở đỉnh đường bay, @fig:fan-ex-kick. Quả bóng chỉ dừng ở đỉnh khi nó bay thẳng lên, như ở @sec:ffa-throw-up. Khi đó $\theta = \qty{90}{°}$, và $v_0\cos\theta = 0$.
:::
