---
title: "Thực hành: một mạch tích phân chạy bằng USB"
source: content/E2-electronics/05-operational-amplifiers/07-opa-integrator-lab.md
source_hash: "1c811092"
translator: agent
reviewed_by: ""
---

Mạch tích phân của @sec:opa-integrator biến một sóng vuông thành một sóng tam giác, với độ dốc do $R$ và $C$ quyết định. Trong bài thực hành này, bạn lắp nó từ một nửa của MCP6002, chạy bằng nguồn $\qty{5}{V}$ của USB. Bo mạch trong bộ dụng cụ cho ra sóng vuông ở một chân và ghi sóng tam giác ở một đầu vào của nó. Bạn so sánh độ dốc với $V/(RC)$. Từ mức của sóng tam giác, bạn còn tìm được điện áp lệch đầu vào của chính vi mạch mình dùng.

::: lab lab:opa-integrator (Độ dốc của một mạch tích phân) {kind=home kit=maker}
*Mục tiêu.* Lắp mạch tích phân ở @fig:opa-integrator với $R = \qty{100}{kΩ}$, $C = \qty{100}{nF}$ và $R_\mathrm{p} = \qty{1}{MΩ}$ trên nguồn $\qty{5}{V}$. Cấp cho nó một sóng vuông quanh $V_\mathrm{ref}$ ở $50$, $125$ và $\qty{250}{Hz}$. Đo các độ dốc và biên độ của sóng tam giác, so sánh chúng với @eq:opa-integrator, và tìm điện áp lệch $V_\mathrm{OS}$ của vi mạch.

*Dụng cụ.* Bo mạch vi điều khiển trong bộ dụng cụ (một Arduino Uno hoặc một bo mạch tương thích), kèm cáp USB và một máy tính. Một MCP6002 trong vỏ tám chân. Các điện trở $\qty{1}{MΩ}$, $\qty{100}{kΩ}$ và $\qty{10}{kΩ}$ (hai cái), sai số 1 %. Các tụ điện $\qty{100}{nF}$: một tụ màng sai số 5 % cho mạch tích phân, và hai tụ gốm. Một bảng cắm và dây nối. Đồng hồ vạn năng trong bộ dụng cụ. Bạn tự viết chương trình ngắn cho bo mạch: phần cách làm liệt kê các bước của nó.

*Trước khi lắp: làm thử bài thực hành trong đầu.* Đi qua từng bước với các con số thật.

