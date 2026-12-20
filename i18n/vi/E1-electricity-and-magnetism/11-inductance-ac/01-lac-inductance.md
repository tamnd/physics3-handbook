---
title: Độ tự cảm
source: content/E1-electricity-and-magnetism/11-inductance-ac/01-lac-inductance.md
source_hash: "5061d32f"
translator: agent
reviewed_by: ""
---

Chương 10 cho thấy rằng một từ thông biến thiên qua một vòng dây sinh ra một suất điện động trong vòng dây đó. Từ thông có thể đến từ một nam châm, từ một mạch khác, hoặc từ chính dòng điện của vòng dây. Dòng điện trong một cuộn dây tạo ra một từ trường, và các đường sức của từ trường đó đi qua các vòng của chính cuộn dây ấy, như trong @fig:lac-self-flux. Khi dòng điện thay đổi, từ thông này thay đổi, và định luật Faraday sinh ra một suất điện động trong cuộn dây. Trong mục này, ta đo hiệu ứng đó bằng một con số, độ tự cảm.

::: figure fig:lac-self-flux {fig=e1-11-self-flux width=0.7}
Một cuộn dây ngắn gồm 8 vòng, cắt dọc theo trục của nó. Dòng điện $I$ đi ra khỏi trang giấy ở hàng dây phía trên và đi vào trang giấy ở hàng dây phía dưới. Các đường sức của từ trường $\mathbf{B}$ của nó đi qua các vòng của chính cuộn dây đó. Khi $I$ thay đổi, từ thông qua các vòng dây thay đổi theo.
:::

## Độ tự cảm

Theo định luật Biot và Savart (Chương 8), từ trường của một cuộn dây tại mỗi điểm là một tích phân theo dây dẫn, và dòng điện $I$ là một thừa số của tích phân đó. Tăng dòng điện lên gấp đôi, từ trường tăng gấp đôi tại mọi điểm. Vậy từ thông qua mỗi vòng tỉ lệ với $I$, và tổng các từ thông qua mọi vòng cũng vậy. Trong chương này, $\Phi_B$ là tổng đó: với một cuộn dây gồm $N$ vòng mà mỗi vòng có từ thông $\Phi_1$ đi qua, $\Phi_B = N\Phi_1$.

