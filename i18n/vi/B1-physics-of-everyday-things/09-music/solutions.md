---
title: Lời giải
source: content/B1-physics-of-everyday-things/09-music/solutions.md
source_hash: "72fa8295"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mus-ready
1. Chu kì là $T_\mathrm{p} = \qty{60}{s}/25 = \qty{2.4}{s}$, và tần số là $f = 1/T_\mathrm{p} = \qty{0.42}{Hz}$.
2. $v = \qty{1000}{m}/\qty{2.9}{s} = \qty{340}{m/s}$, với hai chữ số có nghĩa.
3. Sợi dây giữ trọng lượng, nên $F_\mathrm{T} = mg = \qty{7.0}{kg} \times \const{g} = \qty{68.7}{N}$.
4. Tại $x = 0$, $\pi$ và $2\pi$.
5. $\log_{10} 1000 = 3$. Mỗi thừa số 10 ở $x$ thêm 1 vào $\log_{10} x$.
:::

::: answer chk:mus-sound
1. Dữ liệu cho $v = \qty{343.36}{m/s}$ ở $\qty{20}{°C}$, nên khoảng cách là $\qty{343.36}{m/s} \times \qty{6.0}{s} = \qty{2.1e3}{m}$, tức $\qty{2.1}{km}$. Quy tắc ba giây cho mỗi kilômét cho $\qty{2}{km}$.
2. Ở $\qty{0}{°C}$, $v = \qty{331.45}{m/s}$, và theo @eq:mus-wave-speed $\lambda = v/f = \qty{331.45}{m/s}/\qty{82.4}{Hz} = \qty{4.02}{m}$.
3. Hai mức chênh nhau 40 dB. Theo @eq:mus-decibel, điều đó là $20\log_{10}(p_1/p_2) = 40$, nên $p_1/p_2 = 10^2 = 100$. Đường phố có biên độ áp suất gấp 100 lần.
:::

::: answer chk:mus-strings
1. Sóng đi một vòng khứ hồi $2L$ trong mỗi chu kì, nên $v = 2Lf_1 = 2 \times \qty{0.650}{m} \times \qty{110}{Hz} = \qty{143}{m/s}$.
2. Theo @eq:mus-fundamental, thừa số là $\sqrt{70/60} = 1{,}080$, tăng 8,0 phần trăm.
3. Ở giữa dây, cách lược đàn $\qty{325}{mm}$, tại phím thứ mười hai. Ở đó chiều dài dao động bằng một nửa, nên tần số gấp đôi. Lực căng và mật độ khối lượng dài như nhau với cả hai chiều dài, nên chúng triệt tiêu trong tỉ số. Chỗ đó như nhau ở mọi lực căng.
:::

::: answer chk:mus-pipes
1. Theo @eq:mus-closed-pipe, ống kín có $L = v/(4f_1) = \qty{343}{m/s}/(4 \times \qty{220}{Hz}) = \qty{0.390}{m}$. Theo @eq:mus-open-pipe, ống hở có $L = v/(2f_1) = \qty{0.780}{m}$. Ống hở dài hơn, gấp 2 lần.
2. Một ống nghiệm kín ở đáy, nên nó là một ống kín có một đầu hở. Theo @eq:mus-end-correction, $L_\mathrm{eff} = \qty{0.15}{m} + 0{,}6 \times \qty{0.0080}{m} = \qty{0.1548}{m}$, và $f_1 = \qty{343}{m/s}/(4 \times \qty{0.1548}{m}) = \qty{554}{Hz}$.
3. Tần số tỉ lệ với $1/\sqrt{V}$. Nửa tần số cần thể tích gấp bốn lần.
:::

::: answer chk:mus-timbre
1. Một cú gảy ở $\beta = 1/3$ cho $\sin(n\pi/3) = 0$ khi $n$ là bội của 3. Các hoạ âm 3, 6, 9 và 12 bị thiếu.
2. Ở giữa dây, $\beta = 1/2$ và $\sin(5\pi/2) = 1$, nên $b_5/b_1 = 1/25$. Mức là $20\log_{10}(1/25) = -28{,}0$ dB.
3. Các đỉnh là các hoạ âm của $\qty{196}{Hz}$, nên cao độ là cao độ của $\qty{196}{Hz}$, nốt G3. Một cây guitar và một cây violin cho các đỉnh ở cùng bốn tần số. Độ cao của các đỉnh khác nhau, như ở @fig:mus-spectra.
:::

::: answer chk:mus-scales
1. Theo @eq:mus-beats, dây cách âm thoa $\qty{4}{Hz}$, ở $\qty{436}{Hz}$ hoặc $\qty{444}{Hz}$. Các phách không cho biết là bên nào.
2. Với $k = 3$, $f = \qty{440}{Hz} \times 2^{3/12} = \qty{523.25}{Hz}$. Đó là C5.
3. Bốn bước phía trên A3 cho $\qty{220}{Hz} \times 2^{4/12} = \qty{277.18}{Hz}$. Quãng ba bình quân cao hơn quãng ba thuần $\qty{2.18}{Hz}$.
:::

