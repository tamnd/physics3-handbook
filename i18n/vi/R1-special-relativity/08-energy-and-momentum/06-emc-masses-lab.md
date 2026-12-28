---
title: "Thực hành: đường cong năng lượng liên kết từ các khối lượng"
source: content/R1-special-relativity/08-energy-and-momentum/06-emc-masses-lab.md
source_hash: "8bd6e7e8"
translator: agent
reviewed_by: ""
---

@fig:emc-binding được vẽ từ một bảng khối lượng nguyên tử. Trong bài thực hành này, bạn tự vẽ nó từ cùng bảng đó, tìm đỉnh của nó, và dùng nó để xét xem phản ứng nào tỏa năng lượng. Mọi con số đều suy ra từ @eq:emc-binding, @eq:emc-q và một danh sách các khối lượng đo được.

::: lab lab:emc-binding (Đường cong năng lượng liên kết từ các khối lượng) {kind=data data=ame2020}
*Dụng cụ.* Một máy tính có Python hoặc một bảng tính.

*Dữ liệu.* Bộ dữ liệu `ame2020` chứa các khối lượng đo được trong bảng khối lượng nguyên tử năm 2020 [@wang2021; @huang2021], mỗi hàng cho một trong 2550 hạt nhân. Mỗi hàng cho $Z$, $N$, $A$, kí hiệu của nguyên tố, khối lượng của nguyên tử trung hoà tính bằng micrô-u kèm độ bất định, và năng lượng liên kết riêng do chính bảng đó tính. Hai hàng đầu tiên là neutron và nguyên tử hiđrô 1.

*Các bước.*

1. Đọc tệp. Giữ lại các hàng có $A \ge 2$.
2. Với mỗi hàng, tìm năng lượng liên kết $B$ theo @eq:emc-binding, với $m(^1\mathrm{H})$ và $m_\mathrm{n}$ lấy từ hai hàng đầu và $m_\mathrm{u}c^2 = \qty{931.494}{MeV}$. Chia cho $A$.
3. So sánh $B/A$ của bạn với cột của bảng. Hai giá trị phải khớp nhau tới một phần của electronvôn; một độ lệch lớn hơn nghĩa là có sai sót ở một khối lượng hoặc ở đơn vị.
4. Vẽ $B/A$ theo $A$ cho tất cả các hàng. Với mỗi $A$, đánh dấu hàng có $B/A$ lớn nhất.
5. Tìm ba hạt nhân có $B/A$ lớn nhất.
6. Mỗi khối lượng trong @eq:emc-binding đưa độ bất định của nó vào $B$. Khối lượng neutron có mặt $N$ lần, nên độ bất định của nó được tính $N$ lần; hiđrô 1 và $Z$ cũng vậy. Tìm độ bất định của $B/A$ cho heli 4, sắt 56 và urani 235, và xem khối lượng nào đóng góp nhiều nhất.
7. Tìm $Q$ theo @eq:emc-q cho ba phản ứng: urani 235 tách thành hai nửa bằng nhau, $\mathrm{n} + {}^{235}\mathrm{U} \to {}^{117}\mathrm{Pd} + {}^{116}\mathrm{Pd} + 3\,\mathrm{n}$; hai hạt nhân sắt 56 ghép thành telu 112; và sự phân rã alpha của poloni 210 thành chì 206. Tìm mỗi $Q$ thêm một lần nữa từ các năng lượng liên kết của bạn theo @eq:emc-q-binding.
:::

## Bạn sẽ tìm thấy gì

Tệp có 2548 hạt nhân với $A \ge 2$, và $B/A$ của bạn khớp với cột của bảng tới dưới \qty{0.001}{keV}. Đường cong tăng dốc tới heli 4 và có đỉnh trong vùng các hạt nhân gần sắt. Ba hạt nhân liên kết chặt nhất là niken 62 với \qty{8.7946}{MeV}, sắt 58 với \qty{8.7923}{MeV} và sắt 56 với \qty{8.7904}{MeV}. Niken 62 hơn sắt 58 \qty{2.3}{keV} trên mỗi nucleon, và hơn sắt 56 \qty{4.2}{keV}. Bên dưới đường đỉnh của @fig:emc-binding các hàng tản xuống: với mỗi $A$, các hạt nhân có quá nhiều hoặc quá ít neutron liên kết kém chặt hơn.

