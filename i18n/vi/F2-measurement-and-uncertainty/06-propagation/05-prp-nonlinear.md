---
title: Nơi đường thẳng thất bại
source: content/F2-measurement-and-uncertainty/06-propagation/05-prp-nonlinear.md
source_hash: "0a2fa080"
translator: agent
reviewed_by: ""
---

Định luật lan truyền giữ số hạng đầu tiên của một khai triển Taylor và bỏ phần còn lại. Ở nơi đường cong uốn trên dải của một đầu vào, các số hạng bị bỏ trở nên quan trọng. Mục này đo độ lớn của chúng, tìm những nơi chúng quan trọng, và đưa ra một phép kiểm tra phát hiện chúng mà không cần phép tính vi phân.

## Số hạng bậc hai

Xét một đầu vào với ước lượng $x$ và một sai số $\delta$ có trung bình không và độ lệch chuẩn $u(x)$. Giữ thêm một số hạng của @eq:prp-taylor, $f(x + \delta) \approx f(x) + f'(x)\delta + \tfrac{1}{2} f''(x) \delta^2$. Có hai điều thay đổi.

- *Giá trị trung bình dịch đi.* Trung bình của $\delta^2$ là $u^2(x)$, nên trung bình của $f(x + \delta)$ vào khoảng $f(x) + \tfrac{1}{2} f''(x) u^2(x)$, không phải $f(x)$. Một đường cong uốn lên đẩy các đầu ra lên, tính trung bình.
- *Độ tản tăng lên.* Nếu sai số $\delta$ có phân bố chuẩn, phương sai của đầu ra, giữ tới các số hạng theo $u^4$, là [@jcgm2008gum]
$$ u^2(y) = f'^2 u^2 + \tfrac{1}{2} f''^2 u^4 + f' f''' u^4 , $$ {#eq:prp-second-order}
với mọi đạo hàm lấy tại $x$ và $u = u(x)$. Số hạng đầu là định luật. Hai số hạng kia là các hiệu chính, và chúng nhỏ khi $\lvert f'' \rvert u \ll \lvert f' \rvert$ và $\lvert f''' \rvert u^2 \ll \lvert f' \rvert$.

@eq:prp-second-order cần một đầu vào có phân bố chuẩn, vì nó dùng mômen bậc bốn của $\delta$. Nó vẫn bỏ các số hạng theo $u^6$. Ở nơi chúng cũng quan trọng, mô phỏng của Chương 11 thay thế tất cả các số hạng đó.

## Một tòa tháp ở 85 độ

Hàm tang tăng không giới hạn khi góc tiến tới 90 độ, và độ cong của nó còn tăng nhanh hơn. Ngắm một tòa tháp cao từ chân của nó là trường hợp mà đường thẳng thất bại.

::: example ex:prp-tower (Chiều cao của một tòa tháp ở 85 độ)
Từ $d = \qty{5.00}{m}$, ở đây coi là chính xác, đỉnh của một tòa tháp ở $\theta = 85^\circ$ với $u(\theta) = 0{,}5^\circ$, phân bố chuẩn. Tìm $H = d\tan\theta$ và $u(H)$ theo định luật, theo các bước $\pm u(\theta)$ và theo @eq:prp-second-order.

*Ước lượng.* $\tan 85^\circ$ gần 11,4, nên $H$ gần 57 m. Theo @eq:prp-best-angle, góc đóng góp $2 \times 0{,}0087/\sin 170^\circ$, khoảng 10 phần trăm, gần 6 m.

*Định luật.* $H = \qty{5.00}{m} \times \tan 85^\circ = \qty{57.1503}{m}$. Độ dốc là $c_\theta = d/\cos^2\theta = \qty{658.230}{m/rad}$, nên $u(H) = 658{,}230 \times \qty{0.0087266}{m} = \qty{5.7441}{m}$.

*Các bước.* $H(85{,}5^\circ) - H = \qty{+6.3808}{m}$ và $H(84{,}5^\circ) - H = \qty{-5.2233}{m}$. Hai bước khác nhau 20 phần trăm giá trị của định luật. Theo phép kiểm tra của Chương 5, đường thẳng đã thất bại (@sec:bdg-combining).

