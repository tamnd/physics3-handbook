---
title: "Thực hành: nam châm và cuộn dây"
source: content/R1-special-relativity/11-electromagnetism-and-relativity/05-emr-magnet-coil-lab.md
source_hash: "8baf99ad"
translator: agent
reviewed_by: ""
---

Chương 2 mở đầu bằng nam châm và cuộn dây của Einstein (@sec:pst-postulates), và @sec:emr-transform đã tìm ra quy tắc nối hai câu chuyện ấy với nhau. Trong bài thực hành này, bạn dựng cả hai trường hợp trên mặt bàn. Một nam châm nhỏ gắn ở đầu que đi qua một cuộn dây. Ở một kiểu lần đo, bạn đẩy nam châm qua cuộn dây; ở kiểu kia, bạn trượt cuộn dây qua nam châm. Bo mạch của E1 ghi điện áp của cuộn dây mỗi mili giây. Nếu chỉ chuyển động tương đối là đáng kể, hai kiểu lần đo cho cùng một xung ở cùng một tốc độ.

::: figure fig:emr-lab-setup {fig=r1-11-lab-setup width=1}
Cách bố trí, không theo tỉ lệ. (a) Một cuộn dây 300 vòng nằm ở giữa một ống nhựa; đầu trước của ống được đánh dấu bằng băng dính. Một nam châm hình trụ được dán vào đầu que gỗ, cực bắc N ở mũi. Ở lần đo A, ống được dán xuống bàn và bạn đẩy que. Ở lần đo B, đầu xa của que được dán xuống bàn và bạn đẩy ống dọc theo que. Ở cả hai lần đo, nam châm đi vào cuộn dây từ đầu trước, cực bắc đi trước. (b) Mạch điện. Hai điện trở \qty{10}{k\ohm} giữ đầu E của cuộn dây ở một nửa điện áp nguồn, khoảng \qty{2.5}{V}, với một tụ điện \qty{100}{nF} nối xuống đất. Đầu S nối vào đầu vào A0 qua một điện trở \qty{1}{k\ohm}.
:::

::: lab lab:emr-coil (Nam châm và cuộn dây) {kind=home kit=maker}
*Dụng cụ.* Bo mạch của bộ dụng cụ chế tạo (một Arduino Uno hoặc một bo tương thích) với cáp USB của nó và một máy tính. Một nam châm neodymi hình trụ, loại N42, đường kính \qty{10}{mm} và dài \qty{10}{mm}: đó là nam châm của E1, Chương 10, có mômen \qty{0.80}{A m^2}. Một que gỗ đường kính \qty{10}{mm} và dài \qty{30}{cm}, và keo dán. Một ống nhựa dài \qty{20}{cm}, đường kính trong khoảng \qty{13}{mm} và đường kính ngoài \qty{16}{mm}, trong đó que gỗ trượt dễ dàng. Khoảng \qty{20}{m} dây đồng tráng men dày \qty{0.15}{mm}. Hai điện trở \qty{10}{k\ohm}, một điện trở \qty{1}{k\ohm}, một tụ điện \qty{100}{nF}, một bảng cắm, dây nối, băng dính, giấy nhám mịn và một la bàn.

*Các bước.*

