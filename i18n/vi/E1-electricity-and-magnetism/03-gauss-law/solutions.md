---
title: Lời giải
source: content/E1-electricity-and-magnetism/03-gauss-law/solutions.md
source_hash: "c9cea845"
translator: agent:e1ch03
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:gau-ready
1. $4\pi r^2$. Nó tăng gấp 4 lần.
2. $E = kq/r^2 = \qty{899}{N/C}$, hướng ra xa điện tích.
3. $\mathbf{E}\cdot\hat{\mathbf{n}} = E\cos 60° = \qty{100}{N/C}$.
4. Nó yếu hơn nhiều. Hai điện trường gần như triệt tiêu nhau, và phần còn lại giảm theo $1/r^3$, đó là điện trường của một lưỡng cực.
5. $\int_0^{2\pi}\int_0^{\pi} r^2\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\phi = 2\pi \times 2 \times r^2 = 4\pi r^2$.
:::

::: answer chk:gau-flux
1. Pháp tuyến hợp với điện trường góc $60°$, nên thông lượng là $\qty{0.50}{m^2} \times \qty{300}{N/C} \times \cos 60° = \qty{75}{N m^2/C}$.
2. Thông lượng đổi dấu. Độ lớn của nó giữ nguyên.
3. Mỗi đường sức đi vào mặt kín lại đi ra khỏi nó, nên thông lượng đi vào và thông lượng đi ra triệt tiêu nhau. Viết bằng kí hiệu, $\oint \mathbf{E}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = \mathbf{E}\cdot\oint \hat{\mathbf{n}}\,\mathrm{d}A$, và tổng các vectơ diện tích của một mặt kín bằng không.
:::

::: answer chk:gau-law
1. Điện tích được bao là \qty{-2.0}{nC}, nên thông lượng là $q_\text{enc}/\varepsilon_0 = \qty{-226}{N m^2/C}$. Điện tích ở bên ngoài không góp thêm gì.
2. Không phải lúc nào cũng vậy. Một mặt kín trong một điện trường đều có thông lượng bằng không, nhưng điện trường trên nó khác không. Một mặt cầu bao quanh một lưỡng cực là một ví dụ khác.
3. Không. Cả hai mặt bao cùng một điện tích, nên cả hai có thông lượng $q/\varepsilon_0$.
4. Thông lượng của một điện tích điểm qua một mặt cầu sẽ là $E \times 4\pi r^2 \propto 1/r$, nên nó sẽ phụ thuộc vào kích thước của mặt cầu. Thông lượng của một điện tích ở ngoài một mặt kín cũng sẽ không triệt tiêu.
:::

::: answer chk:gau-symmetry
1. Bằng không tại $R/2$. Tại $2R$ điện trường là $kQ/(2R)^2 = kQ/(4R^2)$, hướng ra xa tâm nếu $Q > 0$.
2. Thông lượng của một đường thẳng đi qua mặt bên của một hình trụ, có diện tích tăng theo $r$, nên $E \propto 1/r$. Thông lượng của một mặt phẳng đi qua hai đáy của một hộp dẹt, có diện tích không đổi theo khoảng cách, nên $E$ không đổi. Trong hình ảnh đường sức, các đường sức từ một đường thẳng chỉ toả ra theo một chiều, còn các đường sức từ một mặt phẳng không toả ra.
3. Không. Hình lập phương không có tính đối xứng nào cố định hướng của $\mathbf{E}$ và làm cho độ lớn của nó không đổi trên một mặt kín. Định luật vẫn đúng, nhưng nó không cho $E$.
4. Gần đỉnh của lõi, ở khoảng $0{,}55R_\oplus$. Ở đó mô hình Trái Đất đồng nhất cho khoảng $0{,}55\,g_0$, còn Trái Đất có lõi đặc cho khoảng $1{,}09\,g_0$.
:::

::: answer chk:gau-conductors
1. Trên mặt ngoài của nó, trải đều. Điện trường tại tâm của nó bằng không.
2. $\sigma = -\varepsilon_0 E = \qty{-4.43e-9}{C/m^2}$, khoảng \qty{-4.4}{nC/m^2}. Điện tích âm, vì điện trường hướng vào mặt.
3. Mặt trong mang \qty{-2}{nC} và mặt ngoài mang \qty{+2}{nC}.
4. Giữa các dây không có kim loại. Các điện tích trên dây làm điện trường bằng không trong dây, nhưng chúng không thể triệt tiêu nó tại mọi điểm của các khe, nên một phần điện trường đi vào qua các khe.
:::

