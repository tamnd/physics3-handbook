---
title: "Entropy là hàm trạng thái"
source: content/T1-thermal-physics/08-entropy/02-ent-state-function.md
source_hash: "5ce4d108"
translator: agent
reviewed_by: ""
---

Hai người bạn cùng leo lên một ngôi chùa trên đồi. Một người đi theo bậc đá dốc đứng, người kia theo con đường vòng quanh núi. Lên tới nơi, đôi chân mỗi người kể một chuyện khác, nhưng cả hai đã lên cao thêm như nhau. Quãng đường phụ thuộc vào lối đi, còn độ cao thì không. Nhiệt lượng giống quãng đường: khí có thể đi từ trạng thái này sang trạng thái kia với nhiều nhiệt lượng hay với ít. Mục này đi tìm đại lượng đóng vai độ cao.

## Hai đường đi của một khối khí

Lấy \qty{0.10}{mol} không khí ở \qty{300}{K} trong \qty{2.5}{L}, trạng thái A. Ta muốn đưa nó tới \qty{450}{K} trong \qty{5.0}{L}, trạng thái B, và ta đi thật chậm, không ma sát. @fig:ent-two-paths vẽ hai cách đi.

- *Đường 1* cho khí nở ra ở \qty{300}{K} trước, rồi đun nóng nó ở thể tích không đổi.
- *Đường 2* đun nóng khí ở thể tích không đổi trước, rồi cho nó nở ra ở \qty{450}{K}.

Đi đường nào thì bước đun nóng cũng cần $C_V\,\Delta T = 2{,}0785 \times 150 = \qty{311.8}{J}$. Bước nở ra tốn nhiều hơn trên đường 2, vì khí nóng hơn đẩy mạnh hơn. Theo @eq:hwk-isothermal-work, bước này cần $nRT\ln 2$, tức \qty{172.9}{J} ở \qty{300}{K} và \qty{259.3}{J} ở \qty{450}{K}. Vậy khí nhận \qty{484.7}{J} trên đường 1 và \qty{571.1}{J} trên đường 2. Đúng như ta chờ đợi, nhiệt lượng phụ thuộc vào đường đi.

Bây giờ chia mỗi phần nhiệt nhỏ cho nhiệt độ lúc nó đi vào, rồi cộng lại. Trong bước nở ra, nhiệt độ không đổi, nên thương số là $nR\ln 2$ trên cả hai đường, không còn chữ $T$ nào trong đó. Trong bước đun nóng, $\delta Q = C_V\,\mathrm{d}T$, và
$$ \int_{\qty{300}{K}}^{\qty{450}{K}} \frac{C_V\,\mathrm{d}T}{T} = C_V \ln\frac{450}{300} = \qty{0.843}{J/K} , $$
cũng giống nhau trên cả hai đường. Với $nR\ln 2 = \qty{0.576}{J/K}$, tổng bằng \qty{1.419}{J/K} cho đường 1 và cho cả đường 2. Hai nhiệt lượng chênh nhau \qty{86}{J}, còn hai tổng không chênh nhau chút nào.

::: figure fig:ent-two-paths {fig=t1-08-two-paths width=1}
Hai đường đi thuận nghịch từ A tới B của \qty{0.10}{mol} không khí. (a) Đường 1 (nét liền) nở ra ở \qty{300}{K} rồi nóng lên. Đường 2 (nét đứt) nóng lên rồi nở ra ở \qty{450}{K}. (b) Nhiệt lượng khí nhận vào trên mỗi đường. (c) Tổng của $\delta Q/T$ trên mỗi đường. Phần đậm của mỗi thanh là của bước đun nóng, phần nhạt là của bước nở ra.
:::

## Vì sao tổng này quên đường đi

Đó mới là một khối khí và hai đường đi. Bất đẳng thức Clausius cho thấy điều ấy đúng với mọi hệ và với mọi cặp đường thuận nghịch.

