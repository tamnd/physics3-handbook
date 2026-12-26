---
title: Đồng hồ chuyển động chạy chậm hơn
source: content/R1-special-relativity/03-time-dilation-and-length-contraction/01-tdl-time-dilation.md
source_hash: "dc2c3225"
translator: agent
reviewed_by: ""
---

Ở Chương 2, một đồng hồ ánh sáng trong toa tàu chuyển động chạy chậm hơn đối với sân ga. Tiên đề thứ nhất mở rộng kết quả đó cho mọi đồng hồ. Thế nhưng hành khách cũng có thể nói như vậy về các đồng hồ trên sân ga, vì với chị ấy sân ga mới là bên chuyển động. Cả hai không thể cùng chậm hơn theo cùng một nghĩa. Muốn thấy vì sao ở đây không có mâu thuẫn, ta cần phát biểu quy tắc thật cẩn thận, bằng các sự kiện và các đồng hồ đo thời gian giữa chúng.

## Một đồng hồ có mặt ở cả hai sự kiện

Lấy hai sự kiện: một đồng hồ đi qua một chỗ, và một lúc sau nó đi qua một chỗ khác. Một đồng hồ trong toa tàu có mặt ở cả hai sự kiện. Nó đọc thẳng được khoảng thời gian giữa chúng. Sân ga không có một đồng hồ nào ở cả hai chỗ. Nó phải dùng hai đồng hồ của mình, mỗi đồng hồ ở một sự kiện, đã được chỉnh về cùng một giờ theo quy tắc Einstein ở @sec:pst-synchronising. Như vậy hai hệ quy chiếu đo cùng một cặp sự kiện bằng những dụng cụ khác nhau.

::: definition def:tdl-dilation (Sự giãn thời gian)
Cho một đồng hồ có mặt ở hai sự kiện, và giả sử nó đọc được khoảng thời gian $\Delta t_0$ giữa chúng. Trong một hệ quy chiếu mà đồng hồ ấy chuyển động với tốc độ $v$, khoảng thời gian giữa cũng hai sự kiện đó, đọc trên hai đồng hồ của hệ, là

