---
title: "Thí nghiệm: ánh nắng trên một lon đen"
source: content/B2-energy-and-environmental-physics/02-the-earths-energy-balance/06-ebl-can-lab.md
source_hash: "05d54b3e"
translator: agent
reviewed_by: ""
---

Cho tới giờ, ánh nắng trong chương này đều đến từ các bức xạ kế ngoài vũ trụ. Trong thí nghiệm này, bạn đo nó ở mặt đất, với hai lon nước sơn đen và hai nhiệt kế. Một lon đặt ngoài nắng, một lon trong bóng râm. Hiệu tốc độ nóng lên của hai lon cho công suất của ánh nắng trực tiếp. Các lượt đo ở nhiều giờ trong một ngày cho thấy khí quyển lấy đi bao nhiêu phần ánh nắng, và dẫn ngược về thông lượng ở đỉnh khí quyển.

::: lab lab:ebl-black-can (Ánh nắng trên một lon đen) {kind=home kit=maker}
*Mục tiêu.* Tìm thông lượng ánh nắng trực tiếp ở mặt đất từ sự nóng lên của một lon nước sơn đen đặt ngoài nắng. Lặp lại ở năm độ cao của Mặt Trời, rồi ngoại suy thông lượng tới một đường đi không có không khí.

*Dụng cụ.* Hai vỏ lon nước ngọt $\qty{330}{mL}$, sơn đen mờ. Một ca đong, và nước máy. Hai đầu dò DS18B20 chống nước nối với một Arduino hoặc ESP32, như trong các thí nghiệm của T1, cùng máy tính xách tay hoặc điện thoại để ghi số liệu. Băng dính và một cục đất sét dẻo. Hai khối xốp rộng khoảng $\qty{10}{cm}$. Một tấm bìa để tạo bóng râm, một thước kẻ $\qty{30}{cm}$, một ê ke và một thước dây dài ít nhất $\qty{1}{m}$.

::: safety
Không bao giờ nhìn vào Mặt Trời, kể cả qua điện thoại hay máy ảnh; hãy đọc độ cao của nó từ một cái bóng. Sơn lon ở ngoài trời, có người lớn đi cùng, và để khô một ngày. Đội mũ, uống nước, và chờ trong bóng râm giữa các lượt đo. Nắng trưa làm bỏng da rất nhanh. Giữ bo mạch, dây cáp và máy tính khô ráo và tránh nắng, và cấp điện cho bo mạch bằng pin dự phòng hoặc máy tính xách tay, không bao giờ dùng điện lưới ở ngoài trời.
:::

*Cách làm.* @fig:ebl-lab-kit cho thấy cách bố trí.

1. *Hai lon.* Để một ca nước trong bóng râm. Trước mỗi lượt đo, rót từ ca đó vào mỗi lon $\qty{330}{mL}$, để mỗi lon chứa $\qty{0.330}{kg}$ và hai lon bắt đầu ở cùng một nhiệt độ. Đẩy một đầu dò qua miệng lon cho tới khi đầu của nó nằm giữa khối nước. Bịt kín miệng lon quanh dây cáp bằng đất sét dẻo và băng dính. Trước khi ra ngoài, cầm nằm ngang từng lon phía trên bồn rửa trong một phút để thử xem chỗ bịt có rò không.
2. *Chỗ đặt.* Đặt nằm mỗi lon trên một khối xốp, trên bãi đất trống xa các bức tường. Xoay lon sao cho miệng lon nằm ở phía trên của nắp. Dựng tấm bìa sao cho bóng của nó phủ lon thứ hai và khối xốp của lon đó.
3. *Góc.* Dựng thước thẳng đứng trên mặt đất phẳng nhờ ê ke, và đo bóng của nó bằng thước dây. Lúc 7:00 bóng dài gần một mét. Độ cao $e$ của Mặt Trời trên đường chân trời suy ra từ $\tan e = \qty{30}{cm}/\text{bóng}$.
4. *Hướng lon.* Xoay lon ngoài nắng sao cho trục của nó vuông góc với bóng của thước. Khi đó Mặt Trời nhìn thấy lon như một hình chữ nhật có kích thước đường kính nhân chiều dài, $d \times h$, ở mọi độ cao.
5. *Lượt đo.* Ghi cả hai đầu dò mỗi 10 s trong 15 phút. Mỗi phút lắc nhẹ mỗi lon một lần để khuấy nước. Cuối lượt, đo lại bóng của thước, và lấy trung bình của hai độ cao.
6. *Cả ngày.* Sau một lượt đo, lon ngoài nắng nóng hơn lúc đầu khoảng $\qty{4.5}{K}$, và bóng râm phải mất hơn một giờ mới làm nó nguội lại. Vì vậy hãy đổ hết nước ở cả hai lon và rót lại từ ca trước mỗi lượt đo. Lặp lại các bước 1 tới 5 ở năm thời điểm trong một ngày quang đãng, chẳng hạn lúc 7:00, 8:00, 9:00, 10:00 và 12:00 theo giờ Mặt Trời.

