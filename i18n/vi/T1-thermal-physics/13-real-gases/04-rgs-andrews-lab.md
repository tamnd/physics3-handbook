---
title: "Thực hành: hai con số từ các bảng năm 1869"
source: content/T1-thermal-physics/13-real-gases/04-rgs-andrews-lab.md
source_hash: "bf61d848"
translator: agent
reviewed_by: ""
---

Van der Waals không có phòng thí nghiệm. Ông có một cái bàn, một phương trình và các bảng số của người khác. Trong bài thực hành này, bạn làm việc như ông. Bạn lấy sáu số đọc của Andrews, tất cả đều ở trên \qty{31}{°C} khá xa, nơi cacbon điôxit không bao giờ thành chất lỏng. Từ đó bạn tìm $a$ và $b$, rồi từ $a$ và $b$ tìm nhiệt độ mà ở dưới đó nó có thể thành chất lỏng.

::: lab lab:rgs-andrews (Van der Waals đối chiếu với các bảng của Andrews) {kind=data data=andrews-1869}
*Mục tiêu.* Tìm các hằng số van der Waals của cacbon điôxit từ đường đẳng nhiệt ở \qty{48.1}{°C}. Dự đoán điểm tới hạn, và so sánh với điểm mà Andrews đã thấy. Sau đó thử phương trình trên các đường đẳng nhiệt khác của ông.

*Số liệu.* Tệp `isotherms.csv` trong bộ dữ liệu `andrews-1869` chứa sáu bảng trong bài báo của ông [@andrews1869], tổng cộng 67 số đọc. Phần mềm bảng tính nào cũng làm được việc này. Với phần đầu, một máy tính bỏ túi là đủ.

*Các bước.*

1. Lấy sáu dòng có nhiệt độ danh nghĩa \qty{48.1}{°C}. Bạn cần các cột `air_ratio`, `t_co2_C` và `l`.
2. Andrews cho thể tích dưới dạng $l$. Đó là chỗ mà lượng khí của ông chiếm, nếu ở \qty{0}{°C} và \qty{1}{atm} nó chiếm 17 000. Ở đó, một mol cacbon điôxit chiếm \qty{22.263}{L}. Vậy hãy nhân $l$ với $22\,263/17\,000 = 1{,}3096$ để có $V_\mathrm{m}$ theo \unit{cm^3/mol}.
3. Nhân `air_ratio` với 1,013 để có áp suất theo bar. Cộng 273,15 vào `t_co2_C`.
4. Giải @eq:rgs-vdw để tìm $a$. Chọn một giá trị của $b$, chẳng hạn \qty{36}{cm^3/mol}, và tính $a$ cho từng số đọc trong sáu số đọc.
5. Làm lại với các giá trị khác của $b$. Nếu phương trình đúng, có một $b$ cho cùng một $a$ với cả sáu. Hãy tìm $b$ có khoảng cách nhỏ nhất giữa $a$ lớn nhất và $a$ nhỏ nhất, và lấy $a$ trung bình.
6. Tìm $T_\mathrm{c}$ và $p_\mathrm{c}$ từ @eq:rgs-critical.
7. Dùng hai hằng số của bạn để dự đoán áp suất trên các đường đẳng nhiệt ở 35,5 và \qty{13.1}{°C}. Vẽ chúng cùng với số đọc của ông.
:::

## Một giá trị cho cả sáu

