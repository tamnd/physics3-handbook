---
title: Định luật Kleiber
source: content/F1-estimation-scaling-and-dimensional-analysis/08-biological-scaling/02-bio-kleiber.md
source_hash: "8a4a631d"
translator: agent:f1
reviewed_by: ""
---

Con vật máu nóng dù nằm yên vẫn tiêu năng lượng. Tim nó đập, nó thở, các tế bào của nó giữ muối và protein ở đúng trật tự. Gần như toàn bộ năng lượng ấy rốt cuộc thành nhiệt. Công suất của công việc này phụ thuộc vào kích thước con vật như thế nào? Câu trả lời đầu tiên đến vào những năm 1880, và nó đến từ bề mặt.

## Định luật bề mặt

Để so sánh các con vật, các nhà sinh lí học đo **tốc độ trao đổi chất**: công suất mà con vật tiêu năng lượng, tính bằng oát. Tốc độ cơ bản được đo lúc nghỉ, sau khi nhịn ăn, trong không khí đủ ấm để con vật không phải tạo thêm nhiệt giữ ấm. Mọi tốc độ trong chương này là tốc độ cơ bản hoặc gần với nó.

Năm 1883 Max Rubner đo những con chó đang nhịn ăn, nặng từ 3 kg đến 31 kg [@kleiber1947]. Mỗi kilôgam chó nhỏ tạo nhiều nhiệt hơn mỗi kilôgam chó lớn. Nhưng mỗi mét vuông da thì tạo ra gần như cùng một nhiệt lượng ở mọi con. Rubner đưa ra quy tắc 1000 kcal cho mỗi mét vuông mỗi ngày. Một kilôcalo là 4184 J, nên quy tắc ấy là 48 W cho mỗi mét vuông.

Bảng của Voit năm 1901 dường như mở rộng quy tắc từ chó ra mọi động vật máu nóng. Ngựa, người, chó và gà mái đều tạo gần 1000 kcal cho mỗi mét vuông mỗi ngày (@fig:bio-voit). Lí do có vẻ hiển nhiên. Cơ thể ấm mất nhiệt qua da, nên phải tạo nhiệt tỉ lệ với bề mặt. Với các con vật cùng hình dạng thì bề mặt tăng theo $m^{2/3}$, nên công suất cũng phải vậy.

::: figure fig:bio-voit {fig=f1-08-voit width=0.8}
Nhiệt lúc nghỉ trên mỗi mét vuông da mỗi ngày, theo khối lượng. Các chấm đen là giá trị của Voit năm 1901; giá trị của ngựa là một cận dưới. Các chấm rỗng là các giá trị muộn hơn lấy từ bài tổng quan năm 1947 của Kleiber. Đường đứt nét là quy tắc của Rubner.
:::

Nhưng bề mặt của con vật rất khó đo. Chân, tai và các nếp da làm nó lớn hơn bề mặt của một vật trơn. Các nhà sinh lí học dùng công thức Meeh năm 1879, $A = K m^{2/3}$, với mỗi loại động vật một hằng số $K$ [@kleiber1947]. Chọn $K$ khác đi thì nhiệt trên mỗi mét vuông cũng đổi theo. Các giá trị muộn hơn và cẩn thận hơn trên @fig:bio-voit không còn là hằng số: chúng tăng theo khối lượng.

## Bảng của Kleiber

Năm 1932 Max Kleiber, ở Đại học California, quay lại với các công suất đo được [@kleiber1932]. Ông lấy 13 nhóm động vật từ các nghiên cứu cẩn thận, từ chim gáy 0,15 kg đến bò đực thiến 679 kg. Ý ông là bỏ bề mặt đi và tìm xem dữ liệu theo lũy thừa nào của khối lượng. Bộ dữ liệu `kleiber-1932` chứa bảng của ông, còn @fig:bio-kleiber vẽ nó.

