---
title: Suy luận Bayes
source: content/F6-data-analysis-for-physicists/04-bayesian-inference/index.md
source_hash: "9aab466e"
translator: agent:m1ch08
reviewed_by: ""
---

::: figure fig:bay-opening {fig=f6-04-opening width=1}
Giản đồ Hubble của 197 siêu tân tinh loại Ia trong DES-SN5YR có dịch chuyển đỏ dưới 0,1 [@sanchez2024; @des2024]. (a) Cấp sao cực đại $m$ của mỗi siêu tân tinh, đã hiệu chỉnh theo độ rộng và màu của đường cong ánh sáng, vẽ theo dịch chuyển đỏ $z$, kèm độ bất định. Ba đường là cấp sao dự kiến cho $H_0 = 65$, 70 và 75 km/s/Mpc, cùng dùng cấp sao tuyệt đối $M = -19.253$ của thang Cepheid [@riess2022]. (b) Cũng các điểm ấy trừ đi đường của 70, kèm trung bình có trọng số của chúng trong sáu ô của $\log z$. Đường của 65 nằm trên 0,161 và đường của 75 nằm dưới 0,150. Một giá trị $M$ sáng hơn sẽ đẩy cả ba đường xuống cùng nhau. Các điểm nói được gì về $H_0$, và bạn chắc chắn được đến đâu?
:::

