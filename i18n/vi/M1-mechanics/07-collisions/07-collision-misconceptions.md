---
title: Những quan niệm sai về va chạm
source: content/M1-mechanics/07-collisions/07-collision-misconceptions.md
source_hash: "5ffa2006"
translator: agent:m1ch07
reviewed_by: ""
---

Một bài toán va chạm cần hai định luật, động lượng và năng lượng, và cần định luật đúng cho mỗi giai đoạn. Một bài kiểm tra về năng lượng và động lượng đã được giao cho hơn 3000 sinh viên trong các khóa vật lí đầu tiên. Nhiều người trong số họ nhầm lẫn hai định luật. Con lắc đạn đạo, bài toán cần cả hai định luật, là bài duy nhất mà sinh viên không tiến bộ [@singh2003]. Mỗi khung dưới đây nêu một quan niệm, giải thích vì sao nó sai và chỉ ra mục giúp bạn hiểu đúng.

::: misconception mis:elastic-means-stretchy (Đàn hồi nghĩa là co giãn được)
"Một quả bóng cao su có va chạm đàn hồi, vì cao su có tính đàn hồi." Trong lời nói hằng ngày, một vật đàn hồi là vật bị kéo giãn rồi bật trở lại. Trong vật lí, một va chạm đàn hồi là va chạm mà động năng toàn phần trước và sau như nhau. Hai nghĩa này thường đi cùng nhau nhưng không nhất thiết. Một quả bóng cao su mềm biến dạng nhiều và mất một phần đáng kể năng lượng vì ma sát trong, với $e$ gần $0{,}8$. Hai viên bi thép cứng chỉ biến dạng một chút và có $e$ gần bằng 1, như @fig:misconception-elastic-means-stretchy cho thấy. Điều quan trọng là vật có trả lại công của sự biến dạng hay không, chứ không phải vật biến dạng nhiều hay ít. Xem @sec:restitution.
:::

::: figure fig:misconception-elastic-means-stretchy {fig=m1-07-misconception-elastic-means-stretchy width=1}
Một quả bóng mềm và một quả bóng cứng được thả từ cùng một độ cao xuống một sàn cứng. (a) Trong lúc tiếp xúc, quả bóng mềm bị ép bẹp nhiều hơn hẳn quả bóng cứng. (b) Quả bóng mềm nảy lên thấp hơn: nó biến dạng nhiều hơn nhưng trả lại ít công hơn. Một va chạm là đàn hồi khi năng lượng được trả lại, chứ không phải khi vật co giãn.
:::

::: misconception mis:kinetic-energy-always-conserved (Động năng được bảo toàn trong mọi va chạm)
"Không có ma sát, nên không có động năng nào bị mất." Động năng không chỉ mất vì ma sát với mặt đất. Trong một va chạm, các vật biến dạng, và công của sự biến dạng chỉ được trả lại một phần. Trong một va chạm mềm, một phần xác định của động năng luôn bị mất, bằng $m_2/(m_1 + m_2)$ của nó khi vật 2 lúc đầu đứng yên, theo @eq:sticky-energy-ratio, dù sàn nhẵn đến đâu. Động năng cũng không phải là một vectơ, nên nó không thể triệt tiêu giữa hai vật chuyển động ngược chiều nhau như động lượng. Xem @sec:collisions-in-1d.
:::

::: misconception mis:sticky-loses-momentum (Một va chạm mềm làm mất động lượng)
"Hai xe dính vào nhau và chậm lại, nên động lượng bị mất." Cặp xe chuyển động chậm hơn chiếc xe nhanh hơn lúc trước, nhưng nó có khối lượng lớn hơn. Động lượng toàn phần $m_1 v_1 + m_2 v_2$ trước và sau va chạm hoàn toàn như nhau trong mọi va chạm không có ngoại lực, đàn hồi hay không, theo @eq:momentum-1d. Điều mà một va chạm mềm làm mất là động năng. Lỗi ngược lại cũng hay gặp: trong con lắc đạn đạo, động lượng của khối gỗ và viên đạn không được bảo toàn trong lúc lắc lên, vì dây treo và trọng lực kéo chúng. Xem @sec:real-collisions.
:::

::: misconception mis:conserved-for-each-body (Mỗi vật giữ động lượng của nó)
"Động lượng được bảo toàn, nên quả bóng giữ động lượng của nó khi nảy ra khỏi tường." Nhiều sinh viên áp dụng các định luật bảo toàn cho một vật [@singh2003]. Động lượng được bảo toàn cho một hệ mà tổng ngoại lực tác dụng lên nó bằng không. Khi một quả bóng bật thẳng trở lại từ tường với cùng tốc độ, động lượng của nó biến thiên một lượng $2mv$. Bức tường, được Trái Đất giữ, nhận độ biến thiên ngược lại. Nếu bạn đứng trên băng và một quả bóng đập vào bạn rồi bật lại, bạn trượt đi nhanh hơn so với khi quả bóng dính vào bạn. Xem @sec:collisions-in-1d.
:::

::: misconception mis:bounce-same-force (Một quả bóng nảy lại đẩy mạnh như một quả bóng dính lại)
"Hai quả bóng có cùng khối lượng và chạm sàn với cùng tốc độ, nên chúng đẩy sàn mạnh như nhau." Một quả bóng nảy ngược lại có động lượng bị đổi chiều, chứ không chỉ bị dừng lại. độ biến thiên động lượng của nó là $(1 + e)mv$, có thể tới hai lần độ biến thiên động lượng của một cục đất nặn dính lại. Trong cùng một thời gian tiếp xúc, lực trung bình lớn hơn tới hai lần, như @fig:misconception-bounce-vs-stick cho thấy. Vì vậy, với hai khối gỗ như nhau, khối bị viên đạn đập vào rồi bật ra chuyển động nhanh hơn khối bị viên đạn găm vào. Xem @sec:real-collisions.
:::

::: figure fig:misconception-bounce-vs-stick {fig=m1-07-misconception-bounce-vs-stick width=1}
Một quả bóng cao su và một quả bóng đất nặn có cùng khối lượng chạm sàn với cùng tốc độ $v$. (a) Các mũi tên động lượng trước và sau: quả bóng cao su rời sàn với tốc độ $ev$ hướng lên, và quả bóng đất nặn dừng lại. (b) độ biến thiên động lượng của mỗi quả bóng: $(1 + e)mv$ với quả bóng cao su và $mv$ với quả bóng đất nặn. Trong cùng một thời gian tiếp xúc, quả bóng cao su đẩy sàn mạnh hơn.
:::

::: misconception mis:assist-from-nowhere (Trợ lực hấp dẫn tạo ra năng lượng từ hư không)
"Tàu thăm dò rời hành tinh với tốc độ bằng tốc độ lúc đi vào. Làm sao nó nhận thêm năng lượng được?" Nó rời đi với cùng tốc độ so với hành tinh, nhưng hành tinh chuyển động. Trong hệ quy chiếu của Mặt Trời, tàu thăm dò nhận thêm động năng, và hành tinh mất đúng bằng lượng đó. Hành tinh nặng đến mức độ biến thiên tốc độ của nó, khoảng \qty{1e-20}{m/s}, không bao giờ đo được. Nhưng độ biến thiên năng lượng của nó không nhỏ. Xem @sec:real-collisions và @ex:jupiter-assist.
:::
