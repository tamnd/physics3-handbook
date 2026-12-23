---
title: Lời giải
source: content/E3-optics/06-fresnel/solutions.md
source_hash: "180e35ef"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:frs-ready
1. $\sin\theta_2 = \sin 50^\circ/1{,}52 = 0{,}504$, nên $\theta_2 = 30{,}3^\circ$.
2. $\sin\theta_\mathrm{c} = 1/1{,}52$, nên $\theta_\mathrm{c} = 41{,}1^\circ$.
3. $I = \tfrac12 c\varepsilon_0E_0^2 = \qty{13.3}{W/m^2}$.
4. Sóng truyền với tốc độ $v = c/n$, nên $B_0 = E_0/v = nE_0/c = \qty{5.0e-7}{T}$, tức \qty{0.50}{\micro T}.
5. $\sin(\alpha - \beta) = \sin\alpha\cos\beta - \cos\alpha\sin\beta$ và $\cos(\alpha + \beta) = \cos\alpha\cos\beta - \sin\alpha\sin\beta$.
:::

::: answer chk:frs-boundary
1. Mặt phẳng tới nằm ngang và $\mathbf{E}$ vuông góc với mặt phẳng đó, nên ánh sáng có phân cực s.
2. Phần của $\mathbf{E}$ và của $\mathbf{H}$ dọc theo bề mặt.
3. $H_0 = nE_0/(\mu_0c) = 1{,}333 \times 50/376{,}73 = \qty{0.177}{A/m}$.
4. Các trường ở hai phía phải khớp nhau tại mọi thời điểm. Các sóng có tần số khác nhau lệch nhịp dần, nên có thể khớp tại thời điểm này nhưng không khớp tại thời điểm sau.
:::

::: answer chk:frs-coefficients
1. $r = -1{,}417/3{,}417 = -0{,}415$ và $t = 2/3{,}417 = 0{,}585$.
2. Không có góc nào. Tử số của $r_\mathrm{s}$ chỉ bằng không khi $n_1\cos\theta_1 = n_2\cos\theta_2$, và cùng với định luật Snell, điều này đòi hỏi $n_1 = n_2$.
3. $r_\mathrm{s} = -\sin 10{,}753^\circ/\sin 49{,}247^\circ = -0{,}246$ và $r_\mathrm{p} = -\tan 10{,}753^\circ/\tan 49{,}247^\circ = -0{,}164$.
4. Không. Từ thủy tinh ra không khí, $n_1 > n_2$, nên $r > 0$ và trường phản xạ giữ nguyên dấu.
:::

::: answer chk:frs-energy
1. $R = (0{,}184/2{,}850)^2 = 0{,}0042$, nhỏ hơn mười lần so với thủy tinh trong không khí.
2. $R = (0{,}0960 + 0{,}0092)/2 = 0{,}0526$.
3. $T$ chứa thừa số $n_2\cos\theta_2/(n_1\cos\theta_1)$. Trường lớn hơn trong vật liệu có chiết suất nhỏ hơn, hay trong chùm hẹp hơn, có thể mang ít công suất hơn.
4. Bốn bề mặt, mỗi mặt phản xạ khoảng 4 phần trăm, nên tổng cộng khoảng 15 phần trăm. Ban ngày ảnh của căn phòng cũng mạnh như vậy, nhưng ban đêm ánh sáng từ đường phố tối không còn che lấp ảnh.
:::

## Trường tại mặt phân cách

::: answer exr:frs-sp-sort
(a) s. (b) s. (c) p. (d) Khi tới vuông góc, mặt phẳng tới không xác định, và s với p cho cùng kết quả.
:::

::: solution exr:frs-sp-sort
(a) Pháp tuyến của mặt hồ thẳng đứng, và tia sáng đi xuống gặp mặt hồ, nên mặt phẳng tới thẳng đứng. Trường nằm ngang vuông góc với mặt phẳng này, nên ánh sáng có phân cực s.

(b) Pháp tuyến của cửa sổ nằm ngang, chùm sáng cũng vậy, nên mặt phẳng tới nằm ngang. Trường thẳng đứng vuông góc với mặt phẳng đó, nên ánh sáng có phân cực s.

