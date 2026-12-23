---
title: "Thực hành: quay video một sợi xích treo"
source: content/F4-mathematical-methods-for-physics-ii/08-sturm-liouville/07-stl-chain-lab.md
source_hash: "d5f34fc2"
translator: agent
reviewed_by: ""
---

Sợi xích của @sec:stl-form đưa ra hai khẳng định mà một chiếc điện thoại kiểm tra được. Chu kì của nó tăng như $\sqrt{L}$, với hệ số $2\pi/\sqrt{g \times 1{,}4458}$ thay cho $2\pi/\sqrt{g}$ của con lắc. Mode thứ hai của nó có một điểm đứng yên ở độ cao $0{,}1898\,L$, cùng một tỉ lệ cho mọi chiều dài. Khối lượng sợi xích không có mặt trong khẳng định nào, nên sợi xích bi nhỏ nào cũng dùng được.

## Mô hình cần kiểm tra

Mode thứ nhất có tần số $f_1 = \sqrt{g\,\lambda_1 L/L}/(2\pi)$ với $\lambda_1 L = 1{,}4458$ (@eq:stl-chain-series). Vậy chu kì là
$$ T_1 = C\,\sqrt{L} , \qquad C = \frac{2\pi}{\sqrt{g\,\lambda_1 L}} = \frac{2\pi}{\sqrt{\qty{9.81}{m/s^2} \times 1.4458}} = \qty{1.6684}{s/m^{1/2}} . $$ {#eq:stl-lab-period}
Con lắc có toàn bộ khối lượng ở đầu dưới thì có $\lambda_1 L = 1$ và hệ số $2\pi/\sqrt{g} = \qty{2.006}{s/m^{1/2}}$. Sợi xích lắc nhanh hơn, như một con lắc dài $L/1{,}4458 = 0{,}692\,L$.

Mode thứ hai là $J_0\bigl(2\sqrt{\lambda_2 x}\bigr)$, và không điểm của nó bên trong sợi xích nằm ở chỗ $2\sqrt{\lambda_2 x}$ bằng không điểm đầu tiên $2{,}4048$ của $J_0$. Mode thứ nhất đặt chính không điểm ấy tại móc, nên cũng có $2\sqrt{\lambda_1 L} = 2{,}4048$. Chia hai đẳng thức cho nhau, và nút nằm đúng chỗ ví dụ của @sec:stl-form đã tìm ra,
$$ \frac{x_\mathrm{node}}{L} = \frac{\lambda_1}{\lambda_2} = \frac{1.4458}{7.6178} = 0.1898 . $$ {#eq:stl-lab-node}
Tỉ số tần số là $f_2/f_1 = \sqrt{7{,}6178/1{,}4458} = 2{,}2954$, khác xa con số $2$ của sợi dây.

## Bài thực hành

::: lab lab:stl-chain-swing (Các mode của sợi xích treo) {kind=home kit=phone}
*Mục tiêu.* Quay video một sợi xích bi lắc ở năm chiều dài từ \qty{30}{cm} tới \qty{100}{cm}, và tìm chu kì từ các khung hình của video. Khớp @eq:stl-lab-period để tìm $C$, rồi từ đó tìm $g$ hoặc giá trị riêng $\lambda_1 L$. Sau đó lắc sợi xích sang mode thứ hai, và đọc độ cao của nút cùng tần số của nó.

*Dụng cụ.* Một sợi xích bi dài chừng \qty{1.2}{m}, loại bán làm dây kéo đèn và dây nút chậu rửa, với các bi cỡ vài milimét. Một cái kẹp giấy loại kẹp bướm, và một cái giá hoặc khung cửa để kẹp vào. Một thước dây hoặc thước kẻ chia milimét, và băng dính. Một điện thoại quay được 30 khung hình mỗi giây, một giá đỡ giữ nó yên, và một ứng dụng hay chương trình máy tính cho xem video từng khung hình. Một điện thoại thứ hai có đồng hồ bấm giờ, và một ứng dụng máy đếm nhịp.

*Lắp đặt.* Kẹp sợi xích vào mép giá, sao cho kẹp giữ nó tại một điểm và phần còn lại treo tự do (@fig:stl-lab-setup). Dán thước thẳng đứng lên tường, cách sợi xích vài xentimét, với vạch không ngang đầu dưới. Dán một dải băng dính thẳng đứng lên tường ngay sau sợi xích khi nó đứng yên, để đánh dấu đường giữa. Đặt điện thoại trên giá đỡ cách chừng \qty{1.5}{m} phía trước, vuông góc với tường, sao cho cả sợi xích và thước lấp đầy khung hình. Để kiểm tra tốc độ khung hình, quay đồng hồ bấm giờ trên điện thoại thứ hai trong một phút. Nhảy tới hai khung hình cách nhau 1800 khung, và đọc khoảng thời gian giữa chúng trên đồng hồ. Điện thoại có thể ghi lệch một chút so với con số ghi trên nhãn, và lệch nhiều hơn khi thiếu sáng, nên hãy quay ở chỗ đủ sáng.

*Các bước.*

1. Trước khi bắt đầu, hãy ghi lại dự đoán. Sợi xích dài \qty{80}{cm} lắc nhanh hơn hay chậm hơn một hòn bi nhỏ treo trên sợi chỉ cùng chiều dài, và hơn kém bao nhiêu?
2. Cho sợi xích treo \qty{30}{cm} dưới kẹp, và đo $L$ từ kẹp tới đáy bi cuối cùng. Kéo đầu dưới sang ngang chừng một phần mười $L$, giữ sợi xích thẳng, rồi thả. Sợi xích thẳng gần với mode thứ nhất (@sec:stl-expansion). Để nó lắc hai lần cho cú giật lúc thả tắt đi, rồi quay hai mươi dao động.
3. Trong video, tìm khung hình mà đầu dưới đi qua dải băng dính theo chiều sang phải. Đếm số khung hình tới lần đi qua giống thế sau hai mươi dao động. Bấm giờ lúc đi qua ở giữa, nơi đầu dưới chuyển động nhanh nhất, chứ không phải ở chỗ quay đầu, nơi nó gần như dừng lại.
4. Lặp lại với $L = \qty{45}{cm}$, \qty{60}{cm}, \qty{80}{cm} và \qty{100}{cm}. Mỗi chu kì tính bằng giây là $T = (\text{số khung})/(30 \times 20)$.
5. Khớp $T = C\sqrt{L}$ với năm điểm. Tìm $g$ từ $C$ với $\lambda_1 L = 1{,}4458$, hoặc tìm $\lambda_1 L$ từ $C$ với $g$ tại nơi bạn ở.
6. Với $L = \qty{80}{cm}$, tháo kẹp khỏi giá và cầm nó trong tay. Đặt máy đếm nhịp ở $92$ nhịp mỗi phút, và đưa tay sang phải vài milimét ở mỗi nhịp. Chỉnh nhịp một chút tới khi đầu dưới lắc ngược chiều với phần giữa sợi xích, với một điểm đứng yên ở giữa chúng.
7. Quay sợi xích với thước phía sau. Đọc độ cao của điểm đứng yên. Rồi giữ tay yên và đếm số khung hình của mười dao động của đầu dưới, trong lúc sợi xích lắc tự do với dạng ấy.

::: safety
Giữ dao động nhỏ và để sợi xích tránh xa mắt; sợi xích vung mạnh có thể quất như roi. Nếu giá cao, hãy đứng trên một chiếc thang nhỏ vững chắc, đừng dùng ghế có bánh xe.
:::
:::

::: figure fig:stl-lab-setup {fig=f4-08-lab-setup width=0.8}
Cách lắp đặt bài thực hành. Một cái kẹp giữ sợi xích bi ở mép giá, và một cây thước trên tường bên cạnh có vạch không ngang đầu dưới. Điện thoại đặt chừng \qty{1.5}{m} phía trước. Đường nét đứt là mode thứ nhất, và đường nét chấm là mode thứ hai với nút ở $0{,}19\,L$.
:::

## Kết quả

Trang này không có bộ số liệu đo thật. Các số khung hình dưới đây lấy từ @eq:stl-lab-period với $g = \qty{9.81}{m/s^2}$, làm tròn tới số khung nguyên và xê dịch tối đa một khung, như việc đọc bằng mắt sẽ làm xê dịch. Một lần đo thật cho những con số của riêng nó.

| $L$ (cm) | Số khung cho 20 dao động | $T$ (s) | $T^2$ ($\unit{s^2}$) |
| --- | --- | --- | --- |
| 30 | 548 | 0,9133 | 0,8342 |
| 45 | 672 | 1,1200 | 1,2544 |
| 60 | 776 | 1,2933 | 1,6727 |
| 80 | 895 | 1,4917 | 2,2251 |
| 100 | 1001 | 1,6683 | 2,7833 |

Khớp tự do $\ln T$ theo $\ln L$ cho số mũ $0{,}5001$, nên chu kì quả thật tăng như $\sqrt{L}$. Khớp $T = C\sqrt{L}$ cho $C = \qty{1.6685(4)}{s/m^{1/2}}$ (@fig:stl-lab-periods). Các điểm tản quanh đường khớp chưa tới \qty{1}{ms}, dưới mức \qty{1.7}{ms} của một khung hình chia cho hai mươi dao động. Với $\lambda_1 L = 1{,}4458$, bước 5 cho
$$ g = \frac{4\pi^2}{\lambda_1 L\,C^2} = \frac{4\pi^2}{1.4458 \times (\qty{1.6685}{s/m^{1/2}})^2} = \qty{9.808(5)}{m/s^2} , $$
lệch \qty{0.02}{\%} so với giá trị đã dùng. Nếu thay vào đó dùng $g = \qty{9.81}{m/s^2}$, cùng giá trị $C$ ấy cho $\lambda_1 L = 1{,}4455$.

::: figure fig:stl-lab-periods {fig=f4-08-lab-periods width=0.8}
Chu kì của sợi xích theo chiều dài, từ các số khung hình mẫu của bài thực hành, không phải từ phép đo. Các chấm là năm chu kì, và đường màu nhấn là đường khớp $T = C\sqrt{L}$ với $C = \qty{1.6685}{s/m^{1/2}}$. Đường nét đứt là con lắc cùng chiều dài, lắc chậm hơn $\sqrt{1{,}4458} = 1{,}202$ lần.
:::

Ở mode thứ hai, sợi xích dài \qty{80}{cm} lắc mười lần trong $196$ khung hình, nên $f_2 = \qty{1.531}{Hz}$. Mode thứ nhất ở chiều dài này có $f_1 = 1/T = \qty{0.6704}{Hz}$, và tỉ số là $2{,}283$. Mô hình cho \qty{1.538}{Hz} và $2{,}2954$. Số đếm $196$ khung hình chính xác tới một khung, tức \qty{0.5}{\%}, nên hai kết quả khớp nhau trong phạm vi số đọc. Điểm đứng yên đọc được ở \qty{15.5}{cm} trên đầu dưới, còn @eq:stl-lab-node đặt nó ở $0{,}1898 \times \qty{80}{cm} = \qty{15.18}{cm}$ (@fig:stl-lab-node).

::: figure fig:stl-lab-node {fig=f4-08-lab-node width=0.8}
Mode thứ hai của sợi xích dài \qty{80}{cm}, độ cao hướng lên trên trang. Đường màu nhấn là $J_0\bigl(2\sqrt{\lambda_2 x}\bigr)$, cắt không tại \qty{15.18}{cm}. Chấm bên trái là điểm đứng yên đọc từ video mẫu, \qty{15.5(5)}{cm}. Đường nét đứt là mode thứ nhất, không có nút nào trên sợi xích.
:::

## Bài thực hành cho thấy gì

Con số nào của bài thực hành chính xác nhất? Nhờ phép đếm khung hình, đó là chu kì. Một khung hình là \qty{33}{ms}, nhưng hai mươi dao động trải nó ra trên tới \qty{33}{s}, nên chu kì chính xác tới \qty{0.1}{\%} đến \qty{0.2}{\%}. Khi đó sai số phần trăm của $g$ tính từ mỗi chiều dài lớn gấp đôi, và nhỏ hơn khi khớp cả năm chiều dài. Chiều dài là nguồn sai số tiếp theo. Sai \qty{2}{mm} trên $L = \qty{30}{cm}$ dời chu kì dự đoán đi \qty{0.3}{\%}. Hãy đo tới đáy bi cuối cùng, vì mô hình tính cả sợi xích.

Sợi xích bi gần với mô hình, nhưng không trùng với nó. Sợi xích dài \qty{30}{cm} có chừng một trăm bi, nên mỗi bậc của nó nhỏ so với chiều dài của mọi mode thấp. Nó uốn gần như không có độ cứng, và không khí làm dao động tắt dần mà không đổi chu kì bao nhiêu. Dao động rộng thì không còn tuyến tính, và nó kéo dài chu kì như ở con lắc, nên hãy giữ đầu dưới trong phạm vi một phần mười $L$. Kẹp không được xê dịch. Một cái kẹp trên giá lỏng thêm vào dao động của chính nó và hạ cả hai tần số.

Mode thứ hai kiểm tra cả dạng chứ không chỉ một con số. Nút ở $0{,}19\,L$ đến từ hàm Bessel chứ không từ điều gì riêng của sợi xích, nên sợi xích dài hay ngắn đều đặt nó ở cùng một tỉ lệ. Mode 2 tắt nhanh hơn mode 1, và bàn tay lắc trộn thêm một phần mode 1. Vậy hãy đọc nút trong lúc còn lắc sợi xích, và đếm các dao động tự do ngay sau khi tay dừng.

::: check chk:stl-chain-lab
1. Một sợi xích dài \qty{50}{cm} lắc hai mươi lần trong $708$ khung hình ở 30 khung hình mỗi giây. Tìm $C$ và $g$.
2. Vì sao khối lượng trên mỗi mét của sợi xích không có mặt trong chu kì?
3. Nút của mode 2 nằm ở đâu trên sợi xích dài \qty{1.2}{m}?
:::
