---
title: "Thực hành: hai đồng hồ chỉnh qua dây cáp"
source: content/R1-special-relativity/02-the-two-postulates/06-pst-two-clocks-lab.md
source_hash: "8d1ae67e"
translator: agent
reviewed_by: ""
---

Quy tắc Einstein của @sec:pst-synchronising có thể thử ngay trên mặt bàn. Hai bo mạch nhỏ, mỗi bo đếm các nhịp của tinh thể riêng, và không có gì cho mỗi bo biết bo kia bắt đầu đếm lúc nào. Trong bài thực hành này, bo A chỉnh bo B bằng một tín hiệu đi và về dọc theo dây cáp (@fig:pst-lab-setup). Sau đó một lần bấm nút, mà cả hai bo cùng thấy một lúc, kiểm tra xem quy tắc có tìm đúng độ lệch không.

::: figure fig:pst-lab-setup {fig=r1-02-lab-setup width=1}
Cách bố trí. Hai bo Raspberry Pi Pico, A và B, được nối bằng một dây cáp đồng trục dài \qty{50}{m}. Lõi của cáp nối vào chân GP15 của mỗi bo qua một điện trở \qty{50}{\ohm}, còn vỏ chống nhiễu nối vào đất của mỗi bo. Một nút bấm nối chân GP14 của cả hai bo xuống đất, bằng hai dây dài \qty{0.5}{m}. Cả hai bo được cấp điện và đọc số liệu bằng một máy tính qua USB. Mỗi bo đếm theo bước \qty{8}{ns}.
:::

::: lab lab:pst-sync (Hai đồng hồ chỉnh qua dây cáp) {kind=home kit=maker}
*Dụng cụ.* Hai bo Raspberry Pi Pico và hai dây USB. Một cuộn cáp đồng trục RG-58 dài \qty{50}{m}, có đầu cắm BNC, và một đoạn cáp ngắn \qty{1}{m}. Hai ổ cắm BNC, hai điện trở \qty{50}{\ohm}, bảng mạch thử và dây nối. Nút bấm với hai dây, mỗi dây dài \qty{0.5}{m}. Máy tính.

*Các bước.*

1. Trải cáp dài thẳng trên sàn, dọc theo tường. Lắp ổ cắm BNC ở mỗi đầu. Nối vỏ chống nhiễu vào một chân đất của bo gần đó. Nối lõi cáp qua điện trở \qty{50}{\ohm} vào chân GP15. Điện trở ở đầu phát hấp thụ tiếng vọng, để mỗi sườn xung chỉ tới một lần.
2. Nối một bên nút bấm xuống đất. Nối bên kia vào chân GP14 của A và chân GP14 của B, bằng hai dây dài bằng nhau. Cả hai bo bật điện trở kéo lên bên trong của GP14.
3. Lập trình cho mỗi bo để khối vào ra lập trình được đếm các chu kì của đồng hồ hệ thống, 125 triệu chu kì mỗi giây. Một máy trạng thái cần hai chu kì cho mỗi bước của vòng lặp, một để đếm và một để kiểm tra chân. Vì thế một máy chỉ thấy các bước \qty{16}{ns}. Hãy chạy cùng vòng lặp ấy trên hai máy trạng thái, khởi động lệch nhau một chu kì. Gộp lại, chúng kiểm tra chân ở mọi chu kì, và mỗi lần đếm là \qty{8}{ns}. Bộ đếm của mỗi bo bắt đầu khi bo ấy được bật, nên hai bộ đếm lệch nhau một lượng chưa biết.
4. Lập trình cuộc trao đổi. Bo A ghi số đếm $t_1$ và nâng mức chân GP15. Bo B ghi số đếm $t_2$ khi sườn xung tới. Sau đó nó chờ đúng 1000 lần đếm, ghi $t_3$ và nâng mức chân GP15 của chính nó. Bo A ghi $t_4$ khi sườn xung ấy trở về. Cả hai bo gửi số đếm lên máy tính. Mỗi chân vào đi qua một bộ đồng bộ hai chu kì trước khi chương trình thấy nó. Điều đó thêm hai lần đếm cho mỗi chuyến, bằng nhau ở hai chiều, nên độ lệch không đổi. Thời gian trễ bạn tìm được sẽ lớn hơn thời gian trong cáp khoảng \qty{16}{ns}. Hãy trừ đi thời gian trễ của lần chạy với cáp ngắn ở bước 7 để bỏ phần này; phép trừ ấy cũng bỏ luôn \qty{5}{ns} của chính cáp ngắn.
5. Lặp lại cuộc trao đổi 500 lần trong một giây, vào những lúc ngẫu nhiên. Với mỗi lần, tìm độ lệch $\delta$ và thời gian trễ trên một chiều $t_\mathrm{d}$ theo @eq:pst-ntp.
6. Bấm nút vài lần trong khi chạy. Mỗi bo ghi số đếm của nó ở sườn xung đầu tiên của mỗi lần bấm.
7. Thay cáp dài bằng cáp ngắn rồi làm lại. Sau đó thử đường truyền lệch. A vẫn gửi qua cáp dài, nhưng B trả lời qua cáp ngắn, nối chân GP16 của B với chân GP16 của A. Sửa chương trình để B trả lời trên GP16 và A nghe ở đó.

