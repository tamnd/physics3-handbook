---
title: Bài tập
source: content/E4-electrodynamics/03-fields-in-matter/exercises.md
source_hash: "764cc057"
translator: agent
reviewed_by: ""
---

## Sự phân cực và điện tích liên kết

::: exercise exr:fim-radial {level=1 kind=derivation}
Một quả cầu bán kính $a$ có vectơ phân cực hướng tâm $\mathbf{P} = P_0(r/a)\,\hat{\mathbf{r}}$, và không có điện tích tự do. (a) Tìm $\rho_\mathrm{b}$ bên trong và $\sigma_\mathrm{b}$ trên mặt, và chứng tỏ rằng tổng điện tích liên kết bằng không. (b) Dùng định luật Gauss để tìm $\mathbf{E}$ bên trong và bên ngoài. (c) Chứng tỏ rằng $\mathbf{D}$ bằng không ở mọi nơi. Vì sao tính đối xứng cho kết quả này ở đây, trong khi quả cầu phân cực đều lại có $\mathbf{D} \ne 0$?
:::

::: exercise exr:fim-bar {level=2 kind=computation}
Một hình trụ dài $L$, bán kính $R$ có vectơ phân cực đều $\mathbf{P}$ dọc theo trục, và không có điện tích tự do (@fig:fim-exr-bar). (a) Điện tích liên kết nằm ở đâu? (b) Dùng trường trên trục của một đĩa tích điện, chứng tỏ rằng trường tại tâm là $-(\mathbf{P}/\varepsilon_0)\bigl(1 - L/\sqrt{L^2 + 4R^2}\bigr)$. (c) Tìm thừa số trong ngoặc khi $L = R/10$, $L = 2R$ và $L = 10R$, và so sánh nó với thừa số $\tfrac13$ của quả cầu. (d) Một đĩa electret dày \qty{1}{mm}, đường kính \qty{10}{mm}, có $P = \qty{10}{\micro C/m^2}$, và chưa có điện tích nào bám lên hai mặt của nó. Tìm trường tại tâm của nó, và $D$ tại đó.
:::

::: figure fig:fim-exr-bar {fig=e4-03-exr-bar width=0.9}
Một hình trụ dài $L$, bán kính $R$ phân cực dọc theo trục, nhìn từ bên cạnh. (a) Điện tích liên kết $+P$ trên mặt đáy trên và $-P$ trên mặt đáy dưới, không có trên mặt xung quanh. (b) Thừa số $1 - L/\sqrt{L^2 + 4R^2}$ của trường tại tâm theo $L/2R$ trên thang logarit. Nó gần 1 với một đĩa mỏng và gần 0 với một thanh dài, và giá trị $\tfrac13$ của quả cầu được vẽ thành một đường nằm ngang.
:::

## D và các điều kiện biên

::: exercise exr:fim-air-gap {level=1 kind=computation}
Một tấm thuỷ tinh dày \qty{1.0}{mm} với $\varepsilon_\mathrm{r} = 6$ nằm trên bản dưới của một tụ điện có diện tích \qty{100}{cm^2}. Giữa tấm thuỷ tinh và bản trên còn một lớp không khí dày \qty{0.20}{mm}. Hiệu điện thế giữa hai bản là \qty{1000}{V}. (a) Tìm $D$, và $E$ trong thuỷ tinh và trong không khí. (b) Tìm điện tích tự do trên các bản, điện tích liên kết trên mỗi mặt của tấm thuỷ tinh, và điện dung. (c) So sánh với trường hợp thuỷ tinh lấp đầy toàn bộ khe \qty{1.0}{mm}. Không khí bị đánh thủng ở khoảng \qty{3}{MV/m}. Lớp không khí có nguy cơ gì, và điều này nói gì về các ống hút giữa hai bản của tụ điện dầu?
:::

