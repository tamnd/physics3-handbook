---
title: Bài tập
source: content/A1-astronomy/03-planets-and-keplers-laws/exercises.md
source_hash: "410275ac"
translator: agent:m1ch08
reviewed_by: ""
---

Ghi mỗi đáp số với số chữ số có nghĩa của dữ liệu. Lấy năm thiên văn là $T_\mathrm{yr} = \qty{365.256}{d}$ và \const{au} cho đơn vị thiên văn, và coi các quỹ đạo là đường tròn trừ khi bài tập nói khác.

## Những kẻ lang thang

::: exercise exr:kep-venus-period (Năm của Sao Kim) {level=1 kind=computation}
Từ năm 2010 đến năm 2035, trung bình cứ 583,9 ngày Sao Kim lại đi qua giữa Trái Đất và Mặt Trời một lần. (a) Dùng @eq:kep-synodic-inner để tìm chu kì thiên văn của Sao Kim. (b) Trong một chu kì giao hội, Sao Kim đi quanh Mặt Trời bao nhiêu vòng, và Trái Đất bao nhiêu vòng? (c) Năm chu kì giao hội của Sao Kim gần như đúng bằng tám năm. Điều này có nghĩa gì đối với vị trí của Sao Kim trên bầu trời ở hai thời điểm cách nhau tám năm?
:::

::: exercise exr:kep-ceres (Chu kì giao hội của Ceres) {level=1 kind=computation}
Hành tinh lùn Ceres đi quanh Mặt Trời trong 4,60 năm. (a) Tìm chu kì giao hội của nó theo ngày. (b) Nhìn từ Mặt Trời, Ceres đi được bao nhiêu độ trên quỹ đạo của nó từ một lần xung đối đến lần tiếp theo? (c) Lần xung đối tiếp theo ở chòm sao hoàng đạo nào, so với lần trước?
:::

::: exercise exr:kep-jupiter-gaps (Chu kì của Sao Mộc từ các lần xung đối) {level=2 kind=data}
23 khoảng cách giữa 24 lần xung đối của Sao Mộc từ năm 2010 đến năm 2035 có giá trị trung bình 399,08 ngày, theo JPL Horizons [@horizons2026]. Chu kì giao hội tính từ các quỹ đạo trung bình là 398,88 ngày. (a) Tìm chu kì thiên văn của Sao Mộc từ mỗi giá trị trong hai giá trị đó. (b) Chứng minh rằng một thay đổi nhỏ $\delta T_\mathrm{syn}$ của chu kì giao hội của một hành tinh ngoài làm chu kì thiên văn của nó thay đổi khoảng $(T_\mathrm{sid}/T_\mathrm{syn})^2\,\delta T_\mathrm{syn}$, và tìm hệ số đó cho Sao Mộc và cho Sao Hỏa. (c) Đề xuất một cách tốt hơn để tìm chu kì của Sao Mộc từ bầu trời.
:::

::: exercise exr:kep-retrograde-rate (Sao Hỏa đi lùi nhanh đến đâu?) {level=2 kind=estimation}
Ở lần xung đối, Mặt Trời, Trái Đất và Sao Hỏa thẳng hàng, và hai hành tinh chuyển động cùng chiều, vuông góc với đường thẳng đó. Lấy $\qty{29.8}{km/s}$ cho Trái Đất ở $\qty{1}{au}$ và $\qty{24.1}{km/s}$ cho Sao Hỏa ở $\qty{1.524}{au}$. (a) Tìm tốc độ của Sao Hỏa so với Trái Đất, và hướng của nó. (b) Tìm góc mà Sao Hỏa di chuyển mỗi ngày so với các sao ở xa, và hướng của nó. (c) Horizons cho $\qty{0.40}{°}$ mỗi ngày về phía tây vào ngày 16 tháng 1 năm 2025, khi Sao Hỏa cách Trái Đất $\qty{0.644}{au}$. Vì sao giá trị thực lớn hơn giá trị của bạn? (d) Làm tương tự cho Sao Mộc ở $\qty{5.20}{au}$ với $\qty{13.1}{km/s}$.
:::

## Thang đo của Copernicus