## Bài tập

::: answer exr:mus-thunder
(a) $\qty{337}{m/s}$. (b) $\qty{1.5}{km}$. (c) Quy tắc cho một khoảng cách ngắn hơn 1,2 phần trăm, khoảng $\qty{19}{m}$.
:::

::: solution exr:mus-thunder
(a) Ở $\qty{10}{°C}$ nhiệt độ tuyệt đối là $\qty{283.15}{K}$, nên @eq:mus-sound-speed cho
$$ v = \qty{331.45}{m/s} \times \sqrt{\frac{\qty{283.15}{K}}{\qty{273.15}{K}}} = \qty{337.46}{m/s} . $$
Dữ liệu cũng có $\qty{337.46}{m/s}$ ở $\qty{10}{°C}$.

(b) Ánh sáng tới ngay lập tức, nên âm thanh mất trọn $\qty{4.5}{s}$. Khoảng cách là $\qty{337.46}{m/s} \times \qty{4.5}{s} = \qty{1519}{m}$, tức $\qty{1.5}{km}$ với hai chữ số của thời gian.

(c) Quy tắc dùng ba giây cho mỗi kilômét, một tốc độ $\qty{333}{m/s}$. Tốc độ đó chậm 1,2 phần trăm, nên quy tắc cho $\qty{1.50}{km}$, ngắn khoảng $\qty{19}{m}$. Việc bạn đếm giây kém chắc chắn hơn thế nhiều, nên quy tắc là đủ tốt.
:::

::: answer exr:mus-sound-data
(a) $\qty{331.45}{m/s}$ và $\qty{349.15}{m/s}$, với tỉ số 1,0534. (b) Mô hình cho 1,0535. (c) 0,66 phần trăm. (d) $\qty{432.4}{Hz}$.
:::

::: solution exr:mus-sound-data
(a) Các hàng ở $\qty{0}{°C}$ và $\qty{30}{°C}$ cho $\qty{331.45}{m/s}$ và $\qty{349.15}{m/s}$ ở cột `c_dry`. Tỉ số của chúng là $349{,}15/331{,}45 = 1{,}0534$.

(b) Các nhiệt độ tuyệt đối là $\qty{273.15}{K}$ và $\qty{303.15}{K}$, và $\sqrt{303{,}15/273{,}15} = 1{,}0535$. Hai tỉ số khác nhau một phần mười nghìn, nên tốc độ trong không khí khô tỉ lệ với $\sqrt{T}$ tới độ chính xác đó, như @eq:mus-sound-speed cho biết.

(c) Cột `c_rh100` cho $\qty{351.47}{m/s}$ ở $\qty{30}{°C}$. Đó là nhiều hơn không khí khô $\qty{2.32}{m/s}$, tức $2{,}32/349{,}15 = 0{,}66$ phần trăm. Phân tử nước nhẹ hơn phân tử trung bình của không khí, nên không khí ẩm truyền âm nhanh hơn một chút.

(d) Cao độ của một cây sáo tỉ lệ với tốc độ âm thanh trong nó. Dữ liệu cho $\qty{343.36}{m/s}$ ở $\qty{20}{°C}$ và $\qty{337.46}{m/s}$ ở $\qty{10}{°C}$, nên nốt hạ xuống
$$ f = \qty{440}{Hz} \times \frac{337.46}{343.36} = \qty{432.4}{Hz} , $$
lệch thấp 1,7 phần trăm, gần một phần ba phím đàn. Khi chơi, hơi thở của người chơi làm ấm không khí trong cây sáo và bù một phần điều này.
:::

::: answer exr:mus-hearing
(a) $\qty{17}{m}$, $\qty{0.34}{m}$ và $\qty{1.7}{cm}$. (b) Hai sóng đầu dài hơn một cái đầu; sóng thứ ba ngắn hơn.
:::

::: solution exr:mus-hearing
(a) Theo @eq:mus-wave-speed, $\lambda = v/f$:
$$ \frac{\qty{343.36}{m/s}}{\qty{20}{Hz}} = \qty{17}{m} , \qquad \frac{\qty{343.36}{m/s}}{\qty{1.0e3}{Hz}} = \qty{0.34}{m} , \qquad \frac{\qty{343.36}{m/s}}{\qty{2.0e4}{Hz}} = \qty{0.017}{m} . $$

(b) Các sóng $\qty{20}{Hz}$ và $\qty{1.0}{kHz}$ dài hơn một cái đầu $\qty{0.18}{m}$, sóng thứ nhất dài hơn khoảng một trăm lần. Sóng $\qty{20}{kHz}$, ở $\qty{1.7}{cm}$, ngắn hơn mười lần. Một sóng dài uốn quanh cái đầu, còn một sóng ngắn bị nó chặn lại. Vì vậy một âm cao nghe nhỏ hơn ở tai quay đi khỏi nguồn.
:::

