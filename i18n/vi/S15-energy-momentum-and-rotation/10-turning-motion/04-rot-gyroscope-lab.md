---
title: "Thực hành: điện thoại trên bàn xoay"
source: content/S15-energy-momentum-and-rotation/10-turning-motion/04-rot-gyroscope-lab.md
source_hash: "a15c3747"
translator: agent
reviewed_by: ""
---

Điện thoại có một con quay hồi chuyển, tức một cảm biến đo điện thoại quay nhanh tới mức nào. Hãy dán điện thoại nằm phẳng trên một bàn xoay, đẩy bàn xoay, rồi để nó tự chậm dần. Hệ số góc của đồ thị các số đọc $\omega$ theo thời gian cho $\alpha$ (@sec:rot-angular-acceleration). Đồng hồ bấm giờ và việc đếm số vòng giúp kiểm tra kết quả này.

## Điện thoại làm con quay hồi chuyển

Ứng dụng miễn phí phyphox đọc các cảm biến của điện thoại [@staacks2018]. Thí nghiệm "Gyroscope (Rotation Rate)" của ứng dụng cho các số đọc thô của con quay hồi chuyển, tính bằng rad/s [@phyphox-gyroscope]. Trục $z$ của điện thoại hướng ra khỏi màn hình, trục $x$ hướng sang phải, còn trục $y$ hướng lên dọc theo cạnh dài [@phyphox-sensors]. Vì vậy điện thoại đặt ngửa trên bàn xoay đọc được $\omega_z$, tức vận tốc góc của bàn xoay, kèm theo dấu. Trên điện thoại Android, $\omega_z$ dương khi điện thoại quay ngược chiều kim đồng hồ, nhìn từ phía trên màn hình [@android-motion-sensors]. Cuốn sách này không tìm được nguồn nào cho các loại điện thoại khác. Vì vậy hãy kiểm tra dấu một lần, bằng cách dùng tay xoay chậm điện thoại.

Một con quay hồi chuyển thông thường đo được tới \qty{2000}{°/s}, khoảng \qty{35}{rad/s}. Một số loại chỉ đo được tới \qty{1000}{°/s}, khoảng \qty{17}{rad/s}. Một cú đẩy bằng tay cho 1 tới \qty{6}{rad/s}, còn đĩa hát quay với \qty{3.49}{rad/s} và \qty{4.71}{rad/s}. Các tốc độ quay này nằm gọn trong khoảng đo của mọi điện thoại. Ứng dụng cho biết điện thoại đọc cảm biến bao nhiêu lần mỗi giây, thường từ 100 tới 500 lần. Khi đứng yên, các số đọc phân tán và trôi chậm quanh một độ lệch nhỏ [@android-motion-sensors]. Vì vậy trước hết hãy ghi \qty{5}{s} lúc đứng yên, rồi lấy các số đọc khác trừ đi trung bình của các số đọc này.

Ổ trục của mâm xoay chịu ma sát gần như bằng nhau ở mọi tốc độ. Vì vậy $\alpha$ gần như không đổi, và @eq:rot-omega-t dự đoán một đường thẳng. Lực cản của không khí ở tốc độ cao có thể làm đường này cong đi. Hãy dán điện thoại ở tâm. Ở cách trục \qty{0.10}{m} và với \qty{4.71}{rad/s}, điện thoại cần gia tốc \qty{2.2}{m/s^2} hướng vào tâm, và Tập S17 giải thích vì sao. Ma sát chỉ cho được $\mu_s \const{g}$, khoảng 2,9 tới \qty{3.9}{m/s^2} với $\mu_s$ từ 0,3 tới 0,4, nên khoảng dư quá nhỏ.

## Bài thực hành

::: lab lab:rot-gyroscope (Điện thoại trên bàn xoay) {kind=home kit=phone}
*Mục tiêu.* Đo vận tốc góc của bàn xoay khi nó tự chậm dần. Tìm $\alpha$ từ hệ số góc của đồ thị $\omega$ theo thời gian.

*Dụng cụ.* Một mâm xoay, hoặc một ghế xoay văn phòng. Một điện thoại có cài phyphox, và băng dính giấy. Một đồng hồ bấm giờ trên điện thoại thứ hai hoặc đồng hồ đeo tay, và một mẩu băng dính ngắn làm vạch. Một máy hát đĩa chạy ở $33\frac13$ hoặc 45 rpm, nếu bạn có, để kiểm tra.

*Lắp đặt.* Đặt mâm xoay trên bàn, cách xa mép bàn, như ở @fig:rot-lab-setup. Dán điện thoại nằm phẳng ở tâm, màn hình hướng lên, và dán vạch băng dính trên vành. Nếu dùng ghế, hãy dán điện thoại ở tâm mặt ghế.

