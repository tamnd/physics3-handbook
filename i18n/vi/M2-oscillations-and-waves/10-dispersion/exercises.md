---
title: Bài tập
source: content/M2-oscillations-and-waves/10-dispersion/exercises.md
source_hash: "569abe0b"
translator: agent:m1ch13
reviewed_by: ""
---

Lấy $g = \const{g}$ trừ khi bài cho khác. Nước ở $\qty{20}{°C}$ có $\gamma_\mathrm{s} = \qty{0.0728}{N/m}$ và $\rho = \qty{998}{kg/m^3}$.

## Vận tốc pha, vận tốc nhóm và bó sóng

::: exercise exr:dsp-crystal-chain {level=1 kind=computation}
Một mô hình đơn giản của tinh thể là chuỗi hạt ở @eq:dsp-chain: các nguyên tử khối lượng $m = \qty{4.0e-26}{kg}$, cách nhau $a = \qty{0.25}{nm}$, nối với nhau bằng các liên kết có độ cứng $\kappa = \qty{10}{N/m}$. (a) Tìm tốc độ của sóng dài trên chuỗi. Các sóng này là âm thanh. (b) Tìm tần số cao nhất có thể truyền dọc theo chuỗi. (c) Tìm vận tốc pha và vận tốc nhóm của sóng có bước sóng $\lambda = 4a$. (d) Ở bước sóng nào thì vận tốc nhóm bằng một nửa tốc độ của sóng dài?
:::

::: exercise exr:dsp-power-law {level=1 kind=derivation}
Trong một khoảng số sóng nào đó, nhiều môi trường có hệ thức tán sắc dạng $\omega = Ck^n$, với $C$ và $n$ là các hằng số. (a) Chứng minh rằng $v_\mathrm{g} = n\,v_\mathrm{p}$. (b) @fig:dsp-exr-power-law vẽ bốn hệ thức như vậy đi qua cùng một điểm $(k_1, \omega_1)$. Những hệ thức nào có cùng vận tốc pha tại $k_1$? Hãy xếp chúng theo thứ tự vận tốc nhóm tại $k_1$. (c) Với $n$ nào thì một bó sóng giữ nguyên hình dạng? Giá trị $n$ nào ứng với nước sâu, giá trị nào ứng với một sợi dây?
:::

::: figure fig:dsp-exr-power-law {fig=m2-10-exr-power-law width=0.6}
Các hệ thức $\omega = \omega_1(k/k_1)^n$ ở @exr:dsp-power-law với bốn giá trị của $n$.
:::

::: exercise exr:dsp-pond-ripples {level=2 kind=estimation}
Một hòn đá rơi xuống một cái ao sâu và tạo ra một vòng sóng ngắn, bước sóng khoảng \qty{10}{cm}. Lúc đầu vòng sóng rộng khoảng \qty{20}{cm}: lấy $w_0 = \qty{20}{cm}$ là nửa độ rộng của nó ở mức $1/e$. Sóng dài \qty{10}{cm} là sóng trọng lực trên nước sâu, nên dùng $\omega^2 = gk$. Hãy ước lượng thời gian loe rộng, thời gian để vòng sóng tăng gấp đôi độ rộng, và quãng đường vòng sóng đi được trong thời gian đó. Có hợp lí không khi coi một đoạn ngắn của vòng sóng là một bó sóng thẳng?
:::

::: exercise exr:dsp-snapshots {level=2 kind=computation}
@fig:dsp-exr-snapshots là hai ảnh chụp nhanh của một sóng, chụp cách nhau $\qty{0.10}{s}$. Sóng là tổng của hai sóng điều hòa có số sóng gần nhau, như ở @eq:dsp-two-wave-sum. Một chấm đánh dấu một đỉnh sóng, và các vòng tròn rỗng đánh dấu các nút của đường bao. Thời gian giữa hai ảnh ngắn hơn nửa chu kì. (a) Đọc bước sóng của sóng mang và khoảng cách giữa hai nút, rồi tìm $\bar{k}$ và $\Delta k$. (b) Tìm $v_\mathrm{p}$ và $v_\mathrm{g}$ từ chuyển động của các dấu, rồi tìm $\bar{\omega}$ và $\Delta\omega$. (c) Đồ thị của $\omega(k)$ ở đây uốn cong lên hay xuống? Nếu $\omega = Ck^n$, như ở @exr:dsp-power-law, hãy tìm $n$.
:::

