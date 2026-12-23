---
title: Tóm tắt
source: content/E3-optics/06-fresnel/summary.md
source_hash: "953bfe7b"
translator: agent
reviewed_by: ""
---

- Tại mặt phân cách, mặt phẳng tới chứa vectơ sóng tới và pháp tuyến. Ánh sáng có $\mathbf{E}$ vuông góc với mặt phẳng này có phân cực s. Ánh sáng có $\mathbf{E}$ nằm trong mặt phẳng này có phân cực p. Sóng s chỉ tạo ra sóng s, và sóng p chỉ tạo ra sóng p.
- Giả sử trên bề mặt không có điện tích hay dòng điện tự do. Khi đó phần dọc bề mặt của $\mathbf{E}$ và $\mathbf{H}$ ở hai phía bằng nhau. Một vòng dẹt cùng với định luật Faraday và định luật Ampère-Maxwell trong môi trường vật chất cho các điều kiện này.
- Sóng phẳng trong vật liệu có chiết suất $n$ có $H_0 = nE_0/(\mu_0c)$, với $\mu_0c = \qty{376.73}{\ohm}$, và $\mathbf{H}$ dọc theo $\hat{\mathbf{k}}\times\mathbf{E}$.
- Các điều kiện đúng tại mọi điểm và mọi thời điểm, nên ba sóng có chung $\omega$ và $k_x$. Từ đó suy ra định luật phản xạ và định luật Snell cho mọi loại sóng. Đỉnh sóng của cả ba sóng gặp bề mặt với cùng một khoảng cách, gọi là vết $\Lambda = \lambda_1/\sin\theta_1 = \lambda_2/\sin\theta_2$.
- Công thức Fresnel cho các hệ số của trường. Với ánh sáng s, $r_\mathrm{s} = (n_1\cos\theta_1 - n_2\cos\theta_2)/(n_1\cos\theta_1 + n_2\cos\theta_2)$ và $t_\mathrm{s} = 2n_1\cos\theta_1/(n_1\cos\theta_1 + n_2\cos\theta_2)$. Với ánh sáng p, $r_\mathrm{p} = (n_1\cos\theta_2 - n_2\cos\theta_1)/(n_1\cos\theta_2 + n_2\cos\theta_1)$ và $t_\mathrm{p} = 2n_1\cos\theta_1/(n_1\cos\theta_2 + n_2\cos\theta_1)$.
- Cùng với định luật Snell, các công thức này trở thành định luật sin và định luật tang của Fresnel, $r_\mathrm{s} = -\sin(\theta_1 - \theta_2)/\sin(\theta_1 + \theta_2)$ và $r_\mathrm{p} = -\tan(\theta_1 - \theta_2)/\tan(\theta_1 + \theta_2)$. Hệ số $r_\mathrm{p}$ triệt tiêu khi $\theta_1 + \theta_2 = 90^\circ$.
- Khi tới vuông góc, $r = (n_1 - n_2)/(n_1 + n_2)$ và $t = 2n_1/(n_1 + n_2)$ với cả hai phân cực. Từ không khí vào thủy tinh, $r = -0{,}205$: trường phản xạ dịch pha $180^\circ$. Từ thủy tinh ra không khí, $r = +0{,}205$ và $t' = 1{,}205$.
- Từ không khí vào thủy tinh, khi tới sát mặt, $r_\mathrm{s}$ giảm tới $-1$ còn $r_\mathrm{p}$ tăng qua không tới $+1$. Từ thủy tinh ra không khí, toàn bộ trường quay trở lại tại góc giới hạn phản xạ toàn phần, bằng $41{,}2^\circ$ với $n = 1{,}5168$.
- Độ rọi năng lượng trong vật liệu là $I = \tfrac12 n\varepsilon_0 cE_0^2$. Độ phản xạ là $R = r^2$ và độ truyền qua là $T = (n_2\cos\theta_2/n_1\cos\theta_1)\,t^2$, với $R + T = 1$ cho mỗi phân cực.
- Khi tới vuông góc, $R = [(n_1 - n_2)/(n_1 + n_2)]^2$, như nhau từ cả hai phía: 0,042 với thủy tinh; 0,020 với nước và 0,172 với kim cương.
- $R_\mathrm{s}$ tăng theo góc tới, còn $R_\mathrm{p}$ giảm về không rồi tăng lên. Cả hai đạt 1 khi tới sát mặt. Ánh sáng không phân cực có độ phản xạ trung bình $\tfrac12(R_\mathrm{s} + R_\mathrm{p})$. Nước ở $60^\circ$ phản xạ $R_\mathrm{s} = 0{,}115$ và $R_\mathrm{p} = 0{,}004$, nên ánh chói từ mặt nước có $P = 0{,}93$, với $\mathbf{E}$ nằm ngang.
- Tính cả hai mặt và mọi lần nảy, tấm thủy tinh cho qua $(1 - R)/(1 + R) = 0{,}919$ và phản xạ 0,081. Ban đêm cửa sổ là tấm gương vì ánh sáng từ đường phố tối không còn che lấp sự phản xạ này. Sự phản xạ không hề mạnh lên.
- Hao hụt ở nhiều bề mặt nhân lên với nhau. Ống kính có tám bề mặt không phủ cho qua $(1 - R)^8 = 0{,}708$. Với lớp phủ phản xạ 0,5 phần trăm, ống kính cho qua 0,961.
- Góc Brewster thỏa mãn $\tan\theta_\mathrm{B} = n_2/n_1$, và ở đó $r_\mathrm{p} = 0$: $53{,}1^\circ$ với nước và $56{,}6^\circ$ với thủy tinh. Tia phản xạ và tia khúc xạ vuông góc với nhau. Ánh sáng phản xạ ở $\theta_\mathrm{B}$ hoàn toàn là ánh sáng s, với $r_\mathrm{s} = \cos 2\theta_\mathrm{B}$.
- Các electron dao động trong thủy tinh phát ra sóng phản xạ. Với ánh sáng p, chúng dao động trong mặt phẳng tới. Ở $\theta_\mathrm{B}$, tia phản xạ sẽ nằm dọc theo phương dao động, nơi chúng không phát ánh sáng.
- Ánh chói từ mặt nằm ngang bị phân cực với $\mathbf{E}$ nằm ngang, nên kính râm phân cực cho qua trường thẳng đứng. Cửa sổ Brewster giúp laser giữ ánh sáng p mà không hao hụt, nên chùm tia bị phân cực. Chồng $N$ bản kính ở $\theta_\mathrm{B}$ cho qua phần $(1 - R_\mathrm{s})/(1 + (2N - 1)R_\mathrm{s})$ của ánh sáng s, tức là kính phân cực chậm.
- Quá góc giới hạn phản xạ toàn phần, $\lvert r_\mathrm{s} \rvert = \lvert r_\mathrm{p} \rvert = 1$, nhưng sóng phản xạ sớm pha hơn các lượng $\delta_\mathrm{s}$ và $\delta_\mathrm{p}$ của @eq:frs-tir-phase. Hiệu $\Delta$ của chúng đạt $46{,}4^\circ$ với thủy tinh có $n = 1{,}5168$. Hai lần phản xạ ở $55{,}2^\circ$ trong khối thoi Fresnel cho ánh sáng phân cực tròn ở mọi màu.
- Trường truyền qua khi quá góc giới hạn là sóng phù du. Sóng chạy dọc theo bề mặt và tắt dần theo $e^{-\kappa z}$, với $\kappa = (2\pi/\lambda_0)\sqrt{n_1^2\sin^2\theta_1 - n_2^2}$. Với ánh sáng đỏ trong thủy tinh ở $50^\circ$, $1/\kappa = \qty{171}{nm}$. Tính trung bình, sóng không mang công suất qua bề mặt.
- Mặt thứ hai trong tầm với của trường phù du lấy đi một phần ánh sáng. Đó là phản xạ toàn phần bị cản trở. Với khe rộng, $T \approx T_0e^{-2\kappa d}$.
- Nhìn qua kính phân cực có trục thẳng đứng, ảnh phản xạ của màn hình trong tấm kính tối nhất ở $\theta_\mathrm{B}$. Vậy $n = x/h$, tính từ hai độ dài.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $n_1$, $n_2$ | chiết suất của vật liệu thứ nhất và vật liệu thứ hai | @sec:frs-boundary |
| $\theta_1$, $\theta_2$ | góc tới và góc khúc xạ | @sec:frs-boundary |
| $\mathbf{H}$ | cường độ từ trường $\mathbf{B}/\mu_0$ trong vật liệu không có từ tính | @sec:frs-boundary |
| $E_\parallel$, $H_\parallel$ | phần của các trường dọc theo bề mặt | @sec:frs-boundary |
| $\Lambda$ | vết, khoảng cách giữa các đỉnh sóng dọc theo bề mặt | @sec:frs-boundary |
| $E_\mathrm{I}$, $E_\mathrm{R}$, $E_\mathrm{T}$ | biên độ của trường tới, trường phản xạ và trường truyền qua | @sec:frs-coefficients |
| $r_\mathrm{s}$, $r_\mathrm{p}$ | hệ số phản xạ của trường với ánh sáng s và ánh sáng p | @sec:frs-coefficients |
| $t_\mathrm{s}$, $t_\mathrm{p}$ | hệ số truyền qua của trường với ánh sáng s và ánh sáng p | @sec:frs-coefficients |
| $r'$, $t'$ | các hệ số với ánh sáng đi theo chiều ngược lại | @sec:frs-coefficients |
| $R$, $R_\mathrm{s}$, $R_\mathrm{p}$ | độ phản xạ, và giá trị của độ phản xạ với ánh sáng s và ánh sáng p | @sec:frs-energy |
| $T$, $T_\mathrm{s}$, $T_\mathrm{p}$ | độ truyền qua, và giá trị của độ truyền qua với ánh sáng s và ánh sáng p | @sec:frs-energy |
| $\theta_\mathrm{B}$, $\theta'_\mathrm{B}$ | góc Brewster từ vật liệu thứ nhất và từ vật liệu thứ hai | @sec:frs-brewster |
| $T_{\mathrm{s},N}$ | phần ánh sáng s mà chồng $N$ bản kính cho qua | @sec:frs-brewster |
| $\delta_\mathrm{s}$, $\delta_\mathrm{p}$ | độ dịch pha trong phản xạ toàn phần với ánh sáng s và ánh sáng p | @sec:frs-tir |
| $\Delta$ | hiệu $\delta_\mathrm{p} - \delta_\mathrm{s}$ | @sec:frs-tir |
| $\kappa$ | hằng số suy giảm của sóng phù du | @sec:frs-tir |
| $\lambda_0$, $k_0$ | bước sóng trong chân không và $2\pi/\lambda_0$ | @sec:frs-tir |
| $d$ | bề rộng của khe trong phản xạ toàn phần bị cản trở | @sec:frs-tir |
| $x$, $h$ | khoảng cách dọc theo mặt bàn và độ cao của mắt trong bài thực hành | @sec:frs-brewster-lab |
