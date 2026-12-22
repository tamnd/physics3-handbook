---
title: "Thí nghiệm: sự trượt của cái thang và tòa tháp nghiêng"
source: content/M1-mechanics/10-statics/06-statics-lab.md
source_hash: "882a1d51"
translator: agent:m1ch10
reviewed_by: ""
---

Mô hình vật rắn đúng đến đâu với cây thước trên bàn của bạn, và đúng đến đâu với một tòa tháp thật? Trong bài thực hành thứ nhất, bạn đo hai hệ số ma sát, dự đoán góc trượt của một cây thước dựa vào một cái hộp bằng @eq:ladder-slip, rồi hạ thấp cây thước cho đến khi nó trượt. Trong bài cuối cùng, bạn lấy các giá trị đã công bố của tháp Pisa và so sánh góc nghiêng mà tại đó một tòa tháp cứng sẽ bị lật với góc nghiêng mà tòa tháp thật đã đạt tới.

::: lab lab:ladder-slip (Góc trượt của một cái thang) {kind=home kit=phone}
*Mục tiêu.* Đo các hệ số ma sát nghỉ $\mu_f$ ở chân và $\mu_w$ ở đầu trên của một cây thước dựa vào một cái hộp. Dự đoán góc trượt của nó bằng @eq:ladder-slip, đo góc trượt, và so sánh hai giá trị với sai lệch không quá $3^\circ$.

*Dụng cụ.* Một thước mét bằng gỗ, hoặc một cây thước dài ít nhất $\qty{50}{cm}$. Một điện thoại có phần mềm miễn phí phyphox, và băng dính giấy. Một hộp các tông lớn chứa đầy sách để nó không xê dịch, và một tấm ván cứng dài khoảng $\qty{60}{cm}$. Vài tờ giấy và một mảnh vải trơn, chẳng hạn một chiếc áo sơ mi bằng vải bông. Một bìa nhựa mỏng.

::: safety
Khi trượt, cây thước đổ nằm xuống mặt bàn cùng với chiếc điện thoại dán trên nó. Hãy làm trên một cái bàn vững, xa mép bàn, và đặt một chiếc khăn gấp lại trên bàn ở mỗi bên cây thước, chỗ nó đổ xuống. Dán chặt điện thoại. Giữ bàn tay còn rảnh ở phía trên cây thước, sẵn sàng đỡ lấy nó, và để mặt bạn tránh xa đầu trên của cây thước.
:::

*Cách làm, các hệ số ma sát.*

1. Dán điện thoại nằm phẳng trên cây thước, ở chính giữa. Khi đó trọng tâm của cây thước và điện thoại vẫn ở chính giữa, và @eq:ladder-slip vẫn đúng: nó chỉ cần trọng tâm ở chính giữa, không cần cây thước đồng chất.
2. Dán một tờ giấy lên tấm ván. Đặt cây thước lên đó và nghiêng tấm ván từ từ, như trong @lab:friction-tilt, với thí nghiệm "Inclination" của phyphox. Góc $\theta_s$ mà tại đó cây thước bắt đầu trượt cho $\mu_f = \tan\theta_s$. Làm mười lần.
3. Làm tương tự trên mảnh vải, và trên mặt bên của cái hộp. Với cái hộp, đặt nó nằm nghiêng và nghiêng nó, với cây thước trên mặt sẽ là bức tường trong phần sau. Cách này cho $\mu_w$. Làm mười lần cho mỗi mặt.

*Cách làm, góc trượt.*

1. Dán một tờ giấy lên mặt bàn, sát mặt bên của cái hộp. Dựng cây thước trên tờ giấy, đầu trên tựa vào mặt bên của cái hộp, ở góc khoảng $80^\circ$, như trên @fig:ladder-lab-setup. Đầu trên phải chạm vào mặt phẳng của thành hộp, không chạm vào mép trên của hộp, nên hộp phải cao hơn đầu trên của cây thước.
2. Bắt đầu ghi "Inclination". Dịch chân cây thước ra xa cái hộp khoảng $\qty{5}{mm}$, buông tay, và chờ hai giây. Làm như vậy nhiều lần. Với một thước mét, mỗi bước hạ cây thước xuống chưa đến nửa độ.
3. Đến một bước nào đó, chân thước trượt và cây thước đổ. Trong bản ghi, đoạn nằm ngang cuối cùng trước khi đổ là góc trượt của lần đo đó. Làm mười lần.
4. Làm lại với mảnh vải dưới chân thước, và với bìa nhựa dán trên mặt bên của cái hộp.

