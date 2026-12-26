---
title: "Thực hành: nước của một ngày"
source: content/F1-estimation-scaling-and-dimensional-analysis/01-fermi-problems/06-fer-water-lab.md
source_hash: "da3dbe77"
translator: agent:f1
reviewed_by: ""
---

Cây A của @ex:fer-city-water bắt đầu từ một lá: lượng nước $u$ mà một người dùng ở nhà trong một ngày, được đoán là 100 đến 300 lít. Bài thực hành này kiểm tra lá đó ở nhà bạn. Trước hết, bạn vẽ một cây cho lượng nước của nhà bạn trong một ngày và cho nó một hệ số bất định. Sau đó bạn đọc đồng hồ nước lúc đầu và lúc cuối một ngày. Số đọc kiểm tra cây, và số đọc của mỗi lá cho thấy giá trị đoán nào đã sai. Cuối cùng, bạn chuyển giá trị của nhà bạn lên cỡ một thành phố và so nó với bộ số liệu `city-water`.

## Cây trước

Việc dùng nước ở nhà dễ đếm nhất là bồn cầu. Một cây bắt đầu từ nó có ba lá: số lần xả của mỗi người trong một ngày, số lít của một lần xả, và tỉ phần nước của một nhà dành cho bồn cầu. Lượng nước của một người là
$$ u = \frac{\text{số lần xả trong ngày} \times \text{số lít mỗi lần xả}}{\text{tỉ phần của bồn cầu}} . $$
Trước mọi số đọc, các giá trị đoán cho một nhà bốn người như sau. Mỗi người xả 4 đến 8 lần một ngày. Một lần xả tốn 6 đến 12 lít: một bồn cầu hiện đại tốn 6 lít hoặc ít hơn, và một bồn cầu cũ tốn nhiều hơn. Bồn cầu chiếm 0,20 đến 0,35 lượng nước của một nhà. Trung bình nhân của các cận là 5,66 lần xả, 8,49 lít và 0,265, nên
$$ u = \frac{5.66 \times \qty{8.49}{L}}{0.265} = \qty{181}{L} , \qquad V = 4 u = \qty{726}{L} . $$
Ở đây $V$ là lượng nước của cả nhà trong một ngày. Các giá trị trong mục này được làm tròn khi in; mỗi bước dùng các giá trị chưa làm tròn.

Số người đã biết, nên nó không thêm độ trải. Ba giá trị đoán có độ trải $\tfrac12 \ln 2 = 0.347$, $\tfrac12 \ln 2 = 0.347$ và $\tfrac12 \ln 1.75 = 0.280$. Chúng đến từ những điều khác nhau mà bạn biết: thói quen của bạn, tuổi của bồn cầu và một giá trị đoán về cách một nhà dùng nước. Tạm coi chúng là độc lập. Theo @eq:fer-spread-sum, $s_N = 0.564$, và hệ số bất định là $f_N = 1.76$. Cây nói rằng nhà dùng từ 413 đến 1276 lít trong một ngày, với tỉ lệ cược hai ăn một (@fig:fer-lab-tree).

::: figure fig:fer-lab-tree {fig=f1-01-lab-tree width=1}
Cây của @lab:fer-water-day cho một nhà bốn người, lập trước mọi số đọc. Lượng nước của cả nhà trong một ngày bằng bốn lần lượng nước của một người. Lượng nước của một người bằng lượng nước của bồn cầu chia cho tỉ phần của bồn cầu. Mỗi lá có hai cận và trung bình nhân của chúng. Gốc, màu nhấn, có khoảng ứng với hệ số bất định 1,76.
:::

## Đồng hồ nước

Phần lớn các nhà có một đồng hồ nước, trong một tủ, dưới bồn rửa, dưới tầng hầm hoặc trong một hộp dưới đất gần đường. Đồng hồ trong @fig:fer-lab-setup thuộc một loại phổ biến. Các chữ số đen đếm mét khối, các chữ số đỏ đếm lít, và một mặt số nhỏ đếm phần mười lít. Một số đồng hồ ở Hoa Kỳ đếm foot khối hoặc galông Mỹ. Một foot khối là \qty{28.3}{L}, và một galông Mỹ là \qty{3.785}{L}.

::: figure fig:fer-lab-setup {fig=f1-01-lab-setup width=1}
Dụng cụ của @lab:fer-water-day. (a) Mặt của một đồng hồ nước, hình vẽ. Các chữ số đen đếm mét khối, các chữ số đỏ đếm lít, và mặt số nhỏ đếm phần mười lít. Đồng hồ này chỉ 1307 mét khối, 642 lít và 0,4 lít. (b) Phép kiểm tra đồng hồ. Một cái nồi trên cân nhà bếp dưới vòi nước nhà bếp. Đồng hồ phải chạy một lít cho mỗi kilôgam nước.
:::

::: lab lab:fer-water-day (Nước của một ngày) {kind=home kit=kitchen}
*Mục tiêu.* Ước lượng lượng nước mà nhà bạn dùng trong một ngày bằng một cây và hệ số bất định của nó. Đo lượng đó bằng đồng hồ nước, và đo từng lá của cây. Sau đó chuyển giá trị lên cỡ một thành phố và so nó với `city-water`.

