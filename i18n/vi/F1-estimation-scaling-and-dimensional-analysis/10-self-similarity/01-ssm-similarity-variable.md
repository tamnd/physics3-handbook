---
title: Một bài toán không có thang đo
source: content/F1-estimation-scaling-and-dimensional-analysis/10-self-similarity/01-ssm-similarity-variable.md
source_hash: "cee31bc5"
translator: agent:f1
reviewed_by: ""
---

Phần lớn các bài toán mang theo một kích thước riêng: con lắc có chiều dài của nó, và miếng thịt bò có bề dày của nó. Khi đó các đáp số là những con số nhân với các kích thước này. Một số bài toán không mang theo kích thước nào, và chúng có một loại nghiệm đặc biệt. Hình dạng của nghiệm giữ nguyên trong khi nó lớn lên, và chỉ riêng các thứ nguyên đã cho biết nó lớn nhanh đến đâu.

## Đường ở đáy cốc

Một lớp đường nằm ở đáy một cốc nước cao và đứng yên. Phần nước chạm vào đường chứa nhiều đường nhất có thể, ở nồng độ $c_\mathrm{s}$. Từ đó đường lan lên trên bằng khuếch tán, sự hòa trộn chậm do chuyển động của các phân tử gây ra. Tốc độ lan phụ thuộc vào một con số của đường và nước, hệ số khuếch tán $D$, có đơn vị $\unit{m^2/s}$. @sec:ssm-diffusion cho biết ý nghĩa của nó.

