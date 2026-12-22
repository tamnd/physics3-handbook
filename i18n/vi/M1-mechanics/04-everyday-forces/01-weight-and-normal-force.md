---
title: Trọng lượng và phản lực pháp tuyến
source: content/M1-mechanics/04-everyday-forces/01-weight-and-normal-force.md
source_hash: "ac5306b1"
translator: agent:m1ch04
reviewed_by: ""
---

Đứng trên một chiếc cân sức khỏe trong thang máy và đi lên. Lúc thang máy bắt đầu chạy, cân chỉ nhiều hơn khối lượng của bạn vài kilôgam, còn lúc nó dừng lại thì chỉ ít hơn vài kilôgam. Suốt chuyến đi, Trái Đất vẫn hút bạn với một lực như nhau. Cái thay đổi là lực mà mặt cân đẩy lên bàn chân bạn. Trọng lượng của bạn và lực đẩy này, gọi là phản lực pháp tuyến, có mặt trong gần như mọi giản đồ lực của tập sách. Chúng thường có cùng độ lớn, nên rất dễ bị nhầm với nhau. Mục này cho thấy chúng là hai lực khác nhau, có nguyên nhân khác nhau: phản lực pháp tuyến thay đổi theo chuyển động, còn trọng lượng thì không.

## Trọng lượng

Thả một hòn đá, một quyển sách hay một quả bóng trong không khí lặng, và mỗi vật đều rơi về phía mặt đất với cùng một gia tốc $\mathbf{g}$, có độ lớn khoảng $\const{g}$. Chương 1 đã đo gia tốc này. Theo định luật 2 Newton (Chương 3), một vật khối lượng $m$ rơi với gia tốc $\mathbf{g}$ chịu một hợp lực $m\mathbf{g}$. Khi rơi tự do, lực duy nhất là lực hút của Trái Đất, nên lực hút này bằng $m\mathbf{g}$.

::: definition def:weight (Trọng lượng)
**Trọng lượng** của một vật là lực hấp dẫn của Trái Đất tác dụng lên vật:
$$ \mathbf{F}_g = m\mathbf{g}. $$
Nó hướng xuống, về phía tâm Trái Đất, và có độ lớn $F_g = mg$. Đơn vị của nó là niutơn.
:::

Trọng lượng là một lực, còn khối lượng thì không. Một túi đường khối lượng 1,0 kg có trọng lượng $\qty{1.0}{kg} \times \const{g} = \qty{9.81}{N}$. Trên Mặt Trăng, khối lượng của nó vẫn là 1,0 kg, nhưng trọng lượng chỉ còn khoảng một phần sáu, vì Mặt Trăng hút yếu hơn Trái Đất. Trong lời nói hằng ngày, "trọng lượng" thường có nghĩa là khối lượng, như trên một nhãn hàng ghi "trọng lượng 1 kg". Trong sách này, trọng lượng luôn là một lực, đo bằng niutơn.

Trọng lượng tác dụng lên mọi phần của vật. Trong giản đồ lực, ta vẽ nó bằng một mũi tên duy nhất đặt ở tâm của vật. Chương 5 cho thấy cách vẽ này đúng khi xét chuyển động của khối tâm. Chương 8 cho thấy nó cũng đúng khi xét mômen lực, nếu $\mathbf{g}$ như nhau tại mọi điểm của vật.

Giá trị của $g$ thay đổi một chút từ nơi này sang nơi khác trên Trái Đất, không quá 1 phần trăm. Chương 11 giải thích sự thay đổi theo độ cao, và Chương 13 giải thích phần do Trái Đất tự quay. Trong chương này ta dùng $g = \qty{9.81}{m/s^2}$.

## Phản lực pháp tuyến

Một quyển sách nằm yên trên mặt bàn. Trọng lượng kéo nó xuống, vậy mà nó không có gia tốc. Theo định luật 2 Newton, phải có một lực khác tác dụng lên quyển sách và cân bằng với trọng lượng. Mặt bàn tạo ra lực này. @fig:weight-and-normal cho thấy quyển sách, giản đồ lực của nó, và lực của quyển sách tác dụng lên mặt bàn.

::: figure fig:weight-and-normal {fig=m1-04-weight-and-normal width=1.0}
(a) Một quyển sách nằm yên trên mặt bàn. (b) Giản đồ lực của quyển sách: trọng lượng $\mathbf{F}_g$ và phản lực pháp tuyến $\mathbf{F}_N$ của mặt bàn. Hai lực có cùng độ lớn vì quyển sách không có gia tốc. (c) Quyển sách ép xuống mặt bàn với lực $-\mathbf{F}_N$. Chính lực này, chứ không phải trọng lượng, là lực cùng cặp với $\mathbf{F}_N$ theo định luật 3 Newton.
:::

