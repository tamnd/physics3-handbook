---
title: Bài tập
source: content/A1-astronomy/02-earth-moon-and-sun/exercises.md
source_hash: "9aeb0b52"
translator: agent:m1ch12
reviewed_by: ""
---

Ghi mỗi đáp số với số chữ số có nghĩa của dữ liệu. Lấy bán kính trung bình của Trái Đất là \const{R_E_mean} và bán kính của Mặt Trăng là $\qty{1737.4}{km}$, và bỏ qua khúc xạ trừ khi bài tập yêu cầu. Vĩ độ dương về phía bắc.

## Kích thước của Trái Đất

::: exercise exr:ems-horizon-height (Bạn nhìn được xa đến đâu?) {level=1 kind=computation}
(a) Dùng @eq:ems-horizon để tìm khoảng cách đến đường chân trời từ một cửa sổ cao $\qty{300}{m}$ so với mặt biển, và từ một ngọn núi cao $\qty{1200}{m}$. (b) Khi độ cao tăng gấp bốn, khoảng cách tăng lên bao nhiêu lần? (c) Từ cửa sổ ở độ cao $\qty{300}{m}$, bạn còn thấy được đỉnh của một cột buồm cao $\qty{40}{m}$ so với mặt biển ở xa đến đâu?
:::

::: exercise exr:ems-two-shadows (Hà Giang và Cần Thơ) {level=2 kind=computation}
Hà Giang ($\qty{22.82}{°}$ B) và Cần Thơ ($\qty{10.05}{°}$ B) cùng nằm cách một kinh tuyến không quá $\qty{1}{°}$, và cách nhau $\qty{1414}{km}$ theo hướng bắc nam, @fig:ems-exr-two-cities. Vào một ngày gần ngày xuân phân, một cái que cao $\qty{1.000}{m}$ có bóng giữa trưa dài $\qty{0.425}{m}$ ở Hà Giang và $\qty{0.181}{m}$ ở Cần Thơ. (a) Tìm góc của Mặt Trời tính từ thiên đỉnh ở mỗi thành phố. (b) Tìm chu vi của Trái Đất. (c) Mỗi bóng có thể sai $\qty{2}{mm}$. Tìm chu vi lớn nhất và nhỏ nhất mà các số đọc cho phép.
:::

::: figure fig:ems-exr-two-cities {fig=a1-02-exr-two-cities width=0.8}
Một mặt cắt qua Trái Đất dọc theo kinh tuyến của Hà Giang và Cần Thơ, không theo tỉ lệ. Các tia song song của Mặt Trời giữa trưa gặp hai cái que dưới các góc $z_1$ và $z_2$ so với phương thẳng đứng, và hiệu của hai góc này là góc ở tâm (@exr:ems-two-shadows).
:::

::: exercise exr:ems-posidonius (Kích thước của Trái Đất từ một ngôi sao) {level=2 kind=context}
Cleomedes kể lại một phép đo thứ hai, của Posidonius vào thế kỉ thứ nhất trước Công nguyên [@bowen2004]. Ngôi sao Canopus chạm sát đường chân trời ở Rhodes, còn ở Alexandria nó đứng trên kinh tuyến trời ở độ cao một phần tư cung hoàng đạo, $\qty{7.5}{°}$. Rhodes được coi là ở cách Alexandria 5000 stadia về phía bắc. (a) Phép đo này cho chu vi bằng bao nhiêu stadia? (b) Rhodes ở $\qty{36.43}{°}$ B và Alexandria ở $\qty{31.20}{°}$ B. Hiệu hai độ cao của Canopus phải bằng bao nhiêu, và vì sao nó không phụ thuộc vào xích vĩ của ngôi sao? (c) Nêu hai lí do vì sao một ngôi sao gần đường chân trời là một lựa chọn kém cho phép đo này.
:::

## Các pha và các tháng

::: exercise exr:ems-quarter-lit (Mặt Trăng được chiếu sáng một phần tư) {level=1 kind=computation}
Một buổi tối, một phần tư đĩa Mặt Trăng được chiếu sáng, $k = 0{,}25$, @fig:ems-exr-crescent. (a) Dùng @eq:ems-lit-fraction để tìm góc pha và góc ly giác. Mặt Trăng có phải là trăng lưỡi liềm không? (b) Khoảng bao nhiêu ngày đã trôi qua kể từ trăng non, và Mặt Trăng lặn sau Mặt Trời khoảng bao lâu? (c) Một tuần sau, phần đĩa được chiếu sáng nhiều hơn hay ít hơn, và Mặt Trăng ở đâu lúc Mặt Trời lặn?
:::

