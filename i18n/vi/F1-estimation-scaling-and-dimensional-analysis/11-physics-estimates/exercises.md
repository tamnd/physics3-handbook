---
title: Bài tập
source: content/F1-estimation-scaling-and-dimensional-analysis/11-physics-estimates/exercises.md
source_hash: "8d3aa7c8"
translator: agent:f1
reviewed_by: ""
---

## Giọt và độ dài mao dẫn

::: exercise exr:phe-bond-numbers {level=1 kind=computation}
Ethanol có $\gamma = \qty{0.022}{N/m}$ và $\rho = \qty{789}{kg/m^3}$. (a) Hãy tìm độ dài mao dẫn của nó và so sánh với độ dài mao dẫn của nước. (b) Hãy tìm số Bond của một giọt sương có bán kính 0,1 mm và của một hạt mưa có bán kính 2 mm. Hãy tìm nó cả cho một giọt ethanol có bán kính 2 mm. (c) Giọt nào trong ba giọt có dạng tròn?
:::

::: exercise exr:phe-moon-drops {level=1 kind=estimation}
(a) Hãy tìm bề dày của một vũng nước rộng trên sáp ở Mặt Trăng, nơi $g = \qty{1.62}{m/s^2}$. (b) Trong một trạm vũ trụ trên quỹ đạo, mọi vật trôi nổi như thể $g = 0$. @eq:phe-capillary-length cho gì ở đó, và một khối nước lớn có hình dạng nào?
:::

::: exercise exr:phe-puddle {level=2 kind=data}
@fig:phe-exr-puddle cho độ cao của các giọt glycerol trên một tấm nhựa, theo nửa bề rộng của chúng. Góc tiếp xúc là 90°, và khối lượng riêng của glycerol là $\qty{1260}{kg/m^3}$. (a) Hãy đọc độ cao của các giọt rộng. (b) Hãy tìm độ dài mao dẫn của glycerol từ công thức cho vũng nước trong @sec:phe-capillary. (c) Hãy tìm sức căng mặt ngoài của glycerol. (d) Giá trị của bạn quá lớn hay quá nhỏ? Hãy dùng @fig:phe-height để giải thích.
:::

::: figure fig:phe-exr-puddle {fig=f1-11-exr-puddle width=0.8}
Độ cao của bảy giọt glycerol giả định trên một tấm nhựa, theo nửa bề rộng của chúng, trên các trục logarit, cho @exr:phe-puddle. Các thanh là sai số đọc, 0,05 mm.
:::

::: exercise exr:phe-tate-fit {level=2 kind=data}
Một học sinh cho 20 giọt nước rơi từ mỗi đầu trong năm đầu ống và cân chúng cùng nhau. @fig:phe-exr-tate cho khối lượng của 20 giọt theo bán kính ngoài của đầu ống. (a) Hãy khớp một đường thẳng qua gốc với khối lượng của một giọt theo $r$, bằng mắt hoặc bằng bình phương tối thiểu. (b) Hãy tìm từ hệ số góc của nó sức căng mặt ngoài mà @eq:phe-tate cho. (c) Hãy so sánh nó với $\qty{0.0728}{N/m}$. Phần nào của giọt theo định luật Tate rơi xuống?
:::

::: figure fig:phe-exr-tate {fig=f1-11-exr-tate width=0.8}
Khối lượng của 20 giọt nước giả định từ các đầu ống có năm bán kính ngoài, cho @exr:phe-tate-fit. Các thanh là $\pm\qty{0.01}{g}$, số đọc của cân. Đường nét đứt là định luật Tate.
:::

::: exercise exr:phe-skater-size {level=2 kind=estimation}
Hãy lấy một con côn trùng có độ dài $\ell$, có chân chạm mặt nước trên tổng độ dài $2\ell$, và có khối lượng $\rho \ell^{3}/50$, với $\rho = \qty{1000}{kg/m^3}$. (a) Hãy tìm $\ell$ lớn nhất mà mặt nước còn đỡ được nó. (b) Hãy viết đáp số dưới dạng một số nhân với độ dài mao dẫn. (c) Những con nhện nước lớn nhất có thân dài vài xentimét. Ước lượng của bạn có phù hợp không?
:::

