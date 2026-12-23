---
title: "Thực hành: đo hai hiệu chính"
source: content/F2-measurement-and-uncertainty/12-systematic-errors/07-sys-amplitude-lab.md
source_hash: "b076ecad"
translator: agent
reviewed_by: ""
---

Hai bài thực hành của cuốn sách này kết thúc bằng một hiệu chính lấy từ một mô hình. Con lắc điện thoại của Chương 5 dùng thừa số $(1 + \theta_0^2/16)$ cho biên độ của nó (@sec:bdg-pendulum-lab). Viên bi rơi của Chương 8 đọc thấp một lượng bằng thời gian âm thanh lúc chạm sàn đi tới điện thoại (@sec:cmb-free-fall-lab). Bài thực hành này đo cả hai hiệu ứng bằng cách thay đổi mỗi lần một điều kiện, phép thử thứ nhất của @sec:sys-finding. Con lắc dao động ở năm biên độ, và điện thoại nghe viên bi từ ba độ cao.

::: lab lab:sys-corrections (Đo hai hiệu chính) {kind=home kit=phone}
*Mục tiêu.* Đo sự thay đổi của chu kì theo biên độ và độ trễ của âm thanh theo vị trí của điện thoại. Tìm $g$ hai lần, không còn cả hai hiệu ứng, và kiểm tra hai kết quả với nhau.

*Dụng cụ.* Con lắc điện thoại của Chương 5, với một thước đo góc gắn phía sau cạnh mà nó treo vào. Viên bi, cây thước và thước dây thép của Chương 8. Một cái ghế đẩu hoặc một chồng sách cao khoảng một nửa cái bàn.

*Các bước.*

1. Treo điện thoại như ở Chương 5. Đo năm lượt, mỗi lượt hai mươi chu kì, ở mỗi biên độ 0,10, 0,20, 0,30, 0,40 và 0,50 rad, khoảng 6 đến 29 độ.
2. Với mỗi lượt, đọc biên độ lúc bắt đầu và lúc kết thúc hai mươi chu kì, rồi lấy trung bình. Tìm $\bar{T}$ và $s(\bar{T})$ cho mỗi biên độ.
3. Dựng phép thả của Chương 8 với $H = \qty{1.000}{m}$. Thả mười lần với điện thoại trên sàn cạnh điểm chạm. Rồi thả mười lần với điện thoại trên ghế đẩu, ở nửa độ cao, và mười lần với nó trên bàn. Mỗi lần giữ điện thoại cách đường rơi khoảng 20 cm.
4. Tìm $\bar{t}$ và $u(\bar{t})$ cho mỗi độ cao của điện thoại, $h_\mathrm{p}$.
5. Khớp một đường thẳng cho mỗi bộ số đọc, và tìm $g$ từ mỗi phần như dưới đây.

::: safety
Cho điện thoại dao động thấp phía trên một cái giường hoặc một cái gối. Ở các biên độ lớn, kiểm tra nút buộc trước mỗi lượt và giữ mặt bạn ở ngoài mặt phẳng dao động. Dọn sạch chỗ viên bi rơi xuống, và đặt điện thoại trên sàn tránh khỏi đường đi của viên bi. Không đứng lên ghế đẩu.
:::
:::

## Phần A: biên độ

*Số đọc mô phỏng.* Các số đọc của mục này là số đọc mô phỏng, không phải một phép đo. Các chu kì được tạo ra bằng định luật chính xác của con lắc (@sec:sys-finding) cho điện thoại của Chương 5, với đồng hồ của nó chạy nhanh 30 ppm. Mỗi giá trị trung bình có $s(\bar{T}) = \qty{0.1109}{ms}$, như ở Chương 5. Mỗi biên độ được đọc với sai số không quá $\pm 0{,}010$ rad, nên $u(\theta_0) = 0{,}010/\sqrt{3} = \qty{0.0058}{rad}$.

| $\theta_0$, rad | 0,10 | 0,20 | 0,30 | 0,40 | 0,50 |
| --- | --- | --- | --- | --- | --- |
| $\bar{T}$, s | 1,799728 | 1,803411 | 1,808963 | 1,816513 | 1,827697 |

