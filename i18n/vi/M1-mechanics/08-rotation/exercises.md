---
title: Bài tập
source: content/M1-mechanics/08-rotation/exercises.md
source_hash: "bf2dc1ef"
translator: agent:m1ch08
reviewed_by: ""
---

Lấy $g = \const{g}$. Ghi mỗi đáp số với số chữ số có nghĩa của dữ liệu.

## Các đại lượng góc và mômen quán tính

::: exercise exr:wheel-spin-up {level=1 kind=computation}
Một đá mài là một đĩa đồng chất $\qty{2.0}{kg}$, bán kính $\qty{0.10}{m}$. Từ trạng thái nghỉ, động cơ của nó cho nó một mômen lực không đổi $\qty{0.50}{N m}$. Bỏ qua ma sát. (a) Tìm gia tốc góc của nó. (b) Mất bao lâu để nó đạt 3000 vòng/phút? (c) Nó quay được bao nhiêu vòng trong thời gian đó? (d) Động năng quay của nó ở 3000 vòng/phút bằng bao nhiêu?
:::

::: exercise exr:three-masses-rod {level=1 kind=computation}
Một thanh nhẹ dài $\qty{1.0}{m}$ mang ba quả cầu nhỏ: $\qty{1.0}{kg}$ ở đầu trái, $\qty{2.0}{kg}$ ở giữa và $\qty{3.0}{kg}$ ở đầu phải, như @fig:exr-three-masses-rod cho thấy. (a) Tìm mômen quán tính đối với trục A đi qua đầu trái, vuông góc với thanh. (b) Tìm nó đối với trục song song B đi qua điểm giữa. (c) Tìm khối tâm, và chứng tỏ rằng hai kết quả của bạn tuân theo định lí trục song song.
:::

::: figure fig:exr-three-masses-rod {fig=m1-08-exr-three-masses-rod width=0.7}
Ba quả cầu nhỏ trên một thanh nhẹ, với hai trục A và B vuông góc với thanh (@exr:three-masses-rod).
:::

::: exercise exr:earth-rotation-energy {level=1 kind=estimation}
Ước lượng động năng quay của Trái Đất. Dùng $M = \qty{5.97e24}{kg}$, $R = \const[3]{R_E_mean}$, $I = 0{,}331MR^2$ và một vòng quay trong $\qty{23.93}{h}$. So sánh nó với động năng của chuyển động của Trái Đất quanh Mặt Trời, ở $\qty{29.8}{km/s}$, và với năng lượng mà toàn bộ loài người dùng trong một năm, khoảng $\qty{6e20}{J}$.
:::

::: exercise exr:hollow-cylinder {level=2 kind=derivation}
Một ống dày khối lượng $M$ có bán kính trong $R_1$ và bán kính ngoài $R_2$. Chứng tỏ rằng mômen quán tính của nó đối với trục của nó là $\tfrac12M(R_1^2 + R_2^2)$. Kiểm tra kết quả trong các giới hạn $R_1 = 0$ và $R_1 \to R_2$.
:::

::: exercise exr:centrifuge {level=2 kind=context}
Một máy li tâm phòng thí nghiệm phải cho một mẫu ở $\qty{0.10}{m}$ tính từ trục một gia tốc $1000g$. (a) Nó phải quay với tốc độ bao nhiêu vòng/phút? (b) Rôto đạt tốc độ này từ trạng thái nghỉ trong $\qty{10}{s}$ với gia tốc góc không đổi. Tìm phần gia tốc của mẫu dọc theo đường tròn của nó trong khi rôto quay nhanh dần, và so sánh nó với phần hướng vào trục ở cuối. (c) Lồng của một máy giặt có bán kính $\qty{0.25}{m}$ và quay ở 1400 vòng/phút. Nó cho quần áo ép vào thành lồng một gia tốc bằng bao nhiêu, tính theo đơn vị $g$?
:::

::: exercise exr:cone-inertia {level=3 kind=derivation}
Một hình nón đặc đồng chất có khối lượng $M$, bán kính đáy $R$ và chiều cao $H$, như @fig:exr-cone-inertia cho thấy. Tìm mômen quán tính của nó đối với trục của nó. Kết quả có phụ thuộc vào $H$ không?
:::

::: figure fig:exr-cone-inertia {fig=m1-08-exr-cone-inertia width=0.45}
Một hình nón đặc với trục thẳng đứng, được chia thành các đĩa mỏng (@exr:cone-inertia).
:::

## Các định lí về trục quay

::: exercise exr:parallel-axis-3d {level=2 kind=derivation}
Đặt khối tâm của một vật tại gốc tọa độ, và cho trục thứ nhất là trục $z$. Một trục song song đi qua điểm $(a, b, 0)$. Viết khoảng cách của một mẩu $\mathrm{d}m$ tại $(x, y, z)$ đến mỗi trục, và chứng minh định lí trục song song bằng tọa độ. Bạn dùng tính chất nào của khối tâm, và ở đâu?
:::

## Mômen lực

