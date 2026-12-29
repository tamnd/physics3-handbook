---
title: Bài tập
source: content/F7-history-of-physics-to-1945/01-reading-the-past/exercises.md
source_hash: "7a1d4369"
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
Ptolemy viết phần lẻ của độ bằng phân số, còn các ấn bản hiện đại viết bằng phút. (a) Hãy viết $92\tfrac{1}{8}$° và $57\tfrac{1}{6}$° của Ptolemy theo độ và phút. (b) Hãy viết $29°50'$ của Hipparchus và $2°40'$ của Ptolemy thành phân số tối giản của một độ. (c) Các hoàng kinh của Ptolemy được cho đến $10'$. Đó là phân số nào của một độ?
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
\begin{aligned} L_0 &= 280.46646 + 36000.76983\,T + 0.0003032\,T^2,\\ M &= 357.52911 + 35999.05029\,T - 0.0001537\,T^2,\\ C &= (1.914602 - 0.004817\,T - 0.000014\,T^2)\sin M + (0.019993 - 0.000101\,T)\sin 2M + 0.000289\sin 3M. \end{aligned}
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
Giả sử các hoàng kinh của Ptolemy là các hoàng kinh của Hipparchus cộng thêm $2°40'$. Tuế sai thực từ năm 128 TCN đến năm 137,5 là $\qty{3.669}{°}$, và sai số trung bình của 15 hoàng kinh tại năm 137,5 là $\qty{-1.164}{°}$ với sai số chuẩn $\qty{0.044}{°}$. (a) Giả thiết này dự đoán sai số trung bình bao nhiêu nếu các hoàng kinh của Hipparchus đúng vào năm 128 TCN? (b) Sai số chung nào trong các hoàng kinh của Hipparchus sẽ làm dự đoán khớp với dữ liệu? (c) Regulus của Hipparchus là $\qty{119.83}{°}$, so với giá trị thực $\qty{120.37}{°}$. Điều đó có phù hợp với (b) không? (d) Hipparchus phải quan sát vào năm nào, khi không có sai số chung, để giả thiết khớp với dữ liệu? Dùng $\qty{49.85}{″}$ mỗi năm.
:::

## Đơn vị đo cổ và độ mịn của một chữ số

::: exercise exr:rdp-old-measures (Toise, pied, ligne và grain) {level=1 kind=computation}
Dùng các hệ số của @tbl:rdp-units và các phần chia của @fig:exr-rdp-toise. (a) Viết 5 toise 2 pied 105,5 ligne theo ligne và theo mét. (b) Viết $\qty{10}{m}$ theo toise, pied và ligne. (c) Viết 3 marc 5 gros 40 grain theo grain và theo gam.
:::

::: figure fig:exr-rdp-toise {fig=f7-01-exr-toise width=0.9}
Toise của uỷ ban về mét: sáu pied, mỗi pied 144 ligne [@delambre1810, pp. 433 and 445]. Không theo tỉ lệ: thanh dưới là pied đầu tiên, được phóng to.
:::

::: exercise exr:rdp-growing-metre (Một mét dài ra khi ấm lên) {level=2 kind=computation}
Borda và Brisson cho mét tạm thời ở hai nhiệt độ, như trong @fig:exr-rdp-thermometers. Nó có 3 pied 11,46 ligne ở 10 độ Réaumur, và 3 pied 11 ligne ½ ở 13,8 độ [@delambre1810, p. 685]. Coi toise dùng để đo nó luôn ở nhiệt độ của chính toise. (a) Mét dài thêm bao nhiêu ligne, và bao nhiêu milimét, cho mỗi độ bách phân? (b) Đó là bao nhiêu phần chiều dài của nó? (c) Giả sử "½" đã được làm tròn đến nửa ligne gần nhất. Khi đó hai số đọc cho phép độ dài thêm mỗi độ bách phân nằm trong khoảng nào?
:::

::: figure fig:exr-rdp-thermometers {fig=f7-01-exr-thermometers width=0.7}
Hai số đọc của Borda và Brisson cho mét tạm thời, trên thang Réaumur và thang của nhiệt kế bách phân [@delambre1810, p. 685]. Các thang được vẽ theo @eq:rdp-reaumur, để các nhiệt độ bằng nhau nằm ở cùng độ cao.
:::

