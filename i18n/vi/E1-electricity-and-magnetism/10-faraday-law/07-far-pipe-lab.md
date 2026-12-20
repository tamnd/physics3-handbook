---
title: "Thí nghiệm: một nam châm trong một ống"
source: content/E1-electricity-and-magnetism/10-faraday-law/07-far-pipe-lab.md
source_hash: "a0f78791"
translator: agent:m1ch07
reviewed_by: ""
---

@sec:far-eddy dự đoán rằng một nam châm rơi qua một ống kim loại với tốc độ giới hạn $v_\text{t}$ tỉ lệ với $1/(\sigma w)$, với cùng một nam châm và cùng một lòng ống. Trong thí nghiệm này, bạn đo thời gian rơi của cùng một nam châm qua một ống đồng và một ống nhôm có cùng lòng ống, @fig:far-lab-setup. Sau đó bạn so sánh tỉ số các tốc độ với tỉ số các giá trị $\sigma w$ của hai ống. Điện thoại là đồng hồ: [đồng hồ bấm giờ âm thanh]{.idx key="phyphox" sub="đồng hồ bấm giờ âm thanh"} của ứng dụng phyphox [@staacks2018] bắt đầu chạy ở một tiếng động lớn và dừng ở tiếng tiếp theo.

::: figure fig:far-lab-setup {fig=e1-10-lab-setup width=1}
(a) Cách bố trí. Một ống dài \qty{1}{m} đứng thẳng trên một viên gạch men, được giữ bằng một cái kẹp hoặc dán băng dính vào chân bàn, với một khe hở vài xentimét bên dưới. Điện thoại nằm gần chân ống. Bạn gõ bút vào đầu trên của ống đúng lúc thả nam châm; nam châm kêu tách một tiếng khi rơi xuống viên gạch. (b) Một bản ghi mô phỏng của một lần đo, không phải một phép đo: tiếng gõ, rồi tiếng tách khi nam châm chạm đất khoảng \qty{9}{s} sau đó với một ống đồng.
:::

::: lab lab:far-magnet-pipe (Một nam châm trong một ống đồng và một ống nhôm) {kind=home kit=phone}
*Dụng cụ.* Một điện thoại có phyphox. Một ống đồng và một ống nhôm, mỗi ống dài khoảng \qty{1}{m}, có cùng đường kính trong, khoảng \qty{15}{mm}. Một nam châm neodymium hình trụ rơi tự do qua được cả hai ống, đường kính khoảng \qty{10}{mm}, hoặc một chồng nam châm hình đĩa. Một cái bút, một viên gạch men, một thước dây, một cái kẹp hoặc băng dính. Một ống nhựa hoặc một tờ giấy cuộn lại có cùng lòng ống, để kiểm tra. Một thước cặp nếu bạn có; nếu không thì một thước kẻ.

*Các bước.*

1. Đo chiều dài $L$ của mỗi ống, đường kính ngoài và đường kính trong của nó. Độ dày thành ống $w$ bằng một nửa hiệu hai đường kính. Đo ở vài chỗ và lấy giá trị trung bình. Ghi lại hợp kim của mỗi ống nếu người bán cho biết.
2. Dựng ống đồng thẳng đứng phía trên viên gạch, với một khe hở vài xentimét, để nam châm rơi ra ngoài xuống viên gạch. Đặt điện thoại gần chân ống.
3. Mở đồng hồ bấm giờ âm thanh của phyphox. Đặt ngưỡng sao cho một tiếng gõ bút vào ống làm đồng hồ chạy còn một tiếng ồn lớn trong phòng thì không. Thử gõ vài lần.
4. Giữ nam châm bên trong đầu trên của ống. Gõ vào đầu trên của ống bằng cái bút cầm ở tay kia, và thả nam châm cùng lúc đó. Tiếng tách của nam châm trên viên gạch làm đồng hồ dừng. Ghi lại thời gian.
5. Lặp lại bước 4 mười lần. Sau đó làm như vậy với ống nhôm.
6. Kiểm tra đồng hồ bằng ống nhựa: nam châm rơi tự do, và thời gian phải gần với $\sqrt{2L/g}$, khoảng \qty{0.45}{s} với \qty{1}{m}. Độ chênh lệch cho bạn biết bạn khởi động đồng hồ bằng cái bút tốt đến đâu.
7. Không bắt buộc. Quấn 200 vòng dây điện từ ([dây đồng tráng men]{.idx}) quanh khoảng giữa ống nhựa, và cạo sạch hai đầu dây. Nối chúng qua một điện trở \qty{1}{k\ohm} vào đầu vào micro của điện thoại bằng một bộ chuyển đổi tai nghe. Mở chức năng dao động kí âm thanh của phyphox và thả nam châm qua ống. Bạn thấy suất điện động của @fig:far-coil-pulse: một xung theo một chiều khi nam châm đi vào cuộn dây và theo chiều kia khi nó đi ra.

