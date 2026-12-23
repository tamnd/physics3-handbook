---
title: "Thực hành: chiều cao của một cái cây"
source: content/F2-measurement-and-uncertainty/06-propagation/07-prp-height-lab.md
source_hash: "9998e585"
translator: agent
reviewed_by: ""
---

Bài thực hành này kiểm tra thiết kế của @sec:prp-design trên một vật thật. Bạn ngắm ngọn của một cái cây, hoặc nóc của một tòa nhà, từ ba khoảng cách bằng chức năng đo độ nghiêng của điện thoại. Ở mỗi khoảng cách, bạn tìm chiều cao và độ bất định chuẩn tổng hợp của nó theo định luật lan truyền, và xem khoảng cách nào cho độ bất định nhỏ nhất (@fig:prp-lab-setup).

::: figure fig:prp-lab-setup {fig=f2-06-lab-setup width=1}
Bố trí của bài thực hành. (a) Một cái cây trên mặt đất bằng phẳng, với ba chỗ đứng cách gốc cây 8, 15 và 40 m, đo dọc theo mặt đất bằng một thước dây. Từ mỗi chỗ đứng, một đường ngắm đi từ điện thoại ở độ cao của mắt $h_\mathrm{e}$ tới ngọn cây. (b) Chiếc điện thoại giữ ngang tầm mắt với cạnh dài dọc theo đường ngắm tới ngọn cây, và góc $\theta$ giữa cạnh đó và phương nằm ngang. (c) Phép thử số không: điện thoại nằm trên một cái bàn, được đọc, xoay ngược đầu, rồi đọc lại.
:::

