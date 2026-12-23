---
title: Bài tập
source: content/Q1-modern-physics/01-problems-of-1900/exercises.md
source_hash: "dc91b8a9"
translator: agent
reviewed_by: ""
---

Ghi mỗi đáp số với số chữ số có nghĩa của dữ liệu. Lấy $R = \const[4]{R}$ và $k_\mathrm{B} = \const[4]{k_B}$. Các tệp dữ liệu nằm trong `data/Q1/`.

## Vật lí cổ điển và sự phân bố đều năng lượng

::: exercise exr:cri-helium-speed (Heli và nitơ) {level=1 kind=computation}
Tìm tốc độ căn quân phương của một nguyên tử heli ở $\qty{300}{K}$; khối lượng mol của heli là $\qty{4.0026}{g/mol}$. So sánh nó với tốc độ của một phân tử nitơ trong @ex:cri-nitrogen-speed, và giải thích tỉ số đó mà không dùng máy tính.
:::

::: exercise exr:cri-co2 (Cacbon điôxit) {level=2 kind=data}
Một phân tử cacbon điôxit, $\mathrm{CO_2}$, là một đường thẳng gồm ba nguyên tử, O=C=O. (a) Đếm số bậc tự do của nó: tịnh tiến, quay và dao động. (b) Năng lượng của nó có bao nhiêu số hạng bậc hai, và định lí phân bố đều năng lượng dự đoán $C_V$ bằng bao nhiêu nếu mọi chuyển động đều được tính? Nếu không có dao động nào được tính thì sao? (c) Các bảng JANAF cho $C_p = \qty{37.129}{J/(mol.K)}$ ở $\qty{298.15}{K}$ (tệp `janaf-heat-capacities/extract/298K.csv`). Tìm $C_V/R$ của khí lí tưởng và cho biết nó nói gì về các dao động.
:::

::: exercise exr:cri-atomic-weight (Nguyên tử khối từ nhiệt dung) {level=1 kind=computation}
Vào thế kỉ mười chín, các nhà hoá học dùng định luật Dulong-Petit để chọn giữa các nguyên tử khối có thể có. Một kim loại màu trắng có nhiệt dung riêng $\qty{0.235}{J/(g.K)}$ ở nhiệt độ phòng. Ước lượng khối lượng mol của nó và cho biết tên kim loại đó.
:::

::: exercise exr:cri-hydrogen-half (Khi nào chuyển động quay được tính?) {level=2 kind=data}
Dùng tệp `webbook-h2/extract/h2-isobar.csv`, tệp này cho $C_V$ của hiđrô thường từ $\qty{15}{K}$ đến $\qty{400}{K}$. (a) Tìm $C_V/R$ ở $\qty{50}{K}$, $\qty{150}{K}$ và $\qty{400}{K}$, và cho biết những chuyển động nào được tính ở mỗi nhiệt độ. (b) Tìm nhiệt độ mà tại đó các chuyển động quay giữ một nửa phần của chúng, $C_V/R = 2{,}0$, làm tròn đến $\qty{5}{K}$. (c) Các chuyển động quay của nitơ đã được tính đầy đủ ngay ở nhiệt độ sôi của nó, $\qty{77}{K}$. Một phân tử nitơ có mômen quán tính lớn hơn khoảng 30 lần so với một phân tử hiđrô. Điều này gợi ý gì về năng lượng mà một chuyển động quay chậm cần?
:::

::: exercise exr:cri-equipartition-cond (Khi định lí phân bố đều năng lượng không áp dụng được) {level=2 kind=context}
Với mỗi trường hợp, cho biết điều kiện nào của @thm:cri-equipartition không thoả mãn, hoặc cho biết không có điều kiện nào không thoả mãn. (a) Một quả bóng lăn trong một cái bát và từ từ dừng lại. (b) Một con lắc dao động với biên độ $60^\circ$ trong không khí ở nhiệt độ phòng, được đẩy bằng tay. (c) Một hạt bụi lơ lửng trong không khí lặng và bị các phân tử va chạm. (d) Dao động của một phân tử hiđrô ở $\qty{300}{K}$.
:::

