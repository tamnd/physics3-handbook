---
title: Bài tập
source: content/E1-electricity-and-magnetism/13-em-waves/exercises.md
source_hash: "e721aaaf"
translator: agent:e1ch13
reviewed_by: ""
---

::: exercise exr:emw-units-c {level=1 kind=computation}
(a) Tính $1/\sqrt{\mu_0\varepsilon_0}$ từ $\mu_0 = \const[4]{mu_0}$ và $\varepsilon_0 = \const[4]{epsilon_0}$, và chứng tỏ rằng đơn vị là m/s. (b) Trong một giây, ánh sáng đi vòng quanh Trái Đất, một đường tròn dài \qty{40000}{km}, bao nhiêu lần?
:::

::: exercise exr:emw-pulse-later {level=1 kind=computation}
Tại $t = 0$ một xung của trường $E_x$ có đỉnh, \qty{12}{V/m}, ở $z = 0$, và nó truyền theo $+z$. (a) Tại $t = \qty{20}{ns}$ đỉnh ở đâu? (b) Tìm $B_y$ tại đỉnh. (c) Một xung thứ hai cùng hình dạng truyền theo $-z$. $B_y$ tại đỉnh của nó bằng bao nhiêu?
:::

::: exercise exr:emw-which-solution {level=1 kind=derivation}
Những hàm nào sau đây là nghiệm của phương trình sóng @eq:emw-wave-1d? Ở đây $E_0$, $w$ và $k$ là các hằng số. (a) $E_0\,\mathrm{e}^{-(z - ct)^2/w^2}$. (b) $E_0\sin(kz)\sin(kct)$. (c) $E_0\,(z^2 - c^2t^2)/w^2$. (d) $E_0\cos(kz - 2kct)$. (e) $E_0\,\mathrm{e}^{-(z^2 + c^2t^2)/w^2}$. Với mỗi hàm là nghiệm, hãy nói nó là một khuôn mẫu chuyển động về một phía, tổng của hai khuôn mẫu như vậy, hay không phải cả hai.
:::

::: exercise exr:emw-standing {level=2 kind=derivation}
Hai sóng sin cùng biên độ truyền ngược chiều nhau: $E_x = E_0\cos(kz - \omega t) + E_0\cos(kz + \omega t)$, với $\omega = ck$. (a) Chứng tỏ rằng $E_x = 2E_0\cos(kz)\cos(\omega t)$. (b) Tìm $B_y$ từ @eq:emw-b-equals-e-over-c cho mỗi sóng, và chứng tỏ rằng tổng là $B_y = (2E_0/c)\sin(kz)\sin(\omega t)$. (c) So với $\mathbf{E}$, $\mathbf{B}$ lớn nhất ở đâu? Sóng này hợp với hình nào của @fig:emw-predict? (d) Vì sao điều này không mâu thuẫn với @sec:emw-plane-waves?
:::

::: exercise exr:emw-frequencies {level=1 kind=computation}
Tìm bước sóng của (a) một sóng vô tuyến AM \qty{1.0}{MHz} và (b) một tín hiệu Wi-Fi \qty{5.0}{GHz}. Tìm tần số của (c) ánh sáng đỏ \qty{650}{nm} và (d) tia X \qty{0.10}{nm}.
:::

::: exercise exr:emw-b-from-e {level=1 kind=computation}
Một sóng phẳng trong chân không có $\mathbf{E} = (\qty{6.0}{V/m})\,\hat{\mathbf{y}}\cos(kx + \omega t)$, với $k = \qty{6.28}{m^{-1}}$. (a) Nó truyền theo hướng nào? (b) Tìm bước sóng và tần số của nó. (c) Viết $\mathbf{B}$ dưới dạng một vectơ.
:::

::: exercise exr:emw-wave-direction {level=1 kind=context}
@fig:emw-exr-wave-direction cho $\mathbf{E}$ và $\mathbf{B}$ của một sóng phẳng tại một điểm, trong ba trường hợp. Mỗi sóng truyền theo hướng nào?
:::

::: figure fig:emw-exr-wave-direction {fig=e1-13-exr-wave-direction width=0.9}
Các trường của một sóng phẳng tại một điểm, trong ba trường hợp (a), (b) và (c). Dấu nhân trong vòng tròn hướng vào trang, dấu chấm trong vòng tròn hướng ra khỏi trang.
:::

