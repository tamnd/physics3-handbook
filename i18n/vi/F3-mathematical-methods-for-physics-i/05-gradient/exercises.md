---
title: Bài tập
source: content/F3-mathematical-methods-for-physics-i/05-gradient/exercises.md
source_hash: "51b27a90"
translator: agent
reviewed_by: ""
---

## Trường và bản đồ

::: exercise exr:grd-predict-check {level=1 kind=computation}
Ngọn đồi của @fig:grd-predict có độ cao $h = h_0 e^{-(x^2/a^2 + y^2/b^2)}$, với $h_0 = \qty{100}{m}$, $a = \qty{600}{m}$ và $b = \qty{300}{m}$, $x$ hướng về phía đông và $y$ hướng về phía bắc. Các điểm là A tại $(0, \qty{250}{m})$, B tại $(\qty{500}{m}, 0)$ và C tại $(\qty{60}{m}, \qty{30}{m})$. (a) Tìm độ cao và $\lvert \nabla h \rvert$ tại mỗi điểm. (b) Điểm nào dốc nhất, và điểm nào ít dốc nhất? So sánh với các dự đoán của bạn. (c) Tìm hướng của $-\nabla h$ tại A, và nói nước đi theo mũi tên nào của hình. (d) Tìm $\nabla h$ tại đỉnh, và trả lời học sinh đó.
:::

::: exercise exr:grd-plate {level=1 kind=computation}
Một tấm kim loại mỏng được nung nóng tại một điểm, và nhiệt độ của nó là $T = 40 - 50x^2 - 100y^2$, tính bằng °C với $x$ và $y$ tính bằng mét (@fig:grd-exr-plate). (a) Các đường đẳng nhiệt có hình dạng gì? (b) Tìm $\nabla T$ tại điểm $(\qty{0.10}{m}, \qty{0.10}{m})$, và độ dài của nó. (c) Tìm hướng mà nhiệt truyền đi tại đó, và so sánh nó với hướng đi thẳng ra xa điểm nóng.
:::

::: figure fig:grd-exr-plate {fig=f3-05-exr-plate width=0.7}
Các đường đẳng nhiệt của tấm kim loại của @exr:grd-plate, cách nhau \qty{0.5}{°C}, với điểm nóng ở tâm và điểm $(\qty{0.10}{m}, \qty{0.10}{m})$.
:::

::: exercise exr:grd-field-lines {level=2 kind=derivation}
Một trường trong mặt phẳng là $\mathbf{F} = x\,\hat{\mathbf{x}} + 2y\,\hat{\mathbf{y}}$ (@fig:grd-exr-field-lines). (a) Vẽ các mũi tên của nó tại các điểm $(1, 0)$, $(1, 1)$, $(0, 1)$ và $(-1, 1)$. (b) Một đường sức có hệ số góc $\mathrm{d}y/\mathrm{d}x = F_y/F_x$. Chứng tỏ rằng các đường sức là các đường cong $y = Cx^2$, với $C$ là một hằng số, và hai trục. (c) Chứng tỏ rằng $\mathbf{F}$ là gradient của $f = \tfrac12 x^2 + y^2$, và kiểm tra rằng các đường sức cắt các đường mức của $f$ theo một góc vuông tại điểm $(1, 1)$.
:::

::: figure fig:grd-exr-field-lines {fig=f3-05-exr-field-lines width=0.7}
Các mũi tên của trường $\mathbf{F} = x\,\hat{\mathbf{x}} + 2y\,\hat{\mathbf{y}}$ của @exr:grd-field-lines trên một lưới, với các đường mức của $f = \tfrac12 x^2 + y^2$ (nét mảnh).
:::

## Gradient

::: exercise exr:grd-radial {level=2 kind=derivation}
Gọi $r = (x^2 + y^2 + z^2)^{1/2}$ là khoảng cách từ gốc. (a) Chứng tỏ rằng $\nabla r = \mathbf{r}/r = \hat{\mathbf{r}}$, và giải thích điều này bằng các mặt mức của $r$. (b) Chứng tỏ rằng một thế năng $U(r)$ chỉ phụ thuộc vào $r$ cho lực $\mathbf{F} = -U'(r)\,\hat{\mathbf{r}}$, dọc theo đường thẳng tới gốc. (c) Hai nguyên tử argon có thế năng $U = 4\varepsilon\bigl[(\sigma/r)^{12} - (\sigma/r)^6\bigr]$, với $\sigma = \qty{0.34}{nm}$. Tìm khoảng cách tại đó lực bằng không, và nói lực là lực đẩy hay lực hút ở các khoảng cách ngắn hơn.
:::

