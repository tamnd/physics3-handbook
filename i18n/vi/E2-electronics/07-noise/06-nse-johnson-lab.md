---
title: "Thực hành: hằng số Boltzmann từ một điện trở"
source: content/E2-electronics/07-noise/06-nse-johnson-lab.md
source_hash: d7bb3c43
translator: agent
reviewed_by: ""
---

Một điện trở ở nhiệt độ phòng tạo ra một nhiễu $4k_\mathrm{B}TR$ trong mỗi héc. Hãy đo nhiễu ấy với vài điện trở, và độ dốc theo $R$ cho $4k_\mathrm{B}T$. Một nhiệt kế cho $T$, nên nhiễu của một điện trở đo được hằng số Boltzmann. Trong bài thực hành này, bạn lắp một bộ khuếch đại ít nhiễu có hệ số khuếch đại khoảng 1000 từ một OPA2134 chạy bằng pin $\qty{9}{V}$. Card âm thanh ghi đầu ra của nó, và một chương trình ngắn tìm mật độ phổ. Một cốc nước đá cho nhiệt độ thứ hai.

::: lab lab:nse-johnson-kb (Hằng số Boltzmann từ một điện trở) {kind=home kit=maker}
*Mục tiêu.* Đo mật độ phổ của nhiễu Johnson của sáu điện trở từ $\qty{10}{kΩ}$ đến $\qty{1}{MΩ}$ ở nhiệt độ phòng, và của hai trong số đó trong nước đá. Khớp phần dư trên nhiễu của bộ khuếch đại theo $R$, và tìm $k_\mathrm{B}$ với sai số dưới 10 %. Kiểm tra rằng nhiễu giảm theo nhiệt độ như @eq:nse-johnson nói.

*Dụng cụ.* Một OPA2134 vỏ tám chân [@ti2024opa2134]. Một pin $\qty{9}{V}$ kèm kẹp pin [@energizer2019]. Các điện trở 1 %: $\qty{10}{kΩ}$ (bốn cái), $\qty{47}{kΩ}$, $\qty{100}{kΩ}$ (ba cái), $\qty{220}{kΩ}$, $\qty{470}{kΩ}$, $\qty{1}{MΩ}$, $\qty{1}{kΩ}$ (hai cái) và $\qty{100}{Ω}$. Các tụ hóa $\qty{100}{\mu F}$ (bốn cái) và $\qty{10}{\mu F}$ (một cái), chịu được từ $\qty{16}{V}$ trở lên. Một bảng cắm và các dây nối ngắn. Đồng hồ vạn năng của bộ dụng cụ. Card âm thanh của @sec:sig-sound-card có đầu vào line, dây cáp nối tới bảng cắm, và một chương trình biên tập âm thanh miễn phí. Một chương trình ngắn tìm mật độ phổ của một bản ghi bằng phương pháp Welch, như ở @sec:nse-describing. Một hộp bánh quy bằng kim loại có nắp, một túi nhựa nhỏ có khóa kín, một cái cốc đủ thấp để đứng được trong hộp khi đã đậy nắp, đá, nước và một nhiệt kế nhà bếp.

*Trước khi lắp: làm thử bài thực hành trong đầu.* Đi qua từng bước với các con số thật.

