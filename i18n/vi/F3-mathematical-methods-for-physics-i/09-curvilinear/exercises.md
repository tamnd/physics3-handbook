---
title: Bài tập
source: content/F3-mathematical-methods-for-physics-i/09-curvilinear/exercises.md
source_hash: "9035e90f"
translator: agent
reviewed_by: ""
---

## Vectơ đơn vị và các bước

::: exercise exr:crv-predict-check {level=1 kind=computation}
Trường của @fig:crv-predict là $\mathbf{E} = E_0\hat{\mathbf{r}}$ trong không gian, với $E_0 = \qty{1.0}{kV/m}$, và $\varepsilon_0 = \const{epsilon_0}$. (a) Tìm mật độ điện tích $\rho = \varepsilon_0\nabla\cdot\mathbf{E}$ tại $r = \qty{0.10}{m}$. (b) Lấy tích phân $\rho$ trên một quả cầu bán kính $R = \qty{0.10}{m}$, theo các lớp vỏ có diện tích $4\pi r^2$, để tìm điện tích bên trong. (c) Kiểm tra (b) bằng $\varepsilon_0$ nhân với thông lượng của $\mathbf{E}$ ra khỏi quả cầu. So sánh với dự đoán của bạn.
:::

::: exercise exr:crv-turntable-walk {level=1 kind=computation}
Một bệ quay quay đều với $\omega = \qty{1.0}{rad/s}$, trên đó có một vạch sơn kẻ từ tâm ra ngoài (@fig:crv-exr-turntable). Một bạn học sinh khối lượng $m = \qty{60}{kg}$ đi ra dọc theo vạch này, với $\dot r = \qty{1.2}{m/s}$. Tại $r = \qty{2.0}{m}$, tìm (a) phần xuyên tâm và phần ngang của gia tốc của bạn ấy từ @eq:crv-polar-acceleration, (b) lực mà sàn phải tác dụng lên bạn ấy dọc theo vạch và vuông góc với vạch, và (c) độ lớn của lực toàn phần. Bạn ấy cảm thấy bị đẩy theo hướng nào?
:::

::: figure fig:crv-exr-turntable {fig=f3-09-exr-turntable width=0.5}
Bệ quay của @exr:crv-turntable-walk nhìn từ trên xuống, quay ngược chiều kim đồng hồ, với vạch sơn và bạn học sinh đứng trên vạch, cách tâm một khoảng $r$.
:::

::: exercise exr:crv-phi-hat {level=1 kind=derivation}
(a) Từ @eq:crv-polar-unit, chứng tỏ rằng $\mathrm{d}\hat{\boldsymbol{\varphi}}/\mathrm{d}t = -\dot\varphi\,\hat{\mathbf{r}}$. (b) Từ @eq:crv-spherical-unit, chứng tỏ rằng $\partial\hat{\mathbf{r}}/\partial\theta = \hat{\boldsymbol{\theta}}$ và $\partial\hat{\mathbf{r}}/\partial\varphi = \sin\theta\,\hat{\boldsymbol{\varphi}}$. (c) Vì sao đạo hàm thứ hai trong (b) nhỏ hơn ở gần các cực?
:::

::: exercise exr:crv-spiral {level=2 kind=computation}
Một rô bốt hút bụi xuất phát từ giữa phòng và đi theo đường xoắn ốc $r = b\varphi$ với $b = \qty{0.050}{m}$ trên một radian. Nhìn từ điểm xuất phát, nó đi vòng quanh với tốc độ góc không đổi $\dot\varphi = \qty{0.50}{rad/s}$ (@fig:crv-exr-spiral). Sau hai vòng, tại $\varphi = 4\pi$, tìm (a) khoảng cách từ rô bốt tới điểm xuất phát, (b) hai phần của vận tốc, và tốc độ, (c) hai phần của gia tốc. (d) Phần nào của gia tốc sẽ không có nếu rô bốt chuyển động trên một đường tròn cùng bán kính với cùng tốc độ quay?
:::

