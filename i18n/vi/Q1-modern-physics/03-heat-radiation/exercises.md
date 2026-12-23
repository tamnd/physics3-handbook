---
title: Bài tập
source: content/Q1-modern-physics/03-heat-radiation/exercises.md
source_hash: "1e5eebfc"
translator: agent
reviewed_by: ""
---

Ghi mỗi đáp số với số chữ số có nghĩa của dữ liệu. Lấy $\sigma = \const{sigma}$, $b = \const{b}$ và $c_2 = hc/k_\mathrm{B} = \qty{1.4388e-2}{m K}$. Số liệu của Rubens và Kurlbaum nằm trong `data/Q1/rubens-kurlbaum1901/`, và phổ của Mặt Trời nằm trong `data/Q1/solar-am0/`. Phổ của FIRAS nằm trong `data/Q1/cobe-firas/`, và kim cương của Weber nằm trong `data/Q1/weber1875-diamond/`. Bảng vonfram của Forsythe và Worthing nằm trong `data/Q1/forsythe-worthing1925/`.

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
Với da ở $\qty{307}{K}$, coi như một vật đen, tìm $\lambda_\mathrm{max}$ của $B_\lambda$ và tần số $\nu_\mathrm{max} = \qty{5.879e10}{Hz/K} \times T$ của đỉnh của $B_\nu$. Tìm cả bước sóng của ánh sáng có tần số $\nu_\mathrm{max}$. Một camera nhiệt làm việc từ $\qty{8}{\micro m}$ đến $\qty{14}{\micro m}$. Cả hai đỉnh có nằm trong dải của nó không?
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

## Các lượng tử của Planck

::: exercise exr:bbr-mean-energy-values (Năng lượng trung bình với ba cỡ bậc) {level=1 kind=computation}
Tìm năng lượng trung bình @eq:bbr-mean-energy của một dao động tử, theo đơn vị $k_\mathrm{B}T$, với $y = h\nu/(k_\mathrm{B}T) = 0{,}1$, 1 và 10. So sánh mỗi giá trị với giá trị cổ điển.
:::

::: exercise exr:bbr-planck-limits (Giới hạn cổ điển đến nhanh đến đâu) {level=2 kind=derivation}
(a) Chứng tỏ rằng @eq:bbr-planck-lambda chia cho @eq:bbr-rj-lambda bằng $x/(e^{x} - 1)$ với $x = c_2/(\lambda T)$, và rằng $x/(e^{x} - 1) = 1 - x/2 + x^2/12 + \ldots$ khi $x$ nhỏ. (b) Tìm giá trị của $x$ tại đó định luật Rayleigh-Jeans cao quá 10 phần trăm, và tích $\lambda T$ ở đó. (c) So sánh ba số hạng của chuỗi trong (a) tại $x = 0{,}19$ với giá trị chính xác.
:::

::: exercise exr:bbr-planck-constants (Phép tính của Planck với các con số ngày nay) {level=2 kind=computation}
Làm phép tính của @ex:bbr-planck-numbers với $b = \const{b}$, $\sigma = \const{sigma}$ và nghiệm $4{,}9651142$ của @eq:bbr-root-five. Dùng @eq:bbr-sigma thay cho hằng số $a$. Cho $h/k_\mathrm{B}$, $k_\mathrm{B}$ và $h$ với sáu chữ số, và giải thích vì sao bạn nhận lại đúng các giá trị chính xác của $h$ và $k_\mathrm{B}$.
:::

::: exercise exr:bbr-rk-planck (Định luật Planck so với các số đọc của muối mỏ) {level=3 kind=data}
Dùng `rubens-kurlbaum1901/extract/rocksalt.csv` và $\theta = c_2/\lambda = \qty{281.0}{K}$. (a) Tính định luật Planck trên thang của @eq:bbr-isochromat tại chín nhiệt độ của các số đọc, và các phần dư, số đọc trừ định luật. Làm tương tự cho đường thẳng Rayleigh-Jeans. (b) Cho căn quân phương của chín phần dư của mỗi định luật. (c) Số đọc nào phân biệt được hai định luật, và mỗi định luật lệch khỏi nó bao nhiêu?
:::

## Hằng số Stefan từ định luật Planck

