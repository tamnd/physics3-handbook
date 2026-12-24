---
title: Nhiệt kế và thang đo của chúng
source: content/T1-thermal-physics/01-temperature/03-tem-thermometers.md
source_hash: "7a58c229"
translator: agent
reviewed_by: ""
---

Nguyên lí thứ không nói rằng một nhiệt kế có thể gắn nhãn cho các lớp cân bằng. Để làm một nhiệt kế, bạn cần một vật có một tính chất thay đổi từ lớp này sang lớp khác, và một quy tắc biến tính chất đó thành một con số. Mục này xây dựng các quy tắc như vậy và thấy rằng chúng không khớp nhau.

## Một tính chất thay đổi theo nhiệt độ

::: definition def:tem-thermometric-property (Tính chất nhiệt kế)
Một **tính chất nhiệt kế** là một tính chất $X$ của một vật có một giá trị cho mỗi nhiệt độ trong một khoảng, và thay đổi theo cùng một chiều khi vật đi từ các trạng thái lạnh hơn sang các trạng thái nóng hơn.
:::

Nhiều tính chất dùng được (@fig:tem-thermometers). Chiều dài của một cột thủy ngân hay cột rượu pha màu trong một ống thủy tinh mảnh tăng khi chất lỏng nóng lên. Điện trở của một dây bạch kim tăng khoảng 0,4 % cho mỗi độ. Hiệu điện thế giữa hai đầu của một cặp dây bằng hai kim loại khác nhau, nối với nhau ở đầu nóng, tăng theo hiệu nhiệt độ giữa chỗ nối và các đầu tự do: đó là một cặp nhiệt điện. Điện trở của một điện trở nhiệt, một hạt ôxit kim loại, giảm khoảng 4 % cho mỗi độ. Áp suất của một chất khí giữ ở thể tích cố định tăng khi khí nóng lên. Mỗi tính chất có một khoảng dùng được: thủy ngân đông đặc ở \qty{-39}{°C}, và một điện trở nhiệt dùng được từ khoảng \qty{-50}{°C} đến \qty{150}{°C}.

::: figure fig:tem-thermometers {fig=t1-01-thermometers width=1}
Bốn nhiệt kế và các tính chất nhiệt kế của chúng. (a) Chất lỏng trong ống thủy tinh: chiều dài của cột. (b) Cảm biến điện trở bạch kim: điện trở của một cuộn dây bạch kim. (c) Cặp nhiệt điện loại K: hiệu điện thế giữa các đầu tự do của một dây chromel và một dây alumel nối với nhau ở đầu nóng. (d) Điện trở nhiệt: điện trở của một hạt ôxit kim loại.
:::

## Hai điểm cố định

Một tính chất chưa phải là một nhiệt độ: bạn cần các con số. Những người làm ra các nhiệt kế tốt đầu tiên chọn những vật dễ tạo lại với cùng một trạng thái, và gán cho chúng các số cố định. Daniel Fahrenheit, một người làm dụng cụ ở Amsterdam, đặt 0 tại một hỗn hợp nước đá, nước và muối, 32 tại nước đá đang tan và 96 tại thân thể của một người đàn ông khỏe mạnh [@fahrenheit1724]. Anders Celsius ở Uppsala dùng nước đá đang tan và nước đang sôi, với 100 bước giữa chúng [@chang2004, Chapter 1]. Ông đặt 0 tại điểm sôi và 100 tại nước đá. Thang này được đảo ngược lại ít lâu sau khi ông mất.

Quy tắc mà Celsius dùng là quy tắc của hầu hết các nhiệt kế từ đó đến nay. Chọn một tính chất nhiệt kế $X$. Đo giá trị $X_0$ của nó trong nước đá đang tan và giá trị $X_{100}$ của nó trong nước đang sôi ở áp suất một atmôtphe tiêu chuẩn. Rồi chia khoảng giá trị của $X$ thành 100 bước bằng nhau.

