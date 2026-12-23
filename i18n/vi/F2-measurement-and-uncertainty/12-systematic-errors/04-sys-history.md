---
title: Những hằng số đã dịch chuyển
source: content/F2-measurement-and-uncertainty/12-systematic-errors/04-sys-history.md
source_hash: "97d445e1"
translator: agent
reviewed_by: ""
---

Khoảng của Michelson cách tốc độ ánh sáng ba lần nửa độ rộng của chính nó. Ông đã cẩu thả, hay điều đó là thường gặp? Một phép thử cần nhiều kết quả có độ bất định đã nêu. Mỗi kết quả về sau phải được kiểm tra với một giá trị được biết chính xác hơn nhiều. Các giá trị khuyến nghị của các hằng số cơ bản cho một phép thử như thế. Năm 1929 Birge kết hợp mọi phép đo tốt của các hằng số thành một bộ nhất quán [@birge1929]. Từ năm 1973 Nhóm công tác CODATA làm việc tương tự, và từ năm 1998 thì cứ bốn năm một lần [@mohr2025]. Mỗi giá trị khuyến nghị đi kèm một độ bất định chuẩn. Vì vậy mỗi giá trị đưa ra một khẳng định về giá trị tiếp theo.

## Điện tích của electron

@fig:sys-opening theo dõi điện tích nguyên tố $e$. Các giọt dầu của Millikan cho $e = (4{,}774 \pm 0{,}009) \times 10^{-10}$ esu năm 1913 [@millikan1913, tr. 140]. Năm 1917 chúng cho cùng giá trị đó với $\pm 0{,}005$ [@millikan1917, tr. 235]. Tính bằng culông, giá trị này là $\qty{1.5924e-19}{C}$, thấp 0,61 phần trăm. Đó là 5,84 lần độ bất định đã nêu năm 1917, dù Millikan gọi độ bất định của mình là một cận. Birge giữ giá trị giọt dầu trong bài tổng quan năm 1929 của ông.

Rồi tia X cho một câu trả lời khác. Bearden đo bước sóng tia X bằng một cách tử khắc vạch và tìm được $e = 4{,}806 \times 10^{-10}$ esu năm 1931. Ông gọi các giá trị $e$ và hằng số Avogadro của mình là "hoàn toàn quá cao", và nghi ngờ các tinh thể [@bearden1931, tr. 1229]. Thực ra $e$ của ông chỉ cao 0,058 phần trăm. Sai số lớn hơn nằm ở các giọt dầu. Một giọt rơi trong không khí với tốc độ do độ nhớt của không khí quyết định. Điện tích tìm từ một giọt tăng theo lũy thừa 3/2 của độ nhớt đó. Các phép đo mới cho thấy độ nhớt mà Millikan dùng "đã sai nghiêm trọng" [@birge1941, tr. 117]. Về sau DuMond và Cohen truy các giá trị bất ổn từ 1929 đến 1939 về đúng đầu vào này [@dumond1953, tr. 704]. Bảng ngân sách của Millikan không có dòng nào cho nó, vì ông tin con số đó.

Phần (b) của @fig:sys-opening có một bước nhảy thứ hai. Các bài tổng quan năm 1955 và 1963 nằm dưới giá trị chính xác 72 và 48 phần triệu. Mỗi khoảng đó bằng 3,8 lần độ bất định chuẩn của chính nó. Năm 1969 giá trị tăng 57 phần triệu, bằng 4,6 lần độ bất định năm 1963. Đầu vào mới là hiệu ứng Josephson xoay chiều. Một tiếp xúc giữa hai chất siêu dẫn đặt trong vi sóng tần số $f$ cho các bậc điện áp $f/K_\mathrm{J}$, với $K_\mathrm{J} = 2e/h$. Giá trị $2e/h$ của nó, cùng với tách siêu tinh tế của hiđrô, cho một hằng số cấu trúc tinh tế lớn hơn giá trị đã dùng năm 1963. Giá trị đó lấy từ cấu trúc tinh tế của đơteri [@taylor1969, tr. 476].

