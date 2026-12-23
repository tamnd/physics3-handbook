---
title: "Thực hành: bản đồ của một nam châm"
source: content/F3-mathematical-methods-for-physics-i/06-divergence-curl/07-dvc-magnet-map-lab.md
source_hash: "1a22970b"
translator: agent
reviewed_by: ""
---

Chiếc điện thoại của bạn có thể kiểm tra một định luật của tự nhiên. Định luật nói rằng divergence của $\mathbf{B}$ bằng không ở mọi nơi (@eq:dvc-div-b), và ở nơi không có dòng điện thì rôta của $\mathbf{B}$ cũng bằng không. La bàn của điện thoại dùng một từ kế, tức là một cảm biến đọc ba thành phần của từ trường theo các trục của điện thoại. Trong bài thực hành này, bạn di chuyển điện thoại trên một lưới vẽ trên giấy kẻ ô, bên cạnh một nam châm nhỏ, và đọc trường tại mọi điểm. Bạn làm như vậy ở hai lớp có độ cao khác nhau. Sau đó, dùng sai phân trung tâm của @eq:dvc-central, bạn tính divergence và rôta tại các điểm bên trong của lưới. Kết quả sẽ không đúng bằng không. Việc của bạn là xem mình đến gần số không được bao nhiêu, và điều gì ngăn bạn đến gần hơn. @fig:dvc-lab-setup cho thấy cách bố trí.

::: figure fig:dvc-lab-setup {fig=f3-06-lab-setup width=1}
Cách bố trí, đúng tỉ lệ theo xentimét. (a) Nhìn từ trên xuống: 25 điểm của lưới có bước \qty{2}{cm} trên giấy kẻ ô, nam châm hình đĩa dựng trên cạnh tại gốc tọa độ với mặt bắc quay về phía $+x$, và chiếc điện thoại với cảm biến đặt trên điểm $(12, 2)$. (b) Nhìn từ bên cạnh: nam châm trên mặt bàn và, ở lớp thứ hai, trên một khối kê cao \qty{2.0}{cm}; cảm biến cao hơn mặt bàn \qty{0.5}{cm}, ngang với tâm của nam châm khi nó đặt trên mặt bàn.
:::

::: lab lab:dvc-magnet-map (Bản đồ của một nam châm) {kind=home kit=phone}
*Mục tiêu.* Đo ba thành phần của từ trường của một nam châm nhỏ tại 25 điểm của một lưới có bước \qty{2.0}{cm}, ở hai lớp cách nhau \qty{2.0}{cm}. Ước lượng divergence và thành phần thẳng đứng của rôta tại chín điểm bên trong, mỗi đại lượng với độ bất định của nó, và so sánh chúng với không.

*Dụng cụ.* Một chiếc điện thoại có từ kế và ứng dụng miễn phí phyphox [@staacks2018], hoặc một ứng dụng khác hiện ba thành phần của trường. Một nam châm neodymi hình đĩa, đường kính \qty{10}{mm} và dày \qty{5}{mm}. Một tờ giấy kẻ ô với các đường cách nhau \qty{1}{cm}, một khối kê cao \qty{2.0}{cm} (một chồng bìa cứng hoặc một miếng gỗ), băng dính và một cây thước. Một cái bàn gỗ không có sắt, thép hay dây điện trong vòng \qty{20}{cm} quanh lưới.

*Các bước.*

1. Tìm cảm biến. Mở "Magnetometer" trong phyphox, đặt điện thoại nằm phẳng trên bàn, và di chuyển nam châm chậm quanh điện thoại, cách nó khoảng \qty{10}{cm}. Trường lớn nhất khi nam châm ở gần cảm biến nhất. Đánh dấu chỗ của cảm biến bằng một dải băng dính trên một cạnh dài của điện thoại và một dải trên một cạnh ngắn. Ghi lại các trục: $x$ hướng sang phải màn hình, $y$ hướng lên dọc màn hình, $z$ hướng ra khỏi màn hình.
2. Dán giấy lên bàn và vẽ các trục lên đó. Đánh dấu 25 điểm $x = 8, 10, 12, 14, 16$ cm và $y = -4, -2, 0, 2, 4$ cm. Mỗi lần đọc, điện thoại nằm ngửa, trục $x$ của điện thoại song song với trục $x$ của tờ giấy.
3. Mang nam châm ra xa hơn \qty{1}{m}. Lần lượt đặt cảm biến lên từng góc trong bốn góc của lưới, và ghi giá trị trung bình của mỗi thành phần trong \qty{5}{s}. Trung bình của bốn số đọc là trường của Trái Đất và của căn phòng. Sau này bạn sẽ trừ nó khỏi mọi số đọc.
4. Dựng nam châm trên cạnh của nó tại gốc tọa độ và giữ nó bằng một vòng băng dính. Xoay nó sao cho $B_x$ tại $(12, 0)$ lớn và dương: khi đó mặt bắc của nó hướng về phía $+x$.
5. Lớp "mặt bàn": lần lượt đặt cảm biến lên từng điểm trong 25 điểm và ghi các giá trị trung bình trong \qty{5}{s} của $B_x$, $B_y$ và $B_z$.
6. Lớp "khối kê": nhấc nam châm đặt lên khối kê, tại cùng $x$ và $y$, và lặp lại bước 5. Nhấc nam châm, không nhấc điện thoại, để cảm biến vẫn nằm trên tờ giấy. Nhìn từ nam châm, lớp thứ hai thấp hơn \qty{2.0}{cm}.
7. Trừ trường của Trái Đất khỏi mọi số đọc. Tại mỗi điểm bên trong, tìm $\partial B_x/\partial x$, $\partial B_y/\partial y$ và rôta theo @eq:dvc-central trong mỗi lớp, và lấy trung bình của hai lớp. Tìm $\partial B_z/\partial z$ từ hai lớp, bằng hiệu của $B_z$ trên \qty{2.0}{cm}.

