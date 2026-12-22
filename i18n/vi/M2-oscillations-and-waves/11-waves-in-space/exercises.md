---
title: Bài tập
source: content/M2-oscillations-and-waves/11-waves-in-space/exercises.md
source_hash: "744da84a"
translator: agent:m1ch13
reviewed_by: ""
---

Lấy tốc độ âm $v = \qty{343}{m/s}$ và không khí lặng, trừ khi bài toán nói khác.

## Màng và trống

::: exercise exr:wsp-soap-film {level=1 kind=computation}
Một màng xà phòng phủ kín một khung dây hình vuông cạnh $\qty{0.10}{m}$. Dung dịch xà phòng có sức căng mặt ngoài $\qty{0.025}{N/m}$. Màng có hai mặt, nên lực căng trên một đơn vị chiều dài của nó là $S = \qty{0.050}{N/m}$. Màng dày khoảng $\qty{1}{\mu m}$, nên khối lượng trên một đơn vị diện tích của nó là $\sigma = \qty{1.0e-3}{kg/m^2}$. (a) Tìm tốc độ sóng trên màng. (b) Tìm tần số của các mode (1, 1) và (2, 1). (c) Không khí sát màng chuyển động cùng màng. Một lớp không khí dày khoảng $\qty{1}{cm}$ ở mỗi bên có khối lượng trên một đơn vị diện tích khoảng $\qty{0.024}{kg/m^2}$. So sánh giá trị này với $\sigma$, và cho biết nó làm gì với các tần số của một màng thật.
:::

::: exercise exr:wsp-rect-2to1 {level=2 kind=computation}
Một màng được căng trên một khung $L_x = \qty{0.40}{m}$ nhân $L_y = \qty{0.20}{m}$, với tốc độ sóng $v = \qty{75.6}{m/s}$ của @ex:wsp-rect-frequencies. (a) Tìm $f_{11}$. (b) Chứng tỏ rằng với khung này $f_{mn}/f_{11} = \sqrt{(m^2 + 4n^2)/5}$. (c) Liệt kê các mode có $f_{mn} \le 2{,}3 f_{11}$ theo thứ tự tần số, mỗi mode kèm $f_{mn}/f_{11}$. (d) Hai trong các mode này có cùng tần số. Gọi tên chúng, tìm tần số đó, và vẽ các đường nút của chúng. Vì sao chúng có cùng tần số?
:::

::: exercise exr:wsp-square-13 {level=2 kind=derivation}
Một màng hình vuông có cạnh $L$ và tốc độ sóng $v$. (a) Chứng tỏ rằng các mode (1, 3) và (3, 1) có cùng tần số, và tìm tần số đó. (b) @fig:wsp-exr-square-13 cho thấy hai tổ hợp $z = \sin(\pi x/L)\sin(3\pi y/L) \pm \sin(3\pi x/L)\sin(\pi y/L)$ tại một thời điểm. Dùng $\sin 3u = \sin u\,(3 - 4\sin^2 u)$ để tìm các đường nút của mỗi tổ hợp, và cho biết hình nào là tổng, hình nào là hiệu. (c) Chứng tỏ rằng đường cong nút kín cắt đường thẳng $y = L/2$ tại $x = L/4$ và $x = 3L/4$.
:::

::: figure fig:wsp-exr-square-13 {fig=m2-11-exr-square-13 width=0.62}
Hai tổ hợp của các mode (1, 3) và (3, 1) của một màng hình vuông, nhìn từ trên xuống. Hình nào là tổng?
:::

::: exercise exr:wsp-drum-pattern {level=1 kind=computation}
@fig:wsp-exr-drum-pattern cho thấy ba mode của một mặt trống tròn, nhìn từ trên xuống. (a) Gọi tên mỗi mode là $(m, n)$, với vành được tính là một đường tròn nút. (b) Các nghiệm $j_{41} = 7{,}588$, $j_{22} = 8{,}417$ và $j_{03} = 8{,}654$ thuộc về các mode này. Tìm $f_{mn}/f_{01}$ cho mỗi mode. (c) Tìm ba tần số đó cho trống của @ex:wsp-drum-lowest, với $f_{01} = \qty{193}{Hz}$. (d) Tìm bán kính của đường tròn nút bên trong của hình (b), tính theo phần của $R$.
:::

