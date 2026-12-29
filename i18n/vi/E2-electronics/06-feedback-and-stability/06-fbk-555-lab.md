---
title: "Thực hành: một mạch dao động 555"
source: content/E2-electronics/06-feedback-and-stability/06-fbk-555-lab.md
source_hash: "a0fff51a"
translator: agent
reviewed_by: ""
---

@eq:fbk-555 nói rằng tần số của một mạch 555 chỉ phụ thuộc vào hai điện trở và một tụ điện. Trong bài thực hành này, bạn kiểm tra lời khẳng định đó với một NE555 chạy bằng pin $\qty{9}{V}$ và ba tụ điện, tụ sau gấp mười lần tụ trước. Card âm thanh của máy tính ghi đầu ra, còn đồng hồ vạn năng đo các linh kiện và tần số. Từ hai thời gian của mỗi chu kì, bạn còn tìm ra tụ điện thật trong mạch và hiệu điện thế trên khóa xả.

::: lab lab:fbk-555 (Tần số của một mạch dao động 555) {kind=home kit=maker}
*Mục tiêu.* Lắp mạch dao động của @ex:fbk-555 với $R_\mathrm{A} = \qty{1.0}{kΩ}$ và $R_\mathrm{B} = \qty{6.8}{kΩ}$ trên pin $\qty{9}{V}$. Đo tần số và hai thời gian của nó với $C = \qty{10}{nF}$, $\qty{100}{nF}$ và $\qty{1}{\mu F}$, rồi so sánh với @eq:fbk-555. Tìm $C$ từ $t_\mathrm{H}$, và hiệu điện thế $V_\mathrm{d}$ của khóa xả từ $t_\mathrm{L}/t_\mathrm{H}$.

*Dụng cụ.* Một NE555 vỏ tám chân. Một pin $\qty{9}{V}$ kèm kẹp pin. Các điện trở 1 %: hai cái $\qty{1.0}{kΩ}$, một cái $\qty{6.8}{kΩ}$ và một cái $\qty{10}{kΩ}$. Hai tụ màng 5 %, loại $\qty{10}{nF}$ và $\qty{100}{nF}$, và một tụ hóa $\qty{1}{\mu F}$ chịu được $\qty{16}{V}$ trở lên. Hai tụ gốm, loại $\qty{10}{nF}$ và $\qty{100}{nF}$. Một bảng cắm và dây nối. Đồng hồ vạn năng của bộ dụng cụ, có thang đo điện dung và tần số. Một máy tính có đầu vào âm thanh, một dây cáp có giắc $\qty{3.5}{mm}$ và hai kẹp, cùng một chương trình dao động kí miễn phí.

*Trước khi lắp: làm thử bài thực hành trong đầu.* Đi qua từng bước với các con số thật và linh kiện thật.

