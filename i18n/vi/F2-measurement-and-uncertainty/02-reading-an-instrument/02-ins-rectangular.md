---
title: Phân bố chữ nhật
source: content/F2-measurement-and-uncertainty/02-reading-an-instrument/02-ins-rectangular.md
source_hash: "46609a7a"
translator: agent
reviewed_by: ""
---

Một số đọc với nửa độ rộng $a$ nói rằng giá trị nằm giữa $r - a$ và $r + a$. Nó chưa nói sai số có khả năng lớn đến đâu. Để biết điều đó, bạn cần một mô hình cho cách các giá trị có thể trải ra trên khoảng, và một con số duy nhất tóm tắt độ trải đó.

Con số đó là **độ bất định chuẩn**: độ bất định của một kết quả viết dưới dạng một độ lệch chuẩn [@jcgm2008gum]. Tiêu chuẩn TCVN 6165:2009 gọi độ bất định là *độ không đảm bảo đo* và độ bất định chuẩn là *độ không đảm bảo đo chuẩn*. Độ lệch chuẩn là căn bậc hai của phương sai, tức trung bình của bình phương khoảng cách đến tâm (math3:P1, Chương 4). Nó là đồng tiền chung của GUM, vì phương sai của các sai số độc lập cộng được với nhau (Chương 5 và 6), còn nửa độ rộng của các khoảng thì không.

## Mọi giá trị đều có khả năng như nhau

Giả sử bạn chỉ biết giá trị nằm trong khoảng, và không biết điều gì làm một phần của khoảng có khả năng hơn phần khác. Khi đó GUM gán cho mọi giá trị trong khoảng cùng một mật độ xác suất [@jcgm2008gum]. Đó là **phân bố chữ nhật**, còn gọi là phân bố đều. Mật độ của nó là
$$ p(x) = \frac{1}{2a} \quad \text{với } r - a \le x \le r + a , $$
và bằng không ở ngoài, để diện tích dưới nó bằng 1 (@fig:ins-rectangular). Do đối xứng, giá trị trung bình là tâm $r$. Phương sai là
$$ u^2 = \int_{r-a}^{r+a} (x - r)^2 \, \frac{1}{2a} \, \mathrm{d}x = \frac{1}{2a} \cdot \frac{2a^3}{3} = \frac{a^2}{3} , $$
nên độ bất định chuẩn là
$$ u = \frac{a}{\sqrt{3}} \approx 0.577\, a . $$ {#eq:ins-rectangular}
Với một màn hiển thị làm tròn, với $a = \delta x/2$, điều này cho $u = \delta x/\sqrt{12} \approx 0{,}29\, \delta x$.

::: figure fig:ins-rectangular {fig=f2-02-rectangular width=1}
Phân bố chữ nhật có nửa độ rộng $a$ quanh số đọc $r$. Chiều cao của nó là $1/(2a)$, nên diện tích của nó bằng 1. Dải từ $r - u$ đến $r + u$, với $u = a/\sqrt{3}$, được tô màu và chứa 57,7 phần trăm diện tích. Dải từ $r - 2u$ đến $r + 2u$ rộng hơn hình chữ nhật và chứa toàn bộ diện tích.
:::

## Độ bất định chuẩn bao được những gì

Với phân bố chữ nhật, khoảng $r \pm u$ là một phần $2u/(2a) = 1/\sqrt{3}$ của toàn bộ độ rộng, nên nó chứa 57,7 phần trăm xác suất. Khoảng $r \pm 2u$ rộng hơn hình chữ nhật, vì $2/\sqrt{3} = 1{,}15$, và nó chứa toàn bộ xác suất. Với phân bố chuẩn của Chương 4, cũng các khoảng đó chứa 68 phần trăm và 95 phần trăm. Vậy xác suất trong $\pm u$ phụ thuộc vào dạng phân bố. Độ bất định chuẩn đo độ trải theo cùng một cách cho mọi dạng, và Chương 13 biến nó thành một khoảng có xác suất đã nêu.

@eq:ins-rectangular dựa trên ba điều kiện. Giá trị phải chắc chắn nằm trong khoảng: các biên là cứng, như với một màn hiển thị làm tròn. Không có gì được ưu tiên một phần của khoảng hơn phần khác. Và khoảng phải có tâm tại số đọc; nếu không, như với một màn hiển thị cắt bỏ chữ số, hãy hiệu chính số đọc về tâm trước. Khi bạn biết nhiều hơn các biên, một dạng khác phù hợp hơn (@sec:ins-other-shapes). Khi bạn biết ít hơn, và chính các biên chỉ là phỏng đoán, @sec:ins-type-b nói cần làm gì.

::: example ex:ins-ruler (Một độ dài trên thước)
Một mảnh bìa nằm dọc một cái thước có vạch chia mỗi milimét. Một đầu ép vào một cái chặn ở vạch không của thước. Đầu kia nằm giữa các vạch 23 mm và 24 mm, gần 23 hơn. Tìm độ bất định chuẩn của số đọc 23 mm.

*Ước lượng.* Giá trị nằm trong khoảng nửa milimét quanh 23 mm, nên độ bất định chuẩn là vài phần mười milimét.

*Nửa độ rộng.* Đọc đến vạch gần nhất, nửa độ rộng là $a = 0{,}5$ mm. Cái chặn cố định điểm không, nên chỉ có một đầu được đọc.

*Độ bất định chuẩn.* Theo @eq:ins-rectangular,
$$ u = \frac{\qty{0.5}{mm}}{\sqrt{3}} = \qty{0.289}{mm} , $$
và kết quả là 23,0(3) mm.

*Kiểm tra.* Các điều kiện thỏa mãn nếu các vạch mảnh so với một milimét và bạn đọc từ thẳng phía trên. Một cái thước đặt tùy ý cho hai số đọc, mỗi đầu một số (@ex:ins-two-ends).
:::

Hai câu trả lời nhanh thường gặp đều sai: lấy cả độ chia thì phóng đại $u$ lên $\sqrt{12} = 3{,}5$ lần, và lấy nửa độ chia thì phóng đại lên $\sqrt{3} = 1{,}7$ lần (@sec:ins-misconceptions).

::: check chk:ins-rectangular
1. Một thước cặp làm tròn hiện 23,25 mm. Tìm độ bất định chuẩn của số đọc từ độ phân giải của nó.
2. Với một phân bố chữ nhật có nửa độ rộng $a$, phần xác suất nằm trong $\pm 1{,}5u$ quanh tâm là bao nhiêu?
3. Một màn hiển thị có các bước 0,1 °C. Bạn của bạn lấy $u = 0{,}1$ °C. Giá trị đó lớn quá bao nhiêu lần, nếu màn hiển thị làm tròn?
:::
