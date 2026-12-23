---
title: "Thực hành: tốc độ ánh sáng từ một lò vi sóng"
source: content/E1-electricity-and-magnetism/13-em-waves/06-emw-microwave-lab.md
source_hash: "647bd27c"
translator: agent:e1ch13
reviewed_by: ""
---

Hãy lấy đĩa xoay ra khỏi một [lò vi sóng]{.idx}, và một thanh sô-cô-la sẽ chảy thành từng điểm, giữa các điểm đó sô-cô-la vẫn cứng. Lò là một hộp kim loại chứa đầy một sóng dài khoảng \qty{12}{cm}. Các thành lò phản xạ sóng, và các sóng đi tới đi lui tạo thành một [sóng dừng]{.idx sub="trong lò vi sóng"}, như trong @exr:emw-standing. Ở nơi trường lớn, thức ăn nóng nhanh; ở nơi trường nhỏ, thức ăn vẫn nguội. Vì thế lò có một [đĩa xoay]{.idx key="lò vi sóng!đĩa xoay của"}: nó đưa thức ăn đi qua các chỗ nóng và chỗ nguội. Các điểm chảy cách nhau nửa bước sóng, và nhãn của lò cho biết tần số. Gộp lại, chúng cho tốc độ ánh sáng.

## Các điểm nóng cách nhau nửa bước sóng

