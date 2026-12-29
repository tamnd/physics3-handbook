---
title: "Thực hành: cuộc đua lăn"
source: content/S15-energy-momentum-and-rotation/11-rolling-and-inertia/05-moi-race-lab.md
source_hash: "38485728"
translator: agent
reviewed_by: ""
---

@sec:moi-rolling đã xếp bốn vật ở phần mở đầu theo $I/(m r^2)$, và cho thời gian của mỗi vật trên tấm ván. Bài thực hành này kiểm tra cả hai điều đó. Các vật đua xuống tấm ván theo từng cặp, và điện thoại quay video mỗi cuộc đua. Sau đó Tracker đo thời gian của mỗi vật, như ở Tập S14 (@sec:vel-tracker-lab). Vòng trong cuộc đua là một cuộn băng dính.

## Cuộn băng dính và các lon

Cuộn băng dính không phải là vòng mỏng. Khối lượng của nó nằm giữa bán kính trong khoảng \qty{38}{mm} và bán kính ngoài khoảng \qty{50}{mm}. Với một vòng dày như vậy, $I$ bằng một nửa khối lượng nhân với tổng bình phương của hai bán kính [@ling2016, Figure 10.20]. Cuộn băng dính chạm tấm ván bằng mép ngoài, nên $r$ là bán kính ngoài. Khi đó
$$ \frac{I}{m r^2} = \frac{1}{2}\left(1 + \frac{(\qty{38}{mm})^2}{(\qty{50}{mm})^2}\right) = \frac{1}{2}\,(1 + 0.58) = 0.79 . $$
Giá trị này nằm giữa 0,5 của đĩa đặc và 1 của vòng mỏng. Lõi bìa cứng ở bán kính trong làm nó thay đổi một chút. Nó hơi nhỏ hơn 0,9 của lon rỗng, nên cuộn băng dính sẽ thắng lon rỗng với cách biệt nhỏ. Lon đồ uống chạm tấm ván bằng thành lon, vì hai đáy lon hơi hẹp hơn thành lon. Vì vậy $r$ của lon là bán kính của thành lon, như ở @sec:moi-rolling.

## Thời gian từ video

Hai vật của một cuộc đua cùng xuất phát khi thước được nhấc lên. Vì vậy thứ tự không cần đồng hồ: vật qua vạch đích trước có $I/(m r^2)$ nhỏ hơn. Ở 30 khung hình mỗi giây, một khung hình kéo dài \qty{0.033}{s}. Lúc xuất phát và lúc về đích đều có thể lệch một khung hình, nên một thời gian có thể lệch tới \qty{0.07}{s}. Phần lớn khoảng cách thời gian giữa bốn vật là 0,2 đến \qty{0.3}{s}, lớn hơn nhiều so với mức này. Cuộn băng dính và lon rỗng chỉ chênh nhau khoảng \qty{0.07}{s}. Vì vậy cuộc đua giữa hai vật này quyết định thứ tự của chúng.

