---
title: Lời giải
source: content/E3-optics/06-fresnel/solutions.md
source_hash: "a899e761"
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

::: answer chk:frs-brewster
1. $\tan\theta_\mathrm{B} = 1{,}517/1{,}333 = 1{,}138$, nên $\theta_\mathrm{B} = 48{,}7^\circ$.
2. $\tan\theta'_\mathrm{B} = 1/1{,}5168$, nên $\theta'_\mathrm{B} = 33{,}4^\circ$. Góc này nhỏ hơn góc giới hạn phản xạ toàn phần, $41{,}2^\circ$, nên ánh sáng ở góc này vẫn ra khỏi thủy tinh.
3. Góc này gần góc Brewster, $56{,}6^\circ$, nên ánh sáng phản xạ gần như hoàn toàn là ánh sáng s. Trường của ánh sáng này vuông góc với mặt phẳng tới, nên nằm dọc theo tấm kính.
4. Ánh sáng p đi qua các cửa sổ mà không hao hụt, còn ánh sáng s mất khoảng 13 phần trăm ở mỗi bề mặt. Khí chỉ bù vài phần trăm mỗi lượt, nên chỉ ánh sáng p mạnh lên.
:::

::: answer chk:frs-tir
1. $b = \sqrt{1{,}31359^2 - 1} = 0{,}85177$ và $a = 0{,}75840$, nên $\delta_\mathrm{s} = 2\arctan 1{,}12311 = 96{,}6^\circ$. Ngoài ra $\delta_\mathrm{p} = 2\arctan(1{,}5168 \times 0{,}85177/0{,}5) = 137{,}7^\circ$.
2. Ở $47{,}9^\circ$ và $55{,}2^\circ$. Một lần phản xạ cho nhiều nhất $46{,}4^\circ$, còn ánh sáng phân cực tròn cần $90^\circ$.
3. $1/\kappa = \qty{532}{nm}/(2\pi\sqrt{1{,}15476^2 - 1}) = \qty{532}{nm}/(2\pi \times 0{,}57747) = \qty{147}{nm}$.
4. Thêm \qty{400}{nm} lại nhân $T$ với cùng thừa số, khoảng $0{,}077/1{,}62 = 0{,}047$. Vậy khe cho qua khoảng 0,4 phần trăm.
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

## Góc Brewster

::: answer exr:frs-brewster-pairs
(a) $48{,}69^\circ$ từ phía nước và $41{,}31^\circ$ từ phía thủy tinh, tổng bằng $90{,}00^\circ$. (b) $67{,}52^\circ$. (c) $r_\mathrm{s} = 0$ đòi hỏi $n_1 = n_2$.
:::

::: solution exr:frs-brewster-pairs
(a) Từ phía nước, $\tan\theta_\mathrm{B} = 1{,}517/1{,}333 = 1{,}13803$, nên $\theta_\mathrm{B} = 48{,}69^\circ$. Từ phía thủy tinh, $\tan\theta'_\mathrm{B} = 1{,}333/1{,}517 = 0{,}87871$, nên $\theta'_\mathrm{B} = 41{,}31^\circ$. Hai tang là nghịch đảo của nhau, nên tổng hai góc bằng $90^\circ$.

(b) $\theta_\mathrm{B} = \arctan 2{,}417 = 67{,}52^\circ$.

(c) Tử số của $r_\mathrm{s}$ chỉ bằng không khi $n_1\cos\theta_1 = n_2\cos\theta_2$. Bình phương lên và dùng định luật Snell: $n_1^2 - n_1^2\sin^2\theta_1 = n_2^2 - n_1^2\sin^2\theta_1$, nên $n_1^2 = n_2^2$. Hai vật liệu khác nhau không bao giờ thỏa mãn điều kiện này.
:::

::: answer exr:frs-brewster-proof
(a) Tử số của $r_\mathrm{p}$ trở thành $\cos\theta_1\,(n_1\tan\theta_1 - n_2) = 0$. (b) $t_\mathrm{p} = n_1/n_2$, bằng 0,659 với ánh sáng từ không khí tới thủy tinh có $n = 1{,}5168$. (c) $T_\mathrm{p} = (n_1/n_2)\tan\theta_\mathrm{B} = 1$.
:::

