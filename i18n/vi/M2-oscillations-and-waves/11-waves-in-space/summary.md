---
title: Tóm tắt
source: content/M2-oscillations-and-waves/11-waves-in-space/summary.md
source_hash: "3c0949ff"
translator: agent:m1ch13
reviewed_by: ""
---

- Màng. Một màng căng có khối lượng trên một đơn vị diện tích $\sigma$ và lực căng trên một đơn vị chiều dài $S$ tuân theo $\sigma\,\partial^2 z/\partial t^2 = S\nabla^2 z$ (@eq:wsp-membrane). Sóng trên màng chuyển động với tốc độ $v = \sqrt{S/\sigma}$ (@eq:wsp-membrane-speed). Toán tử Laplace $\nabla^2$ thay cho đạo hàm bậc hai của dây.
- Màng chữ nhật. Phép tách biến cho các mode $z_{mn} = A\sin(m\pi x/L_x)\sin(n\pi y/L_y)\cos\omega_{mn}t$ (@eq:wsp-rect-modes), với $f_{mn} = (v/2)\sqrt{(m/L_x)^2 + (n/L_y)^2}$ (@eq:wsp-rect-frequencies). Các đường nút là những đường thẳng song song với các cạnh. Một màng $\qty{0.40}{m}$ nhân $\qty{0.30}{m}$ căng ở $\qty{2000}{N/m}$ có mode thấp nhất ở $\qty{157}{Hz}$, và các mode tiếp theo không phải là bội nguyên của nó.
- Màng vuông. Các mode $(m, n)$ và $(n, m)$ của một màng vuông có cùng tần số. Mọi tổ hợp của hai mode đó cũng là một mode, với các đường nút riêng: tổng và hiệu của (2, 1) và (1, 2) có hai đường chéo làm đường nút (@sec:wsp-square). Vì vậy cách gõ vào màng vuông quyết định hình nút của nó, và một tấm Chladni cho thấy các đường chéo và các đường cong.
- Trống. Trên một hình tròn bán kính $R$, các mode là $J_m(j_{mn}r/R)\cos(m\theta)\cos\omega_{mn}t$, với $f_{mn} = j_{mn}v/(2\pi R)$ (@eq:wsp-drum-frequencies) và $j_{mn}$ là các nghiệm của hàm Bessel lấy từ bảng. Mode $(m, n)$ có $m$ đường kính nút và $n$ đường tròn nút, tính cả vành. Một mặt trống đường kính $\qty{0.30}{m}$ căng ở $\qty{2000}{N/m}$ với $\sigma = \qty{0.35}{kg/m^2}$ có mode thấp nhất ở $\qty{193}{Hz}$.
- Không có họa âm. Mode thứ hai của trống ở $j_{11}/j_{01} = 1{,}593$ lần mode thấp nhất, không phải 2 lần. Các mode của trống không phải là bội nguyên của mode thấp nhất, nên một cái trống thường không có cao độ rõ. Mặt trống có miếng đắp của tabla và không khí của trống định âm dời các mode đến gần một dãy họa âm.
- Sóng phẳng. Trong không gian, phương trình sóng là $\partial^2\psi/\partial t^2 = v^2\nabla^2\psi$ (@eq:wsp-wave-3d). Một sóng phẳng $A\cos(\omega t - \mathbf{k}\cdot\mathbf{r})$ (@eq:wsp-plane-wave) có các mặt sóng phẳng vuông góc với vectơ sóng $\mathbf{k}$, và $\omega = v|\mathbf{k}|$.
- Sóng cầu. Sóng từ một nguồn nhỏ giống nhau theo mọi hướng là $\psi = f(r - vt)/r$ (@eq:wsp-spherical-wave), ở xa nguồn. Hình dạng của nó đi ra ngoài mà không đổi, và biên độ của nó giảm theo $1/r$. Ở xa nguồn, một mảnh nhỏ của nó trông giống một sóng phẳng.
- Định luật nghịch đảo bình phương. Cùng một công suất đi qua mỗi mặt cầu quanh một nguồn nhỏ, nên $I = P/(4\pi r^2)$ (@eq:wsp-inverse-square). Một loa $\qty{1.00}{W}$ cho $\qty{0.0796}{W/m^2}$ ở $\qty{1.00}{m}$ và nhỏ hơn 100 lần ở $\qty{10.0}{m}$. Cường độ giảm theo $1/r^2$ và biên độ giảm theo $1/r$. Định luật không đúng gần một nguồn lớn, gần tường và mặt đất, và ở xa với tần số cao, nơi không khí hấp thụ âm.
- Hiệu ứng Doppler. Với các tốc độ đo so với không khí, và mỗi tốc độ dương khi hướng về phía bên kia, người quan sát đo được $f' = f(v + v_\mathrm{obs})/(v - v_\mathrm{src})$ (@eq:wsp-doppler). Nguồn chuyển động làm đổi bước sóng trong không khí; người quan sát chuyển động gặp các đỉnh sóng thường hơn. Vì vậy hai độ dịch khác nhau ở cùng một tốc độ. Còi $\qty{400}{Hz}$ trên một ô tô chạy $\qty{30}{m/s}$ nghe thành $\qty{438.3}{Hz}$ khi xe đến và $\qty{367.8}{Hz}$ khi xe đi.
- Ô tô chạy ngang qua. Chỉ phần vận tốc dọc theo đường ngắm mới có tác dụng (@eq:wsp-doppler-angle). Cao độ gần như không đổi khi xe đến và khi xe đi, và nó giảm trong lúc xe chạy ngang qua. Độ dịch phụ thuộc vào góc, không phụ thuộc vào khoảng cách.
- Nón Mach. Một nguồn nhanh hơn sóng của chính nó kéo theo một hình nón có nửa góc $\theta_\mathrm{M}$ với $\sin\theta_\mathrm{M} = v/v_\mathrm{src}$ (@eq:wsp-mach-angle). Ở Mach 2 nửa góc là $\qty{30.0}{°}$. Người nghe nghe tiếng nổ siêu thanh khi hình nón đi qua, trong suốt thời gian máy bay bay nhanh hơn âm.
- Thực hành. Một điện thoại chuyển động trên một đường tròn quanh bạn được một điện thoại ở ngoài đường tròn nghe ở $f'_\mathrm{max} = fv/(v - u)$ và $f'_\mathrm{min} = fv/(v + u)$, nên $u = v(f'_\mathrm{max} - f'_\mathrm{min})/(f'_\mathrm{max} + f'_\mathrm{min})$ (@eq:wsp-lab-speed). Trong số đọc mô phỏng, tốc độ này khớp với $2\pi r/T$ trong phạm vi 3 phần trăm ở mỗi lần đo, và nó chính xác hơn năm lần.