1. *Nguồn.* Pin cho $\qty{9}{V}$, và hai điện trở $\qty{10}{kΩ}$ chia nó thành $\pm\qty{4.5}{V}$ quanh một điểm giữa, là đất của mạch. Một tụ $\qty{100}{\mu F}$ mắc song song với mỗi điện trở giữ cho điểm giữa ổn định. OPA2134 chạy được từ $\pm\qty{2.5}{V}$ đến $\pm\qty{18}{V}$. Ở $\pm\qty{4.5}{V}$, các đầu vào của nó làm việc từ $\qty{-2.0}{V}$ đến $\qty{+1.0}{V}$, và đầu ra của nó dao động từ $\qty{-4.0}{V}$ đến $\qty{+3.3}{V}$. Đất, ở giữa, nằm trong cả hai khoảng. Đỉnh của khoảng đầu vào nằm thấp hơn nguồn trên $\qty{3.5}{V}$, nên pin phải giữ trên khoảng $\qty{8}{V}$. Hai bộ khuếch đại của nó lấy khoảng $\qty{8}{mA}$, còn cầu chia lấy $\qty{0.45}{mA}$. Một cục pin cho khoảng $\qty{600}{mA h}$ ở $\qty{10}{mA}$ (@sec:ckt-parts-as-models) dùng được chừng 70 giờ, dù không phải giờ nào cũng trên $\qty{8}{V}$.
2. *Hệ số khuếch đại.* Tầng thứ nhất là bộ khuếch đại không đảo của @fig:nse-amp-model (b), với $R_\mathrm{f} = \qty{100}{kΩ}$ và $R_\mathrm{g} = \qty{1}{kΩ}$, hệ số khuếch đại 101. Tầng thứ hai có $\qty{10}{kΩ}$ và $\qty{1}{kΩ}$, hệ số khuếch đại 11. Cả hai cho 1111. Một tụ $\qty{100}{\mu F}$ mắc nối tiếp với mỗi $R_\mathrm{g}$ làm cho hệ số khuếch đại bằng 1 với dòng một chiều. Vậy độ lệch không của vi mạch, tới $\qty{3.5}{mV}$, không bị khuếch đại gấp 1111 lần thành cỡ một nguồn. Tụ điện cắt hệ số khuếch đại dưới $1/(2\pi \times \qty{1}{kΩ} \times \qty{100}{\mu F}) = \qty{1.6}{Hz}$, xa dưới dải đo. Tầng thứ nhất có độ rộng dải $\qty{8}{MHz}/101 = \qty{79}{kHz}$.
3. *Độ lớn của tín hiệu.* Ở $\qty{21}{°C}$, $\qty{1}{MΩ}$ cho $\qty{127.5}{nV/Hz^{1/2}}$. Ở card âm thanh, đó là $\qty{142}{\mu V/Hz^{1/2}}$. Từ $\qty{20}{Hz}$ đến $\qty{20}{kHz}$, con số ấy sẽ cho $\qty{20}{mV}$ hiệu dụng, nhưng điện dung của bước 5 cắt phần trên của dải, và còn lại khoảng $\qty{15}{mV}$. Một đầu vào line có toàn thang gần $\qty{1}{V}$ biên độ, nên nhiễu còn xa mới bị xén. Nền của một card rẻ tiền vào cỡ $\qty{0.25}{\mu V/Hz^{1/2}}$, tức là $\qty{0.2}{nV/Hz^{1/2}}$ ở đầu vào.
4. *Nền của bộ khuếch đại.* Theo @sec:nse-amplifiers, $e_\mathrm{n} = \qty{8}{nV/Hz^{1/2}}$ và cầu chia $\qty{990}{Ω}$ cộng lại thành $\qty{8.9}{nV/Hz^{1/2}}$. Nhiễu $1/f$ nâng giá trị trung bình trên dải lên một chút, tới khoảng $\qty{9.3}{nV/Hz^{1/2}}$. Đó là một nền $S_0$ khoảng $\qty{87}{nV^2/Hz}$. Một điện trở $\qty{10}{kΩ}$ thêm $\qty{162}{nV^2/Hz}$, khoảng gấp đôi nền, và $\qty{1}{MΩ}$ thêm gần gấp 190 lần nền. Nhiễu dòng điện cho $\qty{3}{nV/Hz^{1/2}}$ qua $\qty{1}{MΩ}$, thêm 0,06 % vào bình phương trung bình của nó. Dòng phân cực, $\qty{5}{pA}$, chỉ đặt $\qty{5}{\mu V}$ lên nó.
5. *Điện dung.* Đầu vào của vi mạch có khoảng $\qty{6}{pF}$ so với đất, và bảng cắm cùng các dây thêm một ít nữa: chẳng hạn $C = \qty{15}{pF}$ tất cả. Với $\qty{1}{MΩ}$, nó tạo thành một bộ lọc thông thấp ở $\qty{10.6}{kHz}$, và trung bình của $|H|^2$ trên dải là 0,990. Với $\qty{470}{kΩ}$ là 0,998, và dưới đó phần mất đi chưa tới 0,05 %. Vậy $\qty{1}{MΩ}$ là điện trở lớn nhất còn dùng được. Với $\qty{10}{MΩ}$, tần số gãy sẽ tụt xuống $\qty{1}{kHz}$, nằm trong dải.
6. *Dải đo.* Đo từ $\qty{400}{Hz}$ đến $\qty{1.6}{kHz}$. Dải ấy nằm cao hẳn trên tần số gãy $1/f$ của vi mạch, gần $\qty{90}{Hz}$, và thấp hẳn dưới tần số gãy của điện dung. Bỏ đi các khoảng tần số cách một bội của $\qty{50}{Hz}$ không quá $\qty{3}{Hz}$, nơi có thể có tiếng ù. Trong 1201 khoảng tần số $\qty{1}{Hz}$, còn lại 1032. Ở nơi lưới điện chạy ở $\qty{60}{Hz}$, hãy bỏ đi các bội của $\qty{60}{Hz}$.
7. *Độ tản mát.* Ghi $\qty{60}{s}$ và cắt thành 60 đoạn $\qty{1}{s}$. Mỗi khoảng tần số $\qty{1}{Hz}$ là trung bình của 60 phổ, nên nó tản mát $1/\sqrt{60} = 12{,}9$ %. Trung bình của 1032 khoảng tần số độc lập tản mát $12{,}9\,\%/\sqrt{1032} = 0{,}40$ %. Các khoảng tần số chỉ độc lập nếu chương trình cắt các đoạn mà không dùng cửa sổ, điều mà vài chương trình gọi là cửa sổ chữ nhật. Phần lớn các chương trình dùng cửa sổ Hann nếu không được dặn khác. Khi ấy các khoảng tần số kề nhau chia sẻ nhiễu của chúng, và giá trị trung bình theo dải tản mát khoảng 0,56 %. Vậy hãy đặt chương trình ở chế độ không dùng cửa sổ. Một đoạn $\qty{1}{s}$ chứa trọn các chu kì của $\qty{50}{Hz}$, nên tiếng ù vẫn ở gần các khoảng tần số của riêng nó.
8. *Các nhiệt độ.* Nhiệt độ phòng, đọc được là $\qty{21.0}{°C}$, bằng $\qty{294.15}{K}$, còn nước đá ở $\qty{273.15}{K}$. Tỉ số của chúng là 0,929, nên trong nước đá bình phương trung bình của nhiễu của một điện trở giảm 7,1 %. Con số ấy gấp nhiều lần độ tản mát 0,40 %. Nước dẫn điện, nên điện trở được cho vào một túi kín. Mười phút trong nước đưa nó về nhiệt độ của nước.
9. *Hiệu chuẩn.* Card âm thanh ghi các con số, không phải vôn. Từ đầu ra của card, phát một hàm sin $\qty{200}{Hz}$ khoảng $\qty{0.30}{V}$ hiệu dụng, qua một cầu chia $\qty{100}{kΩ}$ và $\qty{100}{Ω}$, vào đầu vào của bộ khuếch đại. Đó là khoảng $\qty{300}{\mu V}$ ở đầu vào và $\qty{333}{mV}$ hiệu dụng ở card, tức biên độ $\qty{0.47}{V}$. Như vậy là gần một nửa toàn thang của nó. Đồng hồ đọc $\qty{0.30}{V}$ với sai số khoảng 1 %, như ở @sec:sig-sound-card, và ba số đọc của phép hiệu chuẩn quyết định độ bất định của bài thực hành.