::: answer exr:mus-decibel
(a) $\qty{1.0}{Pa}$. (b) 316. (c) $1{,}97 \times 10^{-4}$.
:::

::: solution exr:mus-decibel
(a) Giải @eq:mus-decibel để tìm $p$: $p = p_0 \times 10^{L_p/20} = \qty{20}{µPa} \times 10^{94/20} = \qty{1.0}{Pa}$. Máy đo âm được kiểm tra bằng một nguồn có mức này.

(b) Hai mức chênh nhau 50 dB, nên $p_1/p_2 = 10^{50/20} = 316$.

(c) Ở 120 dB, $p = \qty{20}{µPa} \times 10^{6} = \qty{20}{Pa}$, và $\qty{20}{Pa}/\const{atm} = 1{,}97 \times 10^{-4}$. Ngay cả một âm làm đau tai cũng chỉ thay đổi áp suất của không khí hai phần mười nghìn.
:::

::: answer exr:mus-bass
(a) $\qty{71.2}{m/s}$. (b) $\qty{1.0e2}{N}$. (c) Một vật $\qty{10}{kg}$; khoảng 1,4 lần lực căng của một dây guitar.
:::

::: solution exr:mus-bass
(a) Sóng đi một vòng khứ hồi $2L$ trong mỗi chu kì, nên $v = 2Lf_1 = 2 \times \qty{0.864}{m} \times \qty{41.20}{Hz} = \qty{71.2}{m/s}$.

(b) Theo @eq:mus-string-speed, $F_\mathrm{T} = \mu v^2 = \qty{0.020}{kg/m} \times (\qty{71.2}{m/s})^2 = \qty{101}{N}$, tức $\qty{1.0e2}{N}$ với hai chữ số của khối lượng.

(c) $m = F_\mathrm{T}/g = \qty{101}{N}/\const{g} = \qty{10}{kg}$. Đó là $101/70 = 1{,}4$ lần lực căng của một dây guitar. Dây bass kêu thấp hơn dây E trầm của guitar một quãng tám. Nó đạt tới đó nhờ thêm chiều dài và thêm khối lượng, không phải nhờ một dây chùng.
:::

::: answer exr:mus-frets
(a) $0{,}94387^{12} = 0{,}5000$. (b) $\qty{36.5}{mm}$ và $\qty{325.0}{mm}$. (c) $\qty{34.4}{mm}$ và $\qty{19.3}{mm}$.
:::

::: solution exr:mus-frets
(a) Sau $j$ phím, chiều dài là $L_j = L \times (2^{-1/12})^j = L \times 2^{-j/12}$. Với $j = 12$, điều này là $L \times 2^{-1} = L/2$. Với thừa số đã làm tròn, $0{,}94387^{12} = 0{,}5000$.

(b) Phím $j$ cách lược đàn $L - L_j = L(1 - 2^{-j/12})$. Với $j = 1$, khoảng đó là $\qty{650}{mm} \times 0{,}05613 = \qty{36.5}{mm}$, và với $j = 12$ nó là $\qty{650}{mm} \times 0{,}5 = \qty{325.0}{mm}$.

(c) Phím thứ hai nằm ở $\qty{650}{mm} \times (1 - 2^{-2/12}) = \qty{70.9}{mm}$, nên khoảng cách thứ nhất là $\qty{34.4}{mm}$. Phím thứ mười một nằm ở $\qty{305.7}{mm}$, nên khoảng cách từ nó tới phím thứ mười hai là $\qty{19.3}{mm}$. Mỗi phím lấy đi cùng một tỉ lệ, 5,6 phần trăm, của chiều dài còn lại. Chiều dài còn lại ngắn dần khi bạn đi lên cần đàn. Vì vậy các khoảng cách co lại theo cùng thừa số $0{,}94387$ từ phím này tới phím kế tiếp.
:::

::: answer exr:mus-violin
(a) $\qty{0.600}{g/m}$. (b) $\qty{0.82}{mm}$. (c) Cách lược đàn $\qty{109}{mm}$.
:::

::: solution exr:mus-violin
(a) Theo @eq:mus-fundamental, $\mu = F_\mathrm{T}/(2Lf_1)^2 = \qty{50}{N}/(2 \times \qty{0.328}{m} \times \qty{440}{Hz})^2 = \qty{50}{N}/(\qty{288.6}{m/s})^2 = \qty{6.00e-4}{kg/m}$, tức $\qty{0.600}{g/m}$.

(b) Một dây tròn có độ rộng $d$ có $\mu = \rho\pi d^2/4$, nên
$$ d = \sqrt{\frac{4\mu}{\pi\rho}} = \sqrt{\frac{4 \times \qty{6.00e-4}{kg/m}}{\pi \times \qty{1140}{kg/m^3}}} = \qty{8.2e-4}{m} = \qty{0.82}{mm} . $$