1. Tìm cực bắc của nam châm: nó đẩy ra xa đầu kim la bàn chỉ về phía bắc. Dán nam châm vào một đầu que gỗ với cực bắc quay ra ngoài, và chờ keo khô.
2. Đánh dấu một đầu ống làm đầu trước bằng một mẩu băng dính. Quấn hai vòng băng dính quanh khoảng giữa ống, cách nhau \qty{5}{mm}. Giữa hai vòng ấy, quấn 300 vòng dây, khoảng mười lớp, luôn ngược chiều kim đồng hồ khi nhìn từ đầu trước. Gọi đầu dây lúc bắt đầu quấn là S, và đầu kia là E. Để thừa \qty{50}{cm} ở mỗi đầu, xoắn hai đầu thừa vào nhau, và chà sạch lớp men ở xentimét cuối cùng của chúng.
3. Lắp mạch của @fig:emr-lab-setup(b). Nối hai điện trở \qty{10}{k\ohm} nối tiếp từ chân 5V tới GND, và nối tụ điện từ điểm giữa của chúng tới GND. Nối E vào điểm giữa ấy, và nối S vào A0 qua điện trở \qty{1}{k\ohm}.
4. Lập trình cho bo mạch. Mỗi lần một kí tự được gửi từ cửa sổ serial monitor, bo đọc A0 mỗi mili giây trong \qty{3}{s}, và gửi mỗi số đọc thành một dòng ở tốc độ 115200 baud. Một số đọc là một số nguyên từ 0 tới 1023, và một bậc bằng $\qty{5.00}{V}/1023 = \qty{4.9}{mV}$. Khi không có nam châm ở gần, các số đọc nằm gần 512, lệch vài bậc nếu hai điện trở không bằng nhau. Phần phân tích tìm mức nghỉ này cho từng lần đo, nên độ lệch ấy không gây hại gì.
5. Lần đo A. Cuộn dây dày hơn ống khoảng \qty{3}{mm}, nên hãy kê dưới mỗi đầu ống một miếng bìa dày khoảng \qty{2}{mm}, để ống không bập bênh trên cuộn dây. Dán ống nằm phẳng trên các miếng bìa. Đưa đầu có nam châm của que vào trong đầu trước của ống một đoạn \qty{3}{cm}. Gửi một kí tự. Trong vòng một giây, đẩy que đi khoảng \qty{14}{cm} bằng một cú đẩy đều, để nam châm đi qua cuộn dây và dừng lại cách nó khoảng \qty{7}{cm}. Lưu 3000 dòng vào một tệp.
6. Vẽ đồ thị của lần đo đầu tiên này từ tệp của nó, bằng một bảng tính hoặc một chương trình ngắn. Cửa sổ serial plotter chỉ hiện vài chục số đọc mỗi lúc, nên một lần đo dài \qty{3}{s} trôi qua quá nhanh để bạn kịp xem. Các số đọc trước hết tụt xuống dưới mức nghỉ, rồi vọt lên trên nó. Đoạn văn ngay sau bài thực hành giải thích dấu này. Nếu thùy đầu tiên đi lên, cuộn dây đã được quấn theo chiều ngược lại: hãy đổi chỗ S và E, rồi làm lại lần đo đầu tiên.
7. Làm mười lần đo, với các cú đẩy kéo dài từ khoảng \qty{0.8}{s} xuống khoảng \qty{0.3}{s}. Một cú đẩy bằng tay nhanh nhất ở gần quãng giữa, nơi có cuộn dây, nên nam châm đi qua cuộn dây nhanh hơn tốc độ trung bình của cú đẩy. Điều đó không gây hại gì, vì cả $V_\mathrm{p}$ lẫn $\Delta t_\mathrm{pp}$ đều đến từ lúc đi qua cuộn dây.
8. Lần đo B. Gỡ ống ra, và dán \qty{5}{cm} cuối của đầu trơn của que xuống bàn. Trượt đầu trước của ống chụp qua nam châm một đoạn \qty{3}{cm}. Cầm ống ở đầu sau sao cho cuộn dây không chạm bàn, hoặc lót một tờ giấy trơn bên dưới, để cuộn dây không bị cọ. Gửi một kí tự, và đẩy ống đi khoảng \qty{14}{cm} về phía băng dính bằng một cú đẩy đều. Để dây nối chùng, để chúng không kéo bo mạch. Bạn cũng vẽ đồ thị của lần đo đầu tiên kiểu này: nó cũng tụt xuống trước. Làm mười lần đo, với các cú đẩy kéo dài trong cùng khoảng ấy.

::: safety
Nam châm neodymi rất mạnh. Hai nam châm, hoặc một nam châm và một vật bằng thép, hút vào nhau rất mạnh: chúng kẹp da, và nam châm có thể vỡ thành những mảnh sắc. Để nam châm tránh xa máy tạo nhịp tim và các thiết bị cấy ghép y tế khác, và tránh xa thẻ ngân hàng và điện thoại. Cất nó xa tầm tay trẻ nhỏ, vì trẻ có thể nuốt nó. Bo mạch chạy bằng nguồn USB \qty{5}{V}, và cuộn dây tạo ra chưa tới \qty{1.5}{V}. Không nối gì khác vào mạch, và chỉ thay đổi cách nối dây khi đã rút cáp USB.
:::
:::