::: answer chk:gau-divergence
1. $\nabla\cdot\mathbf{E} = \alpha = \qty{3.0}{N/(C m)}$, và $\rho = \varepsilon_0\alpha = \qty{2.66e-11}{C/m^3}$.
2. Không. Một điện trường đều có divergence bằng không ở mọi nơi. Điện trường của một điện tích ở ngoài miền cũng vậy.
3. Các mũi tên ngắn dần về bên phải. Thông lượng ra qua mặt phải của hộp ít hơn thông lượng vào qua mặt trái.
4. $\nabla\cdot\mathbf{E} = (1/r^2)\,\mathrm{d}(br)/\mathrm{d}r = b/r^2$, nên $\rho = \varepsilon_0 b/r^2$.
:::

::: answer chk:gau-ice-pail-lab
1. Cơ thể bạn là một vật dẫn. Một lần chạm để điện tích chạy giữa hộp thiếc và bạn, nên điện tích của hộp không còn bằng không, và lá không còn cho thấy điện tích của ống hút.
2. Điện tích trên thành ngoài không phụ thuộc vào vị trí của ống hút bên trong, như định luật Gauss dự đoán.
3. Điện tích của ống hút trải trên \qty{4}{cm} cuối của nó, nên đầu trên của phần tích điện ở trên đầu ống \qty{4}{cm}. Đầu đó cũng phải ở sâu bên trong.
:::

## Bài tập

::: answer exr:gau-window
\qty{24.6}{N m^2/C}. Lớn nhất, \qty{30.0}{N m^2/C}, ở \qty{0}{°}; bằng không ở \qty{90}{°}.
:::

::: solution exr:gau-window
Diện tích là $A = \qty{0.50}{m} \times \qty{0.40}{m} = \qty{0.20}{m^2}$. Theo @eq:gau-flux-flat, $\Phi_E = EA\cos\theta = \qty{150}{N/C} \times \qty{0.20}{m^2} \times \cos 35° = \qty{24.6}{N m^2/C}$. Thông lượng lớn nhất, $EA = \qty{30.0}{N m^2/C}$, khi pháp tuyến dọc theo điện trường, và bằng không khi điện trường chạy dọc theo ô cửa, ở \qty{90}{°}.
:::

::: answer exr:gau-sphere-inward
Thông lượng là \qty{-1.57e3}{N m^2/C}, và điện tích bên trong là \qty{-13.9}{nC}.
:::

::: solution exr:gau-sphere-inward
Điện trường hướng theo $-\hat{\mathbf{n}}$ với độ lớn không đổi, nên $\Phi_E = -E \times 4\pi r^2 = -\qty{2.0e3}{N/C} \times 4\pi \times (\qty{0.25}{m})^2 = \qty{-1.57e3}{N m^2/C}$. Định luật Gauss cho $q_\text{enc} = \varepsilon_0\Phi_E = \qty{-1.39e-8}{C}$, khoảng \qty{-13.9}{nC}.
:::

::: answer exr:gau-count-lines
Một điện tích tổng \qty{2.0}{nC}. Có: chẳng hạn \qty{3.0}{nC} và \qty{-1.0}{nC} cùng nhau.
:::

::: solution exr:gau-count-lines
Số đường sức đi ra tính cả dấu là $30 - 6 = 24$. Với 12 đường cho mỗi nanoculông, điện tích được bao là $24/12 = 2{,}0$ nanoculông. Phép đếm chỉ cho điện tích tổng. Các điện tích \qty{3.0}{nC} và \qty{-1.0}{nC} cho cùng số đường: 36 đường bắt đầu trên điện tích dương, 12 đường trong số đó kết thúc trên điện tích âm ở bên trong, và 24 đường đi ra.
:::

::: answer exr:gau-can
Hai đáy: \qty{-9.42}{N m^2/C} ở đáy điện trường đi vào và \qty{+9.42}{N m^2/C} ở đáy điện trường đi ra. Mặt bên: bằng không. Tổng: bằng không.
:::

