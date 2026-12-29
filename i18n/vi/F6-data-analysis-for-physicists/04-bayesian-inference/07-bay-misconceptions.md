---
title: Các quan niệm sai
source: content/F6-data-analysis-for-physicists/04-bayesian-inference/07-bay-misconceptions.md
source_hash: "4b7eb954"
translator: agent:m1ch08
reviewed_by: ""
---

Bốn ý tưởng sai về suy luận Bayes. Mỗi ý tưởng dưới đây đi kèm với bằng chứng của chương này chống lại nó.

::: misconception mis:bay-flat-prior (Tiên nghiệm phẳng không nói gì cả)
Một tiên nghiệm phẳng theo một biến thì không phẳng theo biến khác. Phẳng theo tốc độ $\mu$, nó cho trung bình 13 với 12 số đếm; phẳng theo thời gian $\tau = 1/\mu$, nó cho 11 (@sec:bay-theorem). Sau 0 số đếm, tiên nghiệm phẳng đặt giới hạn 95 phần trăm ở 3,00, còn tiên nghiệm Jeffreys đặt ở 1,92 (@sec:bay-priors). Gần không, tiên nghiệm phẳng cũng quyết định giới hạn của một tín hiệu trên phông (@sec:bay-intervals). Một tiên nghiệm phẳng là một phát biểu như mọi phát biểu khác, và một báo cáo phải nói rõ nó.
:::

::: misconception mis:bay-likelihood (Hậu nghiệm chính là hàm hợp lí)
Với tiên nghiệm phẳng, hai đường cong có cùng hình dạng, nên rất dễ lẫn. Nhưng hậu nghiệm là một mật độ theo tham số, có diện tích 1, còn hàm hợp lí thì không (@sec:lik-function). Hãy đổi tên tham số, và sự khác biệt hiện ra. Hàm hợp lí giữ nguyên các giá trị và đỉnh của nó, với 12 số đếm thì đỉnh nằm ở $\tau = 1/12$. Hậu nghiệm nhận thêm thừa số của @eq:prb-density-change, và mốt của nó dời tới $\tau = 1/14$ (@sec:bay-marginal). Lấy tích phân bỏ một tham số là một bước dành cho hậu nghiệm; hàm hợp lí không cho phép bước ấy nếu thiếu tiên nghiệm.
:::

::: misconception mis:bay-same-interval (Khoảng khả tín 95 phần trăm và khoảng tin cậy 95 phần trăm là một)
Đôi khi các con số của chúng trùng nhau: với 12 số đếm, khoảng mật độ cao nhất ở mức 68 phần trăm chính là khoảng hợp lí của Chương 2, từ 8,86 đến 15,81. Ý nghĩa của chúng thì không bao giờ trùng. Khoảng khả tín cho xác suất của tham số với dữ liệu đang có. Khoảng tin cậy cho tỉ lệ các thí nghiệm có khoảng chứa một giá trị thật cố định (@sec:bay-intervals). Gần một giới hạn, các con số cũng tách ra. Với phông 4,2 và 2 số đếm, giới hạn trên khả tín của tín hiệu là 4,14, còn giới hạn cổ điển là 2,10. Với 0 số đếm, quy tắc cổ điển không để lại tín hiệu nào, trong khi giới hạn khả tín là 3,00.
:::

::: misconception mis:bay-subjective (Kết quả Bayes mang tính chủ quan, nên không phải khoa học)
Tiên nghiệm được viết ra, và ai cũng có thể làm lại phép phân tích với một tiên nghiệm khác. Khi dữ liệu nhiều, lựa chọn này hầu như không quan trọng. Với 300 số đếm, ba tiên nghiệm của @sec:bay-priors dịch trung bình đi 1, bằng một phần mười bảy độ rộng. Trong bài thực hành, một tiên nghiệm phẳng theo $\ln H_0$ dịch $H_0$ đi 0,01 km/s/Mpc. Khi dữ liệu ít, lựa chọn có quan trọng, và một báo cáo nên trình bày nó thay vì giấu đi. Tiên nghiệm quan trọng nhất trong bài thực hành, giá trị $M$ từ các sao Cepheid, hoàn toàn không phải chuyện sở thích. Đó là một phép đo trước đó, có độ bất định riêng, và nó tạo ra 0,89 trong số 0,93 km/s/Mpc (@sec:bay-hubble-lab). Một phép phân tích cổ điển cũng phải lựa chọn, chẳng hạn thống kê của nó và loại khoảng mà nó đưa ra.
:::
