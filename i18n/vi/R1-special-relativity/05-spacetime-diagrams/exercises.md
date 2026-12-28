---
title: Bài tập
source: content/R1-special-relativity/05-spacetime-diagrams/exercises.md
source_hash: "6ffad013"
translator: agent
reviewed_by: ""
---

## Đường vũ trụ

::: exercise exr:std-read-lines {level=1 kind=computation}
@fig:std-exr-lines vẽ bốn đường trên giản đồ không thời gian của một hệ quy chiếu $S$, với $x$ và $ct$ tính bằng mét. Đường A thẳng đứng tại $x = \qty{1}{m}$. Đường B đi qua $(x, ct) = (0, 0)$ và $(\qty{1.5}{m}, \qty{3}{m})$. Đường C đi qua $(\qty{3}{m}, 0)$ và $(0, \qty{4}{m})$. Đường D đi qua $(\qty{-1}{m}, 0)$ và $(\qty{3}{m}, \qty{2}{m})$. (a) Tìm tốc độ của mỗi đường theo đơn vị $c$, và chiều chuyển động. (b) Đường nào không thể là đường vũ trụ của một vật? (c) Các vật B và C gặp nhau ở đâu và lúc nào?
:::

::: figure fig:std-exr-lines {fig=r1-05-exr-lines width=0.7}
Bốn đường của @exr:std-read-lines trên giản đồ của $S$, tính bằng mét. Các đường đứt nét là các tia sáng từ gốc.
:::

::: exercise exr:std-train-tilt {level=1 kind=estimation}
Một đoàn tàu chạy với tốc độ \qty{300}{km/h}. (a) Trên một giản đồ không thời gian với $x$ và $ct$ tính bằng mét, đường vũ trụ của nó nghiêng khỏi phương thẳng đứng một góc bao nhiêu? (b) Giản đồ được vẽ với cùng một tỉ lệ trên cả hai trục. Nó phải cao bao nhiêu để đường vũ trụ lệch sang ngang \qty{1}{mm}?
:::

::: exercise exr:std-echo {level=2 kind=computation}
Một con tàu rời Trái Đất với tốc độ $0{,}6c$, và lúc khởi hành các đồng hồ của cả hai cùng chỉ số không. Một năm sau theo các đồng hồ của Trái Đất, Trái Đất phát một tín hiệu vô tuyến đuổi theo tàu, và tàu gửi nó trở lại ngay lập tức. Dùng năm và năm ánh sáng. (a) Trong hệ quy chiếu của Trái Đất, tín hiệu tới tàu ở đâu và lúc nào? (b) Khi ấy đồng hồ của tàu chỉ bao nhiêu? (c) Tín hiệu dội lại tới Trái Đất lúc nào? (d) Không cần đồng hồ nào ngoài không gian, Trái Đất lấy nửa tổng của thời điểm phát và thời điểm nhận về làm thời điểm của cuộc gặp, và lấy nửa hiệu của chúng nhân với $c$ làm khoảng cách. Chứng tỏ rằng cách này cho kết quả của (a). Đây là quy tắc nào của Chương 2?
:::

## Các trục của một hệ quy chiếu chuyển động

::: exercise exr:std-axes-angle {level=1 kind=computation}
(a) Tìm góc mà mỗi trục của $S'$ quay trên giản đồ của $S$, và góc giữa hai trục của $S'$, ở $0{,}5c$ và ở $0{,}9c$. (b) Ở tốc độ nào thì hai trục của $S'$ hợp với nhau một góc $60^\circ$?
:::

::: exercise exr:std-unit-marks {level=2 kind=derivation}
(a) Chứng tỏ rằng trên giấy, vạch đơn vị của trục $ct'$ cách gốc xa gấp $\sqrt{(1 + \beta^2)/(1 - \beta^2)}$ lần vạch đơn vị của trục $ct$. (b) Tìm hệ số này ở $0{,}5c$, và kiểm tra nó bằng tọa độ của sự kiện đơn vị. (c) Ở tốc độ nào thì trên giấy các vạch của $S'$ cách nhau xa gấp đôi các vạch của $S$?
:::

