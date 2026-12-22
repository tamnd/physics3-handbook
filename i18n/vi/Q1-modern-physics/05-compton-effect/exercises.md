---
title: Bài tập
source: content/Q1-modern-physics/05-compton-effect/exercises.md
source_hash: "2b7a1cbf"
translator: agent
reviewed_by: ""
---

Bài tập mức 1 chỉ dùng một ý trong một mục, còn bài tập mức 2 kết hợp hai hoặc ba ý. Bài tập mức 3 đòi hỏi bạn tự lập kế hoạch giải. Lời giải nằm ở cuối chương.

## Tia X: cách tạo ra chúng và phổ của chúng

::: exercise exr:xry-dental (Ống tia X nha khoa) {level=1 kind=computation}
Một ống tia X nha khoa chạy ở $\qty{70}{kV}$. Tìm bước sóng ngắn nhất của tia X, năng lượng lớn nhất của photon, và tốc độ của electron khi tới bia.
:::

::: exercise exr:xry-kramers-change (Từ tần số sang bước sóng) {level=2 kind=derivation}
Trong mô hình Kramers, cường độ trên một đơn vị tần số là $I_\nu = KZ(\nu_\mathrm{max} - \nu)$ khi $\nu < \nu_\mathrm{max}$, với $K$ là hằng số. (a) Dùng $I_\lambda\,|\mathrm{d}\lambda| = I_\nu\,|\mathrm{d}\nu|$ để suy ra @eq:xry-kramers. (b) Chứng tỏ $I_\lambda$ đạt cực đại tại $\lambda = \frac{3}{2}\lambda_\mathrm{min}$. (c) Lấy tích phân $I_\nu$ theo mọi tần số, và chứng tỏ công suất tia X tăng theo $ZV^2$. Với dòng điện $I$, công suất của chùm electron là $IV$. Hiệu suất của ống phụ thuộc vào $V$ và $Z$ thế nào?
:::

::: exercise exr:xry-duane-hunt-fit (Xem lại các điểm của Duane và Hunt) {level=3 kind=data}
Dùng tệp `duane-hunt1915/extract/duane-hunt.csv`, với khoảng cách mặt phẳng của canxit $d = \qty{304}{pm}$ và $\lambda_0 = 2d\sin\theta$. (a) Tính sáu giá trị $\lambda_0$ với các góc in trong bài, rồi tính lại sau khi cộng 2,5 phút góc vào mỗi góc. (b) Với mỗi bộ số, khớp $\lambda_0$ theo $1/V_0$ bằng một đường thẳng qua gốc toạ độ, rồi tìm $h$ cùng sai số chuẩn. (c) Khớp bộ số đã hiệu chỉnh bằng đường thẳng có tung độ gốc tự do. Cho biết $h$ và tung độ gốc, cùng sai số chuẩn của chúng. (d) Phép khớp nào phù hợp với giá trị chính xác của $h$? Điều đó nói gì về sai số 1,6 phần trăm ở @sec:xry-xrays?
:::

## Định luật Bragg

::: exercise exr:xry-kcl (Kali clorua) {level=1 kind=computation}
Kali clorua có cấu trúc giống muối mỏ, khối lượng riêng $\qty{1.984}{g/cm^3}$ và khối lượng mol $\qty{74.55}{g/mol}$. Tìm cạnh $a$ của ô lập phương và khoảng cách $d$ giữa các mặt phẳng song song với một mặt. Rồi tìm góc trượt của phản xạ bậc một với vạch K-alpha của đồng, $\qty{154.2}{pm}$.
:::

::: exercise exr:xry-separate (Tách hai vạch K-alpha) {level=2 kind=computation}
Một máy quang phổ dùng tinh thể muối mỏ, $d = \qty{281.94}{pm}$, tách được hai vạch khi góc trượt của chúng chênh nhau ít nhất $\qty{0.25}{°}$. Ở những bậc nào máy tách được K-alpha 1 của molypđen, $\qty{70.93}{pm}$, khỏi K-alpha 2, $\qty{71.36}{pm}$? Bậc cao nhất của mỗi vạch là bao nhiêu?
:::

