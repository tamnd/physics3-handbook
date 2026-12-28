---
title: Các quan niệm sai
source: content/F6-data-analysis-for-physicists/01-probability-for-data/07-prb-misconceptions.md
source_hash: "7ba354dc"
translator: agent:m1ch08
reviewed_by: ""
---

Sáu ý tưởng sai về xác suất và số đếm hay xuất hiện trong các phép phân tích dữ liệu. Mỗi ý tưởng dưới đây đi kèm với bằng chứng chống lại nó.

::: misconception mis:prb-property (Xác suất là một tính chất của sự kiện, không phải của điều ta biết)
Một ứng viên qua được phép nhận dạng là thật với xác suất 0,913 khi cứ mười ứng viên có một là thật. Trong một mẫu mà cứ một trăm ứng viên mới có một là thật, cũng ứng viên ấy chỉ là thật với xác suất 0,49 (@sec:prb-rules). Vết hạt vẫn thế và phép thử vẫn thế; chỉ điều ta biết về mẫu đã thay đổi. Còn khối lượng của boson Higgs chỉ có một giá trị thật, vậy mà ta vẫn gán cho nó một xác suất nằm giữa 124 và 126 GeV.
:::

::: misconception mis:prb-four-efficiency (Nếu một lepton được tìm thấy với 95 phần trăm thì bốn lepton cũng được tìm thấy với 95 phần trăm)
Bốn lepton được tìm thấy độc lập thì cả bốn được tìm thấy với tích các hiệu suất của chúng, $0.95^4 = 0.81$ (@eq:prb-four trong @sec:prb-binomial). Cứ năm sự kiện thì mất một, dù mỗi lepton chỉ bị mất một lần trong hai mươi. Với 0,90 cho một lepton, sự kiện chỉ còn giữ được 0,66.
:::

::: misconception mis:prb-all-pass (Hai mươi lần đạt trong hai mươi nghĩa là hiệu suất bằng 1 và không có độ bất định)
Một bộ kích hoạt cứ năm mươi lần thì trượt một lần vẫn cho 20 sự kiện đạt liên tiếp với xác suất $0.98^{20} = 0.67$. Vậy 20 trên 20 không loại trừ được nó. Điều mà 20 trên 20 loại trừ được, ở mức 95 phần trăm, là một tỉ lệ trượt trên 0,139, hay $3/n = 0.15$ theo quy tắc số ba (@eq:prb-rule-of-three trong @sec:prb-binomial).
:::

::: misconception mis:prb-excess (Mười hai sự kiện trên phông 4,2 là một phần dư 7,8 với độ bất định $\sqrt{7.8}$)
Căn bậc hai thuộc về giá trị trung bình của một số đếm, và số đếm ở đây là 12 sự kiện, gồm cả phông. Phần dư có độ bất định $\sqrt{12 + 1.12^2} = 3.6$, đến từ số đếm và từ $u(b)$. Muốn hỏi riêng phông có thể cho 12 hay không, hãy so với độ dao động $\sqrt{4.2}$ của nó, hoặc tốt hơn, dùng đuôi Poisson 0,00137 (@ex:prb-tail trong @sec:prb-poisson).
:::

::: misconception mis:prb-gaussian-sigma (Mức ý nghĩa tính bằng sigma cho biết khả năng xảy ra, dù nhiễu là gì đi nữa)
Một khoảng cách tính bằng độ lệch chuẩn chỉ trở thành một khả năng thông qua một phân bố. Với 12 sự kiện trên 4,2, phân bố Gauss có cùng giá trị trung bình và phương sai cho một đuôi nhỏ đi 7,5 lần (@ex:prb-gauss-tail). Nhiễu của LIGO là Gauss tới 5 độ lệch chuẩn, vậy mà một nhiễu đột biến đã đặt ba mẫu ra ngoài 8 (@sec:prb-gaussian). Đuôi phải được đo trên dữ liệu, như phép trượt thời gian của LIGO vẫn làm.
:::

::: misconception mis:prb-transposed (Xác suất của dữ liệu khi không có tín hiệu là xác suất để không có tín hiệu)
Đuôi 0,00137 là $P(k \ge 12 \mid b = 4.2)$: khả năng có nhiều sự kiện như thế nếu không có tín hiệu. Xác suất để không có tín hiệu là điều kiện theo chiều kia, khi đã biết có 12 sự kiện. Hai con số khác nhau như 0,95 khác với 0,913 hay 0,49 ở @sec:prb-rules. Muốn tìm con số thứ hai, định lí Bayes cần điều ta đã biết trước khi có dữ liệu, và Chương 4 sẽ bàn đến điều đó.
:::
