---
title: Một dạng cho nhiều bài toán
source: content/F4-mathematical-methods-for-physics-ii/08-sturm-liouville/01-stl-form.md
source_hash: "b51bb94a"
translator: agent
reviewed_by: ""
---

Chương 7 đã tách biến cho một thanh đồng chất và một sợi dây đồng chất, và lần nào hình dạng cũng tuân theo $X'' = -k^2 X$. Ít hệ thật nào đồng đều như thế. Một sợi dây có thể gồm hai đoạn dây khác nhau, một sợi xích mang trọng lượng của chính nó nên lực căng tăng dần lên phía trên, và một thanh có thể dày hơn ở một đầu. Phần này tách biến cho cả ba và thấy chúng có chung một dạng.

## Sợi dây có hai mật độ

Buộc một sợi dây nhẹ vào một sợi nặng hơn rồi căng cả hai giữa hai điểm cố định. Trong phòng thí nghiệm ở trường, một đầu buộc vào máy rung, đầu kia vắt qua ròng rọc tới một quả nặng treo, quả nặng này đặt lực căng. Lập luận của @sec:pde-wave vẫn đúng cho từng đoạn. Đoạn giữa $x$ và $x + \Delta x$ có khối lượng $\mu(x)\,\Delta x$, nên khối lượng trên mỗi đơn vị chiều dài giờ phụ thuộc vào vị trí:
$$ \mu(x)\,\frac{\partial^2 u}{\partial t^2} = F_\mathrm{T}\,\frac{\partial^2 u}{\partial x^2} . $$ {#eq:stl-string}
Lực căng $F_\mathrm{T}$ như nhau dọc sợi dây, vì ngoài hai đầu ra không có gì kéo dây dọc theo chiều dài. Một mode dao động theo $u = X(x)\cos\omega t$, với cùng một tần số ở mọi điểm. Thay vào @eq:stl-string:
$$ F_\mathrm{T}\,X'' + \omega^2\,\mu(x)\,X = 0 . $$ {#eq:stl-string-modes}
Trên mỗi đoạn dây $\mu$ là hằng số, nên $X$ là một hàm sin với số sóng $k = \omega\sqrt{\mu/F_\mathrm{T}}$ của đoạn ấy. Đoạn nặng hơn có sóng chậm hơn, nên ở cùng tần số thì bước sóng ngắn hơn. Tại chỗ nối, hai hàm sin phải khớp với nhau. Dây không thể đứt ở đó, nên $X$ liên tục. Chỗ nối không có khối lượng, nên hai lực kéo lên nó phải cân bằng, và độ dốc $X'$ cũng liên tục.

::: example ex:stl-two-densities (Các mode của sợi dây có hai mật độ)
Một sợi dây dài \qty{1.0}{m} được giữ ở hai đầu, với lực căng \qty{4.0}{N}. Nửa trái là dây \qty{1.0}{g/m} và nửa phải là dây \qty{4.0}{g/m}. Tìm tần số của ba mode đầu tiên.

*Ước lượng.* Nếu toàn bộ là dây nhẹ, sợi dây sẽ có $f_1 = c/(2L) = \qty{31.6}{Hz}$ với $c = \sqrt{F_\mathrm{T}/\mu} = \qty{63.2}{m/s}$. Nếu toàn bộ là dây nặng, tần số chỉ bằng một nửa, \qty{15.8}{Hz}. Đáp số nằm ở giữa.

*Lời giải.* Gọi $a = \qty{0.50}{m}$ là chiều dài mỗi nửa. Sóng chạy với tốc độ $c_1 = \qty{63.246}{m/s}$ trên nửa nhẹ và $c_2 = \qty{31.623}{m/s}$ trên nửa nặng, nên $k_2 = 2k_1$. Trên nửa nhẹ, hình dạng bằng không tại $x = 0$ là $\sin k_1 x$. Trên nửa nặng, hình dạng bằng không tại $x = L$ là $C\sin k_2(L - x)$. Đặt $\theta = k_1 a$, khi đó $k_2 a = 2\theta$. Tại chỗ nối, giá trị và độ dốc khớp nhau:
$$ \sin\theta = C\sin 2\theta , \qquad k_1\cos\theta = -2k_1 C\cos 2\theta . $$
Nếu $\sin\theta \ne 0$, chia phương trình thứ nhất cho phương trình thứ hai. Ta được $\tan\theta = -\tfrac{1}{2}\tan 2\theta = -\tan\theta/(1 - \tan^2\theta)$, nên $1 - \tan^2\theta = -1$ và $\tan^2\theta = 2$. Các nghiệm là $\theta = 0{,}95532$ và $\theta = \pi - 0{,}95532 = 2{,}18628$. Nếu $\sin\theta = 0$ thì $\theta = \pi$, và chỗ nối là một nút. Với $f = \theta c_1/(2\pi a)$, ba tần số đầu tiên là
$$ f_1 = \qty{19.232}{Hz} , \qquad f_2 = \qty{44.013}{Hz} , \qquad f_3 = \qty{63.246}{Hz} . $$

*Kiểm tra.* Tần số thứ nhất nằm giữa \qty{15.8}{Hz} và \qty{31.6}{Hz}, và gần giá trị của dây nặng hơn, vì nửa nặng chứa bốn phần năm khối lượng. Các tỉ số là $1 : 2{,}289 : 3{,}289$, không phải $1 : 2 : 3$. Trong mode thứ ba chỗ nối đứng yên, nên mỗi nửa dao động riêng: một nửa sóng trên dây nhẹ và hai nửa sóng trên dây nặng, cả hai ở \qty{63.246}{Hz}.
:::

@fig:stl-two-density vẽ ba mode. Nửa nặng có sóng ngắn hơn, nên bướu của mode thứ nhất nghiêng về phía nó, và chỗ lệch lớn nhất cách đầu nhẹ \qty{0.59}{m}.

::: figure fig:stl-two-density {fig=f4-08-two-density width=1 interactive=stl-string}
Ba mode đầu tiên của sợi dây trong @ex:stl-two-densities, với dây nhẹ \qty{1.0}{g/m} ở nửa trái và dây \qty{4.0}{g/m} ở nửa phải (tô nền). (a) Mode 1 ở \qty{19.232}{Hz} (màu nhấn), (b) mode 2 ở \qty{44.013}{Hz}, (c) mode 3 ở \qty{63.246}{Hz}, có một nút tại chỗ nối. Trên nửa nặng mỗi sóng dài bằng một nửa. Trong hình động, hai thanh trượt đặt hai mật độ từ \qty{0.5}{g/m} tới \qty{8}{g/m}.
:::

## Sợi xích treo

Một sợi xích treo dưới trọng lượng của chính nó, nên lực căng không như nhau ở mọi chỗ. Đo độ cao $x$ từ đầu dưới lên, và cho sợi xích có khối lượng $\mu$ trên mỗi đơn vị chiều dài và chiều dài $L$. Lực căng ở độ cao $x$ đỡ phần xích bên dưới nó, nên $F_\mathrm{T}(x) = \mu g x$. Lực này bằng không ở đầu dưới và lớn nhất ở móc. Đoạn giữa $x$ và $x + \Delta x$ chịu thành phần ngang $F_\mathrm{T}\,\partial u/\partial x$ của lực căng ở mỗi đầu (@fig:stl-chain-forces). Hai lực kéo giờ khác nhau cả về độ lớn lẫn độ dốc:
$$ \mu\,\Delta x\,\frac{\partial^2 u}{\partial t^2} = \Bigl[F_\mathrm{T}\frac{\partial u}{\partial x}\Bigr]_{x + \Delta x} - \Bigl[F_\mathrm{T}\frac{\partial u}{\partial x}\Bigr]_x . $$
Chia cho $\mu\,\Delta x$ rồi cho đoạn xích co lại. Khối lượng trên đơn vị chiều dài triệt tiêu, và
$$ \frac{\partial^2 u}{\partial t^2} = g\,\frac{\partial}{\partial x}\Bigl(x\,\frac{\partial u}{\partial x}\Bigr) . $$ {#eq:stl-chain}

::: figure fig:stl-chain-forces {fig=f4-08-chain-forces width=0.8}
Các lực lên một đoạn của sợi xích treo giữa độ cao $x$ và $x + \Delta x$ tính từ đầu dưới (màu nhấn). Lực căng kéo dọc sợi xích ở mỗi đầu, $\mu g x$ ở đầu dưới của đoạn và $\mu g (x + \Delta x)$ ở đầu trên. Thành phần ngang của hai lực kéo không triệt tiêu nhau, vì chúng khác nhau cả về độ dốc lẫn độ lớn.
:::

Tách biến như trước, với $u = X(x)\cos\omega t$, và đặt $\lambda = \omega^2/g$:
$$ \bigl(x\,X'\bigr)' + \lambda X = 0 , \qquad X(L) = 0 . $$ {#eq:stl-chain-modes}
Đầu trên được giữ ở móc, nên $X(L) = 0$. Ở đầu dưới lực căng bằng không, và chính phương trình chỉ đòi $X$ hữu hạn ở đó. Khối lượng của sợi xích đã biến mất, nên một sợi xích nặng và một sợi nhẹ cùng chiều dài có cùng các mode.

Phương trình này không có nghiệm sin. Thay vào đó hãy thử một chuỗi luỹ thừa, $X = \sum_k a_k x^k$. Khi đó $(xX')' = \sum_k k^2 a_k x^{k-1}$, và các luỹ thừa $x^{k-1}$ chỉ triệt tiêu khi $k^2 a_k = -\lambda a_{k-1}$. Bắt đầu với $a_0 = 1$, đầu dưới ở độ cao $1$:
$$ X(x) = S(\lambda x) , \qquad S(z) = \sum_{k=0}^{\infty} \frac{(-z)^k}{(k!)^2} = 1 - z + \frac{z^2}{4} - \frac{z^3}{36} + \dots $$ {#eq:stl-chain-series}
Chuỗi hội tụ với mọi $z$, vì mỗi số hạng bằng $z/k^2$ lần số hạng trước. Chương 10 sẽ gặp lại $S$ dưới tên hàm Bessel $J_0(2\sqrt{z})$ (math3:N23). Điều kiện ở đầu trên $S(\lambda L) = 0$ chọn ra các mode. Cộng các số hạng thì thấy $S$ đổi dấu giữa $z = 1{,}4$ và $z = 1{,}5$, tại $z = 1{,}4458$ (@fig:stl-chain-series). Các không điểm tiếp theo ở $7{,}6178$ và $18{,}7218$.

::: figure fig:stl-chain-series {fig=f4-08-chain-series width=1}
Chuỗi @eq:stl-chain-series cho các mode của sợi xích treo. (a) $S(z)$ từ $z = 0$ tới $z = 22$ (màu nhấn), với ba không điểm đầu tại $1{,}4458$, $7{,}6178$ và $18{,}7218$, cùng tổng của hai, bốn và tám số hạng đầu (nét đứt). Mỗi tổng riêng bám theo $S$ một quãng rồi rời xa nó. (b) Các số hạng $z^k/(k!)^2$ tại $z = 1{,}5$, giảm nhanh sau hai số hạng đầu.
:::

::: example ex:stl-chain (Các mode của sợi xích treo)
Một sợi xích dài \qty{80}{cm} treo trên móc, với $g = \qty{9.81}{m/s^2}$. Tìm tần số của ba mode đầu tiên, và độ cao của điểm đứng yên trong mode thứ hai.

*Ước lượng.* Một con lắc đơn dài \qty{80}{cm} có $f = \sqrt{g/L}/(2\pi) = \qty{0.56}{Hz}$. Khối lượng của sợi xích trải dọc theo nó, gần móc hơn, nên nó sẽ dao động nhanh hơn.

*Lời giải.* Mode $n$ có $\lambda_n L = z_n$, không điểm thứ $n$ của $S$, và $\omega_n = \sqrt{g\lambda_n} = \sqrt{g z_n/L}$. Với $\sqrt{g/L} = \qty{3.5018}{s^{-1}}$,
$$ f_1 = \frac{\sqrt{1.4458}\times\qty{3.5018}{s^{-1}}}{2\pi} = \qty{0.6701}{Hz} , \qquad f_2 = \qty{1.5382}{Hz} , \qquad f_3 = \qty{2.4115}{Hz} . $$
Chu kì của mode thứ nhất là \qty{1.4922}{s}. Mode 2 bằng không ở chỗ $\lambda_2 x = 1{,}4458$, tức tại $x = L \times 1{,}4458/7{,}6178 = \qty{15.18}{cm}$ phía trên đầu dưới.

*Kiểm tra.* Các tỉ số là $f_2/f_1 = \sqrt{7{,}6178/1{,}4458} = 2{,}295$ và $f_3/f_1 = 3{,}598$. Chúng không phụ thuộc vào chiều dài hay khối lượng của sợi xích. Một sợi xích dài gấp bốn có tần số bằng một nửa, như con lắc.
:::

## Thanh có tiết diện thay đổi

Nhiệt trong một thanh cũng cho cùng loại phương trình khi tiết diện thay đổi dọc thanh. Cho thanh có diện tích $A(x)$ và được bọc xốp, để nhiệt chỉ truyền dọc theo nó. Dòng nhiệt qua một tiết diện là $-kA\,\partial T/\partial x$. Một lát giữa $x$ và $x + \Delta x$ nhận hiệu các dòng nhiệt qua hai mặt, và nhiệt dung của lát là $\rho c_p A\,\Delta x$. Vậy
$$ \frac{\partial T}{\partial t} = \frac{D}{A}\,\frac{\partial}{\partial x}\Bigl(A\,\frac{\partial T}{\partial x}\Bigr) , \qquad D = \frac{k}{\rho c_p} . $$
Với $A$ không đổi, đây là phương trình truyền nhiệt của Chương 7. Một mode tắt dần theo $T = X(x)\,e^{-\lambda t}$, và khi đó $(AX')' + (\lambda/D)\,A X = 0$. Diện tích xuất hiện hai lần: trong số hạng đầu nó quyết định khả năng dẫn nhiệt của thanh, trong số hạng thứ hai nó là nhiệt dung. Mô hình này tốt khi tiết diện thay đổi chậm dọc thanh, để nhiệt độ gần như như nhau trên mỗi tiết diện.

## Dạng Sturm-Liouville

Cả ba phương trình, cùng với thanh đồng chất của Chương 7, đều là trường hợp riêng của một phương trình:
$$ \bigl(p(x)\,X'\bigr)' - q(x)\,X + \lambda\,w(x)\,X = 0 , \qquad a < x < b , $$ {#eq:stl-form}
với $p > 0$ và $w > 0$ bên trong khoảng. Mỗi đầu có một điều kiện. Đầu được giữ có $X = 0$, còn đầu tự do hay cách nhiệt có $X' = 0$. Ở đầu có $p = 0$, như chân sợi xích, $X$ chỉ cần hữu hạn. Phương trình cùng hai điều kiện biên là một bài toán Sturm-Liouville (math3:N12). Các số $\lambda$ làm cho bài toán có nghiệm khác không là các giá trị riêng, và các nghiệm ấy là các hàm riêng, tức các mode. Hàm $w$ là hàm trọng. Nó chứa quán tính của bài toán, chẳng hạn khối lượng trên đơn vị chiều dài của dây hay nhiệt dung của một lát.

| Bài toán | $p(x)$ | $q(x)$ | $w(x)$ | $\lambda$ |
| --- | --- | --- | --- | --- |
| Thanh hay dây đồng chất (Chương 7) | $1$ | $0$ | $1$ | $k^2$ |
| Dây có mật độ thay đổi | $F_\mathrm{T}$ | $0$ | $\mu(x)$ | $\omega^2$ |
| Xích treo | $x$ | $0$ | $1$ | $\omega^2/g$ |
| Thanh có tiết diện thay đổi | $A(x)$ | $0$ | $A(x)$ | tốc độ$/D$ |
| Dây gắn trên một lớp lò xo | $F_\mathrm{T}$ | $s$ | $\mu$ | $\omega^2$ |

Hàng cuối là một sợi dây gắn vào nền bằng các lò xo mềm có độ cứng $s$ trên mỗi đơn vị chiều dài. Lò xo kéo mỗi đoạn về theo tỉ lệ với độ lệch của chính đoạn đó, và đó là việc của số hạng $-qX$. Ở các hàng khác chỉ có số hạng chứa $p$ kéo hình dạng về, qua độ cong. @fig:stl-systems phác hoạ các hệ này.

::: figure fig:stl-systems {fig=f4-08-systems width=1}
Bốn hệ có các mode là nghiệm của một bài toán Sturm-Liouville @eq:stl-form. (a) Sợi dây có hai mật độ, giữ ở hai đầu; hàm trọng $w = \mu$ tăng vọt tại chỗ nối. (b) Sợi xích treo; $p = x$ tăng từ không ở đầu dưới. (c) Một thanh có tiết diện lớn dần dọc theo nó, bọc xốp; $p = w = A$. (d) Một sợi dây gắn vào nền bằng lò xo; $q = s$.
:::

::: check chk:stl-form
1. Viết @eq:stl-string-modes theo dạng @eq:stl-form, và chỉ ra $p$, $q$, $w$ và $\lambda$.
2. Một sợi xích dài \qty{20}{cm} treo trên móc. Dùng @ex:stl-chain để tìm tần số thấp nhất của nó.
3. Trong @ex:stl-two-densities, vì sao độ dốc $X'$ phải như nhau ở hai bên chỗ nối?
:::
