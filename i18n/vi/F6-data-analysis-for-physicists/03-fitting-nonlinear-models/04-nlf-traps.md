---
title: Cực tiểu địa phương và thung lũng phẳng
source: content/F6-data-analysis-for-physicists/03-fitting-nonlinear-models/04-nlf-traps.md
source_hash: "bdd5d68a"
translator: agent:m1ch08
reviewed_by: ""
---

Một phép khớp đã hội tụ dừng ở một điểm mà mọi bước nhỏ đều làm $\chi^2$ tăng lên. Điểm đó là một cực tiểu, nhưng không có gì bảo đảm nó là cực tiểu thấp nhất. Một chương trình đi xuống dốc sẽ tìm ra đáy của thung lũng nơi nó xuất phát. Mục này xem xét hai loại rắc rối: một cực tiểu giả, và một thung lũng phẳng đến mức phải đi hàng trăm bước.

## Hàm sin tắt dần từ một điểm xuất phát sai

Lấy hàm sin tắt dần của @eq:nlf-damped với $\tau = 1$ s và $\varphi = 0$, để chỉ còn hai tham số:
$$ y = A\, e^{-t} \cos(2\pi f t) . $$ {#eq:nlf-ring}
Dữ liệu mô phỏng gồm 61 số đọc từ $t = 0$ đến 3 s, cách nhau 0,05 s, với $A = 1$, $f = 2$ Hz và $u = 0.05$. LM khớp chúng từ hai điểm xuất phát, cả hai đều có $A = 0.5$:

| $f$ xuất phát (Hz) | Số bước | $A$ | $f$ (Hz) | $\chi^2$ |
| --- | --- | --- | --- | --- |
| 1,5 | 10 | 1,040 | 2,007 | 64,1 |
| 3,5 | 19 | 0,128 | 3,469 | 2419,2 |

Cả hai phép khớp đều hội tụ, và chương trình không báo lỗi nào. Phép thứ nhất đúng: $f = 2.007 \pm 0.005$ Hz, với $\chi^2 = 64.1$ cho $\nu = 59$. Phép thứ hai có khi bình phương lớn gấp 38 lần. Khi không có sóng nào, tức $A = 0$, khi bình phương bằng 2455,2. Vậy phép khớp thứ hai gần như không giải thích được gì. Nó là một sóng nhỏ ở 3,47 Hz tình cờ bám theo vài chỗ nhấp nhô. Thế mà chương trình vẫn in ra độ bất định cho nó như cho mọi phép khớp khác, $f = 3.469 \pm 0.041$ Hz.

```go file=examples/F6/nlfit/nlfit_test.go region=trap
// The damped sine from two starts. LM goes downhill from where it starts:
// from f = 1.5 Hz it finds the true frequency, from f = 3.5 Hz it stops at
// a false minimum, where the chi-square is 38 times larger.
func TestRingStarts(t *testing.T) {
    d := ringData()
    good := LM(Ring, d, []float64{0.5, 1.5})
    bad := LM(Ring, d, []float64{0.5, 3.5})
    if !good.Converged || !bad.Converged {
        t.Fatal("a fit did not converge")
    }
    near(t, "A", good.P[0], 1.0398, 0.00005)
    near(t, "f", good.P[1], 2.0074, 0.00005)
    near(t, "chi2", good.Chi2, 64.12, 0.005)
    near(t, "false A", bad.P[0], 0.1277, 0.00005)
    near(t, "false f", bad.P[1], 3.4693, 0.00005)
    near(t, "false chi2", bad.Chi2, 2419.2, 0.05)
}
```

Ở đây các số đọc có độ bất định đã biết, và $\chi^2/\nu = 41$ làm lộ phép khớp giả (@sec:gof-degrees-of-freedom). Khi không biết độ bất định, lời cảnh báo ấy mất đi.

## Bản đồ của khi bình phương

Để thấy cái bẫy, hãy xem $\chi^2$ chỉ theo tần số. Mô hình tuyến tính theo $A$, nên với mỗi $f$, giá trị $A$ tốt nhất đến từ một phép khớp đường thẳng qua gốc tọa độ. Khi bình phương tại giá trị $A$ tốt nhất đó là profile của $\chi^2$ theo $f$, một đường cong một biến. Ô (b) của @fig:nlf-trap vẽ nó từ 0,5 đến 4,5 Hz.

::: figure fig:nlf-trap {fig=f6-03-trap width=1}
Hàm sin tắt dần của @eq:nlf-ring và các cực tiểu giả của nó. (a) Sáu mươi mốt số đọc mô phỏng, phép khớp từ $f = 1.5$ Hz (màu nhấn) và phép khớp từ $f = 3.5$ Hz (nét đứt). (b) Profile của $\chi^2$ theo $f$, với $A$ tốt nhất cho từng $f$. Nó có một cực tiểu nhọn bằng 64,1 ở 2,007 Hz (chấm). Dưới 1 Hz và trên 3 Hz, nó nằm trong khoảng từ 2340 đến 2440. (c) Cùng profile đó từ 2,8 đến 4,6 Hz, với các cực tiểu giả ở 3,469 và 4,183 Hz (chấm). Đường nét đứt là $\chi^2 = 2455.2$, giá trị khi $A = 0$.
:::

Trong khoảng này, profile có ba cực tiểu:

| $f$ (Hz) | $A$ | $\chi^2$ |
| --- | --- | --- |
| 2,007 | 1,040 | 64,1 |
| 3,469 | 0,128 | 2419,2 |
| 4,183 | 0,153 | 2403,9 |

Hai cái gờ ở 3,180 Hz ($\chi^2 = 2430.7$) và 3,824 Hz (2436,0) ngăn ba thung lũng với nhau. Xa 2 Hz, một sóng sai tần số lúc thì cùng nhịp, lúc thì lệch nhịp với các số đọc. Trong 3 s, phần cùng nhịp và phần lệch nhịp gần như triệt tiêu nhau, và $A$ tốt nhất thì nhỏ. Phần chồng khớp còn sót lại lên xuống theo $f$, và mỗi chỗ trũng của nó là một cực tiểu giả.

Phép kiểm `TestRingMap` cho LM xuất phát từ một lưới điểm, $A$ từ 0,1 đến 1,5 và $f$ từ 0,5 đến 4,5 Hz. Mọi điểm xuất phát có $f \le 3.1$ Hz đều tới cực tiểu thật. Các điểm từ 3,2 đến 3,8 Hz tới cực tiểu ở 3,469 Hz, còn các điểm từ 3,9 Hz trở lên tới cực tiểu ở 4,183 Hz. Biên độ xuất phát không làm thay đổi kết quả. Ranh giới giữa các thung lũng nằm sát các gờ của profile.

@fig:nlf-start vẽ toàn bộ bản đồ $\chi^2$ theo $f$ và $A$, cùng đường đi của LM từ điểm xuất phát xấu. Trong hình động, các thanh trượt đặt biên độ và tần số xuất phát. Hình chạy LM từ đó, vẽ đường đi và báo nơi nó dừng. Hãy thử $f = 3.15$ Hz rồi 3,2 Hz: dời điểm xuất phát 0,05 Hz làm đáp số dời đi 1,46 Hz.

::: figure fig:nlf-start {fig=f6-03-start width=1 interactive=nlf-start}
Khi bình phương của hàm sin tắt dần theo tần số $f$ và biên độ $A$, vẽ bằng các đường mức ở $\chi^2 = 200$, 800, 1600, 2300, 2427, 2600, 3500 và 5000. Các đường khép kín quanh cực tiểu thật gần $f = 2$ Hz, $A = 1$. Hai cực tiểu giả (chấm gần $A = 0.13$ và $A = 0.15$) nằm trong những hõm nông trên một nền gần như phẳng. Đường đi của LM từ $A = 0.5$, $f = 3.5$ Hz (màu nhấn) đi 19 bước vào hõm ở 3,469 Hz.
:::

## Thung lũng của MGH09

Loại rắc rối thứ hai là một thung lũng dài và gần như phẳng. Bài toán MGH09 của NIST lấy từ một bộ bài toán thử được dựng ra để làm khó các chương trình khớp [@more1981; @nist-strd-nonlinear]. Mười một số đọc của nó, ở $x$ từ 4 giảm dần tới 0,0625, theo một tỉ số của hai đa thức bậc hai:
$$ y = \frac{b_1 (x^2 + b_2 x)}{x^2 + b_3 x + b_4} . $$ {#eq:nlf-mgh09}
NIST xếp nó vào mức khó cao. Tổng bình phương được chứng nhận là $3.0750560385 \times 10^{-4}$, và các số đọc không kèm độ bất định, nên tổng bình phương thay chỗ cho $\chi^2$.

Từ điểm xuất phát thứ nhất của NIST, $(25, 39, 41.5, 39)$, LM hội tụ về các giá trị được chứng nhận. Nhưng nó mất 192 bước và từ chối thêm 193 bước. Tổng bình phương giảm từ 897,55 xuống 0,0104 trong 3 bước. Nó cần thêm 137 bước để xuống $7.14 \times 10^{-4}$, và 52 bước nữa để tới giá trị được chứng nhận. Dọc đường, $b_2$ leo lên 167,9 và $b_3$ lên 181,0, trong khi giá trị được chứng nhận của chúng là 0,19 và 0,12.

Nguyên nhân nằm ở mô hình. Khi $b_2$, $b_3$ và $b_4$ đều lớn, đường cong chủ yếu phụ thuộc vào tỉ số giữa chúng. Khi đó nhiều bộ tham số vẽ ra gần như cùng một đường cong, và $\chi^2$ hầu như không đổi dọc một thung lũng dài và cong. Tại đáp số, thung lũng vẫn còn đó: hệ số tương quan của $b_2$ và $b_4$ là 0,989. Ô (b) của @fig:nlf-mgh09 cho thấy bước đi chậm chạp đó.

Điểm xuất phát thứ hai của NIST, $(0.25, 0.39, 0.415, 0.39)$, nằm gần đáp số, và LM tới nơi sau 33 bước. Gauss-Newton từ cùng điểm đó hội tụ sau 97 bước về
$$ \mathbf{b} = (0.2254,\ -0.4148,\ -0.0245,\ -0.1780) , $$
với tổng bình phương $4.2367 \times 10^{-4}$. Đó là một cực tiểu địa phương thật. Độ cong của $\chi^2$ ở đó dương theo mọi hướng, vì các định thức con chính của ma trận đều dương. LM xuất phát từ đó không đi bước nào.

::: figure fig:nlf-mgh09 {fig=f6-03-mgh09 width=1}
Bài toán MGH09 của NIST. (a) Mười một số đọc trên trục logarit, đường cong ở các giá trị được chứng nhận (màu nhấn), và đường cong ở cực tiểu giả của Gauss-Newton từ điểm xuất phát thứ hai (nét đứt). Đường cong giả có một không điểm ở $x = 0.4148$ và một cực ở 0,4343 (đường chấm chấm), giữa hai số đọc ở 0,25 và 0,5. (b) Tổng bình phương dọc đường đi của LM từ điểm xuất phát thứ nhất, trên trục logarit, qua 192 bước. Đường nét đứt là giá trị được chứng nhận.
:::

Đường cong giả đi sát cả 11 số đọc. Tổng bình phương của nó chỉ lớn hơn giá trị được chứng nhận 38%. Khi không có độ bất định để so, không con số nào cho thấy phép khớp sai. Chính đường cong cho thấy điều đó. Giữa $x = 0.25$ và $x = 0.5$, nó rơi xuống không ở 0,4148 rồi vọt ra vô cùng ở 0,4343, như ô (a) cho thấy. Không có số đọc nào ở đó để ngăn nó lại.

## Quy tắc tránh bẫy

Không có quy tắc nào tìm được cực tiểu thấp nhất cho mọi mô hình. Những thói quen sau bắt được phần lớn các bẫy.

1. Xuất phát từ vật lí. Với hàm sin tắt dần, hãy đếm số lần các số đọc đổi dấu. Chúng đổi dấu 8 lần trong 2 s đầu, và một hàm cosin tần số $f$ đổi dấu $2f$ lần mỗi giây, nên $f \approx 2$ Hz.
2. Khớp từ nhiều điểm xuất phát, và giữ lại $\chi^2$ thấp nhất. Hai điểm xuất phát dừng ở hai chỗ khác nhau cho thấy có bẫy.
3. Khi biết độ bất định, hãy so $\chi^2$ với $\nu$. Một cực tiểu giả thường có $\chi^2/\nu$ lớn hơn 1 rất nhiều.
4. Vẽ đường cong đã khớp trên một lưới mịn, không chỉ tại các số đọc. Một cực hay một cú vọt bất thường giữa các số đọc sẽ hiện ra ngay.
5. Đếm số bước. Hàng trăm bước nghĩa là thung lũng phẳng. Khi đó hãy xem các hệ số tương quan của tham số, và tự hỏi mô hình có nhiều tham số hơn mức dữ liệu xác định được không.

## Khi nào nó thất bại

Nhiều điểm xuất phát chỉ giúp được nếu một trong số đó nằm trong đúng thung lũng. Với hai tham số, một lưới điểm xuất phát phủ kín bản đồ, như `TestRingMap` đã làm. Với bảy tham số, mười giá trị cho mỗi tham số thành ra $10^7$ phép khớp. Có những phương pháp tìm kiếm trên toàn không gian, nhưng không phương pháp nào hứa chắc được cực tiểu thấp nhất.

LM báo hội tụ khi bước kế tiếp, dù được nhận hay bị từ chối, không dời tham số nào quá $10^{-8}$ lần độ lớn của nó. Mỗi bước bị từ chối làm $\lambda$ tăng mười lần và làm bước sau ngắn lại. Vậy hội tụ nghĩa là các bước đã trở nên rất nhỏ, chứ không phải đã tới đáy. Trên một nền phẳng, hai điều đó không như nhau, và @sec:nlf-nist đếm xem cái giá phải trả là bao nhiêu chữ số. Chương trình báo hội tụ, chứ không báo thành công.

::: check chk:nlf-traps
1. Một phép khớp hàm sin tắt dần với độ bất định đã biết hội tụ với $\chi^2 = 900$ cho $\nu = 40$. Bạn nghi điều gì, và bạn làm gì tiếp theo?
2. Các số đọc của một hàm sin tắt dần trong 4 s đổi dấu 20 lần. Bạn chọn tần số xuất phát nào?
3. Vì sao một cực tiểu giả của MGH09 không bị phát hiện khi bạn chỉ nhìn tổng bình phương?
:::
