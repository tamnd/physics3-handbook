---
title: "Thực hành: điện tích electron từ ánh sáng"
source: content/E2-electronics/07-noise/07-nse-shot-lab.md
source_hash: 589debf7
translator: agent
reviewed_by: ""
---

Một dòng quang điện là một dòng các electron riêng lẻ, và @eq:nse-shot nói rằng nhiễu của nó là $2eI$ trên mỗi héc. Hãy đo nhiễu ấy ở vài dòng điện, và độ dốc theo $I$ cho điện tích của một electron. Trong bài thực hành này, một LED đỏ chiếu sáng một điốt quang, và dòng điện chạy qua một điện trở tải ở đầu vào của bộ khuếch đại của @lab:nse-johnson-kb. Cũng card âm thanh, chương trình và phép hiệu chuẩn ấy làm nốt phần còn lại. Bài thực hành còn cho tỉ số $e/k_\mathrm{B}$ mà không cần hiệu chuẩn gì cả.

::: lab lab:nse-shot-e (Điện tích electron từ ánh sáng) {kind=home kit=maker}
*Mục tiêu.* Đo mật độ phổ của nhiễu trên một điện trở tải ở sáu dòng quang điện từ $\qty{2}{\mu A}$ tới $\qty{50}{\mu A}$, và trong bóng tối. Khớp một đường thẳng vào mật độ theo dòng điện, và tìm $e$ với sai số dưới 10 %. Từ lần đo tối và độ dốc, tìm $e/k_\mathrm{B}$ mà không cần phép hiệu chuẩn.

*Dụng cụ.* Bộ khuếch đại, hộp thiếc và phép hiệu chuẩn của @lab:nse-johnson-kb, cùng cục pin $\qty{9}{V}$ của nó. Một điốt quang BPW34 [@vishay2011bpw34] và một LED đỏ TLDR5800 [@vishay2015redled]. Bốn pin AA trong một hộp pin. Các điện trở 1 %: $\qty{10}{kΩ}$ làm điện trở tải $R_\mathrm{L}$ và $\qty{220}{Ω}$. Một chiết áp $\qty{100}{kΩ}$. Băng dính đen và một dải bìa để cuộn thành ống. Đồng hồ vạn năng trong bộ dụng cụ.

*Trước khi lắp: làm thử bài thực hành trong đầu.* Đi qua từng bước với các con số thật.

