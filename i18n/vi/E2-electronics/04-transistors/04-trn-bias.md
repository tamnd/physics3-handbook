---
title: Điểm làm việc
source: content/E2-electronics/04-transistors/04-trn-bias.md
source_hash: "0f066efa"
translator: agent
reviewed_by: ""
---

Khoá dùng hai đầu của đường tải. Bộ khuếch đại thì sống ở khoảng giữa. Tín hiệu của một micrô chỉ vài milivôn, dao động lên trên và xuống dưới mức không. Thế nhưng lớp chuyển tiếp giữa cực gốc và cực phát hầu như không cho dòng điện đi qua khi hiệu điện thế dưới khoảng $\qty{0.5}{V}$. Vì vậy tự tín hiệu không điều khiển được cực gốc. Trước hết, tranzito phải nằm ở một điểm làm việc ổn định trong vùng tích cực, với một dòng điện không đổi. Sau đó tín hiệu chỉ đẩy dòng điện lên xuống một chút quanh điểm ấy. Việc chọn điểm làm việc và giữ nó ở đó gọi là *phân cực*. Mục này phân cực một 2N3904 từ một cục pin $\qty{9}{V}$, sao cho điểm làm việc đứng yên với mọi linh kiện mà bảng thông số cho phép.

## Tầng phát chung

::: figure fig:trn-bias {fig=e2-04-bias width=0.6}
Một tranzito 2N3904 được phân cực từ cục pin $\qty{9.0}{V}$. Cầu chia áp gồm $\qty{47}{kΩ}$ và $\qty{10}{kΩ}$ giữ cực gốc ở gần $\qty{1.5}{V}$. Khi đó điện trở cực phát $\qty{1.0}{kΩ}$ quyết định dòng điện cực phát, còn điện trở cực góp $\qty{4.7}{kΩ}$ biến dòng điện cực góp thành một hiệu điện thế. Các hiệu điện thế không đổi trên hình lấy từ mô hình với $\beta = 150$.
:::

@fig:trn-bias vẽ tầng khuếch đại thường gặp. Cực phát nối đất qua một điện trở nhỏ, cực gốc nhận một hiệu điện thế không đổi từ cầu chia áp, còn cực góp cấp tín hiệu cho đầu ra. Cực phát là chung cho mạch vào và mạch ra, nên tầng này gọi là *tầng phát chung*. Điện trở cực góp $R_\mathrm{C}$ làm phần việc chính của tầng. Mỗi thay đổi của dòng điện cực góp chạy qua nó và trở thành một thay đổi của hiệu điện thế cực góp. Dòng điện đổi $\qty{0.1}{mA}$ qua $\qty{4.7}{kΩ}$ cho $\qty{0.47}{V}$.

Điểm làm việc nên nằm ở đâu trên đường tải? Đầu ra dao động về cả hai phía quanh hiệu điện thế không đổi của cực góp. Khi dòng điện tăng, cực góp hạ xuống gần mức bão hoà, chỉ cao hơn cực phát vài phần mười vôn. Khi dòng điện giảm, cực góp lên gần nguồn. Một điểm ở gần giữa để lại khoảng trống như nhau về hai phía. Với nguồn $\qty{9}{V}$ và cực phát ở gần $\qty{1}{V}$, cực góp nên ở gần $\qty{5}{V}$. Với $\qty{4.7}{kΩ}$ phía trên, dòng điện phải vào khoảng $(\qty{9}{V} - \qty{5}{V})/\qty{4.7}{kΩ} \approx \qty{0.85}{mA}$.

## Một điện trở cực gốc là không đủ

Cách phân cực đơn giản nhất là một điện trở nối từ nguồn tới cực gốc, không có điện trở cực phát. Nó quyết định dòng điện cực gốc, $I_\mathrm{B} = (V_\mathrm{CC} - V_\mathrm{BE})/R_\mathrm{B}$, và dòng điện cực góp theo sau, bằng $\beta I_\mathrm{B}$. Một điện trở $\qty{1.5}{MΩ}$ từ nguồn $\qty{9.0}{V}$ cho $(\qty{9.0}{V} - \qty{0.65}{V})/\qty{1.5}{MΩ} = \qty{5.6}{\mu A}$. Với $\beta = 150$, dòng điện cực góp là $\qty{0.84}{mA}$, gần đúng mức tầng cần.

