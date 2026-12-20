---
title: "Thực hành: tốc độ của một xung"
source: content/M2-oscillations-and-waves/06-wave-equation/06-weq-pulse-speed.md
source_hash: "9cb45190"
translator: agent:m1ch10
reviewed_by: ""
---

Bài thực hành này kiểm tra @eq:weq-speed trên một sợi dây thừng trong một căn phòng. Bạn tạo lực căng bằng một túi nước, đọc nó trên một [cân hành lí]{.idx}, và đo thời gian một xung đi qua một khoảng cách đã đo bằng [video quay chậm]{.idx} của một điện thoại. Năm lực căng cho năm tốc độ. Một đường thẳng qua $v^2$ theo $F_\mathrm{T}$ cho mật độ khối lượng dài của dây, đại lượng mà một [cân nhà bếp]{.idx} cũng cho. Nếu dây là một dây lí tưởng, hai giá trị này trùng nhau. @fig:weq-lab-setup cho thấy cách bố trí. Các bảng và các đồ thị của mục này là số đọc mô phỏng, không phải một phép đo.

::: figure fig:weq-lab-setup {fig=m2-06-lab-setup width=1}
(a) Cách bố trí, đúng tỉ lệ trừ cân hành lí, cán chổi và điện thoại. Dây chạy từ một cân hành lí trên tay nắm cửa qua một cán chổi đặt ngang trên lưng hai cái ghế, và một túi nước treo ở đầu dây. Hai dải băng dính trên sàn đánh dấu $A$ và $B$. (b) Đoạn dây giữa $A$ và $B$ trong ba khung hình của video, cách nhau 10 khung.
:::

## Một đường thẳng qua gốc