::: figure fig:crv-exr-spiral {fig=f3-09-exr-spiral width=0.5}
Đường xoắn ốc $r = b\varphi$ của @exr:crv-spiral trong hai vòng, với rô bốt tại $\varphi = 4\pi$ và các vectơ đơn vị $\hat{\mathbf{r}}$ và $\hat{\boldsymbol{\varphi}}$ ở đó.
:::

::: exercise exr:crv-earth-cell {level=1 kind=computation}
Một bản đồ dữ liệu trên Trái Đất dùng các ô một độ vĩ nhân một độ kinh (@fig:crv-exr-earth-cell). Coi Trái Đất là một quả cầu bán kính $R = \const{R_E_mean}$. (a) Tìm diện tích của ô giữa $60^\circ$ B và $61^\circ$ B từ phần tử $R^2\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi$ tại tâm ô. (b) Tìm giá trị chính xác bằng cách lấy tích phân $\sin\theta$ theo $\theta$. (c) Tìm diện tích của một ô ở xích đạo, và tỉ số của hai ô.
:::

::: figure fig:crv-exr-earth-cell {fig=f3-09-exr-earth-cell width=0.5}
Hai ô giống các ô của @exr:crv-earth-cell, vẽ mỗi cạnh mười độ để nhìn thấy được: một ô từ $60^\circ$ B và một ô từ xích đạo, giữa cùng hai kinh tuyến. Các cạnh của ô phía bắc là $R\,\mathrm{d}\theta$ và $R\sin\theta\,\mathrm{d}\varphi$.
:::

## Các toán tử

::: exercise exr:crv-cyl-gradient {level=1 kind=computation}
(a) Viết $f = 2xy$ trong tọa độ trụ. (b) Tìm $\nabla f$ bằng @eq:crv-gradient-cyl. (c) Chuyển câu trả lời thành các phần $x$ và $y$ với $\hat{\mathbf{s}} = (\cos\varphi, \sin\varphi, 0)$ và $\hat{\boldsymbol{\varphi}} = (-\sin\varphi, \cos\varphi, 0)$, và so nó với @eq:grd-gradient.
:::

::: exercise exr:crv-dipole-harmonic {level=2 kind=derivation}
(a) Chứng tỏ bằng @eq:crv-laplacian-sph rằng thế $\psi = m\cos\theta/(4\pi r^2)$ của @eq:crv-dipole-potential là điều hòa với $r \ne 0$. (b) Chứng tỏ bằng @eq:crv-div-sph rằng trường của @eq:crv-dipole-field không có divergence, và so xem cách này nhanh hơn bao nhiêu so với cách tính divergence trong tọa độ Descartes ở @ex:dvc-dipole.
:::

::: exercise exr:crv-drain {level=2 kind=derivation}
Nước chảy ra khỏi một bồn tắm qua một lỗ thoát nằm trên trục, vừa chảy vừa xoáy. Ở xa lỗ thoát, vận tốc của nước là $\mathbf{v} = -(k/s)\,\hat{\mathbf{s}} + (\Gamma/(2\pi s))\,\hat{\boldsymbol{\varphi}}$, với các hằng số $k$ và $\Gamma$. (a) Chứng tỏ rằng $\nabla \cdot \mathbf{v} = 0$ và $\nabla \times \mathbf{v} = \mathbf{0}$ với $s > 0$. (b) Tìm thể tích nước đi qua một đường tròn bán kính $s$ trong mỗi giây, với độ sâu $D$. (c) Tìm lưu số quanh đường tròn. (d) Từ (a), (b) và (c), bạn thấy các nguồn của dòng chảy nằm ở đâu?
:::

::: exercise exr:crv-earth-rotation {level=2 kind=computation}
Trái Đất quay với $\Omega = \qty{7.292e-5}{rad/s}$ quanh trục $z$. Một điểm đứng yên trên mặt đất chuyển động với $\mathbf{v} = \Omega r\sin\theta\,\hat{\boldsymbol{\varphi}}$. (a) Tìm tốc độ của một điểm trên xích đạo, với $R = \const{R_E_mean}$. (b) Tìm $\nabla \times \mathbf{v}$ bằng @eq:crv-curl-sph. (c) Viết câu trả lời theo $\hat{\mathbf{z}}$ bằng @eq:crv-spherical-unit, và so sánh với @ex:dvc-rigid. (d) Tìm $\nabla \cdot \mathbf{v}$.
:::