(c) Tần số tỉ lệ với $1/L$, nên chiều dài dao động phải là $\qty{328}{mm} \times 440/659{,}3 = \qty{218.9}{mm}$. Ngón tay đặt cách lược đàn $\qty{328}{mm} - \qty{218.9}{mm} = \qty{109}{mm}$. Violin không có phím đàn, nên người chơi phải tìm chỗ này bằng tai.
:::

::: answer exr:mus-piano
(a) $\qty{6.17e-3}{kg/m}$ và $\qty{649}{N}$. (b) $3{,}9 \times 10^{-4}$. (c) 1,2 phần trăm, khoảng một phần năm phím đàn.
:::

::: solution exr:mus-piano
(a) $\mu = \rho\pi d^2/4 = \qty{7850}{kg/m^3} \times \pi \times (\qty{1.0e-3}{m})^2/4 = \qty{6.17e-3}{kg/m}$. Theo @eq:mus-fundamental,
$$ F_\mathrm{T} = \mu\,(2Lf_1)^2 = \qty{6.17e-3}{kg/m} \times (2 \times \qty{0.62}{m} \times \qty{261.6}{Hz})^2 = \qty{649}{N} , $$
gấp chín lần lực căng của một dây guitar.

(b) Theo @eq:mus-stiff,
$$ B = \frac{\pi^3 E d^4}{64\,F_\mathrm{T} L^2} = \frac{\pi^3 \times \qty{2.0e11}{Pa} \times (\qty{1.0e-3}{m})^4}{64 \times \qty{649}{N} \times (\qty{0.62}{m})^2} = 3.9 \times 10^{-4} . $$

(c) Với $n = 8$, $\sqrt{1 + Bn^2} = \sqrt{1 + 3{,}9 \times 10^{-4} \times 64} = 1{,}012$. Mode thứ tám lệch cao hơn $8f_1$ 1,2 phần trăm, một phần năm bước của một phím đàn. Một tai được luyện nghe ra điều đó, và vì vậy thợ lên dây kéo giãn các quãng tám của một cây piano.
:::

::: hint exr:mus-pulse-speed
Với người chạy, đoạn dây ở đỉnh chuyển động trên một đường tròn với tốc độ $v$, như một chiếc xe ở khúc cua. Khối lượng của nó là $\mu\,\Delta s$. Cung quay một góc $\Delta s/R$. Vậy dây ở mỗi đầu của đoạn nghiêng một nửa góc đó, và với một góc nhỏ $\sin x \approx x$.
:::

::: answer exr:mus-pulse-speed
(a) $\mu\,\Delta s\,v^2/R$. (b) $F_\mathrm{T}\,\Delta s/R$, hướng về tâm. (c) $v = \sqrt{F_\mathrm{T}/\mu}$.
:::

::: solution exr:mus-pulse-speed
(a) Đoạn dây có khối lượng $\mu\,\Delta s$ và chuyển động trên một đường tròn bán kính $R$ với tốc độ $v$. Một vật trên đường tròn cần một lực hướng về tâm bằng khối lượng của nó nhân $v^2/R$, nên đoạn dây cần
$$ F_\mathrm{c} = \frac{\mu\,\Delta s\,v^2}{R} . $$

(b) Cung quay một góc $\Delta s/R$. Ở mỗi đầu, lực căng kéo dọc theo dây, và dây nghiêng $\Delta s/(2R)$ dưới đường nằm ngang qua đỉnh. Các phần của hai lực kéo dọc theo đường đó triệt tiêu nhau. Các phần hướng về tâm cộng lại thành
$$ 2F_\mathrm{T}\sin\frac{\Delta s}{2R} \approx \frac{F_\mathrm{T}\,\Delta s}{R} . $$

(c) Lực kéo của lực căng là lực duy nhất theo phương ngang dây, nên nó phải cung cấp lực của (a):
$$ \frac{\mu\,\Delta s\,v^2}{R} = \frac{F_\mathrm{T}\,\Delta s}{R} , \qquad v = \sqrt{\frac{F_\mathrm{T}}{\mu}} . $$
Cả $\Delta s$ và $R$ đều triệt tiêu. Một chỗ uốn gắt và một chỗ uốn nhẹ chuyển động với cùng tốc độ. Vậy mọi phần của cái bướu chuyển động cùng nhau, và cái bướu giữ nguyên hình dạng. Đây là @eq:mus-string-speed. Lập luận cần một độ dốc nhỏ. Khi đó lực căng như nhau ở mọi chỗ, và đoạn dây chỉ chuyển động theo phương ngang đường của dây.
:::

::: answer exr:mus-two-pipes
(a) $\qty{429}{Hz}$, $\qty{858}{Hz}$ và $\qty{1.29}{kHz}$. (b) $\qty{214}{Hz}$, $\qty{643}{Hz}$ và $\qty{1.07}{kHz}$. (c) Không có tần số nào.
:::