Mô hình cộng độ cao của điện thoại so với mặt đất vào độ cao của ngọn cây so với điện thoại:
$$ H_\mathrm{tree} = h_\mathrm{e} + d \tan\theta . $$ {#eq:prp-height}
Các đầu vào là độ cao của mắt $h_\mathrm{e}$, khoảng cách $d$ dọc theo mặt đất tới điểm nằm dưới ngọn cây, và góc trung bình $\theta$ của năm lần ngắm. Độ bất định của góc có hai phần: độ tản của năm lần ngắm, theo loại A, và sai số của số không của phép đo độ nghiêng, theo loại B.

::: lab lab:prp-tree-height (Chiều cao của một cái cây) {kind=home kit=phone}
*Mục tiêu.* Đo chiều cao của một cái cây từ ba khoảng cách, tìm $u_\mathrm{c}$ ở mỗi khoảng cách theo định luật lan truyền, và so sánh khoảng cách tốt nhất với dự đoán của @eq:prp-best-angle.

*Dụng cụ.* Một chiếc điện thoại có ứng dụng hiển thị độ nghiêng của nó, như chức năng đo độ nghiêng của phyphox [@staacks2018]. Một thước dây dài từ 10 m trở lên, hoặc một sợi dây đánh dấu từng mét. Một cái bàn hoặc một sàn nhà phẳng. Một người bạn giúp được việc nhưng không bắt buộc.

*Các bước.*

1. Chọn một cái cây có ngọn rõ ràng, trên mặt đất bằng phẳng, với khoảng đất trống xung quanh rộng tới khoảng ba lần chiều cao của nó.
2. Đặt điện thoại nằm trên bàn và đọc độ nghiêng. Xoay ngược đầu nó tại cùng chỗ đó và đọc lại. Một nửa hiệu của hai số đọc là sai số của số không. Lặp lại hai lần, và lấy sai số lớn nhất bạn tìm được làm nửa độ rộng của một phân bố chữ nhật.
3. Đo độ cao của mắt bạn so với mặt đất, $h_\mathrm{e}$, tới khoảng 2 cm.
4. Đứng cách gốc cây khoảng 8 m, và đo $d$ bằng thước dây tới điểm trên mặt đất nằm dưới ngọn cây.
5. Giữ điện thoại ngang tầm mắt, với cạnh dài chỉ vào ngọn cây. Đọc góc. Hạ điện thoại xuống, nâng lên lại, và lặp lại để có tất cả năm lần ngắm.
6. Lặp lại các bước 4 và 5 ở khoảng 15 m và khoảng 40 m, hoặc ở ba khoảng cách mà góc gần 60, 45 và 20 độ.
7. Với mỗi khoảng cách, tìm góc trung bình $\bar{\theta}$, $s$ của nó, và $u(\theta)$ từ $s/\sqrt{5}$ và số không. Tìm $H_\mathrm{tree}$, ba thành phần và $u_\mathrm{c}$ theo @eq:prp-law. Thay đổi mỗi đầu vào $\pm u$ làm phép kiểm tra của @sec:prp-nonlinear.

::: safety
Ngắm từ vỉa hè, công viên hoặc khu vườn, không bao giờ từ lòng đường. Đứng yên khi ngắm: vừa lùi vừa ngước nhìn lên là cách người ta vấp ngã ở mép vỉa hè. Đừng trèo lên bất cứ thứ gì để nhìn rõ hơn.
:::
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc của mục này là số đọc mô phỏng, không phải một phép đo. Chúng được tính cho một cái cây có ngọn cao 16,50 m trên mặt đất bằng phẳng, được ngắm bởi một người có điện thoại ở $h_\mathrm{e} = \qty{1.50}{m}$. Mỗi lần ngắm tản 0,6 độ quanh góc thật và được làm tròn tới 0,1 độ. Thước dây trên cỏ được đọc tới $\pm 5$ cm, nên $u(d) = \qty{0.05}{m}/\sqrt{3} = \qty{0.0289}{m}$. Phép thử số không tìm được nhiều nhất 0,3 độ, nên số không đóng góp $0{,}3^\circ/\sqrt{3} = 0{,}173^\circ$ vào $u(\theta)$. Độ cao của mắt có $u(h_\mathrm{e}) = \qty{0.02}{m}$.

Năm góc ở mỗi khoảng cách, tính bằng độ:

| $d$ (m) | Các lần ngắm | $\bar{\theta}$ | $s$ | $u(\theta)$ |
| --- | --- | --- | --- | --- |
| 8,00 | 62,0; 62,5; 62,0; 62,8; 62,7 | 62,40 | 0,381 | 0,243 |
| 15,00 | 44,7; 45,8; 44,8; 45,3; 45,3 | 45,18 | 0,444 | 0,263 |
| 40,00 | 20,5; 20,8; 21,0; 19,4; 20,0 | 20,34 | 0,647 | 0,337 |

Ở đây $u(\theta) = \sqrt{s^2/5 + 0{,}173^2}$, tính bằng độ. Chẳng hạn ở 8 m, $H_\mathrm{tree} = 1{,}50 + 8{,}00 \times \tan 62{,}40^\circ = \qty{16.8026}{m}$. Các hệ số là $c_d = \tan\bar{\theta} = 1{,}9128$ và $c_\theta = d/\cos^2\bar{\theta} = \qty{37.271}{m/rad}$. Hệ số của $h_\mathrm{e}$ là 1. Bảng tổng hợp ở ba khoảng cách, tính bằng mét:

| $d$ (m) | $H_\mathrm{tree}$ | $u_{h_\mathrm{e}}$ | $u_d$ | $u_\theta$ | $u_\mathrm{c}$ |
| --- | --- | --- | --- | --- | --- |
| 8,00 | 16,803 | 0,020 | 0,055 | 0,158 | 0,169 |
| 15,00 | 16,595 | 0,020 | 0,029 | 0,139 | 0,143 |
| 40,00 | 16,328 | 0,020 | 0,011 | 0,268 | 0,269 |

Các bước $\pm u(\theta)$ khớp với $c_\theta u(\theta)$ trong phạm vi 1 phần trăm ở mọi khoảng cách, nên định luật đúng. @fig:prp-lab-results vẽ ba chiều cao.

::: figure fig:prp-lab-results {fig=f2-06-lab-results width=1}
Các số đọc mô phỏng của bài thực hành. (a) Năm lần ngắm ở mỗi khoảng cách dưới dạng các chấm theo khoảng cách, với góc trung bình là một vạch ngắn. (b) Ba chiều cao với các thanh sai số $\pm u_\mathrm{c}$, theo khoảng cách: 16,80 m ở 8 m, 16,59 m ở 15 m và 16,33 m ở 40 m. Chiều cao thật của mô phỏng, 16,50 m, là một đường nét đứt. (c) Các thành phần ở mỗi khoảng cách dưới dạng các nhóm cột: độ cao của mắt, khoảng cách và góc.
:::

## Bảng tổng hợp nói gì

Độ bất định nhỏ nhất ở 15 m, nơi góc là 45 độ, như @eq:prp-best-angle dự đoán. Ở 40 m, góc đóng góp gấp đôi: ở đây các lần ngắm tản nhiều hơn ở một góc thoải, và $2u(\theta)/\sin 2\theta$ lớn hơn. Ở 8 m, khoảng cách trở thành thành phần thứ hai, vì $c_d = \tan\theta$ gần bằng 2.

Mô phỏng biết chiều cao thật, 16,50 m. Ba kết quả lệch khỏi nó 0,30, 0,09 và $-0{,}17$ m, tức 1,8, 0,7 và 0,6 lần $u_\mathrm{c}$ của chúng. Đó là độ tản mà ta chờ đợi từ ba kết quả độc lập. Nhưng ba kết quả không độc lập. Chúng có chung độ cao của mắt và số không của phép đo độ nghiêng, nên các sai số của chúng tương quan, và không thể lấy trung bình chúng theo các quy tắc của chương này. Chương 7 xử lí các đầu vào chung, và Chương 8 kết hợp ba kết quả thành một giá trị.

Mô hình cũng bỏ sót một nguồn: nó giả thiết rằng ngọn cây nằm thẳng phía trên điểm mà bạn đo $d$ tới. Một cái cây nghiêng hay một tán lá rộng có thể làm ngọn cây dịch đi nửa mét. Sai số đó không nằm ở dòng nào của bảng tổng hợp, nên với một cái cây thật nó cần thêm một đầu vào nữa.

::: check chk:prp-lab
1. Ở 15 m, tìm thành phần của số không của phép đo độ nghiêng trong $u_\mathrm{c}$, tính bằng mét.
2. Vì sao $u_d$ giảm từ 0,055 m xuống 0,011 m khi khoảng cách tăng?
3. Ở 40 m, bạn sẽ cải thiện đầu vào nào trước, và bằng cách nào?
:::
