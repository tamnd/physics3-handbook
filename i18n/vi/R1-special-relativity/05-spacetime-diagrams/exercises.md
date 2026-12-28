---
title: Bài tập
source: content/R1-special-relativity/05-spacetime-diagrams/exercises.md
source_hash: "3afdd8e3"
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

## Khoảng không thời gian

::: exercise exr:std-classify {level=1 kind=computation}
Tìm khoảng không thời gian giữa mỗi cặp sự kiện trong $S$, và loại của nó. Với một cặp kiểu thời gian, tìm hệ quy chiếu thấy cả hai sự kiện ở cùng một chỗ, và khoảng thời gian giữa chúng trong hệ ấy. Với một cặp kiểu không gian, tìm hệ quy chiếu thấy chúng xảy ra cùng lúc, và khoảng cách giữa chúng trong hệ ấy. (a) $\Delta x = \qty{3}{m}$ và $c\,\Delta t = \qty{5}{m}$. (b) $\Delta x = \qty{12}{m}$ và $\Delta t = \qty{20}{ns}$. (c) Một đèn lóe sáng tại $x = 0$, $t = 0$, và một đầu thu tại $x = \qty{2.998}{m}$ bắt được ánh sáng lúc $t = \qty{10.0}{ns}$.
:::

::: exercise exr:std-moon-radar {level=2 kind=context}
Một đài thiên văn gửi một xung laser tới một gương phản xạ mà các nhà du hành vũ trụ để lại trên Mặt Trăng. Tín hiệu dội về \qty{2.564}{s} sau khi xung rời đi. Coi Trái Đất và Mặt Trăng đứng yên trong một hệ quy chiếu $S$, và dùng giây và giây ánh sáng. (a) Mặt Trăng ở cách bao xa? (b) Tìm khoảng không thời gian giữa lúc phát và lúc phản xạ, giữa lúc phản xạ và lúc tín hiệu về, và giữa lúc phát và lúc tín hiệu về. (c) Một tàu vũ trụ bay ngang qua đài thiên văn đúng lúc phát, với tốc độ $0{,}5c$ về phía Mặt Trăng. Tìm thời điểm và vị trí của sự phản xạ và của lúc tín hiệu về trong hệ quy chiếu của tàu, rồi kiểm tra các khoảng không thời gian của (b).
:::

::: exercise exr:std-proper-distance {level=2 kind=derivation}
Hai sự kiện có $\Delta x > c\,|\Delta t|$ trong $S$. (a) Chứng tỏ rằng hệ quy chiếu ở $\beta = c\,\Delta t/\Delta x$ thấy chúng xảy ra cùng lúc, cách nhau $\sqrt{\Delta x^2 - c^2\Delta t^2}$. (b) Từ tính bất biến của khoảng không thời gian, chứng tỏ rằng mọi hệ quy chiếu khác đều thấy hai sự kiện cách nhau xa hơn. (c) Chứng tỏ theo cách tương tự rằng, với một cặp kiểu thời gian, hệ quy chiếu thấy cả hai sự kiện ở cùng một chỗ là hệ thấy khoảng thời gian giữa chúng ngắn nhất.
:::

## Nón ánh sáng và tính nhân quả

::: exercise exr:std-two-stars {level=2 kind=computation}
Hai ngôi sao A và B đứng yên cách nhau 6 năm ánh sáng trong hệ quy chiếu của Trái Đất. Sao A nổ, và sao B nổ 4 năm sau theo các đồng hồ của hệ ấy. (a) Vụ nổ của A có thể là nguyên nhân của vụ nổ của B không? (b) Trong những hệ quy chiếu nào thì B nổ trước? (c) Trả lời lại câu (a) nếu B nổ 8 năm sau A. Sau đó tìm hệ quy chiếu thấy cả hai vụ nổ ở cùng một chỗ, và khoảng thời gian giữa chúng trong hệ ấy.
:::