::: figure fig:rot-lab-setup {fig=s15-10-lab-setup width=0.9}
Cách lắp đặt bài thực hành (không theo tỉ lệ). (a) Nhìn ngang: điện thoại nằm ngửa ở tâm mâm xoay. Trục $z$ của nó hướng lên dọc theo trục quay. (b) Nhìn từ trên, với các trục $x$ và $y$ của điện thoại, còn trục $z$ hướng ra khỏi trang giấy. Hãy nhìn mũi tên cong: chiều quay này cho $\omega_z$ dương.
:::

*Các bước.*

1. Ghi lại dự đoán của bạn. Khi bàn xoay chậm dần, $\omega$ giảm theo một đường thẳng hay theo một đường cong?
2. Trong phyphox, mở "Gyroscope (Rotation Rate)". Dùng tay xoay chậm bàn xoay ngược chiều kim đồng hồ, nhìn từ trên xuống, và kiểm tra rằng $\omega_z$ dương. Nếu nó âm, hãy đổi dấu mọi số đọc của bạn.
3. Bắt đầu một lần ghi mới khi bàn xoay đang đứng yên, và chờ \qty{5}{s}.
4. Đẩy vành ngược chiều kim đồng hồ tới khoảng một vòng trong \qty{1.5}{s}, gần \qty{4}{rad/s}, rồi buông tay. Bấm đồng hồ bấm giờ đúng lúc buông tay.
5. Đếm số vòng của vạch băng dính cho tới khi bàn xoay dừng. Bấm dừng đồng hồ khi bàn xoay dừng, rồi dừng ghi.
6. Làm các bước 3 đến 5 ba lần.
7. Tìm trung bình của các số đọc trong \qty{5}{s} đầu, tức độ lệch, và lấy mọi số đọc trừ đi nó.
8. Vẽ đồ thị $\omega_z$ theo $t$, từ lúc buông tay tới ngay trước lúc dừng. Vẽ một đường thẳng khớp với số liệu. Hệ số góc của nó là $\alpha$, và giá trị của nó lúc buông tay là $\omega_0$.
9. Tìm thời điểm dừng từ đường thẳng, và tìm góc quay $\frac{1}{2}\omega_0 t$ theo @eq:rot-theta-mean. Chia góc này cho $2\pi$, rồi so sánh với số vòng bạn đếm được.
10. Để kiểm tra, nhấc đĩa hát ra khỏi máy hát đĩa. Đặt điện thoại nằm phẳng trên tấm lót mâm đĩa, cạnh trục giữa, rồi dán lại. Cho máy chạy, và đo thời gian 20 vòng của một vạch băng dính trên vành. So sánh $2\pi \times 20$ chia cho thời gian đó với trung bình của $\omega_z$.

::: safety
Không ai ngồi trên ghế đang quay trong bài thực hành này. Hãy đẩy ghế bằng một tay đặt trên mặt ghế, và giữ ngón tay tránh xa chân ghế. Mâm xoay luôn đặt trên bàn, cách xa mép bàn. Máy hát đĩa chạy bằng điện lưới. Hãy giữ cần đọc và kim đọc tránh xa điện thoại, và chỉ cho máy quay ở tốc độ riêng của nó. Dán điện thoại thật chắc, và không ném thứ gì.
:::
:::

Nhìn từ trên xuống, máy hát đĩa quay cùng chiều kim đồng hồ. Vì vậy điện thoại đặt ngửa trên đó đọc được khoảng \qty{-3.49}{rad/s} ở $33\frac13$ rpm (@ex:rot-record). Với tốc độ quay này, 20 vòng mất \qty{36.0}{s}, và $2\pi \times 20/\qty{36.0}{s} = \qty{3.49}{rad/s}$. Trục giữa nhô lên khoảng \qty{1}{cm}, nên điểm giữa của điện thoại cách trục khoảng 5 tới \qty{6}{cm}. Ở đó, điện thoại chỉ cần gia tốc khoảng \qty{0.7}{m/s^2} hướng vào tâm. Mọi phần của vật rắn đều quay với cùng một vận tốc góc (@sec:rot-angular-velocity). Vì vậy điện thoại vẫn đọc được $\omega$ của mâm đĩa. Điện thoại làm tăng ma sát ở ổ trục, nên hãy đo thời gian các vòng khi điện thoại vẫn nằm trên mâm.

## Kết quả