Nồng độ $c$ ở độ cao $x$ phía trên lớp đường tại thời điểm $t$ là bao nhiêu? Lấy cốc cao đến mức đường không lên tới miệng cốc trong thời gian bạn quan sát. Các thành cốc ở xa nhau, và nước không chuyển động, nên $c/c_\mathrm{s}$ chỉ có thể phụ thuộc vào $x$, $t$ và $D$. Danh sách $c/c_\mathrm{s}$, $x$, $t$, $D$ có $n = 4$ đại lượng và $r = 2$ thứ nguyên, chiều dài và thời gian. Vậy nó có $k = 2$ nhóm, và một trong hai nhóm là chính $c/c_\mathrm{s}$. Nhóm kia phải chứa $x$ và $t$, và $D t$ là tích duy nhất của $D$ và $t$ có thứ nguyên của bình phương một chiều dài. Vậy định luật là
$$ \frac{c}{c_\mathrm{s}} = F\!\left( \frac{x}{\sqrt{D t}} \right) , $$ {#eq:ssm-step-form}
với một hàm $F$ mà các thứ nguyên không cho được.

Nhóm
$$ \eta = \frac{x}{\sqrt{D t}} $$ {#eq:ssm-eta}
là **biến đồng dạng** của bài toán. Nồng độ chỉ phụ thuộc vào độ cao và thời gian thông qua $\eta$, và khẳng định mạnh này chỉ đến từ danh sách. Tự hệ số khuếch tán không cho một chiều dài hay một thời gian nào. Muốn có một chiều dài thì cần một thời gian đi kèm, và bài toán không chứa thời gian nào như vậy.

## Phân bố giữ nguyên hình dạng

Lấy một mức nồng độ bất kì, chẳng hạn một nửa của $c_\mathrm{s}$. Theo @eq:ssm-step-form, mức này luôn nằm tại một giá trị $\eta_{1/2}$ của biến đồng dạng. Độ cao của nó là
$$ x_{1/2} = \eta_{1/2} \sqrt{D t} , $$ {#eq:ssm-level}
nên nó tăng theo căn bậc hai của thời gian, và muốn lên cao gấp đôi thì phải mất thời gian gấp bốn. Mọi mức khác cũng dịch chuyển như vậy, mỗi mức với $\eta$ riêng của nó. Vậy đường cong của $c$ theo $x$ là cùng một đường cong tại mọi thời điểm, được kéo giãn dọc theo $x$ với hệ số $\sqrt{t}$. Một nghiệm loại này là một **nghiệm tự đồng dạng**. Bạn đã tìm ra định luật tăng của nó mà không giải phương trình nào.

Phương trình khuếch tán của @sec:ssm-diffusion cho ta hàm này. Với bài toán này, $F(\eta) = \operatorname{erfc}(\eta/2)$, trong đó erfc là hàm sai số bù của math3:N1. Ta nêu nó mà không chứng minh, và @fig:ssm-profiles vẽ nó tại bốn thời điểm, theo độ cao và theo $\eta$.

::: figure fig:ssm-profiles {fig=f1-10-profiles width=1 interactive=ssm-collapse}
Nồng độ của đường phía trên một lớp đường ở đáy nước đứng yên, theo nghiệm $c/c_\mathrm{s} = \operatorname{erfc}(\eta/2)$ với $D = \qty{1e-9}{m^2/s}$. Bên trái, nồng độ được vẽ theo độ cao tại bốn thời điểm. Bên phải, cùng bốn đường cong đó được vẽ theo $\eta = x/\sqrt{Dt}$, và chúng nằm trên một đường cong.
:::

::: example ex:ssm-sugar-half (Mức một nửa)
Hàm là $\operatorname{erfc}(\eta/2)$, và $\operatorname{erfc}(0.477) = 0.5$. Lấy $D = \qty{1e-9}{m^2/s}$, một giá trị tròn cho một phân tử nhỏ trong nước. Hãy tìm độ cao của mức $c = c_\mathrm{s}/2$ sau 1 giờ và sau 64 giờ.

*Biến đồng dạng.* Mức một nửa có $\eta_{1/2}/2 = 0.477$, nên $\eta_{1/2} = 0.954$.

*Sau 1 giờ.* $\sqrt{D t} = \sqrt{10^{-9} \times 3600}\ \unit{m} = \qty{1.90}{mm}$, nên theo @eq:ssm-level, $x_{1/2} = 0.954 \times 1.90 = \qty{1.81}{mm}$.

*Sau 64 giờ.* Thời gian dài gấp 64 lần, nên độ cao lớn gấp $\sqrt{64} = 8$ lần, tức là $\qty{14.5}{mm}$.

*Kiểm tra.* Trong gần ba ngày, đường lên chưa tới 2 cm, nên khuếch tán trong nước chậm. Một tách trà ngọt sau một phút chỉ vì bạn khuấy nó.
:::

## Dữ liệu trên một đường cong

Ô bên phải của @fig:ssm-profiles gợi ý một phép thử cho dữ liệu thật. Hãy đo $c$ tại nhiều độ cao và nhiều thời điểm, rồi vẽ $c/c_\mathrm{s}$ theo $x/\sqrt{Dt}$. Nếu các điểm rơi trên một đường cong thì bài toán không có thang đo ẩn nào, và định luật tăng là $\sqrt{t}$. Phép thử này gọi là *phép chập dữ liệu*. Nó không cần một lí thuyết về $F$, và nó vẫn dùng được khi bạn hoàn toàn không biết $F$.

Bạn cũng có thể dùng phép thử theo chiều ngược lại khi bạn không biết số mũ của sự tăng. Hãy vẽ dữ liệu theo $x/t^{\beta}$ với nhiều giá trị của $\beta$. Chỉ số mũ đúng mới đưa mọi thời điểm về một đường cong. Khi các phân bố không chập lại với bất kì $\beta$ nào, bài toán có một thang đo riêng.

## Khi một thang đo xuất hiện

Cốc có chiều cao $H$. Thêm nó vào danh sách, và một nhóm thứ ba xuất hiện: $c/c_\mathrm{s} = F(x/H, Dt/H^{2})$. Bây giờ có hai biến chứa vị trí và thời gian, và phân bố có thể thay đổi hình dạng. Điều đó xảy ra khi đường lên tới mặt nước. Nước không mang được đường ra ngoài qua mặt thoáng, nên đường dồn lại ở đó, và đường cong dẹt đi. Cuối cùng, nồng độ trong cốc như nhau ở mọi chỗ.

Vậy nghiệm tự đồng dạng chỉ đúng khi $\sqrt{Dt}$ nhỏ hơn nhiều so với $H$. Nó cũng cần một thời gian dài hơn nhiều so với mọi thời gian của lúc bắt đầu, chẳng hạn thời gian để đường tan ở đáy. Giữa hai giới hạn này, bài toán quên cả lúc bắt đầu lẫn các thành cốc. Cuối chương này sẽ trở lại những thời gian trung gian như vậy.

Phương pháp này dùng được theo cùng một cách cho mọi bài toán loại này.

- Liệt kê các đại lượng mà đáp số có thể phụ thuộc vào.
- Kiểm tra rằng các hằng số trong danh sách không tự cho một chiều dài hay một thời gian nào.
- Khi đó vị trí và thời gian chỉ đi vào đáp số thông qua một nhóm, là biến đồng dạng.
- Đọc định luật tăng từ nhóm đó.

::: check chk:ssm-similarity-variable
1. Một mức của đường nằm cao 3 mm phía trên lớp đường sau 2 giờ. Khi nào nó nằm cao 6 mm phía trên lớp đường?
2. Một đầu của một thanh sắt dài và lạnh được nhúng vào nước nóng tại $t = 0$. Hệ số khuếch tán nhiệt của nó là $D$. Hãy tìm biến đồng dạng cho nhiệt độ dọc theo thanh.
3. Vì sao phân bố không còn giữ nguyên hình dạng khi đường lên tới miệng cốc?
:::