::: exercise exr:bbr-band-fraction (Phần công suất dưới một bước sóng) {level=2 kind=derivation}
(a) Chứng tỏ rằng phần độ trưng của một vật đen ở các bước sóng dưới $\lambda$ là $F(x_0) = (15/\pi^4)\int_{x_0}^{\infty}x^3\,\mathrm{d}x/(e^{x} - 1)$ với $x_0 = c_2/(\lambda T)$. (b) Khai triển $1/(e^{x} - 1)$ như trong @der:bbr-zeta-four, và chứng tỏ rằng $F(x_0) = (15/\pi^4)\sum_{n=1}^{\infty}e^{-nx_0}(x_0^3/n + 3x_0^2/n^2 + 6x_0/n^3 + 6/n^4)$. (c) Với một vật đen ở $\qty{5772}{K}$, tìm các phần công suất dưới $\qty{400}{nm}$ và trên $\qty{700}{nm}$. Tại $\qty{400}{nm}$, số hạng đầu gần tổng đến đâu?
:::

::: exercise exr:bbr-wien-iteration (Một nghiệm không cần đạo hàm) {level=2 kind=computation}
Giải @eq:bbr-root-five bằng phép lặp $x_{k+1} = 5(1 - e^{-x_k})$ từ $x_0 = 5$. Sau bao nhiêu bước thì sáu chữ số là đúng? Chứng tỏ rằng sau mỗi bước sai số nhỏ đi theo thừa số $5e^{-x}$ tại nghiệm, khoảng $0{,}035$, và so sánh với phương pháp Newton trong @ex:bbr-newton-root.
:::

## Bức xạ phông vi sóng vũ trụ

::: exercise exr:bbr-penzias (Điểm đo của Penzias và Wilson) {level=1 kind=computation}
Penzias và Wilson đo được $\qty{3.5}{K}$ ở $\qty{4.08}{GHz}$. Coi bầu trời là một vật đen ở $\qty{3.5}{K}$. (a) Tìm bước sóng và $y = h\nu/(k_\mathrm{B}T)$ ở tần số này. (b) Định luật Planck thấp hơn định luật Rayleigh-Jeans ở đó theo thừa số nào? (c) Tìm tần số của đỉnh của $B_\nu$. Vì sao một điểm đo duy nhất của họ không thể cho thấy bức xạ có phổ của một vật đen?
:::

::: exercise exr:bbr-firas-three (Ba điểm gần đỉnh) {level=2 kind=data}
Dùng ba điểm của `cobe-firas/extract/firas-monopole.csv` tại $\qty{4.99}{cm^-1}$, $\qty{5.45}{cm^-1}$ và $\qty{5.90}{cm^-1}$. (a) Làm khớp $T$ bằng @eq:bbr-fit-t từ $T_0 = \qty{2.725}{K}$, và cho $\sigma_T$ và $\chi^2$. (b) 43 điểm cho $\sigma_T = \qty{7.578e-6}{K}$. Nếu mọi điểm có cùng trọng số, ba điểm sẽ cho một $\sigma_T$ lớn hơn $\sqrt{43/3} = 3{,}79$ lần. Vì sao tỉ số nhỏ hơn? (c) $\chi^2$ của ba điểm có hợp lí không?
:::

::: exercise exr:bbr-firas-chi2 (Điều chi bình phương cho thấy và điều nó không cho thấy) {level=3 kind=data}
(a) Dùng mô hình tuyến tính của @lab:bbr-firas-fit để chứng tỏ rằng gần cực tiểu $\chi^2(T) = \chi^2_\mathrm{min} + ((T - T_\mathrm{best})/\sigma_T)^2$. Kiểm tra điều đó tại $T = \qty{2.725}{K}$, với $T_\mathrm{best} - \qty{2.725}{K} = \qty{15.33}{\micro K}$, $\sigma_T = \qty{7.578}{\micro K}$, $\chi^2_\mathrm{min} = 45{,}10$ và $\chi^2(\qty{2.725}{K}) = 49{,}19$. (b) Nếu mọi $\sigma_i$ lớn gấp đôi, thì $T_\mathrm{best}$, $\sigma_T$ và $\chi^2_\mathrm{min}$ sẽ là bao nhiêu, và bạn sẽ kết luận gì từ $\chi^2$ này? (c) Lập lại các cường độ dưới dạng $B_\nu(\nu_i, \qty{2.725}{K})$ với $h$ và $k_\mathrm{B}$ ngày nay, cộng với các phần dư của tệp, và làm khớp chúng. So sánh $T$ và $\chi^2$ với bài thực hành, và giải thích vì sao $\chi^2$ không cho thấy độ dịch $\qty{15}{\micro K}$.
:::

## Lượng tử trong chất rắn