::: figure fig:ems-exr-crescent {fig=a1-02-exr-crescent width=0.8}
Trái: Mặt Trời, Trái Đất và Mặt Trăng nhìn từ phía bắc, với góc ly giác $E$ ở Trái Đất và góc pha $\psi$ ở Mặt Trăng, không theo tỉ lệ. Phải: đĩa Mặt Trăng với một phần tư diện tích được chiếu sáng (@exr:ems-quarter-lit).
:::

::: exercise exr:ems-other-months (Tháng trên các hành tinh khác) {level=1 kind=computation}
Ganymede đi quanh Sao Mộc trong $\qty{7.15455}{d}$, và Sao Mộc đi quanh Mặt Trời trong $\qty{4332.59}{d}$, cả hai theo cùng chiều. Titan đi quanh Sao Thổ trong $\qty{15.9454}{d}$, và Sao Thổ đi quanh Mặt Trời trong $\qty{10759.22}{d}$. (a) Dùng @eq:ems-synodic để tìm tháng giao hội của mỗi vệ tinh. (b) Mỗi tháng giao hội dài hơn tháng thiên văn bao nhiêu phần? So sánh với Mặt Trăng. (c) Vì sao với Mặt Trăng, mức chênh này lớn hơn nhiều như vậy?
:::

## Nhật thực và nguyệt thực

::: exercise exr:ems-eclipse-year (Năm thực) {level=2 kind=derivation}
Các nút của quỹ đạo Mặt Trăng dịch chuyển về phía tây dọc theo hoàng đạo, mỗi vòng mất $\qty{18.613}{yr}$. (a) Mặt Trời dịch chuyển về phía đông. Chứng tỏ rằng nó trở lại cùng một nút sau năm thực $T_\mathrm{ecl}$, với $1/T_\mathrm{ecl} = 1/T_\mathrm{yr} + 1/T_\mathrm{node}$, và tìm $T_\mathrm{ecl}$ theo ngày. Lấy $T_\mathrm{yr} = \qty{365.2422}{d}$, năm của các mùa, vì chu kì của các nút được tính từ điểm xuân phân. (b) Mỗi năm lịch, các mùa thực đến sớm hơn bao nhiêu ngày? Sau bao nhiêu năm thì chúng dời đi nửa năm? (c) Theo cùng cách, tìm tháng giao điểm, từ nút đến nút, từ tháng thiên văn $\qty{27.32166}{d}$; so với các ngôi sao, các nút quay hết một vòng trong $\qty{6793.5}{d}$. (d) Chứng tỏ rằng 19 năm thực gần bằng chu kì saros.
:::

::: exercise exr:ems-total-or-annular (Toàn phần hay hình khuyên?) {level=2 kind=computation}
(a) Dùng @eq:ems-umbra-length cho Mặt Trăng để tìm chiều dài bóng tối của nó khi Mặt Trời ở cách Mặt Trăng $\qty{0.9833}{au}$, $\qty{1}{au}$ và $\qty{1.0167}{au}$. (b) Một lần nhật thực là toàn phần tại điểm của Trái Đất ngay dưới Mặt Trăng chỉ khi bóng tối chạm tới điểm đó. Trong mỗi trường hợp, tâm Mặt Trăng phải ở gần tâm Trái Đất đến mức nào? (c) Lúc 16:00 UT ngày 6 tháng 2 năm 2027, Mặt Trăng cách tâm Trái Đất $\qty{402700}{km}$ và Mặt Trời ở cách $\qty{0.98614}{au}$ [@horizons2026]. Tìm đường kính góc của Mặt Trăng, nhìn từ điểm ngay dưới nó, và của Mặt Trời, @fig:ems-exr-annular. Tại đó Mặt Trăng che bao nhiêu phần diện tích của Mặt Trời?
:::