::: exercise exr:bolt-torque {level=1 kind=computation}
Các đai ốc của bánh xe ô tô cần một mômen lực $\qty{40}{N m}$. Cờ lê của bạn dài $\qty{0.20}{m}$, như trong @fig:exr-bolt-torque. (a) Bạn phải tác dụng một lực bằng bao nhiêu ở đầu tay cầm, vuông góc với nó? (b) Bạn cần lực bằng bao nhiêu nếu bạn đẩy hợp với tay cầm một góc $\qty{60}{°}$?
:::

::: figure fig:exr-bolt-torque {fig=m1-08-exr-bolt-torque width=0.6}
Một cờ lê trên đai ốc bánh xe, được đẩy vuông góc với tay cầm và hợp với nó một góc $\qty{60}{°}$ (@exr:bolt-torque).
:::

::: exercise exr:measure-wheel-inertia {level=2 kind=computation}
Để đo mômen quán tính của một bánh xe, bạn quấn một sợi dây quanh moay ơ bán kính $\qty{0.020}{m}$ của nó và treo một vật $\qty{0.50}{kg}$ vào dây, như @fig:exr-measure-wheel-inertia cho thấy. Từ trạng thái nghỉ, vật rơi $\qty{1.00}{m}$ trong $\qty{4.0}{s}$. Bỏ qua ma sát của trục. (a) Tìm gia tốc của vật và lực căng của dây. (b) Tìm mômen quán tính của bánh xe. (c) Kiểm tra kết quả bằng năng lượng: so sánh độ giảm thế năng của vật với độ tăng động năng của vật và bánh xe.
:::

::: figure fig:exr-measure-wheel-inertia {fig=m1-08-exr-measure-wheel-inertia width=0.55}
Một bánh xe trên một trục cố định, được làm quay bởi một vật treo trên sợi dây quấn quanh moay ơ của nó (@exr:measure-wheel-inertia).
:::

## Công và công suất trong chuyển động quay

::: exercise exr:motor-power {level=1 kind=computation}
Một động cơ điện cho $\qty{1.2}{kW}$ ở 2900 vòng/phút. (a) Tìm mômen lực của nó. (b) Một dây curoa nối một puli bán kính $\qty{5.0}{cm}$ trên động cơ với một puli bán kính $\qty{15}{cm}$ trên một chiếc quạt. Bỏ qua hao phí. Quạt quay với tốc độ bao nhiêu, và dây curoa cho nó mômen lực bao nhiêu? (c) Động cơ sinh bao nhiêu công trong một phút?
:::

::: exercise exr:bicycle-rim-mass {level=2 kind=context}
Một người đi xe đạp muốn làm xe của mình nhẹ đi $\qty{0.40}{kg}$. Cô có thể bớt khối lượng ở khung xe, hoặc ở hai vành bánh xe. Coi mỗi vành là một vành mỏng, và coi các bánh xe lăn không trượt. (a) Chứng tỏ rằng một khối lượng $m$ trên một vành lăn với tốc độ $v$ có động năng $mv^2$, gấp đôi động năng của cùng khối lượng đó trên khung xe. (b) Cô tăng tốc từ trạng thái nghỉ lên $\qty{10}{m/s}$ trong một lần nước rút. Trong mỗi trường hợp, cô phải cung cấp ít năng lượng hơn bao nhiêu? (c) Cô leo lên cao $\qty{500}{m}$ với tốc độ không đổi. Trong mỗi trường hợp, cô phải sinh ít công chống lại trọng lực hơn bao nhiêu? (d) Cách tiết kiệm nào đáng giá hơn, và khi nào?
:::

## Chuyển động lăn

::: exercise exr:ball-rolls-down {level=1 kind=computation}
Một quả cầu đặc bắt đầu từ trạng thái nghỉ và lăn không trượt $\qty{0.50}{m}$ xuống một dốc $\qty{30}{°}$. (a) Tìm tốc độ của nó ở cuối dốc. (b) Bao nhiêu phần động năng của nó nằm trong chuyển động quay? (c) Tìm tốc độ của một khối trượt không ma sát trên cùng quãng đường, và giải thích vì sao quả cầu chậm hơn.
:::

::: exercise exr:rolling-limit-slope {level=2 kind=computation}
Hệ số ma sát nghỉ giữa bốn vật đua ở đầu chương và một tấm ván là $\mu_s = \qty{0.30}{}$. Dùng @eq:rolling-limit. (a) Với mỗi vật đua, tìm độ dốc lớn nhất mà trên đó nó lăn không trượt. Lấy $I_\mathrm{cm}/MR^2 = 0{,}10$ cho lon đầy, 0,4 cho quả cầu, 0,87 cho lon rỗng và 1 cho vành. (b) Khi bạn nghiêng dần tấm ván, vật nào trượt trước? Giải thích bằng lời. (c) Một khối không trượt trên tấm ván khi $\tan\theta$ còn nhỏ hơn $\mu_s$. Hãy so sánh.
:::

