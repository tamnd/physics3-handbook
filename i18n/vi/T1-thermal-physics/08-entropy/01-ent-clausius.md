---
title: "Bất đẳng thức Clausius"
source: content/T1-thermal-physics/08-entropy/01-ent-clausius.md
source_hash: "50cbd090"
translator: agent
reviewed_by: ""
---

Có loại tủ lạnh đi cắm trại không có động cơ, cũng không có máy nén. Bạn châm một ngọn lửa ga nhỏ ở phía sau, và trong hộp lạnh đi. Nhờ lửa mà hộp lạnh: nghe như trò ảo thuật. Chiếc tủ này làm việc với ba nhiệt độ: của ngọn lửa, của hộp và của không khí. Định lí Carnot chỉ nói về hai nhiệt độ, nên nó không cho biết con số nhà sản xuất đưa ra có thật hay không. Mục này tìm một quy tắc dùng được cho bao nhiêu nhiệt độ cũng được.

## Thử một tổng trên ba động cơ

Hãy bắt đầu với những động cơ chạy giữa hai nguồn nhiệt, vì ở đó ta đã biết câu trả lời. Với mỗi động cơ, lấy nhiệt lượng nhận vào chia cho nhiệt độ của nguồn nóng. Rồi lấy nhiệt lượng nhả ra chia cho nhiệt độ của nguồn lạnh. @fig:ent-three-engines vẽ hai thương số ấy cho ba động cơ.

- Chu trình Carnot ở @fig:eng-carnot-pv nhận \qty{277}{J} ở \qty{500}{K} và nhả \qty{166}{J} ở \qty{300}{K}. Hai thương số là $277/500 = \qty{0.55}{J/K}$ và $166/300 = \qty{0.55}{J/K}$. Chúng bằng nhau, đúng như @eq:eng-carnot-ratio.
- Một nhà máy điện than biến 0,34 nhiệt lượng của nó thành công, giữa hơi nước ở \qty{820}{K} và dòng sông ở \qty{290}{K}. Cứ \qty{1000}{J} đi vào thì \qty{660}{J} đi ra. Hai thương số là $1000/820 = \qty{1.22}{J/K}$ và $660/290 = \qty{2.28}{J/K}$.
- Một nhà phát minh khoe động cơ của mình nhận \qty{1000}{J} ở \qty{400}{K} mà chỉ nhả \qty{600}{J} ở \qty{300}{K}. Hai thương số là \qty{2.50}{J/K} và \qty{2.00}{J/K}.

::: figure fig:ent-three-engines {fig=t1-08-three-engines width=1}
Nhiệt lượng chia cho nhiệt độ ở ba động cơ, tính bằng jun trên kelvin. Trong mỗi cặp, thanh bên trái là nhiệt lượng nhận vào chia cho nhiệt độ nguồn nóng. Thanh bên phải là nhiệt lượng nhả ra chia cho nhiệt độ nguồn lạnh. (a) Chu trình Carnot. (b) Nhà máy điện than, tính cho mỗi \qty{1000}{J} nhận vào. (c) Động cơ mà nhà phát minh khoe.
:::

Trước khi đọc tiếp, hãy đoán xem quy tắc nào phân loại được ba động cơ. Ở động cơ tốt nhất có thể có, vào bao nhiêu ra bấy nhiêu. Ở nhà máy thật, ra nhiều hơn vào. Động cơ của nhà phát minh thì ra ít hơn vào, và giới hạn Carnot cấm điều đó: giữa \qty{400}{K} và \qty{300}{K}, không động cơ nào có hiệu suất trên 0,25, mà ở đây người ta khoe 0,40.

Bây giờ hãy gắn dấu cho mỗi nhiệt lượng. Nhiệt lượng $Q_i$ mà hệ nhận vào mang dấu dương, nhiệt lượng hệ nhả ra mang dấu âm. Tổng các $Q_i/T_i$ bằng không với chu trình Carnot, bằng \qty{-1.06}{J/K} với nhà máy điện và \qty{+0.50}{J/K} với động cơ của nhà phát minh. Có vẻ quy tắc là: tổng này không bao giờ dương.

## Chứng minh với nhiều nguồn nhiệt

Năm 1854, Rudolf Clausius chứng minh quy tắc ấy cho mọi chu trình, với số nguồn nhiệt tuỳ ý [@clausius1854]. Phép chứng minh ngắn dưới đây theo Fermi [@fermi1937]. Ý chính là cho toàn bộ nhiệt lượng đến từ một chỗ duy nhất. Phát biểu Kelvin (@sec:sdl-statements) nói rằng không chu trình nào lấy nhiệt từ một nguồn duy nhất rồi biến hết thành công. Vậy ta cần biến một chu trình có nhiều nguồn thành một chu trình chỉ có một nguồn. @fig:ent-reservoirs vẽ cỗ máy làm việc đó.