Dấu của xung suy ra từ định luật Lenz (@sec:far-lenz). Khi cực bắc đi vào ở đầu trước, suất điện động đẩy một dòng điện có xu hướng đẩy nam châm lùi lại. Vậy dòng điện ấy tạo ra một cực bắc ở mặt trước của cuộn dây. Nhìn từ đầu trước, dòng điện ấy chạy ngược chiều kim đồng hồ, từ S tới E qua cuộn dây. Bên trong một nguồn, dòng điện chạy từ đầu âm tới đầu dương, nên E là đầu dương. Đầu vào A0 nối với S, và nó đọc được giá trị thấp hơn mức phân cực. Khi nam châm đi ra, dòng điện đổi chiều, và A0 đọc được giá trị cao hơn mức phân cực. Lần đo B cho cùng thứ tự ấy, vì mặt trước của cuộn dây lại gặp cực bắc trước.

## Phân tích

Với mỗi lần đo, lấy giá trị trung bình $n_0$ của 200 số đọc đầu tiên, trước khi nam châm tới gần. Đổi mỗi số đọc $n$ thành điện áp $V = (n - n_0) \times \qty{5.00}{V}/1023$. Một lần đo là một xung có hai thùy, một thùy tụt xuống và một thùy vọt lên. Ghi lại điện áp đỉnh $V_\mathrm{p}$, bằng một nửa hiệu giữa giá trị $V$ cao nhất và thấp nhất, và khoảng thời gian $\Delta t_\mathrm{pp}$ giữa chúng. Cộng các số đọc của mỗi thùy, tính từ chỗ đi qua số không ra phía ngoài, rồi nhân với \qty{1}{ms}. Lấy trung bình hai diện tích: một sai số ở mức nghỉ cộng thêm vào thùy này đúng lượng mà nó bớt đi ở thùy kia.

Các lần đo cho ra hai kết quả. Thứ nhất, theo @eq:far-pulse, mỗi thùy có diện tích $N\Phi_0$, với $\Phi_0$ là từ thông qua một vòng dây khi nam châm ở giữa cuộn dây. Diện tích không phụ thuộc vào tốc độ, cũng không phụ thuộc vào vật nào chuyển động. Thứ hai, một lần đi qua với tốc độ gấp đôi cho một xung cao gấp đôi và ngắn bằng một nửa. Vậy $V_\mathrm{p}\,\Delta t_\mathrm{pp}$ như nhau với mọi lần đo, và đồ thị của $V_\mathrm{p}$ theo $1/\Delta t_\mathrm{pp}$ là một đường thẳng đi qua gốc tọa độ. Nếu chỉ chuyển động tương đối là đáng kể, các lần đo của cả hai kiểu nằm trên cùng một đường thẳng, và diện tích của chúng bằng nhau.

Độ lớn của xung suy ra từ quy tắc của các trường.

::: example ex:emr-coil-emf (Suất điện động của cuộn dây từ quy tắc của các trường)
*Bài toán.* Nam châm của bài thực hành, có mômen $m = \qty{0.80}{A m^2}$, chuyển động với tốc độ $v = \qty{0.50}{m/s}$ dọc theo trục của cuộn dây. Cuộn dây có $N = 300$ vòng với bán kính trung bình $a = \qty{8.9}{mm}$. Coi nam châm là một lưỡng cực điểm và cuộn dây là một đường tròn. (a) Thành phần $B_\rho$ của từ trường của nam châm theo bán kính của cuộn dây lớn nhất ở chỗ dây khi nam châm còn cách cuộn dây $a/2$. Hãy tìm nó. (b) Tìm điện trường ở chỗ dây trong hệ của cuộn dây, và tìm suất điện động. (c) Tìm diện tích của mỗi thùy.