::: figure fig:ebl-lab-kit {fig=b2-02-lab-kit width=0.95}
Cách bố trí của @lab:ebl-black-can, vẽ đúng tỉ lệ. Hai lon đen $\qty{330}{mL}$, đường kính $\qty{66}{mm}$ và dài $\qty{115}{mm}$, nằm trên các khối xốp, mỗi lon có một đầu dò. Ta nhìn hai lon từ một đầu, trục của chúng vuông góc với trang giấy. Tấm bìa che bóng cho lon bên phải. Một thước $\qty{30}{cm}$ đổ bóng cho biết độ cao $e$ của Mặt Trời. Các tia sáng được vẽ cho $e = \qty{45}{°}$.
:::

*Phân tích.* Trong mấy phút đầu, mỗi lon ở nhiệt độ của không khí, nên không lon nào mất nhiều nhiệt. Cả hai đều nhận ánh sáng của bầu trời. Chỉ lon ngoài nắng nhận thêm ánh nắng trực tiếp, trên diện tích $A = d \times h$. Với khối lượng nước $m$, nhiệt dung riêng $c$ của nó và hệ số hấp thụ $a$ của lớp sơn, hiệu của hai tốc độ nóng lên $r$ cho thông lượng của ánh nắng trực tiếp:
$$ S = \frac{m c\,(r_\text{sun} - r_\text{shade})}{a A} . $$ {#eq:ebl-can}
Tìm mỗi tốc độ là độ dốc của đường thẳng đi qua các số đọc trong năm phút đầu. Về sau lon ngoài nắng nóng hơn không khí và mất nhiều nhiệt hơn, nên đường cong của nó uốn xuống.

Ở đây $A = \qty{0.066}{m} \times \qty{0.115}{m} = \qty{7.59e-3}{m^2}$ và $m c = \qty{0.330}{kg} \times \qty{4180}{J/(kg K)} = \qty{1379}{J/K}$. Lấy $a = 0{,}95$ cho sơn đen mờ, một giá trị mô hình.

*Bộ số liệu mẫu.* Các số liệu dưới đây là mô phỏng, không phải đo thật. Chúng lấy từ một mô hình của một ngày quang đãng ở Hà Nội vào 15 tháng 4, khi Mặt Trời lên cao $\qty{78.5}{°}$ lúc giữa trưa. Hãy dùng chúng để thử cách phân tích của bạn trước khi tự lấy số liệu. Lượt đo buổi trưa cho các số đọc sau, mỗi phút một lần.

| Thời gian (phút) | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Nắng (°C) | 30,00 | 30,31 | 30,69 | 31,00 | 31,31 | 31,62 | 31,94 | 32,25 |
| Râm (°C) | 30,00 | 30,06 | 30,06 | 30,12 | 30,12 | 30,19 | 30,19 | 30,25 |

| Thời gian (phút) | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Nắng (°C) | 32,50 | 32,81 | 33,12 | 33,38 | 33,69 | 33,94 | 34,25 | 34,50 |
| Râm (°C) | 30,25 | 30,31 | 30,31 | 30,38 | 30,38 | 30,44 | 30,44 | 30,50 |

Các số đọc thay đổi theo từng bậc $\qty{0.0625}{K}$, độ phân giải của đầu dò, được làm tròn tới hai chữ số thập phân. @fig:ebl-lab-curves vẽ mọi số đọc của lượt đo. Đường thẳng qua sáu số đọc đầu của lon ngoài nắng có độ dốc $\qty{0.326}{K/min}$, còn của lon trong bóng râm là $\qty{0.034}{K/min}$. Theo @eq:ebl-can,
$$ S = \frac{\qty{1379}{J/K} \times (\qty{0.326}{K/min} - \qty{0.034}{K/min})}{\qty{60}{s/min} \times 0.95 \times \qty{7.59e-3}{m^2}} = \qty{931}{W/m^2} . $$
Con số đó bằng 68 phần trăm của $\qty{1361}{W/m^2}$ ở đỉnh khí quyển.

::: figure fig:ebl-lab-curves {fig=b2-02-lab-curves width=0.9}
Các số đọc mô phỏng của lượt đo buổi trưa trong @lab:ebl-black-can, mỗi 10 s trong 15 phút. Các chấm phía trên là lon ngoài nắng, các chấm phía dưới là lon trong bóng râm. Các đường thẳng được khớp với năm phút đầu rồi kéo dài, với độ dốc $\qty{0.326}{K/min}$ và $\qty{0.034}{K/min}$. Các số đọc là mô phỏng, không phải đo thật.
:::

Các lượt đo khác cho bảng dưới đây. Khối lượng không khí $m_\text{air} = 1/\sin e$ là độ dài đường đi của ánh nắng qua khí quyển, tính theo đơn vị là đường đi khi Mặt Trời ở thiên đỉnh.

| Giờ Mặt Trời | 7:00 | 8:00 | 9:00 | 10:00 | 12:00 |
| --- | --- | --- | --- | --- | --- |
| Bóng của thước (cm) | 96,2 | 49,3 | 29,7 | 18,1 | 6,1 |
| Độ cao Mặt Trời $e$ | $\qty{17.3}{°}$ | $\qty{31.3}{°}$ | $\qty{45.3}{°}$ | $\qty{58.9}{°}$ | $\qty{78.5}{°}$ |
| Khối lượng không khí $m_\text{air}$ | 3,36 | 1,92 | 1,41 | 1,17 | 1,02 |
| $r_\text{sun}$ (K/min) | 0,164 | 0,241 | 0,284 | 0,304 | 0,326 |
| $r_\text{shade}$ (K/min) | 0,032 | 0,034 | 0,039 | 0,034 | 0,034 |
| $S$ ($\mathrm{W/m^2}$) | 421 | 660 | 781 | 861 | 931 |

: Năm lượt đo mô phỏng của @lab:ebl-black-can. Thông lượng $S$ tính theo @eq:ebl-can. {#tbl:ebl-lab-runs}

*Mô hình.* Nếu mỗi khối lượng không khí cho đi qua cùng một tỉ phần $k$ của ánh nắng, thì $S = S_\text{top}\,k^{m_\text{air}}$, và $\ln S$ giảm theo đường thẳng khi khối lượng không khí tăng. @fig:ebl-lab-angle vẽ $S$ trên thang logarit theo $m_\text{air}$. Đường thẳng qua năm lượt đo gặp $m_\text{air} = 0$, tức đường đi không có không khí, tại $S_\text{top} = \qty{1270}{W/m^2}$, với $k = 0{,}72$. Giá trị đó thấp hơn 7 phần trăm so với $\qty{1361}{W/m^2}$ của các vệ tinh. Các nhà thiên văn gọi phương pháp này là đồ thị Langley.

::: figure fig:ebl-lab-angle {fig=b2-02-lab-angle width=0.9}
Thông lượng ánh nắng trực tiếp từ năm lượt đo mô phỏng của @lab:ebl-black-can theo khối lượng không khí, trên thang logarit. Đường thẳng qua các lượt đo, kéo dài tới lúc không còn không khí, gặp $\qty{1270}{W/m^2}$. Đường nét đứt đánh dấu $\qty{1361}{W/m^2}$ đo từ vũ trụ. Các số đọc là mô phỏng, không phải đo thật.
:::

Chiếc lon đo được ít hơn các vệ tinh vì nhiều lí do. Nó mất một chút nhiệt ngay cả trong mấy phút đầu, nên mỗi tốc độ đều ra thấp. Hệ số hấp thụ của lớp sơn chỉ là phỏng đoán. Lớp nhôm mỏng của lon, khoảng $\qty{13}{g}$, cũng cần nhiệt, làm $m c$ tăng thêm khoảng 1 phần trăm. Các bậc $\qty{0.0625}{K}$ ảnh hưởng nhiều nhất lúc 7:00, khi lon nóng lên chưa tới một kelvin trong năm phút. Và một ngày thật không giống nhau lúc 7:00 và lúc giữa trưa: sương mù và hơi nước thay đổi suốt buổi sáng.

*Câu hỏi.* Tìm thông lượng lúc giữa trưa từ các lượt đo của chính bạn, và so sánh với bộ số liệu mẫu. Tìm $S_\text{top}$ và $k$ từ năm lượt đo của bạn. Tìm xem $S_\text{top}$ thay đổi bao nhiêu nếu bỏ lượt đo lúc 7:00. Lặp lại lượt đo buổi trưa vào một ngày có sương mù, và so sánh $k$.
:::

Thí nghiệm cho hai con số mà phần bài tập sẽ dùng. Vào ngày quang đãng của mô hình, ánh nắng trực tiếp lúc giữa trưa là $\qty{931}{W/m^2}$, và mỗi khối lượng không khí cho đi qua 72 phần trăm của nó.