Các đơn vị điện vẫn còn mang dấu vết của lịch sử này. Từ năm 1990 mọi phòng thí nghiệm giữ vôn bằng giá trị quy ước $K_\mathrm{J\text{-}90} = \qty{483597.9}{GHz/V}$. Họ giữ ôm bằng $R_\mathrm{K\text{-}90} = \qty{25812.807}{\Omega}$ cho hằng số von Klitzing $h/e^2$ [@bipm2019]. Chương 1 đã dùng cả hai hiệu ứng trong cân Kibble (@sec:msr-kilogram). Vì $h$ và $e$ được cố định năm 2019, $2e/h$ là chính xác, bằng $\qty{483597.848}{GHz/V}$ tới chín chữ số. Giá trị quy ước lớn hơn giá trị đúng 1,07 phần $10^7$, còn $R_\mathrm{K\text{-}90}$ nhỏ hơn giá trị đúng 1,78 phần $10^8$. Mọi điện áp đo so với một chuẩn Josephson từ 1990 đến 2019 đều mang độ lệch này, như nhau ở mọi phòng thí nghiệm.

## Dịch chuyển theo đơn vị độ bất định cũ

Một giá trị khuyến nghị $x_1$ với độ bất định chuẩn $u_1$ về sau được thay bằng $x_2$ với độ bất định chuẩn $u_2$. Hãy đo sự thay đổi theo đơn vị độ bất định cũ:

$$ z = \frac{x_2 - x_1}{u_1} . $$ {#eq:sys-shift}

Giả sử $u_1$ mô tả mọi sai số của giá trị cũ, và giá trị mới chính xác hơn nhiều. Khi đó $x_2$ gần giá trị thật, và $z$ tuân theo gần đúng một phân bố chuẩn tắc. Một dịch chuyển có độ lớn trên 1 khi ấy có xác suất 0,32. Trên 2 thì xác suất là 0,046, và trên 3 là 0,0027. Giả sử ngược lại rằng lần điều chỉnh mới giữ mọi dữ liệu của lần cũ và thêm dữ liệu khác. Khi đó sai số của nó chung một phần với sai số cũ. Độ lệch chuẩn của $z$ là $\sqrt{1 - (u_2/u_1)^2}$, nhỏ hơn 1. Dù theo cách nào, các dịch chuyển lớn cũng phải hiếm.

::: example ex:sys-shift
**Hằng số cấu trúc tinh tế từ 2006 đến 2010.** CODATA khuyến nghị $\alpha^{-1} = 137{,}035\,999\,679(94)$ năm 2006 và $137{,}035\,999\,074(44)$ năm 2010 [@mohr2008; @mohr2012]. Nó đã dịch chuyển bao xa?

Sự thay đổi là $x_2 - x_1 = -6{,}05 \times 10^{-7}$, tức $-4{,}41$ phần $10^9$. Với @eq:sys-shift,
$$ z = \frac{-6.05 \times 10^{-7}}{9.4 \times 10^{-8}} = -6.44 . $$
Độ bất định mới bằng 0,47 lần độ bất định cũ, nên giá trị mới chỉ chính xác gấp đôi. Điều đó làm một $z$ lớn còn hiếm hơn nữa. Một dịch chuyển theo phân bố chuẩn đạt $|z| \geq 6{,}44$ với xác suất $1{,}2 \times 10^{-10}$. Nguyên nhân nằm ở lí thuyết mômen từ của electron, từ đó người ta tìm ra $\alpha$. Một hệ số của số hạng bậc tám, được tính bằng phương pháp số, đã có sai số. Sau ngày chốt số liệu năm 2006, một phép tính lại đã đổi nó từ $-1{,}7283(35)$ thành $-1{,}9144(35)$ [@mohr2012, tr. 1546]. @exr:sys-alpha-term cho thấy riêng thay đổi này đã dự đoán một dịch chuyển cỡ bằng mức quan sát được.
:::

@fig:sys-shifts tập hợp mọi dịch chuyển như thế của tám hằng số: $h$, $e$, $G$, $N_\mathrm{A}$, $\alpha^{-1}$, $m_\mathrm{e}$, $R_\infty$ và $k$. Hình lấy mọi cặp điều chỉnh liên tiếp từ 1973 đến 2022 mà giá trị cũ hơn chưa phải là giá trị chính xác, tổng cộng 60 dịch chuyển. Một phân bố chuẩn dự đoán 19,0 dịch chuyển có độ lớn trên 1. Số dịch chuyển trên 2 là 2,73, và trên 3 là 0,16. Các lần điều chỉnh cho thấy 33, 9 và 5. Căn quân phương của 60 giá trị $z$ là 1,87, không phải 1. 31 cặp mà độ bất định mới nhỏ hơn một phần ba độ bất định cũ cho 1,81. Vậy phần dư không đến từ các cặp có độ chính xác tương tự.

::: figure fig:sys-shifts {fig=f2-12-shifts width=1}
Các dịch chuyển $z$ của @eq:sys-shift cho tám hằng số giữa các lần điều chỉnh CODATA liên tiếp từ 1973 đến 2022, 60 giá trị lấy từ `codata-history`. Biểu đồ tần suất có các ô rộng 1. Đường cong là 60 lần mật độ của phân bố chuẩn tắc. Các dịch chuyển sẽ theo đường đó nếu mỗi độ bất định cũ là đúng và mỗi giá trị mới chính xác hơn nhiều. Phần giữa chứa ít dịch chuyển hơn đường cong, các ô có độ lớn từ 1 đến 2 chứa nhiều hơn, và năm dịch chuyển có độ lớn vượt quá 3. Hai dịch chuyển lớn nhất được ghi nhãn.
:::

60 dịch chuyển không phải là 60 phép thử độc lập. Một lần điều chỉnh dời $h$, $e$, $N_\mathrm{A}$ và $m_\mathrm{e}$ cùng nhau, vì chúng dựa trên cùng các thí nghiệm. Từ 1973 đến 1986 chúng dịch chuyển $-2{,}79$, $-2{,}58$, $+2{,}96$ và $-3{,}07$. Một sai số chung không mất đi khi lấy trung bình (@sec:cmb-correlated), và cũng không được tính là nhiều bằng chứng. Dù vậy, phần dư vẫn rõ ở các hằng số dịch chuyển riêng lẻ. $R_\infty$ dịch chuyển $-5{,}35$ từ 2014 đến 2018. Lần điều chỉnh đó đưa vào các phổ hiđrô mới. Nó cũng đưa vào kích thước của proton tìm từ hiđrô muon, vốn đã bị bỏ ra năm 2014 [@tiesinga2021, tr. 025010-54].

Đôi khi độ bất định mới lớn hơn độ bất định cũ. Điều này xảy ra ở 7 trong 60 cặp. Với $G$ từ 1986 đến 1998, độ bất định tăng 11,8 lần [@mohr2000]. Trong những năm đó, một giá trị $G$ của PTB, phòng thí nghiệm quốc gia của Đức, khác các giá trị khác khoảng 50 độ bất định chuẩn [@bailey2017, tr. 11]. Một độ bất định mới lớn hơn là sự thừa nhận rằng độ bất định cũ quá nhỏ. @sec:cmb-big-g đã tìm thấy cùng sự bất đồng đó trong các giá trị $G$ hiện đại.

## Các nhà vật lí đánh giá độ bất định của mình tốt đến đâu?

Henrion và Fischhoff đặt câu hỏi này năm 1986 [@henrion1986]. Với mỗi tập kết quả, họ đếm số lần một giá trị về sau, tốt hơn, rơi vào nửa giữa của phân bố đã nêu. Họ cũng đếm số lần nó rơi xa bên ngoài. Với một phân bố chuẩn có độ rộng đúng, một nửa các giá trị về sau rơi trong $\pm 0{,}67u$, và 2 phần trăm rơi ngoài $\pm 2{,}33u$. Với các giá trị khuyến nghị từ 1928 đến 1973, hai tỉ lệ đó là 22 phần trăm và 57 phần trăm. Tỉ số Birge của chúng, tỉ số giữa độ tản quan sát được và độ tản kì vọng (@sec:cmb-consistency), là 7,42 [@henrion1986, tr. 794]. Với tốc độ ánh sáng từ 1875 đến 1958, các tỉ lệ là 41 phần trăm và 11 phần trăm, với tỉ số Birge 1,42.

@fig:sys-light cho thấy các giá trị đó của tốc độ ánh sáng. Từ 1932 đến 1940, bốn kết quả nằm giữa 299 771 và 299 776 km/s, và Birge khuyến nghị 299 776 km/s năm 1941. Giá trị của ông thấp hơn giá trị hiện đại 16,5 km/s, tức 2,8 độ bất định chuẩn. Từ 1947 trở đi, các kết quả mới trung bình cao hơn giá trị của ông khoảng 16 km/s, gần giá trị hiện đại, và ở lại đó. Henrion và Fischhoff chỉ ra một cơ chế. Một giá trị khuyến nghị có thể khiến người làm thí nghiệm loại bỏ hoặc sửa những kết quả không khớp với nó. Franklin gọi sự tụ lại sau đó là hiệu ứng a dua [@henrion1986, tr. 796].

::: figure fig:sys-light {fig=f2-12-light width=1}
Các phép đo tốc độ ánh sáng từ 1874 đến 1958 trong `light-speed-history`, lấy từ bảng năm 1941 của Birge và bài tổng quan của Aslakson [@birge1941; @aslakson1964]. Chúng được vẽ thành hiệu so với giá trị chính xác, tính bằng km/s. Các sai số xác suất của Birge được đổi thành độ bất định chuẩn nhờ thừa số $1/0{,}6745$. Các độ bất định về sau được vẽ như đã in, vì phần lớn các nguồn không nêu loại của chúng. (a) Cả 32 giá trị; năm giá trị trước 1903 nằm trên không từ 60 đến 200 km/s. (b) Các giá trị từ 1920 trở đi. Bốn giá trị từ 1932 đến 1940 nằm dưới không từ 16 đến 22 km/s, với các thanh dừng lại bên dưới nó. Vòng tròn rỗng là giá trị khuyến nghị năm 1941 của Birge. Từ 1947 trở đi các giá trị nằm gần không.
:::

Bailey đã xem xét 41 000 phép đo của 3200 đại lượng [@bailey2017]. Với hai kết quả $x_i$ và $x_j$ của cùng một đại lượng, ông lập $z_{ij} = |x_i - x_j|/\sqrt{u_i^2 + u_j^2}$, chính là $\lvert \zeta \rvert$ của @sec:cmb-two-results. Với 320 phép đo của bảy hằng số, 14 phần trăm các cặp lệch nhau hơn 3, trong khi một phân bố chuẩn chỉ cho phép 0,27 phần trăm. Và 2,9 phần trăm lệch nhau hơn 10 [@bailey2017, tr. 5]. Các đuôi là đuôi nặng, giống đuôi của một phân bố $t$ Student với khoảng hai bậc tự do. Một hiệu ứng hệ thống chưa biết giải thích được chúng. Mỗi thí nghiệm có hiệu ứng riêng, với độ lớn mà bảng ngân sách của nó không nêu. Các kết quả tản theo những phân bố chuẩn có nhiều độ rộng khác nhau, khi gộp lại, sẽ có đuôi nặng.

::: check chk:sys-history
1. CODATA công bố $G = 6{,}674\,08(31) \times 10^{-11}$ năm 2014 và $6{,}674\,30(15) \times 10^{-11}$ năm 2018, tính bằng m³ kg⁻¹ s⁻². Tìm $z$.
2. Các giá trị $h$ và $e$ dịch chuyển gần như cùng một $z$ trong mọi lần điều chỉnh. Vì sao điều đó làm biểu đồ tần suất của @fig:sys-shifts trông chắc chắn hơn thực tế?
3. Một kết quả có sai số đuôi nặng, giống các hằng số của Bailey. Một sự bất đồng 4 độ bất định chuẩn có phải là lí do để nghi ngờ nó không?
:::
