---
title: Bài tập
source: content/A1-astronomy/13-exoplanets/exercises.md
source_hash: 8572a84d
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
Sao Thổ có khối lượng $\qty{5.683e26}{kg}$, cách Mặt Trời $\qty{9.537}{au}$, với chu kì 29,46 năm. (a) Tìm bán biên độ dao động của Mặt Trời do riêng Sao Thổ, khi nhìn từ cạnh bên. (b) Sao Mộc và Sao Thổ cùng nhau cho dao động lớn nhất là bao nhiêu? (c) Kiểu dao động của @fig:exo-exr-saturn lặp lại khi Sao Mộc và Sao Thổ lại thẳng hàng. Tìm khoảng thời gian đó từ các chu kì của chúng, như ở @eq:kep-synodic-inner. (d) Các nhà thiên văn ở xa phải theo dõi Mặt Trời bao lâu để tìm ra cả hai hành tinh?
:::

::: figure fig:exo-exr-saturn {fig=a1-13-exr-saturn width=1}
Vận tốc xuyên tâm của Mặt Trời nhìn từ cạnh bên trong 60 năm, do Sao Mộc và Sao Thổ cùng nhau. Đường mảnh là dao động do riêng Sao Mộc.
:::

::: exercise exr:exo-proxima (Hành tinh gần nhất) {level=2 kind=computation}
Ngôi sao Proxima Centauri, cách $\qty{1.30}{pc}$, có khối lượng $0.122\,M_\odot$ và độ trưng $0.00155\,L_\odot$. Máy quang phổ ESPRESSO tìm thấy một dao động với $K = \qty{1.24}{m/s}$ và $P = \qty{11.19}{d}$ [@faria2022]. (a) Tìm khối lượng tối thiểu của hành tinh Proxima b. (b) Tìm bán kính quỹ đạo của nó. (c) Nó nhận thông lượng bao nhiêu, theo đơn vị thông lượng mà Trái Đất nhận? (d) Tìm nhiệt độ cân bằng của nó với $A = 0.30$, và xét xem nó có nằm trong vùng ở được của @eq:exo-hz không.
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

## Những cách khác để tìm hành tinh

::: exercise exr:exo-pulsar-mass (Các hành tinh của một sao xung) {level=2 kind=computation}
Các xung của PSR B1257+12 đến sớm và muộn $\pm\qty{1.31}{ms}$ với chu kì 66,54 ngày [@konacki2003]. Lấy khối lượng của sao xung là $1.4\,M_\odot$. (a) Sao xung dịch đi bao xa dọc theo đường ngắm so với vị trí trung bình của nó? Đó là $a_\star \sin i$. (b) Tìm bán kính $a$ của quỹ đạo hành tinh. (c) Tìm $m \sin i$ theo khối lượng Trái Đất. (d) Quỹ đạo nghiêng một góc $i = \qty{53}{°}$. Tìm khối lượng thật.
:::

::: exercise exr:exo-contrast (Một hành tinh mờ đến đâu?) {level=2 kind=estimation}
Một hành tinh bán kính $R_\mathrm{p}$ ở khoảng cách $a$ phản xạ về phía ta khoảng $p\,(R_\mathrm{p}/a)^2$ ánh sáng của ngôi sao của nó, trong đó hệ số $p$ vào khoảng 0,5 với Sao Mộc và 0,37 với Trái Đất. (a) Tìm tỉ số này với Sao Mộc và với Trái Đất. (b) Tìm góc giữa mỗi hành tinh và Mặt Trời, nhìn từ $\qty{10}{pc}$. (c) Một hành tinh trẻ $1.2\,R_\mathrm{J}$ phát sáng ở $\qty{1000}{K}$ bên cạnh một ngôi sao $1.5\,R_\odot$ ở $\qty{7400}{K}$. Tìm tỉ số độ trưng của chúng theo @eq:str-luminosity-radius. (d) Vì sao ảnh chụp trực tiếp dùng hồng ngoại?
:::

## Cuộc điều tra

::: exercise exr:exo-archive (Thiên lệch của các lần đi qua) {level=2 kind=data}
Dùng tệp của Kho lưu trữ Ngoại hành tinh của NASA trong `data/A1/exoplanet-archive/`. (a) Trong số các hành tinh tìm ra nhờ lần đi qua, bao nhiêu phần có chu kì ngắn hơn 10 ngày? (b) Tính xác suất đi qua, $R_\star/a$, của một hành tinh có chu kì 4 ngày và 400 ngày quanh một ngôi sao giống Mặt Trời. (c) Một đợt tìm kiếm dài 27 ngày cần ít nhất hai lần đi qua. Nó tìm được những chu kì nào? (d) Giải thích tỉ lệ ở (a) bằng (b) và (c).
:::

::: exercise exr:exo-hot-jupiters (Vì sao Sao Mộc nóng đến trước) {level=1 kind=computation}
So sánh một hành tinh có khối lượng bằng Sao Mộc ở cách một ngôi sao giống Mặt Trời $\qty{0.05}{au}$ với chính Sao Mộc. (a) Tìm chu kì của mỗi hành tinh. (b) Tìm tỉ số các bán biên độ của chúng theo @eq:exo-k. (c) Tìm tỉ số xác suất đi qua của chúng. (d) Vì sao những hành tinh đầu tiên tìm thấy quanh các ngôi sao giống Mặt Trời lại là Sao Mộc nóng, dù chúng hiếm?
:::

## Có thể có sự sống không?

