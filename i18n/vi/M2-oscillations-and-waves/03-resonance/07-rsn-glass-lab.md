---
title: "Thực hành: cộng hưởng của một chiếc li rượu"
source: content/M2-oscillations-and-waves/03-resonance/07-rsn-glass-lab.md
source_hash: "e5c80aaf"
translator: agent
reviewed_by: ""
---

Gõ nhẹ vào một chiếc li rượu, bạn nghe một nốt trong, phải một giây hay lâu hơn mới tắt. Chiếc li ngân lâu như vậy là một dao động tử có $Q$ cao, và hai chiếc điện thoại là đủ để đo nó. Trong bài thực hành này, bạn tìm tần số riêng của nó bằng một cú gõ nhẹ, và tìm $Q$ bằng hai cách. Tiếng ngân sau cú gõ cho $Q$ từ sự tắt dần, như ở Chương 2. Một lần quét chậm một âm nhỏ cho $Q$ từ độ rộng của cộng hưởng, theo @eq:rsn-q-width. Nếu các ý tưởng của chương này đúng, hai giá trị phải khớp nhau. @fig:rsn-lab-setup cho thấy mode của miệng li và cách bố trí.

::: figure fig:rsn-lab-setup {fig=m2-03-lab-setup width=1}
Bài thực hành với chiếc li rượu. (a) Mode thấp nhất của miệng li, nhìn từ trên xuống và phóng to nhiều lần. Miệng li khi nghỉ (nét đứt) uốn thành một hình bầu dục (nét liền), rồi thành hình bầu dục ngược lại (nét chấm), rồi trở về. Bốn nút đứng yên. (b) Cách bố trí, nhìn từ bên cạnh, gần đúng tỉ lệ. Một chiếc li có miệng rộng \qty{8}{cm} đứng trên một cái bàn, và điện thoại 1 nằm trên bàn để phát âm. Điện thoại 2 đặt trên một chồng sách với micro cách miệng li \qty{2}{cm}. Một tấm chắn trong suốt đứng giữa bộ thí nghiệm và bạn.
:::

## Mode của miệng li

Khi bạn gõ một chiếc li, miệng li bị uốn. Ở mode thấp nhất, nó thành một hình bầu dục rộng theo một hướng, rồi một hình bầu dục rộng theo hướng vuông góc, và cứ thế, như trong @fig:rsn-lab-setup (a). Bốn điểm của miệng li, cách các điểm rộng nhất $45^\circ$, gần như đứng yên. Chúng là các nút, và bốn điểm rộng nhất là các bụng. Một cú gõ ở một bụng kích thích mode tốt nhất, và micro nghe nó rõ nhất ở gần một bụng. Thủy tinh mỏng chỉ uốn rất ít, nhưng miệng li đẩy không khí ở cả hai phía, nên chiếc li ngân thành một nốt trong ở vài trăm tới một nghìn héc. Tiếng ngân kéo dài một giây hay hơn, nên $Q$ cỡ vài trăm hay hơn.

## Bài thực hành

::: lab lab:rsn-glass-resonance (Cộng hưởng của một chiếc li rượu) {kind=home kit=phone}
*Mục tiêu.* Tìm tần số riêng $f_0$ của một chiếc li rượu từ âm thanh của một cú gõ. Tìm $Q$ từ sự tắt dần của tiếng ngân và, một lần nữa, từ độ rộng của một đường cong cộng hưởng đo bằng một âm nhỏ. So sánh hai giá trị của $Q$.

*Dụng cụ.* Hai chiếc điện thoại có ứng dụng miễn phí phyphox: một chiếc phát âm bằng Tone Generator, chiếc kia nghe bằng Audio Spectrum và Audio Amplitude. Một chiếc li rượu mỏng có chân, rỗng và khô. Một cây bút chì có cục tẩy ở đầu. Một chồng sách, một cây thước, và một căn phòng yên tĩnh. Một tấm chắn trong suốt, như một tấm acrylic hay một hộp nhựa trong. Đồ bảo vệ tai. Một máy tính có chương trình miễn phí Audacity thì có ích, nhưng không bắt buộc.

*Các bước.*

