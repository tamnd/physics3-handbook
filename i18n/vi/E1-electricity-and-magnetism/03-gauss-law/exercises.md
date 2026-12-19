---
title: Bài tập
source: content/E1-electricity-and-magnetism/03-gauss-law/exercises.md
source_hash: "b28d4e7d"
translator: agent:e1ch03
reviewed_by: ""
---

::: exercise exr:gau-window {level=1 kind=computation}
Một ô cửa kính phẳng kích thước \qty{0.50}{m} nhân \qty{0.40}{m} nằm trong một điện trường đều \qty{150}{N/C}. Pháp tuyến của ô cửa hợp với điện trường một góc \qty{35}{°}. Tìm thông lượng điện trường qua ô cửa. Ở góc nào thì thông lượng lớn nhất, và ở góc nào thì nó bằng không?
:::

::: exercise exr:gau-sphere-inward {level=1 kind=computation}
Trên một mặt cầu bán kính \qty{0.25}{m}, điện trường hướng thẳng vào tâm và có độ lớn \qty{2.0e3}{N/C} tại mọi điểm. Tìm thông lượng qua mặt cầu và điện tích bên trong nó.
:::

::: exercise exr:gau-count-lines {level=1 kind=context}
Bạn vẽ các đường sức điện như ở @fig:gau-lines-count, với 12 đường cho mỗi nanoculông điện tích. Một đường cong kín bao quanh một phần của hình vẽ có 30 đường đi ra và 6 đường đi vào. Bên trong nó có bao nhiêu điện tích? Bên trong nó có thể có một điện tích \qty{-1.0}{nC} cùng với các điện tích dương không?
:::

::: exercise exr:gau-can {level=1 kind=computation}
Một hình trụ kín bán kính \qty{0.10}{m} đặt trong một điện trường đều \qty{300}{N/C}, với trục dọc theo điện trường. Tìm thông lượng qua mỗi đáy và qua mặt bên cong, và thông lượng tổng.
:::

::: exercise exr:gau-off-centre {level=1 kind=context}
Một điện tích điểm ở tâm một mặt cầu, rồi bạn dời nó đến một điểm ở nửa đường từ tâm ra mặt cầu. Thông lượng qua mặt cầu có thay đổi không? Điện trường trên mặt cầu có thay đổi không? Bạn còn tìm được điện trường trên mặt cầu chỉ từ định luật Gauss, không có thông tin nào khác, không?
:::

::: exercise exr:gau-metal-sphere {level=1 kind=computation}
Một quả cầu kim loại bán kính \qty{0.15}{m} mang điện tích \qty{30}{nC}, và không có điện tích nào khác ở gần. Điện tích nằm ở đâu? Tìm điện tích trên một đơn vị diện tích của quả cầu, điện trường ngay bên ngoài mặt của nó và điện trường tại tâm của nó.
:::

::: exercise exr:gau-shell-cavity {level=1 kind=computation}
Một vỏ cầu kim loại có điện tích tổng bằng không, có bán kính trong \qty{0.10}{m} và bán kính ngoài \qty{0.12}{m}. Một điện tích $q = \qty{5.0}{nC}$ treo trong phần rỗng, lệch khỏi tâm $O$, @fig:gau-exr-cavity. (a) Tìm điện tích trên mặt trong và trên mặt ngoài của vỏ. (b) Tìm điện trường tại điểm $P$, cách $O$ một khoảng \qty{0.50}{m}. (c) Điện trường tại $P$ có thay đổi không khi $q$ dời đến một chỗ khác trong phần rỗng?
:::

::: figure fig:gau-exr-cavity {fig=e1-03-exr-cavity width=0.6}
Một điện tích lệch tâm trong một vỏ cầu kim loại rỗng, và một điểm $P$ bên ngoài.
:::