::: solution exr:gau-can
Mỗi đáy có diện tích $\pi r^2 = \qty{3.14e-2}{m^2}$. Ở đáy điện trường đi vào, pháp tuyến hướng ra ngược chiều điện trường, và thông lượng là $-E\pi r^2 = \qty{-9.42}{N m^2/C}$. Ở đáy kia nó là $+\qty{9.42}{N m^2/C}$. Trên mặt bên cong, điện trường chạy dọc theo mặt, nên $\mathbf{E}\cdot\hat{\mathbf{n}} = 0$. Tổng bằng không, như với mọi mặt kín trong một điện trường đều.
:::

::: answer exr:gau-off-centre
Thông lượng không đổi. Điện trường trên mặt cầu thay đổi. Không, một mình định luật Gauss không cho điện trường đó.
:::

::: solution exr:gau-off-centre
Thông lượng chỉ phụ thuộc vào điện tích được bao, nên nó vẫn là $q/\varepsilon_0$. Điện trường trên mặt cầu bây giờ mạnh hơn ở phía gần điện tích và yếu hơn ở phía xa, và nó không dọc theo pháp tuyến. Vì $E$ thay đổi từ điểm này sang điểm khác trên mặt cầu, ta không thể đưa nó ra ngoài tích phân, và định luật chỉ cho thông lượng tổng, không cho $E$ tại từng điểm. Định luật Coulomb cho điện trường.
:::

::: answer exr:gau-metal-sphere
Trên mặt ngoài. $\sigma = \qty{1.06e-7}{C/m^2}$, $E = \qty{1.20e4}{N/C}$ ngay bên ngoài, và bằng không tại tâm.
:::

::: solution exr:gau-metal-sphere
Điện tích của một vật dẫn nằm trên mặt ngoài của nó (@der:gau-conductor-charge). Khi không có điện tích nào khác ở gần, quả cầu đối xứng, nên điện tích trải đều: $\sigma = Q/(4\pi R^2) = \qty{30e-9}{C}/(4\pi \times \qty{0.0225}{m^2}) = \qty{1.06e-7}{C/m^2}$. Theo @eq:gau-conductor-surface, $E = \sigma/\varepsilon_0 = \qty{1.20e4}{N/C}$, hướng ra xa quả cầu. Đây là điện trường $kQ/R^2$ của một điện tích điểm ở tâm, đúng như phải thế. Tại tâm, và tại mọi điểm trong kim loại, điện trường bằng không.
:::

::: answer exr:gau-shell-cavity
(a) \qty{-5.0}{nC} trên mặt trong và \qty{+5.0}{nC} trên mặt ngoài. (b) \qty{180}{N/C}, hướng ra xa $O$. (c) Không.
:::

::: solution exr:gau-shell-cavity
(a) Một mặt cầu Gauss trong kim loại của vỏ có thông lượng bằng không, nên nó bao điện tích bằng không: mặt trong mang $-q = \qty{-5.0}{nC}$. Vỏ có điện tích tổng bằng không, nên mặt ngoài mang $+q = \qty{+5.0}{nC}$. (b) Điện tích trên mặt ngoài trải đều, vì $q$ và điện tích ở mặt trong cùng nhau không cho điện trường nào trong kim loại hay bên ngoài. Một mặt cầu Gauss bán kính $r = \qty{0.50}{m}$ bao $q - q + q = q$, nên $E = kq/r^2 = \qty{8.99e9}{N m^2/C^2} \times \qty{5.0e-9}{C}/(\qty{0.50}{m})^2 = \qty{180}{N/C}$. (c) Không. Khi $q$ di chuyển, chỉ điện tích trên mặt trong thay đổi (@sec:gau-conductors).
:::

::: answer exr:gau-div-plane
$\nabla\cdot\mathbf{E} = \qty{2.0e3}{N/(C m)}$ và $\rho = \qty{1.77e-8}{C/m^3}$, như nhau tại mọi điểm. Có, tại gốc toạ độ có điện tích.
:::

