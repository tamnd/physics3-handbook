---
title: "Thực hành: một bộ khuếch đại chạy bằng pin"
source: content/E2-electronics/04-transistors/07-trn-amp-lab.md
source_hash: "c1d838bf"
translator: agent
reviewed_by: ""
---

Bộ khuếch đại của chương đã được vẽ và tính toán. Trong bài thực hành này, bạn lắp nó trên bảng cắm với một cục pin $\qty{9}{V}$ và đo nó bằng card âm thanh ở @sec:sig-sound-card. Bạn đo điểm làm việc của nó bằng đồng hồ vạn năng, đo hệ số khuếch đại từ $\qty{20}{Hz}$ đến $\qty{20}{kHz}$, và đo độ méo khi tín hiệu lớn dần. Tầng có một điện trở $\qty{100}{Ω}$ không nối thoát ở cực phát, nên hệ số khuếch đại của nó vào khoảng 28 và chủ yếu do các điện trở quyết định. Sau đó, một dây nối tắt điện trở ấy cho hệ số khuếch đại đầy đủ, và bạn nghe và thấy cái giá phải trả.

::: lab lab:trn-amp (Hệ số khuếch đại và độ méo của một tầng phát chung) {kind=home kit=maker}
*Mục tiêu.* Lắp một tầng phát chung dùng 2N3904 chạy bằng pin $\qty{9}{V}$. Đo điểm làm việc của nó, hệ số khuếch đại từ $\qty{20}{Hz}$ đến $\qty{20}{kHz}$, và độ méo hoạ âm bậc hai ở $\qty{1}{kHz}$ khi có và khi không có hồi tiếp âm ở cực phát. So sánh chúng với @eq:trn-bias, @eq:trn-degen và @fig:trn-distortion.

*Dụng cụ.* Một tranzito 2N3904. Một cục pin $\qty{9}{V}$ có đầu kẹp. Các điện trở $\qty{47}{kΩ}$, $\qty{10}{kΩ}$ (bốn cái), $\qty{4.7}{kΩ}$, $\qty{820}{Ω}$, $\qty{220}{Ω}$ và $\qty{100}{Ω}$. Các tụ điện hoá $\qty{10}{\mu F}$ (hai cái) và $\qty{22}{\mu F}$, chịu được từ $\qty{16}{V}$ trở lên. Một bảng cắm và dây nối. Đồng hồ vạn năng trong bộ dụng cụ. Card âm thanh, dây cáp và chương trình của @lab:sig-bode, cùng một cách khớp một hình sin và hoạ âm bậc hai của nó với một bản ghi.

*Trước khi lắp: làm thử bài thực hành trong đầu.* Đi qua từng bước với các con số thật.