::: figure fig:wsp-exr-drum-pattern {fig=m2-11-exr-drum-pattern width=0.8}
Ba mode của một mặt trống tròn, nhìn từ trên xuống, với các đường nút nét đứt. Tên của các mode là để bạn tìm.
:::

::: exercise exr:wsp-drum-tune {level=2 kind=computation}
Một trống tom sàn có mặt trống bán kính $\qty{0.18}{m}$ với $\sigma = \qty{0.35}{kg/m^2}$. Một tay trống lên dây cho nó sao cho mode thấp nhất ở $\qty{147}{Hz}$, nốt D3. (a) Tìm tốc độ sóng và lực căng trên một đơn vị chiều dài $S$. (b) Tay trống mong rằng trống cũng phát ra quãng tám, $\qty{294}{Hz}$. Tìm tần số của các mode (1, 1), (2, 1) và (0, 2). Mode nào gần $\qty{294}{Hz}$ nhất, và nó lệch bao nhiêu phần trăm? (c) Tay trống có thể thay đổi $S$ để một mode rơi đúng vào quãng tám của mode thấp nhất không? Giải thích.
:::

::: exercise exr:wsp-timpani-data {level=3 kind=data}
Các mode đo được (1, 1), (2, 1), (3, 1) và (4, 1) của một trống định âm có tần số bằng 1; 1,50; 1,98 và 2,44 lần tần số của mode (1, 1) [@fletcher1998]. (a) Dùng các nghiệm $j_{11} = 3{,}832$, $j_{21} = 5{,}136$, $j_{31} = 6{,}380$ và $j_{41} = 7{,}588$ để tìm các tỉ số đó cho một màng lí tưởng. Mỗi tỉ số đo được lớn hơn tỉ số lí tưởng bao nhiêu lần? (b) Giả sử các mode đo được là các họa âm $2, 3, 4, 5$ của một tần số $c\,f_{11}$. Tìm giá trị $c$ khớp nhất theo nghĩa bình phương tối thiểu, và độ lệch của mỗi tỉ số đo được so với $kc$, tính theo phần trăm. (c) Không khí bên ngoài mặt trống chuyển động cùng nó và làm tăng khối lượng trên một đơn vị diện tích của nó. Một vùng của mặt trống chuyển động theo một chiều phải đẩy không khí ra chỗ khác; bên cạnh một vùng chuyển động theo chiều ngược lại, không khí chỉ cần chảy ngang một đoạn ngắn. Dùng điều này để giải thích vì sao các tỉ số đo được ở (a) lớn hơn các tỉ số lí tưởng, và vì sao độ chênh tăng theo $m$.
:::

## Sóng phẳng và sóng cầu

::: exercise exr:wsp-plane-wave-vector {level=1 kind=computation}
Một sóng âm phẳng trong không khí có vectơ sóng $\mathbf{k} = \qty{(12, 16, 0)}{rad/m}$. (a) Tìm số sóng và bước sóng của nó. (b) Tìm tần số của nó. (c) Tìm góc giữa hướng truyền của nó và trục $x$. (d) Viết $\psi(\mathbf{r}, t)$ cho sóng này với biên độ $A$.
:::

::: exercise exr:wsp-two-meters {level=2 kind=computation}
Một nguồn nhỏ bức xạ đều theo mọi hướng trong không khí thoáng. Hai máy đo A và B nằm trên cùng một đường thẳng đi từ nguồn, B xa hơn A một khoảng $\qty{4.0}{m}$, như trên @fig:wsp-exr-two-meters. A chỉ $\qty{2.0e-3}{W/m^2}$ và B chỉ $\qty{5.0e-4}{W/m^2}$. (a) Tìm khoảng cách từ nguồn tới A. (b) Tìm công suất của nguồn.
:::

::: figure fig:wsp-exr-two-meters {fig=m2-11-exr-two-meters width=0.7}
Nguồn $S$ và hai máy đo của @exr:wsp-two-meters. Khoảng cách từ $S$ tới A chưa biết.
:::