::: definition def:lac-self-inductance (Độ tự cảm)
**Độ tự cảm** $L$ của một cuộn dây, còn gọi là **hệ số tự cảm**, là tỉ số giữa từ thông $\Phi_B$ qua mọi vòng của nó và dòng điện $I$ trong nó:
$$ L = \frac{\Phi_B}{I} . $$ {#eq:lac-inductance}
Nó phụ thuộc vào hình dạng và kích thước của cuộn dây, không phụ thuộc vào dòng điện. Đơn vị của nó là **henry**, $\qty{1}{H} = \qty{1}{Wb/A} = \qty{1}{V s/A}$.
:::

Đơn vị này được đặt theo tên Joseph Henry, người đã thấy hiệu ứng này năm 1832 [@henry1832]. Các cuộn dây trong điện tử học có độ tự cảm từ khoảng $\qty{1}{\mu H}$ đến khoảng $\qty{1}{H}$. Một lõi sắt làm độ tự cảm của một cuộn dây lớn hơn nhiều. Nó cũng làm từ thông tăng chậm hơn tỉ lệ với dòng điện khi dòng điện lớn (Chương 9), nên khi đó $L$ phụ thuộc vào $I$. Trong chương này, $L$ là một hằng số.

## Điện áp của một cuộn dây

::: derivation der:lac-self-emf (Suất điện động của một dòng điện biến thiên)
Định luật Faraday (Chương 10) cho suất điện động trong cuộn dây, $\mathcal{E} = -\mathrm{d}\Phi_B/\mathrm{d}t$. Với $\Phi_B = LI$ từ @eq:lac-inductance và $L$ không đổi,
$$ \mathcal{E} = -L\frac{\mathrm{d}I}{\mathrm{d}t} . $$ {#eq:lac-self-emf}
Suất điện động tác dụng dọc theo dây dẫn, theo chiều của $I$. Dấu trừ là định luật Lenz: khi dòng điện tăng, suất điện động chống lại nó, và khi dòng điện giảm, suất điện động đẩy các điện tích đi tiếp.
:::

Trong một mạch điện, ta cần hiệu điện thế giữa hai đầu của cuộn dây. Lấy một cuộn dây không có điện trở, với hai đầu $a$ và $b$, và dòng điện $I$ đi từ $a$ tới $b$, như trong @fig:lac-inductor-sign. Trong một dây dẫn không có điện trở, tổng lực tác dụng lên một điện tích phải bằng không. Vậy điện trường của các điện tích trên dây triệt tiêu điện trường sinh ra suất điện động. Khi đó hiệu điện thế bằng suất điện động đổi dấu:
$$ V_a - V_b = L\frac{\mathrm{d}I}{\mathrm{d}t} . $$ {#eq:lac-inductor-voltage}

::: figure fig:lac-inductor-sign {fig=e1-11-inductor-sign width=0.8}
Dấu của điện áp giữa hai đầu một cuộn dây có dòng điện $I$ đi từ $a$ tới $b$. (a) Dòng điện tăng: đầu $a$, nơi dòng điện đi vào, có điện thế cao hơn, như ở một điện trở. (b) Dòng điện giảm: đầu $a$ có điện thế thấp hơn, và cuộn dây đẩy dòng điện đi tiếp, như một nguồn điện.
:::

Khi dòng điện tăng, đầu mà nó đi vào có điện thế cao hơn, như ở một điện trở. Khi dòng điện giảm, đầu đó có điện thế thấp hơn, và cuộn dây đóng vai trò một nguồn điện. Một dòng điện không đổi, dù lớn đến đâu, không cho điện áp nào cả.

::: model mod:lac-ideal-inductor (Cuộn cảm lí tưởng) {lean="none: a model of a circuit part, defined by its equation"}
Một cuộn cảm lí tưởng là một phần tử của mạch điện có độ tự cảm $L$, không có điện trở, không có điện dung, và không có từ trường bên ngoài nó. Điện áp giữa hai đầu nó là @eq:lac-inductor-voltage. Một cuộn dây thật là một cuộn cảm lí tưởng mắc nối tiếp với điện trở $R$ của dây quấn. Mô hình này sai ở tần số cao, nơi điện dung giữa các vòng dây có ảnh hưởng, và với một lõi sắt ở gần từ thông lớn nhất của nó.
:::

@eq:lac-inductor-voltage có một hệ quả mạnh. Dòng điện trong một cuộn cảm không thể nhảy vọt. Một bước nhảy là một $\mathrm{d}I/\mathrm{d}t$ vô hạn, và nó cần một điện áp vô hạn. Mọi nguồn thật đều cho một điện áp hữu hạn, nên dòng điện của một cuộn dây thay đổi liên tục. Điều này trả lời phần đầu của câu hỏi của chương: một cuộn dây không cản trở dòng điện, nó cản trở sự thay đổi của dòng điện.

## Độ tự cảm của một ống dây

::: derivation der:lac-solenoid (Độ tự cảm của một ống dây dài)
Một ống dây có $N$ vòng trên chiều dài $\ell$, và mỗi vòng có diện tích $A$. Khi ống dây dài, từ trường bên trong nó, ở xa hai đầu, là đều (Chương 8):
$$ B = \frac{\mu_0 N I}{\ell} . $$
Từ trường bên ngoài gần bằng không. Từ thông qua một vòng là $BA$, và từ thông qua cả $N$ vòng là
$$ \Phi_B = NBA = \frac{\mu_0 N^2 A}{\ell}\,I . $$
Theo @eq:lac-inductance,
$$ L = \frac{\mu_0 N^2 A}{\ell} . $$ {#eq:lac-solenoid}
:::

Độ tự cảm tăng theo $N^2$. Tăng gấp đôi số vòng trên cùng chiều dài, từ trường tăng gấp đôi, và nó đi qua số vòng gấp đôi. Đơn vị là đúng: $\mathrm{N/A^2}$ nhân $\mathrm{m^2/m}$ là $\mathrm{N\,m/A^2} = \mathrm{J/A^2}$, và $\mathrm{J/A^2} = \mathrm{V\,s/A} = \mathrm{H}$.

Một cuộn dây ngắn có độ tự cảm nhỏ hơn giá trị của @eq:lac-solenoid. Gần hai đầu, từ trường yếu hơn, và một số đường sức đi ra qua thành bên của cuộn dây và không đi qua các vòng cuối. Năm 1909, Nagaoka đã tính hệ số hiệu chỉnh cho một cuộn dây quấn như một lớp dòng điện mỏng [@nagaoka1909]. @fig:lac-solenoid (b) vẽ hệ số đó theo tỉ số giữa đường kính $d$ và chiều dài $\ell$.

::: figure fig:lac-solenoid {fig=e1-11-solenoid width=1}
(a) Một ống dây gồm $N$ vòng, chiều dài $\ell$ và đường kính $d$. (b) Hệ số Nagaoka: độ tự cảm của một cuộn dây có chiều dài hữu hạn chia cho @eq:lac-solenoid, theo $d/\ell$ trên thang logarit. Nó gần bằng 1 với một cuộn dây dài, bằng 0,920 tại $d/\ell = 0{,}2$, và 0,69 tại $d/\ell = 1$.
:::

::: example ex:lac-solenoid (Một cuộn dây 500 vòng)
Một cuộn dây có $N = 500$ vòng trên một ống dài $\ell = \qty{10}{cm}$ và đường kính $d = \qty{2.0}{cm}$. Tìm độ tự cảm của nó.

Ước lượng trước. $\mu_0$ cỡ $10^{-6}$ trong hệ SI, $N^2$ là $\qty{2.5e5}{}$, diện tích là vài xentimét vuông, tức là vài lần $\qty{1e-4}{m^2}$, và $1/\ell = \qty{10}{m^-1}$. Tích của chúng cỡ $\qty{1e-3}{H}$, một milihenry.

Diện tích của một vòng là
$$ A = \frac{\pi d^2}{4} = \qty{3.14e-4}{m^2} , $$
và @eq:lac-solenoid cho
$$ L = \frac{\mu_0 N^2 A}{\ell} = \qty{0.987}{mH} . $$
Cuộn dây không dài: $d/\ell = 0{,}2$. @fig:lac-solenoid (b) cho hệ số 0,920, nên cuộn dây có
$$ L_\mathrm{c} = 0.920\,L = \qty{0.908}{mH} . $$
Ước lượng đã đúng. Kiểm tra đơn vị: $\mathrm{N/A^2} \times \mathrm{m^2}/\mathrm{m} = \mathrm{J/A^2} = \mathrm{H}$.
:::

## Độ tự cảm của một cuộn dây hình xuyến

Một cuộn dây hình xuyến là một ống dây được uốn thành một vòng, như trong @fig:lac-toroid. Các đường sức của nó là những vòng tròn bên trong vòng xuyến, và nó không có từ trường bên ngoài, nên mô hình cuộn cảm lí tưởng rất hợp với nó.

::: figure fig:lac-toroid {fig=e1-11-toroid width=1}
Một cuộn dây hình xuyến có tiết diện hình chữ nhật. (a) Nhìn từ trên xuống: $N$ vòng quấn đều quanh một vòng xuyến có bán kính trong $a$ và bán kính ngoài $b$. Một đường sức là một vòng tròn bên trong vòng xuyến (nét đứt). (b) Mặt cắt qua vòng xuyến: một hình chữ nhật từ $r = a$ tới $r = b$, chiều cao $h$, với một dải mỏng bề rộng $\mathrm{d}r$ tại bán kính $r$.
:::

::: derivation der:lac-toroid (Độ tự cảm của một cuộn dây hình xuyến)
Lấy một vòng tròn bán kính $r$ quanh trục, bên trong vòng xuyến. Nó đi qua cả $N$ vòng dây, mỗi vòng một lần, nên dòng điện đi qua nó là $NI$. Định luật Ampère (Chương 8) cho $2\pi r B = \mu_0 N I$, nên
$$ B = \frac{\mu_0 N I}{2\pi r} . $$
Một vòng tròn bên ngoài vòng xuyến, hoặc trong lỗ của nó, bao quanh dòng điện đi lên và dòng điện đi xuống bằng nhau, nên $B = 0$ ở đó. Từ trường không đều trên mặt cắt, nên ta cộng từ thông qua các dải mỏng có chiều cao $h$ và bề rộng $\mathrm{d}r$, @fig:lac-toroid (b). Từ thông qua một vòng là
$$ \Phi_1 = \int_a^b \frac{\mu_0 N I}{2\pi r}\,h\,\mathrm{d}r = \frac{\mu_0 N I h}{2\pi}\ln\frac{b}{a} . $$
Cả $N$ vòng cho $\Phi_B = N\Phi_1$, và
$$ L = \frac{\mu_0 N^2 h}{2\pi}\ln\frac{b}{a} . $$ {#eq:lac-toroid}
:::

::: example ex:lac-toroid (Một cuộn dây hình xuyến nhỏ)
Một cuộn dây hình xuyến có $N = 1000$ vòng trên một vòng xuyến với $a = \qty{2.0}{cm}$, $b = \qty{3.0}{cm}$ và $h = \qty{1.0}{cm}$. Ước lượng trước bằng @eq:lac-solenoid: mặt cắt là $\qty{1.0}{cm^2}$ và vòng tròn trung bình dài khoảng $\qty{16}{cm}$, nên ước lượng cỡ $\qty{0.8}{mH}$. @eq:lac-toroid cho
$$ L = \frac{\mu_0 N^2 h}{2\pi}\ln\frac{b}{a} = \qty{0.811}{mH} . $$
Đơn vị là đơn vị của @eq:lac-solenoid, vì $\ln(b/a)$ là một số thuần tuý.
:::

## Hỗ cảm

Bây giờ đặt hai cuộn dây gần nhau, như trong @fig:lac-mutual. Một dòng điện $I_1$ trong cuộn 1 tạo ra một từ trường, và một số đường sức của nó đi qua các vòng của cuộn 2. Gọi từ thông qua mọi vòng của cuộn 2 là $\Phi_{21}$. Theo cùng lập luận như trên, nó tỉ lệ với $I_1$.

::: figure fig:lac-mutual {fig=e1-11-mutual width=0.8}
Hai cuộn dây trên cùng một trục, cắt dọc theo trục đó. Cuộn 1 có dòng điện $I_1$, còn cuộn 2 không có dòng điện. Hai đường sức của cuộn 1 gần trục nhất cũng đi qua cuộn 2. Các đường ở ngoài vòng trở lại bên ngoài nó. Từ thông của cuộn 1 qua cuộn 2 là $\Phi_{21}$.
:::

::: definition def:lac-mutual (Hệ số hỗ cảm)
**Hệ số hỗ cảm** $M_{21}$ của cuộn 2 đối với cuộn 1 là tỉ số giữa từ thông $\Phi_{21}$ qua mọi vòng của cuộn 2 và dòng điện $I_1$ trong cuộn 1:
$$ M_{21} = \frac{\Phi_{21}}{I_1} . $$ {#eq:lac-mutual}
Tương tự, $M_{12} = \Phi_{12}/I_2$. Đơn vị của nó là henry.
:::

Khi đó, một dòng điện biến thiên trong cuộn 1 sinh ra một suất điện động trong cuộn 2, dù không có dây dẫn nào nối chúng:
$$ \mathcal{E}_2 = -M_{21}\frac{\mathrm{d}I_1}{\mathrm{d}t} . $$ {#eq:lac-mutual-emf}
Trong @sec:lac-energy, ta chứng tỏ rằng $M_{12} = M_{21}$ với mọi cặp cuộn dây, nên ta thường viết $M$ cho cả hai. Đây là một kết quả bất ngờ. Từ thông của một cuộn nhỏ qua một cuộn lớn thường khó tính hơn nhiều so với từ thông của cuộn lớn qua cuộn nhỏ, nhưng hai tỉ số bằng nhau.

::: example ex:lac-coaxial (Một cuộn nhỏ trong một ống dây dài)
Một ống dây dài có $N_1 = 800$ vòng trên $\ell = \qty{40}{cm}$. Ở giữa nó có một cuộn nhỏ gồm $N_2 = 50$ vòng, bán kính $r_2 = \qty{1.0}{cm}$, trên cùng trục, như trong @fig:lac-coaxial. Tìm $M_{21}$, và suất điện động trong cuộn nhỏ khi dòng điện trong ống dây tăng với tốc độ $\qty{100}{A/s}$.

Ước lượng trước: $\mu_0 N_1/\ell$ cỡ $\qty{2.5e-3}{T/A}$, và $N_2 \pi r_2^2$ cỡ $\qty{0.016}{m^2}$, nên $M_{21}$ cỡ vài lần $\qty{1e-5}{H}$.

Từ trường của ống dây là $B_1 = \mu_0 N_1 I_1/\ell$, đều trên cuộn nhỏ. Từ thông qua $N_2$ vòng của nó là $\Phi_{21} = N_2 B_1 \pi r_2^2$, nên theo @eq:lac-mutual
$$ M_{21} = \frac{\mu_0 N_1 N_2 \pi r_2^2}{\ell} = \qty{39.5}{\mu H} . $$
Khi $I_1$ tăng với tốc độ $\qty{100}{A/s}$, @eq:lac-mutual-emf cho một suất điện động có độ lớn $M_{21} \times \qty{100}{A/s} = \qty{3.95}{mV}$. Đơn vị: $\mathrm{H} \times \mathrm{A/s} = \mathrm{V\,s/A} \times \mathrm{A/s} = \mathrm{V}$.
:::

::: figure fig:lac-coaxial {fig=e1-11-coaxial width=0.8}
Một ống dây dài 1 gồm $N_1$ vòng trên chiều dài $\ell$, cắt dọc theo trục, và một cuộn ngắn 2 gồm $N_2$ vòng, bán kính $r_2$, ở giữa nó. Bên trong cuộn dài, từ trường $\mathbf{B}_1$ là đều, nên từ thông qua mỗi vòng của cuộn 2 là $B_1\pi r_2^2$.
:::

## Máy biến áp lí tưởng

Quấn hai cuộn dây trên cùng một vòng sắt kín, như trong @fig:lac-transformer. Sắt dẫn gần như toàn bộ từ thông của mỗi cuộn đi qua cuộn kia, nên mỗi vòng của cả hai cuộn có cùng từ thông $\Phi_1$. Cuộn 1 có $N_1$ vòng và cuộn 2 có $N_2$ vòng. Theo định luật Faraday, các suất điện động là $\mathcal{E}_1 = -N_1\,\mathrm{d}\Phi_1/\mathrm{d}t$ và $\mathcal{E}_2 = -N_2\,\mathrm{d}\Phi_1/\mathrm{d}t$. Khi dây quấn không có điện trở, điện áp ở hai đầu bằng suất điện động, không kể dấu, nên
$$ \frac{V_2}{V_1} = \frac{N_2}{N_1} . $$ {#eq:lac-transformer}

::: figure fig:lac-transformer {fig=e1-11-transformer width=0.8}
Một máy biến áp lí tưởng. Một cuộn sơ cấp gồm $N_1$ vòng ở cạnh trái của một lõi sắt kín được nối với một nguồn điện áp xoay chiều $V_1$. Một cuộn thứ cấp gồm $N_2$ vòng ở cạnh phải được nối với một tải. Vòng nét đứt là từ thông $\Phi_1$ trong lõi, như nhau qua mỗi vòng của cả hai cuộn.
:::

Chương 10 đã tìm ra tỉ số này từ định luật Faraday. Ở đây nó là trường hợp hai cuộn dây có chung toàn bộ từ thông: trong @sec:lac-energy, ta thấy rằng đây là hệ số hỗ cảm lớn nhất mà hai cuộn dây có thể có. Một máy biến áp chỉ hoạt động với một dòng điện biến thiên, nên nó cần một điện áp xoay chiều. Một mục sau của chương này thêm vào các hao phí trong dây quấn và trong lõi sắt.

::: check chk:lac-inductance
1. Dòng điện trong một cuộn dây $\qty{25}{mH}$ tăng với tốc độ $\qty{40}{A/s}$. Tìm điện áp giữa hai đầu cuộn dây. Đầu mà dòng điện đi vào có điện thế cao hơn hay thấp hơn?
2. Bạn quấn lại một ống dây dài với số vòng gấp đôi trên cùng một ống. Độ tự cảm của nó thay đổi bao nhiêu lần?
3. Một cuộn nhỏ nằm bên trong một ống dây dài, như trong @fig:lac-coaxial. Vì sao $M_{21}$ dễ tính hơn $M_{12}$?
:::
