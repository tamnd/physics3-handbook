---
title: Sợi quang
source: content/E3-optics/02-reflection-refraction/06-rfr-fibres.md
source_hash: "b4577b85"
translator: agent
reviewed_by: ""
---

Phần lớn dữ liệu của internet vượt đại dương dưới dạng các xung ánh sáng trong những sợi thủy tinh mảnh hơn sợi tóc. Mỗi sợi là một **sợi quang**. Nó là tia nước của @sec:rfr-tir làm bằng thủy tinh, được bảo vệ để ánh sáng ở lại trong đó qua nhiều kilômét. Mục này tìm xem sợi quang giữ được những tia nào và làm xung giãn ra bao nhiêu. Nó cũng tìm xem ánh sáng đi được bao xa trước khi thủy tinh hấp thụ nó.

## Lõi và lớp vỏ

Thanh thủy tinh trần chỉ giữ được ánh sáng khi bề mặt còn sạch. Một giọt nước hay vết xước để ánh sáng thoát ra, như ở cuối @sec:rfr-tir. Vì vậy sợi quang có hai lớp thủy tinh (@fig:rfr-fibre). Ánh sáng truyền trong lõi, có chiết suất $n_1$. Bao quanh lõi là lớp vỏ, có chiết suất $n_2$ nhỏ hơn một chút. Ánh sáng phản xạ ở mặt phân cách giữa hai loại thủy tinh, bên trong sợi, nơi bụi bẩn không lọt tới. Chẳng hạn, sợi quang có thể có lõi đường kính \qty{50}{\micro m} trong lớp vỏ đường kính \qty{125}{\micro m}, với $n_1 = 1{,}480$ và $n_2 = 1{,}460$. Lớp nhựa phủ quanh lớp vỏ bảo vệ thủy tinh.

Hai chiết suất chênh nhau rất ít, nên góc giới hạn ở mặt phân cách lớn: $\sin\theta_\mathrm{c} = 1{,}460/1{,}480 = 0{,}9865$, và $\theta_\mathrm{c} = 80{,}6^\circ$. Chỉ những tia lệch khỏi trục không quá $90^\circ - 80{,}6^\circ = 9{,}4^\circ$ mới gặp mặt phân cách dưới góc lớn hơn góc giới hạn. Các tia dốc hơn rời lõi và mất đi trong lớp vỏ và lớp phủ.

::: figure fig:rfr-fibre {fig=e3-02-fibre width=1 interactive=rfr-fibre}
Sợi quang chiết suất bậc, cắt dọc theo trục, với lõi chiết suất $n_1$ và lớp vỏ chiết suất $n_2 < n_1$. Tia vào đầu sợi trong phạm vi góc nhận $\theta_\mathrm{a}$ gặp mặt phân cách dưới góc lớn hơn góc giới hạn. Nó ở lại trong lõi. Tia dốc hơn (nét đứt) chỉ bị phản xạ một phần ở mỗi lần gặp, và ánh sáng của nó thất thoát vào lớp vỏ. Các góc trong lõi được vẽ lớn hơn thực tế. Trong hình động, hãy nghiêng tia ở đầu sợi và xem nó rời lõi khi vượt quá $\theta_\mathrm{a}$.
:::

## Góc nhận

