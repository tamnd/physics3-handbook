---
title: Bài tập
source: content/M2-oscillations-and-waves/12-interference/exercises.md
source_hash: "add4e626"
translator: agent:m1ch13
reviewed_by: ""
---

Lấy tốc độ âm $v = \qty{343}{m/s}$ và không khí lặng, trừ khi bài toán nói khác.

## Hai nguồn

::: exercise exr:itf-ripple-speed {level=1 kind=computation}
Hai cần rung cách nhau $\qty{4.0}{cm}$ gõ vào mặt nước của một khay sóng nước cùng pha, với tần số $\qty{10.0}{Hz}$. @fig:itf-exr-ripple cho thấy các gợn sóng nhìn từ trên xuống. Ở xa hai cần rung, các đường nước đứng yên đầu tiên ở mỗi bên hợp với đường giữa một góc $\qty{17}{°}$. (a) Tìm bước sóng của các gợn sóng. (b) Tìm tốc độ của chúng. (c) Ở xa hai cần rung, mỗi bên đường giữa có bao nhiêu đường nước đứng yên, và chúng ở những góc nào?
:::

::: figure fig:itf-exr-ripple {fig=m2-12-exr-ripple width=0.78}
Các gợn sóng từ hai cần rung tại một thời điểm, nhìn từ trên xuống. Các đường nét đứt đi theo các đường nước đứng yên đầu tiên ở xa hai cần rung.
:::

::: exercise exr:itf-hyperbola-equation {level=2 kind=derivation}
Đặt $S_1$ tại $(0, d/2)$ và $S_2$ tại $(0, -d/2)$, và cho điểm $(x, y)$ có hiệu đường đi $r_2 - r_1 = \Delta$, với $0 < \Delta < d$. (a) Chứng minh rằng $r_2^2 - r_1^2 = 2yd$. (b) Viết $r_2 = r_1 + \Delta$, và chứng minh rằng $r_1 = (2yd - \Delta^2)/(2\Delta)$. Giải thích vì sao điều này cho $y > 0$. (c) Bình phương kết quả của (b), dùng $r_1^2 = x^2 + (y - d/2)^2$, và suy ra @eq:itf-hyperbola. (d) Tìm điểm mà đường cong cắt đường thẳng $S_1 S_2$, và kiểm tra rằng hiệu đường đi của nó bằng $\Delta$.
:::

::: exercise exr:itf-stage-seat {level=2 kind=context}
Hai loa L và R đặt ở hai bên một sân khấu, cách nhau $\qty{8.0}{m}$, và phát cùng một tín hiệu, cùng pha. Ghế của bạn ở trước sân khấu $\qty{20}{m}$ và lệch khỏi đường giữa $\qty{3.0}{m}$, về phía L, như trên @fig:itf-exr-stage. Lấy $v = \qty{343}{m/s}$, và bỏ qua tiếng vọng của hội trường. (a) Tìm hiệu đường đi chính xác tại ghế của bạn. (b) Những âm nào dưới $\qty{800}{Hz}$ là âm nhỏ tại ghế của bạn? (c) Tìm hiệu đường đi theo quy tắc ở xa, và sai số của nó. (d) Biên độ của mỗi loa giảm theo $1/r$. Tìm cường độ nhỏ nhất tại ghế của bạn, tính theo cường độ của riêng loa L, và giải thích vì sao các âm nhỏ không im lặng hẳn.
:::

::: figure fig:itf-exr-stage {fig=m2-12-exr-stage width=0.8}
Hai loa ở hai bên sân khấu và ghế của bạn, nhìn từ trên xuống, đúng tỉ lệ.
:::

::: exercise exr:itf-unequal {level=1 kind=computation}
Hai sóng âm cùng tần số tới một micro. Biên độ áp suất của chúng tại đó là $\qty{0.30}{Pa}$ và $\qty{0.20}{Pa}$, và độ lệch pha của chúng là $\qty{60}{°}$. (a) Tìm biên độ của tổng. (b) Cường độ tỉ lệ với bình phương biên độ. Tìm cường độ của tổng, tính theo tổng của hai cường độ. (c) Độ lệch pha có thể nhận mọi giá trị. Tìm biên độ lớn nhất và nhỏ nhất của tổng.
:::

