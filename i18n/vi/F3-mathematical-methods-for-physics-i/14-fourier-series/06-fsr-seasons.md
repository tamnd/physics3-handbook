---
title: Các mùa trong không khí
source: content/F3-mathematical-methods-for-physics-i/14-fourier-series/06-fsr-seasons.md
source_hash: "96a6c874"
translator: agent
reviewed_by: ""
---

Mỗi năm, từ tháng Năm tới tháng Chín, không khí ở Hawaii mất đi một phần khí cacbon điôxit. Tới tháng Năm năm sau, nó lấy lại đủ, và còn thêm một chút. Charles David Keeling bắt đầu đo lượng khí này ở Mauna Loa vào năm 1958. Chỉ sau vài năm, ông đã thấy cả hai phần của sự thay đổi: một chu kì trong mỗi năm, và mức tăng đều đặn từ năm này qua năm khác [@keeling1976]. Ở Chương 10 ta đã khớp một đường thẳng với các giá trị trung bình hằng năm. Ở đây ta dùng các giá trị trung bình hằng tháng và viết chu kì hằng năm thành một chuỗi Fourier có chu kì một năm.

## Chuỗi số liệu và xu hướng

Bộ dữ liệu `mauna-loa-co2` chứa các giá trị trung bình hằng tháng từ 2015 tới 2024, gồm 120 giá trị, mỗi giá trị kèm theo độ bất định chuẩn [@noaagml2026]. Các độ bất định nằm trong khoảng từ \qty{0.08}{µmol/mol} tới \qty{0.51}{µmol/mol}, trung bình là \qty{0.23}{µmol/mol}. Chuỗi số liệu tăng từ \qty{400.18}{µmol/mol} vào tháng Một năm 2015 lên \qty{425.4}{µmol/mol} vào tháng Mười Hai năm 2024, và mỗi năm lại lên xuống một lần, như @fig:fsr-co2-record a cho thấy.

Mức tăng không tuần hoàn, nên trước hết ta bỏ nó đi. Dùng phương pháp của @sec:mtx-structures, với thời gian $t$ tính bằng năm và lấy gốc ở năm 2020, ta được đường thẳng bình phương tối thiểu
$$ y(t) = \qty{412.74}{µmol/mol} + \qty{2.458}{µmol/mol} \times (t - 2020) . $$
Lấy chuỗi số liệu trừ đường thẳng, ta được chuỗi đã bỏ xu hướng $r(t)$ trong @fig:fsr-co2-record b, có giá trị hiệu dụng \qty{2.24}{µmol/mol}. Nhìn vào hình, nó tuần hoàn với chu kì $T = \qty{1}{yr}$.

::: figure fig:fsr-co2-record {fig=f3-14-co2-record width=1}
Mười năm số liệu trung bình hằng tháng của khí cacbon điôxit ở Mauna Loa, từ `mauna-loa-co2` [@noaagml2026]. (a) Các giá trị trung bình hằng tháng và đường thẳng bình phương tối thiểu. (b) Chuỗi số liệu trừ đường thẳng, với độ bất định chuẩn của mỗi tháng, và chu kì hằng năm với hai hoạ âm (màu nhấn). (c) Các phần dư, là các điểm của (b) trừ chu kì. Chúng lớn hơn các độ bất định, và thay đổi chậm từ năm này qua năm khác.
:::

## Các hệ số từ các mẫu