::: figure fig:dsp-exr-snapshots {fig=m2-10-exr-snapshots width=1}
Hai ảnh chụp nhanh ở @exr:dsp-snapshots. Các vạch nhỏ cách nhau \qty{1}{cm}.
:::

::: exercise exr:dsp-late-packet {level=3 kind=derivation}
Một bó sóng ngắn xuất phát tại $x = 0$ lúc $t = 0$. Rất lâu sau, nó đã loe rộng thành một đoàn sóng dài. (a) Viết pha của mỗi sóng trong @eq:dsp-packet là $\phi(k) = kx - \omega(k)t$. Khi $x$ và $t$ lớn, các sóng chỉ cộng cùng pha ở gần số sóng mà tại đó $\phi$ không thay đổi theo $k$. Chứng minh rằng các sóng tại vị trí $x$ ở thời điểm $t$ có số sóng $k$ thỏa mãn $v_\mathrm{g}(k) = x/t$. (b) Trên nước sâu, chứng minh rằng các sóng tới một phao ở khoảng cách $D$ tại thời điểm $t$ có chu kì $T = 4\pi D/(gt)$. (c) Một phao cách một cơn bão $\qty{3000}{km}$ ghi được sóng chu kì $\qty{20}{s}$ lúc $\qty{53.4}{h}$ sau cơn bão. Tìm chu kì lúc $\qty{80}{h}$ và lúc $\qty{100}{h}$, rồi so sánh với @fig:dsp-opening (b).
:::

## Dây cứng và sóng nước

::: exercise exr:dsp-guitar-string {level=1 kind=computation}
Dây Mi cao của một cây đàn guitar dây thép là một dây thép trơn có đường kính $d = \qty{0.25}{mm}$ và chiều dài $L = \qty{0.648}{m}$, được lên dây ở $f_1 = \qty{329.6}{Hz}$. Lấy $\rho = \qty{7860}{kg/m^3}$ và $Y = \qty{2.0e11}{Pa}$. (a) Tìm khối lượng trên một đơn vị chiều dài, tốc độ sóng và lực căng. (b) Tìm $B$ từ @eq:dsp-inharmonicity. (c) Họa âm thứ 10 cao hơn $10f_1$ bao nhiêu cent? So sánh $B$ với dây A4 của đàn piano ở @ex:dsp-piano-inharmonicity.
:::

::: exercise exr:dsp-partials-data {level=2 kind=data}
Fletcher, Blackham và Stratton đã đo 20 họa âm đầu tiên của nốt G2 trên một cây đàn piano [@fletcher1962, Table III]. Tính bằng hertz, chúng là: 98, 196, 294, 392, 492, 590, 689, 788, 889, 989, 1087, 1189, 1291, 1392, 1494, 1599, 1701, 1805, 1913, 2019. (a) Từ @eq:dsp-overtone-ratio, chứng tỏ rằng $(f_n/(nf_1))^2$ là một đường thẳng theo $n^2$, và tìm hệ số góc của nó. (b) @fig:dsp-exr-partials vẽ số liệu theo cách này. Tìm $B$ từ hệ số góc và so sánh với giá trị $B = 0{,}00015$ của các tác giả. (c) Các tần số được làm tròn đến hertz nguyên. Vì sao các họa âm thấp tản mát quanh đường thẳng nhiều hơn các họa âm cao?
:::

::: figure fig:dsp-exr-partials {fig=m2-10-exr-partials width=0.85}
Số liệu của @exr:dsp-partials-data: $(f_n/(nf_1))^2$ theo $n^2$ cho 20 họa âm đầu tiên của G2 [@fletcher1962, Table III].
:::

::: exercise exr:dsp-finite-depth-group {level=2 kind=derivation}
Xét sóng trọng lực trên nước có độ sâu $h$ bất kì, sao cho $\omega^2 = gk\tanh(kh)$ theo @eq:dsp-water khi bỏ qua sức căng mặt ngoài. (a) Chứng tỏ rằng
$$ v_\mathrm{g} = \frac{v_\mathrm{p}}{2}\left(1 + \frac{2kh}{\sinh(2kh)}\right). $$
(b) Chứng tỏ rằng biểu thức này cho $v_\mathrm{g} = v_\mathrm{p}/2$ ở nước sâu và $v_\mathrm{g} = v_\mathrm{p}$ ở nước nông. (c) Tìm $v_\mathrm{g}/v_\mathrm{p}$ tại $kh = 1$.
:::

