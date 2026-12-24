---
title: "Thực hành: mặt phẳng nghiêng so với nâng thẳng"
source: content/S15-energy-momentum-and-rotation/02-work-done-by-a-force/05-wrk-ramp-lab.md
source_hash: "4a932cbb"
translator: agent
reviewed_by: ""
---

@ex:wrk-ramps cho thấy mặt phẳng nghiêng nhẵn cần cùng công như nâng thẳng lên. Không mặt phẳng nghiêng thật nào nhẵn hoàn toàn. Trong bài thực hành này, bạn kéo túi sách lên tấm ván bằng cân treo hành lý. Rồi bạn so sánh công này với công nâng túi thẳng lên. Phần chênh lệch là công chống lại lực ma sát.

## Bài thực hành

::: lab lab:wrk-ramp (Mặt phẳng nghiêng so với nâng thẳng) {kind=home kit=kitchen}
*Mục tiêu.* Đo công kéo túi lên tấm ván ở bốn độ nghiêng, và công nâng túi lên cùng các độ cao đó. Tìm xem tấm ván cần thêm bao nhiêu công, khi có và khi không có tấm nhựa nhẵn dưới túi. Rồi từ đó tìm $\mu_k$.

*Dụng cụ.* Cân treo hành lý hoặc lực kế lò xo đo được ít nhất \qty{20}{N}. Túi vải đựng vài quyển sách, khối lượng từ \qty{1.5}{kg} tới \qty{2}{kg}. Tấm ván cứng dài khoảng \qty{1.5}{m}, chẳng hạn tấm kệ. Một chồng sách. Thước dây. Tấm nhựa nhẵn, chẳng hạn túi đựng rác được cắt mở ra, và băng dính giấy. Sổ và bút.

*Lắp đặt.* @fig:wrk-lab-setup vẽ cách lắp đặt. Kẻ vạch ngang tấm ván, cách đầu dưới $L = \qty{1.200}{m}$. Đặt đầu dưới tựa trên sàn, còn chỗ vạch tựa trên chồng sách. Nhiều cân treo hành lý cho số đọc bằng kilôgam. Khi đó hãy nhân mỗi số chỉ với $g = \qty{9.81}{m/s^2}$ để được niutơn.

::: figure fig:wrk-lab-setup {fig=s15-02-lab-setup width=0.9}
Cách lắp đặt bài thực hành (không theo tỉ lệ). Đầu dưới của tấm ván tựa trên sàn, còn chỗ vạch tựa trên chồng sách, ở độ cao $h$. Bàn tay kéo túi lên tấm ván bằng cân treo hành lý giữ dọc theo tấm ván.
:::

*Các bước.*

1. Trước khi đo, hãy ghi dự đoán của bạn. Kéo túi lên tấm ván cần nhiều công hơn, ít công hơn hay bằng công nâng túi lên?
2. Treo túi vào cân, rồi nâng chậm túi lên với tốc độ không đổi. Ghi số chỉ $F_\text{lift}$. Số chỉ này bằng trọng lượng của túi.
3. Đặt vạch cao khoảng \qty{20}{cm} so với sàn. Đo độ cao $h$ từ sàn tới mặt dưới của tấm ván ở chỗ vạch.
4. Đặt túi ở đầu dưới của tấm ván. Kéo túi lên tới vạch với tốc độ chậm và đều, giữ cân dọc theo tấm ván. Đọc số chỉ của cân khi túi đang chuyển động, không đọc lúc bắt đầu kéo. Làm ba lần, và ghi số chỉ trung bình $F$.
5. Dán tấm nhựa phẳng dọc theo tấm ván, rồi lặp lại bước 4 với túi đặt trên tấm nhựa. Sau đó gỡ tấm nhựa ra.
6. Lặp lại các bước từ 3 đến 5 với các độ cao gần 30, 40 và \qty{50}{cm}.
7. Với mỗi độ cao, tìm công nâng túi, $W_\text{lift} = F_\text{lift}\,h$, và công kéo túi lên tấm ván, $W_\text{board} = F L$.
8. Vẽ đồ thị $W_\text{board}$ theo $W_\text{lift}$ cho cả hai bề mặt, và vẽ đường thẳng mà trên đó hai công bằng nhau.

