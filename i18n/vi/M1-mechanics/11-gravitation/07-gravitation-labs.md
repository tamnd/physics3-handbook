---
title: "Thí nghiệm: g từ một con lắc điện thoại, và số liệu của Cavendish"
source: content/M1-mechanics/11-gravitation/07-gravitation-labs.md
source_hash: "801b4bc8"
translator: agent:m1ch11
reviewed_by: ""
---

Trong chương này có hai con số mà bạn có thể tự tìm ra, $g$ và $G$. Bài thứ nhất là một thí nghiệm ở nhà: bạn treo điện thoại của mình làm quả nặng của một con lắc và tìm $g$ tại chỗ với độ chính xác khoảng 0,2 phần trăm. Sau đó bạn so sánh nó với trọng lực chuẩn của @eq:normal-gravity tại nơi bạn ở. Bài thứ hai là một thí nghiệm với số liệu: bạn lấy 29 phép đo của Cavendish, tìm khối lượng riêng của Trái Đất cùng độ bất định của nó, và từ đó tìm hằng số hấp dẫn.

::: lab lab:phone-pendulum-g (g từ một con lắc điện thoại) {kind=home kit=phone}
*Mục tiêu.* Đo chu kì của một con lắc có quả nặng là điện thoại của bạn, ở năm chiều dài. Từ hệ số góc của một đường thẳng khớp với số liệu, tìm $g$ tại chỗ với độ bất định chuẩn khoảng 0,2 phần trăm. So sánh nó với @eq:normal-gravity cho vĩ độ và độ cao của bạn.

*Dụng cụ.* Một điện thoại có ốp lưng, cài ứng dụng miễn phí phyphox [@staacks2018]. Hai sợi dây dài khoảng \qty{1.3}{m} không co giãn, như dây diều hay dây câu cá. Băng dính chắc. Một thước dây. Một giá đỡ nằm ngang cố định, như một cán chổi gác ngang trên lưng hai chiếc ghế nặng, hay thanh ngang trên của một khung cửa. Một cái gối hay một chiếc chăn gấp lại.

::: safety
Lắp ốp lưng cho điện thoại trước khi bắt đầu. Treo điện thoại cách một mặt sàn mềm không quá \qty{1}{m}, và đặt gối hay chăn bên dưới nó. Cố định giá đỡ để nó không thể đổ hay lăn: dán chặt cán chổi vào ghế bằng băng dính, hoặc dùng một khung cửa. Kiểm tra từng nút buộc và từng miếng băng dính trước mỗi lần đo. Giữ cho biên độ dao động nhỏ, như phần phương pháp yêu cầu, và đứng tránh xa đường đi của điện thoại.
:::

*Bố trí.* Buộc hai sợi dây vào giá đỡ tại hai điểm cách nhau khoảng \qty{30}{cm}. Dán đầu dưới của chúng vào hai góc trên của ốp lưng, sao cho điện thoại treo thẳng đứng ngay dưới điểm giữa của hai điểm buộc. Hai sợi dây tạo thành hình chữ V, như trên @fig:pendulum-lab. Điện thoại chỉ có thể dao động theo phương vuông góc với mặt phẳng của chữ V, và nó không thể xoay. Chiều dài $L$ của con lắc là khoảng cách thẳng đứng từ đường nối hai điểm buộc đến tâm điện thoại. Đo nó bằng thước dây với sai số \qty{2}{mm}. Tìm tâm của điện thoại bằng cách đặt nó thăng bằng trên một cây bút chì.

::: figure fig:pendulum-lab {fig=m1-11-pendulum-lab width=1}
(a) Cách bố trí: hai sợi dây hình chữ V giữ điện thoại bên dưới một giá đỡ cố định, phía trên một cái gối. Điện thoại dao động theo phương vuông góc với trang giấy; $L$ là khoảng cách theo phương thẳng đứng từ đường thẳng của giá đỡ đến tâm điện thoại. (b) Đồ thị dùng để phân tích: $T^2L$ theo $L^2$ là một đường thẳng có hệ số góc $4\pi^2/g$, và hệ số tự do của nó cho kích thước của điện thoại. Các điểm được mô phỏng, tính với $g = \qty{9.80}{m/s^2}$ và bán kính quán tính \qty{4.5}{cm}; chúng không phải là số đo.
:::

*Phương pháp.* (1) Mở cảm biến con quay hồi chuyển trong phyphox, hoặc thí nghiệm "Pendulum" của ứng dụng, và bắt đầu ghi. (2) Kéo điện thoại lệch sang một bên khoảng \qty{5}{cm}, theo phương vuông góc với mặt phẳng của chữ V, rồi buông ra. Đó là biên độ khoảng $5^\circ$ với $L = \qty{0.6}{m}$. (3) Ghi ít nhất 20 dao động toàn phần. Ở mỗi đầu của một dao động, tốc độ quay của điện thoại bằng không và đổi dấu. Vì thế khoảng thời gian giữa lần qua không đầu tiên và lần qua không cuối cùng cùng loại, chia cho số dao động, là chu kì $T$. @fig:phone-gyro-record cho thấy một bản ghi như vậy. (4) Lặp lại với năm chiều dài từ khoảng \qty{0.40}{m} đến \qty{1.00}{m}: rút ngắn hai sợi dây một đoạn như nhau, và đo lại $L$ mỗi lần. (5) Ở một chiều dài, lặp lại với các biên độ khoảng $5^\circ$, $10^\circ$ và $20^\circ$.