1. *Ý tưởng.* Dòng quang điện $I$ chạy qua $R_\mathrm{L}$ và tạo ra một hiệu điện thế không đổi $V = IR_\mathrm{L}$. Nhiễu bắn của nó, $2eI$ trên mỗi héc, cũng chạy qua $R_\mathrm{L}$. Điốt quang là một nguồn dòng, và đầu vào của vi mạch không nhận dòng điện nào, nên toàn bộ nhiễu ấy chạy qua $R_\mathrm{L}$. Nó cộng thêm $2eIR_\mathrm{L}^2$ vào mật độ ở đầu vào. Đồ thị của $\bar{S}$ theo $I$ là một đường thẳng có độ dốc $2eR_\mathrm{L}^2$. Tung độ gốc của nó là mức nền của bộ khuếch đại cộng với nhiễu Johnson của $R_\mathrm{L}$.
2. *Phân cực.* Anốt của điốt quang nối tới $\qty{-4.5}{V}$, catốt của nó nối tới đầu vào và tới $R_\mathrm{L}$. Dòng quang điện chạy lên qua $R_\mathrm{L}$ vào catốt, nên đầu vào nằm ở $-IR_\mathrm{L}$. Ở $\qty{50}{\mu A}$, đó là $\qty{-0.50}{V}$, nằm gọn trong khoảng đầu vào từ $\qty{-2.0}{V}$ tới $\qty{+1.0}{V}$. Điốt giữ ít nhất $\qty{4}{V}$ phân cực ngược, và dòng điện của nó hầu như không phụ thuộc vào hiệu điện thế ấy (@sec:dio-zener-led).
3. *Độ lớn của tín hiệu.* Ở $\qty{50}{\mu A}$, nhiễu bắn là $\qty{4.0}{pA/Hz^{1/2}}$, tạo ra $\qty{40}{nV/Hz^{1/2}}$ trên $\qty{10}{kΩ}$. Nhiễu Johnson của $R_\mathrm{L}$ là $\qty{12.7}{nV/Hz^{1/2}}$, và mức nền của bộ khuếch đại là $\qty{9.4}{nV/Hz^{1/2}}$. Tỉ số của số hạng bắn với số hạng Johnson là $IR_\mathrm{L}/(2k_\mathrm{B}T/e)$, tức là hiệu điện thế không đổi chia cho $\qty{51}{mV}$. Ở $\qty{0.5}{V}$, tỉ số ấy gần bằng 10.
4. *Ánh sáng.* Các pin cho $\qty{6}{V}$ qua $\qty{220}{Ω}$ và chiết áp. Dòng điện của LED chạy từ khoảng $\qty{45}{\mu A}$ tới $\qty{19}{mA}$, thấp hơn giới hạn $\qty{50}{mA}$ của nó. Ở $\qty{19}{mA}$, TLDR5800 cho khoảng $\qty{2.4}{cd}$ trong một chùm hẹp, có cường độ giảm còn một nửa ở 4 độ so với trục. Với ánh sáng đỏ $\qty{648}{nm}$ của nó, một lumen mang khoảng $\qty{13}{mW}$, nên đó là chừng $\qty{32}{mW}$ trong mỗi steradian. Ở $\qty{3}{cm}$, chùm sáng đưa khoảng $\qty{3.6}{mW/cm^2}$ tới giữa điốt quang. Diện tích $\qty{7.5}{mm^2}$ của nó bắt được chừng $\qty{0.22}{mW}$, vì chùm sáng yếu dần về phía mép. Ở $\qty{650}{nm}$, BPW34 cho khoảng $\qty{0.36}{A/W}$, bằng 57 % của $\qty{0.63}{A/W}$ ở $\qty{950}{nm}$. Vậy dòng quang điện khi sáng hết cỡ vào khoảng $\qty{80}{\mu A}$, và chiết áp hạ nó xuống $\qty{50}{\mu A}$. Một LED ở đáy hạng của nó, $\qty{1.0}{cd}$ ở $\qty{20}{mA}$, cho 0,4 lượng ấy và cần một ống dài khoảng $\qty{2}{cm}$. Điốt quang bắt được một phần nhỏ ngẫu nhiên của các photon, và điều đó đưa một dòng đều về gần một dòng Poisson. Sự nhấp nháy của chính ánh sáng thì vẫn còn, nên LED chạy bằng pin. Pin riêng cũng giữ dòng điện của nó ở ngoài nguồn của bộ khuếch đại.
5. *Điện dung.* BPW34 có khoảng $\qty{25}{pF}$ khi phân cực ngược, và đầu vào thêm chừng $\qty{15}{pF}$. Với $\qty{10}{kΩ}$, điều đó đặt tần số gãy gần $\qty{400}{kHz}$, cao hơn nhiều so với dải đo. Không cần hiệu chỉnh gì.
6. *Dòng tối.* Bảng dữ liệu cho $\qty{2}{nA}$ ở $\qty{10}{V}$. Đó là $\qty{20}{\mu V}$ trên $R_\mathrm{L}$, và nhiễu bắn của nó thêm 0,03 % vào mức nền.
7. *Độ tản mát.* Dải đo, các đoạn và độ tản mát là của @lab:nse-johnson-kb: 0,40 % cho mỗi bản ghi. Bảy bản ghi trải từ 250 tới $\qty{1900}{nV^2/Hz}$ xác định độ dốc tới khoảng 0,2 %.
8. *Ánh sáng trong phòng.* Một bóng đèn nối vào lưới điện nhấp nháy ở $\qty{100}{Hz}$ và các bội số của nó, và ánh sáng của nó thêm một dòng điện có nhiễu riêng. Ống băng dính đen và hộp thiếc đóng kín giữ nó ở ngoài.
9. *Phép hiệu chuẩn.* Bộ khuếch đại và mức chỉnh của card là của bài thực hành trước, nên hệ số $K$ của nó vẫn đúng. Ba số đọc quyết định độ bất định: phép hiệu chuẩn, đã cho 3,5 % trên $k_\mathrm{B}$, đồng hồ đo $R_\mathrm{L}$, khoảng 1 %, và đồng hồ đo vôn một chiều, khoảng 0,5 %.