::: exercise exr:grd-ellipse {level=1 kind=computation}
Điểm $(2, 1)$ nằm trên đường mức $f = 2$ của $f = x^2/4 + y^2$, một elip. (a) Tìm $\nabla f$ tại điểm đó. (b) Tìm một vectơ đơn vị dọc theo elip tại điểm đó, và kiểm tra rằng tích vô hướng của nó với $\nabla f$ bằng không. (c) Một viên bi nhỏ trên một cái bát có độ cao $f$, tính bằng mét, bắt đầu đứng yên tại điểm đó. Nó bắt đầu lăn theo hướng nào?
:::

::: exercise exr:grd-window {level=2 kind=computation}
Một cửa sổ có hai tấm kính, mỗi tấm dày \qty{4.0}{mm} với $\lambda = \qty{1.0}{W/(m K)}$, và một lớp không khí tĩnh dày \qty{12}{mm} giữa chúng, với $\lambda = \qty{0.025}{W/(m K)}$. Hai mặt của cửa sổ chênh nhau \qty{16}{K}. (a) Cùng một mật độ dòng nhiệt đi qua mỗi lớp. Hãy tìm nó, bỏ qua các màng không khí trên các mặt ngoài. (b) Tìm $\lvert \nabla T \rvert$ trong kính và trong không khí, và độ giảm nhiệt độ qua mỗi lớp. (c) So sánh mật độ dòng nhiệt này với mật độ dòng nhiệt của một tấm kính \qty{4.0}{mm} với cùng độ chênh \qty{16}{K}. Nói vì sao kết quả cho một tấm kính lớn hơn nhiều so với một cửa sổ thật.
:::

## Hướng, lực và bản đồ thực

::: exercise exr:grd-ski {level=1 kind=computation}
Trên một sườn trượt tuyết, độ cao có gradient $\nabla h = -0{,}30\,\hat{\mathbf{x}} - 0{,}40\,\hat{\mathbf{y}}$, như nhau tại mọi điểm (@fig:grd-exr-ski). (a) Tìm độ dốc lớn nhất, góc của nó, và hướng của đường dốc nhất. (b) Tìm độ dốc của một đường trượt về phía đông. (c) Tìm độ dốc của một đường trượt hợp với đường dốc nhất một góc $30^\circ$. (d) Một đường trượt nằm ngang theo hai hướng nào?
:::

::: figure fig:grd-exr-ski {fig=f3-05-exr-ski width=0.7}
Các đường đồng mức của sườn trượt tuyết của @exr:grd-ski, cách nhau \qty{10}{m}, với đường dốc nhất (màu nhấn) và hai đường trượt, một về phía đông và một hợp với đường dốc nhất một góc $30^\circ$.
:::

::: exercise exr:grd-trail {level=2 kind=estimation}
Một sườn đồi cao lên \qty{300}{m} với độ dốc lớn nhất 0,35. Một lối đi bộ leo lên nó với độ dốc 0,08. (a) Tìm góc giữa lối đi và đường dốc nhất. (b) Tìm chiều dài của lối đi, và chiều dài của đường dốc nhất từ chân lên đỉnh. (c) Nếu mỗi đoạn của lối đi dài khoảng \qty{200}{m}, nó có bao nhiêu khúc quanh gấp?
:::

::: exercise exr:grd-ship {level=1 kind=computation}
Một con tàu đi qua một frông nhiệt trên đại dương, nơi nhiệt độ của nước trên mặt tăng \qty{2.0}{K} trên \qty{10}{km} về phía bắc. Con tàu chạy về phía đông bắc với tốc độ \qty{6.0}{m/s}. Tìm tốc độ thay đổi mà nhiệt kế của nó trong nước đọc được, tính bằng K/s và bằng K mỗi giờ.
:::

::: exercise exr:grd-gravity-height {level=2 kind=computation}
Gần mặt đất ta dùng $U = mgz$, và ở xa nó ta dùng $U = -GMm/r$. (a) Dùng @eq:grd-gravity-force để chứng tỏ rằng độ lớn của trường ở độ cao $z$ là $g(z) = g\,R^2/(R + z)^2$, với $g = GM/R^2$. (b) Tìm độ cao tại đó trường nhỏ hơn ở mặt đất 1 phần trăm, với $R = \const{R_E_mean}$. (c) Một máy bay bay ở độ cao \qty{11}{km}. $U = mgz$ có cho thế năng của nó với sai số dưới 1 phần trăm không?
:::

