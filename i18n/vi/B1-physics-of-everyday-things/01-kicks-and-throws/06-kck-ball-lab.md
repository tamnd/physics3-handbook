---
title: "Thực hành: lực nâng lên một quả bóng xoáy"
source: content/B1-physics-of-everyday-things/01-kicks-and-throws/06-kck-ball-lab.md
source_hash: "046a1e55"
translator: agent
reviewed_by: ""
---

Các đường đi của @sec:kck-spinning-paths và @sec:kck-sports cần một hệ số nâng. Trong bài thực hành này, bạn đo một hệ số nâng bằng một chiếc điện thoại và một quả bóng nhẹ. Bạn ném quả bóng với xoáy ngược và quay phim đường bay của nó từ bên cạnh. Ở đỉnh của đường đi, vận tốc nằm ngang. Khi đó lực cản hướng dọc theo đường đi, nên nó không làm thay đổi chuyển động theo phương thẳng đứng, và gia tốc theo phương thẳng đứng chỉ đến từ trọng lực và lực Magnus. Một quả bóng có xoáy ngược rơi chậm hơn $\const{g}$ ở đỉnh của nó, và hiệu số cho $C_\mathrm{L}$.

## Bài thực hành

::: lab lab:kck-spinning-ball (Lực nâng lên một quả bóng xoáy) {kind=home kit=phone}
*Mục tiêu.* Quay phim năm lần ném một quả bóng nhẹ có xoáy ngược và một lần ném không xoáy. Tìm gia tốc theo phương thẳng đứng và tốc độ ở đỉnh của mỗi đường đi, rồi từ chúng tìm hệ số nâng và tham số quay.

*Dụng cụ.* Một chiếc điện thoại quay được video chuyển động chậm ở 240 khung hình mỗi giây. Một giá ba chân cho điện thoại. Một quả bóng nhựa nhẹ có đường kính khoảng $\qty{70}{mm}$, không có lỗ, như một quả bóng đồ chơi; dùng bút dạ vẽ một đường quanh nó. Một chiếc cân nhà bếp nhỏ đọc được đến $\qty{0.1}{g}$, như loại cân gia vị. Một dải giấy, một thước mét và một thước dây. Một chương trình phân tích video miễn phí trên máy tính, như Tracker. Một căn phòng trống hoặc một khoảng sân không có gió, dài ít nhất $\qty{7}{m}$ và rộng ít nhất $\qty{6}{m}$, và một người thứ hai.

*Bố trí.* @fig:kck-lab-setup cho thấy cách bố trí. Cân quả bóng. Quấn dải giấy quanh nó, đánh dấu độ dài của một vòng, đo độ dài đó và chia cho $\pi$ để tìm đường kính. Đánh dấu đường ném trên sàn, dài khoảng $\qty{5}{m}$. Đặt điện thoại trên giá ba chân cách đường đó $\qty{5}{m}$, đối diện điểm giữa của nó, với ống kính cao khoảng $\qty{1.5}{m}$ và hướng nhìn vuông góc với đường ném. Đặt thước mét trên đường ném, để nó cách điện thoại cùng một khoảng như quả bóng. Kiểm tra trên màn hình rằng cả lần ném nằm gọn trong khung hình, từ tay đến điểm rơi.

::: figure fig:kck-lab-setup {fig=b1-01-lab-setup width=0.7}
Cách bố trí nhìn từ trên xuống, theo đúng tỉ lệ. Quả bóng bay dọc theo đường ném, và điện thoại quay phim nó theo hướng vuông góc từ khoảng cách $\qty{5}{m}$. Thước mét trong mặt phẳng của lần ném cho tỉ lệ.
:::

*Cách làm.*

1. Trước khi bắt đầu, hãy viết ra một dự đoán: ở đỉnh của nó, quả bóng có xoáy ngược sẽ rơi nhanh hơn hay chậm hơn $\const{g}$?
2. Bật quay video chuyển động chậm. Ném quả bóng từ phía trên vai, như một cú ném bóng rổ, với tốc độ khoảng $\qty{7}{m/s}$ và góc $\qty{40}{°}$ hướng lên. Bật cổ tay để quả bóng lăn khỏi các đầu ngón tay và quay ngược: trong video, mặt trên của quả bóng quay về phía bạn. Đỉnh của đường đi nên cao khoảng $\qty{2.5}{m}$, gần giữa khung hình.
3. Thực hiện năm lần ném tốt có xoáy ngược. Sau đó thực hiện một lần ném không xoáy: đẩy quả bóng đi từ lòng bàn tay, và kiểm tra trong video rằng đường vẽ trên quả bóng không quay.
4. Trong chương trình phân tích, đặt tỉ lệ bằng thước mét và đặt tốc độ khung hình của video. Theo dõi tâm của quả bóng ở mỗi khung hình thứ tư, như vậy được 60 điểm mỗi giây.
5. Với mỗi lần ném, đếm số khung hình mà đường vẽ trên quả bóng cần để quay 5 vòng, và tìm độ xoáy theo số vòng mỗi giây.