::: definition def:normal-force (Phản lực pháp tuyến)
**Phản lực pháp tuyến** $\mathbf{F}_N$ là lực mà một bề mặt tác dụng lên vật tiếp xúc với nó, theo phương vuông góc với bề mặt. "Pháp tuyến" có nghĩa là vuông góc. Một bề mặt có thể đẩy vật nhưng không thể kéo vật, nên $F_N \ge 0$.
:::

Làm sao mặt bàn biết phải đẩy mạnh đến mức nào? Mặt bàn không tuyệt đối cứng. Dưới quyển sách, mặt bàn bị uốn một chút, quá nhỏ để mắt thấy, và các nguyên tử ở bề mặt dịch lại gần các nguyên tử bên dưới. Mặt bàn bị uốn đẩy ngược lại, giống như một lò xo bị nén. Mặt bàn uốn cho đến khi lực đẩy của nó bằng đúng lực mà quyển sách cần để nằm yên. Một bề mặt cứng đạt lực đẩy này với một độ uốn nhỏ, một tấm đệm mềm thì với độ lún lớn, nhưng lực đẩy là như nhau.

Vậy phản lực pháp tuyến không có công thức riêng. Nó là một [lực liên kết]{.idx}: nó nhận giá trị vừa đủ để vật không lún vào bề mặt. Bạn tìm nó từ định luật 2 Newton, sau khi đã biết chuyển động. @fig:normal-adjusts cho ba trường hợp với một quyển sách 1,0 kg. Lần nào quyển sách cũng nằm yên, nên hợp lực bằng không, và phản lực pháp tuyến thay đổi theo từng trường hợp.

::: figure fig:normal-adjusts {fig=m1-04-normal-adjusts width=1.0}
Phản lực pháp tuyến lên một quyển sách 1,0 kg nằm yên trên mặt bàn, vẽ theo tỉ lệ. (a) Không có lực nào khác: $F_N = F_g = \qty{9.81}{N}$. (b) Một bàn tay ấn xuống với lực 5,0 N: $F_N = \qty{14.81}{N}$. (c) Một sợi dây kéo lên với lực 5,0 N: $F_N = \qty{4.81}{N}$. Trọng lượng không đổi trong cả ba trường hợp.
:::

Nếu sợi dây trên @fig:normal-adjusts kéo lên với lực lớn hơn 9,81 N, phương trình cho $F_N$ âm. Bề mặt không thể kéo, nên quyển sách rời khỏi mặt bàn. Cũng phép thử này cho bạn biết khi nào một ô tô rời mặt đường ở đỉnh một con dốc, và khi nào một toa tàu lượn rời đường ray ở đỉnh một vòng nhào lộn (Mục 4.7).

::: pitfall
Trọng lượng và phản lực pháp tuyến lên một quyển sách nằm yên có cùng độ lớn và ngược chiều, nhưng chúng không phải là một cặp lực theo định luật 3 Newton. Chúng tác dụng lên cùng một vật là quyển sách, và có nguyên nhân khác nhau. Lực cùng cặp với trọng lượng là lực hút của quyển sách lên Trái Đất. Lực cùng cặp với phản lực pháp tuyến là lực ép của quyển sách lên mặt bàn, hình (c) của @fig:weight-and-normal. Hai lực tác dụng lên quyển sách cân bằng nhau vì quyển sách không có gia tốc, chứ không phải vì định luật 3 Newton.
:::

## Trọng lượng biểu kiến

Bạn không cảm thấy được trọng lượng của mình. Bạn cảm thấy lực của các bề mặt đỡ bạn: sàn nhà dưới bàn chân, chiếc ghế dưới cơ thể. Một chiếc [cân sức khỏe]{.idx} cũng đo đúng điều đó. Lò xo bên trong cân bị nén bởi lực tác dụng lên mặt cân, và màn hình hiện lực này chia cho $g$, tính bằng kilôgam. Vậy cân đo phản lực pháp tuyến tác dụng lên bạn, chứ không đo trọng lượng của bạn.

::: definition def:apparent-weight (Trọng lượng biểu kiến)
**Trọng lượng biểu kiến** của một vật là độ lớn của lực mà vật đỡ tác dụng để giữ vật đó. Với một vật đứng trên cân, đó là phản lực pháp tuyến $F_N$ của cân.
:::