::: exercise exr:grd-weather-map {level=2 kind=context}
Trên một bản đồ thời tiết, các đường đẳng áp được vẽ cách nhau \qty{4}{hPa}, và trên một vùng biển chúng thẳng và cách nhau \qty{250}{km} (@fig:grd-exr-isobars). (a) Tìm độ lớn của gradient nằm ngang của áp suất, tính bằng Pa/m. (b) Tìm lực đẩy của áp suất lên mỗi mét khối không khí, và gia tốc của không khí có khối lượng riêng \qty{1.2}{kg/m^3}. (c) Tìm tốc độ sau \qty{3}{h} nếu không có lực nào khác tác dụng. Gió trên biển gần \qty{10}{m/s} và thổi gần như dọc theo các đường đẳng áp. Điều này cho bạn biết gì về các lực khác?
:::

::: figure fig:grd-exr-isobars {fig=f3-05-exr-isobars width=0.8}
Các đường đẳng áp thẳng cách nhau \qty{4}{hPa} trên một vùng biển, với lực đẩy của áp suất lên một khối không khí (màu nhấn) cắt ngang chúng và gió thổi gần như dọc theo chúng.
:::

::: exercise exr:grd-pool {level=1 kind=computation}
Một chiếc điện thoại trong một túi chống nước đọc áp suất ở đáy một bể bơi và ở chỗ cao hơn \qty{1.0}{m}. Độ chênh là \qty{9.79}{kPa}. (a) Tìm khối lượng riêng của nước. (b) So sánh gradient của áp suất với gradient của không khí trong @ex:grd-air-density, và nói vì sao tỉ số bằng tỉ số của hai khối lượng riêng.
:::

::: exercise exr:grd-hill-grid {level=1 kind=computation}
Một lưới độ cao có bước \qty{25}{m} theo cả hai hướng (@fig:grd-exr-grid). Các độ cao, tính bằng mét, là 142, 148 và 151 trên hàng phía bắc, 130, 137 và 141 trên hàng giữa, và 118, 125 và 131 trên hàng phía nam, mỗi hàng từ tây sang đông. (a) Tìm $\nabla h$ tại điểm giữa bằng sai phân trung tâm. (b) Tìm độ dốc lớn nhất và hướng của đường dốc nhất tại đó. (c) Tìm sai phân tiến và sai phân lùi theo $x$ tại điểm giữa, và so sánh trung bình của chúng với sai phân trung tâm.
:::

::: figure fig:grd-exr-grid {fig=f3-05-exr-grid width=0.6}
Lưới độ cao của @exr:grd-hill-grid, tính bằng mét, với bước \qty{25}{m}. Điểm giữa và bốn điểm lân cận của nó được đánh dấu.
:::

::: exercise exr:grd-saddle {level=3 kind=derivation}
Giữa hai đỉnh, một con đèo có độ cao $h = h_0 + c(x^2 - y^2)$ gần chỗ giữa của nó, với $h_0 = \qty{500}{m}$ và $c = \qty{2.0e-4}{1/m}$ (@fig:grd-exr-saddle). (a) Chứng tỏ rằng $\nabla h = 0$ tại chỗ giữa, nhưng chỗ giữa không phải là đỉnh cũng không phải là đáy. (b) Tìm các đường đồng mức đi qua chỗ giữa. (c) Tìm các đường dốc nhất, và chứng tỏ rằng nước đặt tại $(\qty{100}{m}, \qty{1}{m})$ chảy trước tiên về phía đèo rồi sau đó ra xa nó. Nước ở đâu theo $y$ khi $x$ đã giảm xuống \qty{10}{m}?
:::

::: figure fig:grd-exr-saddle {fig=f3-05-exr-saddle width=0.7}
Các đường đồng mức của con đèo của @exr:grd-saddle, với hai đỉnh dọc theo $x$ và hai thung lũng dọc theo $y$. Điểm $(\qty{100}{m}, \qty{1}{m})$ được đánh dấu.
:::

