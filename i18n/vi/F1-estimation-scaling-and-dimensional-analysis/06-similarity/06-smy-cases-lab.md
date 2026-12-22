---
title: "Thực hành: cốc giấy rơi"
source: content/F1-estimation-scaling-and-dimensional-analysis/06-similarity/06-smy-cases-lab.md
source_hash: "cd58820f"
translator: agent:f1
reviewed_by: ""
---

Một cốc giấy nướng bánh rơi trong không khí với tốc độ gần như không đổi. Một chồng $n$ cốc, cốc này lồng trong cốc kia, có cùng hình dạng và kích thước, nhưng có trọng lượng gấp $n$ lần. Vậy một chồng cốc là một vật có một hình dạng, với trọng lượng mà bạn có thể thay đổi theo từng bậc nguyên. Bài thực hành này kiểm tra một định luật đồng dạng với một bộ các chồng cốc như vậy.

## Định luật

Ở tốc độ giới hạn $v_\text{t}$, chồng cốc rơi đều, và lực cản bằng trọng lượng $W = nm_1 g$, trong đó $m_1$ là khối lượng của một cốc. Danh sách $v_\text{t}$, $W$, $\rho$, $D$, $\eta$, với đường kính $D$ của cốc, có hạng 3 và hai nhóm:
$$ \frac{W}{\rho v_\text{t}^{2} D^{2}} = f(\mathrm{Re}) . $$ {#eq:smy-cases-law}
Một cốc có đường kính 0,07 m ở 1 m/s trong không khí có $\mathrm{Re} = 4.7 \times 10^{3}$. Nếu hệ số cản của cốc không đổi trong khoảng này, như với quả cầu của @sec:bpi-drag, thì $f$ là một hằng số. Khi đó $W \propto v_\text{t}^{2}$ và
$$ v_\text{t} \propto \sqrt{n} . $$ {#eq:smy-cases}
Định luật đúng cho các chồng cốc có một hình dạng rơi ở tốc độ giới hạn của chúng, tại các giá trị của $\mathrm{Re}$ mà ở đó $C_\mathrm{D}$ không đổi. Boyle và Pantaleone đo các giấy lọc cà phê rơi, có hình dạng tương tự. Họ tìm thấy một lực cản tăng theo $v$ mũ $1.93 \pm 0.04$, gần với 2 [@boyle2021].

## Thời gian để đạt tốc độ giới hạn

Một vật có lực cản tỉ lệ với $v^{2}$ không bao giờ đạt đúng $v_\text{t}$. Sau khi rơi một quãng $y$ từ trạng thái nghỉ, tốc độ của nó là
$$ v = v_\text{t}\sqrt{1 - e^{-2gy/v_\text{t}^{2}}} . $$ {#eq:smy-cases-speed}
Độ dài $v_\text{t}^{2}/(2g)$ đặt ra thang đo. Một cốc đơn với $v_\text{t} = \qty{1}{m/s}$ có $v_\text{t}^{2}/(2g) = \qty{0.05}{m}$, và sau khi rơi 0,2 m nó có 0,99 của $v_\text{t}$. Một chồng nặng hơn 9 lần thì nhanh hơn 3 lần, và độ dài $v_\text{t}^{2}/(2g)$ của nó dài hơn 9 lần. Một chồng nhẹ đạt tốc độ giới hạn sau một quãng rơi ngắn, nhưng một chồng nặng cần một quãng rơi dài.

::: lab lab:smy-paper-cases (Cốc giấy rơi) {kind=home kit=phone}
*Mục tiêu.* Đo tốc độ của các chồng 1, 2, 4, 6 và 9 cốc giấy trên mét cuối của một quãng rơi 2,0 m. Tìm số mũ của $n$ từ một phép khớp log-log, và so sánh nó với $\frac{1}{2}$.

*Dụng cụ.* Một gói ít nhất 9 cốc giấy nướng bánh, tất cả cùng một cỡ. Một thước dây và băng dính giấy. Một bức tường với sàn trống phía trước. Một điện thoại quay chậm ở 240 khung hình mỗi giây, và một giá đỡ hoặc một chồng sách cho nó. Một cái ghế bậc chắc chắn, và một người thứ hai.

*Các bước.*

1. Dán một dải băng dính lên tường ở độ cao 1,00 m và 2,00 m trên sàn.
2. Đặt điện thoại cách tường 2 m, ở độ cao khoảng 0,5 m, để nó thấy bức tường từ sàn đến dải băng ở 1,00 m (@fig:smy-lab-setup).
3. Bắt đầu quay video. Cầm một cốc ở vành, miệng hướng lên, với đáy ngang dải băng ở 2,00 m, và thả nó ra.
4. Trong video, đếm các khung hình từ khung mà đáy cốc đi qua dải băng ở 1,00 m đến khung mà nó chạm sàn. Thời gian là số khung hình chia cho 240.
5. Thả năm lần với mỗi chồng 1, 2, 4, 6 và 9 cốc. Tìm thời gian trung bình $\bar t$ và tốc độ $v = 1.00\ \mathrm{m}/\bar t$ của mỗi chồng.
6. Vẽ $\log v$ theo $\log n$, khớp một đường thẳng, và tìm độ dốc của nó.

::: safety
Dùng một ghế bậc chắc chắn trên sàn phẳng, không bao giờ dùng ghế có bánh xe, và nhờ người thứ hai giữ ghế. Giữ trống chỗ sàn nơi các cốc rơi xuống. Cốc giấy là đồ dùng cho thực phẩm: hãy dùng cốc mới, và không nướng bánh bằng các cốc đã chạm sàn.
:::
:::

::: figure fig:smy-lab-setup {fig=f1-06-lab-setup width=0.8}
Cách bố trí của @lab:smy-paper-cases. Điện thoại quay mét cuối của quãng rơi, từ dải băng ở 1,00 m đến sàn. Không theo tỉ lệ.
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc của mục này là mô phỏng, không phải đo thật. Hãy dùng số đọc của chính bạn. Chúng được tính từ @eq:smy-cases-speed với $v_\text{t} = \qty{1.05}{m/s}$ cho một cốc và $v_\text{t} \propto \sqrt{n}$, với một độ phân tán ngẫu nhiên của các thời gian.

| $n$ | Thời gian của năm lần thả (s) | Trung bình $\bar t$ (s) | $v$ (m/s) |
| --- | --- | --- | --- |
| 1 | 0,963; 0,908; 0,933; 0,954; 0,988 | 0,949 | 1,054 ± 0,015 |
| 2 | 0,675; 0,646; 0,679; 0,654; 0,696 | 0,670 | 1,493 ± 0,020 |
| 4 | 0,475; 0,500; 0,475; 0,467; 0,458 | 0,475 | 2,105 ± 0,031 |
| 6 | 0,388; 0,396; 0,404; 0,396; 0,383 | 0,393 | 2,542 ± 0,023 |
| 9 | 0,333; 0,317; 0,333; 0,321; 0,342 | 0,329 | 3,038 ± 0,042 |

Mỗi độ bất định là độ bất định chuẩn của trung bình năm lần thả, chuyển từ $\bar t$ sang $v$. Phép khớp bình phương tối thiểu với năm điểm của $\log v$ theo $\log n$ cho độ dốc $0.484 \pm 0.007$ (@fig:smy-lab-loglog). Giá trị đó thấp hơn $\frac{1}{2}$ 2,3 độ bất định chuẩn.

::: figure fig:smy-lab-loglog {fig=f1-06-lab-loglog width=0.8 interactive=smy-cupcakes}
Tốc độ trên mét cuối của @lab:smy-paper-cases theo số cốc, trên các trục log-log, với các thanh bằng một độ bất định chuẩn và đường thẳng của phép khớp. Các số đọc là mô phỏng. Đường nét đứt có độ dốc $\frac{1}{2}$ của @eq:smy-cases.
:::

*Điều kiện.* Độ dốc thấp đến từ các chồng nặng. Với $v_\text{t} = \qty{3.15}{m/s}$, chồng 9 cốc có $v_\text{t}^{2}/(2g) = \qty{0.51}{m}$. Theo @eq:smy-cases-speed, nó chỉ có 0,928 của $v_\text{t}$ khi đi qua dải băng ở 1,00 m, và tốc độ trung bình của nó trên mét cuối là 0,969 của $v_\text{t}$. Các chồng 1, 2 và 4 cốc ở trong phạm vi 0,2 % của $v_\text{t}$ của chúng. Phép khớp chỉ với ba điểm này cho độ dốc $0.499 \pm 0.002$.

*Bài thực hành cho thấy gì.* Các chồng cốc tuân theo định luật đồng dạng ở nơi điều kiện của nó đúng, và rời khỏi định luật ở nơi điều kiện không đúng. Một độ dốc khác với dự đoán là lí do để kiểm tra từng điều kiện, trước khi tìm một định luật mới.