::: exercise exr:exo-teq-giants (Những hành tinh khổng lồ nóng) {level=1 kind=computation}
(a) 51 Pegasi có độ trưng $1.37\,L_\odot$, và hành tinh của nó có quỹ đạo ở $\qty{0.052}{au}$. Tìm nhiệt độ cân bằng của hành tinh với $A = 0.10$. (b) HD 209458 có $T_\star = \qty{6091}{K}$, và hành tinh của nó có $a/R_\star = 8.76$. Tìm nhiệt độ cân bằng của HD 209458 b với $A = 0$, theo dạng thứ hai của @eq:exo-teq.
:::

::: exercise exr:exo-zones (Ba vùng) {level=1 kind=computation}
@fig:exo-exr-zones cho thấy ba ngôi sao có độ trưng $0.20$, $1.0$ và $25\,L_\odot$. (a) Tìm các biên của vùng ở được của mỗi ngôi sao theo @eq:exo-hz. (b) Ngôi sao $0.20\,L_\odot$ có khối lượng $0.70\,M_\odot$. Tìm chu kì của một hành tinh ở giữa vùng của nó. (c) Ngôi sao $25\,L_\odot$ sẽ rời dãy chính sau khoảng 1 tỉ năm. Vì sao điều đó quan trọng với sự sống trên các hành tinh của nó?
:::

::: figure fig:exo-exr-zones {fig=a1-13-exr-zones width=1}
Vùng ở được của ba ngôi sao $0.20$, $1.0$ và $25\,L_\odot$, trên cùng một thang logarit của khoảng cách từ 0,1 đến 20 au.
:::

::: exercise exr:exo-scale-height (Không khí trong lần đi qua) {level=2 kind=computation}
(a) WASP-39 b có khối lượng $89.3\,M_\oplus$ và bán kính $14.3\,R_\oplus$. Không khí hiđrô và heli của nó, với $\mu = 2.3$, ở khoảng $\qty{1100}{K}$. Tìm gia tốc trọng trường và độ cao thang của nó theo @eq:exo-scale-height. (b) Tìm độ thay đổi của độ sâu ứng với mỗi độ cao thang, $2 R_\mathrm{p} H/R_\star^2$, với $R_\star = 0.939\,R_\odot$. (c) Làm lại với TRAPPIST-1 e, với $0.692\,M_\oplus$, $0.920\,R_\oplus$, không khí nitơ với $\mu = 28$ ở $\qty{250}{K}$, và $R_\star = 0.119\,R_\odot$. (d) Không khí nào dễ nghiên cứu hơn, và vì sao?
:::

## Bài thực hành

::: exercise exr:exo-lab-times (Chu kì từ các thời điểm) {level=1 kind=data}
Tám thời điểm giữa của các lần đi qua của HD 209458 b trong bài thực hành rơi vào các thời điểm, tính theo ngày, 2826,78091, 2830,30582, 2833,83044, 2837,35521, 2840,87987, 2844,40473, 2847,92942 và 2851,45407. (a) Tìm chu kì chỉ từ thời điểm đầu và thời điểm cuối. (b) Khớp một đường thẳng $t_n = T_0 + nP$ với cả tám thời điểm. (c) Vẽ các phần dư theo phút, như ở @fig:exo-exr-times. (d) Vì sao phép khớp cả tám thời điểm cho độ bất định nhỏ hơn so với chỉ dùng thời điểm đầu và cuối?
:::

::: figure fig:exo-exr-times {fig=a1-13-exr-times width=0.8}
Phần dư của tám thời điểm đi qua của HD 209458 b so với một đường thẳng, theo phút, theo số thứ tự của lần đi qua. Dữ liệu: TESS, dải 56.
:::

::: exercise exr:exo-lab-limb (Vì sao phép khớp đĩa sáng đều thất bại) {level=2 kind=computation}
Bài thực hành tìm được $k = 0.1219$, $b = 0.53$ và $u = 0.42$. (a) Ở giữa lần đi qua, hành tinh nằm cách tâm đĩa một khoảng $b$, nơi $\cos\theta = \sqrt{1 - b^2}$. Tìm độ sáng ở đó, $1 - u\,(1 - \cos\theta)$. (b) Độ sáng trung bình của cả đĩa là $1 - u/3$. Tìm tỉ số giữa độ sáng ở chỗ hành tinh và độ sáng trung bình. (c) Độ sâu ở giữa vào khoảng $k^2$ nhân với tỉ số này. So sánh nó với 1,61 phần trăm của bài thực hành. (d) Vì sao bước 4 của bài thực hành cho $k$ quá lớn?
:::

::: exercise exr:exo-program (Đường cong ánh sáng bằng chương trình) {level=3 kind=computation}
Viết một chương trình vẽ đường cong ánh sáng của một lần đi qua. Phủ đĩa hành tinh bằng một lưới ô vuông nhỏ. Cộng độ sáng $1 - u\,(1 - \cos\theta)$ của ngôi sao phía sau mỗi ô nằm trên đĩa sao, và chia cho ánh sáng của cả ngôi sao. (a) Với $u = 0$ và $k = 0.1$, kiểm tra rằng độ sâu bằng $k^2$ khi hành tinh nằm trọn trên đĩa. (b) Với $u = 0.6$ và $b = 0$, tìm độ sâu ở giữa và so sánh với $k^2$. (c) Tìm thời gian từ tiếp xúc thứ nhất đến tiếp xúc thứ tư với $a/R_\star = 10$, $P = \qty{3}{d}$ và $b = 0.5$, và so sánh với @eq:exo-duration.
:::