Các số đọc trong mục này là số đọc mô phỏng: máy tính đã tạo ra chúng để cho thấy bài thực hành loại này cho kết quả gì. Mâm xoay mô hình bắt đầu ở \qty{4.20}{rad/s} và chậm dần với gia tốc góc không đổi \qty{-0.200}{rad/s^2}. Các số đọc có độ phân tán ngẫu nhiên khoảng \qty{0.03}{rad/s}. Điện thoại mô hình đọc \qty{0.012}{rad/s} khi đứng yên, và độ lệch này đã được trừ đi. Số đọc của chính bạn sẽ khác.

| $t$ (s) | 0,0 | 2,0 | 4,0 | 6,0 | 8,0 | 10,0 | 12,0 | 14,0 | 16,0 | 18,0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\omega_z$ (rad/s) | 4,17 | 3,85 | 3,39 | 2,95 | 2,61 | 2,21 | 1,82 | 1,42 | 1,01 | 0,57 |

: Số đọc mô phỏng của điện thoại, cứ \qty{2.0}{s} một số đọc kể từ lúc buông tay, đã trừ độ lệch. {#tbl:rot-lab-readings}

Một đường thẳng khớp với cả mười số đọc, lệch không quá \qty{0.06}{rad/s}, @fig:rot-lab-plot. Hệ số góc của nó là $\alpha = \qty{-0.200}{rad/s^2}$, và nó bắt đầu ở $\omega_0 = \qty{4.20}{rad/s}$. Đường thẳng về tới không tại $t = \qty{4.20}{rad/s}/\qty{0.200}{rad/s^2} = \qty{21.0}{s}$. Theo @eq:rot-theta-mean, bàn xoay quay được $\frac{1}{2} \times \qty{4.20}{rad/s} \times \qty{21.0}{s} = \qty{44.1}{rad}$, tức 7,02 vòng. Học sinh mô phỏng đã đếm được 7 vòng.

::: figure fig:rot-lab-plot {fig=s15-10-lab-plot width=0.9}
Các số đọc mô phỏng của @tbl:rot-lab-readings, với đường thẳng khớp với chúng. Đường thẳng về tới không ở \qty{21.0}{s}. Hãy nhìn hệ số góc của đường thẳng: nó bằng $\alpha = \qty{-0.200}{rad/s^2}$.
:::

Trong lần kiểm tra mô phỏng, điện thoại trên máy hát đĩa đọc được trung bình \qty{-3.47}{rad/s} ở $33\frac13$ rpm. Hai mươi vòng mất \qty{36.2}{s}, và $2\pi \times 20/\qty{36.2}{s} = \qty{3.47}{rad/s}$.

## Bài thực hành cho thấy điều gì

Các số đọc nằm trên một đường thẳng, nên $\alpha$ đã giữ không đổi. Điều này đúng như dự đoán khi ma sát gần như bằng nhau ở mọi tốc độ. Độ lệch \qty{0.012}{rad/s} chỉ làm thời điểm dừng xê dịch $\qty{0.012}{rad/s}/\qty{0.200}{rad/s^2} = \qty{0.06}{s}$.

Trong lần kiểm tra, cả hai cách đều cho \qty{3.47}{rad/s}, thấp hơn \qty{3.49}{rad/s} khoảng 0,6 phần trăm. Bấm đồng hồ muộn lúc đầu và sớm lúc cuối, mỗi lần khoảng \qty{0.1}{s}, làm khoảng thời gian sai khoảng \qty{0.2}{s}. Con số này cũng bằng 0,6 phần trăm của \qty{36.2}{s}. Ở đây không nguồn nào cho biết thang đo của con quay hồi chuyển trong điện thoại đúng tới mức nào. Đồng hồ bấm giờ chỉ chính xác tới 0,6 phần trăm. Vì vậy các số đọc này không cho biết được máy hát có quay chậm hay không. Đo thời gian 100 vòng, khoảng 3 phút, làm sai số của đồng hồ bấm giờ giảm xuống khoảng 0,1 phần trăm.

::: check chk:rot-gyroscope-lab
1. Một máy hát đĩa quay 45 rpm, cùng chiều kim đồng hồ khi nhìn từ trên xuống. Điện thoại đặt ngửa trên đó đọc được $\omega_z$ bằng bao nhiêu?
2. Một vạch băng dính trên bàn xoay quay được 20 vòng trong \qty{27.0}{s}. Tìm vận tốc góc.
3. Vì sao bạn dán điện thoại ở tâm bàn xoay, mà không dán gần mép?
4. Một mâm xoay chậm dần đều từ \qty{3.6}{rad/s} tới khi dừng trong \qty{18}{s}. Tìm $\alpha$ và số vòng quay.
5. Một điện thoại nằm yên trên bàn đọc được \qty{0.02}{rad/s}. Bạn làm gì với con số này?
:::