*Dụng cụ.* Đồng hồ nước của nhà. Một cân nhà bếp và một cái nồi chứa được ít nhất 2 lít. Một tờ giấy cạnh bồn cầu để gạch đếm số lần xả. Một cái đồng hồ. Nếu không có đồng hồ nước mà bạn đọc được: một cái ca và một đồng hồ bấm giờ.

*Các bước.*

1. Trước khi đọc đồng hồ nước, vẽ cây của @fig:fer-lab-tree với các cận của riêng bạn và số người của nhà bạn. Ghi lại $V$ và khoảng của nó. Làm việc này trước, để các số đọc không thể làm thay đổi các giá trị đoán của bạn.
2. Tìm đồng hồ nước và học cách đọc nó (@fig:fer-lab-setup a). Ghi mỗi số đọc bằng lít, chính xác đến một lít.
3. Kiểm tra đồng hồ bằng cân (@fig:fer-lab-setup b). Đặt nồi lên cân và chỉnh cân về không. Đọc mặt số nhỏ, cho 2 kg nước từ vòi nhà bếp chảy vào nồi, và đọc lại mặt số. Một kilôgam nước là một lít, nên đồng hồ phải chạy \qty{2.0}{L}, chính xác đến vạch cuối cùng của nó là \qty{0.1}{L}.
4. Kiểm tra rò rỉ. Khi trong nhà không dùng nước, theo dõi mặt số nhỏ trong 10 phút. Nếu nó quay, hãy tìm chỗ rò, như một bồn cầu chảy liên tục hoặc một vòi nhỏ giọt, hoặc đo tốc độ rò và trừ đi.
5. Đọc đồng hồ lúc bắt đầu một ngày bình thường, ở mỗi bữa ăn, lúc đi ngủ và sáng hôm sau vào cùng giờ. Mỗi lần, ghi giờ và số đọc.
6. Mỗi người gạch một vạch trên tờ giấy cho mỗi lần xả.
7. Đo một lần xả. Đọc các chữ số đỏ và mặt số nhỏ trước một lần xả, và đọc lại khi két nước đã đầy. Mặt số nhỏ quay hơn một vòng trong một lần xả, nên các chữ số đỏ cho số lít tròn.
8. Nếu không có đồng hồ nước, dùng cái ca. Hứng nước ở vòi sen và ở vòi nhà bếp trong \qty{10}{s} mỗi chỗ, cân ca, và tìm mỗi lưu lượng bằng lít mỗi giây. Bấm giờ mỗi lần tắm và mỗi lần dùng vòi. Lấy số lít của một lần xả từ nhãn của bồn cầu, và số lít của máy giặt và máy rửa bát từ sách hướng dẫn của chúng. Cộng các phần lại. Cách này bỏ sót một số việc dùng nhỏ, nên tổng của nó hơi nhỏ.

::: safety
Một đồng hồ nước trong hộp dưới đất có nắp nặng. Hãy nhấc nắp cùng một người thứ hai và giữ ngón tay khỏi phía dưới nắp. Tìm côn trùng và nhện trước khi bạn cho tay vào hộp. Đừng vặn các van cạnh đồng hồ. Lau nước trên sàn ngay, để không ai bị trượt ngã.
:::
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc của mục này là số đọc mô phỏng, không phải số đo. Chúng là các số đọc mà một nhà bốn người có bồn cầu hiện đại có thể cho trong một ngày bình thường. Hãy đọc đồng hồ của chính bạn và dùng các con số của bạn.

Phép kiểm tra đồng hồ cho \qty{2.0}{L} trên mặt số với \qty{2.03}{kg} nước, khớp đến vạch cuối cùng của mặt số. Mặt số nhỏ không chạy trong 10 phút khi không dùng nước, nên nhà không có chỗ rò nào mà đồng hồ thấy được. Các số đọc của ngày như sau:

| Giờ | Số đọc (m³) | Nước từ lần đọc trước (L) |
| --- | --- | --- |
| 07:00 | 1307,642 | |
| 09:00 | 1307,852 | 210 |
| 12:00 | 1307,882 | 30 |
| 14:00 | 1307,934 | 52 |
| 18:00 | 1307,975 | 41 |
| 21:00 | 1308,161 | 186 |
| 23:00 | 1308,259 | 98 |
| 07:00, ngày hôm sau | 1308,276 | 17 |

Nhà đã dùng $V = 1308.276 - 1307.642 = \qty{0.634}{m^3}$, tức 634 lít, trong ngày. Phần lớn lượng đó dùng vào hai lúc trong ngày: các lần tắm buổi sáng, và việc nấu ăn, máy rửa bát và các lần tắm buổi tối (@fig:fer-lab-day).