::: exercise exr:itf-energy-sphere {level=3 kind=derivation}
Hai nguồn nhỏ cùng pha, cách nhau $d$, mỗi nguồn phát công suất $P_1$ đều theo mọi hướng khi nguồn kia tắt. Ở xa, @eq:itf-two-intensity cùng với @eq:itf-far-delta cho cường độ theo mỗi hướng. (a) Gọi $u$ là côsin của góc giữa một hướng và đường thẳng $S_1 S_2$. Chứng minh rằng $\sin\theta = u$, và $u$ phân bố đều từ $-1$ tới $1$ trên các hướng trong không gian. (b) Chứng minh rằng tổng công suất ở xa là $2P_1[1 + \sin(kd)/(kd)]$. (c) Tính giá trị trong ngoặc vuông cho hai loa của @ex:itf-two-speakers. (d) Khi $d \ll \lambda$, công suất tiến tới $4P_1$, không phải $2P_1$. Phần công suất tăng thêm đó được lấy từ đâu?
:::

## Tính kết hợp

::: exercise exr:itf-reversed-bass {level=2 kind=context}
Hai loa của một dàn âm thanh gia đình đặt cách nhau $\qty{2.0}{m}$, và hai dây của một loa bị đấu ngược. Lấy $v = \qty{343}{m/s}$, ngoài trời và cùng biên độ từ mỗi loa. (a) Với một nốt trầm $\qty{50}{Hz}$, tìm $I/I_1$ ở xa tại $\theta = 0$, $\qty{30}{°}$ và $\qty{90}{°}$, và so sánh với cách đấu đúng. (b) Với một nốt $\qty{2.0}{kHz}$, $d$ bằng bao nhiêu bước sóng? Việc đấu ngược ảnh hưởng thế nào tới cường độ trung bình trên một khoảng hướng? (c) Giải thích vì sao người nghe nhận ra việc đấu ngược rõ nhất ở âm trầm.
:::

::: exercise exr:itf-phone-clocks {level=2 kind=data}
Hai điện thoại phát cùng một âm thử $\qty{2.000}{kHz}$ từ một tệp âm thanh. Một micro đặt giữa chúng ghi biên độ của độ thay đổi áp suất trong một phút, @fig:itf-exr-record. Mỗi điện thoại có đồng hồ riêng. (a) Đọc các thời điểm cực tiểu, và tìm hiệu của hai tần số. (b) Tìm độ lệch của hai đồng hồ dưới dạng một tỉ số (tính bằng phần triệu). (c) Tìm biên độ mà mỗi điện thoại tạo ra tại micro. (d) Giải thích vì sao các cực tiểu nhọn còn các cực đại thì rộng. (e) Trong một bài thực hành, bạn vẽ bản đồ các chỗ âm nhỏ của hai điện thoại, và hình ảnh giao thoa không được dịch quá một phần mười chu kì trong một lần đọc. Một lần đọc được phép kéo dài bao lâu?
:::

::: figure fig:itf-exr-record {fig=m2-12-exr-record width=0.85}
Biên độ mà micro ghi được trong một phút.
:::

::: exercise exr:itf-two-fans {level=1 kind=computation}
Hai cái quạt gây tiếng ồn trong một căn phòng. Tại một cái bàn, quạt thứ nhất cho $\qty{3.0e-6}{W/m^2}$ và quạt thứ hai cho $\qty{5.0e-6}{W/m^2}$, mỗi quạt khi quạt kia tắt. (a) Tiếng ồn của hai quạt không kết hợp. Tìm cường độ tại bàn khi cả hai quạt chạy, và nó cao hơn quạt to hơn chạy một mình bao nhiêu đêxiben. (b) Tìm cường độ lớn nhất và nhỏ nhất mà hai sóng kết hợp có các cường độ này có thể tạo ra tại bàn.
:::

