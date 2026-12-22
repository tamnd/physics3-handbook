---
title: "Thực hành: một viên bi rơi và một con lắc"
source: content/F2-measurement-and-uncertainty/08-combining-measurements/07-cmb-free-fall-lab.md
source_hash: "3a95fdbb"
translator: agent
reviewed_by: ""
---

Một viên bi thả từ mặt bàn chạm sàn trong chưa đầy nửa giây. Điện thoại có thể bấm giờ cú rơi đó nhờ âm thanh: một tiếng gõ khởi động đồng hồ và tiếng chạm sàn dừng nó lại (@fig:cmb-lab-setup). Từ độ cao và thời gian, bạn có $g$, bằng một phương pháp hầu như không có gì chung với con lắc của Chương 5. Vậy hai kết quả kiểm tra lẫn nhau. Nếu chúng khớp, bạn gộp chúng lại; nếu không, có gì đó sai, và bài thực hành này chỉ cách tìm ra nó.

::: figure fig:cmb-lab-setup {fig=f2-08-lab-setup width=1}
Cách bố trí bài thực hành. (a) Một cây thước nằm trên bàn, một đầu chìa ra ngoài mép bàn, và một viên bi đặt trên đầu đó. Ngón tay búng vào thước làm thước văng đi, và viên bi rơi qua độ cao $H$ xuống sàn. (b) Điện thoại nằm trên bàn gần cây thước và nghe bằng micrô. Tiếng búng ngón tay ở ngay cạnh nó; âm thanh chạm sàn phải đi lên khoảng 1 m từ sàn. (c) Thước dây đo $H$ từ sàn đến đáy viên bi.
:::

