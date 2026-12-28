---
title: "Thực hành: cái thang bằng thước kẻ"
source: content/S15-energy-momentum-and-rotation/09-torque-and-balance/07-trq-ladder-lab.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Bạn có thể kiểm tra @eq:trq-ladder mà không cần cái thang thật không? Cây thước kẻ dựa vào một chiếc hộp nặng là một cái thang nhỏ. Thước trượt trên mặt bàn như thang trượt trên sàn. Bạn tìm $\mu_s$ từ vị trí mà thước bắt đầu trượt. Sau đó bạn dán đồng xu ở phần dưới hoặc phần trên của thước, rồi làm lại.

## Thước kẻ có đồng xu

Chân thước đặt cách hộp một khoảng $d$, còn đầu trên chạm vào hộp ở độ cao $h$, @fig:trq-lab-forces. Ở đây $\theta$ là góc giữa thước và mặt bàn, nên $\tan\theta = h/d$. Các lực giống như ở @sec:trq-ladder. Đồng xu làm trọng tâm dời tới vị trí cách chân thước một phần $f$ của chiều dài thước. Với thước không có đồng xu, $f = 1/2$.

Đối với chân thước, như ở @der:trq-ladder, trọng lượng có cánh tay đòn $f d$, còn lực đẩy của hộp có cánh tay đòn $h$. Vậy $F_W h = F_g f d$, trong khi $F_N = F_g$ và $F_{f,s} = F_W$. Thước trượt khi $F_{f,s}$ đạt tới $\mu_s F_N$, nên lúc trượt
$$ \mu_s = \frac{f d}{h} . $$ {#eq:trq-ruler}
Với $f = 1/2$, đây chính là @eq:trq-ladder tại giới hạn. Đồng xu ở trên làm $f$ tăng, và thước trượt ở góc dốc hơn, nhưng $\mu_s$ phải giữ nguyên.

::: figure fig:trq-lab-forces {fig=s15-09-lab-forces width=0.6}
Thước kẻ có đồng xu gần đầu trên, lúc bắt đầu trượt, với bốn lực và trục quay ở chân thước. Hãy nhìn các cánh tay đòn: $f d$ của trọng lượng và $h$ của lực đẩy của hộp.
:::

Hãy đo $h$ và $d$, không đo góc. Đọc tới \qty{1}{mm}, chúng cho $\mu_s$ chính xác tới khoảng 0,003. Thước đo góc đọc tới \qty{1}{°} chỉ cho độ chính xác 0,014.

## Bài thực hành

::: lab lab:trq-ladder (Cái thang bằng thước kẻ) {kind=home kit=kitchen}
*Mục tiêu.* Tìm $\mu_s$ giữa thước kẻ và mặt bàn từ vị trí mà thước bắt đầu trượt, với đồng xu đặt theo ba cách.

*Dụng cụ.* Thước kẻ \qty{30}{cm}, hai đồng xu giống nhau và một bút chì tròn. Một chiếc hộp cao hơn thước và chứa đầy sách, hoặc một bức tường. Một túi nhựa đựng tài liệu, thước dây, băng dính và một mặt bàn sạch, khô.

*Lắp đặt.* Lắp đặt như ở @fig:trq-lab-setup. Dán túi nhựa nằm phẳng trên mặt hộp. Dán thước dây nằm phẳng trên mặt bàn, vuông góc với hộp, vạch 0 ở mặt hộp.

::: figure fig:trq-lab-setup {fig=s15-09-lab-setup width=0.9}
Cách lắp đặt bài thực hành (không theo tỉ lệ). (a) Nhìn từ bên cạnh: thước kẻ dựa vào tấm nhựa, chân thước đặt trên thước dây. (b) Nhìn từ trên xuống. Hãy nhìn cạnh của thước kẻ: nó nằm dọc theo thước dây, vuông góc với hộp.
:::

*Các bước.*

1. Ghi lại dự đoán của bạn. Đồng xu gần đầu trên làm thước trượt ở góc dốc hơn hay thoải hơn?
2. Đặt thước thăng bằng ngang trên bút chì (@sec:cmo-balance). Đo điểm cân bằng $x_b$ từ đầu thước, không đo từ vạch 0. Khi đó $f = x_b/L$, với $L$ là chiều dài toàn bộ thước.
3. Đặt chân thước trên thước dây, cạnh thước nằm dọc theo thước dây. Dựa đầu trên vào tấm nhựa ở khoảng \qty{70}{°}, rồi nhẹ nhàng buông tay.
4. Nhấc thước lên, đặt chân thước ra xa thêm \qty{2}{mm}, dựa lại và chờ \qty{5}{s}. Đừng bao giờ đẩy chân thước dọc theo mặt bàn, vì khi đó tay bạn làm nó trượt.
5. Làm lại bước 4 cho tới khi chân thước trượt ra và thước đổ. Nếu thước xoay lệch khỏi thước dây, hãy đặt lại.
6. Đọc $d$ và $h$ tới \qty{1}{mm} ở vị trí cuối cùng mà thước còn đứng được. Kiểm tra rằng $h^2 + d^2$ gần bằng $L^2$.
7. Làm các bước 3 đến 6 năm lần. Mỗi lần bắt đầu ở khoảng \qty{1}{cm} trước vị trí trượt lần trước.
8. Dán hai đồng xu chồng lên nhau, nằm phẳng trên mặt trên của thước, tâm cách đầu chân thước \qty{4.0}{cm}. Làm các bước 2 đến 7.
9. Dời đồng xu tới vị trí cách đầu chân thước \qty{27.0}{cm}, rồi làm các bước 2 đến 7.
10. Tìm $\mu_s = f d/h$ cho mỗi lần đo. Với mỗi loạt, tìm trung bình và nửa khoảng biến thiên (@sec:msr-how-sure).
11. Gỡ túi nhựa ra, và làm một loạt với thước không có đồng xu dựa vào mặt hộp trần.

::: safety
Cái thang của bài thực hành này là cây thước kẻ dựa vào hộp. Không ai trèo lên thang thật cho bài thực hành này, kể cả để kiểm tra quy tắc 75 độ của @sec:trq-ladder. Cái thang bị trượt sẽ làm người trèo bị thương.
:::
:::

Hãy dùng hộp cao hơn thước, vì lực đẩy từ cạnh trên của hộp không nằm ngang. Thước đẩy vào hộp với lực nhiều nhất khoảng \qty{0.12}{N}. Hộp đầy sách dễ dàng chịu được lực này, nhưng hộp rỗng có thể bị trượt. Lực ma sát nghỉ tăng theo thời gian vật nằm yên [@persson2000]. Vì vậy mỗi lần hãy chờ đúng \qty{5}{s} như nhau, và đừng bao giờ gõ vào bàn.

## Kết quả

Các số đọc trong mục này là số đọc mô phỏng: máy tính đã tạo ra chúng để cho thấy bài thực hành loại này cho kết quả gì. Máy lấy thước kẻ dài \qty{31.0}{cm}, nặng \qty{20}{g}, hai đồng xu mỗi đồng \qty{5}{g}, và $\mu_s = 0{,}40$ với độ phân tán 0,015 giữa các lần đo. Số đọc của chính bạn sẽ khác.

| Lần đo | $d$ (cm) | $h$ (cm) | $\mu_s = d/(2h)$ |
| --- | --- | --- | --- |
| 1 | 19,4 | 24,2 | 0,401 |
| 2 | 19,0 | 24,5 | 0,388 |
| 3 | 19,4 | 24,2 | 0,401 |
| 4 | 19,0 | 24,5 | 0,388 |
| 5 | 18,4 | 25,0 | 0,368 |

: Số đọc mô phỏng với thước không có đồng xu, $f = 0{,}500$, ở vị trí cuối cùng mà thước còn đứng được. {#tbl:trq-lab-plain}

Trung bình của năm giá trị là 0,389, và nửa khoảng biến thiên của chúng là $(0{,}401 - 0{,}368)/2 = 0{,}017$. Vậy thước không có đồng xu cho $\mu_s = 0{,}39 \pm 0{,}02$ (@sec:msr-how-sure).

| Loạt | $f$ | $\mu_s$ của năm lần đo | Trung bình | Kết quả | Góc trượt |
| --- | --- | --- | --- | --- | --- |
| Không có đồng xu | 0,500 | 0,401; 0,388; 0,401; 0,388; 0,368 | 0,389 | 0,39 ± 0,02 | \qty{52}{°} |
| Đồng xu ở dưới | 0,377 | 0,400; 0,409; 0,400; 0,402; 0,359 | 0,394 | 0,39 ± 0,03 | \qty{44}{°} |
| Đồng xu ở trên | 0,623 | 0,382; 0,399; 0,387; 0,378; 0,415 | 0,392 | 0,39 ± 0,02 | \qty{58}{°} |

: Kết quả mô phỏng của ba loạt. Góc trượt tính từ $\tan\theta = f/\mu_s$, với giá trị trung bình. {#tbl:trq-lab-sets}

::: figure fig:trq-lab-plot {fig=s15-09-lab-plot width=0.9}
Các giá trị mô phỏng của $\mu_s$, năm lần đo trong mỗi loạt, với kết quả của mỗi loạt và độ bất định. Đường nét đứt là giá trị 0,40 mà máy tính đã dùng. Hãy nhìn ba kết quả: chúng khớp nhau, dù góc trượt khác nhau.
:::

## Bài thực hành cho thấy điều gì

Cả ba loạt đều cho 0,39 trong phạm vi độ bất định, trong khi góc trượt thay đổi tới \qty{14}{°}, @fig:trq-lab-plot. Vậy $\mu_s$ thuộc về cặp thước kẻ và mặt bàn. Còn góc trượt phụ thuộc vào chỗ đặt của trọng lượng, như với người trèo ở @ex:trq-ladder-climber. Các kết quả hơi thấp, vì mỗi số đọc là vị trí cuối cùng mà thước còn đứng được. Vị trí trượt thật nằm xa hơn tới \qty{2}{mm}, tức là tới khoảng 0,007 theo $\mu_s$, và trung bình khoảng một nửa số đó.

Mặt hộp trần ở bước 11 thêm lực ma sát ở đầu trên, giúp giữ thước đứng. Vì vậy $\mu_s$ tính được lớn quá mức. Với hệ số ma sát 0,20 ở mặt hộp, mô hình cho 0,43 với thước không có đồng xu. Với đồng xu ở dưới và ở trên, mô hình cho 0,46 và 0,42. Loạt đồng xu ở dưới cho thấy rõ nhất. Khi đó thước đứng thoải nhất, nên lực ma sát ở đầu trên có cánh tay đòn dài nhất.

Tấm nhựa cũng không nhẵn hoàn toàn. Với hệ số ma sát 0,10 ở đầu trên, mô hình cho 0,42 với thước không có đồng xu. Với đồng xu ở dưới và ở trên, mô hình cho 0,43 và 0,41. Trong phạm vi độ bất định, bạn khó mà thấy được điều này.

::: check chk:trq-ladder-lab
1. Thước không có đồng xu trượt khi chân thước cách hộp \qty{18.0}{cm} và đầu trên cao \qty{25.0}{cm}. Tìm $\mu_s$.
2. Vì sao bạn nhấc thước lên rồi đặt xuống xa hơn, mà không đẩy chân thước dọc theo mặt bàn?
3. Với đồng xu ở trên, $f = 0{,}62$, trên mặt bàn có $\mu_s = 0{,}40$. Thước trượt khi hợp với mặt bàn góc bao nhiêu?
4. Một người bạn không dùng túi nhựa. Khi đó mặt hộp nhám. Các giá trị $\mu_s$ đo được quá lớn hay quá nhỏ? Loạt nào cho thấy rõ nhất?
5. Năm lần đo cho 0,41, 0,37, 0,43, 0,40 và 0,39. Viết $\mu_s$ kèm độ bất định.
:::