1. *Phân cực.* Với $R_\mathrm{E} = \qty{100}{Ω} + \qty{820}{Ω} = \qty{920}{Ω}$, @eq:trn-bias cho $I_\mathrm{C} = \qty{0.95}{mA}$ ở $\qty{9.0}{V}$. Cực phát ở $\qty{0.88}{V}$, cực gốc ở $\qty{1.53}{V}$, và cực góp ở $\qty{9.0}{V} - \qty{0.95}{mA} \times \qty{4.7}{kΩ} = \qty{4.5}{V}$. Một cục pin mới cho tới $\qty{9.6}{V}$. Hãy đo pin của bạn và tính lại các con số theo tỉ lệ.
2. *Đầu vào.* Card nên cấp một hình sin lớn so với nhiễu của nó, còn tầng cần khoảng $\qty{10}{mV}$. Một cầu chia áp gồm $\qty{10}{kΩ}$ ở trên và $\qty{220}{Ω}$ ở dưới làm được cả hai việc. Tầng có điện trở vào $\qty{47}{kΩ} \parallel \qty{10}{kΩ} \parallel (r_\pi + 151 \times \qty{100}{Ω}) = \qty{5.8}{kΩ}$, làm $\qty{220}{Ω}$ giảm còn $\qty{212}{Ω}$. Vì vậy $\qty{0.50}{V}$ từ card cho $\qty{10.4}{mV}$ ở điểm A trên @fig:trn-lab-setup. Kênh trái đọc chính điểm A, nên các con số này không cần chính xác.
3. *Đầu ra.* Cực góp ở $\qty{4.5}{V}$, và card không bao giờ được thấy mức ấy. Tụ điện $\qty{10}{\mu F}$ chặn hiệu điện thế không đổi. Sau đó một cầu chia áp gồm hai điện trở $\qty{10}{kΩ}$ chia đôi tín hiệu. Đầu vào của card, $\qty{20}{kΩ}$, mắc song song với điện trở dưới và làm tỉ số thành $k = \qty{6.7}{kΩ}/\qty{16.7}{kΩ} = 0{,}40$. Khi nối pin, tụ điện được nạp, và kênh phải thấy một bước nhảy tới $0{,}40 \times \qty{4.5}{V} = \qty{1.8}{V}$. Bước nhảy tắt dần với hằng số thời gian bằng một phần năm giây. Chỉ cắm dây cáp của card sau khi đã nối pin, và rút nó ra trước.
4. *Hệ số khuếch đại.* Tải gồm cầu chia áp và card, $\qty{16.7}{kΩ}$, mắc song song với $R_\mathrm{C}$ và $r_\mathrm{o}$: tổng cộng $\qty{3.57}{kΩ}$. Với $1/g_\mathrm{m} = \qty{27}{Ω}$, @eq:trn-degen cho $\qty{3.57}{kΩ}/\qty{127}{Ω} = 28$ ở giữa dải. Khi đó kênh phải đọc $28 \times \qty{10.4}{mV} \times 0{,}40 = \qty{0.12}{V}$, thấp hơn toàn thang nhiều.
5. *Dải tần.* Tụ $\qty{22}{\mu F}$ chỉ nối thoát $\qty{820}{Ω}$ ở tần số cao. Dưới tần số gãy của nó, hệ số khuếch đại giảm dần về $\qty{3.57}{kΩ}/\qty{947}{Ω} = 3{,}8$. Tần số gãy là nơi tổng trở của tụ điện bằng $\qty{820}{Ω} \parallel \qty{127}{Ω} = \qty{110}{Ω}$, tức ở $1/(2\pi \times \qty{110}{Ω} \times \qty{22}{\mu F}) = \qty{66}{Hz}$. Hai tụ ghép có tần số gãy dưới $\qty{3}{Hz}$. Hiệu ứng Miller, $29 \times \qty{4}{pF}$ được cấp từ $\qty{212}{Ω}$, chỉ tác động trên $\qty{6}{MHz}$. Vì vậy đồ thị phải phẳng từ vài trăm héc đến $\qty{20}{kHz}$.
6. *Độ méo.* Khi có hồi tiếp âm ở cực phát, $\qty{10}{mV}$ ở đầu vào cho $\qty{0.29}{V}$ ở cực góp và 0,46 % hoạ âm bậc hai. Khi có dây nối tắt $\qty{100}{Ω}$, @eq:trn-gain cho $\qty{3.57}{kΩ} \times \qty{36.9}{mS} = 132$. Tụ $\qty{22}{\mu F}$, có tổng trở $\qty{7.2}{Ω}$ ở $\qty{1}{kHz}$, giờ chỉ còn đứng cạnh $1/g_\mathrm{m} = \qty{27}{Ω}$ và lấy đi khoảng 4 %, nên hệ số khuếch đại vào khoảng 127. Dây nối tắt còn làm điện trở vào giảm xuống khoảng $\qty{2.8}{kΩ}$, và nút A giảm từ $\qty{10.4}{mV}$ xuống $\qty{10.0}{mV}$. Khi đó $\qty{0.50}{V}$ từ card cho $\qty{1.3}{V}$ ở cực góp và khoảng 9 %. Trong trường hợp này, giữ card ở $\qty{0.5}{V}$ trở xuống, nếu không kênh phải sẽ vượt toàn thang và cực góp tiến sát các giới hạn của nó.

*Lắp đặt.*