1. *Nguồn.* Một cục pin mới đo được khoảng $\qty{9.4}{V}$ khi không tải. NE555 chạy từ $\qty{4.5}{V}$ tới $\qty{16}{V}$, nên pin hợp với nó từ lúc mới tới lúc gần hết. Vi mạch lấy $\qty{3}{mA}$ ở $\qty{5}{V}$ và $\qty{10}{mA}$ ở $\qty{15}{V}$ khi đầu ra thấp, vậy khoảng $\qty{6}{mA}$ ở $\qty{9}{V}$. Khi khóa dẫn, $R_\mathrm{A}$ thêm $\qty{9}{mA}$, trong 47 % mỗi chu kì. Trung bình là khoảng $\qty{11}{mA}$. Ở $\qty{10}{mA}$, cục pin của Chương 1 cho khoảng $\qty{600}{mA h}$, nên nó đủ cho chừng năm mươi giờ thực hành.
2. *Dự đoán.* Với các giá trị ghi trên linh kiện, @eq:fbk-555 cho $\qty{9863}{Hz}$, $\qty{986.3}{Hz}$ và $\qty{98.63}{Hz}$. Các thời gian là $t_\mathrm{H} = \qty{54.1}{\mu s}$, $\qty{541}{\mu s}$ và $\qty{5.41}{ms}$, còn $t_\mathrm{L} = \qty{47.1}{\mu s}$, $\qty{471}{\mu s}$ và $\qty{4.71}{ms}$. Cả ba tần số đều nằm trong dải nghe của card âm thanh và trong thang của đồng hồ.
3. *Dung sai.* Các tụ màng chính xác tới 5 %, nên tần số của chúng phải rơi trong khoảng 5 % quanh dự đoán. Tụ hóa chỉ chính xác tới $\pm 20$ % [@nichicon2023uvr]. Tần số của nó có thể nằm bất cứ đâu từ $\qty{82}{Hz}$ tới $\qty{123}{Hz}$, và lệch 10 % không phải là lỗi. Sau hai phút, dòng rò của nó nhiều nhất là $0{,}01CV$, tức $\qty{0.16}{\mu A}$ ở $\qty{16}{V}$ với $\qty{1}{\mu F}$, và còn nhỏ hơn ở mức $\qty{6}{V}$ mà nó chịu ở đây. Dòng nạp ít nhất là $\qty{0.38}{mA}$, nên dòng rò lấy chưa tới 0,05 % của dòng nạp.
4. *Cực tính.* Tụ điện nằm giữa chân 2, chân 6 và đất, và hiệu điện thế trên nó luôn ở giữa $\qty{3}{V}$ và $\qty{6}{V}$. Vậy tụ hóa được cắm với chân dương vào chân 2 và chân 6, còn chân âm, có vạch đánh dấu, xuống đất. Mức chịu $\qty{16}{V}$ của nó cao hơn hẳn hiệu điện thế của pin.
5. *Đồng hồ đo linh kiện.* Đồng hồ đo điện trở với sai số 0,9 % cộng hai đơn vị đếm, nên $R_\mathrm{A}$ và $R_\mathrm{B}$ được biết tới khoảng 1 %. Thang $\qty{1000}{nF}$ của nó đo điện dung với sai số 1,9 % cộng hai đơn vị đếm $\qty{1}{nF}$ [@fluke2020]. Khi đó tụ $\qty{100}{nF}$ được biết tới khoảng $\pm\qty{4}{nF}$, còn tụ $\qty{1}{\mu F}$, ở thang $\qty{10}{\mu F}$, được biết tới khoảng $\pm\qty{0.04}{\mu F}$. Tụ $\qty{10}{nF}$ chỉ được biết tới $\pm\qty{2.2}{nF}$, kém hơn cả giá trị ghi trên nó. Đồng hồ đo từng linh kiện khi đã tháo ra khỏi mạch, không bao giờ đo ngay trong mạch.
6. *Đồng hồ đo tần số.* Ở thang héc, đồng hồ đếm các chu kì của tín hiệu ở đầu vào đo vôn. Nó đo với sai số 0,1 % cộng hai đơn vị đếm, từ $\qty{5}{Hz}$ tới $\qty{50}{kHz}$, nên kiểm tra được cả ba tần số. Đầu vào vài megaôm của nó hầu như không làm tải đầu ra.
7. *Mức tín hiệu cho card âm thanh.* Ở $\qty{9.3}{V}$, đầu ra đi từ khoảng $\qty{0.1}{V}$ tới một mức cao thấp hơn nguồn một hai vôn, chẳng hạn $\qty{7.6}{V}$. Đầu vào âm thanh nhận nhiều nhất khoảng $\qty{1}{V}$ (@sec:sig-sound-card). Một cầu chia $\qty{10}{kΩ}$ trên $\qty{1.0}{kΩ}$ hạ $\qty{7.6}{V}$ xuống $\qty{0.66}{V}$, khi tính cả $\qty{20}{kΩ}$ của đầu vào mắc song song với điện trở dưới. Cầu chia lấy $\qty{0.7}{mA}$ từ đầu ra, mức mà 555 không hề để ý.
8. *Card âm thanh thấy gì.* Nó lấy 48 000 mẫu mỗi giây, cứ $\qty{20.8}{\mu s}$ một mẫu, và đầu vào của nó ghép xoay chiều qua khoảng $\qty{1}{\mu F}$ và $\qty{20}{kΩ}$. Cách ghép ấy làm mỗi đoạn phẳng của sóng vuông nghiêng dần về không với hằng số thời gian $\qty{20}{ms}$, mất khoảng một phần tư trong $\qty{5.4}{ms}$ của $t_\mathrm{H}$ ở $\qty{99}{Hz}$. Các sườn vẫn nằm nguyên chỗ, và các thời gian được đọc ở các sườn. Ở $\qty{986}{Hz}$, $t_\mathrm{H}$ trải trên 26 mẫu, đủ để đo nó tới vài micrô giây. Ở $\qty{9.9}{kHz}$, nó chỉ trải trên 2,6 mẫu, và bộ lọc của card, ở gần $\qty{20}{kHz}$, làm tròn các sườn. Khi đó card cho tần số, bằng cách đếm chu kì trên một bản ghi dài, nhưng không cho hai thời gian.
9. *Không đặt dụng cụ đo ở đâu.* Không bao giờ nối card âm thanh vào tụ điện. Điện trở $\qty{20}{kΩ}$ của nó, qua tụ ghép, sẽ hút dòng từ $C$, so với $\qty{6.8}{kΩ}$ của $R_\mathrm{B}$, và làm thay đổi chính các thời gian cần đo. Đồng hồ đặt trên tụ điện chỉ theo được giá trị trung bình của một hiệu điện thế dao động nghìn lần mỗi giây. Cả hai dụng cụ đều đọc đầu ra, chân 3, nơi một tải nhỏ không gây hại gì.

