---
title: Phương trình của tốc độ
source: content/F3-mathematical-methods-for-physics-i/12-first-order/01-fod-rates.md
source_hash: "e3b235e3"
translator: agent
reviewed_by: ""
---

Hãy áp một tay vào chiếc cốc bạn vừa rót cà phê, tay kia vào chiếc cốc bạn rót từ nửa giờ trước. Cốc thứ nhất đang mất nhiệt nhanh, cốc thứ hai chậm. Một định luật vật lí thường chỉ cho bạn biết đúng chừng ấy: với trạng thái hiện giờ, sự vật đang thay đổi nhanh thế nào. Trong phần này bạn viết một định luật như vậy thành phương trình và vẽ độ dốc mà nó cho tại mỗi điểm. Sau đó bạn hỏi khi nào các độ dốc xác định một đường cong duy nhất.

## Một quy tắc cho tốc độ

Theo **định luật làm nguội Newton**, một vật mất nhiệt với tốc độ tỉ lệ với phần nhiệt độ vượt trên nhiệt độ của không khí xung quanh. Với một cốc cà phê có nhiệt độ $T$ trong một căn phòng ở $T_\mathrm{a}$, tốc độ thay đổi của nhiệt độ là
$$ \frac{\mathrm{d}T}{\mathrm{d}t} = -\frac{T - T_\mathrm{a}}{\tau} . $$ {#eq:fod-cooling}
Hằng số $\tau$ có đơn vị của thời gian, để cả hai vế đều tính bằng \unit{°C/min}. Nó là *hằng số thời gian* của cốc, và nó gói lại những gì quy tắc không nói tới: khối lượng cà phê, nhiệt lượng cần cho mỗi độ, diện tích của cốc, và nhiệt truyền ra không khí dễ hay khó. Nhờ dấu trừ, cốc nóng thì nguội đi và cốc lạnh thì ấm lên.

Quy tắc chỉ đúng khi có vài điều kiện. Cà phê phải có một nhiệt độ chung, nên nó phải được khuấy, hoặc đủ ít để nhiệt độ tự đều. Nhiệt độ phòng phải giữ nguyên ở $T_\mathrm{a}$. Nhiệt phải mất đi do tiếp xúc với không khí và do bức xạ. Khi phần nhiệt độ vượt chỉ vài chục độ, cả hai cách này đều gần tỉ lệ với $T - T_\mathrm{a}$. Hơi nước bay ra từ một cốc để hở cũng mang nhiệt đi, theo một cách mà quy tắc không tính tới. @sec:fod-limits cho thấy điều đó quan trọng tới mức nào.

Cùng một dạng đúng cho những định luật khác. Các nguyên tử radon phân rã ngẫu nhiên, mỗi nguyên tử với cùng một xác suất trong mỗi giây. Vì thế một mẫu radon mất nguyên tử với tốc độ tỉ lệ với số còn lại: $\mathrm{d}N/\mathrm{d}t = -N/\tau$. Điện tích trên tụ điện tăng nhanh hay chậm là do phần hiệu điện thế còn thiếu. Vật rơi tăng tốc nhanh hay chậm là do hiệu giữa trọng lượng và lực cản. Mỗi phương trình trong số này là một *phương trình vi phân cấp một*: nó nối một hàm với đạo hàm cấp một của hàm đó, và không có đạo hàm cấp cao hơn. Dạng tổng quát là
$$ \frac{\mathrm{d}y}{\mathrm{d}t} = f(t, y) , $$ {#eq:fod-general}
và một *nghiệm* trên một khoảng thời gian là một hàm $y(t)$ với $y'(t) = f\bigl(t, y(t)\bigr)$ tại mọi $t$ của khoảng đó. Phương trình của vật gắn vào lò xo, $\mathrm{d}^2x/\mathrm{d}t^2 = -\omega^2 x$, có đạo hàm cấp hai. Đó là phương trình cấp hai, và phải chờ tới Chương 13.

## Trường hướng

Phương trình @eq:fod-general cho một độ dốc tại mỗi điểm $(t, y)$, ngay cả khi bạn chưa giải gì. Tại mỗi điểm của một lưới, hãy vẽ một đoạn ngắn có độ dốc đó. Hình nhận được là *trường hướng* của phương trình (@fig:fod-direction-field). Lấy cốc cà phê ở đầu chương, với $T_\mathrm{a} = \qty{20}{°C}$ và hằng số thời gian $\tau = \qty{24.66}{min}$ mà @ex:fod-coffee sẽ tìm ra. Độ dốc tại \qty{80}{°C} là $-60/24{,}66 = \qty{-2.43}{°C/min}$, và tại \qty{50}{°C} là \qty{-1.22}{°C/min}. Tại \qty{5}{°C} nó là $+\qty{0.61}{°C/min}$: đồ uống lạnh thì ấm lên. Trên đường $T = \qty{20}{°C}$ độ dốc bằng không.

::: figure fig:fod-direction-field {fig=f3-12-direction-field width=1 interactive=direction-field}
Trường hướng của định luật làm nguội @eq:fod-cooling với $T_\mathrm{a} = \qty{20}{°C}$ và $\tau = \qty{24.66}{min}$: tại mỗi điểm của một lưới, một đoạn ngắn có độ dốc mà định luật cho ở đó. Bốn nghiệm bắt đầu tại các chấm, \qty{80}{°C}, \qty{45}{°C} và \qty{5}{°C} lúc đầu và \qty{85}{°C} ở phút thứ hai mươi; nhiệt độ phòng, $T = \qty{20}{°C}$ (nét đứt), cũng là một nghiệm.
:::

Một nghiệm là một đường cong tiếp xúc với đoạn ngắn tại mọi điểm mà nó đi qua. Bạn có thể phác nó bằng tay: bắt đầu tại một điểm rồi đi theo các đoạn. Bốn đường cong của hình được vẽ như thế, và chúng cho thấy ba điều mà chưa cần công thức. Mọi đường cong đều uốn về phía đường nhiệt độ phòng. Các đường cong ở trên đường này đi xuống, ở dưới nó thì đi lên, và càng tới gần thì càng thoải. Và dọc theo mỗi đường nằm ngang, các đoạn đều như nhau, vì độ dốc $f$ phụ thuộc vào $T$ mà không phụ thuộc vào $t$. Vậy đường cong bắt đầu tại \qty{85}{°C} ở phút thứ hai mươi là đường cong từ lúc đầu, dời đi theo thời gian. Một phương trình có $f$ không chứa $t$ được gọi là *ôtônôm*.

Đường ngang $T = T_\mathrm{a}$ tự nó cũng là một nghiệm: đồ uống đã ở nhiệt độ phòng thì ở nguyên nhiệt độ đó. Một nghiệm hằng như vậy là một *trạng thái cân bằng*, hay một trạng thái ổn định. Ở đây mọi nghiệm khác đều tiến tới nó, nên đây là cân bằng bền.

## Một giá trị ban đầu

Riêng phương trình thì có nhiều nghiệm, mỗi điểm của mặt phẳng có một nghiệm đi qua, và một số đọc chọn ra một trong số đó. Phương trình cùng với giá trị $y(t_0) = y_0$ tại một thời điểm là một *bài toán giá trị ban đầu*. Với cốc cà phê, số đọc \qty{80}{°C} tại $t = 0$ chọn đường cong vẽ bằng màu nhấn. Khi đó số đọc thứ hai, \qty{60}{°C} ở phút thứ mười, là một phép thử của quy tắc. Còn nếu bạn chưa biết $\tau$, nó là cách để tìm $\tau$.

Khi có người đề xuất một nghiệm, bạn luôn có thể thử nó bằng cách thay nó trở lại phương trình. Việc đó cần một đạo hàm chứ không cần mẹo nào, và mọi nghiệm trong chương này đều qua phép kiểm tra ấy.

::: example ex:fod-check (Thay một nghiệm trở lại)
Một cốc cà phê trong một căn phòng ở \qty{20}{°C} có hằng số thời gian $\tau = \qty{25}{min}$ và bắt đầu ở \qty{80}{°C}. Một người bạn đề xuất $T(t) = 20 + 60\,e^{-t/(\qty{25}{min})}$, theo \unit{°C}. Một người bạn thứ hai đề xuất đường thẳng $T(t) = 80 - 2{,}40\,t$, với $t$ tính bằng phút, lúc đầu có độ dốc đúng. Đề xuất nào là nghiệm của @eq:fod-cooling?

*Ước lượng.* Đường thẳng giữ độ dốc của lúc đầu, trong khi định luật đòi độ dốc giảm dần cùng với phần nhiệt độ vượt. Đường thẳng chỉ có thể đúng lúc đầu.

*Đề xuất thứ nhất.* Theo quy tắc đạo hàm hàm hợp, $\mathrm{d}T/\mathrm{d}t = 60 \cdot (-1/25)\,e^{-t/25} = -\tfrac{1}{25} \cdot 60\,e^{-t/25}$. Thừa số $60\,e^{-t/25}$ là $T - 20$, nên $\mathrm{d}T/\mathrm{d}t = -(T - 20)/25$ tại mọi $t$: phương trình được thỏa mãn. Tại $t = 0$ công thức cho $T = 80$, giá trị ban đầu. Tại $t = \qty{25}{min}$, $T = 20 + 60\,e^{-1} = \qty{42.0728}{°C}$, đạo hàm là $-(60/25)\,e^{-1} = \qty{-0.88291}{°C/min}$, và vế phải của định luật là $-(42{,}0728 - 20)/25 = \qty{-0.88291}{°C/min}$, như nhau.

*Đề xuất thứ hai.* Độ dốc của nó là \qty{-2.40}{°C/min} tại mọi $t$. Tại $t = \qty{10}{min}$ nó cho $T = \qty{56.0}{°C}$, trong khi ở đó định luật đòi độ dốc $-(56{,}0 - 20)/25 = \qty{-1.44}{°C/min}$. Trừ lúc đầu, phương trình không được thỏa mãn tại thời điểm nào.

*Kiểm tra.* Tại $t = 0$ cả hai đề xuất có độ dốc $-60/25 = \qty{-2.40}{°C/min}$, đúng độ dốc mà định luật cho tại \qty{80}{°C}. Đường thẳng tới \qty{20}{°C} ở \qty{25}{min} rồi tiếp tục xuống dưới nhiệt độ phòng, điều mà không cốc cà phê đang nguội nào làm.
:::

## Một nghiệm qua mỗi điểm

Giả sử hai nghiệm của cùng một phương trình bắt đầu tại cùng một điểm rồi tách ra. Với một định luật vật lí thì đó là tin xấu: cùng một trạng thái bây giờ lại dẫn tới hai tương lai. Có một định lí loại trừ điều này, với một điều kiện. Nếu $f$ và đạo hàm riêng $\partial f/\partial y$ liên tục trong một miền quanh điểm $(t_0, y_0)$, thì bài toán giá trị ban đầu có đúng một nghiệm gần $t_0$. Đây là định lí tồn tại và duy nhất, và chứng minh của nó có trong math3:N4, Chương 3.

Với định luật làm nguội, $f = -(T - T_\mathrm{a})/\tau$ và $\partial f/\partial T = -1/\tau$, cả hai liên tục ở mọi nơi. Vì thế hai nghiệm không bao giờ cắt nhau hay chạm nhau, như các đường cong của @fig:fod-direction-field cho thấy. Điều này có một hệ quả cho cốc cà phê. Đường nhiệt độ phòng tự nó là một nghiệm, nên không nghiệm nào khác có thể chạm tới nó. Theo quy tắc, cà phê tới gần nhiệt độ phòng bao nhiêu cũng được, nhưng không bao giờ tới hẳn.

Một bể nước cho thấy vì sao định lí cần điều kiện của nó. Nước chảy ra qua một lỗ ở đáy bể với tốc độ $\sqrt{2gh}$, theo định luật Torricelli, nên độ sâu $h$ giảm theo
$$ \frac{\mathrm{d}h}{\mathrm{d}t} = -k\sqrt{h} , $$ {#eq:fod-torricelli}
với một hằng số $k$ do diện tích của lỗ và của bể quyết định. Ở đây $\partial f/\partial h = -k/(2\sqrt{h})$ tăng không giới hạn khi bể cạn. Nghiệm bắt đầu từ độ sâu $h_0$ là $h = (\sqrt{h_0} - kt/2)^2$ cho tới thời điểm nó bằng không, và sau đó là $h = 0$. Hãy thay nó trở lại, bạn sẽ thấy nó thỏa mãn phương trình. Bể nào cũng cạn vào một lúc nào đó, rồi cạn mãi (@fig:fod-uniqueness). Theo chiều tiến của thời gian, mỗi trạng thái vẫn chỉ có một tương lai, nhưng một bể cạn có nhiều quá khứ: nếu bây giờ $h = 0$, bạn không thể biết bể đã cạn từ khi nào. Vì có căn bậc hai, điều kiện không được thỏa mãn tại $h = 0$, và ở đó nghiệm không còn duy nhất.

::: figure fig:fod-uniqueness {fig=f3-12-uniqueness width=0.5}
Độ sâu của ba bể tháo nước theo @eq:fod-torricelli với $k = \qty{0.010}{m^{1/2}/s}$. Mỗi đường cong gặp trục tại một thời điểm riêng rồi chạy dọc theo trục. Tại chấm, cả ba đều có $h = 0$, và phương trình không thể cho biết đường nào đã dẫn tới đó.
:::

::: check chk:fod-rates
1. Phương trình nào trong các phương trình sau là phương trình cấp một: $\mathrm{d}y/\mathrm{d}t = y^2$, $\mathrm{d}^2x/\mathrm{d}t^2 = -x$, $\mathrm{d}v/\mathrm{d}t = g - cv^2/m$?
2. Tìm độ dốc của trường hướng của @eq:fod-cooling tại $T = \qty{50}{°C}$ cho một cốc có $\tau = \qty{25}{min}$ trong một căn phòng ở \qty{20}{°C}.
3. Chứng tỏ rằng $y = C\,e^{2t}$ là nghiệm của $\mathrm{d}y/\mathrm{d}t = 2y$ với mọi hằng số $C$, và tìm $C$ để $y(0) = 3$.
4. Vì sao hai nghiệm của định luật làm nguội không thể cắt nhau?
:::