*Lời giải.* (a) Nhìn từ nam châm, dây ở khoảng cách $r = \sqrt{a^2 + a^2/4} = \qty{9.95}{mm}$, ở góc $\theta$ so với trục, với $\sin\theta = 2/\sqrt5$ và $\cos\theta = 1/\sqrt5$. Từ trường của một lưỡng cực (@eq:bsv-dipole) có thành phần $2\cos\theta$ theo $\hat{\mathbf{r}}$ và $\sin\theta$ theo $\hat{\boldsymbol{\theta}}$, tính theo đơn vị $\mu_0 m/(4\pi r^3)$. Theo bán kính của cuộn dây, $\hat{\mathbf{r}}$ góp phần $\sin\theta$ và $\hat{\boldsymbol{\theta}}$ góp phần $\cos\theta$. Vậy $B_\rho = (2\cos\theta\sin\theta + \sin\theta\cos\theta)\,\mu_0 m/(4\pi r^3) = 3\sin\theta\cos\theta\,\mu_0 m/(4\pi r^3)$. Với $\sin\theta\cos\theta = 2/5$ và $\mu_0/(4\pi) = 10^{-7}$ theo đơn vị SI,

$$
B_\rho = \frac{3 \times 0.40 \times 10^{-7} \times 0.80}{(9.95 \times 10^{-3})^3} = \qty{0.0974}{T} .
$$

(b) Trong hệ của nam châm không có điện trường. Cuộn dây chuyển động với vận tốc $-v$ dọc theo trục so với nam châm. Theo @eq:emr-transform-slow, hệ của cuộn dây có $\mathbf{E}' = (-\mathbf{v}) \times \mathbf{B}$. Thành phần của $\mathbf{B}$ dọc theo trục không cho gì, còn thành phần theo bán kính cho một điện trường dọc theo dây:

$$
E' = vB_\rho = 0.50 \times 0.0974 = \qty{0.0487}{V/m} .
$$

Điện trường hướng dọc theo dây ở mọi điểm của mỗi vòng. Dây dài $2\pi aN = \qty{16.8}{m}$, nên suất điện động là

$$
\mathcal{E} = 2\pi aN\,vB_\rho = 16.8 \times 0.0487 = \qty{0.82}{V} .
$$

(c) Trong mặt phẳng của cuộn dây, từ trường của lưỡng cực hướng ngược chiều $\mathbf{m}$, với độ lớn $\mu_0 m/(4\pi\rho^3)$ ở khoảng cách $\rho$ (@eq:mmt-dipole-field). Các đường sức của $\mathbf{B}$ khép kín, nên toàn bộ mặt phẳng không có từ thông tổng. Từ thông bên trong đường tròn bán kính $a$ bằng từ thông bên ngoài nó, với dấu ngược lại:

$$
\Phi_0 = \int_a^\infty \frac{\mu_0 m}{4\pi\rho^3}\,2\pi\rho\,\mathrm{d}\rho = \frac{\mu_0 m}{2a} = \frac{4\pi \times 10^{-7} \times 0.80}{2 \times 8.9 \times 10^{-3}} = \qty{5.65e-5}{Wb} .
$$

Theo @eq:far-pulse, mỗi thùy có diện tích $N\Phi_0 = 300 \times \qty{5.65e-5}{Wb} = \qty{16.9}{mV s}$.

*Kiểm tra.* Trong hệ của nam châm, trường hợp B, không có điện trường. Các điện tích của dây chuyển động với vận tốc $-v$ qua $B_\rho$, và lực từ lên mỗi điện tích, $q(-\mathbf{v}) \times \mathbf{B}$, cho cùng \qty{0.0487}{V/m} dọc theo dây. Đó là @eq:far-motional với $\ell = 2\pi aN$. Cả hai hệ đều cho \qty{0.82}{V}.
:::

