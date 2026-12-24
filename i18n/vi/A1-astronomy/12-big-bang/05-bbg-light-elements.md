---
title: Ba phút đầu tiên
source: content/A1-astronomy/12-big-bang/05-bbg-light-elements.md
source_hash: 078e36da
translator: agent:m1ch08
reviewed_by: ""
---

Các ngôi sao biến hiđrô thành heli, nên ta có thể chờ đợi heli hiếm ở những nơi ít sao từng sống. Thực ra không phải vậy. Những ngôi sao già nhất và khí của các thiên hà nhỏ, nơi ít nguyên tố nặng được tạo ra, vẫn giữ khoảng một phần tư khối lượng của chúng ở dạng heli. Mục này cho thấy quá khứ nóng của @sec:bbg-hot-past đã tạo ra lượng heli ấy trong vài phút đầu tiên, cùng với một chút đơteri và liti.

## Heli ở khắp nơi

Bao nhiêu phần khí của vũ trụ là heli, và nó đã có ở đó từ bao giờ? Mỗi thế hệ sao thêm heli và các nguyên tố nặng hơn vào khí quanh nó, nên cả hai cùng tăng theo thời gian. Các nhà thiên văn đo chúng trong những đám khí của các thiên hà nhỏ, từ các vạch trong phổ của chúng (@sec:spc-lines). Họ vẽ phần heli theo phần ôxi, rồi lần theo xu hướng ấy ngược về một chất khí hoàn toàn không có ôxi. Chất khí ấy, chưa ngôi sao nào chạm tới, vẫn có tỉ phần khối lượng heli $Y_\mathrm{p} = 0.245$, với độ bất định 0,003 [@aver2021]. Các ngôi sao trong suốt lịch sử của thiên hà còn kém xa mới tạo ra được ngần ấy, như @exr:bbg-helium-energy cho thấy. Heli phải có trước các ngôi sao.

Ý tưởng rằng các nguyên tố được nấu trong một vũ trụ sơ khai nóng bắt nguồn từ Gamow và học trò của ông là Ralph Alpher trong những năm 1940 [@alpher1948b]. Họ hi vọng tạo ra mọi nguyên tố theo cách đó. Phần ấy thất bại, nhưng các nguyên tố nhẹ thì ra đúng. Sự tạo thành các hạt nhân nhẹ trong những phút đầu tiên được gọi là **tổng hợp hạt nhân Vụ Nổ Lớn**.

## Neutron và proton

