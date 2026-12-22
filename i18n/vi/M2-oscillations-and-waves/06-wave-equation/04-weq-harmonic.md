---
title: Sóng điều hòa
source: content/M2-oscillations-and-waves/06-wave-equation/04-weq-harmonic.md
source_hash: "60da589e"
translator: agent:m1ch10
reviewed_by: ""
---

Hãy đưa đầu của một sợi dây dài lên xuống theo dao động điều hòa, và tiếp tục làm như vậy. Hình dạng chạy dọc theo sợi dây khi đó là một đường côsin. Các sóng loại này là thành phần cơ bản cho phần còn lại của tập sách: Chương 8 tạo các sóng dừng từ chúng, và Chương 9 viết mọi sóng khác thành một tổng của chúng. Trong mục này, ta mô tả chúng bằng vài số và tìm quy tắc nối các số đó với nhau.

## Một đường côsin chuyển động

Lấy một hàm côsin làm $f$ trong @eq:weq-general. Kết quả là
$$ y(x, t) = A\cos(\omega t - kx - \varphi) . $$ {#eq:weq-harmonic}
Đây là một **sóng điều hòa** truyền theo chiều $+x$. Biên độ $A$, tần số góc $\omega$ và pha ban đầu $\varphi$ có ý nghĩa như trong Chương 1. Số mới là [số sóng]{.idx} $k$ của Chương 5, tính bằng radian trên mét.

Hãy nhìn sóng theo hai cách, như trong @fig:weq-snapshot-history. Một [ảnh chụp tức thời]{.idx key="ảnh chụp tức thời của sóng"} cố định $t$ và vẽ $y$ theo $x$. Nó là một đường côsin lặp lại khi $kx$ tăng thêm $2\pi$. Khoảng cách từ một đỉnh sóng tới đỉnh kế tiếp là **bước sóng**
$$ \lambda = \frac{2\pi}{k} . $$
Một [đồ thị diễn biến theo thời gian]{.idx key="đồ thị diễn biến của sóng"} cố định $x$ và vẽ $y$ theo $t$. Nó là một đường côsin lặp lại khi $\omega t$ tăng thêm $2\pi$, sau một chu kì $T = 2\pi/\omega$. Mỗi điểm của sợi dây dao động điều hòa, với cùng biên độ và tần số như bàn tay.

::: figure fig:weq-snapshot-history {fig=m2-06-snapshot-history width=1 interactive=weq-snapshot-history}
(a) Một ảnh chụp tức thời của một sóng điều hòa: $y$ theo $x$ tại một thời điểm. (b) Diễn biến theo thời gian của cùng sóng đó: $y$ theo $t$ tại một vị trí. Hai đồ thị có cùng hình dạng. Hãy đọc bước sóng từ đồ thị này và chu kì từ đồ thị kia.
:::

Ảnh chụp tức thời và đồ thị diễn biến trông giống nhau, nhưng chúng trả lời những câu hỏi khác nhau. Một bức ảnh của sợi dây cho thấy bước sóng; một cảm biến tại một điểm ghi lại chu kì. Để nối chúng, hãy viết pha là $\omega t - kx = -k(x - (\omega/k)t)$. Hàm côsin là hàm chẵn, nên @eq:weq-harmonic bằng $A\cos(k(x - (\omega/k)t) + \varphi)$, một hình dạng $f(x - vt)$ với tốc độ $\omega/k$. Vậy một sóng điều hòa là nghiệm của phương trình sóng khi
$$ \omega = vk , \qquad \text{that is,} \qquad v = f\lambda = \frac{\lambda}{T} , $$ {#eq:weq-omega-vk}
trong đó $f = \omega/(2\pi)$ là tần số. Trong một chu kì, sóng đi tiếp được một bước sóng. Trên một sợi dây cho trước, $v$ cố định, nên tần số cao hơn cho bước sóng ngắn hơn.

## Chuyển động của từng đoạn dây

Vận tốc của đoạn dây tại $x$ và độ dốc của nó là
$$ \frac{\partial y}{\partial t} = -A\omega\sin(\omega t - kx - \varphi) , \qquad \frac{\partial y}{\partial x} = Ak\sin(\omega t - kx - \varphi) . $$
Tốc độ lớn nhất của một đoạn dây là $A\omega$, và độ dốc lớn nhất của sợi dây là $Ak$. Hai đại lượng này liên hệ với nhau: $\partial y/\partial t = -v\,\partial y/\partial x$. Điều này đúng với mọi hình dạng $f(x - vt)$, vì $\partial f/\partial t = -vf'$ và $\partial f/\partial x = f'$. Ở chỗ sợi dây dốc xuống về bên phải, đoạn dây chuyển động lên, vì đỉnh sóng phía sau nó đang tới.

@fig:weq-piece-motion (a) cho thấy các vận tốc này. Các đoạn dây đi qua đường giữa chuyển động nhanh nhất, và các đoạn ở đỉnh sóng và hõm sóng đứng yên trong một khoảnh khắc. Không đoạn nào chuyển động theo trục $x$. @fig:weq-piece-motion (b) cho thấy đoạn dây tại $x$ lặp lại chuyển động của đoạn tại $x = 0$, trễ đi một thời gian $kx/\omega = x/v$ mà sóng cần để tới đó.

::: figure fig:weq-piece-motion {fig=m2-06-piece-motion width=1}
(a) Một sóng điều hòa chuyển động sang phải (màu đậm), cùng sóng đó sau một phần tám chu kì (màu xám), và vận tốc của mười hai đoạn dây tại thời điểm đầu. (b) Diễn biến theo thời gian của các đoạn dây tại $x = 0$, $\lambda/4$ và $\lambda/2$. Hãy tìm các đoạn chuyển động nhanh nhất trong (a), và xem mỗi đồ thị trong (b) là đồ thị trước nó, trễ đi một phần tư chu kì, thế nào.
:::

Cách suy ra phương trình sóng đã giả thiết các độ dốc nhỏ. Với một sóng điều hòa, điều này có nghĩa là $Ak \ll 1$, hay $A \ll \lambda/(2\pi)$. Biên độ phải nhỏ so với bước sóng.

::: example ex:weq-shake (Một lần rung đều)
Bạn đưa đầu của một sợi dây thừng dài lên xuống với tần số \qty{2.0}{Hz} và biên độ \qty{2.0}{cm}. Sóng trên sợi dây chuyển động với tốc độ \qty{4.0}{m/s}. Tìm tần số góc, bước sóng, số sóng, tốc độ lớn nhất của một đoạn dây và độ dốc lớn nhất của nó.

*Lời giải.* Tần số góc là $\omega = 2\pi f = 2\pi \times \qty{2.0}{Hz} = \qty{12.6}{rad/s}$. Theo @eq:weq-omega-vk, bước sóng là $\lambda = v/f = (\qty{4.0}{m/s})/(\qty{2.0}{Hz}) = \qty{2.0}{m}$, và số sóng là $k = 2\pi/\lambda = \qty{3.14}{rad/m}$. Tốc độ lớn nhất của một đoạn dây là $A\omega = \qty{0.020}{m} \times 2\pi \times \qty{2.0}{Hz} = \qty{0.251}{m/s}$. Độ dốc lớn nhất là $Ak = \qty{0.020}{m} \times \qty{3.14}{rad/m} = 0{,}063$.

*Kiểm tra.* Tỉ số của tốc độ lớn nhất và độ dốc lớn nhất là $(\qty{0.251}{m/s})/0{,}063 = \qty{4.0}{m/s}$, bằng tốc độ truyền sóng, như $\partial y/\partial t = -v\,\partial y/\partial x$ nói. Độ dốc 0,063 nhỏ, nên phương trình sóng đúng. Các đoạn dây chuyển động nhiều nhất một phần tư mét mỗi giây, trong khi sóng chạy với tốc độ \qty{4.0}{m/s}: tốc độ của sóng và tốc độ của các đoạn dây là những thứ khác nhau.
:::

## Dạng phức

Chương 1 đã viết một dao động như phần thực của $\tilde{x}\,e^{i\omega_0 t}$ (@eq:sho-complex). Một sóng điều hòa có cùng dạng, với $kx$ trong pha:
$$ y(x, t) = \operatorname{Re}\left(\tilde{y}\,e^{i(\omega t - kx)}\right) , \qquad \tilde{y} = A\,e^{-i\varphi} . $$ {#eq:weq-complex}
Một đạo hàm theo $t$ nhân $e^{i(\omega t - kx)}$ với $i\omega$, và một đạo hàm theo $x$ nhân nó với $-ik$. Thay điều này vào @eq:weq-wave. Vế trái trở thành $(i\omega)^2 = -\omega^2$ nhân với sóng, và vế phải trở thành $v^2(-ik)^2 = -v^2k^2$ nhân với sóng. Vậy
$$ \omega^2 = v^2 k^2 . $$
Đây là hệ thức tán sắc của sợi dây, tìm được trong một dòng. Nó là một đường thẳng, $\omega = vk$, với mọi $k$. Vậy mọi sóng điều hòa trên một sợi dây lí tưởng chuyển động với cùng một tốc độ, và một xung, vốn là tổng của chúng, giữ nguyên hình dạng. Chuỗi hạt của @sec:weq-continuum không có tính chất này, và Chương 10 nghiên cứu các môi trường không có nó.

Vật lí lượng tử (Q1) và quang học (E3) viết một sóng truyền theo chiều $+x$ là $e^{i(kx - \omega t)}$. Đây là [liên hợp phức]{.idx} của $e^{i(\omega t - kx)}$, và các phần thực bằng nhau, $\cos(kx - \omega t) = \cos(\omega t - kx)$. Hai dạng mô tả cùng một sóng. Với dạng kia, một đạo hàm theo thời gian nhân với $-i\omega$, nên dấu của một số phần ảo thay đổi. Hãy kiểm tra xem một cuốn sách dùng dạng nào trước khi bạn chép một công thức có $i$ trong đó.

::: check chk:weq-harmonic
1. Một sóng trên một sợi dây là $y = (\qty{0.030}{m})\cos((\qty{20}{rad/s})\,t - (\qty{5.0}{rad/m})\,x)$. Tìm bước sóng, chu kì, tốc độ và chiều truyền của nó.
2. Đoạn nào của sóng trong @fig:weq-piece-motion (a) có gia tốc lớn nhất?
3. Một lần rung với tần số cao gấp ba, trên cùng sợi dây thừng, cho bước sóng nào và tốc độ nào?
4. Viết $y = A\cos(\omega t + kx)$ thành một sóng phức. Nó chuyển động theo chiều nào?
:::