::: exercise exr:phe-drip-time {level=1 kind=computation}
Một vòi nước nhỏ giọt mỗi giây một lần. Nước treo ở một vành có bán kính 3 mm. (a) Hãy tìm khối lượng của một giọt theo @eq:phe-tate. (b) Vòi mất bao nhiêu nước trong một ngày và trong một năm? (c) Các giọt thật bằng khoảng 0,6 của giọt theo định luật Tate. Hãy hiệu chỉnh các đáp số của bạn.
:::

## Một ngọn núi có thể cao đến đâu?

::: exercise exr:phe-planet-x {level=1 kind=computation}
Một hành tinh có bán kính gấp đôi Trái Đất và cùng khối lượng riêng trung bình. (a) Gia tốc trọng trường của nó lớn hơn theo hệ số nào? (b) Hãy tìm ngọn núi granit cao nhất trên nó. (c) Một vệ tinh có bán kính bằng một phần mười bán kính Trái Đất và cùng khối lượng riêng. Hãy tìm ngọn núi cao nhất của nó, và so sánh với bán kính của nó.
:::

::: exercise exr:phe-peaks-fit {level=2 kind=data}
Hãy dùng các độ cao trong `planet-peaks` và các gia tốc trọng trường của @fig:phe-peaks. (a) Hãy tìm số mũ $n$ trong $h \propto g^{-n}$ chỉ từ Trái Đất và Sao Hỏa. (b) Hãy tìm nó chỉ từ Trái Đất và Mặt Trăng. (c) Giá trị nào phù hợp với @eq:phe-hmax, và tại sao cặp kia không kiểm tra được cận?
:::

::: exercise exr:phe-cone {level=2 kind=estimation}
@fig:phe-exr-cone vẽ một ngọn núi như một hình nón có độ cao $h$ và bán kính đáy $a$. (a) Hãy chứng tỏ rằng áp suất trung bình lên đáy của nó là $\rho g h/3$. (b) Hãy tìm $h_\mathrm{max}$ trên Trái Đất nếu áp suất trung bình phải nằm dưới $\sigma_\mathrm{y}$. (c) Ngọn núi cao nhất của Trái Đất phù hợp hơn với áp suất nào, áp suất dưới đỉnh hay áp suất trên toàn đáy?
:::

::: figure fig:phe-exr-cone {fig=f1-11-exr-cone width=0.8}
Một ngọn núi như một hình nón bằng đá có độ cao $h$ và bán kính đáy $a$, cho @exr:phe-cone. Đá dưới đỉnh mang toàn bộ độ cao $h$, còn đá dưới chân núi mang rất ít.
:::

::: exercise exr:phe-ice-round {level=2 kind=computation}
Băng lạnh có giới hạn chảy khoảng $\qty{1e7}{Pa}$ và khối lượng riêng $\qty{1000}{kg/m^3}$. (a) Hãy tìm $R_\mathrm{round}$ cho một thiên thể băng theo @eq:phe-round. (b) Vệ tinh Mimas của Sao Thổ có bán kính trung bình khoảng 200 km và có dạng tròn. Hyperion có bán kính trung bình khoảng 135 km và không tròn. Các điều này có phù hợp với (a) không?
:::

::: exercise exr:phe-round-program {level=3 kind=derivation}
Trên một thiên thể nhỏ, trọng trường giảm theo độ cao. Hãy lấy một cột có độ cao $h$ trên một thiên thể có khối lượng $M$ và bán kính $R$, sao cho $g(r) = GM/r^{2}$. (a) Hãy chứng tỏ rằng áp suất ở đáy cột là $\rho g h R/(R + h)$, với $g = GM/R^{2}$. (b) Hãy cho nó bằng $\sigma_\mathrm{y}$, và viết $H = \sigma_\mathrm{y}/(\rho g)$. Hãy giải ra $h$. (c) Hãy chứng tỏ rằng $h \approx H$ khi $H \ll R$, và không có độ cao nào là quá lớn khi $H \geq R$. (d) Ý (c) nói gì về ý nghĩa của $R_\mathrm{round}$? Hãy kiểm tra với Vesta.
:::

