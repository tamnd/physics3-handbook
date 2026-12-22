---
title: Tóm tắt
source: content/F4-mathematical-methods-for-physics-ii/02-contour/summary.md
source_hash: "1b3c30c9"
translator: agent
reviewed_by: ""
---

- Tích phân dọc một đường đi $z(t)$ là $\int_C f\,\mathrm{d}z = \int f\bigl(z(t)\bigr)z'(t)\,\mathrm{d}t$, hai tích phân đường thực gộp làm một. Khi $f$ có một nguyên hàm $F$ trong một miền chứa đường đi, tích phân bằng $F(b) - F(a)$ với mọi đường đi. Từ $0$ tới $1 + i$, $z$ cho $i$ trên mọi đường đi, còn $\bar{z}$ cho $1$ trên đường đi thẳng và $1 + i$ trên đường đi qua $1$.
- Quanh một đường tròn có tâm $0$, $\oint z^n\,\mathrm{d}z = 0$ với mọi số nguyên $n$ trừ $-1$, và $\oint\mathrm{d}z/z = 2\pi i$ với mọi bán kính: góc của $z$ tăng thêm $2\pi$. Một hình vuông bao quanh $0$ cho cùng kết quả, $i\pi/2$ cho mỗi cạnh. Với một dòng chảy, $\oint\Phi'\,\mathrm{d}z = \Gamma + iQ$, lưu số cộng $i$ nhân thông lượng đi ra.
- Định lí Cauchy: nếu $f$ giải tích trên và bên trong một đường đi khép kín, $\oint f\,\mathrm{d}z = 0$. Với các đạo hàm riêng liên tục, nó suy ra từ định lí Green và các phương trình Cauchy-Riemann. Có thể biến dạng một đường đi mà không làm đổi tích phân của nó, miễn là nó không vượt qua điểm nào nơi $f$ không giải tích.
- Công thức Cauchy cho giá trị bên trong từ các giá trị trên đường đi, $f(z_0) = (1/2\pi i)\oint f/(z - z_0)\,\mathrm{d}z$, và các đạo hàm của nó $f^{(n)}(z_0) = (n!/2\pi i)\oint f/(z - z_0)^{n + 1}\,\mathrm{d}z$. Một hàm giải tích có đạo hàm mọi cấp.
- Trên một đường tròn, công thức trở thành một giá trị trung bình: giá trị của một hàm điều hòa tại một điểm bằng trung bình của nó trên mọi đường tròn quanh điểm đó, nên nó không có cực đại và không có cực tiểu bên trong miền của nó. Một đĩa được giữ ở \qty{80}{°C} trên một phần tư biên và \qty{20}{°C} trên phần còn lại có nhiệt độ \qty{35}{°C} tại tâm.
- Ước lượng Cauchy $|f^{(n)}(z_0)| \le n!M/r^n$ cho định lí Liouville: một hàm giải tích trên toàn mặt phẳng mà bị chặn thì là hằng số. Hàm sin bị chặn trên trục thực nhưng $|\sin 3i| = \sinh 3 = 10{,}0179$.
- Trong một vành khăn quanh $z_0$, một hàm giải tích có một chuỗi Laurent $\sum a_n(z - z_0)^n$ có cả lũy thừa âm; $1/\bigl(z(z - 2)\bigr)$ có một chuỗi khi $0 < |z| < 2$ và một chuỗi khác khi $|z| > 2$. Một lũy thừa thấp nhất $(z - z_0)^{-p}$ làm $z_0$ thành một cực điểm cấp $p$, gần đó $|f| \approx |a_{-p}|/s^p$.
- Thặng dư $a_{-1}$ là hệ số duy nhất mà một tích phân khép kín giữ lại: $\oint f\,\mathrm{d}z = 2\pi i\,a_{-1}$ quanh một cực điểm duy nhất. Tại một cực điểm đơn nó bằng $\lim(z - z_0)f$, hay $g(z_0)/h'(z_0)$ với $f = g/h$; tại một cực điểm cấp $p$ nó đến từ $p - 1$ đạo hàm của $(z - z_0)^pf$. Các thặng dư của $1/(z^2 + 1)$ là $\mp i/2$ tại $\pm i$, và thặng dư của $e^{iz}/(z^2 + a^2)$ tại $ia$ là $-ie^{-a}/(2a)$.
- Định lí thặng dư: quanh một đường đi khép kín, $\oint f\,\mathrm{d}z = 2\pi i$ nhân tổng các thặng dư bên trong. Khép bằng một nửa đường tròn, trục thực cho $\int\mathrm{d}x/(1 + x^2) = \pi$ và $\int\mathrm{d}x/(1 + x^2)^2 = \pi/2$, khi phần của cung, bị chặn bởi $\pi R\max|f|$, dần tới không.
- Với một thừa số dao động $e^{ikx}$, đường đi khép trong nửa mặt phẳng nơi thừa số nhỏ, lên trên khi $k > 0$, và $\int\cos kx/(x^2 + a^2)\,\mathrm{d}x = (\pi/a)e^{-|k|a}$, bằng $0{,}425168$ với $a = 1$, $k = 2$. Bổ đề Jordan, $\int_0^\pi e^{-kR\sin\theta}\,\mathrm{d}\theta < \pi/(kR)$, loại bỏ cung khi phần còn lại của hàm dưới dấu tích phân chỉ giảm như $1/R$.
- Một hệ tuyến tính đáp lại một lực đẩy $\tilde F e^{i\omega t}$ bằng $\chi(\omega)\tilde F e^{i\omega t}$, và hàm đáp ứng $\chi$ của nó là biến đổi Fourier của sự đáp lại $G(t)$ của nó với một cú hích đơn vị. Với dao động tử, $\chi = 1/\bigl(m(\omega_0^2 - \omega^2 + 2i\gamma\omega)\bigr)$ có các cực điểm tại $\pm\omega_\mathrm{d} + i\gamma$, và các thặng dư cho $G = e^{-\gamma t}\sin(\omega_\mathrm{d}t)/(m\omega_\mathrm{d})$ khi $t > 0$. Một vật \qty{0.50}{kg} trên một lò xo \qty{12.5}{N/m}, bị hích với \qty{0.10}{N s}, đi xa tới \qty{3.549}{cm}.
- Tính nhân quả, $G = 0$ khi $t < 0$, làm $\chi$ giải tích trong nửa mặt phẳng dưới: các cực điểm của một đáp ứng nhân quả nằm trong nửa mặt phẳng trên, theo quy ước $e^{i\omega t}$. Viết $\chi = \chi' - i\chi''$, công suất trung bình bị hấp thụ là $(\omega/2)\chi''|\tilde F|^2$.
- Khép đường đi quanh một chỗ vòng tránh bên dưới một $\omega$ thực cho các hệ thức Kramers-Kronig: $\chi'$ và $\chi''$ là các tích phân giá trị chính của nhau, và $n - 1 = (2/\pi)\,\mathrm{P}\!\int_0^\infty\omega'\kappa/(\omega'^2 - \omega^2)\,\mathrm{d}\omega'$. Một vạch trong vùng tử ngoại nâng chiết suất trong vùng khả kiến, nhiều hơn về phía xanh lam.
- Một vạch hẹp tác động ở xa nó chỉ qua cường độ $S = \int\omega'\chi''\,\mathrm{d}\omega'$ của nó, và quy tắc tổng $\int_0^\infty\omega'\chi''\,\mathrm{d}\omega' = (\pi/2)\omega_\mathrm{p}^2$ cố định tổng cường độ theo số điện tích, bất kể sự tắt dần.
- Từ $\kappa$ đo được của nước, hệ thức trực tiếp cho $n = 1{,}3791$ tại \qty{0.590}{\mu m} so với giá trị đo $1{,}3336$; hệ thức có trừ tại \qty{1.000}{\mu m} cho $1{,}3303$, sai lệch trong khoảng $0{,}25\,\%$, và vùng tử ngoại xa, nơi bảng kém chắc chắn nhất, có trọng số nhỏ hơn nhiều trong nó.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $C$ | một đường đi trong mặt phẳng phức | @sec:ctr-paths |
| $\oint$ | một tích phân một vòng quanh một đường đi khép kín, ngược chiều kim đồng hồ | @sec:ctr-paths |
| $z_0$ | một điểm bên trong một đường đi khép kín | @sec:ctr-cauchy-formula |
| $f^{(n)}$ | đạo hàm cấp $n$ | @sec:ctr-cauchy-formula |
| $a_n$ | hệ số của $(z - z_0)^n$ trong một chuỗi Laurent | @sec:ctr-laurent |
| $p$ | cấp của một cực điểm | @sec:ctr-laurent |
| $\operatorname{Res}_{z_0} f$ | thặng dư của $f$ tại $z_0$ | @sec:ctr-laurent |
| $R$ | bán kính của nửa đường tròn khép đường đi | @sec:ctr-residues |
| $C_R$ | nửa đường tròn khép đường đi | @sec:ctr-residues |
| $\chi(\omega)$ | hàm đáp ứng, $\chi' - i\chi''$ | @sec:ctr-response |
| $\chi'$, $\chi''$ | phần cùng pha và phần hấp thụ của $\chi$ | @sec:ctr-response |
| $G(t)$ | sự đáp lại với một cú hích có xung lượng đơn vị | @sec:ctr-response |
| $J$ | xung lượng của một cú hích | @sec:ctr-response |
| $\omega_\mathrm{d}$ | $\sqrt{\omega_0^2 - \gamma^2}$, phần thực của một cực điểm | @sec:ctr-response |
| $\bar P$ | công suất trung bình bị hấp thụ | @sec:ctr-kramers-kronig |
| $n$, $\kappa$ | chiết suất và hệ số tắt | @sec:ctr-kramers-kronig |
| $\mathrm{P}\!\int$ | giá trị chính của một tích phân | @sec:ctr-kramers-kronig |
| $S$ | cường độ của một vạch | @sec:ctr-kramers-kronig |
| $\omega_\mathrm{p}$ | tần số plasma, do số điện tích quyết định | @sec:ctr-kramers-kronig |
| $\tilde\nu$ | số sóng $1/\lambda$ | @sec:ctr-water-lab |
| $N_\mathrm{e}$ | số electron trong một đơn vị thể tích | @sec:ctr-water-lab |
