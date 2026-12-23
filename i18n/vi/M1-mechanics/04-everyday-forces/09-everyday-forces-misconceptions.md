---
title: Những quan niệm sai về các lực trong đời sống
source: content/M1-mechanics/04-everyday-forces/09-everyday-forces-misconceptions.md
source_hash: "097f7c70"
translator: agent:m1ch04
reviewed_by: ""
---

Bạn đã cảm nhận mọi lực của chương này từ rất lâu trước khi đọc về chúng, và từ đó bạn có sẵn một hình dung về từng lực. Những hình dung ấy có ích, nhưng một số thì sai. Các nghiên cứu về sinh viên trong những khóa cơ học đầu tiên đã gặp những quan niệm như dưới đây, và thấy rằng nhiều quan niệm vẫn còn sau khóa học [@clement1982; @halloun1985]. Mỗi khung nêu tên một quan niệm, nói vì sao nó sai, và chỉ ra chỗ trong bài giải quyết nó.

::: misconception mis:normal-equals-weight (Phản lực pháp tuyến luôn bằng trọng lượng)
"Mặt bàn đẩy lên với lực $mg$, vì quyển sách nặng $mg$." Điều này chỉ đúng với một vật đứng yên hoặc chuyển động với vận tốc không đổi trên một mặt nằm ngang, khi không có lực thẳng đứng nào khác. Phản lực pháp tuyến không có công thức riêng. Nó nhận giá trị giữ cho vật không đi vào trong bề mặt, và bạn tìm nó từ định luật 2 Newton. @fig:misconception-normal-equals-weight vẽ ba vật 1,0 kg có cùng trọng lượng và ba phản lực pháp tuyến khác nhau. Một bàn tay ấn xuống làm $F_N$ lớn hơn trọng lượng. Trên mặt nghiêng, $F_N = mg\cos\theta$ nhỏ hơn. Trong thang máy tăng tốc khi đi lên, $F_N = m(g + a_y)$ lớn hơn, theo @eq:apparent-weight. Xem @sec:weight-and-normal-force và @fig:normal-adjusts.
:::

::: figure fig:misconception-normal-equals-weight {fig=m1-04-misconception-normal-equals-weight width=1.0}
Ba vật 1,0 kg, mỗi vật có trọng lượng $F_g = \qty{9.81}{N}$, vẽ theo cùng một tỉ lệ. (a) Một quyển sách nằm yên trên bàn, bị một bàn tay ấn xuống với lực 5,0 N: $F_N = \qty{14.81}{N}$. (b) Một khối gỗ nằm yên trên mặt nghiêng 30°: $F_N = mg\cos 30° = \qty{8.50}{N}$, và lực ma sát nghỉ giữ nó dọc theo mặt nghiêng. (c) Một gói hàng trên sàn thang máy đang tăng tốc đi lên với gia tốc $\qty{2.0}{m/s^2}$: $F_N = \qty{11.81}{N}$.
:::

::: misconception mis:friction-opposes-motion (Lực ma sát luôn ngược chiều chuyển động của vật)
"Lực ma sát luôn hướng về phía sau, ngược với chuyển động." Lực ma sát chống lại sự trượt giữa hai bề mặt, chứ không chống lại chuyển động của vật. Hãy xét một thùng hàng 20 kg trên thùng xe tải đang tăng tốc với gia tốc $\qty{1.5}{m/s^2}$, trên @fig:misconception-friction-opposes-motion. Thùng hàng tăng tốc cùng xe tải, nên phải có một lực hướng về phía trước $\qty{20}{kg} \times \qty{1.5}{m/s^2} = \qty{30}{N}$ tác dụng lên nó. Lực nằm ngang duy nhất lên thùng hàng là lực ma sát nghỉ của sàn xe, nên lực ma sát hướng về phía trước, theo chiều chuyển động. Nếu không có nó, sàn xe sẽ trượt về phía trước bên dưới thùng hàng. Với $\mu_s = 0{,}40$, thùng hàng đứng yên trên sàn xe cho đến gia tốc $\mu_s g = \qty{3.9}{m/s^2}$. Điều này cũng đúng với bàn chân của bạn khi bạn đi bộ và với lốp của một ô tô đang tăng tốc. Xem @sec:friction.
:::

