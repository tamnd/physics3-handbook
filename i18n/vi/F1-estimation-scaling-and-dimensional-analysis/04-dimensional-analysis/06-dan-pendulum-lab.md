---
title: "Thực hành: số mũ của con lắc"
source: content/F1-estimation-scaling-and-dimensional-analysis/04-dimensional-analysis/06-dan-pendulum-lab.md
source_hash: "02118520"
translator: agent:f1
reviewed_by: ""
---

Phân tích thứ nguyên nói rằng chu kì của một con lắc tỉ lệ với $L^{1/2}$. Bài thực hành này kiểm tra số mũ đó bằng một đai ốc, một sợi chỉ và đồng hồ bấm giờ của một điện thoại. Hãy viết định luật lũy thừa thành $T = T_1 (L/L_1)^{n}$, trong đó $L_1 = \qty{1}{m}$ và $T_1$ là chu kì ở 1 m. Trên các trục log-log nó là một đường thẳng, $\log T = \log T_1 + n \log(L/L_1)$, nên độ dốc của đường thẳng là số mũ $n$.

::: lab lab:dan-pendulum-exponent (Số mũ của con lắc) {kind=home kit=phone}
*Mục tiêu.* Đo chu kì của một con lắc ở năm độ dài, tìm số mũ $n$ của $T = T_1 (L/L_1)^{n}$ từ một phép khớp log-log, và so sánh nó với $\frac{1}{2}$. Tìm $g$ từ phép khớp với $C = 2\pi$.

*Dụng cụ.* Một điện thoại có đồng hồ bấm giờ. Một sợi chỉ dài 1,7 m không bị giãn, như chỉ khâu. Một đai ốc khoảng 10 g. Băng dính. Một thước dây. Một cái kệ, một khung cửa hoặc một mép bàn đủ cao cho một con lắc dài 1,5 m.

*Các bước.*

1. Buộc đai ốc vào sợi chỉ. Dán sợi chỉ vào mép kệ bằng băng dính để nó treo tự do (@fig:dan-lab-setup).
2. Đặt độ dài $L$ từ mép kệ đến tâm đai ốc bằng 0,200 m. Đo nó chính xác đến 2 mm.
3. Kéo đai ốc sang một bên ít hơn một phần sáu của $L$, để biên độ dưới 10°, rồi thả ra.
4. Bấm đồng hồ khi đai ốc đi qua điểm thấp nhất. Dừng đồng hồ sau 10 dao động toàn phần, tại cùng điểm đó. Làm như vậy ba lần, và lấy giá trị trung bình $t_{10}$ của ba lần đo.
5. Làm các bước 3 và 4 tại $L = 0.500$, 0,800, 1,100 và 1,500 m.
6. Tìm $T = t_{10}/10$ cho mỗi độ dài. Vẽ $\log T$ theo $\log L$, khớp một đường thẳng, và tìm độ dốc của nó cùng giá trị của nó tại $L = \qty{1}{m}$.

::: safety
Cho đai ốc dao động trong một khoảng trống, xa khuôn mặt, kính và màn hình. Dán sợi chỉ thật chắc, và giữ đai ốc đủ thấp để nó không đập vào vật gì nếu bị tuột ra.
:::
:::

::: figure fig:dan-lab-setup {fig=f1-04-lab-setup width=0.8}
Con lắc của @lab:dan-pendulum-exponent. Sợi chỉ được dán vào mép một cái kệ, và $L$ được đo từ mép kệ đến tâm đai ốc. Biên độ $\theta_0$ luôn dưới 10°, và đồng hồ bấm giờ chạy trong 10 dao động.
:::

Đo mười dao động thay cho một dao động làm phép đo thời gian tốt hơn mười lần. Mỗi lần bấm, đồng hồ bắt đầu và dừng trễ một thời gian phản xạ khoảng 0,1 s, và sai số đó được chia cho 10 chu kì.

## Phân tích

*Số đo mô phỏng.* Các số đo của mục này là mô phỏng, không phải đo thật. Hãy dùng số đo của chính bạn.

| $L$ (m) | $t_{10}$, ba lần đo (s) | $t_{10}$ trung bình (s) | $T$ (s) |
| --- | --- | --- | --- |
| 0,200 | 9,09; 9,08; 9,05 | 9,07 | 0,907 |
| 0,500 | 14,14; 14,15; 14,21 | 14,17 | 1,417 |
| 0,800 | 17,94; 17,92; 18,03 | 17,96 | 1,796 |
| 1,100 | 21,20; 21,10; 21,05 | 21,12 | 2,112 |
| 1,500 | 24,71; 24,69; 24,70 | 24,70 | 2,470 |

Phép khớp một đường thẳng bằng bình phương tối thiểu với năm điểm của $\log T$ theo $\log L$ cho độ dốc $n = 0.497 \pm 0.003$ (@fig:dan-lab-loglog). Độ bất định đến từ độ phân tán của các điểm quanh đường thẳng. Số mũ khác $\frac{1}{2}$ một độ bất định chuẩn, nên dữ liệu phù hợp với định luật của @sec:dan-pendulum. Một số mũ 0,4 hoặc 0,6 sẽ nằm xa ngoài độ bất định.

::: figure fig:dan-lab-loglog {fig=f1-04-lab-loglog width=0.8 interactive=dan-pendulum-length}
Các chu kì của @lab:dan-pendulum-exponent theo độ dài, trên các trục log-log, với đường thẳng của phép khớp. Các số đo là mô phỏng. Đường thẳng có độ dốc mà phân tích thứ nguyên cho, trong phạm vi độ bất định của phép khớp.
:::

## Giá trị của g

Tại $L = \qty{1}{m}$ đường thẳng cho $T_1 = 2.012$ s. Với $T = 2\pi\sqrt{L/g}$, điều đó cho $g = 4\pi^{2} \times 1\ \mathrm{m}/(2.012\ \mathrm{s})^{2} = 9.75 \pm 0.05$ m/s². Độ bất định đến từ độ bất định của đường thẳng tại $L = \qty{1}{m}$. Giá trị này chỉ dùng độ cao của đường thẳng ở đó, không dùng độ dốc của nó, nên tương quan giữa độ dốc và độ cao của phép khớp không có mặt.

Giá trị này thấp hơn $\const{g}$ 0,6 %. Một phần của chênh lệch đến từ biên độ: ở 10°, chu kì dài hơn 0,19 % so với khi dao động nhỏ (@fig:dan-amplitude), nên $g$ thấp đi 0,4 %. Phần còn lại nằm trong phạm vi độ bất định.

*Bài thực hành cho thấy gì.* Số mũ $\frac{1}{2}$ đến từ thứ nguyên, không cần phương trình chuyển động, và năm độ dài xác nhận nó trong phạm vi 1 %. Hằng số $2\pi$ đến từ phương trình chuyển động, và bài thực hành xác nhận nó qua $g$.
