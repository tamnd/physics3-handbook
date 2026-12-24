---
title: Bài tập
source: content/A1-astronomy/13-exoplanets/exercises.md
source_hash: 00000000
translator: agent:m1ch08
reviewed_by: ""
---

Ghi mỗi đáp số với số chữ số có nghĩa bằng số chữ số có nghĩa của dữ liệu. Nếu bài không cho giá trị khác, hãy lấy:

- về Mặt Trời: $L_\odot = \qty{3.828e26}{W}$, $R_\odot = \qty{6.957e8}{m}$, $M_\odot = \qty{1.989e30}{kg}$ và $T_\odot = \qty{5772}{K}$;
- về các hành tinh: $M_\mathrm{J} = \qty{1.898e27}{kg}$, $R_\mathrm{J} = \qty{7.149e7}{m}$, $M_\oplus = \qty{5.972e24}{kg}$ và $R_\oplus = \qty{6.371e6}{m}$;
- về đơn vị: $\qty{1}{au} = \qty{1.496e11}{m}$, $\qty{1}{yr} = \qty{3.156e7}{s}$ và $\qty{1}{d} = \qty{86400}{s}$.

## Sự lắc lư

::: exercise exr:exo-read-curve (Đọc một đường cong vận tốc) {level=1 kind=computation}
@fig:exo-exr-rv cho thấy vận tốc xuyên tâm của một ngôi sao $0.95\,M_\odot$ trong 40 ngày. (a) Đọc chu kì $P$ và bán biên độ $K$ trên đường cong. (b) Tìm khối lượng tối thiểu của hành tinh theo @eq:exo-min-mass, tính bằng khối lượng Trái Đất và khối lượng Sao Mộc. (c) Tìm bán kính quỹ đạo của nó theo @eq:hrd-third-law.
:::

::: figure fig:exo-exr-rv {fig=a1-13-exr-rv width=0.8}
Vận tốc xuyên tâm của một ngôi sao $0.95\,M_\odot$, đã trừ đi vận tốc của khối tâm, đo trong 30 đêm suốt 40 ngày. Dữ liệu mô phỏng, với thanh sai số $\qty{3}{m/s}$.
:::

::: exercise exr:exo-saturn (Sao Mộc và Sao Thổ cùng nhau) {level=2 kind=computation}
Sao Thổ có khối lượng $\qty{5.683e26}{kg}$, cách Mặt Trời $\qty{9.537}{au}$, với chu kì 29,46 năm. (a) Tìm bán biên độ dao động của Mặt Trời do riêng Sao Thổ, khi nhìn từ cạnh. (b) Sao Mộc và Sao Thổ cùng nhau cho dao động lớn nhất là bao nhiêu? (c) Kiểu dao động của @fig:exo-exr-saturn lặp lại khi Sao Mộc và Sao Thổ lại thẳng hàng. Tìm khoảng thời gian đó từ các chu kì của chúng, như ở @eq:kep-synodic-inner. (d) Các nhà thiên văn ở xa phải theo dõi Mặt Trời bao lâu để tìm ra cả hai hành tinh?
:::

::: figure fig:exo-exr-saturn {fig=a1-13-exr-saturn width=1}
Vận tốc xuyên tâm của Mặt Trời nhìn từ cạnh trong 60 năm, do Sao Mộc và Sao Thổ cùng nhau. Đường mảnh là dao động do riêng Sao Mộc.
:::

::: exercise exr:exo-proxima (Hành tinh gần nhất) {level=2 kind=computation}
Ngôi sao Proxima Centauri, cách $\qty{1.30}{pc}$, có khối lượng $0.122\,M_\odot$ và độ trưng $0.00155\,L_\odot$. Máy quang phổ ESPRESSO tìm thấy một dao động với $K = \qty{1.24}{m/s}$ và $P = \qty{11.19}{d}$ [@faria2022]. (a) Tìm khối lượng tối thiểu của hành tinh Proxima b. (b) Tìm bán kính quỹ đạo của nó. (c) Nó nhận thông lượng bao nhiêu, theo đơn vị thông lượng mà Trái Đất nhận?
:::

## Các lần đi qua