::: exercise exr:fim-cable {level=2 kind=computation}
Một dây cáp có một sợi dây bán kính $a = \qty{1}{mm}$ nằm trong một ống kim loại có bán kính trong $b = \qty{5}{mm}$. Giữa chúng có hai lớp cách điện: $\varepsilon_\mathrm{r} = 4$ từ $a$ tới $c = \qty{2}{mm}$, và $\varepsilon_\mathrm{r} = 2$ từ $c$ tới $b$ (@fig:fim-exr-cable). Sợi dây mang điện tích tự do $\lambda$ trên một đơn vị chiều dài. (a) Tìm $\mathbf{D}$ và $\mathbf{E}$ trong mỗi lớp. (b) Tìm điện tích liên kết trên một đơn vị diện tích ở mặt sợi dây, tại $r = c$ và tại $r = b$. (c) Với hiệu điện thế \qty{10}{kV} giữa sợi dây và ống, tìm trường lớn nhất trong mỗi lớp, và so sánh với một dây cáp chỉ có một lớp. (d) Tìm điện dung trên một đơn vị chiều dài. Vì sao các nhà sản xuất cáp cao thế phân lớp vật liệu cách điện theo cách này?
:::

::: figure fig:fim-exr-cable {fig=e4-03-exr-cable width=0.9}
(a) Tiết diện của dây cáp: sợi dây bán kính $a$, một lớp trong với $\varepsilon_\mathrm{r} = 4$ tới $c$, một lớp ngoài với $\varepsilon_\mathrm{r} = 2$ tới $b$, và ống kim loại. (b) Trường theo $r$ ở \qty{10}{kV}, với dây cáp hai lớp (đường liền), đạt cùng một giá trị đỉnh tại $r = a$ và $r = c$, và với dây cáp một lớp (đường đứt nét).
:::

## Điện môi tuyến tính

::: exercise exr:fim-cavity {level=2 kind=derivation}
Một lỗ hình cầu bán kính $a$ nằm trong một khối lớn bằng vật liệu tuyến tính có $\varepsilon_\mathrm{r}$, trong đó trường ở xa lỗ là $E_0\hat{\mathbf{z}}$. (a) Viết $V$ bên trong và bên ngoài như ở @der:fim-dielectric-sphere, áp dụng @eq:fim-potential-boundary, và suy ra @eq:fim-cavity. (b) Tìm điện tích liên kết trên thành lỗ, và chứng tỏ rằng nó âm ở nơi $\cos\theta > 0$. (c) Tìm trường trong vật liệu ngay bên ngoài lỗ tại hai cực và trên xích đạo của lỗ, với $\varepsilon_\mathrm{r} = 3$. Trường trong vật liệu lớn nhất ở đâu? (d) Chứng tỏ rằng kết quả chính là quả cầu của @eq:fim-dielectric-sphere với $\varepsilon_\mathrm{r}$ được thay bằng $1/\varepsilon_\mathrm{r}$, và giải thích vì sao.
:::

::: exercise exr:fim-half-filled {level=2 kind=derivation}
Một tụ điện cầu có quả cầu trong bán kính $a = \qty{1.0}{cm}$ và vỏ ngoài bán kính $b = \qty{2.0}{cm}$. Nửa dưới của khoảng giữa chúng chứa đầy dầu, $\varepsilon_\mathrm{r} = 3$, còn nửa trên là không khí. (a) Đoán rằng $\mathbf{E}$ hướng tâm và có cùng độ lớn ở cả hai nửa tại cùng một $r$. Chứng tỏ rằng phỏng đoán này thoả mãn điều kiện tại mặt phẳng của dầu và các điều kiện trên hai mặt cầu. Vì sao khi đó phỏng đoán chính là đáp số? (b) Tìm điện tích tự do trên một đơn vị diện tích của quả cầu trong ở mỗi nửa, với tổng điện tích $Q$. (c) Tìm điện dung, và so sánh với tụ điện trong không khí. (d) Ở đây $\mathbf{D}$ có được xác định chỉ bởi điện tích tự do và tính đối xứng, mà không cần gì khác không?
:::