::: exercise exr:kep-mercury-ellipse (Quỹ đạo của Sao Thủy từ các ly giác) {level=2 kind=data}
Các ly giác cực đại của Sao Thủy từ năm 2010 đến năm 2035 chạy từ $\qty{17.86}{°}$ đến $\qty{27.83}{°}$ (@fig:kep-mercury-elongations). (a) Dùng @eq:kep-inner-radius để tìm khoảng cách nhỏ nhất và lớn nhất của Sao Thủy đến Mặt Trời. (b) Khoảng cách nhỏ nhất và lớn nhất của một elip là $a(1 - e)$ và $a(1 + e)$ (M1, @eq:apsides). Tìm $a$ và tâm sai $e$ của quỹ đạo Sao Thủy, và so sánh với 0,387 au và 0,206. (c) Giả thiết nào của @der:kep-inner-radius không đúng với Sao Thủy, và vì sao các con số vẫn ra gần đúng?
:::

::: exercise exr:kep-saturn-quadrature (Khoảng cách của Sao Thổ từ vị trí vuông góc) {level=2 kind=data}
Từ năm 2010 đến năm 2035, Sao Thổ đến vị trí vuông góc phía đông trung bình 88,34 ngày sau lần xung đối, và đến vị trí vuông góc phía tây trung bình 88,78 ngày trước đó, theo JPL Horizons [@horizons2026]. Chu kì giao hội của nó là 378,09 ngày. (a) Tìm bán kính quỹ đạo của Sao Thổ từ mỗi khoảng thời gian trong hai khoảng đó. (b) So sánh với bán kính ngày nay, $\qty{9.54}{au}$. (c) Chứng minh rằng một sai số $\delta t$ của $\Delta t$ làm bán kính thay đổi một tỉ lệ $\tan\theta \times \qty{360}{°} \times \delta t/T_\mathrm{syn}$, với góc tính bằng radian, và tìm sai số của $a$ ứng với sai số một ngày. (d) Vì sao Sao Hỏa là hành tinh tốt hơn nhiều so với Sao Thổ cho phương pháp này?
:::

::: exercise exr:kep-earth-from-mars (Trái Đất nhìn từ Sao Hỏa) {level=1 kind=computation}
Một nhà du hành trên Sao Hỏa quan sát Trái Đất. (a) Với cô ấy, Trái Đất là hành tinh trong hay hành tinh ngoài? (b) Tìm ly giác cực đại của Trái Đất so với Mặt Trời, nhìn từ Sao Hỏa. (c) Chu kì giao hội của Trái Đất nhìn từ Sao Hỏa là bao nhiêu? (d) Khi Trái Đất ở giao hội dưới nhìn từ Sao Hỏa, thì nhìn từ Trái Đất Sao Hỏa ở đâu?
:::

## Các định luật Kepler

::: exercise exr:kep-seasons (Hai nửa năm không bằng nhau) {level=2 kind=derivation}
Năm 2025 Mặt Trời đi từ điểm xuân phân đến điểm thu phân mất 186,4 ngày và quay lại mất 178,8 ngày (@fig:kep-sun-speed). Coi đường nối từ Mặt Trời qua hai điểm phân vuông góc với trục lớn của quỹ đạo Trái Đất; thực ra nó lệch khoảng $\qty{13}{°}$. (a) Đường này đi qua Mặt Trời, ở tiêu điểm, cách tâm một khoảng $ae$. Chứng tỏ rằng nó cắt elip thành hai phần có diện tích chênh nhau khoảng $4abe$ khi $e$ nhỏ. (b) Dùng định luật thứ hai để chứng tỏ rằng hai nửa năm chênh nhau khoảng $4eT/\pi$. (c) Tìm độ chênh với $e = 0{,}0167$ và so sánh với năm 2025.
:::

::: exercise exr:kep-sedna (Năm của Sedna) {level=1 kind=computation}
Sedna đi quanh Mặt Trời trên một quỹ đạo có $a = \qty{544}{au}$ và khoảng cách cận nhật $q = \qty{76.2}{au}$ [@sbdb2026kep]. (a) Tìm chu kì của nó. (b) Tìm tâm sai và khoảng cách viễn nhật. (c) Ở điểm cận nhật và điểm viễn nhật vận tốc vuông góc với bán kính. Dùng định luật thứ hai để tìm tỉ số các tốc độ ở đó. (d) Ánh sáng Mặt Trời cần bao lâu để đến Sedna khi nó ở điểm viễn nhật?
:::

## Đơn vị thiên văn

