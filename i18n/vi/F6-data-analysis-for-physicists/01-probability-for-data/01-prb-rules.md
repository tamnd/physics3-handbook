---
title: Xác suất là gì
source: content/F6-data-analysis-for-physicists/01-probability-for-data/01-prb-rules.md
source_hash: "60ca2349"
translator: agent:m1ch08
reviewed_by: ""
---

Một muon bay qua máy dò, và một chương trình quyết định xem vết nó để lại có phải là muon không. Người viết chương trình nói nó nhận dạng muon thật với xác suất 0,95. Con số ấy khẳng định điều gì, và bạn kiểm tra nó bằng cách nào?

## Hai cách hiểu

Cách hiểu thứ nhất là tần suất. Cho thật nhiều muon thật đi qua máy dò và đếm xem chương trình chấp nhận bao nhiêu. Tỉ lệ đạt lúc đầu dao động, rồi ổn định dần. Xác suất là con số mà tỉ lệ ấy tiến tới. @fig:prb-frequency cho thấy những lần thử mô phỏng như vậy, mỗi lần đạt với xác suất 0,94. Sau 10 lần thử, tỉ lệ có thể nằm bất cứ đâu từ 0,8 đến 1. Sau 10 000 lần, nó chỉ cách 0,94 vài phần nghìn.

::: figure fig:prb-frequency {fig=f6-01-frequency width=1}
Dữ liệu mô phỏng. Tỉ lệ đạt sau $n$ lần thử, mỗi lần đạt với xác suất $\varepsilon = 0.94$, với $n$ từ 10 đến 10 000 trên trục logarit. Đường nét đứt là 0,94, và dải tô màu là $0.94 \pm \sqrt{0.94 \times 0.06/n}$, hẹp dần khi $n$ tăng. Lúc đầu tỉ lệ dao động mạnh, sau đó bám sát đường nét đứt.
:::

Cách hiểu thứ hai là mức độ tin tưởng. Bây giờ hãy hỏi xác suất để khối lượng của boson Higgs nằm giữa 124 và 126 GeV. Chỉ có một boson Higgs và một khối lượng thật. Không có phép thử lặp lại nào làm mệnh đề ấy đúng trong một phần các trường hợp. Ở đây xác suất là một số từ 0 đến 1, đo mức độ mà dữ liệu và những gì ta đã biết ủng hộ mệnh đề [@sivia2006; @gregory2005]. Khi đó xác suất 0,95 nói rằng ta sẵn sàng cược 19 ăn 1 cho nó.

Hai cách hiểu trả lời những câu hỏi khác nhau, và các nhà thống kê vẫn tranh luận nên dùng cách nào ở đâu. Với công việc trong cuốn sách này, điều quan trọng nhất là cả hai đều tuân theo cùng những quy tắc. Cách hiểu tần suất tự nhiên với một máy dò, nơi có hàng triệu muon đi qua. Mức độ tin tưởng tự nhiên với một thông số của tự nhiên, và Chương 4 xây dựng phép suy luận trên nó. Mỗi chương sẽ nói rõ nó dùng cách hiểu nào.

## Quy tắc cộng và quy tắc nhân