## Phân tử và trường định xứ

::: exercise exr:fim-cubic {level=3 kind=derivation}
Các lưỡng cực bằng nhau $p\hat{\mathbf{z}}$ nằm tại các nút của một mạng, và lưỡng cực được chọn ở gốc toạ độ. (a) Với một mạng lập phương đơn giản, chứng tỏ rằng các lưỡng cực bên trong một mặt cầu tâm ở gốc toạ độ không tạo ra trường nào tại đó. Dùng trường của mỗi lưỡng cực từ @eq:mpl-dipole-field, phép phản xạ $z \to -z$ cho các thành phần vuông góc với $z$, và các tổng bằng nhau của $x^2/r^5$, $y^2/r^5$ và $z^2/r^5$ trên một hình lập phương. (b) Với các lưỡng cực đặt ngẫu nhiên, chứng tỏ rằng trường trung bình tại gốc toạ độ bằng không, từ trung bình của $3\cos^2\theta - 1$ trên mọi hướng. (c) Ép mạng theo phương $z$, sao cho khoảng cách là $0{,}9a$ theo $z$ và $a$ theo $x$ và $y$ (@fig:fim-exr-cubic). Tìm trường tại gốc toạ độ do sáu lưỡng cực gần nhất, theo đơn vị $p/(4\pi\varepsilon_0a^3)$, và so sánh với số hạng $P/3\varepsilon_0$ của @eq:fim-local-field theo cùng đơn vị. (d) Tổng trên mọi lưỡng cực bên trong một mặt cầu lớn là $1{,}55\,p/(4\pi\varepsilon_0a^3)$. Trường định xứ của một mạng bị ép lớn hơn hay nhỏ hơn giá trị mà @eq:fim-local-field cho, và chênh lệch bao nhiêu?
:::

::: figure fig:fim-exr-cubic {fig=e4-03-exr-cubic width=0.9}
Các lưỡng cực hướng lên trên một mạng, nhìn từ bên cạnh, với lưỡng cực được chọn ở tâm (màu nhấn). (a) Một mạng lập phương: hai lưỡng cực bên cạnh ở trên và ở dưới đẩy trường tại tâm hướng lên, bốn lưỡng cực ở hai bên kéo nó hướng xuống, và tổng bằng không. (b) Mạng bị ép còn $0{,}9a$ dọc theo các lưỡng cực: các lưỡng cực ở trên và ở dưới gần hơn, và tổng hướng lên.
:::

::: exercise exr:fim-optical {level=2 kind=computation}
Cacbon tetraclorua lỏng ở \qty{20}{°C} có chiết suất 1,4601 với ánh sáng vàng [@haynes2016], và thể tích mol \qty{96.50}{cm^3/mol}. (a) Dùng dạng Lorentz-Lorenz của @eq:fim-clausius-mossotti, với $\varepsilon_\mathrm{r} = n^2$, để tìm độ phân cực mol ở tần số của ánh sáng. (b) So sánh nó với giá trị tĩnh \qty{28.14}{cm^3/mol} lấy từ hơi, và so sánh $\varepsilon_\mathrm{r} = n^2$ quang học với giá trị tĩnh 2,238. (c) Phân tử không có mômen lưỡng cực. Phần nào trong sự phân cực của nó không đi theo được một trường ở \qty{5e14}{Hz}, và vì sao?
:::