::: exercise exr:rdp-cubic-foot (Một sai số nhỏ trong một pied) {level=2 kind=derivation}
Uỷ ban thấy rằng một pied khối nước nặng 645 343 grain [@delambre1810, p. 579]. @fig:exr-rdp-cube vẽ pied khối bên cạnh đềximét khối. (a) Chứng tỏ rằng một sai số tương đối nhỏ $\varepsilon$ trong pied cho một sai số tương đối gần bằng $3\varepsilon$ trong thể tích khối lập phương. (b) Khối lượng của pied khối đổi bao nhiêu grain nếu pied dài hơn $\qty{0.01}{mm}$? (c) Khối lượng được viết đến một grain. Nếu kilôgam là chính xác, chữ số ấy xác định pied mịn đến đâu?
:::

::: figure fig:exr-rdp-cube {fig=f7-01-exr-cube width=0.7}
Một pied khối, cạnh 144 ligne, và một đềximét khối, vẽ cùng tỉ lệ. Kilôgam của uỷ ban là khối lượng của một đềximét khối nước [@delambre1810, p. 579].
:::

::: exercise exr:rdp-floreal (Hai ngày của năm 7) {level=2 kind=context}
Trong lịch của nền Cộng hoà Pháp, các tháng floréal, prairial và messidor nối tiếp nhau, và mỗi tháng có 30 ngày, như trong @fig:exr-rdp-calendar. Báo cáo về mét được kí ngày 11 tháng floréal năm 7 [@delambre1810, p. 433]. Cuốn sách viết ngày 4 tháng messidor năm 7 là ngày 22 tháng 6 năm 1799 [@delambre1810, p. 693]. (a) Giữa hai ngày có bao nhiêu ngày? (b) Báo cáo được kí vào ngày nào của lịch Gregory? (c) Một trang cho mét là 443,296 ligne, và một nét chữ về sau đã ghi niên đại cho nó là năm 1798. Niên đại ấy có thể đúng không?
:::

::: figure fig:exr-rdp-calendar {fig=f7-01-exr-calendar width=0.9}
Ba tháng của năm 7 của nền Cộng hoà Pháp. Báo cáo về mét đề ngày 11 tháng floréal [@delambre1810, p. 433]. Mét bạch kim đầu tiên được đưa vào Lưu trữ Quốc gia ngày 4 tháng messidor, tức 22 tháng 6 năm 1799 [@delambre1810, p. 693].
:::

## Con người và lí lẽ của họ

::: exercise exr:rdp-thrown-stone (Hòn đá sẽ rơi cách bao xa về phía tây?) {level=2 kind=estimation}
Ptolemy lập luận rằng một vật trong không khí sẽ rơi lại về phía tây nếu Trái Đất quay [@ptolemy1813, p. 20]. Hãy gắn một con số vào lập luận của ông, với @fig:exr-rdp-stone. Lấy bán kính Trái Đất là $\qty{6371}{km}$, vĩ độ của Alexandria là $\qty{31.2}{°}$, một vòng quay là $\qty{86164}{s}$ và $g = \qty{9.81}{m/s^2}$. (a) Mặt đất ở Alexandria chuyển động về phía đông nhanh đến đâu? (b) Một hòn đá được ném thẳng lên với $\qty{10}{m/s}$. Nó ở trong không khí bao lâu? (c) Nếu hòn đá không giữ chút nào chuyển động của mặt đất, nó sẽ rơi cách bàn tay bao xa về phía tây? (d) Hòn đá rơi xuống đúng bàn tay. Điều đó kiểm tra tiền đề nào của Ptolemy?
:::

::: figure fig:exr-rdp-stone {fig=f7-01-exr-stone width=0.8}
Một hòn đá ném thẳng lên với $v_0$ từ mặt đất chuyển động về phía đông với $v$. Đường liền: đường đi nhìn thấy. Đường nét đứt: đường đi nhìn từ mặt đất nếu hòn đá không giữ chút nào chuyển động của nó, như tiền đề của Ptolemy nói [@ptolemy1813, p. 20]. Không theo tỉ lệ.
:::