*Bậc hai.* Các đạo hàm tiếp theo là $f'' = 2d \tan\theta/\cos^2\theta = \qty{15047.2}{m/rad^2}$ và $f''' = \qty{517288}{m/rad^3}$. Giá trị trung bình dịch đi $\tfrac{1}{2} f'' u^2(\theta) = \tfrac{1}{2} \times 15047{,}2 \times 0{,}0087266^2\ \mathrm{m} = \qty{0.573}{m}$. Trong @eq:prp-second-order ba số hạng là 32,995, 0,657 và 1,975 m², nên $u(H) = \qty{5.969}{m}$, cao hơn định luật 3,9 phần trăm.

*Kiểm tra.* 100 000 góc mô phỏng, phân bố chuẩn quanh 85 độ với $u = 0{,}5$ độ, cho các chiều cao có trung bình 57,708 m, độ lệch chuẩn 6,006 m và trung vị 57,113 m. Giá trị trung bình nằm cao hơn $H$ 0,558 m, gần với độ dịch, và độ tản cao hơn định luật 4,6 phần trăm. @fig:prp-second-order cho thấy biểu đồ tần suất của chúng và @fig:prp-tower cho thấy các bước.
:::

::: figure fig:prp-second-order {fig=f2-06-second-order width=1}
Các chiều cao của tòa tháp của @ex:prp-tower từ 100 000 góc mô phỏng, phân bố chuẩn quanh 85 độ với độ lệch chuẩn 0,5 độ. (a) Biểu đồ tần suất của các chiều cao từ 40 đến 80 m. Nó có một đuôi dài hơn về bên phải. Một đường cong chuẩn với trung bình 57,15 m và độ lệch chuẩn 5,74 m của định luật được vẽ chồng lên. Các dấu đánh dấu trung vị, 57,11 m, và trung bình, 57,71 m. (b) Độ lệch chuẩn của các chiều cao theo ba phương pháp dưới dạng các cột: định luật, 5,74 m; quy tắc bậc hai, 5,97 m; mô phỏng, 6,01 m.
:::

::: figure fig:prp-tower {fig=f2-06-tower width=1}
Hai nơi đường thẳng thất bại. (a) Chiều cao $H = d \tan\theta$ với $d = \qty{5}{m}$ theo góc từ 80 đến 88 độ, cùng tiếp tuyến tại 85 độ. Một dải $\pm 0{,}5$ độ đi lên tới đường cong và tới tiếp tuyến. Đường cong cho $+6{,}38$ và $-5{,}22$ m, tiếp tuyến cho $\pm 5{,}74$ m. (b) Tốc độ $v = s/t$ với $s = \qty{1}{m}$ theo thời gian từ 0,03 đến 0,09 s, cùng tiếp tuyến tại 0,050 s. Một dải $\pm \qty{0.010}{s}$ cho $+5{,}0$ và $-3{,}3$ m/s trên đường cong, $\pm 4{,}0$ m/s trên tiếp tuyến.
:::

## Một thời gian ngắn và một đỉnh phẳng

Hai nơi nữa vi phạm các điều kiện của @sec:prp-one-input.

*Gần một số không của đầu vào.* Một quả bóng đi qua hai cổng cách nhau 1,00 m trong $t = \qty{0.050}{s}$, bấm giờ với $u(t) = \qty{0.010}{s}$. Tốc độ là $v = s/t = \qty{20}{m/s}$, và định luật cho $u(v) = s\, u(t)/t^2 = \qty{4.0}{m/s}$. Các bước cho $+5{,}0$ và $-3{,}3$ m/s, như trong @fig:prp-tower. Độ bất định tương đối của $t$ là 20 phần trăm, nên điều kiện $\lvert p \rvert u_\mathrm{r}(t) \ll 1$ của @sec:prp-products không thỏa mãn. Hãy báo cáo hai bước, hoặc bấm giờ một quãng đường dài hơn.

*Ở nơi độ dốc bằng không.* Tại $\theta = 90^\circ$, $\sin\theta$ có độ dốc bằng không, và định luật cho $u = 0$. Đầu ra vẫn thay đổi: $1 - \sin 89{,}5^\circ = 3{,}8 \times 10^{-5}$. Số hạng đầu của @eq:prp-second-order bằng không, và số hạng thứ hai cho $u = \lvert f'' \rvert u^2/\sqrt{2} = 5{,}4 \times 10^{-5}$. Đầu ra chỉ thay đổi theo một chiều, đi xuống, nên giá trị trung bình của nó dịch đi nhiều bằng độ tản của nó.

## Phép kiểm tra

Các bước của Chương 5 là phép kiểm tra cho cả ba trường hợp. Tính $f(x + u)$ và $f(x - u)$ lần lượt cho từng đầu vào, với các đầu vào khác ở ước lượng của chúng, và so sánh các thay đổi với $\pm \lvert c_i \rvert u(x_i)$:

1. Nếu cả hai thay đổi khớp với định luật tới vài phần trăm, định luật đúng với đầu vào đó.
2. Nếu chúng khác nhau quá khoảng 10 phần trăm, như với tòa tháp, đường thẳng thất bại. Hãy dùng @eq:prp-second-order cho một đầu vào có phân bố chuẩn, hoặc mô phỏng của Chương 11.
3. Nếu cả hai thay đổi cùng dấu, độ dốc gần bằng không, như với hàm sin ở 90 độ. Ở đó định luật có thể sai với một mức lớn tùy ý.

Phép kiểm tra tốn hai lần tính mô hình cho mỗi đầu vào và không cần đạo hàm nào. Hãy biến nó thành một phần của mọi bảng tổng hợp.

::: check chk:prp-nonlinear
1. Với $y = x^2$, $x = 0$ và $u(x) = 0{,}1$, định luật cho $u(y)$ bằng bao nhiêu? Các bước cho gì?
2. Tìm độ dịch của giá trị trung bình của $y = e^x$ với $x = 0$ và $u(x) = 0{,}2$.
3. Một tòa tháp được ngắm ở 60 độ với $u(\theta) = 0{,}5$ độ. Tính hai bước của $\tan\theta$ và cho biết định luật có đúng không.
:::
