---
title: Công của mọi lực
source: content/S15-energy-momentum-and-rotation/02-work-done-by-a-force/03-wrk-net-work.md
source_hash: "98011940"
translator: agent
reviewed_by: ""
---

Vật thường chịu nhiều lực cùng lúc, và mỗi lực thực hiện công riêng. Các công này cộng với nhau như các số thông thường, vì công không có hướng. Mục này chứng tỏ tổng đó là công của hợp lực. Ở Chương 3, tổng này cho biết tốc độ của vật thay đổi thế nào, nên nó xứng đáng có mục riêng.

## Tổng các công

Xét vật chuyển động như một khối, không quay, để mọi lực đặt tại các điểm có cùng độ dịch chuyển $d$. Mỗi lực thực hiện công bằng thành phần của lực dọc theo độ dịch chuyển nhân với $d$. Cộng các công này lại, thì các thành phần dọc theo độ dịch chuyển được cộng trước:
$$ W_\text{net} = W_1 + W_2 + W_3 + \dots = F_{\text{net},\parallel}\, d . $$ {#eq:wrk-net}

Ở đây $F_{\text{net},\parallel}$ là thành phần của hợp lực dọc theo độ dịch chuyển. Vậy tổng các công của mọi lực, gọi là **tổng công**, bằng công của hợp lực. Quy tắc này đúng với các lực không đổi và độ dịch chuyển thẳng, như nhau với mọi lực. Các thành phần vuông góc với độ dịch chuyển không thực hiện công, nên chúng không có mặt trong tổng.

::: example ex:wrk-net-sledge (Tổng công lên xe trượt tuyết)
Tìm tổng công lên xe trượt tuyết ở @ex:wrk-sledge theo hai cách: từ bảng các công, và từ hợp lực ở @ex:fan-sledge.

*Từ các công.* Bảng cho
$$ W_\text{net} = \qty{5196.15}{J} - \qty{926.25}{J} + 0 + 0 = \qty{4269.90}{J} \approx \qty{4270}{J} . $$

*Từ hợp lực.* @ex:fan-sledge đã tìm được hợp lực hướng về phía trước, $F_\text{net} = \qty{85.398}{N}$, dọc theo độ dịch chuyển. Theo @eq:wrk-net,
$$ W_\text{net} = F_\text{net}\, d = \qty{85.398}{N} \times \qty{50}{m} = \qty{4269.90}{J} . $$

Kiểm tra: hai cách cho kết quả khớp tới chữ số cuối, đúng như @eq:wrk-net khẳng định.
:::

@fig:wrk-sledge-bars vẽ bốn công của xe trượt tuyết thành các cột. Cột của sợi dây nhô lên trên trục, còn cột của lực ma sát nằm dưới trục. Cột của trọng lượng và cột của phản lực pháp tuyến có chiều cao bằng không. Cột cuối, tổng công, là tổng của bốn cột kia.

::: figure fig:wrk-sledge-bars {fig=s15-02-sledge-bars width=0.9}
Công của bốn lực tác dụng lên xe trượt tuyết ở @ex:wrk-sledge trên quãng đường \qty{50}{m}, và tổng của chúng. Lực căng thực hiện $+\qty{5196}{J}$, lực ma sát $-\qty{926}{J}$, còn trọng lượng và phản lực pháp tuyến không thực hiện công. Tổng công là $+\qty{4270}{J}$.
:::

Vật chuyển động với vận tốc không đổi có hợp lực bằng không (@sec:inr-equilibrium). Tổng công lên vật bằng bao nhiêu? Theo @eq:wrk-net, tổng công cũng bằng không, vì hợp lực bằng không. Túi ở @ex:wrk-lift đi lên với tốc độ không đổi. Hai bàn tay thực hiện công $+\qty{94.2}{J}$ lên túi, còn trọng lực thực hiện $-\qty{94.2}{J}$, nên tổng công bằng không.

## Công của trọng lực

Trọng lượng của vật hướng thẳng xuống, nên chỉ độ thay đổi độ cao mới được tính. Khi vật lên cao thêm $h$, thành phần độ dịch chuyển của vật dọc theo trọng lượng là $-h$, nên trọng lượng thực hiện công
$$ W_g = -m g h . $$ {#eq:wrk-gravity}

Khi vật rơi xuống đoạn $h$, công của trọng lực là $+m g h$. Quy tắc này đúng gần bề mặt Trái Đất, nơi trọng lượng không đổi.

Bây giờ đẩy vật lên mặt phẳng nghiêng nhẵn, hợp với phương ngang góc $\alpha$, tới cùng độ cao $h$. Trên đường đi thoải hơn, trọng lực có thực hiện ít công hơn không? Đường đi dài hơn: theo @eq:fan-slope-ratios, mặt phẳng nghiêng có chiều dài $L = h/\sin\alpha$. Nhưng trọng lượng chỉ chống lại chuyển động bằng thành phần dọc theo mặt phẳng nghiêng, $m g\sin\alpha$, theo @eq:fan-slope-parts. Khi đó công của trọng lực là
$$ W_g = -m g\sin\alpha \times \frac{h}{\sin\alpha} = -m g h . $$

Thừa số $\sin\alpha$ triệt tiêu. Vậy công của trọng lực chỉ phụ thuộc vào độ thay đổi độ cao, không phụ thuộc vào độ dốc của đường đi.

::: example ex:wrk-ramps (Ba mặt phẳng nghiêng cùng độ cao)
Túi \qty{12}{kg} ở @ex:wrk-lift được đẩy với tốc độ không đổi lên mặt phẳng nghiêng nhẵn, tới mặt bàn cao \qty{0.80}{m}, @fig:wrk-ramps. Lực đẩy hướng dọc theo mặt phẳng nghiêng. So sánh các mặt phẳng nghiêng \qty{15}{°}, \qty{30}{°} và \qty{60}{°} với cách nâng thẳng lên. Với mỗi cách, tìm lực đẩy, chiều dài đường đi và công của lực đẩy.

Dữ kiện: $m = \qty{12}{kg}$; $h = \qty{0.80}{m}$; $g = \const{g}$.

Ước lượng: lần nào công của lực đẩy cũng phải bằng \qty{94.2}{J} như ở @ex:wrk-lift.

*Lực đẩy.* Mặt phẳng nghiêng nhẵn và tốc độ không đổi. Vậy lực đẩy cân bằng với thành phần của trọng lượng hướng xuống dọc mặt phẳng nghiêng: $F = m g\sin\alpha$.

*Chiều dài.* $L = h/\sin\alpha$.

*Công.* Lực đẩy và độ dịch chuyển đều hướng lên dọc mặt phẳng nghiêng, nên $W = F L$.

| Đường đi | Lực đẩy (N) | Chiều dài (m) | Công của lực đẩy (J) |
| --- | --- | --- | --- |
| mặt phẳng nghiêng \qty{15}{°} | 30,47 | 3,091 | 94,18 |
| mặt phẳng nghiêng \qty{30}{°} | 58,86 | 1,600 | 94,18 |
| mặt phẳng nghiêng \qty{60}{°} | 101,95 | 0,924 | 94,18 |
| nâng thẳng lên | 117,72 | 0,800 | 94,18 |

Đơn vị: niutơn nhân mét cho jun.

Kiểm tra: công như nhau với mọi đường đi. Trọng lực thực hiện $-m g h = -\qty{94.18}{J}$ trên mỗi đường, và tổng công bằng không khi tốc độ không đổi. Phản lực pháp tuyến của mặt phẳng nghiêng vuông góc với chuyển động, nên không thực hiện công.
:::

::: figure fig:wrk-ramps {fig=s15-02-ramps width=1 interactive=wrk-ramps}
Ba mặt phẳng nghiêng nhẵn cùng độ cao \qty{0.80}{m}, nghiêng \qty{15}{°}, \qty{30}{°} và \qty{60}{°}, cùng cách nâng thẳng lên. Mũi tên dọc theo mỗi mặt phẳng nghiêng, vẽ theo tỉ lệ, là lực đẩy giữ cho túi của @ex:wrk-ramps đi lên đều. Mặt phẳng nghiêng thoải cần lực đẩy nhỏ trên đường đi dài.
:::

Trong hình động của @fig:wrk-ramps, một thanh trượt đặt góc nghiêng, thanh trượt kia đặt độ cao. Lực đẩy, chiều dài và hai công thay đổi theo. Ở độ cao cố định, công của lực đẩy giữ nguyên ở mọi góc.

Mặt phẳng nghiêng không giúp tiết kiệm công, nhưng nó đổi lực lấy quãng đường: lực đẩy nhỏ hơn trên đường đi dài hơn. Vì vậy mặt phẳng nghiêng giúp người không nâng thẳng nổi vật nặng. Mặt phẳng nghiêng thật có ma sát, và khi đó lực đẩy thực hiện công lớn hơn $m g h$. Bài thực hành ở @sec:wrk-ramp-lab cho thấy điều này.

::: check chk:wrk-net-work
1. Ba lực tác dụng lên cái hộp thực hiện công $+\qty{40}{J}$, $-\qty{15}{J}$ và \qty{0}{J}. Tìm tổng công.
2. Thang máy đưa người \qty{60}{kg} lên cao \qty{12}{m}. Tìm công của trọng lực lên người đó.
3. Ô tô chuyển động với vận tốc không đổi trên đường nằm ngang. Tổng công lên ô tô bằng bao nhiêu?
4. Quả bóng \qty{0.50}{kg} rơi \qty{3.0}{m}. Tìm công của trọng lực lên quả bóng.
5. Mặt phẳng nghiêng nhẵn \qty{20}{°} và mặt phẳng nghiêng nhẵn \qty{40}{°} đều cao \qty{1.0}{m}. Khi đẩy cái hộp lên, trên mặt phẳng nghiêng nào trọng lực thực hiện nhiều công hơn lên hộp?
:::
