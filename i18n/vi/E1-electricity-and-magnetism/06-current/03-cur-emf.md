---
title: Suất điện động và công suất
source: content/E1-electricity-and-magnetism/06-current/03-cur-emf.md
source_hash: "f9969c07"
translator: agent
reviewed_by: ""
---

Trên cầu trượt ở sân chơi, trọng lực kéo một em bé trượt xuống, nhưng muốn trượt lần nữa thì em phải leo thang lên. Điện tích trong một mạch điện cũng giống em bé. Điện trường đẩy nó từ nơi có điện thế cao về nơi có điện thế thấp, và các va chạm ở mục trước lấy đi năng lượng của nó. Trên cả một mạch kín, điện trường của các điện tích đứng yên không sinh công (@eq:pot-loop). Vì vậy, riêng điện trường này không thể duy trì một dòng điện chạy vòng quanh mạch: điện tích sẽ chạy xuống nơi có điện thế thấp rồi dừng lại. Phải có một thứ gì đó trong mạch nâng điện tích trở lên. Mục này đặt tên cho thứ đó, giải thích vì sao hiệu điện thế của một viên pin thật giảm xuống khi nó cho dòng điện chạy qua, và tìm xem năng lượng đi đâu.

## Suất điện động

Chương 4 đã cho thấy con số "1,5 V" trên một viên pin là năng lượng trên một đơn vị điện tích: các phản ứng hóa học trong pin đẩy mỗi culông từ cực âm sang cực dương và cho nó $\qty{1.5}{J}$. Lực mà các phản ứng tác dụng lên điện tích không phải là lực điện của các điện tích đứng yên, nên công của nó trên một vòng kín không nhất thiết bằng không. Các nguồn khác cũng làm như vậy bằng những lực khác. Trong pin mặt trời, năng lượng lấy từ ánh sáng; trong cặp nhiệt điện, từ nhiệt; và trong máy phát điện, nhờ lực từ tác dụng lên các điện tích chuyển động của một dây dẫn (Chương 10).

