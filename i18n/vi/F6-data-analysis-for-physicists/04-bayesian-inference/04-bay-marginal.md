---
title: Biên hoá
source: content/F6-data-analysis-for-physicists/04-bayesian-inference/04-bay-marginal.md
source_hash: "ca3e37d1"
translator: agent:m1ch08
reviewed_by: ""
---

Bài thực hành của chương này hỏi về $H_0$, và $H_0$ chỉ chạm tới các siêu tân tinh qua độ dời $\Delta$. Độ giảm tốc $q_0$ có mặt trong mô hình vì các siêu tân tinh ở xa cần đến nó, nhưng bài thực hành không hỏi về nó. Thế mà lưới của @sec:bay-grid lại chứa hậu nghiệm của cả hai. Mục này rút hậu nghiệm ấy về hậu nghiệm của riêng $\Delta$. Sau đó nó hỏi con số nào nên đại diện cho một hậu nghiệm.

## Lấy tích phân bỏ một tham số

Quy tắc xác suất toàn phần cộng xác suất của $B$ qua các trường hợp của $A$ (@eq:prb-total). Với một tham số, các trường hợp tạo thành một dải liên tục, và tổng trở thành tích phân:
$$ p(\Delta \mid D) = \int p(\Delta, q_0 \mid D)\, \mathrm{d}q_0 . $$ {#eq:bay-marginal}
Bước này gọi là **biên hoá**, và $p(\Delta \mid D)$ là hậu nghiệm biên của $\Delta$. Nó cho xác suất của từng giá trị của $\Delta$, dù $q_0$ có giá trị nào. Mọi giá trị có thể của $q_0$ đều góp phần, mỗi giá trị với trọng số hậu nghiệm của riêng nó. Trên lưới, tích phân trở thành tổng qua các ô của $q_0$, nhân với bề rộng của ô. Các đường cong dọc hai cạnh của @fig:bay-grid2 được tính theo cách này:

```go file=examples/F6/posterior/posterior.go region=marginal
// MarginalX returns the posterior of the first parameter by itself: at each X, the density summed over
// the cells of the second parameter, times their width. The second parameter is integrated out.
func (g Grid2) MarginalX() Grid {
    m := Grid{X: g.X, P: make([]float64, len(g.X)), DX: g.DX}
    for i := range g.P {
        for j := range g.P[i] {
            m.P[i] += g.P[i][j] * g.DY
        }
    }
    return m
}
```

Phép kiểm thử `TestMarginal` kiểm tra rằng các hậu nghiệm biên có đúng độ lệch chuẩn mà `Cov` tìm thấy trên cả lưới. Hậu nghiệm biên của $\Delta$ có trung bình 0,0317 và độ lệch chuẩn 0,0082, và trung vị của nó cũng là 0,0317.

## Hậu nghiệm biên và lát cắt

Có một lối tắt hấp dẫn: cố định $q_0$ ở giá trị tốt nhất của nó, rồi đọc hậu nghiệm của $\Delta$ dọc theo đường thẳng ấy. Đó là một lát cắt của lưới, không phải hậu nghiệm biên. Tại mốt, $q_0 = -0.449$, lát cắt có độ lệch chuẩn 0,0045, nhỉnh hơn một nửa của hậu nghiệm biên. Lát cắt làm như thể $q_0$ đã được biết chính xác. Hậu nghiệm biên để $q_0$ trải khắp hậu nghiệm của nó, và hệ số tương quan 0,835 chuyển độ trải ấy sang $\Delta$.

Với một hậu nghiệm Gauss của hai tham số, hai độ rộng liên hệ với nhau bằng một công thức. Nếu hậu nghiệm biên có độ lệch chuẩn $\sigma_\Delta$ và hệ số tương quan là $r$, thì lát cắt qua mốt có
$$ \sigma_{\Delta \mid q_0} = \sigma_\Delta \sqrt{1 - r^2} . $$ {#eq:bay-slice}
Với $r = 0.835$, thừa số này là 0,550, và $0.0082 \times 0.550 = 0.0045$, đúng như lưới tìm ra. Hai tham số không tương quan có cùng độ rộng theo cả hai cách. Khi $r = 0.99$, độ rộng của lát cắt chỉ bằng một phần bảy độ rộng của hậu nghiệm biên.

Một lát cắt đặt sai chỗ còn tệ hơn. Mô hình chuẩn của vũ trụ học, với 30 phần trăm năng lượng nằm ở vật chất, có $q_0 = -0.55$. Cố định $q_0$ ở đó, và các siêu tân tinh cho $\Delta = 0.0052 \pm 0.0045$. Giá trị ấy nằm dưới trung bình của hậu nghiệm biên 3,2 độ lệch chuẩn biên, với một độ bất định trông nhỏ hơn. Bài thực hành mang độ dịch này sang $H_0$. Chương 2 lấy giá trị tốt nhất của tham số kia tại mỗi điểm (@sec:lik-intervals), và Chương 8 đặt profile ấy cạnh hậu nghiệm biên.

::: figure fig:bay-marginal {fig=f6-04-marginal width=1}
Hậu nghiệm biên, lát cắt và các tâm. (a) Hậu nghiệm của độ dời $\Delta$ từ 955 siêu tân tinh dưới $z = 0.5$. Đường cong màu nhấn là hậu nghiệm biên, đã lấy tích phân bỏ $q_0$: $0.0317 \pm 0.0082$. Đường liền mảnh là lát cắt tại mốt, $q_0 = -0.449$: $0.0317 \pm 0.0045$. Đường nét đứt là lát cắt tại $q_0 = -0.55$: $0.0052 \pm 0.0045$. (b) Hậu nghiệm của 12 số đếm với tiên nghiệm phẳng, theo trung bình $\mu$. Các vạch đứng đánh dấu mốt 12 (nét liền), trung vị 12,67 (nét đứt) và trung bình 13 (chấm chấm). (c) Cùng hậu nghiệm ấy theo $\tau = 1/\mu$, với mốt $1/14$, trung vị $1/12.67$ và trung bình $1/12$, đánh dấu theo cùng cách. Đọc thành tốc độ đếm, mốt 14 lúc này nằm trên trung bình 12.
:::

## Trung bình, trung vị hay mốt

Hậu nghiệm là cả một đường cong, nhưng kết quả thường là một con số kèm một khoảng. Con số nào? Hậu nghiệm của 12 số đếm có ba tâm: mốt 12, trung vị 12,67 và trung bình 13 (@sec:bay-theorem). Mỗi tâm trả lời một câu hỏi khác. Mốt là đỉnh của mật độ. Trung vị chia đôi xác suất. Trung bình là khối tâm của đường cong. Tính trung bình trên hậu nghiệm, thì trung bình cho sai số bình phương nhỏ nhất, còn trung vị cho sai số tuyệt đối nhỏ nhất.

Ba tâm cũng ứng xử khác nhau khi tham số được đặt tên lại. Viết cùng hậu nghiệm ấy theo thời gian trung bình giữa hai số đếm, $\tau = 1/\mu$. @eq:prb-density-change biến $\mu^{12} e^{-\mu}$ thành một mật độ tỉ lệ với $\tau^{-14} e^{-1/\tau}$. Mốt của nó ở $\tau = 1/14$ và trung bình ở $1/12$. Trong khi đó, nghịch đảo của mốt và của trung bình theo $\mu$ là $1/12$ và $1/13$. Trung vị của nó là $1/12.668$, đúng bằng nghịch đảo của trung vị theo $\mu$. Một phép đổi biến giữ nguyên thứ tự các giá trị thì giữ một nửa xác suất ở mỗi bên của cùng một điểm. Vì thế chỉ có trung vị đi theo biến. Phép kiểm thử `TestCentres` kiểm tra ba giá trị này trên một lưới theo $\tau$.

Với tiên nghiệm phẳng, mốt là cực đại của hàm hợp lí, tức ước lượng của Chương 2. Nhưng cực đại của hàm hợp lí không phụ thuộc vào biến (@sec:lik-function), còn mốt của hậu nghiệm thì có. Theo $\tau$, hàm hợp lí đạt đỉnh tại $1/12$, còn hậu nghiệm tại $1/14$. Với một hậu nghiệm đối xứng quanh một đỉnh, ba tâm trùng nhau, như với $\Delta$. Với một hậu nghiệm lệch, hãy nói rõ bạn đưa ra tâm nào. Nhiều kết quả đưa ra mốt hoặc trung vị, kèm một khoảng lấy từ @sec:bay-intervals.

## Khi nào nó thất bại

Hậu nghiệm biên lấy tích phân trên toàn miền tiên nghiệm của tham số kia. Khi dữ liệu xác định được tham số ấy, miền không quan trọng. Khi dữ liệu không xác định được, miền đi vào đáp số. Nhóm 197 siêu tân tinh dưới $z = 0.1$ hầu như không xác định được $q_0$ (@sec:bay-grid). Với tiên nghiệm phẳng cho $q_0$ từ $-2.5$ đến 1,5, hậu nghiệm biên của chúng cho $\Delta = 0.050 \pm 0.025$. Với tiên nghiệm phẳng từ $-1$ đến 0, nó cho $0.040 \pm 0.015$. Cả hai đều là hậu nghiệm biên trung thực, và chúng khác nhau vì các tiên nghiệm khác nhau. Các siêu tân tinh ở xa gỡ bỏ vấn đề này, vì chúng xác định $q_0$ tới $\pm 0.027$, nằm gọn bên trong mọi miền hợp lí.

::: check chk:bay-marginal
1. Một hậu nghiệm của hai tham số có dạng Gauss, với các độ lệch chuẩn biên 0,3 và 2 và hệ số tương quan 0,6. Độ lệch chuẩn của tham số thứ nhất trên một lát cắt qua mốt là bao nhiêu?
2. Vì sao hậu nghiệm biên của $\Delta$ rộng hơn lát cắt tại mốt của $q_0$, và khi nào hai cái bằng nhau?
3. Một hậu nghiệm theo $\mu$ có trung vị ở 4. Trung vị của cùng hậu nghiệm ấy theo $\ln \mu$ ở đâu?
:::