::: exercise exr:spool-pull {level=2 kind=computation}
Một cuộn chỉ có khối lượng $M = \qty{2.0}{kg}$ và bán kính $R = \qty{0.10}{m}$ nằm trên một sàn nằm ngang. Coi nó là một hình trụ đồng chất, $I_\mathrm{cm} = \tfrac12MR^2$. Một sợi dây được quấn quanh trục của nó, có bán kính $r = \qty{0.050}{m}$, và bạn kéo dây sang phải với lực nằm ngang $F = \qty{3.0}{N}$. Cuộn chỉ lăn không trượt. (a) Dây rời trục từ phía dưới, như trong @fig:exr-spool-pull. Tìm gia tốc của cuộn chỉ và lực ma sát của sàn lên nó, cùng với hướng của lực đó. Cuộn chỉ lăn theo hướng nào? (b) Làm lại khi dây rời trục từ phía trên. (c) Hệ số ma sát nghỉ nhỏ nhất trong câu (a) là bao nhiêu?
:::

::: figure fig:exr-spool-pull {fig=m1-08-exr-spool-pull width=0.6}
Một cuộn chỉ trên sàn nằm ngang, được kéo bằng một sợi dây rời trục của nó từ phía dưới (@exr:spool-pull).
:::

::: exercise exr:ball-loop {level=3 kind=derivation}
Một quả cầu đặc nhỏ bán kính $r$ lăn không trượt xuống một đường ray rồi đi vòng qua một vòng tròn bán kính $R \gg r$, như @fig:exr-ball-loop cho thấy. Nó phải xuất phát từ độ cao $h$ nhỏ nhất bằng bao nhiêu so với điểm thấp nhất của vòng, để nó vẫn bám đường ray ở đỉnh vòng? So sánh với độ cao $\tfrac52R$ của một khối trượt không ma sát (@ex:loop-least-height), và giải thích sự khác nhau.
:::

::: figure fig:exr-ball-loop {fig=m1-08-exr-ball-loop width=0.6}
Một quả cầu lăn từ độ cao $h$ xuống một đường ray và đi vòng qua một vòng tròn bán kính $R$ (@exr:ball-loop).
:::

## Chuyển động tịnh tiến và chuyển động quay cùng lúc

::: exercise exr:stick-on-ice {level=2 kind=derivation}
Một thanh đồng chất có khối lượng $M$ và chiều dài $L$ nằm trên mặt băng nhẵn. Bạn đánh vào một đầu thanh một cú ngắn, vuông góc với thanh, với xung lượng $J$. Bỏ qua ma sát của mặt băng. (a) Tìm tốc độ của khối tâm ngay sau cú đánh. (b) Dùng mômen lực đối với khối tâm trong lúc đánh để tìm vận tốc góc ngay sau cú đánh. (c) Điểm nào của thanh đứng yên ngay sau cú đánh?
:::

::: exercise exr:yo-yo-pull-up {level=2 kind=computation}
Bạn cầm dây của chiếc yo-yo ở @ex:yo-yo và đưa tay lên, sao cho yo-yo quay nhưng tâm của nó vẫn ở cùng một độ cao. (a) Lực căng của dây bằng bao nhiêu? (b) Tìm gia tốc góc của yo-yo. (c) Tìm gia tốc của bàn tay bạn. Dùng $M = \qty{0.050}{kg}$, $R = \qty{3.0}{cm}$, $r = \qty{0.50}{cm}$ và coi yo-yo là một đĩa đồng chất.
:::

## Thí nghiệm và số liệu

::: exercise exr:race-lab-full-can {level=2 kind=data}
Dùng bản ghi mẫu của @lab:rolling-race, với $L = \qty{1.000}{m}$ và $h = \qty{0.174}{m}$. (a) Từ thời gian trung bình của lon đầy, $\qty{1.164(7)}{s}$, tìm tỉ số $I_\mathrm{cm}/MR^2$ của nó cùng với độ bất định. (b) Làm như vậy cho quả cầu đặc, $\qty{1.296(5)}{s}$, và so sánh với 0,4. (c) Giả sử lực cản lăn làm mọi thời gian dài thêm cùng một tỉ lệ như với quả cầu. Hãy hiệu chỉnh thời gian của lon đầy, và tìm lại tỉ số của nó. Kết quả cho biết gì về súp?
:::

::: exercise exr:crab-age {level=2 kind=data}
Dùng bộ số liệu của @lab:crab-pulsar. (a) Một sao xung có tần số giảm theo $\dot f = -kf^3$, với $k$ không đổi, và lúc sinh ra quay nhanh hơn nhiều, có tuổi $\tau_c = f/(2|\dot f|)$. Hãy chứng tỏ điều này. (b) Tính $\tau_c$ cho mục đầu tiên, ngày 15 tháng 2 năm 1982, và cho mục cuối cùng, ngày 15 tháng 10 năm 2026. So sánh với tuổi thật: siêu tân tinh được nhìn thấy năm 1054. (c) Tổng quát, $\dot f = -kf^n$, trong đó $n$ là chỉ số hãm. Chứng tỏ rằng $\mathrm{d}\tau_c/\mathrm{d}t = (n - 1)/2$, và dùng hai giá trị $\tau_c$ của bạn để tìm $n$.
:::
