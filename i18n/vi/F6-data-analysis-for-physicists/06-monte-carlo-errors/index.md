---
title: Sai số Monte Carlo
source: content/F6-data-analysis-for-physicists/06-monte-carlo-errors/index.md
source_hash: "41a0b4d6"
translator: agent:m1ch08
reviewed_by: ""
---

::: figure fig:mce-opening {fig=f6-06-opening width=1}
Hai chuỗi Metropolis một triệu bước trên hậu nghiệm của một giá trị trung bình Poisson từ 12 số đếm. Tiên nghiệm là phẳng, và trung bình chính xác là 13. (a) Hai nghìn bước đầu của mỗi chuỗi. Chuỗi trên đi những bước có độ rộng 8 và chấp nhận 45,7 phần trăm số bước. Chuỗi dưới đi những bước có độ rộng 0,35 và chấp nhận 96,8 phần trăm. (b) Trung bình của $n$ bước đầu của mỗi chuỗi, với $n$ từ 100 tới một triệu. Ở cuối, hai trung bình là 13,007 và 12,990. Các dải là một sai số về mỗi phía, $0.0079 \sqrt{10^6/n}$ và $0.079 \sqrt{10^6/n}$.
:::

Chương 5 lấy mẫu các hậu nghiệm bằng chuỗi Markov và dùng trung bình của một chuỗi làm trung bình của hậu nghiệm. Chương ấy chưa hề nói nên tin trung bình ấy tới đâu. @fig:mce-opening chạy hai chuỗi một triệu bước trên hậu nghiệm của 12 số đếm, có trung bình đúng bằng 13. Cả hai chuỗi đều đúng, và cả hai đều dừng gần 13: chuỗi thứ nhất ở 13,007, chuỗi thứ hai ở 12,990. Vết của chúng trong ô (a) trông khác hẳn nhau. Chuỗi thứ nhất nhảy qua hậu nghiệm trong vài bước, còn chuỗi thứ hai cần hàng nghìn bước ngắn để đi qua nó.

Mỗi trung bình đúng được mấy chữ số? Công thức của các lần rút độc lập, $\sigma/\sqrt{N}$, cho cùng một đáp số với cả hai. Mỗi chuỗi có độ lệch chuẩn 3,6 và một triệu điểm, nên $\sigma/\sqrt{N} = 0.0036$. Đáp số ấy sai với cả hai chuỗi, và sai nặng với chuỗi thứ hai. Theo ước lượng ở @sec:mce-autocorrelation, sai số của trung bình thứ nhất là 0,0079, còn sai số của trung bình thứ hai lớn gấp mười lần, 0,079. Chuỗi thứ nhất cho $13.007 \pm 0.008$, đúng tới cỡ 0,01: 13,01. Chuỗi thứ hai cho $12.99 \pm 0.08$, đúng tới cỡ 0,1: 13,0. Các dải của ô (b) cho thấy những sai số này. Ở cuối, mỗi trung bình nằm cách 13 không quá một sai số. Trên đường đi, chuỗi thứ hai lạc xa tới 15,4 gần bước 8000, cách 13 gần ba lần sai số của nó. Những dao động chậm của nó là cùng một tương quan ấy, nhìn trên một thang dài hơn.

Hai sai số khác nhau vì các điểm của một chuỗi có tương quan với nhau. Mỗi điểm nằm gần điểm trước nó, và chuỗi rụt rè lặp lại gần như cùng một giá trị trong hàng trăm bước. Một triệu điểm như thế chỉ mang lượng thông tin của khoảng 2000 lần rút độc lập. Chương này đo sự mất mát ấy và biến nó thành một sai số.