*Lắp đặt.*

1. Đo $R_\mathrm{L}$ bằng đồng hồ vạn năng, và ghi lại giá trị của nó.
2. Tìm catốt của điốt quang bằng đồng hồ ở thang đo điốt: điốt dẫn điện khi que đỏ chạm vào anốt.
3. Trong mạch của @fig:nse-lab-setup (a), tháo điện trở cần đo ra. Nối điốt quang như trên @fig:nse-shot-setup: anốt của nó tới $\qty{-4.5}{V}$, catốt của nó tới đầu vào. Mắc $R_\mathrm{L}$ từ đầu vào xuống đất.
4. Cuộn một ống bìa dài khoảng $\qty{3}{cm}$, và quấn nó bằng băng dính đen. Đẩy LED vào một đầu và điốt quang vào đầu kia, mặt đối mặt. Nối LED với các pin của nó qua $\qty{220}{Ω}$ và chiết áp, với chân dài của nó về phía cực dương.
5. Đặt đồng hồ ở thang vôn một chiều, mắc qua $R_\mathrm{L}$. Vặn chiết áp tới mức sáng tối đa. Đồng hồ phải chỉ trong khoảng từ $\qty{-0.40}{V}$ tới $\qty{-0.50}{V}$. Nếu nó chỉ nhiều hơn, hãy làm ống dài hơn. Nếu nó chỉ ít hơn, hãy làm ống ngắn hơn.
6. Đặt tất cả vào trong hộp thiếc, với chiết áp ở chỗ bạn với tới được qua khe dưới nắp hộp.

::: figure fig:nse-shot-setup {fig=e2-07-shot-setup width=1}
Mạch của @lab:nse-shot-e. LED đỏ chạy bằng bốn pin AA qua $\qty{220}{Ω}$ và một chiết áp $\qty{100}{kΩ}$. Một ống băng dính đen dài khoảng $\qty{3}{cm}$ giữ nó mặt đối mặt với BPW34. Anốt của điốt quang nối tới $\qty{-4.5}{V}$, và catốt của nó nối tới điện trở tải $R_\mathrm{L} = \qty{10}{kΩ}$ và tới đầu vào của bộ khuếch đại của @fig:nse-lab-setup. Đồng hồ đọc hiệu điện thế không đổi trên $R_\mathrm{L}$ trước và sau mỗi bản ghi, và được tháo ra trong lúc ghi.
:::

*Cách làm.*

1. Giữ mức chỉnh của card từ @lab:nse-johnson-kb. Nếu nó đã thay đổi, hãy hiệu chuẩn lại như ở bước 1 của cách làm của bài ấy.
2. Tháo một pin ra khỏi hộp pin của LED. Đóng nắp, chờ một phút, và ghi $\qty{60}{s}$. Đây là lần đo tối.
3. Lắp pin trở lại. Vặn chiết áp tới khi đồng hồ chỉ khoảng $\qty{-20}{mV}$, và đọc hiệu điện thế tới $\qty{0.1}{mV}$. Tháo đồng hồ khỏi $R_\mathrm{L}$: nếu để lại, nó sẽ đưa nhiễu của chính nó và tín hiệu nhiễu bắt vào dây đo lên đầu vào. Đóng nắp, chờ một phút, và ghi $\qty{60}{s}$. Rồi nối đồng hồ lại, đọc hiệu điện thế, và lấy trung bình của hai số đọc.
4. Làm như vậy ở khoảng $-50$, $-100$, $-200$, $-350$ và $\qty{-500}{mV}$.
5. Lưu mỗi bản ghi thành một tệp không nén, với 48 000 mẫu mỗi giây.