::: safety
Các bo làm việc ở \qty{3.3}{V} lấy từ USB, và bài thực hành không dùng nguồn nào khác. Không nối cáp vào thiết bị dùng điện lưới hay vào ăng-ten. Cáp dài nằm thẳng dọc theo tường, và được cuộn lại sau bài thực hành, vì một vòng cáp vắt ngang phòng có thể làm người vấp ngã.
:::
:::

## Phân tích

Mỗi cuộc trao đổi cho một độ lệch theo @eq:pst-ntp. Dưới đây là một ví dụ.

::: example ex:pst-lab-offset (Độ lệch của bo B từ một cuộc trao đổi)
*Bài toán.* Trong một cuộc trao đổi, bo A đọc được $t_1 = 2\,000\,000$ và $t_4 = 2\,001\,063$ lần đếm. Bo B đọc được $t_2 = 7\,351\,290$ và $t_3 = 7\,352\,290$ lần đếm. Mỗi lần đếm là \qty{8}{ns}. Hai lần đếm mà các bộ đồng bộ thêm vào mỗi chuyến (bước 4 của bài thực hành) đã được trừ đi. Tìm thời gian trễ trên một chiều dọc theo cáp và độ lệch của B.

*Lời giải.* Tín hiệu rời A trong $t_4 - t_1 = 1063$ lần đếm, và B giữ nó $t_3 - t_2 = 1000$ lần đếm. Hai chuyến đi cộng lại mất 63 lần đếm. Theo @eq:pst-ntp mỗi chuyến mất $31{,}5$ lần đếm, nên

$$
t_\mathrm{d} = 31.5 \times \qty{8}{ns} = \qty{252}{ns} .
$$

Tính theo lần đếm, độ lệch là

$$
\delta = \frac{(7\,351\,290 - 2\,000\,000) - (2\,001\,063 - 7\,352\,290)}{2} = 5\,351\,258.5 .
$$

Đó là \qty{42.81}{ms}: bo B đã được bật trước bo A \qty{42.81}{ms}.

*Kiểm tra.* Thời gian trễ cho tốc độ trong cáp, $\qty{50}{m}/\qty{252}{ns} = \qty{1.98e8}{m/s}$. Đó là $0{,}66c$, tốc độ mà cáp có lớp điện môi polyetylen phải cho. Cùng độ lệch ấy cũng suy ra từ $t_2 - t_1 - t_\mathrm{d} = 5\,351\,290 - 31{,}5$.
:::

Một cuộc trao đổi riêng lẻ có sai số khoảng một lần đếm, vì mỗi số đọc là số nguyên lần đếm. Hai tinh thể không khóa vào nhau, nên các thời điểm thật rơi vào những chỗ ngẫu nhiên bên trong các lần đếm. Khi đó giá trị trung bình của nhiều cuộc trao đổi có sai số dưới một lần đếm.

