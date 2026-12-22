---
title: Hai kết quả
source: content/F2-measurement-and-uncertainty/08-combining-measurements/01-cmb-two-results.md
source_hash: "0f05b8db"
translator: agent
reviewed_by: ""
---

Hãy lấy hai giá trị của $g$ ở phần mở đầu. Con lắc điện thoại của Chương 5, với hiệp phương sai của hai chiều dài từ Chương 7, cho $g_1 = \qty{9.8085}{m/s^2}$ với $u = \qty{0.0193}{m/s^2}$. Một viên bi thép thả từ độ cao 1 m, đo thời gian rơi bằng âm thanh, cho $g_2 = \qty{9.6905}{m/s^2}$ với $u = \qty{0.0290}{m/s^2}$. Giá trị thứ hai lấy từ các số đọc mô phỏng của bài thực hành trong @sec:cmb-free-fall-lab. Hai giá trị lệch nhau 0,118 m/s². Khoảng lệch ấy có lớn không?

## Hiệu và độ bất định của hiệu

Chương 1 đã trả lời câu hỏi này cho các kết quả độc lập. Hai kết quả $x_1$ và $x_2$ của cùng một đại lượng đo có hiệu $d = x_2 - x_1$. Nếu cả hai đều đúng, $d$ dao động quanh số không, với độ bất định chuẩn suy ra từ độ bất định của $x_1$ và $x_2$. Hiệu là một mô hình tuyến tính với các hệ số độ nhạy $-1$ và $+1$. Vì thế định luật có hiệp phương sai (@eq:cov-sum-difference) cho
$$ u^2(d) = u^2(x_1) + u^2(x_2) - 2\,u(x_1, x_2) . $$ {#eq:cmb-u-difference}
Với các kết quả độc lập, hiệp phương sai bằng không, và đây chính là @eq:msr-u-difference của Chương 1. Khi hai kết quả có chung một sai số, phần chung triệt tiêu trong $d$, và $u(d)$ nhỏ đi.

Độ lớn của $d$ chỉ có nghĩa khi so với $u(d)$, nên hãy chia cái này cho cái kia:
$$ \zeta = \frac{x_2 - x_1}{u(d)} . $$ {#eq:cmb-zeta}
*Hiệu đã chuẩn hóa* này đếm hiệu theo đơn vị là độ bất định chuẩn của chính nó. Các phép thử nghiệm thành thạo giữa các phòng thí nghiệm gọi nó là điểm zeta. Một số phép kiểm tra dùng độ bất định mở rộng với $k = 2$ thay cho $u$. Tỉ số đó được gọi là $E_n$, và nó bằng $\zeta/2$ khi cả hai kết quả đều dùng $k = 2$.

## Tính tương thích đo lường

Khi nào thì một hiệu đủ nhỏ để được coi là phù hợp? VIM đặt tên cho các kết quả phù hợp với nhau trong phạm vi độ bất định của chúng. Một tập kết quả của cùng một đại lượng đo có **tính tương thích đo lường** khi, với mọi cặp, hiệu nhỏ hơn một bội số đã chọn của độ bất định chuẩn của hiệu [@jcgm2012vim]. TCVN 6165:2009 cũng gọi đó là *tính tương thích đo lường*. Như ở Chương 1, sách này lấy bội số 2:
$$ \lvert \zeta \rvert \le 2 . $$ {#eq:cmb-compatible}
Phép kiểm tra chỉ có nghĩa khi ba điều kiện được thỏa mãn. Hai kết quả phải là của cùng một đại lượng đo, chẳng hạn $g$ tại một nơi. Độ bất định của chúng phải là độ bất định chuẩn lấy từ những bảng tổng hợp đầy đủ. Và $u(d)$ phải tính đến hiệp phương sai mỗi khi hai kết quả có chung một đầu vào. Với các điều kiện này và sai số phân bố chuẩn, $\lvert \zeta \rvert$ vượt quá 2 do ngẫu nhiên ở khoảng một cặp trong hai mươi cặp (@sec:dis-gaussian). Vì vậy một phép kiểm tra thất bại không chứng tỏ rằng có kết quả sai, nhưng là tín hiệu để đi tìm nguyên nhân.

@fig:cmb-two-results cho thấy cả hai khả năng. Con lắc của bạn cùng lớp trong @sec:cmb-weighted-mean cho $\qty{9.8160}{m/s^2}$ với $u = \qty{0.0108}{m/s^2}$, và nó phù hợp với con lắc điện thoại: $\zeta = 0{,}34$. Viên bi rơi thì không.

::: figure fig:cmb-two-results {fig=f2-08-two-results width=1}
Hai cặp kết quả của $g$, mỗi chấm có một thanh dài bằng một độ bất định chuẩn, tính bằng m/s². (a) Con lắc điện thoại, 9,8085, và con lắc của bạn cùng lớp, 9,8160 (mô phỏng): hiệu bằng 0,34 lần độ bất định chuẩn của nó, nên hai kết quả tương thích. (b) Con lắc điện thoại và viên bi rơi, 9,6905 (mô phỏng): hiệu bằng $-3{,}39$ lần độ bất định chuẩn của nó, nên hai kết quả không tương thích.
:::

::: example ex:cmb-difference (Con lắc và viên bi rơi)
Kiểm tra tính tương thích của con lắc, $g_1 = \qty{9.808494}{m/s^2}$ với $u(g_1) = \qty{0.0193009}{m/s^2}$, và viên bi rơi, $g_2 = \qty{9.690463}{m/s^2}$ với $u(g_2) = \qty{0.0289525}{m/s^2}$ (mô phỏng). Trước hết hãy làm như với hai kết quả độc lập. Sau đó thêm sai số duy nhất mà chúng có chung. Cả hai đều dùng cùng một thước dây thép, mà sai số do cấp chính xác của nó có độ bất định chuẩn $\qty{0.288675}{mm}$ trong mọi chiều dài nó đọc.

*Ước lượng.* Hiệu vào khoảng 0,12 m/s², và $u(d)$ gần $\sqrt{0{,}02^2 + 0{,}03^2} = 0{,}036$ m/s². Tức là khoảng 3,3 lần, vượt giới hạn 2.

*Giải.* Hiệu là $d = 9{,}690463 - 9{,}808494 = \qty{-0.118031}{m/s^2}$. Với các kết quả độc lập, $u(d) = \sqrt{0{,}0193009^2 + 0{,}0289525^2} = \qty{0.034796}{m/s^2}$, và $\zeta = -3{,}39$.

Bây giờ đến thước dây. Sai số cấp chính xác $\delta_\mathrm{c}$ của thước đi vào cả hai chiều dài của con lắc, là sợi dây và khoảng cách tới khối tâm. Nó cũng đi vào độ cao rơi $H$. Một thay đổi 1 m ở chiều dài nào của con lắc cũng làm $g_1$ thay đổi $\qty{12.1613}{m/s^2}$ (@ex:cov-pendulum). Vậy hệ số độ nhạy của $g_1$ theo $\delta_\mathrm{c}$ là $\qty{24.3226}{s^{-2}}$. Phép rơi cho $g_2 = 2H/t^2$, nên hệ số độ nhạy của $g_2$ là $g_2/H = \qty{9.69046}{s^{-2}}$. Theo @eq:cov-shared,
$$ u(g_1, g_2) = 24.3226 \times 9.69046 \times (0.288675 \times 10^{-3})^2\ \mathrm{(m/s^2)^2} = 1.9641 \times 10^{-5}\ \mathrm{(m/s^2)^2} , $$
và $r = 1{,}9641 \times 10^{-5}/(0{,}0193009 \times 0{,}0289525) = 0{,}035$. @eq:cmb-u-difference cho
$$ u(d) = \sqrt{0.0193009^2 + 0.0289525^2 - 2 \times 1.9641 \times 10^{-5}}\ \mathrm{m/s^2} = \qty{0.034227}{m/s^2} , $$
và $\zeta = -0{,}118031/0{,}034227 = -3{,}45$.

*Kiểm tra.* Thước dây chung chỉ là phần nhỏ trong mỗi bảng tổng hợp, nên nó làm $u(d)$ thay đổi chưa tới 2 phần trăm. Chiều thay đổi là đúng: một sai số chung triệt tiêu trong hiệu, nên $u(d)$ giảm và $\lvert \zeta \rvert$ tăng. @fig:cmb-difference vẽ cả hai trường hợp.

*Ý nghĩa.* Dù tính cách nào, hiệu cũng lớn hơn ba lần độ bất định chuẩn của nó. Hai kết quả không tương thích, nên ít nhất một trong hai có sai số mà bảng tổng hợp của nó không bao gồm. @sec:cmb-free-fall-lab tìm ra sai số đó.
:::

::: figure fig:cmb-difference {fig=f2-08-difference width=1 interactive=compatibility}
Hiệu giữa viên bi rơi và con lắc, $d = \qty{-0.1180}{m/s^2}$, với một thanh $\pm 2u(d)$ quanh nó, so với đường nét đứt tại số không. (a) Coi như độc lập: $u(d) = \qty{0.0348}{m/s^2}$ và $\zeta = -3{,}39$. (b) Có tính thước dây chung: $u(d) = \qty{0.0342}{m/s^2}$ và $\zeta = -3{,}45$. Ở cả hai hình, thanh không chạm số không. Trong hình trực tuyến, các thanh trượt đặt hai giá trị, độ bất định của chúng và hệ số tương quan của chúng, và hình cho $\zeta$.
:::

## Khi phần chung lớn

Ở đây thước dây hầu như không ảnh hưởng, vì sai số cấp chính xác của nó nhỏ so với sai số đo thời gian rơi. Nhưng một sai số chung cũng có thể chiếm phần lớn. Giả sử hai kết quả đến từ một dụng cụ mà sai số hiệu chuẩn chiếm phần lớn mỗi bảng tổng hợp. Khi đó $r$ gần 1, $u(d)$ có thể nhỏ hơn nhiều lần so với khi các kết quả độc lập, và phép kiểm tra trở nên chặt hơn nhiều. Hai nhiệt kế đọc cùng lúc trong một bể là ví dụ của Chương 7: hiệu của chúng được biết tốt hơn mười lần so với từng giá trị trung bình. Coi những kết quả như vậy là độc lập sẽ làm $u(d)$ quá lớn, và các kết quả không phù hợp nhau vẫn có thể qua được phép kiểm tra.

::: check chk:cmb-two-results
1. Hai kết quả độc lập là $\qty{1.503}{m}$ và $\qty{1.497}{m}$, mỗi kết quả có $u = \qty{0.002}{m}$. Tìm $\zeta$. Chúng có tương thích không?
2. Hai kết quả có $u(x_1) = 3$, $u(x_2) = 4$ và $r = 0{,}5$, cùng một đơn vị. Tìm $u(d)$, và so sánh với giá trị khi các kết quả độc lập.
3. Vì sao hai kết quả phải là của cùng một đại lượng đo thì phép kiểm tra mới có nghĩa?
:::
