---
title: Nhiệt độ nhiệt động lực học
source: content/T1-thermal-physics/07-the-second-law/04-sdl-thermodynamic-temperature.md
source_hash: "5457dedd"
translator: agent
reviewed_by: ""
---

Chương 1 xây dựng thang nhiệt độ dựa trên chất khí. Nhiệt kế khí không dùng được dưới khoảng \qty{1}{K}, nơi heli hoá lỏng, và trên khoảng \qty{1400}{K}, nơi bầu nhiệt kế mềm ra. Ngay trong khoảng ấy, thang đo vẫn cần một giới hạn nạp khí loãng để không phụ thuộc vào chất khí. Định lí Carnot cho một thứ tốt hơn: một tỉ số không thuộc về chất nào cả.

## Một tỉ số không thuộc về chất nào

Lấy hai nguồn nhiệt và một động cơ thuận nghịch bất kì chạy giữa chúng. Theo phần (b) của @thm:sdl-carnot, hiệu suất của mọi động cơ như thế đều bằng nhau, nên tỉ số $Q_\mathrm{c}/Q_\mathrm{h}$ cũng vậy. Tỉ số ấy chỉ phụ thuộc vào hai nguồn nhiệt. Ghi cho mỗi nguồn số đọc $\theta$ của một nhiệt kế bất kì, kể cả một nhiệt kế thuỷ ngân kém chính xác. Khi đó tỉ số là một hàm nào đó của hai số đọc, $Q_\mathrm{c}/Q_\mathrm{h} = F(\theta_\mathrm{h}, \theta_\mathrm{c})$.

Hàm ấy có thể là hàm tuỳ ý không? Ba nguồn nhiệt và hai động cơ cho thấy là không.

::: derivation der:sdl-ratio (Tỉ số các nhiệt lượng tách thành hai phần)
Lấy ba nguồn nhiệt có số đọc $\theta_1 > \theta_2 > \theta_3$. Động cơ thuận nghịch A chạy giữa hai nguồn đầu. Nó lấy $Q_1$ ở $\theta_1$ và nhả $Q_2$ ở $\theta_2$, nên $Q_2/Q_1 = F(\theta_1, \theta_2)$. Động cơ thuận nghịch thứ hai B lấy đúng nhiệt lượng $Q_2$ ấy ở $\theta_2$ và nhả $Q_3$ ở $\theta_3$, nên $Q_3/Q_2 = F(\theta_2, \theta_3)$.