Viết $P(A)$ cho xác suất của một mệnh đề $A$, chẳng hạn "ứng viên đạt", và $\bar{A}$ cho phủ định của nó. Hai quy tắc đúng trong cả hai cách hiểu. Quy tắc cộng nói rằng một mệnh đề và phủ định của nó chia nhau toàn bộ:
$$ P(A) + P(\bar{A}) = 1 . $$ {#eq:prb-sum}
Quy tắc nhân cho xác suất để hai mệnh đề cùng đúng. Nó cần xác suất có điều kiện $P(A \mid B)$, tức xác suất của $A$ khi đã biết $B$ đúng:
$$ P(A \text{ and } B) = P(A \mid B)\,P(B) . $$ {#eq:prb-product}
Hãy đọc nó như một phép đếm. Trong mọi ứng viên, một phần $P(B)$ là muon thật. Trong số đó, một phần $P(A \mid B)$ đạt. Vậy phần vừa thật vừa đạt là tích của hai phần ấy. Quy tắc này cũng là định nghĩa của xác suất có điều kiện, $P(A \mid B) = P(A \text{ and } B)/P(B)$ khi $P(B) > 0$.

Hai mệnh đề độc lập khi biết mệnh đề này không làm thay đổi xác suất của mệnh đề kia: $P(A \mid B) = P(A)$. Khi đó quy tắc nhân trở thành $P(A \text{ and } B) = P(A)\,P(B)$. Mục sau dùng điều này cho bốn lepton của một sự kiện. Với hai mệnh đề không thể cùng đúng, quy tắc cộng mở rộng thành $P(A \text{ or } B) = P(A) + P(B)$. Trong trường hợp chung, phần chồng lên nhau bị đếm hai lần, và $P(A \text{ or } B) = P(A) + P(B) - P(A \text{ and } B)$.

## Định lí Bayes

Quy tắc nhân có thể viết theo hai thứ tự, vì "$A$ và $B$" cũng là mệnh đề "$B$ và $A$". Cho hai cách viết bằng nhau, ta được
$$ P(A \mid B) = \frac{P(B \mid A)\,P(A)}{P(B)} . $$ {#eq:prb-bayes}
Đây là **định lí Bayes**. Nó biến xác suất của $B$ khi biết $A$ thành xác suất của $A$ khi biết $B$. Mẫu số đến từ quy tắc cộng trên hai trường hợp $A$ và $\bar{A}$:
$$ P(B) = P(B \mid A)\,P(A) + P(B \mid \bar{A})\,P(\bar{A}) . $$ {#eq:prb-total}
Máy dò cho ta xác suất loại thứ nhất: một lepton thật đạt thường đến mức nào. Phép phân tích lại cần loại thứ hai: một ứng viên đã đạt có khả năng là thật đến mức nào.

::: figure fig:prb-tree {fig=f6-01-tree width=1}
Cây của một ứng viên lepton. Nó là thật với xác suất 0,1 và giả với 0,9. Một lepton thật đạt phép nhận dạng với xác suất 0,95, còn một lepton giả với 0,01. Mỗi lá mang tích các xác suất dọc theo các nhánh dẫn tới nó: 0,095; 0,005; 0,009 và 0,891. Hai lá ứng với ứng viên đạt được tô màu nhấn.
:::

::: example ex:prb-lepton-id (Ứng viên có thật không?)
Trong các vết trông giống electron, cứ mười vết có một là electron thật. Phần còn lại là giả, chủ yếu là pion và photon chuyển hoá trong vật liệu. Phép nhận dạng chấp nhận một electron thật với xác suất $\varepsilon = 0.95$ và một vết giả với xác suất 0,01. Một ứng viên đạt. Xác suất để nó là electron thật là bao nhiêu?

*Ước lượng.* Phép thử tốt, nên đáp số phải cao. Nhưng vết giả nhiều gấp chín lần electron thật, nên nó không thể cao bằng 0,95.

*Giải.* @fig:prb-tree theo dõi một ứng viên. Theo quy tắc nhân, xác suất để nó vừa thật vừa đạt là $0.95 \times 0.1 = 0.095$. Xác suất để nó vừa giả vừa đạt là $0.01 \times 0.9 = 0.009$. Theo @eq:prb-total, một ứng viên đạt với $P(\text{pass}) = 0.095 + 0.009 = 0.104$. Định lí Bayes cho
$$ P(\text{real} \mid \text{pass}) = \frac{0.095}{0.104} = 0.913 . $$
Cứ khoảng mười một ứng viên đạt thì có một là giả.

*Kiểm tra.* Bốn lá của cây cộng lại được $0.095 + 0.005 + 0.009 + 0.891 = 1$, đúng như quy tắc cộng đòi hỏi. Một phép thử hoàn toàn không để lọt vết giả sẽ cho 1. Một phép thử cho vết giả đạt thường như electron thật sẽ trả lại đúng tỉ lệ nền 0,1.
:::

Đáp số phụ thuộc vào tỉ lệ electron thật trước phép thử, ở đây $P(\text{real}) = 0.1$. Tỉ lệ này gọi là tỉ lệ nền. Trong một mẫu mà cứ một trăm ứng viên mới có một là thật, cùng phép thử ấy cho $P(\text{real} \mid \text{pass}) = 0.0095/(0.0095 + 0.0099) = 0.49$. Khi đó một nửa số ứng viên đạt là giả, dù phép thử không hề đổi. Một phép thử trông có vẻ tốt có thể vô dụng trên một mẫu mà thứ nó tìm là hiếm.

## Khi nào các quy tắc thất bại

Bản thân các quy tắc là chính xác. Cái thất bại là những con số ta đưa vào. Tỉ lệ vết giả 0,01 được đo trên một mẫu pion và photon, và nó có thể khác trên một mẫu khác, với động lượng khác hay thành phần khác. Tính độc lập mất đi khi hai phép thử có chung một nguyên nhân: hai phép nhận dạng cùng dùng một nhiệt lượng kế sẽ có xu hướng cho lọt cùng những vết giả. Và $P(B \mid A)$ không phải là $P(A \mid B)$. Một electron thật đạt với xác suất 0,95, nhưng một ứng viên đạt là thật với xác suất 0,913, hay 0,49 trong mẫu thứ hai. Nhầm lẫn hai xác suất này phổ biến đến mức nó có tên riêng, phép đảo điều kiện. Chương 4 sẽ gặp lại nó trong lời khẳng định rằng một xác suất nhỏ của dữ liệu là một xác suất nhỏ của giả thuyết.

::: check chk:prb-rules
1. Một con xúc xắc cân đối. Dùng quy tắc cộng để tìm xác suất một lần gieo không ra mặt sáu.
2. Trong @ex:prb-lepton-id, xác suất để một ứng viên không đạt phép nhận dạng là bao nhiêu?
3. Một ứng viên không đạt phép nhận dạng. Dùng định lí Bayes để tìm xác suất nó vẫn là thật.
:::