Các độ bất định rất nhỏ. Với sắt 56 và urani 235, gần như toàn bộ độ bất định đến từ khối lượng $m(A, Z)$, và $B/A$ của cả hai có độ bất định \qty{0.005}{keV}. Với heli 4, phần lớn đến từ các neutron. Khối lượng của một neutron có độ bất định 0,00047 micrô-u, của heli 4 là 0,00016 micrô-u. Hai neutron đóng góp 0,00094 micrô-u, tức \qty{0.88}{eV}, nên $B/A$ của heli 4 có độ bất định $\qty{2e-4}{keV}$, đúng như cột của bảng. Với một nửa số hạt nhân, nó nhỏ hơn \qty{0.05}{keV}, khoảng năm phần trăm triệu năng lượng nghỉ của một nucleon. Các độ bất định lớn nhất, tới khoảng \qty{50}{keV}, thuộc về các hạt nhân nhẹ sống quá ngắn để cân cho tốt, chẳng hạn liti 4.

Ba phản ứng cho các giá trị sau.

| Phản ứng | $Q$ (MeV) |
| --- | --- |
| $\mathrm{n} + {}^{235}\mathrm{U} \to {}^{117}\mathrm{Pd} + {}^{116}\mathrm{Pd} + 3\,\mathrm{n}$ | 181,03 |
| $^{56}\mathrm{Fe} + {}^{56}\mathrm{Fe} \to {}^{112}\mathrm{Te}$ | $-43{,}65$ |
| $^{210}\mathrm{Po} \to {}^{206}\mathrm{Pb} + {}^{4}\mathrm{He}$ | 5,408 |

Cách tách thành hai nửa bằng nhau cho nhiều hơn một chút so với cách tách của @ex:emc-fission, vì trung bình hai hạt nhân paladi liên kết chặt hơn bari và krypton. Hai hạt nhân sắt cần \qty{43.65}{MeV} để ghép lại: vượt qua đỉnh, phản ứng nhiệt hạch tốn năng lượng. @eq:emc-q và @eq:emc-q-binding cho cùng các giá trị, vì chúng dùng cùng các khối lượng.

::: example ex:emc-polonium (Sự phân rã alpha của poloni 210)
Poloni 210 phân rã thành chì 206 và một hạt nhân heli 4. Các khối lượng nguyên tử là $\qty{209.982874}{u}$, $\qty{205.974465}{u}$ và $\qty{4.002603}{u}$ [@wang2021]. Tìm $Q$, và động năng của hạt nhân heli.

*Lời giải.* Poloni có 84 proton, chì có 82 và heli có 2, nên các electron triệt tiêu nhau. Các sản phẩm có $205{,}974465 + 4{,}002603 = \qty{209.977068}{u}$, và hiệu số là $\qty{0.005806}{u}$. Theo @eq:emc-q, $Q = 0{,}005806 \times 931{,}494 = \qty{5.408}{MeV}$. Hạt nhân đứng yên vỡ thành hai mảnh có động lượng bằng nhau và ngược chiều, và mảnh nhẹ nhận phần lớn hơn. Heli nhận $5{,}408 \times 205{,}974/209{,}977 = \qty{5.305}{MeV}$.

*Kiểm tra.* $Q$ dương, nên poloni 210 có thể phân rã mà không cần tác động nào từ bên ngoài. Sự phân rã mất $0{,}005806/209{,}982874 = 2{,}8 \times 10^{-5}$ khối lượng, ít hơn nhiều so với một lần phân hạch.
:::

Bài thực hành không đo gì mới; nó chỉ đọc một cái bảng. Nhưng cái bảng chứa khối lượng của các nguyên tử, và mọi năng lượng phản ứng trong mục này đều suy ra từ đó theo $E = mc^2$.

::: check chk:emc-masses-lab
1. Vì sao hiđrô 1 không có điểm nào trên đường cong?
2. Một phản ứng phải đi theo hướng nào dọc đường cong thì mới tỏa năng lượng?
3. Độ bất định của khối lượng một hạt nhân là 1 micrô-u. Độ bất định của năng lượng liên kết của nó là bao nhiêu?
:::
