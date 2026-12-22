---
title: Bài tập
source: content/F1-estimation-scaling-and-dimensional-analysis/01-fermi-problems/exercises.md
source_hash: "8c5fc8c0"
translator: agent:f1
reviewed_by: ""
---

## Một ước lượng đầu tiên và các thừa số của nó

::: exercise exr:fer-predict-check {level=1 kind=estimation}
Hãy nhìn ba con số mà bạn đã viết cho @fig:fer-predict. (a) Ước lượng của @ex:fer-tuners, 157, có nằm giữa hai cận của bạn không? Số đếm của BLS, 150, thì sao? (b) Giá trị đoán tốt nhất của bạn lệch khỏi 150 một hệ số bao nhiêu? (c) Giá trị đoán tốt nhất của bạn gần điểm giữa của hai cận trên trục logarit hơn, hay gần điểm giữa xét như những con số hơn?
:::

::: exercise exr:fer-hair-growth {level=1 kind=estimation}
Một sợi tóc trên đầu mọc dài thêm 0,3 đến 0,4 mm trong một ngày. Dùng ước lượng của @ex:fer-hairs để tìm tổng chiều dài tóc mà một đầu mọc thêm trong một ngày, tính bằng mét. Cho hệ số bất định, với độ trải của tốc độ mọc và độ trải của $N$ từ ví dụ.
:::

::: exercise exr:fer-crowd {level=1 kind=estimation}
Một quảng trường \qty{100}{m} nhân \qty{80}{m} kín người trong một buổi hòa nhạc. @fig:fer-exr-crowd cho thấy một hình nhìn từ trên xuống của một mẫu \qty{5}{m} nhân \qty{5}{m}. (a) Đếm số người trong mẫu và tìm số người trên mỗi mét vuông. (b) Ước lượng số người trong quảng trường. (c) Mẫu có thể không điển hình: gần sân khấu đám đông dày hơn, ở phía sau thưa hơn. Cho đáp số với hai cận 1 và 4 người trên mỗi mét vuông, và hệ số bất định của nó.
:::

::: figure fig:fer-exr-crowd {fig=f1-01-exr-crowd width=0.8}
(a) Quảng trường của @exr:fer-crowd, \qty{100}{m} nhân \qty{80}{m}, với sân khấu ở trên cùng và ô mẫu. (b) Mẫu \qty{5}{m} nhân \qty{5}{m} nhìn từ trên xuống, mỗi chấm là một cái đầu. Các vị trí là mô phỏng.
:::

::: exercise exr:fer-bad-tree {level=2 kind=derivation}
Một học sinh ước lượng số giáo viên trong một thành phố $10^{6}$ người bằng cây của @fig:fer-exr-bad-tree. (a) Kiểm tra đơn vị của mỗi ô, và tìm ô có đơn vị sai. (b) Vẽ lại cây với lỗi sai đã được sửa. (c) Với các cận trên hình, tìm số giáo viên và hệ số bất định của nó.
:::

::: figure fig:fer-exr-bad-tree {fig=f1-01-exr-bad-tree width=1}
Cây của một học sinh cho số giáo viên của một thành phố một triệu người, cho @exr:fer-bad-tree. Mỗi ô cho hai cận của một thừa số và đơn vị của nó. Một ô được nối với gốc theo cách sai.
:::

::: exercise exr:fer-fuel {level=2 kind=estimation}
Ước lượng lượng xăng mà ô tô của một nước $10^{8}$ người dùng trong một năm, bằng cây của @fig:fer-exr-fuel-tree. Dùng các cận sau: 0,3 đến 0,7 ô tô cho mỗi người, 8000 đến 20 000 km cho mỗi ô tô trong một năm, và 5 đến 10 lít cho mỗi 100 km. (a) Điền giá trị và đơn vị của mỗi ô. (b) Tìm đáp số và hệ số bất định của nó. (c) Bạn sẽ cải thiện lá nào trước?
:::

