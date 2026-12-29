---
title: Ánh sáng là sóng điện từ
source: content/E3-optics/01-what-light-is/04-lit-em-wave.md
source_hash: "0d3be3c8"
translator: agent
reviewed_by: ""
---

Mô hình sóng của @sec:lit-waves nói rằng ánh sáng là sóng, nhưng không nói cái gì dao động. E1 cho câu trả lời: ánh sáng là sóng của điện trường và từ trường. Mục này nhắc lại kết quả đó, tìm độ lớn của các trường trong một chùm sáng, và cho thấy một đầu thu ánh sáng đo cái gì. Cuối mục, ánh sáng yếu cho thấy một tính chất hạt mà không sóng trường nào có.

## Tốc độ của Maxwell

E1, Chương 13, suy ra một phương trình sóng từ các phương trình Maxwell trong chân không. Các sóng của nó chuyển động với tốc độ $1/\sqrt{\varepsilon_0\mu_0}$ (@eq:emw-c), và con số này bằng \qty{2.998e8}{m/s}, tốc độ ánh sáng. Maxwell so sánh con số của ông với các tốc độ của Fizeau và Foucault, và năm 1865 ông kết luận rằng ánh sáng là một sóng điện từ [@maxwell1865]. Năm 1888, Heinrich Hertz tạo ra các sóng như vậy bằng tia lửa điện và thấy rằng chúng phản xạ, khúc xạ và giao thoa như ánh sáng [@hertz1888].

Trong một sóng phẳng, các trường $\mathbf{E}$ và $\mathbf{B}$ vuông góc với nhau và với hướng truyền của sóng, và $B_0 = E_0/c$ (@eq:emw-b0). Sóng này là sóng ngang, như sự phân cực của @sec:lit-waves đòi hỏi. Ánh sáng đỏ \qty{650}{nm} là một sóng như vậy, với tần số \qty{461}{THz} của @ex:lit-frequency. Vi sóng của một lò vi sóng, với tần số \qty{2.45}{GHz}, cũng vậy, và cả hai đều chuyển động với tốc độ $c$ trong chân không.

## Độ rọi năng lượng

Một chùm sáng mang năng lượng. E1 cho dòng năng lượng trong các trường bằng vectơ Poynting $\mathbf{S}$ (@eq:emw-poynting). Độ lớn của nó thay đổi hai lần trong mỗi chu kì của sóng, quá nhanh đối với mọi dụng cụ đo. Cái mà dụng cụ đo và mắt đáp ứng là dòng năng lượng trung bình.