## Ước lượng từ nguyên tử

::: exercise exr:phe-densities {level=1 kind=computation}
Hãy ước lượng khối lượng riêng của liti ($A = 7$), nhôm ($A = 27$), đồng ($A = 63.5$) và chì ($A = 207$) theo @eq:phe-density với $d = \qty{0.25}{nm}$. Các giá trị đo là 534, 2700, 8960 và 11 340 kg/m³. (a) Hãy tìm mỗi ước lượng theo phần của giá trị đo. (b) Các ước lượng lệch ít hơn hệ số hai, nhưng $A$ thay đổi theo hệ số 30. Điều này nói gì về kích thước của các nguyên tử?
:::

::: exercise exr:phe-pair-curve {level=2 kind=data}
@fig:phe-exr-pair cho năng lượng của một cặp nguyên tử theo khoảng cách giữa chúng. (a) Hãy đọc độ sâu $E_\mathrm{b}$ và khoảng cách $d$ ở đáy. (b) Hãy ước lượng $B$ theo @eq:phe-bulk. (c) Gần đáy, đường cong gần với parabol $\frac{1}{2}k(r - d)^{2} - E_\mathrm{b}$. Hãy đọc $k$ từ hình, và ước lượng $B \approx k/d$. (d) Hãy so sánh (b) và (c). Giá trị nào gần với độ cứng hơn, và tại sao?
:::

::: figure fig:phe-exr-pair {fig=f1-11-exr-pair width=0.8}
Năng lượng của một cặp nguyên tử giả định theo khoảng cách giữa chúng, cho @exr:phe-pair-curve. Đường nét đứt là một parabol khớp với đáy.
:::

## Ước lượng năng lượng

::: exercise exr:phe-chocolate {level=1 kind=estimation}
Nhãn của một thanh sô-cô-la ghi 2200 kJ cho 100 g. Một người leo núi 70 kg ăn thanh sô-cô-la đó. Cơ bắp biến khoảng một phần tư năng lượng của thức ăn thành công. (a) Với năng lượng của thanh sô-cô-la, người leo núi có thể lên cao bao nhiêu? (b) Một lần leo Everest từ trại chân núi ở 5400 m cần bao nhiêu thanh, nếu chỉ tính công chống lại trọng lực?
:::

::: exercise exr:phe-phone {level=1 kind=computation}
Pin của một điện thoại tích $\qty{15}{W.h}$ và có khối lượng 45 g. (a) Hãy tìm năng lượng của nó tính bằng jun và cho mỗi kilôgam. (b) Hãy so sánh nó với pin AA và với xăng trên @fig:phe-ladder. (c) Theo @eq:phe-chem-rule, mỗi nhóm 10 u của pin cho bao nhiêu electronvôn?
:::

::: exercise exr:phe-stairs {level=2 kind=estimation}
@fig:phe-exr-stairs cho thấy một người 60 kg chạy lên một cầu thang 20 bậc, mỗi bậc cao 17 cm, trong 6 s. (a) Hãy tìm công suất của công chống lại trọng lực. (b) Hãy so sánh nó với @fig:phe-power ở 6 s. Hãy nêu hai lí do vì sao hai giá trị có thể khác nhau. (c) Hãy tìm công suất của thức ăn mà lần chạy này dùng.
:::

::: figure fig:phe-exr-stairs {fig=f1-11-exr-stairs width=1}
Một người chạy lên một cầu thang 20 bậc, mỗi bậc cao 17 cm, trong 6 s, cho @exr:phe-stairs.
:::

