---
title: Bài tập
source: content/M3-analytical-mechanics/01-constraints/exercises.md
source_hash: "0b88b477"
translator: agent:m1ch12
reviewed_by: ""
---

## Bậc tự do

::: exercise exr:cns-count-systems {level=1 kind=computation}
Hãy đếm số bậc tự do của mỗi hệ bằng @eq:cns-count. (a) Một hạt cườm trên một sợi dây cố định uốn thành đường xoắn ốc. (b) Một quả cầu nhỏ trượt trên mặt ngoài của một mặt cầu cố định và không rời khỏi nó. (c) Một cái que cứng trượt trên một mặt bàn trơn. (d) Hai quả cầu nối bằng một thanh nhẹ, tự do trong không gian. (e) Một con lắc ba, gồm ba thanh và ba quả nặng, dao động trong một mặt phẳng.
:::

::: exercise exr:cns-molecule {level=1 kind=computation}
Hãy coi các nguyên tử của một phân tử là các hạt. (a) Một phân tử cacbon điôxit thẳng, O=C=O. Nếu hình dạng của nó hoàn toàn không thể thay đổi, nó sẽ có bao nhiêu bậc tự do? (b) Làm như vậy với phân tử nước có hình gấp khúc. (c) Các liên kết hóa học thật có thể giãn và uốn, nên ba nguyên tử của mỗi phân tử có chín bậc tự do. Với mỗi phân tử, bao nhiêu trong chín bậc đó làm thay đổi hình dạng của nó? Chương 6 tìm các chuyển động này.
:::

::: exercise exr:cns-linkage {level=2 kind=computation}
@fig:cns-exr-linkage cho thấy hai cơ cấu thanh trong một mặt phẳng, gồm các thanh nối bằng chốt. Các chốt ở O và C gắn cố định vào mặt đất; các chốt khác chuyển động. (a) Hãy đếm số bậc tự do của cơ cấu bốn thanh (bên trái). (b) Đếm số bậc tự do của cơ cấu năm thanh (bên phải). (c) Các kĩ sư dùng cơ cấu bốn thanh trong cần gạt nước kính chắn gió và trong hệ thống treo của ô tô. Vì sao con số ở câu (a) là điều họ muốn?
:::

::: figure fig:cns-exr-linkage {fig=m3-01-exr-linkage width=0.9}
Bên trái: một cơ cấu bốn thanh, với mặt đất giữa hai chốt cố định O và C là thanh thứ tư, và các khớp chuyển động A và B. Bên phải: một cơ cấu năm thanh, với các khớp chuyển động A, B và D.
:::

## Tọa độ suy rộng

::: exercise exr:cns-helix {level=1 kind=derivation}
Một hạt cườm trượt trên một sợi dây trơn uốn thành đường xoắn ốc quanh một trục thẳng đứng: $x = \rho\cos\phi$, $y = \rho\sin\phi$, $z = c\phi$, với $\rho = \qty{5.0}{cm}$ và mỗi vòng cao thêm \qty{5.0}{cm}. (a) Dùng $\phi$ làm tọa độ suy rộng, và viết $K$ và $U$. (b) Dùng sự không đổi của $K + U$ để tìm gia tốc hướng xuống $\ddot z$. (c) So sánh nó với một khối trên một mặt dốc trơn có cùng độ dốc.
:::

::: exercise exr:cns-cone {level=2 kind=derivation}
Một hạt cườm trượt trên mặt trong trơn của một hình nón có đỉnh hướng xuống và trục thẳng đứng. Mặt nón hợp góc $\alpha$ với trục. Hãy dùng làm tọa độ khoảng cách $r$ từ hạt cườm tới đỉnh, đo dọc theo mặt nón, và góc $\phi$ của nó quanh trục. (a) Chứng minh rằng $K = \tfrac12 m(\dot r^2 + r^2\sin^2\alpha\,\dot\phi^2)$ và $U = mgr\cos\alpha$. (b) Cả trọng lượng lẫn lực đẩy của mặt nón đều không có mômen đối với trục. Đại lượng nào giữ không đổi, và nó giới hạn mức hạt cườm có thể tới gần đỉnh như thế nào?
:::

::: exercise exr:cns-config-paths {level=2 kind=context}
@fig:cns-exr-config-paths cho thấy ba đường đi của một con lắc kép trong không gian cấu hình của nó, hình vuông của @fig:cns-torus. (a) Mô tả chuyển động của hai thanh trên mỗi đường. (b) Đường nào đi ra khỏi hình vuông qua một cạnh và quay lại qua cạnh đối diện? Khi đó con lắc làm gì? (c) Đường nào là một mode chuẩn, trong đó hai góc giữ một tỉ số không đổi, như với các con lắc ghép của M2, Chương 4?
:::

::: figure fig:cns-exr-config-paths {fig=m3-01-exr-config-paths width=0.6}
Ba đường đi trong không gian cấu hình của một con lắc kép. Các trục là các góc $\theta_1$ và $\theta_2$, mỗi góc từ $-\pi$ đến $\pi$.
:::