::: derivation der:ent-state-function (Tổng không phụ thuộc vào đường đi)
Cho một hệ đi từ A tới B theo đường thuận nghịch 1, rồi trở về từ B tới A theo đường thuận nghịch 2 chạy ngược. Cả hai ghép lại thành một chu trình thuận nghịch, nên @eq:ent-clausius xảy ra dấu bằng:
$$ \int_{\mathrm{A},\,1}^{\mathrm{B}} \frac{\delta Q}{T} + \int_{\mathrm{B},\,2}^{\mathrm{A}} \frac{\delta Q}{T} = 0 . $$
Trên đường thuận nghịch, mỗi phần nhiệt nhỏ đổi dấu khi đường ấy chạy ngược. Vậy tích phân thứ hai bằng trừ tích phân từ A tới B theo đường 2, và
$$ \int_{\mathrm{A},\,1}^{\mathrm{B}} \frac{\delta Q}{T} = \int_{\mathrm{A},\,2}^{\mathrm{B}} \frac{\delta Q}{T} . $$
Đường 1 và đường 2 là hai đường thuận nghịch bất kì. Vậy tích phân có cùng một giá trị trên mọi đường như thế, và giá trị ấy chỉ do A và B quyết định.
:::

::: lean der:ent-state-function
Lean kiểm tra phần lô-gic của phép suy ra này cho một tập bất kì các trạng thái và các đường thuận nghịch. Nó giả thiết rằng đi ngược một đường thì tổng đổi dấu, và tổng theo một chu trình thuận nghịch bằng không. Khi đó tổng các $\delta Q/T$ như nhau trên hai đường thuận nghịch bất kì nối hai trạng thái.
:::

Một đại lượng mà độ biến thiên chỉ phụ thuộc vào hai trạng thái đầu và cuối thì gọi là hàm trạng thái. Nội năng là hàm trạng thái đầu tiên ta gặp, ở @sec:hwk-first-law. Đây là hàm thứ hai.