*Lắp đặt.*

1. Đo các điện trở bằng đồng hồ vạn năng, và ghi lại từng giá trị. Đo cả $\qty{100}{Ω}$, sau khi chạm hai que đo vào nhau và trừ đi điện trở của chúng.
2. Lắp mạch của @fig:nse-lab-setup (a) bằng các dây ngắn. Chú ý cực của từng tụ hóa: cực âm của nó nối xuống đất hoặc xuống nguồn dưới, như trên hình. Chú ý khấc của OPA2134: chân 1 nằm bên trái khấc, khi nhìn từ trên xuống với khấc ở phía trên. Nối pin sau cùng.
3. Đo hai nguồn so với điểm giữa. Mỗi nguồn phải gần $\qty{4.5}{V}$, và pin phải trên $\qty{8}{V}$. Đo hiệu điện thế một chiều ở đầu ra: nó phải lệch khỏi đất không quá vài milivôn.
4. Đặt bảng cắm vào trong hộp bánh quy, và nối hộp với đất của mạch bằng một sợi dây. Đưa dây cáp tới card ra ngoài qua một khe nhỏ dưới nắp.
5. Cho máy tính xách tay chạy bằng pin của nó, rút sạc khỏi máy. Trong phần cài đặt của card, tắt chế độ tự chỉnh mức và mọi hiệu ứng làm đẹp âm thanh, và đặt mức đầu vào sao cho hàm sin hiệu chuẩn của bước 9 đọc được gần một nửa toàn thang. Đừng đổi mức ấy nữa.
6. Hàn hoặc kẹp mỗi điện trở vào hai dây ngắn, và đóng kín nó trong túi. Đầu các dây để ở ngoài túi. Đặt cốc nước trong một khay nhỏ bên trong hộp, cạnh bảng cắm.