::: exercise exr:dsp-tsunami-shelf {level=2 kind=computation}
Một sóng thần có chu kì 20 phút xuất phát từ nguồn ở @fig:dsp-exr-shelf. Nó đi qua $\qty{3000}{km}$ đại dương sâu $\qty{4000}{m}$, rồi qua một thềm lục địa rộng $\qty{200}{km}$ và sâu $\qty{100}{m}$, trước khi tới bờ. Bỏ qua sườn dốc giữa hai vùng. (a) Sóng thần mất bao lâu để tới bờ? (b) Tìm bước sóng của nó ngoài đại dương và trên thềm lục địa. Trên thềm lục địa nó còn là sóng trên nước nông không? (c) Chu kì không đổi khi sóng đi lên thềm lục địa. Giải thích vì sao, và bước sóng co lại bao nhiêu lần.
:::

::: figure fig:dsp-exr-shelf {fig=m2-10-exr-shelf width=0.9}
Đường đi của sóng thần ở @exr:dsp-tsunami-shelf, không theo tỉ lệ.
:::

::: exercise exr:dsp-octave-stretch {level=3 kind=estimation}
Một người lên dây bắt đầu từ một nốt C4 chính xác và lần lượt chỉnh C5, C6 và C7, mỗi lần theo quãng tám trong: âm cơ bản của nốt cao trùng với họa âm thứ hai của nốt thấp. Dùng quy tắc của Young (@ex:dsp-piano-inharmonicity), $B = 3{,}47 \times 10^{-4}$ tại C4 và gấp đôi sau mỗi tám nửa cung. Ước lượng C7 cao hơn tám lần tần số của C4 bao nhiêu cent.
:::

## Sóng lừng và vệt sóng sau tàu

::: exercise exr:dsp-swell-sixteen {level=1 kind=computation}
Một cơn bão tạo ra sóng lừng chu kì $\qty{16}{s}$ ở cách bờ biển $\qty{5000}{km}$. Đường đi là nước sâu. (a) Tìm vận tốc pha, vận tốc nhóm và bước sóng của sóng lừng. (b) Sóng lừng tới bờ sau cơn bão bao lâu? Cho đáp số theo giờ và theo ngày.
:::

::: exercise exr:dsp-two-buoys {level=2 kind=computation}
@fig:dsp-exr-two-buoys vẽ tần số đường gờ của sóng lừng tại hai phao A và B, do cùng một cơn bão, với thời gian tính bằng ngày kể từ 00:00 UTC ngày 1 tháng 3. (a) Tìm độ dốc của mỗi đường theo hertz mỗi ngày, và khoảng cách từ cơn bão tới mỗi phao. (b) Kéo dài mỗi đường tới $f = 0$ và tìm thời điểm có bão. Việc hai đường cho cùng một thời điểm cho bạn biết điều gì? (c) Sóng lừng chu kì $\qty{20}{s}$ tới phao A vào ngày 3,625. Chỉ dùng các khoảng cách ở câu (a) và thời điểm ở câu (b), hãy tìm lúc nó tới phao B. Sau đó kiểm tra lại đáp số trên đường B.
:::

::: figure fig:dsp-exr-two-buoys {fig=m2-10-exr-two-buoys width=0.85 alt="Tần số của đỉnh phổ sóng lừng theo thời gian tại hai phao A và B, cùng một cơn bão. Tại phao A, tần số leo theo một đường thẳng từ 0,040 hertz vào ngày 3,0 đến 0,080 hertz vào ngày 5,5. Tại phao B, nó leo theo một đường thoải hơn từ 0,040 hertz vào ngày 5,5 đến 0,080 hertz vào ngày 10,5."}
Đường gờ tính toán của sóng lừng tại hai phao do một cơn bão, dùng cho @exr:dsp-two-buoys. Thời gian $t$ tính bằng ngày kể từ 00:00 UTC ngày 1 tháng 3. Các chấm đánh dấu hai đầu của mỗi đường gờ.
:::

::: exercise exr:dsp-buoy-data {level=2 kind=data}
Dùng sóng lừng tại phao 46086 của @ex:dsp-swell-buoy. Trên đường khớp của @fig:dsp-buoy-fit, tần số đường gờ là $\qty{0.0521}{Hz}$ lúc 12:00 UTC ngày 27 tháng 11 năm 2024 và $\qty{0.0656}{Hz}$ lúc 12:00 UTC ngày 29 tháng 11. (a) Từ hai giá trị này, tìm khoảng cách $D$ tới cơn bão. (b) Tìm thời điểm có bão. (c) Đọc tệp `extract/spectra.csv` của bộ dữ liệu `data/M2/ndbc-spectra`. Tìm đường gờ như ở @sec:dsp-swell-buoy rồi khớp nó từ $t = \qty{30}{h}$ đến $t = \qty{108}{h}$, với $t = 0$ lúc 00:00 UTC ngày 26 tháng 11 năm 2024. $D$ thay đổi bao nhiêu, và sự thay đổi đó cho bạn biết điều gì?
:::