Xuất phát từ trạng thái nghỉ, @eq:acc-x cho $d = \frac{1}{2} a t^2$ với quãng chạy dài $d$ xuống tấm ván. Thay $a$ từ @eq:moi-slope-a vào, rồi giải ra tỉ số:
$$ \frac{I}{m r^2} = \frac{g\sin\theta\; t^2}{2 d} - 1 . $$ {#eq:moi-lab-ratio}
Khi đó mỗi thời gian trung bình cho một giá trị đo được của $I/(m r^2)$.

## Bài thực hành

::: lab lab:moi-race (Cuộc đua lăn) {kind=home kit=phone}
*Mục tiêu.* Cho bốn vật đua xuống một tấm ván, từng cặp một. Tìm thứ tự của chúng, thời gian của mỗi vật và $I/(m r^2)$ của mỗi vật.

*Dụng cụ.* Một tấm ván dài khoảng \qty{1.5}{m}, chẳng hạn một tấm giá sách, và vài cuốn sách. Một lon đầy đồ uống loãng và một lon rỗng cùng cỡ, cả hai đều đóng kín. Một quả cầu đặc bằng cao su và một cuộn băng dính. Một cây thước, một thước dây, băng dính giấy và một gối đệm. Một điện thoại quay được 30 khung hình mỗi giây trở lên, và một chồng sách cao hoặc một giá sách để đặt điện thoại. Một máy tính có Tracker.

*Lắp đặt.* Đặt tấm ván trên sàn, và kê đầu trên của nó lên sách, cao khoảng \qty{13}{cm}, @fig:moi-lab-setup. Dán băng dính giấy để đánh dấu hai làn dọc theo tấm ván. Giữ cây thước dựng trên cạnh, nằm ngang tấm ván, cách đầu trên khoảng \qty{15}{cm}. Các vật tựa vào phía trên dốc của thước. Dán một dải băng dính ngang tấm ván, cách thước \qty{1.20}{m} về phía dưới, làm băng đích. Quãng chạy $d$ đi từ mặt trước của các vật ở thước tới vạch này. Đặt gối đệm trên sàn, quá đầu dưới của tấm ván. Đặt điện thoại cách tấm ván khoảng \qty{1.5}{m} về một bên, đối diện giữa quãng chạy. Nâng điện thoại lên để nhìn xuống cả hai làn, sao cho vật ở gần không che vật ở xa. Điện thoại phải thấy được cây thước và băng đích.

::: figure fig:moi-lab-setup {fig=s15-11-lab-setup width=0.9}
Cách lắp đặt bài thực hành (không theo tỉ lệ). (a) Nhìn ngang. Đầu trên của tấm ván ở độ cao $h$, và các vật tựa vào phía trên dốc của một cây thước. Một vạch ngắn chỉ băng đích, cách mặt trước của các vật một khoảng $d$, và một gối đệm chặn các vật lại. (b) Nhìn từ trên: tấm ván dài $L$ và hai lon trong hai làn, tựa vào thước. Điện thoại đặt bên cạnh tấm ván, đối diện giữa quãng chạy. Hãy nhìn khung nhìn của điện thoại: nó bao gồm cả thước và băng đích.
:::

*Các bước.*

1. Ghi lại dự đoán của bạn. Xếp bốn vật theo thứ tự, và cho biết cuộn băng dính có thắng lon rỗng không.
2. Đo chiều dài $L$ của tấm ván và độ cao $h$ của đầu trên. Tìm $\sin\theta = h/L$.
3. Bắt đầu quay video. Đặt lon đầy và lon rỗng tựa vào phía trên dốc của thước, mỗi lon một làn.
4. Nhấc thước thẳng lên, thật nhanh. Ghi lại vật nào qua băng đích trước.
5. Cho cặp này đua ba lần, mỗi lần đổi làn cho nhau. Việc này cho thấy tấm ván có nghiêng về một bên hay không.
6. Cho quả cầu đua với cuộn băng dính ba lần theo cùng cách.
7. Cho hai vật thắng đua với nhau, rồi cho hai vật thua đua với nhau. Ghi lại thứ tự của cả bốn vật.
8. Mở video trong Tracker, và kiểm tra rằng Tracker dùng đúng tốc độ khung hình thật.
9. Với mỗi cuộc đua, chuyển tới khung hình đầu tiên mà thước nhấc lên. Sau đó chuyển tới khung hình mà mỗi vật tới băng đích.
10. Tìm mỗi thời gian từ lúc xuất phát tới lúc về đích. Sau đó tìm trung bình của ba thời gian của mỗi vật.
11. Tìm $I/(m r^2)$ của mỗi vật từ thời gian trung bình của nó, với @eq:moi-lab-ratio.

::: safety
Giữ tấm ván ở thấp, đầu dưới đặt trên sàn. Đặt một gối đệm hoặc một cuốn sách nặng quá đầu dưới để chặn, sao cho không vật nào lăn đi mất. Chỉ dùng lon đóng kín. Đừng mở lon vừa lăn, vì đồ uống có thể phun ra. Dọn sàn sau bài thực hành, để không ai giẫm phải quả cầu.
:::
:::

## Kết quả

Các số đọc trong mục này là số đọc mô phỏng: máy tính đã tạo ra chúng để cho thấy bài thực hành loại này cho kết quả gì. Máy lấy tấm ván dài \qty{1.50}{m} với đầu trên cao \qty{0.130}{m}, nên $\sin\theta = 0{,}0867$, sin của 5,0°. Quãng chạy từ thước tới băng đích dài \qty{1.20}{m}. Máy tính dùng $g = \const{g}$ và giải chuyển động của mỗi vật theo từng bước. Mỗi vật chịu lực cản lăn, một lực nhỏ ngược chiều chuyển động. Lực này bằng 0,2 phần trăm trọng lượng của vật, hoặc 0,4 phần trăm với quả cầu cao su. Mỗi vật cũng chịu lực cản của không khí, tăng theo bình phương tốc độ. Theo thứ tự trong bảng, các khối lượng là 345, 160, 80 và \qty{15}{g}. Diện tích mặt trước lần lượt là 76, 33, 25 và \qty{76}{cm^2}. Hệ số cản là một con số do hình dạng quyết định. Nó bằng 0,8 với các lon và cuộn băng dính, và bằng 0,5 với quả cầu. Sau đó máy tính thêm một độ phân tán khoảng \qty{0.02}{s}. Rồi máy làm tròn mỗi thời gian tới số khung hình nguyên ở 30 khung hình mỗi giây. Số đọc của chính bạn sẽ khác.

| Vật | Lần 1 (s) | Lần 2 (s) | Lần 3 (s) | Trung bình (s) |
| --- | --- | --- | --- | --- |
| lon đầy | 1,77 | 1,70 | 1,77 | 1,75 |
| quả cầu đặc | 2,07 | 2,03 | 2,00 | 2,03 |
| cuộn băng dính | 2,27 | 2,30 | 2,27 | 2,28 |
| lon rỗng | 2,37 | 2,43 | 2,43 | 2,41 |

: Thời gian mô phỏng của bốn vật trên quãng chạy \qty{1.20}{m}, mỗi vật ba lần, cùng với giá trị trung bình. {#tbl:moi-lab-times}

Trong các cuộc đua để xếp thứ tự, lon đầy thắng quả cầu với cách biệt khoảng \qty{31}{cm}. Cuộn băng dính thắng lon rỗng với cách biệt khoảng \qty{13}{cm}. Vậy thứ tự là lon đầy, quả cầu, cuộn băng dính và lon rỗng.

Với quả cầu, $g\sin\theta = \qty{9.81}{m/s^2} \times 0{,}0867 = \qty{0.850}{m/s^2}$, và @eq:moi-lab-ratio cho
$$ \frac{I}{m r^2} = \frac{\qty{0.850}{m/s^2} \times (\qty{2.03}{s})^2}{2 \times \qty{1.20}{m}} - 1 = 0.46 . $$
@tbl:moi-lab-ratio cho giá trị này với mọi vật, bên cạnh giá trị theo công thức, và @fig:moi-lab-plot vẽ các thời gian.

| Vật | $I/(m r^2)$, dự đoán | $t$, theo công thức (s) | $t$, trung bình (s) | $I/(m r^2)$, từ trung bình |
| --- | --- | --- | --- | --- |
| lon đầy | 0,04 | 1,71 | 1,75 | 0,08 |
| quả cầu đặc | 0,4 | 1,99 | 2,03 | 0,46 |
| cuộn băng dính | 0,79 | 2,25 | 2,28 | 0,84 |
| lon rỗng | 0,9 | 2,32 | 2,41 | 1,06 |

: Thời gian trung bình ở @tbl:moi-lab-times so với công thức, và giá trị $I/(m r^2)$ mà mỗi thời gian trung bình cho theo @eq:moi-lab-ratio. {#tbl:moi-lab-ratio}

::: figure fig:moi-lab-plot {fig=s15-11-lab-plot width=0.9}
Thời gian trung bình của mỗi vật trên quãng chạy \qty{1.20}{m} theo $I/(m r^2)$ dự đoán của nó (số đọc mô phỏng). Vạch sai số là \qty{0.03}{s}. Đường cong là công thức. Hãy nhìn các điểm: cả bốn điểm đều nằm trên đường cong, và lon rỗng nằm cao hơn cả. Trục thẳng đứng bắt đầu ở \qty{1.6}{s}.
:::

## Bài thực hành cho thấy điều gì

Thứ tự của cuộc đua là thứ tự của $I/(m r^2)$, như @sec:moi-rolling đã dự đoán. Lon đầy có khối lượng gấp hơn 20 lần lon rỗng, nhưng quả cầu và cuộn băng dính về đích ở giữa hai lon. Vậy cách khối lượng phân bố quyết định thứ tự, chứ không phải khối lượng.

Thời gian trung bình của lon đầy, quả cầu và cuộn băng dính lớn hơn công thức từ 1,5 đến 2,1 phần trăm. Trong @eq:moi-lab-ratio, thời gian có mặt dưới dạng bình phương. Vì vậy 2 phần trăm ở $t$ cho khoảng 4 phần trăm ở $1 + I/(m r^2)$. Kết quả là ba giá trị này đều lớn, thừa từ 0,04 đến 0,06. Lon rỗng chậm 4,1 phần trăm, và giá trị 1,06 của nó lớn hơn 1. Không vật nào lăn trên mép ngoài có thể có tỉ số lớn hơn vòng mỏng, với toàn bộ khối lượng ở vành. Vì vậy chính giá trị này cho thấy có sai số hệ thống.

Sai số của việc đo thời gian lớn đến đâu? Thời gian trung bình muộn \qty{0.03}{s} làm giá trị của quả cầu tăng 0,04, và của lon rỗng tăng 0,05. Sai số \qty{1}{mm} ở $h$ làm $\sin\theta$ thay đổi 0,8 phần trăm, và giá trị của lon rỗng thay đổi khoảng 0,02. Vậy việc đo thời gian gây ra sai số ngẫu nhiên chính.

Tuy vậy, sai số ngẫu nhiên đẩy một số giá trị lên và một số giá trị xuống. Ở đây cả bốn giá trị đều lớn. Vì vậy nguyên nhân là một sai số hệ thống. Tấm ván và các vật hơi bị ép lại ở chỗ chúng chạm nhau, nên mọi thời gian đều tăng một chút. Không khí cũng cản mỗi vật, và lực cản tăng theo bình phương tốc độ. Lon rỗng chỉ có khối lượng \qty{15}{g}, nên mặt dốc kéo nó xuống dọc tấm ván với lực chỉ \qty{0.013}{N}. Gần đích, lực cản lên nó khoảng \qty{0.003}{N}, bằng một phần tư lực kéo này. Các vật nặng hơn hầu như không chịu ảnh hưởng của không khí. Trên quãng chạy dài hơn, đồ uống trong lon đầy bắt đầu quay cùng lon, nên lon đầy càng bị tụt lại.

Các giá trị vẫn phân biệt được các vật. Cuộn băng dính thắng lon rỗng trong mọi lần chạy. Nhưng giá trị của chúng chênh nhau 0,22 trong bài thực hành, gấp đôi mức 0,11 của dự đoán. Lí do là không khí làm chậm lon rỗng nhẹ nhiều nhất. Ở 60 hoặc 240 khung hình mỗi giây, một khung hình ngắn hơn. Sai số của việc đo thời gian giảm theo cùng tỉ lệ.

Khối lượng có quyết định thứ tự không? Để kiểm tra, hãy cho một quả cầu đặc bằng cao su đua với một viên bi thép cùng cỡ. Chúng sẽ về đích gần như cùng lúc, như @ex:moi-two-cans dự đoán cho hai lon súp. Cao su mất năng lượng khi lăn nhiều hơn thép một chút.

::: check chk:moi-race-lab
1. Vì sao bài thực hành thả hai vật cùng lúc từ một cây thước, mà không đo thời gian riêng của từng vật?
2. Trên tấm ván có $\sin\theta = 0{,}100$, một trụ đặc lăn \qty{1.20}{m} từ trạng thái nghỉ trong \qty{1.95}{s}. Tìm $I/(m r^2)$ từ thời gian này.
3. Một điện thoại quay 30 khung hình mỗi giây. Một khung hình kéo dài bao lâu, và thời gian đo từ hai khung hình có thể lệch bao nhiêu?
4. Một cuộn băng dính có bán kính trong \qty{38}{mm} và bán kính ngoài \qty{60}{mm}. Tìm $I/(m r^2)$ của nó, và cho biết nó có thắng lon rỗng không.
5. Mọi giá trị $I/(m r^2)$ từ bài thực hành đều lớn hơn dự đoán một chút. Hãy nêu một lí do.
:::