::: solution exr:frs-brewster-proof
(a) Từ $\tan\theta_1 = n_2/n_1$, ta có $n_1\sin\theta_1 = n_2\cos\theta_1$. Định luật Snell cho $\sin\theta_2 = (n_1/n_2)\sin\theta_1 = \cos\theta_1$. Vậy $\theta_2 = 90^\circ - \theta_1$ và $\cos\theta_2 = \sin\theta_1$. Tử số của $r_\mathrm{p}$ trong @eq:frs-p là
$$ n_1\cos\theta_2 - n_2\cos\theta_1 = n_1\sin\theta_1 - n_2\cos\theta_1 = \cos\theta_1\,(n_1\tan\theta_1 - n_2) = 0 . $$

(b) Theo (a), mẫu số của $t_\mathrm{p}$ là $n_1\cos\theta_2 + n_2\cos\theta_1 = 2n_2\cos\theta_1$. Vậy $t_\mathrm{p} = 2n_1\cos\theta_1/(2n_2\cos\theta_1) = n_1/n_2$.

(c) @eq:frs-rt cho
$$ T_\mathrm{p} = \frac{n_2\cos\theta_2}{n_1\cos\theta_1}\cdot\frac{n_1^2}{n_2^2} = \frac{n_1\sin\theta_1}{n_2\cos\theta_1} = \frac{n_1}{n_2}\tan\theta_\mathrm{B} = 1 . $$
Toàn bộ ánh sáng p đi qua, vì không phần nào bị phản xạ.
:::

::: answer exr:frs-sunglasses
(a) $R_\mathrm{s} = 0{,}2199$, $R_\mathrm{p} = 0{,}0473$ và $P = 0{,}646$. (b) 82 phần trăm. (c) Ở góc Brewster, kính loại bỏ toàn bộ ánh chói. Kính có tác dụng tốt nhất khi Mặt Trời ở độ cao khoảng $37^\circ$.
:::

::: solution exr:frs-sunglasses
(a) @eq:frs-s và @eq:frs-p cho $r_\mathrm{s} = -0{,}46892$ và $r_\mathrm{p} = 0{,}21743$. Vậy $R_\mathrm{s} = 0{,}21989$ và $R_\mathrm{p} = 0{,}04728$, và ánh sáng không phân cực có $R = 0{,}1336$. Độ phân cực là $P = (0{,}21989 - 0{,}04728)/(0{,}21989 + 0{,}04728) = 0{,}646$.

(b) Kính chặn phần s nằm ngang và cho qua phần p thẳng đứng. Kính loại bỏ phần $R_\mathrm{s}/(R_\mathrm{s} + R_\mathrm{p}) = 0{,}823$ của ánh chói.

(c) Ở góc Brewster, $53{,}1^\circ$ so với pháp tuyến, ánh chói hoàn toàn là ánh sáng s, và kính loại bỏ toàn bộ. Khi đó Mặt Trời ở độ cao $90^\circ - 53{,}1^\circ = 36{,}9^\circ$. Ở độ cao $30^\circ$, kính loại bỏ 96 phần trăm (@ex:frs-water60), còn ở $20^\circ$ chỉ 82 phần trăm. Ánh chói ở $20^\circ$ cũng mạnh gấp 3,4 lần so với ở góc Brewster, $0{,}1336/0{,}0392$.
:::

::: answer exr:frs-brewster-window
(a) $\theta_\mathrm{B} = 56{,}57^\circ$ và $\theta_2 = 33{,}43^\circ$. (b) $R_\mathrm{s} = 0{,}1545$, và còn lại phần $(1 - 0{,}1545)^8 = 0{,}261$ của ánh sáng s. (c) \qty{1.41}{mm}.
:::

::: solution exr:frs-brewster-window
(a) $\theta_\mathrm{B} = \arctan 1{,}51509 = 56{,}574^\circ$, và bên trong bản $\theta_2 = 90^\circ - \theta_\mathrm{B} = 33{,}426^\circ$.

