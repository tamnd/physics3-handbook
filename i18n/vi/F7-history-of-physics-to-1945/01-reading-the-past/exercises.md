---
title: Bài tập
source: content/F7-history-of-physics-to-1945/01-reading-the-past/exercises.md
source_hash: "0c446bc6"
translator: agent
reviewed_by: ""
---

Bài tập mức 1 dùng một ý của một mục, còn bài tập mức 2 kết hợp hai hoặc ba ý. Bài tập mức 3 đòi hỏi bạn tự lập kế hoạch giải. Hãy lấy tốc độ tuế sai trung bình giữa thời Ptolemy và năm 2000 là $\bar p = \qty{50.08}{″}$ mỗi năm, trừ khi bài tập nói khác. Lời giải nằm ở cuối chương.

## Tư liệu và các bản chép

::: exercise exr:rdp-numerals (Một chữ cái sai) {level=1 kind=computation}
Một người chép sách chép hoàng kinh ΙΔ độ của một ngôi sao thành ΙΑ độ, ở đó iôta (Ι) là 10. (a) Ngôi sao dịch đi bao nhiêu độ, và theo hướng nào? (b) Đó là bao nhiêu năm tuế sai? (c) Nếu ngôi sao này là một trong 15 sao của @tbl:rdp-stars, thì nó làm năm trung bình dịch đi bao nhiêu năm?
:::

## Đọc một bảng số cũ

::: exercise exr:rdp-sexagesimal (Phần lẻ của một độ) {level=1 kind=computation}
Ptolemy viết phần lẻ của độ bằng phân số, còn các ấn bản hiện đại viết bằng phút. (a) Hãy viết $92\tfrac{1}{8}$° và $57\tfrac{1}{6}$° của Ptolemy theo độ và phút. (b) Hãy viết $29°50′$ của Hipparchus và $2°40′$ của Ptolemy thành phân số tối giản của một độ. (c) Các hoàng kinh của Ptolemy được cho đến $10′$. Đó là phân số nào của một độ?
:::

::: exercise exr:rdp-signs (Cung và hoàng kinh) {level=1 kind=computation}
(a) Hãy tìm hoàng kinh của Sirius, ở Song Tử 17°40′, và của Fomalhaut, ở Bảo Bình 7°0′. (b) Deneb Algedi có hoàng kinh $\qty{296.333}{°}$. Hãy viết nó thành một cung kèm số độ và số phút. (c) Một ngôi sao ở $\qty{359.5}{°}$ nằm trong cung nào, và một ngôi sao ở $\qty{0.5}{°}$ nằm trong cung nào?
:::

::: exercise exr:rdp-rate (Một quy tắc cho một nghìn năm) {level=2 kind=computation}
Ptolemy dịch các hoàng kinh của mình một độ trong một trăm năm. (a) Với tốc độ trung bình thực $\qty{49.85}{″}$ mỗi năm, cần bao nhiêu năm để dịch một độ? (b) Một nhà thiên văn vào năm 1000 dùng quy tắc của Ptolemy để tìm hoàng kinh của Regulus từ danh mục. Nhà thiên văn ấy được giá trị nào? (c) Tuế sai thực từ năm 137,5 đến năm 1000 là $\qty{11.97}{°}$, và hoàng kinh thực của Regulus vào năm 137,5 là $\qty{124.04}{°}$. Regulus tính được này lùi sau vị trí thực của nó bao nhiêu? Phần nào trong đó do quy tắc, và phần nào do danh mục?
:::

::: exercise exr:rdp-calendar (Ngày đo Regulus) {level=2 kind=computation}
Năm Ai Cập có 12 tháng, mỗi tháng 30 ngày, rồi thêm 5 ngày nữa. Các tháng bắt đầu từ tháng Thoth, và Pharmouthi là tháng thứ tám. Ngày đầu tiên của tháng Thoth trong năm thứ hai triều Antoninus là ngày 20 tháng 7 năm 138 theo lịch Julius. (a) Ngày 9 Pharmouthi là ngày thứ mấy của năm Ai Cập? (b) Hãy tìm ngày ấy theo lịch Julius. (c) Mặt Trăng dịch khoảng $13°$ mỗi ngày giữa các vì sao. Mặt Trăng của Ptolemy, $\qty{65.17}{°}$, cách Mặt Trăng thực vào ngày tìm được ở (b) khoảng $1°$. Điều này cho biết gì về ngày ấy? (d) Năm thứ nhất triều Antoninus bắt đầu khi nào?
:::