*Phân tích.*

1. Tìm mật độ phổ của mỗi bản ghi như trong bài thực hành trước, nhân với $K^2$, và giá trị trung bình $\bar{S}$ của nó trên các khoảng tần số của dải đo.
2. Với mỗi lần đo, tìm dòng quang điện $I = \lvert V\rvert/R_\mathrm{L}$ với $R_\mathrm{L}$ mà bạn đã đo.
3. Vẽ $\bar{S}$ theo $I$, và khớp một đường thẳng bằng phương pháp bình phương tối thiểu. Đừng ép nó đi qua gốc tọa độ.
4. Độ dốc là $2eR_\mathrm{L}^2$. Chia cho $2R_\mathrm{L}^2$ để tìm $e$.
5. Vẽ các phần dư so với đường thẳng, với 0,40 % của mỗi $\bar{S}$ làm thanh sai số của nó. Chúng có tản mát như các thanh sai số nói không?
6. So sánh tung độ gốc với lần đo tối, và với mức nền $S_0$ của bài thực hành trước cộng $4k_\mathrm{B}TR_\mathrm{L}$.
7. Tìm $e/k_\mathrm{B}$ từ độ dốc theo $V$ và nhiễu Johnson của $R_\mathrm{L}$, như trong phần bàn luận ở dưới.
8. Lập một danh sách các sai số, mỗi sai số tính bằng phần trăm của $e$. Sai số nào lớn nhất?

*Một bản ghi mẫu.* Các con số là mô phỏng, không phải đo được, với cùng mô hình của bộ khuếch đại và cùng độ tản mát như trong bài thực hành trước. Phép mô phỏng lại giữ những điều người đọc không biết. Đồng hồ đọc $R_\mathrm{L}$ thấp hơn 0,5 %, phòng ấm hơn nhiệt kế $\qty{0.3}{K}$, và phép hiệu chuẩn cao hơn 0,6 %, như trước. Các giá trị trung bình theo dải được quy về đầu vào, tính bằng $\mathrm{nV^2/Hz}$.

| Lần đo | $\lvert V\rvert$ (mV) | $I$ (µA) | $\bar{S}$ |
| --- | --- | --- | --- |
| tối | 0 | 0 | 251,3 |
| 1 | 21,1 | 2,11 | 319,3 |
| 2 | 52,2 | 5,23 | 424,1 |
| 3 | 104,3 | 10,45 | 590,3 |
| 4 | 198,6 | 19,90 | 898,2 |
| 5 | 354,1 | 35,48 | 1397,9 |
| 6 | 497,5 | 49,85 | 1869,2 |

Đồng hồ đọc được $R_\mathrm{L} = \qty{9.98}{kΩ}$.

::: figure fig:nse-shot-record {fig=e2-07-shot-record width=1}
Bản ghi mẫu của @lab:nse-shot-e, mô phỏng. (a) Các giá trị trung bình theo dải theo dòng quang điện, với đường thẳng bình phương tối thiểu. Mức nét đứt là lần đo tối: mức nền của bộ khuếch đại và nhiễu Johnson của $R_\mathrm{L}$. (b) Các phần dư so với đường thẳng, với độ tản mát của mỗi bản ghi làm thanh sai số.
:::

