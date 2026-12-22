---
title: Bài tập
source: content/Q1-modern-physics/03-heat-radiation/exercises.md
source_hash: "21f41075"
translator: agent
reviewed_by: ""
---

Ghi mỗi đáp số với số chữ số có nghĩa của dữ liệu. Lấy $\sigma = \const{sigma}$, $b = \const{b}$ và $c_2 = hc/k_\mathrm{B} = \qty{1.4388e-2}{m K}$. Số liệu của Rubens và Kurlbaum nằm trong `data/Q1/rubens-kurlbaum1901/`, và phổ của Mặt Trời nằm trong `data/Q1/solar-am0/`.

## Vật đen và hốc

::: exercise exr:bbr-metal-cavity (Một hốc bằng kim loại sáng) {level=1 kind=computation}
Các thành của một hốc làm bằng kim loại sáng có hệ số hấp thụ $\alpha = 0{,}10$ và phản xạ ánh sáng theo mọi hướng. Tìm hệ số hấp thụ của một lỗ chiếm phần $f = 0{,}010$ của mặt trong, và của một lỗ có $f = 0{,}0010$.
:::

::: exercise exr:bbr-exitance (Thừa số pi) {level=2 kind=derivation}
Một bề mặt đen phẳng có độ chói $B_\nu$, như nhau theo mọi hướng. Với $\mathrm{d}\Omega = \sin\theta\,\mathrm{d}\theta\,\mathrm{d}\phi$, lấy tích phân $B_\nu\cos\theta$ trên nửa không gian phía trên bề mặt, $0 \le \theta \le \pi/2$ và $0 \le \phi < 2\pi$, và chứng tỏ rằng độ trưng là $\pi B_\nu$. Vì sao nó không phải là $2\pi B_\nu$, góc khối của nửa không gian nhân với $B_\nu$?
:::

::: exercise exr:bbr-firas-per-length (Đỉnh của FIRAS trên một đơn vị bước sóng) {level=2 kind=computation}
Điểm FIRAS ở số sóng $\qty{5.45}{cm^-1}$ có độ chói $B_\nu = \qty{3.83478e-18}{W m^-2 sr^-1 Hz^-1}$ (tệp cho nó là 383,478 MJy/sr). Tìm tần số, bước sóng và độ chói trên một đơn vị bước sóng $B_\lambda$ ở điểm này, tính bằng $\unit{W m^-2 sr^-1 m^-1}$.
:::

::: exercise exr:bbr-hot-glass (Thuỷ tinh nóng) {level=2 kind=context}
Một người thổi thuỷ tinh nung thuỷ tinh trong suốt đến $\qty{1300}{K}$, và một miếng sắt nằm trong cùng ngọn lửa ở cùng nhiệt độ. Miếng sắt phát sáng màu cam sáng, còn thuỷ tinh phát sáng yếu hơn nhiều. Dùng định luật Kirchhoff để giải thích điều này. Trong dải bước sóng nào thuỷ tinh phát ra gần bằng miếng sắt?
:::

## Các định luật Stefan và Wien

::: exercise exr:bbr-tyndall (Sợi dây của Tyndall) {level=1 kind=computation}
Sợi dây bạch kim của Tyndall phát ra bức xạ nhiều gấp 11,7 lần ở $\qty{1200}{°C}$ so với ở $\qty{525}{°C}$. (a) Định luật $\sigma T^4$ cho tỉ số nào? (b) Một định luật theo $T^3$ sẽ cho tỉ số nào, và một định luật theo luỹ thừa bậc bốn của nhiệt độ tính bằng độ Celsius? Định luật nào trong ba định luật khớp?
:::

::: exercise exr:bbr-filament (Một dây tóc bóng đèn) {level=1 kind=computation}
Dây tóc của một bóng đèn có diện tích $\qty{5.0e-5}{m^2}$, nhiệt độ $\qty{2800}{K}$ và hệ số phát xạ 0,33. Tìm công suất mà nó phát ra và bước sóng của đỉnh của $B_\lambda$ của một vật đen ở cùng nhiệt độ.
:::

::: exercise exr:bbr-earth (Nhiệt độ của Trái Đất) {level=2 kind=computation}
Trái Đất nhận ánh sáng Mặt Trời trên tiết diện $\pi R^2$ của nó và phát bức xạ nhiệt từ toàn bộ bề mặt $4\pi R^2$ của nó. Nó phản xạ phần 0,30 của ánh sáng Mặt Trời, và phát xạ như một vật đen trong vùng hồng ngoại. (a) Với $S = \qty{1361}{W/m^2}$, tìm nhiệt độ mà ở đó Trái Đất phát ra đúng bằng phần nó hấp thụ. (b) Nhiệt độ trung bình của bề mặt là khoảng $\qty{288}{K}$. Hãy gọi tên hiệu ứng mà mô hình đơn giản này bỏ qua.
:::

