---
title: Không có đơn cực từ
source: content/F3-mathematical-methods-for-physics-i/08-integral-theorems/06-ith-no-monopoles.md
source_hash: "f074febb"
translator: agent
reviewed_by: ""
---

Hãy cưa đôi một nam châm thẳng để lấy riêng cực bắc. Bạn sẽ không làm được: mỗi nửa lại có một cực bắc và một cực nam. Cưa đôi tiếp một nửa, bạn có thêm hai nam châm nhỏ, chứ không bao giờ có một cực đứng riêng.

Điện trường thì khác. Các đường sức điện bắt đầu trên các điện tích dương và kết thúc trên các điện tích âm, và định luật Gauss đếm các điện tích đó. Chưa ai tìm thấy một từ tích, tức là một cực bắc đứng riêng, gọi là đơn cực từ. Vì vậy định luật Gauss cho từ trường có vế phải bằng không. Mục này viết định luật đó ở hai dạng, trả lời câu hỏi cuối cùng của @fig:ith-predict, và kiểm tra định luật trên từ trường của toàn bộ Trái Đất.

## Định luật ở hai dạng

Với mỗi mặt kín $S$,
$$ \oint_S \mathbf{B}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = 0 , $$ {#eq:ith-no-monopoles-integral}
và tại mỗi điểm,
$$ \nabla\cdot\mathbf{B} = 0 . $$ {#eq:ith-no-monopoles-differential}
Định lí divergence nối hai dạng với nhau, như trong @sec:ith-gauss-law, với vế phải không có điện tích. Đây là @eq:bsv-div-b. Đó là định luật Gauss cho một thế giới không có từ tích. Mỗi đường sức của $\mathbf{B}$ đã đi vào một mặt kín thì phải đi ra, nên các đường sức không có đầu mút: chúng tự khép kín, hoặc chạy mãi không dừng.

Như trong @sec:ith-stokes-theorem, hai mặt có cùng một biên bao kín một miền, và thông lượng của $\mathbf{B}$ ra khỏi miền đó bằng không. Vậy thông lượng của $\mathbf{B}$ qua một mặt chỉ phụ thuộc vào biên của mặt. Đó là lí do định luật Faraday có thể nói về "từ thông qua một vòng" mà không cần chỉ rõ mặt nào.

## Hộp bao quanh một cực

Hộp D của @fig:ith-predict chứa cực bắc của một nam châm thẳng, và cực nam ở bên ngoài. Các đường sức rời cực bắc theo mọi hướng, và phần lớn đi ra qua các mặt của hộp, nên thông lượng đi ra có vẻ dương. Thật ra không phải vậy. Các đường sức không bắt đầu tại cực: chúng chạy tiếp qua nam châm, từ cực nam đến cực bắc (@fig:ith-magnet-lines). Mỗi đường sức rời hộp đều đã đi vào hộp ở bên trong nam châm, qua mặt hộp bị nam châm xuyên qua. Tổng thông lượng bằng không.

Cực là nơi các đường sức dồn sát nhau khi rời khỏi sắt, không phải nơi sinh ra chúng. Vì thế cưa nam châm không bao giờ tách được một cực (@fig:bsv-magnet-cut). Từ trường của một nam châm là tổng các từ trường của các electron. Spin và chuyển động quỹ đạo của electron có tác dụng như những vòng dòng điện nhỏ, và từ trường của một vòng dòng điện có divergence bằng không. Các cuộc tìm kiếm đơn cực trong tia vũ trụ, trong đá cổ và ở các máy gia tốc hạt đều không thấy đơn cực nào (@sec:bsv-differential). Nếu tìm thấy một đơn cực, vế phải của @eq:ith-no-monopoles-differential sẽ trở thành một mật độ từ tích, như với điện trường.

::: figure fig:ith-magnet-lines {fig=f3-08-magnet-lines width=1}
(a) Các đường sức của một nam châm thẳng, ở bên ngoài và bên trong nam châm. Ở bên trong, các đường sức chạy từ cực nam đến cực bắc, nên mỗi đường sức là một vòng kín. (b) Một hộp bao quanh cực bắc. Các đường sức rời hộp qua năm mặt kia và qua phần còn lại của mặt thứ sáu. Chúng đi vào hộp qua phần của mặt thứ sáu mà nam châm cắt qua (màu nhấn), nơi trường bên trong nam châm mạnh. Thông lượng đi vào bằng thông lượng đi ra.
:::

## Từ thông của Trái Đất

Từ trường của Trái Đất do các dòng điện trong nhân lỏng sinh ra. Ở mặt đất, độ lớn của từ trường thay đổi từ khoảng \qty{22}{\mu T}, ở Nam Mỹ, đến khoảng \qty{67}{\mu T}, ở phía nam Australia. Trên phần lớn nửa bắc của địa cầu, từ trường hướng vào lòng đất, còn trên phần lớn nửa nam nó hướng ra ngoài. Mô hình Từ trường Thế giới năm 2025 biểu diễn trường chính này của nhân bằng một tổng các số hạng đến bậc 12. NOAA và Cục Địa chất Anh khớp 168 hệ số của mô hình với dữ liệu của các vệ tinh và các đài quan sát [@chulliat2025]. Mô hình bỏ qua trường của vỏ Trái Đất và của các dòng điện ở phía trên Trái Đất.

@fig:ith-wmm-br cho thấy thành phần hướng ra ngoài $B_r$ của trường theo mô hình trên mặt cầu bán kính $a = \qty{6371.2}{km}$, bán kính tham chiếu của mô hình. Ở đâu $B_r$ dương thì trường đi ra khỏi mặt cầu, ở đâu $B_r$ âm thì trường đi vào.

::: figure fig:ith-wmm-br {fig=f3-08-wmm-br width=1}
Thành phần xuyên tâm $B_r$ của trường theo Mô hình Từ trường Thế giới tại thời điểm 2025,0 trên mặt cầu bán kính \qty{6371.2}{km}, tính bằng micrôtesla. Các ô có kích thước 5 độ nhân 5 độ, lấy từ bộ dữ liệu `wmm2025`. Các giá trị dương (trường đi ra, các sắc độ màu nhấn) phủ phần lớn nửa nam, với giá trị lớn nhất \qty{66.5}{\mu T} ở phía nam Australia. Các giá trị âm (trường đi vào, màu xám) phủ phần lớn nửa bắc, với giá trị âm nhất \qty{-60.7}{\mu T} trên Siberia. Đường đậm là $B_r = 0$; nó không đi theo xích đạo. Phần dương phủ 52,3 % diện tích của mặt cầu.
:::

::: example ex:ith-earth-flux (Từ thông ra khỏi Trái Đất)
Bộ dữ liệu `wmm2025` cộng $B_r\,\Delta A$ trên các ô của một lưới trên mặt cầu bán kính $a = \qty{6.3712e6}{m}$, lấy tại điểm giữa của mỗi ô. Trên lưới 0,5 độ, các ô có $B_r$ dương cho từ thông đi ra $\Phi_\text{out} = \qty{7.8555e9}{Wb}$, và các ô có $B_r$ âm cho từ thông đi vào $\Phi_\text{in} = \qty{-7.8555e9}{Wb}$. Từ thông tổng trên các lưới 5, 2, 1 và 0,5 độ lần lượt là \qty{-4.1e5}{Wb}, \qty{-6.7e4}{Wb}, \qty{-1.7e4}{Wb} và \qty{-4.2e3}{Wb}. Hãy kiểm tra độ lớn của từ thông đi ra bằng một ước lượng và bằng phần lưỡng cực của mô hình, rồi kết luận từ thông tổng của mô hình là bao nhiêu.

*Ước lượng.* Trường vào khoảng \qty{30}{\mu T} trên một nửa mặt cầu, có diện tích $2\pi a^2$, nên từ thông đi ra khoảng $\qty{3e-5}{T} \times \qty{2.5e14}{m^2} = \qty{7.5e9}{Wb}$.

*Phần lưỡng cực.* Ba số hạng đầu tiên của mô hình là trường của một lưỡng cực tại tâm, với độ lớn $B_0 = \qty{2.9735e-5}{T}$ tại xích đạo của trục lưỡng cực. Trên mặt cầu, một lưỡng cực có $B_r = 2B_0\cos\theta$, với $\theta$ là góc tính từ trục, về phía trường đi ra. Từ thông đi ra là tích phân trên nửa mặt cầu đó,
$$ \Phi_\text{dip} = \int_0^{2\pi}\!\int_0^{\pi/2} 2B_0\cos\theta\,a^2\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi = 2\pi B_0 a^2 = \qty{7.584e9}{Wb} , $$
đúng bằng giá trị trong bộ dữ liệu. Các số hạng bậc cao hơn thêm \qty{0.27e9}{Wb} từ thông đi ra và cũng chừng ấy từ thông đi vào.

*Từ thông tổng.* Trên lưới mịn nhất, từ thông tổng bằng $\qty{4.2e3}{Wb}/\qty{7.8555e9}{Wb}$, khoảng 5 phần mười triệu, của từ thông đi ra. Mỗi lần bước lưới giảm một nửa, từ thông tổng giảm 4 lần, như sai số của quy tắc điểm giữa. Vậy tổng tiến tới không khi các ô nhỏ dần: từ thông tổng của mô hình bằng không.

*Kiểm tra.* Về đơn vị: một tesla nhân một mét vuông là một vêbe. Từ thông đi vào và từ thông đi ra khớp nhau đến năm chữ số, và $\nabla\cdot\mathbf{B} = 0$ với mỗi số hạng của mô hình.
:::

Ví dụ kiểm tra phép tính của một tổng trên mặt cầu, nhưng không kiểm tra định luật. Mô hình được xây dựng từ một thế, trong đó số hạng nào cũng có từ thông tổng bằng không. Các tác giả không đưa vào số hạng đơn cực, vì chưa ai tìm thấy đơn cực nào. Muốn thử định luật, bạn phải đo trên một mặt kín. Bài thực hành ở cuối chương làm điều đó với một nam châm trong hộp và từ kế của điện thoại. Trong mô hình của @fig:ith-opening, từ thông qua sáu mặt nằm từ \qty{-1.4}{\mu Wb} đến \qty{1.0}{\mu Wb}, hai giá trị gần bằng không, và tổng bằng không. Trong bài thực hành, tổng của chúng phải bằng không trong phạm vi sai số của các số đọc.

## Điều định luật che giấu

Dù từ thông tổng bằng không, từ thông qua một phần của mặt có thể rất lớn: phần mặt cầu Trái Đất có $B_r$ dương cho ra \qty{7.86e9}{Wb}. Định luật cũng chưa xác định được trường, với cùng lí do như định luật Gauss: tại mỗi điểm ta chỉ có một con số, trong khi trường có ba thành phần. Định luật Ampère cho thêm rôta. Từ hai định luật này ta tìm được từ trường của các dòng điện không đổi, nếu trường tiến tới không ở rất xa.

Dạng vi phân còn cần một trường trơn. Tại mặt của một nam châm, trường ở bên trong và bên ngoài có thể khác nhau về độ lớn và hướng. Ở đó bạn dùng dạng tích phân cho một hộp mỏng nằm vắt qua mặt nam châm, và thấy rằng thành phần pháp tuyến của $\mathbf{B}$ như nhau ở cả hai phía.

::: check chk:ith-no-monopoles
1. Trường nào trong hai trường sau có thể là một từ trường: $\mathbf{B} = B_0(x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}} - 2z\,\hat{\mathbf{z}})/a$ hay $\mathbf{B} = B_0(x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}} + z\,\hat{\mathbf{z}})/a$, với các hằng số $B_0$ và $a$? Nêu lí do.
2. Một nam châm nằm trong một hộp kín. Một điện thoại đọc được từ thông \qty{1.2}{\mu Wb} ra khỏi mặt trên, và bốn mặt bên cho tổng cộng \qty{-0.3}{\mu Wb}. Mặt đáy phải cho bao nhiêu?
3. Cho biết vì sao sáu từ thông qua các mặt trong một phép đo thực trên một hộp, như trong bài thực hành, không cộng lại đúng bằng không, và làm thế nào để quyết định tổng có phù hợp với số không hay không.
:::
