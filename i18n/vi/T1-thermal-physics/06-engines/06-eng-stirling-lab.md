---
title: "Thực hành: động cơ Stirling đồ chơi"
source: content/T1-thermal-physics/06-engines/06-eng-stirling-lab.md
source_hash: "fc55f8fc"
translator: agent
reviewed_by: ""
---

Tốc độ quay của động cơ phụ thuộc thế nào vào độ chênh nhiệt độ làm nó chạy? Một động cơ Stirling đồ chơi đặt trên cốc nước nóng cho câu trả lời ngay tại nhà. Khi nước nguội đi, độ chênh giảm, và động cơ quay chậm dần cho tới khi dừng. Hai đầu dò ghi lại nhiệt độ, còn điện thoại đếm số vòng quay (@fig:eng-lab-setup).

::: figure fig:eng-lab-setup {fig=t1-06-lab-setup width=1}
Bộ dụng cụ của @lab:eng-stirling, hình không theo tỉ lệ. Động cơ Stirling đồ chơi đặt trên cốc nước nóng. Đầu dò 1 luồn qua miệng cốc vào trong nước, đầu dò 2 được dán băng dính lên tấm trên. Cả hai nối với Arduino. Một mẩu băng dính trên vành bánh đà đánh dấu từng vòng cho điện thoại.
:::

::: lab lab:eng-stirling (Động cơ Stirling đồ chơi) {kind=home kit=maker}
*Mục tiêu.* Cho động cơ Stirling đồ chơi chạy trên cốc nước nóng, ghi lại nhiệt độ của nước, nhiệt độ của tấm trên và tốc độ quay của động cơ khi nước nguội dần. Vẽ tốc độ quay theo độ chênh nhiệt độ, và tìm độ chênh mà ở đó động cơ dừng. Sau đó cho nó chạy trên nước đá.

*Dụng cụ.* Cần một động cơ Stirling đồ chơi loại chạy trên cốc, có tấm kim loại rộng khoảng \qty{10}{cm}, và một cốc vừa với động cơ. Thêm ấm đun nước, hai đầu dò DS18B20 nối với Arduino của @lab:tem-jar-zero, băng dính và điện thoại quay được video. Phần 2 cần một bát nước đá viên rộng xấp xỉ động cơ.

*Các bước, phần 1.*

1. Đặt cả hai đầu dò vào cùng một cốc nước ở nhiệt độ phòng và ghi số đọc trong một phút. Ghi lại độ chênh giữa hai số đọc để sau này trừ đi.
2. Dán một mẩu băng dính trắng lên vành bánh đà. Dán đầu dò 2 nằm phẳng trên tấm trên, tránh xa các bộ phận chuyển động.
3. Rót nước khoảng \qty{80}{°C} từ ấm vào cốc, tới cách miệng cốc khoảng \qty{1}{cm}. Thả đầu dò 1 qua miệng cốc vào nước, rồi đặt động cơ lên cốc.
4. Bắt đầu ghi, mỗi đầu dò một số đọc sau mỗi \qty{10}{s}. Sau một phút, đẩy bánh đà cho nó quay. Nếu nó dừng, đẩy theo chiều ngược lại.
5. Cứ mười phút một lần, quay video bánh đà trong \qty{20}{s}. Phát lại video chậm và đếm số vòng của mẩu băng dính. Ghi lại số vòng và thời điểm.
6. Làm tiếp cho tới khi động cơ dừng, mất hơn một giờ.

*Các bước, phần 2.*

7. Đổ đá và một ít nước lạnh vào bát, đặt đầu dò 1 vào đó rồi đặt động cơ lên bát. Chờ năm phút cho tấm dưới nguội đi.
8. Đẩy bánh đà theo chiều nó đã quay khi ở trên nước nóng. Sau đó đẩy theo chiều ngược lại. Ghi lại chiều mà nó tiếp tục quay, và đếm số vòng trong \qty{20}{s}.

