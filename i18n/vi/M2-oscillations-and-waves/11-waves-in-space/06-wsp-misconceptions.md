---
title: Quan niệm sai
source: content/M2-oscillations-and-waves/11-waves-in-space/06-wsp-misconceptions.md
source_hash: "e352c0ee"
translator: agent:m1ch13
reviewed_by: ""
---

Mỗi khối dưới đây nêu một [quan niệm sai]{.idx key="quan niệm sai!về sóng trong không gian"} thường gặp, giải thích vì sao nó có vẻ đúng, và đưa ra kiến thức vật lí thay thế nó.

::: misconception mis:wsp-drum-harmonics (Cái trống có một âm cơ bản và các họa âm, như một sợi dây)
*Quan niệm.* Mọi nhạc cụ đều có một tần số thấp nhất và một dãy họa âm ở 2, 3 và 4 lần tần số đó. Cái trống là thêm một nhạc cụ nữa, nên các mode của nó theo cùng quy luật đó.

*Vì sao có vẻ đúng.* Dây đàn và cột không khí trong ống, mà Chương 8 đã nghiên cứu, quả thật có họa âm, và phần lớn các nhạc cụ chơi giai điệu dùng chúng. Trống tabla và trống timpani cũng cho một cao độ rõ.

*Vật lí.* Các mode của một màng tròn nằm ở các không điểm của hàm Bessel, theo @eq:wsp-drum-frequencies, và các không điểm này không phải là bội nguyên của một số. Mode thứ hai của một mặt trống lí tưởng ở 1,593 lần mode thấp nhất, không phải 2 lần, như @sec:wsp-no-harmonics cho thấy, và @fig:wsp-drum-vs-string so sánh hai dãy. Vậy một cái trống trơn có các âm bội, nhưng không có họa âm, và nó không cho một cao độ rõ. Trống tabla và trống timpani có cao độ vì người làm trống thay đổi màng: một miếng phủ nặng hay không khí trong nồi trống dời các mode tới gần các bội nguyên, như @sec:wsp-tabla-timpani kể.
:::

::: misconception mis:wsp-pitch-rises (Cao độ của một ô tô đang tới tăng dần khi nó tới gần)
*Quan niệm.* Khi một ô tô tiến về phía bạn, cao độ của nó tăng lên mãi. Nó cao nhất khi ô tô ở gần nhất, rồi nó tụt xuống.

*Vì sao có vẻ đúng.* Âm quả thật to dần khi ô tô tới, và nhiều người nghe một âm to dần thành một âm cao dần. Phim hoạt hình và phim ảnh thường thêm một tiếng rít cao dần cho một ô tô đang tới gần.

*Vật lí.* Cao độ phụ thuộc vào phần của vận tốc dọc theo đường ngắm, theo @eq:wsp-doppler-angle. Một ô tô ở xa trên một con đường thẳng tiến gần như thẳng về phía bạn, nên bạn nghe gần như toàn bộ độ dịch, $\qty{438}{Hz}$ với còi của @ex:wsp-car-horn. Khi ô tô tới gần hơn, đường ngắm quay ra khỏi hướng con đường, nên cao độ giảm một chút, rồi nó giảm nhanh trong lúc ô tô đi qua. Nó không bao giờ tăng, như @fig:wsp-mis-car-level cho thấy và @sec:wsp-passing-car giải thích. Cái tăng là độ to: theo định luật nghịch đảo bình phương, cường độ tăng 400 lần khi ô tô đi từ $\qty{200}{m}$ tới $\qty{10}{m}$.
:::

::: figure fig:wsp-mis-car-level {fig=m2-11-mis-car-level width=1.0}
Một ô tô có còi $\qty{400}{Hz}$ chạy tới với $\qty{30}{m/s}$ và đi qua cách bạn $\qty{10}{m}$, gần nhất tại $t = 0$. (a) Cao độ mà bạn nghe: nó giảm một chút khi ô tô tới và giảm nhanh trong lúc ô tô đi qua. (b) Mức âm, tính bằng đêxiben dưới mức tại điểm gần nhất. Hãy so sánh hai hình: độ to tăng 26 dB trong sáu giây cuối, còn cao độ không tăng.
:::

