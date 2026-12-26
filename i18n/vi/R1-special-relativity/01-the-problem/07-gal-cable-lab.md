---
title: "Thực hành: độ trễ của tín hiệu trong dây cáp"
source: content/R1-special-relativity/01-the-problem/07-gal-cable-lab.md
source_hash: "9e2f6488"
translator: agent
reviewed_by: ""
---

Ánh sáng trong chân không đi với tốc độ $c$. Tín hiệu trong dây cáp đi chậm hơn, vì dây cáp chứa đầy nhựa. Chậm hơn bao nhiêu, và một bo mạch giá vài đô la có đo được không? Trong bài thực hành này, một bo Raspberry Pi Pico gửi cùng một sườn xung vào hai dây cáp, một ngắn và một dài. Nó đếm thời gian giữa hai lần tới, và từ đó bạn tìm ra tốc độ của tín hiệu (@fig:gal-lab-setup).

::: figure fig:gal-lab-setup {fig=r1-01-lab-setup width=1}
Cách bố trí. Chân GP21 của bo Raspberry Pi Pico phát ra các sườn xung của bộ dao động vòng, chạy độc lập với tinh thể thạch anh. Mỗi sườn xung đi qua một điện trở \qty{50}{\ohm} vào một dây cáp đồng trục. Dây ngắn, dài \qty{1}{m}, kết thúc ở chân GP16, còn dây dài, dài \qty{50}{m}, ở chân GP17. Các vỏ bọc nối đất. Bo mạch đếm theo bước \qty{8}{ns} từ lúc tới GP16 đến lúc tới GP17.
:::

## Dây cáp phải cho kết quả gì

Dây cáp đồng trục là một sợi dây ở tâm nằm trong một ống lưới kim loại, với nhựa ở giữa. Sườn xung truyền đi như một sóng điện từ trong nhựa. Trong E1, Chương 13, sóng chậm lại còn một nửa tốc độ trong vật liệu có $4\varepsilon_0$ thay cho $\varepsilon_0$ (@fig:emw-fdtd). Vật liệu có hằng số điện môi $\kappa$ (E1, Chương 5) đặt $\kappa\varepsilon_0$ thay cho $\varepsilon_0$. Khi đó sóng đi với tốc độ