::: figure fig:fer-lab-day {fig=f1-01-lab-day width=1}
Số đọc mô phỏng của @lab:fer-water-day: lượng nước mà một nhà bốn người đã dùng từ 07:00, theo giờ trong ngày. Các chấm là tám số đọc của đồng hồ, và đường nối chúng. Ở đầu bên phải, thanh tô màu là khoảng của cây, 413 đến 1276 lít, và đường nét đứt là giá trị của cây, 726 lít. Các số đọc là mô phỏng.
:::

*Cả cây.* Tỉ số của số đọc với cây là $634/726 = 0.874$. Tỉ số đó nằm trong hệ số bất định 1,76, nên ước lượng đạt. Trên thang logarit, độ trượt là $\ln 0.874 = -0.135$, một phần tư độ trải $s_N = 0.564$.

*Từng lá.* Tờ giấy gạch đếm có 20 lần xả, 5 lần cho mỗi người. Một lần xả làm mặt số chạy \qty{6.4}{L}. Vậy bồn cầu đã dùng $20 \times \qty{6.4}{L} = \qty{128}{L}$, một tỉ phần $128/634 = 0.202$ lượng nước của ngày. Bảng so mỗi lá với số đọc của nó.

| Lá | Cây | Số đọc | Số đọc / cây |
| --- | --- | --- | --- |
| số lần xả của mỗi người trong một ngày | 5,66 | 5,0 | 0,88 |
| số lít mỗi lần xả | 8,49 | 6,4 | 0,75 |
| tỉ phần của bồn cầu | 0,265 | 0,202 | 0,76 |
| nước của cả nhà trong một ngày (L) | 726 | 634 | 0,87 |

Hai lá trượt khoảng 25 %, nhiều hơn cả cây. Các độ trượt của chúng bù trừ nhau, vì số lít mỗi lần xả ở tử số còn tỉ phần của bồn cầu ở mẫu số. Đó không phải là may mắn. Hai giá trị đoán có chung một nguyên nhân: một bồn cầu tốn ít nước hơn cho mỗi lần xả cũng chiếm một tỉ phần nhỏ hơn trong lượng nước của nhà. Vậy sai số của chúng có tương quan dương, $\rho_{ij} > 0$.

Một thừa số ở mẫu số đi vào @eq:fer-log-sum với dấu trừ, nên số hạng hiệp phương sai của nó trong @eq:fer-spread-cov đổi dấu. Lấy $\rho_{ij} = 0.5$ làm một giá trị đoán cho độ lớn của mối liên hệ. Khi đó
$$ s_N^2 = 0.347^2 + 0.347^2 + 0.280^2 - 2 \times 0.5 \times 0.347 \times 0.280 = 0.222 , $$
nên $s_N = 0.471$ và $f_N = 1.60$. Cây có mối liên hệ ít bất định hơn cây không có nó: khoảng của nó là 453 đến 1162 lít. Số đọc 634 lít nằm trong cả hai khoảng.

## Từ nhà lên thành phố

Nhà đã dùng $634/4 = \qty{158.5}{L}$ cho mỗi người. Cây A đoán lá $u$ là 100 đến 300 lít, với trung bình nhân 173 lít, và số đọc nằm trong khoảng đó. Đặt số đọc vào cây A thay cho giá trị đoán, và giữ tỉ số giữa thành phố và các hộ của nó, $r = 2.12$ (1,5 đến 3). Khi đó thành phố dùng
$$ u r = \qty{158.5}{L} \times 2.12 = \qty{336}{L} $$
cho mỗi người trong một ngày, tức $\qty{3.4e5}{m^3}$ cho một thành phố một triệu người.

Số đọc không làm cho $u$ chính xác với một thành phố. Một nhà trong một ngày không phải là nhà trung bình của thành phố trong một ngày trung bình. Cho lá đó một hệ số bất định 1,5, một giá trị đoán, và giữ hệ số $\sqrt{2} = 1.41$ của $r$. Theo @eq:fer-spread-sum, $s = \sqrt{(\ln 1.5)^2 + (\tfrac12 \ln 2)^2} = 0.533$, và hệ số bất định là 1,70. Khoảng là 197 đến 573 lít cho mỗi người.

New York đã dùng 447 lít cho mỗi người trong một ngày năm 2024 [@nycdep2025], một tỉ số 1,33 so với ước lượng. Tỉ số đó nằm trong hệ số 1,70, nên ước lượng đạt. Như @sec:fer-checking nói, đừng suy diễn thêm từ đó. Giá trị năm 1979, 806 lít, nằm ngoài khoảng: một cây với các lá của một nhà ngày nay không hợp với thành phố năm 1979.

*Bài thực hành cho thấy gì.* Cây, lập trước mọi số đọc, cao hơn số đọc của đồng hồ 14 %, nằm trong hệ số bất định của nó với khoảng cách rộng. Số đọc của các lá cho thấy hai giá trị đoán mỗi cái lớn hơn khoảng 25 %. Sai số của chúng bù trừ nhau vì chúng có chung một nguyên nhân, loại bồn cầu. Một phép kiểm tra cả ước lượng cũng kiểm tra từng lá, và các lá cho bạn biết lần sau cần đoán tốt hơn điều gì. Một ngày là một mẫu nhỏ: @exr:fer-water-week yêu cầu một tuần.