(c) Trường nằm ngang và vuông góc với chùm sáng thì nằm trong mặt phẳng tới nằm ngang, nên ánh sáng có phân cực p.

(d) Dọc theo pháp tuyến, mọi mặt phẳng chứa pháp tuyến cũng chứa tia sáng, nên mặt phẳng tới không xác định. Khi đó s và p chỉ là những cái tên không có nghĩa, và @eq:frs-normal cho thấy cả hai cho cùng các hệ số.
:::

::: answer exr:frs-trace
(a) $\Lambda = \qty{1064}{nm}$. (b) $\theta_2 = 22{,}023^\circ$ và $\lambda_2 = \qty{398.98}{nm}$. (c) $\lambda_2/\sin\theta_2 = \qty{1064.0}{nm}$. (d) $\Lambda = \lambda_1/\sin\theta_1 \ge \lambda_1$.
:::

::: solution exr:frs-trace
(a) $\Lambda = \lambda_1/\sin\theta_1 = 532/0{,}5 = \qty{1064}{nm}$.

(b) $\sin\theta_2 = 0{,}5/1{,}3334 = 0{,}37498$, nên $\theta_2 = 22{,}023^\circ$. Bước sóng trong nước là $532/1{,}3334 = \qty{398.98}{nm}$.

(c) $\lambda_2/\sin\theta_2 = 398{,}98/0{,}37498 = \qty{1064.0}{nm}$, đúng bằng vết ở (a). Đây lại là định luật Snell, vì $\lambda_2 = \lambda_1 n_1/n_2$.

(d) $\sin\theta_1 \le 1$, nên $\Lambda \ge \lambda_1$. Vết chỉ bằng bước sóng khi tới sát mặt, và tăng vô hạn khi ánh sáng tiến gần pháp tuyến.
:::

::: answer exr:frs-h-field
(a) \qty{2.68}{A/m}. (b) $E_\mathrm{R} = \qty{-207}{V/m}$ và $E_\mathrm{T} = \qty{803}{V/m}$. (c) $E = \qty{803}{V/m}$ và $H = \qty{3.23}{A/m}$ ở cả hai phía.
:::

::: solution exr:frs-h-field
(a) $H_0 = E_0/(\mu_0c) = 1010/376{,}73 = \qty{2.68}{A/m}$.

(b) Với $r = -0{,}20534$ và $t = 0{,}79466$, ta có $E_\mathrm{R} = \qty{-207}{V/m}$ và $E_\mathrm{T} = \qty{803}{V/m}$.

(c) Ở phía không khí, $E = 1010 - 207 = \qty{803}{V/m}$, bằng $E_\mathrm{T}$. Sóng phản xạ truyền theo chiều ngược lại, nên trường $\mathbf{H}$ của sóng này có dấu của $-E_\mathrm{R}$ so với $\mathbf{E}$ của sóng. Vậy ở phía không khí $H = (1010 + 207)/376{,}73 = \qty{3.23}{A/m}$. Trong thủy tinh, $H = 1{,}5168 \times 803/376{,}73 = \qty{3.23}{A/m}$. Cả hai trường đều khớp nhau qua bề mặt.
:::

## Các hệ số

::: answer exr:frs-diamond
(a) $r = -0{,}415$ và $R = 0{,}172$, khoảng bốn lần giá trị 0,042 của thủy tinh. (b) Góc giới hạn phản xạ toàn phần của kim cương là $24{,}4^\circ$, so với $41{,}2^\circ$ của thủy tinh.
:::

::: solution exr:frs-diamond
(a) $r = (1 - 2{,}417)/(1 + 2{,}417) = -0{,}415$ và $R = r^2 = 0{,}172$. Thủy tinh cho $R = 0{,}042$, nên mặt trước của kim cương phản xạ gấp 4,1 lần.

(b) Ánh sáng bên trong kim cương có góc giới hạn phản xạ toàn phần $\arcsin(1/2{,}417) = 24{,}4^\circ$, so với $41{,}2^\circ$ trong thủy tinh. Vì vậy, trong viên đá đã cắt mài, nhiều ánh sáng hơn hẳn gặp các mặt sau dưới góc vượt quá góc giới hạn. Phần ánh sáng đó quay trở lại mặt trước. Phản xạ mạnh ở mặt trước thêm những ánh lóe sáng, và hai hiệu ứng cùng làm viên đá lấp lánh.
:::

