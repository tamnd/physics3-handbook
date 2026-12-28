---
title: Từ dòng điện sang hiệu điện thế
source: content/E2-electronics/05-operational-amplifiers/03-opa-transimpedance.md
source_hash: "1e428c63"
translator: agent
reviewed_by: ""
---

Một số cảm biến cho ra dòng điện chứ không phải hiệu điện thế. Điốt quang là một ví dụ, buồng ion hoá của thiết bị báo khói và điện cực của một số cảm biến khí cũng vậy. Chương 3 đã biến dòng điện của điốt quang thành hiệu điện thế bằng một điện trở. Mục này làm việc đó bằng một bộ khuếch đại thuật toán và một điện trở, và tìm hiểu vì sao cách này tốt hơn nhiều.

## Chỉ một điện trở

Nối thẳng một điốt BPW34 với một điện trở, không có nguồn, rồi đo hiệu điện thế trên điện trở. Dòng điện do ánh sáng giải phóng khi đó phải đi qua điện trở. Nhưng hiệu điện thế nó tạo ra ở đó cũng nằm trên điốt, theo chiều thuận. Lớp chuyển tiếp khi đó dẫn điện theo @eq:dio-shockley và giữ lại một phần dòng điện cho chính nó. Ở hiệu điện thế hở mạch của @eq:dio-voc, nó giữ lại toàn bộ.

::: figure fig:opa-tia-compare {fig=e2-05-tia-compare width=0.8}
Đầu ra theo ánh sáng của một điốt BPW34, trên thang logarit. Một điện trở $\qty{1}{MΩ}$ mắc riêng trên điốt (nét đứt) cho $\qty{0.24}{V}$ ở $\qty{13}{lx}$ và chỉ $\qty{0.36}{V}$ ở $\qty{1}{klx}$. Lớp chuyển tiếp giữ lại phần lớn dòng điện. Bộ khuếch đại xuyên trở cho một đường thẳng có độ dốc 1, mỗi micrôampe một vôn với $\qty{1}{MΩ}$, cho tới khi đầu ra dừng gần $\qty{5}{V}$ ở $\qty{66}{lx}$. Với $\qty{62}{kΩ}$, đường thẳng vươn tới $\qty{1}{klx}$. Đường chấm chấm là một bước của bộ chuyển đổi trên bo, $\qty{4.9}{mV}$.
:::

Đường nét đứt trên @fig:opa-tia-compare cho kết quả với $\qty{1}{MΩ}$. Ở $\qty{13}{lx}$, ánh sáng giải phóng $\qty{1.0}{\mu A}$, đủ để tạo ra $\qty{1.0}{V}$ trên điện trở nếu nó đứng riêng. Hiệu điện thế dừng ở $\qty{0.24}{V}$, nên chỉ một phần tư dòng điện tới được điện trở. Ở $\qty{1}{klx}$, gấp 75 lần ánh sáng, hiệu điện thế là $\qty{0.36}{V}$. Trên vài lux, số đọc tăng theo logarit của ánh sáng, và chẳng bao lâu gần như không tăng nữa.

Chương 3 tránh điều này bằng một nguồn $\qty{5}{V}$ giữ điốt ở phân cực ngược (@fig:dio-photodiode). Mỗi vôn tín hiệu khi đó lấy đi một vôn của điện áp ngược trên điốt, và số đọc còn đúng tới khoảng $\qty{4}{V}$. Vẫn còn hai nhược điểm. Hiệu điện thế trên điốt thay đổi theo ánh sáng, nên điện dung cỡ vài chục picôfara của nó nạp và phóng qua điện trở. Với $\qty{1}{MΩ}$, mỗi lần thay đổi mất vài chục micrô giây. Ngoài ra, đầu ra của cảm biến có điện trở Thévenin $\qty{1}{MΩ}$. Bộ chuyển đổi của bo Arduino cần một nguồn có điện trở từ $\qty{10}{kΩ}$ trở xuống [@atmel2015atmega328p].

## Bộ khuếch đại xuyên trở

::: figure fig:opa-tia {fig=e2-05-tia width=0.8}
Bộ khuếch đại xuyên trở với một điốt BPW34. Anốt của điốt nối đất, còn catốt nối tới đầu vào đảo, nơi hồi tiếp giữ ở $\qty{0}{V}$. Điốt không có hiệu điện thế nào trên nó, và toàn bộ dòng điện $I$ do ánh sáng giải phóng chạy qua $R_\mathrm{f}$. Đầu ra là $IR_\mathrm{f}$: $\qty{1.5}{V}$ cho $\qty{1.5}{\mu A}$ với $\qty{1}{MΩ}$. Tụ $C_\mathrm{f}$ có điện dung $\qty{10}{pF}$ giữ cho vòng ổn định và đặt bề rộng dải thông ở $\qty{16}{kHz}$.
:::