::: figure fig:ems-exr-annular {fig=a1-02-exr-annular width=0.6}
Nhật thực hình khuyên ngày 6 tháng 2 năm 2027 vào lúc giữa, nhìn từ điểm ngay dưới Mặt Trăng. Đĩa tối của Mặt Trăng nằm bên trong đĩa sáng hơn của Mặt Trời, với hai đường kính góc được vẽ đúng tỉ lệ (@exr:ems-total-or-annular).
:::

::: exercise exr:ems-shadow-speed (Bóng chạy nhanh đến đâu?) {level=2 kind=estimation}
(a) Mặt Trăng đi quanh Trái Đất, so với đường nối đến Mặt Trời, mỗi tháng giao hội một vòng. Ở khoảng cách trung bình $\qty{384400}{km}$, bóng của nó quét qua Trái Đất nhanh đến đâu? (b) Mặt đất ở xích đạo quay về phía đông với tốc độ $\qty{0.4651}{km/s}$. Ước tính tốc độ của bóng so với mặt đất lúc giữa trưa ở xích đạo và ở $\qty{60}{°}$ B, coi bóng chuyển động song song với mặt đất, @fig:ems-exr-shadow-speed. (c) Ngày 2 tháng 8 năm 2027, Mặt Trăng ở gần điểm cận địa, chuyển động nhanh hơn khoảng 8 phần trăm so với ở khoảng cách trung bình, và tạo ra một vùng bóng tối rộng $\qty{258}{km}$. Ước tính độ dài pha toàn phần lúc giữa trưa ở xích đạo và ở $\qty{60}{°}$ B. Những lần nhật thực toàn phần dài nhất xảy ra ở đâu, và vì sao?
:::

::: figure fig:ems-exr-shadow-speed {fig=a1-02-exr-shadow-speed width=0.8}
Bóng của Mặt Trăng trên Trái Đất lúc giữa trưa, nhìn từ phía bắc, không theo tỉ lệ. Bóng chuyển động về phía đông nhanh hơn mặt đất quay, và tốc độ so với mặt đất là hiệu của hai mũi tên (@exr:ems-shadow-speed).
:::

::: exercise exr:ems-saros-next (Lần nhật thực tiếp theo trong một chuỗi saros) {level=1 kind=computation}
Lần nhật thực toàn phần ngày 12 tháng 8 năm 2026 đạt thực cực đại vào khoảng 17:46 UT, ngoài khơi bờ biển phía tây Iceland. (a) Cộng thêm một chu kì saros, $\qty{6585.32}{d}$, và tìm ngày và giờ của lần nhật thực tiếp theo thuộc cùng chuỗi saros. Hãy tính cả các ngày nhuận. (b) Đường đi của bóng dời đi bao nhiêu độ kinh độ, và theo hướng nào? (c) Sau ba chu kì saros, đường đi trở lại gần cùng kinh độ. Giải thích vì sao, và tìm ngày đó.
:::

## Khoảng cách

::: exercise exr:ems-small-angle-bound (Quy tắc góc nhỏ tốt đến đâu?) {level=3 kind=derivation}
(a) Đặt $f(\theta) = \tan\theta - \theta$. Chứng tỏ rằng $f'(\theta) = \tan^2\theta$, và từ đó suy ra $0 \le f(\theta) \le \theta^3$ với $0 \le \theta \le 0{,}1$. (b) Dùng chuỗi $\arctan u = u - u^3/3 + \dots$ để chứng tỏ rằng $D/d$ lớn hơn góc chính xác $2\arctan(D/2d)$ một phần bằng $\theta^2/12$, ở bậc thấp nhất. (c) Tìm phần này cho trăng tròn và cho một góc $\qty{10}{°}$.
:::

::: exercise exr:ems-aristarchus-error (Một phần mười độ) {level=2 kind=computation}
(a) Dùng @eq:ems-aristarchus để tìm $d_\odot/d_M$ với $E = \qty{89.753}{°}$, $\qty{89.853}{°}$ và $\qty{89.953}{°}$, @fig:ems-exr-aristarchus-error. (b) Góc ly giác của Mặt Trăng tăng khoảng $\qty{12.19}{°}$ mỗi ngày. Để xác định $E$ với sai số không quá $\qty{0.1}{°}$, thời điểm trăng bán nguyệt phải được biết chính xác đến mức nào? (c) Giả sử Aristarchus đã xác định thời điểm trăng bán nguyệt với sai số không quá một giờ. Ông sẽ tìm được khoảng tỉ số nào?
:::

