---
title: Đếm các cách chuyển động
source: content/M3-analytical-mechanics/01-constraints/01-cns-degrees-of-freedom.md
source_hash: "a5aecc7a"
translator: agent:m1ch12
reviewed_by: ""
---

Trước khi viết bất kì phương trình nào cho một hệ, bạn nên biết chuyển động của nó cần bao nhiêu con số. Một hạt cườm trên vòng cần một; một con ruồi trong phòng cần ba. Con số đó cho bạn biết sẽ có bao nhiêu phương trình chuyển động, và nó cảnh báo khi một bộ tọa độ có quá nhiều hay quá ít. Mục này học cách đếm.

## Một con số hay ba

Hãy nhìn các hệ của @fig:cns-count-gallery. Một hạt cườm xỏ trên một sợi dây thẳng chỉ có thể trượt dọc theo dây, nên một con số, khoảng cách của nó tới một đầu, xác định vị trí của nó. Một con lắc dao động trong một mặt phẳng cũng cần một con số, góc của sợi dây. Một cánh cửa trên bản lề cần một, góc mở của nó. Một con ruồi trong phòng cần ba, $x$, $y$ và $z$ của nó.

::: figure fig:cns-count-gallery {fig=m3-01-count-gallery width=1}
Các hệ cùng với số tọa độ xác định chúng. (a) Một hạt cườm trên một sợi dây thẳng: một. (b) Một con lắc trong một mặt phẳng: một. (c) Một con lắc kép trong một mặt phẳng: hai. (d) Một quả tạ đôi, hai quả cầu nối bằng một thanh, tự do trong không gian: năm. (e) Một vật rắn tự do trong không gian: sáu, từ ba điểm của nó.
:::

Hạt cườm, con lắc và cánh cửa không tự do. Sợi dây thép, sợi dây treo và bản lề ngăn phần lớn các chuyển động mà một vật tự do có thể có. Theo cách nói của M1, mỗi thứ đó là một [[constraint|liên kết]] (@sec:free-body-diagrams). Liên kết là một giới hạn đối với chuyển động, do lực của một phần nào đó của hệ duy trì. M1 dùng liên kết để nối các gia tốc của các vật, như với hai khối của máy Atwood. Ở đây ta dùng chúng để đếm.

## Phép đếm

Xét một hệ gồm $N$ hạt. Khi tự do, mỗi hạt cần ba tọa độ, nên hệ cần $3N$. Mỗi liên kết viết được thành một phương trình giữa các tọa độ thì loại bỏ một tọa độ. **Số bậc tự do** của hệ là số tọa độ còn lại được tự do thay đổi: với $k$ phương trình liên kết độc lập,