Mỗi chu trình, nguồn ở giữa nhận $Q_2$ và mất $Q_2$, nên nó không thay đổi gì. Khi đó cặp máy là một động cơ thuận nghịch giữa $\theta_1$ và $\theta_3$, và $Q_3/Q_1 = F(\theta_1, \theta_3)$. Nhưng $Q_3/Q_1$ cũng là tích của hai tỉ số, nên
$$ F(\theta_1, \theta_3) = F(\theta_1, \theta_2)\, F(\theta_2, \theta_3) . $$
Đẳng thức này đúng với mọi $\theta_2$ nằm giữa hai số đọc kia. Giữ $\theta_2$ ở một mốc cố định $\theta_0$ và đặt $\phi(\theta) = F(\theta_0, \theta)$, một hàm của một số đọc. Động cơ thuận nghịch cũng chạy ngược được, điều này lật ngược tỉ số của nó, nên $F(\theta_1, \theta_0) = 1/\phi(\theta_1)$. Do đó
$$ \frac{Q_\mathrm{c}}{Q_\mathrm{h}} = F(\theta_\mathrm{h}, \theta_\mathrm{c}) = \frac{\phi(\theta_\mathrm{c})}{\phi(\theta_\mathrm{h})} . $$ {#eq:sdl-ratio}
Tỉ số các nhiệt lượng là tỉ số giá trị của một hàm ở hai nhiệt độ.
:::

::: lean der:sdl-ratio
Lean kiểm tra bước cuối của phép suy ra này. Nó xét một hàm $F$ bất kì, luôn khác không và thoả $F(\theta_1, \theta_3) = F(\theta_1, \theta_2)\,F(\theta_2, \theta_3)$. Nó chỉ ra rằng $F$ là tỉ số giữa hai giá trị của cùng một hàm tại hai số đọc. Việc hai động cơ nối tiếp hoạt động như một động cơ là giả thiết ở đây.
:::

## Thang đo từ động cơ

Hàm $\phi$ tăng theo nhiệt độ, vì động cơ thuận nghịch nhả ra ít nhiệt hơn lượng nó nhận vào. Vậy chính $\phi$ có thể dùng làm nhiệt độ, và Thomson đã chọn nó.

::: definition def:sdl-thermodynamic-temperature (Nhiệt độ nhiệt động lực học)
**Nhiệt độ nhiệt động lực học** $T$ là nhiệt độ sao cho mọi động cơ thuận nghịch giữa hai nguồn nhiệt đều có
$$ \frac{Q_\mathrm{c}}{Q_\mathrm{h}} = \frac{T_\mathrm{c}}{T_\mathrm{h}} , $$ {#eq:sdl-thermodynamic-temperature}
trong đó $Q_\mathrm{h}$ là nhiệt lượng nhận vào ở $T_\mathrm{h}$ và $Q_\mathrm{c}$ là nhiệt lượng nhả ra ở $T_\mathrm{c}$. Đơn vị được ấn định bằng một lựa chọn: kelvin của @sec:tem-absolute-zero.
:::

Định nghĩa chỉ ấn định tỉ số giữa các nhiệt độ, nên cần thêm một con số để đặt độ lớn của mỗi bậc. Cho tới năm 2019, con số ấy là $T = \qty{273.16}{K}$ ở điểm ba của nước, và từ đó nó là giá trị của hằng số Boltzmann. Về nguyên tắc, bạn có thể đo nhiệt độ của một vật bất kì bằng một động cơ thuận nghịch chạy giữa vật ấy và một bình điểm ba. Đo hai nhiệt lượng $Q$ và $Q_\mathrm{tp}$, rồi
$$ T = \qty{273.16}{K} \times \frac{Q}{Q_\mathrm{tp}} . $$
Không có chất khí, không có thuỷ ngân, cũng không có tính chất của chất nào, nên thang này được gọi là thang tuyệt đối.

::: example ex:sdl-boiling (Điểm sôi đo bằng động cơ thuận nghịch)
Một động cơ thuận nghịch chạy giữa nước sôi ở áp suất một atmôtphe chuẩn và một bình điểm ba của nước. Mỗi chu trình, nó lấy \qty{1000.0}{J} từ nước sôi và nhả \qty{732.1}{J} cho bình. Tìm nhiệt độ của nước sôi theo kelvin và theo độ C.

*Giải.* Theo @eq:sdl-thermodynamic-temperature, nước sôi ở
$$ T = \qty{273.16}{K} \times \frac{1000.0}{732.1} = \qty{373.12}{K} . $$
Theo @eq:tem-celsius, đó là $373{,}12 - 273{,}15 = \qty{99.97}{°C}$.

*Kiểm tra.* @sec:tem-absolute-zero cho điểm sôi khoảng \qty{99.97}{°C}, đo bằng nhiệt kế khí và các nhiệt kế khác. Động cơ có hiệu suất $1 - 732{,}1/1000{,}0 = 0{,}268$, đúng bằng hiệu suất Carnot giữa hai nhiệt độ này. Không động cơ thật nào thuận nghịch, nên không ai đo nhiệt độ theo cách này. Động cơ ấy là một phép đo trong tưởng tượng, và nó ấn định điều mà các nhiệt kế thật cố đọc ra.
:::

## Trùng với thang khí

$T$ mới này có khớp với $T$ của Chương 1 không? Hãy cho chạy thêm một động cơ thuận nghịch: chu trình Carnot của khí lí tưởng ở @sec:eng-carnot. Ở đó các nhiệt độ là nhiệt độ theo thang khí lí tưởng, và @eq:eng-carnot-ratio cho $Q_\mathrm{c}/Q_\mathrm{h} = T_\mathrm{c}/T_\mathrm{h}$ trên thang ấy. Định lí Carnot nói rằng mọi động cơ thuận nghịch có cùng tỉ số. Vậy tỉ số của hai nhiệt độ bất kì là như nhau trên cả hai thang, và cả hai đều cho \qty{273.16}{K} ở điểm ba. Hai thang là một, ở mọi nơi nhiệt kế khí dùng được.

Thế là lời hứa ở @sec:tem-gas-thermometer đã được giữ. Thang khí lí tưởng là thang của một loại chất, được giải phóng khỏi từng chất khí nhờ một giới hạn. Thang nhiệt động lực học không thuộc về chất nào, và hai thang khớp nhau. Mọi $T$ trong các Chương 2 đến 6 giữ nguyên ý nghĩa, và từ đây $T$ là nhiệt độ nhiệt động lực học. Dưới \qty{1}{K} và trên \qty{1400}{K}, các nhiệt kế khác thay thế, như muối từ ở vùng lạnh và ánh sáng của vật nóng. Mỗi loại được nối với $T$ qua một định luật vật lí, và được đối chiếu với thang khí ở chỗ các khoảng đo gặp nhau.

## Đáy của thang đo

Xếp các động cơ thuận nghịch thành một chuỗi. Động cơ đầu lấy $Q_\mathrm{h}$ từ nguồn nóng ở $T_\mathrm{h}$, và mỗi động cơ nhả nhiệt thải cho nguồn kế tiếp ở dưới. Chọn các nguồn sao cho mọi động cơ sinh cùng một công $w$. Theo @eq:sdl-thermodynamic-temperature, nhiệt lượng ở mỗi nguồn tỉ lệ với nhiệt độ của nguồn ấy, với hệ số $Q_\mathrm{h}/T_\mathrm{h}$. Mỗi động cơ nhả ra ít hơn lượng nó nhận vào một nhiệt lượng $w$, nên hai nhiệt độ của nó cách nhau $T_\mathrm{h} w/Q_\mathrm{h}$. Công bằng nhau nghĩa là các bậc nhiệt độ bằng nhau, ở mọi độ cao trên thang. @fig:sdl-chain vẽ điều đó, và hình động cho bạn chọn $w$.

::: figure fig:sdl-chain {fig=t1-07-chain width=0.8 interactive=sdl-chain}
Chuỗi động cơ thuận nghịch. Động cơ đầu lấy \qty{100}{J} ở \qty{400}{K}, và mỗi động cơ sinh công \qty{20}{J}. Các nguồn bên dưới ở 320, 240, 160 và \qty{80}{K}, cách đều nhau, và các nhiệt lượng là 80, 60, 40 và \qty{20}{J}. Động cơ thứ năm sẽ cần một nguồn lạnh ở \qty{0}{K}.
:::

Chuỗi kéo xuống được tới đâu? Động cơ thứ năm trong @fig:sdl-chain sẽ lấy \qty{20}{J} ở \qty{80}{K} và sinh công \qty{20}{J}. Nguồn lạnh của nó sẽ ở $T = 0$ và không nhận được gì. Động cơ ấy biến hết nhiệt lượng thành công, điều mà phát biểu Kelvin cấm. Vậy không động cơ thuận nghịch nào có nguồn lạnh ở $T = 0$, và không nhiệt độ nào trên thang là âm. Thang đo có một đáy tự nhiên, độ không tuyệt đối mà @sec:tem-absolute-zero tìm thấy ở cuối một dãy số đọc của khí. Ở đây nó hiện ra mà không cần chất khí nào.

## Hai thang đo của Thomson

Thang đo đầu tiên của Thomson, năm 1848, dựa trên Carnot và chất nhiệt [@thomson1848]. Giả sử nhiệt lượng rơi qua động cơ được giữ nguyên vẹn, như chất lưu. Khi đó thang tự nhiên là thang mà mỗi độ rơi của cùng nhiệt lượng cho cùng công. Trên thang ấy, \qty{-273}{°C} nằm xa vô tận ở phía dưới, và không có độ không [@chang2004]. Năm 1850, Clausius chỉ ra rằng nhiệt lượng không được giữ nguyên: một phần của nó thành công [@clausius1850]. Ông giữ nguyên lí của Carnot và bỏ chất nhiệt, và năm 1851 Thomson cũng làm như vậy [@thomson1851]. Năm 1854, Joule và Thomson đặt nhiệt độ tỉ lệ với các nhiệt lượng của một động cơ hoàn hảo [@joule1854]. Đó là @eq:sdl-thermodynamic-temperature, và nó đặt độ không gần \qty{-273}{°C}. Kelvin của năm 2019 vẫn dựa trên thang này, nay được đo qua hằng số Boltzmann.

::: check chk:sdl-thermodynamic-temperature
1. Một động cơ thuận nghịch lấy \qty{500}{J} từ một vật và nhả \qty{300}{J} cho một bình điểm ba của nước. Tìm nhiệt độ của vật.
2. Vì sao định nghĩa của $T$ cần một động cơ thuận nghịch? Dùng động cơ thật thì sai ở đâu?
3. Trong @fig:sdl-chain, cho mỗi động cơ sinh công \qty{25}{J}. Tìm nhiệt độ của các nguồn, và số động cơ trong chuỗi.
4. Một nhiệt kế khí nạp nitơ và một động cơ thuận nghịch cùng đo một bể. Chúng có cho cùng số đọc không? Phải làm gì với nhiệt kế khí để chúng khớp nhau?
:::