::: safety
Nam châm neodymium rất mạnh. Hai nam châm, hoặc một nam châm và một vật bằng thép, hút vào nhau rất mạnh: chúng kẹp da, và nam châm có thể vỡ thành những mảnh sắc. Mỗi lần chỉ cầm một nam châm. Để nam châm tránh xa máy tạo nhịp tim và các thiết bị cấy ghép y tế khác, tránh xa thẻ ngân hàng và trẻ nhỏ, vì trẻ có thể nuốt chúng; hai nam châm bị nuốt có thể hút nhau qua thành ruột và gây tổn thương nghiêm trọng. Mài hoặc dán băng dính các đầu cắt của ống, vì chúng có thể sắc. Ở bước 7, không nối gì vào điện thoại ngoài cuộn dây và điện trở: không pin, không điện lưới. Thí nghiệm không dùng điện áp nào trên vài milivôn của cuộn dây.
:::
:::

## Phân tích

Nam châm đạt tốc độ giới hạn sau vài milimét, như @ex:far-pipe-speed cho thấy, nên thời gian $t$ trong ống cho $v_\text{t} = L/t$ với sai số dưới một phần trăm. Với mỗi ống, tìm thời gian trung bình $\bar t$ của mười lần đo và độ lệch chuẩn $s$ của các thời gian. Độ bất định của giá trị trung bình là $s/\sqrt{10}$. Tỉ số các tốc độ là
$$ \frac{v_\text{Al}}{v_\text{Cu}} = \frac{L_\text{Al}/\bar t_\text{Al}}{L_\text{Cu}/\bar t_\text{Cu}} . $$
Độ bất định tương đối của nó xấp xỉ căn bậc hai của tổng bình phương các độ bất định tương đối của hai thời gian trung bình.

Dự đoán đến từ @ex:far-pipe-speed. Với cùng một nam châm, $v_\text{t}$ tỉ lệ với $a^4/(\sigma w)$, trong đó $a$ là bán kính của mặt giữa thành ống. Vậy
$$ \frac{v_\text{Al}}{v_\text{Cu}} = \frac{\sigma_\text{Cu}w_\text{Cu}}{\sigma_\text{Al}w_\text{Al}}\left(\frac{a_\text{Al}}{a_\text{Cu}}\right)^4 . $$
Đồng làm ống nước có độ dẫn điện $\sigma_\text{Cu} \approx \qty{4.9e7}{S/m}$, khoảng 85 phần trăm của đồng nguyên chất. Ống nhôm được làm từ các hợp kim, và độ dẫn điện của chúng phụ thuộc vào hợp kim: khoảng $\qty{3.2e7}{S/m}$ với hợp kim thông dụng 6063, và khoảng $\qty{2.5e7}{S/m}$ với 6061. Với thành ống và lòng ống như nhau, ống nhôm sẽ để nam châm rơi nhanh hơn khoảng 1,5 đến 2 lần.

@fig:far-lab-ratio cho thấy dự đoán. Vẽ hai tốc độ của bạn theo $1/(\sigma w)$, kèm thừa số $(a/a_\text{Cu})^4$ nếu các lòng ống khác nhau. Nếu mô hình đúng, hai điểm và gốc toạ độ nằm trên một đường thẳng. Hệ số góc của nó cho thừa số còn lại $1024Mg/(45\mu_0^2\mu^2)$, từ đó bạn có thể tìm mômen $\mu$ của nam châm, nếu bạn cân nó.