::: figure fig:bio-kleiber {fig=f1-08-kleiber width=1}
13 nhóm của Kleiber trên các trục logarit, thú là chấm đen và chim là chấm rỗng. Đường màu nhấn là đường khớp bình phương tối thiểu. Đường đứt nét là đường tốt nhất có độ dốc 2/3. Phía dưới: phần dư của đường khớp (chấm) và của đường độ dốc 2/3 (dấu chéo).
:::

Trên các trục logarit, 13 nhóm nằm trên một đường thẳng. Độ dốc của nó, theo phép khớp ở @sec:bio-kleiber-lab, là $0.738 \pm 0.007$. Đường tốt nhất có độ dốc 2/3 thì lệch một cách có quy luật. Nó quá cao ở các con vật nhỏ và quá thấp ở các con vật lớn. Công suất tăng nhanh hơn bề mặt. Kleiber chia nhiệt của mỗi nhóm cho $m^{3/4}$. Ông thấy mọi nhóm cho gần như cùng một giá trị, 71,8 kcal mỗi ngày, với độ tản mát 8 % [@kleiber1932].

::: law law:bio-kleiber (Định luật Kleiber) {evidence=lab:bio-kleiber-fit lean="none: an empirical law fitted to data"}
Tốc độ trao đổi chất cơ bản của thú hay chim trưởng thành xấp xỉ tỉ lệ với lũy thừa 3/4 của khối lượng. Kleiber tìm ra nó với khối lượng từ 0,15 kg đến 679 kg.
:::

