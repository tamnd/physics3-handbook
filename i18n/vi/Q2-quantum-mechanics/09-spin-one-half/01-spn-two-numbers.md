---
title: Hai chùm, hai con số
source: content/Q2-quantum-mechanics/09-spin-one-half/01-spn-two-numbers.md
source_hash: "673a88a6"
translator: agent
reviewed_by: ""
---

Hãy cho các nguyên tử bạc đi qua một nam châm có từ trường mạnh dần theo $z$. Bạn được hai chùm, và ở giữa không có gì (@sec:stg-experiment). Xoay nam châm sang bất kì hướng nào khác, bạn vẫn được hai chùm. Trong những thứ có hướng, đây là thứ đơn giản nhất trên đời, và Chương 5 đã chuẩn bị mọi công cụ cho nó. Ta chỉ còn phải phiên dịch.

## Cột còn bỏ lại

Ở Chương 7, ba giao hoán tử cho ra cả một loạt cái thang (@thm:agm-values). Với $l = \frac12$, cái thang có hai bậc, ở $+\frac12\hbar$ và $-\frac12\hbar$. Không chuyển động nào trong không gian dùng được nó, vì các hàm của nó bị gãy (@eq:agm-half-step). Thế mà electron vẫn dùng. Mômen động lượng này không đến từ một chuyển động. Nó thuộc về electron, như khối lượng và điện tích của electron vậy.

