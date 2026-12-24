---
title: "Đạo hàm riêng trong nhiệt động lực học"
source: content/T1-thermal-physics/11-maxwell-relations/01-mxr-derivatives.md
source_hash: "4ed64e69"
translator: agent
reviewed_by: ""
---

Năng lượng của một khối khí thay đổi nhanh đến đâu khi nó giãn nở? Câu hỏi này chưa có lời đáp chừng nào ta chưa nói đại lượng nào khác được giữ cố định. Lấy một mol nitơ ở \qty{300}{K} trong \qty{24.94}{L}, khi đó áp suất của nó là \qty{1.000}{bar}. Nó gần với khí lí tưởng, và năng lượng chỉ phụ thuộc vào nhiệt độ.

Cho khí giãn nở trong một xilanh đặt trong bể nước, để nhiệt độ giữ ở \qty{300}{K}. Năng lượng của nó không đổi chút nào. Giờ cho cùng khối khí ấy giãn nở từ cùng trạng thái, nhưng sau một thành cách nhiệt và thật chậm, để không có nhiệt đi vào và không có entropy sinh ra. Entropy của nó giữ nguyên. Khí đẩy pit-tông và sinh công, nên năng lượng giảm. Theo @eq:ent-fundamental với $\mathrm{d}S = 0$, $\mathrm{d}U = -p\,\mathrm{d}V$. Năng lượng giảm \qty{100}{J} cho mỗi lít, vì \qty{1}{bar} nhân \qty{1}{L} là \qty{100}{J}. @fig:mxr-held vẽ hai con đường ấy.

::: figure fig:mxr-held {fig=t1-11-held width=1}
Một mol nitơ, coi là khí lí tưởng, giãn nở từ trạng thái A ở \qty{300}{K} và \qty{24.94}{L}. (a) Đường đẳng nhiệt và đường đoạn nhiệt qua A trên giản đồ $p$-$V$. (b) Năng lượng dọc theo mỗi đường. Ở nhiệt độ không đổi nó giữ ở \qty{6.24}{kJ}. Ở entropy không đổi nó giảm, với độ dốc $-p = \qty{-100}{J/L}$ tại A.
:::

Vậy "độ dốc của $U$ theo $V$" tự nó chẳng có nghĩa gì. Một trạng thái của khí có hai biến tự do, và độ dốc theo một biến phải nói rõ biến kia được giữ cố định. Nhiệt động lực học ghi biến được giữ cố định thành chỉ số dưới:
$$ \left(\frac{\partial U}{\partial V}\right)_T = 0 , \qquad \left(\frac{\partial U}{\partial V}\right)_S = -p \qquad\text{với khí lí tưởng.} $$
Mỗi biểu thức là một đạo hàm riêng (math3:N2). Biểu thức thứ nhất giữ $T$, biểu thức thứ hai giữ $S$. Trong cơ học, các biến còn lại của một hàm thường đã rõ, nên người ta bỏ chỉ số dưới. Trong nhiệt động lực học thì không bao giờ được bỏ.

## Hai quy tắc cho ba biến