1. *Nguồn và mức chuẩn.* USB cho khoảng $\qty{5}{V}$, chẳng hạn $V_\mathrm{CC} = \qty{4.95}{V}$. MCP6002 chạy được từ $\qty{1.8}{V}$ tới $\qty{6.0}{V}$, nên USB hợp với nó. Hai điện trở $\qty{10}{kΩ}$ chia đôi nguồn để tạo mức chuẩn $V_\mathrm{ref} \approx \qty{2.48}{V}$. Đầu vào không đảo chỉ lấy từ đó khoảng $\qty{1}{pA}$, nên cầu chia áp không bị tải. Một tụ gốm mắc song song với điện trở dưới giữ cho nhiễu của nguồn không tới được mức chuẩn.
2. *Sóng vuông.* Lệnh `tone(8, f)` biến chân 8 thành một sóng vuông giữa $\qty{0}{V}$ và $V_\mathrm{CC}$, ở mức cao trong nửa mỗi chu kì. Đo từ $V_\mathrm{ref}$, nó là $\pm V_\mathrm{CC}/2 = \pm\qty{2.475}{V}$, và vẫn cân bằng nếu USB cho nhiều hơn hay ít hơn một chút. Chân chỉ đẩy $\qty{25}{\mu A}$ qua $\qty{100}{kΩ}$, nên mức của nó hầu như không dịch.
3. *Độ dốc và biên độ.* $RC = \qty{10}{ms}$, nên đầu ra dịch với tốc độ $\qty{2.475}{V}/\qty{10}{ms} = \qty{248}{V/s}$, đi xuống khi chân ở mức cao và đi lên khi chân ở mức thấp. Ở $\qty{125}{Hz}$, mỗi nửa chu kì dài $\qty{4}{ms}$, và sóng tam giác có $\qty{0.99}{V}$ từ đỉnh tới đỉnh. Ở $\qty{50}{Hz}$ nó là $\qty{2.48}{V}$, và ở $\qty{250}{Hz}$ là $\qty{0.50}{V}$.
4. *Sự trôi.* Đầu vào chỉ cân bằng tốt đến mức cầu chia áp cho phép. Hai điện trở sai số 1 % có thể đặt $V_\mathrm{ref}$ lệch tới $\qty{25}{mV}$ khỏi $V_\mathrm{CC}/2$, và vi mạch còn thêm điện áp lệch tới $\qty{4.5}{mV}$. Không có $R_\mathrm{p}$, $\qty{30}{mV}$ chia cho $RC$ sẽ đẩy đầu ra đi với tốc độ $\qty{3}{V/s}$, tới một trong hai nguồn chỉ trong một giây. Có $R_\mathrm{p}$, hệ số khuếch đại với tín hiệu không đổi là $R_\mathrm{p}/R = 10$, và mức giữa của sóng tam giác dịch nhiều nhất $\qty{0.3}{V}$. Tần số gãy $1/(2\pi R_\mathrm{p}C) = \qty{1.6}{Hz}$ nằm xa phía dưới sóng vuông, nên $R_\mathrm{p}$ uốn các đường dốc nhiều nhất vài phần trăm.
5. *Giới hạn của vi mạch.* Trong trường hợp xấu nhất, ở $\qty{50}{Hz}$ với mức giữa dịch $\qty{0.3}{V}$, đầu ra chạy từ khoảng $\qty{0.9}{V}$ tới $\qty{4.1}{V}$. Khoảng ấy nằm gọn trong $\qty{0.025}{V}$ tới $\qty{4.925}{V}$, và cả hai đầu vào nằm ở $V_\mathrm{ref}$, trong dải của chúng. Sóng tam giác ở xa cả hai nguồn, nên không cần một mức chuẩn nhỏ như khi đo mức tối ở @sec:opa-transimpedance. Ở $\qty{125}{Hz}$, hệ số khuếch đại vòng hở vẫn là $\qty{1}{MHz}/\qty{125}{Hz} = 8000$. Đường dốc cần $\qty{248}{V/s}$, tức $\qty{0.00025}{V/\mu s}$, nhỏ hơn rất nhiều so với tốc độ biến thiên $\qty{0.6}{V/\mu s}$.
6. *Số đọc.* Đầu vào A0 biến khoảng $\qty{0}{V}$ tới $V_\mathrm{CC}$ thành một số từ 0 tới 1023, mỗi bước $\qty{4.83}{mV}$. Một lần đọc mất khoảng $\qty{112}{\mu s}$, nên một đường dốc $\qty{4}{ms}$ có khoảng 36 số đọc trải trên 200 bước. Bo mạch cũng so sánh với chính nguồn của nó, nên độ dốc tính theo bước trên giây không phụ thuộc vào $V_\mathrm{CC}$. Bo mạch giữ 300 số đọc, tức 600 byte, trong bộ nhớ 2048 byte của nó.

*Lắp đặt.*

1. Nối bo mạch với máy tính. Đo hiệu điện thế của chân ghi 5V so với GND bằng đồng hồ vạn năng, rồi ghi lại làm $V_\mathrm{CC}$. Đo cả bốn điện trở.
2. Rút bo mạch ra. Lắp mạch ở @fig:opa-lab-setup. Chú ý khía của MCP6002: nhìn từ trên với khía ở phía trên, chân 1 nằm bên trái khía. Mắc một tụ gốm từ chân 8 tới chân 4, sát vi mạch.
3. Biến nửa không dùng thành một bộ lặp của mức chuẩn: chân 5 nối với $V_\mathrm{ref}$, chân 6 nối với chân 7. Một đầu vào để hở có thể làm nửa không dùng dao động và gây nhiễu cho nửa kia.
4. Cắm bo mạch vào. Đo $V_\mathrm{ref}$ so với GND.

