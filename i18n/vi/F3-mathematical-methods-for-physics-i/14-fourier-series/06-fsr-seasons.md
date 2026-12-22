---
title: Các mùa trong không khí
source: content/F3-mathematical-methods-for-physics-i/14-fourier-series/06-fsr-seasons.md
source_hash: "8c8afb1d"
translator: agent
reviewed_by: ""
---

Charles David Keeling bắt đầu đo khí cacbon điôxit trong không khí ở Mauna Loa, Hawaii, vào năm 1958. Chỉ sau vài năm, ông thấy hai điều: một mức tăng đều từ năm này qua năm khác, và một chu kì trong mỗi năm [@keeling1976]. Chương 10 khớp một đường thẳng với các giá trị trung bình hằng năm. Trong mục này chúng ta lấy các giá trị trung bình hằng tháng và tìm chu kì hằng năm dưới dạng một chuỗi Fourier với chu kì một năm.

## Chuỗi số liệu và xu hướng

Bộ dữ liệu `mauna-loa-co2` chứa các giá trị trung bình hằng tháng từ 2015 tới 2024, gồm 120 giá trị, mỗi giá trị có độ không đảm bảo chuẩn của nó [@noaagml2026]. Các độ không đảm bảo nằm từ \qty{0.08}{µmol/mol} tới \qty{0.51}{µmol/mol}, với giá trị trung bình \qty{0.23}{µmol/mol}. Chuỗi số liệu tăng từ \qty{400.18}{µmol/mol} vào tháng Một năm 2015 lên \qty{425.4}{µmol/mol} vào tháng Mười Hai năm 2024, và nó dao động lên xuống mỗi năm, như @fig:fsr-co2-record a cho thấy.

Mức tăng không tuần hoàn, nên chúng ta bỏ nó đi trước. Đường thẳng bình phương tối thiểu, theo phương pháp của @sec:mtx-structures với thời gian $t$ tính bằng năm kể từ 2020, là
$$ y(t) = \qty{412.74}{µmol/mol} + \qty{2.458}{µmol/mol} \times (t - 2020) . $$
Chuỗi số liệu trừ đường thẳng, tức chuỗi đã bỏ xu hướng $r(t)$ trong @fig:fsr-co2-record b, có giá trị hiệu dụng \qty{2.24}{µmol/mol}. Nó trông tuần hoàn với chu kì $T = \qty{1}{yr}$.

::: figure fig:fsr-co2-record {fig=f3-14-co2-record width=1}
Mười năm số liệu trung bình hằng tháng của khí cacbon điôxit ở Mauna Loa, từ `mauna-loa-co2` [@noaagml2026]. (a) Các giá trị trung bình hằng tháng và đường thẳng bình phương tối thiểu. (b) Chuỗi số liệu trừ đường thẳng, với độ không đảm bảo chuẩn của mỗi tháng, và chu kì hằng năm với hai hoạ âm (màu nhấn). (c) Các phần dư, là các điểm của (b) trừ chu kì. Chúng lớn hơn các độ không đảm bảo, và chúng thay đổi chậm từ năm này qua năm khác.
:::

## Các hệ số từ các mẫu