::: solution exr:mus-two-pipes
(a) Theo @eq:mus-open-pipe, $f_n = nv/(2L) = n \times \qty{343}{m/s}/\qty{0.80}{m} = n \times \qty{428.75}{Hz}$. Vậy ba tần số đầu tiên là $\qty{429}{Hz}$, $\qty{858}{Hz}$ và $\qty{1.29}{kHz}$.

(b) Theo @eq:mus-closed-pipe, $f_n = nv/(4L) = n \times \qty{214.4}{Hz}$ với $n = 1, 3, 5$. Vậy chúng là $\qty{214}{Hz}$, $\qty{643}{Hz}$ và $\qty{1.07}{kHz}$.

(c) Không có tần số nào. Ống kín có các bội lẻ của $\qty{214.4}{Hz}$. Ống hở có các bội của $\qty{428.75}{Hz}$, tức các bội chẵn của $\qty{214.4}{Hz}$. Bịt một đầu hạ nốt xuống một quãng tám và cho một bộ tần số mới.
:::

::: answer exr:mus-resonance-tube
(a) $\lambda = \qty{0.670}{m}$ và $v = \qty{343}{m/s}$. (b) $\qty{8.5}{mm}$, so với $0{,}6r = \qty{9.0}{mm}$. (c) Hiệu chỉnh như nhau với cả hai chiều dài và triệt tiêu.
:::

::: solution exr:mus-resonance-tube
(a) Cột không khí là một ống bị nước đóng kín và hở ở miệng. Hai mode đầu tiên của nó chứa một phần tư và ba phần tư bước sóng giữa mặt nước và nút áp suất phía trên miệng ống. Nút đó nằm cao hơn miệng ống cùng một khoảng $e$ với cả hai mode, nên hai chiều dài là $\lambda/4 - e$ và $3\lambda/4 - e$. Chúng khác nhau $\lambda/2$, nên
$$ \lambda = 2 \times (\qty{0.494}{m} - \qty{0.159}{m}) = \qty{0.670}{m} , \qquad v = f\lambda = \qty{512}{Hz} \times \qty{0.670}{m} = \qty{343}{m/s} . $$
Đó là tốc độ âm thanh trong không khí ở $\qty{20}{°C}$.

(b) Một phần tư bước sóng là $\qty{0.1675}{m}$, nên $e = \qty{0.1675}{m} - \qty{0.159}{m} = \qty{0.0085}{m}$, tức $\qty{8.5}{mm}$. @eq:mus-end-correction cho $0{,}6 \times \qty{15}{mm} = \qty{9.0}{mm}$. Hai giá trị khác nhau nửa milimét, nhỏ hơn sai số khi đọc mỗi chiều dài.

(c) Cả hai chiều dài mang cùng $e$, nên hiệu $\ell_2 - \ell_1$ không chứa nó. Cách làm này không cần bán kính của ống cũng không cần quy tắc của @eq:mus-end-correction.
:::

::: answer exr:mus-organ
(a) $\qty{10.5}{m}$. (b) $\qty{5.25}{m}$. (c) Không, nó nằm dưới $\qty{20}{Hz}$. Người nghe cảm thấy nó như một nhịp rung và nghe các hoạ âm của nó.
:::

::: solution exr:mus-organ
(a) Theo @eq:mus-open-pipe với $n = 1$, $L = v/(2f_1) = \qty{343.36}{m/s}/(2 \times \qty{16.35}{Hz}) = \qty{10.5}{m}$, cao bằng một ngôi nhà ba tầng.

(b) Theo @eq:mus-closed-pipe với $n = 1$, $L = v/(4f_1) = \qty{5.25}{m}$, dài bằng một nửa.

(c) Tai trẻ nghe được từ khoảng $\qty{20}{Hz}$, nên tần số cơ bản nằm dưới vùng nghe được. Người nghe cảm thấy nó như một nhịp rung chậm ở sàn nhà và ghế ngồi. Tai nghe các hoạ âm của ống hở, ở $\qty{32.7}{Hz}$, $\qty{49.1}{Hz}$ và cao hơn, và nhận cao độ của chúng là nốt C trầm.
:::

::: answer exr:mus-bottle-organ
(a) $\qty{136}{Hz}$. (b) $\qty{0.19}{L}$. (c) Khoảng $\qty{0.31}{L}$ nước. Quá nhiều nước làm nốt cao hơn A3.
:::

::: solution exr:mus-bottle-organ
(a) Cổ chai có $A = \pi r^2 = \pi \times (\qty{0.0090}{m})^2 = \qty{2.545e-4}{m^2}$ và $L_\mathrm{eff} = \qty{0.070}{m} + 1{,}4 \times \qty{0.0090}{m} = \qty{0.0826}{m}$. Với $V = \qty{5.0e-4}{m^3}$, @eq:mus-helmholtz cho
$$ f = \frac{\qty{343}{m/s}}{2\pi}\sqrt{\frac{\qty{2.545e-4}{m^2}}{\qty{5.0e-4}{m^3} \times \qty{0.0826}{m}}} = \qty{136}{Hz} . $$