::: figure fig:opa-lab-setup {fig=e2-05-lab-setup width=0.9}
Mạch của @lab:opa-integrator. Chân 8 của bo mạch cấp sóng vuông qua $R = \qty{100}{kΩ}$ vào đầu vào đảo, chân 2, của một nửa MCP6002. Tụ $C = \qty{100}{nF}$ và $R_\mathrm{p} = \qty{1}{MΩ}$ nối từ chân 2 tới đầu ra, chân 1, do đầu vào A0 đọc. Hai điện trở $\qty{10}{kΩ}$ chia đôi nguồn $\qty{5}{V}$ của bo mạch để tạo $V_\mathrm{ref}$ ở chân 3. Vi mạch lấy nguồn từ các chân 5V và GND của bo mạch, vào chân 8 và chân 4 của nó.
:::

*Cách làm.* Chương trình làm các bước dưới đây một lần cho mỗi tần số.

1. Nó gọi `tone(8, f)` rồi chờ $\qty{1}{s}$, gấp mười lần $R_\mathrm{p}C$, để sóng tam giác ổn định.
2. Nó ghi lại thời điểm tính bằng micrô giây, đọc A0 300 lần nhanh nhất có thể, rồi ghi lại thời điểm lần nữa.
3. Nó gửi hai thời điểm và 300 số đọc tới máy tính.

Chạy chương trình ở $50$, $125$ và $\qty{250}{Hz}$. Sau đó, khi sóng $\qty{125}{Hz}$ đang phát, đo giá trị trung bình của sóng vuông so với $V_\mathrm{ref}$. Đặt đồng hồ vạn năng ở thang điện áp một chiều nhỏ nhất, nối từ chân 8 tới chân 3. Phần lớn đồng hồ đọc giá trị trung bình của một sóng nhanh như thế. Cuối cùng, rút bo mạch ra, tháo $R_\mathrm{p}$, cắm lại, và theo dõi A0 trong vài giây.

*Phân tích.*

1. Đổi mỗi số đọc $N$ thành một hiệu điện thế, $V = N \times V_\mathrm{CC}/1024$. Khoảng thời gian giữa hai lần đọc bằng thời gian của 300 lần đọc chia cho 300. Vẽ bản ghi của mỗi tần số theo thời gian.
2. Khớp một đường thẳng với mỗi đường dốc, bỏ đi $\qty{0.3}{ms}$ ở mỗi đầu, nơi chỗ đổi chiều rơi vào giữa hai lần đọc. Lấy trung bình độ dốc đi lên và độ dốc đi xuống của mỗi tần số.
3. So sánh các độ dốc với $V_\mathrm{CC}/(2RC)$, dùng $V_\mathrm{CC}$ và $R$ của bạn cùng $C = \qty{100}{nF}$. Chênh lệch có nằm trong 5 % của tụ không? Tìm $C$ làm cho chúng khớp nhau.
4. Vẽ biên độ của sóng tam giác theo tần số trên thang logarit. Nó có giảm theo $1/f$ không?
5. Mức giữa của sóng tam giác nằm ở $V_\mathrm{ref} - (R_\mathrm{p}/R)\,\delta + (1 + R_\mathrm{p}/R)\,V_\mathrm{OS}$, trong đó $\delta$ là giá trị trung bình của đầu vào trừ $V_\mathrm{ref}$, tức số đọc của đồng hồ. Giải ra $V_\mathrm{OS}$. Nó có nằm trong khoảng $\pm\qty{4.5}{mV}$ của bảng thông số không?
6. Không có $R_\mathrm{p}$, đầu ra chạy tới một nguồn nhanh đến đâu, và tới nguồn nào? Điều đó có khớp với dấu của $\delta$ và $V_\mathrm{OS}$ không?

