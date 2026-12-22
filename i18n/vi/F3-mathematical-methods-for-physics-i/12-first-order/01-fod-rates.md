---
title: Phương trình của tốc độ
source: content/F3-mathematical-methods-for-physics-i/12-first-order/01-fod-rates.md
source_hash: "1a033dbc"
translator: agent
reviewed_by: ""
---

Một nhiệt kế cho nhiệt độ bây giờ. Một định luật vật lí thường cho một thứ khác: nhiệt độ bây giờ thay đổi nhanh thế nào. Phần này viết một định luật như vậy thành một phương trình, vẽ các độ dốc mà nó cho tại mỗi điểm, và hỏi khi nào các độ dốc xác định một đường cong duy nhất.

## Một quy tắc cho tốc độ

Theo **định luật làm nguội Newton**, tốc độ mất nhiệt của một vật tỉ lệ với phần nhiệt độ của nó vượt trên nhiệt độ của không khí xung quanh. Với một cốc cà phê có nhiệt độ $T$ trong một căn phòng ở $T_\mathrm{a}$, tốc độ thay đổi của nhiệt độ là
$$ \frac{\mathrm{d}T}{\mathrm{d}t} = -\frac{T - T_\mathrm{a}}{\tau} . $$ {#eq:fod-cooling}
Hằng số $\tau$ có đơn vị của thời gian, để cả hai vế đều tính bằng \unit{°C/min}. Nó là *hằng số thời gian* của cốc, và nó chứa những gì quy tắc bỏ qua: khối lượng của cà phê, nhiệt lượng nó chứa cho mỗi độ, diện tích của cốc và mức độ nhiệt đi qua cốc ra không khí. Dấu trừ làm cho một cốc nóng nguội đi và một cốc lạnh ấm lên.

Quy tắc có các điều kiện. Cà phê phải có một nhiệt độ chung, nên nó phải được khuấy hoặc đủ nhỏ để nhiệt độ đều; sự mất nhiệt phải đi qua tiếp xúc với không khí và qua bức xạ, hai cách này với phần nhiệt độ vượt vài chục độ đều gần tỉ lệ với $T - T_\mathrm{a}$; và căn phòng phải giữ ở $T_\mathrm{a}$. Hơi nước bay ra khỏi một cốc mở mang theo nhiệt theo một cách mà quy tắc không tính tới, và một phần sau của chương này đo xem điều đó quan trọng tới mức nào.

Cùng một dạng đúng cho những định luật khác. Một mẫu nguyên tử radon, mỗi nguyên tử phân rã ngẫu nhiên với cùng một xác suất trong mỗi giây, mất nguyên tử với tốc độ tỉ lệ với số còn lại: $\mathrm{d}N/\mathrm{d}t = -N/\tau$. Điện tích trên một tụ điện tăng với tốc độ do hiệu điện thế còn thiếu quyết định, và tốc độ của một vật rơi tăng với tốc độ do trọng lượng của nó trừ đi lực cản quyết định. Mỗi phương trình là một *phương trình vi phân cấp một*: nó nối một hàm với đạo hàm cấp một của hàm đó và không với đạo hàm cấp cao hơn nào. Dạng tổng quát là
$$ \frac{\mathrm{d}y}{\mathrm{d}t} = f(t, y) , $$ {#eq:fod-general}
và một *nghiệm* trên một khoảng thời gian là một hàm $y(t)$ với $y'(t) = f\bigl(t, y(t)\bigr)$ tại mọi $t$ của khoảng đó. Phương trình $\mathrm{d}^2x/\mathrm{d}t^2 = -\omega^2 x$ của một lò xo có đạo hàm cấp hai và là phương trình cấp hai; Chương 13 xét nó.

## Trường hướng

Phương trình @eq:fod-general cho một độ dốc tại mỗi điểm $(t, y)$, trước khi giải bất cứ gì. Hãy vẽ một đoạn ngắn có độ dốc đó tại các điểm của một lưới, và hình nhận được là *trường hướng* của phương trình (@fig:fod-direction-field). Với cà phê của phần mở đầu, với $T_\mathrm{a} = \qty{20}{°C}$ và hằng số thời gian $\tau = \qty{24.66}{min}$ mà @ex:fod-coffee tìm ra, độ dốc tại \qty{80}{°C} là $-60/24{,}66 = \qty{-2.43}{°C/min}$, tại \qty{50}{°C} là \qty{-1.22}{°C/min}, và tại \qty{5}{°C} là $+\qty{0.61}{°C/min}$: một đồ uống lạnh ấm lên. Trên đường $T = \qty{20}{°C}$ độ dốc bằng không.

::: figure fig:fod-direction-field {fig=f3-12-direction-field width=1 interactive=direction-field}
Trường hướng của định luật làm nguội @eq:fod-cooling với $T_\mathrm{a} = \qty{20}{°C}$ và $\tau = \qty{24.66}{min}$: tại mỗi điểm của một lưới, một đoạn ngắn có độ dốc mà định luật cho ở đó. Bốn nghiệm bắt đầu tại các chấm, \qty{80}{°C}, \qty{45}{°C} và \qty{5}{°C} lúc đầu và \qty{85}{°C} ở phút thứ hai mươi; nhiệt độ phòng, $T = \qty{20}{°C}$ (nét đứt), cũng là một nghiệm. Trong hình động, hãy nhấp vào một điểm để vẽ nghiệm đi qua nó.
:::

Một nghiệm là một đường cong tiếp xúc với các đoạn tại mọi điểm mà nó đi qua. Bạn có thể phác một nghiệm bằng mắt: bắt đầu tại một điểm và đi theo các đoạn. Bốn đường cong của hình làm như vậy, và ba điều hiện ra mà không cần công thức. Mọi đường cong uốn về phía đường nhiệt độ phòng. Phía trên nó các đường cong đi xuống, phía dưới nó các đường cong đi lên, và chúng càng tới gần nó thì càng phẳng. Các đoạn dọc theo mỗi đường ngang đều như nhau, vì độ dốc $f$ phụ thuộc vào $T$ mà không phụ thuộc vào $t$: đường cong bắt đầu tại \qty{85}{°C} ở phút thứ hai mươi là đường cong từ lúc đầu, được dời theo thời gian. Một phương trình có $f$ không chứa $t$ được gọi là *ô-tô-nôm*.

Đường ngang $T = T_\mathrm{a}$ tự nó là một nghiệm: một đồ uống ở nhiệt độ phòng thì ở nguyên đó. Một nghiệm hằng loại này là một *trạng thái cân bằng*, hay một trạng thái ổn định. Ở đây mọi nghiệm khác đều tiến tới nó, nên nó là một trạng thái cân bằng bền.

## Một giá trị ban đầu

Riêng phương trình có nhiều nghiệm, một nghiệm qua mỗi điểm của mặt phẳng. Một số đọc chọn ra một trong số chúng. Phương trình cùng với một giá trị $y(t_0) = y_0$ tại một thời điểm là một *bài toán giá trị ban đầu*. Với cốc cà phê, số đọc \qty{80}{°C} tại $t = 0$ chọn đường cong được vẽ bằng màu nhấn. Số đọc thứ hai, \qty{60}{°C} ở phút thứ mười, khi đó là một phép thử của quy tắc, hoặc, nếu chưa biết $\tau$, là cách để tìm $\tau$.

Bạn luôn có thể thử một nghiệm được đề xuất bằng cách đặt nó trở lại phương trình. Việc đó cần một đạo hàm và không cần mẹo nào, và đó là phép kiểm tra mà mỗi nghiệm trong chương này đều trải qua.

::: example ex:fod-check (Đặt một nghiệm trở lại)
Một cốc cà phê trong một căn phòng ở \qty{20}{°C} có hằng số thời gian $\tau = \qty{25}{min}$ và bắt đầu ở \qty{80}{°C}. Một người bạn đề xuất $T(t) = 20 + 60\,e^{-t/(\qty{25}{min})}$, theo \unit{°C}. Một người bạn thứ hai đề xuất đường thẳng $T(t) = 80 - 2{,}40\,t$, với $t$ tính bằng phút, có độ dốc đúng lúc đầu. Đề xuất nào là nghiệm của @eq:fod-cooling?

*Ước lượng.* Đường thẳng giữ độ dốc của lúc đầu, trong khi định luật đòi một độ dốc co lại theo phần nhiệt độ vượt. Đường thẳng chỉ có thể đúng lúc đầu.

*Đề xuất thứ nhất.* Theo quy tắc đạo hàm hàm hợp, $\mathrm{d}T/\mathrm{d}t = 60 \cdot (-1/25)\,e^{-t/25} = -\tfrac{1}{25} \cdot 60\,e^{-t/25}$. Thừa số $60\,e^{-t/25}$ là $T - 20$, nên $\mathrm{d}T/\mathrm{d}t = -(T - 20)/25$ tại mọi $t$: phương trình được thỏa mãn. Tại $t = 0$ công thức cho $T = 80$, giá trị ban đầu. Tại $t = \qty{25}{min}$, $T = 20 + 60\,e^{-1} = \qty{42.0728}{°C}$, đạo hàm là $-(60/25)\,e^{-1} = \qty{-0.88291}{°C/min}$, và vế phải của định luật là $-(42{,}0728 - 20)/25 = \qty{-0.88291}{°C/min}$, như nhau.

*Đề xuất thứ hai.* Độ dốc của nó là \qty{-2.40}{°C/min} tại mọi $t$. Tại $t = \qty{10}{min}$ nó cho $T = \qty{56.0}{°C}$, trong khi ở đó định luật đòi độ dốc $-(56{,}0 - 20)/25 = \qty{-1.44}{°C/min}$. Phương trình không được thỏa mãn tại mọi $t$ trừ lúc đầu.

*Kiểm tra.* Tại $t = 0$ cả hai đề xuất có độ dốc $-60/25 = \qty{-2.40}{°C/min}$, đúng độ dốc mà định luật cho tại \qty{80}{°C}. Đường thẳng tới \qty{20}{°C} ở \qty{25}{min} và tiếp tục xuống dưới nhiệt độ phòng, điều mà không cốc nào đang nguội làm.
:::

## Một nghiệm qua mỗi điểm

Hai nghiệm của cùng một phương trình có thể bắt đầu tại cùng một điểm rồi tách ra không? Với một định luật vật lí, đó sẽ là tin xấu: cùng một trạng thái bây giờ sẽ dẫn tới hai tương lai. Câu trả lời là một định lí có điều kiện. Nếu $f$ và đạo hàm riêng $\partial f/\partial y$ của nó liên tục trong một miền quanh điểm $(t_0, y_0)$, thì bài toán giá trị ban đầu có đúng một nghiệm gần $t_0$. Đây là định lí tồn tại và duy nhất, chứng minh của nó có trong math3:N4, Chương 3.

Với định luật làm nguội, $f = -(T - T_\mathrm{a})/\tau$ và $\partial f/\partial T = -1/\tau$, cả hai liên tục ở mọi nơi. Vì thế hai nghiệm không bao giờ cắt nhau hay chạm nhau, như các đường cong của @fig:fod-direction-field cho thấy. Một hệ quả đáng nói: vì đường nhiệt độ phòng tự nó là một nghiệm, không nghiệm nào khác có thể tới nó tại một thời điểm hữu hạn. Cà phê tới gần nhiệt độ phòng bao nhiêu cũng được, và theo quy tắc thì không bao giờ tới đó.

Điều kiện không phải là thừa. Nước chảy ra khỏi một lỗ ở đáy một bể với tốc độ $\sqrt{2gh}$, theo định luật Torricelli, nên độ sâu $h$ giảm theo
$$ \frac{\mathrm{d}h}{\mathrm{d}t} = -k\sqrt{h} , $$ {#eq:fod-torricelli}
với một hằng số $k$ do diện tích của lỗ và của bể quyết định. Ở đây $\partial f/\partial h = -k/(2\sqrt{h})$ tăng không giới hạn khi bể cạn. Các hàm $h = (\sqrt{h_0} - kt/2)^2$, cho $t$ tới thời điểm chúng bằng không, và $h = 0$ sau thời điểm đó, là nghiệm của phương trình, như bạn có thể kiểm tra bằng cách đặt chúng trở lại. Các bể có độ sâu khác nhau tại các thời điểm khác nhau đều cạn tại một lúc nào đó rồi cạn mãi (@fig:fod-uniqueness). Theo chiều tiến của thời gian mỗi trạng thái vẫn có một tương lai, nhưng một bể cạn có nhiều quá khứ: từ $h = 0$ bây giờ bạn không thể biết nó cạn khi nào. Căn bậc hai phá vỡ điều kiện tại $h = 0$, và cùng với nó là tính duy nhất.

::: figure fig:fod-uniqueness {fig=f3-12-uniqueness width=0.5}
Độ sâu của ba bể tháo nước theo @eq:fod-torricelli với $k = \qty{0.010}{m^{1/2}/s}$. Mỗi đường cong gặp trục tại thời điểm riêng của nó rồi chạy dọc theo trục. Tại chấm cả ba đều ở $h = 0$, và phương trình không thể biết đường nào đã dẫn tới đó.
:::

::: check chk:fod-rates
1. Phương trình nào trong các phương trình sau là phương trình cấp một: $\mathrm{d}y/\mathrm{d}t = y^2$, $\mathrm{d}^2x/\mathrm{d}t^2 = -x$, $\mathrm{d}v/\mathrm{d}t = g - cv^2/m$?
2. Tìm độ dốc của trường hướng của @eq:fod-cooling tại $T = \qty{50}{°C}$ cho một cốc có $\tau = \qty{25}{min}$ trong một căn phòng ở \qty{20}{°C}.
3. Chứng tỏ rằng $y = C\,e^{2t}$ là nghiệm của $\mathrm{d}y/\mathrm{d}t = 2y$ với mọi hằng số $C$, và tìm $C$ để $y(0) = 3$.
4. Vì sao hai nghiệm của định luật làm nguội không thể cắt nhau?
:::