::: safety
Một nam châm neodymi hút dính vào thép, hay vào một nam châm thứ hai, đủ mạnh để kẹp da và làm sứt mẻ chính nó. Mỗi lần chỉ cầm một nam châm. Để nó xa tầm tay trẻ nhỏ, vì hai nam châm bị nuốt có thể hút nhau xuyên qua thành ruột. Giữ nó cách máy tạo nhịp tim hay một thiết bị cấy ghép khác ít nhất \qty{15}{cm}, và để xa thẻ ngân hàng. Đừng đặt nam châm lên điện thoại, và giữ nó cách cảm biến ít nhất \qty{5}{cm}: một số điện thoại bị bão hòa ở gần \qty{1}{mT}, và một trường mạnh có thể làm sai la bàn cho đến khi bạn hiệu chỉnh lại nó.
:::
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc của mục này là số đọc mô phỏng, không phải số đo thật. Chúng tôi tính chúng từ trường của một lưỡng cực, @eq:dvc-dipole với mômen $m = \qty{0.50}{A.m^2}$ dọc theo $x$. Sau đó, chúng tôi cộng vào mỗi số đọc các sai số của một chiếc điện thoại: nhiễu \qty{0.3}{\mu T} ở mỗi thành phần, sai số \qty{0.1}{cm} ở vị trí của điện thoại và điện thoại bị xoay lệch $0{,}5^\circ$. Kết quả được làm tròn tới \qty{0.1}{\mu T}. Hãy tự đo và dùng số liệu của chính bạn.

Khi không có nam châm, trung bình của bốn số đọc là $(18{,}4; -6{,}1; -43{,}7)$ tính bằng \unit{\mu T}. Đó là trường của Trái Đất theo các trục của điện thoại. Sau khi trừ nó đi, các số đọc tại năm điểm của khuôn sai phân quanh $(12, 0)$ như sau, tính bằng \unit{\mu T}:

| Điểm (cm) | $B_x$ mặt bàn | $B_y$ mặt bàn | $B_z$ mặt bàn | $B_x$ khối kê | $B_y$ khối kê | $B_z$ khối kê |
| --- | --- | --- | --- | --- | --- | --- |
| $(10, 0)$ | 105,7 | 0,1 | 0,0 | 89,3 | -3,4 | -27,2 |
| $(14, 0)$ | 36,7 | 1,5 | -0,2 | 33,5 | -0,3 | -7,3 |
| $(12, 2)$ | 52,1 | 15,8 | -0,4 | 48,5 | 11,8 | -12,3 |
| $(12, -2)$ | 54,2 | -14,1 | 0,2 | 48,0 | -11,9 | -12,4 |
| $(12, 0)$ | 58,7 | 0,3 | -0,1 | 53,0 | -1,3 | -13,9 |

@fig:dvc-lab-field cho thấy cả 50 số đọc. Ở lớp mặt bàn, cảm biến ngang với nam châm, và $B_z$ gần bằng không. Ở lớp khối kê, nam châm ở cao hơn cảm biến, và trường có một thành phần hướng xuống.

::: figure fig:dvc-lab-field {fig=f3-06-lab-field width=1}
Các số đọc mô phỏng của @lab:dvc-magnet-map sau khi trừ trường của Trái Đất, vẽ thành các mũi tên $(B_x, B_y)$, \qty{1}{cm} ứng với \qty{50}{\mu T}; các mũi tên gần nam châm nhất bị cắt ở \qty{1.8}{cm}. (a) Lớp mặt bàn. (b) Lớp khối kê, với một vòng tròn rỗng tại mỗi điểm có diện tích tăng theo $-B_z$.
:::