::: figure fig:far-lab-ratio {fig=e1-10-lab-ratio width=0.8}
Dự đoán cho thí nghiệm. Tốc độ giới hạn của nam châm trong @ex:far-pipe-speed theo $1/(\sigma w)$, với các ống có cùng lòng ống, là một đường thẳng qua gốc toạ độ. Các dấu chỉ một ống đồng, ở $\qty{0.11}{m/s}$, và các ống bằng hợp kim nhôm 6063 và 6061, ở $\qty{0.17}{m/s}$ và $\qty{0.21}{m/s}$, tất cả đều có thành dày $\qty{1.0}{mm}$. Hai điểm của bạn phải nằm trên một đường thẳng qua gốc toạ độ.
:::

## Độ bất định

Sai số lớn nhất của một lần đo nằm ở lúc bắt đầu: tiếng gõ bút và lúc thả nam châm không xảy ra cùng một thời điểm. Bước 6 đo sai số này. Một độ chênh $\qty{0.1}{s}$ là một phần trăm của một lần rơi $\qty{9}{s}$, nên thời gian trong các ống kim loại ít nhạy với nó hơn nhiều so với rơi tự do. Mười lần đo làm trung bình hoá đi một phần sai số đó. Sai số tiếp theo nằm ở $w$. Một thành ống $\qty{1.0}{mm}$ đo bằng thước kẻ chính xác tới $\qty{0.2}{mm}$ có sai số 20 phần trăm, lớn hơn mọi sai số khác. Một thước cặp giảm nó xuống còn vài phần trăm. Độ dẫn điện của hợp kim là sai số cuối cùng: nếu người bán không nói tên hợp kim, dự đoán là một khoảng, không phải một giá trị. @fig:far-lab-times cho thấy phần phân tích trên các số đọc mô phỏng, không phải một phép đo.

::: figure fig:far-lab-times {fig=e1-10-lab-times width=1}
Số đọc mô phỏng, không phải một phép đo: bộ dữ liệu `far-pipe-lab`. Mô hình của @ex:far-pipe-speed cho các thời gian, và mỗi lần đo có một sai số ngẫu nhiên \qty{0.10}{s} lúc bắt đầu. (a) Mười lần đo trong mỗi ống dài \qty{1.00}{m}. Đường thẳng là giá trị trung bình, và dải là giá trị trung bình cộng hoặc trừ $s/\sqrt{10}$. Với ống đồng, giá trị trung bình là \qty{9.19}{s}, với độ bất định \qty{0.04}{s}. Với nhôm 6063, nó là \qty{6.00}{s}, với độ bất định \qty{0.02}{s}. (b) Tỉ số các tốc độ, $1{,}531 \pm 0{,}008$, so với các dự đoán cho hợp kim 6063 và 6061. Mỗi dải là sai số của dự đoán khi đo thành ống bằng thước cặp tới 3 phần trăm. Với thước kẻ, sai số của dự đoán là 28 phần trăm, và hai dải chồng lên nhau.
:::

Một nam châm chạm vào thành ống sẽ cọ vào nó và rơi chậm hơn. Nếu thời gian của một ống chênh nhau hơn vài phần trăm giữa các lần đo, hãy kiểm tra xem nam châm có bị nghiêng hay quá rộng không. Đừng thử một ống thép: nam châm dính vào nó.

::: check chk:far-pipe-lab
1. Vì sao thời gian trong ống đồng cho tốc độ giới hạn, dù nam châm bắt đầu từ trạng thái nghỉ?
2. Ống đồng và ống nhôm của bạn có thành dày $\qty{1.0}{mm}$ và $\qty{1.5}{mm}$ và cùng bán kính giữa $a$. Độ dẫn điện là $\qty{4.9e7}{S/m}$ và $\qty{3.2e7}{S/m}$. Dự đoán tỉ số $v_\text{Al}/v_\text{Cu}$.
3. Vì sao một sai số do phản ứng chậm $\qty{0.1}{s}$ gây hại cho phép kiểm tra bằng ống nhựa nhiều hơn so với các ống kim loại?
:::