::: figure fig:phone-gyro-record {fig=m1-11-phone-gyro-record width=1 alt="Một bản ghi mô phỏng, không phải một phép đo. Đồ thị tốc độ quay của điện thoại, tính bằng radian trên giây, theo thời gian tính bằng giây, từ 0 đến 40. Sau khi thả ở giây thứ 4, nó dao động giữa cộng và trừ 0,35. Các chấm đánh dấu cứ hai điểm không thì một. Một mũi tên hai đầu từ điểm không được đánh dấu đầu tiên đến điểm cuối cùng trải qua 20 chu kì, 31,18 giây, nên T bằng 1,559 giây."}
Một bản ghi mô phỏng của con quay hồi chuyển cho các bước (2) và (3), tính với $L = \qty{0.6}{m}$, biên độ $5^\circ$, $g = \qty{9.80}{m/s^2}$ và $r_\text{g} = \qty{4.5}{cm}$; đây không phải là số đo. Tốc độ quay $\omega$ qua giá trị không ở mỗi đầu của một dao động. Các chấm đánh dấu các lần qua không cùng một loại, nơi $\omega$ đổi từ dương sang âm. Khoảng thời gian từ chấm đầu tiên đến chấm cuối cùng là $20T = \qty{31.18}{s}$, nên $T = \qty{1.559}{s}$.
:::

