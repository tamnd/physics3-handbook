---
title: "Thực hành: áp suất trong một cầu thang bộ"
source: content/F3-mathematical-methods-for-physics-i/05-gradient/07-grd-stairwell-lab.md
source_hash: "0a79a731"
translator: agent
reviewed_by: ""
---

@sec:grd-force-potential cho áp suất của không khí đứng yên một gradient hướng xuống, có độ lớn $\rho g$: áp suất giảm khi bạn đi lên. Một tầng cao \qty{3}{m} chỉ làm nó giảm khoảng \qty{35}{Pa}, khoảng một phần ba của một phần nghìn áp suất. Phong vũ biểu của một điện thoại thấy được độ giảm này, vì nó đo được những thay đổi nhỏ hơn nhiều so với chính áp suất. Bài thực hành này đo gradient của áp suất trong một cầu thang bộ, và từ đó tìm khối lượng riêng của không khí. @fig:grd-lab-setup cho thấy cách bố trí.

::: figure fig:grd-lab-setup {fig=f3-05-lab-setup width=0.6}
Cách bố trí, cắt dọc nhìn từ bên cạnh. Một cầu thang bộ có tầng trệt và năm tầng phía trên, mỗi tầng cao hơn tầng bên dưới \qty{3.00}{m}, tức 18 bậc cao \qty{0.1667}{m}. Bạn mang điện thoại lên cầu thang và dừng trên mỗi chiếu nghỉ trong \qty{30}{s}, giữ điện thoại yên ở độ cao của ngực (các chấm màu nhấn). Độ cao $z$ của mỗi chiếu nghỉ so với tầng trệt bằng số bậc nhân với độ cao của một bậc. Cuối cùng bạn quay về tầng trệt và lấy một số đọc cuối ở đó.
:::

::: lab lab:grd-stairwell (Áp suất trong một cầu thang bộ) {kind=home kit=phone}
*Mục tiêu.* Đo áp suất trên sáu chiếu nghỉ của một cầu thang bộ, khớp một đường thẳng với áp suất theo độ cao, và từ hệ số góc của nó tìm khối lượng riêng của không khí, $\rho = -(\mathrm{d}p/\mathrm{d}z)/g$, cùng với độ bất định của nó.

*Dụng cụ.* Một điện thoại có phong vũ biểu và ứng dụng phyphox [@staacks2018], trong đó có thí nghiệm "Pressure" (áp suất). Một cầu thang bộ có ít nhất năm tầng phía trên tầng trệt. Một thước dây, một cuốn sổ và một chiếc đồng hồ.

*Các bước.*

1. Đo nhiễu trước. Đặt điện thoại trên một cái bàn ở tầng trệt và ghi áp suất trong \qty{60}{s}. Chia bản ghi thành sáu phần, mỗi phần \qty{10}{s}, và tìm giá trị trung bình của mỗi phần. Sáu giá trị trung bình phân tán khoảng \qty{1}{Pa}; ghi lại giá trị của bạn.
2. Đo độ cao của một bậc bằng thước dây, chính xác đến \qty{1}{mm}, ở ba bậc, và lấy giá trị trung bình. Đếm số bậc từ tầng trệt đến mỗi chiếu nghỉ.
3. Bắt đầu một bản ghi trong phyphox ở tầng trệt. Giữ điện thoại yên ở độ cao của ngực trong \qty{30}{s}, và ghi lại thời điểm.
4. Lên chiếu nghỉ thứ nhất. Đứng yên trong \qty{30}{s}, với điện thoại ở cùng một độ cao trên người bạn, và ghi lại thời điểm. Làm như vậy trên mỗi chiếu nghỉ cho đến tầng năm.
5. Đi xuống tầng trệt một lượt, và lấy một số đọc cuối dài \qty{30}{s} ở đó, tại cùng chỗ với số đọc đầu tiên. Dừng bản ghi.
6. Với mỗi lần dừng, lấy giá trị trung bình của áp suất trong \qty{20}{s} ở giữa, để các bước chân khi leo không lọt vào đó.

Một lần dừng \qty{30}{s} cho một giá trị trung bình có sai số dưới \qty{1}{Pa} nhiều, nhỏ hơn nhiều so với bước nhảy \qty{35}{Pa} giữa hai tầng. Thời tiết cũng làm áp suất thay đổi, thường \qty{1}{Pa} hoặc hơn trong mười phút. Hai số đọc ở tầng trệt đo độ trôi này, và phần phân tích loại bỏ nó.

::: safety
Cầm điện thoại trong tay hoặc để trong túi, và giữ tay kia trên tay vịn. Không đọc màn hình khi bạn đang đi trên cầu thang: dừng lại trên chiếu nghỉ trước. Chọn lúc cầu thang vắng, và không chắn lối của người khác.
:::
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc của mục này là số đọc mô phỏng, không phải một phép đo. Chúng được tính cho không khí đứng yên với $\rho = \qty{1.200}{kg/m^3}$ và áp suất \qty{101240}{Pa} ở tầng trệt. Thời tiết trôi \qty{0.25}{Pa} mỗi phút, và mỗi giá trị trung bình có sai số ngẫu nhiên \qty{0.6}{Pa}. Hãy tự leo cầu thang và dùng các số của chính bạn.

