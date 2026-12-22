---
title: Đầu vào chiếm ưu thế
source: content/F2-measurement-and-uncertainty/05-uncertainty-budget/05-bdg-dominant.md
source_hash: "f945815e"
translator: agent
reviewed_by: ""
---

Trong bảng tổng hợp của @ex:bdg-g-steps, một đầu vào chiếm 97,8 phần trăm phương sai. Điều đó thường gặp, và nó suy ra từ chính quy tắc. Các bình phương cộng lại, nên một số hạng lớn tăng trọng số còn một số hạng nhỏ thì co lại. Một thành phần bằng một phần ba thành phần lớn nhất chỉ làm $u_\mathrm{c}$ tăng 5,4 phần trăm; một thành phần bằng một phần mười, 0,5 phần trăm. Năm số hạng từ 0,0080 m/s² trở xuống gộp lại chỉ nâng 0,0702 m/s² của $d$ lên 0,0710 m/s².

## Xếp hạng theo thành phần

Để tìm đầu vào chiếm ưu thế, hãy xếp hạng các thành phần $u_i(y)$, tất cả đều theo đơn vị của đầu ra. Đừng xếp hạng các độ bất định chuẩn $u(x_i)$ của các đầu vào. Chúng tính bằng milimét, mili giây, radian và các số thuần túy, và không thể so sánh với nhau. Biên độ có độ bất định tương đối lớn nhất trong sáu đầu vào, 4,8 phần trăm. Thế nhưng nó chỉ đóng góp 0,0017 m/s², vì thừa số $\theta_0^2/16$ làm nó ít quan trọng. Chu kì được biết tới 0,007 phần trăm, và đi vào dưới dạng bình phương: 0,014 phần trăm của $g$. Điều quan trọng là mỗi đầu vào làm đầu ra dịch đi bao xa.

## Một chiếc bút chì cho khối tâm

Số hạng chiếm ưu thế đến từ một lời đoán, và một lời đoán có thể được thay bằng một phép đo. Đặt điện thoại trong túi nằm phẳng trên một chiếc bút chì tròn, với bút chì nằm ngang qua cạnh dài của điện thoại. Lăn bút chì cho đến khi điện thoại thăng bằng. Khi đó khối tâm nằm phía trên đường tiếp xúc (@fig:bdg-pencil). Đánh dấu đường đó bằng một dải băng dính, và đọc khoảng cách của nó đến đỉnh của túi trên cùng thước dây đã đọc $\ell$.

::: figure fig:bdg-pencil {fig=f2-05-pencil width=0.9 interactive=pencil-balance}
Tìm khối tâm bằng một chiếc bút chì. (a) Chiếc điện thoại trong túi nằm ngang qua một chiếc bút chì tròn. Nó thăng bằng khi đường tiếp xúc đi qua phía dưới khối tâm của nó, đánh dấu bằng một dấu chữ thập. (b) Dịch sang trái 5 mm, điện thoại nghiêng về bên trái: trọng lực của nó tác dụng tại khối tâm, giờ nằm bên trái bút chì. Khoảng cách $d$ đi từ đỉnh của túi đến đường thăng bằng. Trong hình động, người đọc trượt điện thoại dọc theo bút chì và thấy nó nghiêng ở đâu.
:::

Điện thoại thăng bằng tại $d = \qty{96.0}{mm}$, cao hơn điểm giữa 4 mm. Điểm thăng bằng có thể được tìm trong phạm vi khoảng $\pm 2$ mm, vì điện thoại vẫn thăng bằng trên một khoảng ngắn. Hình chữ nhật đó cho 1,155 mm. Hai đầu của số đọc trên thước dây cho 0,408 mm, và cấp của thước dây cho 0,289 mm. Gộp lại, chúng cho $u(d) = \qty{1.258}{mm}$, bằng một phần năm lời đoán.

Với $d$ mới, các bước của @sec:bdg-combining cho $g = \qty{9.8085}{m/s^2}$ và $u_\mathrm{c}(g) = \qty{0.0187}{m/s^2}$, một độ bất định chuẩn tương đối $1{,}9 \times 10^{-3}$ (@fig:bdg-before-after). Giá trị dịch đi $-0{,}049$ m/s². Đó là 0,68 lần $u_\mathrm{c}$ cũ, đúng như mong đợi với một khối tâm mà lời đoán đã đặt thấp quá 4 mm. Chiếc bút chì làm bảng tổng hợp nhỏ đi gần bốn lần trong một phút. Nó không làm $d$ trở nên không đáng kể. Với 67 phần trăm phương sai, $d$ vẫn chiếm ưu thế, giờ đứng trước $r_\mathrm{g}^2$ với 18 phần trăm và $\ell$ với 11 phần trăm.

::: figure fig:bdg-before-after {fig=f2-05-before-after width=1 interactive=budget-bars}
Bảng tổng hợp của con lắc mô phỏng trước và sau khi dùng bút chì, dưới dạng các cột thành phần của $g$ tính bằng m/s² trên cùng một thang. (a) Trước: cột của $d$ đạt tới 0,070, và $u_\mathrm{c} = 0{,}071$. (b) Sau: cột của $d$ là 0,015, cột của $r_\mathrm{g}^2$ là 0,008 và cột của $\ell$ là 0,006, và $u_\mathrm{c} = 0{,}019$. Trong hình động, các thanh trượt đặt độ bất định của mỗi đầu vào, các cột và $u_\mathrm{c}$ thay đổi theo, và cột lớn nhất được đánh dấu.
:::