::: exercise exr:bbr-einstein-limits (Hai giới hạn của nhiệt dung Einstein) {level=2 kind=derivation}
(a) Từ dạng thứ hai của @eq:bbr-einstein, chứng tỏ rằng $C_V/3R \approx 1 - y^2/12$ khi $y = \Theta_\mathrm{E}/T$ nhỏ, và $C_V/3R \approx y^2e^{-y}$ khi $y$ lớn. (b) So sánh mỗi gần đúng với giá trị chính xác tại $y = 1$ và tại $y = 5$. (c) Tìm $T/\Theta_\mathrm{E}$ mà tại đó $C_V = 3R/2$.
:::

::: exercise exr:bbr-copper-theta (Nhiệt độ Einstein của đồng) {level=1 kind=computation}
JANAF cho đồng $C_p = \qty{16.010}{J/(mol.K)}$ tại $\qty{100}{K}$ [@chase1998]. (a) Tìm nhiệt độ Einstein mà với nó @eq:bbr-einstein đi qua điểm này, với $3R = \qty{24.943}{J/(mol.K)}$. (b) Dùng nó để dự đoán nhiệt dung tại $\qty{200}{K}$ và $\qty{300}{K}$, và so sánh với các giá trị của JANAF, $\qty{22.631}{J/(mol.K)}$ và $\qty{24.462}{J/(mol.K)}$.
:::

::: exercise exr:bbr-einstein-weber (Một nhiệt độ Einstein bình phương tối thiểu) {level=3 kind=data}
Dùng mười hai điểm của `weber1875-diamond/extract/diamond.csv`, $T$ và $C$ theo J/(mol K). (a) Tìm $\Theta_\mathrm{E}$ làm cho tổng $S(\Theta_\mathrm{E}) = \sum_i (C_i - C_V(T_i))^2$ nhỏ nhất, và căn quân phương của phần dư. (b) Làm lại phép khớp mà không có điểm tại $\qty{879.7}{K}$. (c) Tìm độ bất định chuẩn hình thức của $\Theta_\mathrm{E}$ từ mô hình tuyến tính của phép khớp. Vì sao sự thay đổi của $\Theta_\mathrm{E}$ trong (b), và hiệu so với giá trị một điểm của @ex:bbr-diamond-theta, là một thước đo độ bất định tốt hơn?
:::

## Thực hành: nhiệt độ của dây tóc một bóng đèn pin

::: exercise exr:bbr-filament-slope (Hệ số góc của công suất) {level=2 kind=data}
(a) Với sáu mức của bản ghi mẫu của @lab:bbr-filament, làm khớp một đường thẳng với $\ln P$ theo $\ln T$. Cho hệ số góc cùng sai số chuẩn của nó. (b) Làm khớp $\ln W'$ theo $\ln T$ cho tám hàng của bảng Forsythe và Worthing từ $\qty{1500}{K}$ đến $\qty{2200}{K}$ (`forsythe-worthing1925/extract/tungsten.csv`). Vì sao hệ số góc này gần 5? (c) Làm $R_{295}$ lớn hơn 1 phần trăm, tìm lại sáu nhiệt độ, và làm khớp lại. Giải thích vì sao hệ số góc không thay đổi.
:::

::: exercise exr:bbr-filament-size (Kích thước của một dây tóc từ hai số đọc) {level=2 kind=computation}
Tại $\qty{2200}{K}$ một dây tóc có điện trở $R_\mathrm{f} = 8{,}34\ \Omega$ và phát ra $\qty{0.750}{W}$ dưới dạng bức xạ. Bảng của Forsythe và Worthing cho $R' = 84{,}40 \times 10^{-6}\ \Omega$ và $W' = \qty{119.5}{W}$ tại $\qty{2200}{K}$ đối với một dây dài $\qty{1}{cm}$ và dày $\qty{1}{cm}$. (a) Tìm đường kính $d$ và chiều dài $L$ của dây tóc. (b) Các dây dẫn lấy thêm 3 phần trăm công suất điện. Tìm dòng điện và hiệu điện thế tại $\qty{2200}{K}$, và so sánh với định mức của bóng đèn, $\qty{2.5}{V}$ và $\qty{0.3}{A}$.
:::

::: exercise exr:bbr-spectrum-ratio (Một nhiệt độ từ hai màu) {level=2 kind=computation}
Một hoả kế hai màu chỉ dùng hai bước sóng. Lấy các số đọc của bản ghi mẫu của @lab:bbr-filament tại $\qty{450}{nm}$ và $\qty{650}{nm}$ cho các mức 4 và 6: $N_6/N_4 = 118/65$ và $970/983$. (a) Với $T_6 = \qty{2231.5}{K}$, tìm $T_4$ từ @eq:bbr-filament-spectra. (b) Những điều kiện nào phải thỏa mãn để kết quả đúng, và tính chất nào của camera bạn không cần biết?
:::
