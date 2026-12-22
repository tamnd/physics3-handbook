---
title: SI và bảy hằng số của nó
source: content/F2-measurement-and-uncertainty/01-why-measure/03-msr-si.md
source_hash: "e79d7e2f"
translator: agent
reviewed_by: ""
---

Một phép đo so sánh một đại lượng với một đơn vị, nên một đơn vị phải như nhau với mọi người dùng nó. Trong hai thế kỉ, các đơn vị là những đồ vật. Năm 1799, nước Cộng hòa Pháp đặt một thanh platin và một khối trụ platin vào Văn khố Quốc gia ở Paris: mét là chiều dài của thanh, kilôgam là khối lượng của khối trụ. Năm 1875, mười bảy quốc gia kí Công ước Mét và lập ra Văn phòng Cân đo Quốc tế (BIPM) gần Paris. Năm 1889, BIPM làm một thanh mét mới và một kilôgam mới bằng platin và iriđi, Kilôgam chuẩn quốc tế, và gửi các bản sao sát với chúng cho các quốc gia thành viên. Một đơn vị được giữ dưới dạng một đồ vật có hai nhược điểm. Nó ở một nơi, nên mọi phép đo khác trên thế giới phải truy về một lần đến thăm nơi đó. Và nó có thể thay đổi: một thanh có thể cong, một khối trụ có thể bám bẩn hoặc mất kim loại, và không gì có thể cho thấy sự thay đổi, vì đồ vật định nghĩa đơn vị.

Lần lượt từng đơn vị chuyển từ đồ vật sang tự nhiên. Năm 1960, mét trở thành một số đếm cố định các bước sóng của một vạch màu da cam của krypton-86. Năm 1967, giây trở thành một số đếm cố định các chu kì của bức xạ của nguyên tử caesium-133, và một đồng hồ ở bất kì phòng thí nghiệm nào cũng có thể thực hiện nó. Năm 1983, tốc độ ánh sáng nhận giá trị chính xác $c = \const{c}$, và mét trở thành quãng đường ánh sáng đi được trong một phần cố định của một giây [@cgpm1983]. Kilôgam vẫn là một đồ vật cho đến năm 2019.

## SI năm 2019

Từ ngày 20 tháng 5 năm 2019, Hệ đơn vị Quốc tế, SI, được định nghĩa bằng cách cố định giá trị bằng số của bảy hằng số [@bipm2019]. Một **hằng số xác định** của SI là một hằng số của tự nhiên, hoặc một hằng số quy ước, mà giá trị của nó trong đơn vị SI được cố định chính xác bằng định nghĩa. Bảy hằng số đó là:

| Hằng số | Kí hiệu | Giá trị chính xác | Cố định đơn vị |
| --- | --- | --- | --- |
| tần số chuyển tiếp siêu tinh tế của caesium-133 | $\Delta\nu_\mathrm{Cs}$ | \const{Delta_nu_Cs} | giây |
| tốc độ ánh sáng trong chân không | $c$ | \const{c} | mét, cùng với giây |
| hằng số Planck | $h$ | \const{h} | kilôgam, cùng với mét và giây |
| điện tích nguyên tố | $e$ | \const{e} | ampe |
| hằng số Boltzmann | $k_\mathrm{B}$ | \const{k_B} | kelvin |
| hằng số Avogadro | $N_\mathrm{A}$ | \const{N_A} | mol |
| hiệu suất phát sáng của ánh sáng 540 THz | $K_\mathrm{cd}$ | \const{K_cd} | candela |

<!-- phb:allow U008 the exact or rounded value of the constant is the subject here -->
Mỗi giá trị hoàn toàn không có độ bất định. Nó không được đo; nó được chọn, và các đơn vị là bất cứ thứ gì chúng phải là để giá trị đó đúng. SI không còn nói "giây là cái này" và "kilôgam là cái kia". Nó nói rằng các đơn vị là sao cho tần số của caesium bằng 9 192 631 770 trên giây và ánh sáng đi được 299 792 458 mét trong một giây. Khi đó hằng số Planck bằng $6{,}626\,070\,15 \times 10^{-34}$ kilôgam mét vuông trên giây. @fig:msr-si-constants cho thấy mỗi đơn vị cần những hằng số nào.

::: figure fig:msr-si-constants {fig=f2-01-si-constants width=1}
Bảy hằng số xác định của SI (hàng trên) và bảy đơn vị cơ bản (hàng dưới). Một mũi tên từ một hằng số đến một đơn vị nghĩa là định nghĩa của đơn vị dùng hằng số đó. Giây chỉ dùng $\Delta\nu_\mathrm{Cs}$; mét dùng $c$ và $\Delta\nu_\mathrm{Cs}$; kilôgam dùng $h$, $c$ và $\Delta\nu_\mathrm{Cs}$.
:::

## Giây, mét và kilôgam

<!-- phb:allow U008 the exact or rounded value of the constant is the subject here -->
Nguyên tử caesium-133 có hai mức ở trạng thái cơ bản của nó, cách nhau một bước nhỏ về năng lượng. Bức xạ có tần số $\Delta\nu_\mathrm{Cs}$, trong vùng vi ba, làm nguyên tử nhảy giữa hai mức đó. Một đồng hồ caesium cho các nguyên tử đi qua một hộp cộng hưởng chứa đầy vi ba, đếm số nguyên tử đã nhảy, và điều chỉnh tần số của vi ba để có nhiều lần nhảy nhất (@fig:msr-caesium-clock). Một bộ dao động thạch anh được tín hiệu này điều khiển khi đó đếm nhịp với tốc độ do nguyên tử cố định. Giây là thời gian của 9 192 631 770 chu kì của bức xạ đó. Các đồng hồ đài phun caesium tốt nhất thực hiện nó với độ bất định chuẩn tương đối vài phần $10^{16}$.

