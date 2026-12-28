---
title: Xác suất chảy đi đâu
source: content/Q2-quantum-mechanics/01-the-wave-function/06-wfn-current.md
source_hash: "58ac807b"
translator: agent
reviewed_by: ""
---

Một bó sóng chuyển động. Lúc này electron có lẽ ở bên trái, và một lát sau nó có lẽ ở bên phải. Ở giữa hai lúc ấy, xác suất phải đã đi qua. Mục này theo chân nó trên đường. Mục này tìm xem mỗi giây có bao nhiêu xác suất qua một mốc, và trả một món nợ: vì sao một hàm sóng đã chuẩn hoá thì mãi mãi được chuẩn hoá.

## Cân đối giữa hai mốc

Hãy nghĩ đến một đoạn đường có hai người đếm xe, mỗi đầu một người. Người thứ nhất đếm được 20 xe đi vào mỗi phút, người thứ hai đếm được 15 xe đi ra. Bạn không cần nhìn con đường cũng biết số xe trên đó tăng thêm 5 mỗi phút. Xe không tự dưng hiện ra, và cũng không biến mất.

Hãy làm như thế với xác suất. Đặt hai mốc trên đường thẳng, tại $x_1$ và $x_2$. Gọi $P$ là xác suất tìm thấy hạt ở giữa chúng, @eq:wfn-interval. Gọi $j(x,t)$ là phần xác suất đi qua vị trí $x$ trong mỗi giây, tính dương khi đi về bên phải. Nếu xác suất cư xử như những chiếc xe thì
$$ \frac{\mathrm{d}P}{\mathrm{d}t} = j(x_1,t) - j(x_2,t) . $$ {#eq:wfn-books}
Phần đi vào ở mốc trái làm $P$ tăng, và phần đi ra ở mốc phải làm $P$ giảm. Đại lượng $j$ là **dòng xác suất**. Xác suất là một số thuần tuý, nên trong một chiều, $j$ có đơn vị $\unit{s^-1}$.

@fig:wfn-flow cho thấy một bó sóng đang đi qua hai mốc. Nó thuộc về một electron $\qty{1.0}{eV}$, và hai mốc ở 3 và $\qty{6}{nm}$. Sau $\qty{4.0}{fs}$, phần đầu của bó sóng đã vào. Xác suất ở giữa hai mốc là 0,27, và mỗi femtô giây nó tăng thêm 0,19. Sau $\qty{7.5}{fs}$, hai dòng gần bằng nhau, và $P$ đạt giá trị lớn nhất, 0,83. Sau $\qty{10}{fs}$, bó sóng đang rời đi, mỗi femtô giây mất 0,20.

::: figure fig:wfn-flow {fig=q2-01-flow width=1 interactive=wfn-current}
Mật độ của một bó sóng đi qua hai mốc, tại ba thời điểm. Diện tích tô màu là xác suất $P$ ở giữa hai mốc. Các mũi tên ở hai mốc cho thấy dòng $j$ tại đó. Electron có năng lượng trung bình $\qty{1.0}{eV}$, và bó sóng xuất phát từ $x = 0$ với $\Delta x = \qty{1.0}{nm}$.
:::

Cho hai mốc lại sát nhau, đến $x$ và $x + \mathrm{d}x$. Khi đó $P = |\Psi|^2\,\mathrm{d}x$, và hiệu của hai dòng là $-(\partial j/\partial x)\,\mathrm{d}x$. Sự cân đối trở thành một phát biểu cho từng điểm:
$$ \frac{\partial |\Psi|^2}{\partial t} = -\frac{\partial j}{\partial x} . $$ {#eq:wfn-continuity}
Ở nơi phần chảy ra nhiều hơn phần chảy vào, mật độ giảm.

## Dòng xác suất từ phương trình Schrödinger

Cho tới đây, đó mới chỉ là điều ta mong. Phương trình Schrödinger có giữ đúng sổ sách như vậy không, và $j$ là gì? Phương trình cho một hạt khối lượng $m$ trong thế năng $U(x)$ là
$$ i\hbar\frac{\partial \Psi}{\partial t} = -\frac{\hbar^2}{2m}\frac{\partial^2 \Psi}{\partial x^2} + U(x)\Psi . $$ {#eq:wfn-schrodinger}
Nó cho biết $\Psi$ thay đổi thế nào. Ta cần biết $|\Psi|^2 = \Psi^*\Psi$ thay đổi thế nào.

::: derivation der:wfn-current (Độ thay đổi của mật độ là hiệu của hai dòng)
Theo quy tắc đạo hàm của tích,
$$ \frac{\partial |\Psi|^2}{\partial t} = \Psi^*\frac{\partial \Psi}{\partial t} + \Psi\frac{\partial \Psi^*}{\partial t} . $$
Chia @eq:wfn-schrodinger cho $i\hbar$ để có đạo hàm thứ nhất. Lấy liên hợp phức để có đạo hàm thứ hai, khi đó mỗi $i$ đổi thành $-i$:
$$ \frac{\partial \Psi}{\partial t} = \frac{i\hbar}{2m}\frac{\partial^2 \Psi}{\partial x^2} - \frac{i}{\hbar}U\Psi , \qquad \frac{\partial \Psi^*}{\partial t} = -\frac{i\hbar}{2m}\frac{\partial^2 \Psi^*}{\partial x^2} + \frac{i}{\hbar}U\Psi^* . $$
Nhân đẳng thức thứ nhất với $\Psi^*$, đẳng thức thứ hai với $\Psi$, rồi cộng lại. Hai số hạng chứa $U$ ngược dấu nhau và triệt tiêu, vì $U$ là số thực. Phần còn lại là
$$ \frac{\partial |\Psi|^2}{\partial t} = \frac{i\hbar}{2m}\left(\Psi^*\frac{\partial^2 \Psi}{\partial x^2} - \Psi\frac{\partial^2 \Psi^*}{\partial x^2}\right) = \frac{\partial}{\partial x}\left[\frac{i\hbar}{2m}\left(\Psi^*\frac{\partial \Psi}{\partial x} - \Psi\frac{\partial \Psi^*}{\partial x}\right)\right] . $$
Để kiểm tra bước cuối, hãy tính đạo hàm ấy ra: tích của hai đạo hàm bậc nhất xuất hiện hai lần với dấu ngược nhau và triệt tiêu.

So sánh với @eq:wfn-continuity. Dấu ngoặc vuông là $-j$. Hai số hạng trong đó là liên hợp phức của nhau, nên hiệu của chúng bằng $2i$ lần phần ảo của số hạng thứ nhất. Vì $i \times 2i = -2$,
$$ j = \frac{\hbar}{m}\,\mathrm{Im}\left(\Psi^*\frac{\partial \Psi}{\partial x}\right) . $$ {#eq:wfn-current}
:::

Phép so sánh này còn để ngỏ một điều. Bạn có thể cộng vào $j$ một số như nhau ở mọi vị trí, và @eq:wfn-continuity vẫn đúng. Ta bỏ số ấy đi: ở nơi sóng bằng không thì không có gì được chảy.

Bây giờ đến món nợ. Trong @sec:wfn-normalization bạn đã đọc rằng hàm sóng chỉ cần chuẩn hoá một lần. Hãy dời hai mốc của @eq:wfn-books ra thật xa về hai phía, nơi sóng bằng không. Khi đó $P$ là xác suất tìm thấy hạt ở bất kì đâu. Không có dòng nào qua hai mốc, nên $\mathrm{d}P/\mathrm{d}t = 0$. Nếu diện tích dưới mật độ hôm nay bằng 1 thì nó mãi mãi bằng 1. Lập luận này dùng đúng một tính chất của thế năng: nó là một số thực.

## Pha tạo ra chuyển động

Công thức của $j$ trở thành một hình ảnh khi bạn viết sóng thành một mũi tên ở mỗi vị trí, có độ dài $|\Psi|$ và góc $\alpha(x,t)$: $\Psi = |\Psi|e^{i\alpha}$. Đạo hàm có hai phần, một phần từ độ dài và một phần từ góc:
$$ \Psi^*\frac{\partial \Psi}{\partial x} = |\Psi|\frac{\partial |\Psi|}{\partial x} + i|\Psi|^2\frac{\partial \alpha}{\partial x} . $$
Phần thứ nhất là số thực và bị loại. Vậy
$$ j = |\Psi|^2 \times \frac{\hbar}{m}\frac{\partial \alpha}{\partial x} . $$ {#eq:wfn-current-phase}
Đây là mật độ nhân với vận tốc, như với xe trên đường. Vận tốc lớn ở nơi mũi tên quay nhanh khi ta đi từ chỗ này sang chỗ kế bên. @fig:wfn-packet cho thấy một sóng như vậy.

::: figure fig:wfn-packet {fig=q2-01-packet width=0.8}
Một bó sóng chuyển động sang phải. (a) Phần thực của $\Psi$ (nét liền) và phần ảo (nét đứt). Phần ảo chạy trước một phần tư bước sóng, và thứ tự ấy cho biết chiều chuyển động. (b) Mật độ (nét mảnh) và dòng (nét đậm, với thang được chọn để so sánh được hai đường). Ở đây chúng có hình dạng gần như nhau.
:::

Bốn trường hợp cho thấy công thức này nói được nhiều đến đâu.

*Sóng phẳng.* Trong @eq:wfn-plane, góc là $\alpha = kx - \omega t$, nên $\partial\alpha/\partial x = k$. Với $\hbar k = p = mv$, bạn được $j = |A|^2v$. Đó là số hạt tới nơi trong mỗi giây của một chùm, @eq:wfn-beam, lần này không cần đến hình ảnh một đoàn sóng.

*Pha chung.* Nhân cả sóng với $e^{i\beta}$. Mọi mũi tên quay cùng một góc, $\partial\alpha/\partial x$ giữ nguyên, và $j$ cũng vậy.

*Sóng thực.* Nếu $\Psi$ là thực, hoặc là một hàm thực nhân với một thừa số pha chung, thì mũi tên không quay từ chỗ này sang chỗ khác. Khi đó $j = 0$ ở mọi nơi. Các trạng thái của hộp trong Q1 thuộc loại này. Electron ở trạng thái thấp nhất của hộp có động năng, thế mà không có xác suất nào chảy, và mật độ của nó đứng yên.

*Chiều ngược lại.* Thay $\Psi$ bằng $\Psi^*$. Mọi góc $\alpha$ đổi dấu, và dòng chảy ngược lại. Mật độ thì vẫn như trước. Vậy một hình vẽ của $|\Psi|^2$ không cho biết hạt đi về phía nào.

::: example ex:wfn-two-way (Hai chùm ngược chiều nhau)
Các electron $\qty{10}{eV}$ đi sang phải với tốc độ $v = \qty{1.876e6}{m/s}$ và gặp một vách đẩy lui một phần trong số chúng. Sóng phía trước vách là $\Psi = Ae^{ikx} + Be^{-ikx}$, nhân với một thừa số pha chung. Tìm dòng xác suất.

Đạo hàm là $ik(Ae^{ikx} - Be^{-ikx})$. Nhân với $\Psi^* = A^*e^{-ikx} + B^*e^{ikx}$:
$$ \Psi^*\frac{\partial \Psi}{\partial x} = ik\left(|A|^2 - |B|^2 + AB^*e^{2ikx} - A^*Be^{-2ikx}\right) . $$
Hai số hạng cuối là liên hợp phức của nhau và mang dấu ngược nhau, nên cộng lại chúng là số ảo. Nhân với $ik$, chúng thành số thực, và bị loại khỏi $j$. Vậy
$$ j = \frac{\hbar k}{m}\left(|A|^2 - |B|^2\right) = v\left(|A|^2 - |B|^2\right) : $$
dòng của chùm này trừ đi dòng của chùm kia. Giả sử trên mỗi mét có một triệu electron đang đi tới và một phần tư triệu electron đang quay về. Khi đó
$$ j = v \times \frac{3}{4} \times \qty{1e6}{m^-1} = \qty{1.41e12}{s^-1} . $$
Ba phần tư số electron đi xuyên qua vách.
:::

Trong ví dụ này, mật độ có vân. Biên độ của hai chiều cộng với nhau, nên $|\Psi|^2$ dao động giữa $(|A| - |B|)^2$ và $(|A| + |B|)^2$, tức là giữa 0,25 và 2,25 triệu trên mỗi mét. Dòng thì không có vân, @fig:wfn-two-way. Nó không thể có. Mật độ không đổi theo thời gian, nên theo @eq:wfn-books, ở mỗi đoạn, chảy vào bao nhiêu thì chảy ra bấy nhiêu.

::: figure fig:wfn-two-way {fig=q2-01-two-way width=0.8}
Mật độ (nét liền) và dòng chia cho tốc độ (nét đứt) của hai chùm trong @ex:wfn-two-way. Hai sóng tạo ra các vân trong mật độ. Dòng thì như nhau ở mọi vị trí.
:::

::: check chk:wfn-current
1. Xác suất ở giữa hai mốc giảm 0,025 trong mỗi femtô giây. Ở mốc trái, dòng là $\qty{0.010}{fs^-1}$. Ở mốc phải, dòng lớn bao nhiêu?
2. Một bạn nói: "Electron ở trạng thái thấp nhất của hộp bay qua bay lại giữa hai vách, nên phải có dòng." Công thức nói gì?
3. Hai hạt có cùng mật độ $|\Psi|^2$ vào lúc này. Một giây sau, mật độ của chúng có còn giống nhau không?
:::