## Bức xạ trong hốc

::: exercise exr:cri-modes-red (Các mode của ánh sáng đỏ) {level=1 kind=computation}
Một hộp $\qty{1}{cm^3}$ có bao nhiêu mode với bước sóng giữa $\qty{700}{nm}$ và $\qty{701}{nm}$? So sánh với @ex:cri-modes-green, và giải thích tỉ số đó từ dạng của $g(\nu)$.
:::

::: exercise exr:cri-membrane (Các mode của một cái trống) {level=2 kind=derivation}
Một cái trống hình vuông cạnh $L$ có các sóng với tốc độ $v$ bằng không ở các mép, với $k_x = n_x\pi/L$ và $k_y = n_y\pi/L$. Làm theo @der:cri-mode-count trong hai chiều. Chứng tỏ rằng số mode có tần số dưới $\nu$ là $N(\nu) = \pi A\nu^2/v^2$ với một cái trống lớn có diện tích $A$ và một phương dao động. Rồi tìm số mode trên một đơn vị diện tích và một đơn vị tần số.
:::

::: exercise exr:cri-rj-wavelength (Định luật tính trên một đơn vị bước sóng) {level=2 kind=derivation}
Năng lượng giữa $\lambda$ và $\lambda + \mathrm{d}\lambda$ bằng năng lượng giữa các tần số tương ứng. Từ @eq:cri-rayleigh-jeans, chứng tỏ rằng năng lượng trên một đơn vị thể tích, trên một đơn vị bước sóng, là $u_\lambda = 8\pi k_\mathrm{B}T/\lambda^4$. Tại sao $u_\lambda$ không phải là $u_\nu$ với $\nu$ được thay bằng $c/\lambda$?
:::

::: exercise exr:cri-firas-ratio (Định luật sai đến mức nào?) {level=2 kind=data}
Dùng tệp `cobe-firas/extract/firas-monopole.csv` và $T = \qty{2.725}{K}$. (a) Với ba hàng đầu tiên và với hàng ở $\qty{5.45}{cm^{-1}}$, tìm tần số theo gigahéc. Tìm cả tỉ số giữa độ chói theo Rayleigh-Jeans, @eq:cri-rj-radiance, và độ chói đo được. (b) Vẽ đồ thị tỉ số theo tần số cho mười hàng đầu tiên. Xu hướng đó có phù hợp với nhận định rằng định luật đúng trong giới hạn tần số thấp không?
:::

::: exercise exr:cri-cutoff (Một tần số cắt cứu được năng lượng) {level=3 kind=derivation}
Giả sử, trái với vật lí cổ điển, chỉ các mode dưới một tần số $\nu_c$ giữ năng lượng $k_\mathrm{B}T$, và các mode trên tần số đó không giữ gì. (a) Chứng tỏ rằng khi đó năng lượng trên một đơn vị thể tích là $8\pi k_\mathrm{B}T\nu_c^3/(3c^3)$. (b) Năng lượng đo được trên một đơn vị thể tích là $aT^4$ với $a = \qty{7.566e-16}{J/(m^3 K^4)}$. Tìm $\nu_c$ ở $\qty{500}{K}$ và ở $\qty{1500}{K}$. (c) $\nu_c$ phụ thuộc vào $T$ như thế nào? Điều đó gợi ý gì?
:::

## Nguyên tử

::: exercise exr:cri-balmer-fit (Hằng số Balmer từ số liệu) {level=2 kind=data}
Dùng các vạch Balmer trong không khí với $n = 3$ đến $11$ từ `nist-h-lines/extract/h-lines.csv`. (a) Vẽ đồ thị $\lambda$ theo $x = n^2/(n^2 - 4)$. @eq:cri-balmer dự đoán gì cho đồ thị này? (b) Làm khớp một đường thẳng đi qua gốc toạ độ, $\lambda = Bx$, bằng phương pháp bình phương tối thiểu, và cho giá trị $B$. (c) Tìm độ chênh lệch lớn nhất giữa một vạch và đường khớp. Nó có lớn hơn độ bất định trong tệp không?
:::