1. Đặt chiếc li đứng trên bàn, có một miếng vải dưới chân li. Đặt điện thoại 2 trên chồng sách, với micro cách miệng li $\qty{2}{cm}$. Đặt tấm chắn giữa bộ thí nghiệm và mặt bạn.
2. Gõ nhẹ vào miệng li bằng đầu tẩy của bút chì, thẳng hàng với micro. Trong Audio Spectrum, đọc tần số của đỉnh cao nhất. Gõ năm lần ở các điểm khác nhau của miệng li, và lấy giá trị trung bình làm $f_0$.
3. Ghi âm một cú gõ trong $\qty{2}{s}$, bằng phyphox hay một ứng dụng ghi âm. Trong Audacity, hay trên đồ thị của Audio Amplitude, đọc biên độ $a$ của tiếng ngân cứ mỗi $\qty{0.05}{s}$ từ lúc gõ cho đến khi nó chìm vào tiếng ồn của phòng. Một ứng dụng cho mức $L$ theo đềxiben cho $a = 10^{L/20}$, theo đơn vị riêng của nó.
4. Đặt điện thoại 1 nằm trên bàn, với loa cách chân li $\qty{4}{cm}$. Trong Tone Generator, đặt âm lượng nhỏ, và đặt tần số là $f_0 - \qty{2}{Hz}$.
5. Phát âm trong $\qty{3}{s}$, và đọc biên độ trung bình của âm thanh trong $\qty{2}{s}$ cuối bằng điện thoại 2. Tăng tần số thêm $\qty{0.1}{Hz}$ và làm lại, cho đến $f_0 + \qty{2}{Hz}$. Tổng cộng là 41 âm trong khoảng 3 phút.
6. Bỏ chiếc li ra và phát âm ở $f_0$ một lần nữa. Biên độ bạn đọc được lúc này là âm thanh trực tiếp của loa, mà micro nghe thấy dù có hay không có chiếc li.
7. Khớp $\ln a$ của tiếng ngân theo $t$ bằng một đường thẳng, và khớp bình phương của biên độ quét theo $f$ bằng đường cong của @eq:rsn-lorentzian cộng một nền không đổi.

::: safety
Miết miệng li bằng một ngón tay ướt hoặc gõ nhẹ vào nó, và ghi tiếng ngân bằng điện thoại. Đừng tìm cách làm vỡ li bằng âm thanh. Nếu bạn kích thích nó bằng một chiếc loa, hãy để âm lượng nhỏ và đeo đồ bảo vệ tai, đặt chiếc li trong một cái hộp hoặc sau một tấm chắn trong suốt, và giữ tay và mắt tránh xa. Nếu chiếc li bị nứt, hãy bọc nó lại và vứt đi.
:::
:::

## Các số đọc

*Số đọc mô phỏng.* Các con số trong mục này và mục sau là số đọc mô phỏng, không phải kết quả đo. Chúng được tính từ một mô hình của chiếc li, với các sai số ngẫu nhiên, bằng chương trình của bộ dữ liệu `rsn-glass-resonance`. Số liệu của một lần đo thật cần thay thế chúng, và phần nghi vấn của chương đề nghị một lần đo như vậy. Hãy tự đo và dùng số liệu của chính bạn.

Mô hình cho miệng li tần số riêng $f_0 = \qty{810.0}{Hz}$ và $Q = 900$. Hai con số này quyết định mọi thứ khác. Hệ số tắt dần là $\gamma = 2\pi f_0/Q = \qty{5.655}{1/s}$, độ rộng toàn phần là $\Delta f = f_0/Q = \qty{0.900}{Hz}$, và biên độ của một tiếng ngân tự do giảm đi $e$ lần trong $2/\gamma = \qty{0.354}{s}$. Trong lần quét, micro cũng nghe âm thanh trực tiếp của âm phát ra, bằng 0,030 lần biên độ đỉnh của chiếc li và cùng pha với lực tác dụng lên chiếc li. Mỗi biên độ quét có một sai số ngẫu nhiên 1,5 %. Trong tiếng ngân, mỗi biên độ có một sai số ngẫu nhiên 2 %, và tiếng ồn của phòng, 0,004, cộng thêm vào nó. Mọi biên độ đều theo đơn vị của ứng dụng, đặt sao cho chiếc li cho khoảng 1 ở đỉnh của nó.

