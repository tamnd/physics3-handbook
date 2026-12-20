---
title: Xung lượng và động lượng
source: content/M1-mechanics/05-momentum/01-impulse-and-momentum.md
source_hash: "24438163"
translator: agent:m1ch05
reviewed_by: ""
---

Một xe tải và một xe đạp lăn về phía bạn với cùng một tốc độ. Cả hai đều khó dừng lại, nhưng xe tải khó hơn nhiều: bạn cần một lực lớn hơn, hoặc cùng lực đó nhưng trong thời gian lâu hơn. Một quả bóng tennis và một quả bóng cricket bay tới bạn; nếu chúng có cùng khối lượng thì quả nhanh hơn khó chặn hơn. Đại lượng đo mức "khó dừng lại" tăng theo khối lượng và theo vận tốc. Newton gọi nó là lượng chuyển động [@newton1999, Definition 2]. Ta gọi nó là động lượng.

::: definition def:momentum (Động lượng)
**Động lượng** của một vật có khối lượng $m$ chuyển động với vận tốc $\mathbf{v}$ là vectơ
$$ \mathbf{p} = m\mathbf{v}. $$ {#eq:momentum}
Đơn vị SI của động lượng là kilôgam mét trên giây, kg m/s. [Tổng động lượng]{.idx key="tổng động lượng"} của một hệ vật là tổng vectơ $\mathbf{p}_\text{tot} = \sum_i m_i\mathbf{v}_i$ của động lượng các vật trong hệ.
:::

::: lean def:momentum
Lean định nghĩa động lượng của một vật khối lượng $m$ có vận tốc $\mathbf{v}$ là $m\mathbf{v}$, như trong @eq:momentum. Vận tốc là một vectơ trong một không gian có số chiều bất kì, nên cùng một định nghĩa dùng được trên một đường thẳng, trong một mặt phẳng và trong không gian.
:::

Động lượng là một vectơ, cùng hướng với vận tốc. Một ô tô $\qty{1200}{kg}$ chạy về phía đông với tốc độ $\qty{20}{m/s}$ có động lượng $\qty{24000}{kg m/s}$ hướng về phía đông. Cũng ô tô đó, cùng tốc độ nhưng chạy về phía tây, có động lượng ngược lại, và tổng của hai động lượng bằng không. Trong chuyển động một chiều ta viết $p = mv$, và dấu của $p$ cho biết chiều chuyển động.

## Định luật II viết theo động lượng

Định luật II nói rằng $\mathbf{F}_\text{net} = m\mathbf{a} = m\,\mathrm{d}\mathbf{v}/\mathrm{d}t$. Khi khối lượng của vật không đổi, ta đưa được $m$ vào trong đạo hàm:
$$ \mathbf{F}_\text{net} = \frac{\mathrm{d}(m\mathbf{v})}{\mathrm{d}t} = \frac{\mathrm{d}\mathbf{p}}{\mathrm{d}t}. $$ {#eq:second-law-momentum}
Hợp lực tác dụng lên một vật bằng tốc độ biến thiên động lượng của vật. Newton đã phát biểu định luật dưới dạng này [@newton1999, Law 2]. Với một vật có khối lượng không đổi, dạng này không cho điều gì mới, nhưng nó gợi ra một câu hỏi mới. Một lực tác dụng trong một khoảng thời gian. Nếu ta không biết giá trị của lực ở từng thời điểm, thì trong khoảng thời gian đó lực làm động lượng thay đổi ra sao?

## Xung lượng

Lấy tích phân @eq:second-law-momentum theo thời gian từ $t_1$ đến $t_2$. Vế trái cho tích phân của lực theo thời gian, vế phải cho độ biến thiên động lượng. Tích phân ở vế trái có tên riêng.

::: definition def:impulse (Xung lượng)
**Xung lượng** của một lực $\mathbf{F}(t)$ tác dụng từ thời điểm $t_1$ đến thời điểm $t_2$ là
$$ \mathbf{J} = \int_{t_1}^{t_2} \mathbf{F}(t)\,\mathrm{d}t. $$ {#eq:impulse}
Đơn vị SI của xung lượng là niutơn giây, N s, cũng chính là đơn vị kg m/s.
:::

::: derivation der:impulse-momentum (Xung lượng và động lượng)
Gọi $\mathbf{F}_\text{net}(t)$ là hợp lực tác dụng lên một vật có khối lượng không đổi từ $t_1$ đến $t_2$. Khi đó độ biến thiên động lượng của vật bằng xung lượng của hợp lực:
$$ \mathbf{p}(t_2) - \mathbf{p}(t_1) = \int_{t_1}^{t_2} \mathbf{F}_\text{net}(t)\,\mathrm{d}t. $$ {#eq:impulse-momentum}
:::

::: proof
Theo @eq:second-law-momentum, $\mathbf{p}(t)$ là một hàm có đạo hàm bằng $\mathbf{F}_\text{net}(t)$. Xét một thành phần, chẳng hạn $p_x$, với $\mathrm{d}p_x/\mathrm{d}t = F_{\text{net},x}$. Định lí cơ bản của giải tích (math3:N1, Chương 11) cho $\int_{t_1}^{t_2} F_{\text{net},x}\,\mathrm{d}t = p_x(t_2) - p_x(t_1)$. Bước này cũng đúng với thành phần $y$ và thành phần $z$, và ba phương trình gộp lại chính là @eq:impulse-momentum.
:::

::: lean def:impulse
Lean định nghĩa xung lượng là tích phân @eq:impulse của lực từ $t_1$ đến $t_2$. Lực là một hàm vectơ của thời gian, trong một không gian có số chiều bất kì.
:::

::: lean der:impulse-momentum
Lean kiểm tra @eq:impulse-momentum cho một vật có khối lượng $m$ không đổi tuân theo định luật 2 Newton, $\mathbf{F}_\text{net} = m\mathbf{a}$ tại mỗi thời điểm. Nó giả thiết rằng lực tổng hợp có tích phân từ $t_1$ đến $t_2$.
:::

Trong chuyển động một chiều, xung lượng là diện tích dưới đồ thị của $F_x$ theo $t$, trong đó phần diện tích nằm dưới trục được tính là âm. Lực trong một va chạm tăng lên rồi giảm đi trong vài mili giây, và ta ít khi biết dạng của nó. Định lí trên nói rằng dạng của lực không ảnh hưởng đến động lượng: chỉ diện tích là quan trọng. Một xung cao và hẹp và một xung thấp và rộng có cùng diện tích thì cho cùng một độ biến thiên động lượng. @fig:force-time-crash vẽ xung của lực mà dây an toàn tác dụng trong một vụ đâm xe.

::: figure fig:force-time-crash {fig=m1-05-force-time-crash width=1}
Lực của dây an toàn lên một người $\qty{75}{kg}$ trong một vụ đâm xe ở tốc độ $\qty{50}{km/h}$, mô tả bằng một xung trơn dài $\qty{0.10}{s}$. Phần diện tích tô màu là xung lượng, $\qty{1042}{N s}$. Hình chữ nhật nét đứt có cùng diện tích và cùng đáy; chiều cao của nó là lực trung bình, $\qty{10.4}{kN}$.
:::

*[Lực trung bình]{.idx key="lực trung bình"}* của một xung là lực không đổi cho cùng xung lượng trong cùng khoảng thời gian:
$$ \mathbf{F}_\text{avg} = \frac{\mathbf{J}}{\Delta t} = \frac{\Delta\mathbf{p}}{\Delta t}. $$ {#eq:average-force}
Trên @fig:force-time-crash, lực trung bình là chiều cao của hình chữ nhật có cùng diện tích với xung. Đỉnh của xung cao hơn giá trị trung bình. Với xung trơn trên hình, có dạng nửa chu kì hình sin, đỉnh bằng $\pi/2$ lần giá trị trung bình.

::: example ex:kick-impulse (Lực của một cú sút)
Một quả bóng đá khối lượng $\qty{0.43}{kg}$ nằm yên. Một cú sút làm nó bay đi với tốc độ $\qty{25}{m/s}$, và chân chạm bóng trong $\qty{8.0}{ms}$. Độ biến thiên động lượng là $\Delta p = m v = (\qty{0.43}{kg})(\qty{25}{m/s}) = \qty{10.75}{kg m/s}$, nên xung lượng của chân là $J = \qty{10.8}{N s}$. Lực trung bình là
$$ F_\text{avg} = \frac{J}{\Delta t}. $$
Thay số, $F_\text{avg} = \qty{10.75}{N s}/\qty{0.0080}{s} = \qty{1.3}{kN}$. Trọng lượng của quả bóng là $(\qty{0.43}{kg})(\const{g}) = \qty{4.2}{N}$, nên chân đẩy với lực gấp khoảng 320 lần trọng lượng quả bóng. Xung lượng của trọng lực trong lúc tiếp xúc là $(\qty{4.2}{N})(\qty{0.0080}{s}) = \qty{0.034}{N s}$, bằng 0,3 phần trăm của $J$, nên ta bỏ qua được trọng lực.
:::

Một [bàn đo lực]{.idx} ghi đường cong lực theo thời gian dưới dạng một danh sách các mẫu. @fig:impulse-area cho một bản ghi như vậy của cú sút, cứ $\Delta t = \qty{0.5}{ms}$ một mẫu. Để tìm xung lượng, ta cộng diện tích các hình thang giữa các mẫu (math3:N1, Chương 10):
$$ J \approx \sum_k \frac{F_k + F_{k+1}}{2}\,\Delta t. $$ {#eq:trapezoid-impulse}
Mỗi mẫu có độ bất định chuẩn $\qty{60}{N}$. Mỗi mẫu trong số 15 mẫu bên trong vào tổng với trọng số $\Delta t$, và sai số của chúng độc lập với nhau, nên độ bất định của $J$ là $\Delta t \cdot \qty{60}{N} \cdot \sqrt{15} = \qty{0.12}{N s}$. Bản ghi cho $J = (10{,}8 \pm 0{,}1)\,\mathrm{N\,s}$, phù hợp với $m v = \qty{10.75}{N s}$.

::: figure fig:impulse-area {fig=m1-05-impulse-area width=1}
Bản ghi lực theo thời gian của cú sút trong @ex:kick-impulse, cứ $\qty{0.5}{ms}$ một mẫu, với thanh sai số bằng một độ bất định chuẩn. Các hình thang dưới các mẫu cộng lại thành xung lượng, $(10{,}8 \pm 0{,}1)\,\mathrm{N\,s}$. Đường cong nét đứt là mô hình dùng để tính ra bản ghi; đường thẳng nét đứt là lực trung bình. Bàn đo lực trong các phòng thí nghiệm thể thao ghi được những đường cong có dạng này.
:::

## Xung lượng là một vectơ

Khi một lực làm đổi hướng chuyển động, xung lượng hướng theo độ biến thiên động lượng, và hướng này có thể khác cả hai vận tốc. Hãy vẽ động lượng trước và sau từ cùng một điểm; xung lượng là mũi tên đi từ đầu mút của vectơ thứ nhất đến đầu mút của vectơ thứ hai.

::: example ex:bat-impulse (Quả bóng bật khỏi gậy)
Một quả bóng chày khối lượng $\qty{0.145}{kg}$ bay tới theo phương ngang với tốc độ $\qty{40}{m/s}$ và rời gậy với tốc độ $\qty{45}{m/s}$, bay ngược về phía người ném, chếch $30^\circ$ so với phương ngang. Chọn trục $x$ hướng về người ném và trục $y$ hướng lên. Trước cú đánh, $\mathbf{p}_1 = (-\qty{5.80}{kg m/s}; 0)$. Sau cú đánh,
$$ \mathbf{p}_2 = m v_2\,(\cos 30^\circ, \sin 30^\circ). $$
Với $m v_2 = (\qty{0.145}{kg})(\qty{45}{m/s}) = \qty{6.53}{kg m/s}$, ta được $\mathbf{p}_2 = (\qty{5.65}{kg m/s}; \qty{3.26}{kg m/s})$. Xung lượng của gậy là $\mathbf{J} = \mathbf{p}_2 - \mathbf{p}_1 = (\qty{11.45}{N s}; \qty{3.26}{N s})$. Độ lớn của nó là $\sqrt{11{,}45^2 + 3{,}26^2}\,\mathrm{N\,s} = \qty{11.9}{N s}$, và nó chếch $\arctan(3{,}26/11{,}45) = 15{,}9^\circ$ lên trên phương ngang. Gậy chạm bóng trong khoảng $\qty{1}{ms}$, nên lực trung bình vào khoảng $\qty{12}{kN}$, bằng trọng lượng của một ô tô nhỏ.
:::

@fig:bat-impulse vẽ các động lượng của @ex:bat-impulse theo cách này.

::: figure fig:bat-impulse {fig=m1-05-bat-impulse width=1}
Quả bóng bật khỏi gậy. (a) Vận tốc trước và sau cú đánh. (b) Các động lượng vẽ từ cùng một điểm. Xung lượng của gậy là mũi tên đi từ đầu mút của $\mathbf{p}_1$ đến đầu mút của $\mathbf{p}_2$; nó không cùng hướng với vận tốc cũ, cũng không cùng hướng với vận tốc mới.
:::

## Đâm xe và túi khí

Một ô tô chạy ở $\qty{50}{km/h}$, tức $\qty{13.9}{m/s}$, đâm vào tường. Một người $\qty{75}{kg}$ ngồi trong xe phải mất một động lượng $(\qty{75}{kg})(\qty{13.9}{m/s}) = \qty{1042}{kg m/s}$, dù xe và dây an toàn làm gì đi nữa. Xung lượng đã cố định. Ta chỉ chọn được khoảng thời gian xung lượng tác dụng, và theo @eq:average-force, thời gian dài hơn thì lực nhỏ hơn.

Ô tô được thiết kế để kéo dài khoảng thời gian đó. Đầu xe bẹp vào hơn nửa mét ([vùng hấp thụ va chạm]{.idx}), và dây an toàn giãn ra một chút. Cùng nhau, chúng làm thân người dừng lại trong khoảng $\qty{0.10}{s}$, như trên @fig:force-time-crash. Khi đó lực trung bình là $\qty{1042}{N s}/\qty{0.10}{s} = \qty{10.4}{kN}$, gấp khoảng 14 lần trọng lượng của người, và dây đai bản rộng trải lực này lên ngực và hông.

Dây an toàn không giữ đầu. Đầu có khối lượng khoảng $\qty{5}{kg}$, nên nó phải mất $\qty{69}{kg m/s}$. Nếu đầu đập vào vô lăng, nó dừng lại trong khoảng $\qty{6}{ms}$, và lực trung bình là $\qty{11.6}{kN}$. [Túi khí]{.idx key="túi khí"} làm đầu dừng lại trong khoảng $\qty{60}{ms}$, và lực trung bình giảm còn $\qty{1.16}{kN}$. @fig:airbag-curves cho hai xung này. Chúng có diện tích bằng nhau, và xung của túi khí thấp hơn mười lần và dài hơn mười lần. Cũng vì lí do đó mà bạn co gối khi tiếp đất sau một cú nhảy.

::: figure fig:airbag-curves {fig=m1-05-airbag-curves width=1}
Lực lên đầu của một người trong vụ đâm xe ở $\qty{50}{km/h}$: khi đập vào vô lăng (nét liền) và vào túi khí (nét đứt). Hai xung có cùng diện tích, $\qty{69}{N s}$, nên chúng cho đầu cùng một độ biến thiên động lượng. Túi khí kéo dài thời gian gấp 10 lần và chia lực cho 10.
:::

Kết quả @der:impulse-momentum đúng chính xác cho một vật có khối lượng không đổi trong cơ học Newton. Tuy vậy, lực trung bình che mất đỉnh của xung, mà đỉnh và diện tích tiếp xúc mới quyết định mức chấn thương. Một mô hình xung trơn chỉ cho đỉnh với sai lệch đến khoảng một thừa số 2. Xung của một lần thử đâm xe thật có những gai nhọn, và chương sau đọc một xung như vậy từ số liệu.

::: check chk:impulse-momentum
1. Một quả bóng khúc côn cầu khối lượng $\qty{0.16}{kg}$ đang nằm yên nhận một xung lượng $\qty{4.0}{N s}$. Nó chuyển động nhanh bao nhiêu?
2. Một quả bóng tennis khối lượng $\qty{0.057}{kg}$ đập vào tường với tốc độ $\qty{20}{m/s}$ và bật thẳng trở lại với tốc độ $\qty{15}{m/s}$. Tìm xung lượng của tường lên quả bóng, kèm theo hướng của nó.
3. Một cái cốc thủy tinh rơi từ trên bàn. Nó vỡ khi rơi xuống sàn gạch nhưng không vỡ khi rơi xuống tấm thảm dày. Hãy giải thích bằng xung lượng.
:::
