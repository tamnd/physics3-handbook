---
title: Neutron, nguyên tử và phân tử
source: content/Q1-modern-physics/11-matter-waves/05-dbw-neutrons-molecules.md
source_hash: "08a9efc8"
translator: agent
reviewed_by: ""
---

Hệ thức de Broglie $\lambda = h/p$ không nói gì về điện tích hay kích thước. Vậy một neutron, một nguyên tử hay cả một phân tử cũng phải nhiễu xạ như electron. Neutron không mang điện, nên chúng đi xuyên qua vật chất dễ hơn electron rất nhiều. Nguyên tử và phân tử gồm nhiều hạt, và câu hỏi là sóng có thuộc về cả khối hay không. Mục này theo dấu sóng từ neutron đến những phân tử nặng 25 000 đơn vị khối lượng nguyên tử.

## Neutron nhiệt

Lò phản ứng hạt nhân tạo ra neutron có năng lượng hàng triệu electronvôn. Trong chất làm chậm, tức nước hay than chì bao quanh nhiên liệu, chúng va chạm với các hạt nhân và chậm dần. Sau vài chục lần va chạm, chúng chuyển động như các phân tử của một chất khí ở nhiệt độ của chất làm chậm. Mục 1 đã tính bước sóng của neutron có năng lượng $k_\mathrm{B}T$ ở $\qty{293}{K}$: $\qty{0.180}{nm}$, gần bằng khoảng cách giữa các nguyên tử trong tinh thể (@sec:dbw-de-broglie). Tốc độ của chúng trải rộng như trong chất khí, và bước sóng cũng vậy.

Một tinh thể sẽ chọn lọc chúng. Các mặt nguyên tử cách nhau $d$ chỉ phản xạ bước sóng $\lambda$ tại góc Bragg $\theta_\mathrm{B}$, với $2d\sin\theta_\mathrm{B} = \lambda$ (@eq:xry-bragg). Một tinh thể lớn đặt trong chùm của lò, gọi là bộ đơn sắc, gửi một bước sóng đi lệch một góc $2\theta_\mathrm{B}$. Chùm đó rọi vào mẫu, và một máy đếm gắn trên một cánh tay quay quanh mẫu, @fig:dbw-neutron-diffractometer. Số đếm theo góc của cánh tay tạo thành một hình nhiễu xạ bột giống các vòng của Thomson (@sec:dbw-thomson). Đó là **nhiễu xạ neutron**. Ernest Wollan và Clifford Shull ở Oak Ridge đã đo những hình như thế từ năm 1946 bằng neutron của lò phản ứng ở đó [@wollan1948].

::: figure fig:dbw-neutron-diffractometer {fig=q1-11-neutron-diffractometer width=1}
Máy nhiễu xạ neutron dùng mẫu bột, không theo tỉ lệ. Chất làm chậm làm chậm các neutron của lò. Tinh thể đơn sắc phản xạ một bước sóng tới mẫu, và đầu dò đếm neutron ở góc $2\theta$ so với chùm tia.
:::

::: example ex:dbw-neutron-bragg (Một tinh thể chọn ra một bước sóng)
Một bộ đơn sắc bằng muối mỏ phản xạ bằng các mặt (200), cách nhau $d = \qty{0.2820}{nm}$. Nó phản xạ neutron $\qty{0.180}{nm}$ ở góc nào, và chùm tia bị lệch đi một góc bao nhiêu?

Theo định luật Bragg, $\sin\theta_\mathrm{B} = \lambda/(2d) = 0{,}180/0{,}5640 = 0{,}3191$, nên $\theta_\mathrm{B} = 18{,}6^\circ$. Chùm phản xạ lệch đi $2\theta_\mathrm{B} = 37{,}2^\circ$. Ở cùng góc đó, bậc hai phản xạ bước sóng $\lambda/2 = \qty{0.090}{nm}$. Những neutron này có năng lượng gấp bốn, chất làm chậm cung cấp ít hơn, nhưng một số vẫn tới được mẫu. Một bộ lọc hay một tinh thể thứ hai sẽ loại chúng đi.
:::

Tại sao lại dùng neutron khi tia X cho cùng những hình nhiễu xạ? Tia X bị tán xạ bởi các electron của nguyên tử, nên nguyên tử nặng chiếm ưu thế trong hình. Nguyên tử hiđrô chỉ có một electron và hầu như không hiện ra. Neutron bị tán xạ bởi hạt nhân, và hiđrô tán xạ chúng mạnh xấp xỉ các nguyên tử nặng. Vì thế neutron tìm ra các nguyên tử hiđrô trong tinh thể nước đá hay trong protein. Neutron còn có mômen từ. Các nam châm nguyên tử của tinh thể tán xạ nó, và hình nhiễu xạ cho thấy chúng được sắp hướng ra sao [@shull1995]. Shull nhận chung giải Nobel Vật lí năm 1994 cho công trình này.