Trong một căn phòng đứng yên, hai đại lượng này bằng nhau. Trong một [thang máy]{.idx sub="trọng lượng biểu kiến trong"} có gia tốc thì không. Chọn trục $y$ hướng lên, và gọi gia tốc của thang máy là $a_y$. Các lực tác dụng lên bạn là trọng lượng $-mg$ và phản lực pháp tuyến $F_N$ của cân, nên định luật 2 Newton cho $F_N - mg = m a_y$, hay
$$ F_N = m\,(g + a_y). $$ {#eq:apparent-weight}
Khi thang máy đi lên nhanh dần, $a_y > 0$ và cân chỉ nhiều hơn khối lượng của bạn. Khi thang máy đi lên chậm dần, $a_y < 0$ và cân chỉ ít hơn. @fig:lift-scale cho bản ghi của một chuyến đi.

::: figure fig:lift-scale {fig=m1-04-lift-scale width=1.0}
Số chỉ của một chiếc cân sức khỏe trong một chuyến thang máy đi lên, với một người khối lượng 70 kg. Thang máy đi lên nhanh dần với gia tốc $\qty{1.2}{m/s^2}$, rồi chuyển động đều, rồi chậm dần với gia tốc $\qty{1.5}{m/s^2}$. Số chỉ là $F_N/g$ theo @eq:apparent-weight. Đây là một lần chạy mô phỏng có nhiễu 0,3 kg, không phải số đo.
:::

::: example ex:lift (Thang máy chuyển động chậm dần)
Một người khối lượng 70 kg đứng trên một chiếc cân sức khỏe trong thang máy. Thang máy đi lên và chậm dần với gia tốc $\qty{1.5}{m/s^2}$. Cân chỉ bao nhiêu? Cân chỉ bao nhiêu khi thang máy đi xuống và chậm dần với cùng gia tốc đó?

@fig:ex-lift-fbd cho giản đồ lực. Thang máy đi lên và chậm dần, nên gia tốc của nó hướng xuống: $a_y = \qty{-1.5}{m/s^2}$. Từ @eq:apparent-weight,
$$ F_N = \qty{70}{kg} \times (\const{g} - \qty{1.5}{m/s^2}) = \qty{581.7}{N}. $$
Cân chỉ $\qty{581.7}{N} / \const{g} = \qty{59.3}{kg}$. Người đó có vẻ nhẹ đi 10,7 kg.

Khi thang máy đi xuống và chậm dần, gia tốc hướng lên: $a_y = \qty{+1.5}{m/s^2}$. Khi đó $F_N = \qty{70}{kg} \times \qty{11.31}{m/s^2} = \qty{791.7}{N}$, và cân chỉ 80,7 kg. Chỉ hướng của gia tốc là quan trọng, không phải hướng của chuyển động.
:::

::: figure fig:ex-lift-fbd {fig=m1-04-ex-lift-fbd width=0.8}
@ex:lift. (a) Thang máy đi lên với vận tốc $\mathbf{v}$ và chậm dần, nên gia tốc $\mathbf{a}$ của nó hướng xuống. (b) Giản đồ lực của người, vẽ theo tỉ lệ: trọng lượng 686,7 N và phản lực pháp tuyến 581,7 N. Hợp lực 105 N hướng xuống, cùng chiều với $\mathbf{a}$.
:::

Nếu cáp thang máy bị đứt, thang máy và người cùng rơi với $a_y = -g$. Khi đó $F_N = 0$, và cân chỉ số không. Người đó vẫn có trọng lượng 686,7 N, nhưng không có gì đỡ người đó. Đây là trạng thái của một nhà du hành vũ trụ trên quỹ đạo. Ở độ cao 400 km, trọng lượng bằng khoảng 89 phần trăm giá trị của nó ở mặt đất. Nhưng trọng lượng biểu kiến bằng không, vì nhà du hành và trạm vũ trụ cùng rơi (Chương 12).

::: check chk:weight-and-normal-force
1. Một cái hộp 2,0 kg nằm yên trên sàn, và bạn ấn xuống nó với lực 15 N. Phản lực pháp tuyến của sàn lên hộp bằng bao nhiêu?
2. Một thang máy đi xuống và nhanh dần với gia tốc $\qty{2.0}{m/s^2}$. Cân sức khỏe chỉ bao nhiêu với một người 60 kg?
3. Một quyển sách nằm yên trên mặt bàn. Theo định luật 3 Newton, lực nào cùng cặp với trọng lượng của nó, và lực nào cùng cặp với phản lực pháp tuyến lên nó?
4. Một em bé 30 kg đứng trên cân trong thang máy. Cân chỉ 33 kg. Bạn có biết thang máy đi lên hay đi xuống không? Bạn biết được điều gì?
:::