Chúng ta không có $r(t)$ tại mọi thời điểm. Chúng ta có 120 mẫu $r_k$, mỗi mẫu ở giữa một tháng, tại $t_k$. Thay tích phân trong @eq:fsr-coefficients bằng giá trị trung bình trên các mẫu:
$$ a_n = \frac{2}{120}\sum_{k=1}^{120} r_k \cos\left(2\pi n t_k\right) , \qquad b_n = \frac{2}{120}\sum_{k=1}^{120} r_k \sin\left(2\pi n t_k\right) , $$ {#eq:fsr-sampled-coefficients}
với $t_k$ tính bằng năm. Các mẫu cách đều nhau trên các chu kì trọn vẹn, 12 mẫu mỗi năm. Với các mẫu như vậy, tính trực giao của @eq:fsr-orthogonality cũng đúng cho các tổng, với các hoạ âm tới 5. Vậy mỗi tổng lấy ra một hệ số, như tích phân. @exr:fsr-sampled-orthogonality yêu cầu bạn chứng tỏ điều này cho 12 mẫu.

::: example ex:fsr-co2-cycle (Chu kì hằng năm của khí cacbon điôxit)
Tìm hai hoạ âm đầu tiên của chuỗi đã bỏ xu hướng. Biên độ của chu kì hằng năm là bao nhiêu, nó giải thích phần nào của sự biến thiên, và vào lúc nào trong năm thì khí cacbon điôxit cao nhất và thấp nhất?

*Các hệ số.* Các tổng @eq:fsr-sampled-coefficients cho $a_1 = -0{,}86$ và $b_1 = 2{,}80$, nên biên độ là $A_1 = \qty{2.93}{µmol/mol}$, căn bậc hai của $0{,}86^2 + 2{,}80^2$. Chúng cho $a_2 = 0{,}73$ và $b_2 = -0{,}63$, nên $A_2 = \qty{0.96}{µmol/mol}$. Các hoạ âm 3 và 4 có \qty{0.03}{µmol/mol} và \qty{0.08}{µmol/mol}.

*Công suất.* Theo @eq:fsr-parseval, hoạ âm 1 mang $2{,}93^2/2 = 4{,}29$ trong trung bình bình phương $2{,}24^2 = 5{,}03$, tức 85,3 phần trăm. Hoạ âm 2 mang 9,2 phần trăm. Cùng nhau chúng giải thích 94,5 phần trăm của sự biến thiên.

*Thời điểm.* Tổng của hai hoạ âm có cực đại \qty{3.22}{µmol/mol} tại 4,53 tháng sau đầu năm, vào giữa tháng Năm. Cực tiểu của nó, \qty{-3.54}{µmol/mol}, ở 8,87 tháng, vào cuối tháng Chín. Từ đỉnh tới đáy là \qty{6.76}{µmol/mol}.

*Kiểm tra.* Giá trị trung bình của mười tháng Năm trong @fig:fsr-co2-cycle a là \qty{3.22}{µmol/mol}, và giá trị trung bình của mười tháng Chín là \qty{-3.42}{µmol/mol}, gần với phép khớp.
:::

::: figure fig:fsr-co2-cycle {fig=f3-14-co2-cycle width=1 interactive=fsr-seasons}
Chu kì hằng năm. (a) Mười năm của chuỗi đã bỏ xu hướng gộp vào một năm, mỗi chấm ở tháng của nó, với chỉ hoạ âm thứ nhất (nét đứt) và tổng của hai hoạ âm đầu tiên (màu nhấn). (b) Biên độ của bốn hoạ âm đầu tiên tính bằng µmol/mol. Trong hình động bạn chọn số hoạ âm và các năm, và bạn thấy phép khớp và các phần dư thay đổi.
:::

Chu kì không phải là một sóng sin thuần. Từ đỉnh vào tháng Năm tới đáy vào tháng Chín mất khoảng 4,3 tháng, và quá trình đi lên trở lại mất 7,7 tháng. Hoạ âm thứ hai cho đường cong dạng lệch này. Nguyên nhân là cây cối của nửa phía bắc Trái Đất, nơi có phần lớn đất liền. Từ tháng Năm tới tháng Chín chúng lớn lên, và chúng lấy khí cacbon điôxit từ không khí nhanh hơn phần còn lại của năm trả nó lại. Trong mùa đông, lá rụng phân huỷ và trả nó lại một cách chậm chạp.

## Các phần dư cho biết gì

Với một hoạ âm, giá trị hiệu dụng của các phần dư là \qty{0.86}{µmol/mol}. Với hai hoạ âm, nó là \qty{0.53}{µmol/mol}, và phần dư lớn nhất là \qty{1.36}{µmol/mol}. Giá trị này vẫn lớn hơn hai lần độ không đảm bảo trung bình, \qty{0.23}{µmol/mol}. Thêm hoạ âm không giúp được gì: các hoạ âm 3 và 4 gần như bằng không. Vậy các phần dư không phải là nhiễu đo, và chúng không thuộc chu kì hằng năm.

@fig:fsr-co2-record c cho thấy chúng là gì. Chúng thay đổi chậm: các tháng kề nhau có phần dư cùng dấu. Phần dư trung bình của mỗi năm là \qty{-0.67}{µmol/mol} vào năm 2015, \qty{+0.28}{µmol/mol} vào năm 2016 và \qty{+0.81}{µmol/mol} vào năm 2024, với các giá trị nhỏ hơn ở giữa. Vậy mức tăng không giống nhau mỗi năm. Giá trị trung bình hằng năm tăng \qty{3.40}{µmol/mol} từ 2015 tới 2016 và \qty{3.52}{µmol/mol} từ 2023 tới 2024, nhưng chỉ \qty{1.96}{µmol/mol} từ 2017 tới 2018. Mức tăng trung bình là \qty{2.46}{µmol/mol} mỗi năm. Trong mười năm này, một parabol thay cho đường thẳng làm thay đổi các phần dư không nhiều, như @exr:fsr-co2-quadratic cho thấy. Một chuỗi Fourier với chu kì một năm mô tả phần lặp lại mỗi năm. Các phần dư giữ lại các thay đổi từ năm này sang năm sau.

Hai chương trình của M2 tính các tổng này cho bạn. Chương trình mô phỏng `series` của M2, Chương 8 tính các tổng riêng của sóng vuông và của một dây gảy, với độ vọt lố Gibbs và đẳng thức Parseval. Chương trình mô phỏng `fourier` của M2, Chương 9 tìm phổ của một tín hiệu được lấy mẫu, chẳng hạn một tháng thuỷ triều ở Boston. Hãy chạy chúng để kiểm tra các con số của chương này.

::: check chk:fsr-seasons
1. Hoạ âm thứ nhất có $a_1 = -0{,}86$ và $b_1 = 2{,}80$. Nó cao nhất vào tháng nào?
2. Nếu bạn lấy mẫu một tín hiệu có chu kì một năm chỉ 4 lần mỗi năm, bạn còn tìm được những hoạ âm nào?
3. Vì sao chúng ta bỏ xu hướng trước khi tìm các hệ số Fourier?
:::