::: figure fig:nse-lab-setup {fig=e2-07-lab-setup width=1}
Bộ khuếch đại của @lab:nse-johnson-kb. (a) Điện trở $R$ cần đo, trong túi của nó trong một cốc nước, ở đầu vào không đảo của nửa thứ nhất của một OPA2134, với hệ số khuếch đại 101. Nửa thứ hai thêm hệ số khuếch đại 11. Một tụ $\qty{100}{\mu F}$ nối tiếp với mỗi điện trở $\qty{1}{kΩ}$ làm cho hệ số khuếch đại bằng 1 với dòng một chiều. Một tụ $\qty{10}{\mu F}$ đưa đầu ra tới đầu vào line của card. Bên dưới: pin $\qty{9}{V}$, được chia thành $\pm\qty{4.5}{V}$ bởi hai điện trở $\qty{10}{kΩ}$, mỗi điện trở có một tụ $\qty{100}{\mu F}$ mắc song song. (b) Phép hiệu chuẩn: đầu ra của card điều khiển đầu vào qua $\qty{100}{kΩ}$ và $\qty{100}{Ω}$, và đồng hồ đọc đầu ra của card.
:::

*Cách làm.*

1. Hiệu chuẩn. Nối cầu chia của @fig:nse-lab-setup (b) vào đầu vào thay cho điện trở. Phát một hàm sin $\qty{200}{Hz}$, đọc đồng hồ ở thang vôn xoay chiều, và ghi $\qty{10}{s}$ bằng chương trình biên tập âm thanh. Rồi tháo cầu chia ra.
2. Nối một dây ngắn từ đầu vào xuống đất. Đóng nắp, chờ một phút, và ghi $\qty{60}{s}$. Đây là nền $S_0$.
3. Mắc lần lượt từng điện trở, từ $\qty{10}{kΩ}$ đến $\qty{1}{MΩ}$, từ đầu vào xuống đất, trong túi của nó trong cốc nước ở nhiệt độ phòng. Đọc nhiệt kế trong nước. Đóng nắp, chờ một phút, và ghi $\qty{60}{s}$.
4. Đổ đầy đá và nước vào cốc, rồi khuấy. Khi nhiệt kế chỉ $\qty{0}{°C}$, cho điện trở $\qty{470}{kΩ}$ vào, chờ mười phút, và ghi $\qty{60}{s}$. Làm như vậy với điện trở $\qty{1}{MΩ}$.
5. Cuối cùng ghi lại dây nối một lần nữa. Nếu hai bản ghi của dây nối chênh nhau hơn 1 %, đã có gì đó thay đổi trong lúc đo.
6. Lưu mỗi bản ghi thành một tệp không nén, với 48 000 mẫu mỗi giây.