::: definition def:ent-entropy (Entropy)
**Entropy** $S$ của một hệ là hàm trạng thái có độ biến thiên nhỏ bằng
$$ \mathrm{d}S = \frac{\delta Q_\mathrm{rev}}{T} , $$ {#eq:ent-definition}
trong đó $\delta Q_\mathrm{rev}$ là nhiệt lượng hệ nhận vào trên một đường đi thuận nghịch, ở nhiệt độ $T$. Giữa hai trạng thái cân bằng A và B,
$$ S_\mathrm{B} - S_\mathrm{A} = \int_\mathrm{A}^\mathrm{B} \frac{\delta Q_\mathrm{rev}}{T} . $$ {#eq:ent-change}
Entropy đo bằng \unit{J/K}. Entropy của một vật gồm nhiều phần bằng tổng entropy của các phần.
:::

Clausius đặt cho nó cái tên này năm 1865. Ông lấy từ tiếng Hi Lạp chỉ sự biến đổi, và cố ý làm nó nghe giống từ *energy* (năng lượng), vì ông coi hai đại lượng này là họ hàng gần [@clausius1865]. Định nghĩa chỉ cho biết các độ biến thiên của entropy, như @eq:ent-change cho thấy. Với cả chương này, chừng đó là đủ.

Chữ *thuận nghịch* trong định nghĩa cần được để ý. Một quá trình thật từ A tới B có thể dữ dội đến đâu tuỳ thích, entropy vẫn thay đổi một lượng $S_\mathrm{B} - S_\mathrm{A}$. Nhưng bạn không thể tìm độ biến thiên ấy từ nhiệt lượng của quá trình thật. Bạn phải nghĩ ra một đường thuận nghịch nào đó giữa đúng hai trạng thái ấy, rồi lấy tích phân dọc theo nó. Đường nào cũng được, nên hãy chọn đường dễ nhất.

## Một jun trên kelvin là nhiều hay ít?

Một người ngồi yên tỏa khoảng \qty{100}{W} nhiệt vào phòng. Phòng ở \qty{293}{K}, nên mỗi giây entropy của phòng tăng $100/293 = \qty{0.34}{J/K}$. Viên nước đá ở @fig:ent-opening nhận thêm \qty{33.9}{J/K} khi tan ra và ấm lên. Người ấy phải ngồi khoảng 100 giây mới cho căn phòng được chừng đó.

Phép chia cho $T$ nói rằng cùng một jun có giá trị hơn khi nó vào một vật lạnh. Một jun làm entropy của căn phòng ở \qty{293}{K} tăng \qty{3.4}{mJ/K}. Với hơi nước ở \qty{820}{K}, nó chỉ làm tăng \qty{1.2}{mJ/K}. Chỉ nhờ có thế mà viên đá tan trong cốc nước.

## Nguyên lí thứ nhất viết bằng entropy

Với những bước nhỏ, nguyên lí thứ nhất là $\mathrm{d}U = \delta Q + \delta W$. Trên đường đi thuận nghịch của một khối khí, cả hai số hạng bên phải đều có dạng đơn giản. Nhiệt lượng là $\delta Q = T\,\mathrm{d}S$, theo @eq:ent-definition. Công khí nhận là $\delta W = -p\,\mathrm{d}V$, theo @eq:hwk-work. Vậy
$$ \mathrm{d}U = T\,\mathrm{d}S - p\,\mathrm{d}V . $$ {#eq:ent-fundamental}

Hãy xem trong phương trình này có những gì. Mọi chữ trong đó đều là tính chất của trạng thái: $U$, $T$, $S$, $p$ và $V$. Nhiệt lượng và công, vốn phụ thuộc vào đường đi, đã biến mất. Vì thế @eq:ent-fundamental đúng cho mọi bước nhỏ từ một trạng thái cân bằng sang một trạng thái cân bằng khác, dù thuận nghịch hay không. Nó đúng cho hệ gồm một chất với lượng không đổi, và chỉ chịu công của áp suất. Các chương sau dựa trên nó, và người ta thường gọi nó là *hệ thức cơ bản* của nhiệt động lực học.

Nó còn cho nhiệt độ một ý nghĩa mới. Ở thể tích không đổi, $\mathrm{d}U = T\,\mathrm{d}S$, nên $T$ là năng lượng mà vật cần cho mỗi đơn vị entropy nó nhận thêm. Vật nóng đòi giá cao, nhiều jun cho một jun trên kelvin, còn vật lạnh thì bán rẻ. Khi hai vật chạm nhau, vật nóng cho đi năng lượng mà mất ít entropy, còn vật lạnh nhận cùng năng lượng ấy mà được nhiều entropy hơn.

::: example ex:ent-stir (Có entropy mà không có nhiệt)
Một bánh guồng như của Joule thực hiện công \qty{500}{J} lên \qty{1.0}{kg} nước ở \qty{20}{°C}, trong một bình không cho nhiệt đi qua. Entropy của nước thay đổi bao nhiêu?

*Giải.* Không có nhiệt đi vào nước, nên ta dễ trả lời là không đổi. Nhưng khuấy không phải quá trình thuận nghịch: chưa ai thấy nước ấm tự làm quay bánh guồng rồi nguội đi. Hãy tìm một đường thuận nghịch giữa đúng hai trạng thái ấy. Nước cũng có thể nhận \qty{500}{J} dưới dạng nhiệt, thật chậm, từ một vật chỉ ấm hơn nó một chút. Nó chỉ ấm lên $500/4186 = \qty{0.12}{K}$, nên nhiệt độ suốt quá trình là \qty{293}{K}, và
$$ \Delta S = \frac{\qty{500}{J}}{\qty{293}{K}} = \qty{1.71}{J/K} . $$

*Kiểm tra.* @eq:ent-fundamental cho ngay kết quả ấy. Thể tích không đổi, nên $\mathrm{d}S = \mathrm{d}U/T$, và năng lượng của nước tăng \qty{500}{J}, dù nó vào bằng lối nào. Nhiệt lượng bằng không mà entropy vẫn tăng, vậy $\delta Q/T$ của quá trình thật không phải là độ biến thiên entropy.
:::

::: check chk:ent-state-function
1. Một khối khí đi từ A tới B theo một đường thuận nghịch và nhận \qty{600}{J}, tất cả ở \qty{300}{K}. Nó cũng có thể đi từ A tới B theo một đường thuận nghịch mà chỉ nhận nhiệt ở \qty{400}{K}. Khi đó nó nhận bao nhiêu nhiệt lượng?
2. Một khối khí đi hết một chu trình không thuận nghịch và trở về trạng thái đầu. Entropy của nó thay đổi bao nhiêu?
3. Tách trà trên bàn có giá trị xác định của đại lượng nào: nhiệt lượng, entropy hay công?
4. Một lít nước ở \qty{20}{°C} có entropy $S$ tính từ một trạng thái mốc. Entropy của ba lít nước như thế là bao nhiêu?
5. Một khối khí giãn đoạn nhiệt thuận nghịch. Entropy của nó ra sao, và @eq:ent-fundamental nói gì về năng lượng của nó?
:::