*Divergence tại $(12, 0)$.* Các giá trị ước lượng nằm ở độ cao giữa hai lớp, thấp hơn tâm của nam châm \qty{1.0}{cm}. Mỗi số hạng dọc theo lưới là trung bình của hai lớp, với $2h = \qty{4.0}{cm}$:
$$ \frac{\partial B_x}{\partial x} \approx \frac12\left(\frac{36.7 - 105.7}{4.0} + \frac{33.5 - 89.3}{4.0}\right)\unit{\mu T/cm} = \frac{-17.25 - 13.95}{2}\,\unit{\mu T/cm} = \qty{-15.60}{\mu T/cm} , $$
$$ \frac{\partial B_y}{\partial y} \approx \frac12\left(\frac{15.8 + 14.1}{4.0} + \frac{11.8 + 11.9}{4.0}\right)\unit{\mu T/cm} = \frac{7.475 + 5.925}{2}\,\unit{\mu T/cm} = \qty{6.70}{\mu T/cm} . $$
Nhìn từ nam châm, lớp mặt bàn cao hơn lớp khối kê \qty{2.0}{cm}, nên
$$ \frac{\partial B_z}{\partial z} \approx \frac{-0.1 + 13.9}{2.0}\,\unit{\mu T/cm} = \qty{6.90}{\mu T/cm} , $$
và divergence là $-15{,}60 + 6{,}70 + 6{,}90 = \qty{-2.00}{\mu T/cm}$. Dọc theo $x$, trường yếu dần \qty{15.6}{\mu T/cm}, và sự tỏa ra dọc theo $y$ và $z$ bù lại gần hết. Tổng chỉ còn 13 phần trăm của số hạng lớn nhất.

*Rôta tại $(12, 0)$.* Theo @eq:dvc-central, lớp mặt bàn cho $(1{,}5 - 0{,}1)/4{,}0 - (52{,}1 - 54{,}2)/4{,}0 = \qty{0.875}{\mu T/cm}$, và lớp khối kê cho $(-0{,}3 + 3{,}4)/4{,}0 - (48{,}5 - 48{,}0)/4{,}0 = \qty{0.650}{\mu T/cm}$. Trung bình của chúng là \qty{0.76}{\mu T/cm}.

*Độ bất định.* Một số đọc gần $(12, 0)$ có ba sai số. Nhiễu là \qty{0.3}{\mu T}. Một sai số \qty{0.1}{cm} ở vị trí của điện thoại, dọc theo hướng trường thay đổi nhanh nhất, \qty{15.6}{\mu T/cm}, cho \qty{1.56}{\mu T}. Khi điện thoại xoay lệch $0{,}5^\circ$, tức \qty{0.0087}{rad}, toàn bộ số đọc theo phương ngang, kể cả trường của Trái Đất, ở đây khoảng \qty{77.3}{\mu T}, cũng xoay theo và thay đổi \qty{0.67}{\mu T}. Gộp lại, $\sigma = \sqrt{0{,}3^2 + 1{,}56^2 + 0{,}67^2}\ \unit{\mu T} = \qty{1.73}{\mu T}$, nếu ba sai số độc lập với nhau. Trong divergence, tám số đọc có thừa số $1/(4h) = 1/(\qty{8.0}{cm})$ và hai giá trị của $B_z$ có thừa số $1/h = 1/(\qty{2.0}{cm})$, nên
$$ \sigma_\mathrm{div} = \sigma\sqrt{\frac{8}{16h^2} + \frac{2}{h^2}} = \sqrt{\frac52}\,\frac{\sigma}{h} = \qty{1.36}{\mu T/cm} , $$
và trong rôta tám số đọc có thừa số $1/(4h)$, nên $\sigma_\mathrm{curl} = \sigma/(\sqrt2\,h) = \qty{0.61}{\mu T/cm}$. Divergence tại $(12, 0)$ là \qty{-2.0(14)}{\mu T/cm}, và rôta là \qty{0.8(6)}{\mu T/cm}.