Rắc rối nằm ở $\beta$. Bảng thông số của 2N3904 cho phép mọi giá trị từ 100 đến 300 ở $\qty{10}{mA}$, và @exr:trn-gain-table cho thấy độ phân tán ở các dòng điện khác [@onsemi2021bjt]. Với $\beta = 100$, cùng điện trở ấy cho $\qty{0.56}{mA}$, và cực góp ở $\qty{6.4}{V}$. Với $\beta = 300$, nó cho $\qty{1.67}{mA}$, và cực góp ở $\qty{1.2}{V}$, gần như bão hoà. Hệ số khuếch đại còn tăng theo nhiệt độ, chừng nửa phần trăm mỗi kelvin, nên ngay cả một linh kiện tốt cũng trôi. Một thiết kế phụ thuộc vào $\beta$ chỉ chạy với đúng linh kiện trên bàn thí nghiệm.

## Cầu chia áp và điện trở cực phát

Tầng trên @fig:trn-bias đặt hiệu điện thế của cực gốc chứ không đặt dòng điện của nó. Cầu chia áp giữ cực gốc ở gần $\qty{1.5}{V}$. Cực phát thấp hơn một khoảng $V_\mathrm{BE}$, nên hiệu điện thế trên điện trở cực phát là đã biết. Khi đó định luật Ohm cố định dòng điện qua nó, dù $\beta$ là bao nhiêu:
$$ I_\mathrm{E} = \frac{V_\mathrm{B} - V_\mathrm{BE}}{R_\mathrm{E}} . $$
Dòng điện cực gốc vẫn chạy, và nó kéo cầu chia áp xuống một chút. Nhìn từ cực gốc, cầu chia áp là một nguồn Thévenin của Chương 1, với
$$ V_\mathrm{Th} = V_\mathrm{CC}\frac{R_2}{R_1 + R_2} , \qquad R_\mathrm{Th} = \frac{R_1 R_2}{R_1 + R_2} . $$
Đi theo vòng qua cực gốc và cực phát, $V_\mathrm{Th} = I_\mathrm{B}R_\mathrm{Th} + V_\mathrm{BE} + I_\mathrm{E}R_\mathrm{E}$. Với $I_\mathrm{B} = I_\mathrm{E}/(\beta + 1)$, ta được dòng điện cực phát:
$$ I_\mathrm{E} = \frac{V_\mathrm{Th} - V_\mathrm{BE}}{R_\mathrm{E} + R_\mathrm{Th}/(\beta + 1)} . $$ {#eq:trn-bias}
Hệ số khuếch đại chỉ có mặt qua số hạng $R_\mathrm{Th}/(\beta + 1)$. Phân cực là *cứng* khi số hạng ấy nhỏ so với $R_\mathrm{E}$. Một quy tắc kinh nghiệm đòi $R_\mathrm{Th}$ nhỏ hơn khoảng một phần mười của $\beta R_\mathrm{E}$, với $\beta$ nhỏ nhất. Khi đó cầu chia áp mang ít nhất mười lần dòng điện cực gốc.

::: example ex:trn-bias (Điểm làm việc của tầng)
*Bài toán.* Tìm điểm làm việc của tầng trên @fig:trn-bias với $\beta = 100$, 150 và 300. Lấy $V_\mathrm{BE} = \qty{0.65}{V}$. Tìm công suất của tranzito khi $\beta = 150$.

*Lời giải.* Cầu chia áp cho $V_\mathrm{Th} = \qty{9.0}{V} \times 10/57 = \qty{1.58}{V}$ và $R_\mathrm{Th} = \qty{47}{kΩ} \parallel \qty{10}{kΩ} = \qty{8.25}{kΩ}$. Với $\beta = 150$, @eq:trn-bias cho
$$ I_\mathrm{E} = \frac{\qty{1.58}{V} - \qty{0.65}{V}}{\qty{1.0}{kΩ} + \qty{8.25}{kΩ}/151} = \frac{\qty{0.93}{V}}{\qty{1.055}{kΩ}} = \qty{0.88}{mA} . $$
Dòng điện cực góp là $I_\mathrm{E} \times 150/151$, cũng bằng $\qty{0.88}{mA}$. Cực phát ở $\qty{0.88}{V}$, còn cực góp ở $\qty{9.0}{V} - \qty{0.88}{mA} \times \qty{4.7}{kΩ} = \qty{4.9}{V}$. Với $\beta = 100$, mẫu số bằng $\qty{1.082}{kΩ}$ và $I_\mathrm{C} = \qty{0.85}{mA}$. Với $\beta = 300$, mẫu số bằng $\qty{1.027}{kΩ}$ và $I_\mathrm{C} = \qty{0.90}{mA}$. Cực góp nằm trong khoảng từ $\qty{4.8}{V}$ đến $\qty{5.0}{V}$. Tranzito có $V_\mathrm{CE} = \qty{4.9}{V} - \qty{0.88}{V} = \qty{4.0}{V}$ và tiêu hao $\qty{4.0}{V} \times \qty{0.88}{mA} = \qty{3.5}{mW}$.

*Kiểm tra.* Cầu chia áp mang $\qty{9.0}{V}/\qty{57}{kΩ} = \qty{0.16}{mA}$, gấp hai mươi bảy lần dòng điện cực gốc $\qty{5.9}{\mu A}$. Hệ số khuếch đại lớn gấp ba chỉ làm dòng điện đổi 6 %, trong khi với một điện trở cực gốc nó đổi tới ba lần. Mô hình của 2N3904, với $V_\mathrm{BE}$ lấy từ @eq:trn-ic, cho $\qty{0.877}{mA}$ khi $\beta = 150$.
:::

Điện trở cực phát không chỉ đặt dòng điện. Nếu dòng điện tăng lên vì một lí do nào đó thì sao? Cực phát khi ấy lên cao theo, và phần hiệu điện thế còn lại cho lớp chuyển tiếp của cực gốc giảm đi. Điều đó kéo dòng điện xuống lại. Tầng tự sửa dòng điện của mình. Đây là một ví dụ đầu tiên về *hồi tiếp âm*, mà Chương 6 sẽ bàn đầy đủ.

Cũng sự hồi tiếp ấy giữ điểm làm việc khi nhiệt độ thay đổi. Ở một dòng điện cố định, $V_\mathrm{BE}$ giảm khoảng $\qty{2}{mV}$ cho mỗi kelvin, như với điốt ở @sec:dio-shockley. Một tranzito nóng hơn $\qty{30}{K}$ cần ít hơn $\qty{60}{mV}$. Với $\qty{1.0}{kΩ}$ ở cực phát, dòng điện chỉ tăng khoảng $\qty{60}{mV}/\qty{1.055}{kΩ} = \qty{0.06}{mA}$, tức 6 %. Nếu không có điện trở cực phát, cũng $\qty{60}{mV}$ ấy ở một hiệu điện thế cực gốc cố định sẽ nhân dòng điện lên $\mathrm{e}^{\qty{60}{mV}/V_\mathrm{T}}$ lần, tức mười lần.

Cục pin sụt dần khi dùng, từ khoảng $\qty{9.6}{V}$ lúc mới tới khoảng $\qty{7.2}{V}$ lúc hết. $V_\mathrm{Th}$ giảm theo cùng tỉ lệ, và dòng điện giảm từ $\qty{0.97}{mA}$ xuống $\qty{0.59}{mA}$. Cực góp chỉ dời từ $\qty{5.0}{V}$ xuống $\qty{4.4}{V}$, vì nguồn và sụt áp trên $R_\mathrm{C}$ cùng giảm. Điểm làm việc nằm gần giữa suốt đời cục pin.

::: check chk:trn-bias
1. Trên @fig:trn-bias, $R_2$ được đổi từ $\qty{10}{kΩ}$ thành $\qty{12}{kΩ}$. Ước tính dòng điện cực góp và hiệu điện thế cực góp mới.
2. Hiệu điện thế trên điện trở cực phát phải lớn so với các thay đổi của $V_\mathrm{BE}$, cỡ $\qty{0.1}{V}$. Vì sao? Điều gì hỏng đi khi $R_\mathrm{E} = \qty{100}{Ω}$ ở cùng dòng điện?
3. Một điện trở cực gốc phân cực một tầng có $\beta = 150$ ở $\qty{0.84}{mA}$. Với một linh kiện có $\beta = 300$, dòng điện cực góp đổi bao nhiêu lần? Còn với tầng trên @fig:trn-bias thì sao?
:::