Ba biến bất kì của một khối khí, chẳng hạn $p$, $V$ và $T$, ràng buộc với nhau qua phương trình trạng thái. Gọi chúng là $x$, $y$ và $z$, với $z$ là hàm của $x$ và $y$. Một bước nhỏ làm $z$ thay đổi
$$ \mathrm{d}z = \left(\frac{\partial z}{\partial x}\right)_y \mathrm{d}x + \left(\frac{\partial z}{\partial y}\right)_x \mathrm{d}y . $$ {#eq:mxr-dz}
Hai quy tắc suy ra từ chỉ một dòng này.

::: derivation der:mxr-cyclic (Quy tắc nghịch đảo và quy tắc vòng)
Giữ $y$ cố định, để $\mathrm{d}y = 0$. Khi đó @eq:mxr-dz cho $\mathrm{d}z = (\partial z/\partial x)_y\,\mathrm{d}x$, và đọc ngược cùng bước ấy ta được $\mathrm{d}x$ theo $\mathrm{d}z$:
$$ \left(\frac{\partial x}{\partial z}\right)_y = \frac{1}{(\partial z/\partial x)_y} . $$ {#eq:mxr-reciprocal}
Giờ thay vào đó giữ $z$ cố định, để $\mathrm{d}z = 0$ trong khi cả $x$ lẫn $y$ đều thay đổi. @eq:mxr-dz trở thành
$$ 0 = \left(\frac{\partial z}{\partial x}\right)_y \mathrm{d}x + \left(\frac{\partial z}{\partial y}\right)_x \mathrm{d}y , \qquad\text{nên}\qquad \left(\frac{\partial y}{\partial x}\right)_z = -\frac{(\partial z/\partial x)_y}{(\partial z/\partial y)_x} . $$
Lật độ dốc ở mẫu số bằng @eq:mxr-reciprocal, rồi chuyển tất cả về một vế:
$$ \left(\frac{\partial x}{\partial y}\right)_z \left(\frac{\partial y}{\partial z}\right)_x \left(\frac{\partial z}{\partial x}\right)_y = -1 . $$ {#eq:mxr-cyclic}
:::

::: lean der:mxr-cyclic
Lean kiểm tra cả hai quy tắc tại một điểm mà hai độ dốc của $z$ khác không. Ở lân cận điểm này, mỗi đại lượng được viết thành hàm của hai đại lượng kia. Theo giả thiết, các hàm này có đạo hàm. Bằng quy tắc đạo hàm của hàm hợp trong Mathlib, Lean chỉ ra @eq:mxr-reciprocal và tích của ba độ dốc bằng $-1$.
:::

Dấu trừ làm ai cũng ngạc nhiên một lần. Hãy kiểm tra nó với khí lí tưởng, $p = nRT/V$. Ở $T$ không đổi, $(\partial p/\partial V)_T = -p/V$. Ở $p$ không đổi, $V = nRT/p$, nên $(\partial V/\partial T)_p = V/T$. Ở $V$ không đổi, $(\partial T/\partial p)_V = T/p$. Tích của chúng là $(-p/V)(V/T)(T/p) = -1$.

## Vật đáp lại nhiệt và áp suất ra sao

Hai độ dốc của thể tích mô tả cách mọi vật đáp lại thế giới quanh nó. Người ta đo chúng trên bàn thí nghiệm bằng nhiệt kế, áp kế và cân.

::: definition def:mxr-response (Hệ số nở khối và hệ số nén đẳng nhiệt)
Phần thể tích của một vật tăng thêm cho mỗi kelvin, ở áp suất không đổi, gọi là **hệ số nở khối**. Phần thể tích giảm đi cho mỗi pascal, ở nhiệt độ không đổi, gọi là **hệ số nén đẳng nhiệt**:
$$ \alpha_V = \frac{1}{V}\left(\frac{\partial V}{\partial T}\right)_p , \qquad \kappa_T = -\frac{1}{V}\left(\frac{\partial V}{\partial p}\right)_T . $$ {#eq:mxr-alpha-kappa}
Dấu trừ làm $\kappa_T$ dương, vì vật co lại khi bị nén. Sách cũ gọi $\alpha_V$ là hệ số giãn nở thể tích.
:::

Với khí lí tưởng, các độ dốc ở trên cho $\alpha_V = 1/T$ và $\kappa_T = 1/p$. Ở \qty{300}{K} và \qty{1}{bar}, đó là \qty{3.3e-3}{K^{-1}} và \qty{1.0e-5}{Pa^{-1}}. Nước lỏng ở \qty{25}{°C} cứng hơn nhiều. Số liệu NIST của @fig:mxr-water-alpha cho $\alpha_V = \qty{2.57e-4}{K^{-1}}$ và $\kappa_T = \qty{4.52e-10}{Pa^{-1}}$ [@lemmon2026]. Nước còn có một điểm lạ nổi tiếng. Dưới \qty{3.98}{°C}, thể tích của nó co lại khi ấm lên, và $\alpha_V$ âm.

::: figure fig:mxr-water-alpha {fig=t1-11-water-alpha width=1}
Nước lỏng ở \qty{0.101325}{MPa}, theo NIST WebBook [@lemmon2026]. (a) Khối lượng riêng theo nhiệt độ, với giá trị lớn nhất \qty{999.975}{kg/m^3} gần \qty{277.13}{K}. (b) Hệ số nở khối $\alpha_V$, tính từ độ dốc của khối lượng riêng. Nó âm dưới \qty{277.13}{K}, tức \qty{3.98}{°C}.
:::

Các độ dốc trên @fig:mxr-water-alpha được tính từ số liệu bằng hiệu số. Khối lượng riêng ở \qty{297.15}{K} và ở \qty{299.15}{K} cho độ dốc ở \qty{298.15}{K}. Một đường đẳng áp thứ hai, cao hơn \qty{0.1}{MPa}, cho $\kappa_T$ theo cùng cách.

::: example ex:mxr-vessel (Nước được đun nóng trong bình thép đầy)
Một bình thép được đổ đầy nước ở \qty{25}{°C} tới miệng rồi đậy kín. Sau đó bình được làm ấm thêm \qty{1}{K}. Coi thép là cứng tuyệt đối. Tìm độ tăng áp suất.

*Giải.* Thể tích không đổi, nên ta cần $(\partial p/\partial T)_V$. Không ai đo trực tiếp nó, nhưng quy tắc vòng @eq:mxr-cyclic với $x = p$, $y = T$ và $z = V$ biến nó thành hai độ dốc của @eq:mxr-alpha-kappa:
$$ \left(\frac{\partial p}{\partial T}\right)_V = -\frac{(\partial V/\partial T)_p}{(\partial V/\partial p)_T} = \frac{\alpha_V}{\kappa_T} = \frac{2.57 \times 10^{-4}}{4.52 \times 10^{-10}} = \qty{5.69e5}{Pa/K} . $$
Một kelvin làm áp suất tăng \qty{5.7}{bar}.

*Kiểm tra.* Với khí lí tưởng, cùng tỉ số ấy là $(1/T)/(1/p) = p/T$, tức \qty{333}{Pa/K} ở \qty{300}{K} và \qty{1}{bar}. Đó chính là định luật chất khí, và áp suất của nước tăng nhanh gấp 1700 lần. Thép thật có co giãn đôi chút, nên độ tăng thật nhỏ hơn một ít. Dù vậy, đó vẫn là lí do một ống kín đầy nước có thể vỡ dưới nắng.
:::

@fig:mxr-vessel vẽ hai bước nằm sau tỉ số này. Trước hết cho nước ấm lên ở áp suất không đổi, để nó nở thêm $V\alpha_V\,\mathrm{d}T$. Rồi nén nó trở lại ở nhiệt độ không đổi. Việc ấy cần bước áp suất $\alpha_V\,\mathrm{d}T/\kappa_T$, và trạng thái cuối là nước ấm trong bình đầy.

::: figure fig:mxr-vessel {fig=t1-11-vessel width=1}
(a) Nước đầy một bình thép đậy kín. (b) Sự nóng lên \qty{1}{K} của nước ở thể tích không đổi, tách thành hai bước. Ở áp suất không đổi nó nở thêm $V\alpha_V\,\mathrm{d}T$. Ở nhiệt độ không đổi, một độ tăng áp suất $\alpha_V\,\mathrm{d}T/\kappa_T = \qty{5.69}{bar}$ nén nó về thể tích ban đầu.
:::

::: check chk:mxr-derivatives
1. Một mol khí lí tưởng ở \qty{400}{K} chiếm \qty{20}{L}. Tìm $(\partial U/\partial V)_T$ và $(\partial U/\partial V)_S$.
2. Với $p = nRT/V$, tìm $(\partial V/\partial p)_T$, và kiểm tra rằng nó bằng $1/(\partial p/\partial V)_T$.
3. Tìm $\alpha_V$ và $\kappa_T$ của khí lí tưởng ở \qty{350}{K} và \qty{2.0}{bar}.
4. Nước ở \qty{2}{°C} có $\alpha_V$ âm. Áp suất trong một bình kín đầy nước ấy thay đổi thế nào khi nước ấm lên một chút?
:::