::: solution exr:gau-div-plane
Theo @eq:gau-div-cartesian, $\nabla\cdot\mathbf{E} = \alpha + \beta = \qty{3.0e3}{N/(C m)} - \qty{1.0e3}{N/(C m)} = \qty{2.0e3}{N/(C m)}$, như nhau tại mọi điểm. Theo @eq:gau-differential, $\rho = \varepsilon_0(\alpha + \beta) = \qty{1.77e-8}{C/m^3}$. Điện tích trên một đơn vị thể tích không phụ thuộc vào điện trường tại một điểm, mà vào cách điện trường thay đổi gần điểm đó. Tại gốc toạ độ điện trường bằng không, và điện tích trên một đơn vị thể tích bằng như ở mọi nơi khác.
:::

::: answer exr:gau-edge-charge
Thông lượng tổng là $q/(4\varepsilon_0)$. Hai mặt chứa cạnh đó có thông lượng bằng không.
:::

::: solution exr:gau-edge-charge
Bốn hình lập phương bằng nhau có chung cạnh đó, @fig:gau-exr-edge-charge. Gộp lại, chúng tạo thành một hộp bao điện tích, nên thông lượng ra khỏi hộp là $q/\varepsilon_0$. Bốn hình lập phương được đặt giống nhau quanh điện tích, nên mỗi hình nhận một phần tư thông lượng, $q/(4\varepsilon_0)$. Hai mặt chứa cạnh đó cũng chứa điện tích. Điện trường của điện tích hướng dọc theo mỗi đường thẳng đi ra từ điện tích, nên trên các mặt này nó nằm trong mặt, và $\mathbf{E}\cdot\hat{\mathbf{n}} = 0$.
:::

::: answer exr:gau-rho-r
(a) $Q = \pi\rho_0 R^3$. (c) $Q = \qty{6.28}{nC}$; $E = \qty{1.41e3}{N/C}$ tại $R/2$ và \qty{5.65e3}{N/C} tại bề mặt.
:::

::: solution exr:gau-rho-r
(a) Một lớp vỏ mỏng ở bán kính $r$ chứa điện tích $\rho\,4\pi r^2\,\mathrm{d}r$. Vậy $Q = \int_0^R \rho_0 (r/R)\,4\pi r^2\,\mathrm{d}r = 4\pi\rho_0 R^4/(4R) = \pi\rho_0 R^3$. (b) Cũng tích phân đó đến $r < R$ cho $q_\text{enc} = \pi\rho_0 r^4/R = Q r^4/R^4$. Tính đối xứng là đối xứng cầu, nên trên một mặt cầu bán kính $r$ điện trường hướng theo bán kính và không đổi, và $E \times 4\pi r^2 = q_\text{enc}/\varepsilon_0$. Vậy $E = Q r^4/(4\pi\varepsilon_0 R^4 r^2) = kQr^2/R^4$. Bên ngoài, $q_\text{enc} = Q$ và $E = kQ/r^2$. Tại $r = R$ cả hai cho $kQ/R^2$. (c) $Q = \pi \times \qty{2.0e-6}{C/m^3} \times (\qty{0.10}{m})^3 = \qty{6.28e-9}{C}$. Tại $r = R/2$, $E = kQ/(4R^2) = \qty{1.41e3}{N/C}$; tại bề mặt, $E = kQ/R^2 = \qty{5.65e3}{N/C}$.
:::

::: answer exr:gau-thick-shell
Tại $P_1$ bằng không; tại $P_2$ \qty{1.90e3}{N/C}; tại $P_3$ \qty{1.40e3}{N/C}, cả hai hướng ra xa tâm.
:::

::: solution exr:gau-thick-shell
Dùng các mặt cầu đi qua mỗi điểm. Mặt cầu qua $P_1$ không bao điện tích nào, nên $E = 0$. Điện tích lấp đều thể tích giữa $a$ và $b$, nên mặt cầu qua $P_2$ bao phần $(r^3 - a^3)/(b^3 - a^3) = (3{,}375 - 1)/(8 - 1) = 0{,}339$ của $Q$, tức là \qty{4.75}{nC}. Khi đó $E = kq_\text{enc}/r^2 = \qty{1.90e3}{N/C}$, từ $8{,}99 \times 10^9 \times 4{,}75 \times 10^{-9}/0{,}15^2$ tính bằng N/C. Mặt cầu qua $P_3$ bao toàn bộ $Q$, và $E = kQ/r^2 = \qty{1.40e3}{N/C}$.
:::