::: exercise exr:crv-harmonic-check {level=1 kind=computation}
Chứng tỏ rằng mỗi trường là điều hòa, bằng toán tử Laplace viết trong hệ tọa độ của trường đó: (a) $f = r\cos\theta$, bằng @eq:crv-laplacian-sph; (b) $f = s^2\cos 2\varphi$, bằng @eq:crv-laplacian-cyl. (c) Viết mỗi trường theo $x$, $y$ và $z$, và kiểm tra bằng @eq:dvc-laplacian.
:::

::: exercise exr:crv-coax-potential {level=2 kind=computation}
Một cáp đồng trục có dây trong bán kính $a = \qty{0.50}{mm}$ ở \qty{10}{V} và vật dẫn ngoài bán kính $b = \qty{2.0}{mm}$ ở \qty{0}{V}, không có điện tích giữa chúng (@fig:crv-exr-coax). (a) Tìm điện thế $V(s)$ giữa chúng bằng @eq:crv-radial-harmonic. (b) Tìm điện trường tại $s = a$ và $s = b$. (c) Tìm điện thế tại $s = \qty{1.5}{mm}$. (d) Ở bán kính nào điện thế bằng \qty{5}{V}, và vì sao nó không nằm ở giữa $a$ và $b$?
:::

::: figure fig:crv-exr-coax {fig=f3-09-exr-coax width=0.5}
Mặt cắt của sợi cáp trong @exr:crv-coax-potential: dây trong bán kính $a$ ở \qty{10}{V}, vật dẫn ngoài ở bán kính $b$ ở \qty{0}{V}, và các đường sức giữa chúng.
:::

::: exercise exr:crv-polar-laplacian {level=3 kind=derivation}
Rút ra toán tử Laplace trong mặt phẳng ở tọa độ cực, $\nabla^2 f = (1/r)\,\partial(r\,\partial f/\partial r)/\partial r + (1/r^2)\,\partial^2 f/\partial\varphi^2$, từ $\partial^2 f/\partial x^2 + \partial^2 f/\partial y^2$ bằng quy tắc dây chuyền, và kiểm tra rằng kết quả là @eq:crv-laplacian-cyl bỏ đi số hạng $z$.
:::

## Trường của Trái Đất và bài thực hành

::: exercise exr:crv-dip-angles {level=1 kind=computation}
Dùng trường lưỡng cực tại mặt đất, @eq:crv-inclination, với vĩ độ từ thay cho $\lambda$. (a) Tại vĩ độ từ nào trường chỉ xuống $45^\circ$ dưới phương ngang? (b) Tại vĩ độ từ nào trường mạnh gấp 1,5 lần trên xích đạo từ, và góc từ khuynh ở đó bằng bao nhiêu? (c) Tại vĩ độ từ nào $H$ chỉ bằng một nửa $H$ trên xích đạo từ, và góc từ khuynh ở đó bằng bao nhiêu?
:::

::: exercise exr:crv-orbit-field {level=2 kind=computation}
Trạm Vũ trụ Quốc tế bay ở độ cao khoảng \qty{420}{km} so với mặt đất. Coi Trái Đất là một quả cầu bán kính $a = \qty{6371.2}{km}$ và lưỡng cực của @sec:crv-earth-field với $B_0 = \qty{29704.0}{nT}$. (a) Tìm trường của lưỡng cực ở độ cao của trạm phía trên xích đạo từ. (b) Số hạng bậc $n$ trong $\mathbf{B}$ giảm như $(a/r)^{n+2}$. Tại trạm, số hạng bậc 4 nhỏ hơn bao nhiêu lần so với lưỡng cực, so với tại mặt đất? (c) Lõi lỏng có bán kính \qty{3480}{km}. Tìm trường của lưỡng cực ở mặt trên của lõi, trên xích đạo từ. Đi từ mặt đất xuống lõi, số hạng bậc 12 tăng lên bao nhiêu lần so với lưỡng cực? Điều đó cho biết gì về trường tại lõi?
:::