## Cần cải thiện gì tiếp theo

::: example ex:bdg-improve (Giảm một nửa thành phần thứ nhất hay thứ hai)
Sau khi dùng bút chì, ba thành phần lớn nhất của $u_\mathrm{c}(g) = \qty{0.018651}{m/s^2}$ là $d$ với 0,015303 m/s², $r_\mathrm{g}^2$ với 0,007943 m/s² và $\ell$ với 0,006081 m/s². Tìm $u_\mathrm{c}$ nếu bạn giảm một nửa thành phần của $d$, của $r_\mathrm{g}^2$ hoặc của $\ell$, từng cái một.

*Ước lượng.* Giảm một nửa $d$ loại bỏ ba phần tư của 67 phần trăm phương sai, tức một nửa phương sai. Giảm một nửa $r_\mathrm{g}^2$ loại bỏ ba phần tư của 18 phần trăm, khoảng một phần bảy.

*Giải.* Giảm một nửa một thành phần loại bỏ $\tfrac34 u_i^2(g)$ khỏi $u_\mathrm{c}^2(g)$. Với $d$,
$$ u_\mathrm{c} = \sqrt{0.018651^2 - \tfrac34 \times 0.015303^2}\ \mathrm{m/s^2} = \qty{0.01312}{m/s^2} , $$
lợi được 30 phần trăm. Với $r_\mathrm{g}^2$, cùng bước đó cho 0,01734 m/s², lợi được 7 phần trăm, và với $\ell$ cho 0,01789 m/s², lợi được 4 phần trăm.

*Kiểm tra.* Các mức lợi đi theo các tỉ phần, như ước lượng đã nói, và @fig:bdg-returns cho thấy chúng ở hệ số 2. Ngay cả khi loại bỏ hoàn toàn $d$ vẫn còn 0,0107 m/s²: mức sàn do năm đầu vào kia đặt ra.
:::

@fig:bdg-returns cho thấy quy luật chung. Mỗi đầu vào được cải thiện theo một hệ số tăng dần làm $u_\mathrm{c}$ giảm nhanh lúc đầu, rồi tiến dần về mức sàn của các đầu vào khác. Lần chia đôi đầu tiên cho đầu vào chiếm ưu thế đáng giá nhất, còn lần chia đôi thứ mười gần như không đáng giá gì.

::: figure fig:bdg-returns {fig=f2-05-returns width=0.9}
Lợi ích giảm dần cho con lắc mô phỏng sau khi dùng bút chì. Độ bất định chuẩn tổng hợp của $g$ theo hệ số chia độ bất định của một đầu vào, từ 1 đến 10 trên một trục logarit. Ba đường cong được vẽ: cho $d$, giảm từ 0,0187 m/s² về phía 0,0107 m/s²; cho $r_\mathrm{g}^2$, về phía 0,0169 m/s²; và cho $\ell$, về phía 0,0176 m/s². Một đường nét đứt đánh dấu mục tiêu 1 phần 1000, tức 0,0098 m/s².
:::

## Khi nào dừng lại

Hãy dừng lại khi kết quả đáp ứng mục đích của nó. Mục tiêu của Chương 1 là 1 phần 1000, ở đây là $\qty{0.0098}{m/s^2}$, và @fig:bdg-returns cho thấy không một đầu vào đơn lẻ nào đạt được nó. Chia $u(d)$ cho 4 và $u(r_\mathrm{g}^2)$ cho 2 cho 0,0090 m/s², dưới mục tiêu. Với $d$, điều đó có nghĩa là một cạnh sắc hơn một chiếc bút chì tròn. Với $r_\mathrm{g}^2$, nó có nghĩa là một phép đo thay cho tấm đồng chất: bấm giờ điện thoại như một con lắc quanh một điểm thứ hai, như @exr:bdg-radius-gyration chỉ ra.

Cũng hãy dừng lại khi bước tiếp theo tốn nhiều hơn cái nó đem lại. Vượt quá mức sàn của các đầu vào khác, một $d$ tốt hơn không mua được gì. Khi đó bảng tổng hợp đã nói cho bạn việc tiếp theo: cải thiện đầu vào giờ là lớn nhất.

::: check chk:bdg-dominant
1. Hai thành phần là 0,040 và 0,010. Thành phần nhỏ làm $u_\mathrm{c}$ tăng bao nhiêu phần trăm so với thành phần lớn?
2. Một đầu vào có độ bất định chuẩn tương đối 5 phần trăm, và một đầu vào khác 0,01 phần trăm. Từ đó bạn có thể biết đầu vào nào chiếm ưu thế không? Bạn cần thêm gì?
3. Trong @ex:bdg-improve, $u_\mathrm{c}$ bằng bao nhiêu nếu bạn giảm một nửa cả $d$ lẫn $r_\mathrm{g}^2$?
:::