::: answer exr:gau-two-sheets
I: \qty{113}{N/C} hướng sang trái. II: \qty{226}{N/C} hướng sang phải. III: \qty{113}{N/C} hướng sang phải.
:::

::: solution exr:gau-two-sheets
Theo @eq:gau-plane, tấm 1 tạo ra một điện trường có độ lớn $\sigma_1/(2\varepsilon_0) = \qty{169}{N/C}$ hướng ra xa nó ở cả hai phía. Tấm 2 tạo ra $|\sigma_2|/(2\varepsilon_0) = \qty{56.5}{N/C}$ hướng về phía nó ở cả hai phía. Trong miền I, tấm 1 đẩy sang trái và tấm 2 kéo sang phải: $169 - 56{,}5 = 113$ N/C hướng sang trái. Trong miền II cả hai hướng sang phải: $169 + 56{,}5 = 226$ N/C. Trong miền III tấm 1 hướng sang phải và tấm 2 hướng sang trái: \qty{113}{N/C} hướng sang phải. Ở xa cả hai tấm, điện trường là điện trường của một tấm với $\sigma_1 + \sigma_2 = \qty{2.0}{nC/m^2}$, đúng như phải thế.
:::

::: answer exr:gau-wire-breakdown
Khoảng \qty{1.7e-7}{C/m}, tức \qty{0.17}{µC/m}.
:::

::: solution exr:gau-wire-breakdown
Điện trường ở bề mặt dây là $\lambda/(2\pi\varepsilon_0 r)$, @eq:gau-line. Cho nó bằng điện trường đánh thủng: $\lambda = 2\pi\varepsilon_0 r E = 2\pi \times \const{epsilon_0} \times \qty{1.0e-3}{m} \times \qty{3e6}{N/C} = \qty{1.7e-7}{C/m}$. Với một điện tích trên một đơn vị chiều dài cho trước, điện trường ở bề mặt giảm theo $1/r$, nên một dây dày có điện trường yếu hơn ở bề mặt. Một dây dày, hoặc một bó dây hoạt động như một dây dày, giữ điện trường dưới giá trị mà tại đó không khí bắt đầu dẫn điện và đường dây mất năng lượng.
:::

::: answer exr:gau-linear-field
Thông lượng là \qty{2.0}{N m^2/C}, và điện tích bên trong là \qty{1.77e-11}{C}. Nó phân bố đều, với \qty{1.77e-8}{C/m^3}.
:::

::: solution exr:gau-linear-field
Điện trường hướng theo $x$, nên chỉ hai mặt vuông góc với $x$ có thông lượng. Trên mặt ở $x = 0$ điện trường bằng không. Trên mặt ở $x = a$ nó bằng $E_1$, dọc theo pháp tuyến, nên $\Phi_E = E_1 a^2 = \qty{2.0}{N m^2/C}$. Điện tích bên trong là $\varepsilon_0\Phi_E = \qty{1.77e-11}{C}$. Dời hình lập phương đến $x_0 < x < x_0 + a$: thông lượng lại là $E_1 \frac{x_0 + a}{a} a^2 - E_1 \frac{x_0}{a} a^2 = E_1 a^2$. Mọi hình lập phương cùng kích thước chứa cùng một điện tích, nên điện tích phân bố đều, với mật độ $\varepsilon_0 E_1 a^2/a^3 = \varepsilon_0 E_1/a = \qty{1.77e-8}{C/m^3}$.
:::

::: answer exr:gau-carnegie-day
Lúc 3 giờ: $\sigma = \qty{0.986}{nC/m^2}$ và \qty{5.03e5}{C}. Lúc 19 giờ: $\sigma = \qty{1.38}{nC/m^2}$ và \qty{7.05e5}{C}. Điện tích thay đổi khoảng \qty{2.0e5}{C}, tức 40 phần trăm.
:::

