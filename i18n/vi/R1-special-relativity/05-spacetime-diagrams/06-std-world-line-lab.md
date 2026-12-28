---
title: "Thực hành: đường vũ trụ của bạn"
source: content/R1-special-relativity/05-spacetime-diagrams/06-std-world-line-lab.md
source_hash: "28eb76d2"
translator: agent
reviewed_by: ""
---

Mọi vật đều có một đường vũ trụ, và bạn cũng vậy. Trong bài thực hành này, một chiếc điện thoại ghi lại vị trí của bạn trong một lần đi bộ, mỗi giây một lần. Bạn vẽ bản ghi đó thành một đường vũ trụ, trước hết theo các đơn vị của đời thường, sau đó theo các đơn vị của thuyết tương đối, với thời gian tính bằng giây ánh sáng. Hình vẽ thứ hai cho thấy mọi đường vũ trụ của đời thường gần thẳng đứng tới mức nào, và vì sao thứ tự của các sự kiện từng có vẻ tuyệt đối suốt một thời gian dài như thế.

::: lab lab:std-walk (Đường vũ trụ của bạn) {kind=home kit=phone}
*Dụng cụ.* Một điện thoại có ứng dụng miễn phí phyphox với thí nghiệm "Location (GPS)". Một lối đi thẳng dài 200 tới \qty{400}{m} trong công viên hoặc sân rộng, nhìn thoáng lên bầu trời. Một máy tính có Python hoặc một bảng tính.

*Các bước.*

1. Đánh dấu điểm đầu của lối đi, và chọn một mốc gần đầu kia, chẳng hạn một cái cây hay một chiếc ghế đá.
2. Mở "Location (GPS)" trong phyphox tại điểm đầu, và chờ cho tới khi độ chính xác mà nó hiển thị còn khoảng \qty{5}{m} hoặc không tốt lên nữa. Độ chính xác tốt dần lên trong phút đầu tiên.
3. Bắt đầu ghi. Đứng yên \qty{30}{s}. Đi đều tới mốc ở đầu kia, đứng đó \qty{60}{s}, rồi đi về nhanh hơn. Đứng yên ở điểm đầu \qty{30}{s}, rồi dừng ghi.
4. Xuất dữ liệu thành một tệp CSV. Mỗi dòng chứa thời gian tính bằng giây, vĩ độ và kinh độ tính bằng độ, độ cao, tốc độ và độ chính xác.
5. Đổi mỗi điểm định vị thành số mét tính từ điểm đầu. Với bán kính Trái Đất $R = \qty{6.371e6}{m}$, một điểm định vị nằm cách điểm đầu $R\,\Delta\varphi$ về phía bắc và $R\cos\varphi\,\Delta\lambda$ về phía đông, với vĩ độ $\varphi$ và kinh độ $\lambda$ tính bằng radian. Lấy $x$ là khoảng cách dọc theo đường thẳng từ điểm đầu tới mốc ở đầu kia.
6. Vẽ $x$ theo phương ngang và $t$ theo phương đứng, mỗi điểm định vị là một chấm. Đó là đường vũ trụ của bạn, tính bằng mét và giây. Khớp một đường thẳng với mỗi chặng đi, và tìm tốc độ của bạn trên chặng đó bằng $\Delta x/\Delta t$.
7. Tìm góc $\theta$ mà đường vũ trụ của bạn nghiêng trên một giản đồ không thời gian có cả hai trục tính bằng mét, theo @eq:std-tilt. So sánh tốc độ của bạn trên mỗi chặng với cột tốc độ của bản ghi.

::: safety
Đi trên lối đi trong công viên hoặc sân rộng, không bao giờ đi trên đường xe chạy hay làn xe đạp. Hãy nhìn đường đi, đừng nhìn điện thoại; điện thoại vẫn ghi khi nằm trong túi.
:::
:::

## Đường vũ trụ theo hai đơn vị

@fig:std-walk cho thấy một bản ghi mô phỏng. Đường vũ trụ của nó giống các đường vũ trụ của @sec:std-world-lines: thẳng đứng khi người đi đứng yên, nghiêng khi người đi di chuyển, và nghiêng về phía kia trên đường về. Mỗi chặng đi lên một khoảng $\Delta t$ trong khi dịch ngang một khoảng $\Delta x$, và tốc độ của nó là $\Delta x/\Delta t$. Các điểm định vị tản ra vài mét quanh các đường thẳng; đó là sai số của vị trí xác định từ vệ tinh.

::: figure fig:std-walk {fig=r1-05-walk width=1}
Số liệu mô phỏng, không phải số đo. (a) Bản ghi của một lần đi bộ thể hiện thành một đường vũ trụ, với $x$ theo phương ngang tính bằng mét và $t$ theo phương đứng tính bằng giây, cứ năm điểm định vị lấy một chấm. Người đi đứng yên \qty{30}{s}, đi ra \qty{280}{m} với tốc độ \qty{1.40}{m/s}, đứng yên \qty{60}{s}, rồi đi về với tốc độ \qty{1.60}{m/s}. Các đường thẳng khớp với hai chặng. (b) Góc nghiêng của đường vũ trụ trên một giản đồ không thời gian có cả hai trục tính bằng mét, tính từ tốc độ của mỗi điểm định vị, theo nanôradian. Góc này bằng 4,7 nrad trên đường đi và $-5{,}3$ nrad trên đường về.
:::

