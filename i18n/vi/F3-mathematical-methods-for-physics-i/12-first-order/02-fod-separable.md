---
title: Phương trình tách biến
source: content/F3-mathematical-methods-for-physics-i/12-first-order/02-fod-separable.md
source_hash: "a8f2ca49"
translator: agent
reviewed_by: ""
---

Định luật làm nguội có nhiệt độ ở vế phải và thời gian ở vế trái, và hai thứ có thể tách khỏi nhau. Các phương trình loại này là *tách biến*, và chúng được giải bằng hai tích phân. Phần này giải ba phương trình như vậy: sự làm nguội của cốc cà phê, sự phân rã của radon và sự giảm của áp suất không khí theo độ cao.

## Tách biến

Một phương trình là tách biến nếu vế phải của nó là tích của một hàm của $t$ và một hàm của $y$:
$$ \frac{\mathrm{d}y}{\mathrm{d}t} = g(t)\,h(y) . $$
Ở nơi $h(y) \ne 0$, chia cho $h(y)$ và lấy tích phân cả hai vế theo $t$. Ở vế trái, phép đổi biến @eq:itg-substitution biến $\int y'(t)\,\mathrm{d}t/h(y)$ thành một tích phân theo $y$:
$$ \int \frac{\mathrm{d}y}{h(y)} = \int g(t)\,\mathrm{d}t + C . $$ {#eq:fod-separation}
Hai tích phân cho một phương trình giữa $y$ và $t$ với một hằng số, và giá trị ban đầu xác định hằng số đó. Phép chia cần một điều kiện: mỗi không điểm của $h$, một giá trị $y_\ast$ với $h(y_\ast) = 0$, là một nghiệm hằng $y = y_\ast$ mà phép chia làm mất, và nó phải được thêm vào bằng tay.

## Sự làm nguội

Với @eq:fod-cooling, $g = -1/\tau$ và $h = T - T_\mathrm{a}$, với không điểm $T = T_\mathrm{a}$, nhiệt độ phòng. Ngoài không điểm đó, @eq:fod-separation cho
$$ \int \frac{\mathrm{d}T}{T - T_\mathrm{a}} = -\int \frac{\mathrm{d}t}{\tau} , \qquad \ln\lvert T - T_\mathrm{a} \rvert = -\frac{t}{\tau} + C . $$
Lấy hàm mũ của cả hai vế, và xác định hằng số bằng $T(0) = T_0$:
$$ T(t) = T_\mathrm{a} + (T_0 - T_\mathrm{a})\,e^{-t/\tau} . $$ {#eq:fod-cooling-solution}
Phần nhiệt độ vượt trên nhiệt độ phòng giảm theo cùng một thừa số $e^{-1}$ trong mỗi khoảng thời gian $\tau$; sự tiến tới một giá trị ổn định theo một hàm mũ như vậy là **hồi phục hàm mũ**. Công thức cũng đúng cho một đồ uống lạnh, với $T_0 < T_\mathrm{a}$, và với $T_0 = T_\mathrm{a}$ nó cho đường nhiệt độ phòng, nên nó bao gồm cả nghiệm hằng. Theo tính duy nhất của @sec:fod-rates, nó là nghiệm duy nhất có $T(0) = T_0$.

Hằng số thời gian có thể đọc từ đường cong theo hai cách (@fig:fod-time-constant). Tiếp tuyến lúc đầu, với độ dốc $-(T_0 - T_\mathrm{a})/\tau$, tới nhiệt độ phòng tại $t = \tau$: nếu cốc giữ tốc độ ban đầu của nó, nó sẽ ở nhiệt độ phòng sau một hằng số thời gian. Chính đường cong ở $T_\mathrm{a} + 0{,}368\,(T_0 - T_\mathrm{a})$ tại $t = \tau$, đã mất 63,2 phần trăm phần nhiệt độ vượt, và còn 13,5 phần trăm sau $2\tau$, 5,0 phần trăm sau $3\tau$ và 0,7 phần trăm sau $5\tau$. Theo định luật nó không bao giờ tới nhiệt độ phòng, nhưng sau $5\tau$ không nhiệt kế nhà bếp nào có thể nhận ra sự khác biệt.

::: figure fig:fod-time-constant {fig=f3-12-time-constant width=0.8}
Cà phê của @ex:fod-coffee, $T = 20 + 60\,e^{-t/\tau}$ theo \unit{°C} với $\tau = \qty{24.66}{min}$, và nhiệt độ phòng (nét đứt). Tiếp tuyến lúc đầu (nét đứt) tới nhiệt độ phòng tại $t = \tau$. Tại $\tau$, $2\tau$ và $3\tau$ (các chấm) phần nhiệt độ vượt trên nhiệt độ phòng là 36,8, 13,5 và 5,0 phần trăm của \qty{60}{°C} lúc đầu.
:::

::: example ex:fod-coffee (Khi nào cà phê ở 40 độ?)
Cốc cà phê của phần mở đầu ở \qty{80}{°C} lúc đầu và \qty{60}{°C} sau mười phút, trong một căn phòng ở \qty{20}{°C}. Tìm hằng số thời gian của nó, thời điểm nó ở \qty{40}{°C}, và tốc độ nguội của nó lúc đầu và tại \qty{40}{°C}.

*Ước lượng.* Phần nhiệt độ vượt giảm từ \qty{60}{°C} xuống \qty{40}{°C}, theo thừa số $2/3$, trong mười phút. Để tới \qty{40}{°C}, phần vượt phải giảm xuống \qty{20}{°C}, theo thừa số $1/3$. Hai bước mười phút cho $(2/3)^2 = 0{,}44$, ba bước cho $0{,}30$; vậy câu trả lời ít hơn ba mươi phút một chút.

*Hằng số thời gian.* Theo @eq:fod-cooling-solution, $40 = 60\,e^{-(\qty{10}{min})/\tau}$, nên $\tau = \qty{10}{min}/\ln(60/40) = \qty{10}{min}/0{,}405465 = \qty{24.663}{min}$.

*Thời điểm.* Phần vượt là \qty{20}{°C} khi $e^{-t/\tau} = 1/3$, tại $t = \tau\ln 3 = \qty{24.663}{min} \times 1{,}098612 = \qty{27.095}{min}$.

*Tốc độ.* Lúc đầu tốc độ là $-60/\tau = \qty{-2.4328}{°C/min}$; tại \qty{40}{°C} nó là $-20/\tau = \qty{-0.8109}{°C/min}$, bằng một phần ba tốc độ lúc đầu.

*Kiểm tra.* Cứ mỗi mười phút nhân phần vượt với $2/3$: \qty{46.67}{°C} ở phút thứ hai mươi và \qty{37.78}{°C} ở phút thứ ba mươi. Giá trị \qty{40}{°C} nằm giữa hai số đó, gần phút thứ ba mươi hơn, như thời điểm \qty{27.1}{min} cho thấy. Câu trả lời cho câu hỏi của @fig:fod-predict là ở phút thứ hai mươi cà phê vẫn trên \qty{40}{°C}, và nó không bao giờ tới nhiệt độ phòng. Chỉ có tỉ số của các phần vượt tham gia, nên hằng số thời gian không cần khối lượng hay vật liệu của cốc.
:::

## Phân rã và chu kì bán rã

Một mẫu phóng xạ có $N$ hạt nhân, mỗi hạt nhân phân rã với cùng một xác suất $\lambda\,\mathrm{d}t$ trong một khoảng thời gian ngắn $\mathrm{d}t$, mất $\lambda N\,\mathrm{d}t$ hạt nhân. Vậy $\mathrm{d}N/\mathrm{d}t = -\lambda N$, định luật làm nguội với $T_\mathrm{a} = 0$, và
$$ N(t) = N_0\,e^{-\lambda t} = N_0\,e^{-t/\tau} , \qquad \tau = \frac{1}{\lambda} . $$ {#eq:fod-decay}
Quy tắc đúng nếu các hạt nhân phân rã độc lập và số hạt nhân lớn, để số đếm ngẫu nhiên đi theo giá trị trung bình của nó. Thời gian trong đó một nửa số hạt nhân phân rã là *chu kì bán rã* $t_{1/2}$: từ $e^{-t_{1/2}/\tau} = 1/2$,
$$ t_{1/2} = \tau\ln 2 = 0.693147\,\tau . $$ {#eq:fod-half-life}
Chu kì bán rã không phụ thuộc vào $N_0$ hay vào thời điểm bạn bắt đầu bấm giờ: trong mỗi chu kì bán rã, phần còn lại giảm một nửa (@fig:fod-decay). Độ phóng xạ, số phân rã trong mỗi giây, là $\lambda N$, nên nó giảm theo cùng một cách. Hằng số thời gian $\tau$ cũng là thời gian sống trung bình của một hạt nhân, như @ex:itg-mean-life đã tìm ra.

::: figure fig:fod-decay {fig=f3-12-decay width=0.8}
Phần radon-222 còn lại sau thời gian $t$, với chu kì bán rã \qty{3.8232}{d}. Các bậc chấm đánh dấu một, hai, ba và bốn chu kì bán rã, tại đó phần còn lại là $1/2$, $1/4$, $1/8$ và $1/16$. Chấm tròn đánh dấu phần còn lại $0{,}163$ sau mười ngày của @ex:fod-radon.
:::

::: example ex:fod-radon (Radon trong một bình kín)
Radon-222 có chu kì bán rã \qty{3.8232}{d} [@chiste2010]. Một bình không khí lấy từ một tầng hầm chứa radon với độ phóng xạ \qty{200}{Bq/m^3} khi nó được đóng kín. Tìm hằng số thời gian, hằng số phân rã theo giây và độ phóng xạ sau mười ngày.

*Ước lượng.* Mười ngày là khoảng hai chu kì bán rã rưỡi, và $2^{-2{,}5} = 0{,}18$, nên còn lại khoảng \qty{35}{Bq/m^3}.

*Các hằng số.* Theo @eq:fod-half-life, $\tau = \qty{3.8232}{d}/0{,}693147 = \qty{5.5157}{d}$, và $\lambda = 1/\tau = \qty{0.18130}{d^{-1}}$. Một ngày có \qty{86400}{s}, nên $\lambda = \qty{2.0984e-6}{s^{-1}}$.

*Độ phóng xạ.* Sau mười ngày, $e^{-\qty{10}{d}/\tau} = e^{-1{,}81300} = 0{,}16316$, nên độ phóng xạ là $\qty{200}{Bq/m^3} \times 0{,}16316 = \qty{32.63}{Bq/m^3}$.

*Kiểm tra.* Mười ngày là $10/3{,}8232 = 2{,}6156$ chu kì bán rã, và $2^{-2{,}6156} = 0{,}16316$, như nhau. Sau ba mươi ngày phần còn lại là $0{,}0043$: một mẫu radon phải được đếm trong vài ngày, không phải vài tháng.
:::

## Áp suất của không khí

Không khí ở độ cao $z$ mang trọng lượng của không khí phía trên nó. Một lớp mỏng có bề dày $\mathrm{d}z$ và khối lượng riêng $\rho$ nặng $\rho g\,\mathrm{d}z$ trên mỗi mét vuông, nên áp suất giảm qua lớp đó một lượng bằng chừng ấy: $\mathrm{d}p/\mathrm{d}z = -\rho g$. Với một khí lí tưởng có khối lượng mol $M$, $\rho = pM/(RT)$, và
$$ \frac{\mathrm{d}p}{\mathrm{d}z} = -\frac{Mg}{RT}\,p . $$
Nếu không khí có một nhiệt độ $T$ chung ở mọi độ cao, đây sẽ là định luật phân rã theo độ cao, với nghiệm
$$ p(z) = p_0\,e^{-z/H} , $$ {#eq:fod-barometric}
$$ H = \frac{RT}{Mg} . $$ {#eq:fod-scale-height}
*Độ cao thang* $H$ là độ cao trong đó áp suất giảm theo thừa số $e$. Với $R = \const{R}$, $g = \const{g_n}$, $M = \qty{0.0289644}{kg/mol}$ cho không khí khô và $T = \qty{288.15}{K}$, nó bằng \qty{8.4347}{km}. Công thức đẳng nhiệt cần các điều kiện của nó: $g$ không đổi, điều này đúng tới 0,6 phần trăm trong \qty{20}{km} đầu tiên; không khí có một thành phần chung; và, điểm yếu, một nhiệt độ chung. Không khí thật lạnh đi khoảng \qty{6.5}{K} cho mỗi kilômét lên tới \qty{11}{km} (@fig:fod-pressure b).

::: figure fig:fod-pressure {fig=f3-12-pressure width=1}
(a) Áp suất của không khí theo độ cao trong Khí quyển Chuẩn Hoa Kỳ (các chấm), và mô hình đẳng nhiệt @eq:fod-barometric ở \qty{288.15}{K} với $H = \qty{8.435}{km}$. Mức chấm là một nửa áp suất ở mặt đất. (b) Nhiệt độ của khí quyển chuẩn, giảm \qty{6.5}{K/km} tới \qty{216.65}{K} ở \qty{11}{km} rồi giữ nguyên, so với nhiệt độ chung của mô hình (nét đứt).
:::

::: example ex:fod-half-pressure (Một nửa không khí ở đâu?)
Tìm độ cao tại đó áp suất bằng một nửa $p_0 = \const{atm}$ theo mô hình đẳng nhiệt ở \qty{288.15}{K}, và theo Khí quyển Chuẩn Hoa Kỳ [@ussa1976], có bộ dữ liệu `ussa1976` cho \qty{54048.3}{Pa} ở \qty{5}{km} và \qty{47217.6}{Pa} ở \qty{6}{km}.

*Ước lượng.* Một nửa áp suất cần $z = H\ln 2 \approx 0{,}7\,H$, gần \qty{6}{km}.

*Mô hình.* Theo @eq:fod-barometric, $e^{-z/H} = 1/2$ tại $z = H\ln 2 = \qty{8.4347}{km} \times 0{,}693147 = \qty{5.846}{km}$.

*Dữ liệu.* Một nửa áp suất là $\qty{50662.5}{Pa}$, nằm giữa hai hàng. Trong một kilômét nhiệt độ thay đổi ít, nên ở đó $\ln p$ gần với một đường thẳng theo $z$. Phần của bước là $\ln(54048{,}3/50662{,}5)/\ln(54048{,}3/47217{,}6) = 0{,}064691/0{,}135115 = 0{,}47878$, nên độ cao là \qty{5.479}{km}.

*So sánh.* Mô hình cao quá \qty{0.367}{km}, hay 6,7 phần trăm. Không khí thật phía trên mặt đất lạnh hơn \qty{288.15}{K}, nên nó đặc hơn và áp suất của nó giảm nhanh hơn. Thay vào đó hãy lấy nhiệt độ trung bình của lớp từ mặt đất tới \qty{5.479}{km}, \qty{270.34}{K}: khi đó $H = \qty{7.913}{km}$ và $H\ln 2 = \qty{5.485}{km}$, cao hơn dữ liệu 0,1 phần trăm.

*Kiểm tra.* Một đường thẳng theo $p$ giữa hai hàng, như trong @exr:itg-air-half, cho \qty{5.496}{km}; đường thẳng theo $\ln p$ gần đúng hơn vì áp suất cong. Một nửa khối lượng không khí nằm dưới khoảng \qty{5.5}{km}.
:::

::: check chk:fod-separable
1. Tách biến $\mathrm{d}y/\mathrm{d}t = -2ty$ và tìm nghiệm có $y(0) = 1$.
2. Một vật có hằng số thời gian \qty{10}{min}. Sau ba mươi phút còn lại bao nhiêu phần của phần nhiệt độ vượt trên nhiệt độ phòng?
3. Một mẫu có chu kì bán rã \qty{8.0}{d}. Tìm hằng số thời gian của nó, và phần còn lại sau \qty{24}{d}.
4. Vì sao độ cao thang trong không khí ấm lớn hơn trong không khí lạnh?
:::
