---
title: "Thực hành: hai con lắc trên một sợi dây"
source: content/Q2-quantum-mechanics/13-transitions/09-tdp-pendulum-lab.md
source_hash: "96740369"
translator: agent
reviewed_by: ""
---

Trong bài thực hành của M2, hai cái chai treo trên một sợi dây, và bạn đã cẩn thận để chúng giống nhau. Bây giờ bạn cố ý làm hỏng điều đó. Bạn làm một con lắc dài thêm từng chút một, và xem bao nhiêu phần dao động còn sang được bên kia. Đường cong mà bạn tìm ra chính là công thức Rabi, và nó chỉ cần mấy cái đai ốc với một sợi dây.

::: lab lab:tdp-pendulums (Một phần phụ thuộc vào độ lệch tần số) {kind=home kit=kitchen}
*Mục tiêu.* Đo xem bao nhiêu phần năng lượng đi từ con lắc này sang con lắc kia, theo độ chênh giữa hai chiều dài. So sánh với @eq:tdp-exchange.

*Dụng cụ.* Sáu đai ốc kim loại giống nhau, càng to càng tốt. $\qty{1}{m}$ dây mềm và $\qty{2}{m}$ chỉ khâu. Hai chiếc ghế có lưng cao bằng nhau, và mấy quyển sách nặng. Một cái thước, một cây bút, và đồng hồ của điện thoại.

*Chuẩn bị.*

1. Đặt hai ghế quay lưng vào nhau, cách nhau $\qty{60}{cm}$, có sách trên mặt ghế. Buộc sợi dây vào một ghế. Quấn đầu kia quanh lưng ghế thứ hai, để bạn nới được dây ra một chút.
2. Mỗi con lắc buộc ba đai ốc vào nhau. Dùng chỉ treo cả hai lên dây, cách nhau $\qty{20}{cm}$ và cách đều điểm giữa, @fig:tdp-lab-setup.
3. Làm cho mỗi sợi chỉ dài $\qty{50.0}{cm}$, từ sợi dây tới giữa các đai ốc. Hai chiều dài phải bằng nhau tới $\qty{1}{mm}$.
4. Dùng bút đánh dấu sợi chỉ 2 ở $\qty{1}{cm}$, $\qty{2}{cm}$ và cứ thế cho tới $\qty{5}{cm}$ dài hơn chiều dài này. Lát nữa, bạn sẽ buộc các đai ốc tại những dấu ấy. Hãy thắt nơ, vì nơ dễ tháo.
5. Nới dây cho tới khi hai điểm treo của hai sợi chỉ nằm thấp hơn đường nối hai ghế $\qty{4}{cm}$. Rồi buộc chặt dây lại.
6. Đặt thước lên một chồng sách, sát dưới các đai ốc. Thước phải nằm vuông góc với sợi dây, theo hướng dao động.

*Thời gian chuyển sang.*

7. Giữ con lắc 2 đứng yên. Kéo con lắc 1 sang bên $\qty{5}{cm}$, vuông góc với sợi dây. Thả cả hai, và bấm đồng hồ.
8. Dừng đồng hồ khi con lắc 1 đứng yên lần đầu tiên. Làm ba lần rồi lấy trung bình. Đó là $t_0$, và $\Omega = \pi/t_0$.

*Phần được chuyển sang.*

9. Làm sợi chỉ 2 dài thêm $\qty{1}{cm}$. Bắt đầu như ở bước 7.
10. Nhìn con lắc 2. Khi dao động của nó lớn nhất, hãy đọc biên độ $A_2$ của nó. Cùng lúc ấy, con lắc 1 có dao động nhỏ nhất. Trong lần chạy thứ hai, hãy đọc biên độ này, $A_1$. Ghi cả thời điểm dao động lớn nhất.
11. Tính phần chuyển sang $S = A_2^2/(A_1^2 + A_2^2)$.
12. Lặp lại các bước 9 đến 11 cho 2, 3, 4 và $\qty{5}{cm}$.

::: figure fig:tdp-lab-setup {fig=q2-13-pendulums width=0.9}
Cách bố trí, nhìn từ phía trước. Cả hai con lắc lắc về phía bạn rồi ra xa bạn. Sợi dây chùng xuống $\qty{4}{cm}$, và con lắc 2 có sợi chỉ dài hơn.
:::

::: safety
Đặt sách lên ghế trước khi buộc dây. Giữ mắt cách xa các đai ốc đang lắc, và tháo dây xuống khi làm xong, để không ai vướng vào.
:::
:::

## Công thức nói gì

Hai con lắc là hai trạng thái. Phần năng lượng là xác suất, và sợi dây là liên kết. Độ lệch tần số là hiệu của hai tần số góc.