Trong @fig:opa-tia, điốt cấp dòng cho đầu vào đảo của một bộ khuếch đại thuật toán, có điện trở hồi tiếp $R_\mathrm{f}$. Đầu vào không đảo nối đất, nên đầu vào đảo là một đất ảo. Anốt của điốt ở đất và catốt ở không vôn. Không có hiệu điện thế trên lớp chuyển tiếp thì không có dòng thuận. Toàn bộ dòng điện do ánh sáng giải phóng đi tiếp qua $R_\mathrm{f}$. Bên trong điốt, dòng này chạy từ catốt sang anốt, nên nó bị rút ra khỏi đầu vào đảo. Đầu ra phải tăng lên để cấp dòng đó:
$$ v_\mathrm{out} = I R_\mathrm{f} . $$ {#eq:opa-tia}

::: definition def:opa-tia (Bộ khuếch đại xuyên trở)
**Bộ khuếch đại xuyên trở** biến một dòng điện thành một hiệu điện thế. Nguồn dòng cấp cho đầu vào đảo của một bộ khuếch đại thuật toán, có đầu vào không đảo đặt ở một hiệu điện thế cố định. Một điện trở $R_\mathrm{f}$ nối đầu ra với đầu vào đảo. Một dòng điện $I$ rút ra khỏi đầu vào đảo cho đầu ra cao hơn hiệu điện thế cố định một lượng $IR_\mathrm{f}$. Tỉ số $R_\mathrm{f}$, tính bằng vôn trên ampe, là xuyên trở của mạch.
:::

Hãy so sánh với điện trở đứng riêng. Giờ đây điốt luôn thấy không vôn ở mọi mức sáng, nên nó không giữ điện tích nào phải thay đổi, và điện dung của nó không còn làm chậm cảm biến. Dòng điện tới $R_\mathrm{f}$ trọn vẹn, nên đầu ra là một đường thẳng theo ánh sáng, như các đường liền trên @fig:opa-tia-compare cho thấy. Nguồn mà bộ chuyển đổi thấy là đầu ra của bộ khuếch đại thuật toán, chỉ một phần nhỏ của một ôm. Chỉ còn phải chọn dải đo.

Bộ khuếch đại thuật toán chạy bằng nguồn $\qty{5}{V}$ từ USB, đầu vào không đảo nối đất. Ở đây lấy đất làm mốc số không là đúng: ánh sáng cho dòng điện chỉ một chiều, và đầu ra chỉ tăng. Nó có thể tăng từ $\qty{0.025}{V}$ tới $\qty{4.975}{V}$. Với $R_\mathrm{f} = \qty{1}{MΩ}$, mạch cho mỗi micrôampe một vôn và dừng ở $\qty{4.975}{\mu A}$, tức $\qty{66}{lx}$ ánh đèn. Mức đó hợp với một căn phòng ban đêm, không hợp với văn phòng. Muốn đạt $\qty{1}{klx}$ với $\qty{75}{\mu A}$ của nó, $R_\mathrm{f}$ phải không lớn hơn $\qty{4.975}{V}/\qty{75}{\mu A} = \qty{66}{kΩ}$. Giá trị $\qty{62}{kΩ}$ của dãy E24, dãy có 24 giá trị trong mỗi khoảng gấp mười, cho $\qty{4.65}{V}$ ở $\qty{1}{klx}$.

Dải đo rộng phải trả bằng độ phân giải. Một bước của bộ chuyển đổi, $\qty{4.9}{mV}$, ứng với $\qty{4.9}{nA}$ hay $\qty{0.065}{lx}$ khi dùng $\qty{1}{MΩ}$. Với $\qty{62}{kΩ}$, nó ứng với $\qty{79}{nA}$, khoảng $\qty{1}{lx}$. Một bộ ghi dùng cho cả đêm lẫn ngày có thể dùng cả hai nửa của MCP6002, mỗi nửa có điốt và điện trở riêng.

Con số $\qty{75}{\mu A}$ cho mỗi klx đúng với ánh sáng của đèn sợi đốt, vốn giàu hồng ngoại [@vishay2011bpw34]. Đèn LED trắng hầu như không phát hồng ngoại, mà BPW34 lại nhạy nhất gần $\qty{900}{nm}$. Dưới ánh đèn LED, nó cho dòng điện trên mỗi lux nhỏ hơn nhiều. Một máy đo ánh sáng dùng cho loại đèn này phải được hiệu chuẩn theo một máy đo lux.

## Sai số và tốc độ

Điều gì giới hạn dòng điện nhỏ nhất mà bộ khuếch đại đọc được? Ngoài dòng điện do ánh sáng, còn hai dòng điện đi vào đầu vào đảo. Dòng phân cực của MCP6002, khoảng $\qty{1}{pA}$, chạy qua $R_\mathrm{f}$ và thêm $\qty{1}{\mu V}$ khi dùng $\qty{1}{MΩ}$. Điện áp lệch $V_\mathrm{OS}$ đặt tới $\qty{4.5}{mV}$ lên điốt. Gần không vôn, lớp chuyển tiếp hoạt động như một điện trở $V_\mathrm{T}/I_\mathrm{S}$, khoảng $\qty{450}{MΩ}$ với BPW34, nên điện áp lệch đẩy $\qty{10}{pA}$ qua nó. Dòng điện ấy cũng chạy qua $R_\mathrm{f}$. Đầu vào không đảo cách đầu vào đảo một khoảng $V_\mathrm{OS}$, nên đầu ra cũng nhận thêm $V_\mathrm{OS}$. Tính gộp lại, đầu ra là
$$ v_\mathrm{out} = IR_\mathrm{f} + V_\mathrm{OS}\left(1 + \frac{R_\mathrm{f}}{r_\mathrm{sh}}\right) , $$ {#eq:opa-tia-offset}
trong đó $r_\mathrm{sh}$ là điện trở của lớp chuyển tiếp. Với $\qty{1}{MΩ}$, biểu thức trong ngoặc bằng $1{,}002$, nên sai số chính là điện áp lệch, tới $\qty{4.5}{mV}$, khoảng một bước của bộ chuyển đổi.

Với một nguồn đơn, không thể chỉ đọc điện áp lệch trong tối rồi trừ nó đi. Trong tối, đầu ra lẽ ra nằm ở $V_\mathrm{OS}$, nhưng nó không xuống được dưới khoảng $\qty{25}{mV}$. Mọi điện áp lệch nhỏ hơn mức ấy, dương hay âm, đều để đầu ra nằm ở giới hạn. Khi đó ánh sáng không cho số đọc nào cho tới khi dòng điện của nó nâng đầu ra vượt quá $\qty{25}{mV}$. Muốn vậy cần khoảng $\qty{0.3}{lx}$ với $\qty{1}{MΩ}$, và tới $\qty{0.4}{lx}$ với điện áp lệch xấu nhất. Số đọc trong tối lấy ở đó là giới hạn, không phải điện áp lệch. Trừ nó khỏi các số đọc khác sẽ bỏ đi $\qty{25}{mV}$ vốn không có trong chúng.

Cách chữa là một nguồn chuẩn nhỏ. Hãy giữ đầu vào không đảo và anốt của điốt ở khoảng $\qty{0.10}{V}$. Một cầu chia áp có điện trở nhỏ cho mức này, với một tụ mắc song song với điện trở dưới. Một điện trở $\qty{100}{Ω}$ dưới một điện trở $\qty{4.7}{kΩ}$ cho $\qty{0.104}{V}$. Điốt vẫn không có hiệu điện thế trên nó, vì hồi tiếp giữ catốt ở cùng mức ấy, trong phạm vi điện áp lệch. Đầu ra là $\qty{0.10}{V} + V_\mathrm{OS} + IR_\mathrm{f}$, nằm trong dải của nó cả khi trời tối. Hãy đọc nó trong tối rồi trừ số đọc ấy khỏi các số đọc khác: số đọc này chứa cả nguồn chuẩn lẫn điện áp lệch. Cái giá phải trả là $\qty{0.10}{V}$ của dải đo.

Tụ $C_\mathrm{f}$ mắc song song với $R_\mathrm{f}$ là để phục vụ vòng hồi tiếp. Ở không vôn, điốt đặt $\qty{70}{pF}$ lên đầu vào đảo. Cùng với $R_\mathrm{f}$, điện dung này làm trễ phần đầu ra được đưa trở về. Không có $C_\mathrm{f}$, đầu ra có thể dao động ngân sau một bước nhảy ánh sáng, thậm chí tự dao động. Chương 6 giải thích vì sao. Ở đây vài picôfara là đủ, và $\qty{10}{pF}$ để lại một khoảng dự phòng. Có $C_\mathrm{f}$, xuyên trở giảm khi tần số vượt quá tần số gãy $1/(2\pi R_\mathrm{f}C_\mathrm{f})$, như ở mạch lọc thông thấp của @eq:sig-corner. Với $\qty{1}{MΩ}$ và $\qty{10}{pF}$, tần số gãy là $\qty{15.9}{kHz}$. Sự nhấp nháy của đèn ở $\qty{100}{Hz}$ hay $\qty{120}{Hz}$ đi qua trọn vẹn, và một tín hiệu ánh sáng được mã hoá ở vài kilôhéc cũng vậy.

::: example ex:opa-tia (Bộ khuếch đại cho điốt quang với 1 MΩ)
*Bài toán.* Máy đo ánh sáng của @fig:opa-opening dùng mạch ở @fig:opa-tia với $R_\mathrm{f} = \qty{1.0}{MΩ}$ và $C_\mathrm{f} = \qty{10}{pF}$, trên nguồn $\qty{5.0}{V}$. Tìm đầu ra dưới $\qty{20}{lx}$ ánh đèn. Tìm mức sáng lớn nhất nó đọc được, và thay đổi ánh sáng nhỏ nhất mà một bước của bộ chuyển đổi thể hiện. Sai số do điện áp lệch có thể lớn tới bao nhiêu lux? So sánh tín hiệu với tín hiệu của @fig:dio-photodiode khi dùng $\qty{4.7}{kΩ}$.

*Lời giải.* Ở $\qty{20}{lx}$, BPW34 cho $0{,}020 \times \qty{75}{\mu A} = \qty{1.5}{\mu A}$. Theo @eq:opa-tia, đầu ra là $\qty{1.5}{\mu A} \times \qty{1.0}{MΩ} = \qty{1.50}{V}$. Đầu ra dừng ở $\qty{4.975}{V}$, ứng với $\qty{4.975}{\mu A}$, hay $\qty{66}{lx}$. Một bước $\qty{4.9}{mV}$ ứng với $\qty{4.9}{nA}$, hay $\qty{0.065}{lx}$. Điện áp lệch tới $\qty{4.5}{mV}$ ứng với tới $\qty{0.060}{lx}$. Với $\qty{4.7}{kΩ}$, cùng ánh sáng ấy cho $\qty{7}{mV}$, nên tín hiệu lớn hơn $\qty{1.0}{MΩ}/\qty{4.7}{kΩ} = 213$ lần.

*Kiểm tra.* Tín hiệu tăng đúng bằng tỉ số của hai điện trở, đúng như phải thế, vì cùng một dòng điện chạy qua mỗi điện trở. Ở Chương 3, dòng điện đó đẩy $\qty{7}{mV}$ ngược lên điốt; ở đây điốt nằm ở không vôn, trong phạm vi điện áp lệch. Bước $\qty{0.065}{lx}$ bằng ánh sáng của một ngọn nến cách bốn mét. Khi lấy đất làm mốc, ánh sáng dưới khoảng $\qty{0.3}{lx}$ không cho số đọc nào. Một căn phòng chỉ được ngọn đèn đường chiếu qua cửa sổ, khoảng $\qty{1}{lx}$, cho $\qty{75}{mV}$, tức 15 bước.
:::

::: check chk:opa-tia
1. Một điốt BPW34 với $R_\mathrm{f} = \qty{220}{kΩ}$ nhận $\qty{100}{lx}$ ánh đèn. Tìm đầu ra, và mức sáng lớn nhất trước khi đầu ra dừng trên nguồn $\qty{5.0}{V}$.
2. Chọn $R_\mathrm{f}$ trong dãy E12 sao cho $\qty{300}{lx}$ cho không quá $\qty{4.5}{V}$. Khi đó bộ chuyển đổi phân giải được bước bao nhiêu lux?
3. Vì sao điện dung của điốt không làm chậm bộ khuếch đại xuyên trở như nó làm chậm một điện trở đứng riêng?
4. Với $R_\mathrm{f} = \qty{1.0}{MΩ}$, tụ $C_\mathrm{f}$ nào đặt tần số gãy ở $\qty{1.0}{kHz}$? Khi đó sự nhấp nháy của đèn có còn đi qua không?
:::