::: safety
Giữ tấm ván ở thấp, với đầu dưới tựa trên sàn, và xếp sách phẳng để chồng sách không thể đổ. Dùng túi có khối lượng không quá \qty{3}{kg}. Kéo chậm và đều, giữ cân thẳng hàng với tấm ván, để túi không thể giật tuột khỏi cân và rơi xuống. Không đứng lên tấm ván.
:::
:::

Đọc số chỉ của cân khi túi chuyển động với tốc độ không đổi. Lúc bắt đầu, túi phải tăng tốc, và khi đó cân chỉ lớn hơn lực kéo lúc kéo đều. Kéo giật cục làm kim dao động, nên hãy lấy điểm giữa của khoảng dao động, và lặp lại mỗi lần kéo.

## Kết quả

Các số đọc trong mục này là số đọc mô phỏng. Máy tính tạo ra chúng để cho thấy bài thực hành loại này cho kết quả ra sao. Máy lấy túi \qty{1.80}{kg}, vạch ở $L = \qty{1.200}{m}$ và $g = \qty{9.81}{m/s^2}$. Máy lấy $\mu_k = 0{,}30$ cho túi trên tấm ván trần và $\mu_k = 0{,}12$ cho túi trên tấm nhựa. Máy cộng độ phân tán khoảng \qty{2}{mm} vào mỗi độ cao và khoảng \qty{0.15}{N} vào mỗi số chỉ. Rồi máy làm tròn các số chỉ tới \qty{0.1}{N}. Số đọc của chính bạn sẽ khác.

Lần nâng chậm cho $F_\text{lift} = \qty{17.7}{N}$. Bảng dưới đây cho các số đọc mô phỏng ở bốn độ cao, với các công tính bằng jun. Công thêm là $W_\text{board} - W_\text{lift}$.

| $h$ (m) | 0,200 | 0,301 | 0,398 | 0,502 |
| --- | --- | --- | --- | --- |
| $W_\text{lift}$ (J) | 3,54 | 5,33 | 7,04 | 8,89 |
| $F$, tấm ván trần (N) | 8,3 | 9,4 | 11,0 | 12,1 |
| $W_\text{board}$, tấm ván trần (J) | 9,96 | 11,28 | 13,20 | 14,52 |
| công thêm, tấm ván trần (J) | 6,42 | 5,95 | 6,16 | 5,63 |
| $F$, tấm nhựa (N) | 5,1 | 6,3 | 7,9 | 9,4 |
| $W_\text{board}$, tấm nhựa (J) | 6,12 | 7,56 | 9,48 | 11,28 |
| công thêm, tấm nhựa (J) | 2,58 | 2,23 | 2,44 | 2,39 |

@fig:wrk-lab-plot vẽ công kéo túi lên tấm ván theo công nâng túi. Mọi điểm đều nằm phía trên đường nét đứt ứng với hai công bằng nhau. Các điểm của tấm ván trần cao hơn đường này khoảng \qty{6}{J}, còn các điểm của tấm nhựa cao hơn khoảng \qty{2.4}{J}.

::: figure fig:wrk-lab-plot {fig=s15-02-lab-plot width=1}
Các số đọc của bài thực hành (số đọc mô phỏng). Công kéo túi lên tấm ván được vẽ theo công nâng túi lên cùng độ cao. Chấm tròn: tấm ván trần. Hình vuông: tấm nhựa. Đường nét đứt ứng với hai công bằng nhau. Hãy nhìn khoảng cách giữa mỗi nhóm điểm và đường nét đứt.
:::

::: example ex:wrk-lab (Lực ma sát từ công thêm)
Dùng các kết quả để tìm $\mu_k$ của túi trên tấm ván trần.

*Ước lượng.* Công thêm khoảng \qty{6}{J} trên \qty{1.2}{m}, nên lực ma sát khoảng \qty{5}{N}. Trọng lượng khoảng \qty{18}{N}, nên $\mu_k$ gần $5/18$, khoảng 0,3.