*Lắp đặt.*

1. Đo riêng cục pin bằng đồng hồ ở thang vôn một chiều. Đo $R_\mathrm{A}$, $R_\mathrm{B}$ và ba tụ điện trước khi cắm chúng lên bảng. Trước hết hãy cho mỗi tụ điện phóng hết bằng cách chạm hai chân của nó vào nhau.
2. Lắp mạch của @fig:fbk-lab-setup khi chưa nối pin. Để ý khấc của NE555: nhìn từ trên xuống với khấc hướng lên, chân 1 nằm bên trái khấc. Cắm tụ gốm $\qty{100}{nF}$ từ chân 8 tới chân 1, càng sát vi mạch càng tốt. Cắm tụ $\qty{10}{nF}$ từ chân 5 xuống đất, và nối chân 4 với chân 8.
3. Bắt đầu với tụ màng $\qty{100}{nF}$ từ chân 2 và chân 6 xuống đất. Lắp cầu chia từ chân 3, và kẹp dây cáp âm thanh ngang điện trở $\qty{1.0}{kΩ}$ của nó, đầu mũi giắc vào đầu trên của điện trở và vỏ giắc xuống đất.
4. Rút sạc của máy tính xách tay khỏi ổ điện, hoặc dùng một bộ chuyển đổi âm thanh USB. Rồi nối pin, và đo lại hiệu điện thế của nó, lần này khi có tải.

::: figure fig:fbk-lab-setup {fig=e2-06-lab-setup width=1}
Mạch của @lab:fbk-555. NE555 chạy bằng pin $\qty{9}{V}$, với tụ $\qty{100}{nF}$ ngang hai chân nguồn 8 và 1 và tụ $\qty{10}{nF}$ từ chân điều khiển 5 xuống đất. Chân 4 nối với chân 8. $R_\mathrm{A} = \qty{1.0}{kΩ}$ và $R_\mathrm{B} = \qty{6.8}{kΩ}$ nạp tụ điện $C$ ở chân 2 và chân 6, và chân 7 cho nó phóng. Từ đầu ra, chân 3, một cầu chia $\qty{10}{kΩ}$ trên $\qty{1.0}{kΩ}$ cấp cho đầu vào âm thanh, còn đồng hồ ở thang héc đọc thẳng đầu ra.
:::

*Cách làm.*