## Nguyên tử và phân tử

Năm 1929, Immanuel Estermann và Otto Stern ở Hamburg chiếu các chùm nguyên tử heli và phân tử hiđrô vào một mặt mới tách của tinh thể liti florua [@estermann1930]. Mặt này là một mạng vuông các ion với cạnh $a = \qty{0.403}{nm}$. Các ion cùng loại nằm cách nhau $a/\sqrt2 = \qty{0.285}{nm}$ dọc theo các đường chéo. Giống như mặt niken đối với electron, mặt tinh thể đóng vai một cách tử hai chiều (@sec:dbw-davisson-germer). Ngoài chùm phản xạ gương, Estermann và Stern còn thấy các chùm nhiễu xạ. Góc của chúng khớp với $\lambda = h/(Mv)$, trong đó $M$ là khối lượng của cả nguyên tử hay phân tử.

::: example ex:dbw-helium (Nguyên tử heli từ một chất khí ở nhiệt độ phòng)
Các nguyên tử heli, $M = \qty{4.0026}{u}$, rời một nguồn ở $\qty{295}{K}$ với tốc độ có xác suất lớn nhất của chất khí, $v = \sqrt{2k_\mathrm{B}T/M}$. Tìm bước sóng của chúng và góc của bậc một từ các hàng cách nhau $\qty{0.285}{nm}$, khi chùm tới vuông góc.

Khối lượng là $M = 4{,}0026 \times \qty{1.6605e-27}{kg} = \qty{6.646e-27}{kg}$, nên $v = \qty{1107}{m/s}$. Khi đó
$$
\lambda = \frac{h}{Mv} = \frac{\qty{6.626e-34}{J.s}}{\qty{6.646e-27}{kg} \times \qty{1107}{m/s}} = \qty{0.0901}{nm}.
$$
Theo @eq:dbw-grating, $\sin\theta = \lambda/d = 0{,}0901/0{,}285 = 0{,}316$, nên $\theta = 18{,}4^\circ$. Phân tử hiđrô ở cùng nhiệt độ có khối lượng bằng một nửa và tốc độ gấp $\sqrt2$ lần. Bước sóng của chúng dài gấp $\sqrt2$ lần, bằng $\qty{0.127}{nm}$.
:::

Một nguyên tử heli gồm hai proton, hai neutron và hai electron. Nếu đứng riêng, mỗi hạt ấy sẽ có bước sóng dài hơn. Góc của các chùm cho thấy nguyên tử nhiễu xạ như một hạt duy nhất mang khối lượng của cả khối.

## Phân tử cacbon

Phân tử C60 là một lồng kín gồm 60 nguyên tử cacbon, có hình quả bóng đá và rộng chừng $\qty{1}{nm}$. Năm 1999, Markus Arndt, Anton Zeilinger và các cộng sự ở Vienna cho một chùm phân tử này đi qua một cách tử [@arndt1999].

::: experiment xp:dbw-arndt (Arndt và các cộng sự, 1999)
Một lò ở 900 đến $\qty{1000}{K}$ tạo ra hơi C60 [@arndt1999]. Hai khe rộng $\qty{10}{\micro m}$, cách nhau $\qty{1.04}{m}$, cắt ra một chùm hẹp. Một cách tử silic nitrua, có các khe rộng danh định $\qty{50}{nm}$ và chu kì $d = \qty{100}{nm}$, đặt sau khe thứ hai $\qty{0.1}{m}$. Cách cách tử $L = \qty{1.25}{m}$, một chùm laser hội tụ còn $\qty{8}{\micro m}$ đốt nóng các phân tử cho tới khi chúng mất một electron, và các ion được đếm. Chùm laser được dịch ngang qua chùm phân tử theo từng bước $\qty{2}{\micro m}$. Tốc độ của các phân tử trải rộng 60 phần trăm quanh tốc độ có xác suất lớn nhất là $\qty{220}{m/s}$.
:::

Số đếm cho một cực đại giữa và một cực đại phụ ở mỗi bên, @fig:dbw-c60-pattern (a). Khi không có cách tử, chùm chỉ có một cực đại hẹp, @fig:dbw-c60-pattern (b). Chùm mảnh đến mức các phân tử đi qua cách tử cách nhau rất xa. Cũng như electron của Tonomura, mỗi phân tử chỉ giao thoa với chính nó (@sec:dbw-one-at-a-time).

