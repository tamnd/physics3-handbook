---
title: "Công lấy được"
source: content/T1-thermal-physics/10-free-energies/01-fre-available-work.md
source_hash: "c1db04e2"
translator: agent
reviewed_by: ""
---

Một bình thép chứa khí nén đứng ở góc xưởng. Nối nó với chiếc khoan, mở van, và mũi khoan ăn ngọt qua gỗ sồi. Thế nhưng không khí trong bình chẳng nóng hơn không khí trong phòng. Nội năng của khí lí tưởng chỉ phụ thuộc nhiệt độ, như @sec:hwk-internal-energy đã cho thấy. Vậy một mol không khí trong bình không có nhiều năng lượng hơn một mol bên ngoài. Phải có ai đó trả tiền cho những lỗ khoan trên gỗ, và người đó không thể là khí.

## Căn phòng trả tiền

Hãy cho khí nở từ từ và theo dõi nhiệt. Khí đẩy pit-tông, sinh công, và đáng lẽ phải lạnh đi. Nhưng căn phòng ấm và cấp nhiệt cho nó, nên khí giữ nguyên nhiệt độ của phòng. Năng lượng của nó không đổi, và mỗi jun công ra là một jun nhiệt đã vào. Chính căn phòng đã trả.

Dù vậy, bình khí vẫn chứa một thứ có giá. Khí trong bình bị dồn vào chỗ hẹp nên có entropy thấp. Khi toả rộng ra, nó có thể nhận nhiệt ở nhiệt độ của phòng. Với một hệ bất kì trong căn phòng ở $T_0$, @eq:ent-work-out đã tính điều này. Công lớn nhất có được khi không có entropy sinh ra, và bằng
$$ W_\mathrm{max} = T_0\,\Delta S - \Delta U . $$ {#eq:fre-max-work}

Hãy đọc nó như một bản kê ai trả bao nhiêu. Số hạng cuối, $-\Delta U$, là năng lượng mà chính hệ bỏ ra. Số hạng đầu, $T_0\,\Delta S$, là nhiệt lượng nhiều nhất mà căn phòng có thể góp. Nếu entropy của hệ tăng, căn phòng góp thêm. Nếu nó giảm, căn phòng lấy đi một phần, và phần ấy không thành công được nữa.

::: example ex:fre-gas-work (Một mol khí ở nhiệt độ phòng)
Một mol khí lí tưởng ở \qty{298.15}{K} nở từ \qty{10}{bar} xuống \qty{1.0}{bar}, trong căn phòng có cùng nhiệt độ. Tìm công lớn nhất mà nó sinh được.

*Ước lượng.* Công ở nhiệt độ không đổi tính theo từng phần $RT$, ở đây vào khoảng \qty{2.5}{kJ/mol}. Thể tích tăng gấp mười thì chắc được vài phần như thế.

*Giải.* Nhiệt độ lúc đầu và lúc cuối bằng nhau, nên $\Delta U = 0$. Thể tích tăng gấp mười, nên entropy tăng $R\ln 10 = 8{,}314 \times 2{,}3026 = \qty{19.14}{J/K}$. Từ đó
$$ W_\mathrm{max} = T_0\,\Delta S = 298.15 \times 19.14 = \qty{5.71}{kJ} . $$

*Kiểm tra.* Đơn vị là $\unit{K} \times \unit{J/K} = \unit{J}$. Kết quả bằng 2,3 phần $RT$, đúng như ta đoán. Tất cả đều là nhiệt lấy từ căn phòng. Cũng theo quy tắc này, khí chỉ nở gấp đôi cho \qty{1.72}{kJ}.
:::

Nước nóng thì ngược lại. Một kilôgam nước nguội từ \qty{80}{°C} xuống \qty{20}{°C} bỏ ra \qty{251.2}{kJ}. Khi nguội đi, entropy của nó giảm \qty{779}{J/K}, và phải có ai nhận phần entropy này. Căn phòng nhận nó ở \qty{293}{K}, kèm theo \qty{228.5}{kJ} nhiệt lượng. Chỉ còn lại \qty{22.7}{kJ} làm công. @fig:fre-room đặt hai trường hợp cạnh nhau.

::: figure fig:fre-room {fig=t1-10-room width=1}
Ai trả cho công, trong căn phòng có nhiệt độ không đổi. (a) Một mol khí đi từ \qty{10}{bar} xuống \qty{1}{bar}. Năng lượng của nó giữ nguyên, và căn phòng trả toàn bộ công. (b) Một kilôgam nước nguội từ \qty{80}{°C} xuống \qty{20}{°C}. Phần lớn năng lượng nó bỏ ra phải vào căn phòng dưới dạng nhiệt.
:::

## Phần của không khí

Chiếc khoan không nhận được hết công. Khi pit-tông đi ra, nó đẩy không khí của căn phòng ra chỗ khác, ở áp suất $p_0$. Nếu thể tích của hệ tăng thêm $\Delta V$, việc ấy tốn công $p_0\,\Delta V$. Công này nâng khí quyển lên một chút, chứ không quay mũi khoan nào. Nó là dải phía dưới ở @fig:fre-push. Phần còn lại để dùng là
$$ W_\mathrm{use} \le T_0\,\Delta S - \Delta U - p_0\,\Delta V . $$ {#eq:fre-useful-work}

::: figure fig:fre-push {fig=t1-10-push width=0.85}
Công của một mol khí nở từ \qty{10}{bar} xuống \qty{1}{bar} ở \qty{298.15}{K}. Cả diện tích dưới đường cong là \qty{5.71}{kJ}. Dải nằm dưới mức \qty{1}{bar}, \qty{2.23}{kJ}, dùng để đẩy không khí trong phòng. Phần phía trên, \qty{3.48}{kJ}, chạy được máy.
:::

Với mol khí ở @fig:fre-push, không khí lấy mất \qty{2.23}{kJ} trong \qty{5.71}{kJ}. Khí dừng lại khi áp suất của nó bằng áp suất của phòng. Nếu nó cũng ấm bằng căn phòng thì không gì làm nó chuyển động được nữa, và nó không còn công để cho. Hệ nào cũng vậy. Nó sinh được công cho tới khi có nhiệt độ và áp suất của môi trường xung quanh.

::: definition def:fre-available-work (Công khả dụng)
**Công khả dụng** của một hệ là công có ích lớn nhất mà hệ sinh được trên đường đi tới nhiệt độ $T_0$ và áp suất $p_0$ của môi trường xung quanh. Hệ chỉ trao đổi nhiệt với môi trường ấy, và
$$ W_\mathrm{av} = (U - U_0) + p_0\,(V - V_0) - T_0\,(S - S_0) . $$ {#eq:fre-available-work}
Ở đây $U$, $V$ và $S$ thuộc về hệ lúc này. $U_0$, $V_0$ và $S_0$ thuộc về chính hệ ấy khi ở $T_0$ và $p_0$. Giới kĩ thuật gọi công khả dụng là exergy.
:::

Đây là @eq:fre-useful-work áp dụng cho đoạn đường từ trạng thái lúc này tới trạng thái nghỉ. Công khả dụng là của hệ và môi trường cộng lại. Một xô nước đá chạy được một động cơ nhỏ trong bếp, nhưng trong kho lạnh ở \qty{0}{°C} thì nó chẳng đáng gì.

::: example ex:fre-three-boxes (Ba chiếc bình)
Tìm công khả dụng của ba chiếc bình ở @fig:fre-predict. Lấy $p_0 = \qty{100}{kPa}$ và $T_0 = \qty{293.15}{K}$, và coi không khí là khí lí tưởng.

*Giải.* (a) Thể tích của nước hầu như không đổi. Trên đường về nhiệt độ của phòng, entropy của nó giảm $C\ln(T/T_0)$, nên
$$ W_\mathrm{av} = C\left[(T - T_0) - T_0\ln\frac{T}{T_0}\right] = 4186 \times (20.000 - 19.347) = \qty{2.73}{kJ} . $$

(b) Khí có nhiệt độ của phòng, nên $U = U_0$. Ở áp suất $p_0$ nó chiếm thể tích $V_0 = pV/p_0 = \qty{2.0}{m^3}$. Với $nRT_0 = pV = \qty{200}{kJ}$,
$$ W_\mathrm{av} = pV\ln\frac{p}{p_0} - (p - p_0)\,V = 200 \times 5.298 - 199 = \qty{861}{kJ} . $$

(c) Bình rỗng có $U = 0$ và $S = 0$. Trong bình không có khí, nên $V_0$ cũng bằng không. Trong @eq:fre-available-work chỉ còn số hạng ở giữa:
$$ W_\mathrm{av} = p_0\,V = 100 \times 0.010 = \qty{1.0}{kJ} . $$

*Kiểm tra.* Thứ tự là (b), (a), (c). Bình khí thắng nước ấm với tỉ số 300 trên 1. Thế mà chính nước mới là thứ có nhiều hơn \qty{84}{kJ} năng lượng so với khi ở nhiệt độ phòng. \qty{861}{kJ} nâng được một chiếc ô tô \qty{1500}{kg} lên cao \qty{58}{m}. Vì vậy thợ lặn và thợ hàn luôn cẩn thận với những bình như thế.
:::

Bạn có cho bình rỗng số không? Nó chẳng chứa chút năng lượng nào, vậy mà vẫn sinh công được. Lắp vào nó một pit-tông, và không khí trong phòng sẽ đẩy pit-tông vào. Những máy hơi nước đầu tiên của Newcomen chạy như thế, với khoảng gần như rỗng ở dưới pit-tông và khí quyển ở trên (@sec:eng-cycles). Năng lượng và công khả dụng là hai thứ khác nhau.

## Càng xa căn phòng càng quý

@fig:fre-water vẽ công khả dụng của một kilôgam nước theo nhiệt độ, và vẽ năng lượng ở bên cạnh. Gần nhiệt độ của phòng, đường cong nằm bẹt. Nước ở \qty{40}{°C} gần như vô giá trị khi cần công. Ở \qty{80}{°C}, độ chênh nhiệt độ lớn gấp ba, còn công khả dụng lớn gấp tám. Năng lượng thì chỉ tăng gấp ba.

::: figure fig:fre-water {fig=t1-10-water width=1}
Một kilôgam nước trong căn phòng ở \qty{20}{°C}. (a) Công khả dụng theo nhiệt độ của nước. Nó bằng không ở nhiệt độ của phòng và dương ở cả hai phía. (b) Phần năng lượng hơn so với nước ở \qty{20}{°C}, với thang chia thô hơn mười lần. Nước lạnh hơn có ít năng lượng hơn nước ở \qty{20}{°C}, mà vẫn sinh công được.
:::

Hãy nhìn đầu bên trái của đường cong. Nước ở \qty{0}{°C} có *ít* năng lượng hơn nước ở nhiệt độ phòng, thế mà mỗi kilôgam vẫn cho được \qty{3.0}{kJ}. Một động cơ có thể đứng giữa căn phòng và nước lạnh, lấy căn phòng làm nguồn nóng. Điều đáng kể là khoảng cách tới môi trường xung quanh, về phía nào cũng được.

Điều này làm thay đổi ý nghĩa của sự lãng phí. Một nhà máy điện có thể sưởi ấm cả thị trấn bằng nước làm mát ở \qty{40}{°C}. Nó cho đi rất nhiều năng lượng mà gần như không mất công. Một nồi đun trong nhà đốt gas ở \qty{1900}{°C} để có nước \qty{40}{°C}. Nó giữ lại gần như mọi jun, nhưng ném đi gần như toàn bộ công. Hoá đơn tiền gas không cho thấy điều ấy, còn công khả dụng thì cho thấy.

::: check chk:fre-available-work
1. Hai mol khí lí tưởng ở \qty{300}{K} nở từ từ tới thể tích gấp ba, trong căn phòng ở \qty{300}{K}. Tìm công lớn nhất, và cho biết ai trả.
2. Một hệ bỏ ra \qty{500}{J} năng lượng, và entropy của nó giảm \qty{1.0}{J/K}. Căn phòng ở \qty{300}{K}. Tìm công lớn nhất.
3. Thể tích của hệ ở câu 2 tăng thêm \qty{1.0}{L}, và không khí ở \qty{100}{kPa}. Bao nhiêu công là có ích?
4. Một hòn đá nằm trên sàn. Nó có nhiệt độ và áp suất của căn phòng, và một nội năng lớn. Công khả dụng của nó là bao nhiêu?
5. Nước nguội đi thì entropy của nó giảm. Vì sao điều này không trái với nguyên lí thứ hai?
:::