::: exercise exr:bbr-stars (Đỉnh của hai ngôi sao) {level=1 kind=computation}
Coi hai ngôi sao là các vật đen ở $\qty{10000}{K}$ và $\qty{3500}{K}$. Tìm $\lambda_\mathrm{max}$ của mỗi ngôi sao, và nói mỗi đỉnh nằm trong dải ánh sáng nào. Ngôi sao nào phát ra nhiều công suất hơn trên một đơn vị diện tích, và gấp bao nhiêu lần?
:::

::: exercise exr:bbr-skin-peaks (Hai đỉnh của da) {level=2 kind=computation}
Với da ở $\qty{307}{K}$, coi như một vật đen, tìm $\lambda_\mathrm{max}$ của $B_\lambda$, tần số $\nu_\mathrm{max} = \qty{5.879e10}{Hz/K} \times T$ của đỉnh của $B_\nu$, và bước sóng của ánh sáng có tần số $\nu_\mathrm{max}$. Một camera nhiệt làm việc từ $\qty{8}{\micro m}$ đến $\qty{14}{\micro m}$. Cả hai đỉnh có nằm trong dải của nó không?
:::

::: exercise exr:bbr-solar-fractions (Công suất của Mặt Trời nằm ở đâu) {level=3 kind=data}
Dùng tệp `solar-am0/extract/e490.csv`. (a) Lấy tích phân độ rọi bằng quy tắc hình thang và tìm tổng. (b) Tìm phần của tổng dưới $\qty{0.4}{\micro m}$, từ $\qty{0.4}{\micro m}$ đến $\qty{0.7}{\micro m}$, và trên $\qty{0.7}{\micro m}$. (c) So sánh với một vật đen ở $\qty{5772}{K}$, vốn có 12,2 phần trăm, 36,6 phần trăm và 51,2 phần trăm trong cùng các dải đó.
:::

## Đếm lại các mode

::: exercise exr:bbr-rj-divergence (Định luật cổ điển trên một đơn vị bước sóng) {level=2 kind=derivation}
(a) Bắt đầu từ $B_\nu = 2\nu^2k_\mathrm{B}T/c^2$ và dùng @eq:bbr-jacobian để nhận được @eq:bbr-rj-lambda. (b) Lấy tích phân $B_\lambda$ từ $\lambda_0$ đến vô cùng, và chứng tỏ rằng kết quả tăng không giới hạn khi $\lambda_0 \to 0$. (c) Chứng tỏ rằng định luật Wien @eq:bbr-wien-law có đỉnh tại $\lambda T = c_2/5$, và tính tích này với $c_2$ ngày nay.
:::

::: exercise exr:bbr-wien-limit (Giới hạn trên của định luật Wien) {level=2 kind=computation}
(a) Với các tia dư của muối mỏ, $\theta = c_2/\lambda = \qty{281.0}{K}$. Tìm giới hạn của @eq:bbr-isochromat cho định luật Wien khi $T \to \infty$. (b) Vì sao giá trị đo được 196,8 ở $\qty{1773}{K}$ loại bỏ định luật Wien ở bước sóng này, mà không cần biết sai số của số đọc?
:::

::: exercise exr:bbr-fluorspar (Các tia dư của fluorit) {level=2 kind=data}
Dùng `rubens-kurlbaum1901/extract/fluorspar.csv`. (a) Chứng tỏ rằng trên thang của @eq:bbr-isochromat, định luật Rayleigh-Jeans cho cùng các giá trị ở mọi bước sóng. (b) So sánh các giá trị này với các số đọc của fluorit ở $\qty{1523}{K}$, $\qty{1773}{K}$ và $\qty{85}{K}$. (c) Các tia của fluorit có bước sóng ngắn hơn các tia của muối mỏ. Các số đọc ở $\qty{85}{K}$ có phù hợp với ý rằng định luật Rayleigh-Jeans sai khi $x = c_2/(\lambda T)$ lớn không?
:::

::: exercise exr:bbr-rubens-line (Một đường thẳng qua các số đọc nóng) {level=3 kind=data}
Dùng `rubens-kurlbaum1901/extract/rocksalt.csv`. (a) Làm khớp một đường thẳng bằng phương pháp bình phương tối thiểu với sáu số đọc từ $\qty{523}{K}$ đến $\qty{1773}{K}$, với trọng số bằng nhau. Cho hệ số góc, nhiệt độ mà ở đó đường thẳng cho 0, và phần dư lớn nhất. (b) So sánh hệ số góc với hệ số góc $132/(\qty{980}{K})$ của định luật Rayleigh-Jeans. (c) Đường thẳng cho 0 ở một nhiệt độ thấp hơn $\qty{293}{K}$ vài kelvin. Nếu dời điểm không về $\qty{293}{K}$, giữ nguyên hệ số góc, thì đường thẳng thay đổi bao nhiêu? So sánh điều này với các phần dư.
:::
