---
title: Bài tập
source: content/F2-measurement-and-uncertainty/12-systematic-errors/exercises.md
source_hash: "0b6f0883"
translator: agent
reviewed_by: ""
---

## Sai số hệ thống và cách tìm chúng

::: exercise exr:sys-predict-check {level=1 kind=context}
Hãy quay lại các dự đoán của bạn ở đầu chương. (a) Trung bình của một nghìn số đọc có loại bỏ được một sai số giống nhau trong mọi số đọc không? (b) Khoảng của Michelson năm 1879 có chứa tốc độ ánh sáng ngày nay không? (c) Các giá trị khuyến nghị của các hằng số có nằm trong các khoảng trước đó của chúng không? (d) Sự khớp với giá trị được chấp nhận có cho thấy một kết quả không có sai số hệ thống không?
:::

::: exercise exr:sys-mse {level=2 kind=derivation}
Dùng mô hình của @eq:sys-model. (a) Chứng tỏ rằng $\bar{x} - \mu = b + \bar{e}$, và suy ra @eq:sys-mse từ $\langle \bar{e} \rangle = 0$ và $\langle \bar{e}^2 \rangle = \sigma^2/n$. (b) Một thước dây có $b = \qty{0.30}{mm}$ và $\sigma = \qty{1.5}{mm}$. Tìm căn trung bình bình phương sai số của giá trị trung bình khi $n = 1$, 10, 100 và 1000. (c) Ở $n$ nào thì hai số hạng của @eq:sys-mse bằng nhau? Các số đọc vượt quá số đó đem lại gì?
:::

::: exercise exr:sys-cold-tape {level=1 kind=computation}
Thước dây của @ex:sys-tape đo một chiều dài vào một buổi sáng lạnh. Trung bình của các số đọc là $\bar{x} = \qty{15.2300}{m}$, và thước ở $t = 12{,}0$ °C với $u(t) = 1{,}0$ °C. (a) Tìm hiệu chính, kèm dấu của nó, và chiều dài đã hiệu chính. (b) Tìm $u(c)$ từ hai đại lượng vào. (c) Vì sao phần do $u(\alpha)$ nhỏ hơn trong @ex:sys-tape, dù $u(\alpha)$ vẫn như cũ?
:::

::: exercise exr:sys-amplitude-15 {level=2 kind=computation}
Một con lắc được bấm giờ ở biên độ 15 độ, đọc trên điện thoại với $u(\theta_0) = 2$ độ. (a) Tìm thừa số $(1 + \theta_0^2/16)^2$ dùng để hiệu chính $g$. (b) Không có thừa số đó thì $g$ thấp đi bao nhiêu phần trăm? (c) Tìm độ bất định chuẩn của thừa số từ $u(\theta_0)$. Nó lớn hơn hay nhỏ hơn sai số mà hiệu chính loại bỏ?
:::

::: exercise exr:sys-coin-stacks {level=2 kind=context}
Người làm bài thực hành đồng xu đo các chồng 5, 10 và 20 đồng xu bằng mô hình hình trụ. (a) Khối lượng riêng có thay đổi theo số đồng xu không? (b) Bạn sẽ đổi điều kiện nào để làm lộ ra không khí trong chồng xu? (c) Vì sao một chồng chỉ một đồng xu, đo ở vành bằng thước kẹp, cũng cho cùng sai số?
:::

::: exercise exr:sys-drift {level=2 kind=data}
Một cân bếp được bật lên, và một quả cân 200 g được đọc trên đó mỗi phút một lần trong 40 phút (@fig:sys-exr-drift). Các số đọc là mô phỏng. Trung bình của chúng là 200,0302 g và $s = \qty{0.0187}{g}$. (a) Tìm độ bất định chuẩn của giá trị trung bình theo Chương 3. (b) Một đường thẳng qua các số đọc có hệ số góc $\qty{1.45e-3}{g/min}$ với $u = \qty{0.11e-3}{g/min}$, và phần dư của nó tản với $s = \qty{0.0081}{g}$. Sự trôi có thật không? (c) Trung bình của 40 số đọc ước lượng cái gì, và con số nào của (a) và (b) mô tả cân khi ổn định? (d) Bạn sẽ đo với cân này như thế nào?
:::