Đến bậc hai, chu kì là
$$ T = T_0 \left(1 + k\,\theta_0^2\right) , $$ {#eq:sys-amplitude-line}
với $k = 1/16$ theo định luật chính xác. Vậy $\bar{T}$ theo $\theta_0^2$ phải là một đường thẳng có tung độ gốc $T_0$ và hệ số góc $T_0 k$. Biên độ cũng có độ bất định như chu kì. Một sai số $\delta\theta_0$ dời $\theta_0^2$ đi $2\theta_0\,\delta\theta_0$, nên nó tác động như một sai số $2 T_0 k\,\theta_0\,\delta\theta_0$ trong $\bar{T}$. Phép khớp có trọng số dùng các phương sai hiệu dụng của @sec:lsq-residuals,
$$ u_\mathrm{eff}^2 = u^2(\bar{T}) + \left(2 T_0 k\,\theta_0\,u(\theta_0)\right)^2 , $$
chúng tăng từ 0,17 ms ở biên độ nhỏ nhất tới 0,67 ms ở biên độ lớn nhất. Phép khớp cho $T_0 = \qty{1.798621}{s}$ với $u = \qty{0.165}{ms}$, và hệ số góc $T_0 k = \qty{0.11492}{s}$ với $u = \qty{0.00229}{s}$. Hệ số tương quan của chúng là $-0{,}595$, và $\chi^2 = 1{,}61$ với 3 bậc tự do. @fig:sys-lab-amplitude cho thấy đường thẳng và các phần dư của nó.

::: figure fig:sys-lab-amplitude {fig=f2-12-lab-amplitude width=1}
Phần A của bài thực hành, số đọc mô phỏng. (a) Chu kì trung bình của con lắc điện thoại ở năm biên độ theo $\theta_0^2$, với đường thẳng có trọng số của @eq:sys-amplitude-line. (b) Các phần dư so với đường thẳng, tính bằng ms, mỗi phần dư với độ bất định chuẩn hiệu dụng của nó, tăng theo biên độ.
:::

Tỉ số của hệ số góc và tung độ gốc là $k = 0{,}06390$. Độ bất định của nó cần hiệp phương sai của hai đại lượng này (@sec:cov-ratio), và bằng $u(k) = 0{,}00128$. Khi đó $(k - 1/16)/u(k) = 1{,}09$. Định luật chính xác còn có một số hạng theo $\theta_0^4$, làm nghiêng một đường thẳng đi qua các biên độ này. Một đường thẳng qua các chu kì chính xác không có nhiễu có $k = 0{,}06345$, và $k$ của ta cách nó 0,35 lần $u(k)$. Hiệu chính của Chương 5 qua được phép thử.

Chương 5 bấm giờ điện thoại ở 0,120 rad và chia cho $1 + 0{,}120^2/16$. Điều đó cho $T_0 = \qty{1.798607}{s}$, với $u = \qty{0.111}{ms}$ từ độ tản. Đường thẳng cho nhiều hơn $\qty{0.014}{ms}$, và $\zeta = 0{,}07$. Ở đây đồng hồ được để ra ngoài cả hai độ bất định, vì nó dời hai giá trị như nhau và triệt tiêu trong hiệu. Nó cũng triệt tiêu trong $k$, vì nó nhân tung độ gốc và hệ số góc với cùng một thừa số. Với $g$ thì đồng hồ có ảnh hưởng. Tính cả nó, $u(T_0) = \qty{0.173}{ms}$. Mô hình của Chương 5 với $T_0$ và $\theta_0 = 0$ cho
$$ g_\text{pend} = \qty{9.808345}{m/s^2}, \qquad u = \qty{0.019268}{m/s^2} , $$
với hiệp phương sai của $\ell$ và $d$ (@sec:cov-law).

## Phần B: vị trí của điện thoại

Tiếng gõ của ngón tay khởi động đồng hồ ở độ cao $H$ của mặt bàn, và lúc chạm sàn dừng nó ở mặt sàn. Một điện thoại ở độ cao $h_\mathrm{p}$ nghe tiếng gõ sau $(H - h_\mathrm{p})/c_\text{s}$ và tiếng chạm sàn sau $h_\mathrm{p}/c_\text{s}$, trong đó $c_\text{s}$ là tốc độ âm thanh. Vậy nó đọc
$$ \bar{t} = t_\mathrm{f} + \frac{2 h_\mathrm{p} - H}{c_\text{s}} , $$ {#eq:sys-phone-height}
trong đó $t_\mathrm{f}$ là thời gian rơi thật. Số đọc là một đường thẳng theo $h_\mathrm{p}$ với hệ số góc $2/c_\text{s}$. Tại $h_\mathrm{p} = H/2$ hai âm thanh đi xa như nhau, và $\bar{t} = t_\mathrm{f}$.

*Số đọc mô phỏng.* Các số đọc này cũng là số đọc mô phỏng, không phải một phép đo. Chúng được tạo ra như ở Chương 8, cho $g = \qty{9.8100}{m/s^2}$, $H = \qty{1.0000}{m}$, $c_\text{s} = \qty{343}{m/s}$ và độ tản 2 ms. Mười lần thả với điện thoại trên bàn là các lần thả của Chương 8. Các thời gian, tính bằng s, có trong bảng dưới đây và trên @fig:sys-lab-sound:

| $h_\mathrm{p}$ | Lần thả 1 đến 10 | $\bar{t}$, ms | $u(\bar{t})$, ms |
| --- | --- | --- | --- |
| 0 | 0,446; 0,444; 0,450; 0,447; 0,447; 0,446; 0,451; 0,446; 0,449; 0,445 | 447,1 | 0,70632 |
| 0,5 m | 0,452; 0,451; 0,449; 0,453; 0,450; 0,451; 0,449; 0,452; 0,455; 0,450 | 451,2 | 0,59255 |
| 1,0 m | 0,450; 0,453; 0,454; 0,457; 0,456; 0,455; 0,454; 0,456; 0,454; 0,454 | 454,3 | 0,61554 |

::: figure fig:sys-lab-sound {fig=f2-12-lab-sound width=1}
Phần B của bài thực hành, số đọc mô phỏng. Thời gian rơi mà điện thoại đọc được theo độ cao của điện thoại. Các chấm xám nhỏ là mười lần thả ở mỗi độ cao, dàn ra theo chiều ngang; các chấm màu là giá trị trung bình của chúng với $\pm u(\bar{t})$. Đường thẳng là phép khớp có trọng số của @eq:sys-phone-height. Đường nét đứt đánh dấu $h_\mathrm{p} = H/2$, và vòng tròn rỗng đánh dấu đường thẳng tại đó, 450,9 ms.
:::

Đường thẳng có trọng số (@sec:lsq-weighted) có tung độ gốc $\qty{447.319}{ms}$ với $u = \qty{0.624}{ms}$ và hệ số góc $\qty{7.147}{ms/m}$ với $u = \qty{0.934}{ms/m}$. Hiệp phương sai của chúng là $\qty{-0.473}{ms^2/m}$, và $\chi^2 = 0{,}44$ với một bậc tự do. Hệ số góc cho $c_\text{s} = 2/(\qty{7.147}{ms/m}) = \qty{279.8}{m/s}$ với $u = \qty{36.5}{m/s}$. Giá trị đó thấp hơn 343 m/s 1,73 lần độ bất định của nó. Các độ trễ nhỏ so với độ tản của các lần thả, nên hệ số góc được biết kém. Dù vậy đường thẳng tại $H/2$ được biết tốt:
$$ t_\mathrm{f} = \qty{450.892}{ms}, \qquad u = \sqrt{0.624^2 + 0.5^2 \times 0.934^2 + 2 \times 0.5 \times (-0.473)}\ \mathrm{ms} = \qty{0.367}{ms} . $$
Hiệp phương sai của tung độ gốc và hệ số góc làm $u(t_\mathrm{f})$ nhỏ hơn cả hai số hạng đầu (@sec:lsq-parameter-uncertainty). Đường thẳng dùng cả 30 lần thả, nên $t_\mathrm{f}$ được biết tốt hơn mười lần thả ở nửa độ cao, vốn có $u = \qty{0.593}{ms}$.

Khi đó $g_\text{ball} = 2H/t_\mathrm{f}^2 = \qty{9.837491}{m/s^2}$. Độ cao đóng góp 0,012379 m/s² vào $u$ và thời gian 0,016035 m/s², nên $u = \qty{0.020257}{m/s^2}$. Chỉ riêng các lần thả ở nửa độ cao sẽ cho $\qty{9.824078}{m/s^2}$ với $u = \qty{0.028612}{m/s^2}$.

## Phần C: phép thử

Hai giá trị chung cấp chính xác của thước dây, dùng để đọc $\ell$, $d$ và $H$. Như ở Chương 8, hiệp phương sai của chúng là $\qty{1.994e-5}{m^2/s^4}$, một hệ số tương quan 0,051. Hiệu là $g_\text{ball} - g_\text{pend} = \qty{0.029145}{m/s^2}$ với
$$ u = \sqrt{0.020257^2 + 0.019268^2 - 2 \times 1.994 \times 10^{-5}}\ \mathrm{m/s^2} = \qty{0.027235}{m/s^2} , $$
nên $\zeta = 1{,}07$. Ở Chương 8 cũng hai phương pháp đó cho $\zeta = -3{,}45$. Hai hiệu chính, mỗi hiệu chính đều được đo, loại bỏ mâu thuẫn. Bây giờ có thể gộp hai kết quả. Với hiệp phương sai (@sec:cmb-correlated), con lắc nhận trọng số 0,526 và viên bi 0,474, và
$$ g = \qty{9.822150}{m/s^2}, \qquad u = \qty{0.014313}{m/s^2} . $$
Phép mô phỏng dùng $g = \qty{9.8100}{m/s^2}$, thấp hơn giá trị này 0,85 lần độ bất định chuẩn. Chương 13 báo cáo nó với một độ bất định mở rộng.

::: check chk:sys-lab
1. Vì sao sai số của đồng hồ triệt tiêu trong $k$ nhưng không triệt tiêu trong $T_0$?
2. Điện thoại phải ở đâu để hai âm thanh triệt tiêu nhau? Vì sao $t_\mathrm{f}$ lấy từ đường thẳng tốt hơn giá trị trung bình của các lần thả ở đó?
3. Hệ số góc cho $c_\text{s} = \qty{279.8}{m/s}$. Đó có phải là lí do để nghi ngờ $g_\text{ball}$ không?
:::
