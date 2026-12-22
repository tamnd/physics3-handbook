---
title: Quan niệm sai
source: content/M1-mechanics/13-accelerated-frames/09-frames-misconceptions.md
source_hash: "b7547b78"
translator: agent:m1ch13
reviewed_by: ""
---

Một số quan niệm dưới đây sinh ra từ chính cơ thể bạn. Khi xe vào cua, bạn thấy mình bị đẩy ra ngoài dù không vật nào đẩy, và khi rơi tự do, bạn không cảm thấy gì dù trọng lực vẫn tác dụng. Mỗi khối nêu một quan niệm sai thường gặp, giải thích vì sao nó có vẻ đúng, và đưa ra kiến thức vật lí thay thế nó.

::: misconception mis:centrifugal-in-inertial-frame (Lực quán tính li tâm ném hòn đá ra ngoài)
*Quan niệm.* Một hòn đá quay trên một sợi dây kéo ra ngoài vì lực quán tính li tâm tác dụng lên nó. Khi sợi dây đứt, lực này ném hòn đá thẳng ra ngoài, ra xa tâm.

*Vì sao có vẻ đúng.* Sợi dây kéo tay bạn ra ngoài. Trong một ô tô đang vào cua, bạn cảm thấy bị đẩy vào cửa xe. Chính chữ "li tâm" có nghĩa là "rời xa tâm".

*Vật lí.* Trong hệ quy chiếu mặt đất, là một hệ quy chiếu quán tính, không có lực nào hướng ra ngoài tác dụng lên hòn đá. Sợi dây kéo nó vào trong, và lực kéo này cho nó gia tốc hướng tâm của đường tròn. Hòn đá kéo tay bạn ra ngoài, theo định luật 3, nhưng lực đó tác dụng lên tay bạn chứ không lên hòn đá. Khi sợi dây đứt, không còn lực nào dọc theo mặt đất tác dụng lên hòn đá, và nó đi tiếp theo đường tiếp tuyến, vuông góc với sợi dây, như @fig:misconception-centrifugal-in-inertial cho thấy. Lực quán tính li tâm chỉ có trong hệ quy chiếu quay cùng sợi dây, là một trong các lực quán tính của @sec:three-forces. Trong hệ quy chiếu đó, hòn đá đứng yên và cân bằng giữa lực kéo của sợi dây và lực quán tính li tâm. Chương 4 đã gặp cùng ý này với một ô tô vào cua.
:::

::: figure fig:misconception-centrifugal-in-inertial {fig=m1-13-misconception-centrifugal-in-inertial width=1.0}
Một hòn đá quay trên một sợi dây, nhìn từ trên xuống. (a) Trong hệ quy chiếu mặt đất, lực duy nhất dọc theo mặt đất là lực kéo của sợi dây, hướng về tâm. Khi sợi dây đứt, hòn đá đi tiếp theo đường tiếp tuyến, không phải thẳng ra ngoài. (b) Trong hệ quy chiếu quay cùng sợi dây, hòn đá đứng yên, và lực quán tính li tâm cân bằng với lực kéo của sợi dây.
:::

::: misconception mis:free-fall-reads-g (Một điện thoại rơi tự do đo được g)
*Quan niệm.* Một gia tốc kế đo gia tốc trọng trường. Vì thế một điện thoại rơi tự do chỉ $g = \const{g}$, và một điện thoại nằm trên bàn chỉ số không.

*Vì sao có vẻ đúng.* Một điện thoại đang rơi có gia tốc $g$. Gia tốc kế đo gia tốc, nên nó phải chỉ $g$.

*Vật lí.* Một gia tốc kế đo $\mathbf{a} - \mathbf{g}$, gia tốc riêng của @sec:accelerometer. Trọng lực kéo khối nhỏ trong cảm biến và vỏ của cảm biến như nhau, nên nó không thể kéo giãn các lò xo. Khi rơi tự do, $\mathbf{a} = \mathbf{g}$ và số chỉ bằng không. Trên bàn, điện thoại không có gia tốc, và số chỉ là $g$ hướng lên, lực đẩy của mặt bàn trên một đơn vị khối lượng. Đây chính là nguyên lí tương đương: gần một điểm, không dụng cụ nào trong một hộp kín phân biệt được trọng lực với một gia tốc của cái hộp.
:::

::: misconception mis:astronaut-feels-no-gravity (Các nhà du hành lơ lửng vì trong vũ trụ không có trọng lực)
*Quan niệm.* Các nhà du hành trên Trạm Vũ trụ Quốc tế lơ lửng vì trạm ở quá xa Trái Đất nên trọng lực của nó không còn nữa.

*Vì sao có vẻ đúng.* Ở xa, trọng lực yếu hơn. Các bức ảnh cho thấy người và dụng cụ lơ lửng, như thể không có gì kéo chúng.

*Vật lí.* Trạm bay ở độ cao khoảng 420 km so với mặt đất, và ở đó trọng lực bằng 88 phần trăm giá trị của nó ở mặt đất. Trạm và mọi thứ trong nó cùng rơi tự do quanh Trái Đất. Trong hệ quy chiếu của trạm, một hệ đang rơi, lực quán tính triệt tiêu trọng lực, như trong @sec:einstein-box. Vì thế không có gì ép các nhà du hành xuống sàn. Trọng lực vẫn có ở đó: không có nó, trạm sẽ bay đi theo một đường thẳng. Một người trong thang máy bị đứt cáp cũng lơ lửng như vậy, trong một thời gian ngắn, ở ngay bề mặt Trái Đất. @fig:misconception-floating vẽ hai hệ quy chiếu.
:::