(b) Giải @eq:mus-helmholtz để tìm thể tích:
$$ V = \frac{A}{L_\mathrm{eff}}\left(\frac{v}{2\pi f}\right)^2 = \frac{\qty{2.545e-4}{m^2}}{\qty{0.0826}{m}} \times \left(\frac{\qty{343}{m/s}}{2\pi \times \qty{220}{Hz}}\right)^2 = \qty{1.9e-4}{m^3} , $$
tức $\qty{0.19}{L}$.

(c) Nước phải chiếm $\qty{0.50}{L} - \qty{0.19}{L} = \qty{0.31}{L}$. Quá nhiều nước để lại ít không khí hơn, nên nốt vượt lên trên A3, và bạn đổ bớt ra một chút. Khi thân chai gần đầy, không khí không còn hoạt động như một lò xo dưới một cái nút, và mô hình không còn đúng.
:::

::: answer exr:mus-pluck-fifth
(a) Các hoạ âm 5 và 10. (b) $-7{,}9$ dB và $-14{,}9$ dB. (c) Cách một trong hai đầu $\qty{217}{mm}$.
:::

::: solution exr:mus-pluck-fifth
(a) Cú gảy ở $\beta = \qty{130}{mm}/\qty{650}{mm} = 0{,}2 = 1/5$. Trong @eq:mus-pluck, $\sin(n\pi/5) = 0$ khi $n$ là bội của 5. Trong mười hai hoạ âm đầu tiên, các hoạ âm 5 và 10 bị thiếu.

(b) Thừa số đứng trước hàm sin như nhau với mọi $n$, nên nó triệt tiêu trong một tỉ số. Còn lại
$$ \frac{b_n}{b_1} = \frac{\sin(n\pi\beta)}{n^2 \sin(\pi\beta)} . $$
Với $\sin 36° = 0{,}5878$ và $\sin 72° = \sin 108° = 0{,}9511$, hoạ âm thứ hai có $0{,}9511/(4 \times 0{,}5878) = 0{,}405$. Hoạ âm thứ ba có $0{,}9511/(9 \times 0{,}5878) = 0{,}180$. Tính bằng đêxiben, chúng là $20\log_{10} 0{,}405 = -7{,}9$ dB và $20\log_{10} 0{,}180 = -14{,}9$ dB.

(c) Hoạ âm thứ ba bị thiếu khi $\sin(3\pi\beta) = 0$, nên $\beta = 1/3$ hoặc $2/3$. Cả hai đều ở một phần ba quãng đường tính từ một đầu: cách ngựa đàn hoặc cách lược đàn $\qty{650}{mm}/3 = \qty{217}{mm}$.
:::

::: answer exr:mus-spectra-data
(a) Sáo 4, clarinet 5, violin 7, guitar 7. (b) Mười trong mười hai hoạ âm cho $\qty{442.50}{Hz}$; các hoạ âm 2 và 9 cho nhiều hơn 0,1 phần trăm. (c) 0,56.
:::

::: solution exr:mus-spectra-data
(a) Một mức từ $-20$ dB trở lên nằm trong khoảng 20 dB dưới hoạ âm mạnh nhất, hoạ âm này ở 0 dB.

- Sáo có các hoạ âm 1, 2, 3 và 6 trên $-20$ dB. Hoạ âm thứ tư của nó ở $-20{,}3$ dB, nằm ngoài 0,3 dB. Vậy là 4.
- Clarinet có năm hoạ âm đầu tiên, từ 0 dB tới $-18{,}5$ dB. Vậy là 5.
- Violin có bảy hoạ âm đầu tiên, từ 0 dB tới $-14{,}8$ dB. Vậy là 7.
- Guitar có các hoạ âm từ 1 tới 6 và hoạ âm thứ tám, ở $-19{,}7$ dB. Vậy là 7.

Sáo có ít hoạ âm mạnh nhất, nên nó nghe trong nhất trong bốn nhạc cụ.

(b) Mười thương số bằng $\qty{442.50}{Hz}$, tần số cơ bản đo được. Các hoạ âm 2 và 9 cho $\qty{885.9}{Hz}/2 = \qty{442.95}{Hz}$ và $\qty{3986.5}{Hz}/9 = \qty{442.94}{Hz}$. Chúng lệch $\qty{0.45}{Hz}$, tức 0,1 phần trăm. Các hoạ âm của một dây được kéo vĩ là bội nguyên của tần số cơ bản, tới độ chính xác này.

(c) Một mức $-5{,}0$ dB nghĩa là $20\log_{10}(b_1/b_\mathrm{max}) = -5{,}0$, nên $b_1/b_\mathrm{max} = 10^{-5{,}0/20} = 0{,}56$. Hoạ âm thứ nhất của sáo có biên độ lớn hơn một nửa biên độ hoạ âm thứ hai của nó một chút.
:::

::: answer exr:mus-decay-data
(a) $\qty{13.9}{dB/s}$. (b) $\qty{4.3}{s}$. (c) Ở $\qty{1.175}{s}$ và $\qty{1.275}{s}$; tần số cơ bản kéo dài lâu nhất, tới $\qty{3.075}{s}$.
:::