::: figure fig:sys-exr-drift {fig=f2-12-exr-drift width=1}
Bốn mươi số đọc mô phỏng của một quả cân 200 g trên một cân bếp đang ấm dần, mỗi phút một số, với màn hình hiện 0,01 g. (a) Các số đọc theo thời gian từ 0 đến 40 phút. Chúng leo từ khoảng 200,00 g lên khoảng 200,06 g. (b) Cùng các số đọc dưới dạng biểu đồ tần suất với các ô 0,01 g, từ 199,99 g đến 200,07 g. Biểu đồ tần suất cho thấy một độ tản rộng và không còn dấu vết nào của thứ tự.
:::

## Michelson và lịch sử của các hằng số

::: exercise exr:sys-michelson-temp {level=2 kind=data}
Michelson ghi lại nhiệt độ của từng bộ số trong 100 bộ số, từ 58 °F đến 90 °F (@fig:sys-exr-temp). Một đường thẳng qua cả 100 giá trị trong không khí có hệ số góc $\qty{2.42}{km/s}$ mỗi °F, với $u = 0{,}89$ km/s mỗi °F. (a) Hệ số góc cách số không bao nhiêu độ bất định chuẩn? $V$ sẽ thay đổi bao nhiêu trên 32 °F của đợt đo? (b) Trừ trung bình của mỗi ngày khỏi các giá trị và khỏi các nhiệt độ. Đường thẳng qua phần còn lại có hệ số góc $0{,}34$ km/s mỗi °F, với $u = 1{,}08$. Điều gì đã xảy ra với hiệu ứng? (c) Nhiệt độ thay đổi chủ yếu từ ngày này sang ngày khác. Hãy kể một điều kiện khác thay đổi theo ngày và có thể gây ra cùng kiểu hình đó. (d) Thí nghiệm nào sẽ tách được nhiệt độ khỏi ngày đo?
:::

::: figure fig:sys-exr-temp {fig=f2-12-exr-temp width=1}
Các giá trị năm 1879 của Michelson theo nhiệt độ của từng bộ số. (a) 100 giá trị trong không khí, như đã in, từ 299 620 đến 300 070 km/s, theo nhiệt độ từ 58 °F đến 90 °F. Đường thẳng bình phương tối thiểu đi lên 77 km/s trên cả đợt đo. (b) Các giá trị trừ đi trung bình của ngày đo, theo nhiệt độ trừ đi trung bình của ngày. Đường thẳng qua gốc có hệ số góc 0,34 km/s mỗi °F và gần như nằm ngang.
:::

::: exercise exr:sys-alpha-term {level=3 kind=derivation}
Hằng số cấu trúc tinh tế được lấy từ dị thường mômen từ của electron, $a_\mathrm{e} = \tfrac12 (\alpha/\pi) + \dots + A_1^{(8)} (\alpha/\pi)^4 + \dots$, với $a_\mathrm{e}$ đo được. Giữa các lần điều chỉnh năm 2006 và 2010, hệ số $A_1^{(8)}$ đổi từ $-1{,}7283(35)$ thành $-1{,}9144(35)$ [@mohr2012, tr. 1546]. (a) Giữ $a_\mathrm{e}$ cố định và chỉ giữ số hạng đầu trong đạo hàm của nó. Chứng tỏ rằng một thay đổi $\delta A$ của hệ số làm $\alpha$ đổi một lượng $\delta\alpha/\alpha = -2\,\delta A\,(\alpha/\pi)^3$. (b) Tính giá trị đó với $\alpha^{-1} = 137{,}036$. (c) So sánh nó với độ dịch của @ex:sys-shift, $\Delta\alpha^{-1}/\alpha^{-1} = -4{,}41 \times 10^{-9}$. Phần còn lại của độ dịch đến từ đâu?
:::