*Phân tích.*

1. Tìm giá trị hiệu dụng của hàm sin hiệu chuẩn trong bản ghi, tính theo đơn vị toàn thang, từ khoảng tần số ở $\qty{200}{Hz}$. Hiệu điện thế ở đầu vào là số đọc của đồng hồ nhân với $100/(100 + 100\,000)$, với các giá trị bạn đo được. Tỉ số $K$ của chúng đổi một số đọc của card thành một hiệu điện thế ở đầu vào.
2. Cho chương trình tìm mật độ phổ của mỗi bản ghi, với các đoạn $\qty{1}{s}$ không chồng lên nhau và không dùng cửa sổ. Nhân nó với $K^2$, để được mật độ ở đầu vào, tính bằng $\mathrm{V^2/Hz}$.
3. Với mỗi bản ghi, lấy trung bình $\bar{S}$ trên các khoảng tần số của dải. Lấy $S_0$ là trung bình của hai bản ghi của dây nối.
4. Với mỗi điện trở, phần dư $\bar{S} - S_0$ là nhiễu Johnson của nó, nhân với trung bình của $|H|^2$ ở bước 5 của phần làm thử trong đầu. Chia cho trung bình ấy, dùng $C = \qty{15}{pF}$.
5. Vẽ phần dư theo $R$, với các lần đo ở nhiệt độ phòng và trong nước đá bằng hai màu. Khớp một đường thẳng qua gốc tọa độ cho mỗi nhóm. Độ dốc là $4k_\mathrm{B}T$. Chia cho $4T$, với $T$ lấy từ nhiệt kế, tính bằng kelvin.
6. Với mỗi điện trở, tìm $k_\mathrm{B}$ từ phần dư của riêng nó. Chúng có khớp nhau trong phạm vi độ tản mát không?
7. Tìm tỉ số của phần dư trong nước đá với phần dư ở nhiệt độ phòng cho $\qty{1}{MΩ}$, và so sánh nó với tỉ số các nhiệt độ.
8. Lập danh sách các sai số, mỗi sai số tính theo phần trăm của $k_\mathrm{B}$: độ tản mát của độ dốc, ba số đọc của phép hiệu chuẩn, nhiệt kế và điện dung. Sai số nào lớn nhất?

*Một bản ghi mẫu.* Các con số là mô phỏng, không phải đo. Chúng đến từ @eq:nse-amp-total với các số của bảng dữ liệu, và từ một độ tản mát của mỗi khoảng tần số như 60 đoạn lấy trung bình cho ra. Bản mô phỏng giữ những điều mà người đọc không biết. Nước ấm hơn số đọc của nhiệt kế $\qty{0.3}{K}$, và nước đá ấm hơn $\qty{0.2}{K}$. Điện dung là $\qty{17}{pF}$, không phải 15. Và đồng hồ đọc hàm sin hiệu chuẩn cao hơn 0,6 %. Các vạch tiếng ù nằm ở $\qty{50}{Hz}$ và các bội của nó. Bản ghi của bạn sẽ khác, và tìm ra vì sao là một phần của bài thực hành.