::: exercise exr:fim-water-fit {level=2 kind=data}
Dùng bộ dữ liệu `malmberg-water`, độ điện thẩm đo được của nước ở 21 nhiệt độ từ \qty{0.1}{°C} tới \qty{99}{°C} [@malmberg1956]. (a) Khớp $\varepsilon_\mathrm{r} = a + b/T$ bằng phương pháp bình phương tối thiểu, và tìm $a$, $b$ và độ lệch lớn nhất. (b) Cố định $a = 1{,}78$, bình phương của chiết suất, và chỉ khớp $b$. Tìm độ lệch lớn nhất lúc này, và cho biết ở đầu nào dữ liệu nằm trên đường cong và ở đầu nào nằm dưới. (c) Tìm xem $(\varepsilon_\mathrm{r} - 1{,}78)T$ giảm bao nhiêu từ điểm đầu tới điểm cuối. Khối lượng riêng giảm 4 % trong cùng khoảng ấy. Nếu phần do quay tỉ lệ với $ngp^2/T$, thì thừa số $g$ của Kirkwood giảm bao nhiêu? (d) Kết quả của (a) có ý nghĩa gì đối với việc dùng một phép khớp tốt làm bằng chứng cho một mô hình?
:::

## Độ từ hoá và H

::: exercise exr:fim-copper-wire {level=1 kind=computation}
Một sợi dây đồng thẳng bán kính \qty{1.0}{mm} mang dòng điện \qty{10}{A}, phân bố đều trên tiết diện. Đồng có $\chi_m = -9{,}7 \times 10^{-6}$ [@griffiths2017]. (a) Tìm $\mathbf{H}$ và $\mathbf{B}$ bên trong sợi dây, và $B$ ở mặt của nó. (b) Tìm dòng điện liên kết trong khối và trên mặt, cùng chiều của chúng, và chứng tỏ rằng chúng cộng lại bằng không. (c) Đồng làm $B$ thay đổi bao nhiêu ngay bên trong mặt dây, và bên ngoài sợi dây? Một máy đo có thấy được điều đó không?
:::

::: exercise exr:fim-iron-ball {level=2 kind=computation}
Một quả cầu sắt non với $\mu_r = 1000$ nằm trong từ trường đều $B_0 = \qty{1.0}{mT}$, ở xa mọi dòng điện. (a) Dùng hệ số khử từ để tìm $M$ và $B$ bên trong. (b) Tìm $B$ ngay bên ngoài hai cực và ngay bên ngoài xích đạo. Vì sao từ trường ở xích đạo gần như bằng không? (c) Một phỏng cầu làm bằng cùng loại sắt, dài gấp mười lần bề rộng, nằm dọc theo từ trường. Tìm $M$ và $B$ bên trong. (d) Một người bạn nói rằng sắt nhân từ trường lên $\mu_r$ lần. Với hình dạng nào thì điều đó gần đúng?
:::

## Các vật bị từ hoá

::: exercise exr:fim-earth {level=1 kind=computation}
Phần lưỡng cực của từ trường Trái Đất bằng \qty{29733}{nT} trên xích đạo (@sec:mpl-magnetic). (a) Nếu Trái Đất là một quả cầu được từ hoá đều, $M$ sẽ bằng bao nhiêu? (b) Khi đó từ trường ở hai cực bằng bao nhiêu? (c) Sắt ở trạng thái bão hoà có $M = \qty{1.71e6}{A/m}$, và mất độ từ hoá ở trên nhiệt độ Curie \qty{1043}{K}. Lõi Trái Đất có nhiệt độ vài nghìn kelvin. Từ trường có thể đến từ sắt bị từ hoá không?
:::

::: exercise exr:fim-magnet-gap {level=2 kind=computation}
Một nam châm đĩa neodymi-sắt-bo dày $L_\mathrm{m} = \qty{5.0}{mm}$, với $B_\mathrm{r} = \qty{1.3}{T}$ và $\mu_\text{rec} = 1{,}05$, nằm trong một gông từ bằng sắt non có khe không khí rộng $g$ (@fig:fim-exr-gap). Coi sắt là lí tưởng, với $\mathbf{H} = 0$ trong nó, và bỏ qua từ thông rò quanh khe. (a) Dùng $\oint\mathbf{H}\cdot\mathrm{d}\boldsymbol{\ell} = 0$ quanh mạch, và cùng một từ thông qua nam châm và qua khe, để tìm đường tải của nam châm khi khe có cùng diện tích với nam châm. (b) Tìm $B$ trong khe khi $g = \qty{2.0}{mm}$ và $g = \qty{5.0}{mm}$. (c) Các má cực tạo hình cho sắt sao cho khe chỉ có diện tích bằng một nửa diện tích nam châm. Tìm $B$ trong nam châm và trong khe khi $g = \qty{2.0}{mm}$.
:::