::: figure fig:ems-exr-aristarchus-error {fig=a1-02-exr-aristarchus-error width=0.8}
Tỉ số $d_\odot/d_M = 1/\cos E$ với $E$ từ $\qty{89.6}{°}$ đến $\qty{89.99}{°}$ trên thang logarit, với dải $\qty{89.853}{°} \pm \qty{0.1}{°}$ được tô đậm và ba giá trị được đánh dấu của nó (@exr:ems-aristarchus-error).
:::

::: exercise exr:ems-aristarchus-numbers (Aristarchus với các con số của chính ông) {level=3 kind=context}
Aristarchus cho rằng Mặt Trăng chiếm một phần mười lăm của một cung hoàng đạo, $\qty{2}{°}$, và bóng của Trái Đất ở chỗ Mặt Trăng rộng bằng hai Mặt Trăng [@heath1913]. Hãy dùng @eq:ems-hipparchus với tỉ số 19 của ông cho $d_\odot/d_M$, và với Mặt Trời và Mặt Trăng có cùng kích thước góc. (a) Chứng tỏ rằng thị sai của Mặt Trăng là $\pi_M = 3s \times 19/20$, trong đó $s$ là bán kính góc của Mặt Trăng. (b) Tìm khoảng cách đến Mặt Trăng tính theo bán kính Trái Đất, và đường kính của Mặt Trăng và của Mặt Trời tính theo đường kính Trái Đất. (c) Archimedes kể lại rằng về sau Aristarchus lấy đường kính của Mặt Trời là $\qty{0.5}{°}$ [@heath1913]. Làm lại (b) với $s = \qty{0.25}{°}$. Kết quả nào thay đổi, kết quả nào không, và vì sao?
:::

::: exercise exr:ems-pinhole-moon (Ảnh của Mặt Trăng qua lỗ kim) {level=1 kind=computation}
Trăng tròn chiếm $\qty{0.518}{°}$. (a) Một lỗ rộng $\qty{1.0}{mm}$ tạo ảnh của nó trên một tấm bìa cách $\qty{2.00}{m}$. Dùng @eq:ems-pinhole, cộng thêm độ rộng của lỗ, để tìm độ rộng của ảnh, @fig:ems-exr-pinhole-moon. (b) Tấm bìa phải ở cách bao xa để độ rộng của lỗ bằng một phần mười của $\theta x$? (c) Ở khoảng cách $\qty{2.00}{m}$, ảnh của Mặt Trăng rộng $\qty{18.1}{mm}$ sau khi trừ đi độ rộng của lỗ. Tìm khoảng cách đến Mặt Trăng từ đường kính $\qty{3474.8}{km}$ của nó.
:::

::: figure fig:ems-exr-pinhole-moon {fig=a1-02-exr-pinhole-moon width=0.8}
Các tia từ hai mép của Mặt Trăng cắt nhau trong một lỗ rộng $a$ và tạo một ảnh rộng $\theta x + a$ trên một tấm bìa ở khoảng cách $x$, không theo tỉ lệ (@exr:ems-pinhole-moon).
:::

::: exercise exr:ems-llr-times (Ánh sáng đến Mặt Trăng và trở về) {level=1 kind=computation}
(a) Tìm thời gian đi và về của một xung laser từ tâm Trái Đất đến tâm Mặt Trăng và trở lại, ở các khoảng cách $\qty{356700}{km}$, $\qty{384400}{km}$ và $\qty{406600}{km}$. Lấy \const{c}. (b) Mặt Trăng lùi xa thêm $\qty{38.30}{mm}$ mỗi năm [@williams2016]. Mỗi năm thời gian đi và về tăng thêm bao nhiêu? (c) Một trạm đo thời gian của mỗi xung trở về với độ chính xác $\qty{10}{ps}$. Điều này ứng với khoảng cách bao nhiêu?
:::

## Thủy triều và độ dài ngày