::: exercise exr:sys-viscosity {level=2 kind=computation}
Điện tích của Millikan phụ thuộc vào độ nhớt $\eta$ của không khí theo $e \propto \eta^{3/2}$. Ông dùng $\eta = 1824 \times 10^{-7}$ theo đơn vị CGS [@millikan1917, tr. 233] và tìm được $e = 4{,}774 \times 10^{-10}$ esu. Giá trị chính xác là $4{,}803\,20 \times 10^{-10}$ esu. (a) Giá trị $\eta$ nào sẽ cho giá trị chính xác? (b) Bài tổng quan năm 1941 của Birge dẫn các phép đo mới hơn, gần $1830{,}0 \times 10^{-7}$ [@birge1941, tr. 119]. Giá trị đó cho $e$ bằng bao nhiêu, và nó lấp được bao nhiêu phần khoảng cách của Millikan? (c) Millikan nêu kết quả của mình tới một phần nghìn. Câu (b) nói gì về một bảng ngân sách bỏ sót độ bất định của một đại lượng vào?
:::

::: exercise exr:sys-rydberg {level=2 kind=data}
@fig:sys-exr-rydberg cho thấy hằng số Rydberg trong các lần điều chỉnh từ 1998 đến 2022. (a) Tìm độ dịch từ 2014 đến 2018 theo đơn vị độ bất định của năm 2014. (b) Năm giá trị từ 1998 đến 2014 khớp với nhau trong phạm vi độ bất định của chúng. Vì sao đó không phải là bằng chứng rằng chúng đúng? (c) Giá trị năm 2022 thấp hơn giá trị năm 2014 là 351, theo đơn vị $10^{-6}$ m⁻¹. Dùng độ bất định của cả hai, tìm $\lvert \zeta \rvert$ của @sec:cmb-two-results.
:::

::: figure fig:sys-exr-rydberg {fig=f2-12-exr-rydberg width=1}
Hằng số Rydberg $R_\infty$ trong các lần điều chỉnh CODATA từ 1998 đến 2022, lấy từ `codata-history`, là hiệu so với giá trị năm 2022 theo đơn vị $10^{-6}$ m⁻¹, với các thanh một độ bất định chuẩn. Năm giá trị từ 1998 đến 2014 nằm giữa 351 và 392. Các giá trị của năm 2018 và 2022 nằm ở 3 và 0.
:::

::: exercise exr:sys-tails {level=3 kind=data}
@fig:sys-exr-tails cho thấy các tỉ lệ của Bailey về những cặp phép đo hằng số chênh nhau hơn $z$, so với một luật chuẩn [@bailey2017, tr. 5]. (a) Với $z = 3$ và $z = 10$, các hằng số chênh nhau thường hơn luật chuẩn bao nhiêu lần? (b) Giả sử một nửa số cặp theo một luật chuẩn có độ lệch chuẩn 1, và một nửa theo luật chuẩn có độ lệch chuẩn 3, vì bảng ngân sách của chúng bỏ sót một sai số. Tìm tỉ lệ vượt quá 3 và vượt quá 10. (c) Hỗn hợp của (b) giải thích được tỉ lệ nào trong hai tỉ lệ của Bailey, và không giải thích được tỉ lệ nào? Điều đó nói gì về độ lớn của các sai số bị bỏ sót?
:::

::: figure fig:sys-exr-tails {fig=f2-12-exr-tails width=1}
Hai phép đo của cùng một hằng số chênh nhau hơn $z$ thường đến mức nào, trên thang lũy thừa của mười. Các chấm là tỉ lệ của Bailey cho 320 phép đo của bảy hằng số, 0,42, 0,22, 0,14, 0,078 và 0,029 tại $z = 1$, 2, 3, 5 và 10. Đường cong là xác suất của một luật chuẩn, giảm đến $10^{-23}$ tại $z = 10$.
:::