::: exercise exr:dsp-wake-photo {level=3 kind=context}
@fig:dsp-exr-wake-photo vẽ vệt sóng sau một chiếc thuyền nhỏ trên nước sâu, nhìn từ trên xuống, kèm một thước tỉ lệ. (a) Các đỉnh sóng ngang đường đi cách nhau $\qty{8.0}{m}$. Tìm tốc độ của thuyền. (b) Một người bạn đo được góc toàn phần của vệt sóng là $39^\circ$ và muốn tìm tốc độ của thuyền từ góc đó. Hãy giải thích vì sao cách này không dùng được ở nước sâu. (c) Thuyền dài $\qty{5}{m}$. Nó tăng tốc lên $\qty{10}{m/s}$. Tìm khoảng cách mới giữa các đỉnh sóng ngang đường đi, và cho biết kết quả của Rabaud và Moisy [@rabaud2013] khiến bạn chờ đợi điều gì về góc của các đỉnh sóng sáng nhất.
:::

::: figure fig:dsp-exr-wake-photo {fig=m2-10-exr-wake-photo width=0.85 alt="Hình nhìn từ trên xuống các sóng phía sau một chiếc thuyền đi sang phải trên nước sâu. Các đỉnh sóng cong lấp đầy một hình nêm phía sau thuyền. Trên đường đi, các đỉnh sóng ngang đường đi cách nhau 8,0 mét. Một thước tỉ lệ chỉ 10 mét."}
Vệt sóng sau chiếc thuyền của @exr:dsp-wake-photo, nhìn từ trên xuống (hình tính toán, không phải ảnh chụp). Thước chỉ $\qty{10}{m}$.
:::

## Thực hành

::: exercise exr:dsp-tray-depth {level=1 kind=computation}
Bài thực hành gợn sóng của @sec:dsp-ripple-lab dùng nước sâu $\qty{1.5}{cm}$ và coi nước là sâu đối với gợn sóng. (a) Tìm $\tanh(kh)$ cho gợn sóng dài nhất của số đọc mô phỏng, $\lambda = \qty{3.09}{cm}$. (b) Tìm bước sóng mà tại đó $\tanh(kh) = 0{,}95$. (c) Tìm tần số của sóng đó từ @eq:dsp-water, với $\tanh(kh) = 0{,}95$. Dưới khoảng tần số nào thì bài thực hành phải dùng hệ thức đầy đủ?
:::

::: exercise exr:dsp-ripple-strobe {level=2 kind=computation}
Một điện thoại quay phim gợn sóng của bài thực hành với 30 khung hình mỗi giây. (a) Âm có tần số $\qty{30}{Hz}$. Giải thích vì sao gợn sóng trông như đứng yên trong video. (b) Âm có tần số $\qty{31}{Hz}$, và gợn sóng có $\lambda = \qty{0.84}{cm}$. Các đỉnh sóng trông như chạy nhanh bao nhiêu trong video, và theo chiều nào? (c) Trả lời cùng câu hỏi đó cho $\qty{29}{Hz}$, khi $\lambda = \qty{0.88}{cm}$.
:::

::: exercise exr:dsp-ripple-soap {level=2 kind=data}
Phép khớp số đọc mô phỏng của @lab:dsp-ripples cho $\gamma_\mathrm{s} = \qty{0.0722}{N/m}$ với nước sạch. Sau đó một giọt nước rửa bát rơi vào khay, và gợn sóng ở $\qty{30}{Hz}$ có $\lambda = \qty{0.66}{cm}$ thay vì $\qty{0.85}{cm}$. (a) Dùng @eq:dsp-lab-line với $g = \const{g}$ để tìm sức căng mặt ngoài mới. (b) Tìm bước sóng và tốc độ của các gợn sóng chậm nhất lúc này, và so sánh chúng với kết quả của bài thực hành cho nước sạch. (c) Mỗi bước sóng có sai số 2 phần trăm. Chứng tỏ rằng âm $\qty{30}{Hz}$ cho $\gamma_\mathrm{s}$ chính xác hơn khoảng hai lần so với một âm $\qty{8}{Hz}$.
:::
