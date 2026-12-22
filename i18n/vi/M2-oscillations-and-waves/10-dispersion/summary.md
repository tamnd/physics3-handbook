---
title: Tóm tắt
source: content/M2-oscillations-and-waves/10-dispersion/summary.md
source_hash: "86c3ca33"
translator: agent:m1ch13
reviewed_by: ""
---

- Tán sắc. Một môi trường có tán sắc khi tốc độ của một sóng điều hòa phụ thuộc vào số sóng của nó. Hệ thức tán sắc $\omega(k)$ cho tần số góc ứng với mỗi số sóng. Một sợi dây không có độ cứng có $\omega = vk$ và không tán sắc, nên một xung trên dây giữ nguyên dạng (@der:dsp-no-dispersion). Chuỗi hạt, dây cứng và mặt nước đều có tán sắc.
- Hai tốc độ. Các đỉnh sóng chuyển động với vận tốc pha $v_\mathrm{p} = \omega/k$ (@eq:dsp-phase-velocity), là độ dốc của dây cung nối gốc tọa độ với một điểm trên đồ thị của $\omega(k)$. Một nhóm đỉnh sóng, và cùng với nó là năng lượng và tín hiệu, chuyển động với vận tốc nhóm $v_\mathrm{g} = \mathrm{d}\omega/\mathrm{d}k$ (@eq:dsp-group-velocity), là độ dốc của tiếp tuyến. Tổng của hai sóng có số sóng gần nhau là một sóng mang nằm trong một đường bao (@eq:dsp-two-wave-sum). Đường bao chuyển động với tốc độ $\Delta\omega/\Delta k$, và tốc độ này tiến tới $v_\mathrm{g}$ khi $\Delta k \to 0$. Khi đồ thị uốn cong xuống, $v_\mathrm{g} < v_\mathrm{p}$ và các đỉnh sóng chạy về phía trước qua các nhóm; khi đồ thị uốn cong lên, $v_\mathrm{g} > v_\mathrm{p}$.
- Chuỗi hạt. Với $\omega = 2\sqrt{\kappa/m}\,|\sin(ka/2)|$ (@eq:dsp-chain), sóng dài có $v_\mathrm{p} = v_\mathrm{g} = a\sqrt{\kappa/m}$. Sóng ngắn hơn có $v_\mathrm{g} < v_\mathrm{p}$, và tại $k = \pi/a$ vận tốc nhóm bằng không (@eq:dsp-chain-velocities). Trên một sợi dây xâu đai ốc, sóng dài $\qty{40}{cm}$ có $v_\mathrm{p} = \qty{12.7}{m/s}$ và $v_\mathrm{g} = \qty{10.0}{m/s}$.
- Bó sóng. Một bó sóng có nửa độ rộng $w$ là tổng của các sóng điều hòa có số sóng nằm trong một dải có nửa độ rộng $2/w$ (@eq:dsp-gauss-spectrum). Đỉnh của nó chuyển động với $v_\mathrm{g}$. Khi $\omega'' \neq 0$, bó sóng loe rộng: $w(t) = w_0\sqrt{1 + (t/t_\mathrm{s})^2}$ với $t_\mathrm{s} = w_0^2/(2|\omega''|)$ (@eq:dsp-packet-width). Bó sóng hẹp loe rộng sớm nhất. Một nhóm sóng lừng chu kì $\qty{10}{s}$ rộng $\qty{1}{km}$ tăng gấp đôi độ rộng sau $\qty{2.48}{h}$.
- Dây cứng. Sự uốn thêm một đạo hàm bậc bốn vào phương trình sóng (@eq:dsp-stiff-wave), và $\omega^2 = v^2k^2 + \beta k^4$ (@eq:dsp-stiff-string). Sóng ngắn đi nhanh hơn, và $v_\mathrm{g} > v_\mathrm{p}$. Họa âm thứ $n$ của một dây có độ bất điều hòa $B$ cao hơn $nf_1$ một phần $\tfrac12 B(n^2 - 1)$ (@eq:dsp-overtone-ratio), và $B = \pi^3 Y d^4/(64 F_\mathrm{T} L^2)$ (@eq:dsp-inharmonicity) lớn nhất ở các dây ngắn và dày. Số liệu dây của một cây đại dương cầm cho $B = 7{,}2 \times 10^{-4}$ với dây A4, còn quy tắc mà Young đo được cho $7{,}6 \times 10^{-4}$. Người lên dây đàn piano kéo giãn các quãng tám cho khớp với các họa âm bị lệch cao.
- Sóng nước. Hệ thức tán sắc $\omega^2 = (gk + \gamma_\mathrm{s}k^3/\rho)\tanh(kh)$ (@eq:dsp-water) được phát biểu trong chương này mà không chứng minh; tập M5 (Cơ học chất lưu) sẽ suy ra nó. Trên nước sâu, sóng trọng lực có $v_\mathrm{g} = v_\mathrm{p}/2$ (@eq:dsp-gravity-group), còn sóng mao dẫn có $v_\mathrm{g} = \tfrac32 v_\mathrm{p}$ (@eq:dsp-capillary-group). Trên nước nông, $v_\mathrm{p} = v_\mathrm{g} = \sqrt{gh}$ (@eq:dsp-shallow): một sóng thần trên đại dương sâu $\qty{4000}{m}$ đi với tốc độ $\qty{198}{m/s}$. Vận tốc pha trên nước sâu có giá trị nhỏ nhất $\qty{0.231}{m/s}$ ở bước sóng $\qty{1.71}{cm}$ (@eq:dsp-min-speed).
- Sóng lừng. Trên nước sâu, sóng lừng chu kì $T$ đi với tốc độ $v_\mathrm{g} = gT/(4\pi)$ (@eq:dsp-swell-vg), nên các chu kì dài tới trước. Từ một cơn bão cách $\qty{3000}{km}$, sóng lừng $\qty{20}{s}$ tới sau $\qty{53.4}{h}$ và sóng lừng $\qty{14}{s}$ tới sau $\qty{76.2}{h}$. Tại một phao, tần số tăng theo một đường thẳng, $f = g(t - t_0)/(4\pi D)$ (@eq:dsp-swell-ridge). Phổ của phao 46086 từ ngày 26 đến ngày 30 tháng 11 năm 2024 cho thấy cơn bão ở cách $\qty{10000(700)}{km}$, về phía nam.
- Vệt sóng Kelvin. Các sóng của một chiếc thuyền theo kịp nó, $v_\mathrm{p} = U\cos\theta$ (@eq:dsp-kelvin-pace), và năng lượng của chúng chuyển động với một nửa tốc độ đó. Vì vậy vệt sóng lấp đầy một hình nêm có nửa góc $\arcsin(1/3) = 19{,}47^\circ$ (@eq:dsp-kelvin-angle), tức góc toàn phần khoảng $39^\circ$. Trên nước sâu, góc này không phụ thuộc vào tốc độ của thuyền; một chiếc thuyền nhanh hơn tạo ra một bản phóng to của cùng một hình.
- Thực hành. Với gợn sóng trên mặt nước, đồ thị $\omega^2/k$ theo $k^2$ là một đường thẳng có tung độ gốc $g$ và hệ số góc $\gamma_\mathrm{s}/\rho$ (@eq:dsp-lab-line). Số đọc mô phỏng của @lab:dsp-ripples cho $\gamma_\mathrm{s} = \qty{0.0722(12)}{N/m}$ và tốc độ nhỏ nhất $\qty{0.227}{m/s}$ ở $\qty{1.76}{cm}$. Gợn sóng ngắn đo sức căng mặt ngoài tốt và đo trọng lực kém.

