---
title: "Năng lượng Helmholtz"
source: content/T1-thermal-physics/10-free-energies/02-fre-helmholtz.md
source_hash: "a5979435"
translator: agent
reviewed_by: ""
---

Lấy một ống tiêm đã bỏ kim, bịt đầu bằng một ngón tay, rồi ấn. Pit-tông lùi vào, và khi bạn buông tay thì nó bật trở lại. Cảm giác giống hệt một chiếc lò xo thép. Lò xo cất công của bạn dưới dạng năng lượng, nên bạn sẽ nghĩ không khí cũng thế. Nhưng hãy đợi nửa phút, cho khối khí bị nén trở về nhiệt độ của phòng. Bây giờ nó không có nhiều năng lượng hơn lúc bạn chưa ấn, mà vẫn đẩy trở lại. Ống tiêm là một lò xo không cất thêm năng lượng nào. Dù vậy, rõ ràng có một thứ gì đó của nó đã tăng, và mục này đặt tên cho thứ ấy.

## Lò xo làm bằng không khí

Căn phòng có nhiệt độ không đổi, và không khí trong ống tiêm cũng có nhiệt độ ấy, cả lúc trước lẫn lúc sau. Gọi nó là $T$. Khi đó $T_0$ trong @eq:fre-max-work chính là $T$, và có thể đưa nó vào trong dấu biến thiên:
$$ W_\mathrm{max} = T\,\Delta S - \Delta U = -\Delta\left(U - TS\right) . $$
Trong ngoặc chỉ có các hàm trạng thái, nên cả ngoặc cũng là một hàm trạng thái. Với chất khí ở nhiệt độ không đổi, nó làm đúng việc mà năng lượng dự trữ làm cho lò xo.