::: exercise exr:itf-partial-coherence {level=3 kind=derivation}
Độ lệch pha của hai nguồn trôi ngẫu nhiên, nhưng chỉ trong một khoảng giới hạn: $\phi = \phi_P + \chi$, trong đó mọi giá trị của $\chi$ từ $-\chi_\mathrm{m}$ tới $\chi_\mathrm{m}$ có cùng khả năng xảy ra, và $0 < \chi_\mathrm{m} \le \pi$. Hai nguồn cho cùng cường độ $I_1$ tại mỗi điểm. (a) Chứng minh rằng cường độ trung bình là $\langle I\rangle = 2I_1[1 + (\sin\chi_\mathrm{m}/\chi_\mathrm{m})\cos\phi_P]$. (b) Độ tương phản của hình ảnh giao thoa là $(I_\mathrm{max} - I_\mathrm{min})/(I_\mathrm{max} + I_\mathrm{min})$. Chứng minh rằng nó bằng $\sin\chi_\mathrm{m}/\chi_\mathrm{m}$. (c) Tìm độ tương phản và khoảng giá trị của $I/I_1$ khi $\chi_\mathrm{m} = \pi/2$. (d) $\chi_\mathrm{m} \to 0$ và $\chi_\mathrm{m} = \pi$ cho kết quả gì?
:::

## Nhiều nguồn

::: exercise exr:itf-three-phasors {level=2 kind=derivation}
Ba nguồn nhỏ nằm trên một đường thẳng phát sóng cùng tần số và cùng biên độ, cùng pha. Ở xa, bước pha từ một nguồn sang nguồn kế tiếp là $\phi$, và riêng một nguồn cho cường độ $I_1$. (a) Cộng ba mũi tên của @fig:itf-exr-three-phasors. Lấy mũi tên ở giữa làm mốc, và chứng minh rằng $I = I_1(1 + 2\cos\phi)^2$. (b) Tìm các cực tiểu giữa $\phi = 0$ và $\phi = 2\pi$. (c) Tìm cường độ của đỉnh phụ tại $\phi = \pi$, tính theo phần của đỉnh chính. (d) Chứng minh rằng kết quả của bạn khớp với @eq:itf-many-intensity khi $N = 3$.
:::

::: figure fig:itf-exr-three-phasors {fig=m2-12-exr-three-phasors width=0.5}
Ba mũi tên của @exr:itf-three-phasors nối đầu với đuôi, mỗi mũi tên quay một góc $\phi$ so với mũi tên trước nó, và tổng của chúng.
:::

::: exercise exr:itf-column-speaker {level=1 kind=context}
Một loa cột nhỏ cho một phòng giảng có sáu loa con trên một đường thẳng đứng, cách nhau $d = \qty{0.15}{m}$, như trên @fig:itf-exr-column. Mọi loa con phát cùng pha. (a) Ở $\qty{1.0}{kHz}$, tìm góc so với phương ngang của cực tiểu đầu tiên ở xa. (b) Trên tần số nào thì loa cột phát một chùm sóng chính thứ hai? (c) Ở $\qty{4.0}{kHz}$, chùm sóng thứ hai này đi theo hướng nào? Vì sao đó là một lỗi của loa trong phòng giảng?
:::

::: figure fig:itf-exr-column {fig=m2-12-exr-column width=0.6}
Loa cột của @exr:itf-column-speaker và một người nghe ở xa, tại góc $\theta$ so với đường trung trực.
:::