::: misconception mis:wsp-shift-distance (Độ dịch Doppler phụ thuộc vào khoảng cách tới nguồn)
*Quan niệm.* Một nguồn ở gần cho một độ dịch Doppler lớn, và một nguồn ở xa cho một độ dịch nhỏ. [Còi]{.idx key="còi"} của một xe cứu thương cách một kilômét nghe gần như đúng cao độ riêng của nó.

*Vì sao có vẻ đúng.* Gần nguồn, độ dịch thay đổi nhanh, trong lúc nguồn đi qua. Ở xa, nó có vẻ thay đổi ít hơn, và âm nhỏ, nên độ dịch khó nhận ra hơn.

*Vật lí.* Khoảng cách $D$ triệt tiêu trong phép suy ra @eq:wsp-doppler ở @sec:wsp-both-moving. Độ dịch chỉ phụ thuộc vào các tốc độ dọc theo đường ngắm, nên một nguồn tiến thẳng tới với $v_\mathrm{src}$ cho cùng một độ dịch ở $\qty{1}{km}$ như ở $\qty{10}{m}$. Khoảng cách gần nhất của một nguồn đi ngang qua chỉ quyết định sự giảm của cao độ kéo dài bao lâu, như @fig:wsp-car-pass cho thấy. @lab:wsp-doppler-swing dùng điều này: tần số lớn nhất và nhỏ nhất không phụ thuộc vào khoảng cách $D$ của điện thoại B, miễn là điện thoại B ở ngoài đường tròn.
:::

::: misconception mis:wsp-intensity-one-over-r (Cường độ âm giảm theo $1/r$)
*Quan niệm.* Ở xa nguồn gấp đôi, âm mạnh bằng một nửa. Cường độ giảm theo $1/r$, như biên độ của sóng.

*Vì sao có vẻ đúng.* Biên độ của một sóng cầu quả thật giảm theo $1/r$, theo @eq:wsp-spherical-wave. Gần một con đường đông xe, âm cũng giảm theo $1/r$, và đó là trường hợp mà nhiều người biết.

*Vật lí.* Cường độ là công suất trên một đơn vị diện tích, và nó tỉ lệ với bình phương của biên độ, nên nó giảm theo $1/r^2$. Năng lượng của một nguồn nhỏ đi qua mỗi mặt cầu quanh nó, và diện tích của một mặt cầu tăng theo $r^2$, như @sec:wsp-energy-spheres cho thấy. Ở xa gấp đôi, cường độ nhỏ hơn bốn lần, và mức âm thấp hơn 6 dB. Sự giảm theo $1/r$ có thật ở gần một nguồn dạng đường dài, như một con đường đông xe, nơi năng lượng lan trên các mặt trụ. Đó là một trong các giới hạn của định luật nghịch đảo bình phương ở @sec:wsp-inverse-square-limits.
:::

::: misconception mis:wsp-observer-source-same (Người quan sát chuyển động và nguồn chuyển động với cùng tốc độ cho cùng độ dịch)
*Quan niệm.* Chỉ chuyển động tương đối là quan trọng. Một nguồn tiến về phía bạn với $\qty{30}{m/s}$ và bạn tiến về phía nguồn với $\qty{30}{m/s}$ phải cho cùng một độ dịch.

*Vì sao có vẻ đúng.* Trong cơ học, chỉ vận tốc tương đối là quan trọng, như Tập M1 cho thấy. Với tốc độ nhỏ, hai độ dịch gần như bằng nhau, nên các âm hằng ngày không cho thấy sự khác nhau.

*Vật lí.* Âm truyền qua không khí, và không khí là một hệ quy chiếu riêng, như @sec:wsp-medium-frame giải thích. Một nguồn chuyển động làm thay đổi bước sóng trong không khí, còn một người quan sát chuyển động thì không. Vậy @eq:wsp-doppler không đối xứng. Một nguồn tiến tới với $v/2$ làm tần số tăng gấp đôi, nhưng một người quan sát tiến tới với $v/2$ chỉ làm nó tăng thêm một nửa, như @fig:wsp-doppler-ratio cho thấy. Ở $\qty{30}{m/s}$, còi của @ex:wsp-car-horn cho $\qty{438.3}{Hz}$ khi ô tô chuyển động và $\qty{435.0}{Hz}$ khi người nghe chuyển động. Hai độ dịch khác nhau một số hạng cỡ $(u/v)^2$. Trong @lab:wsp-doppler-swing, số hạng này chỉ khoảng $\qty{1}{Hz}$, như @exr:wsp-lab-one-phone cho thấy.
:::