::: exercise exr:wsp-voice-estimate {level=1 kind=estimation}
Tiếng nói chuyện bình thường cho cường độ khoảng $\qty{1e-6}{W/m^2}$ ở cách miệng $\qty{1}{m}$, và một tiếng hét to cho khoảng $\qty{1e-3}{W/m^2}$. Coi cái đầu là một nguồn nhỏ bức xạ đều. (a) Ước lượng công suất âm của giọng nói khi nói chuyện và khi hét. (b) Một sân vận động có 50 000 người cùng hét một lúc. Ước lượng tổng công suất âm của họ và so sánh nó với một bóng đèn $\qty{60}{W}$.
:::

::: exercise exr:wsp-air-absorption {level=2 kind=context}
Sét đánh ở cách bạn $\qty{2.0}{km}$. Trong không khí ở $\qty{20}{°C}$ và độ ẩm tương đối $\qty{50}{%}$, hệ số hấp thụ của cường độ là $\alpha = \qty{1.07e-3}{m^{-1}}$ ở $\qty{1}{kHz}$ và $\alpha = \qty{0.0242}{m^{-1}}$ ở $\qty{8}{kHz}$. (a) Riêng sự lan rộng làm cường độ giảm đi bao nhiêu lần giữa $\qty{10}{m}$ và $\qty{2.0}{km}$ tính từ tia chớp? (b) Sự hấp thụ làm cường độ giảm đi bao nhiêu lần trên quãng đường $\qty{2.0}{km}$, ở mỗi tần số? (c) Dùng (b) để giải thích vì sao sấm ở xa là một tiếng ầm ì trầm, còn sấm ở gần là một tiếng nổ đanh.
:::

## Hiệu ứng Doppler

::: exercise exr:wsp-ambulance {level=1 kind=computation}
Một xe cứu thương có còi $\qty{700}{Hz}$ chạy với tốc độ $\qty{25}{m/s}$ trên một con đường thẳng. (a) Bạn đứng yên bên đường, ở xa phía trước xe. Bạn nghe thấy tần số nào khi xe tiến về phía bạn? (b) Bạn nghe thấy gì sau khi xe đi qua và chạy ra xa? (c) Xe cứu thương đỗ lại, và bạn lái xe về phía nó với tốc độ $\qty{25}{m/s}$. Bạn nghe thấy gì? Vì sao đáp số không giống như ở (a)?
:::

::: exercise exr:wsp-bat-echo {level=2 kind=computation}
Một con dơi bay với tốc độ $\qty{5.0}{m/s}$ thẳng về phía một bức tường và phát ra một tiếng kêu $\qty{40.0}{kHz}$, như trên @fig:wsp-exr-bat-wall. (a) Tìm tần số tới bức tường. (b) Bức tường phản xạ âm như một nguồn đứng yên có tần số của (a). Tìm tần số của tiếng vọng mà con dơi nghe thấy. (c) Chứng tỏ rằng với tốc độ của dơi $u \ll v$, độ dịch của tiếng vọng xấp xỉ $2uf/v$, và so sánh nó với độ dịch của (b).
:::

::: figure fig:wsp-exr-bat-wall {fig=m2-11-exr-bat-wall width=0.7}
Con dơi của @exr:wsp-bat-echo, tiếng kêu của nó tới bức tường và tiếng vọng trở lại.
:::

::: exercise exr:wsp-car-closest {level=3 kind=derivation}
Một chiếc xe có còi tần số $f$ chạy với tốc độ $v_\mathrm{src}$ dọc một con đường thẳng và đi qua một người nghe ở khoảng cách gần nhất $d$, như trên @fig:wsp-car-pass. Xe ở gần nhất lúc $t = 0$. Dùng @eq:wsp-doppler-angle với góc $\theta$ ở thời điểm âm rời xe. (a) Chứng tỏ rằng người nghe nghe đúng tần số $f$ ở thời điểm $t = d/v$. (b) Chứng tỏ rằng lúc $t = 0$, khi xe ở gần nhất, người nghe nghe thấy $f/(1 - v_\mathrm{src}^2/v^2)$, dù $d$ bằng bao nhiêu. (c) Tìm các giá trị này cho chiếc xe của @ex:wsp-car-horn và $d = \qty{5.0}{m}$.
:::

::: exercise exr:wsp-sonic-boom {level=2 kind=computation}
Một máy bay phản lực bay ngang ở độ cao $h = \qty{2.0}{km}$ với Mach 1,5, như trên @fig:wsp-exr-jet-boom. Lấy $v = \qty{343}{m/s}$ ở mọi độ cao. (a) Tìm nửa góc ở đỉnh của nón Mach. (b) Khi bạn nghe thấy tiếng nổ, máy bay đã bay qua điểm ngay trên đầu bạn bao xa? (c) Bạn nghe thấy tiếng nổ bao lâu sau khi máy bay bay qua ngay trên đầu bạn?
:::