*Phân tích.* Với mỗi lần ném, tìm điểm cao nhất được theo dõi. Lấy các điểm từ $\qty{0.2}{s}$ trước nó đến $\qty{0.2}{s}$ sau nó, gồm 25 điểm, và khớp một parabol $z = c_0 + c_1 t + c_2 t^2$ với các độ cao và một parabol khác với các vị trí theo phương ngang. Gia tốc theo phương thẳng đứng là $a_z = 2c_2$, và tốc độ $v$ ở đỉnh là hệ số góc của đường khớp theo phương ngang tại đó. Ở đỉnh, lực Magnus của xoáy ngược hướng thẳng lên, nên $m a_z = -m g + \tfrac12 \rho C_\mathrm{L} A v^2$, và
$$ C_\mathrm{L} = \frac{2m\,(g + a_z)}{\rho A v^2} . $$ {#eq:kck-lab-lift}
Lấy $\rho = \qty{1.2}{kg/m^3}$ cho không khí. Tham số quay là $S = \omega r/v$ theo @eq:kck-spin-parameter, với $\omega = 2\pi f$ khi quả bóng quay $f$ vòng mỗi giây. Chương trình khớp cho độ bất định của $c_2$ và của hệ số góc từ độ tản mát của các điểm. Từ đó tìm độ bất định của $C_\mathrm{L}$, rồi tìm giá trị trung bình của năm lần ném có xoáy và độ bất định chuẩn của nó, bằng độ lệch chuẩn chia cho $\sqrt 5$.

*Một bản ghi mẫu.* Các số đọc dưới đây là mô phỏng. Một máy tính đã tạo ra chúng để cho thấy bài thực hành cho kết quả gì. Nó dùng một quả bóng có $m = \qty{10}{g}$ và $d = \qty{70}{mm}$, $C_\mathrm{D} = 0{,}5$, và $C_\mathrm{L} = 0{,}25$ cho các lần ném có xoáy, và nó thêm một sai số ngẫu nhiên $\qty{2}{mm}$ vào mỗi vị trí được theo dõi. Các số đọc của bạn sẽ khác. Khi đó $A = \qty{3.848e-3}{m^2}$, và phép khớp cho mỗi $a_z$ với độ bất định $\qty{0.062}{m/s^2}$.

| lần ném | $f$ (vòng/s) | $a_z$ (m/s²) | $v$ (m/s) | $S$ | $C_\mathrm{L}$ |
|---|---|---|---|---|---|
| 1 | 6,4 | −8,978 | 3,754 | 0,375 | 0,256 ± 0,019 |
| 2 | 5,9 | −8,945 | 3,853 | 0,337 | 0,252 ± 0,018 |
| 3 | 6,8 | −8,851 | 4,124 | 0,363 | 0,244 ± 0,016 |
| 4 | 6,1 | −9,127 | 3,520 | 0,381 | 0,239 ± 0,022 |
| 5 | 6,6 | −8,888 | 3,847 | 0,377 | 0,270 ± 0,018 |
| 6 (không xoáy) | 0 | −9,767 | 4,165 | 0 | 0,011 ± 0,015 |

*Bản ghi của bạn.* Ghi lại khối lượng và đường kính của quả bóng của bạn và tốc độ khung hình. Với mỗi lần ném, ghi lại độ xoáy, $a_z$ cùng độ bất định của nó, $v$, $S$ và $C_\mathrm{L}$ cùng độ bất định của nó, trong một bảng giống bảng ở trên.

::: safety
Hãy ném ở một khoảng trống, xa cửa sổ, đèn và người, và không bao giờ ném về phía điện thoại hoặc người thứ hai. Dùng một quả bóng nhựa nhẹ, không dùng bóng cứng như bóng cricket hoặc bóng golf. Dọn sạch sàn ở vùng bóng rơi, để không ai vấp ngã khi nhặt bóng. Nếu bạn ném ngoài trời, hãy kiểm tra xe cộ trước khi nhặt một quả bóng lăn đi.
:::
:::

## Kết quả

Các số đọc trong phần này là mô phỏng, như bản ghi mẫu đã nói. @fig:kck-lab-record cho thấy các cửa sổ khớp và các kết quả.

::: figure fig:kck-lab-record {fig=b1-01-lab-record width=1}
Bản ghi mẫu (số đọc mô phỏng). (a) Các độ cao được theo dõi gần đỉnh của lần ném 1, có xoáy, và của lần ném 6, không xoáy, theo thời gian tính từ đỉnh, cùng các parabol khớp với chúng. Parabol của lần ném có xoáy dẹt hơn. (b) Các hệ số nâng của sáu lần ném cùng độ bất định của chúng. Đường nét đứt là giá trị trung bình của các lần ném 1 đến 5.
:::

Xét lần ném 1. Ở đỉnh, thừa số trong @eq:kck-lab-lift là $\rho A v^2/(2m) = \qty{1.2}{kg/m^3} \times \qty{3.848e-3}{m^2} \times (\qty{3.754}{m/s})^2/(2 \times \qty{0.010}{kg}) = \qty{3.254}{m/s^2}$. Vậy $C_\mathrm{L} = (\const{g} - \qty{8.978}{m/s^2})/\qty{3.254}{m/s^2} = 0{,}256$. Độ bất định của $a_z$ cho $\qty{0.062}{m/s^2}/\qty{3.254}{m/s^2} = 0{,}019$, và độ bất định của $v$ thêm vào rất ít.

Năm lần ném có xoáy cho giá trị trung bình $C_\mathrm{L} = 0{,}252$, với độ lệch chuẩn $0{,}012$ và độ bất định chuẩn $0{,}012/\sqrt 5 = 0{,}005$. Vậy
$$ C_\mathrm{L} = 0.252 \pm 0.005 \quad \text{tại } S = 0.34 \text{ đến } 0.38 . $$
Độ tản mát của năm giá trị, $0{,}012$, nhỏ hơn độ bất định của mỗi giá trị, khoảng $0{,}018$, nên các sai số theo dõi có thể giải thích toàn bộ độ tản mát của các lần ném. Máy tính đã dùng $C_\mathrm{L} = 0{,}25$, và phương pháp tìm lại giá trị này trong phạm vi độ bất định của nó. Một phép khớp lần ném 1 không có sai số ngẫu nhiên cho $0{,}2524$: bản thân phương pháp lệch 1 phần trăm, vì tốc độ thay đổi một chút trong cửa sổ $\qty{0.4}{s}$. Cân cho khối lượng với sai số không quá $\qty{0.05}{g}$, tức nửa phần trăm của $\qty{10}{g}$. Sai số này như nhau ở cả năm lần ném, nên lấy trung bình không làm nó nhỏ đi, nhưng nó chỉ làm $C_\mathrm{L}$ lệch $0{,}001$.

Lần ném không xoáy là phép kiểm tra tỉ lệ. Nó phải rơi với gia tốc $\const{g}$, và nó cho $a_z = \qty{-9.767}{m/s^2} \pm \qty{0.062}{m/s^2}$, cách $-\const{g}$ chưa đến một độ bất định. Phép kiểm tra này quan trọng, vì $C_\mathrm{L}$ đến từ hiệu số nhỏ $g + a_z$. Một sai số 1 phần trăm trong tỉ lệ làm thay đổi mỗi $a_z$ 1 phần trăm, khoảng $\qty{0.09}{m/s^2}$, và mỗi $v^2$ 2 phần trăm. Gộp lại, chúng làm thay đổi $C_\mathrm{L}$ khoảng 12 phần trăm. Một lần ném không xoáy cho $a_z = -g$ cho thấy tỉ lệ đúng đến khoảng $\qty{0.062}{m/s^2}/\const{g}$, tức là 0,6 phần trăm.

## Bài thực hành cho thấy gì

Một quả bóng có xoáy ngược rơi chậm hơn ở đỉnh của nó so với một quả bóng không xoáy: lực Magnus giữ nó lên. Với quả bóng này, lực nâng bằng một phần tư của $\tfrac12 \rho A v^2$, ở tham số quay gần 0,37. Giá trị này cùng cỡ với giá trị mà chúng ta đã dùng cho một quả bóng đá trong @sec:kck-magnus, mặc dù quả bóng và dòng chảy khác nhau. Phương pháp có những giới hạn. Nó chỉ cho $C_\mathrm{L}$ ở đỉnh của đường đi, ở một tốc độ, và số Reynolds thấp, $\rho v d/\eta = 1{,}9 \times 10^4$ ở $\qty{4}{m/s}$, dưới khủng hoảng lực cản. Một quả bóng đá trong một cú sút phạt có số Reynolds lớn hơn khoảng 20 lần, nên kết quả không phải là $C_\mathrm{L}$ của một quả bóng đá. Trong báo cáo của bạn, hãy đưa ra bảng của bạn và giá trị trung bình của $C_\mathrm{L}$ cùng độ bất định và tham số quay của nó. Cũng hãy đưa ra kết quả của lần ném không xoáy, và một câu về mức quả bóng của bạn được giữ lên ở đỉnh của nó.
