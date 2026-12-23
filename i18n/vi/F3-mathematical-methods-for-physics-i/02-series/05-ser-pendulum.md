---
title: Chu kì của con lắc
source: content/F3-mathematical-methods-for-physics-i/02-series/05-ser-pendulum.md
source_hash: "97f717ca"
translator: agent
reviewed_by: ""
---

Bây giờ ta đem mọi công cụ của chương ra giải một bài toán: chu kì của con lắc ở biên độ bất kì. Vật lí phổ thông có $T_0 = 2\pi\sqrt{L/g}$, và M2, Chương 1 thêm hiệu chỉnh đầu tiên $\theta_0^2/16$. Mục này viết chu kì chính xác dưới dạng tích phân, khai triển thành chuỗi, rồi tìm xem biên độ lớn đến đâu thì vẫn còn là nhỏ.

## Chu kì dưới dạng tích phân

Một vật nhỏ khối lượng $m$ treo trên một sợi dây nhẹ chiều dài $L$. Góc lệch so với phương thẳng đứng là $\theta$, và vật được thả không vận tốc đầu ở biên độ $\theta_0$ (@fig:ser-pendulum-geometry). Tốc độ của vật là $L\dot\theta$, còn độ cao so với điểm thấp nhất là $L(1 - \cos\theta)$. Năng lượng được bảo toàn, nên năng lượng ở góc $\theta$ bằng năng lượng lúc thả:
$$ \frac12 m L^2 \dot\theta^2 - m g L\cos\theta = -m g L\cos\theta_0 . $$ {#eq:ser-pendulum-energy}
Giải ra tốc độ góc:
$$ \dot\theta = \sqrt{\frac{2g}{L}}\,\sqrt{\cos\theta - \cos\theta_0} . $$
Vật đi từ $\theta = 0$ đến $\theta_0$ trong một phần tư chu kì. Trong thời gian $\mathrm{d}t$, góc thay đổi $\mathrm{d}\theta = \dot\theta\,\mathrm{d}t$, nên $\mathrm{d}t = \mathrm{d}\theta/\dot\theta$, và một phần tư chu kì là tổng của những khoảng thời gian này:
$$ T = 4\sqrt{\frac{L}{2g}} \int_0^{\theta_0} \frac{\mathrm{d}\theta}{\sqrt{\cos\theta - \cos\theta_0}} . $$ {#eq:ser-period-angle}
Công thức này chính xác với mọi biên độ dưới $180^\circ$. Ta chưa hề dùng quy tắc góc nhỏ.

::: figure fig:ser-pendulum-geometry {fig=f3-02-pendulum-geometry width=0.85}
Một con lắc chiều dài $L$ với một vật khối lượng $m$, được thả không vận tốc đầu ở biên độ $\theta_0$. Ở góc $\theta$, vật ở thấp hơn điểm thả một đoạn $L(\cos\theta - \cos\theta_0)$ (màu nhấn) và có tốc độ $L\dot\theta$.
:::

Tích phân ở @eq:ser-period-angle, nếu để nguyên, thì khó tính. Ở đầu mút $\theta = \theta_0$, căn ở mẫu số bằng không và hàm dưới dấu tích phân tiến ra vô cùng. Vật dừng lại ở đó, và nó nấn ná khá lâu gần điểm quay lui. Tích phân vẫn hữu hạn, nhưng cả máy tính lẫn chuỗi đều gặp khó khi hàm dưới dấu tích phân vô hạn.

## Một biến tốt hơn

Hai đẳng thức lượng giác gỡ được khó khăn này. Viết $\cos\theta = 1 - 2\sin^2(\theta/2)$, và đặt
$$ \kappa = \sin\frac{\theta_0}{2} . $$ {#eq:ser-kappa}
Khi đó $\cos\theta - \cos\theta_0 = 2\left(\kappa^2 - \sin^2(\theta/2)\right)$. Bây giờ đổi biến từ $\theta$ sang một góc mới $\varphi$ với $\sin(\theta/2) = \kappa\sin\varphi$. Khi $\theta$ đi từ 0 đến $\theta_0$, $\varphi$ đi từ 0 đến $\pi/2$. Hai thừa số của căn trở thành $\kappa^2 - \kappa^2\sin^2\varphi = \kappa^2\cos^2\varphi$, và lấy vi phân hai vế của phép thế ta được $\tfrac12\cos(\theta/2)\,\mathrm{d}\theta = \kappa\cos\varphi\,\mathrm{d}\varphi$. Thay vào, các thừa số $\kappa\cos\varphi$ triệt tiêu:
$$ T = \frac{2T_0}{\pi} \int_0^{\pi/2} \frac{\mathrm{d}\varphi}{\sqrt{1 - \kappa^2 \sin^2\varphi}} . $$ {#eq:ser-period-integral}
Bạn sẽ tự làm từng bước trong @exr:ser-large-amplitude. Hàm dưới dấu tích phân bây giờ hữu hạn ở mọi nơi, đi từ 1 tại $\varphi = 0$ đến $1/\cos(\theta_0/2)$ tại $\varphi = \pi/2$. Thừa số $2/\pi$ biến tích phân thành một giá trị trung bình: $T/T_0$ là trung bình của hàm dưới dấu tích phân trên khoảng từ 0 đến $\pi/2$ (@fig:ser-integrand). Với biên độ nhỏ, $\kappa$ nhỏ, hàm dưới dấu tích phân gần bằng 1 ở mọi nơi, và $T = T_0$. Tích phân này có tên là tích phân eliptic đầy đủ loại một; ở đây ta không cần đến cái tên ấy.

::: figure fig:ser-integrand {fig=f3-02-integrand width=0.85}
Hàm dưới dấu tích phân $1/\sqrt{1 - \kappa^2\sin^2\varphi}$ của @eq:ser-period-integral theo $\varphi$ từ 0 đến $\pi/2$, với các biên độ $30^\circ$, $90^\circ$ và $150^\circ$. Mỗi đường nằm ngang (màu nhấn) là trung bình của đường cong tương ứng, tức là tỉ số $T/T_0$: 1,017, 1,180 và 1,762.
:::

## Chuỗi

Giờ ta khai triển. Hàm dưới dấu tích phân là $(1 - u)^{-1/2}$ với $u = \kappa^2\sin^2\varphi$, và chuỗi nhị thức @eq:ser-binomial với $n = -\tfrac12$ cho
$$ \frac{1}{\sqrt{1 - u}} = 1 + \frac12 u + \frac38 u^2 + \frac{5}{16} u^3 + \dots $$
Lấy trung bình từng số hạng theo $\varphi$. Trung bình của $\sin^2\varphi$, $\sin^4\varphi$ và $\sin^6\varphi$ trên khoảng từ 0 đến $\pi/2$ là $\tfrac12$, $\tfrac38$ và $\tfrac{5}{16}$, nên
$$ \frac{T}{T_0} = 1 + \frac14\kappa^2 + \frac{9}{64}\kappa^4 + \frac{25}{256}\kappa^6 + \dots $$ {#eq:ser-period-kappa}
Đây đã là một chuỗi dùng được, với tham số nhỏ $\kappa = \sin(\theta_0/2)$. Tại $30^\circ$, $\kappa = 0{,}2588$, và ba số hạng cho $1{,}017378$; giá trị chính xác là $1{,}017409$.

Chuỗi theo chính biên độ có ích hơn trong thực tế. Khai triển $\kappa^2 = \sin^2(\theta_0/2)$ bằng @eq:ser-sin: $\kappa^2 = \theta_0^2/4 - \theta_0^4/48 + \dots$, và $\kappa^4 = \theta_0^4/16 + \dots$ Gom các lũy thừa của $\theta_0$. Số hạng chứa $\theta_0^4$ có hệ số $-\tfrac{1}{192} + \tfrac{9}{1024} = \tfrac{11}{3072}$, và
$$ T = T_0\left(1 + \frac{\theta_0^2}{16} + \frac{11\,\theta_0^4}{3072} + \frac{173\,\theta_0^6}{737280} + \dots\right) , $$ {#eq:ser-period-series}
với $\theta_0$ tính bằng radian. Tham số nhỏ là $\theta_0$, bậc dẫn đầu là $T_0$, và hiệu chỉnh đầu tiên là $\theta_0^2/16$, số hạng của M2, Chương 1. Hiệu chỉnh không có số hạng bậc nhất theo $\theta_0$. Lệch sang trái hay sang phải cùng một góc thì chu kì như nhau, nên chỉ có các lũy thừa chẵn.

::: example ex:ser-pendulum-thirty (Con lắc ở ba mươi độ)
Một con lắc chiều dài $L = \qty{1.00}{m}$ được thả ở $\theta_0 = 30^\circ$. Tìm chu kì của con lắc, và cho biết chu kì này dài hơn chu kì dao động nhỏ bao nhiêu.

*Ước lượng.* Hiệu chỉnh là $\theta_0^2/16$ với $\theta_0 \approx 0{,}5$ rad: khoảng $0{,}25/16$, gần 1,6 phần trăm.

*Bậc dẫn đầu.* $T_0 = 2\pi\sqrt{L/\const{g}} = \qty{2.006}{s}$.

*Chuỗi.* Tính bằng radian, $\theta_0 = 0{,}5236$, nên $\theta_0^2/16 = 0{,}017135$ và $11\theta_0^4/3072 = 0{,}000269$. Chuỗi cho $T/T_0 = 1{,}017404$, và $T = (\qty{2.006}{s})(1{,}017404) = \qty{2.041}{s}$.

*Kiểm tra.* Giá trị chính xác từ @eq:ser-period-integral là $T/T_0 = 1{,}017409$, và chuỗi đến hiệu chỉnh thứ hai đúng đến 5 phần triệu. Chu kì dài hơn $T_0$ 1,7 phần trăm, tức \qty{0.035}{s} trong mỗi dao động. Bấm giờ bằng tay, chính xác cỡ \qty{0.1}{s}, thì không nhận ra điều này trong một chu kì, nhưng quay video chậm vài chu kì thì được (@sec:ser-pendulum-lab).
:::

## Mỗi bậc tốt đến đâu?

@fig:ser-period-series so sánh chuỗi với chu kì chính xác, còn bảng dưới đây ghi các con số. Các giá trị chính xác lấy từ tích phân, tính bằng quy tắc điểm giữa với vài điểm, hoặc bằng phương pháp ở phần sau.

| $\theta_0$ | $T/T_0$ chính xác | $1 + \theta_0^2/16$ | thêm $11\theta_0^4/3072$ |
| --- | --- | --- | --- |
| $10^\circ$ | 1,001907 | 1,001904 | 1,001907 |
| $30^\circ$ | 1,017409 | 1,017135 | 1,017404 |
| $60^\circ$ | 1,073182 | 1,068539 | 1,072845 |
| $90^\circ$ | 1,180341 | 1,154213 | 1,176012 |

Vậy quy tắc $T = T_0$ đúng đến 0,1 phần trăm cho tới $7{,}2^\circ$, và đến 1 phần trăm cho tới $22{,}8^\circ$. Với hiệu chỉnh đầu tiên, chu kì đúng đến 0,1 phần trăm cho tới $42^\circ$ và đến 1 phần trăm cho tới $74^\circ$. Với hiệu chỉnh thứ hai, các giới hạn này dời đến $73^\circ$ và $106^\circ$. Mỗi số hạng mở rộng thêm khoảng biên độ dùng được, nhưng càng về sau càng ít.

::: figure fig:ser-period-series {fig=f3-02-period-series width=1}
(a) Tỉ số $T/T_0$ theo biên độ từ $0^\circ$ đến $180^\circ$: chu kì chính xác (nét liền), chuỗi đến $\theta_0^2$ và đến $\theta_0^4$ (nét đứt, hai kiểu nét), và $T = T_0$ (nét chấm). Đường cong chính xác tiến ra vô cùng tại $180^\circ$; các chuỗi vẫn hữu hạn. (b) Sai số tương đối của hai chuỗi tính bằng phần trăm, trên thang logarit. Hai đường cắt mức 1 phần trăm (màu nhấn) tại $74^\circ$ và $106^\circ$.
:::

Gần $180^\circ$, chuỗi không còn dùng được. Gắn con lắc vào một thanh cứng rồi thả ở tư thế lộn ngược, nó sẽ đứng cân bằng mãi ở đó, nên chu kì là vô hạn. Mà không đa thức nào theo $\theta_0$ lại vô hạn tại một góc hữu hạn. Nói theo @sec:ser-taylor, chuỗi của $T/T_0$ theo $\theta_0$ có bán kính hội tụ $\pi$. Gần đầu mút đó phải dùng một phép gần đúng khác, và bạn sẽ tìm ra nó trong @exr:ser-large-amplitude.

## Chu kì chính xác bằng AGM

Gauss đã tìm ra một cách nhanh để tính @eq:ser-period-integral chính xác đến bao nhiêu chữ số tùy ý. Bắt đầu với $a_0 = 1$ và $b_0 = \cos(\theta_0/2)$. Rồi thay hai số bằng trung bình cộng và trung bình nhân của chúng:
$$ a_{n+1} = \frac{a_n + b_n}{2} , \qquad b_{n+1} = \sqrt{a_n b_n} . $$ {#eq:ser-agm}
Hai dãy gặp nhau ở một giới hạn chung, trung bình cộng-nhân $\mathrm{AGM}(1, \cos(\theta_0/2))$, và
$$ \frac{T}{T_0} = \frac{1}{\mathrm{AGM}(1, \cos(\theta_0/2))} . $$ {#eq:ser-period-agm}
Tại $90^\circ$, $b_0 = 0{,}707107$. Bước đầu tiên cho $0{,}853553$ và $0{,}840896$, bước thứ hai cho $0{,}847225$ và $0{,}847201$, còn sau bước thứ ba cả hai đều bằng $0{,}8472131$, khớp đến mười chữ số. Vậy $T/T_0 = 1/0{,}8472131 = 1{,}180341$. Số chữ số đúng tăng gấp đôi sau mỗi bước. Ba bước cho mười chữ số tại $90^\circ$, và năm bước là đủ tại $170^\circ$. Trong @exr:ser-go-period bạn sẽ lập trình phương pháp này và so sánh với chuỗi.

::: simulation sim:ser-taylor (Chuỗi và chu kì bằng một chương trình) {sim=taylor}
Chương trình cộng các chuỗi của $\sin x$, $\cos x$, $e^x$, $(1 + x)^n$ và $\ln(1 + x)$ từng số hạng một, và kiểm tra rằng mỗi sai số nằm dưới cận của @eq:ser-remainder-bound. Các tổng riêng trong @sec:ser-taylor và @sec:ser-error lấy từ chương trình này. Với con lắc, chương trình tìm $T/T_0$ theo bốn cách: bằng AGM, bằng quy tắc điểm giữa với 8 điểm trên @eq:ser-period-integral, bằng cách giải phương trình chuyển động từng bước một với 1000 bước trong mỗi chu kì $T_0$, và bằng chuỗi. Ba cách đầu khớp nhau đến 10 chữ số tại mỗi biên độ từ $5^\circ$ đến $90^\circ$; tại $90^\circ$ chúng cho $1{,}180341$. Chương trình cũng tìm các giới hạn của bảng: $7{,}2^\circ$ và $22{,}8^\circ$ cho $T = T_0$, $42^\circ$ và $74^\circ$ với hiệu chỉnh đầu tiên, và $73^\circ$ và $106^\circ$ với hiệu chỉnh thứ hai. Trên trang web, @fig:ser-swing-apart chạy cùng chương trình này.
:::

## Lời đáp cho dự đoán

Bây giờ hãy quay lại @fig:ser-predict. Bốn con lắc không giữ được cùng nhịp. Chu kì của chúng dài hơn $T_0$ 0,19 phần trăm tại $10^\circ$, 1,7 phần trăm tại $30^\circ$, 7,3 phần trăm tại $60^\circ$ và 18 phần trăm tại $90^\circ$. Mỗi dao động, con lắc thả ở $90^\circ$ tụt lại 18 phần trăm chu kì. Chưa đầy ba dao động, nó đã chuyển động ngược chiều với con lắc ở $10^\circ$ (@fig:ser-swing-apart). Trong bốn biên độ, chỉ $10^\circ$ nằm dưới giới hạn 1 phần trăm là $22{,}8^\circ$. Nếu bạn đoán rằng $30^\circ$ vẫn là một góc nhỏ, bạn đã gần đúng: sai số ở đó là 1,7 phần trăm.

::: figure fig:ser-swing-apart {fig=f3-02-swing-apart width=1 interactive=small-angle}
Góc $\theta$ theo thời gian từ 0 đến $5T_0$ với các con lắc thả ở $10^\circ$ và $90^\circ$, chia cho biên độ để cả hai cùng bắt đầu từ 1. Chuyển động chính xác (nét liền) và chuyển động góc nhỏ $\cos(2\pi t/T_0)$ (nét đứt). Tại $t = 3{,}3\,T_0$, sau 2,8 chu kì của chính nó, con lắc ở $90^\circ$ chậm hơn con lắc ở $10^\circ$ nửa chu kì (dấu màu nhấn). Trên trang web, bạn chọn biên độ bằng thanh trượt và xem hai con lắc dao động cạnh nhau.
:::

Cũng từ những con số này, người thợ đồng hồ biết phải làm gì. Nếu quả lắc hôm nay dao động $3^\circ$, hôm sau $4^\circ$, thì chu kì thay đổi một tỉ lệ $(\theta_4^2 - \theta_3^2)/16$, với các góc tính bằng radian, và đồng hồ chạy chậm \qty{11.5}{s} mỗi ngày. Huygens thấy vấn đề này năm 1673 và cho quả nặng chuyển động trên một đường cycloid thay vì một đường tròn, một đường cong mà trên đó chu kì không phụ thuộc vào biên độ [@huygens1986]. Những người thợ đồng hồ sau này vẫn dùng đường tròn, nhưng giữ cho biên độ nhỏ và ổn định.

::: check chk:ser-pendulum
1. Một chiếc xích đu ở sân chơi là một con lắc với $L = \qty{2.5}{m}$. Tìm $T_0$, và chu kì ở $45^\circ$ bằng chuỗi @eq:ser-period-series đến hiệu chỉnh thứ hai.
2. Đến biên độ nào thì chu kì còn cách $T_0$ không quá 0,5 phần trăm? Dùng hiệu chỉnh đầu tiên.
3. Tính bằng tay một bước của @eq:ser-agm tại $60^\circ$. $1/a_1$ sát với tỉ số chính xác $1{,}073182$ đến đâu?
:::
