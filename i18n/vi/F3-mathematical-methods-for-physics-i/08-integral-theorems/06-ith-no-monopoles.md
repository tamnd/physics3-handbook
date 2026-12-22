---
title: Không có đơn cực từ
source: content/F3-mathematical-methods-for-physics-i/08-integral-theorems/06-ith-no-monopoles.md
source_hash: "03b700f1"
translator: agent
reviewed_by: ""
---

Điện trường bắt đầu trên các điện tích dương và kết thúc trên các điện tích âm, và định luật Gauss đếm các điện tích đó. Từ trường không có những điện tích như vậy. Một nam châm có một cực bắc và một cực nam, nhưng chưa ai tìm thấy một cực bắc đứng riêng, tức là một đơn cực từ. Theo ngôn ngữ của chương này, từ trường có divergence bằng không ở mọi nơi, và thông lượng của nó ra khỏi mỗi mặt kín bằng không. Mục này đọc định luật đó ở hai dạng, trả lời câu hỏi cuối cùng của @fig:ith-predict, và kiểm tra định luật trên từ trường của toàn bộ Trái Đất.

## Định luật ở hai dạng

Với mỗi mặt kín $S$,
$$ \oint_S \mathbf{B}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = 0 , $$ {#eq:ith-no-monopoles-integral}
và tại mỗi điểm,
$$ \nabla\cdot\mathbf{B} = 0 . $$ {#eq:ith-no-monopoles-differential}
Định lí divergence đưa bạn từ dạng này sang dạng kia theo cả hai chiều, như trong @sec:ith-gauss-law, với vế phải không có điện tích. E1 cho định luật này trong @eq:bsv-div-b. Đó là định luật Gauss cho một thế giới không có từ tích. Mỗi đường sức của $\mathbf{B}$ đi vào một mặt kín phải đi ra khỏi nó lần nữa, nên các đường sức của từ trường không có đầu mút. Chúng tự khép kín, hoặc chạy mãi không dừng.

Định luật có một hệ quả mà bạn đã gặp trong @sec:ith-stokes-theorem. Lấy hai mặt có cùng một biên. Cùng nhau chúng bao kín một miền, và thông lượng của $\mathbf{B}$ ra khỏi mặt kín đó bằng không. Vậy thông lượng của $\mathbf{B}$ qua một mặt chỉ phụ thuộc vào biên của mặt. Đó là lí do định luật Faraday có thể nói về "từ thông qua một vòng" mà không cần nói bạn chọn mặt nào có biên đó.

## Hộp bao quanh một cực

Hộp D của @fig:ith-predict chứa cực bắc của một nam châm thẳng, và cực nam ở bên ngoài. Các đường sức rời cực bắc theo mọi hướng, và phần lớn chúng rời hộp qua các mặt của hộp. Vì vậy có vẻ như thông lượng ra khỏi hộp là dương. Không phải vậy. Các đường sức không bắt đầu tại cực: chúng chạy tiếp qua nam châm, từ cực nam đến cực bắc. Mỗi đường sức rời hộp qua một mặt đều đã đi vào hộp ở bên trong nam châm, qua mặt mà nam châm cắt qua. @fig:ith-magnet-lines cho thấy các đường sức ở bên trong cũng như ở bên ngoài nam châm. Thông lượng đi vào hộp qua tiết diện của nam châm bằng thông lượng đi ra qua phần còn lại của mặt hộp, và tổng bằng không.

::: figure fig:ith-magnet-lines {fig=f3-08-magnet-lines width=1}
(a) Các đường sức của một nam châm thẳng, ở bên ngoài và bên trong nam châm. Ở bên trong, các đường sức chạy từ cực nam đến cực bắc, nên mỗi đường sức là một vòng kín. (b) Một hộp bao quanh cực bắc. Các đường sức rời hộp qua năm mặt kia và qua phần còn lại của mặt thứ sáu. Chúng đi vào hộp qua phần của mặt thứ sáu mà nam châm cắt qua (màu nhấn), nơi trường bên trong nam châm mạnh. Thông lượng đi vào bằng thông lượng đi ra.
:::

Cực của một nam châm là nơi các đường sức dồn lại với nhau khi chúng rời khỏi sắt, không phải là nguồn của chúng. Cắt một nam châm thẳng làm đôi, và mỗi nửa có một cực bắc và một cực nam, như E1 cho thấy trong @fig:bsv-magnet-cut. Từ trường của một nam châm đến từ các dòng điện của các nguyên tử của nó, tức là spin và chuyển động quỹ đạo của các electron, và từ trường của mỗi vòng dòng điện nhỏ có divergence bằng không. Các cuộc tìm kiếm trong các tia vũ trụ, trong đá cổ và trong các va chạm ở máy gia tốc hạt đều không tìm thấy đơn cực nào, như E1 nói trong @sec:bsv-differential. Nếu tìm thấy một đơn cực, vế phải của @eq:ith-no-monopoles-differential sẽ trở thành một mật độ từ tích, như với điện trường.

## Từ thông của Trái Đất

Từ trường của Trái Đất đến từ các dòng điện trong nhân lỏng của nó. Trong mô hình dưới đây, độ lớn của trường ở mặt đất đi từ khoảng \qty{22}{\mu T}, trên Nam Mỹ, đến khoảng \qty{67}{\mu T}, ở phía nam Australia. Nó hướng xuống đất ở nửa bắc của địa cầu và hướng lên khỏi mặt đất ở nửa nam. Mô hình Từ trường Thế giới năm 2025 cho trường này dưới dạng một tổng các số hạng đến bậc 12. NOAA và Cục Địa chất Anh khớp 168 hệ số của nó với dữ liệu của các vệ tinh và các đài quan sát [@chulliat2025]. Mô hình là trường chính của nhân. Nó bỏ qua trường của đá trong vỏ Trái Đất và của các dòng điện ở phía trên Trái Đất.

Từ mô hình, bạn có thể tìm thành phần $B_r$ của trường theo pháp tuyến hướng ra ngoài, tại mỗi điểm của một mặt cầu bao quanh Trái Đất. @fig:ith-wmm-br cho thấy thành phần này trên mặt cầu bán kính $a = \qty{6371.2}{km}$, bán kính tham chiếu của mô hình. Nơi $B_r$ dương, trường đi ra khỏi mặt cầu, và nơi nó âm, trường đi vào.

::: figure fig:ith-wmm-br {fig=f3-08-wmm-br width=1}
Thành phần xuyên tâm $B_r$ của trường theo Mô hình Từ trường Thế giới tại thời điểm 2025,0 trên mặt cầu bán kính \qty{6371.2}{km}, tính bằng micrôtesla. Các ô có kích thước 5 độ nhân 5 độ, lấy từ bộ dữ liệu `wmm2025`. Các giá trị dương (trường đi ra, các sắc độ màu nhấn) phủ phần lớn nửa nam, với giá trị lớn nhất \qty{66.5}{\mu T} ở phía nam Australia. Các giá trị âm (trường đi vào, màu xám) phủ phần lớn nửa bắc, với giá trị âm nhất \qty{-60.7}{\mu T} trên Siberia. Đường đậm là $B_r = 0$; nó không đi theo xích đạo. Phần dương phủ 52,3 % diện tích của mặt cầu.
:::

::: example ex:ith-earth-flux (Từ thông ra khỏi Trái Đất)
Bộ dữ liệu `wmm2025` cộng $B_r\,\Delta A$ trên các ô của một lưới trên mặt cầu bán kính $a = \qty{6.3712e6}{m}$, lấy tại điểm giữa của mỗi ô. Trên lưới 0,5 độ, các ô có $B_r$ dương cho từ thông đi ra $\Phi_\text{out} = \qty{7.8555e9}{Wb}$, và các ô nơi nó âm cho từ thông đi vào $\Phi_\text{in} = \qty{-7.8555e9}{Wb}$. Từ thông tổng trên các lưới 5, 2, 1 và 0,5 độ lần lượt là \qty{-4.1e5}{Wb}, \qty{-6.7e4}{Wb}, \qty{-1.7e4}{Wb} và \qty{-4.2e3}{Wb}. Kiểm tra độ lớn của từ thông đi ra bằng một ước lượng và bằng phần lưỡng cực của mô hình, và quyết định từ thông tổng của mô hình là bao nhiêu.

*Ước lượng.* Trường gần \qty{30}{\mu T} trên một nửa mặt cầu, có diện tích $2\pi a^2$, nên từ thông đi ra khoảng $\qty{3e-5}{T} \times \qty{2.5e14}{m^2} = \qty{7.5e9}{Wb}$.

*Phần lưỡng cực.* Ba số hạng đầu tiên của mô hình là trường của một lưỡng cực tại tâm, với độ lớn $B_0 = \qty{2.9735e-5}{T}$ tại xích đạo của trục lưỡng cực. Trên mặt cầu, một lưỡng cực có $B_r = 2B_0\cos\theta$, với $\theta$ là góc tính từ trục của nó ở phía mà trường đi ra. Từ thông đi ra là tích phân trên nửa đó,
$$ \Phi_\text{dip} = \int_0^{2\pi}\!\int_0^{\pi/2} 2B_0\cos\theta\,a^2\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi = 2\pi B_0 a^2 = \qty{7.584e9}{Wb} , $$
giá trị mà bộ dữ liệu cũng cho. Các số hạng bậc cao hơn thêm \qty{0.27e9}{Wb} từ thông đi ra và cùng lượng từ thông đó đi vào.

*Từ thông tổng.* So với từ thông đi ra, từ thông tổng trên lưới mịn nhất là $\qty{4.2e3}{Wb}/\qty{7.8555e9}{Wb}$, khoảng 5 phần mười triệu. Mỗi lần bước lưới giảm một nửa, từ thông tổng giảm 4 lần. Đó là cách sai số của quy tắc điểm giữa giảm, nên tổng tiến tới không khi các ô nhỏ dần. Từ thông tổng của mô hình bằng không.

*Kiểm tra.* Về đơn vị: một tesla nhân một mét vuông là một vêbe. Từ thông đi vào và từ thông đi ra khớp nhau đến năm chữ số, và $\nabla\cdot\mathbf{B} = 0$ với mỗi số hạng của mô hình.
:::

Ví dụ kiểm tra phép tính của một tổng trên mặt cầu, nhưng không kiểm tra định luật. Mô hình được xây dựng từ một thế mà mọi số hạng của nó đều có từ thông tổng bằng không: nó không có số hạng nào cho một đơn cực tại tâm, vì vật lí nói rằng không có đơn cực nào. Một phép thử định luật cần một phép đo trên một mặt kín. Bài thực hành ở cuối chương làm một phép đo như vậy với một nam châm trong một hộp và từ kế của một điện thoại. Trong mô hình của @fig:ith-opening, sáu từ thông qua các mặt đi từ \qty{-1.4}{\mu Wb} đến \qty{1.0}{\mu Wb}, hai trong số đó gần bằng không, và chúng cộng lại bằng không. Trong bài thực hành, tổng của chúng phải bằng không trong phạm vi sai số của các số đọc.

## Điều định luật che giấu

Từ thông tổng bằng không không nói gì về từ thông qua một phần của một mặt. Từ thông ra khỏi phần mặt cầu có $B_r$ dương, phần lớn nửa nam, bằng \qty{7.86e9}{Wb}, không phải bằng không. Định luật cũng không xác định được trường, vì cùng lí do như với định luật Gauss: một số tại mỗi điểm, cho ba thành phần. Cùng với định luật Ampère, vốn xác định rôta, trường được xác định bởi các nguồn của nó, tức là các dòng điện. Và dạng vi phân cần một trường trơn. Tại mặt của một nam châm, trường ở bên trong và bên ngoài có thể khác nhau về độ lớn và hướng. Ở đó, dạng tích phân, trên một hộp mỏng nằm vắt qua mặt, cho quy tắc rằng thành phần pháp tuyến của $\mathbf{B}$ như nhau ở cả hai phía.

::: check chk:ith-no-monopoles
1. Trường nào trong hai trường sau có thể là một từ trường: $\mathbf{B} = B_0(x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}} - 2z\,\hat{\mathbf{z}})/a$ hay $\mathbf{B} = B_0(x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}} + z\,\hat{\mathbf{z}})/a$, với các hằng số $B_0$ và $a$? Nêu lí do.
2. Một nam châm nằm trong một hộp kín. Một điện thoại đọc được từ thông \qty{1.2}{\mu Wb} ra khỏi mặt trên, và bốn mặt bên cho tổng cộng \qty{-0.3}{\mu Wb}. Mặt đáy phải cho bao nhiêu?
3. Cho biết vì sao sáu từ thông qua các mặt trong một phép đo thực trên một hộp, như trong bài thực hành, không cộng lại đúng bằng không, và bạn sẽ quyết định thế nào xem tổng có phù hợp với không hay không.
:::