::: exercise exr:emw-circular {level=2 kind=derivation}
Một sóng truyền theo $z$ có $\mathbf{E} = E_0\left(\cos(kz - \omega t)\,\hat{\mathbf{x}} + \sin(kz - \omega t)\,\hat{\mathbf{y}}\right)$. (a) Chứng tỏ rằng $|\mathbf{E}|$ như nhau tại mọi điểm và mọi thời điểm. (b) Tại $z = 0$, đầu mút của $\mathbf{E}$ quay theo chiều nào, đối với một người nhìn về phía nguồn? (c) Tìm $\mathbf{B}$, và chứng tỏ rằng $\mathbf{E}\cdot\mathbf{B} = 0$. (d) Chứng tỏ rằng $|\mathbf{S}|$ không đổi theo thời gian, và tìm cường độ. So sánh nó với một sóng phân cực thẳng có cùng $E_0$.
:::

::: exercise exr:emw-three-polarizers {level=1 kind=computation}
Ánh sáng không phân cực có cường độ $I_\mathrm{u}$ chiếu vào ba kính phân cực lí tưởng đặt nối tiếp, với các trục ở $0°$, $45°$ và $90°$, @fig:emw-exr-three-polarizers. (a) Tìm cường độ phía sau mỗi kính phân cực. (b) Bỏ kính ở giữa ra. Bây giờ cường độ nào đi qua? (c) Phải xoay kính ở giữa đến đâu để có nhiều ánh sáng đi qua nhất?
:::

::: figure fig:emw-exr-three-polarizers {fig=e1-13-exr-three-polarizers width=0.9}
Ba kính phân cực đặt nối tiếp. Các vạch trên mỗi tấm cho trục của nó.
:::

::: exercise exr:emw-many-polarizers {level=2 kind=derivation}
Ánh sáng phân cực thẳng chiếu vào $N$ kính phân cực lí tưởng đặt nối tiếp. Trục của kính thứ nhất lệch $90°/N$ so với $\mathbf{E}$ của ánh sáng, và mỗi kính tiếp theo lệch thêm $90°/N$, nên kính cuối ở $90°$. (a) Chứng tỏ rằng cường độ đi qua là $I_0\cos^{2N}(\pi/(2N))$. (b) Tính nó với $N = 2$, 10 và 100. (c) Dùng $\ln\cos x \approx -x^2/2$ với $x$ nhỏ để chứng tỏ rằng nó tiến tới $I_0$ khi $N \to \infty$. Ánh sáng đã được xoay $90°$ mà gần như không mất mát.
:::

::: exercise exr:emw-lab-malus {level=2 kind=context}
Trong @lab:emw-malus-phone, tròng của một chiếc kính râm thật cho qua tỉ lệ $a$ của cường độ ánh sáng phân cực theo trục của nó, và tỉ lệ $b$ của ánh sáng phân cực vuông góc với trục. (a) Chứng tỏ rằng số đọc là $I(\theta) = I_\mathrm{A}\left(b + (a - b)\cos^2\theta\right)$, trong đó $I_\mathrm{A}$ là cường độ từ màn hình. (b) Lấy $a = 0{,}80$ và $b = 0{,}004$. Tìm $I_\mathrm{max}/I_\mathrm{min}$. (c) Phải xoay khỏi cực tiểu bao xa thì số đọc mới gấp đôi cực tiểu? (d) Nên tìm góc $\theta_0$ của trục từ cực tiểu hay từ hai góc mà số đọc bằng một nửa cực đại? Vì sao?
:::

::: exercise exr:emw-sun-mars {level=1 kind=computation}
Sao Hỏa cách Mặt Trời \qty{1.52}{au}. Tìm cường độ ánh nắng ở Sao Hỏa, và biên độ của $\mathbf{E}$ và $\mathbf{B}$ ở đó, nếu bạn coi ánh nắng là một sóng phẳng. Dùng \qty{1361}{W/m^2} ở \qty{1.00}{au}.
:::

::: exercise exr:emw-phone {level=1 kind=computation}
Một điện thoại phát \qty{0.2}{W} sóng vô tuyến. Coi nó là một nguồn nhỏ phát đều theo mọi hướng. Tìm cường độ và biên độ của $\mathbf{E}$ (a) ở \qty{1.0}{m} và (b) ở \qty{10}{cm}. (c) So sánh với ánh nắng. Vì sao một phép so sánh cường độ không đủ để kết luận về tác động lên cơ thể?
:::

::: exercise exr:emw-energy-box {level=1 kind=computation}
(a) Tại một thời điểm, một khối lập phương cạnh \qty{1}{m} ở Trái Đất chứa bao nhiêu năng lượng của ánh nắng có cường độ \qty{1361}{W/m^2}? (b) Ánh sáng đi qua khối lập phương mất bao lâu? Dùng hai kết quả để tìm lại cường độ.
:::