Những tia nào tới đầu sợi quang thì ở lại trong lõi? Ánh sáng đi vào qua đầu sợi phẳng, từ không khí. Tia gặp đầu sợi dưới góc $\theta$ so với trục đi tiếp trong lõi dưới góc $\theta'$, với $\sin\theta = n_1\sin\theta'$. Sau đó nó gặp mặt phân cách dưới góc $90^\circ - \theta'$ so với pháp tuyến. Tia ở lại trong lõi nếu góc này lớn hơn $\theta_\mathrm{c}$, tức là nếu $\cos\theta' \ge n_2/n_1$. Góc $\theta$ lớn nhất thỏa mãn điều này là góc nhận $\theta_\mathrm{a}$. Viết $\sin\theta'$ thành $\sqrt{1 - \cos^2\theta'}$, ta có
$$ \sin\theta_\mathrm{a} = n_1\sqrt{1 - \frac{n_2^2}{n_1^2}} = \sqrt{n_1^2 - n_2^2} . $$ {#eq:rfr-na}
Sin của góc nhận là **khẩu độ số** của sợi quang, kí hiệu $\mathrm{NA}$. Sợi quang nhận ánh sáng từ hình nón có nửa góc ở đỉnh $\theta_\mathrm{a}$ quanh trục. Thấu kính đưa ánh sáng vào sợi không được gửi tia dưới góc lớn hơn. Các tia đó mất đi trong vài xentimét đầu tiên.

Khẩu độ số phụ thuộc hiệu bình phương các chiết suất, không phụ thuộc tỉ số của chúng. Vì vậy nó nhỏ khi hai loại thủy tinh giống nhau. Với sợi quang ở trên, $n_1^2 - n_2^2 = 0{,}0588$ và $\mathrm{NA} = 0{,}242$. Khi đó $\theta_\mathrm{a} = 14{,}0^\circ$, và trong lõi tia dốc nhất lệch $9{,}4^\circ$ so với trục, đúng như góc giới hạn đã cho.

## Độ giãn của xung

Sợi quang gửi dữ liệu nhanh tới mức nào? Nó mang dữ liệu dưới dạng các xung ánh sáng ngắn, mỗi bit một xung. Mỗi xung gửi các tia vào sợi dưới mọi góc trong hình nón nhận. Tia dọc trục có đường đi ngắn nhất. Tia dốc nhất trong lõi đi quãng $L/\cos\theta'$ cho mỗi đoạn sợi dài $L$, với $\cos\theta' = n_2/n_1$. Cả hai tia đều đi với tốc độ $c/n_1$, nên tia dốc tới muộn hơn
$$ \Delta t = \frac{n_1 L}{c}\left(\frac{n_1}{n_2} - 1\right) = \frac{L\,n_1(n_1 - n_2)}{n_2\,c} . $$ {#eq:rfr-pulse-spread}
Các tia ở những góc trung gian tới vào khoảng giữa hai thời điểm đó. Vì vậy xung ngắn ra khỏi sợi bị giãn ra trong khoảng thời gian $\Delta t$ (@fig:rfr-pulse). Hai xung rời đi cách nhau ít hơn $\Delta t$ sẽ chồng lên nhau ở đầu kia, và máy thu không phân biệt được chúng. Vậy @eq:rfr-pulse-spread giới hạn tốc độ dữ liệu. Giới hạn này càng chặt khi sợi càng dài và hiệu chiết suất càng lớn.

::: figure fig:rfr-pulse {fig=e3-02-pulse width=1}
(a) Hai tia của cùng một xung trong sợi quang chiết suất bậc: tia dọc trục và tia dốc nhất mà lõi giữ được. Tia dốc có đường đi dài hơn. (b) Xung ngắn đi vào sợi khi ra bị giãn trong khoảng thời gian $\Delta t$ của @eq:rfr-pulse-spread. Hai xung gần nhau hơn $\Delta t$ chồng lên nhau. (c) Trong sợi quang chiết suất biến đổi, các tia cong trở lại trục theo đường lượn sóng. Các đường xa trục dài hơn nhưng nhanh hơn, và xung giãn ít hơn nhiều.
:::

::: example ex:rfr-fibre-1km (Một kilômét sợi quang)
Sợi quang chiết suất bậc dài \qty{1.00}{km} có $n_1 = 1{,}480$ và $n_2 = 1{,}460$. Tìm khẩu độ số và góc nhận của nó, thời gian ánh sáng đi hết sợi, và độ giãn của xung ngắn. Mỗi giây nó mang được khoảng bao nhiêu xung?

*Ước lượng.* Hai chiết suất chênh nhau 0,02, nên các đường dốc dài hơn trên 1 phần trăm một chút. Ánh sáng cần khoảng \qty{5}{\micro s} để đi hết một kilômét thủy tinh, và 1 phần trăm của thời gian đó là \qty{50}{ns}.

*Lời giải.* Theo @eq:rfr-na, $\mathrm{NA} = \sqrt{1{,}480^2 - 1{,}460^2} = \sqrt{0{,}0588} = 0{,}242$, nên $\theta_\mathrm{a} = 14{,}0^\circ$. Dọc trục, ánh sáng cần $n_1 L/c = 1{,}480 \times 1000/(2{,}998 \times 10^8) = \qty{4.94}{\micro s}$. Theo @eq:rfr-pulse-spread,
$$ \Delta t = \frac{1000 \times 1.480 \times 0.020}{1.460 \times 2.998 \times 10^8}\ \mathrm{s} = \qty{67.6}{ns} . $$
Các xung phải rời đi cách nhau ít nhất khoảng \qty{67.6}{ns}. Như vậy mỗi giây có $1/(\qty{67.6}{ns}) \approx 1{,}5 \times 10^7$ xung, tức 15 triệu bit mỗi giây.

*Kiểm tra.* Tỉ số giữa $\Delta t$ và thời gian đi dọc trục là $n_1/n_2 - 1 = 0{,}0137$, trên 1 phần trăm một chút, đúng như ước lượng. Qua \qty{10}{km}, độ giãn lớn gấp mười, và tốc độ dữ liệu nhỏ đi mười lần.
:::

## Sợi quang chiết suất biến đổi

Độ giãn sinh ra do các đường đi có độ dài khác nhau, và sợi quang chiết suất biến đổi bù lại điều đó. Trong sợi này, chiết suất lớn nhất trên trục và giảm dần đều về phía lớp vỏ. Theo quy tắc của @sec:rfr-least-time, tia sáng cong về phía chiết suất lớn hơn. Vì vậy tia rời trục sẽ cong trở lại trục, và nó đi theo đường lượn sóng dọc sợi (@fig:rfr-pulse c). Tia đi xa trục có đường dài hơn, nhưng nó đi qua thủy tinh chiết suất nhỏ hơn, nơi ánh sáng nhanh hơn. Nếu chiết suất giảm theo bình phương khoảng cách tới trục, các đường dài hơn mất gần đúng bằng thời gian đi dọc trục. Với dạng phân bố chiết suất tốt nhất, độ giãn nhỏ hơn ở @eq:rfr-pulse-spread khoảng $8n_1/(n_1 - n_2)$ lần [@gloge1973]. Với các chiết suất của @ex:rfr-fibre-1km, hệ số này khoảng 600.

Các tuyến dài của internet còn tiến xa hơn. Sợi quang của chúng có lõi đường kính chỉ khoảng \qty{9}{\micro m}. Trong lõi mảnh như vậy, các tia của mục này không còn là mô hình tốt. Ánh sáng chỉ truyền theo một dạng sóng duy nhất. Khi đó các đường đi dài ngắn khác nhau biến mất. E4 xem sợi quang như ống dẫn sóng. Chương 13 tìm phần độ giãn nhỏ hơn còn lại, sinh ra vì chiết suất phụ thuộc vào màu (@sec:lim-group).

## Suy hao

Ánh sáng đi được bao xa trước khi tắt dần? Thủy tinh hấp thụ một chút ánh sáng. Những thay đổi nhỏ của khối lượng riêng trong thủy tinh cũng tán xạ một chút ra khỏi lõi. Suy hao được tính bằng đêxiben: công suất giảm từ $P_\mathrm{in}$ xuống $P_\mathrm{out}$ đã mất
$$ 10\log_{10}\frac{P_\mathrm{in}}{P_\mathrm{out}}\ \mathrm{dB} . $$ {#eq:rfr-db}
Vậy 10 dB để lại một phần mười công suất, 20 dB một phần trăm và 30 dB một phần nghìn. Suy hao của các đoạn trong một tuyến cộng lại theo đêxiben, còn các công suất thì nhân với nhau.

Năm 1966, sợi thủy tinh thời đó mất phần lớn ánh sáng chỉ sau vài mét, và không ai dùng chúng cho tuyến dài. Kao và Hockham lập luận rằng suy hao đến từ tạp chất như sắt, chứ không phải từ bản thân thủy tinh. Sợi làm bằng thủy tinh tinh khiết có thể suy hao dưới 20 dB mỗi kilômét, đủ cho một tuyến truyền [@kao1966]. Năm 1970, một nhóm ở Corning công bố sợi silica nung chảy gần đạt mục tiêu này [@kapron1970]. Sợi quang tốt nhất ngày nay suy hao 0,14 dB mỗi kilômét ở bước sóng \qty{1560}{nm} trong vùng hồng ngoại [@tamura2018]. Qua \qty{100}{km}, mức đó là 14 dB, nên 4 phần trăm ánh sáng tới nơi. Rồi bộ khuếch đại trả lại công suất cho tín hiệu, và ánh sáng đi tiếp.

::: check chk:rfr-fibres
1. Vì sao sợi quang cần lớp vỏ, và vì sao chiết suất của lớp vỏ phải nhỏ hơn của lõi?
2. Sợi quang có $n_1 = 1{,}50$ và $n_2 = 1{,}48$. Tìm khẩu độ số và góc nhận của nó.
3. Tìm độ giãn của xung trong \qty{2.0}{km} sợi quang của @ex:rfr-fibre-1km.
4. Một tuyến có suy hao 25 dB. Bao nhiêu phần công suất tới nơi?
5. Vì sao sợi quang chiết suất biến đổi làm xung giãn ít hơn sợi quang chiết suất bậc?
:::