Viên bi bắt đầu từ trạng thái nghỉ và rơi với gia tốc không đổi, nên $H = g t^2/2$, và
$$ g = \frac{2H}{t^2} . $$ {#eq:cmb-free-fall}
Thời gian vào công thức dưới dạng bình phương, nên độ bất định tương đối của nó được tính hai lần. Với $H = 1$ m, cú rơi mất khoảng 0,45 s, và sai 1 ms ở $t$ làm $g$ lệch khoảng 0,4 phần trăm.

::: lab lab:cmb-free-fall (Sự rơi tự do của một viên bi, bấm giờ bằng âm thanh) {kind=home kit=phone}
*Mục tiêu.* Đo $g$ từ thời gian rơi của một viên bi qua $H = \qty{1.000}{m}$, cùng độ bất định của nó. Kiểm tra tính tương thích với con lắc của bạn ở Chương 5, và gộp hai kết quả nếu chúng qua phép kiểm tra.

*Dụng cụ.* Một điện thoại có ứng dụng phyphox với đồng hồ bấm giờ âm thanh của nó [@phyphox-acoustic-stopwatch; @staacks2018]. Một viên bi thép hoặc bi ve. Một cây thước cứng dài 30 cm. Một thước dây thép. Một cái bàn và một mặt sàn cứng.

*Các bước.*

1. Đặt bàn trên sàn cứng. Đặt thước lên bàn sao cho vài xentimét chìa ra ngoài mép, và đặt viên bi lên đầu đó.
2. Kê sách dưới thước, hoặc chọn bàn cao hơn, cho đến khi đáy viên bi cách sàn $\qty{1.000}{m}$. Đo $H$ bằng thước dây thép từ sàn đến đáy viên bi.
3. Bật đồng hồ bấm giờ âm thanh, và đặt ngưỡng sao cho tiếng gõ khởi động được nó còn tiếng ồn trong phòng thì không.
4. Búng thước sang ngang, mạnh và nhanh, để thước rời khỏi viên bi đang ở trên không. Đồng hồ dừng khi viên bi chạm sàn. Ghi thời gian đến mili giây gần nhất.
5. Lặp lại cho mười lần thả. Bỏ lần thả nào mà viên bi chạm vào thước khi rơi.
6. Tìm $\bar{t}$, $s$ và $s/\sqrt{10}$. Tìm $u(H)$ từ thước dây, từ số đọc ở mỗi đầu, và từ việc bạn xác định đáy viên bi tốt đến đâu.
7. Tìm $g$ theo @eq:cmb-free-fall và $u$ của nó theo định luật lan truyền. Rồi kiểm tra nó với con lắc của bạn.

::: safety
Dọn sạch chỗ viên bi rơi xuống, và nhặt viên bi lên sau mỗi lần thả; viên bi trên sàn có thể làm người khác trượt ngã. Giữ bàn chân và điện thoại tránh khỏi đường rơi. Không đứng lên bàn hay ghế. Để bi nhỏ và bi ve xa tầm tay trẻ nhỏ, vì trẻ có thể nuốt phải.
:::
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc của mục này là số đọc mô phỏng, không phải một phép đo. Chúng được tạo ra cho $g = \qty{9.8100}{m/s^2}$ và $H = \qty{1.0000}{m}$, với độ tản 2 ms ở mỗi thời gian, cùng với âm thanh chạm sàn đến muộn được mô tả bên dưới. Mười thời gian, tính bằng s:

| Lần thả | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $t$ | 0,450 | 0,453 | 0,454 | 0,457 | 0,456 | 0,455 | 0,454 | 0,456 | 0,454 | 0,454 |

Giá trị trung bình là $\bar{t} = \qty{0.4543}{s}$, với $s = \qty{1.9465}{ms}$ và $u(\bar{t}) = s/\sqrt{10} = \qty{0.61554}{ms}$. Độ cao là $H = \qty{1.000}{m}$. Bảng tổng hợp độ bất định của nó có ba số hạng. Cấp chính xác của thước dây cho $u = \qty{0.28868}{mm}$. Hai đầu, mỗi đầu đọc đến milimét gần nhất, cho $\sqrt{2} \times 0{,}5/\sqrt{3}\ \mathrm{mm} = \qty{0.40825}{mm}$. Đáy viên bi, xác định trên thước dây trong khoảng $\pm 2$ mm, cho $2/\sqrt{3}\ \mathrm{mm} = \qty{1.1547}{mm}$. Gộp lại, $u(H) = \qty{1.2583}{mm}$.

Khi đó $g = 2 \times 1{,}000/0{,}4543^2 = \qty{9.690463}{m/s^2}$. Các hệ số độ nhạy là $\partial g/\partial H = 2/\bar{t}^2 = \qty{9.690463}{s^{-2}}$ và $\partial g/\partial t = -4H/\bar{t}^3 = \qty{-42.6611}{m/s^3}$. Bảng tổng hợp độ bất định:

| Đầu vào | $u(x_i)$ | Đóng góp vào $u(g)$, m/s² |
| --- | --- | --- |
| $H$ | 1,2583 mm | 0,012194 |
| $\bar{t}$ | 0,61554 ms | 0,026260 |
| Tổng hợp | | 0,028953 |

Vậy $g = \qty{9.690}{m/s^2}$ với $u = \qty{0.029}{m/s^2}$. Thời gian chiếm ưu thế, đúng như bình phương của $t$ đã báo trước. @fig:cmb-lab-results cho thấy các số đọc và kết quả.

::: figure fig:cmb-lab-results {fig=f2-08-lab-results width=1}
Các số đọc mô phỏng và kết quả của bài thực hành. (a) Mười thời gian rơi dưới dạng các chấm, tính bằng ms, quanh giá trị trung bình 454,3 ms. (b) Hai đóng góp vào $u(g)$ dưới dạng các cột: độ cao 0,0122 và thời gian 0,0263, tính bằng m/s². (c) Viên bi rơi, $9{,}6905 \pm 0{,}0290$, bên cạnh con lắc điện thoại, $9{,}8085 \pm 0{,}0193$, tính bằng m/s². Hai thanh không đến gần nhau.
:::

## Phép kiểm tra không qua

Con lắc của Chương 5, với hiệp phương sai của Chương 7, cho $\qty{9.808494}{m/s^2}$ với $u = \qty{0.019301}{m/s^2}$. @ex:cmb-difference đã kiểm tra cặp này, có tính thước dây chung, và tìm được $\zeta = -3{,}45$. Hai kết quả không tương thích.

Trước hết, điều không nên làm. Trung bình có trọng số của hai kết quả sẽ là $\qty{9.7722}{m/s^2}$ với $u = \qty{0.0161}{m/s^2}$, và tỉ số Birge của nó là 3,39, với hai kết quả thì bằng $\lvert \zeta \rvert$. Giá trị trung bình đó thấp hơn con lắc $\qty{0.0363}{m/s^2}$ và cao hơn viên bi $\qty{0.0817}{m/s^2}$, tức 2,3 và 5,1 lần $u$ của chính nó, nên nó không khớp với kết quả nào. Một điều kiện của trung bình có trọng số không thỏa mãn, nên giá trị trung bình không phải là một kết quả (@sec:cmb-consistency).

Vậy hãy tìm nguyên nhân. Viên bi cho giá trị thấp, tức $t$ của nó dài, hoặc $H$ của nó ngắn. Muốn giải thích khoảng chênh, $H$ phải ngắn đi 12,2 mm, gần mười lần $u(H)$. Thời gian mới là nghi phạm, và vị trí của điện thoại để lộ nó. Tiếng gõ ở ngay cạnh điện thoại, nên âm thanh của nó đến tức thì. Âm thanh chạm sàn phải đi lên khoảng 1 m từ sàn. Với $\qty{343}{m/s}$, ở gần 20 °C, quãng đó mất $\qty{2.9155}{ms}$. Mọi thời gian đều dài thêm chừng ấy, và lấy trung bình mười lần cũng không loại được nó, vì nó như nhau ở mọi lần thả. Độ trễ 2,9 ms trên 454 ms làm $g$ thấp đi khoảng 1,3 phần trăm, tức $\qty{0.1256}{m/s^2}$, gần với khoảng chênh $\qty{0.118}{m/s^2}$.

Đây là một sai số hệ thống. Nó dịch mọi số đọc theo cùng một hướng, nên không lần lặp lại nào làm lộ ra nó. Số hiệu chính của nó cần độ bất định riêng, từ tốc độ âm thanh và quãng đường. Chương 12 thực hiện hiệu chính đó và hoàn thiện bảng tổng hợp; @exr:cmb-lab-result làm một hiệu chính đầu tiên. Bài học lúc này nằm ở thứ tự các bước: kiểm tra, rồi tìm nguyên nhân, và chỉ sau đó mới gộp.

::: check chk:cmb-lab
1. Đầu vào nào chiếm ưu thế trong $u(g)$ của viên bi rơi, và vì sao nó được tính hai lần?
2. Vì sao lấy trung bình mười lần thả không loại được độ trễ của âm thanh?
3. Bạn sẽ đặt điện thoại ở đâu để hai âm thanh đi cùng một quãng đường?
:::