1. Trong chương trình dao động kí, ghi đầu vào âm thanh trong $\qty{2}{s}$ và lưu bản ghi thành một tệp mẫu.
2. Ngay sau khi ghi xong, đặt đồng hồ ở thang héc và chạm hai que đo vào chân 3 và đất. Ghi lại số đọc.
3. Tháo pin. Đổi tụ điện sang $\qty{10}{nF}$, nối lại pin, và làm lại bước 1 và 2. Làm như vậy với tụ hóa $\qty{1}{\mu F}$, vạch của nó xuống đất.
4. Cuối cùng đo pin có tải thêm một lần nữa.

*Phân tích.*

1. Tìm các sườn trong mỗi bản ghi. Vì các đoạn phẳng bị nghiêng, với mỗi sườn hãy dùng mức giữa của hai mức ngay trước và ngay sau nó. Tìm thời điểm các mẫu cắt mức giữa ấy, bằng một đường thẳng nối hai mẫu ở hai bên.
2. Lấy tần số bằng số chu kì trọn vẹn chia cho thời gian từ sườn lên đầu tiên tới sườn lên cuối cùng. So sánh nó với đồng hồ. So sánh cả hai với @eq:fbk-555 cho $R_\mathrm{A}$, $R_\mathrm{B}$ và $C$ bạn đã đo.
3. Với $\qty{100}{nF}$ và $\qty{1}{\mu F}$, lấy trung bình $t_\mathrm{H}$ và $t_\mathrm{L}$ trên mọi chu kì trọn vẹn. Tìm $C = t_\mathrm{H}/((R_\mathrm{A} + R_\mathrm{B})\ln 2)$, giá trị này không dính tới khóa. Nó có nằm trong sai số của đồng hồ không?
4. So sánh $t_\mathrm{L}/t_\mathrm{H}$ với giá trị lí tưởng $R_\mathrm{B}/(R_\mathrm{A} + R_\mathrm{B})$. Giải @eq:fbk-555-switch tìm $V_\mathrm{d}$ với $V_\mathrm{CC}$ của bạn. Nó có nằm trong mức $\qty{0.4}{V}$ của bảng dữ liệu không?
5. Với $\qty{10}{nF}$, card không cho các thời gian. Hãy lấy tỉ số $t_\mathrm{L}/t_\mathrm{H}$ từ hai bản ghi kia, vốn dùng chung vi mạch, điện trở và nguồn. Khi đó $C = 1/(f\,(R_\mathrm{A} + R_\mathrm{B})\ln 2\,(1 + t_\mathrm{L}/t_\mathrm{H}))$.

*Một bản ghi mẫu.* Các con số là mô phỏng, không phải số đo. Chúng lấy từ một mạch 555 lí tưởng với $V_\mathrm{d} = \qty{0.15}{V}$, trên $V_\mathrm{CC} = \qty{9.30}{V}$ khi có tải, với $R_\mathrm{A} = \qty{0.996}{kΩ}$ và $R_\mathrm{B} = \qty{6.79}{kΩ}$ như đã đo. Các tụ điện thật là $\qty{10.3}{nF}$, $\qty{98.4}{nF}$ và $\qty{1.118}{\mu F}$, và đồng hồ đọc chúng là $\qty{10}{nF}$, $\qty{98}{nF}$ và $\qty{1.12}{\mu F}$. Bản ghi của bạn sẽ khác, và tìm ra vì sao khác cũng là một phần của bài thực hành.

| $C$ (giá trị ghi) | $\qty{10}{nF}$ | $\qty{100}{nF}$ | $\qty{1}{\mu F}$ |
| --- | --- | --- | --- |
| $f$, card âm thanh (Hz) | 9450,0 | 989,2 | 87,06 |
| $f$, đồng hồ (Hz) | 9450 | 989,2 | 87,06 |
| $t_\mathrm{H}$ (µs) | | 531,0 | 6033,7 |
| $t_\mathrm{L}$ (µs) | | 479,9 | 5452,4 |
| $f$ theo @eq:fbk-555, $C$ ghi trên tụ (Hz) | 9879 | 987,9 | 98,79 |
| chênh lệch | $-4{,}3$ % | $+0{,}1$ % | $-11{,}9$ % |

