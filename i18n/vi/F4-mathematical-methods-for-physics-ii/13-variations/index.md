---
title: Phép tính biến phân
source: content/F4-mathematical-methods-for-physics-ii/13-variations/index.md
source_hash: "641cab55"
translator: agent
reviewed_by: ""
---

Đặt hai máng từ cùng một điểm trên giá sách xuống cùng một điểm trên chiếc hộp, thấp hơn \qty{1.0}{m} và xa hơn \qty{2.0}{m} theo phương ngang. Máng thứ nhất là máng thẳng dài \qty{2.24}{m}. Máng thứ hai là đường cong dài \qty{2.45}{m}: lúc đầu đổ dốc, xuống thấp hơn điểm cuối \qty{3.4}{cm} rồi leo ngược lên điểm ấy (@fig:var-opening). Thả cùng lúc hai viên bi ở đầu hai máng. Viên bi trên máng thẳng mất \qty{1.19}{s}, viên trên máng cong chỉ mất \qty{0.95}{s}. Máng dài hơn lại thắng, sớm hơn một phần tư giây. Vì sao nó thắng, và có máng nào còn nhanh hơn nữa không?

::: figure fig:var-opening {fig=f4-13-opening width=1}
Hai máng từ giá sách đến điểm thấp hơn \qty{1.0}{m} và xa hơn \qty{2.0}{m}: máng thẳng và máng cong xuống thấp hơn điểm cuối \qty{3.4}{cm}. Hai viên bi thả cùng lúc được vẽ tại các thời điểm \qty{0.3}{s}, \qty{0.6}{s} và \qty{0.9}{s}. Viên bi trên máng cong đến nơi sau \qty{0.95}{s}, viên trên máng thẳng sau \qty{1.19}{s}.
:::

Tốc độ của viên bi chỉ phụ thuộc vào độ cao nó đã tụt xuống. Trong \qty{0.3}{s} đầu, viên bi trên máng cong tụt \qty{28}{cm}, còn viên trên máng thẳng chỉ tụt \qty{6}{cm}. Vì thế lúc nào viên bi trên máng cong cũng nhanh hơn, và điều đó bù lại quãng đường dài hơn. Máng rơi thẳng đứng cho tốc độ ngay lập tức, nhưng sau đó quãng đường còn lại dài nhất. Máng thẳng có quãng đường ngắn nhất, nhưng có tốc độ muộn. Máng tốt nhất nằm đâu đó giữa hai thái cực ấy. Mỗi máng cho một con số là thời gian của nó, và bài toán tìm máng cho con số nhỏ nhất. Ẩn số không còn là một số mà là cả một đường cong. Môn toán trả lời những câu hỏi như vậy là phép tính biến phân, và đường cong trong hình là đáp án nổi tiếng nhất của môn này.

Viên bi còn quay khi lăn, và chuyển động quay chiếm cùng một tỉ lệ năng lượng trên mọi máng. Do đó mọi thời gian đều bị nhân với cùng hệ số $\sqrt{7/5} = 1{,}18$, nên máng thắng vẫn là máng ấy. Một hạt trượt không ma sát mất \qty{1.01}{s} trên máng thẳng và \qty{0.81}{s} trên máng cong, và chương này làm việc với hạt.

Trước hết chương biến mỗi đường đi thành một con số, như thời gian đi, độ dài hay năng lượng của sợi xích. Rồi chương hỏi đường đi nào làm con số ấy dừng (@sec:var-functionals). Một thay đổi nhỏ của đường đi cho phương trình Euler-Lagrange của đường tốt nhất, và thay đổi bậc hai phân biệt cực tiểu với yên ngựa (@sec:var-euler-lagrange). Với hạt, phương trình cho đường cycloid, chính là đường cong ở đầu chương, với thời gian trượt xuống như nhau từ mọi điểm xuất phát (@sec:var-brachistochrone). Một điều kiện như độ dài cố định được đưa vào bằng một nhân tử, và cho ra dáng sợi xích treo cùng đường tròn (@sec:var-constraints). Ánh sáng đi theo đường nhanh nhất, từ đó ta có định luật khúc xạ và ảo ảnh trên mặt đường nóng (@sec:var-fermat). Con lắc chuyển động sao cho tác dụng dừng (@sec:var-action). Cuộc đua hai viên bi trên máng bìa các-tông kiểm tra đường cycloid bằng điện thoại (@sec:var-race-lab).