::: figure fig:ent-reservoirs {fig=t1-08-reservoirs width=0.85}
Cỗ máy của phép chứng minh. Hệ S đi hết một chu trình và nhận các nhiệt lượng $Q_1$, $Q_2$ và $Q_3$ từ những vật ở ba nhiệt độ. Mỗi vật được một động cơ Carnot nhỏ C cấp nhiệt từ một nguồn lớn ở $T_0$, bù lại đúng phần vật đã cho S. Sau một chu trình, chỉ có nguồn lớn và các công là thay đổi.
:::

::: derivation der:ent-clausius (Bất đẳng thức Clausius)
Hệ S đi hết một chu trình và nhận nhiệt lượng $Q_i$ từ vật ở nhiệt độ $T_i$, với $i = 1, 2, \dots, n$. Một số $Q_i$ có thể âm.

1. Đặt giữa mỗi vật và một nguồn lớn ở $T_0$ một động cơ Carnot nhỏ (@fig:ent-reservoirs). Cho nó chạy sao cho nó cấp cho vật đúng nhiệt lượng $Q_i$ mà S đã lấy đi. Khi đó vật trở lại như cũ. Với một số vật, động cơ phải chạy ngược và tốn công.
2. Theo @eq:eng-carnot-ratio, động cơ lấy từ nguồn lớn nhiệt lượng $Q_{0i} = T_0\,Q_i/T_i$.
3. Bây giờ hãy nhìn hệ và các động cơ như một khối. Sau một chu trình, S, các vật và các động cơ đều trở về trạng thái đầu. Chỉ có nguồn ở $T_0$ đã cho đi nhiệt lượng, tổng cộng là
$$ Q_0 = \sum_{i=1}^{n} Q_{0i} = T_0 \sum_{i=1}^{n} \frac{Q_i}{T_i} . $$
4. Theo nguyên lí thứ nhất, cả cỗ máy đã sinh công $W_\mathrm{out} = Q_0$. Nếu $Q_0$ dương, một chu trình sẽ biến nhiệt lượng của một nguồn duy nhất thành công mà không gây ra gì khác. Phát biểu Kelvin của nguyên lí thứ hai cấm điều đó. Vậy $Q_0 \le 0$.
5. Nhiệt độ $T_0$ dương, nên chính tổng ấy thoả mãn
$$ \sum_{i=1}^{n} \frac{Q_i}{T_i} \le 0 . $$ {#eq:ent-clausius-sum}
:::

::: lean der:ent-clausius
Lean kiểm tra tổng trong phép suy ra này với số vật hữu hạn bất kì. Theo giả thiết, mỗi động cơ Carnot thoả $Q_{0i}/T_0 = Q_i/T_i$. Nguyên lí thứ hai theo cách phát biểu của Kelvin được đưa vào dưới dạng $Q_0 \le 0$. Khi đó tổng các $Q_i/T_i$ không lớn hơn không. Bước chuyển từ tổng sang tích phân không có trong Lean.
:::

Khi nào xảy ra dấu bằng? Giả sử chu trình của S thuận nghịch, tức là chạy ngược lại được. Khi chạy ngược, mọi $Q_i$ đều đổi dấu, mà chu trình ngược cũng phải tuân theo bất đẳng thức. Tổng không thể âm theo một chiều, vì theo chiều kia nó sẽ dương. Vậy với chu trình thuận nghịch, tổng ấy đúng bằng không.

Trong một chu trình thật, nhiệt độ thường thay đổi liên tục. Hệ có thể nhận mỗi phần nhiệt nhỏ $\delta Q$ ở một nhiệt độ hơi khác nhau. Khi đó số vật trở nên rất nhiều, mỗi bước rất nhỏ, và tổng trở thành tích phân theo cả vòng kín.

::: theorem thm:ent-clausius (Bất đẳng thức Clausius)
Cho một hệ đi hết một chu trình bất kì, và cho nó nhận mỗi phần nhiệt nhỏ $\delta Q$ từ một vật ở nhiệt độ $T$. Nhiệt lượng mang dấu dương khi hệ nhận vào. Khi đó
$$ \oint \frac{\delta Q}{T} \le 0 , $$ {#eq:ent-clausius}
và với chu trình thuận nghịch thì tích phân bằng không. Đây là **bất đẳng thức Clausius**. Nhiệt độ $T$ là của vật cho nhiệt, tính bằng kelvin.
:::

## Nhiệt độ của ai?

Chữ $T$ trong @eq:ent-clausius là của vật bên ngoài, không phải của hệ. Khi nhiệt truyền trong thực tế, hai nhiệt độ ấy khác nhau. Trong quá trình thuận nghịch chúng phải bằng nhau, vì nhiệt đã đi qua một độ chênh nhiệt độ thì không gửi trả lại được.

Bức tường ngoài vườn cho thấy điều này quan trọng đến đâu. Một ngày hè, tường nhận \qty{2.0}{MJ} từ không khí ở \qty{35}{°C}. Ban đêm, nó trả \qty{2.0}{MJ} ấy cho không khí ở \qty{25}{°C}, và đến sáng tường lại như cũ. Vậy bức tường đã đi hết một chu trình, dù chẳng có pit-tông hay động cơ nào. Tổng của nó là
$$ \frac{\qty{2.0e6}{J}}{\qty{308}{K}} - \frac{\qty{2.0e6}{J}}{\qty{298}{K}} = \qty{6494}{J/K} - \qty{6711}{J/K} = \qty{-218}{J/K} . $$
Tổng ấy âm, đúng như phải thế. Nhiệt đã đi từ không khí ấm sang không khí mát qua bức tường, và dọc đường nó không sinh chút công nào.

::: example ex:ent-gas-fridge (Chiếc tủ lạnh chạy bằng lửa)
Một chiếc tủ lạnh đi cắm trại có bình đun được ngọn lửa giữ ở \qty{450}{K}, và nó lấy nhiệt lượng $Q_\mathrm{b}$ từ bình này. Nó lấy nhiệt lượng $Q_\mathrm{c}$ từ hộp ở \qty{-18}{°C}, tức \qty{255}{K}. Nó nhả toàn bộ nhiệt lượng ấy cho không khí ở \qty{300}{K} và không tốn công. Với mỗi jun lấy từ ngọn lửa, nó lấy được bao nhiêu nhiệt lượng ra khỏi hộp?

*Giải.* Tủ lạnh làm việc theo chu trình, nên theo nguyên lí thứ nhất nó nhả cho không khí $Q_\mathrm{b} + Q_\mathrm{c}$. Phần này đi ra, nên mang dấu âm trong @eq:ent-clausius-sum:
$$ \frac{Q_\mathrm{b}}{450} + \frac{Q_\mathrm{c}}{255} - \frac{Q_\mathrm{b} + Q_\mathrm{c}}{300} \le 0 . $$
Gom các số hạng của từng nhiệt lượng:
$$ Q_\mathrm{c}\left(\frac{1}{255} - \frac{1}{300}\right) \le Q_\mathrm{b}\left(\frac{1}{300} - \frac{1}{450}\right) , \qquad \frac{Q_\mathrm{c}}{Q_\mathrm{b}} \le \frac{1.111 \times 10^{-3}}{5.88 \times 10^{-4}} = 1.89 . $$
Vậy chiếc tủ không phải trò ảo thuật. Nguyên lí thứ hai cho phép nó lấy tới \qty{1.89}{J} từ hộp với mỗi jun của ngọn lửa.

*Kiểm tra.* Hãy ghép chiếc tủ ấy từ hai máy lí tưởng. Động cơ Carnot giữa \qty{450}{K} và \qty{300}{K} biến $1/3$ nhiệt lượng của ngọn lửa thành công. Tủ lạnh Carnot giữa \qty{255}{K} và \qty{300}{K} chuyển được $255/45 = 5{,}67$ jun cho mỗi jun công. Cả hai cùng nhau chuyển được $5{,}67/3 = 1{,}89$ jun, đúng con số trên. Tủ thật chuyển được ít hơn nhiều, vì ở mỗi vách nhiệt của nó phải đi qua một độ chênh nhiệt độ.
:::

::: check chk:ent-clausius
1. Mỗi chu trình, một động cơ nhận \qty{600}{J} ở \qty{600}{K} và nhả \qty{400}{J} ở \qty{300}{K}. Tìm $\sum Q_i/T_i$. Động cơ ấy có thể tồn tại không, và có thuận nghịch không?
2. Một máy nhận \qty{100}{J} ở \qty{500}{K} và \qty{100}{J} ở \qty{400}{K}, và chỉ nhả nhiệt ở \qty{300}{K}. Nó phải nhả ra ít nhất bao nhiêu nhiệt lượng?
3. Một lò sưởi điện không nhận nhiệt và nhả \qty{1000}{J} cho căn phòng ở \qty{293}{K}. Nó có qua được phép thử của Clausius không?
4. Các động cơ nhỏ trong phép chứng minh là động cơ Carnot. Một động cơ thật cấp cho vật cùng $Q_i$ thì lấy từ nguồn ở $T_0$ ít nhiệt lượng hơn. Khi đó vì sao phép chứng minh hỏng?
:::