Một siêu tân tinh loại Ia là vụ nổ của một sao lùn trắng, và lúc cực đại nó sáng với công suất gần như lần nào cũng như nhau. Sau khi hiệu chỉnh theo độ rộng của đường cong ánh sáng [@phillips1993] và theo màu, cấp sao cực đại chỉ chênh nhau khoảng 0,1 giữa các siêu tân tinh [@des2024]. Vì thế cấp sao biểu kiến $m$ cho biết khoảng cách của nó, qua môđun khoảng cách của A1 (@eq:dst-distance-modulus). Với khoảng cách $d$ tính bằng megaparsec, hệ thức đó là
$$ m - M = 5 \log_{10} d + 25 . $$ {#eq:bay-modulus}

Giản đồ Hubble của DES-SN5YR, công bố năm 2024, chứa 1829 siêu tân tinh như thế [@sanchez2024; @des2024]. Khảo sát Năng lượng Tối (Dark Energy Survey) tìm thấy 1635 trong số đó, còn 194 siêu tân tinh ở gần lấy từ các khảo sát trước. @fig:bay-opening vẽ 197 siêu tân tinh gần nhất, dưới $z = 0.1$, gần như tất cả đến từ các khảo sát trước. Ở đó định luật Hubble, $d = cz/H_0$, sai không quá 8 phần trăm (@sec:hub-hubble-law). @sec:bay-grid thêm số hạng hiệu chỉnh, và các đường trong hình đã tính đến nó. Đưa định luật vào @eq:bay-modulus:
$$ m \approx M - 5 \log_{10} H_0 + 5 \log_{10} cz + 25 , $$ {#eq:bay-hubble-line}
với $H_0$ tính bằng km/s/Mpc và $cz$ tính bằng km/s. Các điểm đi lên dọc một đường có độ dốc 5 cho mỗi lần $z$ tăng mười lần, đúng như mong đợi. Độ cao của chúng chỉ xác định tổng $M - 5\log_{10} H_0$.

Đó là cái bẫy của giản đồ này. Một giá trị $H_0$ lớn hơn 7 phần trăm hạ mọi đường xuống $5\log_{10} 1.07 = 0.15$. Một giá trị $M$ sáng hơn 0,15 cũng làm đúng như vậy. Vì thế không thể lấy $H_0$ từ giản đồ Hubble này nếu không có một cấp sao tuyệt đối đã được hiệu chuẩn. Phần thực hành của chương lấy $M$ từ nhóm SH0ES [@riess2022]. Họ đo các sao Cepheid trong những thiên hà gần từng có một siêu tân tinh loại Ia, tức là bậc thang mà A1 leo lên ở @sec:hub-distance-ladder. DES tính mỗi môđun khoảng cách bằng cấp sao cực đại đã hiệu chỉnh trừ đi một cấp sao tuyệt đối cố định, và ghi rằng các môđun này giả định $H_0 = 70$ [@des2024]. Tệp dữ liệu có cả hai cấp sao, và hiệu của chúng bằng $-19.3232$ với mọi siêu tân tinh. Với $M = -19.253$ của SH0ES, các điểm của @fig:bay-opening nằm hơi thấp hơn đường của 70.

Vậy sau khi đã thấy các siêu tân tinh, bạn nên tin gì về $H_0$? Hàm hợp lí của Chương 2 không trả lời được câu hỏi đó. Nó cho xác suất của dữ liệu ứng với mỗi giá trị của tham số, chứ không cho xác suất của một giá trị (@sec:lik-function). Muốn có điều đó, bạn cần định lí Bayes của @sec:prb-rules, cùng một phát biểu về điều bạn đã tin trước khi có dữ liệu.

@sec:bay-theorem biến một hàm hợp lí và một phân bố tiên nghiệm thành một phân bố hậu nghiệm, trước hết cho giá trị trung bình Poisson với 12 số đếm. @sec:bay-priors hỏi tiên nghiệm từ đâu ra, và chúng quan trọng đến đâu với 3 số đếm, với 300 và khi không có số đếm nào. @sec:bay-grid tính hậu nghiệm trên một lưới bằng Go, cho một tham số và cho hai. Ví dụ của nó tìm độ dời của các môđun và độ giảm tốc của sự giãn nở từ 955 siêu tân tinh. @sec:bay-marginal lấy tích phân bỏ đi một tham số mà câu hỏi không quan tâm, và hỏi giá trị trung tâm nào nên đại diện cho một hậu nghiệm. @sec:bay-intervals đưa ra khoảng khả tín và đặt chúng cạnh khoảng tin cậy của Chương 2. Phần thực hành ở @sec:bay-hubble-lab sau đó tìm $H_0$. Mã nguồn là gói Go `examples/F6/posterior`. Nó được kiểm thử trên những hậu nghiệm đã biết công thức, rồi trên siêu tân tinh mô phỏng, và sau cùng trên chính các con số của DES-SN5YR mà bài viết in ra.

## Mục tiêu

Sau chương này, bạn có thể:

- viết định lí Bayes cho một tham số, và nói tiên nghiệm, hàm hợp lí, hậu nghiệm và bằng chứng mỗi thứ là gì;
- tìm hậu nghiệm của giá trị trung bình Poisson với tiên nghiệm phẳng, và cập nhật nó bằng số đếm của lần đo thứ hai;
- chọn giữa tiên nghiệm phẳng, tiên nghiệm phẳng theo logarit và tiên nghiệm Jeffreys, và nói khi nào lựa chọn ấy có ảnh hưởng;
- biến một phép đo trước thành tiên nghiệm, và nói khi nào không nên kết hợp hai kết quả;
- tính hậu nghiệm trên lưới cho một và hai tham số, và kiểm tra rằng lưới phủ hết nó;
- lấy tích phân bỏ đi một tham số, và báo cáo trung bình, trung vị hoặc mốt của hậu nghiệm;
- đưa ra một khoảng khả tín, và nói nó khác khoảng tin cậy ở chỗ nào;
- tìm $H_0$ từ các siêu tân tinh với một cấp sao tuyệt đối đã hiệu chuẩn.

## Bạn đã sẵn sàng chưa?

Chương này dùng định lí Bayes (@sec:prb-rules), phân bố Poisson (@sec:prb-poisson), khoảng từ hàm hợp lí (@sec:lik-intervals) và trung bình có trọng số (@sec:cmb-weighted-mean). Hãy thử các câu hỏi sau.

::: check chk:bay-ready
1. Một phép nhận dạng cho qua 95 phần trăm electron và 1 phần trăm pion. Trong số ứng viên, 20 phần trăm là electron. Trong những ứng viên được cho qua, bao nhiêu phần là electron? (@sec:prb-rules)
2. Một máy đếm có trung bình 10 số đếm mỗi lần đo. Xác suất để một lần đo cho đúng 12 số đếm là bao nhiêu? (@sec:prb-poisson)
3. Một lần đo cho 12 số đếm. Hàm hợp lí Poisson $L(\mu)$ đạt cực đại ở đâu, và quy tắc nào cho khoảng một độ lệch chuẩn của nó? (@sec:lik-intervals)
4. Hai kết quả là $5.0 \pm 0.2$ và $5.6 \pm 0.2$. Trung bình có trọng số của chúng và độ bất định của nó là bao nhiêu? (@sec:cmb-weighted-mean)
:::

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. (1) Một thí nghiệm thấy 3 số đếm và một thí nghiệm khác thấy 300. Ở thí nghiệm nào lựa chọn tiên nghiệm làm đáp số thay đổi nhiều hơn, so với độ rộng của hậu nghiệm? (2) Một tiên nghiệm phẳng theo tốc độ trung bình $\mu$. Nó có phẳng theo thời gian trung bình giữa hai số đếm, $\tau = 1/\mu$, không? (3) Một hậu nghiệm của hai tham số được tính trên lưới có 100 ô dọc mỗi trục. Cũng lưới ấy cần bao nhiêu ô cho 20 tham số? @sec:bay-theorem, @sec:bay-priors và @sec:bay-grid cho câu trả lời, và @exr:bay-predict-check mời bạn kiểm tra câu trả lời của mình.