::: definition def:fre-helmholtz (Năng lượng Helmholtz)
**Năng lượng Helmholtz** $F$ của một hệ là nội năng trừ đi tích của nhiệt độ và entropy,
$$ F = U - TS . $$ {#eq:fre-helmholtz}
Nó là hàm trạng thái, đo bằng jun. Nó còn được gọi là năng lượng tự do Helmholtz.
:::

Xét một hệ chỉ trao đổi nhiệt với môi trường ở nhiệt độ $T$, và có đúng nhiệt độ ấy lúc đầu cũng như lúc cuối. Công mà nó sinh ra nhiều nhất bằng phần giảm của năng lượng Helmholtz:
$$ W_\mathrm{out} \le -\Delta F . $$ {#eq:fre-work-f}
Dấu bằng ứng với quá trình thuận nghịch. Đọc ngược lại, muốn đưa hệ trở về thì phải tốn ít nhất công $\Delta F$.

::: example ex:fre-syringe (Ống tiêm)
Một ống tiêm chứa \qty{20}{mL} không khí ở \qty{100}{kPa} và \qty{293.15}{K}. Bạn ấn pit-tông từ từ vào tới \qty{10}{mL}, nhiệt độ giữ không đổi. Tìm độ biến thiên của $U$, $S$ và $F$. Bạn buông tay, và pit-tông trở lại. Không khí sinh được bao nhiêu công?

*Giải.* Năng lượng của khí lí tưởng ở nhiệt độ không đổi thì không đổi, nên $\Delta U = 0$. Để tính entropy ta cần $nR = pV/T$, bằng $2{,}0/293{,}15 = \qty{6.82}{mJ/K}$. Thể tích giảm một nửa, nên
$$ \Delta S = nR\ln\tfrac12 = -6.82 \times 0.693 = \qty{-4.73}{mJ/K} . $$
Từ đó $\Delta F = -T\,\Delta S = 293{,}15 \times 0{,}00473 = \qty{1.39}{J}$. Không khí trả lại được nhiều nhất \qty{1.39}{J}.

*Kiểm tra.* Tích $pV$ là \qty{2.0}{J}, và \qty{1.39}{J} nhỏ hơn thế một ít. Áp suất của khí tăng gấp đôi trên quãng \qty{10}{mL}. Trung bình khoảng \qty{140}{kPa} nhân với \qty{10}{mL} cho \qty{1.4}{J}. Nếu buông tay đột ngột, bạn nhận được ít hơn. Pit-tông bật ra, cọ vào thành ống, và entropy sinh ra.
:::

Hermann von Helmholtz tách năng lượng thành hai phần này vào năm 1882 [@helmholtz1882]. Ông gọi $F$ là năng lượng *tự do*, vì nó được tự do biến thành công, và gọi $TS$ là năng lượng *bị buộc*. Chữ "tự do" không có nghĩa là miễn phí. Bạn đã trả cho năng lượng tự do của ống tiêm bằng cú ấn của ngón tay cái.

## Độ dốc của $F$ nói gì

Ta biết hết về một lò xo khi biết năng lượng của nó theo chiều dài. Lực chính là độ dốc. Năng lượng Helmholtz làm điều tương tự cho chất khí.

::: derivation der:fre-df (Độ biến thiên của năng lượng Helmholtz)
Lấy một biến thiên nhỏ của $F = U - TS$. Cả hai thừa số của tích đều có thể thay đổi, nên
$$ \mathrm{d}F = \mathrm{d}U - T\,\mathrm{d}S - S\,\mathrm{d}T . $$
Thay $\mathrm{d}U = T\,\mathrm{d}S - p\,\mathrm{d}V$ từ @eq:ent-fundamental. Hai số hạng chứa $T\,\mathrm{d}S$ triệt tiêu:
$$ \mathrm{d}F = -S\,\mathrm{d}T - p\,\mathrm{d}V . $$ {#eq:fre-df}
:::

::: lean der:fre-df
Lean kiểm tra phép suy ra này dọc theo một đường bất kì mà trên đó $T$, $S$ và $V$ có đạo hàm. Nó giả thiết @eq:ent-fundamental đúng trên đường này. Bằng quy tắc đạo hàm của tích trong Mathlib, nó chỉ ra rằng đạo hàm của $U - TS$ bằng $-S$ nhân với đạo hàm của $T$, trừ đi $p$ nhân với đạo hàm của $V$.
:::

Nhiệt độ và thể tích là hai biến đi với $F$. Đó cũng là hai thứ bạn chỉnh được bằng một bể nước và một pit-tông. Thay đổi một biến và giữ biến kia, @eq:fre-df cho các độ dốc:
$$ p = -\frac{\partial F}{\partial V} \ \text{khi giữ } T , \qquad S = -\frac{\partial F}{\partial T} \ \text{khi giữ } V . $$ {#eq:fre-f-slopes}

Với $n$ mol khí lí tưởng ở nhiệt độ không đổi, @eq:ent-ideal-gas cho $F = F_1 - nRT\ln(V/V_1)$, trong đó $F_1$ là giá trị ở thể tích $V_1$. Độ dốc là $-nRT/V$, nên áp suất là $nRT/V$. Phương trình trạng thái của khí nằm sẵn trong $F$ từ đầu. @fig:fre-slope vẽ điều ấy thành hình.

::: figure fig:fre-slope {fig=t1-10-slope width=0.85}
Năng lượng Helmholtz của một mol khí lí tưởng ở \qty{298.15}{K} theo thể tích, tính từ giá trị của nó ở \qty{24.8}{L}. Các đường thẳng tiếp xúc với đường cong ở \qty{12.4}{L} và ở \qty{24.8}{L}. Độ dốc của chúng là \qty{-200}{J/L} và \qty{-100}{J/L}. Một jun trên lít bằng một kilôpascal, nên các áp suất là \qty{200}{kPa} và \qty{100}{kPa}.
:::

Như vậy, một hàm duy nhất của $T$ và $V$ chứa cả áp suất, entropy lẫn năng lượng $U = F + TS$ của một chất. @exr:fre-light dùng điều này cho một chiếc hộp chỉ chứa ánh sáng.

## Điểm thấp nhất

Bây giờ hãy để hệ tự xoay xở ở một nhiệt độ không đổi. Nó không sinh công, nên @eq:fre-work-f thành $0 \le -\Delta F$. Năng lượng Helmholtz chỉ có thể giảm:
$$ \Delta F \le 0 \quad \text{khi giữ } T \text{ và không lấy công ra.} $$ {#eq:fre-f-falls}
Khi nó đã xuống tới giá trị thấp nhất mà thành bình cho phép, không còn gì xảy ra được nữa. Đó là trạng thái cân bằng.

Với hệ không trao đổi nhiệt, quy tắc là entropy tăng. Quy tắc mới chính là nguyên lí ấy, viết cho một hệ nằm trong căn phòng. Nếu $F$ giảm mà không có công ra, entropy của hệ và căn phòng cộng lại tăng thêm $-\Delta F/T$.

Một khối nặng nằm trên một lớp đệm khí cho thấy quy tắc này hoạt động ra sao (@fig:fre-minimum). Một xilanh có tiết diện \qty{10}{cm^2} chứa \qty{0.010}{mol} khí, trong căn phòng ở \qty{298.15}{K}. Một pit-tông mang khối nặng, cả thảy \qty{2.3}{kg}, đậy kín khí. Cùng với không khí phía trên, tải này ép lên khí với áp suất $p_1 = \qty{123.9}{kPa}$. Hãy coi khí, khối nặng và không khí phía trên là một hệ, với pit-tông ở độ cao $h$.

- *Năng lượng* muốn khối nặng nằm dưới đáy. Tải càng xuống thấp thì năng lượng của nó càng ít: cứ mỗi \qty{10}{cm} bớt \qty{12.4}{J}.
- *Entropy* muốn khối nặng ở trên cao. Khí càng có nhiều chỗ thì entropy của nó càng lớn.

::: figure fig:fre-minimum {fig=t1-10-minimum width=1 interactive=fre-minimum}
Khối nặng nằm trên một lớp đệm khí. (a) Xilanh. (b) Năng lượng $U$ của tải, số hạng $-TS$ của khí, tính từ giá trị ở \qty{20}{cm}, và tổng $F$ của chúng, theo độ cao của pit-tông. Năng lượng kéo về bên trái, entropy kéo về bên phải. Tổng có điểm thấp nhất ở \qty{20}{cm}, và khối nặng nằm yên ở đó.
:::

Không bên nào được toàn ý. Tổng $F$ đi xuống từ cả hai phía và gặp nhau ở một điểm thấp nhất.

::: example ex:fre-piston (Khối nặng nằm yên ở đâu)
Tìm độ cao mà năng lượng Helmholtz ở @fig:fre-minimum thấp nhất. Sau đó tìm độ cao ấy khi căn phòng ở \qty{373.15}{K}.

*Giải.* Tải đẩy xuống với lực $p_1A = \qty{123.9}{N}$, nên năng lượng của nó là $p_1Ah$. Năng lượng của khí không phụ thuộc $h$. Khí có thể tích $Ah$, nên entropy của nó là $nR\ln h$ cộng một hằng số. Vậy
$$ F = p_1Ah - nRT\ln h + \text{hằng số} , \qquad \frac{\partial F}{\partial h} = p_1A - \frac{nRT}{h} . $$
Độ dốc bằng không khi $h = nRT/(p_1A)$. Trong căn phòng mát, nó bằng $0{,}010 \times 8{,}314 \times 298{,}15/123{,}9 = \qty{0.200}{m}$. Ở \qty{373.15}{K} nó là \qty{0.250}{m}.

*Kiểm tra.* Ở điểm thấp nhất, $nRT/h = p_1A$. Chia cả hai vế cho tiết diện $A$. Vế trái thành $nRT/V$, áp suất của khí, còn vế phải thành áp suất của tải. Vậy cực tiểu của $F$ chính là sự cân bằng lực mà bạn hẳn đã viết ra ngay từ đầu.
:::

Người ta hay nói rằng mọi vật tìm về trạng thái có năng lượng nhỏ nhất. Đúng là viên bi lăn xuống đáy bát. Nhưng nếu quy tắc chỉ có thế thì khối nặng đã nằm dưới đáy xilanh, và không khí trong phòng bạn cũng nằm bẹp trên sàn. Trong căn phòng có nhiệt độ không đổi, trạng thái thắng cuộc là trạng thái có $F = U - TS$ nhỏ nhất, một sự dung hoà giữa năng lượng ít và entropy nhiều. Nhiệt độ định giá cho cuộc trao đổi ấy. Khi trời lạnh, số hạng $TS$ chẳng đáng bao nhiêu và năng lượng thắng: hơi đọng thành nước, nước đông thành đá. Khi nóng thì entropy thắng, và mọi thứ tan ra, sôi lên, toả đi.

::: check chk:fre-helmholtz
1. Một khối khí ở nhiệt độ không đổi \qty{300}{K} nhận từ từ \qty{600}{J} nhiệt lượng, và năng lượng của nó giữ nguyên. Tìm $\Delta S$ và $\Delta F$.
2. Năng lượng Helmholtz của một hệ giảm \qty{40}{J} ở nhiệt độ không đổi, và có \qty{25}{J} công ra. Có thể như thế không? Quá trình có thuận nghịch không?
3. $F$ của một chất khí là $-C\,T\ln V$ cộng một số hạng chỉ chứa $T$, với $C$ là hằng số. Tìm áp suất.
4. Khối nặng ở @fig:fre-minimum được giữ ở \qty{30}{cm} rồi thả ra. Cuối cùng nó lại nằm yên. Phần $F$ mất đi thì đi đâu?
5. Bạn đun nóng khí ở @fig:fre-slope và giữ thể tích của nó. $F$ tăng hay giảm?
:::