Đường thẳng có tung độ gốc $\qty{252.0}{nV^2/Hz}$ và độ dốc $(3{,}2402 \pm 0{,}0052) \times 10^{-11}$ tính bằng đơn vị $\mathrm{V^2/Hz}$ cho mỗi ampe. Đơn vị ấy là $\mathrm{Ω^2\,C}$. Vậy
$$ e = \frac{3.2402 \times 10^{-11}\ \Omega^2\,\mathrm{C}}{2 \times (9.98 \times 10^{3}\ \Omega)^2} = \qty{1.627e-19}{C} , $$
cao hơn giá trị chính xác 1,5 %. Các phần dư trên @fig:nse-shot-record (b) nằm trong hai thanh sai số, nên đường ấy thẳng trong phạm vi độ tản mát. Tung độ gốc khớp với lần đo tối. Nó cũng khớp với bài thực hành trước: mức nền của bài ấy, $\qty{87.7}{nV^2/Hz}$, cộng độ dốc của nó nhân $R_\mathrm{L}$, $\qty{163.4}{nV^2/Hz}$, cho $\qty{251.1}{nV^2/Hz}$.

Sai số nào lớn nhất? Độ dốc tản mát 0,16 %. Phép hiệu chuẩn cho 3,5 %, đồng hồ đo $R_\mathrm{L}$ cho 1 % và đồng hồ đo vôn một chiều cho 0,5 %. Vậy $e = (1{,}63 \pm 0{,}06) \times 10^{-19}$ C. Giá trị chính xác nằm bên trong, và mục tiêu 10 % đạt được. Giờ đã biết một phần của 1,5 % ấy: phép hiệu chuẩn và $R_\mathrm{L}$ cùng đẩy kết quả lên 1,7 %.

Có thể làm cho phép hiệu chuẩn triệt tiêu. Theo hiệu điện thế, độ dốc là $\mathrm{d}\bar{S}/\mathrm{d}V = 2eR_\mathrm{L}$. Nhiễu Johnson của cùng điện trở ấy là $S_\mathrm{J} = 4k_\mathrm{B}TR_\mathrm{L}$. Tỉ số của chúng là $e/(2k_\mathrm{B}T)$, và cả hai đều đi qua cùng $K^2$ và cùng $R_\mathrm{L}$. Ở đây $\mathrm{d}\bar{S}/\mathrm{d}V = \qty{3.247e-15}{V/Hz}$, và lần đo tối trừ đi mức nền cho $S_\mathrm{J} = \qty{163.6}{nV^2/Hz}$. Ở $\qty{294.15}{K}$, điều đó cho $e/k_\mathrm{B} = \qty{1.168e4}{K/V}$, cao hơn giá trị chính xác $\qty{1.1605e4}{K/V}$ 0,6 %. Độ tản mát của hai bản ghi cho 0,7 %. Ngoài ra chỉ có nhiệt kế và đồng hồ đo vôn một chiều góp vào, với khoảng 0,3 % và 0,5 %.

Ở $\qty{50}{\mu A}$, chừng $3 \times 10^{14}$ electron đi qua mỗi giây. Nhiễu của chúng vẫn cho thấy mỗi electron mang $\qty{1.6e-19}{C}$.

::: safety
Chỉ dùng điện một chiều từ $\qty{9}{V}$ trở xuống, lấy từ pin hoặc từ cổng USB, không bao giờ dùng điện lưới: đây là quy tắc cho mọi bài thực hành của tập này. Ở đây các nguồn là cục pin $\qty{9}{V}$ và bốn pin AA. Cho máy tính xách tay chạy bằng pin của chính nó, với bộ sạc đã rút ra. Không bao giờ nối LED với các pin của nó mà không có điện trở $\qty{220}{Ω}$: khi chiết áp ở số không, điện trở ấy giữ dòng điện ở khoảng $\qty{20}{mA}$, thấp hơn nhiều so với giới hạn $\qty{50}{mA}$. Đừng nhìn gần vào LED đang sáng. Kiểm tra chiều của mỗi tụ hóa và khía của vi mạch, như trong bài thực hành trước. Tháo cả hai bộ pin ra trước mỗi lần thay đổi mạch.
:::
:::