Với hằng số lấy từ bảng của Kleiber, và khối lượng $m$ tính bằng kilôgam, định luật là
$$ P = C m^{3/4} , \qquad C = \qty{3.48}{W} . $$ {#eq:bio-kleiber}
Đây là **định luật Kleiber**. Nó là một phép khớp dữ liệu, không phải kết quả của lí thuyết. Nó đúng cho động vật trưởng thành lúc nghỉ, khi so giữa các loài, và chỉ đúng tính trung bình.

::: example ex:bio-person (Công suất của một người lúc nghỉ)
Tìm công suất cơ bản của một người nặng 70 kg theo @eq:bio-kleiber. So sánh với giá trị của loài người trong bộ dữ liệu `mammal-bmr`, 82,8 W ở 70 kg.

*Định luật.* $P = 3.475 \times 70^{3/4} = \qty{84.1}{W}$, với hằng số chưa làm tròn của bảng Kleiber.

*Ý nghĩa.* Định luật năm 1932 trúng giá trị của người trong vòng 2 %. Sự khớp này có phần may mắn. Phần tiếp theo cho thấy một loài có thể nằm trên hay dưới đường của phép khớp hiện đại tới 40 %.
:::

## Một bảng hiện đại

Kleiber có 13 nhóm, mà chỉ 10 nhóm là thú. Bộ dữ liệu `mammal-bmr` chứa 422 loài thú lấy từ cơ sở dữ liệu AnAge năm 2023 [@demagalhaes2024]. Chúng trải từ chuột chù 2,4 g đến voi 3,7 t, một khoảng khối lượng rộng hơn một triệu lần. @fig:bio-compilation vẽ chúng.

::: figure fig:bio-compilation {fig=f1-08-compilation width=1}
422 loài thú của `mammal-bmr` trên các trục logarit. Đường màu nhấn là đường thẳng khớp, còn đường cong đứt nét là parabol khớp theo các logarit. Phía dưới: phần dư của đường thẳng. Các chấm đen có thanh sai số là phần dư trung bình trong mỗi thập phân khối lượng.
:::

Khớp đường thẳng cho số mũ $0.709 \pm 0.008$, thấp hơn giá trị của Kleiber. Phần dư có độ lệch chuẩn 0,19 trong $\log_{10} P$. Vậy một loài thường nằm trên hay dưới đường cỡ 1,5 lần. Người ở @ex:bio-person là một ví dụ: đường thẳng cho 58 W ở 70 kg, còn giá trị của người cao hơn 43 %.

Vậy số mũ là 2/3 hay 3/4? @fig:bio-exponents cho câu trả lời của một số nghiên cứu. 422 loài thú của AnAge khớp với các nghiên cứu lớn hơn, gồm từ 391 đến 636 loài [@dodds2001; @savage2004; @kolokotrones2010]. White và Seymour tìm được 0,69 với 619 loài, mà khoảng tin cậy của họ loại cả 2/3 lẫn 3/4 [@white2003]. Trên chính dữ liệu của Kleiber họ tìm được 0,737, gần với phép khớp của chúng ta.

::: figure fig:bio-exponents {fig=f1-08-exponents width=1}
Số mũ của tốc độ trao đổi chất cơ bản ở thú trong sáu phép khớp, mỗi phép kèm khoảng tin cậy 95 %. Hàng đầu và hàng cuối là các phép khớp của chương này. Các đường đứt nét đánh dấu 2/3 và 3/4.
:::

## Đường thẳng bị cong

Vì sao câu trả lời lại tùy nghiên cứu? Hãy nhìn lại khung dưới của @fig:bio-compilation. Các phần dư trung bình không nằm ngang. Chúng dương ở các con vật nhỏ nhất và lớn nhất, còn âm ở khoảng giữa. Các điểm không nằm trên đường thẳng mà trên một đường cong uốn lên.

Một parabol theo các logarit kiểm tra điều này:
$$ \log_{10} P = c_0 + c_1 \log_{10} m + c_2 (\log_{10} m)^{2} , $$ {#eq:bio-parabola}
với $P$ tính bằng oát và $m$ bằng kilôgam. Phép khớp cho $c_2 = 0.036 \pm 0.005$, lớn hơn không hơn sáu độ bất định chuẩn. Kolokotrones và các đồng nghiệp tìm được $0.032 \pm 0.005$ với 636 loài [@kolokotrones2010]. Độ dốc của parabol là số mũ cục bộ, $c_1 + 2 c_2 \log_{10} m$. Nó đi từ khoảng 0,53 ở chuột chù 3 g đến khoảng 0,97 ở voi 3 t.

Thế nên "số mũ" của thú tùy vào những khối lượng có trong dữ liệu. 357 loài của Heusner dưới 10 kg cho 0,668, gần 2/3 [@dodds2001]. Bảng của Kleiber có ít con vật nhỏ và nhiều con vật lớn, nên cho 0,74. Không con số nào sai cả. Mỗi số mô tả khoảng khối lượng của riêng nó.

::: example ex:bio-whale (Cá voi xanh dùng bao nhiêu công suất?)
AnAge cho cá voi xanh khối lượng 136 t. Không ai đặt được cá voi vào buồng đo để đo tốc độ cơ bản của nó. Hãy ước lượng tốc độ ấy từ các định luật của mục này.

*Định luật Kleiber.* $P = 3.475 \times 136\,000^{3/4} = \qty{24.6}{kW}$.

*Đường thẳng khớp với `mammal-bmr`.* $P = \qty{12.4}{kW}$.

*Parabol của @eq:bio-parabola.* $P = \qty{112}{kW}$.

*Ý nghĩa.* Gần 1 kg, ba định luật lệch nhau chưa đến 1,4 lần, nhưng ở đây chúng lệch nhau 9 lần. Cá voi nặng gấp 37 lần con vật nặng nhất trong bảng. Định luật khớp từ dữ liệu nói được rất ít ở xa ngoài dữ liệu, mà độ cong còn làm việc này tệ hơn.
:::

::: check chk:bio-kleiber
1. Theo @eq:bio-kleiber, một con bò đực thiến 600 kg dùng công suất gấp bao nhiêu lần một con cừu 50 kg?
2. Hai loài nặng 4 kg dùng 12 W và 15 W lúc nghỉ. Điều này có mâu thuẫn với định luật Kleiber không?
3. Vì sao số mũ của các loài thú dưới 10 kg khác với số mũ từ bảng của Kleiber?
:::
