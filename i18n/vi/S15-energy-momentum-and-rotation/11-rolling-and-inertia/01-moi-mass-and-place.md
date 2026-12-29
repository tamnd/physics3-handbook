---
title: Khối lượng và vị trí của khối lượng
source: content/S15-energy-momentum-and-rotation/11-rolling-and-inertia/01-moi-mass-and-place.md
source_hash: "2f0f4fa8"
translator: agent
reviewed_by: ""
---

Cầm chổi ở đầu cán rồi vung chổi qua lại. Sau đó cầm chổi ở giữa và làm như vậy. Cả hai lần chổi có cùng khối lượng, nhưng vung chổi quanh đầu cán khó hơn nhiều. Khi đó phần đầu chổi nặng ở xa tay bạn. Vì sao vị trí của khối lượng lại quan trọng, và quan trọng tới mức nào?

## Một vật nhỏ

Xét một vật nhỏ khối lượng $m$ gắn trên một thanh nhẹ, @fig:moi-point. Thanh quay quanh một trục không ma sát, cách vật một khoảng $r$. Thanh nhẹ có khối lượng nhỏ tới mức ta bỏ qua nó. Đẩy vật bằng lực $F$ dọc theo quỹ đạo tròn của vật, vuông góc với thanh. Thanh cũng kéo vật, nhưng lực kéo này hướng dọc theo thanh, vuông góc với quỹ đạo. Vậy chỉ có $F$ làm thay đổi tốc độ của vật dọc theo quỹ đạo.

::: figure fig:moi-point {fig=s15-11-point width=0.45}
Một vật nhỏ khối lượng $m$ gắn trên thanh nhẹ quay quanh một trục, cách trục một khoảng $r$. Lực đẩy $F$ hướng dọc theo quỹ đạo của vật, vuông góc với thanh. Hãy nhìn hai chỗ mà $r$ xuất hiện: cánh tay đòn và quỹ đạo.
:::

Ba kết quả của các chương trước giờ khớp với nhau. Định luật 2 Newton, @eq:snd-second-law, cho gia tốc tiếp tuyến của vật:
$$ a_t = \frac{F}{m} . $$
Gia tốc góc của thanh suy ra từ $a_t = \alpha r$, @eq:rot-tangential, với góc tính bằng radian (math3:S19, Chương 6). Mômen của lực đẩy đối với trục là $\tau = F r$, @eq:trq-torque, vì lực đẩy vuông góc với thanh. Gộp ba kết quả lại:
$$ \alpha = \frac{a_t}{r} = \frac{F}{m r} = \frac{F r}{m r^2} = \frac{\tau}{m r^2} . $$

Mômen lực ở tử số gây ra chuyển động quay. Tích $m r^2$ ở mẫu số cản trở chuyển động quay, như khối lượng cản trở lực đẩy trong $a = F/m$. Một thừa số $r$ đến từ cánh tay đòn: cùng một mômen lực cho lực nhỏ hơn lên vật ở xa trục quay. Thừa số kia đến từ quỹ đạo: ở xa trục quay, cùng một $\alpha$ cần gia tốc tiếp tuyến $a_t = \alpha r$ lớn hơn. Cả hai hiệu ứng đều làm vật ở xa khó quay hơn.