Theo @exr:emw-standing, hai sóng bằng nhau truyền ngược chiều nhau cộng lại thành $E_x = 2E_0\cos(kz)\cos(\omega t)$. Trường dao động mạnh nhất ở nơi $|\cos kz| = 1$, tại $kz = 0, \pi, 2\pi, \dots$, và khoảng cách giữa hai chỗ như thế là $\pi/k = \lambda/2$. Sự đốt nóng tỉ lệ với $E^2$, nên các điểm nóng cách nhau nửa bước sóng (@fig:emw-oven-modes a). Với tần số $f$ trên nhãn, $c = f\lambda$ cho
$$ c = 2df , $$ {#eq:emw-oven-c}
trong đó $d$ là khoảng cách giữa hai điểm kề nhau.

::: figure fig:emw-oven-modes {fig=e1-13-oven-modes width=1}
(a) Một sóng dừng giữa hai thành kim loại. Đường cong là giá trị lớn nhất của $|E|$ tại mỗi chỗ; nó bằng không ở các thành và lớn nhất ở giữa, cứ mỗi nửa bước sóng. (b) Giá trị trung bình của $E^2$ trong một chu kì, nhìn từ trên xuống, cho một kiểu sóng vừa với một hộp $\qty{33.0}{cm}$ nhân $\qty{32.6}{cm}$ ở $\qty{2.45}{GHz}$. Màu đậm là nóng. Hãy so khoảng cách giữa các điểm theo hai hướng với $\lambda/2 = \qty{6.1}{cm}$.
:::

Một lò là một cái hộp, không phải một cặp thành, và sóng dừng có một kiểu theo cả ba hướng. Một sóng nảy qua lại giữa hai thành dưới góc $\alpha$ so với pháp tuyến của chúng tạo ra các điểm cách nhau $\lambda/(2\cos\alpha)$ dọc theo pháp tuyến đó, không bao giờ nhỏ hơn $\lambda/2$. Trong @fig:emw-oven-modes (b), các điểm cách nhau \qty{6.6}{cm} theo một cạnh và \qty{16.3}{cm} theo cạnh kia. Vậy hãy đo dọc theo đường mà các điểm gần nhau nhất. Ngay cả ở đó, khoảng cách có thể lớn hơn $\lambda/2$ vài phần trăm, nên @eq:emw-oven-c thường cho giá trị của $c$ hơi lớn hơn giá trị đúng.

::: lab lab:emw-microwave-c (Tốc độ ánh sáng từ sô-cô-la trong một lò vi sóng) {kind=home kit=kitchen}
*Dụng cụ.* Một lò vi sóng có đĩa xoay nhấc ra được, và một người lớn biết dùng lò. Một chiếc đĩa phẳng dùng được trong lò, không có viền hay hoa văn kim loại. Ba thanh sô-cô-la thường, phẳng và dài ít nhất \qty{20}{cm}, hoặc các lát phô mai xếp sát cạnh nhau. Một cốc nước. Một thước chia milimét, một cây tăm và một cây bút.

*Các bước.*

1. Tìm nhãn của lò, ở mặt sau hoặc bên trong khung cửa. Ghi lại tần số. Phần lớn các lò hoạt động ở \qty{2450}{MHz}, nhưng hãy dùng con số trên nhãn của lò bạn.
2. Lấy đĩa xoay bằng thủy tinh và vòng bánh xe bên dưới nó ra, để không còn gì xoay. Úp ngược chiếc đĩa và đặt nó lên sàn lò, tránh trục quay ở giữa. Đặt cốc nước ở một góc. Lò không bao giờ được chạy rỗng: nước hấp thụ phần công suất mà sô-cô-la không hấp thụ.
3. Đặt nằm một thanh sô-cô-la lên đĩa, gần giữa, dọc theo chiều rộng của lò. Đóng cửa và đun ở công suất tối đa trong \qty{15}{s}. Nhìn qua cửa: nếu không có điểm nào trông mềm hay bóng, đun thêm \qty{5}{s}, nhưng tổng cộng không bao giờ quá \qty{20}{s}.
4. Lấy đĩa ra bằng găng tay lò. Tìm các điểm mềm bằng cây tăm, và đánh dấu giữa mỗi điểm trên đĩa hoặc trên giấy gói. Đo vị trí của mỗi dấu tính từ một đầu thanh, chính xác đến milimét.
5. Để lò nghỉ một phút. Lặp lại các bước 3 và 4 với một thanh mới ở một chỗ khác dọc theo chiều rộng, và với thanh thứ ba dọc theo chiều sâu của lò, từ trước ra sau.
6. Lắp đĩa xoay trở lại khi bạn làm xong.

::: safety
Hãy làm bài thực hành này cùng một người lớn. Không bao giờ chạy lò rỗng, và giữ cốc nước trong lò ở mọi lần chạy. Lấy đĩa xoay ra hoặc bảo đảm rằng nó không thể xoay, và dùng những lần chạy ngắn từ \qty{15}{s} đến \qty{20}{s}. Sô-cô-la chảy, chiếc đĩa và nước có thể nóng: hãy dùng găng tay lò và để chúng nguội trước khi chạm vào. Không cho kim loại vào lò: không giấy bạc, không thìa, không đĩa có viền kim loại. Không bao giờ mở, tháo rời hay sửa đổi lò, và không bao giờ tìm cách chạy lò khi cửa mở hay vô hiệu hóa công tắc cửa. Nếu bạn thấy tia lửa, ngửi thấy mùi cháy hoặc lò phát ra tiếng lạ, hãy dừng lò ngay và rút phích cắm. Chỉ ăn sô-cô-la sau khi nó đã nguội.
:::
:::

## Phân tích

Từ các vị trí $x_1, x_2, \dots, x_n$ của các điểm trên một thanh, lấy $d = (x_n - x_1)/(n - 1)$. Khoảng cách từ điểm đầu đến điểm cuối được đọc với cùng sai số như một khoảng, nên nó cho sai số trên mỗi khoảng nhỏ hơn so với đọc từng khoảng một. Rồi @eq:emw-oven-c cho $c$.

*Một bản ghi mẫu.* Các số dưới đây lấy từ một lần chạy mô phỏng, với các điểm cách nhau \qty{6.2}{cm} và sai số ngẫu nhiên vài milimét ở mỗi vị trí. Chúng không phải là một phép đo. Hãy dùng các số của chính bạn. @fig:emw-lab-chocolate cho thấy thanh 1.

| Thanh | Hướng | Vị trí các điểm (cm) | $d$ (cm) |
| --- | --- | --- | --- |
| 1 | chiều rộng | 2,1; 8,4; 14,3; 20,9 | 6,27 |
| 2 | chiều rộng | 3,2; 9,1; 15,6 | 6,20 |
| 3 | chiều sâu | 1,6; 7,6; 13,8 | 6,10 |

::: figure fig:emw-lab-chocolate {fig=e1-13-lab-chocolate width=1}
Thanh 1 của lần chạy mô phỏng, đúng tỉ lệ, với thước đặt bên dưới. Các mảng tô màu là các điểm mềm, và các vạch đánh dấu giữa của chúng. Mỗi vị trí được đọc chính xác đến khoảng \qty{3}{mm}, vì một điểm rộng hơn một xentimét.
:::

Giá trị trung bình của ba giá trị là $d = \qty{6.19}{cm}$. Với tần số trên nhãn \qty{2.45}{GHz},
$$ c = 2df = 2 \times \qty{0.0619}{m} \times \qty{2.45e9}{Hz} = \qty{3.03e8}{m/s} . $$

## Độ bất định

Ba sai số cộng lại. Giữa của một điểm mềm có thể tìm được chính xác đến khoảng \qty{3}{mm}, vì một điểm rộng hơn một xentimét. Ở thanh 1, điều này cho $\sqrt{2} \times \qty{0.3}{cm}/3 = \qty{0.14}{cm}$ cho $d$, và ở các thanh 2 và 3 nó cho \qty{0.21}{cm}. Giá trị trung bình của ba thanh có sai số $\sqrt{0{,}14^2 + 0{,}21^2 + 0{,}21^2}/3 = \qty{0.11}{cm}$, tức 1,8 phần trăm. Tần số của một [magnetron]{.idx} có thể khác nhãn khoảng 1 phần trăm, và nó dịch đi khi lò nóng lên và theo thức ăn bên trong. Hai sai số này cộng theo bình phương thành 2,0 phần trăm, nên lần chạy mô phỏng cho
$$ c = (3.03 \pm 0.06) \times 10^{8}\ \mathrm{m/s} . $$
Giá trị chính xác \const{c} nằm trong khoảng này (@fig:emw-lab-result). Sai số thứ ba là sai số của cái hộp: như đã chỉ ra ở trên, khoảng cách có thể lớn hơn $\lambda/2$, và sai số này chỉ có thể làm $c$ lớn lên, không bao giờ làm nó nhỏ đi. Nếu giá trị của bạn lớn hơn giá trị đúng một lượng vượt quá sai số, hãy tìm một hướng mà các điểm gần nhau hơn.

::: figure fig:emw-lab-result {fig=e1-13-lab-result width=0.85}
Tốc độ ánh sáng từ mỗi thanh của lần chạy mô phỏng và từ giá trị trung bình của chúng, với các thanh sai số của việc đọc và của tần số. Đường thẳng đứng là giá trị chính xác $c$.
:::

Một lò có sàn phẳng và không có đĩa xoay có một cánh quạt hoặc ăng ten xoay bên dưới sàn, liên tục dịch chuyển kiểu sóng, và sô-cô-la chảy khắp nơi. Bài thực hành này cần một lò có đĩa xoay.
