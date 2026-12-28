---
title: Từ hàm hợp lí đến hậu nghiệm
source: content/F6-data-analysis-for-physicists/04-bayesian-inference/01-bay-theorem.md
source_hash: "33582d9d"
translator: agent:m1ch08
reviewed_by: ""
---

Một máy đếm ghi được 12 số đếm trong một lần đo. Chương 2 đã tìm giá trị tốt nhất của trung bình và một khoảng quanh nó. Chương ấy không nói được xác suất để trung bình lớn hơn 15 là bao nhiêu, vì hàm hợp lí không phải là xác suất của tham số (@sec:lik-function). Mục này đưa ra xác suất đó, và chỉ ra cái giá phải trả.

## Định lí Bayes cho một tham số

Định lí Bayes của @sec:prb-rules biến $P(B \mid A)$ thành $P(A \mid B)$ (@eq:prb-bayes). Gọi $A$ là mệnh đề "tham số nằm trong một khoảng nhỏ $\mathrm{d}\theta$ gần $\theta$", và gọi $B$ là dữ liệu $D$. Xác suất của $A$ là một mật độ nhân với độ rộng, $p(\theta)\,\mathrm{d}\theta$. Độ rộng xuất hiện ở cả hai vế và triệt tiêu, nên định lí trở thành
$$ p(\theta \mid D) = \frac{P(D \mid \theta)\, p(\theta)}{P(D)} , \qquad P(D) = \int P(D \mid \theta)\, p(\theta)\, \mathrm{d}\theta . $$ {#eq:bay-theorem}
Mỗi thành phần có một tên riêng:

- $p(\theta)$ là tiên nghiệm: điều bạn tin về $\theta$ trước khi có dữ liệu, viết dưới dạng một mật độ.
- $P(D \mid \theta)$ là hàm hợp lí $L(\theta)$ của @eq:lik-def, xác suất của dữ liệu ứng với mỗi giá trị của $\theta$.
- $p(\theta \mid D)$ là **phân bố hậu nghiệm**, gọi tắt là hậu nghiệm: điều bạn tin về $\theta$ sau khi có dữ liệu.
- $P(D)$ là bằng chứng, xác suất của dữ liệu lấy trung bình theo tiên nghiệm. Tích phân của nó là quy tắc cộng của @eq:prb-total, với hai trường hợp được thay bằng mọi giá trị của $\theta$.

Bằng chứng không phụ thuộc vào $\theta$. Nó làm cho diện tích dưới hậu nghiệm bằng 1, và không động gì đến hình dạng:
$$ p(\theta \mid D) \propto L(\theta)\, p(\theta) . $$ {#eq:bay-proportional}
Hậu nghiệm là hàm hợp lí nhân với tiên nghiệm, rồi chỉnh cho diện tích bằng 1. Tìm hiểu một tham số theo cách này, với một xác suất cho mọi giá trị nó có thể nhận, gọi là **suy luận Bayes**. Nó hiểu xác suất là mức độ tin tưởng, cách hiểu thứ hai của @sec:prb-rules. Tham số không đổi từ lần đo này sang lần đo khác; hiểu biết của bạn về nó mới thay đổi.

Khi tham số chỉ có hai giá trị, tích phân trong @eq:bay-theorem là tổng của hai số hạng, như trong @eq:prb-total. Chương 1 đã hỏi xác suất để 12 sự kiện trên phông 4,2 không chứa tín hiệu nào là bao nhiêu. @exr:bay-signal trả lời bằng dạng này, và đáp số phụ thuộc vào điều bạn đã tin từ trước.

## Mười hai số đếm

::: example ex:bay-twelve (Hậu nghiệm của một trung bình Poisson)
Một máy đếm ghi được 12 số đếm trong một lần đo. Lấy một tiên nghiệm phẳng theo trung bình $\mu$ với $\mu > 0$. Tìm hậu nghiệm, trung bình, mốt và trung vị của nó, và xác suất để $\mu$ lớn hơn 15.

*Ước lượng.* Hàm hợp lí của Chương 2 có đỉnh ở 12 và độ rộng $\sqrt{12} \approx 3.5$ (@sec:lik-intervals). Một tiên nghiệm phẳng không làm đổi hình dạng ấy. Vậy hậu nghiệm hẳn nằm gần 12 và trải ra khoảng 3,5. Giá trị 15 nằm cao hơn đỉnh chưa tới một độ rộng, nên khoảng một phần năm đến một phần ba hậu nghiệm sẽ nằm phía trên nó.

*Giải.* Hàm hợp lí là $L(\mu) = \mu^{12} e^{-\mu}/12!$, còn tiên nghiệm là một hằng số. Theo @eq:bay-proportional, hậu nghiệm tỉ lệ với $\mu^{12} e^{-\mu}$. Diện tích của nó là $\int_0^\infty \mu^{12} e^{-\mu}\,\mathrm{d}\mu = 12!$, nên
$$ p(\mu \mid 12) = \frac{\mu^{12} e^{-\mu}}{12!} . $$ {#eq:bay-gamma}
Một mật độ tỉ lệ với $\mu^{a-1} e^{-b\mu}$ được gọi là mật độ gamma có hình dạng $a$ và tốc độ $b$. Mật độ này có $a = 13$ và $b = 1$. Trung bình của nó là 13, và độ lệch chuẩn là $\sqrt{13} = 3.61$ (@exr:bay-gamma). Mốt, tức điểm cao nhất, ở 12, và trung vị là 12,67. Diện tích phía trên 15 là
$$ P(\mu > 15 \mid 12) = \int_{15}^{\infty} \frac{\mu^{12} e^{-\mu}}{12!}\, \mathrm{d}\mu = 0.268 . $$

*Kiểm tra.* Lấy tích phân từng phần mười hai lần, diện tích phía trên 15 trở thành $\sum_{k=0}^{12} e^{-15}\, 15^k/k!$. Đó là xác suất để có nhiều nhất 12 số đếm khi trung bình Poisson bằng 15, và nó cũng bằng 0,268. Hàm Go `Posterior` của @sec:bay-grid tính cùng hậu nghiệm này trên 4000 ô từ 0 đến 40. Phép kiểm thử của nó tìm ra trung bình 13 và độ lệch chuẩn $\sqrt{13}$ sai không quá $10^{-4}$, cùng trung vị 12,668.
:::

Hậu nghiệm bị lệch, với một đuôi dài về phía $\mu$ lớn. Vì thế ba tâm của nó khác nhau: mốt 12, trung vị 12,67 và trung bình 13. Với tiên nghiệm phẳng, mốt chính là cực đại của hàm hợp lí, tức ước lượng của Chương 2. Cái đuôi kéo trung bình lên cao hơn một số đếm.

Khoảng từ hàm hợp lí của Chương 2, từ 8,86 đến 15,81 (@sec:lik-intervals), chứa 68,0 phần trăm hậu nghiệm này. Khoảng trung tâm, khoảng để lại 16 phần trăm hậu nghiệm ở mỗi bên, chạy từ 9,46 đến 16,54. Cả hai đều chứa 68 phần trăm, nhưng chúng là hai khoảng khác nhau. Một mục sau của chương sẽ chọn giữa chúng.

## Hậu nghiệm hôm qua là tiên nghiệm hôm nay

Giả sử 12 số đếm đến từ lần đo thứ hai, còn lần đo thứ nhất cùng độ dài cho 8. Bắt đầu từ một tiên nghiệm phẳng trước lần đo thứ nhất. Sau lần đo ấy, hậu nghiệm là $\mu^8 e^{-\mu}/8!$, mật độ gamma có hình dạng 9. Dùng nó làm tiên nghiệm cho lần đo thứ hai. Khi đó @eq:bay-proportional cho
$$ p(\mu \mid 8, 12) \propto \mu^{12} e^{-\mu} \cdot \mu^{8} e^{-\mu} = \mu^{20} e^{-2\mu} . $$ {#eq:bay-update}
Đây là mật độ gamma có hình dạng 21 và tốc độ 2. Trung bình của nó là $21/2 = 10.5$, và độ lệch chuẩn là $\sqrt{21}/2 = 2.29$. @fig:bay-bayes vẽ ba đường cong. Hậu nghiệm nằm giữa tiên nghiệm và hàm hợp lí, và hẹp hơn cả hai.

::: figure fig:bay-bayes {fig=f6-04-bayes width=1}
Định lí Bayes cho một trung bình Poisson. Tiên nghiệm (nét đứt) là hậu nghiệm của lần đo thứ nhất với 8 số đếm, mật độ gamma có hình dạng 9. Hàm hợp lí (nét mảnh) là $P(12 \mid \mu)$ của lần đo thứ hai với 12 số đếm; diện tích của nó theo $\mu$ bằng 1, nên nó được vẽ nguyên như vậy. Hậu nghiệm (nét liền) là tích của hai đường chia cho bằng chứng 0,060: mật độ gamma có hình dạng 21 và tốc độ 2, với trung bình 10,5 và độ lệch chuẩn 2,29.
:::

Kết quả này giống hệt kết quả của 20 số đếm trong một lần đo dài gấp đôi. Hàm hợp lí của lần đo ấy là $(2\mu)^{20} e^{-2\mu}/20!$, có cùng hình dạng theo $\mu$. Vậy lấy dữ liệu trong một bước hay hai bước, theo thứ tự nào, cũng không quan trọng. Định lí Bayes dùng hai lần cho đúng kết quả của nó khi dùng một lần trên toàn bộ dữ liệu (@exr:bay-two-runs).

Bằng chứng của lần đo thứ hai là diện tích dưới tích của tiên nghiệm và hàm hợp lí:
$$ P(12 \mid 8) = \int_0^\infty \frac{\mu^{8} e^{-\mu}}{8!}\, \frac{\mu^{12} e^{-\mu}}{12!}\, \mathrm{d}\mu = \frac{20!}{8!\; 12!\; 2^{21}} = 0.060 . $$
Nó là xác suất của 12 số đếm ở lần đo thứ hai, dự đoán từ 8 số đếm của lần thứ nhất. Bằng chứng không góp phần gì vào hình dạng của hậu nghiệm. Nó quay lại ở Chương 10, nơi bằng chứng của hai mô hình quyết định chọn mô hình nào.

## Khi nào nó thất bại

Định lí Bayes là chính xác. Thứ có thể hỏng là tiên nghiệm: nó phải được nói ra, và dạng của nó phụ thuộc vào biến dùng để viết nó. Lại lấy 12 số đếm. Giả sử bạn nói mình không biết gì về thời gian trung bình giữa hai số đếm, $\tau = 1/\mu$, và chọn một tiên nghiệm phẳng theo $\tau$. Theo @eq:prb-density-change, một mật độ phẳng theo $\tau$, khi viết thành mật độ theo $\mu$, tỉ lệ với $|\mathrm{d}\tau/\mathrm{d}\mu| = 1/\mu^2$. Hậu nghiệm trở thành $\mu^{10} e^{-\mu}/10!$, mật độ gamma có hình dạng 11, với trung bình 11 và mốt 10. Tiên nghiệm phẳng theo $\mu$ đã cho 13 và 12.

Dữ liệu vẫn thế; chỉ có biến mà theo đó tiên nghiệm phẳng là thay đổi. Hàm hợp lí không hành xử như vậy. Cực đại của nó ở $\mu = 12$, tức $\tau = 1/12$, dù bạn dùng biến nào (@exr:lik-reparam). Vậy một tiên nghiệm phẳng không phải là lời tuyên bố rằng bạn không biết gì. Nó là một lựa chọn, và @sec:bay-priors bàn về lựa chọn ấy.

::: check chk:bay-theorem
1. Một lần đo cho 5 số đếm, và tiên nghiệm phẳng theo $\mu$. Hậu nghiệm, trung bình và mốt của nó là gì?
2. Hậu nghiệm của lần đo thứ nhất với 3 số đếm, từ một tiên nghiệm phẳng, là tiên nghiệm của lần đo thứ hai cùng độ dài với 7 số đếm. Hậu nghiệm sau cả hai lần đo là gì, và trung bình của nó bằng bao nhiêu?
3. Vì sao có thể bỏ qua bằng chứng khi bạn chỉ cần hình dạng của hậu nghiệm?
:::