Cú gõ ở bước 2 cho đỉnh của phổ ở $\qty{810}{Hz}$. Một phổ của $\qty{1}{s}$ âm thanh chỉ phân giải được khoảng $\qty{1}{Hz}$, nên cú gõ cho $f_0$ chính xác tới khoảng nửa héc. Như vậy là đủ để đặt tâm cho lần quét.

Bảng dưới đây cho tiếng ngân cứ mỗi $\qty{0.1}{s}$; bộ dữ liệu có nó cứ mỗi $\qty{0.05}{s}$.

| $t$ (s) | $a$ | $\ln a$ | $t$ (s) | $a$ | $\ln a$ |
| --- | --- | --- | --- | --- | --- |
| 0,0 | 1,0095 | 0,009 | 0,8 | 0,1053 | $-2{,}251$ |
| 0,1 | 0,7446 | $-0{,}295$ | 0,9 | 0,0793 | $-2{,}535$ |
| 0,2 | 0,5771 | $-0{,}550$ | 1,0 | 0,0589 | $-2{,}832$ |
| 0,3 | 0,4166 | $-0{,}876$ | 1,1 | 0,0441 | $-3{,}121$ |
| 0,4 | 0,3236 | $-1{,}128$ | 1,2 | 0,0339 | $-3{,}384$ |
| 0,5 | 0,2483 | $-1{,}393$ | 1,3 | 0,0252 | $-3{,}681$ |
| 0,6 | 0,1815 | $-1{,}706$ | 1,4 | 0,0196 | $-3{,}932$ |
| 0,7 | 0,1382 | $-1{,}979$ | 1,5 | 0,0146 | $-4{,}227$ |

Bảng dưới đây cho cả 41 biên độ của lần quét, $f$ tính bằng héc.

| $f$ | $a$ | $f$ | $a$ | $f$ | $a$ | $f$ | $a$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 808,0 | 0,231 | 809,0 | 0,422 | 810,0 | 1,021 | 811,0 | 0,419 |
| 808,1 | 0,242 | 809,1 | 0,449 | 810,1 | 0,985 | 811,1 | 0,398 |
| 808,2 | 0,244 | 809,2 | 0,506 | 810,2 | 0,944 | 811,2 | 0,361 |
| 808,3 | 0,264 | 809,3 | 0,546 | 810,3 | 0,867 | 811,3 | 0,344 |
| 808,4 | 0,282 | 809,4 | 0,619 | 810,4 | 0,797 | 811,4 | 0,322 |
| 808,5 | 0,299 | 809,5 | 0,704 | 810,5 | 0,687 | 811,5 | 0,293 |
| 808,6 | 0,311 | 809,6 | 0,786 | 810,6 | 0,631 | 811,6 | 0,280 |
| 808,7 | 0,334 | 809,7 | 0,872 | 810,7 | 0,526 | 811,7 | 0,265 |
| 808,8 | 0,364 | 809,8 | 0,917 | 810,8 | 0,503 | 811,8 | 0,251 |
| 808,9 | 0,384 | 809,9 | 1,014 | 810,9 | 0,461 | 811,9 | 0,236 |
| | | | | | | 812,0 | 0,225 |

## $Q$ từ tiếng ngân

