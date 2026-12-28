---
title: Tóm tắt
source: content/E3-optics/09-fabry-perot/summary.md
source_hash: "8b81ab81"
translator: agent
reviewed_by: ""
---

- Ánh sáng giữa hai gương song song phản xạ đi lại. Mỗi vòng đi về làm chùm yếu đi theo thừa số $R$ và thêm pha $\delta = 4\pi nd\cos\theta/\lambda$. Các chùm truyền qua tạo thành cấp số nhân, với tổng $E_\mathrm{t} = TE_0/(1 - Re^{i\delta})$.
- Phần truyền qua là hàm truyền qua Airy $(T/(1 - R))^2/[1 + F\sin^2(\delta/2)]$, với hệ số độ mịn $F = 4R/(1 - R)^2$. Gương không hấp thụ gì cho toàn bộ ánh sáng đi qua ở đỉnh, dù chúng phản xạ tốt đến đâu.
- Trên giản đồ phasor, các chùm tạo thành đường xoắn ốc. Ở đỉnh, các phasor thẳng hàng, và $\delta$ thay đổi nhỏ là đường xoắn ốc cuộn lại. Với $R$ gần 1, khoảng $1/(1 - R)$ chùm có đóng góp.
- Đỉnh có độ rộng toàn phần $\varepsilon = 4/\sqrt{F} = 2(1 - R)/\sqrt{R}$ theo $\delta$. Gương 99 phần trăm cho $F = 39\,600$ và đỉnh rộng 0,020 rad, ứng với khe thay đổi nửa nanômét ở \qty{633}{nm}.
- Gương hấp thụ phần $A$ chỉ cho đỉnh $[T/(T + A)]^2$. Bạc với $R = 0{,}90$ và $A = 0{,}05$ chỉ cho một phần tư ánh sáng đi qua ở đỉnh.
- Giao thoa kế Fabry-Pérot, hay etalon, có đỉnh ở chỗ $2nd\cos\theta = m\lambda$. Khi tới vuông góc, các đỉnh cách nhau $\Delta\nu_\mathrm{FSR} = c/(2nd)$ theo tần số, gọi là khoảng phổ tự do. Etalon \qty{5}{mm} trong không khí có \qty{30.0}{GHz}.
- Độ mịn $\mathcal{F} = \pi\sqrt{R}/(1 - R)$ đếm số độ rộng đỉnh trong một khoảng phổ tự do, nên đỉnh rộng $\Delta\nu_\mathrm{FSR}/\mathcal{F}$. Độ mịn chỉ phụ thuộc vào các gương, và vào độ phẳng của các bản.
- Năng suất phân giải của etalon là $\lambda/\delta\lambda = m\mathcal{F}$, tức bậc giao thoa nhân với độ mịn. Etalon \qty{5}{mm} có gương 95 phần trăm đạt khoảng một triệu. Nó cho thấy vạch đỏ của cadmi bị tách do hiệu ứng Zeeman trong \qty{0.5}{T}.
- Thấu kính sau etalon biến mỗi góc thành một đường tròn, nên ngọn đèn cho các vân tròn sáng mảnh. Bán kính của chúng tuân theo $r_p^2 = (f^2\lambda/d)(p - 1 + q)$. Vậy các bình phương tăng theo những bước bằng nhau, và vân thứ nhất cho phần lẻ $q$ của bậc giao thoa ở tâm.
- Trong chồng lớp một phần tư bước sóng có chiết suất cao và thấp, mọi chùm phản xạ đi ra cùng pha ở $\lambda_0$. Màng một phần tư bước sóng biến tỉ số $y = cB/E$ phía sau nó thành $n^2/y$. Vậy $N$ cặp trên thủy tinh hoạt động như một mặt duy nhất có chiết suất $Y_N = n_\mathrm{s}(n_\mathrm{H}/n_\mathrm{L})^{2N}$, với $R = [(Y_N - 1)/(Y_N + 1)]^2$.
- Mười cặp titan điôxit và silica phản xạ 99,98 phần trăm ở \qty{550}{nm}, trong gương điện môi dày \qty{1.5}{\micro m}. Dải chắn có độ rộng toàn phần $\Delta\nu/\nu_0 = (4/\pi)\arcsin[(n_\mathrm{H} - n_\mathrm{L})/(n_\mathrm{H} + n_\mathrm{L})]$, bằng 30 phần trăm với cặp vật liệu này.
- Kính lọc giao thoa là etalon làm bằng màng: hai gương điện môi với lớp đệm dày nửa bước sóng. Thiết kế 23 màng cho 96 phần trăm đi qua ở \qty{532}{nm}, trong dải rộng \qty{0.74}{nm}. Kính lọc cần phần chặn các dải bên, và khi nghiêng, đỉnh dời về phía bước sóng ngắn hơn.
- Màu lục của nhiều loài cánh cứng đến từ một chồng lớp mỏng trong vỏ, không phải từ sắc tố. Đỉnh phản xạ dời từ lục sang lam khi góc tăng. Ánh ngũ sắc này giúp phân biệt chồng lớp với sắc tố.
- Hai gương cách nhau $L$ tạo thành hốc cộng hưởng quang học. Các mode dọc của hốc có $2L = m\lambda$, nên $\nu_m = mc/(2L)$, và chúng cách nhau $c/(2L)$. Laser heli-neon dài \qty{30}{cm} có các mode cách nhau \qty{500}{MHz}, và hai hoặc ba mode phát dưới đường cong khuếch đại.
- Ánh sáng tích trữ trong hốc tắt dần theo $e^{-t/\tau}$, với thời gian lưu $\tau = 2L/[c(1 - R_1R_2)]$. Một đỉnh của hốc có độ rộng $\delta\nu = 1/(2\pi\tau)$, tức $\Delta\nu_\mathrm{FSR}/\mathcal{F}$.
- Với một gương cho đi qua phần $T$ và một gương phản xạ toàn bộ, $\mathcal{F} = 2\pi/T$, và công suất bên trong tăng lên $4/T$ lần. Mỗi nhánh của LIGO dài \qty{3994.5}{m}, với $T = 1{,}4$ phần trăm và $\mathcal{F} = 450$. Nhánh lưu ánh sáng trong \qty{1.9}{ms}, khoảng 72 vòng đi về, và chứa khoảng \qty{750}{kW}.
- Bản thủy tinh trong nón ánh sáng laser gửi trở lại các vân tối với $r_p^2 = (D^2n\lambda/d)(p - 1 + q)$. Bước cho $n/d$, nên số đọc $d$ của thước kẹp cho chiết suất. Bài thực hành mô phỏng tìm được $n = 1{,}52 \pm 0{,}03$.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $R$ | độ phản xạ của mỗi gương | @sec:fpi-many-beams |
| $T$ | độ truyền qua của mỗi gương | @sec:fpi-many-beams |
| $A$ | phần ánh sáng mà gương hấp thụ | @sec:fpi-many-beams |
| $d$ | khe giữa hai gương | @sec:fpi-many-beams |
| $n$ | chiết suất của khe, hoặc của một màng | @sec:fpi-many-beams |
| $\theta$ | góc của các chùm so với pháp tuyến | @sec:fpi-many-beams |
| $\delta$ | pha thêm vào sau một vòng đi về | @sec:fpi-many-beams |
| $E_0$ | trường tới | @sec:fpi-many-beams |
| $E_\mathrm{t}$ | trường truyền qua | @sec:fpi-many-beams |
| $I_\mathrm{t}$ | độ rọi năng lượng truyền qua | @sec:fpi-many-beams |
| $F$ | hệ số độ mịn, $4R/(1 - R)^2$ | @sec:fpi-many-beams |
| $\varepsilon$ | độ rộng toàn phần của đỉnh ở nửa chiều cao, theo $\delta$ | @sec:fpi-many-beams |
| $m$ | bậc giao thoa của đỉnh | @sec:fpi-etalon |
| $\Delta\nu_\mathrm{FSR}$ | khoảng phổ tự do theo tần số | @sec:fpi-etalon |
| $\Delta\lambda_\mathrm{FSR}$ | khoảng phổ tự do theo bước sóng | @sec:fpi-etalon |
| $\mathcal{F}$ | độ mịn | @sec:fpi-etalon |
| $\delta\nu$ | độ rộng toàn phần của đỉnh theo tần số | @sec:fpi-etalon |
| $\delta\lambda$ | hiệu bước sóng nhỏ nhất mà etalon phân giải được | @sec:fpi-etalon |
| $f$ | tiêu cự của thấu kính sau etalon | @sec:fpi-etalon |
| $r_p$ | bán kính của vân tròn sáng thứ $p$ | @sec:fpi-etalon |
| $q$ | phần lẻ của bậc giao thoa ở tâm các vân tròn | @sec:fpi-etalon |
| $n_\mathrm{H}$ | chiết suất cao của chồng lớp | @sec:fpi-filters-mirrors |
| $n_\mathrm{L}$ | chiết suất thấp của chồng lớp | @sec:fpi-filters-mirrors |
| $n_\mathrm{s}$ | chiết suất của thủy tinh dưới chồng lớp | @sec:fpi-filters-mirrors |
| $\lambda_0$ | bước sóng mà chồng lớp được thiết kế cho | @sec:fpi-filters-mirrors |
| $d_\mathrm{H}$ | độ dày của màng chiết suất cao | @sec:fpi-filters-mirrors |
| $d_\mathrm{L}$ | độ dày của màng chiết suất thấp | @sec:fpi-filters-mirrors |
| $y$ | tỉ số $cB/E$ của các trường ở một mặt phẳng trong chồng lớp | @sec:fpi-filters-mirrors |
| $Y_N$ | giá trị của $y$ ở mặt trước của $N$ cặp | @sec:fpi-filters-mirrors |
| $N$ | số cặp màng | @sec:fpi-filters-mirrors |
| $\nu_0$ | tần số $c/\lambda_0$ | @sec:fpi-filters-mirrors |
| $L$ | khoảng cách giữa hai gương của hốc | @sec:fpi-cavity |
| $\nu_m$ | tần số của mode $m$ của hốc | @sec:fpi-cavity |
| $R_1$ | độ phản xạ của gương thứ nhất của hốc | @sec:fpi-cavity |
| $R_2$ | độ phản xạ của gương thứ hai của hốc | @sec:fpi-cavity |
| $W$ | năng lượng tích trữ trong hốc | @sec:fpi-cavity |
| $\tau$ | thời gian lưu của hốc | @sec:fpi-cavity |
| $r_1$ | hệ số phản xạ của trường ở gương vào | @sec:fpi-cavity |
| $p$ | số thứ tự của vân tròn, đếm từ tâm | @sec:fpi-etalon |
| $D$ | khoảng cách từ ảnh của tiêu điểm tới tấm bìa | @sec:fpi-plate-lab |
| $S$ | bước của $r_p^2$ từ vân này sang vân kế tiếp | @sec:fpi-plate-lab |