::: exercise exr:xry-three-rays (Ba tia của cha con Bragg) {level=2 kind=data}
Trên muối mỏ, các đỉnh A, B và C của cha con Bragg nằm ở vị trí buồng $2\theta = \qty{27.3}{°}$, $\qty{23.1}{°}$ và $\qty{19.9}{°}$ [@bragg1913]. (a) Tìm bước sóng của chúng với $d = \qty{281.94}{pm}$, và năng lượng photon tương ứng. (b) Cha con Bragg nhận thấy nghịch đảo sin của các góc gần như lập thành cấp số cộng, nên năng lượng cũng vậy. Hãy kiểm tra điều này. (c) Cơ sở dữ liệu NIST cho vạch L-alpha 1 của bạch kim ở $\qty{9442.39}{eV}$. Đó là đỉnh nào, và góc đo được lệch bao nhiêu so với góc mà vạch này cho?
:::

## Định luật Moseley

::: exercise exr:xry-hafnium (Vạch của hafni) {level=1 kind=computation}
Dùng @eq:xry-moseley để dự đoán năng lượng và bước sóng vạch K-alpha của hafni, $Z = 72$. Cơ sở dữ liệu NIST cho trung bình của K-alpha 1 và K-alpha 2, với trọng số 2 và 1, là $\qty{55.40}{keV}$. Định luật lệch bao nhiêu phần trăm?
:::

::: exercise exr:xry-screening (Che chắn bao nhiêu?) {level=2 kind=computation}
Viết năng lượng K-alpha dưới dạng $E = \frac{3}{4}h\nu_\mathrm{R}(Z - b)^2$ với $\frac{3}{4}h\nu_\mathrm{R} = \qty{10.2043}{eV}$, rồi tìm $b$ cho sắt ($Z = 26$, $E = \qty{6399.7}{eV}$), đồng ($Z = 29$, $E = \qty{8041.2}{eV}$) và molypđen ($Z = 42$, $E = \qty{17444.3}{eV}$). Che chắn một điện tích có đúng cho cả ba không? Ở $Z$ lớn, còn điều gì khác có thể làm thay đổi năng lượng?
:::

::: exercise exr:xry-moseley-l (Vạch L của Moseley) {level=3 kind=data}
Dùng tệp `moseley1914/extract/l-series.csv`. (a) Tính $\sqrt{\nu}$ của vạch L-alpha cho 24 nguyên tố, rồi khớp đường thẳng $\sqrt{\nu} = a + bZ$. (b) Tìm $Z_0 = -a/b$ cùng sai số chuẩn, có và không có hiệp phương sai của $a$ và $b$. (c) So $b$ với $\sqrt{\frac{5}{36}\nu_\mathrm{R}}$, và $Z_0$ với giá trị 7,4 của Moseley. (d) Xem các phần dư. Đường thẳng có phải là mô hình tốt cho các điểm này không?
:::

## Độ dịch Compton

::: exercise exr:xry-cs-60 (Tia gamma ở 60 độ) {level=1 kind=computation}
Photon $\qty{662}{keV}$ bị electron tự do đứng yên tán xạ ở $60°$. Tìm bước sóng của photon trước và sau tán xạ, năng lượng sau tán xạ, và động năng của electron.
:::

::: exercise exr:xry-electron-angle (Góc của electron giật lùi) {level=2 kind=derivation}
Cho photon ra đi ở góc $\theta$ và electron ở góc $\varphi$ phía bên kia chùm tia, và đặt $\varepsilon = E/(m_\mathrm{e}c^2)$. (a) Dùng hai thành phần của @eq:xry-c-momentum và @eq:xry-compton, chứng minh $\cot\varphi = (1 + \varepsilon)\tan(\theta/2)$. (b) Kiểm tra kết quả với @ex:xry-shift-90. (c) Tìm $\varphi$ cho photon của @exr:xry-cs-60.
:::