(b) Ở góc Brewster, $r_\mathrm{s} = \cos 2\theta_\mathrm{B} = \cos 113{,}148^\circ = -0{,}39311$, nên $R_\mathrm{s} = 0{,}15454$. Một vòng đi về qua hai cửa sổ, mỗi cửa sổ hai lần, tức tám bề mặt. Vậy còn lại phần $(1 - 0{,}15454)^8 = 0{,}84546^8 = 0{,}261$ của ánh sáng s, còn ánh sáng p còn nguyên.

(c) $\sin(\theta_1 - \theta_2) = \sin 23{,}148^\circ = 0{,}39311$ và $\cos\theta_2 = 0{,}83459$. @eq:rfr-plate cho $s = \qty{3.0}{mm} \times 0{,}39311/0{,}83459 = \qty{1.41}{mm}$. Gương ở đầu ống đó phải nằm trên chùm tia đã bị dời.
:::

::: answer exr:frs-pile-derive
(a) $T_1T_2(1 + R_1R_2 + R_1^2R_2^2 + \dots) = T_1T_2/(1 - R_1R_2)$. (b) Mỗi bề mặt mới biến $(1 - R)/(1 + (m - 1)R)$ thành $(1 - R)/(1 + mR)$. (c) 49 bản.
:::

::: solution exr:frs-pile-derive
(a) Ánh sáng qua lớp thứ nhất với $T_1$ và qua lớp thứ hai với $T_2$, nên phần $T_1T_2$ đi thẳng qua. Một phần phản xạ ở lớp thứ hai, phản xạ lần nữa ở lớp thứ nhất, rồi qua lớp thứ hai. Phần này góp thêm $T_1R_2R_1T_2$. Mỗi vòng đi về tiếp theo nhân thêm $R_1R_2$, nên tổng là cấp số nhân:
$$ T = T_1T_2\,(1 + R_1R_2 + R_1^2R_2^2 + \dots) = \frac{T_1T_2}{1 - R_1R_2} . $$

(b) Với $m = 1$, công thức cho $1 - R$, là đúng. Giả sử $m$ bề mặt cho qua $T_1 = (1 - R)/(1 + (m - 1)R)$, tức là phản xạ $R_1 = mR/(1 + (m - 1)R)$. Thêm một bề mặt với $T_2 = 1 - R$ và $R_2 = R$. Khi đó
$$ 1 - R_1R_2 = \frac{1 + (m - 1)R - mR^2}{1 + (m - 1)R} = \frac{(1 - R)(1 + mR)}{1 + (m - 1)R} , $$
và (a) cho
$$ T = \frac{(1 - R)^2}{1 + (m - 1)R}\cdot\frac{1 + (m - 1)R}{(1 - R)(1 + mR)} = \frac{1 - R}{1 + mR} , $$
là công thức cho $m + 1$ bề mặt.

(c) $P = 0{,}9$ đòi hỏi $T_{\mathrm{s},N} = (1 - P)/(1 + P) = 0{,}0526$. Khi đó @eq:frs-pile cho $1 + (2N - 1) \times 0{,}1553 = 0{,}8447/0{,}0526 = 16{,}05$. Vậy $2N - 1 = 96{,}9$ và $N = 49$. Chồng bản kính là kính phân cực kém khi dùng ánh sáng truyền qua.
:::

::: hint exr:frs-pile-derive
Ở (b), coi $m$ bề mặt đầu là một lớp và bề mặt mới là lớp thứ hai, rồi dùng (a). Tử số $1 + (m - 1)R - mR^2$ phân tích được thành $(1 - R)(1 + mR)$.
:::

## Bên trong phản xạ toàn phần

::: answer exr:frs-tir-water
(a) Góc giới hạn phản xạ toàn phần là $48{,}59^\circ$, nhỏ hơn $60^\circ$. (b) $\delta_\mathrm{s} = 81{,}8^\circ$, $\delta_\mathrm{p} = 114{,}0^\circ$ và $\Delta = 32{,}2^\circ$. (c) $\tan(\Delta/2) = 0{,}28871$ lại cho $32{,}2^\circ$.
:::