Theo @eq:dmp-underdamped, biên độ của tiếng ngân tự do giảm theo $e^{-\gamma t/2}$, nên $\ln a$ theo $t$ là một đường thẳng có hệ số góc $-\gamma/2$. @fig:rsn-lab-ring cho thấy điều đó. Một phép khớp 21 số đọc cho tới $\qty{1.00}{s}$, mỗi số đọc có sai số 0,02 trong $\ln a$, cho hệ số góc $\qty{-2.812}{1/s}$, với sai số chuẩn $\qty{0.014}{1/s}$. Tổng có trọng số của bình phương các phần dư là 14 với 19 bậc tự do, nên đường thẳng khớp. Với $Q = \omega_0/\gamma$ và $\gamma/2 = |\text{slope}|$,
$$ Q = \frac{\pi f_0}{|\text{slope}|} = \frac{\pi\times\qty{810.0}{Hz}}{\qty{2.812}{1/s}} = 905 , $$
với sai số chuẩn 5. Ở đây slope là hệ số góc. Các số đọc sau $\qty{1.0}{s}$ bị bỏ ra khỏi phép khớp, vì ở đó tiếng ồn của phòng bằng vài phần trăm của tiếng ngân. Một phép khớp cả 31 điểm cho hệ số góc $\qty{-2.809}{1/s}$, nên ở đây chúng hầu như không ảnh hưởng. Trong một căn phòng thật, chúng có thể ảnh hưởng nhiều hơn. Bạn có thể kiểm tra phép khớp bằng tay từ bảng: từ $t = 0$ tới $\qty{1.0}{s}$, $\ln a$ giảm từ 0,009 xuống $-2{,}832$, nên hệ số góc là $\qty{-2.84}{1/s}$ và $Q = \pi\times\qty{810.0}{Hz}/\qty{2.84}{1/s} = 896$.

::: figure fig:rsn-lab-ring {fig=m2-03-lab-ring width=1}
Số đọc mô phỏng của tiếng ngân của chiếc li sau một cú gõ, không phải kết quả đo. $\ln a$ theo thời gian, cứ mỗi $\qty{0.05}{s}$, với đường thẳng khớp với 21 chấm đặc cho tới $\qty{1.0}{s}$. Hệ số góc của nó, $\qty{-2.81}{1/s}$, cho $Q = 905$. Các chấm rỗng, bị bỏ ra khỏi phép khớp, nằm gần đường thẳng.
:::

## $Q$ từ độ rộng

Micro nghe âm thanh của chiếc li, và chiếc li phát âm tỉ lệ với vận tốc của miệng li. Vì vậy $a^2$ biến thiên như công suất trung bình của @eq:rsn-power, và ở gần đỉnh thì theo đường Lorentz @eq:rsn-lorentzian. Âm thanh trực tiếp của loa thêm một chút vào đỉnh và một nền không đổi nhỏ. @fig:rsn-lab-sweep cho thấy $a^2$ theo $f$ và đường cong khớp với nó, đường Lorentz cộng một nền, với mỗi điểm được cho sai số 3 % trong $a^2$. Phép khớp cho tâm $f_\mathrm{c} = \qty{810.001}{Hz}$ với sai số chuẩn $\qty{0.003}{Hz}$, độ rộng toàn phần $\Delta f = \qty{0.895}{Hz}$ với sai số chuẩn $\qty{0.011}{Hz}$, đỉnh 1,061 và nền 0,001. Theo @eq:rsn-q-width,
$$ Q = \frac{f_\mathrm{c}}{\Delta f} = \frac{\qty{810.001}{Hz}}{\qty{0.895}{Hz}} = 905 , $$
với sai số chuẩn 11. Tổng có trọng số của bình phương các phần dư là 55 với 37 bậc tự do. Như vậy độ tản mát hơi lớn hơn các sai số đã giả định, và một sai số hợp lí hơn của $Q$ là $11\times\sqrt{55/37} \approx 13$.

::: figure fig:rsn-lab-sweep {fig=m2-03-lab-sweep width=1}
Số đọc mô phỏng của lần quét, không phải kết quả đo. Bình phương biên độ của âm thanh theo tần số của âm phát ra, theo các bước $\qty{0.1}{Hz}$, với đường Lorentz cộng một nền nhỏ khớp với nó. Đường nét đứt nằm trên nền một nửa đỉnh. Nó cắt đường cong ở 809,553 và $\qty{810.448}{Hz}$, nên $\Delta f = \qty{0.895}{Hz}$ và $Q = 905$.
:::

Bạn có thể kiểm tra độ rộng bằng tay. Một nửa của đỉnh 1,061 trên nền 0,001 là $a^2 = 0{,}5315$, tức là $a = 0{,}729$. Trong bảng, $a$ vượt qua 0,729 giữa 809,5 và $\qty{809.6}{Hz}$, ở $\qty{809.53}{Hz}$ theo nội suy tuyến tính, và lại vượt qua giữa 810,4 và $\qty{810.5}{Hz}$, ở $\qty{810.46}{Hz}$. Đó là độ rộng $\qty{0.93}{Hz}$ và $Q = \qty{810.0}{Hz}/\qty{0.93}{Hz} = 870$. Mỗi điểm cắt dựa trên hai điểm có nhiễu, nên giá trị thô này kém chắc chắn hơn phép khớp, vốn dùng cả 41 điểm.

