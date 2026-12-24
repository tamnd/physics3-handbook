---
title: Ước lượng năng lượng
source: content/F1-estimation-scaling-and-dimensional-analysis/11-physics-estimates/04-phe-energy.md
source_hash: "c72fa11c"
translator: agent:f1
reviewed_by: ""
---

Một kilôgam bơ, xăng hay urani đều chứa năng lượng, nhưng các lượng đó khác nhau theo một hệ số hàng triệu. Các lượng này suy ra từ độ lớn của các năng lượng nguyên tử ở @sec:phe-atoms. Mục này đặt chúng trên một cái thang, rồi dùng cái thang đó cho một ô tô, một người và Mặt Trời.

## Năng lượng cho mỗi kilôgam

Năng lượng mà một nguồn dự trữ chứa cho mỗi kilôgam khối lượng của nó là **năng lượng riêng** của nó. Một phản ứng hóa học chuyển các electron từ một liên kết sang một liên kết khác. Mỗi liên kết giữ với vài electronvôn, như @sec:phe-atoms đã tìm ra, và các nguyên tử mang các liên kết có khối lượng cỡ mười đơn vị khối lượng nguyên tử. Vậy một nhiên liệu hóa học chứa khoảng
$$ \frac{E}{m} \approx \frac{\qty{1}{eV}}{10\,m_\mathrm{u}} = \qty{9.6e6}{J/kg} $$ {#eq:phe-chem-rule}
cho mỗi electronvôn mà mỗi nhóm 10 u cho ra. Một nhiên liệu tốt cho vài electronvôn, nên các nhiên liệu hóa học nằm gần $\qty{1e7}{J/kg}$ đến $\qty{1e8}{J/kg}$. Bơ chứa $\qty{3.0e7}{J/kg}$ [@usda2019sr] và xăng chứa $\qty{4.3e7}{J/kg}$ [@heywood1988].

Một hạt nhân giữ các phần của nó với hàng triệu electronvôn. Một lần phân hạch urani 235 giải phóng khoảng 200 MeV từ một hạt nhân 235 u, nên một kilôgam urani chứa $\qty{8.2e13}{J/kg}$. Con số này gấp 1,9 triệu lần năng lượng của xăng, gần tỉ số giữa một MeV và một eV. Khi bốn nguyên tử hydro trở thành một nguyên tử heli, chúng mất 0,0287 u khối lượng và giải phóng 26,7 MeV. Đó là $\qty{6.4e14}{J/kg}$, hay 0,71 % của $mc^{2}$.

@fig:phe-ladder đặt các giá trị này trên một trục logarit, cùng với hai năng lượng cơ học. Một ô tô ở 100 km/h có $v^{2}/2 = \qty{386}{J/kg}$, và một vật được nâng lên 1 km có $g \times \qty{1}{km} = \qty{9.8}{kJ/kg}$. Một pin AA kiềm cho khoảng $\qty{2.9}{A.h}$ ở điện áp trung bình 1,2 V và nặng 23 g [@energizer2026]. 12,5 kJ của nó cho $\qty{5.4e5}{J/kg}$.

::: figure fig:phe-ladder {fig=f1-11-ladder width=1 interactive=phe-energy-ladder}
Năng lượng cho mỗi kilôgam của chín nguồn dự trữ năng lượng, trên một trục logarit từ $10^{2}$ đến $10^{17}$ J/kg. Các năng lượng cơ học ở bên trái, các năng lượng hóa học ở giữa và các năng lượng hạt nhân ở bên phải. Hai đường nét đứt là 1 eV cho mỗi 10 u, theo @eq:phe-chem-rule, và 1 MeV cho mỗi 1 u.
:::

Cái thang có hai nhóm, và giữa chúng là một khoảng trống theo hệ số khoảng một triệu. Mỗi nhóm nằm gần năng lượng riêng của nó cho mỗi hạt: một electronvôn cho mỗi 10 u, hoặc một megaelectronvôn cho mỗi 1 u. Các năng lượng cơ học còn thấp hơn nữa. Một vật cần tốc độ $\sqrt{2 \times \qty{4.3e7}{J/kg}} = \qty{9.3}{km/s}$ thì động năng của nó mới lớn bằng năng lượng của chính khối lượng đó nếu là xăng.

::: example ex:phe-butter (Bơ so với TNT)
Một kilôgam bơ hay một kilôgam TNT chứa nhiều năng lượng hơn?

*Dữ liệu vào.* Bơ: $\qty{3.0e7}{J/kg}$, với 0,81 kg chất béo trong mỗi kilôgam [@usda2019sr]. TNT: $\qty{4.184e6}{J/kg}$, giá trị mà tấn TNT dùng làm đơn vị.

*Tỉ số.* $\qty{3.0e7}{J/kg} / \qty{4.184e6}{J/kg} = 7.2$. Một kilôgam bơ chứa nhiều hơn 7 lần.

*Ôxi.* Bơ cháy với ôxi từ không khí, còn TNT mang theo ôxi của riêng nó. Một chất béo điển hình, $\mathrm{C}_{51}\mathrm{H}_{98}\mathrm{O}_{6}$, cần 72,5 phân tử ôxi, tức 2,87 kg ôxi cho mỗi kilôgam. Với bơ, con số đó là 2,33 kg. Bơ cùng với ôxi của nó chứa $\qty{3.0e7}{J}/\qty{3.33}{kg} = \qty{9.0e6}{J/kg}$, vẫn nhiều hơn TNT 2,2 lần.

*Kiểm tra.* TNT giải phóng năng lượng của nó trong vài micrôgiây, còn cơ thể giải phóng năng lượng của bơ trong nhiều giờ. Một chất nổ mạnh về công suất, không phải về năng lượng.
:::

## Một ô tô và một người

Một ô tô 1500 kg ở 100 km/h có động năng $\frac{1}{2}mv^{2} = \qty{0.58}{MJ}$. Đó là năng lượng của 13,5 g xăng hay của 19 g bơ. Một động cơ biến khoảng một phần tư năng lượng của nhiên liệu thành công. Vậy một lần tăng tốc lên 100 km/h dùng khoảng 50 g xăng. Khi ô tô phanh, toàn bộ năng lượng này đi vào các phanh dưới dạng nhiệt.

Một người ăn khoảng 2000 kcal mỗi ngày, tức 8,4 MJ. Trải đều trên một ngày, đó là một công suất
$$ P = \frac{\qty{8.4e6}{J}}{\qty{86400}{s}} \approx \qty{97}{W} , $$
bằng công suất của một bóng đèn cũ 100 W. Trong một thời gian ngắn, một người cho ra nhiều hơn thế. @fig:phe-power cho thấy công suất lớn nhất mà một người trưởng thành khỏe mạnh có thể cho ra trên xe đạp, theo thời gian của nỗ lực.

::: figure fig:phe-power {fig=f1-11-power width=0.8}
Công suất lớn nhất mà một người trưởng thành khỏe mạnh có thể cho ra trên xe đạp, theo thời gian của nỗ lực, trên các trục logarit. Đường cong là một mô hình với các giá trị điển hình, $P = \qty{250}{W} + \qty{20}{kJ}/(t + \qty{15}{s})$, không phải một phép đo. Đường chấm chấm là công suất của thức ăn của một ngày, 97 W.
:::

Trong mười giây, một người có thể cho ra khoảng 1000 W. Trong một giờ, công suất giảm xuống khoảng 250 W, và trong cả một ngày nó giảm về phía công suất của thức ăn. Cơ bắp biến khoảng một phần tư năng lượng của thức ăn thành công, nên 250 W công cần khoảng 1000 W thức ăn. Vì vậy một giờ đạp xe nặng đốt khoảng 860 kcal.

## Mặt Trời có thể chiếu sáng bao lâu?

Mặt Trời có khối lượng $M_\odot = \qty{1.99e30}{kg}$ và cho ra công suất $L_\odot = \qty{3.83e26}{W}$ [@williams2024sun]. Thời gian sống của nó là năng lượng mà nó có thể giải phóng chia cho công suất này. Loại nhiên liệu quyết định câu trả lời.

::: example ex:phe-sun (Thời gian sống của Mặt Trời)
Hãy tìm Mặt Trời có thể chiếu sáng bao lâu nếu nó đốt hydro thành heli, và nếu nó là một nhiên liệu hóa học như bơ.

*Dữ liệu vào.* $M_\odot = \qty{1.99e30}{kg}$, $L_\odot = \qty{3.83e26}{W}$, $\qty{6.4e14}{J/kg}$ cho hydro thành heli và $\qty{3.0e7}{J/kg}$ cho bơ. Chỉ lõi của Mặt Trời đủ nóng để đốt hydro. Hãy lấy một phần mười khối lượng.

*Hạt nhân.* $t = 0.1 \times \qty{1.99e30}{kg} \times \qty{6.4e14}{J/kg}/\qty{3.83e26}{W} = \qty{3.3e17}{s}$, tức 10,5 tỉ năm.

*Hóa học.* Với toàn bộ khối lượng là bơ, $t = \qty{1.99e30}{kg} \times \qty{3.0e7}{J/kg}/\qty{3.83e26}{W} = \qty{1.6e11}{s}$, tức khoảng 4900 năm.

*Kiểm tra.* Các khối đá trên Trái Đất đã 4 tỉ năm tuổi, và Mặt Trời đã chiếu sáng suốt thời gian đó. Một Mặt Trời hóa học sai theo một hệ số một triệu. Một Mặt Trời hạt nhân mới dùng chưa đến một nửa nhiên liệu của nó.
:::

Vào thế kỉ 19, Kelvin chưa biết đến năng lượng hạt nhân. Ông lấy năng lượng mà Mặt Trời giải phóng khi nó co lại chậm dưới lực hấp dẫn của chính nó, khoảng $GM_\odot^{2}/R_\odot$. Điều này cho một thời gian sống khoảng 31 triệu năm, vẫn quá ngắn so với tuổi của các khối đá. @fig:phe-sun đặt ba thời gian sống trên một trục. Mỗi nhiên liệu cho một thời gian sống khác nhau, và chỉ nhiên liệu hạt nhân cho thời gian dài hơn tuổi của Trái Đất.

::: figure fig:phe-sun {fig=f1-11-sun width=0.8}
Thời gian sống của Mặt Trời ở công suất hiện nay với ba loại nhiên liệu, trên một trục logarit của thời gian tính bằng năm. Một nhiên liệu hóa học như bơ kéo dài khoảng 4900 năm. Năng lượng hấp dẫn mà Kelvin dùng kéo dài 31 triệu năm, còn hydro thành heli trong một phần mười khối lượng kéo dài 10,5 tỉ năm. Đường nét đứt là tuổi của Trái Đất, 4,5 tỉ năm.
:::

::: check chk:phe-energy
1. Một loại đường có $\qty{1.7e7}{J/kg}$. Theo @eq:phe-chem-rule, mỗi nhóm 10 u cho bao nhiêu electronvôn?
2. Một ô tô 1000 kg đi ở 50 km/h. Hãy tìm động năng của nó và khối lượng bơ có cùng năng lượng.
3. Một người 70 kg leo lên 1000 m trong 2 giờ. Hãy tìm công suất của công chống lại trọng lực.
:::