Muốn tính tích phân, ta cần $r(t)$ tại mọi thời điểm, nhưng ta chỉ có 120 mẫu $r_k$, mỗi mẫu ở giữa một tháng, tại $t_k$. Vì vậy ta thay tích phân trong @eq:fsr-coefficients bằng giá trị trung bình trên các mẫu:
$$ a_n = \frac{2}{120}\sum_{k=1}^{120} r_k \cos\left(2\pi n t_k\right) , \qquad b_n = \frac{2}{120}\sum_{k=1}^{120} r_k \sin\left(2\pi n t_k\right) , $$ {#eq:fsr-sampled-coefficients}
với $t_k$ tính bằng năm. Các mẫu cách đều nhau và trải trên những chu kì trọn vẹn, 12 mẫu mỗi năm. Với các mẫu như vậy, tính trực giao ở @eq:fsr-orthogonality cũng đúng cho các tổng, với các hoạ âm tới 5. Vậy mỗi tổng tách ra đúng một hệ số, giống như tích phân. Bạn sẽ chứng tỏ điều này cho 12 mẫu ở @exr:fsr-sampled-orthogonality.

::: example ex:fsr-co2-cycle (Chu kì hằng năm của khí cacbon điôxit)
Tìm hai hoạ âm đầu tiên của chuỗi đã bỏ xu hướng. Chúng giải thích được bao nhiêu phần sự biến thiên, và khí cacbon điôxit cao nhất, thấp nhất vào lúc nào trong năm?

*Các hệ số.* Các tổng @eq:fsr-sampled-coefficients cho $a_1 = -0{,}86$ và $b_1 = 2{,}80$, nên biên độ là $A_1 = \qty{2.93}{µmol/mol}$, căn bậc hai của $0{,}86^2 + 2{,}80^2$. Chúng cho $a_2 = 0{,}73$ và $b_2 = -0{,}63$, nên $A_2 = \qty{0.96}{µmol/mol}$. Các hoạ âm 3 và 4 có biên độ \qty{0.03}{µmol/mol} và \qty{0.08}{µmol/mol}.

*Công suất.* Theo @eq:fsr-parseval, hoạ âm 1 mang $2{,}93^2/2 = 4{,}29$ trong trung bình bình phương $2{,}24^2 = 5{,}03$, tức 85,3 phần trăm. Hoạ âm 2 mang 9,2 phần trăm. Cả hai cùng giải thích 94,5 phần trăm sự biến thiên.

*Thời điểm.* Tổng của hai hoạ âm có cực đại \qty{3.22}{µmol/mol} tại 4,53 tháng sau đầu năm, vào giữa tháng Năm. Cực tiểu của nó, \qty{-3.54}{µmol/mol}, ở 8,87 tháng, vào cuối tháng Chín. Từ đỉnh tới đáy là \qty{6.76}{µmol/mol}.

*Kiểm tra.* Giá trị trung bình của mười tháng Năm trong @fig:fsr-co2-cycle a là \qty{3.22}{µmol/mol}, và giá trị trung bình của mười tháng Chín là \qty{-3.42}{µmol/mol}, gần với các giá trị của đường khớp.
:::

::: figure fig:fsr-co2-cycle {fig=f3-14-co2-cycle width=1 interactive=fsr-seasons}
Chu kì hằng năm. (a) Mười năm của chuỗi đã bỏ xu hướng gộp vào một năm, mỗi chấm nằm ở tháng của mình. Đường nét đứt chỉ gồm hoạ âm thứ nhất, đường màu nhấn là tổng của hai hoạ âm đầu tiên. (b) Biên độ của bốn hoạ âm đầu tiên tính bằng µmol/mol.
:::

Chu kì không phải là một sóng sin thuần. Từ đỉnh vào tháng Năm tới đáy vào tháng Chín mất khoảng 4,3 tháng, còn đi lên trở lại mất 7,7 tháng. Chính hoạ âm thứ hai làm đường cong lệch như vậy. Nguyên nhân là cây cối ở nửa phía bắc Trái Đất, nơi có phần lớn đất liền. Từ tháng Năm tới tháng Chín cây lớn lên, và chúng hút khí cacbon điôxit nhanh hơn sự phân hủy trả khí này lại. Trong mùa đông, sự phân hủy thắng thế, và khí cacbon điôxit trở lại dần dần.

## Các phần dư cho biết gì

Với một hoạ âm, giá trị hiệu dụng của các phần dư là \qty{0.86}{µmol/mol}. Với hai hoạ âm, nó là \qty{0.53}{µmol/mol}, và phần dư lớn nhất là \qty{1.36}{µmol/mol}. Giá trị hiệu dụng \qty{0.53}{µmol/mol} vẫn lớn hơn hai lần độ bất định trung bình, \qty{0.23}{µmol/mol}. Thêm hoạ âm cũng không giúp được gì, vì các hoạ âm 3 và 4 gần như bằng không. Vậy các phần dư quá lớn để là nhiễu của phép đo, và chúng cũng không thuộc chu kì hằng năm.

Hãy nhìn các phần dư trong @fig:fsr-co2-record c. Chúng thay đổi chậm, và các tháng kề nhau phần lớn có phần dư cùng dấu. Phần dư trung bình của mỗi năm là \qty{-0.67}{µmol/mol} vào năm 2015, \qty{+0.28}{µmol/mol} vào năm 2016 và \qty{+0.81}{µmol/mol} vào năm 2024, còn các năm ở giữa có giá trị nhỏ hơn. Vậy mức tăng không giống nhau giữa các năm. Giá trị trung bình hằng năm tăng \qty{3.40}{µmol/mol} từ 2015 tới 2016 và \qty{3.52}{µmol/mol} từ 2023 tới 2024, nhưng chỉ \qty{1.96}{µmol/mol} từ 2017 tới 2018. Mức tăng trung bình là \qty{2.46}{µmol/mol} mỗi năm. Trong mười năm này, dùng một parabol thay cho đường thẳng cũng không làm các phần dư thay đổi nhiều, như @exr:fsr-co2-quadratic cho thấy. Một chuỗi Fourier có chu kì một năm mô tả phần lặp lại mỗi năm. Phần không lặp lại, tức là những thay đổi từ năm này sang năm sau, nằm lại trong các phần dư.

Hai chương trình của M2 tính giúp bạn các tổng này. Chương trình mô phỏng `series` của M2, Chương 8 tính các tổng riêng của sóng vuông và của một dây gảy, với độ vọt lố Gibbs và đẳng thức Parseval. Chương trình mô phỏng `fourier` của M2, Chương 9 tìm phổ của một tín hiệu được lấy mẫu, chẳng hạn một tháng thủy triều ở Boston. Bạn hãy chạy chúng để kiểm tra các con số trong chương này.

::: check chk:fsr-seasons
1. Hoạ âm thứ nhất có $a_1 = -0{,}86$ và $b_1 = 2{,}80$. Nó cao nhất vào tháng nào?
2. Nếu mỗi năm bạn chỉ lấy 4 mẫu của một tín hiệu có chu kì một năm, bạn còn tìm được những hoạ âm nào?
3. Vì sao ta bỏ xu hướng trước khi tìm các hệ số Fourier?
:::