1. Đo hiệu điện thế của pin và mọi điện trở bằng đồng hồ vạn năng.
2. Lắp tầng như trên @fig:trn-lab-setup, chưa nối card. Chú ý cực của các tụ điện. Chân dương của chúng nối về phía cực gốc, về phía cực góp và về phía cực phát của $\qty{820}{Ω}$.
3. Nối pin. Đo $V_\mathrm{B}$, $V_\mathrm{E}$ và $V_\mathrm{C}$ so với đất. Tìm $I_\mathrm{C}$ từ $V_\mathrm{E}$ và $\qty{920}{Ω}$.
4. Hiệu chuẩn $k$: nối đầu ra trái của card với đầu vào trái, và chỉ qua cầu chia áp ở đầu ra, với đầu vào phải. Tỉ số của hai số đọc là $k$.

::: figure fig:trn-lab-setup {fig=e2-04-lab-setup width=1}
Cách lắp đặt của @lab:trn-amp. Đầu ra trái của card cấp tín hiệu cho cầu chia áp gồm $\qty{10}{kΩ}$ và $\qty{220}{Ω}$; đầu vào trái đọc điểm A của nó, cũng là đầu vào của tầng. Tầng chính là tầng trên @fig:trn-amp, với cực phát gồm $\qty{100}{Ω}$ không nối thoát và $\qty{820}{Ω}$ được nối thoát bằng $\qty{22}{\mu F}$. Tụ ra cấp tín hiệu cho một cầu chia áp gồm hai điện trở $\qty{10}{kΩ}$, và đầu vào phải đọc điểm giữa của nó. Đất của card là cực âm của pin.
:::

*Cách làm.*

1. Đặt card ở $\qty{0.50}{V}$, $\qty{1}{kHz}$. Với mỗi tần số trong kế hoạch, phát một hình sin trong một giây và ghi cả hai kênh. Một kế hoạch: $20$, $30$, $50$, $70$, $100$, $200$, $500$ Hz, $1$, $2$, $5$, $10$ và $20$ kHz.
2. Từ nửa giây ở giữa của mỗi bản ghi, khớp biên độ ở tần số đã phát, như ở @lab:sig-bode. Hệ số khuếch đại là tỉ số hai biên độ, kênh phải chia kênh trái, rồi chia cho $k$.
3. Ở $\qty{1}{kHz}$, phát các mức $0{,}1$, $0{,}2$, $0{,}5$ và $\qty{1.0}{V}$. Khớp cả hình sin lẫn hoạ âm bậc hai của nó với kênh phải. Khớp kênh trái theo cùng cách để biết chính card gây ra bao nhiêu độ méo.
4. Rút card ra. Nối tắt $\qty{100}{Ω}$ bằng một dây, cắm card lại, và lặp lại bước 3 ở $0{,}1$, $0{,}2$ và $\qty{0.5}{V}$. Đọc lại cả kênh trái, vì dây nối tắt làm thay đổi điện trở vào, và do đó cả nút A.

*Phân tích.*

1. So sánh điểm làm việc với bước 1 của phần làm thử trong đầu, với pin và các điện trở của bạn.
2. Vẽ hệ số khuếch đại theo tần số trên các thang logarit, cùng với mô hình ở các bước 4 và 5. Ở đâu nó giảm còn $1/\sqrt2$ giá trị ở giữa dải?
3. Vẽ $\mathrm{HD}_2$ theo biên độ ở cực góp, tức biên độ kênh phải chia cho $k$, cho cả hai tầng, như trên @fig:trn-distortion(b). Độ méo có tăng tỉ lệ với biên độ, như @eq:trn-hd2 nói, hay không?
4. Tìm tỉ số của hai độ méo ở cùng một đầu ra. So sánh nó với $1 + g_\mathrm{m} \times \qty{100}{Ω}$.

*Một bản ghi mẫu.* Các con số dưới đây là mô phỏng, không phải số đo. Chúng lấy từ mô hình 2N3904 của chương ở $\qty{25}{°C}$, với $\qty{9.0}{V}$, $k = 0{,}40$ và nhiễu 0,2 % trên mỗi biên độ. Bản ghi của bạn sẽ khác, và tìm ra vì sao khác cũng là một phần của bài thực hành.