::: exercise exr:kep-mars-parallax (Thị sai của Sao Hỏa) {level=2 kind=computation}
Hai người quan sát cách nhau $\qty{7000}{km}$, theo phương vuông góc với đường ngắm, thấy Sao Hỏa ở lần xung đối bị dịch $\qty{25}{″}$ so với các ngôi sao. Các định luật Kepler đặt Sao Hỏa cách Trái Đất $\qty{0.38}{au}$ vào đêm đó. (a) Tìm khoảng cách đến Sao Hỏa tính bằng kilômét. (b) Tìm đơn vị thiên văn và thị sai Mặt Trời. (c) Một sai số $\qty{2}{″}$ trong độ dịch là bình thường vào năm 1672. Sai số của đơn vị thiên văn lớn đến đâu?
:::

::: exercise exr:kep-radar-power (Tiếng vọng radar của Sao Kim) {level=1 kind=estimation}
Công suất của một tiếng vọng radar từ một hành tinh giảm theo $1/d^4$ với khoảng cách $d$ của nó: chùm sóng loe ra trên đường đi và tiếng vọng loe ra trên đường về. Sao Kim cách Trái Đất $\qty{0.27}{au}$ ở lần giao hội dưới và $\qty{1.73}{au}$ ở lần giao hội trên (@fig:kep-radar-echo). (a) Ở khoảng cách lớn hơn, tiếng vọng yếu đi bao nhiêu lần? (b) Vì sao tiếng vọng đầu tiên được tìm thấy gần lần giao hội dưới? (c) Với đơn vị thiên văn cố định bằng $\qty{149597870700}{m}$ và tốc độ ánh sáng cố định bằng $\qty{299792458}{m/s}$, ánh sáng cần bao lâu để đi $\qty{1}{au}$?
:::

## Cân các hành tinh

::: exercise exr:kep-mars-mass (Cân Sao Hỏa bằng Phobos) {level=1 kind=computation}
Phobos đi quanh Sao Hỏa với $a = \qty{9375}{km}$ trong $T = \qty{0.3187}{d}$ [@jplsatelem2026]. (a) Tìm khối lượng của Sao Hỏa tính bằng kilôgam. (b) Tìm nó dưới dạng phân số của khối lượng Mặt Trời bằng @eq:kep-mass-ratio, tính theo đơn vị thiên văn và năm. (c) So sánh nó với khối lượng Trái Đất, $\qty{5.972e24}{kg}$.
:::

::: exercise exr:kep-newton-earth (Trái Đất của Newton) {level=2 kind=computation}
Mặt Trăng đi quanh Trái Đất ở khoảng cách 60,27 bán kính Trái Đất trong 27,32 ngày. (a) Dùng @eq:kep-mass-ratio và thị sai Mặt Trời $\pi_\odot = \qty{8.794}{″}$ để tìm khối lượng của Trái Đất và Mặt Trăng dưới dạng phân số của khối lượng Mặt Trời. (b) Làm lại với thị sai của Newton, $\qty{10.5}{″}$. (c) Chứng tỏ rằng tỉ số của hai kết quả là lập phương của tỉ số các thị sai. (d) Newton cho $1/169\,282$. Riêng thị sai có đủ giải thích giá trị của ông không?
:::

## Một chuyến đi qua Hệ Mặt Trời

::: exercise exr:kep-saturn-density (Sao Thổ có thể nổi) {level=1 kind=computation}
Sao Thổ có khối lượng $\qty{5.683e26}{kg}$ và bán kính trung bình $\qty{58232}{km}$ [@jplplanphys2026]. (a) Tìm khối lượng riêng trung bình của nó bằng @eq:kep-density. (b) So sánh nó với nước. (c) Sao Thổ nặng gấp bao nhiêu lần Trái Đất, $\qty{5.972e24}{kg}$, và có thể tích gấp bao nhiêu lần? Bán kính trung bình của Trái Đất là $\qty{6371}{km}$.
:::

::: exercise exr:kep-resonances (Các khe Kirkwood) {level=2 kind=computation}
Lấy $a_\mathrm{J} = \qty{5.203}{au}$ và $T_\mathrm{J} = \qty{11.862}{yr}$ cho Sao Mộc. (a) Dùng @eq:kep-resonance để tìm các bán trục lớn mà tại đó một tiểu hành tinh đi quanh Mặt Trời 4, 3, 5, 7, 2 và 3 vòng trong khi Sao Mộc đi 1, 1, 2, 3, 1 và 2 vòng. (b) So sánh chúng với @fig:kep-kirkwood. Những giá trị nào đánh dấu hai mép của vành đai? (c) Một tiểu hành tinh ở khe 3:1 gặp Sao Mộc ở một lần giao hội, thẳng hàng với Mặt Trời. Tìm thời gian đến lần giao hội tiếp theo, và chứng tỏ rằng các lần giao hội chỉ rơi vào hai điểm trên quỹ đạo của nó.
:::