::: exercise exr:ems-tide-angles (Thủy triều trong một tháng) {level=2 kind=computation}
Lấy các thủy triều cân bằng $h_M = \qty{0.538}{m}$ và $h_\odot = \qty{0.247}{m}$ của M1. (a) Dùng @eq:ems-tide-sum để tìm biên độ triều ở các góc ly giác $E = \qty{0}{°}$, $\qty{30}{°}$, $\qty{45}{°}$, $\qty{60}{°}$ và $\qty{90}{°}$. (b) Khoảng bao nhiêu ngày sau trăng non thì biên độ triều nằm giữa biên độ triều cường và biên độ triều kém? (c) Vì sao trong @eq:ems-tide-sum có $2E$ mà không phải $E$?
:::

::: exercise exr:ems-elatina (Mặt Trăng cách đây 620 triệu năm) {level=3 kind=data}
Các lớp trầm tích thủy triều ở Elatina cho 13,1 tháng giao hội và 400 ngày trong một năm [@williams2000]. (a) Từ độ dài của năm, $\qty{8766.15}{h}$, hãy tìm tháng giao hội tính theo ngày của thời đó, và tính theo ngày hiện nay. (b) Tìm tháng thiên văn của thời đó, tính theo ngày hiện nay, bằng @eq:ems-synodic. (c) Theo định luật thứ ba của Kepler, chu kì của Mặt Trăng tỉ lệ với $d^{3/2}$. Tìm khoảng cách đến Mặt Trăng khi đó, dưới dạng một phần của khoảng cách ngày nay. (d) Một sai số 0,1 trong số tháng làm thay đổi kết quả (c) như thế nào?
:::

::: exercise exr:ems-clock-behind (Đồng hồ Trái Đất chậm dần) {level=2 kind=estimation}
(a) Ngày dài thêm $\qty{2.3}{ms}$ mỗi thế kỉ. Sau một thế kỉ, một đồng hồ chạy theo sự quay của Trái Đất chậm hơn một đồng hồ đều bao nhiêu giây, nếu lúc đầu hai đồng hồ chỉ cùng giờ? (b) Với tốc độ này, sau một triệu năm ngày dài thêm bao nhiêu? (c) Trong 27 thế kỉ qua, ngày dài thêm trung bình $\qty{1.8}{ms}$ mỗi thế kỉ [@stephenson2016]. Từ năm 700 trước Công nguyên, Trái Đất đã chậm hơn một đồng hồ đều bao nhiêu giờ? Điều này làm đường đi của một lần nhật thực thời đó dời đi bao nhiêu độ kinh độ?
:::

## Bài thực hành

::: exercise exr:ems-lab-hcmc (Bản ghi bóng nắng từ Thành phố Hồ Chí Minh) {level=2 kind=data}
Một bạn đọc ở Thành phố Hồ Chí Minh ($\qty{10.82}{°}$ B) thực hiện @lab:ems-shadows vào ngày 15 tháng 10 năm 2027 với một cái que cao $\qty{1.000}{m}$. Bản ghi dưới đây là mô phỏng: đó là bóng của Mặt Trời mô hình với sai số đọc $\qty{3}{mm}$, @fig:ems-exr-lab-data.

| giờ | 11:00 | 11:10 | 11:20 | 11:30 | 11:40 | 11:50 | 12:00 | 12:10 | 12:20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| bóng (m) | 0,399 | 0,376 | 0,358 | 0,348 | 0,350 | 0,355 | 0,361 | 0,381 | 0,397 |

(a) Một parabol khớp với bản ghi có điểm thấp nhất $\qty{0.349}{m}$ lúc 11:39. Tìm góc của Mặt Trời giữa trưa tính từ thiên đỉnh. (b) Bạn đọc ở Hà Nội tìm được $z = \qty{29.455}{°}$ cùng ngày, và cung kinh tuyến từ Thành phố Hồ Chí Minh đến Hà Nội dài $\qty{1129}{km}$. Tìm chu vi của Trái Đất từ hai thành phố. (c) Xích vĩ của Mặt Trời lúc giữa trưa là $-\qty{8.421}{°}$. Tìm vĩ độ của thành phố từ bản ghi của chính nó. (d) Vì sao số đọc ngắn nhất, $\qty{0.348}{m}$, cho giá trị kém hơn so với parabol?
:::

::: figure fig:ems-exr-lab-data {fig=a1-02-exr-lab-data width=0.8}
Bản ghi mô phỏng của @exr:ems-lab-hcmc: chín độ dài bóng dưới dạng các chấm, parabol khớp và điểm thấp nhất của nó lúc 11:39 (@exr:ems-lab-hcmc).
:::