Lưỡng cực điểm và đường tròn duy nhất là những mô hình thô ở đây. Nam châm dài bằng bán kính của cuộn dây, và dải dây của cuộn rộng \qty{5}{mm}. Vì thế phần lớn mômen và phần lớn các vòng dây nằm xa nhau hơn so với mô hình. Một mô hình trải nam châm dọc theo chiều dài của nó và trải các vòng dây trên cả dải cho \qty{0.70}{V} ở \qty{0.50}{m/s}, và \qty{15.5}{mV s} cho mỗi thùy. @fig:emr-lab-runs cho thấy các số đọc mô phỏng theo mô hình ấy.

::: figure fig:emr-lab-runs {fig=r1-11-lab-runs width=1}
Các số đọc mô phỏng, không phải một phép đo. Mô hình trải nam châm dọc theo chiều dài của nó, và trải 300 vòng dây thành mười lớp trong một dải rộng \qty{5}{mm}. Mỗi số đọc có một sai số ngẫu nhiên bằng 0,7 bậc của đầu vào. (a) Một lần đo của mỗi kiểu ở \qty{0.51}{m/s}, theo thời gian tính từ lúc đi qua số không. Cả hai tụt xuống khoảng \qty{-0.7}{V} và vọt lên khoảng \qty{0.7}{V}, với các đỉnh ở \qty{11}{ms} tới \qty{12}{ms} trước và sau lúc đi qua số không. (b) Điện áp đỉnh $V_\mathrm{p}$ theo $1/\Delta t_\mathrm{pp}$ với mười lần đo của mỗi kiểu, chấm đặc khi nam châm chuyển động và chấm rỗng khi cuộn dây chuyển động. Đường thẳng qua gốc tọa độ có độ dốc \qty{16.2}{mV s}. Diện tích trung bình của một thùy là \qty{15.44}{mV s} khi nam châm chuyển động và \qty{15.45}{mV s} khi cuộn dây chuyển động.
:::

## Bài thực hành kiểm tra điều gì

Trong các số đọc mô phỏng, diện tích của hai kiểu lần đo chênh nhau chưa tới một phần nghìn. Các lần đo của bạn sẽ phân tán nhiều hơn. Mức nghỉ trôi đi, và nam châm không lần nào đi qua đúng cùng một chỗ trong lòng ống. Ở cả hai kiểu lần đo, que gỗ nằm trên đáy ống, nên độ lệch khỏi trục gần như như nhau. Hai diện tích trung bình phải khớp nhau trong phạm vi sai số của chúng, $s/\sqrt{10}$ với mười lần đo có độ lệch chuẩn $s$. Thang đo $\qty{5.00}{V}/1023$ không chính xác, vì đầu vào so sánh điện áp với nguồn của bo mạch. Sai số ấy nhân cả hai kiểu lần đo với cùng một hệ số, nên nó không làm thay đổi tỉ số của chúng.

Tốc độ trong bài thực hành vào cỡ $10^{-9}c$, và $\gamma - 1$ vào cỡ $10^{-18}$. Bài thực hành không thấy được hệ số $\gamma$. Nó kiểm tra quy tắc bậc nhất $\mathbf{E}' = \mathbf{E} + \mathbf{v} \times \mathbf{B}$, và sự kiện làm điểm xuất phát cho Einstein: cuộn dây chỉ ghi lại chuyển động của nam châm so với nó. Các hệ số $\gamma$ của quy tắc chỉ lộ ra ở tốc độ cao, như trong trường của proton ở LHC trong @sec:emr-moving-charge.

::: check chk:emr-coil-lab
1. Vì sao diện tích của một thùy như nhau với một lần đi qua chậm và một lần đi qua nhanh?
2. Ở \qty{1}{m/s}, xung có $V_\mathrm{p} \approx \qty{1.4}{V}$ và $\Delta t_\mathrm{pp} \approx \qty{12}{ms}$. Đầu vào đọc được từ \qty{0}{V} tới \qty{5}{V}, với mức nghỉ ở \qty{2.5}{V}, mỗi mili giây một lần. Điều gì hỏng ở \qty{2}{m/s}?
3. Ở lần đo B, nam châm đứng yên. Trong hệ của nam châm, lực nào đẩy các điện tích chạy quanh cuộn dây, và trong hệ của cuộn dây, trường nào làm việc ấy?
:::