::: exercise exr:std-read-event {level=1 kind=computation}
Một sự kiện có $x = \qty{4}{m}$ và $ct = \qty{5}{m}$ trong $S$. Một hệ quy chiếu $S'$ chuyển động với tốc độ $0{,}6c$. (a) Phác họa các trục của $S'$ cùng các mét đầu tiên của chúng, rồi ước lượng $ct'$ và $x'$ của sự kiện từ hình phác họa. (b) Tìm $ct'$ và $x'$ từ @eq:lrt-boost. (c) Kiểm tra rằng $c^2t^2 - x^2$ như nhau trong cả hai hệ quy chiếu.
:::

::: exercise exr:std-tangent {level=3 kind=derivation}
(a) Chứng tỏ rằng tiếp tuyến của hypebol $x^2 - c^2t^2 = \qty{1}{m^2}$ tại sự kiện đơn vị của trục $x'$ song song với trục $ct'$. (b) Tiếp tuyến này là đường nào của $S'$? (c) Dùng kết quả ấy để giải thích vì sao một thanh dài một mét đứng yên trong $S'$ lại ngắn hơn một mét trong $S$.
:::

## Đọc giản đồ

::: exercise exr:std-lightning {level=2 kind=context}
Hai tia sét đánh xuống một đường ray thẳng tại hai chỗ cách nhau \qty{6.0}{km}, cùng một lúc theo các đồng hồ dưới mặt đất. Một tên lửa bay dọc theo đường ray với tốc độ $0{,}6c$, theo chiều từ chỗ sét đánh thứ nhất tới chỗ thứ hai. (a) Vẽ cả hai lần sét đánh trên giản đồ của mặt đất, cùng trục $x'$ của tên lửa. Đối với tên lửa, lần sét đánh nào xảy ra trước? (b) Sớm hơn bao nhiêu? (c) Có hệ quy chiếu nào trong đó lần sét đánh kia xảy ra trước không? (d) Trong hệ quy chiếu của tên lửa, hai lần sét đánh cách nhau bao xa?
:::

::: exercise exr:std-which-frame {level=2 kind=computation}
Một sự kiện $A$ có $x = 4$ năm ánh sáng và $ct = 2$ năm trong $S$. Sự kiện $O$ là gốc. (a) Tìm hệ quy chiếu, chuyển động dọc theo trục $x$, trong đó $A$ và $O$ xảy ra cùng một thời điểm. (b) Trong hệ quy chiếu ấy, chúng cách nhau bao xa? (c) Chứng tỏ rằng không hệ quy chiếu nào thấy $A$ và $O$ ở cùng một vị trí. (d) Kiểm tra rằng $c^2t^2 - x^2$ có cùng một giá trị trong $S$ và trong hệ quy chiếu của (a).
:::

::: exercise exr:std-lag-diagram {level=3 kind=derivation}
Một thanh có độ dài riêng $L_0$ đứng yên trong một hệ quy chiếu $S'$ chuyển động với tốc độ $\beta c$, từ $x' = 0$ tới $x' = L_0$. Mỗi đầu thanh có một đồng hồ, chỉnh theo quy tắc của Einstein trong $S'$, và đồng hồ ở đầu sau chỉ số không tại gốc $O$. (a) Tìm sự kiện trên giản đồ của $S$ tại đó đầu trước cắt trục $x$. (b) Tìm số chỉ $ct'$ của đồng hồ đầu trước ở đó, và chứng tỏ rằng nó trễ hơn đồng hồ đầu sau một lượng $\beta L_0$, tức độ trễ của @eq:pst-lag với thời gian tính bằng mét. (c) Tìm sự kiện tại đó đồng hồ đầu trước chỉ số không, và thời điểm của sự kiện ấy trong $S$. (d) Kiểm tra rằng đồng hồ đầu trước, vốn chạy chậm, đi từ số chỉ của (b) tới số không trong khoảng thời gian của (c).
:::