::: figure fig:misconception-friction-opposes-motion {fig=m1-04-misconception-friction-opposes-motion width=1.0}
(a) Một thùng hàng 20 kg trên thùng một xe tải đang tăng tốc sang phải với gia tốc $\qty{1.5}{m/s^2}$; thùng hàng không trượt trên sàn xe. (b) Giản đồ lực của thùng hàng: trọng lượng, phản lực pháp tuyến của sàn xe, và lực ma sát nghỉ $F_{f,s} = \qty{30}{N}$, hướng về phía trước, theo chiều chuyển động và chiều gia tốc.
:::

::: misconception mis:friction-area (Lực ma sát tăng theo diện tích tiếp xúc)
"Một lốp xe rộng hay một viên gạch đặt trên mặt lớn bám tốt hơn, vì có nhiều bề mặt chạm nhau hơn." Lực ma sát khô, $F_{f,k} = \mu_k F_N$ hoặc tối đa $\mu_s F_N$, không phụ thuộc vào diện tích biểu kiến. Sự tiếp xúc thực xảy ra ở đỉnh của những chỗ gồ ghề nhỏ, và diện tích tiếp xúc thực tăng theo tải, chứ không theo diện tích biểu kiến. Một mặt lớn hơn chia cùng một tải cho nhiều chỗ gồ ghề hơn, và mỗi chỗ bị ép ít hơn. @fig:friction-area vẽ viên gạch trên hai mặt với cùng một lực ma sát. Lốp xe là một trường hợp khác: cao su không tuân theo mô hình ma sát khô, như @sec:friction giải thích.
:::

::: misconception mis:heavy-slides-faster (Vật nặng hơn trượt xuống dốc nhanh hơn)
"Một thùng gỗ nặng trượt xuống đường dốc nhanh hơn một thùng nhẹ." Trên mặt nghiêng không có ma sát, $a = g\sin\theta$. Khi có ma sát trượt, $a = g(\sin\theta - \mu_k\cos\theta)$, theo @eq:slope-friction. Khối lượng không có mặt trong cả hai công thức. Một vật nặng hơn có lực kéo xuống dốc lớn hơn, nhưng cũng có phản lực pháp tuyến lớn hơn nên lực ma sát lớn hơn, và có khối lượng lớn hơn phải tăng tốc. Ba đại lượng này tăng theo cùng một tỉ lệ. Quan niệm này có một nguồn gốc đúng trong không khí: ở tốc độ cao, lực cản không tăng theo khối lượng, nên một vật nặng có cùng hình dạng có tốc độ giới hạn lớn hơn, theo @eq:terminal-speed. Đó là một hiệu ứng của lực cản, không phải của lực ma sát. Xem @sec:slopes và @sec:drag.
:::

::: misconception mis:centrifugal-force (Vật chuyển động tròn chịu một lực hướng ra ngoài)
"Ở một khúc cua gắt, có một lực hất bạn ra ngoài, vào cửa xe." Nhìn từ mặt đường, một hệ quy chiếu quán tính, không có lực nào đẩy bạn ra ngoài. Cơ thể bạn có xu hướng tiếp tục đi thẳng, theo định luật 1, trong khi chiếc xe rẽ bên dưới bạn. Khi đó cửa xe đẩy bạn vào trong, về phía tâm khúc cua, và lực đẩy vào trong này là hợp lực làm bạn đi theo khúc cua. Trên giản đồ lực của một vật chuyển động tròn, hợp lực hướng vào tâm và có độ lớn $mv^2/r$. Không có lực hướng ra ngoài nào để thêm vào. Một "lực li tâm" hướng ra ngoài chỉ xuất hiện trong hệ quy chiếu quay cùng chiếc xe, dưới dạng một lực quán tính, và Chương 13 xét nó ở đó. Xem @sec:forces-in-circles.
:::

::: misconception mis:pulley-same-tension (Lực căng ở hai bên ròng rọc nào cũng như nhau)
"Một sợi dây vắt qua ròng rọc có cùng một lực căng ở mọi chỗ." Điều này đúng với một ròng rọc lí tưởng, không có khối lượng và không có ma sát, và một sợi dây lí tưởng. Một ròng rọc thật có khối lượng. Để làm nó quay nhanh hơn, sợi dây phải kéo ở một bên mạnh hơn bên kia, và hiệu của hai lực căng quyết định chuyển động quay nhanh lên bao nhiêu. Một ròng rọc có ma sát ở trục cần một hiệu lực căng ngay cả khi quay với tốc độ không đổi. Một sợi dây quấn chặt quanh một cột cố định là trường hợp cực đoan: lực căng ở hai bên khác nhau một thừa số $e^{\mu_s\theta}$ của @eq:capstan. Xem @sec:tension; Chương 8 tìm các lực căng trên một ròng rọc có khối lượng.
:::