::: exercise exr:cns-sliding-support {level=3 kind=derivation}
Một con lắc chiều dài $l$ và khối lượng $m$ treo vào một khối khối lượng $M$. Khối trượt không ma sát trên một thanh ray nằm ngang, và con lắc dao động trong mặt phẳng thẳng đứng chứa thanh ray. (a) Đếm số bậc tự do, và chọn các tọa độ suy rộng. (b) Chứng minh rằng $K = \tfrac12 (M + m)\dot x^2 + ml\cos\theta\,\dot x\dot\theta + \tfrac12 ml^2\dot\theta^2$, với $x$ là vị trí của khối và $\theta$ là góc của con lắc. (c) Tìm một đại lượng, tuyến tính theo các vận tốc, giữ không đổi, và nói vì sao.
:::

## Liên kết holonom

::: exercise exr:cns-predict-check {level=1 kind=computation}
Hãy nhìn các câu trả lời mà bạn đã viết cho @fig:cns-predict. Một hạt cườm \qty{10}{g} bắt đầu từ trạng thái nghỉ ở đỉnh một vòng trơn bán kính \qty{0.20}{m}. (a) Tìm tốc độ của nó ở cạnh bên của vòng và ở đáy. (b) Tìm lực đẩy của dây ở cạnh bên và ở đáy, cùng với hướng của nó. (c) Lực đẩy bằng không ở độ cao nào trên tâm? Đó có phải là chỗ bạn đã đánh dấu không?
:::

::: exercise exr:cns-atwood-unequal {level=1 kind=computation}
Một máy Atwood mang \qty{2.0}{kg} và \qty{2.5}{kg}, và bắt đầu từ trạng thái nghỉ. (a) Dùng độ cao của khối nhẹ hơn làm tọa độ, và tìm gia tốc của nó từ sự không đổi của $K + U$. (b) Tìm tốc độ của các khối khi khối nặng hơn đã rơi \qty{0.50}{m}. (c) Tìm lực căng.
:::

::: exercise exr:cns-classify {level=1 kind=context}
Với mỗi liên kết, hãy nói nó có phải là holonom không, nó có chứa thời gian không, và nó có thể buông ra không. (a) Một hạt cườm trên một sợi dây cố định uốn thành parabol. (b) Một con lắc có điểm treo được một động cơ di chuyển lên xuống. (c) Một viên bi bên trong một cái bát trơn. (d) Một lưỡi giày trượt băng trên một mặt hồ đóng băng. (e) Một cái lon lăn thẳng xuống một mặt dốc mà không trượt.
:::

::: exercise exr:cns-dome-ice {level=1 kind=computation}
Một khối nước đá trượt từ trạng thái nghỉ ở đỉnh một mái vòm trơn bán kính \qty{0.50}{m}, như trong @fig:cns-dome. (a) Nó rời mái vòm ở độ cao nào trên tâm? (b) Khi đó nó chuyển động nhanh bao nhiêu, và theo hướng nào?
:::

::: exercise exr:cns-ladder {level=3 kind=derivation}
Một cái thang đồng chất khối lượng $m$ và chiều dài $l$ dựa vào một bức tường trơn, với chân thang trên một sàn trơn, như trong @fig:cns-exr-ladder. Nó bắt đầu từ trạng thái nghỉ ở góc $\theta_0$ so với tường và trượt xuống. (a) Khi cả hai đầu còn chạm, nó có bao nhiêu bậc tự do? (b) Chứng minh rằng động năng của nó là $K = \tfrac16 ml^2\dot\theta^2$. (c) Bức tường chỉ có thể đẩy. Chứng minh rằng đầu trên của thang rời tường khi $\cos\theta = \tfrac23\cos\theta_0$.
:::

::: figure fig:cns-exr-ladder {fig=m3-01-exr-ladder width=0.5}
Một cái thang chiều dài $l$ trượt với đầu trên trên một bức tường trơn và chân trên một sàn trơn. Góc $\theta$ đo từ tường; tâm của thang chuyển động trên một đường tròn bán kính $l/2$ quanh góc nhà.
:::

## Chuyển động lăn

::: exercise exr:cns-coin-circle {level=1 kind=computation}
Một đồng xu bán kính \qty{12}{mm} lăn đứng thẳng một vòng quanh một đường tròn bán kính \qty{8.0}{cm} vẽ trên mặt bàn, và dừng ở chỗ xuất phát, quay về cùng hướng. (a) Nó đã quay quanh trục của nó bao nhiêu lần? (b) Một vết lúc đầu ở trên cùng của vành bây giờ ở đâu? (c) Đường tròn bán kính bao nhiêu sẽ đưa vết trở lại trên cùng?
:::

::: exercise exr:cns-parking {level=2 kind=computation}
Một chiếc ô tô đỗ bằng hai bước lùi. Trong mỗi bước, điểm giữa trục sau của nó chuyển động trên một cung bán kính \qty{5.0}{m} trong khi xe quay một góc $15^\circ$, lần đầu về một phía rồi về phía kia. (a) Chứng minh rằng xe kết thúc song song với lúc bắt đầu, dời sang ngang một đoạn $2\rho(1 - \cos\alpha)$ và lùi một đoạn $2\rho\sin\alpha$, với $\rho$ là bán kính và $\alpha$ là góc. (b) Tìm cả hai độ dời. (c) Mọi bước đều tuân theo @eq:cns-no-sideslip. Hãy giải thích vì sao xe vẫn dời sang ngang.
:::