::: definition def:cur-emf (Suất điện động)
Một nguồn đưa điện tích $q$ đi qua bên trong nó từ cực âm sang cực dương, và các lực không phải lực điện của nguồn sinh công $W_\mathrm{ne}$ lên điện tích đó. **Suất điện động** của nguồn là công này tính trên một đơn vị điện tích,
$$ \mathcal{E} = \frac{W_\mathrm{ne}}{q} . $$ {#eq:cur-emf}
Đơn vị của nó là vôn, giống như đơn vị của điện thế.
:::

Tên tiếng Anh "electromotive force" (lực điện động) đã cũ và không đúng: suất điện động là năng lượng trên một đơn vị điện tích, không phải là một lực. Đó là "sức đẩy" của nguồn theo cách nói của thế kỉ mười chín. Một pin khô kẽm và mangan điôxit còn mới có $\mathcal{E} = \qty{1.5}{V}$ đến $\qty{1.6}{V}$, một pin lithium-ion khoảng $\qty{3.7}{V}$, một pin mặt trời silic dưới ánh nắng khoảng $\qty{0.6}{V}$, và cặp nhiệt điện của Ohm ở mục trước khoảng $\qty{0.007}{V}$.

Khi không có dòng điện, các điện tích trong pin ở trạng thái cân bằng. Khi đó, lực không phải lực điện tác dụng lên mỗi điện tích được cân bằng bởi lực điện của các điện tích nằm trên hai cực. Vì vậy, hiệu điện thế giữa hai cực để hở bằng suất điện động. Một vôn kế tốt, gần như không lấy dòng điện, đo được $\mathcal{E}$ khi mắc vào một pin để hở.

## Điện trở trong

Bây giờ ta mắc một điện trở $R$ vào giữa hai cực. Một dòng điện $I$ chạy qua điện trở và cũng chạy qua chính viên pin, qua các hóa chất và các phần kim loại của nó. Các phần này cũng có điện trở. Ta gọi đó là **điện trở trong** $r$ của nguồn. Một mô hình đơn giản của nguồn thật là một suất điện động lí tưởng $\mathcal{E}$ mắc nối tiếp với một điện trở $r$, cả hai nằm trong một hộp, như ở @fig:cur-battery-model.

::: figure fig:cur-battery-model {fig=e1-06-battery-model width=1 interactive=battery-load}
(a) Mô hình của một viên pin thật: một suất điện động lí tưởng $\mathcal{E}$ và một điện trở trong $r$ nằm trong hộp nét đứt, có hai cực $a$ và $b$, được mắc với một tải $R$. (b) Điện thế dọc theo mạch, từ $b$ đi một vòng về lại $b$, với $\mathcal{E} = \qty{1.5}{V}$, $r = \qty{0.5}{Ω}$ và $R = \qty{2.5}{Ω}$. Suất điện động nâng điện thế lên một lượng $\mathcal{E}$, điện trở trong lấy đi $Ir$, và tải lấy phần còn lại, $IR$. Phiên bản động cho phép bạn thay đổi $R$ và $r$.
:::

::: derivation der:cur-loop (Dòng điện của một viên pin và một tải)
Đi một vòng quanh mạch của @fig:cur-battery-model, từ $b$ qua nguồn tới $a$, rồi qua tải trở về $b$. Lực không phải lực điện của nguồn sinh công $\mathcal{E}$ lên mỗi đơn vị điện tích đi hết một vòng. Theo @eq:pot-loop, lực điện của các điện tích nằm trên dây dẫn và trên hai cực sinh công tổng bằng không trên cả vòng. Với dòng điện không đổi, động năng của điện tích không thay đổi từ vòng này sang vòng sau. Vì vậy, toàn bộ công $\mathcal{E}$ trên một đơn vị điện tích phải đi vào hai điện trở, nơi các va chạm lấy đi $Ir$ và $IR$. Do đó
$$ \mathcal{E} = Ir + IR , \qquad I = \frac{\mathcal{E}}{R + r} . $$ {#eq:cur-loop-current}
**Hiệu điện thế giữa hai cực** của nguồn chính là độ giảm điện thế trên tải:
$$ V = IR = \mathcal{E} - Ir . $$ {#eq:cur-terminal}
:::

Hiệu điện thế giữa hai cực bằng suất điện động trừ đi độ giảm điện thế bên trong nguồn. Nó chỉ bằng suất điện động khi $I = 0$. Khi dòng điện tăng, hiệu điện thế giữa hai cực giảm theo một đường thẳng, như ở @fig:cur-terminal-voltage. Nếu ta nối hai cực bằng một dây dẫn to, $R \approx 0$, dòng điện đạt giá trị lớn nhất có thể, $I = \mathcal{E}/r$, và hiệu điện thế giữa hai cực gần bằng không. Khi đó toàn bộ năng lượng của nguồn biến thành nhiệt bên trong nó.

::: figure fig:cur-terminal-voltage {fig=e1-06-terminal-voltage width=1}
Hiệu điện thế giữa hai cực $V = \mathcal{E} - Ir$ của viên pin ở @fig:cur-battery-model, theo dòng điện của nó (đường liền). Nó bắt đầu từ $\mathcal{E}$ khi không có dòng điện và giảm về không tại dòng điện lớn nhất $\mathcal{E}/r = \qty{3}{A}$. Đường nét đứt là tải, $V = IR$ với $R = \qty{2.5}{Ω}$. Mạch hoạt động tại giao điểm của hai đường.
:::

::: example ex:cur-battery-load (Một viên pin và một bóng đèn)
Một viên pin có $\mathcal{E} = \qty{1.5}{V}$ và $r = \qty{0.5}{Ω}$. Một bóng đèn nhỏ có $R = \qty{2.5}{Ω}$ được mắc vào nó. Tìm (a) cường độ dòng điện, (b) hiệu điện thế giữa hai cực, (c) cường độ dòng điện và hiệu điện thế giữa hai cực khi dùng một viên pin thứ hai đã cũ, có điện trở trong tăng lên tới $\qty{2.5}{Ω}$.

(a) Theo @eq:cur-loop-current, $I = \qty{1.5}{V}/(\qty{2.5}{Ω} + \qty{0.5}{Ω}) = \qty{0.50}{A}$.

(b) Theo @eq:cur-terminal, $V = \qty{1.5}{V} - \qty{0.50}{A} \times \qty{0.5}{Ω} = \qty{1.25}{V}$. Giá trị này cũng bằng $IR = \qty{0.50}{A} \times \qty{2.5}{Ω}$, như ta chờ đợi. Một vôn kế mắc vào viên pin để hở chỉ $\qty{1.5}{V}$, còn khi pin đang thắp sáng bóng đèn thì vôn kế chỉ $\qty{1.25}{V}$.

(c) Lúc này $I = \qty{1.5}{V}/(\qty{2.5}{Ω} + \qty{2.5}{Ω}) = \qty{0.30}{A}$, và $V = IR = \qty{0.30}{A} \times \qty{2.5}{Ω} = \qty{0.75}{V}$. Suất điện động của viên pin cũ vẫn gần bằng $\qty{1.5}{V}$, nên một vôn kế mắc vào pin để hở cho thấy pin vẫn tốt. Nhưng khi thắp đèn, pin chỉ cho một nửa suất điện động của nó, và đèn sáng yếu. Muốn kiểm tra một viên pin, hãy đo hiệu điện thế của nó trong lúc nó đang cho dòng điện chạy qua.
:::

## Công suất điện

Dòng điện mang năng lượng từ nguồn tới tải. Nhanh đến mức nào?

::: derivation der:cur-power (Công suất của dòng điện)
Trong thời gian $\mathrm{d}t$, điện lượng $\mathrm{d}q = I\,\mathrm{d}t$ đi qua một phần của mạch, từ điện thế $V_a$ tới điện thế thấp hơn $V_b$. Lực điện sinh công $\mathrm{d}q\,(V_a - V_b)$ lên điện lượng đó (Chương 4). Với $V = V_a - V_b$, công suất mà phần mạch này nhận từ dòng điện là
$$ P = \frac{\mathrm{d}q\,V}{\mathrm{d}t} = IV . $$ {#eq:cur-power}
Với một điện trở, $V = IR$, nên
$$ P = I^2 R = \frac{V^2}{R} . $$ {#eq:cur-joule}
:::

@eq:cur-power đúng cho mọi phần của mạch: một điện trở, một động cơ, một pin đang được sạc. @eq:cur-joule chỉ đúng cho điện trở. Trong một điện trở, công của điện trường không được giữ lại thành động năng của các electron. Theo mô hình Drude, ở mỗi va chạm các electron trao năng lượng này cho các ion, các ion dao động mạnh hơn, và kim loại nóng lên. Nhiệt lượng này là **hiệu ứng Joule**, theo tên James Prescott Joule, người năm 1841 đã phát hiện rằng nó tăng theo bình phương của cường độ dòng điện [@joule1841]. Nó làm nóng ấm đun nước và lò nướng bánh mì, nó làm dây tóc bóng đèn phát sáng, và nó là phần hao phí trên mọi dây dẫn của đường dây tải điện.

::: example ex:cur-kettle (Một ấm đun nước điện)
Một ấm đun nước lấy công suất $\qty{2.0}{kW}$ từ lưới điện $\qty{230}{V}$. Tìm (a) cường độ dòng điện qua ấm, (b) điện trở của dây đốt, (c) thời gian để đun $\qty{1.0}{kg}$ nước từ $\qty{20}{°C}$ lên $\qty{100}{°C}$, nếu toàn bộ nhiệt lượng đi vào nước. Mỗi kilôgam nước cần $\qty{4.18e3}{J}$ để nóng thêm một kelvin.

(a) Theo @eq:cur-power, $I = P/V = \qty{2.0e3}{W}/\qty{230}{V} = \qty{8.7}{A}$.

(b) Theo @eq:cur-joule, $R = V^2/P = (\qty{230}{V})^2/\qty{2.0e3}{W} = \qty{26}{Ω}$.

(c) Nước cần $\qty{1.0}{kg} \times \qty{4.18e3}{J/(kg K)} \times \qty{80}{K} = \qty{3.3e5}{J}$. Với công suất $\qty{2.0e3}{W}$, việc này mất $t = \qty{3.3e5}{J}/\qty{2.0e3}{W} = \qty{170}{s}$, khoảng 3 phút. Một ấm thật mất lâu hơn một chút, vì một phần nhiệt lượng làm nóng vỏ ấm và không khí.

Hiệu điện thế của lưới điện đổi dấu 100 lần mỗi giây, và $\qty{230}{V}$ là một giá trị trung bình thuộc một loại đặc biệt. Chương 11 cho thấy @eq:cur-joule vẫn đúng với giá trị này, nên các con số ở đây là đúng.
:::

## Công suất trong mạch có nguồn

Nhân @eq:cur-loop-current với $I$:
$$ \mathcal{E} I = I^2 r + I^2 R . $$ {#eq:cur-power-balance}
Nguồn cung cấp công suất $\mathcal{E}I$. Phần $I^2 r$ làm nóng nguồn, và phần $I^2 R$ đi tới tải. Một viên pin cho dòng điện lớn sẽ nóng lên. Với một nguồn cho trước, tải nào nhận được nhiều công suất nhất?

::: derivation der:cur-max-power (Tải nhận công suất lớn nhất)
Theo @eq:cur-loop-current, công suất trên tải là
$$ P = I^2 R = \frac{\mathcal{E}^2 R}{(R + r)^2} . $$ {#eq:cur-load-power}
Nó bằng không khi $R = 0$, vì khi đó hiệu điện thế bằng không, và nó tiến về không khi $R$ trở nên lớn, vì khi đó dòng điện tiến về không. Ở giữa hai trường hợp này, nó có một giá trị lớn nhất. Đạo hàm của nó là
$$ \frac{\mathrm{d}P}{\mathrm{d}R} = \mathcal{E}^2\,\frac{(R + r)^2 - 2R(R + r)}{(R + r)^4} = \mathcal{E}^2\,\frac{r - R}{(R + r)^3} , $$
bằng không khi $R = r$, dương khi $R < r$ và âm khi $R > r$. Vậy tải nhận công suất lớn nhất khi điện trở của nó bằng điện trở trong, và công suất đó là
$$ P_\mathrm{max} = \frac{\mathcal{E}^2}{4r} . $$ {#eq:cur-max-power}
Hiệu suất, tức là phần công suất của nguồn đi tới tải, là
$$ \eta = \frac{I^2 R}{\mathcal{E} I} = \frac{R}{R + r} , $$ {#eq:cur-efficiency}
và nó chỉ bằng 50 % khi $R = r$. @fig:cur-power-transfer cho thấy công suất và hiệu suất với viên pin của ví dụ.
:::

::: figure fig:cur-power-transfer {fig=e1-06-power-transfer width=1}
Viên pin ở @fig:cur-battery-model với một tải $R$ có giá trị bất kì. (a) Công suất trên tải, @eq:cur-load-power, đạt giá trị lớn nhất $\mathcal{E}^2/4r = \qty{1.125}{W}$ tại $R = r = \qty{0.5}{Ω}$. (b) Hiệu suất $R/(R + r)$ bằng 50 % tại đó, và tăng dần về 1 khi $R$ tăng. Tải $\qty{2.5}{Ω}$ nhận $\qty{0.625}{W}$ với hiệu suất 83 %.
:::

Như vậy có hai mục đích khác nhau. Một nhà máy điện và viên pin trong điện thoại phải ít hao phí, nên chúng làm việc với $R \gg r$ và hiệu suất cao, xa điểm có công suất lớn nhất. Một nhà máy điện lớn có điện trở trong nhỏ hơn rất nhiều so với điện trở của các thành phố mà nó cung cấp điện; nếu $R = r$, nó sẽ tự làm nóng chính nó nhiều như làm nóng các thành phố. Nhưng một nguồn yếu, như ăng-ten của máy thu thanh hay một pin mặt trời nhỏ, cho công suất nhỏ đến mức mục đích là lấy được càng nhiều càng tốt. Khi đó ta chọn tải phối hợp với nguồn, $R = r$, và một nửa công suất bị mất.

## Thí nghiệm: điện trở trong của một viên pin

::: lab lab:cur-cell-resistance (Điện trở trong của một viên pin) {kind=home kit=maker}
*Mục tiêu.* Đo suất điện động và điện trở trong của một viên pin AA, và xem điện trở trong thay đổi thế nào theo tuổi của pin.

*Dụng cụ.* Một viên pin kiềm AA mới và một viên đã cũ, mỗi viên đặt trong một đế pin có dây nối. Đồng hồ vạn năng của bộ dụng cụ chế tạo. Ba điện trở khoảng $\qty{10}{Ω}$, $\qty{4.7}{Ω}$ và $\qty{2.2}{Ω}$, mỗi cái chịu được ít nhất $\qty{1}{W}$; một điện trở nhỏ loại $\qty{0.25}{W}$ sẽ quá nóng. Một công tắc nhấn, hoặc một sợi dây mà bạn chạm tay vào một cực. Thí nghiệm này không có phiên bản cho bộ dụng cụ điện thoại, vì điện thoại không đo được hiệu điện thế. Bản ghi mẫu dưới đây có thể dùng thay.

*Lắp đặt.* @fig:cur-cell-lab cho thấy mạch điện.

1. Đặt đồng hồ vạn năng ở thang đo Ω. Chạm hai que đo vào nhau và ghi lại số chỉ, đó là điện trở của các que đo. Sau đó đo từng điện trở, rồi trừ đi số chỉ của các que đo.
2. Đặt đồng hồ vạn năng ở thang đo vôn một chiều, thang $\qty{2}{V}$ nếu có. Nối nó vào hai cực của đế pin và để nguyên ở đó.
3. Mắc một điện trở nối tiếp với công tắc, vào giữa cùng hai cực đó.

::: figure fig:cur-cell-lab {fig=e1-06-cell-lab width=1}
Mạch điện của thí nghiệm. Vôn kế luôn được mắc vào hai cực của pin. Một công tắc nối điện trở $R$ với pin trong vài giây. Khi công tắc mở, đồng hồ chỉ suất điện động $\mathcal{E}$; khi công tắc đóng, nó chỉ hiệu điện thế giữa hai cực $V$.
:::

*Cách làm.*

1. Khi công tắc mở, đọc hiệu điện thế. Đó là $\mathcal{E}$.
2. Đóng công tắc, chờ khoảng 2 giây, đọc hiệu điện thế $V$, rồi mở công tắc.
3. Chờ 30 giây để pin hồi phục. Đọc lại $\mathcal{E}$, rồi làm với điện trở tiếp theo.
4. Làm với ba điện trở cho viên pin mới, rồi cho viên pin cũ.

*Phân tích.*

1. Với mỗi điện trở, cường độ dòng điện là $I = V/R$.
2. Từ @eq:cur-terminal, $\mathcal{E} - V = Ir = Vr/R$, nên $r = (\mathcal{E}/V - 1)R$. Tính $r$ cho từng điện trở.
3. Vẽ đồ thị $V$ theo $I$, lấy số chỉ khi mạch hở làm điểm tại $I = 0$. Vẽ một đường thẳng khớp với các điểm. Tung độ gốc của nó là $\mathcal{E}$ và hệ số góc của nó là $-r$.
4. Đồng hồ vạn năng đọc tới $\qty{1}{mV}$, nên $\mathcal{E} - V$ có độ bất định khoảng $\qty{1.4}{mV}$. Tìm độ bất định mà điều này gây ra cho $r$ với từng điện trở. Điện trở nào cho giá trị tốt nhất?

*Một bản ghi mẫu.* Bảng dưới đây là bản ghi cho một viên pin mới có $\mathcal{E} = \qty{1.582}{V}$. Bản ghi được tính từ mô hình ở @fig:cur-battery-model với $r = \qty{0.16}{Ω}$, rồi mỗi hiệu điện thế được làm tròn tới milivôn gần nhất, có thêm một sai số ngẫu nhiên khoảng $\qty{1}{mV}$.

| $R$ (Ω) | $V$ (V) | $I$ (A) | $r = (\mathcal{E}/V - 1)R$ (Ω) |
| --- | --- | --- | --- |
| 10,0 | 1,557 | 0,156 | $0{,}161 \pm 0{,}009$ |
| 4,7 | 1,531 | 0,326 | $0{,}157 \pm 0{,}004$ |
| 2,2 | 1,474 | 0,670 | $0{,}161 \pm 0{,}002$ |

Ba giá trị phù hợp với nhau trong phạm vi độ bất định, và điện trở nhỏ nhất cho giá trị tốt nhất, vì nó cho độ giảm $\mathcal{E} - V$ lớn nhất. Một đường thẳng qua bốn điểm cho $\mathcal{E} = \qty{1.582}{V}$ và $r = \qty{0.161}{Ω}$. Điện trở của đế pin và các lò xo của nó là một phần của $r$ này. Một viên pin có $r = \qty{0.16}{Ω}$ có thể cho dòng điện $\mathcal{E}/r = \qty{10}{A}$ khi bị đoản mạch.

*Bản ghi của bạn.* Lập bảng cho viên pin mới và viên pin cũ của bạn. Phần lớn các viên pin cũ vẫn chỉ gần $\qty{1.5}{V}$ khi để hở, nhưng điện trở trong của chúng lớn hơn nhiều lần. Số chỉ khi công tắc đóng có giảm dần trong lúc bạn chờ không? Nếu có, viên pin không phải là một $\mathcal{E}$ và $r$ cố định: các hóa chất gần hai cực thay đổi khi có dòng điện chạy qua, và chúng hồi phục khi dòng điện ngừng.

::: safety
Chỉ đóng công tắc trong vài giây. Không bao giờ nối hai cực của pin bằng một sợi dây trần: một viên pin AA cho dòng điện khoảng $\qty{10}{A}$, sợi dây nóng tới mức có thể làm bỏng ngón tay, và pin có thể bị chảy dịch. Không dùng pin lithium-ion hay pin điện thoại cho thí nghiệm này. Chúng cho dòng điện lớn hơn nhiều và có thể bốc cháy. Không mở vỏ pin.
:::
:::

::: check chk:cur-emf
1. Một viên pin chỉ $\qty{1.60}{V}$ khi để hở và $\qty{1.40}{V}$ khi nó cho dòng điện $\qty{0.50}{A}$. Điện trở trong của nó bằng bao nhiêu?
2. Một bóng đèn tiêu thụ $\qty{60}{W}$ ở $\qty{230}{V}$. Điện trở của nó khi nóng sáng bằng bao nhiêu? Ở $\qty{115}{V}$, nó tiêu thụ nhiều hơn hay ít hơn $\qty{60}{W}$, nếu điện trở của nó không đổi?
3. Một nguồn có $\mathcal{E} = \qty{12}{V}$ và $r = \qty{2.0}{Ω}$. Tải nào nhận được công suất lớn nhất từ nguồn này, và công suất đó bằng bao nhiêu?
:::