::: exercise exr:xry-co60-edge (Mép Compton của coban 60) {level=2 kind=computation}
Coban 60 phát tia gamma $\qty{1173.2}{keV}$ và $\qty{1332.5}{keV}$. Máy dò tia gamma ghi các electron giật lùi do những photon tán xạ trong máy rồi thoát ra ngoài. Với mỗi vạch, tìm năng lượng lớn nhất của các electron này, và khoảng cách từ mép ấy đến năng lượng toàn phần.
:::

## Số liệu của Compton và từng sự kiện

::: exercise exr:xry-compton-two (Bỏ điểm ở 45 độ) {level=3 kind=data}
Dùng tệp `compton1923/extract/compton-fig4.csv` và @eq:xry-ratio với $\lambda = \qty{71.07}{pm}$. (a) Chỉ dùng hai điểm ở $90°$ và $135°$, khớp $\Delta\lambda = \lambda_\mathrm{C}(1 - \cos\theta)$ qua gốc. (b) Tìm sai số chuẩn của hệ số góc từ độ tản mạn của hai điểm. Tìm lại nó từ sai số đọc $\qty{0.075}{pm}$ của mỗi độ dịch. Bạn tin con số nào hơn? (c) Bỏ điểm ở $45°$ có công bằng không?
:::

## Ánh sáng thành vật chất: sự tạo cặp và sự huỷ cặp

::: exercise exr:xry-pair-tracks (Vết của cặp hạt) {level=1 kind=computation}
Photon $\qty{2.0}{MeV}$ tạo cặp gần hạt nhân nặng, và electron với positron chia đều động năng. Tìm động năng và động lượng $pc$ của mỗi hạt, cùng bán kính vết của chúng trong từ trường $\qty{1.5}{T}$ của Anderson.
:::

::: exercise exr:xry-threshold-electron (Tạo cặp gần electron) {level=2 kind=derivation}
Photon năng lượng $E_\gamma$ gặp electron tự do đứng yên và tạo cặp. Ở ngưỡng, ba hạt cùng chuyển động như một khối. Dùng tính bất biến của $E^2 - (pc)^2$ (@eq:fst-energy-momentum) trước và sau, chứng minh $E_\gamma = 4m_\mathrm{e}c^2$, rồi so với @eq:xry-pair-threshold khi $M = m_\mathrm{e}$.
:::

## Thí nghiệm: đĩa CD như một tinh thể

::: exercise exr:xry-dvd-green (DVD dưới ánh sáng lục và tím) {level=1 kind=computation}
Laser lục $\qty{532}{nm}$ chiếu vuông góc lên DVD có $d = \qty{0.74}{\micro m}$, và tấm bìa đặt ở $L = \qty{60}{mm}$. (a) Tìm $\theta_1$ và $D_1$. (b) Ánh sáng tím $\qty{405}{nm}$ có cho bậc hai trên DVD không?
:::

::: exercise exr:xry-cd-distance (Nên đặt tấm bìa xa bao nhiêu?) {level=2 kind=computation}
Xét bậc một của đĩa CD ở $\qty{650}{nm}$, lấy $u_D = u_L = \qty{1}{mm}$ và coi $\lambda$ là chính xác. (a) Tìm $u_d/d$ từ @eq:xry-cd-uncertainty khi $L = \qty{80}{mm}$. (b) Nó đổi thế nào theo $L$? Tìm $L$ lớn nhất mà hai vết vẫn nằm vừa tấm bìa rộng $\qty{297}{mm}$, và $u_d/d$ khi đó. (c) So cả hai với phần đóng góp của $u_\lambda = \qty{10}{nm}$.
:::