::: solution exr:frs-tir-water
(a) $\sin\theta_\mathrm{c} = 1/1{,}3334$, nên $\theta_\mathrm{c} = 48{,}59^\circ$. Ánh sáng gặp bề mặt ở góc lớn hơn góc này và bị phản xạ toàn phần.

(b) $n_1\sin\theta_1 = 1{,}3334 \times 0{,}86603 = 1{,}15476$, nên $b = \sqrt{1{,}15476^2 - 1} = 0{,}57747$. Với $a = 1{,}3334 \times 0{,}5 = 0{,}66670$, ta có $\tan(\delta_\mathrm{s}/2) = 0{,}86616$, nên $\delta_\mathrm{s} = 81{,}8^\circ$. Tiếp theo, $\tan(\delta_\mathrm{p}/2) = 1{,}3334 \times 0{,}57747/0{,}5 = 1{,}54000$, nên $\delta_\mathrm{p} = 114{,}0^\circ$. Hiệu là $\Delta = 32{,}2^\circ$.

(c) Với $n = 1/1{,}3334 = 0{,}74996$, $n^2 = 0{,}56245$, và @eq:frs-tir-delta cho $\tan(\Delta/2) = 0{,}5 \times \sqrt{0{,}75 - 0{,}56245}/0{,}75 = 0{,}28871$. Vậy $\Delta/2 = 16{,}10^\circ$ và $\Delta = 32{,}2^\circ$.
:::

::: answer exr:frs-rhomb-silica
(a) $\Delta_\text{max} = 42{,}1^\circ$ ở $53{,}2^\circ$. (b) Hai lần phản xạ cho nhiều nhất $84{,}3^\circ$. (c) Ở $45{,}5^\circ$ và ở $68{,}3^\circ$. Góc $45{,}5^\circ$ cho lăng kính ngắn hơn.
:::

::: solution exr:frs-rhomb-silica
(a) Với $n = 1/1{,}4570 = 0{,}68634$, ta có $\tan(\Delta_\text{max}/2) = (1 - n^2)/(2n) = 0{,}52894/1{,}37268 = 0{,}38533$. Vậy $\Delta_\text{max}/2 = 21{,}07^\circ$ và $\Delta_\text{max} = 42{,}1^\circ$. Cho đạo hàm của @eq:frs-tir-delta bằng không, ta thấy giá trị lớn nhất nằm ở $\sin^2\theta_1 = 2n^2/(1 + n^2) = 0{,}64044$. Vậy $\theta_1 = 53{,}2^\circ$.

(b) Hai lần phản xạ cho nhiều nhất $2 \times 42{,}1^\circ = 84{,}3^\circ$, chưa tới $90^\circ$.

(c) Giải @eq:frs-tir-delta với $\Delta = 30^\circ$ ở mỗi phía của giá trị lớn nhất. Các góc là $45{,}5^\circ$ và $68{,}3^\circ$. Ở $45{,}5^\circ$, giữa hai lần phản xạ chùm tia đi dọc lăng kính một đoạn ngắn hơn, nên lăng kính ngắn hơn. Nhưng gần góc giới hạn, $43{,}3^\circ$, $\Delta$ thay đổi nhanh theo góc. Ở $68{,}3^\circ$, sai lệch nhỏ khi căn chỉnh ít ảnh hưởng hơn nhiều.
:::

::: answer exr:frs-tirf
(a) $61{,}42^\circ$. (b) \qty{114}{nm}. (c) 0,42 ở \qty{100}{nm} và $1{,}6 \times 10^{-4}$ ở \qty{1}{\micro m}.
:::

::: solution exr:frs-tirf
(a) $\sin\theta_\mathrm{c} = 1{,}333/1{,}518 = 0{,}87813$, nên $\theta_\mathrm{c} = 61{,}42^\circ$.