::: definition def:lit-irradiance (Độ rọi năng lượng)
**Độ rọi năng lượng** $I$ trên một bề mặt là công suất trung bình của ánh sáng chiếu tới bề mặt đó, tính trên mỗi đơn vị diện tích của nó. Đơn vị của nó là $\mathrm{W/m^2}$. Với một sóng phẳng trong chân không, trên một bề mặt vuông góc với sóng, nó là giá trị trung bình của $\lvert\mathbf{S}\rvert$ qua nhiều chu kì,
$$ I = \frac{1}{2}\,c\,\varepsilon_0 E_0^2 , \qquad E_0 = \sqrt{\frac{2I}{c\,\varepsilon_0}} . $$ {#eq:lit-irradiance}
:::

E1 gọi cùng đại lượng này là cường độ sóng và viết nó bằng cùng chữ cái (@eq:emw-intensity). Quang học dành từ cường độ cho một công suất trên mỗi đơn vị góc khối, như cường độ sáng của @sec:lit-measuring, nên tập này dùng độ rọi năng lượng. Một chùm sáng có công suất $P$ chiếu đều lên diện tích $A$ cho $I = P/A$. Ánh sáng Mặt Trời phía trên khí quyển có $I = \qty{1361}{W/m^2}$ [@kopp2011], và E1 tìm ra biên độ trường của nó, $E_0 = \qty{1.01}{kV/m}$ (@ex:emw-sunlight).

::: example ex:lit-pointer-field (Trường của một bút laser)
Một bút laser đỏ phát \qty{1.0}{mW} trong một chùm sáng rộng \qty{1.0}{mm}. Tìm độ rọi năng lượng trong chùm sáng và biên độ của các trường của nó. Coi công suất trải đều trên chùm sáng.

*Ước lượng.* Một milioát trên một milimét vuông là $10^{-3}/10^{-6} = \qty{1000}{W/m^2}$, cỡ độ rọi năng lượng của ánh sáng Mặt Trời. Vậy trường cỡ \qty{1}{kV/m}.

*Lời giải.* Diện tích của chùm sáng là $\pi(\qty{0.50e-3}{m})^2 = \qty{7.85e-7}{m^2}$, nên $I = P/A = \qty{1273}{W/m^2}$. Theo @eq:lit-irradiance,
$$ E_0 = \sqrt{\frac{2 \times \qty{1273}{W/m^2}}{\const{c}\times\const{epsilon_0}}} = \qty{979}{V/m} , $$
và $B_0 = E_0/c = \qty{3.27}{\micro T}$.

*Kiểm tra.* Đơn vị: $\mathrm{W\,m^{-2}}$ chia cho $\mathrm{m\,s^{-1}\,F\,m^{-1}}$ là $\mathrm{V^2/m^2}$, vì một oát bằng một vôn nhân một ampe, và một fara bằng một ampe giây chia cho một vôn. Trường khớp với ước lượng, và gần bằng trường của ánh sáng Mặt Trời.
:::

Trên một tấm bìa, vệt sáng của bút laser không sáng hơn ánh sáng Mặt Trời, nhưng nó nguy hiểm hơn nhiều cho mắt. Mặt Trời là một đĩa rộng \qty{9.3}{mrad}, và mắt tạo ra ảnh của nó trên màng lưới rộng khoảng \qty{0.16}{mm}. Qua một đồng tử rộng \qty{2}{mm}, ánh sáng Mặt Trời ở mặt đất đưa khoảng \qty{3}{mW} vào ảnh đó, nên độ rọi năng lượng ở đó khoảng \qty{1.5e5}{W/m^2}. Chùm sáng của bút laser là chùm song song, và mắt hội tụ nó thành một vệt rộng khoảng \qty{30}{\micro m}, một giới hạn do nhiễu xạ quy định. Khi đó một milioát của nó cho khoảng \qty{1.4e6}{W/m^2}, gấp mười lần ảnh của Mặt Trời. Vì thế các bài thực hành của tập này chỉ dùng một bút laser đỏ yếu, và không bao giờ để chùm sáng hay ánh sáng phản xạ của nó đi vào mắt. @fig:lit-fields so sánh các trường của một số nguồn sáng thường gặp.

::: figure fig:lit-fields {fig=e3-01-fields width=1}
Biên độ trường $E_0$ theo độ rọi năng lượng $I$, theo @eq:lit-irradiance, trên các thang logarit, cho ánh sáng của sao Sirius, trăng tròn, một mặt bàn dưới đèn, một bút laser \qty{1}{mW}, ánh sáng Mặt Trời phía trên khí quyển, và chùm sáng của bút laser hội tụ trên màng lưới, trong một vệt rộng \qty{30}{\micro m}. Độ rọi năng lượng của Sirius và Mặt Trăng được tính từ cấp sao biểu kiến của chúng, như thể ánh sáng của chúng có phổ của Mặt Trời.
:::

## Một đầu thu đo cái gì

Trường của ánh sáng đỏ đổi dấu $9{,}2 \times 10^{14}$ lần trong mỗi giây. Không đầu thu nào theo kịp nó. Một điốt quang, cảm biến của máy ảnh điện thoại, một phim ảnh và mắt đều đáp ứng với năng lượng mà ánh sáng truyền cho chúng. Tín hiệu của chúng tăng theo bình phương của trường, lấy trung bình qua khoảng thời gian mà chúng đáp ứng. Một đầu thu loại này là một **đầu thu bậc hai**.

Với một sóng sin, giá trị trung bình của $\cos^2$ qua nhiều chu kì là $\tfrac{1}{2}$, nên giá trị trung bình của $E^2$ là $\tfrac{1}{2}E_0^2$, và tín hiệu tỉ lệ với độ rọi năng lượng (@fig:lit-square-law). Một điốt quang nhanh đáp ứng trong khoảng \qty{1}{ns}, tức $4{,}6 \times 10^{5}$ chu kì của ánh sáng đỏ. Một điốt quang silic cho dòng điện khoảng \qty{0.4}{mA} cho mỗi milioát ánh sáng đỏ. Mắt lấy trung bình qua vài phần trăm giây, tức khoảng $10^{13}$ chu kì.

::: figure fig:lit-square-law {fig=e3-01-square-law width=1 interactive=lit-square-law}
Cái mà một đầu thu bậc hai thấy. (a) Trường $E$ của ánh sáng đỏ, \qty{461}{THz}, qua bốn chu kì, khoảng \qty{9}{fs}. (b) Bình phương $E^2$ của nó, thay đổi hai lần trong mỗi chu kì, và giá trị trung bình $\tfrac{1}{2}E_0^2$ (nét đứt) mà một đầu thu báo ra. (c) Một sóng có biên độ bằng một nửa: giá trị trung bình giảm còn một phần tư. Trong hình động, hãy làm trường chậm lại $10^{14}$ lần, để một chu kì kéo dài khoảng \qty{0.2}{s}. Sau đó hãy rút ngắn thời gian mà đầu thu lấy trung bình, và xem số đọc của nó bám theo $E^2$.
:::

Đầu thu làm mất pha của sóng. Hai sóng chỉ khác nhau về pha cho cùng một số đọc. Để thấy một pha, bạn phải thêm một sóng thứ hai và đo độ rọi năng lượng của tổng: đó là giao thoa, chủ đề của Chương 7. Đó cũng là lí do một bức ảnh ghi lại độ rọi năng lượng của ánh sáng nhưng không ghi lại pha của nó. Ảnh toàn kí, vốn ghi lại cả pha, là một bức ảnh chụp tổng của hai sóng.

## Photon trong ánh sáng yếu

Hãy làm ánh sáng yếu dần, yếu dần, và bức tranh đầu thu bậc hai không còn đúng. Một đầu thu nhạy không còn cho một tín hiệu đều nữa, mà cho các tiếng tách riêng rẽ. Ánh sáng trao năng lượng của nó theo từng gói có độ lớn $h\nu$, với hằng số Planck $h$. Các gói này là các photon của Q1, Chương 4. Với ánh sáng đỏ \qty{650}{nm}, $h\nu = \qty{3.06e-19}{J}$, tức \qty{1.91}{eV}.

::: example ex:lit-photon-rate (Các photon của một bút laser)
Bút laser của @ex:lit-pointer-field phát bao nhiêu photon trong mỗi giây? Trung bình chúng cách nhau bao xa dọc theo chùm sáng?

*Ước lượng.* Một milioát là $10^{-3}$ J trong mỗi giây, và mỗi photon mang khoảng $3 \times 10^{-19}$ J, nên khoảng $3 \times 10^{15}$ photon đi ra trong mỗi giây.

*Lời giải.* Số photon mỗi giây là $P/(h\nu) = \qty{1.0e-3}{W}/\qty{3.06e-19}{J} = \qty{3.27e15}{s^{-1}}$. Trong một giây, photon đầu tiên đi được \qty{3.00e8}{m}, nên khoảng cách trung bình giữa chúng dọc theo chùm sáng là $\qty{3.00e8}{m}/(3{,}27 \times 10^{15}) = \qty{9.2e-8}{m}$, khoảng \qty{92}{nm}.

*Kiểm tra.* Đơn vị của $P/(h\nu)$ là $\mathrm{J\,s^{-1}}/\mathrm{J} = \mathrm{s^{-1}}$. Một khoảng cách \qty{92}{nm} bằng một phần bảy bước sóng, nên chùm sáng là một dòng dày đặc, và bức tranh sóng mô tả tốt chùm sáng này.
:::

Năm 1909, Geoffrey Taylor chụp ảnh các vân trong bóng của một cây kim với ánh sáng yếu đến mức lần phơi sáng dài nhất mất khoảng ba tháng [@taylor1909]. Khi đó các photon cách nhau hàng trăm mét dọc theo chùm sáng, nên hầu như không bao giờ có hơn một photon trong dụng cụ. Các vân sắc nét như với ánh sáng mạnh. @fig:lit-photons cho thấy một bức ảnh như vậy hình thành dần như thế nào. Mỗi photon tạo ra một chấm tại một chỗ, và sóng chỉ quy định xác suất của mỗi chỗ. Chỉ nhiều chấm mới cho thấy hình ảnh của sóng.

::: figure fig:lit-photons {fig=e3-01-photons width=1}
Một bức ảnh mô phỏng các vân hai khe trong ánh sáng yếu, tạo thành từ các photon đơn lẻ: (a) 20 photon, (b) 200 và (c) 2000. (d) 20 000 photon được đếm trong các dải hẹp, cùng với độ rọi năng lượng của hình ảnh sóng (đường cong). Mỗi chấm là một photon. Chương trình đặt mỗi photon tại một chỗ ngẫu nhiên, với xác suất tỉ lệ với độ rọi năng lượng của hình ảnh sóng. Hình ảnh này không phải là một phép đo.
:::

Vậy ánh sáng không phải là một dòng các viên bi nhỏ, cũng không phải là một sóng trơn. Nó trao năng lượng theo từng photon, và sóng cho biết các photon có thể tới đâu. Với một chùm sáng một milioát, các photon nhiều đến mức sóng và độ rọi năng lượng của mục này mô tả mọi thứ bạn có thể đo. Q1 đi sâu hơn vào photon, và Q6 xét ánh sáng yếu bằng lí thuyết lượng tử.

::: check chk:lit-em-wave
1. Ánh sáng \qty{500}{nm} và một vi sóng \qty{2.45}{GHz} chuyển động trong chân không. Sóng nào nhanh hơn? Tìm bước sóng của vi sóng.
2. Độ rọi năng lượng của một chùm sáng tăng gấp 4 lần. Biên độ điện trường của nó tăng bao nhiêu lần?
3. Vì sao một điốt quang cho cùng một dòng điện với hai chùm sáng có cùng công suất và chỉ khác nhau về pha?
4. Tìm năng lượng của một photon ánh sáng lục \qty{532}{nm}, tính bằng jun và bằng electronvôn.
:::
