---
title: Nhiệt dung
source: content/T1-thermal-physics/04-heat-capacity-and-latent-heat/01-cal-heat-capacity.md
source_hash: "c36b8c63"
translator: agent
reviewed_by: ""
---

Vì sao một lít nước trên bếp phải mất vài phút mới ấm lên, trong khi cái nồi rỗng chỉ cần vài giây? Mỗi giây ngọn lửa cho cả hai cùng một nhiệt lượng. Chúng khác nhau ở nhiệt lượng mà mỗi thứ cần để nóng thêm một kelvin. Mục này đặt tên cho đại lượng đó và so sánh nó giữa các vật liệu quen thuộc.

## Nhiệt lượng cho mỗi kelvin

Truyền cho một vật nhiệt lượng nhỏ $\delta Q$ và để nhiệt độ của nó tăng thêm $\mathrm{d}T$. Ta viết $\delta Q$ chứ không viết $\mathrm{d}Q$, vì nhiệt lượng không phải thứ mà vật chứa trong mình (@sec:hwk-heat-and-work). Tỉ số của hai đại lượng cho biết vật khó làm nóng đến mức nào.

::: definition def:cal-heat-capacity (Nhiệt dung)
**Nhiệt dung** $C$ của một vật là nhiệt lượng mà vật nhận vào cho mỗi kelvin nhiệt độ của nó tăng thêm,
$$ C = \frac{\delta Q}{\mathrm{d}T} . $$ {#eq:cal-heat-capacity}
Đơn vị của nó là jun trên kelvin.
:::

Nhiệt lượng phụ thuộc vào quá trình, nên $C$ phụ thuộc vào những gì khác xảy ra trong lúc vật nóng lên. Chất rắn hay chất lỏng ở áp suất khí quyển hầu như không đổi thể tích. Khi đó công thực hiện lên nó rất nhỏ, và gần như toàn bộ nhiệt lượng đi vào nội năng. Chất khí thì khác, và @sec:cal-cp-cv sẽ cho nó hai nhiệt dung. Cho đến lúc đó ta chỉ xét chất rắn và chất lỏng, và $C$ có một giá trị.

Một bồn tắm đầy nước có nhiệt dung lớn, còn một thìa cũng nước ấy có nhiệt dung nhỏ. Nhiệt dung là của một vật. Muốn nói về một chất, ta chia cho khối lượng.

::: definition def:cal-specific-heat-capacity (Nhiệt dung riêng)
**Nhiệt dung riêng** $c$ của một chất là nhiệt dung của một vật làm bằng chất đó chia cho khối lượng của vật, $c = C/m$. Đơn vị của nó là \unit{J/(kg.K)}. Khi $c$ không đổi, một vật khối lượng $m$ nhận nhiệt lượng $Q$ thì nóng thêm $\Delta T$, với
$$ Q = m c \,\Delta T . $$ {#eq:cal-specific}
:::

Với phần lớn các chất, $c$ thay đổi ít trong khoảng vài chục kelvin. Nước lỏng ở áp suất khí quyển có $c$ nằm giữa \qty{4179}{J/(kg.K)} và \qty{4219}{J/(kg.K)} từ \qty{0}{°C} đến \qty{95}{°C} [@lemmon2026]. Độ chênh đó là \qty{1}{\%}. Sách này dùng $c = \qty{4186}{J/(kg.K)}$ cho nước, như Chương 3. Các bảng số cho \qty{4188}{J/(kg.K)} ở \qty{15}{°C} và \qty{4184}{J/(kg.K)} ở \qty{20}{°C}, nên 4186 là giá trị ở gần \qty{17}{°C}.

Các nhà hoá học thường đếm lượng chất theo mol. Khi đó nhiệt dung của một mol là thước đo tự nhiên.

::: definition def:cal-molar-heat-capacity (Nhiệt dung mol)
**Nhiệt dung mol** $C_\mathrm{m}$ của một chất là nhiệt dung của một vật làm bằng chất đó chia cho lượng chất của vật, $C_\mathrm{m} = C/n$. Đơn vị của nó là \unit{J/(mol.K)}. Với khối lượng mol $M$ tính bằng kilôgam trên mol,
$$ C_\mathrm{m} = M c . $$ {#eq:cal-molar}
:::

## Nước nổi bật

@fig:cal-materials cho $c$ của mười hai chất ở gần nhiệt độ phòng. Nước đứng đầu, bỏ xa các chất khác. Tính trên mỗi kilôgam, nước cần nhiệt lượng gần gấp đôi gỗ sồi, gần gấp năm lần nhôm và gấp mười một lần đồng. Vì thế lít nước trong nồi mới lâu nóng như vậy. Nhiệt dung lớn không làm vật nóng hơn. Nhiệt dung cho biết đổi nhiệt độ thì tốn bao nhiêu nhiệt lượng, còn nhiệt độ cho biết nhiệt truyền theo chiều nào.

::: figure fig:cal-materials {fig=t1-04-materials width=1}
Nhiệt dung riêng của mười hai chất ở gần \qty{25}{°C}. Số liệu của các kim loại lấy từ bảng JANAF [@chase1998], của nước từ bảng NIST [@lemmon2026]. Các chất còn lại lấy giá trị điển hình từ bảng số kĩ thuật [@bergman2011]. Không khí được lấy ở áp suất không đổi.
:::

Có hai nguyên nhân cùng tác động. Thứ nhất, nước gồm những phân tử nhẹ, khối lượng mol \qty{18.0}{g/mol}. Một kilôgam nước chứa \qty{55.5}{mol} phân tử, còn một kilôgam đồng chỉ chứa \qty{15.7}{mol} nguyên tử. Mỗi hạt có thể nhận một phần nhiệt lượng, nên càng nhiều hạt thì càng nhận nhiều nhiệt.

Thứ hai, mỗi phân tử nước nhận nhiều hơn hẳn một nguyên tử kim loại. Theo @eq:cal-molar, nước có $C_\mathrm{m} = 0{,}018015 \times 4181 = \qty{75.3}{J/(mol.K)}$, khoảng $9R$. Các kim loại trong hình có gần $3R = \qty{24.9}{J/(mol.K)}$ cho mỗi nguyên tử. @sec:cal-dulong-petit giải thích giá trị $3R$ này và kiểm tra nó. Trong nước lỏng, các phân tử cạnh nhau liên kết với nhau bằng liên kết hiđrô. Khi nước nóng lên, một số liên kết này giãn ra và đứt, và việc đó tốn năng lượng. Nước đá giữ chính những phân tử ấy trong một mạng tinh thể cứng. Nhiệt dung mol của nó là $0{,}018 \times 2100 = \qty{38}{J/(mol.K)}$, bằng một nửa của nước lỏng.

Hai nguyên nhân có thể kéo theo hai hướng khác nhau. Tính trên mỗi kilôgam, nhôm cần nhiệt lượng gấp bảy lần chì, $897/129{,}5 = 6{,}9$. Tính trên mỗi mol nguyên tử, hai kim loại cần gần như bằng nhau: \qty{24.2}{J/(mol.K)} với nhôm và \qty{26.8}{J/(mol.K)} với chì. Nguyên tử chì nặng hơn, nên một kilôgam chì chứa ít nguyên tử hơn.

::: example ex:cal-bath (Làm nóng nước trong bồn tắm)
Một bồn tắm chứa \qty{150}{L} nước \qty{15}{°C} lấy thẳng từ vòi. Tìm nhiệt lượng cần để làm nó nóng tới \qty{40}{°C}. Một bình đun công suất \qty{10}{kW} cần bao lâu?

*Giải.* Một lít nước có khối lượng \qty{1.0}{kg}, nên $m = \qty{150}{kg}$. Theo @eq:cal-specific,
$$ Q = m c \,\Delta T = \qty{150}{kg} \times \qty{4186}{J/(kg.K)} \times \qty{25}{K} = \qty{15.7}{MJ} . $$
Một kilôoát giờ bằng \qty{3.6}{MJ}, nên nhiệt lượng này là \qty{4.36}{kW.h}. Mỗi giây bình đun cho \qty{10}{kJ}, nên nó cần $\qty{15.7}{MJ}/\qty{10}{kW} = \qty{1570}{s}$, tức \qty{26}{min}.

*Kiểm tra.* Làm tròn $c$ thành \qty{4}{kJ/(kg.K)}. Khi đó $150 \times 25 \times 4$ kilôjun là \qty{15}{MJ}, gần với đáp số. Bình nóng lạnh trong nhà có công suất cỡ này, và quả thật phải mất khoảng nửa giờ mới có một bồn nước nóng.
:::

::: check chk:cal-heat-capacity
1. Cần bao nhiêu nhiệt lượng để làm nóng \qty{2.0}{kg} nước từ \qty{20}{°C} lên \qty{70}{°C}?
2. Một cái chảo đồng \qty{1.2}{kg} nhận \qty{23}{kJ} nhiệt lượng. Nhiệt độ của nó tăng thêm bao nhiêu?
3. Tìm nhiệt dung mol của nhôm từ $c = \qty{897}{J/(kg.K)}$ và $M = \qty{26.98}{g/mol}$. So sánh với $3R$.
4. Một cốc trà \qty{0.25}{kg} ở \qty{80}{°C} và một bồn tắm chứa \qty{150}{kg} nước ở \qty{40}{°C} đặt trong phòng ở \qty{20}{°C}. Vật nào nóng hơn? Vật nào truyền cho phòng nhiều nhiệt lượng hơn khi nguội về \qty{20}{°C}?
:::