::: answer exr:frs-stokes
(a) $r' = (n_2 - n_1)/(n_1 + n_2) = -r$ và $tt' + r^2 = 1$. Với thủy tinh, $0{,}79466 \times 1{,}20534 + 0{,}20534^2 = 1{,}0000$. (c) Với thủy tinh ở $30^\circ$, $r_\mathrm{s} = -0{,}24629$ và $r'_\mathrm{s} = +0{,}24629$, và $t_\mathrm{s}t'_\mathrm{s} + r_\mathrm{s}^2 = 1$.
:::

::: solution exr:frs-stokes
(a) $r' = (n_2 - n_1)/(n_1 + n_2) = -r$. Ngoài ra $tt' = 4n_1n_2/(n_1 + n_2)^2$, và cộng thêm $r^2 = (n_1 - n_2)^2/(n_1 + n_2)^2$ cho $(n_1 + n_2)^2/(n_1 + n_2)^2 = 1$. Với các số ở @ex:frs-normal, $0{,}79466 \times 1{,}20534 + 0{,}20534^2 = 0{,}95784 + 0{,}04216 = 1{,}0000$.

(b) Trong vật liệu không hấp thụ, các định luật của trường không đổi khi thời gian chạy ngược. Vậy các sóng đảo chiều cũng phải tạo thành nghiệm. Sóng $r$ đảo chiều đến từ vật liệu 1, rồi tách thành $r \cdot r$ quay lại vật liệu 1 và $r \cdot t$ vào vật liệu 2. Sóng $t$ đảo chiều đến từ vật liệu 2, rồi tách thành $t \cdot r'$ quay lại vật liệu 2 và $t \cdot t'$ vào vật liệu 1. Kết quả phải là sóng tới đảo chiều, ngoài ra không có gì khác. Vậy các sóng đi vào vật liệu 1 cộng lại bằng 1, $r^2 + tt' = 1$. Các sóng đi vào vật liệu 2 triệt tiêu nhau, $rt + tr' = 0$, từ đó $r' = -r$.

(c) Với ánh sáng s ở $30^\circ$, $\theta_2 = 19{,}247^\circ$. @eq:frs-s cho $r_\mathrm{s} = -0{,}24629$, và khi đổi chỗ hai góc, $r'_\mathrm{s} = +0{,}24629$. Ngoài ra $t_\mathrm{s}t'_\mathrm{s} + r_\mathrm{s}^2 = 1$ tới năm chữ số thập phân. Các hệ số p cũng qua được phép thử này.
:::

::: hint exr:frs-stokes
Ở (b), gom hai sóng đi vào vật liệu 1 theo hướng của sóng tới đảo chiều, và hai sóng đi vào vật liệu 2. Cặp thứ nhất phải cộng lại bằng 1, còn cặp thứ hai bằng 0.
:::

::: answer exr:frs-45
(b) $r_\mathrm{s} = -0{,}30980$ và $r_\mathrm{p} = -0{,}09598 = -r_\mathrm{s}^2$, nên $R_\mathrm{s} = 0{,}09598$ và $R_\mathrm{p} = 0{,}00921$. (c) $R_\mathrm{p} = R_\mathrm{s}^2$ đúng với mọi $n$ ở $45^\circ$.
:::

::: solution exr:frs-45
(a) Định luật tang bằng định luật sin nhân thêm một thừa số:
$$ r_\mathrm{p} = -\frac{\sin(\theta_1 - \theta_2)}{\sin(\theta_1 + \theta_2)}\cdot\frac{\cos(\theta_1 + \theta_2)}{\cos(\theta_1 - \theta_2)} = r_\mathrm{s}\,\frac{\cos(\theta_1 + \theta_2)}{\cos(\theta_1 - \theta_2)} . $$
Tại $\theta_1 = 45^\circ$, $\cos(45^\circ + \theta_2) = \sin(45^\circ - \theta_2)$ và $\cos(45^\circ - \theta_2) = \sin(45^\circ + \theta_2)$. Vậy thừa số thêm vào là $\sin(\theta_1 - \theta_2)/\sin(\theta_1 + \theta_2) = -r_\mathrm{s}$, và $r_\mathrm{p} = -r_\mathrm{s}^2$. Bình phương lên được $R_\mathrm{p} = R_\mathrm{s}^2$.