Bước 4 dùng phương trình ở dạng
$$ a = V_\mathrm{m}^2\left(\frac{RT}{V_\mathrm{m} - b} - p\right) . $$ {#eq:rgs-a-of-b}
Đây là dòng đầu tiên. $l = 231{,}5$ cho $V_\mathrm{m} = \qty{303.2}{cm^3/mol}$, và 62,60 atmôtphe là \qty{63.4}{bar}. Với $T = \qty{321.1}{K}$ và $b = \qty{36}{cm^3/mol}$, dấu ngoặc bằng $99{,}9 - 63{,}4 = \qty{36.5}{bar}$, và $a = \qty{0.335}{Pa.m^6/mol^2}$. Bảng dưới đây cho cả sáu dòng với ba giá trị của $b$.

| $V_\mathrm{m}$ (\unit{cm^3/mol}) | $p$ (bar) | $a$ với $b = 36$ | $a$ với $b = 40{,}7$ | $a$ với $b = 46$ |
| --- | --- | --- | --- | --- |
| 303,2 | 63,4 | 0,335 | 0,352 | 0,371 |
| 263,8 | 69,4 | 0,333 | 0,350 | 0,371 |
| 222,6 | 76,6 | 0,330 | 0,348 | 0,370 |
| 178,8 | 85,5 | 0,325 | 0,345 | 0,370 |
| 132,0 | 96,5 | 0,317 | 0,342 | 0,373 |
| 88,0 | 110,8 | 0,312 | 0,352 | 0,407 |

: Hằng số $a$ theo \unit{Pa.m^6/mol^2} tính từ từng số đọc của Andrews ở \qty{48.1}{°C}, với ba giá trị của $b$ theo \unit{cm^3/mol}. {#tbl:rgs-lab-a}

Với $b$ nhỏ, giá trị của $a$ giảm khi khí đặc dần. Với $b$ lớn, nó vọt lên ở đầu đặc nhất. Khoảng cách nhỏ nhất, \qty{3}{\%}, là ở $b = \qty{40.7}{cm^3/mol}$, với trung bình $a = \qty{0.348}{Pa.m^6/mol^2}$ (@fig:rgs-lab-fit). Từ đó suy ra điểm tới hạn:
$$ T_\mathrm{c} = \frac{8 \times 0.348}{27 \times 8.314 \times 40.7\times 10^{-6}} = \qty{304.7}{K} , \qquad p_\mathrm{c} = \frac{0.348}{27 \times (40.7\times 10^{-6})^2} = \qty{7.8e6}{Pa} . $$
Đó là \qty{31.6}{°C} và 77 atmôtphe. Andrews thấy mặt phân cách biến mất ở \qty{30.92}{°C}, trên 73 atmôtphe một chút. Sáu số đọc của một chất khí ở \qty{48}{°C} đã cho bạn biết chất lỏng của nó kết thúc ở đâu.

::: figure fig:rgs-lab-fit {fig=t1-13-lab-fit width=1 interactive=rgs-andrews}
Phân tích số liệu của @lab:rgs-andrews. (a) Hằng số $a$ từ mỗi số đọc trong sáu số đọc ở \qty{48.1}{°C}, với ba giá trị của $b$. Nơi nào phương trình đúng, các điểm nằm trên một đường nằm ngang. (b) Số đọc của Andrews ở ba nhiệt độ và các đường đẳng nhiệt ứng với $a = \qty{0.348}{Pa.m^6/mol^2}$ và $b = \qty{40.7}{cm^3/mol}$. Chỉ các số đọc ở \qty{48.1}{°C} được dùng để tìm hai hằng số. Trong hình động, bạn tự tìm $a$ và $b$.
:::

## Tin được tới đâu

Một kết quả trúng tới mức chỉ lệch chưa tới một độ nên làm bạn nghi ngờ. Hãy tính lại mà bỏ số đọc đặc nhất đi. Năm dòng đầu khớp nhau nhất với $b = \qty{45.2}{cm^3/mol}$ và $a = 0{,}367$, và khi đó khớp tới dưới \qty{1}{\%}. Nhưng bây giờ $T_\mathrm{c}$ ra \qty{16}{°C}. Ba dòng cuối đòi $b = 39{,}3$ và cho \qty{33}{°C}. Hai hằng số kéo nhau về hai phía. Một $b$ lớn hơn được bù bằng một $a$ lớn hơn, và chỉ khí đặc mới phân biệt được chúng. Kết quả trung thực là $T_\mathrm{c}$ nằm giữa 16 và \qty{33}{°C}, phần còn lại là nhờ may mắn.

Sự trôi dạt này mang một thông điệp. Khí càng đặc thì $b$ mà nó đòi càng nhỏ. Trong khí loãng, hai phân tử chiếm mất của nhau một quả cầu bán kính $2r$ (@fig:rgs-pair). Trong khí đặc, các quả cầu ấy chồng lên nhau, và mỗi phân tử chiếm mất ít hơn $4v_0$. Van der Waals biết điều đó. Đây chính là câu hỏi về $b$ mà ông không dứt ra được.

*Áp suất.* Andrews không có áp kế. Ông dùng chính cột nước ấy nén một ống thứ hai chứa không khí, và lấy mức co lại của không khí làm áp suất. Đó là định luật Boyle, mà không khí cũng là một khí thực. Chính ông nói ra điều này: theo phép đo của những người khác, sai số vào khoảng một atmôtphe khi áp suất gần 107. Nếu mọi áp suất đều thấp hơn \qty{1}{\%}, $b$ sẽ tăng lên 41,6 còn $T_\mathrm{c}$ chỉ xê dịch \qty{0.3}{K}. Việc chọn dòng nào quan trọng hơn áp kế nhiều.

*Các đường đẳng nhiệt khác.* Phần (b) của @fig:rgs-lab-fit mới là phép thử thật sự, vì các số đọc này chưa được dùng tới. Ở \qty{35.5}{°C}, đường cong bám theo chất khí, lệch không quá \qty{4}{\%}, cho tới $V_\mathrm{m} = \qty{110}{cm^3/mol}$. Sau đó chất đặc như chất lỏng, và phương trình sai hẳn. Ở \qty{71.5}{cm^3/mol}, nó cho \qty{152}{bar} trong khi Andrews đọc được 88. Ở \qty{13.1}{°C}, đoạn nằm ngang ở \qty{60}{bar} chứ không phải 50, và chất lỏng chiếm chỗ gấp rưỡi chất lỏng thật. Hai con số lấy từ một chất khí ấm dự đoán được rằng có chất lỏng và có tới nhiệt độ nào. Chúng không dự đoán được mật độ của nó.

::: check chk:rgs-andrews-lab
1. Vì sao bài thực hành bắt đầu từ đường đẳng nhiệt ở \qty{48.1}{°C} mà không phải từ đường ở \qty{13.1}{°C}?
2. Số đọc nào trong sáu số đọc quyết định $b$, và vì sao không phải số đọc đầu tiên?
3. Với khí lí tưởng và $b = 0$, bảng giá trị của $a$ sẽ trông thế nào?
4. Trên đường đẳng nhiệt \qty{35.5}{°C} có một số đọc với $l = 232{,}5$ và 56,80 atmôtphe. Tính $a$ với $b = \qty{40.7}{cm^3/mol}$.
:::
