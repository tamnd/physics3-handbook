---
title: "Năng lượng của vụ thử Trinity"
source: content/F1-estimation-scaling-and-dimensional-analysis/05-pi-theorem/06-bpi-trinity.md
source_hash: "675fb37b"
translator: agent:f1
reviewed_by: ""
---

Bây giờ đến câu hỏi của chương. Một vụ nổ đưa năng lượng $E$ vào một thể tích không khí nhỏ trong một thời gian ngắn. Một mặt sóng xung kích chạy ra ngoài vào không khí, và phía sau nó là quả cầu lửa nóng. Taylor cho rằng bán kính $R$ của mặt sóng tại thời điểm $t$ phụ thuộc vào ba đại lượng [@taylor1950a]. Đó là $E$, khối lượng riêng $\rho_0$ của không khí trước sóng xung kích và tỉ số $\gamma$ của các nhiệt dung của không khí.

## Các nhóm của sóng nổ

Danh sách $R$, $t$, $E$, $\rho_0$, $\gamma$ có $n = 5$. Thứ nguyên của $E$ là $\mathsf{M}\mathsf{L}^{2}\mathsf{T}^{-2}$, và $\gamma$ có thứ nguyên 1. Các cột của $R$, $t$ và $\rho_0$ là độc lập, nên $r = 3$ và $k = 2$. Lấy $\rho_0$, $R$ và $t$ làm các đại lượng lặp lại. Năng lượng $\rho_0 R^{5} t^{-2}$ có thứ nguyên của $E$, nên hai nhóm là
$$ \Pi_1 = \frac{E t^{2}}{\rho_0 R^{5}} , \qquad \Pi_2 = \gamma . $$
Định luật là $\Pi_1 = f(\gamma)$. Giải nó theo bán kính:
$$ R = S(\gamma) \left( \frac{E t^{2}}{\rho_0} \right)^{1/5} , $$ {#eq:bpi-blast}
với một hàm không thứ nguyên $S$ của $\gamma$ [@taylor1950a]. Với một vụ nổ trong không khí, $S$ là một số cố định, và bán kính tăng theo $t^{2/5}$.

Định luật đúng với ba điều kiện.

- *Năng lượng giải phóng tại một điểm.* Năng lượng thoát ra trong một thể tích nhỏ hơn nhiều so với quả cầu lửa và trong một thời gian ngắn hơn nhiều so với $t$. Khi đó kích thước và khối lượng của quả bom không có trong danh sách.
- *Sóng xung kích mạnh.* Áp suất phía sau mặt sóng lớn hơn nhiều so với áp suất $p_0$ của không khí phía trước nó, nên $p_0$ không có trong danh sách. Khi có $p_0$ trong danh sách, một nhóm thứ ba $p_0 t^{6/5}/(E^{2/5}\rho_0^{3/5})$ xuất hiện, và định luật không còn là một định luật lũy thừa.
- *Không khí đồng nhất.* Không khí có một khối lượng riêng và một $\gamma$, không có gió và không có các lớp.

## Dữ liệu của Taylor

Bộ dữ liệu `taylor-trinity` chứa 25 bán kính và thời điểm của Bảng 1 của Taylor, từ 11,1 m tại 0,10 ms đến 185 m tại 62 ms [@taylor1950b]. Trên các trục log-log, @eq:bpi-blast là một đường thẳng có độ dốc $\frac{2}{5}$, và @fig:bpi-trinity-loglog cho thấy các điểm. Như Taylor đã làm, hãy khớp các điểm từ 19,9 m trở đi, tức là bỏ điểm đầu tiên [@taylor1950b]. Phép khớp bằng bình phương tối thiểu với 24 điểm cho độ dốc $0.390 \pm 0.002$.

::: figure fig:bpi-trinity-loglog {fig=f1-05-trinity-loglog width=1 interactive=bpi-trinity-front}
Bán kính của quả cầu lửa Trinity theo thời gian, trên các trục log-log, từ Bảng 1 của Taylor. Điểm đầu tiên là điểm rỗng. Đường thẳng có độ dốc $\frac{2}{5}$ của @eq:bpi-blast và năng lượng trung bình của @ex:bpi-trinity-energy.
:::

Độ dốc gần với $\frac{2}{5}$, trên một khoảng thời gian rộng 260 lần. Nó vẫn thấp hơn $\frac{2}{5}$ tới 5 độ bất định chuẩn, nên định luật không đúng chính xác trên toàn bộ khoảng. Độ bất định của phép khớp chỉ đến từ độ phân tán của các điểm, và nó không tính đến sự thay đổi chậm của các điều kiện. Mặt sóng chậm lại, và áp suất của nó giảm. Tại 62 ms tốc độ của mặt sóng vào khoảng $\frac{2}{5}R/t = \qty{1.2}{km/s}$, và $\rho_0$ nhân với bình phương của nó là 1,7 MPa, khoảng 17 lần áp suất của không khí, 0,1 MPa. Sóng xung kích yếu hơn ở cuối khoảng, và các điểm muộn nằm thấp hơn đường thẳng một chút.

Điểm đầu tiên nằm xa dưới đường thẳng. Tại 0,10 ms quả cầu lửa chỉ có bán kính 11 m, và năng lượng có thể chưa chuyển hết vào chuyển động của không khí. Điều kiện năng lượng giải phóng tại một điểm không được thỏa mãn tốt ở thời điểm sớm như vậy.

::: example ex:bpi-trinity-energy (Năng lượng từ một khung hình)
Tại $t = \qty{25.0}{ms}$ bán kính là $R = \qty{130}{m}$. Lấy $\rho_0 = \qty{1.2}{kg/m^3}$ và $S = 1$. Tìm $E$ theo jun và theo kilôtấn TNT, trong đó một kilôtấn là $\qty{4.184e12}{J}$.

*Năng lượng.* Từ @eq:bpi-blast với $S = 1$, $E = \rho_0 R^{5}/t^{2} = 1.2 \times 130^{5}/0.0250^{2} = \qty{7.13e13}{J}$.

*Theo kilôtấn.* $7.13 \times 10^{13}/(4.184 \times 10^{12}) = 17.0$ kt.

*Tất cả các điểm.* Mỗi điểm của dữ liệu cho một giá trị của $E$ theo cùng cách. Trung bình nhân của 24 điểm của phép khớp là $\qty{8.15e13}{J}$, tức là 19,5 kt. Giá trị của từng điểm khác giá trị trung bình một thừa số 1,12 theo độ lệch chuẩn. Độ bất định chuẩn của giá trị trung bình từ độ phân tán này là 0,5 kt.

*Kiểm tra.* Một bán kính lớn hơn 10 % cho một năng lượng lớn hơn $1.1^{5} = 1.61$ lần. Năng lượng phụ thuộc mạnh vào $R$, nên một sai số nhỏ của bán kính tạo ra một sai số lớn của $E$.
:::

@fig:bpi-trinity-energy cho thấy năng lượng từ mỗi điểm. Các giá trị tăng đến khoảng 22 kt gần 1 ms và giảm chậm đến khoảng 16 kt tại 62 ms. Đó là xu hướng của độ dốc 0,390.

::: figure fig:bpi-trinity-energy {fig=f1-05-trinity-energy width=1}
Năng lượng từ mỗi điểm của bảng của Taylor với $S = 1$, theo kilôtấn TNT, theo thời gian trên một trục log. Điểm đầu tiên là điểm rỗng. Đường nét đứt là trung bình nhân của các điểm còn lại. Đường chấm chấm là ước lượng của Taylor, và dải là đương lượng nổ của Selby và cộng sự cùng với độ bất định của nó.
:::

## Hằng số và đương lượng nổ

Các nhóm không thể cho $S(\gamma)$. Taylor tìm nó từ một lời giải số của các phương trình của dòng chảy cho không khí, và Chương 10 tìm nó dưới dạng một nghiệm tự đồng dạng. Với không khí $S$ gần bằng 1. Năng lượng tỉ lệ với $S^{-5}$, nên một hằng số lớn hơn 1 là 3 % làm giá trị trung bình 19,5 kt giảm đi 14 %. Taylor cho 16,8 kt [@taylor1950b]. Năm 2021, Selby và cộng sự đo các sản phẩm phân hạch trong lớp thủy tinh ở khu vực thử, và tìm được $24.8 \pm 2.0$ kt [@selby2021]. Giá trị này cao hơn 27 % so với ước lượng với $S = 1$, và một hằng số 0,95 sẽ cho ra nó.

Vậy một trang phân tích thứ nguyên và một bảng bán kính cho năng lượng của vụ nổ chính xác đến khoảng 30 %. Taylor không cần đương lượng nổ bí mật cũng không cần dữ liệu bí mật, vì các bức ảnh đã được công bố. Các nhóm cũng trả lời câu hỏi của phần mở đầu. Theo @eq:bpi-blast thời gian tỉ lệ với $R^{5/2}$, nên thời gian để bán kính tăng gấp đôi dài hơn $2^{5/2} = 5.66$ lần. Một mặt sóng ở 25 m tại 0,38 ms đến 50 m tại 2,15 ms. Bảng của Taylor cho 48,7 m tại 1,93 ms.

::: check chk:bpi-trinity
1. Năng lượng lớn hơn 8 lần và không khí vẫn như cũ. Tại cùng một thời điểm, bán kính lớn hơn bao nhiêu lần?
2. Bán kính tăng bao nhiêu lần từ 1 ms đến 32 ms?
3. Vì sao áp suất của không khí phía trước mặt sóng không có mặt trong định luật?
:::
