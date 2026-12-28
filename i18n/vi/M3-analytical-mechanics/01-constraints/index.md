---
title: Liên kết và tọa độ suy rộng
source: content/M3-analytical-mechanics/01-constraints/index.md
source_hash: "ac75e2f5"
translator: agent:m1ch12
reviewed_by: ""
---

::: figure fig:cns-opening {fig=m3-01-opening width=1}
Một hạt cườm trên một vòng dây trơn dựng đứng, được thả ra gần đỉnh. Các chấm là hạt cườm sau những khoảng thời gian bằng nhau: nó nhanh dần trên đường xuống và chậm dần khi đi lên phía bên kia. Các mũi tên là lực của dây lên hạt cườm. Lực này hướng ra ngoài ở gần đỉnh, giảm về không, rồi hướng vào trong và lớn dần tới năm lần trọng lượng ở đáy.
:::

Hãy uốn một đoạn dây cứng thành một vòng tròn, xỏ một hạt cườm vào, và giữ vòng dựng đứng. Thả hạt cườm ra gần đỉnh. Nó chạy xuống một bên, qua đáy, và đi lên phía bên kia gần tới đỉnh (@fig:cns-opening). Bạn có thể nói hạt cườm ở đâu bằng một con số, góc quanh vòng. Bạn có thể đoán tốc độ của nó ở đáy từ độ cao của nó.

Bây giờ hãy áp dụng định luật 2 Newton, @eq:second-law, cho hạt cườm. Có hai lực tác dụng lên nó: trọng lượng của nó, và lực đẩy của dây. Trọng lượng thì bạn biết. Lực đẩy của dây thì bạn không biết trước. Nó đổi độ lớn và hướng dọc đường đi, và nó bằng đúng giá trị cần để giữ hạt cườm trên vòng tròn. Để dùng $\mathbf{F} = m\mathbf{a}$, bạn phải mang lực chưa biết này qua mọi bước. Làm sao mô tả một hạt cườm trên vòng mà không cần lực của vòng?

Chương này trả lời câu hỏi đó, và câu trả lời mở đầu cho cả tập sách. Sợi dây chỉ làm một việc: nó loại bỏ những cách mà hạt cườm có thể chuyển động. Một hạt cườm tự do cần ba con số để xác định vị trí; hạt cườm trên vòng cần một. Một giới hạn như thế đối với chuyển động là một [[constraint|liên kết]], như M1 đã gọi tên trong @sec:free-body-diagrams. Nếu bạn chọn các tọa độ phù hợp với các liên kết, phản lực liên kết sẽ biến mất khỏi những phương trình cần dùng. Khi đó bạn làm việc với đúng số con số mà hệ cần.

Nửa đầu của chương học cách đếm các con số đó và cách chọn chúng. Nó đếm các cách mà một hệ có thể chuyển động, và viết vị trí, vận tốc và năng lượng theo các tọa độ phù hợp. Nó chia liên kết thành hai loại: loại là phương trình giữa các vị trí, như với cái vòng, và loại chỉ giới hạn vận tốc, như với một đồng xu lăn. Nửa sau tìm quy tắc loại bỏ phản lực liên kết trong trường hợp tổng quát, đó là nguyên lí công ảo và nguyên lí d'Alembert. Mỗi ví dụ mẫu được giải trước bằng các định luật Newton, như trong M1, rồi bằng cách mới, để bạn thấy cách mới tiết kiệm được gì.

Chương dùng giản đồ lực và máy Atwood của M1, Chương 3, công và năng lượng của M1, Chương 6, chuyển động lăn của M1, Chương 8, và tọa độ cực của M1, Chương 12. Chương cũng dùng con lắc đơn của M2, Chương 1.

## Mục tiêu

Sau chương này, bạn có thể:

- đếm số bậc tự do của một hệ các hạt và các vật, khi biết các liên kết giữa chúng;
- chọn các tọa độ suy rộng phù hợp với các liên kết, và viết vị trí, vận tốc và động năng theo chúng;
- phân biệt liên kết holonom với liên kết không holonom, và liên kết cố định với liên kết chuyển động;
- giải thích vì sao một đồng xu lăn hay một chiếc ô tô đang đỗ có thể tới mọi vị trí, dù nó không thể đi ngang;
- định nghĩa dịch chuyển ảo, và chứng minh rằng lực của các liên kết lí tưởng không sinh công ảo;
- dùng nguyên lí công ảo cho một trạng thái cân bằng và nguyên lí d'Alembert cho một chuyển động, không cần phản lực liên kết, và so sánh mỗi cách với lời giải bằng các định luật Newton;
- đo lực kéo nâng một cái chai bằng một hệ ròng rọc, và so sánh nó với dự đoán của công ảo.

## Bạn đã sẵn sàng chưa?

Chương này dùng tọa độ cực, máy Atwood, quy tắc đạo hàm hàm hợp và chuyển động lăn. Hãy thử các câu hỏi. Nếu một câu trả lời sai, hãy đọc lại M1, Chương 12 (@eq:polar-acceleration), M1, Chương 3 (@eq:atwood-a) hay M1, Chương 8 (@eq:rolling-condition), hoặc phần của math3:N2 về quy tắc đạo hàm hàm hợp.

::: check chk:cns-ready
1. Một hạt cườm nằm ở $x = \qty{0.12}{m}$, $y = \qty{-0.16}{m}$, đo từ tâm của một vòng với $y$ hướng lên. Tìm khoảng cách của nó tới tâm và góc của nó tính từ phương thẳng đứng hướng xuống.
2. Hạt cườm chuyển động quanh vòng bán kính \qty{0.20}{m} với tốc độ góc không đổi \qty{3.0}{rad/s}. Dùng @eq:polar-acceleration để tìm độ lớn và hướng của gia tốc của nó.
3. Một máy Atwood mang \qty{1.0}{kg} ở một bên và \qty{1.5}{kg} ở bên kia. Tìm gia tốc và lực căng của dây, với $g = \const{g}$.
4. Một điểm chuyển động trên một đường tròn với $x = R\sin\theta$. Tìm $\dot x$ bằng quy tắc đạo hàm hàm hợp. Cho giá trị của nó khi $R = \qty{0.20}{m}$, $\theta = 30^\circ$ và $\dot\theta = \qty{2.0}{rad/s}$.
5. Một bánh xe bán kính \qty{0.30}{m} lăn không trượt với \qty{2.0}{rad/s}. Tâm của nó chuyển động nhanh bao nhiêu, và nó đi được bao xa trong mười vòng?
:::

## Dự đoán

::: figure fig:cns-predict {fig=m3-01-predict width=0.7}
Một hạt cườm trên một vòng trơn dựng đứng, được thả từ trạng thái nghỉ ở đỉnh với một cú đẩy nhẹ. Hình chỉ vẽ trọng lượng $mg$; lực của dây là điều cần đoán.
:::

Trước khi đọc tiếp, hãy nhìn @fig:cns-predict. Hạt cườm bắt đầu từ trạng thái nghỉ ở đỉnh của một vòng trơn và trượt xuống. Ở đáy, dây đẩy hạt cườm mạnh bao nhiêu, tính theo đơn vị trọng lượng của nó, và theo hướng nào? Ở đâu đó trên đường xuống, lực đẩy của dây đổi từ hướng ra ngoài sang hướng vào trong. Hãy đánh dấu chỗ bạn nghĩ điều đó xảy ra, và viết ra một lí do. @sec:cns-generalized-coordinates trả lời cả hai câu hỏi.