Bình phương @eq:weq-speed:
$$ v^2 = \frac{1}{\mu}\,F_\mathrm{T} . $$ {#eq:weq-lab-line}
Đồ thị của $v^2$ theo $F_\mathrm{T}$ là một đường thẳng qua gốc với hệ số góc $1/\mu$. Đồ thị của $v$ theo $F_\mathrm{T}$ sẽ là một đường cong, khó kiểm tra bằng mắt hơn. Đường thẳng kiểm tra hai điều. Hệ số góc của nó cho $\mu$, mà bạn có thể so sánh với cân nhà bếp. Tung độ gốc của nó kiểm tra mô hình: một sợi dây có độ cứng riêng thêm lực kéo về của chính nó vào lực căng, và đường thẳng của nó sẽ gặp trục $F_\mathrm{T} = 0$ ở phía trên gốc.

Hai phần của cách bố trí cần chú ý. Phần thứ nhất là lực căng. Trọng lượng của túi kéo đầu treo của dây, nhưng dây cọ vào cán chổi ở chỗ nó đổi hướng, và lực ma sát ở đó có thể giữ vài phần trăm của trọng lượng. Cân hành lí đọc lực căng của chính đoạn dây nằm ngang, nên bài thực hành dùng số đọc của nó. Phần thứ hai là độ võng. Đoạn dây nằm ngang võng xuống ở giữa một khoảng $\mu g L^2/(8F_\mathrm{T})$, với $L = \qty{4.0}{m}$ (@sec:weq-string). Ở tải nhỏ nhất của lần chạy dưới đây, khoảng này là $\qty{0.080}{kg/m} \times \const{g} \times (\qty{4.0}{m})^2/(8 \times \qty{9.4}{N}) = \qty{0.17}{m}$. Khi đó độ dốc của dây gần hai đầu là $4 \times \qty{0.17}{m}/\qty{4.0}{m} = 0{,}17$, đủ nhỏ cho @eq:weq-speed.

Ở 240 khung hình mỗi giây, một khung kéo dài \qty{4.2}{ms}. Một xung với tốc độ \qty{20}{m/s} đi qua \qty{2.00}{m} trong \qty{0.10}{s}, tức là 24 khung. Nếu bạn đọc khung hình của mỗi lần đi qua với sai số nửa khung, thời gian của một xung có sai số tới một khung trong 20 đến 44 khung, tức 2 đến 5 phần trăm. Giá trị trung bình của năm xung có [sai số ngẫu nhiên]{.idx key="sai số!ngẫu nhiên"} nhỏ hơn khoảng $\sqrt{5}$ lần, tức 1 đến 2 phần trăm.

::: lab lab:weq-pulse-speed (Tốc độ của một xung trên một sợi dây thừng) {kind=home kit=phone}
*Mục tiêu.* Đo tốc độ của một xung trên một sợi dây thừng ở năm lực căng. Từ một đường thẳng qua $v^2$ theo $F_\mathrm{T}$, tìm mật độ khối lượng dài của dây với sai số khoảng 2 phần trăm, và so sánh nó với giá trị từ một cân nhà bếp.

*Dụng cụ.* Một sợi dây thừng bông mềm hoặc một sợi dây phơi to, dày khoảng \qty{12}{mm} và dài \qty{5}{m}. Một cân hành lí đọc đến \qty{0.01}{kg}. Một cái túi chắc và năm chai, mỗi chai chứa \qty{1}{L} nước. Một cái chổi, hai cái ghế và một cánh cửa có tay nắm. Một cân nhà bếp. Một thước dây và băng dính. Một điện thoại quay được video chậm 240 khung hình mỗi giây, và một chồng sách.

*Các bước.*

1. Cân cả sợi dây trên cân nhà bếp và đo chiều dài của nó. Khối lượng của nó chia cho chiều dài là $\mu$.
2. Treo cân hành lí vào tay nắm cửa và buộc một đầu dây vào nó. Đặt cán chổi ngang trên lưng hai cái ghế, cách cửa khoảng \qty{4}{m}, ở độ cao của tay nắm cửa. Vắt dây qua cán chổi và buộc túi vào đầu dây, sao cho túi treo không chạm sàn.
3. Dán hai dải băng dính trên sàn dưới sợi dây: $A$ cách cửa khoảng \qty{1}{m} và $B$ xa hơn khoảng \qty{2}{m}. Đo khoảng cách giữa chúng đến \qty{1}{cm}.
4. Cho một chai vào túi. Đọc cân hành lí.
5. Đặt điện thoại trên chồng sách, cách sợi dây khoảng \qty{2}{m} về một bên, sao cho cả $A$ và $B$ đều ở trong khung hình. Bắt đầu quay một video chậm.
6. Dùng cạnh bàn tay đánh mạnh và gọn vào sợi dây, gần cửa. Một cú đánh gọn cho một xung ngắn, dễ theo dõi hơn. Gửi năm xung, cách nhau vài giây.
7. Thêm một chai và lặp lại các bước 4 đến 6, đến khi có năm chai.
8. Với ba chai trong túi, gửi một xung nhỏ và một xung lớn, rồi một xung rộng và một xung hẹp. Đo thời gian của mỗi xung như ở bước 9.
9. Phát video từng khung hình một. Với mỗi xung, ghi lại khung hình mà đỉnh xung ở trên $A$ và khung hình mà nó ở trên $B$.

::: safety
Buộc các nút thật chắc, và kiểm tra rằng tay nắm cửa và cán chổi giữ được túi trước khi bạn buông tay. Không để chân dưới túi. Một sợi dây đang căng có thể quất mạnh nếu một nút bị tuột: giữ mặt của bạn ra khỏi đường thẳng của sợi dây.
:::
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc trong bảng của mục này là số đọc mô phỏng, không phải một phép đo. Chúng được tính từ @eq:weq-speed với một sai số ngẫu nhiên 1,5 phần trăm ở mỗi tốc độ. Hãy tự làm các lần đo của bạn và dùng số liệu của chính bạn.

Trong lần chạy mô phỏng, sợi dây có khối lượng \qty{0.400}{kg} cho \qty{5.00}{m}, nên cân nhà bếp cho $\mu = \qty{0.0800}{kg/m}$. Với mỗi tải, bảng cho số đọc của cân hành lí, lực căng, số khung hình trung bình từ $A$ đến $B$ của năm xung, tốc độ và bình phương của nó. Lực căng là số đọc nhân với $\const{g}$. Tốc độ là \qty{2.00}{m} chia cho thời gian, tức là số khung hình chia cho 240.

| tải (kg) | cân (kg) | $F_\mathrm{T}$ (N) | khung | $v$ (m/s) | $v^2$ ($\mathrm{m^2/s^2}$) |
| --- | --- | --- | --- | --- | --- |
| 1,00 | 0,96 | 9,4 | 43,6 | 11,0 | 121 |
| 2,00 | 1,91 | 18,7 | 31,0 | 15,5 | 240 |
| 3,00 | 2,88 | 28,3 | 25,7 | 18,7 | 350 |
| 4,00 | 3,86 | 37,9 | 22,0 | 21,8 | 475 |
| 5,00 | 4,80 | 47,1 | 19,6 | 24,5 | 600 |

Ở hàng thứ nhất, $F_\mathrm{T} = \qty{0.96}{kg} \times \const{g} = \qty{9.4}{N}$, thời gian là $43{,}6/240 = \qty{0.182}{s}$, và $v = (\qty{2.00}{m})/(\qty{0.182}{s}) = \qty{11.0}{m/s}$. @fig:weq-lab-fit (a) cho thấy $v^2$ theo $F_\mathrm{T}$. Một sai số 1,5 phần trăm của $v$ cho một sai số 3 phần trăm của $v^2$, là các thanh sai số của hình. Đường thẳng khớp nhất có hệ số góc \qty{12.61}{m/kg}, với [sai số chuẩn]{.idx key="sai số!chuẩn"} \qty{0.21}{m/kg}, và tung độ gốc \qty{0.6}{m^2/s^2}, với sai số chuẩn \qty{6.5}{m^2/s^2}. Đơn vị của hệ số góc là $(\mathrm{m^2/s^2})/\mathrm{N}$, tức là $\mathrm{m/kg}$, đơn vị của $1/\mu$. Theo @eq:weq-lab-line,
$$ \mu = \frac{1}{\qty{12.61}{m/kg}} = \qty{0.0793}{kg/m} , $$
với sai số chuẩn $\qty{0.0793}{kg/m} \times 0{,}21/12{,}61 = \qty{0.0013}{kg/m}$. Cân nhà bếp cho \qty{0.0800}{kg/m}, cách chưa đến một sai số chuẩn. Tung độ gốc nhỏ hơn sai số chuẩn của chính nó, nên đường thẳng đi qua gốc, đúng như @eq:weq-lab-line nói.

::: figure fig:weq-lab-fit {fig=m2-06-lab-fit width=1}
Số đọc mô phỏng của bài thực hành, không phải một phép đo. (a) Bình phương tốc độ theo lực căng, với đường thẳng khớp nhất, kéo dài về đến lực căng bằng không. (b) Các phần dư, hiệu giữa các điểm và đường thẳng, với cùng các thanh sai số.
:::

Các [phần dư]{.idx} trong @fig:weq-lab-fit (b) nằm ở cả hai phía của số không, mỗi phần dư nằm trong thanh sai số của nó, không theo quy luật nào. Nếu dây giãn ra dưới các tải lớn hơn, mật độ khối lượng dài của nó sẽ giảm, và các điểm cuối sẽ nằm phía trên đường thẳng. Nếu dây cứng, các điểm ở lực căng nhỏ sẽ nằm phía trên đường thẳng. Không có dấu hiệu nào như vậy. Bước 8 kiểm tra câu trả lời cho @fig:weq-predict. Nếu dây là một dây lí tưởng, xung nhỏ và xung lớn đi hết cùng một số khung hình, và xung rộng với xung hẹp cũng vậy, trong phạm vi sai số của phép đo thời gian.

## Độ bất định

Hệ số góc cho $\mu$ với sai số 1,7 phần trăm. Ba [sai số hệ thống]{.idx key="sai số!hệ thống"} có thể làm nó lệch thêm. Một cân hành lí có thể đọc cao hơn hoặc thấp hơn 1 hay 2 phần trăm. Điều này làm thay đổi mọi lực căng theo cùng một tỉ lệ, và $\mu$ theo tỉ lệ đó. Để kiểm tra cân, treo vào nó một chai đã cân trước trên cân nhà bếp. Cân đọc lực căng ở đầu dây, nhưng lực căng của một sợi dây võng nhỏ nhất ở điểm thấp nhất của nó, nhỏ hơn một lượng bằng $\mu g$ nhân với độ võng. Ở tải nhỏ nhất, lượng này là $\qty{0.080}{kg/m} \times \const{g} \times \qty{0.17}{m} = \qty{0.13}{N}$, tức 1,4 phần trăm của lực căng. Ở các tải lớn hơn độ võng nhỏ hơn, và tỉ lệ này giảm theo $1/F_\mathrm{T}^2$. Cuối cùng, cân nhà bếp cân sợi dây khi không có tải, còn một sợi dây bông giãn ra dưới lực căng. Để kiểm tra điều này, đánh dấu hai điểm cách nhau \qty{1}{m} trên dây khi không có tải, và đo lại chúng dưới tải lớn nhất.

::: check chk:weq-pulse-speed
1. Vì sao bài thực hành vẽ $v^2$, chứ không phải $v$, theo $F_\mathrm{T}$?
2. Cân hành lí đọc cao 2 phần trăm ở mọi tải. Hệ số góc và giá trị của $\mu$ từ đường khớp thay đổi thế nào?
3. Ở lực căng \qty{40}{N}, một xung trên sợi dây của lần chạy mô phỏng đi từ $A$ đến $B$ hết bao nhiêu khung hình?
:::