$$
\Delta t = \gamma\,\Delta t_0 = \frac{\Delta t_0}{\sqrt{1 - v^2/c^2}} .
$$ {#eq:tdl-dilation}

Vì $\gamma > 1$, đồng hồ có mặt ở cả hai sự kiện đọc được khoảng thời gian ngắn nhất giữa chúng. Đó là **sự giãn thời gian**.
:::

Đồng hồ ánh sáng cho ngay quy tắc này.

::: derivation der:tdl-dilation (Sự giãn thời gian suy ra từ đồng hồ ánh sáng)
Cho đồng hồ chuyển động là một đồng hồ ánh sáng có hai gương đặt vuông góc với phương chuyển động. Một nhịp là một cặp sự kiện: ánh sáng rời gương dưới, rồi quay về gương dưới. Cả hai đều xảy ra tại đồng hồ, nên đồng hồ đọc được nhịp $T_0 = 2L/c$. Trên sân ga, cũng hai sự kiện đó cách nhau một quãng $vT$, và các đồng hồ của sân ga cho khoảng thời gian $T = \gamma T_0$ (@eq:pst-tick-moving). Một khoảng thời gian dài hơn $\Delta t_0$ gồm $\Delta t_0/T_0$ nhịp, và trên sân ga mỗi nhịp kéo dài $\gamma T_0$. Vậy cả khoảng ấy kéo dài $\gamma\,\Delta t_0$. Theo tiên đề thứ nhất, mọi đồng hồ khác trong toa tàu đều chạy khớp với đồng hồ ánh sáng, nên kết quả đúng cho mọi đồng hồ.
:::

Chương 6 gọi thời gian trên đồng hồ có mặt ở cả hai sự kiện là thời gian riêng giữa chúng. Chữ "riêng" ở đây có nghĩa là "của chính nó", như thời gian của chính đồng hồ ấy.

::: example ex:tdl-train (Một đồng hồ trên đoàn tàu nhanh đi qua hai đồng hồ của sân ga)
*Bài toán.* Một đoàn tàu chuyển động với tốc độ $0{,}6c$ dọc theo sân ga. Hai đồng hồ trên sân ga, A và B, cách nhau \qty{1.80}{km} và đã được chỉnh về cùng một giờ theo quy tắc Einstein. Một đồng hồ trên tàu chỉ số không khi nó đi qua A, và lúc đó A cũng chỉ số không. Khi đồng hồ trên tàu đi qua B, nó và đồng hồ B chỉ bao nhiêu?

*Lời giải.* Trong hệ quy chiếu của sân ga, đồng hồ trên tàu đi hết \qty{1.80}{km} với tốc độ $0{,}6c$. Đồng hồ B chỉ

$$
\Delta t = \frac{1800}{0.6 \times 2.998 \times 10^8} = \qty{10.0}{\micro s} .
$$

Đồng hồ trên tàu có mặt ở cả hai sự kiện, nên nó chỉ $\Delta t_0$. Ở tốc độ $0{,}6c$ thì $\gamma = 1{,}25$, và @eq:tdl-dilation cho $\Delta t_0 = \Delta t/\gamma = 10{,}0/1{,}25 = \qty{8.0}{\micro s}$. Khi đồng hồ trên tàu đi qua B, nó chỉ \qty{8.0}{\micro s} còn B chỉ \qty{10.0}{\micro s}.

*Kiểm tra.* Hai số đọc nằm cạnh nhau tại cùng một chỗ, nên mọi hệ quy chiếu đều đồng ý về chúng. Một bức ảnh chụp tại B sẽ cho thấy cả hai.
:::

## Mỗi hệ thấy đồng hồ của hệ kia chạy chậm hơn

Bây giờ hãy xét hệ quy chiếu của đoàn tàu. Với hành khách, sân ga chuyển động lùi với tốc độ $0{,}6c$, nên các đồng hồ của nó chạy chậm đi $\gamma = 1{,}25$ lần. Trong \qty{8.0}{\micro s} của chuyến đi theo đồng hồ của chị ấy, đồng hồ A chỉ nhích thêm $8{,}0/1{,}25 = \qty{6.4}{\micro s}$. Thế nhưng đồng hồ B lại chỉ \qty{10.0}{\micro s} khi nó tới chỗ đồng hồ trên tàu. Nếu B cũng chạy chậm hơn thì sao có thể như vậy?

Câu trả lời là độ trễ ở @sec:pst-simultaneity. Hai đồng hồ A và B được chỉnh theo quy tắc Einstein trong hệ quy chiếu của sân ga. Với hành khách, chúng không chỉ cùng một giờ. Đồng hồ ở phía sau của sân ga đang chuyển động chạy nhanh hơn một lượng $Lv/c^2$ (@eq:pst-lag), trong đó $L = \qty{1.80}{km}$ là khoảng cách giữa chúng trong hệ quy chiếu của chính chúng. Sân ga chuyển động lùi, nên phía sau của nó là đồng hồ B. Đồng hồ B nhanh hơn A một lượng

$$
\frac{Lv}{c^2} = \frac{1800 \times 0.6}{2.998 \times 10^8} = \qty{3.6}{\micro s} .
$$

Vậy trong hệ quy chiếu của đoàn tàu, B bắt đầu từ \qty{3.6}{\micro s} trong khi A chỉ số không. Trong \qty{8.0}{\micro s} của chuyến đi, B nhích thêm \qty{6.4}{\micro s}, và khi tới nơi nó chỉ $3{,}6 + 6{,}4 = \qty{10.0}{\micro s}$ (@fig:tdl-reciprocal). Hai hệ quy chiếu đồng ý về mọi số đọc tại cùng một chỗ. Chúng chỉ khác nhau ở chỗ những số đọc nào xảy ra cùng lúc tại hai nơi.

::: figure fig:tdl-reciprocal {fig=r1-03-reciprocal width=1}
Chuyến đi của @ex:tdl-train trong hai hệ quy chiếu. (a) Hệ quy chiếu của sân ga. Hai đồng hồ A và B cách nhau \qty{1.80}{km} và chỉ cùng một giờ. Đồng hồ trên tàu chuyển động sang phải với tốc độ $0{,}6c$, đi mất \qty{10.0}{\micro s} theo A và B, nhưng bản thân nó chỉ đọc được \qty{8.0}{\micro s}. (b) Hệ quy chiếu của đoàn tàu. Sân ga chuyển động sang trái với tốc độ $0{,}6c$, và các đồng hồ của nó chạy chậm hơn. B bắt đầu nhanh hơn A \qty{3.6}{\micro s}, nhích thêm \qty{6.4}{\micro s} trong chuyến đi và chỉ \qty{10.0}{\micro s} khi tới nơi, đúng như ở (a).
:::

Hệ quy chiếu của đoàn tàu còn cho thêm một con số. Trong hệ này sân ga chuyển động với tốc độ $0{,}6c$ trong \qty{8.0}{\micro s}, nên đồng hồ B đi tới từ cách xa $0{,}6 \times 2{,}998 \times 10^8 \times 8{,}0 \times 10^{-6} = \qty{1.44}{km}$. Đó là $1{,}80/1{,}25$. Khoảng cách giữa A và B, vốn đứng yên trên sân ga, ngắn hơn trong hệ quy chiếu mà chúng chuyển động. @sec:tdl-length-contraction sẽ bàn tiếp điều này.

## Điều mà quy tắc không nói

Sự giãn thời gian không phải là hiệu ứng của thời gian ánh sáng đi tới mắt. Trong @ex:tdl-train, mỗi số đọc được lấy từ một đồng hồ đặt ngay cạnh sự kiện, nên không có tín hiệu nào phải đi. Một đồng hồ nhìn từ xa còn chịu thêm sự dịch Doppler. Sự dịch này làm đồng hồ trông như chạy nhanh khi nó tiến lại gần, và chạy chậm khi nó đi ra xa. Đó là một hiệu ứng riêng, và Chương 10 sẽ bàn về nó.

Đồng hồ chuyển động cũng không bị hỏng. Trong hệ quy chiếu của chính nó, nó đứng yên và chạy với nhịp bình thường, và mọi quá trình trong hệ của nó đều diễn ra khớp với nó. Một hành khách trên tàu không cảm thấy gì, và theo đồng hồ đeo tay của chị ấy, tim chị vẫn đập với nhịp bình thường. Chỉ khi so với hai đồng hồ của một hệ khác, hệ số $\gamma$ mới hiện ra.

::: check chk:tdl-dilation
1. Một đồng hồ chuyển động với tốc độ $0{,}8c$ đi qua hai đồng hồ của một phòng thí nghiệm đặt cách nhau \qty{240}{m}. Theo các đồng hồ của phòng thí nghiệm, chuyến đi kéo dài bao lâu? Theo đồng hồ chuyển động thì sao?
2. Trong câu 1, đồng hồ nào có mặt ở cả hai sự kiện?
3. Đoàn tàu của @ex:tdl-train quay về với cùng tốc độ, nên đồng hồ của nó đi qua B rồi mới tới A. Nó chỉ số không ở B. Ở A nó chỉ bao nhiêu?
4. Vì sao hành khách và sân ga đồng ý về số đọc của đồng hồ trên tàu và đồng hồ B lúc chúng gặp nhau?
:::