(b) @eq:frs-s và @eq:frs-p cho $r_\mathrm{s} = -0{,}30980$ và $r_\mathrm{p} = -0{,}09598$, và $0{,}30980^2 = 0{,}09598$. Vậy $R_\mathrm{s} = 0{,}09598$ và $R_\mathrm{p} = 0{,}00921 = R_\mathrm{s}^2$.

(c) Hệ thức đúng với mọi cặp vật liệu, nên không cho biết gì về $n$. Nếu hai số đọc của cô không thỏa mãn $R_\mathrm{p} = R_\mathrm{s}^2$, lỗi nằm ở máy dò hoặc ở góc, dù thủy tinh là loại nào.
:::

::: hint exr:frs-45
Dùng @eq:frs-sine-forms và viết định luật tang thành định luật sin nhân với $\cos(\theta_1 + \theta_2)/\cos(\theta_1 - \theta_2)$. Ở $45^\circ$, $\cos(45^\circ + \theta_2) = \sin(45^\circ - \theta_2)$.
:::

## Độ phản xạ và độ truyền qua

::: answer exr:frs-energy-p
$R_\mathrm{p} = 0{,}00157$ và $T_\mathrm{p} = 0{,}99843$, có tổng bằng 1.
:::

::: solution exr:frs-energy-p
Viết $a = n_1\cos\theta_2$ và $b = n_2\cos\theta_1$. Khi đó $r_\mathrm{p} = (a - b)/(a + b)$ và $t_\mathrm{p} = 2n_1\cos\theta_1/(a + b)$. Thừa số trong @eq:frs-rt là $n_2\cos\theta_2/(n_1\cos\theta_1)$, nên
$$ T_\mathrm{p} = \frac{n_2\cos\theta_2}{n_1\cos\theta_1}\cdot\frac{4n_1^2\cos^2\theta_1}{(a + b)^2} = \frac{4(n_1\cos\theta_2)(n_2\cos\theta_1)}{(a + b)^2} = \frac{4ab}{(a + b)^2} . $$
Khi đó $R_\mathrm{p} + T_\mathrm{p} = \left[(a - b)^2 + 4ab\right]/(a + b)^2 = 1$.

Với thủy tinh ở $60^\circ$, $R_\mathrm{p} = 0{,}03962^2 = 0{,}00157$. Thừa số là $1{,}5168\cos 34{,}817^\circ/\cos 60^\circ = 2{,}49053$, nên $T_\mathrm{p} = 2{,}49053 \times 0{,}63316^2 = 0{,}99843$.
:::

::: answer exr:frs-t-large
(a) $t' = 1{,}20534$. (b) $T' = 0{,}95784 = T$. (c) $T'_\mathrm{p} = 0{,}8489$.
:::

::: solution exr:frs-t-large
(a) $t' = 2 \times 1{,}5168/2{,}5168 = 1{,}20534$. Khi tới vuông góc, điều kiện biên thứ nhất cho $t' = 1 + r'$, và $r' = +0{,}20534$ cộng thêm vào trường tới. Trường lớn hơn vẫn được phép, vì không khí có chiết suất nhỏ hơn, nên ở đó cùng một trường mang ít công suất hơn.

(b) $T' = (1/1{,}5168) \times 1{,}20534^2 = 0{,}95784$. Từ không khí vào thủy tinh, $T = 1{,}5168 \times 0{,}79466^2 = 0{,}95784$. Hai giá trị bằng nhau, như @eq:frs-normal-rt cho thấy.

(c) Thừa số là $n_2\cos\theta_2/(n_1\cos\theta_1) = \cos 77{,}156^\circ/(1{,}5168\cos 40^\circ) = 0{,}19131$. Vậy $T'_\mathrm{p} = 0{,}19131 \times 2{,}10645^2 = 0{,}8489$. Trường trong không khí gấp đôi trường tới, nhưng chùm hẹp nằm sát bề mặt chỉ mang 85 phần trăm công suất.
:::