::: exercise exr:crv-dip-go {level=3 kind=computation}
Viết một chương trình ngắn, bằng Go hay bằng một ngôn ngữ bất kì, đọc ba hệ số bậc 1 từ tệp `wmm2025-coefficients.csv` của bộ dữ liệu `wmm2025` và dùng tốc độ thay đổi để tính chúng vào đầu năm 2027. (a) Tìm cực và $B_0$ của lưỡng cực nghiêng, và góc từ khuynh theo quy tắc lưỡng cực, @eq:crv-magnetic-latitude và @eq:crv-inclination, tại tâm các ô của một lưới 5 độ, với vĩ độ của bản đồ làm $\lambda$. Chứng tỏ rằng xích đạo của lưỡng cực đạt điểm xa nhất về phía bắc tại $90^\circ - \lambda_\mathrm{p}$ và kinh độ $\varphi_\mathrm{p} + 180^\circ$. (b) Tính góc từ khuynh của toàn bộ mô hình tại cùng các điểm đó, bằng hàm `geodetic` của `fetch.py` hay bằng tổng tới bậc 12 do bạn tự viết. Tìm ô có hai giá trị khác nhau nhiều nhất. (c) Gán cho mỗi ô trọng số bằng côsin của vĩ độ, rồi tìm xem trên bao nhiêu phần của địa cầu quy tắc cho sai dấu của $I$, và trên bao nhiêu phần nó lệch hơn $10^\circ$. (d) Vẽ đường $I = 0$ của cả hai và so sánh với @fig:crv-dip-map.
:::

::: exercise exr:crv-lab-offset {level=2 kind=data}
Một học sinh ở London làm @lab:crv-field-here vào đầu năm 2027. Các giá trị trung bình của số đọc, tính bằng \unit{\mu T}, là $B_y = 23{,}1$ ở A và $-15{,}9$ ở B, và $B_z = -42{,}3$ ở A và $47{,}9$ ở C, mỗi giá trị có sai số \qty{0.2}{\mu T}. (a) Tìm $H$, $Z$ và $I$. (b) Tìm các độ lệch $o_y$ và $o_z$ của điện thoại. (c) Mô hình cho $H = \qty{19.55}{\mu T}$, $Z = \qty{45.08}{\mu T}$ và $I = 66{,}55^\circ$ ở đó. Chỗ đo có khớp với mô hình không? (d) Một ứng dụng la bàn chỉ lấy số đọc ở vị trí A. Ứng dụng này sẽ cho góc từ khuynh bao nhiêu, và vì sao?
:::

::: exercise exr:crv-lab-iron {level=2 kind=data}
Tại chỗ 1 của @lab:crv-field-here, $H$ cao hơn mô hình \qty{0.68}{\mu T} và $Z$ thấp hơn mô hình \qty{0.97}{\mu T}. (a) Tìm độ lớn và hướng của trường phụ thêm này trong mặt phẳng kinh tuyến từ. (b) Một chân bàn bằng thép, bị từ hóa bởi trường của Trái Đất, hoạt động như một nam châm nhỏ và sinh ra trường \qty{4.0}{\mu T} ở cách \qty{0.50}{m}. Trường này giảm như $1/r^3$ (@eq:crv-dipole-field). Điện thoại phải cách chân bàn bao xa để trường nhỏ hơn \qty{0.3}{\mu T}, và ở \qty{2.5}{m} thì trường còn bao nhiêu? (c) Nếu trường phụ thêm ở chỗ 1 là do một chân bàn như thế, thì chân bàn cách bao xa? (d) Trường của vỏ Trái Đất, mà mô hình bỏ qua, có giải thích được sự khác nhau giữa hai chỗ không?
:::