::: exercise exr:sys-kj {level=2 kind=computation}
Từ 1990 đến 2019, điện áp được đo theo $K_\mathrm{J\text{-}90} = \qty{483597.9}{GHz/V}$, và điện trở theo $R_\mathrm{K\text{-}90} = \qty{25812.807}{\Omega}$. Từ 2019, SI cho $K_\mathrm{J} = 2e/h = \qty{483597.848}{GHz/V}$ tới chín chữ số. (a) Một dãy Josephson cho $V = nf/K_\mathrm{J}$. Một pin được gán $1{,}018\,000\,00$ V theo giá trị quy ước. Điện áp của nó trong SI là bao nhiêu? (b) $R_\mathrm{K\text{-}90}$ quy ước nhỏ hơn giá trị đúng 1,78 phần $10^8$. Một công suất $V^2/R$ đo bằng cả hai giá trị quy ước đã đổi bao nhiêu phần vào năm 2019? (c) Vì sao các phòng thí nghiệm giữ các giá trị quy ước suốt 29 năm, dù họ biết chúng không chính xác?
:::

## Neutron, phân tích mù và bài thực hành

::: exercise exr:sys-neutron-drop {level=2 kind=data}
Tám kết quả bình chứa của @sec:sys-neutron được cho dưới đây, với $u$ như ở đó [@navas2024; @serebrov2018; @ezhov2018; @serebrov2005].

| Kết quả | $\tau_\mathrm{n}$, s | $u$, s |
| --- | --- | --- |
| GONZALEZ 21 | 877,75 | 0,339 |
| EZHOV 18 | 878,3 | 1,887 |
| PATTIE 18 | 877,7 | 0,767 |
| SEREBROV 18 | 881,5 | 0,922 |
| ARZUMANOV 15 | 880,2 | 1,200 |
| STEYERL 12 | 882,5 | 2,052 |
| PICHLMAIER 10 | 880,7 | 1,769 |
| SEREBROV 05 | 878,5 | 0,762 |

(a) Bỏ SEREBROV 18 ra, kết quả đóng góp nhiều nhất vào $\chi^2$. Tìm giá trị trung bình có trọng số của bảy kết quả còn lại, $u$ của nó, $\chi^2$ và tỉ số Birge. (b) Kiểm tra giá trị trung bình mới với các chùm tia, $887{,}966 \pm 2{,}038$ s. (c) Bỏ một kết quả ra vì nó đóng góp nhiều nhất vào $\chi^2$ có công bằng không?
:::

::: exercise exr:sys-phone-height {level=2 kind=derivation}
(a) Suy ra @eq:sys-phone-height cho một điện thoại ở độ cao $h_\mathrm{p}$ trên đường rơi. (b) Điện thoại của Chương 8 nằm trên bàn, tại $h_\mathrm{p} = H = \qty{1.000}{m}$. Mỗi thời gian dài quá bao nhiêu, với $c_\text{s} = \qty{343}{m/s}$? (c) Trong bài thực hành, điện thoại đặt cách đường rơi 20 cm về một bên, ở độ cao $H/2$. Hai âm thanh có còn đi xa như nhau không?
:::

::: exercise exr:sys-blind-plan {level=2 kind=context}
Hãy lập kế hoạch một phân tích mù cho Phần A của bài thực hành. Một người bạn cộng một số bí mật $\delta$, giữa $-5$ và $+5$ ms, vào cả năm chu kì trung bình trước khi bạn thấy chúng. (a) Những kết quả nào của Phần A thay đổi, và thay đổi nhiều nhất bao nhiêu? Hãy xét $T_0$, hệ số góc, $k$ và $g$. (b) Bạn còn có thể làm những phép kiểm tra nào? (c) Khi nào bạn nên hỏi người bạn giá trị $\delta$?
:::