$$
n = 3N - k .
$$ {#eq:cns-count}

Với các hạt luôn ở trong một mặt phẳng, hãy bắt đầu từ $2N$ thay cho $3N$. Một con lắc trong một mặt phẳng có $N = 1$ và một phương trình, $x^2 + y^2 = l^2$ với chiều dài $l$ của dây, nên $n = 2 - 1 = 1$. Một con lắc tự do dao động theo mọi hướng, con lắc cầu, có $n = 3 - 1 = 2$.

::: example ex:cns-double-pendulum-count (Con lắc kép)
*Bài toán.* Con lắc kép là một con lắc treo vào quả nặng của một con lắc khác, như trong @fig:cns-count-gallery(c). Cả hai dao động trong cùng một mặt phẳng thẳng đứng. Nó có bao nhiêu bậc tự do?

*Lời giải.* Hai quả nặng trong không gian cần $3N = 6$ tọa độ. Mặt phẳng cho mỗi quả nặng một phương trình, $z_1 = 0$ và $z_2 = 0$. Thanh trên cố định khoảng cách từ quả nặng 1 tới điểm treo, $x_1^2 + y_1^2 = l_1^2$. Thanh dưới cố định khoảng cách giữa hai quả nặng, $(x_2 - x_1)^2 + (y_2 - y_1)^2 = l_2^2$. Vậy $k = 4$ và $n = 6 - 4 = 2$.

*Kiểm tra.* Đếm trong mặt phẳng ngay từ đầu: $2N = 4$ tọa độ và hai thanh, $4 - 2 = 2$. Hai góc, mỗi thanh một góc, xác định hình dạng, và phép đếm khớp.
:::

## Một vật rắn có sáu

Một [[rigid-body|vật rắn]] là một tập hợp các hạt mà khoảng cách giữa chúng không bao giờ thay đổi. Một viên gạch có khoảng $10^{25}$ nguyên tử, vậy mà nó không cần $3 \times 10^{25}$ con số. Nó cần bao nhiêu?

Hãy chọn ba điểm của vật không nằm trên một đường thẳng (@fig:cns-rigid-points). Chúng cần chín tọa độ, và ba khoảng cách $AB$, $BC$ và $CA$ của chúng cố định: $9 - 3 = 6$. Mọi điểm P khác của vật được xác định bởi ba khoảng cách của nó tới A, B và C. Nó thêm ba tọa độ và ba liên kết, vậy không thêm gì vào phép đếm. Một vật rắn tự do trong không gian có sáu bậc tự do: ba cho vị trí của một điểm, và ba cho cách vật quay quanh điểm đó.

::: figure fig:cns-rigid-points {fig=m3-01-rigid-points width=0.8}
Ba điểm A, B và C của một vật rắn không nằm trên một đường thẳng, và ba khoảng cách cố định giữa chúng. Mọi điểm thứ tư P được xác định bởi khoảng cách của nó tới A, B và C.
:::

Một quả tạ đôi, hai quả cầu nhỏ trên một thanh mảnh, có $6 - 1 = 5$. Toàn bộ khối lượng của nó nằm trên đường thẳng của thanh, nên nó không có điểm thứ ba nằm ngoài đường đó. Một phép quay quanh thanh không làm quả cầu nào di chuyển, và con số thứ sáu không có gì để mô tả.

## Tam giác và hình vuông

Vì sao cầu và cần cẩu được dựng từ các tam giác? Phép đếm bậc tự do cho câu trả lời (@fig:cns-frames). Hãy lấy các thanh nối ở hai đầu bằng các chốt cho phép chúng quay, tất cả trong một mặt phẳng. Một tam giác có ba khớp, $2 \times 3 = 6$ tọa độ, và ba thanh: $6 - 3 = 3$. Ba bậc đó là các chuyển động của cả tam giác trong mặt phẳng: hai phép dời và một phép quay. Vậy tam giác không thể đổi hình dạng.

::: figure fig:cns-frames {fig=m3-01-frames width=0.9}
Các khung gồm các thanh nối bằng chốt, trong một mặt phẳng. (a) Một tam giác: ba khớp, ba thanh, ba bậc tự do, tất cả là chuyển động của cả khung. (b) Một hình vuông: bốn khớp, bốn thanh, bốn bậc tự do. Bậc thứ tư là một sự xô lệch biến hình vuông thành hình thoi. (c) Một thanh chéo loại bỏ sự xô lệch.
:::

Một hình vuông có bốn khớp và bốn thanh: $8 - 4 = 4$. Đó là nhiều hơn ba chuyển động của cả khung một bậc. Bậc tự do thừa là một sự xô lệch, làm hình vuông nghiêng thành hình thoi trong khi mọi thanh giữ nguyên chiều dài. Một thanh thứ năm dọc theo một đường chéo loại bỏ nó, và khung trở thành hai tam giác.

Một đường chéo thứ hai thêm thanh thứ sáu, và @eq:cns-count sẽ cho $8 - 6 = 2$. Nhưng một khung trong mặt phẳng luôn có thể dời và quay, nên nó có ít nhất ba bậc tự do. Đường chéo thứ hai không thêm gì mới. Chiều dài của nó đã được năm thanh kia cố định, và phương trình của nó suy ra từ phương trình của chúng. Trong @eq:cns-count chỉ các liên kết độc lập mới được đếm.

::: check chk:cns-count
1. Một hạt cườm trên một vòng tròn có bao nhiêu bậc tự do? Còn một hạt cườm trên một cái vòng mà bạn cầm trong tay và vung qua lại thì sao?
2. Ba quả cầu được nối thành một hàng bằng hai thanh có chốt ở các khớp, tất cả nằm trên một mặt bàn trơn. Hãy đếm số bậc tự do.
3. Một phân tử nước gồm ba nguyên tử giữ ở một hình gấp khúc không đổi. Hãy đếm số bậc tự do của nó.
4. Vì sao một cái kéo nằm phẳng trên mặt bàn có bốn bậc tự do?
:::