*Một bản ghi mẫu.* Các con số dưới đây lấy từ một lần đo mô phỏng, được tính từ mô hình kèm các sai số ngẫu nhiên. Chúng không phải là một phép đo. Hãy tự đo và dùng các con số của chính bạn. Bảng cho giá trị trung bình của mười lần đo kèm sai số chuẩn, và dự đoán của @eq:ladder-slip kèm độ bất định mà các sai số của $\mu_f$ và $\mu_w$ gây ra.

| Chân, đầu trên | $\mu_f$ | $\mu_w$ | Dự đoán | Mô phỏng |
| --- | --- | --- | --- | --- |
| giấy, hộp | $0{,}35 \pm 0{,}01$ | $0{,}30 \pm 0{,}01$ | $52{,}0^\circ \pm 0{,}9^\circ$ | $50{,}9^\circ \pm 0{,}5^\circ$ |
| vải, hộp | $0{,}55 \pm 0{,}02$ | $0{,}30 \pm 0{,}01$ | $37{,}2^\circ \pm 1{,}2^\circ$ | $36{,}4^\circ \pm 0{,}6^\circ$ |
| giấy, nhựa | $0{,}35 \pm 0{,}01$ | $0{,}15 \pm 0{,}01$ | $53{,}5^\circ \pm 0{,}8^\circ$ | $52{,}7^\circ \pm 0{,}5^\circ$ |

::: figure fig:ladder-lab-setup {fig=m1-10-ladder-lab-setup width=1}
Cách bố trí của @lab:ladder-slip. Một thước mét có điện thoại dán ở chính giữa dựa vào mặt bên của một cái hộp đầy sách. Chân thước đứng trên một tờ giấy dán trên mặt bàn. Chân thước dịch ra xa cái hộp theo từng bước khoảng $\qty{5}{mm}$, và điện thoại ghi lại góc $\theta$ của cây thước. Khăn trên bàn đỡ cây thước khi nó đổ.
:::

*Xử lí số liệu.* Độ bất định của dự đoán gần như hoàn toàn đến từ $\mu_f$. Đạo hàm của @eq:ladder-slip cho $\partial\theta_\text{min}/\partial\mu_f \approx -89^\circ$ cho mỗi đơn vị của $\mu_f$ tại $\mu_f = 0{,}35$, nên một sai số $0{,}01$ của $\mu_f$ cho $0{,}9^\circ$, còn một sai số $0{,}01$ của $\mu_w$ chỉ cho $0{,}1^\circ$. @fig:ladder-lab-data vẽ ba cặp mặt tiếp xúc. Trong bản ghi mô phỏng, mỗi góc đo được thấp hơn dự đoán của nó khoảng $1^\circ$, cỡ một lần độ bất định tổng hợp, từ $0{,}9^\circ$ đến $1{,}3^\circ$. Cả ba đều nằm về cùng một phía, và điều này gợi ý một sai số nhỏ của phương pháp. Có hai nguyên nhân dễ xảy ra. Mỗi bước dịch chân thước làm cây thước giật nhẹ, và cú giật có thể làm sự trượt bắt đầu sớm hơn một chút. Ngoài ra, phương pháp mặt nghiêng đo ma sát của mặt phẳng của cây thước, còn chân thước chạm tờ giấy bằng đầu mút của nó. Hãy thay đổi một trong hai điều này và xem độ chênh lệch có thay đổi không.

::: figure fig:ladder-lab-data {fig=m1-10-ladder-lab-data width=1}
Một lần đo mô phỏng của @lab:ladder-slip, không phải một phép đo. Góc trượt mô phỏng theo góc dự đoán cho ba cặp mặt tiếp xúc, với thanh sai số bằng một sai số chuẩn cho các góc mô phỏng và bằng một độ bất định chuẩn cho các dự đoán. Đường chéo là nơi hai giá trị bằng nhau. Ba điểm nằm thấp hơn nó khoảng $1^\circ$.
:::
:::

::: lab lab:stick-fingers (Một thước mét trên hai ngón tay) {kind=activity kit=kitchen}
Giữ một thước mét nằm ngang trên hai ngón trỏ và dịch hai ngón tay từ từ lại gần nhau, như trên @fig:meter-stick-fingers. Bắt đầu với hai ngón tay ở các khoảng cách khác nhau tính từ chính giữa. Quan sát xem ngón nào trượt, và ghi lại vạch chia nơi hai ngón gặp nhau. Sau đó dán một chiếc thìa nặng hoặc một chùm chìa khóa gần một đầu thước và làm lại. Dùng các mômen lực đối với trọng tâm để giải thích vì sao hai ngón tay luôn gặp nhau ngay dưới trọng tâm.
:::