Đồng hồ đọc được $\qty{301.2}{mV}$ ở đầu ra của card, với một cầu chia $\qty{99.7}{kΩ}$ và $\qty{100.2}{Ω}$. Vậy hàm sin ở đầu vào là $\qty{302.4}{\mu V}$ hiệu dụng. Bảng liệt kê các trung bình trên dải, quy về đầu vào, tính bằng $\mathrm{nV^2/Hz}$.

| Lần đo | $R$ (kΩ) | $T$ (K) | $\bar{S}$ | phần dư$/\overline{\lvert H\rvert^2}$ | $k_\mathrm{B}$ ($10^{-23}$ J/K) |
| --- | --- | --- | --- | --- | --- |
| dây nối | 0 | 294,15 | 87,9 | | |
| 10 kΩ | 10,02 | 294,15 | 253,7 | 165,9 | 1,407 |
| 47 kΩ | 46,9 | 294,15 | 861,7 | 774,0 | 1,403 |
| 100 kΩ | 99,7 | 294,15 | 1728,6 | 1641,0 | 1,399 |
| 220 kΩ | 219,4 | 294,15 | 3671,1 | 3585,1 | 1,389 |
| 470 kΩ | 468,5 | 294,15 | 7751,8 | 7680,8 | 1,393 |
| 1 MΩ | 996,2 | 294,15 | 16231,3 | 16302,3 | 1,391 |
| 470 kΩ, nước đá | 468,5 | 273,15 | 7223,8 | 7151,6 | 1,397 |
| 1 MΩ, nước đá | 996,2 | 273,15 | 14996,1 | 15055,0 | 1,383 |
| dây nối, cuối | 0 | 294,15 | 87,6 | | |

::: figure fig:nse-lab-spectra {fig=e2-07-lab-spectra width=1}
Các phổ của bản ghi mẫu của @lab:nse-johnson-kb, mô phỏng, quy về đầu vào, trên thang logarit từ $\qty{20}{Hz}$ đến $\qty{20}{kHz}$. Các khoảng tần số $\qty{1}{Hz}$ được lấy trung bình theo từng nhóm rộng như nhau trên thang logarit, bỏ đi các vạch tiếng ù, được vẽ riêng. Từ dưới lên: dây nối, $\qty{100}{kΩ}$ và $\qty{1}{MΩ}$. Dây nối đi lên dưới khoảng $\qty{100}{Hz}$ do nhiễu $1/f$ của vi mạch. Nhiễu của $\qty{1}{MΩ}$ giảm trên khoảng $\qty{9}{kHz}$, nơi điện dung ở đầu vào nối tắt nó. Dải tô bóng là dải của phép phân tích.
:::

::: figure fig:nse-lab-fit {fig=e2-07-lab-fit width=1}
Phép phân tích bản ghi mẫu. (a) Phần dư trên nền của bộ khuếch đại, đã hiệu chỉnh theo điện dung, theo $R$, với các đường thẳng qua gốc tọa độ ở nhiệt độ phòng (chấm đặc) và trong nước đá (vòng tròn rỗng). Độ dốc trong nước đá thấp hơn 7,5 %. (b) Giá trị $k_\mathrm{B}$ từ mỗi điện trở, với độ tản mát của bản ghi của nó làm thanh sai số. Đường nét đứt là giá trị chính xác, $\qty{1.380649e-23}{J/K}$.
:::

Nền là $S_0 = \qty{87.7}{nV^2/Hz}$, hay $\qty{9.37}{nV/Hz^{1/2}}$, như bước 4 đã dự đoán. Hai bản ghi của dây nối khớp nhau trong phạm vi 0,4 %. Đường thẳng qua gốc tọa độ ở nhiệt độ phòng có độ dốc $1{,}637 \times 10^{-20}$ theo đơn vị $\mathrm{V^2/Hz}$ cho mỗi ôm, tức là đơn vị J. Vậy
$$ k_\mathrm{B} = \frac{1.637 \times 10^{-20}\ \mathrm{J}}{4 \times 294.15\ \mathrm{K}} = \qty{1.391e-23}{J/K} , $$
cao hơn giá trị chính xác 0,8 %. Hai lần đo trong nước đá cho $\qty{1.386e-23}{J/K}$. Với $\qty{1}{MΩ}$, phần dư trong nước đá bằng 0,9235 phần dư ở nhiệt độ phòng. Tỉ số các nhiệt độ là 0,9286. Với độ tản mát 0,6 % trong tỉ số của hai bản ghi, hai con số khớp nhau.

