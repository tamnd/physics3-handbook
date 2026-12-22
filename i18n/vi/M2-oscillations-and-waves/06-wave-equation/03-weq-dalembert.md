---
title: Nghiệm d'Alembert
source: content/M2-oscillations-and-waves/06-wave-equation/03-weq-dalembert.md
source_hash: "f4a9375b"
translator: agent:m1ch10
reviewed_by: ""
---

Hãy kéo một điểm của một sợi dây thừng dài lên thành một đỉnh nhỏ, giữ yên, rồi thả ra. Có thể bạn nghĩ đỉnh đó sẽ hạ xuống tại chỗ. Thay vào đó, nó tách thành hai đỉnh cao bằng một nửa, chạy về hai phía. Lí do là phương trình sóng có một nghiệm tổng quát đơn giản: một hình dạng bất kì chuyển động sang phải với tốc độ $v$, cộng một hình dạng bất kì chuyển động sang trái với tốc độ $v$. Trong mục này, ta chỉ ra rằng đó là tất cả các nghiệm, và tìm hai hình dạng từ hình dạng và vận tốc của sợi dây tại một thời điểm. Phương pháp này cho chuyển động của một [dây bị gảy]{.idx key="dây!bị gảy"} và của một [dây bị gõ]{.idx key="dây!bị gõ"} mà không cần gì hơn một cây bút chì.

## Những hình dạng chuyển động

Lấy một hàm bất kì $f$ của một biến, và đặt $y(x, t) = f(x - vt)$. Tại $t = 0$, sợi dây có hình dạng $y = f(x)$. Tại một thời điểm sau $t$, giá trị mà $f$ có tại $x$ được tìm thấy tại $x + vt$, vì $(x + vt) - vt = x$. Vậy cả hình dạng đã dịch sang phải một đoạn $vt$, không thay đổi, như trong @fig:weq-travel (a). Tương tự, $g(x + vt)$ là hình dạng $g$ chuyển động sang trái với tốc độ $v$.

::: figure fig:weq-travel {fig=m2-06-travel width=1}
(a) Hình dạng $f(x - vt)$ tại các thời điểm $0$, $t_1$ và $2t_1$. (b) Hình dạng $g(x + vt)$ tại cùng các thời điểm đó. Các hình dạng được vẽ không đối xứng, để bạn có thể kiểm tra rằng chúng không thay đổi. Các đường nét đứt theo các đỉnh.
:::