*Mô hình.* Túi chuyển động với tốc độ không đổi, nên tổng công lên túi bằng không (@sec:wrk-net-work). Ba lực thực hiện công: lực kéo thực hiện $W_\text{board}$, trọng lực thực hiện $-W_\text{lift}$, và lực ma sát thực hiện $-F_{f,k}L$. Phản lực pháp tuyến không thực hiện công. Vậy công thêm là công chống lại lực ma sát:
$$ W_\text{board} - W_\text{lift} = F_{f,k}\,L = \mu_k F_\text{lift}\cos\alpha\,L , $$
vì phản lực pháp tuyến của tấm ván là $F_g\cos\alpha$ (@eq:fan-normal).

*Một hàng.* Ở $h = \qty{0.301}{m}$, $\sin\alpha = h/L = 0{,}2508$ và $\cos\alpha = 0{,}968$. Khi đó
$$ \mu_k = \frac{\qty{5.95}{J}}{\qty{17.7}{N} \times 0.968 \times \qty{1.200}{m}} = 0.29 . $$

*Mọi hàng.* Làm cùng các bước cho bốn hàng, ta được 0,31; 0,29; 0,31 và 0,29, trung bình là 0,30.

Đơn vị: jun chia cho niutơn nhân mét thì không có đơn vị, đúng như hệ số ma sát phải vậy.

Kiểm tra: giá trị trung bình khớp với giá trị 0,30 mà máy tính đã dùng. Làm cùng các bước cho tấm nhựa, ta được trung bình 0,12, cũng là giá trị đã dùng.
:::

## Bài thực hành cho thấy điều gì

Kéo túi lên tấm ván luôn cần nhiều công hơn nâng túi lên cùng độ cao. Công thêm dùng để thắng lực ma sát, và trên tấm ván trần nó khoảng \qty{6}{J} ở mỗi độ nghiêng. Trên tấm nhựa, công thêm giảm xuống khoảng \qty{2.4}{J}, và hai công gần nhau hơn. Nếu hoàn toàn không có ma sát, các điểm sẽ nằm trên đường nét đứt, như @ex:wrk-ramps đã cho thấy với mặt phẳng nghiêng nhẵn.

Theo lí thuyết, công thêm phải giảm một chút khi tấm ván dốc hơn, vì phản lực pháp tuyến giảm theo $\cos\alpha$. Từ độ nghiêng thấp nhất tới cao nhất, $\cos\alpha$ giảm từ 0,986 xuống 0,908, tức 8 %. Độ phân tán của các số đọc che mất thay đổi nhỏ này.

Ba hiệu ứng có thể làm mọi số đọc thay đổi theo cùng một kiểu. Chúng là sai số hệ thống.

- Lực kéo xiên góc so với tấm ván có thành phần vuông góc với tấm ván. Thành phần này nâng túi lên một chút và làm giảm lực ma sát. Cân vẫn chỉ toàn bộ lực kéo, nhưng chỉ thành phần dọc theo tấm ván thực hiện công trên quãng đường $L$, nên $F L$ lớn hơn công thật của lực kéo.
- Lực kéo làm túi tăng tốc cho số chỉ cao hơn lực kéo lúc kéo đều. Chỉ đọc số chỉ của cân khi túi chuyển động đều.
- Tấm ván bị cong dưới túi thì không thẳng, nên độ nghiêng của tấm ván hơi khác $h/L$.

::: check chk:wrk-ramp-lab
1. Vì sao túi phải chuyển động với tốc độ không đổi khi bạn đọc số chỉ của cân?
2. Cân treo hành lý chỉ \qty{1.25}{kg}. Tìm lực kéo tính bằng niutơn.
3. Trong các số đọc mô phỏng, tấm ván trần ở $h = \qty{0.502}{m}$ cho $F = \qty{12.1}{N}$. Tìm công kéo túi lên tấm ván và công thêm.
4. Vì sao các điểm của tấm nhựa nằm gần đường nét đứt hơn các điểm của tấm ván trần?
5. Với tấm ván nhẵn hoàn toàn, các điểm ở @fig:wrk-lab-plot sẽ nằm ở đâu?
:::