::: figure fig:fer-exr-fuel-tree {fig=f1-01-exr-fuel-tree width=0.8}
Một cây trống cho lượng xăng của ô tô của một nước, cho @exr:fer-fuel. Gốc là lượng xăng trong một năm. Ba lá là số ô tô cho mỗi người, quãng đường của một ô tô trong một năm và lượng xăng cho mỗi 100 km. Các chỗ cho giá trị và đơn vị để trống.
:::

::: exercise exr:fer-sea-drops {level=2 kind=estimation}
Fermi đã hỏi có bao nhiêu giọt nước trong biển. (a) Biển phủ khoảng 70 % bề mặt Trái Đất, $\qty{5.1e14}{m^2}$. Hãy đoán độ sâu trung bình của nó từ hai cận. (b) Đoán thể tích của một giọt từ ống nhỏ giọt từ hai cận. (c) Tìm số giọt nước, và hệ số bất định của nó.
:::

## Các cận và các độ trải

::: exercise exr:fer-log-axis {level=1 kind=computation}
@fig:fer-exr-log-axis cho thấy một trục logarit với bốn điểm. (a) Đọc giá trị của mỗi điểm. (b) Tìm điểm nằm chính giữa A và B trên trục, và điểm nằm chính giữa C và D. Đọc giá trị của chúng. (c) So chúng với trung bình nhân của các giá trị, và với trung bình cộng.
:::

::: figure fig:fer-exr-log-axis {fig=f1-01-exr-log-axis width=1}
Một trục logarit từ 1 đến 100 000, cho @exr:fer-log-axis, với các điểm A, B, C và D. Mỗi lũy thừa của mười có cùng một độ dài.
:::

::: exercise exr:fer-class-guesses {level=2 kind=data}
Trước khi đọc @sec:fer-first-estimate, 30 học sinh đoán số thợ lên dây đàn piano ở vùng Chicago. @fig:fer-exr-class-guesses cho thấy các giá trị đoán trên một trục logarit; chúng là mô phỏng. 15 giá trị đoán thấp nhất là 5, 10, 10, 20, 20, 30, 50, 50, 50, 80, 100, 100, 100, 100 và 150. 15 giá trị đoán cao nhất là 200, 200, 200, 300, 300, 500, 500, 1000, 1000, 1000, 2000, 5000, 10 000, 20 000 và 50 000. (a) Tìm trung bình cộng, trung vị và trung bình nhân của các giá trị đoán. (b) Giá trị nào trong ba giá trị là tóm tắt tốt nhất của lớp, và vì sao? (c) Có bao nhiêu giá trị đoán nằm trong khoảng 59 đến 414 của @ex:fer-tuner-spread?
:::

::: figure fig:fer-exr-class-guesses {fig=f1-01-exr-class-guesses width=0.8}
Các giá trị đoán của 30 học sinh cho số thợ lên dây đàn piano ở vùng Chicago, cho @exr:fer-class-guesses, dưới dạng một biểu đồ cột trên một trục logarit với một khoảng cho mỗi nửa lũy thừa của mười. Đường thẳng đánh dấu số đếm của BLS, 150. Các giá trị đoán là mô phỏng.
:::

::: exercise exr:fer-air-spread {level=1 kind=computation}
Tìm hệ số bất định của khối lượng không khí trong @ex:fer-air, từ hai cận của ba độ dài. Độ dài nào đóng góp nhiều nhất vào nó?
:::

::: exercise exr:fer-square-floor {level=2 kind=derivation}
Một học sinh đoán rằng cạnh của một căn phòng hình vuông dài 4 đến 6 m, và tìm diện tích sàn dưới dạng $L \times L$. (a) Tìm hệ số bất định của diện tích, với giá trị đoán của $L$ dùng hai lần. (b) Học sinh coi hai thừa số $L$ là độc lập. Điều đó cho hệ số bất định nào, và vì sao nó quá nhỏ? (c) Dùng @eq:fer-spread-cov để chỉ ra rằng, với một giá trị đoán dùng $p$ lần, độ trải là $p\,s$.
:::