::: figure fig:fbk-lab-record {fig=e2-06-lab-record width=1}
Bản ghi mẫu của @lab:fbk-555, mô phỏng. (a) Card âm thanh trên đầu ra với tụ $\qty{1}{\mu F}$, trong $\qty{35}{ms}$. Các đoạn phẳng nghiêng dần về không, vì đầu vào ghép xoay chiều, nhưng các sườn vẫn sắc và nằm nguyên chỗ. (b) Mỗi tần số chia cho tần số của @eq:fbk-555 tính với các điện trở đã đo và tụ điện tìm được trong phần phân tích, theo tụ điện ấy trên thang logarit. Vi mạch lí tưởng cho 1. Đường nét đứt tính thêm khóa $\qty{0.15}{V}$, thấp hơn 1,7 %, và ba điểm nằm trên nó.
:::

Tụ màng $\qty{100}{nF}$ cho tần số cách @eq:fbk-555 trong vòng 0,1 % khi dùng giá trị ghi trên tụ. Đó là may mắn. Giá trị thật của nó thấp hơn 1,6 %, làm tần số tăng, còn khóa làm tần số giảm 1,7 %. Con số làm tròn 1,44 thêm 0,2 %. Tụ điện tính từ $t_\mathrm{H}$ là $\qty{531.0}{\mu s}/(\qty{7.786}{kΩ} \times 0{,}6931) = \qty{98.4}{nF}$, nằm trong mức $\pm\qty{4}{nF}$ của đồng hồ. Với tụ hóa, $t_\mathrm{H}$ cho $\qty{1.118}{\mu F}$, và tần số của nó thấp hơn dự đoán 11,9 %. Mức đó lớn, nhưng vẫn trong dung sai 20 % của tụ, và đồng hồ cũng đồng ý.

Trong cả hai bản ghi, $t_\mathrm{L}/t_\mathrm{H} = 0{,}904$, trong khi riêng các điện trở cho $6{,}79/7{,}786 = 0{,}872$. Thời gian thấp dài quá 3,6 %. Khi đó @eq:fbk-555-switch cho $V_\mathrm{d} = \qty{0.155}{V}$, gần với $\qty{0.15}{V}$ đã đưa vào mô phỏng. Với tỉ số ấy, bản ghi của tụ $\qty{10}{nF}$ cho $C = \qty{10.3}{nF}$. Giá trị này cao hơn số ghi trên tụ 3 %, trong dung sai 5 % của nó, và nằm trong sai số rộng của đồng hồ. Tần số của nó thấp 4,3 %, khoảng 3 % do tụ điện và 1,7 % do khóa. Nếu đọc bằng @eq:fbk-555 mà bỏ qua khóa, các tần số sẽ cho mỗi tụ điện cao hơn thực tế 1,7 %.

::: safety
Chỉ dùng một cục pin $\qty{9}{V}$, hoặc nguồn USB, không bao giờ dùng điện lưới: đây là quy tắc cho mọi bài thực hành của tập này. Đừng bao giờ để hai cực của pin hay hai đầu dây của kẹp pin chạm nhau, và để pin xa chìa khóa và tiền xu trong túi: chập mạch làm dây và pin nóng lên chỉ trong vài giây. Tháo pin trước mỗi lần thay linh kiện. Cắm NE555 với khấc như ở bước 2 của phần lắp đặt; vi mạch cắm ngược sẽ nóng lên. Một linh kiện nóng tới mức không sờ được là có lỗi: hãy tháo pin. Tụ hóa được cắm với vạch xuống đất, và phải chịu được $\qty{16}{V}$ trở lên; tụ cắm ngược có thể nổ. Đầu vào âm thanh nối đất của mạch với đất của máy tính. Vì thế máy tính xách tay phải chạy bằng pin của nó, sạc rút khỏi ổ điện, hoặc đầu vào là một bộ chuyển đổi âm thanh USB. Card âm thanh chỉ nhận đầu ra của cầu chia, không bao giờ nhận thẳng $\qty{9}{V}$ của pin hay chân 3.
:::
:::
