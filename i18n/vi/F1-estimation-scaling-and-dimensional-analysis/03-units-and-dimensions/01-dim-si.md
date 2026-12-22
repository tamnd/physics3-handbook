---
title: Hệ SI
source: content/F1-estimation-scaling-and-dimensional-analysis/03-units-and-dimensions/01-dim-si.md
source_hash: "5320683a"
translator: agent:f1
reviewed_by: ""
---

Một đơn vị là một đại lượng thuộc một loại mà mọi người đồng ý gọi là 1. Cho đến năm 2019, kilôgam là khối lượng của một khối trụ kim loại cất trong một két sắt gần Paris, và mọi cái cân trên thế giới đều được truy về nó. Một đơn vị gắn với một vật có thể thay đổi khi vật thay đổi, và nó có thể bị mất. Từ ngày 20 tháng 5 năm 2019, SI gắn mọi đơn vị của nó với các hằng số của tự nhiên [@bipm2019].

## Bảy hằng số

SI cố định giá trị đúng của bảy hằng số. Mỗi giá trị là một định nghĩa, không phải một phép đo, nên nó không có độ bất định. Bảng cho các hằng số đó, cùng với đơn vị mà mỗi hằng số cố định trước tiên.

| Hằng số | Giá trị đúng | Cố định |
| --- | --- | --- |
| tần số siêu tinh tế của xêsi 133 | $\Delta\nu_\mathrm{Cs} = \const{Delta_nu_Cs}$ | giây |
| tốc độ ánh sáng trong chân không | $c = \const{c}$ | mét |
| hằng số Planck | $h = \const{h}$ | kilôgam |
| điện tích nguyên tố | $e = \const{e}$ | ampe |
| hằng số Boltzmann | $k_\mathrm{B} = \const{k_B}$ | kelvin |
| hằng số Avogadro | $N_\mathrm{A} = \const{N_A}$ | mol |
| hiệu suất phát sáng của ánh sáng xanh lục | $K_\mathrm{cd} = \const{K_cd}$ | candela |

Giây là thời gian trong đó bức xạ của một chuyển mức của nguyên tử xêsi 133 thực hiện 9 192 631 770 chu kì. Mét khi đó là quãng đường ánh sáng đi được trong $1/299\,792\,458$ giây. Kilôgam suy ra từ $h$, có đơn vị J s là kg m² s⁻¹, một khi mét và giây đã được cố định. Bốn đơn vị kia cũng suy ra theo cách đó (@fig:dim-si-constants).

::: figure fig:dim-si-constants {fig=f1-03-si-constants width=1}
Bảy hằng số định nghĩa của SI, theo hàng, và bảy đơn vị cơ bản, theo cột. Một chấm đánh dấu mỗi hằng số mà định nghĩa của một đơn vị dùng tới. Chấm màu nhấn là hằng số cố định đơn vị đó trước tiên.
:::

Bảy đơn vị thuộc về bảy **đại lượng cơ bản**: thời gian, độ dài, khối lượng, cường độ dòng điện, nhiệt độ, lượng chất và cường độ sáng, với các đơn vị s, m, kg, A, K, mol và cd. Mọi đại lượng khác của vật lí được xây từ bảy đại lượng này.

## Các đơn vị dẫn xuất

Một đơn vị dẫn xuất là một tích các lũy thừa của các đơn vị cơ bản. Một tốc độ tính bằng m/s, và một gia tốc bằng m s⁻². Một số đơn vị dẫn xuất có tên riêng: niutơn là $1\ \mathrm{N} = 1\ \mathrm{kg\,m\,s^{-2}}$, jun là $1\ \mathrm{J} = 1\ \mathrm{N\,m}$, oát là $1\ \mathrm{W} = 1\ \mathrm{J/s}$, và pascal là $1\ \mathrm{Pa} = 1\ \mathrm{N/m^{2}}$. SI có 22 đơn vị dẫn xuất có tên riêng [@bipm2019]. Một cái tên là một cách viết gọn: một jun là một kilôgam mét bình phương trên giây bình phương.

## Các đơn vị ngoài SI

Nhiều đơn vị ngoài SI vẫn được dùng. Phút, giờ, lít, tấn và êlectronvôn được chấp nhận dùng cùng SI [@bipm2019]. Dặm, foot và pound thì không, nhưng đường bộ, máy bay và công thức nấu ăn vẫn dùng chúng. Mỗi đơn vị đó nay được định nghĩa bằng SI: một foot đúng bằng 0,3048 m, và một dặm đúng bằng 1609,344 m.

Để đổi một đơn vị, hãy nhân với một phân số bằng 1. Phân số $(1609.344\ \mathrm{m})/(1\ \mathrm{mile})$ bằng 1, vì tử số và mẫu số của nó là cùng một độ dài. Nhân với nó làm thay đổi con số và đơn vị, còn đại lượng giữ nguyên. Một chuỗi các phân số như vậy đổi được mọi đơn vị, và các đơn vị triệt tiêu nhau cho thấy chuỗi là đúng (@fig:dim-unit-chain).

::: example ex:dim-70-mph (70 mph theo mét trên giây)
Giới hạn tốc độ trên đường cao tốc ở Anh là 70 mph. Hãy viết nó theo m/s.

*Chuỗi.* Nhân với hai phân số bằng 1:
$$ 70\ \frac{\mathrm{mile}}{\mathrm{h}} \times \frac{1609.344\ \mathrm{m}}{1\ \mathrm{mile}} \times \frac{1\ \mathrm{h}}{3600\ \mathrm{s}} = 31.29\ \mathrm{m/s} . $$
Dặm triệt tiêu dặm, và giờ triệt tiêu giờ, nên kết quả tính bằng m/s.

*Kiểm tra.* Một dặm trên giờ đúng bằng $1609.344/3600 = 0.44704$ m/s, ít hơn nửa mét trên giây một chút, và $70 \times 0.44704 = 31.29$.
:::

::: figure fig:dim-unit-chain {fig=f1-03-unit-chain width=1 interactive=dim-unit-chain}
Chuỗi của @ex:dim-70-mph. Mỗi phân số bằng 1, và mỗi đơn vị xuất hiện ở trên và ở dưới gạch phân số đều triệt tiêu. Cuối cùng chỉ còn lại m/s.
:::

::: check chk:dim-si
1. Hằng số định nghĩa nào cố định kilôgam, và hai đơn vị nào phải được cố định trước nó?
2. Viết jun và pascal theo các đơn vị cơ bản.
3. Đổi 1 kWh ra jun.
:::