::: solution exr:gau-carnegie-day
Như ở @est:gau-earth-charge, $\sigma = \varepsilon_0 E$ và $Q = 4\pi\varepsilon_0 R^2 E$, với $R = \const[3]{R_E_mean}$. Với \qty{111.4}{V/m} các công thức này cho \qty{0.986}{nC/m^2} và \qty{5.03e5}{C}. Với \qty{156.1}{V/m} chúng cho \qty{1.38}{nC/m^2} và \qty{7.05e5}{C}. Hiệu là \qty{2.0e5}{C}, và tỉ số của hai điện trường là 1,40. Cả hai điện tích đều âm. Một nguyên nhân tại chỗ, như Mặt Trời hay thời tiết phía trên một con tàu, sẽ theo giờ địa phương. Một đường cong đạt đỉnh vào cùng một lúc ở mọi nơi cần một nguyên nhân tác động lên toàn bộ Trái Đất cùng một lúc: điện tích của cả Trái Đất, do các cơn dông trên toàn thế giới duy trì.
:::

::: answer exr:gau-div-rho-r
(a) $\rho = 4\varepsilon_0 E_R\,r/R^2$, tăng tỉ lệ với $r$, như ở @exr:gau-rho-r. (b) $\rho = \qty{3.54e-6}{C/m^3}$ tại mặt ngoài, và $Q = \qty{1.11e-8}{C}$.
:::

::: solution exr:gau-div-rho-r
(a) $r^2 E_r = E_R r^4/R^2$, có đạo hàm là $4E_R r^3/R^2$. Chia cho $r^2$: $\nabla\cdot\mathbf{E} = 4E_R r/R^2$, nên $\rho = 4\varepsilon_0 E_R r/R^2$. Đây là mật độ $\rho_0 r/R$ của @exr:gau-rho-r với $\rho_0 = 4\varepsilon_0 E_R/R$; ở đó định luật Gauss cho điện trường $\propto r^2$ từ mật độ, còn ở đây divergence cho lại mật độ từ điện trường. (b) Tại $r = R$, $\rho = 4\varepsilon_0 E_R/R = 4 \times \const{epsilon_0} \times \qty{1.0e4}{N/C}/\qty{0.10}{m} = \qty{3.54e-6}{C/m^3}$. Định luật Gauss trên mặt cầu bán kính $R$ cho $Q = 4\pi\varepsilon_0 R^2 E_R = \qty{1.11e-8}{C}$. Tích phân của $\rho$ trên quả cầu, $\int_0^R 4\varepsilon_0 E_R (r/R^2)\,4\pi r^2\,\mathrm{d}r$, cho cùng giá trị đó.
:::

::: answer exr:gau-sphere-breakdown
(a) Trên \qty{1.0e6}{N/C}. (b) $\sigma_\text{max} = \qty{1.33e-5}{C/m^2}$ và $Q_+ = \qty{1.67e-6}{C}$.
:::

::: solution exr:gau-sphere-breakdown
(a) Điện trường ở mặt lớn nhất ở phía trước quả cầu, nơi nó bằng $3E_0$. Tia lửa bắt đầu khi $3E_0$ đạt \qty{3.0e6}{N/C}, tại $E_0 = \qty{1.0e6}{N/C}$. (b) Như ở @ex:gau-sphere-in-field, $\sigma_\text{max} = 3\varepsilon_0 E_0 = 3 \times \const{epsilon_0} \times \qty{5.0e5}{N/C} = \qty{1.33e-5}{C/m^2}$, và $Q_+ = 3\pi\varepsilon_0 E_0 R^2 = \qty{1.67e-6}{C}$, khoảng \qty{1.7}{µC}. Điện trường ở phía trước là $3E_0 = \qty{1.5e6}{N/C}$, bằng một nửa điện trường đánh thủng.
:::

::: answer exr:gau-pail-lab
(a) Khoảng \qty{4.5}{cm} với một quả cầu nhỏ và khoảng \qty{7}{cm} với ống hút. (b) Điện tích của ống hút trải trên \qty{4}{cm} phía trên đầu ống. (c) Chẳng hạn, góc của lá chỉ đọc được đến khoảng $2°$, và vài phần trăm điện tích cuối cùng làm nó dịch chuyển ít hơn thế.
:::