*Phân tích.* Điện thoại của bạn không phải là một chất điểm. Nó dao động như một con lắc vật lí với chu kì $T = 2\pi\sqrt{(L^2 + r_\text{g}^2)/(gL)}$, trong đó $r_\text{g}$ là bán kính quán tính của nó đối với tâm. Với một điện thoại dài \qty{15}{cm}, $r_\text{g}$ vào khoảng \qty{4.5}{cm}, và công thức đơn giản $T = 2\pi\sqrt{L/g}$ sẽ cho $g$ sai một lượng $r_\text{g}^2/L^2$, gần 1 phần trăm ở $L = \qty{0.5}{m}$. Bình phương công thức rồi nhân với $L$:
$$ T^2 L = \frac{4\pi^2}{g}\,L^2 + \frac{4\pi^2 r_\text{g}^2}{g} . $$ {#eq:phone-pendulum-line}
Vậy hãy vẽ đồ thị $T^2L$ theo $L^2$, như trên @fig:pendulum-lab. Khớp một đường thẳng theo phương pháp bình phương tối thiểu (tập F2 trình bày phương pháp này). Khi đó $g = 4\pi^2/b$, với $b$ là hệ số góc, và độ bất định tương đối của $g$ bằng độ bất định tương đối của $b$. Vẽ đồ thị các phần dư, tức số liệu trừ đường thẳng: chúng phải phân tán quanh giá trị không và không có quy luật nào. Hệ số tự do cho $r_\text{g}$, một phép kiểm tra phương pháp. Một lần đo tốt cho $b$ với độ chính xác khoảng 0,2 phần trăm. Chu kì lấy từ 20 dao động nên chính xác hơn thế nhiều. Vì vậy độ bất định của $L$ quyết định độ bất định của kết quả.

*So sánh.* Tìm vĩ độ và độ cao của bạn trên bản đồ hoặc bằng GPS của điện thoại. Tính trọng lực chuẩn từ @eq:normal-gravity và trừ đi \qty{3.086e-6}{m/s^2} cho mỗi mét độ cao. Hiệu số với $g$ của bạn phải nhỏ hơn hai lần độ bất định của bạn. Các lần đo với biên độ khác nhau ở bước (5) kiểm tra một nguồn sai số. Với một dao động có biên độ $\theta_0$ tính bằng radian, chu kì tăng khoảng $\theta_0^2/16$, tức 0,05 phần trăm ở $5^\circ$ và 0,8 phần trăm ở $20^\circ$. Giá trị $g$ tìm từ chu kì khi đó nhỏ hơn một lượng gấp đôi. Nếu kết quả của bạn quá nhỏ, hãy tìm một sợi dây bị giãn, một giá đỡ bị xê dịch, hoặc một biên độ quá lớn. Kết quả của bạn có phân biệt được vĩ độ nơi bạn ở với vĩ độ của một thành phố cách \qty{1000}{km} về phía bắc không?
:::

::: lab lab:cavendish (Khối lượng riêng của Trái Đất từ số liệu của Cavendish) {kind=data data=cavendish-1798}
*Mục tiêu.* Từ 29 phép đo của Cavendish, tìm khối lượng riêng trung bình của Trái Đất cùng độ bất định chuẩn của nó, và giá trị của $G$ suy ra từ đó. So sánh cả hai với các giá trị ngày nay.

*Số liệu.* Cavendish cho các kết quả của mình trong một bảng ở cuối bài báo năm 1798 [@cavendish1798]. Stigler in lại 29 giá trị này trong một bảng của công trình nghiên cứu về các ước lượng của ông [@stigler1977]. Tệp `data/M1/cavendish-1798/extract/densities.csv` liệt kê chúng theo đúng thứ tự, dưới dạng khối lượng riêng so với nước, với một cột đánh dấu sáu giá trị đầu. Sau phép đo thứ sáu, Cavendish đổi sang một sợi dây cứng hơn. Bài báo năm 1798 thuộc phạm vi công cộng.

*Phương pháp.* (1) Vẽ đồ thị 29 giá trị theo đúng thứ tự, như trên @fig:cavendish-29-values. (2) Tìm giá trị trung bình $\bar\rho$, độ lệch chuẩn $s$ và độ bất định chuẩn của giá trị trung bình, $u = s/\sqrt{29}$. (3) Làm như vậy cho sáu giá trị đầu và cho 23 giá trị sau. Hiệu của hai giá trị trung bình có lớn hơn độ bất định $\sqrt{u_1^2 + u_2^2}$ của nó không? (4) Giá trị nhỏ nhất, 4,88, nằm xa các giá trị khác. Nó cách giá trị trung bình bao nhiêu độ lệch chuẩn? Tìm giá trị trung bình và trung vị khi có nó và khi bỏ nó đi. (5) Tìm $G$ từ $\bar\rho$ theo @eq:density-earth, với $g_\text{s} = \const{g}$ và $R = \const{R_E_mean}$, cùng độ bất định của nó.

*Phân tích.* Bạn sẽ tìm được $\bar\rho = 5{,}448$, $s = 0{,}221$ và $u = 0{,}041$. Sáu giá trị đầu có giá trị trung bình 5,312 với $u = 0{,}120$, và 23 giá trị sau có 5,483 với $u = 0{,}040$. Hiệu số, 0,171, bằng 1,4 lần độ bất định của nó, 0,126: một dấu hiệu cho thấy sợi dây đầu tiên cho các giá trị thấp hơn, nhưng chưa phải là một bằng chứng rõ ràng. Giá trị 4,88 thấp hơn giá trị trung bình 2,6 độ lệch chuẩn. Khi bỏ nó đi, giá trị trung bình là 5,468, và trung vị chỉ đổi từ 5,46 thành 5,465. Khối lượng riêng trung bình cho $G = \qty{6.75e-11}{m^3 kg^-1 s^-2}$ với độ bất định $\qty{0.05e-11}{m^3 kg^-1 s^-2}$, như trong @ex:g-from-cavendish. @fig:cavendish-wire-means trình bày bốn giá trị trung bình này cùng độ bất định của chúng.

::: figure fig:cavendish-wire-means {fig=m1-11-cavendish-wire-means width=1 alt="Bốn hàng chấm xám trên một thang khối lượng riêng từ 4,8 đến 6,0 lần khối lượng riêng của nước, mỗi hàng có một thanh màu cho giá trị trung bình và độ bất định của nó. 6 giá trị đầu: 5,312 cộng trừ 0,120. 23 giá trị sau: 5,483 cộng trừ 0,040. Cả 29 giá trị: 5,448 cộng trừ 0,041. Tất cả trừ 4,88: 5,468 cộng trừ 0,037. Một đường nét đứt đánh dấu giá trị ngày nay, 5,513."}
29 giá trị của Cavendish chia thành bốn nhóm: sáu giá trị đầu, với sợi dây thứ nhất; 23 giá trị sau, với sợi dây cứng hơn; cả 29 giá trị; và tất cả trừ giá trị nhỏ nhất, 4,88. Các chấm xám là các giá trị. Thanh màu là giá trị trung bình với một độ bất định chuẩn của giá trị trung bình, $s/\sqrt{n}$, về mỗi phía. Đường nét đứt là giá trị ngày nay, 5,513. Giá trị trung bình của hai sợi dây khác nhau 0,171, bằng 1,4 lần độ bất định của hiệu số.
:::

*So sánh.* Khối lượng riêng ngày nay, \qty{5513}{kg/m^3}, lớn hơn giá trị trung bình của Cavendish 1,6 độ bất định chuẩn, và $G$ của ông lớn hơn $\const[3]{G}$ 1,1 phần trăm. Trong phạm vi phân tán của số liệu, Cavendish đã cân Trái Đất đúng. Cavendish công bố giá trị trung bình là 5,48. Hãy tìm một thay đổi duy nhất trong 29 số cho giá trị trung bình này. Rồi so sánh: khoảng cách giữa 5,448 và 5,48 lớn hay nhỏ so với $u$?
:::