::: exercise exr:cri-lyman (Dãy tử ngoại) {level=2 kind=data}
Các vạch của hiđrô trong vùng tử ngoại chân không, từ cùng tệp đó, bắt đầu ở $\qty{121.567}{nm}$, $\qty{102.573}{nm}$ và $\qty{97.252}{nm}$. Thử quy tắc $\lambda = B'n^2/(n^2 - 1)$ với $n = 2, 3, 4$. (a) Tìm $B'$ từ vạch đầu tiên và dự đoán hai vạch còn lại. (b) So sánh $4B'$ với $B$. Các vạch của Balmer nằm trong không khí, ở đó bước sóng ngắn hơn trong chân không $0{,}028$ phần trăm. Điều đó có giải thích được độ chênh lệch không?
:::

::: exercise exr:cri-thomson-frequency (Tần số của nguyên tử Thomson) {level=2 kind=derivation}
Trong mô hình hiđrô của Thomson, một điện tích $+e$ phân bố đều trên một quả cầu bán kính $R$, và một electron chuyển động bên trong nó. (a) Dùng định luật Gauss (E1) để chứng tỏ rằng ở khoảng cách $r < R$ tính từ tâm, lực tác dụng lên electron là $F = -e^2r/(4\pi\varepsilon_0R^3)$. (b) Chứng tỏ rằng electron dao động với $\omega = \sqrt{e^2/(4\pi\varepsilon_0 m_eR^3)}$, và tìm bước sóng của ánh sáng do nó phát ra khi $R = a_0$. (c) So sánh với tần số của một quỹ đạo tròn bán kính $a_0$ quanh một điện tích điểm.
:::

::: exercise exr:cri-collapse-size (Những nguyên tử cổ điển lớn hơn) {level=2 kind=computation}
Dùng @eq:cri-collapse. (a) Thời gian sụp đổ tăng bao nhiêu lần khi bán kính ban đầu tăng gấp đôi? (b) Một electron cổ điển mất bao lâu để rơi từ bán kính $\qty{1}{\mu m}$, và từ $\qty{1}{mm}$? (c) Sự sụp đổ cổ điển có phải chỉ là vấn đề của nguyên tử không?
:::

::: exercise exr:cri-cyclotron (Một electron trong từ trường) {level=3 kind=computation}
Một electron chuyển động với tốc độ $\qty{1.0e6}{m/s}$ trên một đường tròn vuông góc với một từ trường $\qty{1.0}{T}$. (a) Tìm gia tốc của nó và công suất mà nó phát ra theo công thức Larmor. (b) Tìm động năng của nó và thời gian mà trong đó nó sẽ mất năng lượng đó với công suất này. (c) Các thí nghiệm với từng electron riêng lẻ trong các bẫy quan sát được sự chậm lại này. Kết quả đó có phải là một vấn đề đối với vật lí cổ điển không?
:::

## Ánh sáng, electron và những tia mới

::: exercise exr:cri-delay-dim (Chờ trong ánh sáng yếu) {level=1 kind=estimation}
Làm lại phép ước lượng của @est:cri-delay với ánh sáng $\qty{1e-6}{W/m^2}$, ánh sáng của một ngọn đèn ở xa vào ban đêm. Cho thời gian theo đơn vị thuận tiện. Trong ánh sáng như vậy, một phim ảnh hay một camera điện thoại ghi được một hình ảnh trong một phần nhỏ của một giây. Điều đó nói gì về bức tranh sóng?
:::

::: exercise exr:cri-radium-life (Năng lượng của một gam rađi) {level=2 kind=estimation}
Lấy công suất của một gam rađi lúc đầu là $\qty{0.116}{W}$ (@ex:cri-radium-heat), và giảm một nửa sau mỗi 1600 năm. Nếu công suất giảm theo $P_0e^{-t/\tau}$ với $\tau = t_{1/2}/\ln 2$, thì tổng năng lượng là $P_0\tau$. Ước lượng nó, và so sánh với năng lượng khi đốt một gam than, $\qty{30}{kJ}$.
:::