@sec:mce-autocorrelation đo tương quan của các điểm bằng hàm tự tương quan, rồi cộng nó lại thành thời gian tích phân $\tau_\mathrm{int}$. Khi đó sai số của một trung bình là $\sigma \sqrt{2\tau_\mathrm{int}/N}$. Chuỗi của quá trình AR(1), có $\tau_\mathrm{int}$ đã biết chính xác, dùng để thử phương pháp. @sec:mce-binning tìm cùng sai số ấy từ trung bình của các khối của chuỗi, không cần hàm tự tương quan. Sai số tăng theo độ dài của khối và dừng lại ở một vùng phẳng. @sec:mce-bootstrap chuyển sang những sai số không công thức nào cho được, như sai số của một trung vị hay của một tỉ số. Mục ấy tìm chúng bằng cách lấy mẫu lại dữ liệu. @sec:mce-jackknife tìm sai số và độ chệch bằng cách bỏ đi từng số đo một. @sec:mce-failures làm các phương pháp thất bại trên các số đo có tương quan, trên các thống kê nhảy bậc và trên các mẫu nhỏ. Bài thực hành của @sec:mce-pendulum-lab đo chu kì của một chiếc điện thoại đung đưa như một con lắc. Ở đó các chu kì kéo ngược nhau, và cả bootstrap lẫn các khối đều không cho đúng sai số của trung bình của chúng. @sec:mce-misconceptions nêu ba ý nghĩ sai. Mã nguồn là gói Go `examples/F6/mcerr`, và mô phỏng `bootstrap` ghi ra dữ liệu của các hình.

## Mục tiêu

Sau chương này, bạn có thể:

- giải thích vì sao $\sigma/\sqrt{N}$ đánh giá thấp sai số của trung bình một chuỗi;
- tính hàm tự tương quan của một chuỗi, và thời gian tích phân của nó với cửa sổ của Sokal;
- biến thời gian tích phân thành một sai số và một cỡ mẫu hiệu dụng;
- tìm sai số của một trung bình từ các khối, và đọc vùng phẳng của sai số theo độ dài của khối;
- cho sai số của một trung vị hay một tỉ số bằng bootstrap, cùng khoảng phân vị của nó;
- nói một sai số cần bao nhiêu mẫu bootstrap;
- tìm sai số và độ chệch của một thống kê bằng phương pháp jackknife;
- nhận ra khi nào bootstrap và jackknife thất bại, và dùng gì thay cho chúng;
- đo chu kì của một con lắc bằng con quay hồi chuyển của điện thoại, và cho sai số của chu kì trung bình.

## Bạn đã sẵn sàng chưa?

Chương này dùng sai số chuẩn của một trung bình (@sec:rep-standard-error), phương sai của một tổng (@sec:cov-law) và sự lan truyền sai số (@sec:prp-products). Chương cũng dùng chuỗi Metropolis trên hậu nghiệm của 12 số đếm (@sec:mcm-metropolis-hastings). Hãy thử các câu hỏi sau.

::: check chk:mce-ready
1. Một trăm lần rút độc lập có độ lệch chuẩn 2. Sai số của trung bình của chúng là bao nhiêu? Bao nhiêu lần rút thì cho sai số 0,02? (@sec:rep-standard-error)
2. Hai biến $x$ và $y$ có phương sai bằng 1 và hệ số tương quan $\rho$. Phương sai của $x + y$ là bao nhiêu? (@sec:cov-law)
3. Một đại lượng $R = a/b$ có $a = 10.0 \pm 0.2$ và $b = 5.0 \pm 0.1$, với các sai số độc lập. Sai số của $R$ là bao nhiêu? (@sec:prp-products)
4. Một chuỗi Metropolis chấp nhận 97 phần trăm số bước. Nó là một chuỗi rụt rè hay một chuỗi liều lĩnh? (@sec:mcm-tuning)
:::

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. (1) Một chuỗi một triệu bước có tương quan 0,9 giữa hai điểm kề nhau, và tương quan của hai điểm cách nhau $k$ bước là $0.9^k$. Sai số của trung bình của nó gấp bao nhiêu lần $\sigma/\sqrt{N}$: khoảng 1,1, khoảng 4, hay khoảng 10? (2) Bạn cắt một chuỗi thành các khối $b$ bước và tính sai số của trung bình từ độ tản mát của các trung bình khối. Sai số ấy tăng, giảm hay giữ nguyên khi $b$ tăng? (3) Bạn rút ngẫu nhiên 15 số, có hoàn lại, từ 15 chu kì đã đo. Trung bình có bao nhiêu trong 15 chu kì ấy xuất hiện trong mẫu mới? @sec:mce-autocorrelation, @sec:mce-binning và @sec:mce-bootstrap cho câu trả lời, và @exr:mce-predict-check mời bạn kiểm tra câu trả lời của mình.