::: exercise exr:phe-brakes {level=2 kind=estimation}
Một ô tô 1500 kg ở 100 km/h dừng lại bằng phanh. Mỗi bánh trong bốn bánh của nó có một đĩa phanh bằng thép 6 kg, với nhiệt dung riêng $\qty{450}{J/(kg.K)}$. (a) Hãy tìm độ tăng nhiệt độ của các đĩa, nếu chúng giữ toàn bộ năng lượng. (b) Một ô tô dừng mười lần trong một thời gian ngắn trên một con đường đèo. Câu (a) nói gì về các phanh?
:::

::: exercise exr:phe-sun-mass {level=2 kind=computation}
Mặt Trời cho ra công suất $L_\odot = \qty{3.83e26}{W}$. (a) Theo $E = mc^{2}$, hãy tìm khối lượng mà nó mất mỗi giây dưới dạng ánh sáng. (b) Hãy tìm khối lượng mà nó mất trong 10 tỉ năm, theo phần của khối lượng của nó. (c) Hãy so sánh con số này với khối lượng mà các phản ứng mất khi một phần mười Mặt Trời cháy. Hãy dùng 0,71 % từ @sec:phe-energy.
:::

::: exercise exr:phe-kelvin {level=3 kind=derivation}
Kelvin lấy năng lượng hấp dẫn làm nhiên liệu của Mặt Trời. (a) Hãy xây một quả cầu đồng chất có khối lượng riêng $\rho$ từng lớp vỏ một. Một lớp vỏ bán kính $r$ và bề dày $\mathrm{d}r$ đi từ rất xa tới một quả cầu có khối lượng $\frac{4}{3}\pi\rho r^{3}$. Hãy chứng tỏ rằng năng lượng mà cả quả cầu giải phóng là $\frac{3}{5}GM^{2}/R$. (b) Hãy tìm thời gian sống của Mặt Trời ở công suất hiện nay với năng lượng này. (c) Kelvin tìm được hàng chục triệu năm. Các nhà địa chất thời ông đòi hàng trăm triệu năm. Ai đúng, và vì sao Kelvin không thể biết điều đó?
:::

## Thí nghiệm: cân các giọt

::: exercise exr:phe-eye-drops {level=1 kind=data}
Hãy dùng khối lượng của một giọt nước của bạn từ @lab:phe-drop-mass, hoặc 37,6 mg của các số đọc mô phỏng. (a) Một lọ thuốc nhỏ mắt chứa 10 mL một chất lỏng giống nước. Từ đầu ống của bạn, nó cho bao nhiêu giọt? (b) Đầu của lọ có bán kính bằng một nửa đầu ống của bạn. Nó cho bao nhiêu giọt? (c) Vì sao một lọ thuốc nhỏ mắt có đầu hẹp?
:::

::: exercise exr:phe-alcohol {level=2 kind=data}
Một học sinh dùng đầu ống của các số đọc mô phỏng ở @lab:phe-drop-mass, cho 37,6 mg với một giọt nước. Sau đó học sinh này cho ba lần 100 giọt cồn sát trùng rơi xuống. @fig:phe-exr-liquids cho thấy khối lượng của một giọt của ba chất lỏng. (a) Hãy tìm khối lượng của một giọt cồn và sai số chuẩn của nó. (b) Hãy tìm sức căng mặt ngoài của cồn bằng phương pháp trọng lượng giọt. (c) Các bảng cho $\qty{0.023}{N/m}$. Giá trị của bạn có khớp không? (d) Cồn có khối lượng riêng $\qty{786}{kg/m^3}$. Vì sao định luật Tate không cần đến nó?
:::

::: figure fig:phe-exr-liquids {fig=f1-11-exr-liquids width=0.8}
Khối lượng của một giọt từ một đầu ống với ba chất lỏng, cho @exr:phe-alcohol. Nước và nước xà phòng là các số đọc mô phỏng của @sec:phe-drops-lab. Ba lần đo của cồn, 1,19 g, 1,22 g và 1,20 g cho 100 giọt, là giả định. Các thanh là một sai số chuẩn.
:::