::: exercise exr:rdp-sun (Mặt Trời của Ptolemy và Mặt Trời thực) {level=2 kind=computation}
Với buổi tối ngày 23 tháng 2 năm 139 tại Alexandria, $5\tfrac{1}{2}$ giờ sau giữa trưa, thời gian tính theo thế kỉ Julius kể từ J2000 là $T = -18{,}6081791$. Meeus cho hoàng kinh trung bình $L_0$, dị thường trung bình $M$ và phương trình tâm $C$ của Mặt Trời, tính bằng độ [@meeus1998, ch. 25]:
$$
\begin{aligned}
L_0 &= 280.46646 + 36000.76983\,T + 0.0003032\,T^2,\\
M &= 357.52911 + 35999.05029\,T - 0.0001537\,T^2,\\
C &= (1.914602 - 0.004817\,T - 0.000014\,T^2)\sin M + (0.019993 - 0.000101\,T)\sin 2M + 0.000289\sin 3M.
\end{aligned}
$$
(a) Hãy tìm $L_0$ và $M$, mỗi giá trị đưa về khoảng từ $0°$ đến $360°$. Giữ mọi chữ số của $T$. (b) Hãy tìm $C$ và hoàng kinh thực $L_0 + C$. (c) Các hiệu chỉnh nhỏ cho quang sai và chương động trừ đi $0{,}010°$. Hãy so sánh kết quả với Mặt Trời của Ptolemy ở Song Ngư $3\tfrac{1}{20}$°.
:::

## Định niên đại một bảng số từ các con số của nó

::: exercise exr:rdp-one-star (Một ngôi sao riêng lẻ) {level=2 kind=data}
(a) Hãy tìm năm mà riêng Spica cho, từ @tbl:rdp-stars. (b) Các độ dịch của 15 sao tản mát với độ lệch chuẩn $\qty{0.179}{°}$. Một ngôi sao có độ bất định bao nhiêu năm? Năm của Spica có phù hợp với năm 54 không? (c) Cần bao nhiêu ngôi sao cùng chất lượng để có sai số chuẩn một năm?
:::

::: exercise exr:rdp-high-lat (Hai ngôi sao ở xa hoàng đạo) {level=2 kind=data}
Vega có $D = \qty{27.723}{°}$ và Deneb có $D = \qty{26.158}{°}$. (a) Hãy tìm năm mà mỗi sao cho. (b) Từ năm 137,5 đến năm 2000, tuế sai tại vị trí của Vega là $\qty{25.786}{°}$, và tại vị trí của Deneb là $\qty{25.521}{°}$, so với $\qty{25.911}{°}$ trên hoàng đạo. Hiệu ứng này giải thích được bao nhiêu năm trong độ lệch của mỗi sao so với năm 54? (c) Phần còn lại là bao nhiêu, và cái gì có thể gây ra nó?
:::

::: exercise exr:rdp-hipparchus-test (Kiểm tra danh mục của Hipparchus) {level=3 kind=data}
Giả sử các hoàng kinh của Ptolemy là các hoàng kinh của Hipparchus cộng thêm $2°40′$. Tuế sai thực từ năm 128 TCN đến năm 137,5 là $\qty{3.669}{°}$, và sai số trung bình của 15 hoàng kinh tại năm 137,5 là $\qty{-1.164}{°}$ với sai số chuẩn $\qty{0.044}{°}$. (a) Giả thiết này dự đoán sai số trung bình bao nhiêu nếu các hoàng kinh của Hipparchus đúng vào năm 128 TCN? (b) Sai số chung nào trong các hoàng kinh của Hipparchus sẽ làm dự đoán khớp với dữ liệu? (c) Regulus của Hipparchus là $\qty{119.83}{°}$, so với giá trị thực $\qty{120.37}{°}$. Điều đó có phù hợp với (b) không? (d) Hipparchus phải quan sát vào năm nào, khi không có sai số chung, để giả thiết khớp với dữ liệu? Dùng $\qty{49.85}{″}$ mỗi năm.
:::
