---
title: Dòng điện
source: content/E1-electricity-and-magnetism/06-current/01-cur-current.md
source_hash: "94507587"
translator: agent
reviewed_by: ""
---

Nối hai bản tích điện của một tụ điện bằng một sợi dây, và điện tích chạy qua dây trong chốc lát. Khi điện trường trong dây bằng không, dòng điện tắt (@sec:gau-conductors). Bây giờ hãy thay tụ điện bằng một cục pin, mắc thêm một bóng đèn vào mạch, và bóng đèn sáng suốt nhiều giờ. Cục pin giữ một hiệu điện thế giữa hai đầu dây, nên điện trường trong dây khác không, và các điện tích tự do chuyển động liên tục. Trong mục này, ta đo chuyển động đó: bao nhiêu điện tích đi qua, và các điện tích đi nhanh đến đâu.

## Điện tích đi qua một mặt

Chọn một mặt $S$ cắt ngang một dây dẫn, như trong @fig:cur-cross-section. Trong một khoảng thời gian ngắn $\mathrm{d}t$, một ít điện tích đi qua $S$ theo chiều này và một ít theo chiều kia. Gọi $\mathrm{d}Q$ là điện tích tổng đi qua $S$ theo chiều đã chọn.

::: definition def:cur-current (Dòng điện)
Cường độ **dòng điện** $I$ qua một mặt là điện tích tổng đi qua mặt đó trong một đơn vị thời gian:
$$ I = \frac{\mathrm{d}Q}{\mathrm{d}t} . $$ {#eq:cur-current}
Đơn vị của nó là **ampe**, $\qty{1}{A} = \qty{1}{C/s}$. Chiều của dòng điện là chiều mà điện tích dương sẽ chuyển động.
:::

::: figure fig:cur-cross-section {fig=e1-06-cross-section width=1}
(a) Một đoạn dây dẫn và một tiết diện $S$. Cường độ dòng điện là điện tích đi qua $S$ trong thời gian $\mathrm{d}t$, chia cho $\mathrm{d}t$. (b) Các điện tích dương chuyển động sang phải và các điện tích âm chuyển động sang trái đều mang điện tích dương sang phải. Cả hai đều cho một dòng điện $I$ hướng sang phải.
:::

Vì sao chiều dòng điện cần một quy ước? Hãy nhìn @fig:cur-cross-section(b). Một điện tích âm chuyển động sang trái lấy điện tích âm đi khỏi phía bên phải, và điều này có cùng tác dụng như một điện tích dương chuyển động sang phải. Cả hai đều cho một dòng điện hướng sang phải. Các điện tích tự do chuyển động là các **hạt tải điện**. Trong kim loại, chúng là các electron, nên các electron chuyển động ngược chiều dòng điện. Trong nước muối, hạt tải điện là các ion natri dương và các ion clorua âm; chúng chuyển động ngược chiều nhau, và cả hai đều góp vào dòng điện. Quy ước về chiều của $I$ có trước khi người ta tìm ra electron, và ta giữ nó: trong một mạch điện, dòng điện đi ra từ cực $+$ của cục pin và đi vòng về cực $-$.

Từ năm 2019, hệ SI cố định điện tích nguyên tố ở giá trị chính xác $e = \const{e}$. Vậy một dòng điện một ampe mang $1/e$, khoảng $6.24 \times 10^{18}$, điện tích nguyên tố qua mặt mỗi giây. @fig:cur-current-scale cho thấy một số dòng điện trong đời sống hằng ngày. Chúng trải dài hơn mười bậc độ lớn.

::: figure fig:cur-current-scale {fig=e1-06-current-scale width=1}
Một số dòng điện trên một thang logarit. Một đồng hồ thạch anh dùng khoảng $\qty{1}{\mu A}$, một đèn LED đỏ $\qty{20}{mA}$, một bộ sạc điện thoại $\qty{2}{A}$ ở $\qty{5}{V}$, một ấm đun nước $\qty{2}{kW}$ cắm vào $\qty{230}{V}$ khoảng $\qty{9}{A}$, động cơ khởi động của ô tô khoảng $\qty{200}{A}$, và đỉnh của một tia sét điển hình khoảng $\qty{30}{kA}$ [@rakov2003].
:::

## Mật độ dòng điện

Cường độ dòng điện cho ta biết tổng điện tích trong một đơn vị thời gian qua cả một mặt. Để mô tả dòng chảy tại từng điểm, ta dùng một vectơ, như ta đã làm với thông lượng của điện trường ở Chương 3.

::: definition def:cur-current-density (Mật độ dòng điện)
**Mật độ dòng điện** $\mathbf{J}$ tại một điểm là một vectơ có hướng theo chiều dòng điện tại điểm đó. Độ lớn của nó là cường độ dòng điện trên một đơn vị diện tích qua một mặt nhỏ vuông góc với $\mathbf{J}$. Cường độ dòng điện qua một mặt $S$ bất kì là thông lượng của $\mathbf{J}$ qua mặt đó:
$$ I = \int_S \mathbf{J}\cdot\mathrm{d}\mathbf{A} . $$ {#eq:cur-current-flux}
Đơn vị của $J$ là $\mathrm{A/m^2}$.
:::

Đây là cùng một tích phân như thông lượng điện của @def:gau-flux, với $\mathbf{J}$ thay cho $\mathbf{E}$. Chỉ thành phần của $\mathbf{J}$ theo pháp tuyến của mặt là có đóng góp. Trong một dây dẫn đồng chất có tiết diện $A$, mật độ dòng điện như nhau tại mọi điểm của tiết diện và hướng dọc theo dây, nên $I = JA$.

Bây giờ ta nối $\mathbf{J}$ với chuyển động của các hạt tải điện. Các hạt tải điện còn chuyển động nhanh theo những hướng hỗn loạn, nhưng các chuyển động hỗn loạn triệt tiêu nhau khi ta lấy trung bình trên nhiều hạt. Còn lại là một chuyển động chung, chậm, dọc theo dây. Vận tốc trung bình của nó là **vận tốc trôi** $\mathbf{v}_\mathrm{d}$.

::: derivation der:cur-drift (Mật độ dòng điện và vận tốc trôi)
Một dây dẫn có tiết diện $A$ chứa $n$ hạt tải điện trong một đơn vị thể tích, mỗi hạt có điện tích $q$, và tất cả trôi với tốc độ $v_\mathrm{d}$ dọc theo dây (@fig:cur-drift-volume). Trong thời gian $\mathrm{d}t$, mỗi hạt đi được quãng đường $v_\mathrm{d}\,\mathrm{d}t$. Vậy các hạt đi qua đầu $S$ trong thời gian $\mathrm{d}t$ là những hạt nằm trong hình trụ dài $v_\mathrm{d}\,\mathrm{d}t$ ở phía sau $S$. Thể tích của hình trụ này là $Av_\mathrm{d}\,\mathrm{d}t$, và nó chứa $nAv_\mathrm{d}\,\mathrm{d}t$ hạt tải điện. Điện tích của chúng là
$$ \mathrm{d}Q = nqAv_\mathrm{d}\,\mathrm{d}t . $$
Chia cho $\mathrm{d}t$, rồi chia cho $A$:
$$ I = nqAv_\mathrm{d} , \qquad \mathbf{J} = nq\mathbf{v}_\mathrm{d} . $$ {#eq:cur-drift}
Với electron, $q = -e$, và $\mathbf{J}$ ngược hướng với $\mathbf{v}_\mathrm{d}$.
:::

::: figure fig:cur-drift-volume {fig=e1-06-drift-volume width=1}
Các hạt tải điện đi qua đầu $S$ của một dây dẫn trong thời gian $\mathrm{d}t$ là những hạt nằm trong hình trụ tô đậm dài $v_\mathrm{d}\,\mathrm{d}t$. Có $nAv_\mathrm{d}\,\mathrm{d}t$ hạt như vậy. Các hạt tải điện được vẽ là dương. Với electron, cả chuyển động và điện tích đều đổi dấu, và dòng điện vẫn như cũ.
:::

Để dùng @eq:cur-drift, ta cần $n$. Trong đồng, mỗi nguyên tử cho kim loại khoảng một electron tự do, nên $n$ là số nguyên tử trong một đơn vị thể tích.

::: example ex:cur-drift-copper (Tốc độ trôi trong một dây đồng)
Một dây đồng có tiết diện $A = \qty{1.0}{mm^2}$ mang dòng điện $I = \qty{1.0}{A}$. Đồng có khối lượng riêng $\qty{8933}{kg/m^3}$ và khối lượng mol $\qty{0.06355}{kg/mol}$, và mỗi nguyên tử cho một electron tự do. Tìm tốc độ trôi của các electron, và thời gian một electron cần để đi được $\qty{1.0}{m}$ dọc theo dây.

Một mét khối đồng chứa $\qty{8933}{kg}/\qty{0.06355}{kg/mol} = \qty{1.406e5}{mol}$ nguyên tử, nên
$$ n = \qty{1.406e5}{mol/m^3} \times \const[4]{N_A} = \qty{8.47e28}{m^-3} . $$
Theo @eq:cur-drift, tốc độ trôi là
$$ v_\mathrm{d} = \frac{I}{neA} = \frac{\qty{1.0}{A}}{\qty{8.47e28}{m^-3} \times \const[4]{e} \times \qty{1.0e-6}{m^2}} = \qty{7.4e-5}{m/s} , $$
nhỏ hơn một phần mười milimét mỗi giây. Để đi được $\qty{1.0}{m}$, electron cần
$$ t = \frac{\qty{1.0}{m}}{\qty{7.4e-5}{m/s}} = \qty{1.4e4}{s} , $$
gần bốn giờ. Một con ốc sên bò khoảng $\qty{1}{mm/s}$, nhanh hơn trên mười lần.
:::

Các electron trôi chậm vì $n$ lớn. Mỗi milimét khối đồng chứa khoảng $10^{20}$ electron tự do, nên chỉ cần tất cả trôi đi một chút là đã có một điện tích lớn đi qua.

## Vì sao bóng đèn sáng ngay

Nếu các electron cần nhiều giờ mới tới bóng đèn, vì sao bóng đèn sáng ngay? Vì dây dẫn đã đầy electron sẵn, từ đầu này đến đầu kia. Khi bạn đóng công tắc, các electron trong bóng đèn bắt đầu chuyển động gần như cùng lúc với các electron ở gần cục pin. Hãy nghĩ tới một ống nước tưới vườn đã đầy nước. Khi bạn mở vòi, nước chảy ra ở đầu kia ngay lập tức. Đó không phải là phần nước vừa đi vào ở vòi một lúc trước.

Cái đi nhanh là điện trường. Khi công tắc đóng, các điện tích ở cục pin dịch chuyển một chút. Điều này làm thay đổi điện trường ở gần chúng, các điện tích xa hơn một chút dọc theo dây dịch chuyển, và cứ thế tiếp tục. Tín hiệu của sự thay đổi chạy dọc theo dây dưới dạng một sóng điện từ, với tốc độ gần bằng tốc độ ánh sáng: khoảng hai phần ba $c$ trong một sợi cáp điển hình. Chương 13 tìm tốc độ của một sóng như vậy, và cho thấy tốc độ này nhỏ hơn trong một vật liệu, chẳng hạn lớp cách điện của một dây cáp. Sau một vài lần thời gian tín hiệu đi hết một vòng mạch, cỡ vài nanô giây với một mạch dài một mét, những điện tích nhỏ đã tụ lại trên bề mặt dây dẫn, và điện trường của chúng hướng dọc theo dây tại mỗi điểm, kể cả ở các chỗ uốn cong. Điện trường này làm cho các hạt tải điện trôi ở mọi nơi trong mạch.

Điện trường bên trong một vật dẫn điện là điều mới. Ở @sec:gau-conductors, nó bằng không, nhưng điều đó chỉ đúng khi các điện tích đứng yên. Trong một dây dẫn có dòng điện, các điện tích chuyển động, và có một điện trường dọc theo dây. Với đồng, điện trường này nhỏ: với $\qty{1}{A}$ trong $\qty{1}{mm^2}$, nó vào khoảng $\qty{0.017}{V/m}$, như @sec:cur-ohm cho thấy.

@fig:cur-speeds so sánh bốn tốc độ trong dây đồng của @ex:cur-drift-copper. Các electron tự do chuyển động hỗn loạn rất nhanh. Vật lí cổ điển cho tốc độ trung bình $\sqrt{3k_\mathrm{B}T/m}$ ở nhiệt độ $T$, khoảng $\qty{1.2e5}{m/s}$ ở $\qty{20}{°C}$. Vật lí lượng tử cho một tốc độ còn lớn hơn, tốc độ Fermi, khoảng $\qty{1.6e6}{m/s}$ với đồng; các tập về vật lí lượng tử sẽ chứng minh điều này. Chuyển động trôi chậm hơn chuyển động hỗn loạn trên một tỉ lần, còn tín hiệu thì nhanh hơn chuyển động hỗn loạn một trăm lần.

::: figure fig:cur-speeds {fig=e1-06-speeds width=1}
Bốn tốc độ trong một dây đồng có dòng điện $\qty{1}{A}$ qua tiết diện $\qty{1}{mm^2}$, trên một thang logarit: tốc độ trôi của các electron, $\qty{7.4e-5}{m/s}$; tốc độ chuyển động hỗn loạn của chúng theo vật lí cổ điển ở $\qty{20}{°C}$, $\qty{1.2e5}{m/s}$; tốc độ Fermi của vật lí lượng tử, $\qty{1.6e6}{m/s}$; và tốc độ của một tín hiệu dọc theo một sợi cáp, khoảng $\qty{2e8}{m/s}$.
:::

## Điện tích được bảo toàn: phương trình liên tục

Điện tích không bao giờ tự sinh ra hay mất đi (@law:chg-conservation). Vậy nếu một dòng điện đi ra khỏi một vùng kín, điện tích bên trong vùng đó phải giảm.

::: derivation der:cur-continuity (Phương trình liên tục)
Lấy một mặt kín $S$ chứa điện tích $Q$ ở bên trong, như trong @fig:cur-continuity(a), và cho $\mathrm{d}\mathbf{A}$ hướng ra ngoài $S$. Theo @eq:cur-current-flux, dòng điện tổng đi ra khỏi $S$ là thông lượng của $\mathbf{J}$ qua $S$. Dòng điện này mang điện tích ra khỏi vùng, và không có điện tích nào tự sinh ra hay mất đi ở bên trong, nên
$$ \oint_S \mathbf{J}\cdot\mathrm{d}\mathbf{A} = -\frac{\mathrm{d}Q}{\mathrm{d}t} . $$ {#eq:cur-continuity}
:::

::: figure fig:cur-continuity {fig=e1-06-continuity width=1}
(a) Một mặt kín $S$ chứa điện tích $Q$ ở bên trong. Dòng điện tổng đi ra khỏi $S$, tức thông lượng của $\mathbf{J}$ qua $S$, bằng $-\mathrm{d}Q/\mathrm{d}t$. (b) Một hộp nhỏ có các cạnh $\mathrm{d}x$, $\mathrm{d}y$ và $\mathrm{d}z$. Dòng điện $J_x(x)\,\mathrm{d}y\,\mathrm{d}z$ đi vào qua mặt bên trái, và dòng điện $J_x(x + \mathrm{d}x)\,\mathrm{d}y\,\mathrm{d}z$ đi ra qua mặt bên phải.
:::

Đây là **phương trình liên tục**. Nó cũng có một dạng tại từng điểm. Áp dụng nó cho hộp nhỏ của @fig:cur-continuity(b). Dòng điện tổng đi ra qua hai mặt vuông góc với trục $x$ là $[J_x(x + \mathrm{d}x) - J_x(x)]\,\mathrm{d}y\,\mathrm{d}z = (\partial J_x/\partial x)\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z$. Các mặt vuông góc với $y$ và $z$ cho thêm những số hạng giống vậy với $J_y$ và $J_z$. Điện tích bên trong hộp bằng mật độ điện tích của Chương 2 nhân với thể tích $\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z$. Chia cho thể tích. Ở đây ta dùng $\rho$ cho mật độ điện tích, và được
$$ \frac{\partial J_x}{\partial x} + \frac{\partial J_y}{\partial y} + \frac{\partial J_z}{\partial z} = \nabla\cdot\mathbf{J} = -\frac{\partial \rho}{\partial t} . $$
Vế trái là divergence của $\mathbf{J}$ (math3:N2). Trong phần còn lại của chương này, $\rho$ là điện trở suất, và ta chỉ cần dạng tích phân, @eq:cur-continuity.

Trong một **dòng điện không đổi**, không có gì thay đổi theo thời gian, nên không có điện tích nào tụ lại ở đâu cả, và $\mathrm{d}Q/\mathrm{d}t = 0$ với mọi mặt kín. Khi đó dòng điện đi vào một vùng bất kì bằng dòng điện đi ra khỏi vùng đó. Ngay từ đây ta có hai kết quả:

- Trong một dây dẫn không phân nhánh, cường độ dòng điện như nhau tại mọi tiết diện, kể cả ở chỗ dây mảnh. Ở chỗ mảnh, mật độ dòng điện lớn hơn, và các hạt tải điện trôi nhanh hơn.
- Tại một nút mạch, nơi các dây gặp nhau, tổng các dòng điện đi vào bằng tổng các dòng điện đi ra. Một mục sau của chương này dùng điều đó làm quy tắc nút của Kirchhoff để giải mạch điện.

Dòng điện không bị tiêu hao trong bóng đèn. Dòng điện đi vào bóng đèn bao nhiêu thì đi ra bấy nhiêu, rồi trở về cục pin. Cái mà bóng đèn tiêu thụ là năng lượng, như @sec:cur-emf cho thấy.

::: check chk:cur-current
1. Một dây dẫn mang dòng điện $\qty{2.0}{A}$. Có bao nhiêu electron đi qua một tiết diện trong một phút?
2. Ba dây dẫn gặp nhau tại một điểm. Dây 1 mang $\qty{3.0}{A}$ tới điểm đó, và dây 2 mang $\qty{1.2}{A}$ đi. Dây 3 mang dòng điện bao nhiêu, và theo chiều nào?
3. Dây A có số electron tự do trong một đơn vị thể tích gấp đôi dây B. Hai dây có cùng tiết diện và mang cùng một dòng điện. So sánh tốc độ trôi của chúng.
:::
