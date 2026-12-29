---
title: Điều chỉnh một chuỗi
source: content/F6-data-analysis-for-physicists/05-markov-chain-monte-carlo/02-mcm-tuning.md
source_hash: "5a57fa80"
translator: agent:m1ch08
reviewed_by: ""
---

Với bất kì cỡ bước nào, thuật toán Metropolis cũng lấy mẫu được hậu nghiệm, sau đủ nhiều bước. Bao nhiêu bước là đủ thì lại phụ thuộc vào cỡ bước. Mục này chọn cỡ bước, và tìm xem một chuỗi cần bao lâu để quên nơi nó xuất phát.

## Rụt rè và liều lĩnh

@fig:mcm-traces chạy ba chuỗi trên hậu nghiệm của các siêu tân tinh, cùng một điểm xuất phát và cùng các số ngẫu nhiên. Chỉ có bước là khác nhau. Chuỗi ở giữa dùng bước của @sec:mcm-metropolis-hastings. Chuỗi trên cùng dùng một phần hai mươi bước ấy, còn chuỗi dưới cùng dùng gấp hai mươi lần.

::: figure fig:mcm-traces {fig=f6-05-traces width=1}
Ba cỡ bước trên hậu nghiệm của $\Delta$ và $q_0$ từ các siêu tân tinh. Mỗi hàng là vết của $q_0$ qua 2000 bước đầu tiên của một chuỗi Metropolis xuất phát từ trung bình. Chuỗi ở giữa có bước bằng $2.38/\sqrt{2}$ lần độ lệch chuẩn của mỗi tham số, chuỗi trên cùng có một phần hai mươi bước ấy và chuỗi dưới cùng có gấp hai mươi lần. Các đường nét đứt là trung bình của $q_0$ trên lưới của Chương 4 và hai độ lệch chuẩn về mỗi phía. Chuỗi rụt rè chấp nhận 92,7 phần trăm số đề xuất và trôi dạt. Chuỗi liều lĩnh chấp nhận 0,08 phần trăm và đứng yên. Chuỗi đã chỉnh chấp nhận 21,4 phần trăm và băng qua hậu nghiệm nhiều lần.
:::

Chuỗi rụt rè chấp nhận gần như mọi bước, vì một bước ngắn hầu như không làm hậu nghiệm thay đổi. Dù vậy nó vẫn bò, và trong 2000 bước nó chỉ trôi qua hậu nghiệm một lần. Chuỗi liều lĩnh đề xuất những điểm ở xa ngoài đuôi, nơi hậu nghiệm cực nhỏ, và từ chối gần như tất cả. Trong 2000 bước, nó chỉ di chuyển một lần. Cả hai chuỗi đều cho mẫu kém, vì những lí do ngược nhau.

Một thước đo tốt cho tiến độ là *bước nhảy bình phương trung bình*, trung bình của $(\theta_{t+1} - \theta_t)^2$ trên cả chuỗi. Một bước bị từ chối góp vào 0, và một bước ngắn được nhận góp vào rất ít. Hàm `Jump` tính đại lượng này cho một tham số. Với độ dời $\Delta$, ba chuỗi 100 000 bước cho:

| Bước | Được chấp nhận | Bước nhảy bình phương trung bình của $\Delta$ |
|---|---|---|
| Một phần hai mươi | 92,7 phần trăm | $4.3 \times 10^{-7}$ |
| Đã chỉnh | 21,4 phần trăm | $1.55 \times 10^{-5}$ |
| Gấp hai mươi | 0,08 phần trăm | $1.3 \times 10^{-7}$ |

Tính theo bình phương trung bình, chuỗi đã chỉnh nhảy xa gấp 36 lần chuỗi rụt rè và gấp 120 lần chuỗi liều lĩnh. Mục tiêu không phải là tỉ lệ chấp nhận cao: mục tiêu là đi xa mà vẫn được chấp nhận đủ thường xuyên.

## Tỉ lệ chấp nhận trên một phân bố Gauss