| Kí hiệu | Ý nghĩa | Đơn vị | Mục |
| --- | --- | --- | --- |
| $k$ | số sóng, $2\pi/\lambda$ | rad/m | @sec:dsp-phase-group |
| $\omega(k)$ | hệ thức tán sắc của một môi trường | rad/s | @sec:dsp-phase-group |
| $v_\mathrm{p}$ | vận tốc pha, $\omega/k$ | m/s | @sec:dsp-phase-velocity |
| $v_\mathrm{g}$ | vận tốc nhóm, $\mathrm{d}\omega/\mathrm{d}k$ | m/s | @sec:dsp-two-waves |
| $\kappa$ | hằng số lò xo của một mắt nối trong chuỗi hạt | N/m | @sec:dsp-chain |
| $a$ | khoảng cách giữa các hạt của một chuỗi | m | @sec:dsp-chain |
| $w$ | nửa độ rộng của một bó sóng, nơi đường bao giảm còn $1/e$ | m | @sec:dsp-packet-sum |
| $\omega''$ | đạo hàm bậc hai $\mathrm{d}^2\omega/\mathrm{d}k^2$ tại tâm của một bó sóng | m²/s | @sec:dsp-packet-peak |
| $t_\mathrm{s}$ | thời gian loe rộng của một bó sóng Gauss | s | @sec:dsp-packet-width |
| $\beta$ | hệ số uốn của một dây cứng | m⁴/s² | @sec:dsp-bending |
| $Y$ | suất Young | Pa | @sec:dsp-bending |
| $B$ | độ bất điều hòa của một dây cứng, một số thuần túy | | @sec:dsp-overtones |
| $\gamma_\mathrm{s}$ | sức căng mặt ngoài của nước | N/m | @sec:dsp-water |
| $h$ | độ sâu của nước | m | @sec:dsp-water |
| $D$ | khoảng cách từ một cơn bão tới một phao | m | @sec:dsp-swell-sorting |
| $U$ | tốc độ của một chiếc thuyền | m/s | @sec:dsp-kelvin |
| $\theta_\mathrm{K}$ | nửa góc của một vệt sóng Kelvin | ° | @sec:dsp-kelvin |