::: safety
Nước từ ấm có thể gây bỏng. Đặt cốc trên mặt bàn phẳng, chắc chắn, xa mép bàn, và cầm động cơ ở đế chứ không cầm ở bánh đà. Tấm dưới nóng lên khi đặt trên cốc. Giữ ngón tay và tóc tránh xa tay quay và bánh đà khi chúng đang quay. Không bao giờ đốt nóng động cơ trên lửa hay trên bếp, vì keo và các chi tiết nhựa không chịu được.
:::
:::

## Phân tích phần 1

*Mô hình.* Theo @eq:eng-stirling-work, công lí tưởng trong một vòng tỉ lệ với độ chênh nhiệt độ $\Delta T$. Ma sát lấy đi một phần công ấy. Ma sát khô ở tay quay lấy đi gần như cùng một công trong mỗi vòng, còn lực cản của không khí lấy đi nhiều hơn khi quay nhanh hơn. Gọi công lí tưởng là $a_1\,\Delta T$, ma sát khô là $a_2$ và lực cản là $a_3 f$, với $f$ là số vòng quay mỗi giây. Động cơ ổn định ở tốc độ mà công vừa đủ bù ma sát, $a_1\,\Delta T = a_2 + a_3 f$. Vậy
$$ f = \frac{a_1}{a_3}\,(\Delta T - \Delta T_0) , \qquad \Delta T_0 = \frac{a_2}{a_1} . $$ {#eq:eng-lab-line}
Tốc độ quay phải tăng tuyến tính theo $\Delta T$, và động cơ phải dừng ở $\Delta T_0$, nơi công lí tưởng trong một vòng bằng ma sát khô.

*Số đọc mô phỏng.* Các số đo dưới đây là số đo mô phỏng, không phải kết quả đo thật. Chúng được tạo cho nước nguội từ \qty{80}{°C} về phía nhiệt độ phòng \qty{21}{°C} với hằng số thời gian \qty{45}{min}. Tấm trên nóng lên một lượng bằng $0{,}15$ phần nhiệt độ nước vượt quá nhiệt độ phòng. Động cơ tuân theo @eq:eng-lab-line với hệ số góc $0{,}055$ vòng mỗi giây cho mỗi kelvin và dừng ở \qty{8}{K}, có thêm chút nhiễu. Mỗi nhiệt độ được làm tròn theo bước của đầu dò, \qty{0.0625}{K}.

| $t$ (min) | nước (°C) | tấm trên (°C) | $\Delta T$ (K) | số vòng trong \qty{20}{s} | $f$ (vòng/s) |
| --- | --- | --- | --- | --- | --- |
| 0 | 80,0000 | 29,7500 | 50,2500 | 46 | 2,30 |
| 10 | 68,2500 | 28,1875 | 40,0625 | 35 | 1,75 |
| 20 | 58,7500 | 26,6875 | 32,0625 | 26 | 1,30 |
| 30 | 51,3750 | 25,5000 | 25,8750 | 21 | 1,05 |
| 40 | 45,2500 | 24,5625 | 20,6875 | 13 | 0,65 |
| 50 | 40,3750 | 23,9375 | 16,4375 | 10 | 0,50 |
| 60 | 36,5625 | 23,3125 | 13,2500 | 6 | 0,30 |
| 70 | 33,3750 | 22,8750 | 10,5000 | 2 | 0,10 |
| 80 | 31,0625 | 22,5625 | 8,5000 | 1 | 0,05 |

*Phép khớp.* @fig:eng-lab-readings a vẽ hai nhiệt độ theo thời gian, còn @fig:eng-lab-readings b vẽ tốc độ quay theo $\Delta T$. Đường thẳng bình phương tối thiểu qua chín điểm có hệ số góc $0{,}0544(10)$ vòng mỗi giây cho mỗi kelvin và tung độ gốc $-0{,}43(3)$ vòng mỗi giây. Các phần dư nằm trong $0{,}07$ vòng mỗi giây, tức một vòng rưỡi trong \qty{20}{s} của một đoạn video. Đường thẳng cắt $f = 0$ tại
$$ \Delta T_0 = \frac{0.426}{0.0544} = \qty{7.8(4)}{K} . $$
Dưới khoảng \qty{8}{K}, động cơ không bù nổi ma sát, và nó dừng ngay sau số đo cuối cùng.

::: figure fig:eng-lab-readings {fig=t1-06-lab-readings width=1}
Số đọc mô phỏng của @lab:eng-stirling. (a) Nhiệt độ của nước và của tấm trên theo thời gian. Động cơ dừng sau khoảng \qty{80}{min}. (b) Tốc độ quay theo độ chênh nhiệt độ, thanh sai số bằng một vòng trong \qty{20}{s}. Đường thẳng là đường khớp bình phương tối thiểu, cắt trục hoành tại $\Delta T_0 = \qty{7.8}{K}$.
:::

*Đường thẳng cho biết gì.* Công trong một vòng tỉ lệ với $\Delta T$, như @eq:eng-stirling-work cho thấy, và vì thế một đường thẳng khớp được các điểm. Lúc đầu, với $\Delta T = \qty{50}{K}$, @ex:eng-toy cho công lí tưởng khoảng \qty{32}{mJ} mỗi vòng. Đường thẳng cho biết khoảng $7{,}8/50$, tức một phần sáu công ấy, dành cho ma sát khô. Phần còn lại dành cho lực cản, vốn tăng theo tốc độ. Không phần nào ra khỏi động cơ, vì đồ chơi không kéo thứ gì. Toàn bộ công của chu trình cuối cùng thành nhiệt trong không khí của phòng.

*Các sai số.* Đếm số vòng nguyên trong \qty{20}{s} cho $f$ chính xác tới $0{,}05$ vòng mỗi giây, và đó là thanh sai số. Đầu dò đọc theo bước \qty{0.0625}{K}, nhưng mỗi đầu dò có thể lệch tới \qty{0.5}{K} [@maxim2019ds18b20]. Ở đây hai độ lệch không triệt tiêu nhau, vì $\Delta T$ là hiệu số đọc của hai đầu dò. Bước 1 đo hiệu hai độ lệch, và bạn trừ nó khỏi mỗi $\Delta T$. Đầu dò trong nước cũng đo nước chứ không đo tấm dưới, vốn nguội hơn vài kelvin. Vì thế $\Delta T_0$ lớn hơn độ chênh thật giữa hai mặt của chính động cơ.

## Phân tích phần 2

Số đọc mô phỏng trên nước đá là \qty{0.5}{°C} cho nước và \qty{17.9375}{°C} cho tấm trên. Vậy bây giờ tấm trên nóng hơn, chênh \qty{17.4}{K}. Đẩy theo chiều nó đã quay trên nước nóng, động cơ dừng sau vài vòng. Đẩy theo chiều ngược lại, nó quay mãi, được 10 vòng trong \qty{20}{s}. Tức là $0{,}50$ vòng mỗi giây, gần với giá trị $0{,}52$ mà đường thẳng của phần 1 cho ở \qty{17.4}{K}.

Vậy câu trả lời cho câu hỏi ở @fig:eng-predict là động cơ quay theo chiều ngược lại. Giờ nước đá là nguồn lạnh, còn không khí trong phòng, qua tấm trên, là nguồn nóng. Động cơ chỉ cần một độ chênh nhiệt độ, và không quan tâm tấm nào ấm hơn. Muốn sinh công, khí của nó vẫn phải đi hết chu trình theo chiều kim đồng hồ trên giản đồ $p$-$V$. Khi tấm nóng ở trên, pit-tông dời khí phải đi sau pit-tông công tác một phần tư vòng chứ không đi trước, và vì thế bánh đà quay theo chiều ngược lại.

::: check chk:eng-stirling-lab
1. Dùng đường khớp của phần 1 để tìm tốc độ quay của động cơ ở $\Delta T = \qty{30}{K}$.
2. Số vòng đếm trong \qty{20}{s} có thể sai một vòng. Điều đó gây sai số bao nhiêu cho $f$? Làm thế nào để giảm sai số ấy đi một nửa?
3. Vì sao phải so hai đầu dò trong cùng một cốc nước trước khi đo?
4. Trên nước đá, vật nào là nguồn nóng của động cơ, và vật nào là nguồn lạnh?
:::