::: exercise exr:grd-srtm-step {level=3 kind=data}
Dùng tệp `extract/hill.csv` của bộ dữ liệu `elevation-hill`, với hàng 0 ở mép phía bắc và cột 0 ở mép phía tây, đếm từ 0, và các bước của @sec:grd-maps. (a) Tại điểm ở hàng 142 và cột 120, điểm của @ex:grd-srtm-slope, tính $\lvert \nabla h \rvert$ bằng sai phân trung tâm với các bước 1, 2, 4, 8 và 16 điểm lưới. (b) Làm như vậy tại điểm ở hàng 137 và cột 142, nơi có độ dốc lớn nhất của lưới với bước một điểm. (c) Giải thích xu hướng tại mỗi điểm bằng các sai số của @sec:grd-maps, và chọn một bước cho mỗi điểm. (d) In ra các độ cao quanh điểm thứ hai. Bạn thấy gì ở phía tây của nó? @fig:grd-exr-step cho thấy các độ cao gần hai điểm.
:::

::: figure fig:grd-exr-step {fig=f3-05-exr-step width=0.8}
Các độ cao của `elevation-hill` quanh hai điểm của @exr:grd-srtm-step, dưới dạng tô bóng xám với các đường đồng mức cách nhau \qty{20}{m}. Các điểm đánh dấu là các điểm mà sai phân trung tâm dùng cho các bước 1, 2 và 4 điểm lưới.
:::

## Bài thực hành cầu thang bộ

::: exercise exr:grd-lab-fit {level=2 kind=data}
Dùng các số đọc mô phỏng của @lab:grd-stairwell, hoặc số đọc của chính bạn. (a) Tìm độ trôi của thời tiết từ hai số đọc ở tầng trệt, và trừ nó khỏi mỗi số đọc. (b) Khớp một đường thẳng $p = p_0 + Sz$ với sáu số đọc đã hiệu chỉnh bằng phương pháp bình phương tối thiểu, và tìm $S$ cùng độ bất định chuẩn của nó. (c) Tìm $\rho = -S/g$ cùng độ bất định của nó, khi độ cao của một bậc được biết chính xác đến \qty{1}{mm}. (d) Khớp đường thẳng với các số đọc chưa hiệu chỉnh. $\rho$ thay đổi bao nhiêu, và vì sao theo chiều đó?
:::

::: exercise exr:grd-lab-floors {level=1 kind=estimation}
Một phong vũ biểu điện thoại cho áp suất trung bình của một lần dừng \qty{30}{s} với sai số $\sigma$ khoảng \qty{1}{Pa}. Với một phép khớp các số đọc ở các độ cao $z_i$, hệ số góc có độ bất định $\sigma/\sqrt{\sum (z_i - \bar{z})^2}$, với $\bar{z}$ là độ cao trung bình. (a) Bạn chỉ đọc áp suất ở tầng trệt và ở tầng một, cao hơn \qty{3.0}{m}. Tìm độ bất định của hệ số góc, và so sánh nó với $\rho g = \qty{11.8}{Pa/m}$. (b) Bạn cần bao nhiêu tầng phía trên tầng trệt để có độ bất định 1 phần trăm? (c) Vì sao thêm tầng không làm kết quả tốt hơn khoảng 0,6 phần trăm?
:::

::: exercise exr:grd-lab-elevator {level=2 kind=context}
Bạn mang điện thoại vào thang máy của một tòa nhà cao, nơi không khí đứng yên và $\rho = \qty{1.194}{kg/m^3}$. (a) Thang máy đi lên đều với tốc độ \qty{1.5}{m/s}. Số đọc của điện thoại giảm với tốc độ bao nhiêu? Dùng @eq:grd-rate-path. (b) Điện thoại cho một số đọc mỗi giây, mỗi số đọc có sai số \qty{1}{Pa}. Bạn khớp một đường thẳng với 11 số đọc của \qty{10}{s} chuyển động đều. Tìm độ bất định của tốc độ thang máy do nhiễu của phong vũ biểu. (c) Trong không khí có cùng một nhiệt độ, áp suất là $p = p_0 e^{-z/H}$, với $H = \qty{8.58}{km}$ ở \qty{20}{°C}. Trong một tòa tháp cao \qty{90}{m}, áp suất ở nửa độ cao cách đường thẳng nối các số đọc ở chân và đỉnh bao xa? Bài thực hành \qty{15}{m} có thấy được độ cong này không?
:::