Một phân bố đích Gauss làm cho điều này chính xác. Lấy phân bố đích là $N(0, 1)$ và đề xuất $\theta' = \theta + s z$. Khi chuỗi đã tới phân bố đích, tỉ lệ số bước nó chấp nhận là
$$ a(s) = \frac{2}{\pi} \arctan \frac{2}{s} . $$ {#eq:mcm-rate}
Phép tính lấy trung bình $\min(1, p(\theta')/p(\theta))$ theo $\theta$ rút từ phân bố đích và $z$ rút từ $N(0, 1)$. Nó quy về xác suất để hai biến Gauss có tương quan mang dấu ngược nhau (@exr:mcm-rate). Với $s = 1$, tỉ lệ là $(2/\pi) \arctan 2 = 0.705$, và với $s = 2.4$, nó là $(2/\pi) \arctan 0.833 = 0.442$. Hàm `Accept` viết công thức ra:

```go file=examples/F6/mcmc/mcmc.go region=accept
// Accept is the acceptance rate of the Metropolis algorithm on a standard normal target
// with a Gaussian proposal of width s, once the chain is in the target: (2/pi) arctan(2/s).
func Accept(s float64) float64 { return 2 / math.Pi * math.Atan(2/s) }
```

Phép kiểm thử `TestAccept` chạy một chuỗi 200 000 bước cho mỗi cỡ bước trong chín cỡ bước. Các tỉ lệ đo được khớp với @eq:mcm-rate trong phạm vi 0,004:

| Bước $s$ | Được chấp nhận | @eq:mcm-rate | Bước nhảy bình phương trung bình |
|---|---|---|---|
| 0,3 | 0,905 | 0,905 | 0,073 |
| 1 | 0,705 | 0,705 | 0,454 |
| 2,4 | 0,440 | 0,442 | 0,743 |
| 5 | 0,241 | 0,242 | 0,569 |
| 30 | 0,043 | 0,042 | 0,111 |

Bước nhảy bình phương trung bình lớn nhất gần $s = 2.4$, tính theo đơn vị độ lệch chuẩn của phân bố đích. Ở đó chuỗi chấp nhận 44 phần trăm số bước. Ô (a) của @fig:mcm-accept vẽ cả hai đường cong. Bước nhảy giảm chậm ở hai bên đỉnh, nên bước không cần chính xác. Hai bước 2 và 3 đều cho 0,727, chỉ kém mức tốt nhất 3 phần trăm.

::: figure fig:mcm-accept {fig=f6-05-accept width=1}
Tỉ lệ chấp nhận và độ dài của các bước nhảy. (a) Một chuỗi Metropolis trên phân bố đích chuẩn tắc với một bước Gauss có độ rộng $s$. Các chấm màu nhấn là tỉ lệ chấp nhận từ 200 000 bước cho mỗi $s$, nằm trên đường cong $(2/\pi) \arctan(2/s)$. Các chấm đen là các bước nhảy bình phương trung bình, nối bằng một đường để dễ nhìn. Chúng đạt đỉnh gần $s = 2.4$, nơi tỉ lệ là 0,44. (b) Tỉ lệ chấp nhận trong $d$ chiều với bước $2.38/\sqrt{d}$ theo mỗi tọa độ, từ 100 000 bước cho mỗi $d$. Nó giảm từ 0,355 khi có hai chiều về phía 0,234 (nét đứt).
:::

Trong $d$ chiều, mỗi bước thay đổi mọi tọa độ, và các khả năng bị từ chối cộng dồn lại. Roberts, Gelman và Gilks đã tìm ra bước tốt nhất cho một phân bố đích gồm $d$ tham số Gauss độc lập, khi $d$ lớn dần [@roberts1997]. Bước ấy bằng $2.38/\sqrt{d}$ lần độ lệch chuẩn theo mỗi tọa độ, và khi đó chuỗi chấp nhận 23,4 phần trăm số bước. Ô (b) của @fig:mcm-accept vẽ tỉ lệ với bước này. Nó bằng 0,355 khi $d = 2$, 0,247 khi $d = 20$ và 0,238 khi $d = 100$. Từ đó mà có quy tắc kinh nghiệm quen thuộc: một tỉ lệ trong khoảng 20 đến 50 phần trăm.

Bước giảm theo $1/\sqrt{d}$, nên mỗi tọa độ đi được ít hơn sau mỗi bước khi $d$ tăng. Một chuỗi cần khoảng $d$ lần nhiều bước hơn để băng qua hậu nghiệm. Đó là sự tăng tuyến tính đã nêu ở cuối @sec:mcm-metropolis-hastings. Nó chậm so với lưới, vì chi phí của lưới nhân lên 100 lần với mỗi tham số mới.

Chuỗi trên các siêu tân tinh dùng bước bằng $2.38/\sqrt{2}$ lần các độ lệch chuẩn, vậy mà nó chấp nhận 21,4 phần trăm chứ không phải 35,5. Hai tham số có hệ số tương quan 0,835, và hình bầu dục của @fig:mcm-path nằm nghiêng. Theo chiều ngang qua hình bầu dục, nó hẹp hơn cả hai độ lệch chuẩn, theo thừa số $\sqrt{1 - r^2} = 0.55$ của @eq:bay-slice. Các bước dọc theo trục băng qua bề rộng hẹp ấy thường xuyên hơn so với trên một phân bố đích tròn, và bị từ chối nhiều hơn. Một bước rút từ ma trận hiệp phương sai của hậu nghiệm sẽ đi theo độ nghiêng (@exr:mcm-tilt).

@fig:mcm-chain là một phân bố đích Gauss của hai tham số với hệ số tương quan 0,9. Chuỗi đi 1000 bước có độ rộng 1 từ gốc tọa độ và chấp nhận 309 bước trong số đó. Trong hình động, bạn có thể đổi hệ số tương quan và bước. Với bước 0,1, chuỗi chấp nhận 88,7 phần trăm, nhưng bước nhảy bình phương trung bình của nó chỉ là 0,008. Với bước 5, nó chấp nhận 2,6 phần trăm, và vết là một dãy những đoạn nằm ngang dài. Với hệ số tương quan 0 và bước 2,4, nó chấp nhận 22,9 phần trăm và lấp đầy hình tròn.

::: figure fig:mcm-chain {fig=f6-05-chain width=1 interactive=mcm-chain}
Một chuỗi Metropolis trên một phân bố đích Gauss của hai tham số, với các trung bình bằng 0, các độ lệch chuẩn bằng 1 và hệ số tương quan 0,9. Chuỗi đi 1000 bước có độ rộng 1 từ gốc tọa độ và chấp nhận 309 bước trong số đó. (a) Các điểm của chuỗi trên các elip một và hai độ lệch chuẩn. Một trăm bước đầu tiên được nối bằng một đường. (b) Vết của $x$.
:::

## Giai đoạn khởi động

Một chuỗi xuất phát ở xa hậu nghiệm dành những bước đầu tiên để đi về phía nó. Những điểm ấy không phải là mẫu của hậu nghiệm. Chúng ghi lại điểm xuất phát, và được gọi là **giai đoạn khởi động** của chuỗi. @fig:mcm-burnin cho hai chuỗi có bước đã chỉnh xuất phát từ hai điểm ở xa ngoài hậu nghiệm: $(\Delta, q_0) = (0.3, 0.5)$ và $(-0.2, -1.5)$.

::: figure fig:mcm-burnin {fig=f6-05-burnin width=1}
Hai chuỗi Metropolis xuất phát ở xa hậu nghiệm của $\Delta$ và $q_0$, với bước đã chỉnh. Một chuỗi xuất phát tại $(0.3, 0.5)$, chuỗi kia tại $(-0.2, -1.5)$. (a) Mỗi chuỗi trong 150 bước đầu tiên. Hậu nghiệm là hình bầu dục nhỏ gần $(0.03, -0.45)$, đường cong 95 phần trăm của Chương 4. (b) Logarit của hậu nghiệm trừ đi giá trị của nó tại trung bình của lưới, theo bước. Nó bằng $-461$ và $-1302$ tại hai điểm xuất phát. Hai chuỗi lần đầu vào được trong phạm vi hai độ lệch chuẩn quanh trung bình, theo cả hai tham số, ở bước 94 và bước 66 (các chấm), rồi ở lại gần 0.
:::

Tại điểm xuất phát thứ nhất, logarit của hậu nghiệm thấp hơn giá trị của nó tại trung bình của lưới 461 đơn vị. Tại điểm thứ hai, nó thấp hơn 1302. Hậu nghiệm ở đó bằng $e^{-461}$ lần giá trị của nó gần đỉnh. Mọi bước lên dốc đều được nhận, nên các chuỗi leo nhanh. Chúng lần đầu vào được trong phạm vi hai độ lệch chuẩn quanh trung bình, theo cả hai tham số, ở bước 94 và bước 66.

Ô (b) của @fig:mcm-burnin cho một phép kiểm tra đầu tiên xem khi nào chuỗi đã tới nơi. Vẽ $\ln p$ theo bước: trong giai đoạn khởi động, nó leo lên. Khi chuỗi đã ở trong hậu nghiệm, nó dao động quanh một mức và thôi không tăng. Với một hậu nghiệm Gauss của $d$ tham số, $\ln p$ trung bình nằm dưới đỉnh của nó $d/2$ đơn vị. Từ bước 150 đến bước 300, hai chuỗi có trung bình $-0.87$ và $-0.83$, gần với $-1$ ứng với $d = 2$.

Cách làm thông thường là bỏ đi giai đoạn khởi động, tức là các điểm trước khi chuỗi tới nơi. Bỏ quá nhiều chỉ tốn thời gian: 1000 bước đầu tiên trong 100 000 bước chỉ là 1 phần trăm. Bỏ quá ít làm lệch mọi trung bình và mọi phân vị. Hai chuỗi từ hai điểm xuất phát khác nhau mà kết thúc với cùng một biểu đồ tần số là một phép kiểm tra tốt hơn từng chuỗi riêng lẻ. Một mục sau của chương này biến phép kiểm tra ấy thành một con số.

## Hai mươi độ dời

Chuỗi đứng sau ô (b) của @fig:mcm-opening làm theo đúng cách này. Các siêu tân tinh, 955 cái, được xếp theo dịch chuyển đỏ và chia thành 20 nhóm, mỗi nhóm 47 hoặc 48 cái. Hàm `Bins` trừ đường cong của Chương 4, với $\Delta = 0.0317$ và $q_0 = -0.449$, khỏi mọi môđun. Sau đó mỗi nhóm nhận một độ dời riêng, một tham số của riêng nó. `BinPost` là hậu nghiệm của hai mươi độ dời với các tiên nghiệm phẳng.

Các phần dư của một nhóm chỉ phụ thuộc vào độ dời của nhóm đó. Vì thế hậu nghiệm là tích của 20 hàm Gauss, và độ dời của mỗi nhóm có một đáp số chính xác, là trung bình có trọng số của các phần dư trong nhóm. Đây chính là phân bố đích của Roberts, Gelman và Gilks, với $d = 20$. Bước theo mỗi độ dời bằng $2.38/\sqrt{20}$ lần độ lệch chuẩn của nó. Phép kiểm thử `TestBins` chạy 100 000 bước từ 0 và bỏ đi 5000 bước đầu tiên.

Chuỗi chấp nhận 24,8 phần trăm số bước, gần với 24,7 phần trăm trong ô (b) của @fig:mcm-accept ứng với $d = 20$. Mỗi trung bình trong hai mươi trung bình đều khớp với trung bình có trọng số của nhóm mình. Chênh lệch lớn nhất là 0,055 độ lệch chuẩn. Nhóm đầu tiên, có dịch chuyển đỏ trung bình 0,028, cho thấy mức khớp ấy:

| Nhóm đầu tiên, 47 siêu tân tinh | Độ dời | Độ lệch chuẩn |
|---|---|---|
| Trung bình có trọng số | 0,00077 | 0,01786 |
| Chuỗi | 0,00078 | 0,01808 |

Không nhóm nào lệch khỏi 0 quá 2 độ lệch chuẩn, nên đường cong của Chương 4 khớp trong phạm vi sai số ở mọi dịch chuyển đỏ dưới 0,5. Vì các nhóm độc lập với nhau, hai mươi lưới, mỗi lưới một tham số, cũng sẽ cho các con số này. Chuỗi không dùng đến điều đó: nó coi hai mươi độ dời là một hậu nghiệm duy nhất, và sẽ làm việc tốt như thế nếu chúng có liên kết với nhau.

::: check chk:mcm-tuning
1. Một chuỗi trên phân bố đích $N(0, 1)$ có bước $s = 2$. Nó chấp nhận bao nhiêu phần số bước?
2. Một hậu nghiệm của 50 tham số Gauss độc lập có các độ lệch chuẩn $\sigma_i$. Bạn sẽ cho mỗi tọa độ bước bao nhiêu, và bạn chờ đợi tỉ lệ chấp nhận bằng bao nhiêu?
3. Logarit của hậu nghiệm của một chuỗi, trừ đi giá trị lớn nhất của nó, bằng $-2000$ lúc xuất phát, leo lên, và từ bước 300 trở đi dao động quanh $-2$. Bạn bỏ đi những điểm nào?
:::