Bạn không thể làm cho nó nhanh lên hay chậm lại. Bình phương độ dài của nó là
$$ S^2 = \tfrac12\bigl(\tfrac12 + 1\bigr)\hbar^2 = \tfrac34\hbar^2 $$ {#eq:spn-length}
với mọi electron và ở mọi lúc. Một quả bóng tự quay thì có thể quay nhanh hơn hay chậm hơn. Spin chỉ có thể đổi hướng. Proton và neutron cũng có spin một nửa. Nguyên tử bạc có spin ấy nhờ electron ngoài cùng của nó, còn nam châm tí hon của hạt nhân thì ta bỏ qua.

## Một trạng thái, hai biên độ

Hãy gọi một nguyên tử chắc chắn cho $+\frac12\hbar$ dọc theo $z$ là $\lvert{+z}\rangle$, và một nguyên tử chắc chắn cho $-\frac12\hbar$ là $\lvert{-z}\rangle$. Hai trạng thái ấy loại trừ nhau, và không có kết quả thứ ba. Vậy chúng là một cơ sở, và mọi trạng thái là tổng của chúng:
$$ \lvert\psi\rangle = a\,\lvert{+z}\rangle + b\,\lvert{-z}\rangle , \qquad |a|^2 + |b|^2 = 1 . $$ {#eq:spn-state}
Một nam châm dọc theo $z$ đưa nguyên tử lên trên với xác suất $|a|^2$ và xuống dưới với xác suất $|b|^2$. Danh sách hai số phức mô tả một spin một nửa gọi là **spinơ**. Ta viết nó thành một cột, hoặc viết trên một dòng là $(a, b)$.

Đó là trạng thái của photon trong bộ quần áo mới. Ở đấy, hai câu trả lời là "ngang" và "dọc" (@eq:brk-ket). Vậy mọi điều bạn biết về photon cũng đúng ở đây: tích trong, quy tắc Born, phép chiếu. Chỉ có một điều khác. Trong không gian, đối lập với "ngang" là một hướng ở $90°$. Đối lập với "lên" là "xuống", và nó nằm ở $180°$. Ta sẽ còn gặp hệ số hai này nhiều lần.

## Danh sách cho các hướng khác

Danh sách nào ứng với một nguyên tử từ chùm $+x$? Nó cho câu trả lời chắc chắn trong nam châm dọc theo $x$. Trong nam châm dọc theo $z$, nó đi lên hoặc đi xuống, mỗi hướng với xác suất $\frac12$ (@sec:stg-filters). Vậy cả hai số có độ lớn $1/\sqrt2$, và chỉ còn các pha là chưa biết. Pha chung thì không thấy được. Góc giữa hai kim thì thấy được, và ta phải chọn chỗ bắt đầu đếm góc ấy. Ta chọn hai pha bằng nhau cho $+x$. Trạng thái của $-x$ phải trực giao với nó, nên ở đó số thứ hai mang dấu ngược lại:
$$ \lvert{+x}\rangle = \frac{1}{\sqrt2}\bigl(\lvert{+z}\rangle + \lvert{-z}\rangle\bigr) , \qquad \lvert{-x}\rangle = \frac{1}{\sqrt2}\bigl(\lvert{+z}\rangle - \lvert{-z}\rangle\bigr) . $$ {#eq:spn-x}

Bây giờ đến hướng thứ ba. Một nguyên tử từ chùm $+y$ phải cho câu trả lời bỏ ngỏ dọc theo $z$, và cả dọc theo $x$ nữa.

::: derivation der:spn-y (Một trạng thái bỏ ngỏ dọc theo $z$ và dọc theo $x$)
*Dọc theo $z$.* Như trước, cả hai độ lớn là $1/\sqrt2$. Lấy số thứ nhất là số thực dương. Khi đó số thứ hai là $e^{i\phi}/\sqrt2$, với một góc $\phi$ mà ta chưa biết.

*Dọc theo $x$.* Tích trong với $\lvert{+x}\rangle$ là $\frac12(1 + e^{i\phi})$. Bình phương độ lớn của nó phải bằng $\frac12$. Nó bằng
$$ \tfrac14\,(1 + e^{-i\phi})(1 + e^{i\phi}) = \tfrac14\,(2 + 2\cos\phi) = \tfrac12\,(1 + \cos\phi) . $$
Vậy $\cos\phi = 0$. Có hai nghiệm, $\phi = 90°$ và $\phi = -90°$, và khi đó $e^{i\phi}$ là $i$ hoặc $-i$.
:::

Một nghiệm ứng với $+y$, nghiệm kia ứng với $-y$:
$$ \lvert{+y}\rangle = \frac{1}{\sqrt2}\bigl(\lvert{+z}\rangle + i\,\lvert{-z}\rangle\bigr) , \qquad \lvert{-y}\rangle = \frac{1}{\sqrt2}\bigl(\lvert{+z}\rangle - i\,\lvert{-z}\rangle\bigr) . $$ {#eq:spn-y}
Ba điều kiện ấy không cho biết nghiệm nào ứng với hướng nào. Mục 2 cho thấy cách chọn này khớp với chiều quen thuộc của $x$, $y$ và $z$.

Hãy nhìn lại điều vừa xảy ra. Nếu chỉ dùng số thực thì có chỗ cho $z$ và cho $x$, rồi hết chỗ. Không gian còn một hướng thứ ba, và nam châm dọc theo $y$ chẳng thua kém gì hai nam châm kia. Vậy biên độ của một spin phải là số phức. Ở đây số $i$ không phải là một mẹo tính toán. Nó dành chỗ cho một hướng của không gian. @fig:spn-six vẽ cả sáu trạng thái thành từng cặp kim.

::: figure fig:spn-six {fig=q2-09-six width=1}
Sáu trạng thái của ba trục. Đồng hồ bên trái cho thành phần dọc theo $\lvert{+z}\rangle$, đồng hồ bên phải cho thành phần dọc theo $\lvert{-z}\rangle$. Pha bằng không khi kim chỉ sang phải. Đồng hồ không có kim là biên độ bằng không.
:::

## Hai con số biết những gì

Hai con số là đủ cho mọi nam châm, dù bạn xoay nó thế nào. Các độ lớn cho biết xác suất dọc theo $z$. Góc giữa hai kim cho biết xác suất theo các hướng ngang.

::: example ex:spn-list (Ba câu hỏi cho một danh sách)
Một spin có danh sách $(0{,}8;\ 0{,}6i)$. Các nam châm dọc theo $z$, $x$ và $y$ cho thấy gì?

*Dọc theo $z$.* Xác suất của $+\frac12\hbar$ là $0{,}8^2 = 0{,}64$, và xác suất kia là 0,36.

*Dọc theo $x$.* Tích trong với $\lvert{+x}\rangle$ là $(0{,}8 + 0{,}6i)/\sqrt2$. Bình phương độ lớn của nó là $(0{,}64 + 0{,}36)/2 = 0{,}50$. Câu trả lời bỏ ngỏ.

*Dọc theo $y$.* Bra của $\lvert{+y}\rangle$ có các số $(1, -i)/\sqrt2$, vì phải thêm dấu sao. Vậy tích trong là $(0{,}8 - i \cdot 0{,}6i)/\sqrt2 = 1{,}4/\sqrt2 = 0{,}990$. Xác suất là 0,98.

*Đọc kết quả.* Spin chỉ gần đúng theo $+y$, và hơi chếch lên trên. Phỏng đoán này tốt, và Mục 3 sẽ làm cho nó chính xác.
:::

::: figure fig:spn-three-magnets {fig=q2-09-three-magnets width=1}
Spin của @ex:spn-list trong ba nam châm. Trong mỗi cặp, cột bên trái là xác suất của $+\frac12\hbar$, cột bên phải là xác suất của $-\frac12\hbar$. Một danh sách hai con số quyết định cả sáu cột.
:::

Trong danh sách có bao nhiêu số thực? Hai số phức có bốn phần thực và ảo. Độ dài bằng 1 định một phần, và pha chung không tính. Vậy còn lại hai. Một hướng trong không gian cũng cần hai số, chẳng hạn độ cao trên đường chân trời và góc của la bàn. Đó là một gợi ý, và đáng để đi theo.

Danh sách có thiếu điều gì không? Một nguyên tử từ chùm $+z$ cho câu trả lời bỏ ngỏ dọc theo $x$. Bạn có thể nghĩ rằng nguyên tử có một thành phần ẩn dọc theo $x$, chỉ là ta không biết nó. Nhưng không danh sách nào cho câu trả lời chắc chắn dọc theo cả $x$ lẫn $z$. Câu trả lời chắc chắn dọc theo $x$ cần hai số có cùng độ lớn. Câu trả lời chắc chắn dọc theo $z$ cần một số không. Theo các quy tắc của Chương 5, danh sách là toàn bộ sự mô tả. Dù vậy, liệu có gì ẩn phía sau nó không? Tập Q5 cho thấy người ta kiểm tra điều này ra sao, bằng những thí nghiệm với các cặp hạt.

::: check chk:spn-two-numbers
1. Một spin có danh sách $(1, -1)/\sqrt2$. Nam châm dọc theo $x$ cho thấy gì? Nam châm dọc theo $z$ cho thấy gì?
2. Những danh sách nào sau đây mô tả cùng một trạng thái: $(1, i)/\sqrt2$, $(i, -1)/\sqrt2$, $(1, -i)/\sqrt2$?
3. Một photon ở trạng thái $\lvert\mathrm{H}\rangle$ và một photon ở trạng thái $\lvert\mathrm{V}\rangle$ đứng vuông góc, ở $90°$. Hai trạng thái spin loại trừ nhau thì hướng của chúng hợp với nhau góc nào?
:::