Một hạt nhân heli có hai proton và hai neutron, nên câu chuyện bắt đầu từ số neutron. Neutron nặng hơn proton một chút, ứng với năng lượng
$$ Q = (m_\mathrm{n} - m_\mathrm{p})\, c^2 = \qty{1.293}{MeV} . $$
Trong giây đầu tiên nhiệt độ cao hơn $\qty{1e10}{K}$, và $k_\mathrm{B} T$ lớn hơn $\qty{1}{MeV}$ (@fig:bbg-temp-time). Các phản ứng với electron, positron và neutrino biến neutron thành proton rồi ngược lại, nhiều lần mỗi giây. Trong một cân bằng như vậy hạt nặng hơn là hạt hiếm hơn, theo một thừa số giảm rất nhanh khi năng lượng dư của nó tăng:
$$ \frac{n}{p} = e^{-Q/k_\mathrm{B} T} . $$ {#eq:bbg-np-equilibrium}
Ở đây $n/p$ là số neutron ứng với mỗi proton.

Cân bằng ấy không kéo dài. Các phản ứng chậm đi rất nhanh khi nhiệt độ giảm. Gần $k_\mathrm{B} T = \qty{0.7}{MeV}$, khoảng một giây sau lúc bắt đầu, chúng trở nên quá chậm để theo kịp. Trong vài giây tỉ số chững lại gần 0,18, khoảng một neutron cho năm proton rưỡi. Hiện tượng này gọi là sự đóng băng của tỉ số. Tuy vậy neutron tự do không bền, và phân rã thành một proton, một electron và một phản neutrino với thời gian sống trung bình $\qty{878.4}{s}$ [@navas2024]. Vì thế tỉ số vẫn tiếp tục giảm chậm, như @fig:bbg-np-ratio cho thấy.

::: figure fig:bbg-np-ratio {fig=a1-12-np-ratio width=0.8}
Số neutron ứng với mỗi proton theo thời gian. Lúc đầu nó theo cân bằng của @eq:bbg-np-equilibrium (nét đứt). Gần một giây các phản ứng đóng băng, và tỉ số chững lại gần 0,18. Rồi các neutron tự do phân rã. Khi đơteri hình thành, hơn ba phút một chút sau lúc bắt đầu, tỉ số vào khoảng 1/7.
:::

## Nút cổ chai đơteri

Vì sao các neutron không kết hợp ngay với proton? Bước đầu tiên tới heli là một proton và một neutron dính vào nhau thành hạt nhân đơteri, với năng lượng liên kết $\qty{2.22}{MeV}$. Một photon có năng lượng lớn hơn thế sẽ phá hạt nhân ra lần nữa. Ở $\qty{0.7}{MeV}$ phần lớn photon quá yếu, nhưng số lượng của chúng lớn vô cùng. Có khoảng 1,6 tỉ photon cho mỗi proton hay neutron (@sec:bbg-hot-past). Số ít photon ở đuôi xa của đường cong Planck cũng đủ phá mọi hạt nhân đơteri ngay khi nó vừa hình thành.

@fig:bbg-bottleneck đếm số photon trên $\qty{2.22}{MeV}$ ứng với mỗi nucleon. Số ấy chỉ xuống dưới một ở gần $k_\mathrm{B} T = \qty{0.08}{MeV}$, tức khoảng $\qty{1e9}{K}$, hơn ba phút một chút sau lúc bắt đầu. Cho tới lúc đó đơteri không thể tồn tại, và không có đơteri thì không gì nặng hơn có thể hình thành. Các nhà thiên văn gọi sự chờ đợi này là nút cổ chai đơteri. Sự tái hợp ở @sec:bbg-hot-past cũng đã chờ theo cách như vậy, cho tới khi các photon trên $\qty{13.6}{eV}$ trở nên hiếm.

::: figure fig:bbg-bottleneck {fig=a1-12-bottleneck width=0.8}
Số photon đủ sức phá một hạt nhân đơteri, ứng với mỗi proton hay neutron, theo nhiệt độ. Với 1,6 tỉ photon cho mỗi nucleon, số ấy chỉ xuống dưới một ở gần $\qty{1e9}{K}$, thấp hơn nhiều so với nhiệt độ mà ở đó $k_\mathrm{B} T$ bằng năng lượng liên kết.
:::

Khi nút cổ chai mở ra, phần còn lại diễn ra nhanh. @fig:bbg-bbn-chain cho thấy các bước chính. Đơteri bắt proton, neutron và các hạt nhân đơteri khác, tạo ra heli 3 và triti, rồi chúng đi tiếp tới heli 4. Heli 4 giữ các nucleon của nó chặt hơn mọi hạt nhân nhẹ hơn, nên gần như mọi neutron còn tự do đều kết thúc bên trong nó. Không có hạt nhân bền nào có 5 hay 8 nucleon, nên chuỗi phản ứng gần như dừng ở heli. Một ít liti 7 hình thành, và không có gì nặng hơn với lượng đáng kể. Cacbon, ôxi và sắt của Trái Đất ra đời muộn hơn nhiều, từ các ngôi sao (@sec:die-supernovae) [@burbidge1957].

::: figure fig:bbg-bbn-chain {fig=a1-12-bbn-chain width=0.8}
Các phản ứng chính của những phút đầu tiên. Đơteri (D) là bước đầu và là nút cổ chai. Từ nó ra heli 3 và triti (T), và từ chúng ra heli 4. Các khoảng trống ở 5 và 8 nucleon chỉ để lại một chút liti 7.
:::

## Một phần tư là heli

Phần heli suy ra từ một phép đếm. Khi đơteri hình thành, có khoảng 7 proton cho mỗi neutron. Lấy 16 nucleon, gồm 2 neutron và 14 proton, như ở @fig:bbg-helium-count. Hai neutron kết hợp với 2 proton thành một hạt nhân heli có 4 nucleon, và 12 proton còn lại tự do làm hạt nhân hiđrô. Heli mang 4 trong 16 phần khối lượng, nên $Y = 0.25$.

::: figure fig:bbg-helium-count {fig=a1-12-helium-count width=0.5}
Đếm nucleon. Trong 16 nucleon có 2 neutron. Chúng vào một hạt nhân heli cùng 2 proton, và 12 proton còn lại ở dạng hiđrô. Heli giữ 4 trong 16, tức một phần tư khối lượng.
:::

Tổng quát, đặt $x = n/p$. Mọi neutron đều vào heli và kéo theo một proton, nên khối lượng trong heli gấp đôi khối lượng của các neutron. Tỉ phần khối lượng của heli khi đó là
$$ Y = \frac{2 x}{1 + x} . $$ {#eq:bbg-helium-fraction}
Cách tính này coi proton và neutron có cùng khối lượng, đúng tới một phần 700, và bỏ qua năng lượng liên kết.

::: example ex:bbg-helium (Phần heli từ tỉ số)
Khi đơteri hình thành, tỉ số neutron trên proton là $1/7$. Bao nhiêu phần khối lượng trở thành heli?

Theo @eq:bbg-helium-fraction, với $x = 1/7$,
$$ Y = \frac{2 \times 1/7}{1 + 1/7} = \frac{2/7}{8/7} = \frac{1}{4} = 0.25 . $$
Kết quả gần với giá trị đo được $Y_\mathrm{p} = 0.245$ [@aver2021]. Nếu các neutron không phân rã trong lúc chờ ở nút cổ chai, $x$ sẽ giữ gần 0,18, và $Y$ sẽ là 0,31. Vài phút phân rã tạo ra một khác biệt mà các nhà thiên văn đo được.
:::

## Đơteri và liti

Vũ trụ chứa bao nhiêu vật chất thường? Không phải mọi hạt nhân đơteri đều bị đốt, và phần nhỏ còn sót lại cho biết vật chất thường đậm đặc tới đâu. Trong một chất khí đặc hơn các hạt nhân gặp nhau thường xuyên hơn, nên nhiều đơteri đi tiếp tới heli hơn, và phần còn lại ít hơn. @fig:bbg-abundances cho thấy phần heli 4, đơteri và liti 7 theo khối lượng riêng của vật chất thường, tính bằng tỉ số giữa số nucleon và số photon. Phần heli hầu như không đổi, trong khi phần đơteri giảm rất nhanh khi khối lượng riêng tăng. Điều đó làm đơteri thành chiếc cân tốt nhất để cân vật chất thường.

::: figure fig:bbg-abundances {fig=a1-12-abundances width=1 interactive=bbg-abundances}
Phần heli 4 (theo khối lượng), đơteri và liti 7 (theo số hạt, so với hiđrô) do những phút đầu tiên để lại, theo số nucleon ứng với mỗi $10^{10}$ photon [@steigman2012; @kneller2004]. Các dải cho các giá trị đo được [@aver2021; @cooke2018; @sbordone2010], và dải đứng cho khối lượng riêng tìm được từ CMB [@planck2020]. Trong bản động bạn đặt khối lượng riêng và đọc ba phần ấy so với các dải của chúng.
:::

Đơteri dễ vỡ, và các ngôi sao phá hủy nó, nên phải đo nó trong chất khí mà các ngôi sao hầu như chưa chạm tới. Chất khí như thế nằm trong những đám mây ở xa, nhìn trên nền ánh sáng của một chuẩn tinh phía sau chúng. Đám mây hấp thụ ánh sáng ở các vạch của hiđrô, và ngay bên cạnh, ở các vạch hơi lệch của đơteri. Bảy đám mây như thế cho $\mathrm{D/H} = 2.527 \times 10^{-5}$, với độ bất định $0.030 \times 10^{-5}$ [@cooke2018]. Kết quả ấy xác định khối lượng riêng của vật chất thường tới khoảng một phần trăm.

Bức xạ phông vi sóng vũ trụ cho cùng khối lượng riêng ấy theo một cách khác, từ độ cao của các đỉnh ở @fig:bbg-power [@planck2020]. Một phép đo đến từ những phút đầu tiên, phép kia từ 370 000 năm sau, bằng những quá trình vật lí chẳng có gì chung. Chúng khớp nhau trong khoảng 3 phần trăm, một trong những phép thử mạnh nhất của cả bức tranh. Cả hai đều nói rằng vật chất thường chiếm khoảng 5 phần trăm khối lượng riêng của vũ trụ. Vì vật chất nói chung chiếm khoảng 31 phần trăm, phần lớn của nó không thể là vật chất thường. Đó là vật chất tối của @sec:mwy-dark-matter.

Liti không khớp tốt như vậy. Mô hình dự đoán khoảng 5 nguyên tử liti 7 cho mỗi $10^{10}$ nguyên tử hiđrô [@fields2020]. Những ngôi sao già nhất của thiên hà chỉ cho khoảng 1,6, ít hơn ba lần [@sbordone2010]. Có thể các ngôi sao phá hủy một phần liti của chúng qua hàng tỉ năm, hoặc có thể thiếu một mảnh nào đó của vật lí hạt nhân. Vấn đề liti này vẫn còn bỏ ngỏ vào năm 2026.

::: check chk:bbg-light-elements
1. Vì sao sự đóng băng của tỉ số $n/p$ quan trọng hơn thời điểm chính xác mà heli hình thành?
2. Tìm $n/p$ từ @eq:bbg-np-equilibrium ở $k_\mathrm{B} T = \qty{0.7}{MeV}$.
3. Vì sao đơteri chưa hình thành cho tới khi $k_\mathrm{B} T \approx \qty{0.08}{MeV}$, dù năng lượng liên kết của nó là $\qty{2.22}{MeV}$?
4. Một vũ trụ có nhiều vật chất thường hơn sẽ tạo đơteri sớm hơn một chút. Cuối cùng nó có nhiều heli hơn hay ít hơn? Nhiều đơteri hơn hay ít hơn?
:::