## Hai giá trị của $Q$

Tiếng ngân cho $Q = 905 \pm 5$ và độ rộng cho $Q = 905 \pm 13$. Hai phương pháp khớp nhau, đúng như @eq:rsn-width-time đòi hỏi: độ rộng theo tần số và thời gian tắt đều do cùng một sự tắt dần quyết định. Mô hình đã đặt vào $Q = 900$. Tiếng ngân cách nó $1{,}1$ sai số chuẩn, độ rộng cách nó chưa tới một. Cả hai phương pháp đều tìm lại được $f_0$ và $Q$ từ các số đọc có sai số vài phần trăm.

Hai phương pháp không đòi hỏi cùng một sự cẩn thận. Tiếng ngân cần một cú gõ, một đồng hồ, và một thang biên độ như nhau ở mọi mức. Một thừa số chung trong mọi số đọc chỉ cộng một hằng số vào $\ln a$ và không làm thay đổi hệ số góc. Một ứng dụng cho mức $L$ theo đềxiben cho trực tiếp hệ số góc, vì $\ln a = L\ln10/20$. Một mức giảm 24,4 đềxiben trong một giây ứng với hệ số góc $\qty{-2.81}{1/s}$. Lần quét cần một máy phát âm có tần số ổn định tới vài phần trăm của một héc, và sự kiên nhẫn. Mỗi âm phải kéo dài đủ lâu để quá trình quá độ tắt đi, vài lần $2Q/\omega_0 = \qty{0.35}{s}$. Một lần quét liên tục phải chậm hơn $\pi\Delta f^2 = \qty{2.5}{Hz/s}$ (@exr:rsn-sweep). Các bước $\qty{0.1}{Hz}$ mỗi $\qty{3}{s}$ chậm hơn thế rất nhiều.

## Li thật khác mô hình ở chỗ nào

Một chiếc li thật không tròn hoàn hảo. Thành li của nó dày hơn một chút ở một phía, và khi đó hai hình bầu dục của @fig:rsn-lab-setup (a) có tần số hơi khác nhau. Miệng li có hai mode, một [cặp đôi]{.idx key="li rượu!cặp đôi"}, cách nhau một phần của héc hay vài héc. Một cú gõ kích thích cả hai, và khi đó tiếng ngân có phách, với tần số phách bằng khoảng cách giữa chúng. Một lần quét có thể cho thấy hai đỉnh, hoặc một đỉnh quá rộng. Hãy gõ ở vài điểm của miệng li và tìm phách trong tiếng ngân trước khi tin vào một giá trị $Q$ duy nhất.

Một ngón tay ướt miết quanh miệng li cũng làm chiếc li hát lên. Ma sát của một ngón tay ướt lớn hơn khi nó trượt chậm, nên nó đẩy mạnh hơn khi miệng li chuyển động cùng chiều với ngón tay so với khi miệng li chuyển động ngược chiều. Vì vậy lực ma sát đưa năng lượng vào chuyển động, cùng pha với vận tốc của nó, như những người đi bộ trên cầu Thiên niên kỉ trong @sec:rsn-applications. Đây là một [lực cưỡng bức mà chuyển động tự tạo ra cho mình]{.idx key="dao động tự kích"}, và tần số của nó là $f_0$ dù ngón tay đi nhanh hay chậm.

Với một chiếc điện thoại, bạn vẫn làm được một nửa bài thực hành. Gõ vào chiếc li, và tìm $f_0$ và $Q$ từ tiếng ngân. Đổ một ít nước vào li và gõ lại: $f_0$ giảm, vì nước chuyển động cùng thành li. Một cái chai, một cái bát hay một chiếc cốc kim loại cũng dùng được. Một chiếc cốc nhựa dày có $Q$ thấp, và tiếng ngân của nó tắt trong vài phần trăm của một giây.