::: exercise exr:fer-monte-carlo {level=3 kind=computation}
Viết một chương trình ngắn rút năm thừa số, mỗi thừa số có logarit phân bố chuẩn quanh không với độ trải $s = \ln 3$, và nhân chúng lại. (a) Tạo 10 000 tích. Tìm tỉ lệ các tích nằm trong phạm vi một hệ số $3^{\sqrt 5}$ quanh 1. (b) Làm lại với hai thừa số đầu bằng nhau trong mỗi lần rút, để chúng có chung sai số. Tìm hệ số chứa hai phần ba số tích, và so nó với @eq:fer-spread-cov. (c) Làm lại với thừa số thứ nhất ở tử số và cùng lần rút đó ở mẫu số. Điều gì xảy ra?
:::

## Kiểm tra

::: exercise exr:fer-tuner-ratios {level=2 kind=data}
Dùng bộ số liệu `bls-oews-tuners`. (a) Với mỗi vùng trong 11 vùng đô thị, tìm tỉ số giữa ước lượng, một thợ lên dây cho mỗi 60 000 người, và số đếm. (b) Tìm trung bình nhân của các tỉ số và độ lệch chuẩn của logarit của chúng. (c) Các sai số chuẩn tương đối của số đếm là 19 % đến 40 %. Số liệu có thể cho thấy các thành phố khác nhau về số thợ lên dây trên mỗi người không?
:::

::: exercise exr:fer-nyc-water {level=2 kind=data}
Dùng bộ số liệu `city-water`. (a) Tìm năm mà lượng nước dùng cho mỗi người thấp nhất, và lượng nước dùng tính bằng lít. (b) Lượng nước dùng cho mỗi người đã giảm một hệ số bao nhiêu từ 1979 đến 2024, và tổng lượng nước dùng đã giảm một hệ số bao nhiêu? (c) Dân số đã tăng trong thời gian đó. Thay đổi nào trong cây của @ex:fer-city-water có thể giải thích sự giảm của tổng lượng nước dùng khi có nhiều người hơn?
:::

## Bài thực hành

::: exercise exr:fer-meter-feet {level=1 kind=computation}
Một đồng hồ nước ở Hoa Kỳ đếm foot khối. Ở một nhà ba người, nó chỉ 2304,5 lúc 07:00 và 2318,9 lúc 07:00 ngày hôm sau. Một foot khối là \qty{28.3}{L}. Tìm lượng nước của nhà trong ngày, bằng lít, và lượng nước của mỗi người. Giá trị cho mỗi người có nằm trong hai cận 100 đến 300 lít của lá $u$ của @ex:fer-city-water không?
:::

::: exercise exr:fer-shower-jug {level=1 kind=computation}
Một nhà không có đồng hồ nước mà bạn đọc được. Bạn hứng một cái ca dưới vòi sen trong \qty{10}{s}. Ca cùng với nước có khối lượng \qty{1.45}{kg} trên cân nhà bếp, và ca rỗng \qty{0.25}{kg}. Mỗi người trong ba người của nhà tắm một lần 6 phút mỗi ngày. (a) Tìm lưu lượng của vòi sen bằng lít mỗi giây. (b) Tìm lượng nước của các lần tắm của nhà trong một ngày. (c) Mỗi người xả bồn cầu 5 lần một ngày, và một lần xả tốn \qty{6}{L}. Trong nhà này, các lần tắm hay bồn cầu dùng nhiều nước hơn?
:::

::: exercise exr:fer-water-week {level=2 kind=data}
Nhà của @lab:fer-water-day đọc đồng hồ lúc 07:00 thêm bảy buổi sáng nữa. Các số đọc, bằng mét khối, là 1308,276, 1308,902, 1309,581, 1310,150, 1310,874, 1311,462, 1312,303 và 1312,905. Các số đọc là mô phỏng. (a) Tìm lượng nước của mỗi ngày trong bảy ngày. (b) Tìm trung bình nhân của các ngày, lượng nước của mỗi người trong một ngày trung bình, và độ lệch chuẩn của logarit của các ngày. (c) Bài thực hành cho lá "một nhà trong một ngày" một hệ số bất định 1,5. Hệ số đó có đủ lớn cho các ngày của nhà này không? Một tuần của một nhà không kiểm tra được phần nào của lá đó?
:::