Math 3.0 cho các chứng minh. Phép tính biến phân có trong math3:N17, còn các nhân tử của cực tiểu có ràng buộc có trong math3:N2. Ở đây mỗi phiếm hàm kết thúc bằng một thời gian, một độ dài hay một hình dạng mà bạn đo được.

## Mục tiêu

Học xong chương này, bạn có thể:

- viết một đại lượng phụ thuộc vào cả một đường đi dưới dạng phiếm hàm: thời gian đi, độ dài, năng lượng của sợi xích;
- suy ra phương trình Euler-Lagrange từ một thay đổi nhỏ của đường đi, dùng các tích phân đầu, và nhờ thay đổi bậc hai biết được đường đi dừng có là cực tiểu không;
- tìm đường xuống nhanh nhất, tức đường cycloid, và thời gian trượt xuống trên nó từ điểm xuất phát bất kì;
- đưa vào một điều kiện như độ dài cố định bằng một nhân tử, rồi tìm sợi xích treo và vòng kín có diện tích lớn nhất;
- suy ra định luật khúc xạ từ đường đi nhanh nhất của ánh sáng, và vẽ một tia sáng ở nơi chiết suất thay đổi;
- hiểu nguyên lí Hamilton như một đường đi dừng, và đo thời gian cuộc đua hai viên bi để so với thời gian tính được.

## Bạn đã sẵn sàng chưa?

Chương này dùng năm công cụ của F3 và M1. Hãy thử trả lời các câu hỏi. Nếu sai câu nào, hãy đọc lại phần mà câu đó chỉ ra.

::: check chk:var-ready
1. Khai triển $\sqrt{1 + (m + u)^2}$ theo lũy thừa của $u$ đến $u^2$. Cho ba hệ số ứng với $m = 0{,}5$. (F3, Chương 2, Chuỗi Taylor)
2. Cho $\eta(x) = \sin\pi x$, bằng không tại $x = 0$ và $x = 1$. Dùng tích phân từng phần để chứng tỏ $\int_0^1 x^2\,\eta'\,\mathrm{d}x = -\int_0^1 2x\,\eta\,\mathrm{d}x$, rồi tìm giá trị của nó. (F3, Chương 3, Phép đổi biến và tích phân từng phần)
3. Cho $F(y, p) = y\sqrt{1 + p^2}$. Tìm $\partial F/\partial y$ và $\partial F/\partial p$ tại $y = 2$ và $p = 0{,}75$. (F3, Chương 5, Đạo hàm riêng)
4. Tách biến trong $\mathrm{d}y/\mathrm{d}x = \sqrt{y^2 - 1}$, và kiểm tra rằng $y = \cosh x$ là một nghiệm. (F3, Chương 12, Phương trình tách biến)
5. Một hạt trượt không ma sát, không vận tốc đầu, xuống một máng có hình dạng bất kì. Tìm tốc độ của nó khi đã thấp hơn \qty{1.0}{m}. (M1, Chương 6, @eq:energy-conservation)
:::

## Dự đoán

Trước khi đọc tiếp, hãy ghi ra câu trả lời của bạn cho câu hỏi sau về @fig:var-predict. Một hạt trượt không ma sát từ giá sách ở đầu chương đến cùng điểm cuối, thấp hơn \qty{1.0}{m} và xa hơn \qty{2.0}{m}, trên một trong ba máng. Máng thứ nhất là máng thẳng. Máng thứ hai rơi thẳng đứng \qty{1.0}{m}, rẽ qua một góc lượn tròn mà không mất tốc độ, rồi chạy ngang \qty{2.0}{m}. Máng thứ ba là cung tròn bắt đầu theo phương thẳng đứng. Hãy xếp ba máng theo thứ tự thời gian. @exr:var-predict-check trả lời câu này bằng số.

::: figure fig:var-predict {fig=f4-13-predict width=0.8}
Ba máng từ cùng điểm xuất phát đến cùng điểm cuối, thấp hơn \qty{1.0}{m} và xa hơn \qty{2.0}{m}. (a) Máng thẳng. (b) Đoạn rơi thẳng đứng \qty{1.0}{m}, một góc lượn tròn, rồi đoạn chạy ngang \qty{2.0}{m}. (c) Cung tròn bán kính \qty{1.25}{m} bắt đầu theo phương thẳng đứng và xuống thấp hơn điểm cuối \qty{25}{cm}.
:::