Một con lắc có tần số góc $\omega$ xử sự như một con lắc dài $\ell = g/\omega^2$. Với cách bố trí của ta, mười dao động mất $\qty{14.55}{s}$. Từ đó $\omega = \qty{4.32}{rad/s}$ và $\ell = \qty{52.6}{cm}$, hơi dài hơn sợi chỉ, vì sợi dây nhượng bộ một chút. Nếu sợi chỉ dài thêm $\Delta L$, độ lệch tần số là
$$ \delta = \sqrt{\frac{g}{\ell}} - \sqrt{\frac{g}{\ell + \Delta L}} . $$ {#eq:tdp-lab}
Một xentimét làm nên $\qty{0.040}{rad/s}$. Đó là một phần trăm.

*Vì sao phần chuyển sang đáng tin.* Không khí lấy năng lượng của cả hai con lắc. Nhưng bạn đọc hai biên độ tại cùng một lúc, nên phần mất mát triệt tiêu trong $S$.

## Bạn sẽ thấy gì

@eq:cpl-lab-modes của M2 cho liên kết. Với hai ghế cách nhau $\qty{60}{cm}$, hai con lắc cách nhau $\qty{20}{cm}$ và độ chùng $\qty{4}{cm}$, lần đứng yên đầu tiên đến sau $t_0 = \qty{28.7}{s}$. Vậy $\Omega = \qty{0.109}{rad/s}$. Mọi thứ khác trong @tbl:tdp-lab suy ra từ một con số này. Các giá trị ấy được tính ra, không phải đo được.

| $\Delta L$ (cm) | $\delta$ (rad/s) | Phần chuyển sang theo công thức | Thời gian tới dao động lớn nhất (s) |
| --- | --- | --- | --- |
| 0 | 0 | 1.00 | 28.7 |
| 1 | 0.040 | 0.88 | 27 |
| 2 | 0.080 | 0.65 | 23 |
| 3 | 0.118 | 0.46 | 20 |
| 4 | 0.155 | 0.33 | 17 |
| 5 | 0.192 | 0.24 | 14 |

: Những gì công thức Rabi hứa hẹn cho bài thực hành. {#tbl:tdp-lab}

::: figure fig:tdp-lab-traces {fig=q2-13-lab-traces width=1}
Dao động của hai con lắc, tính ra khi không có không khí. (a) Hai chiều dài bằng nhau. Con lắc 1 đứng yên hẳn, và mọi thứ sang bên kia. (b) Con lắc 2 dài hơn $\qty{3}{cm}$. Phần sang bên kia ít hơn, và nó trở về sớm hơn.
:::

*Phần chuyển sang giảm.* Một xentimét chưa làm được gì nhiều. Với ba xentimét, chưa tới một nửa sang bên kia. Thang đo do liên kết đặt ra: tại $\delta = \Omega$, phần chuyển sang là một nửa.

*Thời gian cũng giảm.* Độ lệch tần số lớn hơn làm cho việc chuyển sang ít hơn *và* nhanh hơn, @fig:tdp-lab-traces. Nhiều người tưởng nó chậm hơn.

*Chờ đợi không giúp được gì.* Sau khi con lắc 2 dao động mạnh nhất, năng lượng quay trở lại. Con lắc 1 không bao giờ đứng yên hẳn.

::: figure fig:tdp-lab-share {fig=q2-13-lab-share width=1}
Phần năng lượng sang bên kia theo chiều dài thêm của sợi chỉ 2. Đường: @eq:tdp-exchange với $\Omega = \qty{0.109}{rad/s}$. Các điểm: phép tính đầy đủ với hai mode của sợi dây.
:::

*Công thức tốt đến đâu?* Phép tính đầy đủ cho những phần thấp hơn, nhiều nhất là 0,03, @fig:tdp-lab-share. Sợi chỉ dài hơn còn làm liên kết yếu đi một chút, và công thức không biết điều này. Số đọc của bạn sẽ tản mát hơn thế. Sai số $\qty{2}{mm}$ ở mỗi biên độ làm một phần gần một nửa thay đổi khoảng 0,05.

*Có thể hỏng ở đâu.* Nếu con lắc 1 không đứng yên hẳn khi hai sợi chỉ bằng nhau, thì hai sợi chỉ không bằng nhau. Hãy rút ngắn sợi dài hơn đi một hai milimét. Nếu dao động biến thành hình elip, bạn đã kéo không đúng hướng vuông góc với sợi dây.

*Bài thực hành không cho thấy điều gì.* Con lắc không phải là vật thể lượng tử. Bạn thấy phần năng lượng tại mọi lúc, và việc nhìn không làm thay đổi gì. Nguyên tử thì khác. Nếu bạn nhìn, bạn tìm thấy *toàn bộ* năng lượng ở trạng thái 1 hoặc toàn bộ ở trạng thái 2. Công thức cho các xác suất. Phương trình là một, còn ý nghĩa thì khác.

::: check chk:tdp-lab
1. Bạn nới thêm dây, nên độ chùng lớn hơn. $t_0$ và phần chuyển sang với $\Delta L = \qty{3}{cm}$ thay đổi ra sao?
2. Một người bạn làm sợi chỉ 2 ngắn đi $\qty{2}{cm}$ chứ không dài thêm. Bạn ấy thấy gì?
3. Trong bài thực hành, không có gì đẩy theo nhịp. Nó thuộc về mục nào của chương, và vì sao nó vẫn cho công thức Rabi?
:::