::: figure fig:misconception-floating {fig=m1-13-misconception-floating width=1.0 alt="Hai hình. Bên trái: Trái Đất vẽ như một đĩa tròn và quỹ đạo của trạm vũ trụ ngay bên ngoài nó, ở độ cao 420 kilômét, đúng tỉ lệ. Tại trạm, một mũi tên g chỉ về tâm Trái Đất, với g bằng 0,88 lần g ở mặt đất. Một đường nét đứt màu xám rời trạm theo tiếp tuyến: khi không có trọng lực, trạm sẽ bay đi theo đường đó. Bên phải: khoang của trạm với một nhà du hành lơ lửng trên sàn. Trên nhà du hành, trọng lượng m g chỉ xuống và lực quán tính trừ m A, có cùng độ lớn, chỉ lên; lực đẩy của sàn F N bằng không."}
(a) Hệ quy chiếu của Trái Đất, đúng tỉ lệ. Ở độ cao 420 km, trọng lực bằng 0,88 giá trị của nó ở mặt đất, và nó uốn đường đi của trạm thành quỹ đạo. Khi không có trọng lực, trạm sẽ bay đi theo tiếp tuyến. (b) Hệ quy chiếu của trạm, một hệ rơi với gia tốc $A = g$. Trọng lượng $m g$ và lực quán tính $-m A$ triệt tiêu nhau. Sàn không đẩy, $F_N = 0$, và nhà du hành lơ lửng.
:::

::: misconception mis:sink-coriolis (Lực Coriolis quyết định chiều xoáy của nước trong bồn rửa)
*Quan niệm.* Nước chảy khỏi bồn rửa theo chiều ngược kim đồng hồ ở nửa bắc của Trái Đất và theo chiều kim đồng hồ ở nửa nam, vì lực Coriolis.

*Vì sao có vẻ đúng.* Các cơn bão đúng là xoáy như vậy, vì lí do đó. Hướng dẫn viên ở xích đạo cho khách du lịch xem nước xoáy theo một chiều ở phía bắc một vạch kẻ và theo chiều kia ở phía nam vạch đó.

*Vật lí.* @sec:sink-myth tìm gia tốc Coriolis trong một bồn rửa: khoảng $\qty{1e-5}{m/s^2}$, nhỏ hơn hàng trăm hay hàng nghìn lần so với các gia tốc của những chuyển động còn lại sau khi đổ nước và của hình dạng lòng bồn. Một bồn rửa có thể chảy theo chiều nào cũng được. Hiệu ứng Coriolis chỉ hiện ra trong một bể tròn lớn được để yên một ngày trước khi tháo nước chậm. Các cơn bão rộng hàng nghìn kilômét và kéo dài nhiều ngày, nên ở đó lực Coriolis thắng. Màn trình diễn ở xích đạo dựa vào cách người hướng dẫn rót nước và xoay cái chậu.
:::

::: misconception mis:one-bulge (Mặt Trăng chỉ tạo ra một chỗ phồng của nước)
*Quan niệm.* Mặt Trăng kéo nước biển về phía nó, nên biển chỉ có một chỗ phồng, ở phía hướng về Mặt Trăng. Mỗi ngày chỉ có một lần nước lớn.

*Vì sao có vẻ đúng.* Trọng lực kéo về phía Mặt Trăng. Một chỗ phồng ở phía xa, ngược phía Mặt Trăng, có vẻ cần một lực đẩy ra xa nó.

*Vật lí.* Cả Trái Đất rơi về phía Mặt Trăng. Trong hệ quy chiếu của Trái Đất, một hệ đang rơi, phần còn lại là gia tốc thủy triều của @sec:tidal-acceleration: hiệu giữa lực hút của Mặt Trăng tại một điểm và tại tâm. Ở phía gần, Mặt Trăng kéo nước mạnh hơn kéo tâm, và ở phía xa thì yếu hơn. Cả hai hiệu đều hướng ra xa tâm, nên có hai chỗ phồng, như @sec:two-bulges cho thấy, và hầu hết các bờ biển có hai lần nước lớn mỗi ngày.
:::

::: misconception mis:newton-is-wrong (Thuyết tương đối và cơ học lượng tử đã chứng minh Newton sai)
*Quan niệm.* Cơ học Newton là một lí thuyết cũ và sai. Thuyết tương đối và cơ học lượng tử đã thay thế nó, và nó chỉ còn được dùng vì nó dễ.

*Vì sao có vẻ đúng.* Các lí thuyết của thế kỉ XX đúng là cho những câu trả lời khác, và mỗi khi hai bên cho kết quả khác nhau, phép thử đều ủng hộ chúng. Sách vở thường nói rằng Einstein đã "lật đổ" Newton.

*Vật lí.* Cơ học Newton là giới hạn của thuyết tương đối khi tốc độ nhỏ so với $c$ và trường hấp dẫn yếu, và là giới hạn của cơ học lượng tử với những vật lớn hơn nhiều so với bước sóng của chúng. @sec:newton-domain cho độ lớn sai số của nó. Chúng là 5 phần $10^{15}$ cho động lượng của một ô tô, vài phần $10^{10}$ cho đồng hồ trên quỹ đạo, và 43 giây cung mỗi thế kỉ cho quỹ đạo của Sao Thủy. Trong miền của nó, sai số của nó nhỏ như vậy, và các kĩ sư và nhà thiên văn dùng nó hằng ngày. Ngoài miền đó, gần $c$ và ở kích thước nguyên tử, nó sai, và các lí thuyết mới thay thế.
:::
