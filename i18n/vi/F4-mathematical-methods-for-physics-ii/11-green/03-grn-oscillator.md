---
title: Một đáp ứng biết chờ
source: content/F4-mathematical-methods-for-physics-ii/11-green/03-grn-oscillator.md
source_hash: "b355b7bb"
translator: agent
reviewed_by: ""
---

Sợi dây và dây nung có một điều kiện ở mỗi đầu, và một tải đặt ở đâu thì khắp nơi đều cảm thấy, cả hai phía của nó. Thời gian không như thế. Một hành khách bước lên xe lúc mười hai giờ trưa thì xe không lún xuống lúc mười hai giờ kém một phút. Các điều kiện của một bài toán theo thời gian đều nằm ở lúc bắt đầu, và hàm Green dựng trên chúng bằng không trước khi có tải. Mục này dựng hàm ấy theo cách làm của mục trước, thấy rằng nó chính là đáp ứng xung của Chương 4, rồi dùng nó để hỏi một chiếc xe lún xuống bao nhiêu khi có người ngồi vào.

## Cả hai điều kiện ở lúc bắt đầu

Xét dao động tử tắt dần của Chương 4, @eq:dlt-oscillator, đứng yên cho tới khi lực bắt đầu tác dụng. Hàm Green $G(t, t')$ của nó là chuyển động dưới một cú hích đơn vị ở thời điểm $t'$:
$$ m\ddot{G} + 2m\gamma\dot{G} + m\omega_0^2 G = \delta(t - t') , \qquad G = \dot{G} = 0 \ \text{lúc đầu} . $$
Ta dựng nó như đã dựng hình lều, mỗi phía của tải một mảnh. Trước $t'$ không có lực, nên $G$ phải là một chuyển động tự do bắt đầu từ trạng thái đứng yên. Chuyển động như thế chỉ có một, $G = 0$. Vậy mảnh bên trái được các điều kiện ở lúc đầu định sẵn, như $u_1$ được đầu trái định sẵn. Mảnh bên phải cũng là một chuyển động tự do, nhưng không có điều kiện nào ở thời điểm sau để định nó. Thay vào đó, hai điều kiện nối làm việc ấy. $G$ liên tục tại $t'$, nên nó bắt đầu từ $0$. Lấy tích phân phương trình trên một khoảng ngắn quanh $t'$ thì được bước nhảy $m\bigl[\dot{G}(t'^+) - \dot{G}(t'^-)\bigr] = 1$. Đó chính là các giá trị ban đầu @eq:dlt-jump của một cú hích, và chuyển động tự do với các giá trị ấy là hàm sin tắt dần của @eq:dlt-impulse-response, bắt đầu tại $t'$:
$$ G(t, t') = \Theta(t - t')\,\frac{e^{-\gamma(t - t')}\sin\omega_\mathrm{d}(t - t')}{m\,\omega_\mathrm{d}} = h(t - t') . $$ {#eq:grn-causal}
Với một bài toán theo thời gian, hàm Green và đáp ứng xung là một. Đáp ứng với một lực bất kì là tổng các dao động tắt dần, tức tích chập @eq:dlt-convolution, và biến đổi của $G$ là hàm truyền của Chương 5, @eq:lpl-h. Một hàm Green có tính chất này, bằng không cho tới khi tải tác dụng, gọi là hàm Green nhân quả, và đáp ứng mà nó cho, chỉ đến sau nguyên nhân của nó, là một **đáp ứng trễ**.

So với sợi dây, có hai điều mới. Thứ nhất, $G$ chỉ phụ thuộc $t$ và $t'$ qua hiệu $t - t'$. Dao động tử ở mọi thời điểm đều như nhau, nên một cú hích muộn hơn một giờ cho cùng một dao động, muộn hơn một giờ. Sợi dây thì không như nhau ở mọi chỗ: hai cái đinh đứng ở $0$ và $L$, và hình lều gần đinh thấp hơn hình lều ở giữa. Thứ hai, $G$ không đối xứng. Một cú hích ở $t'$ làm vật chuyển động ở thời điểm $t$ muộn hơn, nhưng $G(t', t)$, tác dụng tại $t'$ của một cú hích ở thời điểm muộn hơn $t$, bằng không. Tính thuận nghịch cần cùng một kiểu điều kiện ở cả hai đầu khoảng, để các giá trị ở đầu trong @eq:stl-green triệt tiêu nhau. Ở đây cả hai điều kiện đều nằm ở lúc đầu, còn ở đầu kia chuyển động là tự do. Giảm chấn cũng phá sự đối xứng: số hạng chứa $\dot{G}$ của nó làm phương trình, để nguyên như vậy, không có dạng của Chương 8, giống chuyển động của sợi dây đang được kéo. @fig:grn-causal vẽ $G$ đọc theo cả hai chiều.

::: figure fig:grn-causal {fig=f4-11-causal width=1}
Hàm Green nhân quả @eq:grn-causal của góc xe trong @ex:grn-car, tính bằng milimét trên niutơn giây. (a) Theo $t$, với một cú hích ở $t' = \qty{0.2}{s}$: bằng không trước cú hích, sau đó là dao động tắt dần với chu kì \qty{0.87}{s}. (b) Theo $t'$, tại thời điểm $t = \qty{1.5}{s}$ (nét đứt): trọng số mà một lực ở $t'$ được tính vào lúc $t = \qty{1.5}{s}$. Các lực trong nửa giây gần nhất được tính nhiều nhất, còn các lực cách đó khoảng \qty{0.6}{s} được tính với dấu trừ. Một lực sau \qty{1.5}{s} chưa tác dụng nên được tính bằng không.
:::

## Một hành khách ngồi vào xe

::: example ex:grn-car (Ngồi vào xe)
Một hành khách \qty{75}{kg} bước vào một chiếc ô tô. Giả sử góc xe dưới ghế của cô chịu toàn bộ trọng lượng của cô, để kết quả nghiêng về phía lớn. Khi có cô ngồi, góc xe chuyển động như một vật khối lượng $m = \qty{350}{kg}$ trên lò xo của nó, nảy với tần số $f_0 = \qty{1.2}{Hz}$, và giảm chấn cho $\gamma = 0{,}30\,\omega_0$. Góc xe lún xuống bao nhiêu nếu trọng lượng của cô đặt vào tức thì, và nếu nó tăng đều trong \qty{0.2}{s} hay trong \qty{1.0}{s}?

*Ước lượng.* Trọng lượng của cô là $F_0 = \qty{75}{kg}\times\qty{9.81}{m/s^2} = \qty{736}{N}$, còn lò xo có $k = m\omega_0^2 = \qty{350}{kg}\times(2\pi\times\qty{1.2}{Hz})^2 = \qty{1.99e4}{N/m}$. Cuối cùng góc xe nằm thấp hơn $F_0/k = \qty{3.7}{cm}$. Một tải đặt đột ngột lên lò xo không có giảm chấn sẽ đưa nó xuống gấp đôi, \qty{7.4}{cm}, rồi trở lên. Giảm chấn lấy đi một phần độ vọt lố, nên điểm sâu nhất nằm giữa \qty{3.7}{cm} và \qty{7.4}{cm}. Tải đặt chậm thì vọt lố ít hơn.

*Lời giải.* Các số của dao động tử là $\omega_0 = \qty{7.540}{s^{-1}}$, $\gamma = \qty{2.262}{s^{-1}}$ và $\omega_\mathrm{d} = \omega_0\sqrt{1 - 0{,}30^2} = \qty{7.193}{s^{-1}}$. Tải đột ngột là bậc thang $F_0\,\Theta(t)$. Hàm Green cộng các cú hích của nó lại thành $x(t) = F_0\,s(t)$, trong đó $s$, tích phân chạy của $G$, là đáp ứng với một bậc thang đơn vị trong @ex:dlt-square-push. Góc xe sâu nhất khi nó dừng lại, $\dot{x} = F_0\,G(t, 0) = 0$, và lần đầu điều đó xảy ra là khi $\omega_\mathrm{d}t = \pi$, tức $t = \qty{0.437}{s}$. Tại đó $\cos\omega_\mathrm{d}t = -1$ và $\sin\omega_\mathrm{d}t = 0$, nên
$$ x_\mathrm{max} = \frac{F_0}{k}\bigl(1 + e^{-\pi\gamma/\omega_\mathrm{d}}\bigr) = \qty{3.70}{cm}\times(1 + 0{,}372) = \qty{5.07}{cm} . $$
Một tải tăng đều trong thời gian $\tau$ là một dãy bậc thang nhỏ, mỗi bậc cao $F_0\,\mathrm{d}t'/\tau$, rải từ $t' = 0$ tới $t' = \tau$. Góc xe cộng các đáp ứng của chúng lại:
$$ x(t) = \frac{F_0}{\tau}\int_0^{\tau} s(t - t')\,\mathrm{d}t' . $$
Một chương trình tính tích phân này và tìm điểm sâu nhất. Với $\tau = \qty{0.2}{s}$, đó là \qty{4.95}{cm}, lúc $t = \qty{0.54}{s}$. Với $\tau = \qty{1.0}{s}$, đó là \qty{3.95}{cm}, lúc $t = \qty{1.27}{s}$. Ngồi phịch xuống làm góc xe đi thêm \qty{1.4}{cm}. Ngồi xuống trong \qty{0.2}{s} chỉ bớt được \qty{1}{mm} trong số đó, còn ngồi xuống trong một giây thì bớt được gần hết.

*Kiểm tra.* Định lí giá trị cuối @eq:lpl-final-value cho trạng thái cuối. Lực có biến đổi là $F_0$ chia cho biến của phép biến đổi, nên biến đổi của $x$ nhân với biến ấy bằng $F_0$ nhân hàm truyền @eq:lpl-h. Khi biến ấy tiến về không, ở mẫu số chỉ còn số hạng hằng $m\omega_0^2$, và hàm truyền tiến về $1/(m\omega_0^2)$. Vậy cuối cùng góc xe nằm ở $F_0/(m\omega_0^2) = F_0/k$, đúng \qty{3.70}{cm} của ước lượng. Tải trong \qty{0.2}{s} có thể kiểm tra bằng một quy tắc của lò xo không giảm chấn. Ở đó các bậc thang nhỏ của tải tăng dần khởi động các dao động ở những thời điểm khác nhau, chúng triệt tiêu nhau một phần và để lại một dao động nhỏ hơn với thừa số $\sin(\omega_0\tau/2)/(\omega_0\tau/2) = 0{,}908$. Nhân thừa số đó vào độ vọt lố, $1 + 0{,}908\times 0{,}372 = 1{,}338$, đúng bằng $\qty{4.95}{cm}/\qty{3.70}{cm}$.
:::

::: figure fig:grn-car {fig=f4-11-car width=1}
Góc xe của @ex:grn-car lún xuống dưới một hành khách \qty{75}{kg}, tính bằng xentimét theo thời gian tính bằng giây. (a) Tải $F_0 = \qty{736}{N}$, đặt vào tức thì (màu nhấn), tăng đều trong \qty{0.2}{s} (nét đứt) và trong \qty{1.0}{s} (chấm chấm). (b) Các đáp ứng. Tải đột ngột đưa góc xe xuống \qty{5.07}{cm} lúc \qty{0.44}{s}, tải trong \qty{0.2}{s} xuống \qty{4.95}{cm} và tải trong \qty{1.0}{s} xuống \qty{3.95}{cm}. Cả ba đều dừng ở $F_0/k = \qty{3.70}{cm}$ (nét mảnh).
:::

Nhanh đến mức nào thì gọi là đột ngột? @fig:grn-overshoot trả lời bằng điểm sâu nhất theo thời gian $\tau$ mà tải cần để đặt vào. Thang đo cho $\tau$ là chu kì của dao động, $T_\mathrm{d} = 2\pi/\omega_\mathrm{d} = \qty{0.87}{s}$. Tải đặt vào trong vòng một phần mười chu kì thì tác dụng như một bậc thang. Tải mất nửa chu kì thì độ vọt lố giảm hơn một phần ba, còn tải mất một chu kì trở lên thì độ vọt lố mất gần hết. Quy tắc này giống quy tắc của các cú hích ở Chương 4: góc xe làm gì sau khi có tải phụ thuộc vào việc bao nhiêu phần của tải rơi vào trong một dao động. Hệ treo của ô tô được thiết kế với điều đó trong đầu. Một ổ gà kéo dài vài phần trăm giây và đập vào bánh xe như một cú hích, còn thân xe, dao động ở khoảng \qty{1}{Hz}, chỉ nên cảm thấy mặt đường lên xuống chậm và hầu như không gì khác [@gillespie1992].

::: figure fig:grn-overshoot {fig=f4-11-overshoot width=0.8}
Điểm sâu nhất của góc xe trong @ex:grn-car, chia cho $F_0/k$, theo thời gian $\tau$ mà tải cần để đặt vào, tính theo chu kì $T_\mathrm{d} = \qty{0.87}{s}$. Nó bằng $1{,}372$ với tải đột ngột, $1{,}338$ với \qty{0.2}{s}, $1{,}231$ với nửa chu kì và $1{,}073$ với cả một chu kì (các chấm). Nét đứt là góc xe không có giảm chấn, $1 + \lvert\sin(\pi\tau/T_0)\rvert/(\pi\tau/T_0)$: nó vọt xuống gấp đôi vị trí cuối với tải đột ngột, và không vọt lố chút nào khi $\tau$ bằng đúng một chu kì riêng của nó, $T_0 = 2\pi/\omega_0 = \qty{0.83}{s}$.
:::

::: check chk:grn-causal
1. Vì sao $G(t, t') = 0$ khi $t < t'$? Điều kiện nào của bài toán làm cho nó như vậy?
2. Hàm Green của sợi dây phụ thuộc riêng vào $x$ và $x'$, còn hàm Green của dao động tử chỉ phụ thuộc $t - t'$. Điều gì trong hai bài toán tạo ra sự khác biệt đó?
3. Một lò xo không có giảm chấn, $k = \qty{2.0e4}{N/m}$, chịu một tải đột ngột \qty{500}{N}. Ở điểm sâu nhất nó bị nén xuống bao nhiêu?
:::
