---
title: Động cơ và chu trình
source: content/T1-thermal-physics/06-engines/01-eng-cycles.md
source_hash: "fca466ee"
translator: agent
reviewed_by: ""
---

Vì sao máy hơi nước cần cả nước lạnh lẫn lửa? Các máy mà Smeaton đo nạp hơi nước vào xilanh rồi phun nước lạnh vào trong đó. Hơi nước ngưng lại, và không khí bên ngoài đẩy pit-tông xuống. Không có tia nước lạnh, máy dừng. Mục này chỉ ra rằng mọi động cơ đều cần một vật lạnh bên cạnh vật nóng, và dựng nên bức tranh mà phần còn lại của chương sẽ dùng.

## Nguồn nóng và nguồn lạnh

Động cơ lấy nhiệt từ một thứ nóng, như ngọn lửa, khí nóng trong lò hay nước trong lò phản ứng. Nó cũng phải nhả nhiệt cho một thứ lạnh, như không khí, dòng sông hay biển. Ta mô tả cả hai bằng một vật lí tưởng có nhiệt độ không đổi.

::: definition def:eng-reservoir (Nguồn nhiệt)
**Nguồn nhiệt** là vật có nhiệt độ không đổi trong khi nó nhả ra hay nhận vào nhiệt lượng. Vật ấy phải lớn, hoặc được nhiên liệu hay một dòng chảy giữ ở nhiệt độ của nó, để mỗi jun chỉ làm nhiệt độ của nó thay đổi không đáng kể.
:::

Lò được nhiên liệu giữ nóng đóng vai một nguồn ở nhiệt độ cao $T_\mathrm{h}$. Dòng sông đóng vai một nguồn ở nhiệt độ thấp $T_\mathrm{c}$. Sông có ấm lên chút ít, như @ex:eng-river cho thấy, nhưng động cơ lúc nào cũng thấy gần như cùng một $T_\mathrm{c}$.

## Chu trình

Khí nở ra trong xilanh chỉ sinh công cho tới khi pit-tông chạm cuối xilanh. Muốn chạy tiếp, động cơ phải đưa khí về đúng chỗ ban đầu rồi bắt đầu lại. Vì thế mọi động cơ chạy hàng giờ liền đều làm việc theo chu trình.

::: definition def:eng-cycle (Chu trình nhiệt động)
**Chu trình nhiệt động** là chuỗi quá trình đưa một hệ trở về trạng thái ban đầu. Khi đó mọi hàm trạng thái đều lấy lại giá trị ban đầu, nên sau một vòng độ biến thiên nội năng là $\Delta U = 0$.
:::

Trên giản đồ $p$-$V$, chu trình là một đường kín. @sec:hwk-pv-work đã chỉ ra rằng công thực do khí sinh ra trong một vòng, tức tích phân vòng $\oint p\,\mathrm{d}V$ (math3:N2), bằng diện tích bên trong đường ấy. Trên đường đi theo chiều kim đồng hồ, công khí sinh ra khi nở lớn hơn công mà khí nhận khi bị nén. Vậy đường theo chiều kim đồng hồ cho ra công, và đó là đường đi của động cơ.

## Động cơ nhiệt

Giờ ta ghép nguồn nhiệt với chu trình. Động cơ đặt giữa một nguồn nóng và một nguồn lạnh, và chạy chu trình của nó hết vòng này tới vòng khác.

::: definition def:eng-heat-engine (Động cơ nhiệt)
**Động cơ nhiệt** là thiết bị làm việc theo chu trình. Mỗi vòng, nó lấy nhiệt lượng $Q_\mathrm{h}$ từ nguồn nóng ở $T_\mathrm{h}$, sinh công $W_\mathrm{out}$, và nhả nhiệt lượng $Q_\mathrm{c}$ cho nguồn lạnh ở $T_\mathrm{c}$.
:::