::: exercise exr:gau-div-plane {level=1 kind=computation}
Trong một miền, điện trường là $\mathbf{E} = \alpha x\,\hat{\mathbf{x}} + \beta y\,\hat{\mathbf{y}}$, với $\alpha = \qty{3.0e3}{N/(C m)}$ và $\beta = \qty{-1.0e3}{N/(C m)}$, @fig:gau-exr-div-field. Tìm divergence của điện trường và điện tích trên một đơn vị thể tích. Tại gốc toạ độ điện trường bằng không. Ở đó có điện tích không?
:::

::: figure fig:gau-exr-div-field {fig=e1-03-exr-div-field width=0.5}
Điện trường $\mathbf{E} = \alpha x\,\hat{\mathbf{x}} + \beta y\,\hat{\mathbf{y}}$ trong mặt phẳng $z = 0$.
:::

::: exercise exr:gau-edge-charge {level=2 kind=derivation}
Một điện tích điểm $q$ nằm ở trung điểm của một cạnh của một hình lập phương, @fig:gau-exr-edge-charge. Tìm thông lượng qua toàn bộ mặt của hình lập phương. Thông lượng qua mỗi mặt trong hai mặt chứa cạnh đó là bao nhiêu? Dùng cách làm của @ex:gau-cube-charge.
:::

::: figure fig:gau-exr-edge-charge {fig=e1-03-exr-edge-charge width=0.6}
Một điện tích ở trung điểm một cạnh, chung cho bốn hình lập phương.
:::

::: exercise exr:gau-rho-r {level=2 kind=derivation}
Mật độ điện tích của một quả cầu bán kính $R$ tăng tỉ lệ với khoảng cách đến tâm, $\rho = \rho_0 r/R$. (a) Tìm điện tích tổng $Q$ bằng cách cộng các lớp vỏ mỏng có diện tích $4\pi r^2$ và bề dày $\mathrm{d}r$. (b) Dùng định luật Gauss để chứng tỏ rằng điện trường bên trong là $kQr^2/R^4$, và bên ngoài là $kQ/r^2$, như ở @fig:gau-ball-slab (a). (c) Lấy $\rho_0 = \qty{2.0e-6}{C/m^3}$ và $R = \qty{0.10}{m}$. Tìm $Q$ và điện trường tại $r = R/2$ và tại bề mặt.
:::

::: exercise exr:gau-thick-shell {level=2 kind=computation}
Một vỏ cầu dày có bán kính trong $a = \qty{0.10}{m}$ và bán kính ngoài $b = \qty{0.20}{m}$. Một điện tích $Q = \qty{14}{nC}$ phân bố đều trong chất của vỏ, @fig:gau-exr-thick-shell. Tìm điện trường tại các điểm $P_1$, $P_2$ và $P_3$, ở $r = \qty{0.05}{m}$, \qty{0.15}{m} và \qty{0.30}{m}.
:::

::: figure fig:gau-exr-thick-shell {fig=e1-03-exr-thick-shell width=0.55}
Một vỏ cầu dày tích điện và ba điểm.
:::

::: exercise exr:gau-two-sheets {level=2 kind=computation}
Hai tấm phẳng lớn song song mang $\sigma_1 = \qty{3.0}{nC/m^2}$ và $\sigma_2 = \qty{-1.0}{nC/m^2}$, @fig:gau-exr-two-sheets. Dùng @eq:gau-plane và nguyên lí chồng chất để tìm độ lớn và hướng của điện trường trong các miền I, II và III.
:::

::: figure fig:gau-exr-two-sheets {fig=e1-03-exr-two-sheets width=0.6}
Hai tấm tích điện nhìn từ cạnh.
:::

::: exercise exr:gau-wire-breakdown {level=2 kind=computation}
Không khí bị đánh thủng trong một điện trường khoảng \qty{3e6}{N/C} (Chương 2). Một dây dẫn thẳng dài bán kính \qty{1.0}{mm} ở xa các vật khác. Điện tích trên một đơn vị chiều dài lớn nhất mà dây giữ được trước khi không khí ở bề mặt của nó bị đánh thủng là bao nhiêu? Vì sao dây của các đường dây điện cao thế có đường kính lớn?
:::