| Kí hiệu | Ý nghĩa | Đơn vị | Mục |
| --- | --- | --- | --- |
| $\sigma$ | khối lượng trên một đơn vị diện tích của màng | kg/m² | @sec:wsp-membrane-forces |
| $S$ | lực căng trên một đơn vị chiều dài của màng | N/m | @sec:wsp-membrane-forces |
| $\nabla^2$ | toán tử Laplace, tổng các đạo hàm bậc hai theo mọi hướng | 1/m² | @sec:wsp-membrane-forces |
| $L_x$, $L_y$ | các cạnh của màng chữ nhật | m | @sec:wsp-rect |
| $(m, n)$ | các số của một mode | | @sec:wsp-rect |
| $R$ | bán kính của màng tròn | m | @sec:wsp-circle |
| $j_{mn}$ | nghiệm thứ $n$ của hàm Bessel $J_m$ | | @sec:wsp-circle |
| $\mathbf{k}$ | vectơ sóng, $k\hat{\mathbf{n}}$ | rad/m | @sec:wsp-plane-waves |
| $r$ | khoảng cách tới một nguồn điểm | m | @sec:wsp-spherical-waves |
| $I$ | cường độ, công suất trên một đơn vị diện tích | W/m² | @sec:wsp-energy-spheres |
| $\alpha$ | hệ số hấp thụ âm của không khí | 1/m | @sec:wsp-inverse-square-limits |
| $v_\mathrm{src}$, $v_\mathrm{obs}$ | tốc độ của nguồn và của người quan sát so với không khí, dương khi hướng về phía bên kia | m/s | @sec:wsp-both-moving |
| $f'$ | tần số mà người quan sát đo được | Hz | @sec:wsp-both-moving |
| $\theta_\mathrm{M}$ | nửa góc của nón Mach | ° | @sec:wsp-shock-cone |
| $f'_\mathrm{max}$, $f'_\mathrm{min}$ | tần số lớn nhất và nhỏ nhất nghe được từ điện thoại trên sợi dây | Hz | @lab:wsp-doppler-swing |
| $u_\mathrm{D}$, $u_\mathrm{circ}$ | tốc độ của điện thoại suy ra từ độ dịch và từ $2\pi r/T$ | m/s | @lab:wsp-doppler-swing |