Trong chương này $Q_\mathrm{h}$, $Q_\mathrm{c}$ và $W_\mathrm{out}$ là những số dương, và mũi tên trên sơ đồ cho biết mỗi đại lượng đi theo chiều nào (@fig:eng-energy-diagram). Sau một vòng, $\Delta U = 0$. Nhiệt lượng thực vào động cơ là $Q_\mathrm{h} - Q_\mathrm{c}$, còn công thực hiện lên nó là $-W_\mathrm{out}$, nên nguyên lí thứ nhất $\Delta U = Q + W$ cho
$$ W_\mathrm{out} = Q_\mathrm{h} - Q_\mathrm{c} . $$ {#eq:eng-first-law}
Công được lấy ra từ nhiệt lượng. Mỗi jun nguồn nóng cho đi hoặc ra ngoài dưới dạng công, hoặc đi tiếp sang nguồn lạnh.

::: figure fig:eng-energy-diagram {fig=t1-06-energy-diagram width=0.8 interactive=eng-energy-flows}
Sơ đồ năng lượng của động cơ nhiệt. Mỗi vòng, động cơ (hình tròn) lấy nhiệt lượng $Q_\mathrm{h}$ từ nguồn nóng ở trên. Nó sinh công $W_\mathrm{out}$ sang bên phải và nhả nhiệt lượng $Q_\mathrm{c}$ cho nguồn lạnh ở dưới. Bề rộng mỗi mũi tên tỉ lệ với năng lượng của nó, ở đây ứng với hiệu suất 0,34.
:::

## Hiệu suất

Ta trả tiền nhiên liệu để có $Q_\mathrm{h}$, còn công là thứ ta muốn có. Tỉ số của hai đại lượng cho biết động cơ tốt đến đâu.

::: definition def:eng-efficiency (Hiệu suất nhiệt)
**Hiệu suất nhiệt** $\eta$ của động cơ nhiệt là công nó sinh ra cho mỗi jun nhiệt lượng nó lấy từ nguồn nóng,
$$ \eta = \frac{W_\mathrm{out}}{Q_\mathrm{h}} = 1 - \frac{Q_\mathrm{c}}{Q_\mathrm{h}} . $$ {#eq:eng-efficiency}
:::

Dạng thứ hai suy ra từ @eq:eng-first-law. Hiệu suất của động cơ là một số thuần tuý, thường được viết theo phần trăm. Nhà máy điện than có $\eta = 0{,}34$: cứ \qty{100}{J} từ nhiên liệu thì \qty{34}{J} ra ngoài dưới dạng điện năng, còn \qty{66}{J} làm ấm dòng sông hay không khí.

Động cơ có thể có $Q_\mathrm{c} = 0$ và $\eta = 1$ không? Nguyên lí thứ nhất cho phép điều đó. Kinh nghiệm nói không. Mọi động cơ từng được chế tạo đều nhả nhiệt cho một thứ lạnh hơn, và ta coi đó là một định luật. Không động cơ nào làm việc theo chu trình lại có thể lấy nhiệt từ một nguồn và biến hết thành công. Đó là *nguyên lí thứ hai của nhiệt động lực học*, theo cách phát biểu của Kelvin. Chương 7 phát biểu nó cẩn thận, nêu các dạng khác của nó và chỉ ra những hệ quả. Trong chương này ta coi nó là một sự thật rút ra từ kinh nghiệm. Nó trả lời một nửa câu hỏi của chương: động cơ phải nhả một phần nhiệt cho vật lạnh, nên $\eta < 1$. Nửa còn lại là $Q_\mathrm{c}$ phải lớn đến đâu, và @sec:eng-carnot sẽ trả lời.

## Newcomen và Watt

Từ năm 1712, máy của Thomas Newcomen bơm nước ra khỏi các mỏ ở Anh [@thurston1878]. Hơi nước ở áp suất xấp xỉ áp suất khí quyển nạp đầy một xilanh lớn dưới pit-tông. Một tia nước lạnh phun vào xilanh làm hơi nước ngưng lại. Khi đó không khí bên trên đẩy pit-tông xuống và kéo máy bơm qua một đòn gánh. Mỗi tia nước làm nguội cả xilanh, và mẻ hơi sau phải làm nó nóng lại. Phần lớn nhiệt của lò đi vào việc làm nóng rồi làm nguội ấy, và không phần nào sinh công.

James Watt thấy chỗ lãng phí. Trong bằng sáng chế năm 1769, ông cho hơi nước ngưng trong một bình riêng luôn giữ lạnh, còn xilanh thì vẫn nóng [@thurston1878]. Phần nóng và phần lạnh của máy giờ tách rời nhau, như trong @fig:eng-energy-diagram. Các kĩ sư thời ấy đánh giá máy bằng *suất công*: số pao nước máy nâng lên cao một bộ cho mỗi giạ than, với một giạ than nặng 84 pao.

::: example ex:eng-duty (Suất công của các máy Newcomen)
Mười lăm máy Smeaton đo có suất công trung bình 5,59 triệu pao nâng lên một bộ [@thurston1878]. Tìm hiệu suất của chúng. Lấy một pao-bộ bằng \qty{1.356}{J}, một pao bằng \qty{0.4536}{kg}, và nhiệt lượng than toả ra khi cháy là \qty{30}{MJ/kg}.

*Giải.* Công cho mỗi giạ là $5{,}59 \times 10^6 \times \qty{1.356}{J} = \qty{7.58}{MJ}$. Một giạ có khối lượng $84 \times 0{,}4536 = \qty{38.1}{kg}$, nên toả ra $38{,}1 \times \qty{30}{MJ} = \qty{1.14}{GJ}$ nhiệt lượng. Theo @eq:eng-efficiency,
$$ \eta = \frac{\qty{7.58}{MJ}}{\qty{1143}{MJ}} = 0.0066 . $$
Các máy ấy biến chưa tới một phần trăm nhiệt lượng của than thành công.

*Kiểm tra.* Với mỗi giạ than, máy của Watt nâng được hơn 30 triệu pao một chút lên cao một bộ [@thurston1878]. Tính theo cùng các bước, ta được $\eta = 0{,}036$, gấp khoảng năm lần, như @fig:eng-opening cho thấy. Nhiệt lượng toả ra của than thời ấy là con số kém chắc chắn nhất ở đây. Lấy giá trị nào từ 25 đến \qty{32}{MJ/kg} thì hiệu suất vẫn dưới một phần trăm.
:::

::: check chk:eng-cycles
1. Mỗi vòng, một động cơ lấy \qty{2.0}{kJ} từ nguồn nóng và nhả \qty{1.5}{kJ} cho nguồn lạnh. Tìm công mỗi vòng và hiệu suất của nó.
2. Một nhà máy điện phát công suất điện \qty{600}{MW} với hiệu suất 0,40. Tìm nhiệt lượng nhà máy lấy từ nhiên liệu mỗi giây, và nhiệt lượng nó nhả vào nước làm mát.
3. Vì sao động cơ chạy hàng giờ liền phải làm việc theo chu trình?
4. Một nhà phát minh giới thiệu động cơ mỗi vòng lấy \qty{1000}{J} từ ngọn lửa và sinh công \qty{1000}{J}, không trao đổi gì khác. Nó vi phạm định luật nào?
:::