::: definition def:tem-two-point-scale (Thang hai điểm)
**Thang nhiệt độ** của một tính chất nhiệt kế $X$ với các điểm cố định là nước đá đang tan và nước đang sôi là quy tắc cho số đọc
$$ \theta_X = \frac{X - X_0}{X_{100} - X_0} \times \qty{100}{°C} , $$ {#eq:tem-two-point}
trong đó $X_0$ và $X_{100}$ là các giá trị của $X$ tại hai điểm cố định. Tổng quát hơn, một thang nhiệt độ là một quy tắc bất kì gán cho mỗi nhiệt độ một con số, cùng một con số cho cùng một lớp cân bằng.
:::

Theo @eq:tem-two-point, số đọc là 0 trong nước đá đang tan và 100 trong nước đang sôi, với mọi tính chất. Giữa các điểm cố định, quy tắc này giả thiết rằng $X$ tăng tỉ lệ với nhiệt độ. Giả thiết đó là một lựa chọn, và lựa chọn đó chính là thang đo.

## Các thang không khớp nhau

Bây giờ hãy quay lại cái cốc ở đầu chương. Ba nhiệt kế nằm trong nước thuộc một lớp cân bằng. Mỗi nhiệt kế cho số đọc riêng trên thang hai điểm riêng của nó.

::: example ex:tem-pt100 (Một cảm biến bạch kim trên thang riêng của nó)
Một cảm biến bạch kim loại Pt100 có điện trở $R_0 = \qty{100.000}{\Omega}$ trong nước đá đang tan và $R_{100} = \qty{138.506}{\Omega}$ trong nước đang sôi. Trong một cốc nước ấm, nó có điện trở $R = \qty{119.400}{\Omega}$. Tìm số đọc của nó trên thang hai điểm theo điện trở, và so sánh với số đọc theo đường chuẩn.

*Đường thẳng.* Theo @eq:tem-two-point, với $X$ là điện trở, số đọc là $(19{,}400/38{,}506) \times 100$, cho \qty{50.38}{°C}.

*Đường chuẩn.* Tiêu chuẩn quốc tế cho các cảm biến này, IEC 60751, cho điện trở trên \qty{0}{°C} dưới dạng một đường cong có một số hạng bình phương nhỏ [@iec60751],
$$ R = R_0 \left( 1 + A \theta + B \theta^2 \right) , $$
với $A = \qty{3.9083e-3}{1/K}$ và $B = \qty{-5.775e-7}{1/K^2}$. Điện trở \qty{119.400}{\Omega} là giá trị của đường cong tại \qty{50.01}{°C}, nghiệm của phương trình bậc hai.

*So sánh.* Hai số đọc lệch nhau \qty{0.37}{K}. Số hạng bình phương của đường cong là âm, nên điện trở tăng chậm hơn một chút ở đầu trên của khoảng so với ở đầu dưới. Đường thẳng đi qua hai điểm cố định nằm dưới đường cong ở giữa chúng, và nó cho số đọc cao.
:::

Một cặp nhiệt điện loại K cho \qty{2.023}{mV} ở \qty{50}{°C} và \qty{4.096}{mV} ở \qty{100}{°C}, với các đầu tự do trong nước đá đang tan [@burns1993]. Trên thang hai điểm riêng của nó, số đọc ở \qty{50}{°C} là $2{,}023/4{,}096 \times 100 = 49{,}39$: cặp nhiệt điện đọc thấp \qty{0.61}{K}. Một điện trở nhiệt còn tệ hơn. Với định luật thông dụng của điện trở nhiệt và hằng số $\beta = \qty{3950}{K}$, điện trở của nó ở \qty{50}{°C} bằng 0,359 lần điện trở của nó ở \qty{25}{°C}, ở \qty{0}{°C} bằng 3,362 lần và ở \qty{100}{°C} bằng 0,0698 lần. Trên thang tuyến tính theo điện trở của nó, số đọc ở \qty{50}{°C} là 91,2. Trên thang tuyến tính theo lôgarit của điện trở, số đọc là 57,7, vẫn còn xa 50.

@fig:tem-scales-disagree cho thấy hiệu giữa mỗi thang và thang của nhiệt kế khí trên toàn khoảng từ 0 đến 100. Mỗi hiệu bằng không tại cả hai điểm cố định, do cách xây dựng các thang, và không hiệu nào bằng không ở giữa chúng. Thang bạch kim đọc cao đến \qty{0.37}{K}, cặp nhiệt điện đọc thấp đến \qty{0.65}{K}, và các thang của điện trở nhiệt lệch hàng chục kelvin. Chất lỏng trong ống thủy tinh cũng mắc cùng lỗi đó: thủy ngân và rượu, chỉnh ở cùng hai điểm, lệch nhau khoảng một kelvin ở giữa.

::: figure fig:tem-scales-disagree {fig=t1-01-scales-disagree width=1 interactive=tem-scales}
Số đọc của bốn thang hai điểm trừ đi số đọc của thang khí, từ \qty{0}{°C} đến \qty{100}{°C}. (a) Một cảm biến bạch kim (IEC 60751) và một cặp nhiệt điện loại K (NIST Monograph 175). Các số đọc ở \qty{50}{°C} là \qty{50.37}{°C} và \qty{49.39}{°C}. (b) Một điện trở nhiệt với $\beta = \qty{3950}{K}$, trên thang tuyến tính theo điện trở của nó và theo lôgarit của điện trở của nó. Mọi đường cong đều bằng không tại hai điểm cố định.
:::

Thang nào đúng? Với bằng chứng của mục này, không thang nào đúng hơn các thang khác. Mỗi thang là một quy tắc hợp lệ để gắn nhãn các lớp cân bằng, vì mỗi thang cho một con số cho mỗi lớp. Chúng thống nhất về thứ tự của các lớp, nóng hơn hay lạnh hơn, và khác nhau về các con số giữa các điểm cố định. Vật lí cần một thang không phụ thuộc vào việc chọn chất, và mục sau tìm ra thang đó.

## Một chất lỏng không dùng được

Nước là lựa chọn tệ nhất. Khi nó nóng lên từ \qty{0}{°C}, thể tích của nó thoạt tiên giảm, đạt cực tiểu ở \qty{3.98}{°C}, rồi tăng (@fig:tem-water-volume) [@tanaka2001]. Một nhiệt kế chứa nước sẽ cho cùng một số đọc ở \qty{2}{°C} và ở khoảng \qty{6}{°C}, và ở \qty{0}{°C} và ở khoảng \qty{8}{°C}. Nó vi phạm đòi hỏi đầu tiên của một tính chất nhiệt kế: một giá trị cho mỗi nhiệt độ. Đây là lí do một cái hồ vào mùa đông đóng băng từ mặt trên: nước ở \qty{4}{°C}, có khối lượng riêng lớn nhất, chìm xuống đáy.

::: figure fig:tem-water-volume {fig=t1-01-water-volume width=0.8}
Thể tích của một gam nước ở một atmôtphe tiêu chuẩn, từ \qty{0}{°C} đến \qty{12}{°C}, theo công thức của Tanaka và các cộng sự (2001). Cực tiểu ở \qty{3.98}{°C}. Đường nét đứt nối hai trạng thái có cùng thể tích, gần \qty{0}{°C} và \qty{8}{°C}.
:::

::: check chk:tem-thermometers
1. Một cột rượu dài \qty{20.0}{mm} trong nước đá đang tan và dài \qty{180.0}{mm} trong nước đang sôi. Tìm số đọc của nó trên thang riêng của nó khi cột dài \qty{95.0}{mm}.
2. Vì sao mọi thang hai điểm đều đọc đúng 0 và 100 tại các điểm cố định?
3. Một tính chất tăng rồi giảm, như thể tích của nước gần \qty{4}{°C}, có thể dùng làm nhiệt kế trong một khoảng nào đó không? Khoảng nào?
4. Thang Fahrenheit đặt điểm nước đá ở 32 và điểm sôi ở 212. Tìm số đọc Fahrenheit của \qty{50}{°C}.
:::