::: exercise exr:exo-read-transit (Đọc một đường cong ánh sáng) {level=1 kind=computation}
@fig:exo-exr-transit cho thấy hai lần đi qua của một hành tinh trước một ngôi sao $0.80\,R_\odot$ và $0.85\,M_\odot$. (a) Đọc độ sâu và chu kì. (b) Tìm bán kính của hành tinh theo bán kính Trái Đất. (c) Tìm bán kính quỹ đạo của nó. (d) Tìm thời gian kéo dài của một lần đi qua chính giữa theo @eq:exo-duration, và so sánh với đường cong.
:::

::: figure fig:exo-exr-transit {fig=a1-13-exr-transit width=1}
Hai lần đi qua của một hành tinh, do một kính thiên văn không gian ghi lại. Thông lượng được chia cho mức của nó ngoài các lần đi qua. Dữ liệu mô phỏng, với độ tản 400 phần triệu cho mỗi điểm.
:::

::: exercise exr:exo-red-dwarf (Vì sao lại là sao lùn đỏ) {level=1 kind=computation}
Một hành tinh cỡ Trái Đất đi qua trước hai ngôi sao: Mặt Trời, và TRAPPIST-1, với $R_\star = 0.119\,R_\odot$ (@fig:exo-exr-red-dwarf). (a) Tìm độ sâu của mỗi lần đi qua. (b) Một hành tinh trong vùng ở được của TRAPPIST-1 có quỹ đạo ở $\qty{0.03}{au}$. Tìm xác suất để nó đi qua, và so sánh với xác suất của Trái Đất. (c) Nêu hai lí do vì sao hành tinh nhỏ dễ tìm hơn quanh các sao lùn đỏ.
:::

::: figure fig:exo-exr-red-dwarf {fig=a1-13-exr-red-dwarf width=0.8}
Một hành tinh cỡ Trái Đất trước Mặt Trời (trái) và trước TRAPPIST-1 (phải), vẽ cùng tỉ lệ.
:::

::: exercise exr:exo-kepler-count (Kepler lẽ ra tìm được gì) {level=2 kind=estimation}
Kepler đã theo dõi khoảng 150 000 ngôi sao. Coi tất cả đều giống Mặt Trời. (a) Một Sao Mộc nóng ở $\qty{0.05}{au}$ quay quanh khoảng 1 phần trăm số sao đó. Kepler lẽ ra tìm được bao nhiêu Sao Mộc nóng đi qua? (b) Giả sử 30 phần trăm số sao có một hành tinh cỡ Trái Đất ở $\qty{1}{au}$. Bao nhiêu hành tinh trong số đó sẽ đi qua? (c) Kepler theo dõi trong bốn năm. Nó có thể thấy bao nhiêu lần đi qua của mỗi hành tinh như vậy? (d) Một ngôi sao cấp 12 cho Kepler độ tản khoảng 30 phần triệu trong sáu giờ. Kepler có thấy được một lần đi qua của hành tinh như vậy không?
:::

::: exercise exr:exo-star-density (Cân một ngôi sao bằng đồng hồ) {level=2 kind=computation}
Một hành tinh với $k = R_\mathrm{p}/R_\star = 0.10$ đi qua chính giữa ($b = 0$) cứ 3,0 ngày một lần, mỗi lần kéo dài 2,5 giờ. (a) Dùng @eq:exo-duration để tìm $a/R_\star$. (b) Tìm khối lượng riêng của ngôi sao theo @eq:exo-star-density, và so sánh với khối lượng riêng của Mặt Trời, $\qty{1410}{kg/m^3}$. (c) Ngôi sao nhiều khả năng là một sao lùn lớp K hay một sao khổng lồ?
:::

::: exercise exr:exo-program (Đường cong ánh sáng bằng chương trình) {level=3 kind=computation}
Viết một chương trình vẽ đường cong ánh sáng của một lần đi qua. Phủ đĩa hành tinh bằng một lưới ô vuông nhỏ, cộng độ sáng $1 - u\,(1 - \cos\theta)$ của ngôi sao phía sau mỗi ô nằm trên đĩa sao, và chia cho ánh sáng của cả ngôi sao. (a) Với $u = 0$ và $k = 0.1$, kiểm tra rằng độ sâu bằng $k^2$ khi hành tinh nằm trọn trên đĩa. (b) Với $u = 0.6$ và $b = 0$, tìm độ sâu ở giữa và so sánh với $k^2$. (c) Tìm thời gian từ tiếp xúc thứ nhất đến tiếp xúc thứ tư với $a/R_\star = 10$, $P = \qty{3}{d}$ và $b = 0.5$, và so sánh với @eq:exo-duration.
:::