::: exercise exr:gau-linear-field {level=2 kind=computation}
Một hình lập phương cạnh $a = \qty{0.10}{m}$ có một mặt nằm trên mặt phẳng $x = 0$. Trong miền của hình lập phương, điện trường là $\mathbf{E} = E_1 (x/a)\,\hat{\mathbf{x}}$, với $E_1 = \qty{200}{N/C}$, @fig:gau-exr-linear-field. Tìm thông lượng qua hình lập phương và điện tích bên trong nó. Điện tích nằm ở một chỗ hay phân bố rải rác? Tìm điện tích trên một đơn vị thể tích.
:::

::: figure fig:gau-exr-linear-field {fig=e1-03-exr-linear-field width=0.6}
Một điện trường tăng dần theo $x$, và một hình lập phương.
:::

::: exercise exr:gau-carnegie-day {level=2 kind=data}
Đọc các giá trị trong Bảng 5 của đường cong Carnegie, @fig:gau-carnegie: giá trị trung bình theo giờ thấp nhất là \qty{111.4}{V/m}, gần 3 giờ UT, và cao nhất là \qty{156.1}{V/m}, gần 19 giờ UT. Tìm điện tích trên một đơn vị diện tích trên mặt biển và điện tích tổng của Trái Đất ở mỗi thời điểm, như ở @est:gau-earth-charge. Điện tích của Trái Đất thay đổi bao nhiêu trong một ngày? Đường cong đạt đỉnh vào cùng một giờ quốc tế ở mọi nơi trên các đại dương. Điều đó cho bạn biết gì về nguyên nhân của nó?
:::

::: exercise exr:gau-div-rho-r {level=2 kind=derivation}
Trong một quả cầu bán kính $R$, điện trường hướng ra xa tâm và có độ lớn $E_r = E_R\,(r/R)^2$, với $r$ đến $R$. (a) Dùng @eq:gau-div-spherical để tìm điện tích trên một đơn vị thể tích $\rho(r)$. So sánh với @exr:gau-rho-r. (b) Lấy $E_R = \qty{1.0e4}{N/C}$ và $R = \qty{0.10}{m}$. Tìm $\rho$ tại mặt ngoài, và điện tích tổng của quả cầu từ định luật Gauss trên một mặt cầu bán kính $R$.
:::

::: exercise exr:gau-sphere-breakdown {level=2 kind=computation}
Một quả cầu kim loại bán kính $R = \qty{0.20}{m}$ có điện tích tổng bằng không được đặt trong một điện trường đều $E_0$, như ở @ex:gau-sphere-in-field. (a) Không khí bị đánh thủng trong một điện trường khoảng \qty{3.0e6}{N/C}. Với $E_0$ lớn hơn giá trị nào thì tia lửa bắt đầu xuất hiện ở quả cầu? (b) Lấy $E_0 = \qty{5.0e5}{N/C}$. Tìm điện tích trên một đơn vị diện tích lớn nhất trên quả cầu, và điện tích trên nửa dương của nó.
:::

::: exercise exr:gau-pail-lab {level=2 kind=data}
Dùng kết quả của bạn trong @lab:gau-ice-pail và dự đoán của @fig:gau-lab-pail (b). (a) Dùng dự đoán cho một quả cầu nhỏ tích điện và cho ống hút đã cọ xát. Ở độ sâu nào dưới miệng thì điện tích ở mặt ngoài hộp thiếc đạt 99 phần trăm điện tích bên trong? (b) So sánh độ sâu mà tại đó lá ngừng chuyển động trong các lần đo của bạn với các giá trị này. Vì sao ống hút phải xuống sâu hơn quả cầu? (c) Một bạn đọc thấy lá ngừng chuyển động khi đầu ống chỉ ở dưới miệng \qty{3}{cm}. Nêu một lí do trong phép đo có thể giải thích điều này.
:::