::: figure fig:dbw-c60-pattern {fig=q1-11-c60-pattern width=1}
Phân tử C60 sau một cách tử chu kì $\qty{100}{nm}$, đọc từ hình của Arndt và các cộng sự [@arndt1999]. (a) Số đếm trong $\qty{50}{s}$, cùng mô hình các khe giống nhau rộng $\qty{38}{nm}$ với độ trải tốc độ đã đo; chỉ chiều cao và một nền không đổi được khớp. Đường mô hình gãy khúc vì nó được dựng từ biên dạng đo được của chùm ở (b), từng điểm một. Các đường nét đứt đánh dấu bậc một ở tốc độ có xác suất lớn nhất, $\pm\qty{31.2}{\micro m}$. (b) Chùm khi đã bỏ cách tử ra, số đếm trong $\qty{1}{s}$.
:::

::: example ex:dbw-c60-peaks (Bậc một rơi vào đâu)
Một phân tử C60 với tỉ lệ đồng vị cacbon tự nhiên có khối lượng $M = \qty{720.66}{u}$. Tìm bước sóng của nó ở $\qty{220}{m/s}$ và khoảng cách từ bậc một tới tâm khi $L = \qty{1.25}{m}$.

Khối lượng là $M = \qty{1.1967e-24}{kg}$, và
$$
\lambda = \frac{h}{Mv} = \frac{\qty{6.626e-34}{J.s}}{\qty{1.1967e-24}{kg} \times \qty{220}{m/s}} = \qty{2.517}{pm}.
$$
Bậc một đi ra dưới góc $\lambda/d = \qty{2.517e-12}{m}/\qty{100e-9}{m} = \qty{25.17}{\micro rad}$. Ở khoảng cách $\qty{1.25}{m}$, nó rơi cách tâm $x = L\lambda/d = \qty{31.5}{\micro m}$. Các cực đại phụ đo được nằm ở $-28$ và $+\qty{30}{\micro m}$, gần giá trị này. Bước sóng nhỏ hơn phân tử chừng 400 lần.
:::

Các cực đại phụ rộng vì tốc độ trải rộng. Mỗi tốc độ đặt bậc một của nó ở một chỗ riêng, $x \propto 1/v$, và cực đại đo được là tổng trên mọi tốc độ. Mô hình trong @fig:dbw-c60-pattern thực hiện phép cộng này. Nó đặt các cực đại phụ đúng chỗ, nhưng không theo được phần cánh giảm chậm. Arndt và các cộng sự cũng thấy như vậy. Họ khớp phần cánh bằng cách cho bề rộng các khe thay đổi trên cách tử, quanh giá trị trung bình $\qty{38}{nm}$ [@arndt1999]. Con số này nhỏ hơn $\qty{55}{nm}$ mà nhà sản xuất công bố. Các phân tử bị hút về phía thành khe khi đi qua, nên khe có tác dụng như hẹp hơn thực tế.

Các phân tử rời lò khi còn nóng, và một phân tử nóng thì phát sáng. Liệu một photon có thể cho biết phân tử đi qua khe nào không? Bước sóng của nó cỡ vài micrômét, dài hơn rất nhiều so với $\qty{100}{nm}$ giữa các khe. Như ở @sec:dbw-one-at-a-time, ánh sáng không phân giải được các khe thì không phân biệt được chúng, và các vân vẫn còn.

## Phân tử nặng hơn

Nhóm ở Vienna tiếp tục với những phân tử nặng hơn. Năm 2019, Yaakov Fein và các cộng sự cho những phân tử nặng hơn 25 000 đơn vị khối lượng nguyên tử, gồm tới 2000 nguyên tử, đi qua một giao thoa kế dài $\qty{2}{m}$ [@fein2019]. Bước sóng của chúng ngắn tới $\qty{53}{fm}$, nhỏ hơn phân tử chừng $10^5$ lần. @fig:dbw-mass-year cho thấy khối lượng đã tăng thế nào kể từ electron năm 1927. Cho tới nay chưa thí nghiệm nào tìm ra một khối lượng mà vượt quá nó thì các vân biến mất.

::: figure fig:dbw-mass-year {fig=q1-11-mass-year width=1}
Khối lượng của các hạt bị nhiễu xạ trong các thí nghiệm của chương này, theo năm công bố. Từ electron đến các phân tử năm 2019, khối lượng tăng gần tám bậc độ lớn.
:::

::: check chk:dbw-neutrons-molecules
1. Tại sao chùm neutron cho thấy các nguyên tử hiđrô trong tinh thể, còn tia X thì hầu như không?
2. Nguyên tử heli và phân tử hiđrô rời nguồn ở cùng nhiệt độ. Loại nào có bước sóng dài hơn, và dài hơn bao nhiêu lần?
3. Tại sao các cực đại phụ của C60 lại rộng, trong khi chùm không có cách tử chỉ rộng chừng $\qty{15}{\micro m}$?
:::