*Một bản ghi mẫu.* Các con số dưới đây là mô phỏng, không phải số đo. Chúng lấy từ một bộ khuếch đại thuật toán lí tưởng với $V_\mathrm{OS} = +\qty{1.2}{mV}$, $V_\mathrm{CC} = \qty{4.950}{V}$, $V_\mathrm{ref} = \qty{2.478}{V}$, $R = \qty{99.6}{kΩ}$ theo số đo, $R_\mathrm{p} = \qty{1.00}{MΩ}$ và tụ thật $C = \qty{98.3}{nF}$. Mỗi số đọc được làm tròn tới một bước của đầu vào, sau khi cộng một nhiễu cỡ nửa bước. Bản ghi của bạn sẽ khác, và tìm ra vì sao khác cũng là một phần của bài thực hành.

| $f$ (Hz) | 50 | 125 | 250 |
| --- | --- | --- | --- |
| độ dốc đi lên (V/s) | 256,7 | 252,7 | 252,4 |
| độ dốc đi xuống (V/s) | -252,5 | -252,7 | -252,3 |
| từ đỉnh tới đỉnh (V) | 2,523 | 1,010 | 0,508 |
| mức giữa (V) | 2,523 | 2,521 | 2,521 |

::: figure fig:opa-lab-record {fig=e2-05-lab-record width=1}
Bản ghi mẫu của @lab:opa-integrator, mô phỏng. (a) Các số đọc ở $\qty{125}{Hz}$ trong $\qty{16}{ms}$, với các đường thẳng khớp với các đường dốc. Sóng tam giác chạy từ $\qty{2.02}{V}$ tới $\qty{3.03}{V}$, quanh một mức giữa cao hơn $V_\mathrm{ref}$ (nét đứt) $\qty{43}{mV}$. (b) Biên độ của sóng tam giác theo tần số, trên thang logarit, với đường $V_\mathrm{CC}/(4fRC)$ ứng với $C = \qty{100}{nF}$. Các điểm nằm cao hơn đường ấy khoảng 2 %.
:::

Dự đoán với $C = \qty{100}{nF}$ là $\qty{4.950}{V}/(2 \times \qty{99.6}{kΩ} \times \qty{100}{nF}) = \qty{248.5}{V/s}$. Ở $125$ và $\qty{250}{Hz}$, bản ghi mẫu cho $\qty{252.6}{V/s}$, lớn hơn $1{,}6$ %. Khi đó tụ là $\qty{98.4}{nF}$, nằm gọn trong 5 % của nó. Ở $\qty{50}{Hz}$, độ dốc đi lên lớn hơn: mỗi đường dốc giờ dài $\qty{10}{ms}$, và dòng rò qua $R_\mathrm{p}$ uốn nó nhiều hơn. Biên độ giảm theo $1/f$, từ $\qty{2.52}{V}$ xuống $\qty{0.51}{V}$ khi tần số tăng năm lần.

Đồng hồ đọc được $\delta = \qty{-3.0}{mV}$, và mức giữa cao hơn $V_\mathrm{ref}$ $\qty{43}{mV}$. Khi đó $\qty{43}{mV} = 10{,}04 \times \qty{3.0}{mV} + 11{,}04\,V_\mathrm{OS}$ cho $V_\mathrm{OS} = \qty{1.2}{mV}$. Qua hệ số khuếch đại 11, bài thực hành đã đọc được điện áp lệch tới một phần nhỏ của milivôn. Riêng đồng hồ thì không thấy được nó.

::: safety
Chỉ dùng điện một chiều từ $\qty{9}{V}$ trở xuống, lấy từ pin hoặc từ cổng USB, không bao giờ dùng điện lưới: đây là quy tắc cho mọi bài thực hành của tập này. Trong bài này, nguồn duy nhất là nguồn $\qty{5}{V}$ của USB, qua bo mạch. MCP6002 chịu được nhiều nhất $\qty{6}{V}$, nên không bao giờ nối nó với một cục pin $\qty{9}{V}$. Cắm vi mạch đúng chiều, với khía như ở bước 2 của phần lắp đặt. Một vi mạch cắm ngược sẽ nóng lên chỉ sau vài giây. Rút bo mạch ra trước mỗi lần thay đổi mạch, và không bao giờ nối chân 5V với GND.
:::
:::