| $f$ (Hz) | trái (mV) | phải (mV) | hệ số khuếch đại |
| --- | --- | --- | --- |
| 20 | 10,38 | 36,9 | 8,9 |
| 30 | 10,37 | 50,2 | 12,1 |
| 50 | 10,40 | 71,4 | 17,2 |
| 70 | 10,41 | 85,2 | 20,5 |
| 100 | 10,38 | 97,4 | 23,5 |
| 200 | 10,36 | 110,6 | 26,7 |
| 500 | 10,38 | 115,6 | 27,8 |
| 1000 | 10,39 | 116,7 | 28,1 |
| 2000 | 10,40 | 116,0 | 27,9 |
| 5000 | 10,38 | 116,3 | 28,0 |
| 10000 | 10,37 | 116,8 | 28,2 |
| 20000 | 10,38 | 116,0 | 28,0 |

| card (V) | 0,1 | 0,2 | 0,5 | 1,0 |
| --- | --- | --- | --- | --- |
| nút A, có $\qty{100}{Ω}$ (mV) | 2,08 | 4,15 | 10,38 | 20,75 |
| cực góp, có $\qty{100}{Ω}$ (V) | 0,058 | 0,116 | 0,29 | 0,58 |
| $\mathrm{HD}_2$, có $\qty{100}{Ω}$ | 0,09 % | 0,18 % | 0,46 % | 0,92 % |
| nút A, nối tắt (mV) | 2,00 | 4,00 | 10,01 | - |
| cực góp, nối tắt (V) | 0,25 | 0,51 | 1,29 | - |
| $\mathrm{HD}_2$, nối tắt | 1,9 % | 3,7 % | 9,2 % | - |

::: figure fig:trn-lab-record {fig=e2-04-lab-record width=1}
Bản ghi mẫu của @lab:trn-amp, mô phỏng. (a) Hệ số khuếch đại theo tần số, với mô hình của tầng vẽ thành đường liền. Nó phẳng ở 28 từ vài trăm héc trở lên và giảm xuống dưới tần số gãy gần $\qty{66}{Hz}$. (b) Độ méo hoạ âm bậc hai ở $\qty{1}{kHz}$ theo biên độ ở cực góp, khi có $\qty{100}{Ω}$ và khi có dây nối tắt nó. Cả hai tăng tỉ lệ với biên độ, và dây nối tắt làm độ méo tăng khoảng năm lần.
:::

Trong bản ghi mẫu, hệ số khuếch đại giảm một nửa trong khoảng từ $\qty{50}{Hz}$ xuống $\qty{30}{Hz}$, đúng như bước 5 đã dự kiến. Khi có $\qty{100}{Ω}$, độ méo ở dưới 1 % cho tới hơn nửa vôn. Khi có dây nối tắt, cùng đầu ra ấy chịu độ méo lớn gấp khoảng năm lần. Ở $\qty{0.29}{V}$, đường thẳng qua các chấm rỗng cho 2,1 %, gấp 4,6 lần 0,46 % khi có $\qty{100}{Ω}$. Con số ấy gần với $1 + g_\mathrm{m} \times \qty{100}{Ω} = 4{,}7$. Một card thật tự gây thêm một chút méo, thường gần 0,01 %. Một linh kiện thật cũng có $\beta$ và hiệu điện thế Early riêng của nó.

::: safety
Chỉ dùng điện một chiều từ $\qty{9}{V}$ trở xuống, lấy từ pin hoặc từ cổng USB, không bao giờ dùng điện lưới: đây là quy tắc cho mọi bài thực hành của tập này. Trong bài này, nguồn duy nhất là cục pin $\qty{9}{V}$. Không bao giờ nối hai cực của pin bằng một dây, vì chỗ chập làm dây và pin nóng lên. Mắc mỗi tụ điện hoá đúng chiều, như ở bước 2 của phần lắp đặt. Một tụ mắc ngược có thể nóng lên và nổ. Card chỉ được nhận tín hiệu của cực góp qua tụ ở đầu ra, không bao giờ nhận hiệu điện thế không đổi của nó. Bắt đầu mỗi lần ghi với âm lượng của card ở mức thấp. Rút card rồi mới tháo pin trước khi thay đổi mạch.
:::
:::