::: solution exr:mus-decay-data
(a) Bảng cho $-13{,}9$ dB ở $\qty{0.525}{s}$ và $-41{,}7$ dB ở $\qty{2.525}{s}$. Mức giảm là $\qty{27.8}{dB}$ trong $\qty{2.000}{s}$, tức $\qty{13.9}{dB/s}$.

(b) Với tốc độ này, giảm 60 dB mất $\qty{60}{dB}/(\qty{13.9}{dB/s}) = \qty{4.3}{s}$. Bản thu chạm tới mức nhiễu của nó sớm hơn, vì ở $\qty{0.525}{s}$ nốt chỉ cao hơn mức nhiễu khoảng 46 dB.

(c) Cột `h2_dB` lần đầu đọc $-60$ ở $\qty{1.175}{s}$, và `h3_dB` lần đầu đọc $-60$ ở $\qty{1.275}{s}$. Tần số cơ bản lần đầu đọc $-60$ ở $\qty{3.075}{s}$, nên nó kéo dài lâu nhất. Các hoạ âm cao tắt trước, như @sec:mus-timbre nói.
:::

::: answer exr:mus-phone
(a) $\qty{147}{Hz}$. (b) D3. (c) Một cây clarinet, nhạc cụ hoạt động như một ống kín một đầu.
:::

::: solution exr:mus-phone
(a) Các đỉnh ở 147, 294, 441 Hz và tiếp tục, mỗi đỉnh cao hơn đỉnh trước $\qty{147}{Hz}$. Chúng là các bội nguyên của $\qty{147}{Hz}$, nên đó là tần số cơ bản.

(b) Giải @eq:mus-equal để tìm số bước:
$$ k = 12\log_2\frac{\qty{147}{Hz}}{\qty{440}{Hz}} = -18.98 . $$
Số nguyên gần nhất là $k = -19$, cho $\qty{440}{Hz} \times 2^{-19/12} = \qty{146.83}{Hz}$. Đó là D3, thấp hơn A4 mười chín bước.

(c) Một ống kín một đầu chỉ có các hoạ âm lẻ, theo @eq:mus-closed-pipe. Một cây clarinet hoạt động như một ống như thế, kín ở lưỡi gà, như @sec:mus-pipes nói. Nốt thấp nhất của nó gần D3, nên nó có thể đã chơi nốt này. Một cây sáo hở cả hai đầu và sẽ cho các hoạ âm chẵn mạnh.
:::

::: answer exr:mus-fork-tuning
(a) $\qty{109.5}{Hz}$ hoặc $\qty{110.5}{Hz}$. (b) $\qty{110.5}{Hz}$. (c) Giảm lực căng 0,90 phần trăm.
:::

::: solution exr:mus-fork-tuning
(a) Hai phách mỗi giây đặt hoạ âm thứ tư cách âm thoa $\qty{2}{Hz}$, ở $\qty{438}{Hz}$ hoặc $\qty{442}{Hz}$. Tần số cơ bản bằng một phần tư số đó, $\qty{109.5}{Hz}$ hoặc $\qty{110.5}{Hz}$.

(b) Lực căng lớn hơn làm cao độ tăng. Nếu hoạ âm thứ tư đã ở $\qty{438}{Hz}$, nó sẽ dịch về phía âm thoa, và các phách sẽ chậm lại. Chúng nhanh hơn, nên hoạ âm đã ở $\qty{442}{Hz}$, và dây ở $\qty{110.5}{Hz}$.

(c) Theo @eq:mus-fundamental, tần số tỉ lệ với $\sqrt{F_\mathrm{T}}$, nên lực căng tỉ lệ với $f^2$. Lực căng mới bằng $(110{,}00/110{,}5)^2 = 0{,}991$ lần lực căng cũ. Từ $\qty{110.5}{Hz}$, cô phải giảm nó 0,90 phần trăm, và thêm một chút nữa để bù lại lần vặn khóa đầu tiên.
:::

::: answer exr:mus-thirds
(a) $\qty{275.00}{Hz}$ và $\qty{277.18}{Hz}$. (b) Lên dây thuần không có phách; luật bình quân cho $\qty{8.73}{Hz}$. (c) Lên dây thuần không có phách; luật bình quân cho $\qty{0.74}{Hz}$.
:::

::: solution exr:mus-thirds
(a) Quãng ba thuần là $\qty{220}{Hz} \times 5/4 = \qty{275.00}{Hz}$. Theo @eq:mus-equal, bốn bước lên cho $\qty{220}{Hz} \times 2^{4/12} = \qty{277.18}{Hz}$.