::: figure fig:fim-exr-gap {fig=e4-03-exr-gap width=0.9}
Một nam châm dày $L_\mathrm{m}$ (màu nhấn, với $\mathbf{M}$ hướng lên) trong một gông từ hình chữ C bằng sắt non, gông có một khe không khí rộng $g$. Đường đứt nét chạy quanh mạch qua nam châm, sắt và khe. (a) Khe có cùng diện tích với nam châm. (b) Khe có diện tích bằng một nửa, nằm giữa hai má cực vuốt nhọn.
:::

::: exercise exr:fim-shield-pipe {level=2 kind=computation}
Một ống dài bằng sắt non với $\mu_r = 1000$, bán kính trong $a = \qty{5.0}{cm}$ và thành dày $t = \qty{1.0}{mm}$, nằm trong một từ trường đều vuông góc với trục của nó (@fig:fim-exr-shield-pipe). Bài toán thế với ba miền cho từ trường bên trong bằng $B_0/S$, với $S = [(\mu_r + 1)^2 - (a/b)^2(\mu_r - 1)^2]/4\mu_r$ và $b = a + t$. (a) Tìm $S$, và so sánh với dạng thành mỏng $1 + \mu_rt/2a$. (b) So sánh với một quả cầu có cùng bán kính và cùng thành, $S = 13{,}8$. Vì sao quả cầu che chắn tốt hơn? (c) Xoay ống sao cho từ trường chạy dọc theo trục của nó. Dùng điều kiện về $H_\parallel$ để tìm từ trường bên trong, ở xa hai đầu ống.
:::

::: figure fig:fim-exr-shield-pipe {fig=e4-03-exr-shield-pipe width=0.9}
Một ống sắt dài trong một từ trường đều, nhìn dọc theo trục. (a) Từ trường vuông góc với trục: các đường sức dồn vào thành ống và chạy vòng quanh nó, và rất ít đường đi qua khoảng rỗng bên trong. (b) Từ trường dọc theo trục, nhìn từ bên cạnh: các đường sức chạy thẳng qua thành ống và khoảng rỗng, và ống không làm thay đổi từ trường ở xa hai đầu của nó.
:::

::: exercise exr:fim-spinning {level=3 kind=derivation}
Một vỏ cầu mỏng bán kính $R$ mang điện tích $Q$ phân bố đều trên nó, và quay với tốc độ góc $\omega$ quanh trục $z$ (@fig:fim-exr-spinning). (a) Tìm dòng điện mặt $\mathbf{K}$ tại góc cực $\theta$. (b) So sánh nó với dòng điện liên kết $\mathbf{M}\times\hat{\mathbf{n}}$ của một quả cầu được từ hoá đều, và tìm $\mathbf{M}$ cho cùng dòng điện ấy. (c) Dùng @eq:fim-magnetized-sphere để tìm $\mathbf{B}$ bên trong vỏ và mômen của nó. (d) Tìm $B$ bên trong khi $Q = \qty{1.0}{\micro C}$, $R = \qty{5.0}{cm}$ và 100 vòng mỗi giây, và so sánh với từ trường của Trái Đất.
:::

::: figure fig:fim-exr-spinning {fig=e4-03-exr-spinning width=0.9}
(a) Một vỏ cầu tích điện quay quanh trục $z$, với dòng điện mặt của nó, lớn nhất ở xích đạo và bằng không ở hai cực, vẽ thành các vòng mũi tên. (b) Một quả cầu có $\mathbf{M}$ đều dọc theo $z$ và dòng điện liên kết $M\sin\theta$ của nó, vẽ theo cùng cách. Hai dòng điện có cùng dạng phân bố.
:::