$$
u = \frac{1}{\sqrt{\mu_0\kappa\varepsilon_0}} = \frac{c}{\sqrt{\kappa}} .
$$ {#eq:gal-cable-speed}

Nhựa của dây cáp RG-58 là polyethylene, với $\kappa = 2{,}25$. Nhà sản xuất cho tỉ số $u/c$ là hệ số vận tốc của dây cáp.

::: example ex:gal-cable-delay (Độ trễ trong một dây cáp dài)
*Bài toán.* Một dây cáp RG-58 dài \qty{50}{m}, với chất điện môi polyethylene có $\kappa = 2{,}25$. Hãy tìm tốc độ của tín hiệu trong dây và thời gian tín hiệu đi hết dây. Đó là bao nhiêu lần đếm \qty{8}{ns}?

*Lời giải.* Theo @eq:gal-cable-speed, tốc độ là

$$
u = \frac{c}{\sqrt{2.25}} = \frac{c}{1.5} = \qty{2.00e8}{m/s} ,
$$

hệ số vận tốc 0,667. Độ trễ là

$$
t = \frac{\qty{50}{m}}{\qty{2.00e8}{m/s}} = \qty{250}{ns} ,
$$

tức là 31,3 lần đếm.

*Kiểm tra.* Ánh sáng trong chân không đi hết \qty{50}{m} trong \qty{167}{ns}. Dây cáp mất thời gian gấp 1,5 lần, đúng như thừa số $\sqrt{2{,}25}$.
:::

## Phép đo

::: lab lab:gal-cable (Độ trễ của tín hiệu trong dây cáp) {kind=home kit=maker}
*Dụng cụ.* Một bo Raspberry Pi Pico và một dây USB. Một cuộn cáp đồng trục RG-58 dài \qty{50}{m}, có đầu cắm BNC, và hai dây cáp ngắn \qty{1}{m}. Hai ổ cắm BNC, hai điện trở \qty{50}{\ohm}, một bảng mạch thử và các dây nối. Một máy tính.

*Các bước.*

1. Trải dây cáp dài phẳng trên sàn dọc theo tường. Đo chiều dài của nó bằng thước dây, hoặc đọc trên nhãn.
2. Cài đặt bo mạch để chân GP21 phát ra bộ dao động vòng, chia xuống khoảng \qty{10}{kHz}. Bộ dao động vòng là một vòng cổng logic bên trong chip. Nó không dùng tinh thể thạch anh, nên các sườn xung của nó rơi vào những thời điểm ngẫu nhiên của đồng hồ đếm.
3. Nối GP21 qua một điện trở \qty{50}{\ohm} tới lõi của dây ngắn, và qua điện trở kia tới lõi của dây dài. Nối đầu xa của dây ngắn tới GP16 và của dây dài tới GP17. Nối mọi vỏ bọc xuống đất. Điện trở ở đầu phát hấp thụ tiếng vọng, để mỗi sườn xung chỉ tới một lần.
4. Lập trình khối I/O khả trình để đọc GP16 và GP17 cùng lúc ở mọi chu kì của đồng hồ hệ thống, 125 triệu lần mỗi giây. Một máy trạng thái làm việc này chỉ với một lệnh lặp lại, và bộ điều khiển bộ nhớ của chip lưu các số đọc thành từng khối dài nửa mili giây. Sau mỗi khối, chương trình tìm các sườn xung trong đó. Với mỗi sườn xung, nó đếm số chu kì từ lúc GP16 lên mức cao tới lúc GP17 lên mức cao. Một lần đếm là \qty{8}{ns}.
5. Ghi các khối cho tới khi có số đếm của \num{10000} sườn xung. Mỗi đầu vào đi qua một bộ đồng bộ hai chu kì. Cả hai lần tới đều qua một bộ như vậy, nên hai độ trễ triệt tiêu trong hiệu.
6. Thay dây dài bằng dây ngắn thứ hai, và ghi lại. Hai dây giờ bằng nhau, và số đếm trung bình là điểm không của phép đo. Nó chứa những khác biệt nhỏ của các chân và các dây nối. Nó có thể hơi âm, khi GP17 thường lên mức cao trước.

::: safety
Bo mạch làm việc ở \qty{3.3}{V} từ USB, và bài thực hành không dùng nguồn nào khác. Đừng nối dây cáp với thiết bị dùng điện lưới hoặc với ăng-ten. Dây cáp dài nằm phẳng dọc theo tường và được cuộn lại sau bài thực hành. Một vòng dây vắt ngang phòng có thể làm người vấp ngã.
:::
:::

## Phân tích

Bo mạch chỉ đọc được những số đếm nguyên. Với một sườn xung khóa theo tinh thể thạch anh, mọi lần chạy sẽ cho cùng một số nguyên, và phần lẻ bị mất. Các sườn xung của bộ dao động vòng rơi vào những chỗ ngẫu nhiên bên trong một lần đếm. Vậy độ trễ 30,6 lần đếm cho 30 lần đếm trong bốn lần chạy trên mười và 31 lần đếm trong sáu lần. Khi đó trung bình là $30 \times 0{,}4 + 31 \times 0{,}6 = 30{,}6$ lần đếm. Nếu một tỉ lệ $p$ của các lần chạy cho 31, trung bình là $30 + p$. Vậy trung bình của nhiều lần chạy giữ được phần lẻ (@fig:gal-lab-counts).

::: figure fig:gal-lab-counts {fig=r1-01-lab-counts width=0.85}
Số đọc mô phỏng, không phải phép đo. Số đếm của \num{10000} sườn xung từ dây ngắn và dây dài, theo bước \qty{8}{ns}, sau khi trừ điểm không của bước 6. Mỗi lần chạy cho 30 hoặc 31 lần đếm. Tỉ lệ số lần 31 cho giá trị trung bình, 30,62 lần đếm, tức \qty{245.0}{ns}. Độ tản mát của từng lần chạy là nửa lần đếm, và trung bình của \num{10000} lần chạy có sai số 0,005 lần đếm, \qty{0.04}{ns}.
:::

::: example ex:gal-lab-speed (Tốc độ từ các số đếm)
*Bài toán.* Dây dài là \qty{50}{m} và dây ngắn \qty{1}{m}. Hiệu trung bình của các số đếm, sau khi trừ điểm không, là 30,62 lần đếm \qty{8}{ns}. Hãy tìm tốc độ của tín hiệu và hằng số điện môi của nhựa.

*Lời giải.* Tín hiệu mất $30{,}62 \times \qty{8}{ns} = \qty{245.0}{ns}$ cho \qty{49}{m} thêm vào. Tốc độ là

$$
u = \frac{\qty{49}{m}}{\qty{245.0}{ns}} = \qty{2.00e8}{m/s} = 0.667c .
$$

Theo @eq:gal-cable-speed, $\kappa = (c/u)^2 = 1{,}50^2 = 2{,}25$.

*Kiểm tra.* Đáp số là giá trị của polyethylene, như @ex:gal-cable-delay đã giả thiết. Chiều dài \qty{49}{m} biết tới \qty{5}{cm} giới hạn tốc độ ở mức một phần nghìn. Mức ấy lớn hơn nhiều so với sai số của các số đếm. Trong một lần đo thật, dây cáp dài còn làm sườn xung thoải đi, và GP17 lên mức cao hơi muộn. Độ trễ thêm vài nanô giây như vậy làm tốc độ tìm được thấp hơn thực tế khoảng một phần trăm.
:::

@fig:gal-lab-speed đặt kết quả cạnh các loại dây cáp khác. Dây cáp có nhựa polyethylene xốp chứa nhiều không khí hơn, $\kappa$ thấp hơn và tốc độ cao hơn. Trong mỗi loại, tín hiệu chậm hơn $c$, và @eq:gal-cable-speed cho tốc độ từ loại nhựa. Tín hiệu đi với tốc độ $0{,}667c$ là một sóng trong vật chất. Nó không vi phạm quy tắc rằng không gì vượt được ánh sáng trong chân không. @sec:gal-misconceptions quay lại điểm này.

::: figure fig:gal-lab-speed {fig=r1-01-lab-speed width=0.85 interactive=gal-cable}
Hệ số vận tốc $u/c$ theo hằng số điện môi của nhựa. Đường cong là @eq:gal-cable-speed, $1/\sqrt{\kappa}$. Hình vuông là kết quả mô phỏng của bài thực hành cho RG-58, 0,667 ở $\kappa = 2{,}25$. Các vòng tròn trên đường cong đánh dấu không khí, polyethylene xốp (khoảng 1,5) và PTFE (2,1). Trong hình động, hãy đặt chiều dài và hệ số vận tốc của dây cáp, rồi đọc độ trễ và số đếm.
:::

::: check chk:gal-cable-lab
1. Vì sao bài thực hành so sánh một dây dài với một dây ngắn, chứ không đo một dây từ chân phát?
2. Độ trễ 30,25 lần đếm. Bao nhiêu phần các lần chạy cho 31 lần đếm?
3. Một dây cáp xốp có hệ số vận tốc 0,80. Hãy tìm độ trễ trong \qty{50}{m} của nó, và hằng số điện môi của nó.
:::
