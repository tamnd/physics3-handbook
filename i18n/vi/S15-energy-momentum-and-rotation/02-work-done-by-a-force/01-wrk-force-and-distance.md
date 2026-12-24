---
title: Lực nhân quãng đường
source: content/S15-energy-momentum-and-rotation/02-work-done-by-a-force/01-wrk-force-and-distance.md
source_hash: "01748588"
translator: agent
reviewed_by: ""
---

Vì sao vật lí lại lấy chữ dùng hằng ngày rồi thu hẹp nghĩa? Lí do là nghĩa hẹp thì đo được. Công sức bỏ ra tùy từng người, nhưng lực và quãng đường thì đọc được trên lực kế và thước dây. Mục này định nghĩa công của lực hướng dọc theo chuyển động, và nêu đơn vị của công là jun.

## Công dọc theo chuyển động

Đẩy cái hộp trên sàn với lực $F$ không đổi, theo hướng hộp chuyển động, @fig:wrk-along. Hộp đi được quãng đường $d$ trong khi bạn đẩy. **Công** mà lực đẩy của bạn thực hiện lên hộp bằng lực nhân quãng đường:
$$ W = F d . $$ {#eq:wrk-along}

Quy tắc này đúng với lực không đổi suốt quãng đường và hướng dọc theo độ dịch chuyển. Ở đây $d$ là độ lớn độ dịch chuyển của điểm đặt lực. Đẩy mạnh gấp đôi trên cùng quãng đường thì công tăng gấp đôi. Đẩy với cùng lực trên quãng đường dài gấp đôi thì công cũng tăng gấp đôi.

::: figure fig:wrk-along {fig=s15-02-along width=0.9}
Bàn tay đẩy cái hộp trên sàn nằm ngang với lực $F$ không đổi. Hộp đi quãng đường $d$ từ vị trí đầu, vẽ nét đứt, tới vị trí cuối. Lực và độ dịch chuyển cùng hướng.
:::

Đơn vị của công là niutơn mét, và đơn vị này có tên riêng. Một **jun**, \qty{1}{J}, là công của lực \qty{1}{N} tác dụng dọc theo độ dịch chuyển \qty{1}{m}:
$$ \qty{1}{J} = \qty{1}{N} \times \qty{1}{m} = \qty{1}{N\,m} . $$ {#eq:wrk-joule}

Đơn vị này mang tên James Prescott Joule, người nấu bia gần Manchester, đã đo nhiệt vào những năm 1840. Jun là lượng nhỏ: quả táo khoảng \qty{100}{g} có trọng lượng khoảng \qty{1}{N}. Vậy khi nâng chậm quả táo lên \qty{1}{m}, bạn thực hiện công khoảng \qty{1}{J} lên quả táo.

::: example ex:wrk-lift (Nâng túi)
Bạn nâng túi \qty{12}{kg} với tốc độ không đổi từ sàn lên mặt bàn cao \qty{0.80}{m}, @fig:wrk-ex-lift. Tìm công của hai bàn tay lên túi.

Dữ kiện: $m = \qty{12}{kg}$; $d = \qty{0.80}{m}$, thẳng đứng lên trên; $g = \const{g}$.

Ước lượng: trọng lượng khoảng \qty{120}{N}, nên công khoảng $\qty{120}{N} \times \qty{0.8}{m} \approx \qty{100}{J}$.

*Lực.* Túi chuyển động với tốc độ không đổi, nên hợp lực tác dụng lên túi bằng không (@sec:inr-equilibrium). Hai bàn tay đẩy lên với lực bằng trọng lượng:
$$ F = m g = \qty{117.72}{N} . $$

*Công.* Lực đẩy và độ dịch chuyển đều hướng lên, nên áp dụng được @eq:wrk-along:
$$ W = F d = \qty{117.72}{N} \times \qty{0.80}{m} = \qty{94.176}{J} \approx \qty{94.2}{J} . $$

Đơn vị: niutơn nhân mét là jun.

Kiểm tra: kết quả gần với ước lượng \qty{100}{J}. Túi nặng gấp đôi, hay bàn cao gấp đôi, sẽ làm công tăng gấp đôi.
:::

::: figure fig:wrk-ex-lift {fig=s15-02-ex-lift width=0.6}
Túi của @ex:wrk-lift được nâng với tốc độ không đổi từ sàn lên mặt bàn. Mũi tên đặc là lực đẩy của hai bàn tay, bằng trọng lượng, và mũi tên rỗng là độ dịch chuyển \qty{0.80}{m}.
:::

## Không có độ dịch chuyển thì không có công

Hãy đẩy mạnh vào tường phòng trong một phút, @fig:wrk-wall. Lực đẩy của bạn thực hiện bao nhiêu công lên bức tường? Bức tường không chuyển động, nên chỗ hai bàn tay đẩy cũng không chuyển động. Độ dịch chuyển bằng không, và theo @eq:wrk-along, công của lực đẩy lên bức tường bằng không. Điều này đúng dù bạn đẩy mạnh bao nhiêu và lâu bao nhiêu.

::: figure fig:wrk-wall {fig=s15-02-wall width=0.6}
Người đẩy vào bức tường không chuyển động. Mũi tên đặc là lực đẩy của hai bàn tay. Hình không vẽ mũi tên độ dịch chuyển, vì bức tường vẫn ở nguyên chỗ.
:::

Túi mà bạn giữ yên cũng vậy. Hai bàn tay đẩy túi lên với lực bằng trọng lượng của túi, nhưng túi không chuyển động. Vậy lực đẩy của bạn không thực hiện công lên túi. Cái kệ làm việc này tốt không kém bạn. Kệ đỡ túi với cùng lực đó, và không ai nói rằng cái kệ tốn công sức.

## Lực vuông góc với chuyển động

Bây giờ hãy trở lại người khuân vác ở @fig:wrk-predict trên sân ga nằm ngang. Lực đẩy của bàn tay anh có thực hiện công lên túi không? Túi đi \qty{40}{m}, nên độ dịch chuyển của túi khác không. Nhưng bàn tay đẩy thẳng lên, còn túi đi theo phương ngang. Túi hoàn toàn không đi lên, nên lực đẩy không có quãng đường nào dọc theo nó. Lực vuông góc với độ dịch chuyển không thực hiện công. Vậy trên sân ga nằm ngang, lực đẩy của người khuân vác không thực hiện công lên túi. Câu trả lời cho phần dự đoán là "không".

@fig:wrk-three-cases đặt ba trường hợp cạnh nhau. Túi được giữ yên có lực mà không có độ dịch chuyển. Túi được xách đi trên sàn nằm ngang có lực và có độ dịch chuyển, nhưng hai đại lượng này vuông góc với nhau. Chỉ túi được nâng lên mới có độ dịch chuyển dọc theo lực đẩy. Chỉ lực đẩy thứ ba thực hiện công lên túi.

::: figure fig:wrk-three-cases {fig=s15-02-three-cases width=1}
Ba cách xử lí túi. (a) Giữ yên: có lực đẩy, không có độ dịch chuyển. (b) Xách đi trên sàn nằm ngang với tốc độ không đổi: lực đẩy hướng lên, còn độ dịch chuyển dọc theo sàn. (c) Nâng lên với tốc độ không đổi: lực đẩy và độ dịch chuyển đều hướng lên. Hãy nhìn góc giữa hai mũi tên trong mỗi phần.
:::

## Công trong lời nói hằng ngày và trong vật lí

Sau đoạn sân ga nằm ngang, người khuân vác vẫn thấy mệt. Vậy sức lực của anh đã đi đâu? Bên trong cơ bắp đang giữ vật nặng, các sợi cơ nhỏ liên tục co kéo rồi thả ra, nhiều lần mỗi giây. Mỗi lần co kéo dùng một phần năng lượng mà cơ thể lấy từ thức ăn. Năng lượng đó cuối cùng làm cơ thể ấm lên. Cảm giác mệt là có thật, nhưng túi không nhận được gì từ nó. Trong vật lí, "công" luôn là công của một lực lên một vật, và cần có độ dịch chuyển dọc theo lực.

Vì vậy cần dùng chữ này cẩn thận: hãy nói lực của ai thực hiện công, và lên vật nào. "Hai bàn tay thực hiện công \qty{94.2}{J} lên túi" là câu nói của vật lí. "Nâng vật nặng rất tốn công sức" là câu nói hằng ngày, và câu này cũng có thể đúng.

::: check chk:wrk-force-and-distance
1. Xe đẩy được đẩy đi \qty{15}{m} trên sàn nằm ngang bằng lực \qty{40}{N} không đổi, hướng dọc theo sàn. Tìm công của lực đẩy.
2. Viết jun theo niutơn và mét.
3. Vận động viên cử tạ giữ yên thanh tạ \qty{100}{kg} trên đầu trong \qty{3}{s}. Cô ấy thực hiện bao nhiêu công lên thanh tạ trong \qty{3}{s} đó?
4. Người phục vụ bưng khay đi qua phòng, giữ khay ở độ cao không đổi. Lực đẩy lên của bàn tay anh có thực hiện công lên khay không? Nêu lí do.
5. Cần cẩu nâng kiện hàng \qty{500}{kg} lên cao \qty{8.0}{m} với tốc độ không đổi. Tìm công của dây cáp lên kiện hàng.
:::