::: exercise exr:kep-oort-comet (Một sao chổi từ đám mây Oort) {level=1 kind=computation}
Một sao chổi rơi vào từ đám mây Oort trên một quỹ đạo có khoảng cách viễn nhật $Q = \qty{50000}{au}$ và khoảng cách cận nhật $q = \qty{1.0}{au}$. (a) Tìm bán trục lớn và tâm sai. (b) Tìm chu kì. (c) Nó có thể đã đi bao nhiêu vòng trong 4,6 tỉ năm kể từ khi Hệ Mặt Trời hình thành? (d) Tốc độ của nó ở cận nhật là $\qty{42.1}{km/s}$. Dùng định luật thứ hai để tìm tốc độ của nó ở viễn nhật.
:::

## Thí nghiệm: cân Sao Mộc

::: exercise exr:kep-callisto (Callisto trong hai tuần) {level=2 kind=data}
@fig:kep-exr-callisto cho các số đọc mô phỏng của Callisto lúc 22:00 ở Hà Nội trong 15 đêm tháng 2 năm 2027, tính bằng đường kính Sao Mộc, phía đông là dương:

| Ngày | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $u$ | $-13{,}0$ | $-12{,}4$ | $-11{,}1$ | $-6{,}2$ | $-1{,}5$ | 3,2 | 7,6 | 10,6 | 13,3 | 12,9 | 11,3 | 8,0 | 3,9 | $-1{,}7$ | $-5{,}9$ |

(a) Tìm hai thời điểm Callisto đi ngang qua Sao Mộc, bằng một đường thẳng nối các số đọc ở hai bên, và từ đó tìm chu kì. (b) Tìm biên độ từ số đọc lớn nhất về phía đông và về phía tây. (c) Tìm bán kính quỹ đạo và khối lượng của Sao Mộc. (d) Kiểm tra định luật thứ ba trên hai vệ tinh: so sánh $(A_\mathrm{C}/A_\mathrm{G})^3$ với $(T_\mathrm{C}/T_\mathrm{G})^2$, dùng các kết quả cho Ganymede của @lab:kep-jupiter-mass. Vì sao phép kiểm tra này không cần $G$ cũng không cần đường kính Sao Mộc?
:::

::: figure fig:kep-exr-callisto {fig=a1-03-exr-callisto width=1}
Các số đọc mô phỏng của Callisto cho @exr:kep-callisto, không phải phép đo: khoảng cách $u$ đến tâm Sao Mộc tính bằng đường kính Sao Mộc, phía đông là dương, lúc 22:00 ở Hà Nội từ ngày 3 đến ngày 17 tháng 2 năm 2027. Các thanh sai số, 0,3 đường kính, nhỏ hơn các chấm.
:::

::: exercise exr:kep-galileo-field (Điều Galileo không thấy) {level=2 kind=data}
Ngày 8 tháng 1 năm 1610 lúc 16:00 UT, Galileo ghi lại ba ngôi sao ở phía tây Sao Mộc (@fig:kep-galileo). JPL Horizons đặt Io, Europa và Ganymede cách Sao Mộc 2,72, 3,96 và 6,45 đường kính về phía tây, và Callisto 13,11 đường kính về phía đông, với đĩa Sao Mộc rộng $\qty{46.0}{″}$ [@horizons2026]. (a) Tìm khoảng cách từ bốn vệ tinh đến Sao Mộc tính bằng phút cung. (b) Một thị trường có tâm ở Sao Mộc phải rộng bao nhiêu để thấy được cả bốn? (c) Nêu hai lí do khiến Galileo có thể đã bỏ sót Callisto. (d) Ngày 7 tháng 1, Horizons đặt Io và Europa cách 2,95 và 3,22 đường kính về phía đông, với đĩa rộng $\qty{46.1}{″}$. Chúng cách nhau bao xa, và vì sao Galileo chỉ thấy hai ngôi sao ở phía đông Sao Mộc?
:::
