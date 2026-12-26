---
title: Độ bất định của hệ số góc
source: content/F2-measurement-and-uncertainty/09-straight-line-fit/04-lsq-parameter-uncertainty.md
source_hash: "dc36f963"
translator: agent
reviewed_by: ""
---

Phép khớp cho một hệ số góc và một tung độ gốc, nhưng một kết quả cần có độ bất định. Nếu lặp lại sáu lần dao động, bạn sẽ có sáu chu kì mới và một đường thẳng mới. Độ lớn của những dịch chuyển đó, và cách hai thông số dịch chuyển cùng nhau, chính là độ bất định của phép khớp.

## Hệ số góc là một tổng có trọng số của các số đọc

Xem lại @eq:lsq-b-w. Số hạng chứa $\bar{y}_\mathrm{w}$ biến mất, vì $\sum w_i (x_i - \bar{x}_\mathrm{w}) = 0$, nên hệ số góc là một tổ hợp tuyến tính của các số đọc,
$$ B = \sum_{i=1}^{n} c_i\, y_i , \qquad c_i = \frac{w_i (x_i - \bar{x}_\mathrm{w})}{S_{xx}} . $$ {#eq:lsq-b-sum}
Các $x_i$ và các trọng số là những số cố định, nên mỗi $c_i$ là một hệ số độ nhạy. Khi sai số của các $y_i$ độc lập, định luật lan truyền (@eq:prp-law) cho
$$ u^2(B) = \sum_i c_i^2\, u^2(y_i) = \sum_i \frac{w_i^2 (x_i - \bar{x}_\mathrm{w})^2}{S_{xx}^2} \cdot \frac{1}{w_i} = \frac{1}{S_{xx}} . $$ {#eq:lsq-u-b}
Hệ số góc được biết tốt khi các điểm trải xa dọc theo $x$ và có trọng số lớn. Một điểm nằm tại $\bar{x}_\mathrm{w}$ có $c_i = 0$ và không đóng góp gì cho hệ số góc.

Tung độ gốc là $A = \bar{y}_\mathrm{w} - B \bar{x}_\mathrm{w}$, cũng là một tổ hợp tuyến tính, với các hệ số $a_i = w_i/W - \bar{x}_\mathrm{w} c_i$. Cũng định luật ấy, với $\sum_i c_i = 0$, cho
$$ u^2(A) = \frac{1}{W} + \frac{\bar{x}_\mathrm{w}^2}{S_{xx}} . $$ {#eq:lsq-u-a}
Số hạng thứ nhất là độ bất định của trung bình có trọng số của các $y_i$. Số hạng thứ hai mang sai số của hệ số góc từ trọng tâm về đến $x = 0$.

## Hiệp phương sai của hệ số góc và tung độ gốc

$A$ và $B$ được tính từ cùng các số đọc, nên sai số của chúng không độc lập. Hiệp phương sai của hai tổ hợp tuyến tính của các đầu vào độc lập là $\sum_i a_i c_i u^2(y_i)$ (@sec:cov-law). Ở đây
$$ u(A, B) = \sum_i \left( \frac{w_i}{W} - \bar{x}_\mathrm{w} c_i \right) \frac{c_i}{w_i} = -\frac{\bar{x}_\mathrm{w}}{S_{xx}} . $$ {#eq:lsq-u-ab}
Đây là **hiệp phương sai của các tham số khớp**, và dấu của nó ngược với dấu của $\bar{x}_\mathrm{w}$. Khi các điểm nằm ở $x$ dương, một đường quá dốc vẫn phải đi qua trọng tâm, nên nó cắt trục $x = 0$ quá thấp. Quá dốc đi đôi với quá thấp, và hệ số tương quan $r(A, B) = u(A, B)/[u(A)\, u(B)]$ âm.

Ba công thức này giả thiết rằng các $u(y_i)$ đã biết. Thường thì bạn chỉ biết rằng mọi điểm có chung một $\sigma$ chưa biết. Khi đó hãy khớp với trọng số bằng nhau, $w_i = 1$, và ước lượng $\sigma$ từ độ tản quanh đường thẳng:
$$ s = \sqrt{\frac{\sum_i d_i^2}{n - 2}} . $$ {#eq:lsq-s}
Số chia là $n - 2$, không phải $n$, vì đường thẳng đã được khớp với chính các điểm ấy bằng hai tham số. Khi đó $u^2(B) = s^2/S_{xx}$, $u^2(A) = s^2 (1/n + \bar{x}^2/S_{xx})$ và $u(A, B) = -\bar{x} s^2/S_{xx}$, với $S_{xx} = \sum (x_i - \bar{x})^2$. Với lò xo của @ex:lsq-spring, $s = \qty{1.40}{mm}$, nên $u(B) = \qty{0.0044}{m/kg}$, $u(A) = \qty{0.0015}{m}$ và $r(A, B) = -0{,}90$. Hệ số góc qua hai điểm mút chênh với phép khớp 0,003 m/kg, nhỏ hơn $u(B)$. Với chỉ 3 bậc tự do, bản thân $s$ có độ bất định khoảng 40 phần trăm, vấn đề mà Chương 10 xử lí.

## Một đám mây đường thẳng

Một công thức độ bất định có thể được kiểm tra bằng mô phỏng. @fig:lsq-cloud tạo 2000 bộ sáu chu kì mới từ đường thẳng thật của con lắc, với cùng $u(T^2)$, và khớp từng bộ. 2000 cặp $(A, B)$ tạo thành một đám mây nghiêng, và elip của nó suy ra từ $u(A)$, $u(B)$ và $u(A, B)$. Hệ số tương quan mẫu của đám mây là $-0{,}879$, và @eq:lsq-u-ab dự đoán $-0{,}879$ cho các điểm này.

::: figure fig:lsq-cloud {fig=f2-09-cloud width=1 interactive=lsq-cloud}
Các phép khớp lại mô phỏng của con lắc: 2000 bộ sáu giá trị $T^2$, mỗi bộ được khớp với trọng số của @ex:lsq-pendulum-weighted. (a) Tung độ gốc $A$ theo hệ số góc $B$ của mỗi phép khớp, vẽ bằng các chấm nhỏ. Elip độ bất định chuẩn lấy từ @eq:lsq-u-b, @eq:lsq-u-a và @eq:lsq-u-ab. Đám mây là một elip hẹp đi xuống từ trên bên trái sang dưới bên phải. (b) Cũng các phép khớp ấy, với tung độ gốc đọc tại trọng tâm có trọng số, $\bar{x}_\mathrm{w} = 0{,}737$ m, thay vì tại $L = 0$. Đám mây là một elip đứng thẳng, hẹp hơn theo tung độ gốc hai lần. Trong hình động, một thanh trượt đặt số phép khớp lại, từ 100 đến 5000, và một thanh trượt khác bật hoặc tắt việc dời gốc về trọng tâm.
:::

Độ nghiêng phụ thuộc vào chỗ bạn đặt gốc của $x$. Dời gốc về trọng tâm có trọng số, $x' = x - \bar{x}_\mathrm{w}$. Khi đó tung độ gốc của đường thẳng mới là $\bar{y}_\mathrm{w}$, với $u^2 = 1/W$, và $u(A', B) = 0$ theo @eq:lsq-u-ab. Dời gốc về trọng tâm làm hai tham số độc lập, như hình (b) của @fig:lsq-cloud cho thấy, và cũng làm các tổng của @eq:lsq-b-w an toàn khi tính trên máy.

## Dải của đường thẳng

Người ta thường khớp một đường thẳng để dự đoán. Tại một $x_0$ bất kì nó cho $y_0 = A + B x_0$. Cả $A$ và $B$ đều tham gia, nên định luật có hiệp phương sai (@eq:cov-law) cho
$$ u^2(y_0) = u^2(A) + x_0^2\, u^2(B) + 2 x_0\, u(A, B) = \frac{1}{W} + \frac{(x_0 - \bar{x}_\mathrm{w})^2}{S_{xx}} . $$ {#eq:lsq-band}
Dạng thứ hai suy ra từ ba công thức ở trên. Dải $\pm u(y_0)$ hẹp nhất tại trọng tâm, nơi nó bằng độ bất định của trung bình có trọng số, và rộng dần về hai phía (@fig:lsq-band). Một đường thẳng được biết tốt nhất ở giữa dữ liệu của nó và kém nhất ở xa bên ngoài.

::: figure fig:lsq-band {fig=f2-09-band width=1 interactive=lsq-band}
Dải của đường thẳng có trọng số của con lắc, từ $L = 0$ đến $L = 2$ m. (a) Sáu điểm và đường thẳng, với dải $\pm u(y_0)$ vẽ rộng gấp năm mươi lần để có thể nhìn thấy. (b) $u(y_0)$ theo $L$: một đường cong có điểm thấp nhất, 0,0029 s², tại trọng tâm có trọng số 0,737 m. Nó tăng lên 0,0060 s² tại $L = 0$ và 0,0096 s² tại $L = 2$ m. Một đường cong nét đứt vẽ $u(y_0)$ khi bỏ qua hiệp phương sai; nó nằm trên đường cong đúng với mọi $L > 0$. Trong hình động, một thanh trượt di chuyển $x_0$ và đọc ra $u(y_0)$.
:::

::: example ex:lsq-predict (Dự đoán có và không có hiệp phương sai)
Dự đoán $T^2$ của con lắc tại $L_0 = \qty{2.000}{m}$, xa hơn chiều dài lớn nhất, từ phép khớp có trọng số của @ex:lsq-pendulum-weighted. So sánh $u(T^2_0)$ khi có và khi không có hiệp phương sai.

*Ước lượng.* $T^2 \approx 0{,}33 + 4{,}02 \times 2 = 8{,}37$ s². Điểm này cách trọng tâm 1,26 m, nên dải ở đó rộng hơn bên trong vùng dữ liệu.

*Giải.* Phép khớp có $u(A) = \qty{0.0060496}{s^2}$, $u(B) = \qty{0.0072147}{s^2/m}$ và $u(A, B) = \qty{-3.8344e-5}{s^4/m}$, nên $r(A, B) = -0{,}879$. Khi đó $T^2_0 = 0{,}32679 + 4{,}02241 \times 2{,}000 = \qty{8.37161}{s^2}$. Ba số hạng của @eq:lsq-band là $3{,}660 \times 10^{-5}$, $2{,}0821 \times 10^{-4}$ và $-1{,}5338 \times 10^{-4}$ s⁴, nên
$$ u(T^2_0) = \sqrt{9.143 \times 10^{-5}} = \qty{0.00956}{s^2} . $$
Bỏ qua hiệp phương sai thì tổng là $2{,}448 \times 10^{-4}$ s⁴, và $u = \qty{0.01565}{s^2}$.

*Kiểm tra.* Dạng thứ hai của @eq:lsq-band cho $1/119749 + (2{,}000 - 0{,}73665)^2/19211{,}45 = 9{,}143 \times 10^{-5}$ s⁴, cùng kết quả.

*Ý nghĩa.* Bỏ qua hiệp phương sai thì độ bất định lớn quá 64 phần trăm. Sai lệch này lớn, và không phải lúc nào cũng nghiêng về phía an toàn: với một dự đoán tại $x_0$ âm, bỏ qua hiệp phương sai làm $u$ quá nhỏ. Hãy báo cáo $u(A, B)$, hoặc hệ số tương quan, cùng mọi đường thẳng đã khớp.
:::

::: check chk:lsq-parameter-uncertainty
1. Bốn điểm có cùng $u = 0{,}1$ nằm tại $x = 1$, 2, 3 và 4. Tìm $u(B)$, $u(A)$ và $r(A, B)$.
2. Phải thêm điểm thứ năm ở đâu để giảm $u(B)$ nhiều nhất, và ở đâu để giảm $u(y_0)$ tại $x_0 = 2{,}5$?
3. Vì sao $u(A, B) = 0$ khi các $x_i$ được đo từ trọng tâm có trọng số của chúng?
:::
