---
title: Tim và hơi thở
source: content/B1-physics-of-everyday-things/04-the-body-as-an-engine/05-bdy-heart-and-breath.md
source_hash: "52553989"
translator: agent
reviewed_by: ""
---

Năng lượng thức ăn của cơ thể được giải phóng trong các tế bào, và các tế bào cần oxi để làm việc đó. Phổi lấy oxi từ không khí, và tim bơm máu mang oxi đi. Trong mục này chúng ta tìm công suất của tim như một cái bơm, và chúng ta thấy lượng oxi mà một người hít vào đo công suất chuyển hoá như thế nào.

## Tim như một cái bơm

Một cái bơm đẩy một thể tích $V$ chất lỏng từ một áp suất thấp lên một áp suất cao thực hiện công lên nó. Hãy nghĩ tới một pít-tông diện tích $S$ dịch chuyển một khoảng $d$ ngược một hiệu áp suất $\Delta p$: lực là $\Delta p\, S$, công là $\Delta p\, S d$, và $S d = V$. Vậy công là $\Delta p\, V$, và một cái bơm chuyển một lưu lượng thể tích $Q$ có công suất
$$ P = \Delta p\, Q . $$ {#eq:bdy-heart-power}
Điều này đúng khi tốc độ của chất lỏng ở chỗ vào và ở chỗ ra như nhau. Trong tim, máu đi ra nhanh hơn khi đi vào, nhưng động năng của nó nhỏ khi nghỉ, và chúng ta bỏ qua nó.

Tim đập $f_\mathrm{H}$ lần mỗi phút và đẩy ra thể tích nhát bóp $V_\mathrm{s}$ ở mỗi nhịp. Lưu lượng thể tích của tim trái, nửa bên trái của tim, là cung lượng tim:
$$ Q = f_\mathrm{H} V_\mathrm{s} . $$ {#eq:bdy-cardiac-output}
Với một người lớn khi nghỉ, thể tích nhát bóp khoảng $\qty{70}{mL}$ và nhịp tim khoảng 75 lần mỗi phút, nên $Q = 75 \times \qty{70}{mL/min} = \qty{5.25}{L/min}$ [@betts2022]. Khi gắng sức mạnh, cung lượng tim có thể đạt khoảng $\qty{19.5}{L/min}$ [@betts2022].

Áp suất trong các động mạch tăng và giảm theo mỗi nhịp. Một huyết áp bình thường là 120/80, tức là $\qty{120}{mmHg}$ ở đỉnh và $\qty{80}{mmHg}$ giữa các nhịp [@betts2022]. Hiệu, $\qty{40}{mmHg}$, là hiệu áp mạch. Huyết áp động mạch trung bình bằng khoảng giá trị thấp cộng một phần ba hiệu áp mạch [@betts2022], ở đây là $80 + 40/3 = \qty{93.3}{mmHg}$. Một milimét thuỷ ngân bằng $\qty{133.322}{Pa}$, nên áp suất này là $\qty{12.44}{kPa}$. Áp suất của máu khi trở về tim phải thấp hơn nhiều, và chúng ta lấy nó bằng không, một giá trị mô hình.

::: figure fig:bdy-heart-flow {fig=b1-04-heart-flow width=0.8}
Vòng tuần hoàn của máu. Tim trái bơm $Q = \qty{5.25}{L/min}$ khi nghỉ qua các động mạch của cơ thể, ở một áp suất trung bình $\qty{93.3}{mmHg}$, và máu trở về tim phải ở áp suất gần bằng không. Tim phải, nửa bên phải của tim, bơm cùng lưu lượng đó qua phổi, nơi máu nhận oxi, và trở lại tim trái. Các số là cho một người lớn khi nghỉ [@betts2022].
:::

::: example ex:bdy-heart-power (Công suất của tim khi nghỉ)
Hãy tìm công suất cơ học của tim trái của một người lớn khi nghỉ, và công của một nhịp, với các số ở trên.

*Ước lượng.* Một áp suất khoảng $\qty{10}{kPa}$ và một lưu lượng khoảng $\qty{0.1}{L/s}$ cho khoảng $\qty{1}{W}$.

*Lời giải.* Lưu lượng là $Q = \qty{5.25}{L/min} = \qty{5.25e-3}{m^3}/\qty{60}{s} = \qty{8.75e-5}{m^3/s}$. Theo @eq:bdy-heart-power,
$$ P = \Delta p\, Q = \qty{12.44e3}{Pa} \times \qty{8.75e-5}{m^3/s} = \qty{1.09}{W} . $$
Công của một nhịp là $\Delta p\, V_\mathrm{s} = \qty{12.44e3}{Pa} \times \qty{70e-6}{m^3} = \qty{0.871}{J}$.

*Kiểm tra.* Công suất của tim bằng $1{,}09/81{,}3 = 0{,}013$ công suất chuyển hoá khi nghỉ $\qty{81.3}{W}$ của @sec:bdy-keeping-warm, khoảng một phần trăm. Cơ tim dùng nhiều hơn $\qty{1.09}{W}$ công suất từ thức ăn, vì nó cũng có hiệu suất nhỏ hơn một.
:::

Khi gắng sức mạnh, lưu lượng $\qty{19.5}{L/min}$ ở cùng áp suất trung bình cần $\qty{12.44e3}{Pa} \times \qty{19.5e-3}{m^3}/\qty{60}{s} = \qty{4.04}{W}$. Áp suất trong các động mạch tăng khi gắng sức, nên đây là một cận dưới. Tim phải, nửa bên phải của tim, đẩy cùng lưu lượng đó qua phổi, ở một áp suất thấp hơn, nên nó thêm một công suất nhỏ hơn.

@fig:bdy-heart-pv cho thấy một nhịp của tim trái như một vòng trong mặt phẳng áp suất và thể tích. Tim đầy máu ở một áp suất thấp, ép máu cho đến khi áp suất của máu vượt quá áp suất của các động mạch, đẩy thể tích nhát bóp ra, và giãn ra. Công của một pít-tông lên một chất lỏng là $\int p\,\mathrm dV$, nên diện tích bên trong vòng là công của một nhịp.

::: figure fig:bdy-heart-pv {fig=b1-04-heart-pv width=0.8 interactive=bdy-heart}
Một vòng mô hình của áp suất $p$ trong tim trái theo thể tích $V$ của nó trong một nhịp. Tim đầy máu từ $\qty{50}{mL}$ tới $\qty{120}{mL}$ ở 5 đến $\qty{10}{mmHg}$, ép ở thể tích không đổi tới $\qty{80}{mmHg}$, đẩy ra $\qty{70}{mL}$ trong khi áp suất tăng tới $\qty{120}{mmHg}$ rồi giảm, và giãn ra ở thể tích không đổi. Diện tích bên trong vòng là công của một nhịp, $\qty{0.95}{J}$. Vòng là một mô hình với các giá trị được chọn để khớp với các áp suất và thể tích nhát bóp của @eq:bdy-cardiac-output.
:::

Diện tích của vòng mô hình, $\qty{0.95}{J}$, lớn hơn một chút so với $\Delta p\, V_\mathrm{s} = \qty{0.871}{J}$. Tim đẩy máu ra trong khi áp suất cao, trên giá trị trung bình của nó trong cả nhịp, còn áp suất trung bình của @eq:bdy-heart-power cũng lấy trung bình qua cả khoảng nghỉ giữa các nhịp.

## Oxi như một thước đo công suất

Các tế bào đốt thức ăn bằng oxi và thải ra cacbon điôxit. Năm 1949 Weir đã chỉ ra rằng năng lượng giải phóng hầu như chỉ phụ thuộc vào thể tích của hai khí này [@weir1949]. Khi bỏ một số hạng nhỏ cho protein, công thức của ông cho năng lượng tính bằng kilôcalo bằng $3{,}941$ lần số lít oxi đã dùng cộng $1{,}106$ lần số lít cacbon điôxit thải ra. Tỉ số của hai thể tích, $\mathrm{RQ} = \dot V_{\mathrm{CO_2}} / \dot V_{\mathrm{O_2}}$, là thương số hô hấp. Nó bằng $1$ khi cơ thể đốt cacbohiđrat và khoảng $0{,}7$ khi cơ thể đốt chất béo. Vậy mỗi lít oxi cho năng lượng
$$ e_{\mathrm{O_2}} = (3.941 + 1.106\,\mathrm{RQ})\ \unit{kcal/L} . $$
Chúng ta tính các giá trị dưới đây từ công thức với $\qty{1}{kcal} = \qty{4.184}{kJ}$. Ở $\mathrm{RQ} = 0{,}70$ nó cho $\qty{19.73}{kJ/L}$, ở $0{,}82$ nó cho $\qty{20.28}{kJ/L}$, và ở $1{,}00$ nó cho $\qty{21.12}{kJ/L}$. Weir ghi $\qty{5.047}{kcal/L}$ cho cacbohiđrat, tức là $\qty{21.12}{kJ/L}$, nên công thức khớp với bảng của ông [@weir1949].

Năng lượng cho mỗi lít chỉ thay đổi 7 phần trăm từ chất béo sang cacbohiđrat. Với một chế độ ăn hỗn hợp, chúng ta lấy $\mathrm{RQ} = 0{,}82$ và $e_{\mathrm{O_2}} = \qty{20.3}{kJ/L}$, một giá trị mô hình. Khi đó công suất chuyển hoá là
$$ P_\mathrm{m} = e_{\mathrm{O_2}} \dot V_{\mathrm{O_2}} , $$ {#eq:bdy-oxygen-power}
trong đó $\dot V_{\mathrm{O_2}}$ là thể tích oxi dùng mỗi giây. Đây là cách một mặt nạ trên mặt một người chạy hay một người đạp xe đo công suất của cơ thể. @fig:bdy-oxygen cho thấy đường thẳng này.

::: example ex:bdy-oxygen-rest (Oxi khi nghỉ và trên xe đạp)
Theo định nghĩa của Compendium, 1 MET là mức dùng oxi $\qty{3.5}{mL}$ cho mỗi kilôgam khối lượng cơ thể mỗi phút [@herrmann2024]. Hãy tìm công suất chuyển hoá của một người $\qty{70}{kg}$ khi nghỉ, và ở 10,8 MET, giá trị của đạp xe mạnh ở 200 đến $\qty{229}{W}$ [@pacompendium2024].

*Ước lượng.* Khoảng $\qty{0.25}{L}$ oxi mỗi phút với $\qty{20}{kJ/L}$ là $\qty{5}{kJ}$ mỗi phút, hay khoảng $\qty{80}{W}$.

*Lời giải.* Khi nghỉ $\dot V_{\mathrm{O_2}} = \qty{3.5}{mL/(kg min)} \times \qty{70}{kg} = \qty{245}{mL/min}$. Theo @eq:bdy-oxygen-power,
$$ P_\mathrm{m} = \qty{20.3e3}{J/L} \times \frac{\qty{0.245}{L}}{\qty{60}{s}} = \qty{82.9}{W} . $$
Ở 10,8 MET mức dùng oxi là $10{,}8 \times \qty{245}{mL/min} = \qty{2.646}{L/min}$, và $P_\mathrm{m} = \qty{20.3e3}{J/L} \times \qty{2.646}{L}/\qty{60}{s} = \qty{895}{W}$.

*Kiểm tra.* @eq:bdy-met cho $\qty{81.3}{W}$ và $\qty{878.5}{W}$ với cùng người đó, nhỏ hơn 2 phần trăm. Hai dạng của 1 MET trong Compendium khớp nhau trong phạm vi này.
:::

::: figure fig:bdy-oxygen {fig=b1-04-oxygen width=0.8}
Công suất chuyển hoá $P_\mathrm{m}$ theo mức dùng oxi $\dot V_{\mathrm{O_2}}$, theo @eq:bdy-oxygen-power với $\qty{20.3}{kJ/L}$, một giá trị mô hình cho một chế độ ăn hỗn hợp. Dải cho thấy khoảng từ $\qty{19.73}{kJ/L}$ (chất béo) tới $\qty{21.12}{kJ/L}$ (cacbohiđrat), tính từ công thức của Weir [@weir1949]. Các chấm đánh dấu một người $\qty{70}{kg}$ khi nghỉ, $\qty{82.9}{W}$, và ở 10,8 MET, $\qty{895}{W}$.
:::

Máu mang oxi từ phổi tới các cơ. Khi nghỉ tim bơm $\qty{5.25}{L}$ máu mỗi phút, và cơ thể dùng $\qty{245}{mL}$ oxi. Vậy mỗi lít máu nhả ra $\qty{245}{mL}/5{,}25 = \qty{46.7}{mL}$ oxi trên đường đi một vòng. Ở 10,8 MET, với cung lượng tim $\qty{19.5}{L/min}$ khi gắng sức mạnh, mỗi lít nhả ra $\qty{2646}{mL}/19{,}5 = \qty{136}{mL}$. Các cơ lấy nhiều oxi hơn từ mỗi lít, và tim bơm nhiều lít hơn.

::: check chk:bdy-heart-and-breath
1. Hãy chứng tỏ rằng một pascal nhân một mét khối trên giây là một oát.
2. Một nhịp tim 60 lần mỗi phút và một thể tích nhát bóp $\qty{80}{mL}$: cung lượng tim là bao nhiêu?
3. Vì sao diện tích của vòng trong @fig:bdy-heart-pv là công của một nhịp?
4. Vì sao năng lượng cho mỗi lít oxi phụ thuộc vào thứ mà cơ thể đốt?
5. Một người dùng lượng oxi gấp đôi khi nghỉ. Công suất chuyển hoá tăng lên bao nhiêu lần?
:::
