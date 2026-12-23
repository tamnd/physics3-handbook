---
title: "Dạng Carathéodory"
source: content/T1-thermal-physics/08-entropy/05-ent-caratheodory.md
source_hash: "f76c9b5d"
translator: agent
reviewed_by: ""
---

Đổ nước mát vào một bình giữ nhiệt tốt, đậy kín rồi lắc thật mạnh trong mười phút. Nước ấm lên một chút, vài phần mười kelvin. Bây giờ hãy thử lắc cho nước lạnh đi. Bạn có thể lắc nhẹ, lắc nhanh hay lắc ngược bình, đều không được. Khi đường của nhiệt đã bị chặn, có những trạng thái từ đây tới được, và có những trạng thái không tới được. Có thể kể nguyên lí thứ hai như một câu chuyện về hai loại trạng thái ấy, mà không cần tới một động cơ nào.

## Bình kín tới được những đâu

Chất khí trong một xilanh cách nhiệt kín có hai chỗ để ta tác động. Bạn có thể dịch pit-tông, và có thể khuấy. Lấy \qty{0.10}{mol} không khí ở @fig:ent-two-paths tại trạng thái A, ở \qty{300}{K} trong \qty{2.5}{L}, rồi xem hai cách ấy đưa ta đi được bao xa (@fig:ent-reach).

- Kéo pit-tông ra từ từ. Khí đi xuống dọc theo đường đoạn nhiệt, tới \qty{227}{K} ở \qty{5.0}{L}. Đẩy vào thì nó về lại A.
- Khuấy ở thể tích không đổi. Khí nóng lên.
- Để khí ùa sang một khoảng rộng hơn. Thể tích tăng còn nhiệt độ giữ nguyên.

::: figure fig:ent-reach {fig=t1-08-reach width=0.85}
Những trạng thái mà không khí tới được từ A khi không có nhiệt đi qua vách. Đường cong đậm là đường đoạn nhiệt qua A. Ở phía tô màu, entropy lớn hơn ở A, và mọi trạng thái ở đó đều tới được. Ba trạng thái đánh dấu bằng vòng tròn rỗng thuộc về @ex:ent-reach.
:::

Dù phối hợp ba cách này ra sao, ta cũng chỉ tới được đường đoạn nhiệt hoặc phía tô màu của @fig:ent-reach. Ở phía bên kia, @eq:ent-ideal-gas cho entropy nhỏ hơn ở A. Không có đường nào dẫn tới đó, vì quá trình không trao đổi nhiệt không thể làm entropy giảm.

::: example ex:ent-reach (Khí tới được những trạng thái nào?)
Không khí bắt đầu ở trạng thái A, và không có nhiệt đi qua vách. Nó có tới được (a) \qty{250}{K} trong \qty{5.0}{L}, (b) \qty{220}{K} trong \qty{5.0}{L}, (c) \qty{290}{K} trong \qty{2.5}{L} không?

*Giải.* Dùng @eq:ent-ideal-gas với $C_V = \qty{2.0785}{J/K}$ và $nR = \qty{0.8314}{J/K}$. Phần do thể tích là $0{,}8314\ln 2 = \qty{0.576}{J/K}$ ở (a) và (b), và bằng không ở (c).

- (a) $\Delta S = 2{,}0785\ln(250/300) + 0{,}576 = \qty{+0.197}{J/K}$. Tới được. Kéo pit-tông từ từ tới \qty{5.0}{L}, ở đó khí có \qty{227.4}{K}. Sau đó khuấy cho tới \qty{250}{K}, tốn công $2{,}0785 \times 22{,}6 = \qty{47}{J}$.
- (b) $\Delta S = 2{,}0785\ln(220/300) + 0{,}576 = \qty{-0.068}{J/K}$. Không tới được.
- (c) $\Delta S = 2{,}0785\ln(290/300) = \qty{-0.070}{J/K}$. Không tới được.

*Kiểm tra.* Ở \qty{5.0}{L}, nhiệt độ thấp nhất khí có thể có là \qty{227.4}{K}, ngay trên đường đoạn nhiệt. Trạng thái (a) nằm trên mức này, còn trạng thái (b) nằm dưới.
:::

Trạng thái (c) gợi ra một điều tổng quát. Nó chỉ thấp hơn A có \qty{10}{K}. Trạng thái thấp hơn \qty{1}{K} cũng không tới được, thấp hơn một phần nghìn kelvin cũng không. Những trạng thái đóng lại với ta không ở đâu xa. Chúng bắt đầu ngay bên cạnh.

::: law law:ent-caratheodory (Nguyên lí Carathéodory)
Ở gần bất kì trạng thái cân bằng nào của một hệ, gần tới đâu tuỳ ý, luôn có những trạng thái mà từ đó hệ không thể tới được bằng một quá trình không trao đổi nhiệt.
:::

Constantin Carathéodory, một nhà toán học sinh ở Berlin trong một gia đình Hi Lạp, công bố dạng này năm 1909 [@caratheodory1909]. Nó được gọi là **nguyên lí Carathéodory**. Nó không nói tới chu trình, động cơ hay nguồn nhiệt nào. Nó chỉ hỏi một hệ làm được gì sau những bức vách không cho nhiệt đi qua.

## Vì sao trong nhiệt lượng có một hàm ẩn