Tích $m r^2$ là **mômen quán tính** của vật đối với trục quay [@urone2022, Section 10.3]:
$$ I = m r^2 . $$ {#eq:moi-point}
Đơn vị của mômen quán tính là kilôgam mét bình phương, $\mathrm{kg\,m^2}$. Mômen quán tính cho biết vật khó quay tới mức nào, như khối lượng cho biết vật khó đẩy tới mức nào. Với đại lượng này, kết quả ở trên trở thành $\alpha = \tau/I$. @sec:moi-second-law biến điều này thành một định luật chung cho cả vật, với mômen lực tổng.

## Nhiều vật

Bây giờ đặt nhiều vật nhỏ trên cùng thanh nhẹ đó, hoặc trên cùng một khung cứng. Tất cả cùng quay với nhau, với cùng một $\alpha$. Mỗi vật cần mômen lực riêng $m r^2 \alpha$, nên các mômen lực cộng lại. Khi đó các mômen quán tính cũng cộng lại [@ling2016, Section 10.4]:
$$ I = m_1 r_1^2 + m_2 r_2^2 + \dots $$ {#eq:moi-sum}

Mỗi số hạng dùng khoảng cách từ một vật tới trục quay. Vật nằm trên trục có $r = 0$, nên không góp thêm gì: vật quay tại chỗ và không chuyển động trên quỹ đạo nào. Vật ở xa gấp đôi góp thêm gấp bốn lần. Vì vậy cùng một vật có mômen quán tính khác nhau đối với các trục khác nhau. Mômen quán tính luôn gắn với cả vật lẫn trục quay.

::: example ex:moi-dumbbell (Quả tạ đôi đối với hai trục)
Hai vật nhỏ gắn ở hai đầu một thanh nhẹ. Tìm mômen quán tính đối với trục đi qua trung điểm của thanh, và đối với trục đi qua một đầu thanh. Cả hai trục đều vuông góc với thanh.

Dữ kiện: hai vật \qty{1.0}{kg}; thanh dài \qty{0.60}{m}.

Ước lượng: với trục ở giữa, mỗi vật cách trục \qty{0.3}{m}, và $0{,}3^2$ vào khoảng 0,1. Hai vật cho khoảng \qty{0.2}{kg m^2}.

*Trục ở giữa.* Mỗi vật ở $r = \qty{0.30}{m}$. Theo @eq:moi-sum,
$$ I = \qty{1.0}{kg} \times (\qty{0.30}{m})^2 + \qty{1.0}{kg} \times (\qty{0.30}{m})^2 = \qty{0.18}{kg m^2} . $$

*Trục ở một đầu.* Một vật nằm trên trục, tại $r = 0$. Vật kia ở $r = \qty{0.60}{m}$:
$$ I = \qty{1.0}{kg} \times 0^2 + \qty{1.0}{kg} \times (\qty{0.60}{m})^2 = \qty{0.36}{kg m^2} . $$

Đơn vị: khối lượng nhân với bình phương độ dài cho $\mathrm{kg\,m^2}$.

Kiểm tra: cả hai lần, các vật và thanh như nhau, nhưng $I$ đối với một đầu lớn gấp đôi. Vật trên trục không góp gì, còn vật kia ở xa gấp đôi, nên phần góp của nó lớn gấp bốn. Nếu cả hai vật nằm trên trục, $I$ sẽ giảm về không.
:::

Trong hình động của @fig:moi-dumbbell, bạn có thể trượt các vật dọc theo thanh. Một mômen lực không đổi làm quả tạ đôi quay. Hãy quan sát $I$ và thời gian quay một phần tư vòng thay đổi.

::: figure fig:moi-dumbbell {fig=s15-11-dumbbell width=0.85 interactive=moi-dumbbell}
Quả tạ đôi ở @ex:moi-dumbbell: hai vật \qty{1.0}{kg} trên thanh nhẹ dài \qty{0.60}{m}. (a) Với trục quay ở giữa, mỗi vật cách trục \qty{0.30}{m}, và $I = \qty{0.18}{kg m^2}$. (b) Với trục quay ở một đầu, một vật nằm trên trục, và $I = \qty{0.36}{kg m^2}$. Hãy nhìn khoảng cách từ mỗi vật tới trục quay.
:::

## Người đi trên dây

Người đi trên dây cao thường cầm một cây sào dài, @fig:moi-walker. Hãy coi sợi dây là trục quay. Khi người đó nghiêng nhẹ sang một bên, trọng lực gây ra mômen lực đối với sợi dây, và người bắt đầu đổ nghiêng. Sào dài, nên phần lớn khối lượng của sào ở xa sợi dây. Khi đó người và sào cùng có mômen quán tính lớn đối với sợi dây. Cùng một mômen lực nhỏ chỉ gây ra gia tốc góc nhỏ. Độ nghiêng tăng chậm, và người có thời gian sửa lại bằng một cử động nhỏ của tay.

::: figure fig:moi-walker {fig=s15-11-walker width=0.7}
Người đi trên dây nhìn từ phía trước, với sợi dây nhìn từ đầu, là trục quay. Người cầm cây sào dài nằm ngang trước người. Hãy so sánh khoảng cách từ hai đầu sào tới sợi dây với khoảng cách từ thân người tới sợi dây.
:::

Một ước lượng thô cho thấy độ lớn của hiệu ứng. Các số ở đây là giá trị làm tròn, không phải số liệu đo. Coi người là \qty{70}{kg} ở khoảng \qty{1.0}{m} phía trên sợi dây, cho $I \approx \qty{70}{kg m^2}$. Lấy cây sào \qty{10}{kg}, dài \qty{10}{m}, được cầm ở giữa. Khối lượng của sào trải từ giữa ra tới \qty{5}{m}, và các phần ở xa góp nhiều hơn. Vì vậy mỗi nửa sào, nặng \qty{5}{kg}, được tính như thể ở cách sợi dây khoảng \qty{3}{m}. Khi đó sào góp thêm khoảng $2 \times \qty{5}{kg} \times (\qty{3}{m})^2 = \qty{90}{kg m^2}$. Ước lượng này bỏ qua độ cao của sào so với sợi dây, vốn sẽ góp thêm một chút. Sào chỉ nặng bằng một phần bảy người, nhưng làm mômen quán tính tăng hơn gấp đôi. Giờ đây cùng một mômen lực chỉ gây ra gia tốc góc nhỏ hơn một nửa.

Mômen quán tính tăng theo khối lượng, và tăng nhanh hơn theo khoảng cách tới trục quay. Khối lượng gấp đôi làm mômen quán tính tăng gấp đôi, nhưng khoảng cách gấp đôi làm nó tăng gấp bốn. Tuy vậy, vật thật không phải là vài vật nhỏ. @sec:moi-shapes cho mômen quán tính của vòng, đĩa, quả cầu và thanh, trong đó khối lượng trải ra khắp vật.

::: check chk:moi-mass-and-place
1. Một vật nhỏ \qty{0.20}{kg} gắn trên thanh nhẹ, cách trục quay \qty{0.50}{m}. Tìm mômen quán tính của vật đối với trục.
2. Vật ở câu 1 dời ra xa tới \qty{1.0}{m} tính từ trục. Tìm xem mômen quán tính của vật thay đổi bao nhiêu lần.
3. Một khung nhẹ giữ ba vật nhỏ: \qty{2.0}{kg} cách trục \qty{0.10}{m}, \qty{1.0}{kg} cách trục \qty{0.20}{m}, và \qty{0.50}{kg} nằm trên trục. Tìm mômen quán tính của khung đối với trục.
4. Mômen lực \qty{0.090}{N m} tác dụng lên quả tạ đôi ở @ex:moi-dumbbell. Tìm gia tốc góc của quả tạ đôi đối với trục ở giữa và đối với trục ở một đầu.
5. Người đi trên dây có thể cầm một cây sào dài và nhẹ, hoặc một thanh ngắn và nặng có cùng khối lượng. Cho biết vật nào giúp giữ thăng bằng tốt hơn, và giải thích vì sao.
:::