::: answer exr:frs-window
(a) 0,842. (b) $T_2 = 0{,}850$, và cửa sổ phản xạ 0,150. (c) Ảnh của căn phòng sáng hơn đường phố khoảng 26 lần.
:::

::: solution exr:frs-window
(a) Mỗi bề mặt phản xạ $R = 0{,}04216$. Bốn bề mặt cho qua $(1 - R)^4 = 0{,}842$.

(b) $T_2 = 0{,}95784/(1 + 3 \times 0{,}04216) = 0{,}850$. Thủy tinh không hấp thụ, nên cửa sổ phản xạ $1 - 0{,}850 = 0{,}150$, gần gấp đôi giá trị 0,081 của một tấm. Các lần nảy trả lại một phần ánh sáng mà (a) đã bỏ qua.

(c) Giả sử căn phòng và đường phố phản xạ ánh sáng như nhau, nên độ sáng của chúng tỉ lệ với độ rọi. Ảnh của căn phòng có $0{,}150 \times 300 = 45$ theo đơn vị này, còn đường phố nhìn qua kính có $0{,}850 \times 2 = 1{,}7$. Ảnh sáng hơn khoảng 26 lần, nên cửa sổ trông như tấm gương.
:::

::: answer exr:frs-sunset
(a) $R_\mathrm{s} = 0{,}0310$; $R_\mathrm{p} = 0{,}0120$ và $R = 0{,}0215$. (b) $R_\mathrm{s} = 0{,}674$; $R_\mathrm{p} = 0{,}493$ và $R = 0{,}584$. (c) 27 lần; $P = 0{,}44$ ở $30^\circ$ và $P = 0{,}15$ ở $85^\circ$.
:::

::: solution exr:frs-sunset
(a) @eq:frs-s và @eq:frs-p cho $r_\mathrm{s} = -0{,}17605$ và $r_\mathrm{p} = -0{,}10939$. Vậy $R_\mathrm{s} = 0{,}0310$; $R_\mathrm{p} = 0{,}0120$, và trung bình là $R = 0{,}0215$.

(b) $r_\mathrm{s} = -0{,}82094$ và $r_\mathrm{p} = 0{,}70237$, nên $R_\mathrm{s} = 0{,}674$; $R_\mathrm{p} = 0{,}493$ và $R = 0{,}584$.

(c) $0{,}584/0{,}0215 = 27$. Độ phân cực là $(R_\mathrm{s} - R_\mathrm{p})/(R_\mathrm{s} + R_\mathrm{p})$, bằng 0,44 ở $30^\circ$ và chỉ 0,15 ở $85^\circ$. Ánh chói rực rỡ lúc hoàng hôn phân cực yếu, nên khi đó kính râm giúp ít hơn so với lúc giữa chiều (@ex:frs-water60).
:::

::: answer exr:frs-plates
(b) 0,919; 0,850; 0,740 và 0,587, so với 0,917; 0,842; 0,708 và 0,502. (c) 12 tấm khi tính các lần nảy và 9 tấm khi không tính.
:::

::: solution exr:frs-plates
(a) Ánh sáng đi thẳng qua hai mặt với tỉ lệ $(1 - R)^2$. Mỗi vòng đi về bên trong thêm hai lần phản xạ, nên các phần đi qua là $(1 - R)^2(1 + R^2 + R^4 + \dots) = (1 - R)^2/(1 - R^2) = (1 - R)/(1 + R)$.

(b) Với $R = 0{,}04216$, $T_N = 0{,}919$; 0,850; 0,740 và 0,587 với $N = 1$, 2, 4 và 8. Không tính các lần nảy, $(1 - R)^{2N} = 0{,}917$; 0,842; 0,708 và 0,502. Chồng càng nhiều tấm thì các lần nảy càng quan trọng.

(c) $T_N = \tfrac12$ đòi hỏi $1 + (2N - 1)R = 2(1 - R)$, nên $2N - 1 = 21{,}7$ và $N = 11{,}4$. Mười một tấm cho qua 0,508 và mười hai tấm cho qua 0,486, nên cần mười hai tấm. Không tính các lần nảy, $(1 - R)^{2N} = \tfrac12$ cho $2N = 16{,}1$, nên cần chín tấm.
:::
