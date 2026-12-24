---
title: Thang khoảng cách
source: content/A1-astronomy/11-galaxies-and-hubble-law/05-hub-distance-ladder.md
source_hash: "1adf62a6"
translator: agent:m1ch12
reviewed_by: ""
---

Không có phương pháp nào đo được mọi khoảng cách. Radar vươn khắp Hệ Mặt Trời, thị sai vươn tới một phần của Ngân Hà, và sao Cepheid tới vài chục megaparsec. Để vươn tới các thiên hà có chuyển động chủ yếu là sự giãn nở, các nhà thiên văn chồng các phương pháp lên nhau. Mỗi phương pháp lấy thang đo từ phương pháp ngay dưới, như các bậc của chiếc thang. Mục này leo lên thang và lần theo sai số mà mỗi bậc thêm vào. Mục kết thúc với hai giá trị $H_0$ không khớp nhau.

## Vì sao thang phải vươn xa

Vận tốc của thiên hà gồm phần đóng góp của sự giãn nở cộng với vận tốc riêng. Các vận tốc riêng cỡ vài trăm kilômét trên giây, và các phép khớp ở @sec:hub-hubble-law cho mỗi thiên hà độ tản $\qty{300}{km/s}$. Ở $\qty{10}{Mpc}$, sự giãn nở cho chừng $\qty{730}{km/s}$, nên vận tốc riêng có thể lên tới 41 phần trăm giá trị đó. Ở $\qty{100}{Mpc}$ con số là 4 phần trăm, và ở $\qty{300}{Mpc}$ là 1,4 phần trăm. Giá trị tốt của $H_0$ cần khoảng cách hàng trăm megaparsec. Thị sai thất bại từ lâu trước đó, và sao Cepheid cũng vậy.

## Các bậc thang

**Thang khoảng cách** là chuỗi các phương pháp đo khoảng cách, trong đó mỗi phương pháp lấy điểm không từ phương pháp ngay dưới. @fig:hub-ladder trình bày phạm vi của mỗi bậc trên cùng thang đo, từ Hệ Mặt Trời đến $\qty{800}{Mpc}$.

::: figure fig:hub-ladder {fig=a1-11-ladder width=1 interactive=hub-ladder}
Các bậc của thang khoảng cách, trên thang logarit của khoảng cách tính bằng parsec. Mỗi thanh dày phủ 90 phần trăm khoảng cách ở giữa của từng phương pháp, và mỗi đường mảnh chạy từ khoảng cách gần nhất đến xa nhất. Radar đo Sao Kim phủ từ 0,28 đến 1,72 au. Thị sai Gaia là thị sai của 230 sao Cepheid ở @fig:hub-pl-gaia. Các hàng khác là các phương pháp dùng cho các thiên hà của Cosmicflows-4 [@tully2023], trong bộ dữ liệu `cf4-hubble`. Đó là sao Cepheid (69 thiên hà), siêu tân tinh loại Ia (1004) và đỉnh nhánh khổng lồ đỏ (446). Tiếp theo là maser nước (6), thăng giáng độ sáng bề mặt (469), hệ thức Tully-Fisher (12222) và mặt phẳng cơ bản (42223). Các mũi tên chỉ bậc nào hiệu chuẩn bậc nào. Trong bản động, bạn chọn bậc và xem các bậc mà bậc đó hiệu chuẩn.
:::

Bậc dưới cùng là radar. Radar cho đơn vị thiên văn tính bằng mét, chính xác đến 3 m (@sec:kep-au), sai số quá nhỏ để có ý nghĩa với bất kì thiên hà nào.

Bậc thứ hai là thị sai, @eq:dst-parallax. Đường đáy là quỹ đạo của Trái Đất, nên thị sai cho khoảng cách tính bằng đơn vị thiên văn, và radar đổi khoảng cách ấy ra mét. Gaia đo thị sai của sao có $G = 9$ đến 14 với sai số chừng 0,02 mas (@sec:dst-gaia). Sao Cepheid ở $\qty{5}{kpc}$ có thị sai 0,2 mas, nên Gaia cho khoảng cách của sao đó chính xác đến 10 phần trăm. 230 sao Cepheid ở @fig:hub-pl-gaia có thị sai ít nhất gấp mười lần sai số, và chúng nằm từ 0,71 đến $\qty{8.8}{kpc}$.

