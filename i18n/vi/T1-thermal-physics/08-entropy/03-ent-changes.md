---
title: "Tính độ biến thiên entropy"
source: content/T1-thermal-physics/08-entropy/03-ent-changes.md
source_hash: "84ed6d82"
translator: agent
reviewed_by: ""
---

Người nấu bếp nhấc chiếc chảo sắt nóng khỏi bếp rồi thả vào chậu nước lạnh. Chảo mất entropy, nước được thêm entropy. Trong lúc nhiệt truyền đi, không vật nào đứng yên ở một nhiệt độ, nên ta không thể chỉ lấy một nhiệt lượng chia cho một nhiệt độ. Mục này tìm độ biến thiên entropy cho những trường hợp hay gặp nhất: vật nóng lên, vật nóng chảy hay sôi, và chất khí. Cách làm luôn là một. Chọn một đường thuận nghịch giữa hai trạng thái, rồi cộng $\delta Q/T$ dọc theo nó.

## Vật nóng lên hay nguội đi

Làm một vật có nhiệt dung $C$ nóng lên từ $T_1$ đến $T_2$. Để có đường thuận nghịch, hãy cho nó lấy nhiệt từ một dãy nguồn nhiệt, nguồn sau chỉ nóng hơn nguồn trước một chút xíu. Mỗi bước $\mathrm{d}T$ cần nhiệt lượng $C\,\mathrm{d}T$ ở nhiệt độ $T$, nên $\mathrm{d}S = C\,\mathrm{d}T/T$. Nếu $C$ không đổi trong cả khoảng ấy, tổng của các bước là một lôgarit (math3:N1):
$$ \Delta S = \int_{T_1}^{T_2} \frac{C\,\mathrm{d}T}{T} = C \ln\frac{T_2}{T_1} . $$ {#eq:ent-heating}
Nhiệt độ phải tính bằng kelvin. Dùng $C_V$ nếu vật nóng lên ở thể tích không đổi, và $C_p$ nếu ở áp suất không đổi. Với chất rắn và chất lỏng, hai số này gần như bằng nhau. Khi vật nguội đi thì $T_2 < T_1$, lôgarit âm và vật mất entropy.

::: example ex:ent-pan (Chảo nóng trong chậu nước)
Chiếc chảo sắt \qty{1.5}{kg} ở \qty{200}{°C} rơi vào \qty{5.0}{kg} nước ở \qty{20.0}{°C}. Lấy $c = \qty{449}{J/(kg.K)}$ cho sắt và \qty{4186}{J/(kg.K)} cho nước. Nước không bay hơi và không có nhiệt thoát khỏi chậu. Tìm độ biến thiên entropy của chảo, của nước và của cả hai.

*Giải.* Các nhiệt dung là $1{,}5 \times 449 = \qty{673.5}{J/K}$ và $5{,}0 \times 4186 = \qty{20930}{J/K}$. Theo @eq:cal-mixture, cuối cùng cả hai ở \qty{25.6}{°C}, tức \qty{298.76}{K}. Khi đó @eq:ent-heating cho
$$ \Delta S_\text{chảo} = 673.5 \ln\frac{298.76}{473.15} = \qty{-309.7}{J/K} , \qquad \Delta S_\text{nước} = 20\,930 \ln\frac{298.76}{293.15} = \qty{+396.9}{J/K} . $$
Cả hai cộng lại được thêm \qty{87.2}{J/K}.

*Kiểm tra.* Nhiệt lượng truyền đi là $673{,}5 \times 174{,}39 = \qty{117.5}{kJ}$. Nước nhận nó ở gần \qty{296}{K}, và $117\,500/296 = \qty{397}{J/K}$. Chảo nhả nó khi đi từ \qty{473}{K} xuống \qty{299}{K}, và thương số \qty{310}{J/K} ứng với \qty{379}{K}, nằm giữa hai nhiệt độ ấy.
:::

## Nóng chảy và sôi

Vật nóng chảy hay sôi còn đơn giản hơn, vì nhiệt độ của nó đứng yên. Toàn bộ nhiệt lượng $mL$ đi vào ở cùng một nhiệt độ $T$, nên
$$ \Delta S = \frac{mL}{T} . $$ {#eq:ent-melting}
Đường đi thuận nghịch nếu môi trường xung quanh chỉ ấm hơn vật một chút xíu. Khi đó chỉ cần lạnh hơn một chút xíu là vật đông lại.

Vậy một kilôgam nước đá ở \qty{0}{°C} khi tan nhận thêm
$$ \Delta S = \frac{\qty{334}{kJ}}{\qty{273.15}{K}} = \qty{1.22}{kJ/K} . $$
Tính cho mỗi kilôgam, đây là entropy nóng chảy của nước đá, \qty{1.22}{kJ/(kg.K)}. Một kilôgam nước sôi cạn hết ở \qty{100}{°C} nhận thêm $2256/373{,}15 = \qty{6.05}{kJ/K}$, gấp năm lần. Con số ấy lớn vì hơi nước chiếm thể tích gấp 1600 lần nước lỏng. Phần sau cho thấy chất khí được thêm entropy khi nó có thêm chỗ.

@fig:ent-water-curve theo dõi một kilôgam nước từ nước đá ở \qty{-20}{°C} tới hơi nước ở \qty{140}{°C}. Hãy so nó với đường đun nóng ở @fig:cal-heating-curve. Ở đó nhiệt độ đứng yên trong khi thời gian trôi. Ở đây entropy nhảy lên trong khi nhiệt độ đứng yên. Mỗi cú nhảy là một lúc trật tự bị phá vỡ: mạng tinh thể tan rã, rồi các phân tử rời xa nhau.

::: figure fig:ent-water-curve {fig=t1-08-water-curve width=0.9}
Entropy của \qty{1.0}{kg} nước ở áp suất khí quyển, tính từ nước đá ở \qty{-20}{°C}. Nó tăng chậm khi nước đá, nước lỏng và hơi nước nóng lên. Nó nhảy lên \qty{1.22}{kJ/K} khi nước đá tan và \qty{6.05}{kJ/K} khi nước sôi.
:::

Những con số này tốt đến đâu? Lấy nước từ \qty{0}{°C} đến \qty{100}{°C}. Với $c$ không đổi, @eq:ent-heating cho $4186 \ln(373{,}15/273{,}15) = \qty{1306}{J/K}$ với một kilôgam. Các bảng của NIST tính theo $c$ thật ở từng nhiệt độ và cho \qty{1307}{J/K} [@lemmon2026]. Với sự sôi, các bảng cho \qty{6.05}{kJ/K}, đúng như ta tìm được.

## Khí lí tưởng

Chất khí được thêm entropy theo hai cách: nóng lên, và có thêm chỗ. Hệ thức cơ bản @eq:ent-fundamental tách riêng hai cách ấy.

::: derivation der:ent-ideal-gas (Entropy của khí lí tưởng)
Rút $\mathrm{d}S$ từ @eq:ent-fundamental. Với $n$ mol khí lí tưởng, $\mathrm{d}U = C_V\,\mathrm{d}T$, và $p/T = nR/V$. Vậy
$$ \mathrm{d}S = \frac{\mathrm{d}U}{T} + \frac{p}{T}\,\mathrm{d}V = C_V\,\frac{\mathrm{d}T}{T} + nR\,\frac{\mathrm{d}V}{V} . $$
Bây giờ mỗi số hạng chỉ chứa một biến. Lấy tích phân từ $(T_1, V_1)$ đến $(T_2, V_2)$, với $C_V$ không đổi:
$$ \Delta S = C_V \ln\frac{T_2}{T_1} + nR \ln\frac{V_2}{V_1} . $$ {#eq:ent-ideal-gas}
:::

::: lean der:ent-ideal-gas
Lean kiểm tra phép suy ra này với $C_V$ không đổi và một đường trơn bất kì của $T > 0$ và $V > 0$. Bằng tích phân của Mathlib, nó cộng $C_V\,\mathrm{d}T/T + p\,\mathrm{d}V/T$ dọc theo đường. Kết quả là @eq:ent-ideal-gas và không phụ thuộc vào đường đi. Phương trình trạng thái là giả thiết ở đây.
:::

Kết quả chỉ phụ thuộc vào hai trạng thái đầu và cuối, đúng như phải thế. Ở @fig:ent-two-paths ta đã tìm lần lượt từng số hạng: \qty{0.843}{J/K} cho phần nóng lên và \qty{0.576}{J/K} cho phần thêm chỗ.

Có một phép thử nhanh là cho khí giãn chậm mà không trao đổi nhiệt. Quá trình ấy thuận nghịch, nên $\Delta S = 0$, và khí phải trả giá cho chỗ mới bằng cách lạnh đi: $C_V \ln(T_2/T_1) = -nR\ln(V_2/V_1)$. Với $nR = (\gamma - 1)\,C_V$, điều này cho $T_1V_1^{\gamma-1} = T_2V_2^{\gamma-1}$. Đó chính là đường đoạn nhiệt ở @eq:cal-adiabat-temp, tìm lại ở đây mà không tốn thêm công sức nào.

::: example ex:ent-doubling (Một mol khí tăng thể tích gấp đôi)
Một mol khí lí tưởng đi từ \qty{12}{L} đến \qty{24}{L} ở nhiệt độ không đổi. Tìm độ biến thiên entropy của nó, và trả lời câu hỏi ở @fig:ent-predict.

*Giải.* Nhiệt độ ở hai đầu như nhau, nên chỉ còn số hạng thứ hai của @eq:ent-ideal-gas:
$$ \Delta S = nR \ln 2 = \qty{1.0}{mol} \times \qty{8.314}{J/(mol.K)} \times 0.6931 = \qty{5.76}{J/K} . $$
Điều này đúng cho cả hai cách ở @fig:ent-predict, vì khí bắt đầu ở cùng một trạng thái và kết thúc ở cùng một trạng thái. Entropy của khí ở (a) và ở (b) tăng như nhau.

*Kiểm tra.* Ở (a), tại \qty{300}{K}, khí nhận $nRT\ln 2 = \qty{1729}{J}$ từ bể nước, và $1729/300 = \qty{5.76}{J/K}$. Ở (b) không có nhiệt đi vào, nhưng (b) không thuận nghịch, nên nhiệt lượng của nó không cho ta biết gì về $\Delta S$.
:::

Nếu bạn đoán khí ở (b) không được thêm entropy vì nó không nhận nhiệt, thì nhiều người cũng đoán như bạn. Hai cách ấy quả có khác nhau, nhưng không phải ở chất khí. Ở (a), bể nước mất \qty{5.76}{J/K}, còn ở (b) bên ngoài không có gì thay đổi. Hãy nhớ điều này cho tới cuối mục.

## Giản đồ $T$-$S$

Trên giản đồ $p$-$V$, công là một diện tích. Nhờ entropy, ta vẽ được nhiệt lượng theo cách ấy. Trên đường thuận nghịch $\delta Q = T\,\mathrm{d}S$, nên khi vẽ $T$ theo $S$, diện tích dưới đường đi là nhiệt lượng hệ nhận vào. Đây là **giản đồ nhiệt độ - entropy**, gọi tắt là giản đồ $T$-$S$. Đường đi sang phải là nhận nhiệt, đường đi sang trái là nhả nhiệt.

Ở đây chu trình Carnot trông ra sao? Hai đường đẳng nhiệt của nó nằm ngang. Trên hai đường đoạn nhiệt không có nhiệt truyền qua, nên entropy đứng yên và chúng thẳng đứng. Vòng cong ở @fig:eng-carnot-pv trở thành một hình chữ nhật (@fig:ent-ts-carnot).

::: figure fig:ent-ts-carnot {fig=t1-08-ts-carnot width=0.8 interactive=ent-ts-carnot}
Chu trình Carnot ở @fig:eng-carnot-pv vẽ trên giản đồ $T$-$S$, với entropy tính từ A. Khí được thêm \qty{0.555}{J/K} từ A tới B và mất lại đúng chừng ấy từ C tới D. Toàn bộ diện tích dưới AB là nhiệt lượng nhận vào, \qty{277}{J}. Phần nhạt dưới DC là nhiệt lượng nhả ra, \qty{166}{J}. Hình chữ nhật tô màu ở giữa là công, \qty{111}{J}.
:::

Bây giờ có thể đọc hiệu suất bằng mắt. Công là hình chữ nhật cao $T_\mathrm{h} - T_\mathrm{c}$, còn nhiệt lượng nhận vào là hình cao hơn, cao $T_\mathrm{h}$, trên cùng một đáy. Vậy $\eta = (T_\mathrm{h} - T_\mathrm{c})/T_\mathrm{h}$, tức là @eq:eng-carnot. Mọi chu trình khác giữa hai nhiệt độ ấy đều nằm lọt trong một hình chữ nhật như thế. Nó nhận một phần nhiệt ở dưới $T_\mathrm{h}$, hoặc nhả một phần ở trên $T_\mathrm{c}$, nên nó kém hơn.

## Tính đủ mọi vật tham gia

Từ đầu tới giờ ta xét từng vật một. Bây giờ hãy tính mọi vật tham gia một quá trình, rồi cộng các độ biến thiên lại.

Cho \qty{1000}{J} nhiệt lượng chảy qua một thanh kim loại, từ một vật lớn ở \qty{400}{K} sang một vật lớn ở \qty{300}{K}. Hai vật lớn đến mức nhiệt độ của chúng không đổi. Vật nóng mất $1000/400 = \qty{2.50}{J/K}$, vật lạnh được thêm $1000/300 = \qty{3.33}{J/K}$. Bản thân thanh kim loại vẫn như cũ. Tổng cộng có \qty{0.83}{J/K} entropy trước đó không hề có. Năng lượng chỉ chuyển chỗ, còn entropy thì đã tăng.

Chiếc chảo nóng cũng vậy, và viên nước đá trong cốc cũng vậy. Pha nước nóng với nước lạnh (@fig:ent-mixing) cho thấy điều đó một lần nữa, mà chỉ cần tới nước.

::: example ex:ent-mixing (Nước nóng pha nước lạnh)
Bạn đổ \qty{1.0}{kg} nước ở \qty{80}{°C} vào \qty{1.0}{kg} nước ở \qty{20}{°C}, và không có nhiệt thoát khỏi chậu. Entropy sinh ra là bao nhiêu?

*Giải.* Hai khối lượng bằng nhau, nên nước dừng lại đúng giữa đường, ở \qty{50}{°C}, tức \qty{323.15}{K}. Theo @eq:ent-heating,
$$ \Delta S_\text{nóng} = 4186 \ln\frac{323.15}{353.15} = \qty{-371.62}{J/K} , \qquad \Delta S_\text{lạnh} = 4186 \ln\frac{323.15}{293.15} = \qty{+407.85}{J/K} . $$
Tổng là \qty{+36.2}{J/K}.

*Kiểm tra.* Nhiệt lượng truyền đi là $4186 \times 30 = \qty{125.6}{kJ}$. Nước nóng nhả nó ở khoảng \qty{338}{K}, giữa khoảng nhiệt độ của nó, còn nước lạnh nhận nó ở khoảng \qty{308}{K}. Khi đó $125\,580 \times (1/308{,}15 - 1/338{,}15) = \qty{36.2}{J/K}$.
:::

::: figure fig:ent-mixing {fig=t1-08-mixing width=0.95 interactive=ent-mixing}
Pha \qty{1.0}{kg} nước ở \qty{80}{°C} với \qty{1.0}{kg} nước ở \qty{20}{°C}. (a) Nhiệt lượng mỗi phần nhận vào. Hai thanh triệt tiêu nhau, nên năng lượng được bảo toàn. (b) Độ biến thiên entropy của mỗi phần. Hai thanh không triệt tiêu nhau, và còn dư \qty{36.2}{J/K}.
:::

Với những nhiệt độ khác, tổng này có khi nào âm không? Khi hai khối lượng bằng nhau, hai lôgarit gộp lại thành một:
$$ \Delta S = mc \ln\frac{T_\mathrm{f}^2}{T_1 T_2} , \qquad T_\mathrm{f} = \frac{T_1 + T_2}{2} . $$ {#eq:ent-mixing}
Trung bình cộng của hai số không bao giờ nhỏ hơn căn bậc hai của tích của chúng, và chỉ bằng khi hai số bằng nhau. Vậy $T_\mathrm{f}^2 \ge T_1T_2$, và lôgarit không bao giờ âm. Cứ nhiệt độ khác nhau là pha trộn sinh ra entropy, và khi chúng bằng nhau thì không sinh ra chút nào.

Trong mục này có một quá trình không sinh ra entropy nếu tính tổng cộng. Ở (a) của @fig:ent-predict, khí được thêm \qty{5.76}{J/K} và bể nước mất đúng chừng ấy. Đó là cách làm chậm, cách có thể chạy ngược lại. Khí giãn tự do ở (b), chiếc chảo, viên nước đá và chậu nước thì không, và quá trình nào cũng để lại nhiều entropy hơn. Đó chính là nét chung của cả nguyên lí thứ hai, và phần còn lại của chương nói về nó.

::: check chk:ent-changes
1. Tìm độ biến thiên entropy của \qty{0.50}{kg} nước khi nó nóng lên từ \qty{20}{°C} đến \qty{40}{°C}.
2. Một viên nước đá \qty{30}{g} tan ở \qty{0}{°C} trong bàn tay ấm ở \qty{33}{°C}. Tìm độ biến thiên entropy của nước đá và của bàn tay.
3. Hai mol khí lí tưởng bị nén còn một phần ba thể tích ở nhiệt độ không đổi. Tìm độ biến thiên entropy của khí.
4. Trên giản đồ $T$-$S$, một chu trình là hình chữ nhật giữa \qty{350}{K} và \qty{280}{K}, rộng \qty{2.0}{J/K}. Tìm nhiệt lượng nhận vào, công và hiệu suất.
5. Bạn pha \qty{1}{kg} nước ở \qty{60}{°C} với \qty{1}{kg} nước ở \qty{40}{°C}. Không cần tính, hãy cho biết entropy sinh ra nhiều hơn hay ít hơn ở @ex:ent-mixing.
:::
