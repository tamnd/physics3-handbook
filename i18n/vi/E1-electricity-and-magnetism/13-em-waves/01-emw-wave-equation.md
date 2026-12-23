---
title: Phương trình sóng
source: content/E1-electricity-and-magnetism/13-em-waves/01-emw-wave-equation.md
source_hash: "6941126c"
translator: agent:e1ch13
reviewed_by: ""
---

Vào một đêm quang, hãy nhìn một ngôi sao. Ánh sáng của nó đã lên đường từ nhiều năm trước, và suốt thời gian ấy ánh sáng đi qua chân không, không có điện tích nào ở gần để tạo ra trường. Phải có điều gì đó duy trì nó. Bốn [phương trình Maxwell]{.idx key="các phương trình Maxwell!trong chân không"} của @sec:mxw-equations cho ta biết đó là gì. Trong một miền không có điện tích và không có dòng điện, chúng là (@eq:mxw-vacuum)
$$ \nabla\cdot\mathbf{E} = 0 , \qquad \nabla\cdot\mathbf{B} = 0 , \qquad \nabla\times\mathbf{E} = -\frac{\partial\mathbf{B}}{\partial t} , \qquad \nabla\times\mathbf{B} = \mu_0\varepsilon_0\frac{\partial\mathbf{E}}{\partial t} . $$ {#eq:emw-vacuum}
Hai phương trình cuối gắn hai trường với nhau. Một từ trường biến đổi theo thời gian tạo ra một điện trường bao quanh nó (định luật Faraday, Chương 10). Một điện trường biến đổi theo thời gian tạo ra một từ trường bao quanh nó (dòng điện dịch của @sec:mxw-displacement). Vậy một $\mathbf{E}$ biến đổi tạo ra một $\mathbf{B}$ biến đổi, $\mathbf{B}$ này lại tạo ra một $\mathbf{E}$ biến đổi, và cứ thế. Mục này chỉ ra rằng bằng cách đó hai trường có thể duy trì lẫn nhau, dù ở xa mọi điện tích. Khi đó khuôn mẫu của chúng chuyển động trong không gian, với một tốc độ do các phương trình quyết định.

## Một bậc chuyển động

Hãy bắt đầu với khuôn mẫu đơn giản nhất mà ta có thể nghĩ ra. Trong @fig:emw-step, một mặt phẳng, gọi là mặt đầu sóng, chuyển động dọc theo trục $z$ với tốc độ $v$. Phía sau mặt đầu sóng, các trường đều: $\mathbf{E}$ có độ lớn $E$ và hướng theo $x$, còn $\mathbf{B}$ có độ lớn $B$ và hướng theo $y$. Phía trước mặt đầu sóng không có trường. Một tấm kim loại phẳng rộng ở xa phía sau, trong đó một dòng điện bắt đầu chạy tại $t = 0$, tạo ra một mặt đầu sóng như vậy. Ta chỉ hỏi liệu các định luật có cho phép nó không, và với tốc độ nào.

::: figure fig:emw-step {fig=e1-13-step width=1}
Một mặt đầu sóng của trường chuyển động sang phải với tốc độ $v$. Phía sau nó (bên trái), $\mathbf{E}$ (màu mực) hướng theo $x$ và $\mathbf{B}$ (màu nhấn) theo $y$; phía trước nó (bên phải) cả hai đều bằng không. (a) Hình nhìn với $x$ hướng lên: $\mathbf{E}$ vẽ bằng mũi tên và $\mathbf{B}$ hướng ra khỏi trang. Vòng $C_1$ cho định luật Faraday cắt qua mặt đầu sóng. (b) Hình nhìn với $y$ hướng lên: $\mathbf{B}$ vẽ bằng mũi tên và $\mathbf{E}$ hướng vào trang. Vòng $C_2$ cho định luật Ampère-Maxwell cắt qua mặt đầu sóng. Mỗi vòng có chiều dài $\ell$ dọc theo mặt đầu sóng.
:::

Định luật Gauss và định luật không có từ tích được thỏa mãn ngay. Cả hai trường nằm trong mặt phẳng của mặt đầu sóng, nên không có đường sức nào kết thúc trên nó, và thông lượng ra khỏi mỗi mặt kín bằng không. Hai định luật còn lại cho hai điều kiện.

::: derivation der:emw-step-speed (Tốc độ của một mặt đầu sóng chuyển động)
*Định luật Faraday.* Lấy vòng $C_1$ của @fig:emw-step (a), trong mặt phẳng của $x$ và $z$. Hai cạnh của nó dọc theo $x$ có chiều dài $\ell$; một cạnh ở sau mặt đầu sóng và một cạnh ở trước. Đi vòng theo chiều các mũi tên, để theo quy tắc bàn tay phải pháp tuyến của nó hướng theo $-y$. Dọc theo cạnh phía sau mặt đầu sóng, $\mathbf{E}$ hướng dọc theo đường đi, nên cạnh này cho $E\ell$. Cạnh phía trước cho không, và trên hai cạnh ngắn $\mathbf{E}$ vuông góc với đường đi. Vậy lưu số là $E\ell$. Thông lượng của $\mathbf{B}$ qua vòng bằng $-B$ nhân với diện tích phía sau mặt đầu sóng. Trong thời gian $\mathrm{d}t$ mặt đầu sóng dịch đi $v\,\mathrm{d}t$, nên diện tích này tăng thêm $\ell v\,\mathrm{d}t$, và $\mathrm{d}\Phi_B/\mathrm{d}t = -B\ell v$. Định luật Faraday, lưu số $= -\mathrm{d}\Phi_B/\mathrm{d}t$, cho $E\ell = B\ell v$, hay
$$ E = vB . $$ {#eq:emw-step-faraday}

*Định luật Ampère-Maxwell.* Lấy vòng $C_2$ của @fig:emw-step (b), trong mặt phẳng của $y$ và $z$, với pháp tuyến theo $+x$. Tương tự, lưu số của $\mathbf{B}$ là $B\ell$, và thông lượng của $\mathbf{E}$ tăng với tốc độ $\mathrm{d}\Phi_E/\mathrm{d}t = E\ell v$. Không có dòng điện nào cắt qua vòng, nên định luật cho $B\ell = \mu_0\varepsilon_0 E\ell v$, hay
$$ B = \mu_0\varepsilon_0\,vE . $$ {#eq:emw-step-ampere}

*Kết hợp cả hai.* Thay @eq:emw-step-faraday vào @eq:emw-step-ampere: $B = \mu_0\varepsilon_0 v^2 B$. Một mặt đầu sóng có trường thì có $B \neq 0$, nên
$$ v = \frac{1}{\sqrt{\mu_0\varepsilon_0}} , \qquad E = vB . $$ {#eq:emw-step-speed}
:::

Vậy ta không thể tùy ý chọn tốc độ của mặt đầu sóng. Định luật Faraday cần một $\mathbf{B}$ chuyển động để tạo ra $\mathbf{E}$, và định luật Ampère-Maxwell cần một $\mathbf{E}$ chuyển động để tạo ra $\mathbf{B}$. Hai định luật chỉ khớp nhau ở một tốc độ duy nhất. Mặt đầu sóng cũng không thể đứng yên, vì với $v = 0$ cả hai định luật đều cho trường bằng không. Bậc này là sóng điện từ đầu tiên của chương.

## Phương trình sóng một chiều

Bậc là một khuôn mẫu đặc biệt, còn một tín hiệu vô tuyến hay một chớp sáng có hình dạng khác. Tốc độ có phụ thuộc vào hình dạng không? Để biết điều đó, hãy lấy một khuôn mẫu bất kì cùng loại: $\mathbf{E}$ theo $x$ và $\mathbf{B}$ theo $y$, với độ lớn phụ thuộc vào $z$ và $t$ nhưng không phụ thuộc vào $x$ hay $y$,
$$ \mathbf{E} = E_x(z, t)\,\hat{\mathbf{x}} , \qquad \mathbf{B} = B_y(z, t)\,\hat{\mathbf{y}} . $$
Các divergence bằng không, vì $E_x$ không đổi theo $x$ và $B_y$ không đổi theo $y$. Trong rôta của $\mathbf{E}$, viết theo các thành phần như ở @eq:mxw-curl-cartesian, số hạng duy nhất khác không là $\partial E_x/\partial z$, trong thành phần $y$. Trong rôta của $\mathbf{B}$, số hạng duy nhất là $-\partial B_y/\partial z$, trong thành phần $x$. Vậy hai phương trình rôta của @eq:emw-vacuum trở thành
$$ \frac{\partial E_x}{\partial z} = -\frac{\partial B_y}{\partial t} , \qquad \frac{\partial B_y}{\partial z} = -\mu_0\varepsilon_0\,\frac{\partial E_x}{\partial t} . $$ {#eq:emw-curl-1d}
Mỗi phương trình cho biết sự biến đổi theo không gian của một trường đi cùng sự biến đổi theo thời gian của trường kia ra sao. Nhưng phương trình nào cũng chứa cả hai trường. Để có một phương trình chỉ cho $E_x$, ta khử $B_y$ khỏi cặp phương trình.

::: derivation der:emw-wave-1d (Phương trình sóng một chiều)
Lấy đạo hàm theo $z$ của phương trình thứ nhất của @eq:emw-curl-1d:
$$ \frac{\partial^2 E_x}{\partial z^2} = -\frac{\partial}{\partial z}\frac{\partial B_y}{\partial t} = -\frac{\partial}{\partial t}\frac{\partial B_y}{\partial z} . $$
Thứ tự của hai đạo hàm không quan trọng với một trường trơn (math3:N2, Chương 6). Bây giờ phương trình thứ hai cho $\partial B_y/\partial z$, nên
$$ \frac{\partial^2 E_x}{\partial z^2} = \mu_0\varepsilon_0\,\frac{\partial^2 E_x}{\partial t^2} . $$ {#eq:emw-wave-1d}
Lấy đạo hàm theo $z$ của phương trình thứ hai và dùng phương trình thứ nhất, bạn được cùng phương trình đó cho $B_y$.
:::

Một phương trình có dạng $\partial^2 f/\partial z^2 = (1/v^2)\,\partial^2 f/\partial t^2$ là **phương trình sóng** một chiều. Sóng trên một sợi dây căng và sóng âm trong một ống cũng tuân theo nó, mỗi loại với tốc độ $v$ riêng. Với các trường, $1/v^2 = \mu_0\varepsilon_0$, cùng tốc độ như với bậc, vậy hình dạng không ảnh hưởng gì. Ta kí hiệu tốc độ này là $c$:
$$ c = \frac{1}{\sqrt{\mu_0\varepsilon_0}} . $$ {#eq:emw-c}

## Những khuôn mẫu giữ nguyên hình dạng

Phương trình sóng làm gì với một khuôn mẫu? Lấy một hàm trơn bất kì $f$ của một biến, và đặt $E_x(z, t) = f(z - ct)$. Tại $t = 0$, trường dọc theo trục $z$ có hình dạng của $f$. Tại một thời điểm sau $t$, trường tại $z$ là giá trị của $f$ tại $z - ct$: cùng hình dạng, dịch đi $ct$ theo $+z$. @fig:emw-pulse cho một xung tại ba thời điểm.

::: figure fig:emw-pulse {fig=e1-13-pulse width=0.9}
Một xung của trường $E_x = f(z - ct)$ dọc theo trục $z$ tại ba thời điểm. Hãy so sánh các bản sao: hình dạng như nhau, và dấu chấm, đánh dấu một giá trị của $z - ct$, dịch đi cùng một khoảng trong mỗi bước thời gian bằng nhau.
:::

::: derivation der:emw-traveling (Một khuôn mẫu chuyển động với tốc độ c là nghiệm của phương trình sóng)
Viết $s = z - ct$ và $f'$, $f''$ cho các đạo hàm của $f$ theo $s$. Theo quy tắc hàm hợp, $\partial s/\partial z = 1$ và $\partial s/\partial t = -c$, nên
$$ \frac{\partial f}{\partial z} = f'(s) , \quad \frac{\partial^2 f}{\partial z^2} = f''(s) , \qquad \frac{\partial f}{\partial t} = -c\,f'(s) , \quad \frac{\partial^2 f}{\partial t^2} = c^2 f''(s) . $$
Vậy $\partial^2 f/\partial z^2 = (1/c^2)\,\partial^2 f/\partial t^2$, chính là @eq:emw-wave-1d. Tương tự, $g(z + ct)$ là một nghiệm với mọi $g$: một khuôn mẫu chuyển động theo $-z$.
:::

Phương trình sóng là tuyến tính, nên tổng của hai nghiệm là một nghiệm. Mọi nghiệm một chiều là một tổng $f(z - ct) + g(z + ct)$ của một khuôn mẫu chuyển động sang phải và một khuôn mẫu chuyển động sang trái. Đây là nghiệm d'Alembert, mà Math 3.0 suy ra (math3:N9). Một xung, một bậc và một sóng sin đều được phép. Phương trình quyết định tốc độ, không quyết định hình dạng.

Hai phương trình rôta @eq:emw-curl-1d cho nhiều hơn phương trình sóng: chúng cũng cho $B_y$ khi biết $E_x$. Với $E_x = f(z - ct)$, phương trình thứ nhất nói $\partial B_y/\partial t = -\partial E_x/\partial z = -f'(s)$. Hàm $B_y = f(s)/c$ có đạo hàm theo thời gian này, vì $\partial f(s)/\partial t = -c f'(s)$. Vậy một sóng truyền theo $+z$ có
$$ B_y = \frac{E_x}{c} , $$ {#eq:emw-b-equals-e-over-c}
tại mọi điểm và mọi thời điểm. Hai trường có cùng hình dạng và lớn nhất ở cùng một chỗ. Bậc cũng cho cùng kết quả, $E = cB$. Với một sóng truyền theo $-z$, $E_x = g(z + ct)$ cho $B_y = -E_x/c$. Khi đó $\mathbf{B}$ hướng ngược lại, và cặp $\mathbf{E}$, $\mathbf{B}$ vẫn quay về phía hướng truyền theo quy tắc bàn tay phải. Điều này trả lời câu hỏi của @fig:emw-predict cho một sóng truyền theo một hướng: hình (a) đúng.

## Tốc độ này là tốc độ ánh sáng

Bây giờ hãy thay số vào công thức của $c$. Với giá trị của hai hằng số, $\mu_0 = \const[4]{mu_0}$ và $\varepsilon_0 = \const[4]{epsilon_0}$,
$$ c = \frac{1}{\sqrt{\mu_0\varepsilon_0}} = \const[4]{c} . $$
Hãy kiểm tra đơn vị. Niutơn là kg m/s$^2$, tesla là N/(A m) (Chương 7), và $\mu_0$ có đơn vị $\mathrm{N/A^2}$. Đơn vị của $\varepsilon_0$ là F/m, tức là $\mathrm{C^2/(N\,m^2)}$ theo định luật Coulomb, và một culông là A s. Vậy $\mu_0\varepsilon_0$ có đơn vị $\mathrm{C^2/(A^2\,m^2)} = \mathrm{s^2/m^2}$, và $1/\sqrt{\mu_0\varepsilon_0}$ có đơn vị m/s, một tốc độ.

Đây là tốc độ đo được của ánh sáng. [Fizeau]{.idx key="Fizeau, Hippolyte"} đã đo nó năm 1849 bằng một [bánh răng]{.idx key="tốc độ ánh sáng!bánh răng"} quay, và tìm được một giá trị gần \qty{3.15e8}{m/s}. Bây giờ hãy xem hai hằng số được tìm ra từ đâu: $\varepsilon_0$ từ lực giữa các điện tích đứng yên, và $\mu_0$ từ lực giữa các dòng điện. Không thí nghiệm nào dùng ánh sáng, vậy mà gộp lại chúng cho tốc độ của ánh sáng. Vậy ánh sáng hẳn phải là một sóng của $\mathbf{E}$ và $\mathbf{B}$. Maxwell rút ra kết luận này vào những năm 1860, và @sec:emw-spectrum chỉ ra rằng ánh sáng là một phần của một họ rộng hơn nhiều.

Một **sóng điện từ** là một khuôn mẫu của điện trường và từ trường tuân theo các phương trình Maxwell khi không có điện tích ở gần, và chuyển động trong không gian với tốc độ $c$. **Tốc độ ánh sáng** trong chân không là tốc độ $c$ này. Nó như nhau cho sóng vô tuyến, ánh sáng và tia X. Từ năm 2019, SI cố định chính xác giá trị của $c$, và vì vậy $\mu_0$ và $\varepsilon_0$ là đại lượng đo được; tích của chúng luôn bằng $1/c^2$.

## Phương trình sóng ba chiều

Một ngọn đèn phát ánh sáng ra mọi hướng. Các trường của một sóng như vậy không thể đều nằm theo $x$ và $y$, và chúng phụ thuộc vào cả ba tọa độ. Các bước trên vẫn dùng được, với một đồng nhất thức cho rôta của rôta. Với mọi trường vectơ trơn,
$$ \nabla\times(\nabla\times\mathbf{E}) = \nabla(\nabla\cdot\mathbf{E}) - \nabla^2\mathbf{E} , $$ {#eq:emw-curl-curl}
trong đó $\nabla^2\mathbf{E}$ là [toán tử Laplace]{.idx} của từng thành phần, $\partial^2 E_x/\partial x^2 + \partial^2 E_x/\partial y^2 + \partial^2 E_x/\partial z^2$ cho thành phần $x$, và tương tự. Math 3.0 suy ra đồng nhất thức này bằng cách viết ra các thành phần (math3:N2, Chương 15).

::: derivation der:emw-wave-3d (Phương trình sóng ba chiều)
Lấy rôta của định luật Faraday trong @eq:emw-vacuum. Ở vế trái, dùng @eq:emw-curl-curl và $\nabla\cdot\mathbf{E} = 0$:
$$ \nabla\times(\nabla\times\mathbf{E}) = -\nabla^2\mathbf{E} . $$
Ở vế phải, rôta tác dụng lên không gian còn $\partial/\partial t$ tác dụng lên thời gian, nên thứ tự của chúng không quan trọng:
$$ \nabla\times\left(-\frac{\partial\mathbf{B}}{\partial t}\right) = -\frac{\partial}{\partial t}(\nabla\times\mathbf{B}) = -\mu_0\varepsilon_0\frac{\partial^2\mathbf{E}}{\partial t^2} , $$
theo định luật Ampère-Maxwell. Cho hai vế bằng nhau:
$$ \nabla^2\mathbf{E} = \mu_0\varepsilon_0\frac{\partial^2\mathbf{E}}{\partial t^2} , \qquad \nabla^2\mathbf{B} = \mu_0\varepsilon_0\frac{\partial^2\mathbf{B}}{\partial t^2} . $$ {#eq:emw-wave-3d}
Phương trình cho $\mathbf{B}$ được suy ra tương tự từ rôta của định luật Ampère-Maxwell, với $\nabla\cdot\mathbf{B} = 0$ và định luật Faraday.
:::

@fig:emw-chain cho các bước dưới dạng một chuỗi. Mỗi thành phần Descartes của mỗi trường tuân theo cùng một phương trình sóng, với cùng tốc độ $c$. Nhưng ta không thể chọn tùy ý cả sáu thành phần. Hai phương trình divergence và hai phương trình rôta vẫn đúng, và @sec:emw-plane-waves chỉ ra chúng đòi hỏi gì ở một sóng.

::: figure fig:emw-chain {fig=e1-13-chain width=1}
Từ các phương trình Maxwell đến phương trình sóng cho $\mathbf{E}$. Hãy đi theo các mũi tên: mỗi mũi tên ghi tên định luật hoặc đồng nhất thức dùng ở bước đó.
:::

## Máy tính đẩy các trường tiến lên từng bước

Hai phương trình rôta @eq:emw-curl-1d cho biết mỗi trường biến đổi theo thời gian ra sao khi trường kia biến đổi theo không gian. Một máy tính có thể dùng chúng nguyên như vậy. Nó cắt trục $z$ thành những ô ngắn dài $\Delta z$ và cắt thời gian thành những bước $\Delta t$. Nó giữ $E_x$ ở hai đầu các ô và $B_y$ ở giữa các ô. Trong mỗi bước, nó thay đổi mỗi $B_y$ theo hiệu của hai $E_x$ bên cạnh, rồi thay đổi mỗi $E_x$ theo hiệu của hai $B_y$ bên cạnh. Đây là [phương pháp Yee]{.idx} [@yee1966], ngày nay được dùng để thiết kế ăng ten, điện thoại và lò vi sóng. Nó cần $c\,\Delta t \leq \Delta z$: trong một bước, sóng không được đi qua quá một ô, nếu không các con số sẽ tăng không giới hạn.

@fig:emw-fdtd cho một xung được tính theo cách này. Trong tấm bên phải, $\varepsilon_0$ được thay bằng $4\varepsilon_0$, như trong một vật liệu mà các điện tích của nó đáp ứng với trường (Chương 9 bàn về những vật liệu như vậy). Một phần của xung đi ngược lại, lộn ngược. Phần đi vào chuyển động với nửa tốc độ, vì $1/\sqrt{\mu_0 \cdot 4\varepsilon_0} = c/2$, và nó dài bằng một nửa. Tập E3, Quang học, gọi thừa số 2 là chiết suất của tấm.

::: figure fig:emw-fdtd {fig=e1-13-fdtd width=1 interactive=maxwell1d}
Một xung của $E_x$ được tính bằng phương pháp Yee, tại ba thời điểm. Dải xám: một tấm trong đó $\varepsilon_0$ được thay bằng $4\varepsilon_0$. (a) Xung trong chân không. (b) Xung đã gặp mặt của tấm. (c) Hãy nhìn dấu của xung đi ngược lại, và chiều dài của xung bên trong tấm.
:::

::: simulation sim:emw-maxwell1d (Một xung ánh sáng, từng bước một) {sim=maxwell1d}
Chương trình `sims/E1/maxwell1d` tạo ra @fig:emw-fdtd. Nó có 1600 ô dài \qty{1}{mm} và bước $c\,\Delta t = \Delta z/2$, và nó bắt đầu với một xung rộng 30 ô. Trong chân không, xung chuyển động với 0,99990 lần $c$: trên lưới, một sóng ngắn chậm hơn ánh sáng một chút. Tại tấm, xung đi ngược lại có độ cao $-0{,}3337$, còn xung đi tiếp có độ cao $0{,}6662$ và dài bằng một nửa. Đó là $-1/3$ và $2/3$. Hai xung mang 0,111 và 0,889 năng lượng, tức là $1/9$ và $8/9$, và phương pháp giữ tổng của chúng tới $3\times10^{-15}$. Với $c\,\Delta t$ chỉ lớn hơn $\Delta z$ một chút, ở $1{,}001\,\Delta z$, một xung nhọn tăng 1,044 lần sau mỗi bước và lớn gấp $3\times10^{7}$ lần sau 400 bước. Đổi tấm bằng các cờ `-eps` và `-mu`, và đổi bước bằng cờ `-courant`.
:::

::: check chk:emw-wave-equation
1. Trong @fig:emw-step, vì sao mặt đầu sóng phải chuyển động? Định luật Faraday sẽ cho gì với một mặt đầu sóng đứng yên?
2. Những hàm nào sau đây là nghiệm của phương trình sóng @eq:emw-wave-1d: $\sin(kz - kct)$, $(z - ct)^3$, $z^2 - c^2t^2$, $\sin(kz)\cos(kct)$, $\mathrm{e}^{-z^2}\cos(kct)$?
3. Một xung của $E_x$ truyền theo $-z$. Tại một điểm $E_x = \qty{3.0}{V/m}$. Tìm $B_y$ ở đó, cả độ lớn và dấu.
4. Chứng tỏ rằng đơn vị của $1/\sqrt{\mu_0\varepsilon_0}$ là m/s, chỉ dùng $\mathrm{T} = \mathrm{N/(A\,m)}$ và đơn vị của hai hằng số.
:::