::: exercise exr:rdp-two-translations (Hai cách viết một câu) {level=1 kind=context}
Ptolemy viết, trong bản dịch của chúng tôi từ bản tiếng Pháp của Halma: "về chính các ngôi sao, và chỉ xét các hiện tượng nhìn thấy, có lẽ không gì ngăn cản điều đó là như vậy, vì đơn giản hơn" [@ptolemy1813, p. 19]. Một sinh viên viết thay vào đó: "Ptolemy thừa nhận rằng một Trái Đất quay thì đơn giản hơn." (a) Sinh viên bỏ mất từ nào của Halma? (b) Điều đó vi phạm quy tắc nào của @sec:rdp-people? (c) Sinh viên còn bỏ mất điều kiện nào của câu?
:::

::: exercise exr:rdp-whig (Bốn câu về quá khứ) {level=1 kind=context}
Hãy nói mỗi câu là lối viết sử kiểu Whig, một lỗi lệch thời đại hay một nhận định công bằng, và nêu lí do. (a) "Các sao cố định của Ptolemy là những ngôi sao không chuyển động." (b) "Khi bác bỏ Trái Đất quay, Ptolemy đã kìm hãm thiên văn học mười bốn thế kỉ." (c) "Đo theo mét của năm 7, mét tạm thời của Borda dài quá 0,33 mm." (d) "Quy tắc một độ trong một trăm năm của Ptolemy chậm hơn tốc độ trung bình hiện đại khoảng $\qty{14}{″}$ mỗi năm."
:::

## Thực hành: đo bầu trời bằng một cây thước

::: exercise exr:rdp-card-tilt (Một tấm bìa bị xoay và một cây gậy bị lệch) {level=2 kind=derivation}
@sec:rdp-cross-staff-lab nói rằng một tấm bìa xoay $\qty{2}{°}$ làm $\theta$ đổi chưa đến một phần nghìn của nó. Gọi $d = x + x_0$ là khoảng cách từ lỗ đến tấm bìa, lớn hơn nhiều so với $w$. (a) Tấm bìa xoay một góc nhỏ $\alpha$ quanh điểm giữa của nó, như trong @fig:exr-rdp-tilt. Chứng tỏ rằng, nhìn từ lỗ, nó chiếm một góc gần bằng $w\cos\alpha/d$. (b) Tìm độ thay đổi tương đối của $\theta$ khi $\alpha = \qty{2}{°}$. (c) Giờ tấm bìa vuông góc với gậy. Đường từ lỗ đến giữa khoảng hở tạo với gậy một góc nhỏ $\gamma$. Chứng tỏ rằng tấm bìa chiếm một góc gần bằng $(w/d)\cos^2\gamma$. (d) Tìm độ thay đổi tương đối của $\theta$ khi $\gamma = \qty{2}{°}$.
:::

::: figure fig:exr-rdp-tilt {fig=f7-01-exr-tilt width=0.8}
Tấm bìa của gậy chữ thập nhìn từ trên xuống, xoay một góc $\alpha$ quanh điểm giữa của nó, ở khoảng cách $d$ từ lỗ. Nét đứt: tấm bìa vuông góc với gậy. Không theo tỉ lệ: $\alpha$ được vẽ lớn hơn.
:::

::: exercise exr:rdp-longer-staff (Một gậy chữ thập tốt hơn) {level=3 kind=estimation}
Trong bản ghi mô phỏng của @sec:rdp-cross-staff-lab, góc giữa Castor và Pollux có độ bất định $\qty{0.116}{°}$. Phần lớn đến từ bề rộng hiệu dụng của tấm bìa. Cây gậy dài 1 m. Hãy chọn một tấm bìa và một khoảng cách $x + x_0$ làm độ bất định này nhỏ nhất có thể, và ước lượng độ bất định mới. Giữ quy tắc "tắt", với cùng các khoảng vượt quá 1,18 mm và 1,26 mm của mép và độ bất định $\qty{0.7}{mm}$ của bề rộng hiệu dụng. Giữ $\qty{1}{mm}$ cho $x_0$ và mười lần chỉnh, mỗi lần tản mát $\qty{0.067}{°}$ trong góc.
:::