Sai số nào lớn nhất? Độ tản mát của độ dốc, từ 0,40 % của mỗi bản ghi, là 0,3 %. Các giá trị $k_\mathrm{B}$ từ từng điện trở nằm trong phạm vi hai thanh sai số quanh đường khớp, trên @fig:nse-lab-fit (b). Nhiệt kế, chính xác tới khoảng $\qty{1}{°C}$, cho 0,3 %. Một sai số $\qty{3}{pF}$ của điện dung dời điểm của $\qty{1}{MΩ}$ đi 0,4 %, và độ dốc đi khoảng 0,3 %. Phép hiệu chuẩn lớn hơn nhiều. Đồng hồ đọc vôn xoay chiều và điện trở với sai số khoảng 1 % mỗi thứ, và mật độ đi theo bình phương của hiệu điện thế. Vậy ba số đọc cho khoảng 3,5 % trên $k_\mathrm{B}$. Kết quả là $k_\mathrm{B} = (1{,}39 \pm 0{,}05) \times 10^{-23}$ J/K. Giá trị chính xác nằm gọn bên trong, và mục tiêu 10 % đạt được với nhiều dư địa.

Bản ghi còn chứa thêm một phép kiểm tra. Nhiễu của $\qty{1}{MΩ}$ trên @fig:nse-lab-spectra giảm còn một nửa bình phương trung bình của nó gần $\qty{9.4}{kHz}$, không phải ở $\qty{10.6}{kHz}$ của bước 5. Vậy điện dung gần $\qty{17}{pF}$ hơn. Với giá trị ấy, điểm của $\qty{1}{MΩ}$ cho $\qty{1.395e-23}{J/K}$, cao hơn 0,3 %. Không hiệu chỉnh gì, nó sẽ cho $\qty{1.377e-23}{J/K}$. Ở đây phần hiệu chỉnh nhỏ, nhưng với một điện trở lớn hơn thì không.

Năm 1928, Johnson tìm được $k_\mathrm{B}$ thấp hơn 8 %, với các đèn điện tử và một đồng hồ cặp nhiệt điện (@sec:nse-johnson). Ngày nay một vi mạch vài đô la, một card âm thanh và một cốc nước đá làm tốt hơn 4 %. Phương pháp vẫn không đổi. Nhiễu của một điện trở vẫn là nhiệt độ của nó, đo bằng vôn.

::: safety
Chỉ dùng điện một chiều $\qty{9}{V}$ hoặc thấp hơn, từ một cục pin hoặc từ USB, không bao giờ dùng điện lưới: đây là quy tắc cho mọi bài thực hành của tập này. Ở đây nguồn duy nhất là một cục pin $\qty{9}{V}$. Cho máy tính xách tay chạy bằng pin của nó, rút sạc ra. Như vậy điện lưới ở ngoài mạch, và một vòng tiếng ù qua dây đất của bộ sạc cũng ở ngoài. Để nước trong khay của nó bên trong hộp, và để cốc xa máy tính và card. Lau khô tay trước khi chạm vào mạch hay máy tính. Một tụ hóa cắm ngược có thể nóng lên và nổ, nên hãy kiểm tra cực âm của từng tụ trước khi nối pin. Cắm vi mạch đúng chiều, với khấc như ở bước 2 của phần lắp đặt. Một vi mạch cắm ngược sẽ nóng lên trong vài giây. Tháo pin trước mỗi lần thay đổi mạch.
:::
:::