(b) $n_1\sin\theta_1 = 1{,}518 \times 0{,}90631 = 1{,}37578$, và $\sqrt{1{,}37578^2 - 1{,}333^2} = 0{,}34041$. Vậy $\kappa = (2\pi/\qty{488}{nm}) \times 0{,}34041 = \qty{4.383e-3}{nm^{-1}}$. Độ rọi năng lượng giảm $e$ lần sau $1/(2\kappa) = \qty{114}{nm}$.

(c) Ở \qty{100}{nm}, $e^{-100/114{,}1} = 0{,}42$. Ở \qty{1000}{nm}, $e^{-8{,}77} = 1{,}6 \times 10^{-4}$. Tế bào dày vài micrômét, nhưng chỉ lớp nằm trong khoảng \qty{0.2}{\micro m} cách mặt kính được chiếu sáng. Chỉ các phân tử chất nhuộm ở đáy tế bào phát sáng. Bên trong tế bào vẫn tối, nên ảnh của đáy tế bào sắc nét và không bị mờ.
:::

::: answer exr:frs-fingerprint
(a) $41{,}14^\circ$ khi tiếp giáp không khí và $67{,}08^\circ$ khi tiếp giáp da. Ánh sáng chỉ phản xạ toàn phần dưới các rãnh. (b) \qty{222}{nm}. (c) $e^{-450}$, nhỏ hơn rất nhiều so với mức mà mọi cảm biến có thể thấy.
:::

::: solution exr:frs-fingerprint
(a) $\sin\theta_\mathrm{c} = 1/1{,}52$ cho $41{,}14^\circ$, và $\sin\theta_\mathrm{c} = 1{,}40/1{,}52$ cho $67{,}08^\circ$. Ở $45^\circ$, ánh sáng vượt quá góc thứ nhất nhưng chưa tới góc thứ hai. Vậy ánh sáng phản xạ toàn phần ở nơi không khí nằm trên mặt kính, và đi vào da ở nơi đường vân chạm vào.

(b) $n_1\sin\theta_1 = 1{,}52 \times 0{,}70711 = 1{,}07480$, nên $\kappa = (2\pi/\qty{550}{nm}) \times \sqrt{1{,}07480^2 - 1} = (2\pi/\qty{550}{nm}) \times 0{,}39396$. Khi đó $1/\kappa = \qty{222}{nm}$.

(c) $2\kappa d = 2 \times \qty{50000}{nm}/\qty{222}{nm} = 450$, nên $T \approx e^{-450}$. Ngay cả khe \qty{0.5}{\micro m} cũng chỉ cho qua vài phần trăm, vì $e^{-4{,}5} = 0{,}011$ và $T_0$ nằm giữa 1 và 4. Các rãnh phản xạ toàn phần và trông sáng. Các đường vân đưa ánh sáng vào da, nơi ánh sáng bị tán xạ và hấp thụ, nên chúng trông tối.
:::

## Thực hành: góc Brewster từ màn hình

::: answer exr:frs-lab-height
(a) $n = 1{,}515$ và $\theta_\mathrm{B} = 56{,}6^\circ$. (b) 22 số đọc. (c) Để triệt tiêu thiên lệch do hướng mà mắt đi tới.
:::

::: solution exr:frs-lab-height
(a) @eq:frs-lab-model cho $n = 50{,}0/33{,}0 = 1{,}515$, và $\theta_\mathrm{B} = \arctan 1{,}515 = 56{,}6^\circ$.

(b) Sai số tương đối của $n$ bằng sai số tương đối của độ cao trung bình, $(\qty{2.0}{cm}/\sqrt{N})/\qty{33.0}{cm}$. Sai số 0,02 của $n$ là 1,32 phần trăm, nên $2{,}0/\sqrt{N} = 0{,}436$ và $\sqrt{N} = 4{,}59$. Khi đó cần $N = 21{,}1$, tức 22 số đọc, nếu khoảng cách $x$ được biết chính xác.

(c) Góc tối khá rộng, và mắt có xu hướng dừng ngay khi vừa vào vùng tối. Khi đó số đọc từ trên xuống lệch cao, còn số đọc từ dưới lên lệch thấp. Khi lấy lần lượt, hai sai số này triệt tiêu nhau trong giá trị trung bình.
:::