Các hình dạng này là nghiệm của phương trình sóng. Đặt $\xi = x - vt$. Theo quy tắc đạo hàm hàm hợp (math3:N2),
$$ \frac{\partial}{\partial x} f(x - vt) = f'(\xi) , \qquad \frac{\partial}{\partial t} f(x - vt) = -v\,f'(\xi) , $$
và lấy đạo hàm một lần nữa,
$$ \frac{\partial^2}{\partial x^2} f(x - vt) = f''(\xi) , \qquad \frac{\partial^2}{\partial t^2} f(x - vt) = v^2 f''(\xi) . $$
Vậy $\partial^2 y/\partial t^2 = v^2\,\partial^2 y/\partial x^2$, với mọi hàm $f$ có đạo hàm bậc hai. Các bước như vậy cũng đúng cho $g(x + vt)$, với $+v$ thay cho $-v$. Phương trình sóng là tuyến tính, nên tổng của hai nghiệm là một nghiệm, và
$$ y(x, t) = f(x - vt) + g(x + vt) $$ {#eq:weq-general}
là nghiệm của @eq:weq-wave với mọi cặp hàm $f$ và $g$. Đây là **nghiệm d'Alembert**. Ông đã tìm ra nó vào năm 1747 cho sợi dây dao động [@dalembert1747].

Bây giờ câu hỏi thứ hai của @fig:weq-predict đã có câu trả lời. Hình dạng $f$ có thể rộng hoặc hẹp; trong cả hai trường hợp nó chuyển động với tốc độ $v$. Xung rộng và xung hẹp chuyển động với cùng một tốc độ. Tốc độ của một xung không cho biết đầu dây đã được rung nhanh thế nào hay mạnh thế nào. Chỉ $F_\mathrm{T}$ và $\mu$ quyết định tốc độ.

::: derivation der:weq-general (Mọi nghiệm đều có dạng d'Alembert)
Dùng các biến mới $\xi = x - vt$ và $\eta = x + vt$, và viết nghiệm như một hàm $\psi(\xi, \eta)$. Theo quy tắc đạo hàm hàm hợp, với $\partial\xi/\partial x = \partial\eta/\partial x = 1$, $\partial\xi/\partial t = -v$ và $\partial\eta/\partial t = v$,
$$ \frac{\partial y}{\partial x} = \frac{\partial \psi}{\partial \xi} + \frac{\partial \psi}{\partial \eta} , \qquad \frac{\partial y}{\partial t} = -v\,\frac{\partial \psi}{\partial \xi} + v\,\frac{\partial \psi}{\partial \eta} . $$
Làm thêm một lần nữa:
$$ \frac{\partial^2 y}{\partial x^2} = \frac{\partial^2 \psi}{\partial \xi^2} + 2\,\frac{\partial^2 \psi}{\partial \xi\,\partial \eta} + \frac{\partial^2 \psi}{\partial \eta^2} , \qquad \frac{\partial^2 y}{\partial t^2} = v^2\left(\frac{\partial^2 \psi}{\partial \xi^2} - 2\,\frac{\partial^2 \psi}{\partial \xi\,\partial \eta} + \frac{\partial^2 \psi}{\partial \eta^2}\right) . $$
Lấy biểu thức thứ hai trừ đi $v^2$ lần biểu thức thứ nhất: $\partial^2 y/\partial t^2 - v^2\,\partial^2 y/\partial x^2 = -4v^2\,\partial^2 \psi/\partial\xi\,\partial\eta$. Vậy phương trình sóng nói rằng
$$ \frac{\partial^2 \psi}{\partial \xi\,\partial \eta} = 0 . $$
Khi đó $\partial \psi/\partial\eta$ không thay đổi theo $\xi$, nên nó là một hàm chỉ của $\eta$. Tích phân của nó theo $\eta$ là một hàm $g(\eta)$, cộng một hằng số tích phân có thể phụ thuộc vào $\xi$, gọi là $f(\xi)$. Vậy $\psi = f(\xi) + g(\eta)$, chính là @eq:weq-general.
:::

## Chuyển động từ lúc đầu

Một sợi dây được làm cho chuyển động bằng cách cho nó một hình dạng và một vận tốc tại $t = 0$. Gọi chúng là $y_0(x)$ và $u_0(x)$: $y(x, 0) = y_0(x)$ và $\partial y/\partial t\,(x, 0) = u_0(x)$. Hai hàm này xác định $f$ và $g$.

::: derivation der:weq-initial (Nghiệm từ hình dạng và vận tốc lúc đầu)
Tại $t = 0$, @eq:weq-general và đạo hàm theo thời gian của nó cho
$$ f(x) + g(x) = y_0(x) , \qquad -v\,f'(x) + v\,g'(x) = u_0(x) . $$
Lấy tích phân phương trình thứ hai từ $0$ đến $x$ và chia cho $v$: $g(x) - f(x) = \frac{1}{v}\int_0^x u_0(x')\,\mathrm{d}x' + C$, với một hằng số $C$. Cộng và trừ với phương trình thứ nhất:
$$ g(x) = \frac{1}{2}\,y_0(x) + \frac{1}{2v}\int_0^x u_0(x')\,\mathrm{d}x' + \frac{C}{2} , \qquad f(x) = \frac{1}{2}\,y_0(x) - \frac{1}{2v}\int_0^x u_0(x')\,\mathrm{d}x' - \frac{C}{2} . $$
Thay $x + vt$ vào $g$ và $x - vt$ vào $f$, rồi cộng lại. Các hằng số triệt tiêu, và hai tích phân nối lại thành một tích phân từ $x - vt$ đến $x + vt$.
:::

Kết quả là [công thức d'Alembert]{.idx},
$$ y(x, t) = \frac{1}{2}\left[y_0(x - vt) + y_0(x + vt)\right] + \frac{1}{2v}\int_{x - vt}^{x + vt} u_0(x')\,\mathrm{d}x' . $$ {#eq:weq-dalembert}
Nó đúng trên một sợi dây dài tới mức các đầu của nó không có vai trò gì. Chương 7 thêm các đầu vào. Số hạng thứ nhất nói rằng hình dạng lúc đầu tách thành hai nửa, mỗi nửa chuyển động về một phía. Số hạng thứ hai nói rằng vận tốc lúc đầu tạo nên một độ dịch chuyển từ tất cả các điểm nằm trong khoảng cách $vt$.

::: lean der:weq-initial
Lean kiểm tra phép suy ra này với $v \ne 0$, với các hàm $f$ và $g$ có đạo hàm $f'$ và $g'$ tại mọi điểm, và với $u_0$ liên tục. Từ hai điều kiện tại $t = 0$, với mọi $x$, nó chỉ ra @eq:weq-dalembert cho $f(x - vt) + g(x + vt)$ tại mọi $x$ và $t$. Tích phân là tích phân của Mathlib. Dạng @eq:weq-general là một giả thiết ở đây.
:::

## Một dây bị gảy

Kéo một sợi dây dài sang bên tại một điểm thành một hình tam giác, giữ nó đứng yên, rồi thả ra. Khi đó $u_0 = 0$, và @eq:weq-dalembert cho hai bản sao của hình tam giác với nửa độ cao, một bản chuyển động sang trái và một bản sang phải. @fig:weq-pluck-split cho thấy chúng.

::: figure fig:weq-pluck-split {fig=m2-06-pluck-split width=1 interactive=weq-dalembert}
Một sợi dây dài được kéo thành một hình tam giác cao $h$ và nửa bề rộng $w$, được thả từ trạng thái đứng yên, tại bốn thời điểm. Sợi dây (màu đậm) là tổng của hai hình tam giác có kích thước một nửa (nét đứt) chuyển động ra xa nhau với tốc độ $v$. Hãy nhìn đỉnh phẳng ở hàng thứ hai.
:::

::: example ex:weq-pluck (Một sợi dây thừng bị gảy)
Một sợi dây thừng dài truyền sóng với tốc độ $v = \qty{10}{m/s}$. Điểm giữa của nó được kéo lên thành một hình tam giác cao $h = \qty{4.0}{cm}$ và nửa bề rộng $w = \qty{0.50}{m}$, rồi được thả từ trạng thái đứng yên tại $t = 0$. (a) Mô tả hình dạng tại $t = \qty{0.025}{s}$. (b) Khi nào điểm giữa trở về $y = 0$ lần đầu tiên? (c) Hai xung ở đâu tại $t = \qty{0.10}{s}$?

*Lời giải.* Hai nửa tam giác có độ cao $h/2 = \qty{2.0}{cm}$ và chuyển động ra xa nhau với tốc độ \qty{10}{m/s}. (a) Tại $t = \qty{0.025}{s}$, mỗi nửa đã dịch đi $vt = \qty{0.25}{m} = w/2$. Với $|x| < w/2$, cả hai nửa đều có mặt. Một nửa tăng theo $x$ và nửa kia giảm với cùng tốc độ, nên tổng của chúng phẳng: sợi dây có một đỉnh phẳng ở độ cao \qty{2.0}{cm} từ $x = \qty{-0.25}{m}$ đến $x = \qty{0.25}{m}$. Bên ngoài đỉnh đó, sợi dây giảm theo một đường thẳng về không tại $x = \pm(w + vt) = \pm\qty{0.75}{m}$. (b) Điểm giữa về không khi cả hai nửa đã rời khỏi nó, tại $vt = w$, nên $t = (\qty{0.50}{m})/(\qty{10}{m/s}) = \qty{0.050}{s}$. (c) Tại thời điểm \qty{0.10}{s}, các đỉnh ở $x = \pm v \times \qty{0.10}{s} = \pm\qty{1.0}{m}$, và sợi dây thẳng và đứng yên với $|x| < w$.

*Kiểm tra.* Diện tích dưới sợi dây không được thay đổi, vì mỗi nửa mang đi một nửa diện tích đó. Lúc đầu nó bằng $hw = \qty{0.040}{m} \times \qty{0.50}{m} = \qty{0.020}{m^2}$. Tại \qty{0.025}{s}, hình thang có đáy trên \qty{0.50}{m}, đáy dưới \qty{1.50}{m} và chiều cao \qty{0.020}{m}, nên diện tích của nó là $\frac{1}{2}(\qty{0.50}{m} + \qty{1.50}{m}) \times \qty{0.020}{m} = \qty{0.020}{m^2}$.
:::

## Một dây bị gõ

Bây giờ cho sợi dây thẳng lúc đầu, và truyền cho một phần của nó một vận tốc, như [búa của đàn piano]{.idx key="đàn piano!búa"} làm. Đặt $y_0 = 0$, và $u_0 = u$ với $|x| < \ell$ và bằng không ở các chỗ khác. Chỉ còn lại tích phân của @eq:weq-dalembert. Nó bằng $u/(2v)$ nhân với chiều dài của phần khoảng từ $x - vt$ đến $x + vt$ nằm bên trong $|x| < \ell$.

Tại điểm giữa, $x = 0$, khoảng tích phân dài $2vt$ và nằm bên trong phần bị gõ cho tới khi $vt = \ell$. Vậy điểm giữa nâng lên với tốc độ không đổi $u$: $y(0, t) = (u/2v) \times 2vt = ut$. Sau khi $vt = \ell$, khoảng tích phân chứa cả phần bị gõ, dài $2\ell$, và $y(0, t) = u\ell/v$ với mọi thời điểm sau đó. @fig:weq-hit cho thấy kết quả. Một đỉnh phẳng ở độ cao $u\ell/v$ mở rộng về cả hai phía với tốc độ $v$, và các đoạn dốc có bề rộng $2\ell$ nối nó với phần dây đứng yên. Sợi dây không trở xuống. Một sợi dây dài tới mức các đầu của nó không có vai trò gì giữ lại độ dịch chuyển mà búa đã truyền cho nó.

::: figure fig:weq-hit {fig=m2-06-hit width=0.85}
Một sợi dây thẳng đứng yên có phần giữa, dài $2\ell$, được truyền tốc độ hướng lên $u$ tại $t = 0$ (các mũi tên), tại bốn thời điểm. Hãy xem phần giữa nâng lên rồi dừng lại thế nào, và đỉnh phẳng mở rộng ra thế nào.
:::

## Một tín hiệu có thể tới đâu

Các đường thẳng $x - vt$ không đổi trong mặt phẳng của $x$ và $t$ là các đường mà dọc theo chúng $f$ giữ nguyên giá trị. Các đường thẳng $x + vt$ không đổi làm điều tương tự cho $g$. Chúng là các [đường đặc trưng]{.idx key="đường đặc trưng của phương trình sóng"} của phương trình sóng.

@eq:weq-dalembert nói rằng $y(x_0, t_0)$ cần $y_0$ tại hai điểm $x_0 \pm vt_0$ và $u_0$ giữa chúng, và không cần gì khác (@fig:weq-characteristics (a)). Theo chiều ngược lại, một nhiễu động ở một đoạn ngắn gần $x_1$ tới điểm $x$ chỉ sau thời gian $|x - x_1|/v$ (@fig:weq-characteristics (b)). Không tín hiệu nào chuyển động dọc theo sợi dây nhanh hơn $v$. Một cú giật ở một đầu của một sợi dây thừng dài được cảm thấy ở đầu kia chỉ sau thời gian $L/v$, chứ không phải ngay lập tức như ở sợi dây lí tưởng của M1, vốn không có khối lượng.

::: figure fig:weq-characteristics {fig=m2-06-characteristics width=1 interactive=weq-characteristics}
Hai họ đường thẳng $x - vt$ không đổi và $x + vt$ không đổi (xám nhạt) trong mặt phẳng của $x$ và $t$. (a) Độ dịch chuyển tại một điểm và một thời điểm chỉ phụ thuộc vào trạng thái lúc đầu trên khoảng được tô. (b) Một đoạn dây ngắn lúc đầu chỉ ảnh hưởng tới hình nêm được tô.
:::

::: check chk:weq-dalembert
1. Hình dạng $y = A\,e^{-(x + 3t)^2}$ chuyển động theo chiều nào, và với tốc độ bao nhiêu, với $x$ tính bằng mét và $t$ tính bằng giây?
2. Dùng quy tắc đạo hàm hàm hợp để chứng minh rằng $y = (x - vt)^3$ là nghiệm của phương trình sóng.
3. Một sợi dây dài có $v = \qty{20}{m/s}$ bị gõ tại $x = 0$. Khi nào điểm tại $x = \qty{3.0}{m}$ bắt đầu chuyển động?
4. Búa trong @fig:weq-hit truyền cho sợi dây động lượng $2\mu\ell u$. Tại một thời điểm muộn, những phần nào của sợi dây chuyển động, và nhanh thế nào? Chứng minh rằng chúng mang cùng động lượng đó.
:::
