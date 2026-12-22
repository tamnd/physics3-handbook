---
title: Đại lượng không thứ nguyên và hằng số có thứ nguyên
source: content/F1-estimation-scaling-and-dimensional-analysis/03-units-and-dimensions/04-dim-dimensionless.md
source_hash: "50a0fb02"
translator: agent:f1
reviewed_by: ""
---

Một **đại lượng không thứ nguyên** có thứ nguyên $\mathsf{L}^{0}\mathsf{M}^{0}\mathsf{T}^{0}$: cột của nó toàn số không. Con số của nó như nhau trong mọi hệ đơn vị, vì không có đơn vị nào để thay đổi. Những đại lượng như vậy rất thường gặp, và chúng không trống rỗng về ý nghĩa.

## Tỉ số, biến dạng và số đếm

Tỉ số của hai đại lượng cùng loại thì không thứ nguyên. Chiết suất của thủy tinh là tỉ số của hai tốc độ, và hiệu suất của một động cơ là tỉ số của hai công suất. Một biến dạng là độ thay đổi của một chiều dài chia cho chiều dài đó. Một sợi dây chun dài 10,0 cm được kéo đến 12,5 cm có biến dạng $(12.5 - 10.0)/10.0 = 0.25$, dù đo bằng xentimét, inch hay đơn vị nào khác. Một số đếm, như số nguyên tử trong một hạt cát, cũng không thứ nguyên.

## Góc

Một góc tính bằng rađian là độ dài của một cung chia cho bán kính của đường tròn chứa nó, $\theta = s/r$ (@fig:dim-radian-strain). Một độ dài chia cho một độ dài là một số thuần túy, nên rađian là một tên gọi của 1 [@bipm2019]. Một cung 3,0 cm trên một đường tròn bán kính 2,0 cm tạo ra góc 1,5 rad. Góc khối tính bằng steradian là một diện tích trên một mặt cầu chia cho bình phương bán kính, và cả mặt cầu là $4\pi$ sr. Tên rad hay sr được giữ lại để nhắc con số đó đo cái gì.

::: figure fig:dim-radian-strain {fig=f1-03-radian-strain width=1}
Hai đại lượng không thứ nguyên. (a) Góc một rađian: cung $s$ có cùng độ dài với bán kính $r$. (b) Biến dạng của một sợi dây chun được kéo từ 10,0 cm đến 12,5 cm, tức độ giãn chia cho chiều dài ban đầu.
:::

Độ cũng là một số thuần túy, $1° = \pi/180$, nhưng nó không phải là đơn vị tự nhiên của giải tích. Quy tắc $\mathrm{d}(\sin\theta)/\mathrm{d}\theta = \cos\theta$ chỉ đúng với $\theta$ tính bằng rađian. Gần không, $\sin\theta \approx \theta$ chỉ đúng với $\theta$ tính bằng rađian: sin của 1° là $0.01745$, tức 1° viết theo rađian, chứ không phải 1. Vật lí viết góc bằng rađian mỗi khi lấy một đạo hàm hay một chuỗi.

## Hằng số có thứ nguyên

Một số hằng số có thứ nguyên. Tốc độ ánh sáng $c$ là một độ dài trên một thời gian, và hằng số hấp dẫn $G$ có thứ nguyên $\mathsf{M}^{-1}\mathsf{L}^{3}\mathsf{T}^{-2}$ (@ex:dim-gravitation). Con số của một hằng số như vậy phụ thuộc vào đơn vị: $c = \const{c}$, tức khoảng 186 282 dặm mỗi giây. Một hằng số không thứ nguyên có cùng một con số trong mọi đơn vị. Ví dụ là $2\pi$ và hằng số cấu trúc tinh tế $\alpha = \const[6]{alpha}$.

Một quy tắc khớp với dữ liệu cũng có hằng số, và chúng mang đơn vị của dữ liệu. Quy tắc $d = v + v^{2}/20$ ở phần mở đầu chỉ đúng với $d$ tính bằng foot và $v$ tính bằng dặm mỗi giờ. Số 1 là 1 ft/mph, và số 20 là 20 mph²/ft. Mỗi số là một đại lượng vật lí có thứ nguyên, ẩn trong một con số. @sec:dim-stopping-lab tìm ra chúng là gì.

::: check chk:dim-dimensionless
1. Một sợi dây thép dài 2,000 m giãn ra 1,0 mm. Hãy tìm biến dạng của nó.
2. Một cung 5,0 cm nằm trên một đường tròn bán kính 4,0 cm. Hãy tìm góc theo rađian và theo độ.
3. Tốc độ ánh sáng có cùng một con số trong mọi hệ đơn vị không? Còn $\alpha$ thì sao?
:::