::: exercise exr:itf-five-g-panel {level=2 kind=computation}
Một trạm gốc 5G có một tấm phẳng gồm các ăng ten cho $f = \qty{3.5}{GHz}$. Sóng truyền với tốc độ $c = \const{c}$. Một hàng của tấm phải lái chùm sóng tới mọi hướng lệch tới $\qty{60}{°}$ ở mỗi bên đường trung trực, mà không có búp cách tử. (a) Tìm khoảng cách lớn nhất giữa các ăng ten trong hàng. (b) Hàng dùng $d = \qty{4.5}{cm}$. Hàng cần bao nhiêu ăng ten để, khi mọi ăng ten cùng pha, cực tiểu đầu tiên cạnh chùm sóng cách chùm sóng ít hơn $\qty{7}{°}$?
:::

::: exercise exr:itf-phase-vs-delay {level=2 kind=context}
Một mảng pha gồm sáu loa, cách nhau $d = \qty{0.10}{m}$, phát một chùm sóng tại $\theta_0 = \qty{40}{°}$ cho một âm $\qty{1.5}{kHz}$. (a) Tìm bước pha $\phi_0$. (b) Cùng mạch điện đó, với cùng bước pha, nay phát một âm $\qty{3.0}{kHz}$. Chùm sóng chính đi về đâu? Có búp cách tử không, và ở đâu? (c) Một mạch điện khác cho mỗi loa một độ trễ thời gian cố định $\Delta t$ sau loa bên cạnh. Tìm $\Delta t$ cho góc $\qty{40}{°}$ ở $\qty{1.5}{kHz}$, và chứng minh rằng nó cho cùng góc đó ở mọi tần số.
:::

::: exercise exr:itf-array-energy {level=3 kind=derivation}
Một dãy $N$ nguồn cùng pha và cùng biên độ cho cường độ của @eq:itf-many-intensity. Chứng minh rằng giá trị trung bình của $I$ trên một chu kì đầy đủ của $\phi$, từ $0$ đến $2\pi$, đúng bằng $N I_1$. Sau đó giải thích bằng lời vì sao đỉnh chính $N^2 I_1$ không vi phạm định luật bảo toàn năng lượng.
:::

## Nhiễu xạ

::: exercise exr:itf-ripple-gap {level=1 kind=computation}
Trong một khay sóng nước, các đỉnh sóng thẳng cách nhau $\lambda = \qty{1.5}{cm}$ đi thẳng tới một vách chắn có một khe, như trên @fig:itf-exr-ripple-gap. Một học sinh thử các độ rộng khe $a = \qty{1.0}{cm}$, $\qty{3.0}{cm}$ và $\qty{6.0}{cm}$. (a) Với mỗi độ rộng, tìm góc của các cực tiểu đầu tiên ở xa sau khe, hoặc cho biết rằng không có. (b) Với mỗi độ rộng, học sinh phải nhìn cách sau khe bao xa để thấy hình ảnh ở xa? (c) Độ rộng nào cho thấy rõ nhất rằng một khe nhỏ hoạt động như một nguồn mới?
:::

::: figure fig:itf-exr-ripple-gap {fig=m2-12-exr-ripple-gap width=0.6}
Khay sóng nước của @exr:itf-ripple-gap, nhìn từ trên xuống, với khe vẽ cho $a = \qty{3.0}{cm}$. Sóng làm gì sau vách chắn?
:::

::: exercise exr:itf-foil-slit {level=1 kind=computation}
Một học sinh dùng lưỡi dao cạo cắt một khe hẹp trên một mảnh giấy nhôm. Cô chiếu ánh sáng của một bút laser đỏ, $\lambda = \qty{650}{nm}$, thẳng qua khe tới một bức tường cách $\qty{3.0}{m}$. Dải sáng giữa trên tường rộng $\qty{26}{mm}$, từ chỗ tối ở một bên tới chỗ tối ở bên kia. (a) Tìm độ rộng của khe. (b) Kiểm tra rằng bức tường ở vùng xa.
:::