::: exercise exr:gau-mine-gravity {level=3 kind=derivation}
(a) Dùng mô hình Trái Đất đồng nhất của @eq:gau-gravity để tìm $g$ giảm bao nhiêu ở đáy một mỏ có độ sâu \qty{3.9}{km}. (b) Trong các mỏ thật, $g$ tăng một chút theo độ sâu. Viết $g(r) = GM(r)/r^2$, với $M(r)$ là khối lượng bên trong $r$, và chứng tỏ rằng $\mathrm{d}g/\mathrm{d}r = 4\pi G(\rho - \tfrac{2}{3}\bar\rho)$, với $\rho$ là khối lượng riêng tại $r$ và $\bar\rho$ là khối lượng riêng trung bình bên trong $r$. (c) Đất đá gần bề mặt có $\rho = \qty{2700}{kg/m^3}$, và khối lượng riêng trung bình của Trái Đất là \qty{5510}{kg/m^3}. Khi bạn đi xuống, $g$ tăng hay giảm? Nó thay đổi bao nhiêu trong \qty{3.9}{km}? So sánh với @fig:gau-earth-g.
:::

::: exercise exr:gau-disc-cone {level=3 kind=derivation}
Một điện tích điểm $q$ nằm trên trục của một đĩa bán kính $a$, cách tâm đĩa một khoảng $d$, @fig:gau-exr-disc-cone. (a) Chứng tỏ rằng góc khối của một hình nón có nửa góc ở đỉnh $\theta$ là $\Omega = 2\pi(1 - \cos\theta)$, bằng cách cộng các vành mỏng trên một mặt cầu bán kính 1. (b) Dùng @eq:gau-solid-angle để chứng tỏ rằng thông lượng qua đĩa là $\frac{q}{2\varepsilon_0}\left(1 - \frac{d}{\sqrt{d^2 + a^2}}\right)$. (c) Khi $d = a$, phần nào của thông lượng tổng $q/\varepsilon_0$ đi qua đĩa? Điều gì xảy ra khi $d \to 0$, và vì sao?
:::

::: figure fig:gau-exr-disc-cone {fig=e1-03-exr-disc-cone width=0.6}
Một điện tích trên trục của một đĩa. Thông lượng qua đĩa bằng thông lượng qua chỏm cầu (nét đứt).
:::

::: exercise exr:gau-div-point-cart {level=3 kind=derivation}
(a) Chứng tỏ trong toạ độ Descartes rằng điện trường của một điện tích điểm ở gốc toạ độ, $\mathbf{E} = kq\,(x, y, z)/r^3$ với $r = \sqrt{x^2 + y^2 + z^2}$, có divergence bằng không tại mọi điểm trừ gốc toạ độ. (b) Thông lượng của điện trường này qua một mặt cầu quanh gốc toạ độ là $q/\varepsilon_0$, không phải không. Vì sao định lí divergence không cho không? (c) Tìm thông lượng qua một mặt kín không bao gốc toạ độ.
:::

## Thảo luận

1. Định luật Gauss và định luật Coulomb chứa cùng một nội dung vật lí đối với các điện tích đứng yên. Vì sao một cuốn sách phát biểu cả hai? Khi nào mỗi định luật là công cụ tốt hơn?
2. Một người bạn nói: "Định luật Gauss cho thấy điện trường bên trong một mặt kín không chứa điện tích bằng không." Hãy tìm chỗ sai. Định luật nói điều gì về điện trường, và điều gì nó không nói?
3. Trái Đất mang khoảng \qty{6e5}{C} điện tích âm, vậy mà một la bàn, một chiếc đồng hồ và tóc của bạn không nhận ra điều đó. Vì sao?