Các bậc cao \qty{0.1667}{m}, với 18 bậc từ một chiếu nghỉ đến chiếu nghỉ kế tiếp, nên mỗi tầng cao hơn tầng bên dưới \qty{3.00}{m}. Bảng cho áp suất trung bình ở mỗi lần dừng, và áp suất sau khi loại bỏ độ trôi.

| Lần dừng | Thời điểm (phút) | $z$ (m) | $p$ (Pa) | $p$ sau khi bỏ độ trôi (Pa) |
| --- | --- | --- | --- | --- |
| tầng trệt | 0 | 0,00 | 101239,5 | 101239,5 |
| tầng 1 | 2 | 3,00 | 101204,4 | 101203,9 |
| tầng 2 | 4 | 6,00 | 101170,2 | 101169,1 |
| tầng 3 | 6 | 9,00 | 101135,8 | 101134,2 |
| tầng 4 | 8 | 12,00 | 101101,4 | 101099,3 |
| tầng 5 | 10 | 15,00 | 101066,0 | 101063,3 |
| tầng trệt | 12 | 0,00 | 101242,7 | 101239,5 |

*Độ trôi.* Tầng trệt cho số đọc lúc cuối lớn hơn lúc đầu \qty{3.2}{Pa}, sau \qty{12}{min}. Ta coi độ trôi là đều, \qty{0.267}{Pa} mỗi phút, và trừ $0{,}267\,t$ pascal khỏi mỗi số đọc, với $t$ tính bằng phút. Nếu bỏ qua bước này, độ trôi cộng thêm \qty{2.7}{Pa} ở tầng năm, và hệ số góc nhỏ đi 1,5 phần trăm.

*Đường khớp.* Một đường thẳng $p = p_0 + Sz$ qua sáu số đọc đã hiệu chỉnh cho
$$ p_0 = \qty{101239.4(3)}{Pa} , \qquad S = \frac{\mathrm{d}p}{\mathrm{d}z} = \qty{-11.71(3)}{Pa/m} . $$
Sáu điểm nằm cách đường thẳng không quá \qty{0.5}{Pa}. Độ phân tán \qty{0.37}{Pa} của chúng nhỏ hơn một chút so với sai số \qty{0.6}{Pa} của mỗi giá trị trung bình, điều này nằm trong phạm vi ngẫu nhiên với sáu điểm. Một đường thẳng là khớp: trên \qty{15}{m}, khối lượng riêng của không khí không thay đổi một lượng đo được (@fig:grd-lab-results).

::: figure fig:grd-lab-results {fig=f3-05-lab-results width=1}
Số đọc mô phỏng của @lab:grd-stairwell. (a) Áp suất sau khi bỏ độ trôi theo độ cao của mỗi chiếu nghỉ, với đường khớp (màu nhấn) có hệ số góc $S = \qty{-11.71}{Pa/m}$. Các thanh sai số \qty{0.6}{Pa} nhỏ hơn các chấm. (b) Các phần dư, tức áp suất trừ giá trị trên đường thẳng, với các thanh sai số: chúng phân tán quanh số không trong khoảng \qty{0.5}{Pa}, không có dạng cong.
:::

*Khối lượng riêng.* Theo @eq:grd-pressure-force, không khí đứng yên khi $\mathrm{d}p/\mathrm{d}z = -\rho g$, nên với $g = \const{g}$
$$ \rho = -\frac{S}{g} = \qty{1.194}{kg/m^3} . $$
Hệ số góc có độ bất định 0,25 phần trăm. Độ cao của một bậc có sai số \qty{1}{mm} trên \qty{167}{mm}, tức 0,6 phần trăm, và nó nhân lên mọi độ cao. Gộp lại, chúng cho $\rho = \qty{1.194(8)}{kg/m^3}$. Độ cao của các bậc, không phải phong vũ biểu, giới hạn kết quả.

*Kiểm tra.* Phương trình trạng thái khí cho khối lượng riêng của không khí khô ở \qty{20}{°C} và \qty{101.24}{kPa} là \qty{1.203}{kg/m^3}. Hơi nước nhẹ hơn không khí khô, và ở độ ẩm 60 phần trăm khối lượng riêng khoảng \qty{1.197}{kg/m^3}. Giá trị đo được khớp với cả hai trong khoảng một độ bất định chuẩn.

*Bài thực hành cho thấy gì.* Áp suất của không khí là một trường vô hướng, và trong không khí đứng yên gradient của nó hướng thẳng xuống với độ lớn $\rho g$, như @sec:grd-force-potential nói. Một điện thoại đo được gradient này với sai số một phần nhỏ của một phần trăm qua vài tầng, vì nó so sánh các áp suất và không cần giá trị tuyệt đối của chúng. @exr:grd-lab-fit yêu cầu bạn làm phép khớp, @exr:grd-lab-floors hỏi bạn cần bao nhiêu tầng, và @exr:grd-lab-elevator mang điện thoại vào một thang máy.