::: exercise exr:itf-radio-hill {level=2 kind=estimation}
Một ngôi làng nằm trong một thung lũng, cách đỉnh một ngọn đồi dài $L = \qty{2}{km}$ về phía sau, khi nhìn từ một máy phát ở xa. Các tia thẳng từ máy phát đi sát qua đỉnh đồi. Các ngôi nhà ở dưới các tia này, trong bóng của ngọn đồi. Dùng độ rộng $\sqrt{\lambda L}$ của mép mờ của một bóng để ước lượng tín hiệu đi xuống dưới các tia bao xa trước khi tắt dần. Làm việc này (a) cho đài FM ở $\qty{100}{MHz}$, và (b) cho mạng 5G ở $\qty{3.5}{GHz}$. Lấy $c = \const{c}$. Mạng nào phục vụ thung lũng tốt hơn từ một máy phát sau ngọn đồi?
:::

::: exercise exr:itf-gap-halfwidth {level=3 kind=derivation}
(a) Chứng minh rằng cường độ sau một khe, @eq:itf-gap-intensity, giảm còn một nửa $I_0$ tại $\sin\theta = 0{,}443\,\lambda/a$. Bạn cần giải một phương trình bằng máy tính hoặc bằng cách thử. (b) Loa cột của @ex:itf-line-array dài $Nd = \qty{1.60}{m}$. Coi nó như một khe có độ rộng này, với $\lambda = \qty{0.343}{m}$. Ước lượng góc nửa công suất của nó, và so sánh với góc $\qty{5.5}{°}$ đã tìm cho tám loa riêng rẽ. Vì sao hai kết quả khớp nhau tốt như vậy?
:::

## Bài thực hành

::: exercise exr:itf-lab-thermometer {level=2 kind=data}
Số đọc mô phỏng của @lab:itf-two-speakers cho $v = \qty{340(4)}{m/s}$. Tốc độ âm trong không khí khô là $\qty{331}{m/s}$ ở $\qty{0}{°C}$ và tăng $\qty{0.60}{m/s}$ cho mỗi độ. (a) Tìm nhiệt độ của không khí từ bài thực hành, cùng độ bất định của nó. (b) Một nhiệt kế đọc được $\qty{20}{°C}$. Hai giá trị có phù hợp nhau không? (c) Bài thực hành nói rằng $\qty{5}{mm}$ trên $d$ cho $\qty{0.0017}{m}$ trên $\lambda$, và các vị trí cùng $L$ cho thêm $\qty{0.0006}{m}$. Phải đo $d$ chính xác tới mức nào để tìm được nhiệt độ chính xác tới $\qty{1}{°C}$? Như thế đã đủ chưa?
:::

::: exercise exr:itf-lab-reversed {level=2 kind=computation}
Trong @lab:itf-two-speakers, dây của một loa bị đấu ngược, nên hai loa ngược pha. Mọi thứ khác như trong phần lắp đặt: $d = \qty{0.50}{m}$, $L = \qty{2.00}{m}$ và $\lambda = \qty{0.1715}{m}$. (a) Những hiệu đường đi nào bây giờ cho chỗ âm nhỏ? (b) Tìm mọi chỗ âm nhỏ trên dây thừng ở phía $S_1$, bằng @eq:itf-hyperbola. (c) Phải thay đổi đồ thị ở bước 3 của phần xử lí số liệu như thế nào?
:::

::: exercise exr:itf-lab-low-tone {level=2 kind=computation}
Giữ cách lắp đặt của @lab:itf-two-speakers: $d = \qty{0.50}{m}$, $L = \qty{2.00}{m}$, một dây thừng từ $y = \qty{-3.6}{m}$ tới $y = \qty{3.6}{m}$, và $v = \qty{343.0}{m/s}$. (a) Tìm tần số thấp nhất cho một đường âm nhỏ ở bất kì đâu trước hai loa. (b) Tìm tần số thấp nhất cho một chỗ âm nhỏ trên dây thừng. (c) Ở $\qty{440}{Hz}$, tìm chỗ âm nhỏ ở phía $S_1$, và so sánh nó với quy tắc ở xa @eq:itf-far-angles.
:::