::: exercise exr:std-garage {level=1 kind=computation}
Một chiếc ô tô dài \qty{5.0}{m} chạy vào một nhà để xe dài \qty{4.0}{m}. (a) Ô tô phải chạy nhanh bao nhiêu để hệ quy chiếu của nhà để xe thấy nó ngắn hơn nhà để xe? (b) Ở $0{,}8c$, nhà để xe dài bao nhiêu trong hệ quy chiếu của ô tô? (c) Ở $0{,}8c$, xét sự kiện $R$ khi đuôi xe đi qua cửa và sự kiện $F$ khi đầu xe chạm tới tường sau. Trong hệ quy chiếu của nhà để xe, sự kiện nào xảy ra trước, và trong hệ quy chiếu của ô tô thì sao? Tìm khoảng không thời gian giữa chúng.
:::

::: exercise exr:std-ftl-paradox {level=3 kind=derivation}
Một thiết bị gửi tín hiệu với tốc độ $u = Uc$, với $U > 1$, trong hệ quy chiếu của bên gửi. Một con tàu rời Trái Đất với tốc độ $\beta c$, và lúc tàu đi các đồng hồ của cả hai cùng chỉ số không. Vào thời điểm $T$ theo đồng hồ của mình, Trái Đất gửi một tín hiệu đuổi theo tàu. Tàu trả lời ngay lập tức, bằng chính thiết bị ấy, về phía Trái Đất. (a) Chứng tỏ rằng khi $\beta > 1/U$, một hệ quy chiếu chuyển động với tốc độ $\beta c$ thấy tín hiệu của Trái Đất tới nơi trước khi nó được gửi đi. (b) Chứng tỏ rằng câu trả lời về tới Trái Đất vào thời điểm $T U^2 (1 - \beta^2)/(U - \beta)^2$ theo đồng hồ của Trái Đất. (c) Tìm thời điểm này với $U = 3$, $\beta = 0{,}8$ và $T = 1$ năm. (d) Chứng tỏ rằng câu trả lời về tới trước khi câu hỏi được gửi đi mỗi khi $\beta > 2U/(1 + U^2)$.
:::

::: exercise exr:std-barn-stop {level=3 kind=derivation}
Lấy cây sào và nhà kho của @ex:std-barn ở $0{,}8c$, nhưng cửa sau đóng kín và chắc như một bức tường. Trong hệ quy chiếu của nhà kho, đầu trước của cây sào đâm vào cửa sau tại $x = \qty{6}{m}$, $ct = 0$, và dừng lại ngay ở đó. (a) Tin về sự dừng lại chạy ngược dọc theo cây sào không nhanh hơn ánh sáng. Sớm nhất nó có thể tới đầu sau ở đâu và lúc nào? (b) Cho tới lúc ấy, đầu sau vẫn tiếp tục chuyển động với tốc độ $0{,}8c$. Khi cả cây sào đã dừng, nó dài nhiều nhất bao nhiêu, và nó có nằm trong nhà kho không? (c) Kết quả này nói gì về một vật rắn trong thuyết tương đối?
:::

## Thực hành

::: exercise exr:std-ride {level=2 kind=data}
Một người đi xe đạp ghi lại một chuyến đi theo cách của @lab:std-walk. Bản ghi cho thấy \qty{2.4}{km} dọc một con đường thẳng trong \qty{6.0}{min}, một lần dừng \qty{2.0}{min}, và đường về trong \qty{8.0}{min}. (a) Tìm hai tốc độ, và góc nghiêng của mỗi chặng trên một giản đồ tính bằng mét. (b) Giản đồ ấy cho cả chuyến đi cao bao nhiêu, so với khoảng cách từ Trái Đất tới Mặt Trời? (c) Theo quy tắc của @ex:std-walk-lean, một đồng hồ trên xe đạp chậm hơn một đồng hồ ở điểm xuất phát bao nhiêu?
:::