::: lab lab:leaning-tower (Góc nghiêng của tháp Pisa) {kind=data data=pisa-tower}
*Mục tiêu.* Dùng các giá trị đã công bố của tháp Pisa để tìm góc nghiêng mà tại đó một tòa tháp cứng trên nền cứng sẽ bị lật. So sánh nó với góc nghiêng $5{,}5^\circ$ mà tại đó tòa tháp thật đã gần sụp đổ, và theo dõi các công trình đã làm giảm góc nghiêng của nó.

*Số liệu.* Bộ số liệu `pisa-tower` chứa các giá trị của @burland2009. Năm 1993, tòa tháp nặng $W = \qty{142}{MN}$, trọng tâm của nó ở độ cao $h = \qty{22.6}{m}$ phía trên móng, và nó nghiêng $5{,}5^\circ$ về phía nam. Móng là một vành tròn có đường kính ngoài $\qty{19.60}{m}$ và đường kính trong $\qty{4.5}{m}$. Bài báo cho mômen gây lật của trọng lượng đối với tâm của đế, $\qty{327}{MN m}$, và áp suất trung bình dưới móng, khoảng $\qty{500}{kPa}$. Tệp `rotation.csv` cho mức giảm của góc nghiêng từ năm 1993, và tệp `works.csv` cho thời gian của các công trình.

*Xử lí số liệu.*

1. *Giới hạn của vật cứng.* Một tòa tháp cứng trên nền cứng bị lật khi trọng tâm của nó ở phía trên mép nam của đế, cách tâm $\qty{9.80}{m}$. Lập luận giống như với @eq:tipping-angle cho $\tan\phi_\text{tip} = 9{,}80/22{,}6$, nên $\phi_\text{tip} = 23{,}4^\circ$, gấp bốn lần góc nghiêng của năm 1993.
2. *Cánh tay đòn của trọng lượng.* Ở góc $5{,}5^\circ$, trọng tâm của một tòa tháp thẳng nằm về phía nam của tâm đế một khoảng $\qty{22.6}{m} \times \sin 5{,}5^\circ = \qty{2.17}{m}$. Mômen đã công bố cho $\qty{327}{MN m}/\qty{142}{MN} = \qty{2.30}{m}$. Hai giá trị phù hợp với nhau trong phạm vi 6 phần trăm. Tòa tháp không phải là một hình trụ thẳng đồng chất, nên một chênh lệch nhỏ không có gì lạ.
3. *Áp suất dưới đế.* Diện tích của vành tròn là $\tfrac{\pi}{4}\big((\qty{19.60}{m})^2 - (\qty{4.5}{m})^2\big) = \qty{286}{m^2}$, và $W/A = \qty{497}{kPa}$, đúng như bài báo cho. Trọng lượng không tác dụng tại tâm của đế, nên áp suất không đều. Bài báo cho khoảng $\qty{1000}{kPa}$ ở mép nam, nơi đất đã gần bị phá vỡ, và gần bằng không ở mép bắc.
4. *Các công trình.* Vẽ đồ thị mức giảm của góc nghiêng theo năm, như trên @fig:pisa-margin. Đến tháng 9 năm 2008, các công trình đã làm giảm góc nghiêng $1948$ giây cung, tức $0{,}54^\circ$, khoảng một phần mười góc nghiêng của năm 1993. Trước các công trình, góc nghiêng tăng khoảng $6$ giây cung mỗi năm.

::: figure fig:pisa-margin {fig=m1-10-pisa-margin width=1}
Mức giảm của góc nghiêng của tháp Pisa từ năm 1993, tính bằng giây cung về phía bắc, theo các giá trị mà @burland2009 in ra. Các dải tô màu là các công trình: khối chì ở phía bắc năm 1993, hai giai đoạn khoét đất từ năm 1999 đến năm 2001 và việc thoát nước năm 2002. Đường nét đứt là xu hướng của năm 1990, góc nghiêng tăng 6 giây cung mỗi năm, được kéo dài về sau như thể không có gì được làm. Các chấm từ năm 1994 đến năm 2002 được nối bằng một đường thẳng chỉ để dẫn mắt; bài báo cho bản ghi đầy đủ.
:::

*Kết luận.* Mô hình vật cứng của chương này đặt giới hạn ở $23^\circ$. Tòa tháp thật đã gần sụp đổ ở $5{,}5^\circ$, vì nền đất mềm dưới mép nam của nó lún xuống dưới áp suất gấp đôi áp suất trung bình. Mỗi lần góc nghiêng tăng một chút lại dồn thêm trọng lượng lên phần đất đó. Giới hạn do đất quyết định, không phải do hình học. Các công trình không làm đất chắc hơn. Chúng dời trọng tâm trở lại về phía bắc một khoảng $\qty{22.6}{m} \times \sin 0{,}54^\circ = \qty{0.21}{m}$, đủ để làm giảm áp suất ở mép nam và chặn sự tăng của góc nghiêng.
:::