## Máy quang phổ

::: exercise exr:cri-dvd-orders (Các bậc của một đĩa DVD và của một đĩa CD) {level=1 kind=computation}
Xét ánh sáng tới vuông góc với cách tử, để @eq:cri-grating đúng. (a) Hãy tìm góc bậc một của các vạch thuỷ ngân ở $\qty{435.83}{nm}$ và $\qty{579.07}{nm}$ với đĩa DVD của thí nghiệm, $d = \qty{740}{nm}$. (b) Rãnh của một đĩa CD có $d = \qty{1.6}{\micro m}$. Hãy tìm góc của các bậc một, hai và ba của ánh sáng $\qty{405}{nm}$ và của ánh sáng $\qty{700}{nm}$. (c) Những bước sóng nào của bậc hai của đĩa CD đi ra ở cùng góc với các bước sóng của bậc ba? Vì sao đĩa DVD là cách tử tốt hơn cho thí nghiệm?
:::

::: exercise exr:cri-lab-phosphor (Một đỉnh của bột huỳnh quang) {level=2 kind=data}
Trong ảnh mô phỏng của đèn huỳnh quang, @fig:cri-lab-lamp, một đỉnh của bột huỳnh quang nằm ở $X = 1549\ \mathrm{px}$. Bạn có thể đọc đỉnh của nó đến $3\ \mathrm{px}$. Hãy dùng phép hiệu chuẩn của bản ghi mẫu trong @sec:cri-spectrometer-lab, với các hệ số và độ lệch chuẩn của chúng. Các hệ số tương quan của $b_0$, $b_1$ và $b_2$ là $r_{01} = 0{,}02$, $r_{02} = -0{,}93$ và $r_{12} = -0{,}10$, sao cho $C_{ij} = r_{ij}\sigma_i\sigma_j$. (a) Hãy tìm bước sóng của đỉnh. (b) Hãy tìm độ bất định của nó từ phép khớp, trước hết với cả sáu số hạng của $\mathbf{J}\mathbf{C}\mathbf{J}^\mathsf{T}$ rồi không có các số hạng ngoài đường chéo. Cộng thêm sai số đọc. (c) Với đỉnh lam của đèn LED, các số hạng ngoài đường chéo làm $\sigma_\mathrm{fit}$ nhỏ đi 40 phần trăm. Vì sao ở đây chúng làm nó thay đổi rất ít? (d) Bạn có dùng đỉnh này làm một vạch của phép hiệu chuẩn không?
:::

::: exercise exr:cri-lab-extrapolate (Xa hơn vạch cuối cùng) {level=3 kind=computation}
Trong mô hình của bản ghi mẫu, camera biến hướng $\theta$ của @eq:cri-grating, với $d = \qty{740}{nm}$, thành vị trí $X = X_0 + F\tan(\theta - \qty{50}{°})$. Ở đây $F$ là tiêu cự của thấu kính tính bằng điểm ảnh và $X_0$ là vị trí của trục camera. (a) Hãy dùng các vạch ở $\qty{404.66}{nm}$, $X = 1120\ \mathrm{px}$, và $\qty{579.07}{nm}$, $X = 2074\ \mathrm{px}$, để tìm $F$ và $X_0$. (b) Hãy tìm bước sóng ở đầu lam của bóng sợi đốt, $X = 1214\ \mathrm{px}$, và ở đầu đỏ của nó, $X = 2846\ \mathrm{px}$. Hãy so sánh chúng với phép khớp bậc hai, cho $\qty{423.0}{nm}$ và $\qty{695.7}{nm}$. (c) Vì sao mô hình và phép khớp khớp nhau ở một đầu mà không khớp ở đầu kia? Bạn cần gì trước khi tin mô hình cho máy quang phổ của chính bạn?
:::