::: figure fig:msr-caesium-clock {fig=f2-01-caesium-clock width=1}
Một đồng hồ caesium, vẽ dưới dạng sơ đồ. Các nguyên tử rời một lò, đi qua một bộ chọn trạng thái giữ lại các nguyên tử ở mức dưới, và băng qua một hộp cộng hưởng vi ba. Một bộ chọn thứ hai gửi các nguyên tử đã đổi mức đến một đầu dò. Tín hiệu của đầu dò điều chỉnh bộ dao động cấp cho hộp cộng hưởng, sao cho nhiều nguyên tử đổi mức nhất; bộ dao động, sau khi chia tần, cho các nhịp của đồng hồ.
:::

<!-- phb:allow U008 the exact or rounded value of the constant is the subject here -->
Mét suy ra từ giây và $c$: đó là quãng đường của ánh sáng trong chân không trong $1/299\,792\,458$ giây. Một phòng thí nghiệm thực hiện nó bằng một laser có tần số được đo với một đồng hồ caesium: bước sóng là $\lambda = c/\nu$, và các độ dài được đếm theo bước sóng.

Kilôgam suy ra từ giây, mét và $h$. Hằng số Planck có đơn vị J s, tức là kg m² s⁻¹. Khi giá trị của nó được cố định, và mét và giây đã được cố định, kilôgam là khối lượng sao cho $h$ bằng $6{,}626\,070\,15 \times 10^{-34}$ kg m² s⁻¹. Câu đó là một định nghĩa, không phải một phương pháp. @sec:msr-kilogram mô tả hai cỗ máy biến nó thành một khối lượng trên một đĩa cân.

Ampe, kelvin, mol và candela suy ra theo cùng một cách từ $e$, $k_\mathrm{B}$, $N_\mathrm{A}$ và $K_\mathrm{cd}$. Chương 12 trở lại với các đơn vị điện, chúng phụ thuộc vào cả $h$ và $e$.

::: example ex:msr-caesium (Giây caesium, đếm ra)
Có bao nhiêu chu kì của bức xạ caesium trong một giây, và con số đó chắc chắn đến đâu? Tìm chu kì và bước sóng của bức xạ, với $\Delta\nu_\mathrm{Cs} = \const{Delta_nu_Cs}$ và $c = \const{c}$.

*Ước lượng.* Khoảng $10^{10}$ chu kì trong một giây, nên một chu kì khoảng $10^{-10}$ s. Ánh sáng đi \qty{3e8}{m/s}, nên trong một chu kì nó đi khoảng 3 cm.

<!-- phb:allow U008 the exact or rounded value of the constant is the subject here -->
*Con số.* Có đúng 9 192 631 770 chu kì trong một giây. Năm 2019 không ai đo con số này: giây được định nghĩa bởi nó. Con số là chính xác, và nó không có độ bất định. Cái có độ bất định là một đồng hồ: một đồng hồ thật trong một phòng thí nghiệm thật làm ra các giây của nó gồm đúng chừng ấy chu kì tốt đến đâu.

*Chu kì.* Một chu kì kéo dài
$$ T = 1/\Delta\nu_\mathrm{Cs} = \qty{1.0878e-10}{s} , $$
khoảng 109 ps. Nó cũng chính xác, vì là tỉ số của các số chính xác, dù dạng thập phân của nó không kết thúc.

*Bước sóng.* Trong một chu kì, ánh sáng trong chân không đi được
$$ \lambda = c/\Delta\nu_\mathrm{Cs} = \qty{3.2612}{cm} . $$

<!-- phb:allow U008 the exact or rounded value of the constant is the subject here -->
*Kiểm tra.* Chu kì và bước sóng phù hợp với ước lượng. Bước sóng 3,3 cm đặt bức xạ vào vùng vi ba, vùng của radar và của lò vi sóng trong bếp, đúng như một đồng hồ caesium cần. Con số 9 192 631 770 đến từ đâu? Trong những năm 1950, tần số của caesium được đo so với giây của thời đó, giây này đến từ quỹ đạo của Trái Đất quanh Mặt Trời. Giá trị được chọn năm 1967 giữ cho giây mới bằng giây cũ trong phạm vi độ bất định của giây cũ.
:::

## Chính xác nghĩa là gì

Một hằng số xác định không có độ bất định, nhưng việc thực hiện một đơn vị thì có. Một viện đo lường quốc gia làm ra một kilôgam từ $h$ thì làm điều đó với một độ bất định, như @sec:msr-kilogram cho thấy, và mọi khối lượng truy về viện đó đều thừa hưởng độ bất định ấy (@sec:msr-traceability). Việc cố định $h$ cũng làm dịch chuyển một độ bất định. Trước năm 2019, khối lượng của Kilôgam chuẩn quốc tế đúng bằng 1 kg và $h$ được đo. Từ năm 2019, $h$ là chính xác và khối lượng của vật chuẩn cũ là một đại lượng được đo, với độ bất định chuẩn tương đối khoảng $1 \times 10^{-8}$ vào năm 2019. Độ bất định không biến mất; nó chuyển từ hằng số sang đồ vật.

::: check chk:msr-si
1. Trong SI năm 2019, mét phụ thuộc vào những hằng số xác định nào? Kilôgam phụ thuộc vào những hằng số nào?
<!-- phb:allow U008 the exact or rounded value of the constant is the subject here -->
2. Vì sao phát biểu "$c = 299\,792\,458$ m/s, với độ bất định chuẩn bằng không" không có nghĩa là tốc độ ánh sáng được biết hoàn hảo?
3. Một laser có tần số 473,612 THz. Tìm bước sóng của nó trong chân không. Bạn đã dùng những hằng số xác định nào?
:::
