---
title: Bài tập
source: content/M1-mechanics/03-newtons-laws/exercises.md
source_hash: "82380b59"
translator: agent:m1ch03
reviewed_by: ""
---

Lấy $g = 9{,}81$ m/s² và bỏ qua không khí, trừ khi bài cho khác. Với mỗi bài về lực, hãy vẽ giản đồ lực trước khi viết phương trình.

## Định luật 1 và hệ quy chiếu quán tính

::: exercise exr:frames-inertial {level=1 kind=context}
Với mỗi hệ quy chiếu dưới đây, hãy ước lượng độ lớn gia tốc của nó so với mặt đất. Sau đó cho biết hệ đó có là hệ quy chiếu quán tính với sai số 1 phần trăm của $g$ hay không. (a) Một đoàn tàu hãm phanh từ 30 m/s đến dừng hẳn trong 60 s. (b) Một ô tô chạy 10 m/s trên một vòng xuyến bán kính 20 m. (c) Một máy bay bay đều 250 m/s theo một đường thẳng.
:::

::: exercise exr:air-track-limit {level=3 kind=data}
Mười lăm giá trị tốc độ trên @fig:air-track-coast ứng với các thời điểm từ 0,1 s đến 2,9 s, cách nhau 0,2 s, và mỗi giá trị có độ bất định chuẩn 0,0071 m/s. Coi các giá trị tốc độ là độc lập. (a) Tìm độ bất định chuẩn của hệ số góc của đường thẳng khớp với $v(t)$. (b) Với mức hai độ bất định chuẩn, bản ghi này có thể che giấu một lực ma sát lớn nhất bằng bao nhiêu trên một xe trượt 0,20 kg? (c) Bạn thay đổi phép đo như thế nào để giới hạn này nhỏ đi mười lần?
:::

## Lực và khối lượng

::: exercise exr:mass-comparison {level=1 kind=computation}
Một lò xo ở một độ giãn cố định truyền cho vật chuẩn 0,50 kg gia tốc 1,2 m/s². Ở cùng độ giãn đó, nó truyền cho vật thứ hai gia tốc 0,30 m/s². (a) Khối lượng của vật thứ hai bằng bao nhiêu? (b) Buộc hai vật vào nhau và kéo bằng cùng lò xo ở cùng độ giãn. Gia tốc của chúng bằng bao nhiêu?
:::

::: exercise exr:two-forces-angle {level=1 kind=computation}
Hai lực tác dụng lên một vật khối lượng 2,0 kg nằm trên mặt bàn nằm ngang nhẵn, như trên @fig:exr-two-forces. $\mathbf{F}_1$ có độ lớn 6,0 N theo trục $x$, và $\mathbf{F}_2$ có độ lớn 8,0 N hợp với trục $x$ góc 60°. Tìm độ lớn và hướng của hợp lực, và gia tốc của vật.
:::

::: figure fig:exr-two-forces {fig=m1-03-exr-two-forces width=0.6 alt="Top view of a body on a table with two force arrows: F1 of 6 newtons along x and F2 of 8 newtons at 60 degrees to x."}
Hai lực của @exr:two-forces-angle, nhìn từ trên xuống.
:::

::: exercise exr:kibble-power {level=2 kind=estimation}
Ở chế độ chuyển động của một cân Kibble, cuộn dây chuyển động với tốc độ 2 mm/s. Ở chế độ cân, nó giữ một khối lượng 1 kg. (a) Dùng @eq:kibble để tìm tích $UI$. (b) Hiệu điện thế ở chế độ chuyển động vào khoảng 1 V. Ở chế độ cân, cuộn dây phải mang dòng điện bao nhiêu? (c) Để đạt độ chính xác 1 phần $10^8$, cân phải biết tốc độ chính xác đến mức nào?
:::

## Định luật 2

::: exercise exr:stop-car {level=1 kind=context}
Một ô tô 1500 kg chạy 25 m/s (90 km/h) trên đường nằm ngang. Người lái hãm phanh, và xe dừng sau 50 m với gia tốc không đổi. Tìm độ lớn gia tốc, thời gian hãm và lực ma sát của mặt đường lên xe.
:::

::: exercise exr:block-pulled-angle {level=2 kind=computation}
Một khối 5,0 kg nằm trên sàn nằm ngang không ma sát. Một sợi dây kéo nó với lực 20 N hướng lên, hợp với phương ngang góc 30°, như trên @fig:exr-block-angle. (a) Tìm gia tốc của khối. (b) Tìm phản lực pháp tuyến của sàn. (c) Lực kéo theo cùng sợi dây phải bằng bao nhiêu để nhấc khối lên khỏi sàn?
:::

::: figure fig:exr-block-angle {fig=m1-03-exr-block-angle width=0.7 alt="A block on a level floor pulled by a rope at 30 degrees above the horizontal with a force of 20 newtons."}
Khối của @exr:block-pulled-angle và sợi dây kéo nó.
:::

::: exercise exr:lift-scale-rope {level=2 kind=context}
Một buồng thang máy 440 kg chở một người 60 kg đứng trên một cân sức khỏe, như trên @fig:exr-lift-rope. Dây cáp kéo buồng lên với lực 5,5 kN. (a) Vẽ giản đồ lực của buồng cùng với người, coi là một vật, và tìm gia tốc. (b) Vẽ giản đồ lực của người, và tìm số chỉ của cân tính bằng kilôgam. (c) Lực căng bằng bao nhiêu thì cân chỉ 60 kg?
:::

::: figure fig:exr-lift-rope {fig=m1-03-exr-lift-rope width=0.6 alt="A lift car hangs from a cable with tension 5.5 kilonewtons. Inside, a person stands on a scale."}
Thang máy của @exr:lift-scale-rope.
:::

::: exercise exr:jump-force {level=2 kind=estimation}
Đứng thẳng, khuỵu gối, rồi bật nhảy thẳng lên. Hãy ước lượng lực trung bình của sàn lên chân bạn trong lúc bạn đạp sàn. Dùng khối lượng của chính bạn, độ hạ thấp người khi khuỵu và độ cao của cú nhảy, và nêu rõ mỗi con số bạn giả định. So sánh lực này với trọng lượng của bạn.
:::