Hai mốc neo khác cũng dùng hình học. Hai mươi sao đôi che khuất (@sec:hrd-binary-masses) cho khoảng cách đến Đám Mây Magellan Lớn là $\qty{49.59}{kpc}$, chính xác chừng 1 phần trăm [@pietrzynski2019]. Trong thiên hà NGC 4258, thuộc 24 vật thể của Hubble, các đám mây hơi nước quay quanh lỗ đen trung tâm và phát sáng như maser. Chuyển động của các đám mây cho khoảng cách bằng hình học, và Cosmicflows-4 đặt thiên hà ở $\qty{7.54}{Mpc}$ [@tully2023]. Thang của nhóm SH0ES dùng cả ba mốc neo [@riess2022].

Bậc thứ ba là sao Cepheid. Định luật Leavitt, @eq:hub-period-luminosity, lấy điểm không từ các mốc neo. Các sao tản 0,32 cấp sao quanh định luật, nên mỗi sao Cepheid cho khoảng cách chính xác đến 15 phần trăm. Thiên hà có 25 sao Cepheid cho khoảng cách chính xác chừng 3 phần trăm. Sao Cepheid chu kì 10 ngày ở $\qty{40}{Mpc}$ sẽ hiện ra ở cấp sao 29. Trong 69 thiên hà Cepheid của Cosmicflows-4, 95 phần trăm nằm trong vòng $\qty{43}{Mpc}$, và thiên hà xa nhất ở $\qty{80}{Mpc}$.

Bậc thứ tư là siêu tân tinh loại Ia ở @sec:die-supernovae. Ở cực đại, siêu tân tinh loại Ia đạt $M_B \approx -19$, sáng hơn sao Cepheid chu kì 10 ngày 15 cấp sao, tức cả triệu lần. Ở $\qty{400}{Mpc}$, siêu tân tinh loại Ia vẫn hiện ra ở cấp sao 19, trong tầm của kính thiên văn khiêm tốn. Ít siêu tân tinh loại này nổ trong các thiên hà đủ gần để thấy sao Cepheid, và số ít ấy hiệu chuẩn tất cả số còn lại. SH0ES có 42 siêu tân tinh như vậy [@riess2022].

## Siêu tân tinh loại Ia làm ngọn nến chuẩn

Các siêu tân tinh loại Ia không hoàn toàn giống nhau. @fig:hub-snia-curves (a) trình bày 11 siêu tân tinh bình thường từ Dự án Siêu tân tinh Carnegie [@krisciunas2017], trong bộ dữ liệu `csp-snia`. Mỗi khoảng cách ở đây lấy từ dịch chuyển đỏ và định luật Hubble với $H_0 = \qty{70}{km/(s Mpc)}$. Thời gian là thời gian tại siêu tân tinh, $t/(1 + z)$; Chương 12 giải thích thừa số này. Các cực đại trải từ $M_B = -19{,}17$ đến $-18{,}65$, độ tản 0,142 cấp sao. Các siêu tân tinh sáng mờ đi chậm hơn.