*Sai số của lưới.* Ngay cả khi số đọc hoàn toàn chính xác, kết quả cũng không bằng không, vì sai phân trung tâm có sai số của @sec:dvc-grids, giảm theo $h^2$. Để tìm độ lớn của nó, áp dụng cùng khuôn sai phân cho trường chính xác của lưỡng cực. Tại $(12, 0)$ ta được ba số hạng $-14{,}76$, $6{,}54$ và $6{,}75$, với tổng \qty{-1.47}{\mu T/cm}. Còn chính các đạo hàm, ở độ cao giữa hai lớp, là $-13{,}97$, $7{,}11$ và $6{,}86$, với tổng bằng không. Đồ thị của mỗi thành phần là đường cong, và hiệu lấy trên \qty{4}{cm} bỏ sót độ cong đó. Vì vậy $\partial B_x/\partial x$ dốc hơn 0,79, $\partial B_y/\partial y$ nhỏ hơn 0,57 và $\partial B_z/\partial z$ nhỏ hơn 0,11 so với giá trị đúng. Bảng cho sai số này tại chín điểm bên trong, tính từ công thức và không có nhiễu, bên cạnh các giá trị tính từ số đọc. Tất cả tính bằng \unit{\mu T/cm}:

| Điểm (cm) | $\partial B_x/\partial x$ | $\nabla \cdot \mathbf{B}$ | sai số lưới | $(\nabla \times \mathbf{B})_z$ | sai số lưới |
| --- | --- | --- | --- | --- | --- |
| $(10, -2)$ | -23,9 | $-1{,}4 \pm 2{,}1$ | -2,3 | $2{,}1 \pm 0{,}9$ | 2,9 |
| $(12, -2)$ | -13,0 | $-1{,}3 \pm 1{,}2$ | -1,0 | $1{,}3 \pm 0{,}5$ | 0,9 |
| $(14, -2)$ | -6,9 | $-0{,}1 \pm 0{,}7$ | -0,4 | $0{,}4 \pm 0{,}3$ | 0,3 |
| $(10, 0)$ | -28,9 | $-1{,}9 \pm 2{,}4$ | -4,3 | $0{,}4 \pm 1{,}1$ | 0,0 |
| $(12, 0)$ | -15,6 | $-2{,}0 \pm 1{,}4$ | -1,5 | $0{,}8 \pm 0{,}6$ | 0,0 |
| $(14, 0)$ | -7,9 | $-0{,}5 \pm 0{,}8$ | -0,6 | $-0{,}1 \pm 0{,}3$ | 0,0 |
| $(10, 2)$ | -24,7 | $-2{,}4 \pm 2{,}1$ | -2,3 | $-2{,}2 \pm 0{,}9$ | -2,9 |
| $(12, 2)$ | -12,2 | $-0{,}7 \pm 1{,}1$ | -1,0 | $-0{,}6 \pm 0{,}5$ | -0,9 |
| $(14, 2)$ | -6,9 | $-0{,}4 \pm 0{,}7$ | -0,4 | $-0{,}6 \pm 0{,}3$ | -0,3 |

@fig:dvc-lab-results vẽ divergence và rôta theo $x$. Hãy so sánh mỗi giá trị với sai số của lưới ở cột bên cạnh. Mọi divergence chỉ lệch khỏi nó không quá 1,0 lần độ bất định, và mọi rôta không quá 1,3 lần.

::: figure fig:dvc-lab-results {fig=f3-06-lab-results width=1}
Divergence (a) và rôta (b) từ các số đọc mô phỏng của @lab:dvc-magnet-map tại chín điểm bên trong, kèm độ bất định, theo $x$: hàng giữa $y = 0$ là các chấm đặc, các hàng $y = \mp\qty{2}{cm}$ là các chấm rỗng vẽ lệch \qty{0.2}{cm} sang trái và sang phải. Các đường là cùng khuôn sai phân áp dụng cho trường chính xác của lưỡng cực, nét liền cho $y = 0$ và nét đứt cho các hàng khác.
:::

*Bài thực hành cho thấy gì.* Ở gần nam châm, các số hạng của divergence lớn tới \qty{29}{\mu T/cm}, nhưng không ở điểm nào tổng của chúng vượt quá 13 phần trăm của số hạng lớn nhất. Sai số của lưới và sai số của các số đọc giải thích được phần còn lại. Không có nguồn nào của $\mathbf{B}$ trên cả lưới, đúng như @eq:dvc-div-b nói. Rôta cũng cho kết luận như vậy. Ở gần nam châm, tại $(10, \mp 2)$, khuôn sai phân cho một rôta $\pm\qty{2.9}{\mu T/cm}$ dù trường không có rôta, và các số đọc cũng ra gần giá trị đó.

Muốn đo tốt hơn, bạn có thể giảm bước đi một nửa. Khi đó sai số của lưới giảm bốn lần, nhưng ảnh hưởng của các sai số trong số đọc tăng gấp đôi, và @exr:dvc-lab-step tìm bước tốt nhất. Giới hạn của phép đo không nằm ở cảm biến, mà ở bước lưới và ở sự cẩn thận khi bạn đặt và xoay điện thoại. Chương 8 dùng các số đọc như thế này để tính thông lượng của $\mathbf{B}$ ra khỏi một cái hộp.