(b) Hoạ âm thứ năm của A3 là $5 \times \qty{220}{Hz} = \qty{1100}{Hz}$. Khi lên dây thuần, hoạ âm thứ tư của C thăng 4 cũng là $4 \times \qty{275}{Hz} = \qty{1100}{Hz}$, và không có phách. Theo luật bình quân, nó là $4 \times \qty{277.18}{Hz} = \qty{1108.73}{Hz}$. Theo @eq:mus-beats, chúng tạo phách ở $\qty{8.73}{Hz}$.

(c) Hoạ âm thứ ba của A3 là $\qty{660}{Hz}$. Nốt E4 thuần là $\qty{330}{Hz}$, hoạ âm thứ hai của nó cũng là $\qty{660}{Hz}$, không có phách. Bảy bước bình quân cho $\qty{220}{Hz} \times 2^{7/12} = \qty{329.63}{Hz}$, với hoạ âm thứ hai ở $\qty{659.26}{Hz}$. Chúng tạo phách ở $\qty{0.74}{Hz}$, một lần trong hơn một giây. Đó là một đợt to lên chậm, khó nghe. Quãng ba bình quân tạo hơn tám phách mỗi giây, và tai nghe điều đó thành độ gợn.
:::

::: answer exr:mus-comma
(a) Một số lẻ không thể bằng một số chẵn. (b) 1,013643, tức 0,235 của một bước. (c) Hẹp hơn theo hệ số 1,00113, tức 0,113 phần trăm.
:::

::: hint exr:mus-comma
Với (a), hãy viết chồng quãng năm thành $(3/2)^p = 2^q$ và khử các phân số. Rồi hỏi mỗi vế là số lẻ hay số chẵn.
:::

::: solution exr:mus-comma
(a) Giả sử $(3/2)^p = 2^q$. Nhân cả hai vế với $2^p$:
$$ 3^p = 2^{p+q} . $$
Vế trái là một tích của các số 3, nên nó lẻ. Vế phải có $p + q \ge 1$, nên nó chẵn. Không số lẻ nào bằng một số chẵn, nên không có $p$ và $q$ nào như thế.

(b) Hệ số là $(3/2)^{12}/2^7 = 3^{12}/2^{19} = 531441/524288 = 1{,}013643$. Một bước của luật bình quân là hệ số $2^{1/12}$. Số bước là lôgarit theo cơ số đó:
$$ 12\log_2 1.013643 = 0.235 . $$
Vậy mười hai quãng năm thuần vượt bảy quãng tám ít hơn một phần tư bước một chút, như @fig:mus-fifths cho thấy.

(c) Chia một quãng năm thuần cho một quãng năm bình quân, rồi nâng kết quả lên lũy thừa mười hai:
$$ \left(\frac{3/2}{2^{7/12}}\right)^{12} = \frac{(3/2)^{12}}{2^7} = 1.013643 . $$
Vậy tỉ số là căn bậc mười hai của hệ số ở (b), $1{,}013643^{1/12} = 1{,}00113$. Mỗi quãng năm bình quân hẹp hơn $3/2$ một lượng 0,113 phần trăm. Giá trị của nó là $1{,}5/1{,}00113 = 1{,}49831$, giống như ở @sec:mus-scales, nơi hiệu được làm tròn thành 0,11 phần trăm.
:::

::: answer exr:mus-lab-high-e
(a) $\qty{0.398}{g/m}$. (b) $\qty{2.83}{kg}$, nằm trong tải an toàn $\qty{6}{kg}$. (c) $\qty{41.8}{Hz/N^{1/2}}$.
:::

::: solution exr:mus-lab-high-e
(a) Như trong bài thực hành, $\mu = \rho\pi d^2/4$ với $\rho = \qty{7850}{kg/m^3}$:
$$ \mu = \qty{7850}{kg/m^3} \times \frac{\pi \times (\qty{0.254e-3}{m})^2}{4} = \qty{3.98e-4}{kg/m} , $$
tức $\qty{0.398}{g/m}$.

(b) Giải @eq:mus-fundamental để tìm lực căng:
$$ F_\mathrm{T} = \mu\,(2Lf_1)^2 = \qty{3.98e-4}{kg/m} \times (2 \times \qty{0.600}{m} \times \qty{220}{Hz})^2 = \qty{27.7}{N} . $$
Cái xô và vật nặng trong nó phải có khối lượng $m = F_\mathrm{T}/g = \qty{27.7}{N}/\const{g} = \qty{2.83}{kg}$. Số đó nhỏ hơn một nửa tải an toàn $\qty{6}{kg}$.

(c) Theo @eq:mus-fundamental, $f_1 = \sqrt{F_\mathrm{T}}/(2L\sqrt{\mu})$. Hệ số góc là
$$ s = \frac{1}{2L\sqrt{\mu}} = \frac{1}{2 \times \qty{0.600}{m} \times \sqrt{\qty{3.98e-4}{kg/m}}} = \qty{41.8}{Hz/N^{1/2}} . $$
Dây mảnh có mật độ khối lượng dài bằng 0,346 lần của dây G trong bài thực hành, nên hệ số góc của nó dốc gấp $1/\sqrt{0{,}346} = 1{,}70$ lần.
:::