Vậy tốc độ mờ đi có cho biết cực đại sáng đến đâu không? Năm 1993, Mark Phillips chỉ ra rằng có [@phillips1993]. Ông đo độ giảm $\Delta m_{15}$ của cấp sao B trong 15 ngày sau cực đại. Siêu tân tinh mờ đi nhanh thì mờ hơn ở cực đại. Đường thẳng qua 11 cực đại cho
$$ M_B = -18.950 + 0.592\,(\Delta m_{15} - 1.1) , $$ {#eq:hub-phillips}
với $\Delta m_{15}$ tính bằng cấp sao. Trừ đường thẳng khỏi mỗi cực đại, và độ tản giảm từ 0,142 xuống 0,087 cấp sao. Khi đó, mỗi siêu tân tinh đã hiệu chỉnh cho khoảng cách chính xác chừng 4 phần trăm. Điểm không $-18{,}950$ chỉ tốt bằng giá trị 70 đã dùng để tìm ra nó. Trên thang khoảng cách, điểm không này lấy từ các thiên hà Cepheid.

::: figure fig:hub-snia-curves {fig=a1-11-snia-curves width=1}
Đường cong ánh sáng trong dải B của 11 siêu tân tinh loại Ia bình thường [@krisciunas2017], tổng cộng 244 đêm, trong bộ dữ liệu `csp-snia`. Khoảng cách lấy từ dịch chuyển đỏ và định luật Hubble với $H_0 = \qty{70}{km/(s Mpc)}$, và thời gian là $t/(1 + z)$ tính từ cực đại trong dải B. (a) Như đo được: các cực đại tản 0,142 cấp sao, và các đường cong chậm, với $\Delta m_{15}$ dưới 1,1, nằm cao hơn. (b) Mỗi đường cong được dịch $-0{,}592\,(\Delta m_{15} - 1{,}1)$ theo @eq:hub-phillips, và thời gian được chia cho độ giãn, tức bề rộng của đường cong ánh sáng. Giờ các cực đại tản 0,087 cấp sao.
:::

## Sai số của mỗi bậc

Mỗi bậc chuyển điểm không lên bậc kế tiếp, và sai số đi theo. Các sai số tính bằng cấp sao cộng theo bình phương khi chúng độc lập. Khi đó, sai số tính bằng cấp sao đổi thành tỉ lệ của khoảng cách:
$$ \frac{\sigma_d}{d} = \frac{\ln 10}{5}\,\sigma , \qquad \sigma^2 = \sigma_1^2 + \sigma_2^2 + \sigma_3^2 . $$ {#eq:hub-error-sum}
Ở đây $\sigma_1$, $\sigma_2$ và $\sigma_3$ là sai số của ba bậc tính bằng cấp sao, và $\ln 10/5 = 0{,}46$. Ba bậc, mỗi bậc 0,03 cấp sao, cho $\sigma = 0{,}052$ cấp sao, tức khoảng cách chính xác đến 2,4 phần trăm. SH0ES đặt toàn bộ sai số của $H_0$ ở 1,4 phần trăm, tức 0,031 cấp sao [@riess2022].

Sao không lấy trung bình trên nhiều vật thể hơn để sai số biến mất? Sai số ngẫu nhiên co lại khi lấy trung bình nhiều vật thể, nhưng điểm không thì không. Độ tản 0,32 cấp sao của mỗi sao Cepheid giảm xuống 0,064 với 25 sao. Nhưng nếu thị sai của các sao Cepheid lệch, mọi bậc phía trên dịch theo. Ở @sec:hub-cepheids, định luật bụi khác và độ lệch 0,022 mas trong thị sai đã dịch điểm không trong phép khớp của ta 0,37 cấp sao. Đó là 19 phần trăm khoảng cách. Phần lớn công việc với thang khoảng cách là truy tìm các sai số loại này.

Các phương pháp khác cho các thang khác. Các sao khổng lồ đỏ sáng nhất, ở chớp heli của @sec:die-giants, đều đạt độ trưng gần như nhau. Đỉnh nhánh khổng lồ đỏ này có thể thay cho sao Cepheid. Thăng giáng độ sáng bề mặt đo độ lấm tấm của thiên hà elip, vì thiên hà ở xa hơn trông mịn hơn. Hệ thức Tully-Fisher gắn độ trưng của thiên hà xoắn ốc với tốc độ quay, @sec:mwy-rotation. Mặt phẳng cơ bản làm điều tương tự cho thiên hà elip, với độ tản tốc độ của các sao. Các phương pháp này vươn tới hàng chục nghìn thiên hà, và Cosmicflows-4 nối tất cả về cùng điểm không [@tully2023].

## Hai giá trị của hằng số Hubble

@fig:hub-h0-history cho thấy $H_0$ đo được đã thay đổi thế nào từ năm 1927. Giá trị 625 của Lemaître và 500 của Hubble giảm xuống 75 vào năm 1958, khi Sandage hiệu chỉnh các khoảng cách [@sandage1958, p. 513]. Trong hai mươi năm, hai trường phái tranh luận cho 50 và cho 100 [@sandage1976; @devaucouleurs1979]. Năm 2001, dự án lớn của Kính thiên văn Không gian Hubble khép lại cuộc tranh luận, với $72 \pm 8$ [@freedman2001].

::: figure fig:hub-h0-history {fig=a1-11-h0-history width=1}
Hằng số Hubble đo được từ năm 1927 đến 2023, mỗi giá trị lấy từ bài báo gốc, trong bộ dữ liệu `h0-2022`. Các chấm đến từ thang khoảng cách; các ô vuông đến từ bức xạ phông vi sóng vũ trụ và mô hình vũ trụ. (a) Cả 14 giá trị trên thang logarit. (b) Các giá trị từ năm 1995, kèm sai số. Các dải là giá trị Planck năm 2018, $67{,}4 \pm 0{,}5$ [@planck2020], và giá trị SH0ES năm 2022, $73{,}04 \pm 1{,}04$ [@riess2022], tính bằng kilômét trên giây trên megaparsec.
:::

Từ đó, phương pháp thứ hai xuất hiện. Bức xạ phông vi sóng vũ trụ là ánh sáng từ vũ trụ sơ khai, và mẫu hình các đốm trong đó phụ thuộc vào sự giãn nở (Chương 12). Với mô hình vũ trụ, vệ tinh Planck cho $H_0 = \qty{67.4}{km/(s Mpc)} \pm \qty{0.5}{km/(s Mpc)}$ [@planck2020]. Thang của SH0ES, với ba mốc neo, sao Cepheid và 42 siêu tân tinh, cho $\qty{73.04}{km/(s Mpc)} \pm \qty{1.04}{km/(s Mpc)}$ [@riess2022]. Hai giá trị chênh nhau 5,64, gấp 4,9 lần sai số của hiệu. Sự bất đồng này gọi là căng thẳng Hubble, tức khoảng chênh giữa hai giá trị đo được của hằng số Hubble.

Các thang khác rơi về cả hai phía. Cosmicflows-4 cho $\qty{74.6}{km/(s Mpc)} \pm \qty{0.8}{km/(s Mpc)}$, với sai số hệ thống có thể chừng 3 [@tully2023]. Phép khớp của ta ở @fig:hub-modern-law, 73,39, dùng các khoảng cách của Cosmicflows-4. Khi thay sao Cepheid bằng đỉnh nhánh khổng lồ đỏ, kết quả là 69,8 [@freedman2019]. Sai số là 0,8 do ngẫu nhiên và 1,7 do phương pháp, và giá trị này nằm giữa hai giá trị kia.

Khoảng chênh này quan trọng với tuổi của vũ trụ. Thời gian Hubble là 14,5 tỉ năm với 67,4 và 13,4 tỉ năm với 73,04. Giá trị nào đúng? Hoặc thang có sai số lớn hơn những người dựng thang nghĩ, hoặc mô hình đứng sau giá trị Planck còn thiếu điều gì đó; câu hỏi vẫn còn mở.

Điểm không của sao Cepheid là nghi phạm đầu tiên. Nếu cấp sao tuyệt đối thực của mọi sao Cepheid lớn hơn $\Delta M$, thì theo @eq:dst-distance-modulus mọi khoảng cách co lại theo thừa số $10^{-0{,}2\Delta M}$. Vì $H_0 = v/d$,
$$ H_0' = 10^{0.2\,\Delta M}\, H_0 , $$ {#eq:hub-zero-point}
trong đó $H_0'$ là giá trị mới. $\Delta M$ âm, tức sao Cepheid sáng hơn, làm mọi khoảng cách lớn hơn và $H_0$ nhỏ hơn.

::: example ex:hub-zero-point (Độ dịch sẽ xóa căng thẳng)
Độ dịch $\Delta M$ của điểm không của sao Cepheid phải lớn đến đâu để đưa giá trị SH0ES, 73,04, xuống giá trị Planck, 67,4?

Theo @eq:hub-zero-point,
$$ \Delta M = 5 \log_{10} \frac{67.4}{73.04} = -0.175 . $$
Các sao Cepheid sẽ phải sáng hơn 0,175 cấp sao so với SH0ES giả định, và mọi khoảng cách lớn hơn 8,4 phần trăm. Con số đó gấp 17 lần sai số 0,01 của điểm không trong @eq:hub-period-luminosity, và gần gấp 6 lần toàn bộ sai số của SH0ES. Phép khớp của chính ta ở @sec:hub-cepheids đã dịch gấp đôi mức này khi đổi định luật bụi. SH0ES kiểm tra những lựa chọn như vậy theo nhiều cách và vẫn thấy khoảng chênh chừng 5 độ lệch chuẩn [@riess2022].
:::

::: check chk:hub-distance-ladder
1. Vì sao giá trị tốt của $H_0$ cần các thiên hà xa hơn chừng $\qty{100}{Mpc}$?
2. Bậc nào hiệu chuẩn siêu tân tinh loại Ia, và cái gì hiệu chuẩn bậc đó?
3. Hai bậc độc lập có sai số 0,04 và 0,03 cấp sao. Khoảng cách chính xác đến bao nhiêu phần trăm?
4. @eq:hub-phillips hiệu chỉnh điều gì, và phép hiệu chỉnh làm độ tản trong @fig:hub-snia-curves giảm bao nhiêu?
5. Hai giá trị $H_0$ nào tạo nên căng thẳng Hubble, và mỗi giá trị được đo thế nào?
:::
