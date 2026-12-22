---
title: "Thuyền chèo có nhiều người chèo hơn"
source: content/F1-estimation-scaling-and-dimensional-analysis/06-similarity/05-smy-rowing.md
source_hash: "a35a58a8"
translator: agent:f1
reviewed_by: ""
---

Một thuyền có tám người chèo mang công suất gấp tám lần một thuyền có một người chèo, nhưng nó cũng có nhiều thân thuyền ngập trong nước hơn. Năm 1971 McMahon dùng sự đồng dạng để tìm xem tốc độ tăng như thế nào theo số người chèo $n$ [@mcmahon1971]. Mô hình chỉ dùng một dòng đại số, và các thành tích tốt nhất thế giới kiểm tra nó.

## Mô hình

Mô hình của McMahon có bốn giả thiết.

- *Công suất.* Mỗi người chèo cho cùng một công suất trung bình, nên công suất của cả đội tỉ lệ với $n$.
- *Khối lượng.* Thuyền và đội chèo có khối lượng tỉ lệ với $n$, nên thể tích phần thân thuyền dưới nước tỉ lệ với $n$.
- *Hình dạng.* Các thuyền đồng dạng hình học. Mọi độ dài tỉ lệ với $n^{1/3}$, và diện tích ướt $S$ tỉ lệ với $n^{2/3}$.
- *Lực cản.* Lực cản là $F = C_\mathrm{T}\frac{1}{2}\rho v^{2} S$ với một giá trị của $C_\mathrm{T}$ cho mọi thuyền.

Công suất chống lại lực cản là $Fv$, tỉ lệ với $v^{3} S$, nên $n \propto v^{3} n^{2/3}$. Khi đó $v^{3} \propto n^{1/3}$, và
$$ v \propto n^{1/9} . $$ {#eq:smy-rowing}
Tám người chèo làm thuyền nhanh hơn một người chèo $8^{1/9} = 1.26$ lần. Số mũ nhỏ vì phần lớn công suất thêm vào được dùng cho phần thân thuyền thêm vào.

Giả thiết thứ tư yếu nhất. Theo @eq:smy-ittc, phần ma sát của $C_\mathrm{T}$ giảm chậm khi $\mathrm{Re}$ tăng, và một thuyền dài hơn, nhanh hơn có $\mathrm{Re}$ lớn hơn. Thuyền chèo dài và hẹp, nên sóng của chúng nhỏ, và phần ma sát chiếm phần lớn lực cản của chúng.

## Phép kiểm tra

Bộ dữ liệu `rowing-times` chứa các thành tích tốt nhất thế giới trên cự li 2000 m của mười hai hạng thuyền ở Thế vận hội [@worldrowing2026]. Trong thuyền đơn, một người chèo kéo hai mái chèo. Trong thuyền đôi, thuyền bốn và thuyền tám, mỗi người chèo kéo một mái chèo, và thuyền tám còn chở một người lái. @fig:smy-rowing cho tốc độ trung bình, 2000 m chia cho thời gian, của thuyền đơn và ba thuyền mà mỗi người chèo có một mái chèo.

::: figure fig:smy-rowing {fig=f1-06-rowing width=1}
Tốc độ trung bình của các thành tích tốt nhất thế giới trên cự li 2000 m theo số người chèo, cho nam và cho nữ, trên các trục log-log. Các đường liền là các đường khớp bình phương tối thiểu với các logarit; đường nét đứt có độ dốc của @eq:smy-rowing.
:::

Phép khớp bình phương tối thiểu với các logarit cho độ dốc $0.102 \pm 0.006$ với nam và $0.098 \pm 0.010$ với nữ. Dự đoán $1/9 = 0.111$ lớn hơn chúng 1,6 và 1,3 độ bất định chuẩn. Vậy các thời gian phù hợp với mô hình trong phạm vi khoảng hai độ bất định chuẩn.

::: example ex:smy-eight (Thuyền tám từ thuyền đơn)
Thành tích tốt nhất thế giới của thuyền đơn nam là 6:30,74, tức 390,74 s. Hãy dùng @eq:smy-rowing để dự đoán thời gian của thuyền tám nam, và so sánh nó với thành tích tốt nhất của thuyền này, 5:17,75.

*Dự đoán.* Thời gian trên một quãng đường cố định tỉ lệ với $1/v$, nên $t_8 = t_1/8^{1/9} = 390.74/1.26 = \qty{310.1}{s}$, tức 5:10,1.

*So sánh.* Thành tích tốt nhất là 317,75 s, dài hơn dự đoán 2,5 %.

*Lí do.* Thuyền tám chở một người lái, người này thêm khối lượng nhưng không thêm công suất. Điều này phá vỡ giả thiết thứ hai. Thuyền tám có $\mathrm{Re}$ lớn hơn thuyền đơn, nhưng theo @eq:smy-ittc thì có $C_\mathrm{F}$ nhỏ hơn, điều này giúp thuyền tám. Hai hiệu ứng tác động theo hai hướng ngược nhau, và dữ liệu cho thấy ở đây hiệu ứng thứ nhất thắng.
:::

Các thành tích tốt nhất còn có những nguyên nhân mà mô hình không thấy. Chúng được lập vào những năm khác nhau và ở những nơi khác nhau, với gió khác nhau, và gió xuôi giúp một đội chèo. Mỗi thời gian là một cuộc đua, không phải trung bình của nhiều cuộc đua. Một phép khớp với bốn điểm có độ phân tán như vậy chỉ kiểm tra được số mũ đến khoảng $\pm 0.01$.

::: check chk:smy-rowing
1. Mô hình dự đoán tốc độ của thuyền bốn lớn hơn tốc độ của thuyền đôi bao nhiêu lần?
2. Giả sử mỗi người chèo trong một thuyền tám cho công suất lớn hơn 10 %. Tốc độ sẽ thay đổi bao nhiêu lần?
3. Giả thiết nào của mô hình sẽ không đúng với một thuyền lướt trên mặt nước?
:::