Độ lệch cũng trôi dần. Hai tinh thể cùng loại có tần số khác nhau vài phần triệu. Chênh lệch 10 phần triệu làm độ lệch thay đổi \qty{10}{\micro s} mỗi giây, hơn một nghìn lần đếm. Vì vậy hãy khớp một đường thẳng với các độ lệch theo thời gian của A. Tung độ gốc là độ lệch lúc đầu, và hệ số góc là hiệu tần số của hai tinh thể. @fig:pst-lab-offsets cho thấy một phép khớp như thế trên các số đọc mô phỏng.

::: figure fig:pst-lab-offsets {fig=r1-02-lab-offsets width=1}
Số đọc mô phỏng, không phải phép đo. (a) Độ lệch của bo B trong 500 cuộc trao đổi suốt một giây, sau khi trừ đi giá trị đầu tiên. Hình chỉ vẽ một trong mỗi 25 cuộc trao đổi, tất cả 20 chấm. Đường thẳng khớp với độ trôi \qty{12.4}{\micro s} mỗi giây, nên tinh thể của B chạy nhanh $12{,}4$ phần triệu. (b) Phép kiểm tra bằng nút bấm. Với mỗi lần bấm, hiệu hai số đếm lúc bấm trừ đi độ lệch của đường thẳng tại thời điểm ấy. Khi dùng cáp dài cho cả hai chiều, các hiệu nằm trong khoảng một lần đếm quanh số không. Với đường truyền lệch, chúng nằm gần \qty{-124}{ns}.
:::

## Phép kiểm tra bằng nút bấm

Nút bấm nối tới hai bo bằng hai dây dài bằng nhau. Vì thế sườn xung của nó tới cả hai bo cùng một lúc, sai khác nhỏ hơn nhiều so với một lần đếm. Ở mỗi lần bấm, hiệu hai số đếm là độ lệch thật của B tại thời điểm ấy. Hãy so nó với độ lệch mà đường thẳng khớp cho tại cùng thời điểm. Nếu quy tắc Einstein tìm đúng độ lệch, hai giá trị khớp nhau trong khoảng một lần đếm.

Đường truyền lệch không qua được phép kiểm tra. Sườn xung đi ra qua \qty{50}{m} mất \qty{252}{ns}, và quay về qua \qty{1}{m} mất khoảng \qty{5}{ns}. Quy tắc coi hai chuyến đi bằng nhau, mỗi chuyến khoảng \qty{128}{ns}. Vậy nó đánh giá thấp chuyến đi ra khoảng \qty{124}{ns}, và độ lệch của B mà nó tìm được lớn quá chừng ấy. Số liệu của bạn phụ thuộc vào cáp và cách nối dây. Hình (b) của @fig:pst-lab-offsets cho thấy một lần chạy mô phỏng với đường truyền này.

Nút bấm tìm ra sai số vì nó tạo ra một đường nối thứ hai, độc lập, với hai thời gian trễ bằng nhau. Nó cũng giả định một điều: hai dây của nó có cùng thời gian trễ. Hai dây ngắn và bằng nhau, nên giả định ấy an toàn ở đây. Với ánh sáng trong chân không thì không có phép kiểm tra nào từ bên ngoài như thế, như @sec:pst-synchronising đã thấy. Ở đó, việc hai thời gian trễ bằng nhau chính là định nghĩa thời gian của hệ quy chiếu.

::: check chk:pst-sync-lab
1. Vì sao bo B chờ cố định 1000 lần đếm rồi mới trả lời, và vì sao thời gian chờ không làm thay đổi độ lệch?
2. Một cuộc trao đổi cho độ lệch với sai số khoảng một lần đếm. Làm sao 500 cuộc trao đổi cho được độ lệch chính xác tới một phần của lần đếm?
3. Tinh thể của A và B khác nhau 20 phần triệu. Trong một giây, độ lệch thay đổi bao nhiêu lần đếm?
:::