::: figure fig:wsp-exr-jet-boom {fig=m2-11-exr-jet-boom width=0.9}
Máy bay của @exr:wsp-sonic-boom và một mép của nón Mach của nó, ở thời điểm nón tới người quan sát $O$.
:::

## Thực hành

::: exercise exr:wsp-lab-semitone {level=2 kind=data}
Trong lần đo 2 của số đọc mô phỏng ở @lab:wsp-doppler-swing, điện thoại B nghe được $f'_\mathrm{max} = \qty{4074.8}{Hz}$ và $f'_\mathrm{min} = \qty{3929.4}{Hz}$. Lấy $v = \qty{340}{m/s}$. (a) Tìm tỉ số $f'_\mathrm{max}/f'_\mathrm{min}$, và quãng tính theo nửa cung. Một nửa cung là tỉ số $2^{1/12}$. (b) Điện thoại phải chuyển động nhanh bao nhiêu để quãng đó bằng một nửa cung? (c) Với tốc độ đó và $\ell = \qty{1.50}{m}$, một vòng mất khoảng bao lâu? Lấy $\cos\theta_\mathrm{c} \approx 1$. Quay với tốc độ đó có an toàn không? (d) Một người bạn nói rằng một âm $\qty{8000}{Hz}$ sẽ làm độ dịch dễ nghe hơn và dễ đo hơn. Cô ấy đúng ở từng điểm không?
:::

::: exercise exr:wsp-lab-one-phone {level=2 kind=derivation}
Trong cách làm với một điện thoại của @lab:wsp-doppler-swing, một cái loa đứng yên phát âm $f$, và điện thoại trong túi ghi âm đó trong khi nó chuyển động trên đường tròn với tốc độ $u$. (a) Chứng minh rằng $f'_\mathrm{max} = f(v + u)/v$ và $f'_\mathrm{min} = f(v - u)/v$. Chứng minh rằng công thức thứ nhất của @eq:wsp-lab-speed vẫn cho $u$, nhưng bây giờ $f$ là trung bình $(f'_\mathrm{max} + f'_\mathrm{min})/2$. (b) Lấy $u = \qty{6.18}{m/s}$, $f = \qty{4000.6}{Hz}$ và $v = \qty{340}{m/s}$. Tìm $f'_\mathrm{max}$ và $f'_\mathrm{min}$ khi người quan sát chuyển động, và khi nguồn chuyển động như trong bài thực hành. (c) Chứng minh rằng hai cặp giá trị lệch nhau cùng một lượng, khoảng $f u^2/v^2$. Trung bình của năm số đọc có độ bất định khoảng $\qty{0.5}{Hz}$. Bài thực hành có phân biệt được nguồn chuyển động hay người quan sát chuyển động không? Kiểm tra câu trả lời của bạn với lần đo 2 của số đọc mô phỏng.
:::

::: exercise exr:wsp-lab-inside {level=3 kind=derivation}
@lab:wsp-doppler-swing đặt điện thoại B ở ngoài đường tròn. Bài tập này cho thấy vì sao. Điện thoại trên dây chuyển động với tốc độ $u$ trên một đường tròn bán kính $r$ quanh điểm $O$. Điện thoại B đứng yên cách $O$ một khoảng $D$, trong mặt phẳng của đường tròn. Chỉ một thí nghiệm tưởng tượng mới đặt điện thoại B ở trong đường tròn: không bao giờ đứng hay đặt vật gì ở đó. (a) Bạn cầm điện thoại B tại $O$. Nó nghe thấy gì? (b) Chứng minh rằng phần của vận tốc dọc theo đường từ điện thoại tới điện thoại B có độ lớn lớn nhất là $u$ khi $D > r$, và $uD/r$ khi $D < r$. (c) Tìm $f'_\mathrm{max}$ cho điện thoại B tại $D = r/2$, với lần đo 2 của bài thực hành, $u = \qty{6.18}{m/s}$, $f = \qty{4000.6}{Hz}$ và $v = \qty{340}{m/s}$.
:::