Bây giờ hãy vẽ lại bản ghi với $ct$ theo phương đứng thay cho $t$. Một giây trở thành \qty{3.0e8}{m}.

::: example ex:std-walk-lean (Độ nghiêng của một lần đi bộ)
*Bài toán.* Trên đường đi, người đi bộ của @fig:std-walk đi được \qty{280}{m} trong \qty{200}{s}. (a) Trên một giản đồ không thời gian tính bằng mét, đường vũ trụ của chặng này nghiêng một góc bao nhiêu? (b) Giản đồ được vẽ cao \qty{20}{cm} cho chặng này. Đường vũ trụ dịch sang ngang bao xa? (c) Tìm khoảng thời gian giữa hai đầu của chặng theo @eq:std-interval-time, và hiệu của nó so với \qty{200}{s}.

*Lời giải.* (a) Tốc độ là $280/200 = \qty{1.40}{m/s}$, nên theo @eq:std-tilt

$$
\theta = \beta = \frac{1.40}{2.998 \times 10^8} = 4.67 \times 10^{-9} \text{ rad} .
$$

(b) Chặng đi lên $ct = 2{,}998 \times 10^8 \times 200 = \qty{6.00e10}{m}$, bằng 0,4 khoảng cách từ Trái Đất tới Mặt Trời. Nó dịch ngang \qty{280}{m}. Trên một tờ giấy cao \qty{20}{cm}, độ dịch ngang là $0{,}20 \times 280/(6{,}00 \times 10^{10}) = \qty{9.3e-10}{m}$, chừng mười lần bề rộng của một nguyên tử.

(c) Với $\beta$ nhỏ, $\sqrt{1 - \beta^2} = 1 - \beta^2/2$ với độ gần đúng tốt. Vậy

$$
\frac{s}{c} = \Delta t\,\sqrt{1 - \beta^2} = \Delta t - \Delta t\,\frac{\beta^2}{2} , \qquad \Delta t\,\frac{\beta^2}{2} = 200 \times \frac{(4.67 \times 10^{-9})^2}{2} = \qty{2.2e-15}{s} .
$$

Một đồng hồ mang theo trên chặng này chỉ ít hơn \qty{200}{s} một lượng \qty{2.2}{fs}.

*Kiểm tra.* Chặng này là một cặp kiểu thời gian với khoảng dư rất lớn: $c\,\Delta t = \qty{6.00e10}{m}$ so với $\Delta x = \qty{280}{m}$. Không điện thoại nào cho thấy được hiệu số ở (c). Đồng hồ của nó đếm tới mili giây.
:::

Độ nghiêng của mọi lần đi bộ, lái xe hay bay chỉ từ vài nanôradian tới một micrôradian. Vậy trên một giản đồ không thời gian tính bằng mét, mọi đường vũ trụ của đời thường đều thẳng đứng, và mọi cặp sự kiện trên đó đều thuộc kiểu thời gian với khoảng dư khổng lồ.

Giản đồ cũng cho thấy vì sao thứ tự của các sự kiện từng có vẻ tuyệt đối. Mốc ở đầu kia của lối đi cách điểm đầu \qty{280}{m}. Ánh sáng đi quãng đó trong \qty{0.93}{\micro s}. Trong các sự kiện tại mốc đầu kia, chỉ những sự kiện cách một sự kiện ở điểm đầu không quá \qty{0.93}{\micro s} mới nằm trong nơi khác của nó. Chỉ với những sự kiện ấy thứ tự mới có thể phụ thuộc vào hệ quy chiếu. Điện thoại ghi thời điểm của mỗi điểm định vị chính xác tới mili giây, thô hơn cả nghìn lần. Trên quy mô một công viên, mọi cặp sự kiện mà điện thoại xếp được thứ tự đều thuộc kiểu thời gian, và mọi hệ quy chiếu đều công nhận cùng một thứ tự cho chúng.

::: check chk:std-walk-lab
1. Một người đạp xe với tốc độ \qty{8}{m/s}. Trên một giản đồ tính bằng mét, đường vũ trụ nghiêng một góc bao nhiêu?
2. Vì sao đường vũ trụ của bản ghi vẫn thẳng đứng khi người đi đứng ở mốc đầu kia?
3. Hai người bạn đứng cách nhau \qty{3}{km} và vỗ tay cùng một lúc theo điện thoại của họ, chính xác tới mili giây. Cặp tiếng vỗ tay thuộc kiểu thời gian, kiểu ánh sáng hay kiểu không gian, hay điện thoại không phân biệt được?
:::