::: solution exr:gau-pail-lab
(a) Đọc độ sâu mà tại đó mỗi đường cong của @fig:gau-lab-pail (b) đạt 0,99: khoảng \qty{4.5}{cm} với đường nét đứt (một điện tích ở đầu ống) và khoảng \qty{7}{cm} với ống hút. (b) Các lần đo của bạn nên cho thấy lá ở cùng một góc, trong phạm vi sai số đọc của bạn, từ độ sâu khoảng \qty{7}{cm} đến đáy. Điện tích của ống hút trải trên \qty{4}{cm} cuối của nó, nên khi đầu ống ở độ sâu $d$, một phần điện tích chỉ ở độ sâu $d - \qty{4}{cm}$. Phần đó cũng phải ở sâu bên trong, nên đầu ống phải xuống sâu hơn khoảng \qty{2}{cm} đến \qty{3}{cm} so với một quả cầu nhỏ. (c) Gần vùng bằng phẳng, điện tích ở mặt ngoài thay đổi vài phần trăm, và lá dịch chuyển ít hơn mức bạn đọc được. Một nguyên nhân khác: nếu bạn cọ xát một đoạn ống hút ngắn hơn, điện tích của nó gần đầu ống hơn, và ống hút gần giống một quả cầu nhỏ hơn. Sự rò điện trong lúc đo cũng làm giảm góc ở các độ sâu lớn và có thể che mất phần tăng cuối cùng.
:::

::: answer exr:gau-mine-gravity
(a) $g$ giảm \qty{6.0e-3}{m/s^2}, còn \qty{9.804}{m/s^2}. (c) $g$ tăng khi bạn đi xuống, khoảng \qty{3.2e-3}{m/s^2} trong \qty{3.9}{km}.
:::

::: hint exr:gau-mine-gravity
(a) Bên trong một Trái Đất đồng nhất, $g = g_0 r/R$, nên độ thay đổi là $g_0 d/R$. (b) Lấy đạo hàm của tích $GM(r) \times r^{-2}$. Khối lượng của một lớp vỏ mỏng là $\mathrm{d}M = 4\pi r^2\rho\,\mathrm{d}r$, và khối lượng riêng trung bình được định nghĩa bởi $M(r) = \frac{4}{3}\pi r^3\bar\rho$. (c) So sánh $\rho$ với $\frac{2}{3}\bar\rho = \qty{3670}{kg/m^3}$. Bạn sẽ tìm được $\mathrm{d}g/\mathrm{d}r$ gần \qty{-8e-7}{s^-2}; độ dốc âm nghĩa là $g$ tăng khi đi xuống. Lõi đặc của @fig:gau-earth-g là cùng hiệu ứng đó ở quy mô lớn.
:::

::: answer exr:gau-disc-cone
(c) $(1 - 1/\sqrt{2})/2 = 0{,}146$ của thông lượng tổng. Khi $d \to 0$ phần này tiến tới một nửa.
:::

::: hint exr:gau-disc-cone
(a) Trên một mặt cầu bán kính 1, vành giữa các góc cực $\theta'$ và $\theta' + \mathrm{d}\theta'$ có bán kính $\sin\theta'$ và bề rộng $\mathrm{d}\theta'$. (b) Mọi đường sức từ điện tích cắt qua đĩa đều nằm trong hình nón, nên thông lượng qua đĩa là thông lượng qua hình nón, $q\Omega/(4\pi\varepsilon_0)$, với $\cos\theta = d/\sqrt{d^2 + a^2}$. (c) Khi điện tích ở gần đĩa, nhìn từ điện tích, đĩa giống một mặt phẳng vô hạn, và mặt phẳng chia không gian thành hai nửa bằng nhau.
:::

::: answer exr:gau-div-point-cart
(a) $\nabla\cdot\mathbf{E} = 0$ với $r \neq 0$. (b) Điện trường không xác định tại gốc toạ độ, nên định lí không đúng cho một miền chứa gốc toạ độ. (c) Bằng không.
:::

::: hint exr:gau-div-point-cart
(a) $\partial r/\partial x = x/r$, nên $\partial(x/r^3)/\partial x = 1/r^3 - 3x^2/r^5$. Cộng ba số hạng và dùng $x^2 + y^2 + z^2 = r^2$. (b) Định lí divergence cần một trường có các đạo hàm liên tục trên cả miền. Hãy coi điện tích điểm là giới hạn của quả cầu nhỏ ở @fig:gau-div-point. (c) Với một miền không chứa gốc toạ độ, định lí đúng, và divergence bằng không trong miền đó.
:::