::: exercise exr:emw-poynting-coax {level=2 kind=derivation}
Một cáp đồng trục có dây trong bán kính $a$ và ống ngoài bán kính $b$, @fig:emw-exr-coax. Một pin ở một đầu và một điện trở ở đầu kia giữ điện áp $V$ giữa chúng, và dòng điện $I$ chạy đi theo dây trong và chạy về theo ống ngoài. (a) Dùng điện trường của tụ điện đồng trục ở Chương 5 để chứng tỏ rằng $E = V/(r\ln(b/a))$ giữa chúng, ở khoảng cách $r$ tính từ trục. (b) Tìm $B$ giữa chúng từ định luật Ampère (@law:bsv-ampere). (c) Tìm $\mathbf{S}$, và chứng tỏ rằng công suất chảy qua khoảng không gian giữa dây và ống là $VI$. (d) Có bao nhiêu công suất chảy bên trong kim loại của dây, nếu dây không có điện trở?
:::

::: figure fig:emw-exr-coax {fig=e1-13-exr-coax width=0.9}
Một cáp đồng trục nhìn từ đầu, với dòng điện hướng ra khỏi trang trong dây trong và hướng vào trang trong ống ngoài. Hãy vẽ thêm $\mathbf{E}$, $\mathbf{B}$ và $\mathbf{S}$ tại một điểm giữa chúng.
:::

::: exercise exr:emw-charging-capacitor {level=3 kind=derivation}
Một tụ điện có hai bản tròn bán kính $R$ cách nhau $d$, với $d \ll R$. Một dòng điện $I$ nạp điện cho nó. Bỏ qua trường bên ngoài hai bản. (a) Tìm $\mathbf{E}$ giữa hai bản khi điện tích là $Q$. (b) Dùng định luật Ampère-Maxwell (Chương 12) cho một đường tròn bán kính $R$ giữa hai bản để tìm $\mathbf{B}$ ở mép. (c) Tìm $\mathbf{S}$ ở mép, và chứng tỏ rằng nó hướng vào khe. (d) Chứng tỏ rằng công suất chảy vào qua mặt bên của khe bằng tốc độ biến đổi của năng lượng $Q^2/(2C)$. Năng lượng của một tụ điện đi vào từ đâu?
:::

::: exercise exr:emw-laser-pointer {level=2 kind=estimation}
Một bút laser xanh lục phát \qty{5}{mW} ở \qty{532}{nm} trong một chùm tia rộng \qty{1.5}{mm}. (a) Tìm cường độ của nó và biên độ của $\mathbf{E}$. (b) Mắt hội tụ chùm tia thành một chấm cỡ \qty{15}{\mu m} trên võng mạc. Ước lượng cường độ trên võng mạc. (c) So sánh nó với ảnh của Mặt Trời trên võng mạc, nếu bạn nhìn vào Mặt Trời: khoảng \qty{1000}{W/m^2} ở mặt đất, con ngươi \qty{3}{mm}, và ảnh rộng \qty{0.16}{mm}. Cái nào hại mắt hơn?
:::

::: exercise exr:emw-current-sheet {level=3 kind=derivation}
Một tấm phẳng trong mặt phẳng $z = 0$, rộng đến mức ta coi là vô hạn, mang một dòng điện theo $x$. Dòng điện trên một đơn vị bề rộng của nó bằng không khi $t < 0$ và bằng $K$ khi $t > 0$. (a) Giải thích vì sao một mặt đầu sóng của trường đi ra xa ở mỗi phía, như trong @fig:emw-step. (b) Dùng định luật Ampère-Maxwell cho một vòng mỏng cắt qua tấm để tìm $B$ phía sau mỗi mặt đầu sóng, và dùng @eq:emw-step-speed để tìm $E$. (c) Chứng tỏ rằng công suất trên một đơn vị diện tích mà hai mặt đầu sóng mang đi bằng công suất trên một đơn vị diện tích mà nguồn của dòng điện cung cấp để chống lại trường $E$ tại tấm.
:::

## Thảo luận

1. Định luật Faraday và định luật Ampère-Maxwell, mỗi định luật đều cần một sự biến đổi theo thời gian để tạo ra một trường. Hãy giải thích bằng lời vì sao cả hai cùng nhau cho phép một sóng truyền qua chân không, nhưng không định luật nào tự mình làm được.
2. SI cố định chính xác giá trị của $c$. Hệ thức $c = 1/\sqrt{\mu_0\varepsilon_0}$ có còn là một kết quả của vật lí, hay chỉ là một định nghĩa?
3. Ánh nắng mang hơn một kilôoát qua mỗi mét vuông, vậy mà điện trường trong nó chỉ khoảng một nghìn vôn trên mét, nhỏ hơn điện trường gần một chiếc lược tích điện. Làm sao cả hai đều đúng?
