---
title: Năng lượng từ trường
source: content/E1-electricity-and-magnetism/11-inductance-ac/03-lac-energy.md
source_hash: "e16824e6"
translator: agent
reviewed_by: ""
---

Tia lửa điện ở khóa phát sáng, tỏa nhiệt và kêu lách tách, và tất cả những điều đó đều cần năng lượng. Nhưng khóa mở đã cắt rời pin, nên năng lượng phải lấy từ cuộn dây. Năng lượng đó đi vào cuộn dây khi dòng điện bắt đầu chạy: nguồn phải đẩy ngược lại suất điện động của cuộn dây, và công này không biến thành nhiệt. Trong mục này, ta tìm năng lượng mà một cuộn dây tích trữ, và chứng tỏ rằng năng lượng đó nằm trong từ trường.

## Năng lượng của một cuộn dây

::: derivation der:lac-inductor-energy (Năng lượng của một cuộn dây)
Nhân @eq:lac-lr-ode với $I$:
$$ \mathcal{E}I = I^2R + LI\frac{\mathrm{d}I}{\mathrm{d}t} . $$
Vế trái là công suất của pin. Số hạng đầu ở vế phải là công suất làm nóng điện trở (Chương 6). Số hạng thứ hai là công suất đi vào cuộn dây. Trong khi dòng điện tăng từ 0 tới $I$, cuộn dây nhận năng lượng
$$ U = \int_0^I LI'\,\mathrm{d}I' = \frac12 LI^2 . $$ {#eq:lac-inductor-energy}
Năng lượng chỉ phụ thuộc vào dòng điện ở cuối, không phụ thuộc vào dòng điện đã tăng nhanh hay chậm.
:::

::: lean der:lac-inductor-energy
Lean kiểm tra tích phân của @eq:lac-inductor-energy, $\int_0^I LI'\,\mathrm{d}I' = \tfrac12 LI^2$, với mọi $L$ và $I$ thực, bằng tích phân của Mathlib. Bước từ công suất $LI\,\mathrm{d}I/\mathrm{d}t$ tới tích phân này không có trong Lean.
:::

@fig:lac-lr-energy vẽ sự cân bằng công suất trong một mạch RL. Lúc đầu, toàn bộ công của pin đi vào cuộn dây. Lúc cuối, toàn bộ công đó làm nóng điện trở. Diện tích giữa hai đường cong là $\tfrac12 LI_\mathrm{f}^2$. Khi dòng điện giảm, $\mathrm{d}I/\mathrm{d}t$ âm và cuộn dây trả năng lượng lại cho mạch. Trong @eq:lac-lr-fall, điện trở nhận toàn bộ năng lượng đó dưới dạng nhiệt.

::: figure fig:lac-lr-energy {fig=e1-11-lr-energy width=0.8}
Công suất trong mạch RL của @fig:lac-lr-circuit khi dòng điện tăng, theo đơn vị $\mathcal{E}I_\mathrm{f}$. Pin cung cấp $\mathcal{E}I$ (nét liền) và điện trở nhận $I^2R$ (nét đứt). Diện tích tô màu giữa hai đường cong là năng lượng đi vào cuộn dây, $\tfrac12 LI_\mathrm{f}^2$.
:::

@eq:lac-inductor-energy có dạng của [động năng]{.idx sub="tương tự với cuộn dây"} $\tfrac12 mv^2$ trong M1 Cơ học, với $L$ thay cho khối lượng và $I$ thay cho tốc độ. Vậy hình ảnh chiếc xe hàng ở @sec:lac-lr là hợp lí. Một vật có khối lượng chống lại sự thay đổi tốc độ, và một cuộn dây chống lại sự thay đổi dòng điện. Một vật đang chuyển động tiếp tục chuyển động khi không có lực, và một dòng điện trong một cuộn dây không có điện trở tiếp tục chạy khi không có nguồn. @sec:lac-lc dùng sự tương tự này.

## Năng lượng nằm trong từ trường

Chương 4 đã tìm ra rằng một tụ điện tích trữ năng lượng trong điện trường của nó, với mật độ năng lượng $u_E = \varepsilon_0E^2/2$ (@eq:pot-energy-density). Một cuộn dây làm điều tương tự với từ trường của nó.

::: derivation der:lac-energy-density (Mật độ năng lượng của từ trường)
Lấy một ống dây dài gồm $N$ vòng, chiều dài $\ell$ và diện tích mặt cắt $A$, như trong @fig:lac-energy-density (a). Từ trường của nó, $B = \mu_0NI/\ell$, là đều bên trong và gần bằng không bên ngoài. Thay @eq:lac-solenoid vào @eq:lac-inductor-energy:
$$ U = \frac12\,\frac{\mu_0N^2A}{\ell}\,I^2 = \frac{1}{2\mu_0}\left(\frac{\mu_0NI}{\ell}\right)^2A\ell = \frac{B^2}{2\mu_0}\,A\ell . $$
Thể tích của từ trường là $A\ell$. Vậy năng lượng trên một đơn vị thể tích là
$$ u_B = \frac{B^2}{2\mu_0} . $$ {#eq:lac-energy-density}
:::

Ta đã tìm ra @eq:lac-energy-density cho một dạng từ trường, từ trường đều của một ống dây, nhưng nó đúng với mọi dạng từ trường. Tại một điểm trong chân không có từ trường $B$, **mật độ năng lượng từ trường** là $u_B = B^2/(2\mu_0)$. Chứng minh tổng quát dùng các phương trình Maxwell [@griffiths2017]. Với một từ trường không đều, năng lượng của từ trường là tích phân của $u_B$ theo thể tích, và nó bằng $\tfrac12 LI^2$.

::: figure fig:lac-energy-density {fig=e1-11-energy-density width=1}
(a) Một ống dây dài cắt dọc theo trục của nó. Từ trường $\mathbf{B}$ là đều trong thể tích tô màu, có diện tích mặt cắt $A$ và chiều dài $\ell$, và gần bằng không bên ngoài. Vậy năng lượng $\tfrac12 LI^2$ chiếm thể tích $A\ell$. (b) Năng lượng trên một đơn vị thể tích của bốn trường, trên thang logarit. Các trường đó là từ trường của Trái Đất, điện trường làm không khí khô bị đánh thủng, một từ trường $\qty{1}{T}$, và từ trường của một nam châm MRI.
:::

::: example ex:lac-field-energy (Từ trường và điện trường)
So sánh mật độ năng lượng của một từ trường $B = \qty{1.0}{T}$, từ trường của một nam châm mạnh trong phòng thí nghiệm, với mật độ năng lượng của một điện trường $E = \qty{3.0e6}{V/m}$. Không khí bị đánh thủng ở gần điện trường này, nên nó gần như là điện trường lớn nhất trong không khí.

Ước lượng trước: $1/(2\mu_0)$ cỡ $\qty{4e5}{}$ trong hệ SI, và $\varepsilon_0/2$ cỡ $\qty{4e-12}{}$, nên từ trường tích trữ nhiều hơn rất nhiều lần.

@eq:lac-energy-density cho
$$ u_B = \frac{B^2}{2\mu_0} = \qty{3.98e5}{J/m^3} , $$
và @eq:pot-energy-density cho
$$ u_E = \frac{\varepsilon_0E^2}{2} = \qty{39.8}{J/m^3} . $$
Từ trường tích trữ năng lượng trên một đơn vị thể tích lớn gấp khoảng mười nghìn lần. Đây là một lí do để động cơ điện và máy phát điện hoạt động bằng từ trường. @fig:lac-energy-density (b) so sánh hai trường này với các trường khác. Kiểm tra đơn vị: $\mathrm{T^2}/(\mathrm{N/A^2}) = (\mathrm{N/(A\,m)})^2\,\mathrm{A^2/N} = \mathrm{N/m^2} = \mathrm{J/m^3}$.
:::

::: estimate est:lac-mri (Năng lượng của một nam châm MRI)
Một [máy chụp cộng hưởng từ]{.idx key="nam châm MRI!năng lượng của"} (MRI) trong bệnh viện có một cuộn dây siêu dẫn với từ trường khoảng $B = \qty{3.0}{T}$. Coi từ trường là đều trong một hình trụ bán kính $r = \qty{0.50}{m}$ và chiều dài $\ell = \qty{1.6}{m}$. Năng lượng của từ trường là
$$ U = \frac{B^2}{2\mu_0}\,\pi r^2\ell \approx \qty{4.5e6}{J} . $$
Một chiếc ô tô khối lượng $m = \qty{1500}{kg}$ có động năng này thì có tốc độ
$$ v = \sqrt{\frac{2U}{m}} \approx \qty{80}{m/s} , $$
khoảng 280 km/h. Cuộn dây không có điện trở, nên dòng điện chạy trong nhiều năm mà không cần nguồn. Nếu một phần của cuộn dây thôi là [chất siêu dẫn]{.idx sub="nam châm mất siêu dẫn"}, nó có điện trở, và năng lượng biến thành nhiệt trong vài giây. Cuộn dây phải được chế tạo sao cho lượng nhiệt này lan ra trên toàn bộ cuộn dây.
:::

## Hai cuộn dây và tính đối xứng của M

@sec:lac-inductance đã phát biểu rằng $M_{12} = M_{21}$, và không có sự đối xứng nào của hai cuộn dây giải thích điều này: một cuộn có thể lớn, cuộn kia có thể nhỏ. Năng lượng của từ trường cho thấy vì sao nó đúng.

::: derivation der:lac-mutual-symmetry (Vì sao hai hệ số hỗ cảm bằng nhau)
Hai cuộn dây lúc đầu không có dòng điện. Ta đưa chúng tới các dòng điện $I_1$ và $I_2$ theo hai thứ tự, @fig:lac-two-orders.

Thứ tự 1. Để cuộn 2 hở mạch và tăng $I_1$ từ 0 tới giá trị cuối của nó. Nguồn của cuộn 1 thực hiện công $\tfrac12 L_1I_1^2$. Sau đó tăng $I_2$ từ 0, và giữ $I_1$ không đổi. Nguồn của cuộn 2 thực hiện công $\tfrac12 L_2I_2^2$. $I_2$ biến thiên cũng sinh ra suất điện động $-M_{12}\,\mathrm{d}I_2/\mathrm{d}t$ trong cuộn 1, nên nguồn của cuộn 1 phải thực hiện thêm công
$$ \int M_{12}\frac{\mathrm{d}I_2}{\mathrm{d}t}\,I_1\,\mathrm{d}t = M_{12}I_1I_2 . $$
Thứ tự 2 cũng như vậy với hai cuộn theo thứ tự ngược lại, và nó cho $M_{21}I_1I_2$ thay cho $M_{12}I_1I_2$.

Trạng thái cuối là như nhau theo cả hai thứ tự: cùng các dòng điện tạo ra cùng từ trường, với cùng năng lượng. Nếu hai thứ tự cần công khác nhau, ta có thể đi theo thứ tự tốn ít công hơn rồi quay về ngược theo thứ tự kia, và mỗi chu trình sẽ cho năng lượng từ hư không. Vậy $M_{12} = M_{21} = M$, và năng lượng của hai cuộn dây là
$$ U = \frac12 L_1I_1^2 + \frac12 L_2I_2^2 + MI_1I_2 . $$ {#eq:lac-two-coil-energy}
:::

::: figure fig:lac-two-orders {fig=e1-11-two-orders width=0.75}
Hai cách đưa hai cuộn dây từ trạng thái không có dòng điện tới các dòng điện $I_1$ và $I_2$, vẽ trong mặt phẳng của hai dòng điện. Thứ tự 1 (nét liền): trước tiên là $I_1$ với cuộn 2 hở mạch, sau đó là $I_2$ với $I_1$ không đổi. Thứ tự 2 (nét đứt): trước tiên là $I_2$, sau đó là $I_1$. Công trên mỗi đoạn được ghi bên cạnh nó. Hai thứ tự kết thúc ở cùng một trạng thái.
:::

Dấu của $M$ phụ thuộc vào chiều mà ta chọn để tính các dòng điện. Khi từ thông của hai dòng điện cộng vào nhau trong mỗi cuộn, $M$ dương. Khi chúng triệt tiêu nhau một phần, $M$ âm, và số hạng cuối của @eq:lac-two-coil-energy cũng âm.

Năng lượng của một trường không bao giờ âm, vì $u_B \ge 0$ tại mỗi điểm. Vậy @eq:lac-two-coil-energy dương hoặc bằng không với mọi cặp dòng điện. Viết $I_2 = -xI_1$ với một số $x$:
$$ U = \frac12 I_1^2\left(L_1 - 2Mx + L_2x^2\right) . $$
Biểu thức trong ngoặc nhỏ nhất tại $x = M/L_2$, nơi nó bằng $L_1 - M^2/L_2$. Giá trị này không được âm, nên
$$ M^2 \le L_1L_2 . $$ {#eq:lac-m-bound}
Hai cuộn dây trên cùng một vòng sắt, như trong [máy biến áp lí tưởng]{.idx key="máy biến áp!lí tưởng"} của @sec:far-transformer, đạt tới giới hạn này. Ở đó, mỗi vòng có cùng một từ thông, và từ thông này tỉ lệ với số vòng nhân với dòng điện. Vậy $L_1$ tỉ lệ với $N_1^2$, $L_2$ với $N_2^2$ và $M$ với $N_1N_2$, với cùng một hệ số, và $M^2 = L_1L_2$.

::: check chk:lac-energy
1. Một cuộn dây $\qty{0.20}{H}$ có dòng điện $\qty{3.0}{A}$. Nó tích trữ bao nhiêu năng lượng?
2. Dòng điện trong một cuộn dây tăng gấp đôi. Năng lượng của nó thay đổi bao nhiêu lần?
3. Tìm năng lượng trên một đơn vị thể tích của một từ trường $\qty{0.10}{T}$.
:::