Làm sao một câu khiêm tốn như thế lại dẫn tới entropy? Con đường đi qua một câu hỏi của giải tích. Nhiệt lượng nhỏ trên một đường thuận nghịch của khí lí tưởng là
$$ \delta Q_\mathrm{rev} = C_V\,\mathrm{d}T + \frac{nRT}{V}\,\mathrm{d}V . $$ {#eq:ent-heat-form}
Nó có phải là độ biến thiên nhỏ của một hàm nào đó của $T$ và $V$ không? Nếu phải, hai hệ số sẽ qua được một phép thử. Đạo hàm của hệ số thứ nhất theo $V$ phải bằng đạo hàm của hệ số thứ hai theo $T$, vì thứ tự lấy hai đạo hàm riêng không quan trọng. Đạo hàm thứ nhất bằng không, đạo hàm thứ hai là $nR/V$. Phép thử không qua, và đây lại chính là điều ta đã biết: chất khí không chứa một lượng nhiệt xác định nào cả.

Bây giờ chia cả biểu thức cho $T$:
$$ \frac{\delta Q_\mathrm{rev}}{T} = \frac{C_V}{T}\,\mathrm{d}T + \frac{nR}{V}\,\mathrm{d}V . $$
Đạo hàm của $C_V/T$ theo $V$ bằng không, và đạo hàm của $nR/V$ theo $T$ cũng bằng không. Phép thử đã qua, và hàm ấy là entropy ở @eq:ent-ideal-gas. Một thừa số biến biểu thức như thế thành độ biến thiên của một hàm gọi là **thừa số tích phân** (math3:N2). Với nhiệt lượng, nó là $1/T$.

Với hai biến thì điều này không có gì lạ, vì khi đó bao giờ cũng có một thừa số tích phân. Điều lạ bắt đầu từ ba biến. Hãy nghĩ tới chiếc ô tô đứng cạnh một chỗ trống giữa hàng xe đang đỗ. Vị trí của xe cần ba con số: hai số cho chỗ đứng, một số cho hướng của xe. Bánh xe không cho nó trượt ngang. Vậy mà bạn vẫn đưa được xe vào chỗ trống (@fig:ent-parking). Hãy tiến thẳng lên, tới bên cạnh chiếc xe phía trước. Rồi lùi lại theo một đường hình chữ S thoai thoải, đánh lái sang một bên rồi sang bên kia. Hướng bị cấm không khoá mất một chỗ nào cả. Với một luật như luật của bánh xe, không có thừa số tích phân nào.

::: figure fig:ent-parking {fig=t1-08-parking width=1}
Hai luật cấm một hướng. (a) Ô tô không trượt ngang được. Nhưng một lần tiến thẳng (1 đến 2) và một lần lùi theo hình chữ S (2 đến 3) vẫn đưa nó vào chỗ ngay bên cạnh chỗ đầu. Mọi chỗ ở gần đều tới được. (b) Một hệ không trao đổi nhiệt, đi theo đường thuận nghịch, chỉ ở trên mặt đi qua trạng thái của nó, nơi $S$ không đổi. Những chỗ ngay sát mặt ấy, như điểm rỗng, thì không tới được.
:::

Nhiệt lượng không giống bánh xe ô tô. Nếu giống, thì những bước nhỏ thuận nghịch không trao đổi nhiệt sẽ dẫn từ mọi trạng thái tới mọi trạng thái ở gần, và nguyên lí Carathéodory nói rằng không phải thế. Phần đóng góp của Carathéodory là một định lí đi theo chiều ngược lại. Nếu ở gần mọi trạng thái đều có những trạng thái không tới được, thì $\delta Q_\mathrm{rev}$ có một thừa số tích phân ở quanh mỗi trạng thái, dù hệ có bao nhiêu biến. Vậy các trạng thái xếp thành từng lớp, lớp này trên lớp kia. Một quá trình thuận nghịch không trao đổi nhiệt ở yên trong lớp của nó, và entropy là con số phân biệt các lớp. Bằng cách cho hai hệ tiếp xúc với nhau, ông còn chỉ ra rằng một thừa số dùng được cho mọi vật và chỉ phụ thuộc vào nhiệt độ. Nó là nghịch đảo của nhiệt độ nhiệt động lực học.

## Hai con đường tới một nguyên lí

Kelvin và Clausius bắt đầu từ máy móc, và entropy đến ở cuối một lập luận dài. Carathéodory bắt đầu từ các trạng thái và một định lí hình học. Con đường của ông cho thấy phần nào của nguyên lí thứ hai là toán học, phần nào là kinh nghiệm. Phần kinh nghiệm thật nhỏ: ở gần mọi trạng thái đều có một trạng thái không tới được.

Nguyên lí của ông còn để ngỏ một điều. Nó nói rằng có những trạng thái bị đóng lại, nhưng không nói chúng nằm về phía nào. Muốn biết entropy tăng chứ không giảm, ta phải nhìn thiên nhiên thêm một lần nữa. Một tách nước được khuấy là đủ, vì khuấy làm nước ấm lên chứ không bao giờ làm nước lạnh đi.

::: check chk:ent-caratheodory
1. Không khí ở \qty{300}{K} trong \qty{2.5}{L} nằm sau những bức vách không cho nhiệt đi qua. Nó có tới được \qty{300}{K} trong \qty{2.0}{L} không? Hãy dùng entropy.
2. Nêu hai cách khác nhau để đi từ trạng thái A ở @fig:ent-reach tới \qty{300}{K} trong \qty{5.0}{L} mà không trao đổi nhiệt.
3. $y\,\mathrm{d}x - x\,\mathrm{d}y$ có phải là độ biến thiên của một hàm của $x$ và $y$ không? Chia nó cho $y^2$ thì sao?
4. Vách không còn cách nhiệt nữa, và nhiệt đi qua được. Khi đó khí tới được những trạng thái nào?
:::
