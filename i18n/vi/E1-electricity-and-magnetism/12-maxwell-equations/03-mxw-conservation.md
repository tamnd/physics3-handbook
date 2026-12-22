---
title: Những gì các phương trình chứa đựng
source: content/E1-electricity-and-magnetism/12-maxwell-equations/03-mxw-conservation.md
source_hash: "3d360a73"
translator: agent:m1ch12
reviewed_by: ""
---

Bạn cọ một quả bóng bay vào tóc, và điện tích tích tụ trên nó. Không có gì đơn giản hơn, thế mà định luật Ampère cũ lại cấm điều đó: theo nó, điện tích không thể tích tụ ở bất kì đâu. Chúng ta đã thêm dòng điện dịch chỉ vì một tụ điện. Trong mục này, chúng ta chỉ ra rằng nhờ nó, bốn phương trình chứa [sự bảo toàn điện tích]{.idx key="định luật bảo toàn điện tích" sub="từ các phương trình Maxwell"} cho mọi dòng điện, tại mọi điểm. Sau đó chúng ta thấy rằng bốn phương trình không phải là bốn định luật độc lập, và khi không có điện tích, $\mathbf{E}$ và $\mathbf{B}$ có vai trò gần giống nhau trong các phương trình.

## Sự bảo toàn điện tích

Chương 1 phát biểu sự bảo toàn điện tích như một định luật thực nghiệm (@law:chg-conservation): điện tích bên trong một mặt kín chỉ thay đổi bằng lượng điện tích đi qua mặt. Với điện tích trên một đơn vị thể tích $\rho$ và mật độ dòng điện $\mathbf{J}$, định luật viết là
$$ \frac{\mathrm{d}}{\mathrm{d}t}\int_V \rho\,\mathrm{d}V = -\oint_S \mathbf{J}\cdot\mathrm{d}\mathbf{A} . $$ {#eq:mxw-charge-integral}
Có dấu trừ vì dòng điện đi ra khỏi $S$ làm giảm điện tích bên trong. @fig:mxw-continuity cho thấy điều đó với một hộp nhỏ.

::: figure fig:mxw-continuity {fig=e1-12-continuity width=0.8}
Sự bảo toàn điện tích cho một hộp nhỏ. Dòng điện đi ra qua mặt phải nhiều hơn dòng điện đi vào qua mặt trái, nên điện tích bên trong giảm. Tốc độ giảm của điện tích trên một đơn vị thể tích bằng divergence của $\mathbf{J}$.
:::

Chúng ta đã viết các phương trình Maxwell mà không dùng đến định luật này. Thế nhưng nó suy ra được từ chúng, và phép chứng minh chỉ cần một kết quả của giải tích.

::: derivation der:mxw-div-curl (Divergence của một rôta bằng không)
Với một trường $\mathbf{F}$ có các đạo hàm cấp hai liên tục, @eq:mxw-curl-cartesian cho
$$ \nabla\cdot(\nabla\times\mathbf{F}) = \frac{\partial}{\partial x}\left(\frac{\partial F_z}{\partial y} - \frac{\partial F_y}{\partial z}\right) + \frac{\partial}{\partial y}\left(\frac{\partial F_x}{\partial z} - \frac{\partial F_z}{\partial x}\right) + \frac{\partial}{\partial z}\left(\frac{\partial F_y}{\partial x} - \frac{\partial F_x}{\partial y}\right) . $$
Mỗi đạo hàm hỗn hợp xuất hiện hai lần, với dấu ngược nhau, và thứ tự của hai phép lấy đạo hàm không quan trọng. Vậy tổng bằng không:
$$ \nabla\cdot(\nabla\times\mathbf{F}) = 0 . $$ {#eq:mxw-div-curl}
Bạn cũng có thể thấy điều này mà không cần các thành phần. Theo định lí Stokes, thông lượng của một rôta qua một mặt bằng lưu số quanh bờ của mặt đó. Mặt kín không có bờ, nên thông lượng bằng không.
:::

::: derivation der:mxw-continuity (Phương trình liên tục từ các phương trình Maxwell)
Lấy divergence hai vế của định luật Ampère-Maxwell trong @eq:mxw-diff-ampere. Vế trái là divergence của một rôta, bằng không theo @eq:mxw-div-curl:
$$ 0 = \mu_0\nabla\cdot\mathbf{J} + \mu_0\varepsilon_0\frac{\partial}{\partial t}(\nabla\cdot\mathbf{E}) . $$
Định luật Gauss cho $\nabla\cdot\mathbf{E} = \rho/\varepsilon_0$. Chia cho $\mu_0$:
$$ \frac{\partial\rho}{\partial t} + \nabla\cdot\mathbf{J} = 0 . $$ {#eq:mxw-continuity}
Lấy tích phân trên một miền $V$ có mặt bao $S$ và dùng định lí divergence. Kết quả là @eq:mxw-charge-integral.
:::

@eq:mxw-continuity là [phương trình liên tục]{.idx} của Chương 6, ở đây được suy ra từ các phương trình Maxwell. Bây giờ hãy bỏ dòng điện dịch và lấy divergence một lần nữa. Kết quả là $\nabla\cdot\mathbf{J} = 0$ ở mọi nơi, nên theo @eq:mxw-continuity, điện tích không bao giờ có thể tích tụ tại bất kì điểm nào. Một tụ điện không thể nạp, và một quả bóng bay không thể nhiễm điện khi cọ xát. Vậy định luật Ampère của Chương 8 đúng với dòng điện không đổi và sai với mọi dòng điện làm thay đổi mật độ điện tích. Sự bảo toàn điện tích đòi hỏi một số hạng mới có divergence bằng $-\mu_0\,\partial\rho/\partial t$. Theo định luật Gauss, $\mu_0\varepsilon_0\,\partial\mathbf{E}/\partial t$ có divergence đó, và nó là số hạng đơn giản nhất làm được điều này. Chỉ thí nghiệm mới cho thấy được đó là số hạng đúng, và @sec:mxw-equations liệt kê các phép kiểm tra.

::: example ex:mxw-leaking-sphere (Một điện tích rò đi)
Một quả cầu kim loại nhỏ mang điện tích $Q$ nằm trong một bể lớn chứa chất lỏng dẫn điện kém. Điện tích rò đi qua chất lỏng theo mọi hướng như nhau, như trong @fig:mxw-leaking, với dòng điện $I = -\mathrm{d}Q/\mathrm{d}t$. Từ trường trong chất lỏng bằng bao nhiêu?

*Tính đối xứng.* Mọi thứ đều như nhau theo mọi hướng từ quả cầu. Nếu từ trường đi vòng quanh một trục nào đó thì trục này sẽ khác các hướng còn lại. Nếu từ trường hướng thẳng từ quả cầu ra ngoài thì nó có thông lượng qua một mặt cầu bao quanh, mà ở đó không có từ tích. Vậy $\mathbf{B} = \mathbf{0}$ ở mọi nơi, và lưu số của $\mathbf{B}$ quanh mọi vòng bằng không.

*Chỉ có dòng điện tích.* Lấy một vòng nhỏ trong chất lỏng và một chỏm trên nó, là một phần của mặt cầu bán kính $r$ bao quanh quả cầu. Mật độ dòng điện là $J = I/(4\pi r^2)$, hướng ra ngoài, nên có một dòng điện đi qua chỏm. Khi đó định luật Ampère của Chương 8 sẽ cho một từ trường chạy dọc theo vòng, điều mà tính đối xứng không cho phép.

*Với dòng điện dịch.* Tại bán kính $r$, điện trường là $E = Q/(4\pi\varepsilon_0 r^2)$, hướng ra ngoài. Nó giảm khi điện tích rò đi, và $\varepsilon_0\,\partial E/\partial t = (\mathrm{d}Q/\mathrm{d}t)/(4\pi r^2) = -I/(4\pi r^2)$. Đại lượng này có cùng độ lớn với $J$ và hướng vào trong. Tổng $\mathbf{J} + \varepsilon_0\,\partial\mathbf{E}/\partial t$ bằng không tại mọi điểm, nên vế phải của định luật Ampère-Maxwell bằng không với mọi vòng. Định luật phù hợp với tính đối xứng.
:::

::: figure fig:mxw-leaking {fig=e1-12-leaking width=0.8}
Một quả cầu mang điện rò điện tích vào một chất lỏng dẫn điện. Mật độ dòng điện $\mathbf{J}$ hướng ra ngoài, và mật độ dòng điện dịch $\varepsilon_0\,\partial\mathbf{E}/\partial t$ hướng vào trong với cùng độ lớn. Tổng của chúng bằng không ở mọi nơi, và không có từ trường.
:::

::: check chk:mxw-continuity
1. Trong một miền, điện tích trên một đơn vị thể tích tăng với tốc độ \qty{2.0}{C/(m^3 s)}. Ở đó $\nabla\cdot\mathbf{J}$ bằng bao nhiêu?
2. Trong một dây có dòng điện không đổi, $\nabla\cdot\mathbf{J} = 0$. Điều này nói gì về điện tích trong mỗi đoạn dây?
3. Trong @ex:mxw-leaking-sphere, tổng của dòng điện và dòng điện dịch qua cả một mặt cầu bán kính $r$ bao quanh quả cầu bằng bao nhiêu?
:::

## Bốn phương trình không độc lập với nhau

Bốn phương trình là nhiều hơn mức cần thiết, và ta nên hiểu vì sao. Hai phương trình rôta cho biết $\mathbf{E}$ và $\mathbf{B}$ thay đổi theo thời gian như thế nào: biết các trường và các dòng điện lúc này, chúng cho $\partial\mathbf{B}/\partial t$ và $\partial\mathbf{E}/\partial t$. Hai phương trình divergence không chứa đạo hàm theo thời gian. Chúng là các điều kiện cho các trường tại một thời điểm, và các phương trình rôta giữ cho chúng luôn đúng.

- Lấy divergence của định luật Faraday. Vế trái bằng không theo @eq:mxw-div-curl, nên $\partial(\nabla\cdot\mathbf{B})/\partial t = 0$. Nếu $\nabla\cdot\mathbf{B} = 0$ tại một thời điểm, nó vẫn bằng không về sau.
- Lấy divergence của định luật Ampère-Maxwell và dùng @eq:mxw-continuity: $\partial(\nabla\cdot\mathbf{E} - \rho/\varepsilon_0)/\partial t = 0$. Nếu định luật Gauss đúng tại một thời điểm và điện tích được bảo toàn, thì định luật Gauss đúng tại mọi thời điểm.

Vậy hai phương trình divergence là các điều kiện ban đầu, còn hai phương trình rôta cho biết các trường biến đổi ra sao về sau. Số phương trình vừa đủ: $\mathbf{E}$ và $\mathbf{B}$ có sáu thành phần, và hai phương trình rôta cũng có sáu thành phần, mỗi thành phần cho một tốc độ biến thiên. Máy tính cũng giải các phương trình theo cách này. Nó tính tiếp từng bước theo thời gian bằng hai phương trình rôta, và khi đó các phương trình divergence tự động vẫn đúng, như @fig:mxw-steps cho thấy.

::: figure fig:mxw-steps {fig=e1-12-steps width=1}
Vai trò của bốn phương trình. Lúc bắt đầu $t_0$, các trường phải thỏa mãn hai phương trình divergence. Hai phương trình rôta cho tốc độ biến thiên của $\mathbf{E}$ và $\mathbf{B}$, và đưa các trường tới $t_1$ và $t_2$. Nếu điện tích được bảo toàn, các phương trình divergence vẫn đúng ở mỗi thời điểm sau đó.
:::

## Khi không có điện tích: $\mathbf{E}$ và $\mathbf{B}$ gần giống nhau

Trong một miền không có điện tích và không có dòng điện, $\rho = 0$ và $\mathbf{J} = \mathbf{0}$, và các phương trình trở thành
$$ \nabla\cdot\mathbf{E} = 0 , \qquad \nabla\cdot\mathbf{B} = 0 , \qquad \nabla\times\mathbf{E} = -\frac{\partial\mathbf{B}}{\partial t} , \qquad \nabla\times\mathbf{B} = \mu_0\varepsilon_0\frac{\partial\mathbf{E}}{\partial t} . $$ {#eq:mxw-vacuum}
Đặt $c = 1/\sqrt{\mu_0\varepsilon_0}$, rồi thay $\mathbf{E}$ bằng $c\mathbf{B}$ và $\mathbf{B}$ bằng $-\mathbf{E}/c$. Định luật Faraday trở thành định luật Ampère-Maxwell, và định luật Ampère-Maxwell trở thành định luật Faraday, nên các phương trình không thay đổi. Khi không có điện tích, điện trường và từ trường tuân theo cùng các định luật, chỉ khác thừa số $c$ và một dấu. @ex:mxw-check-field đã tìm được một trường loại này di chuyển với tốc độ $c$, và Chương 13 sẽ cho thấy đó là một sóng.

Hằng số $1/\sqrt{\mu_0\varepsilon_0}$ có đơn vị của tốc độ. Với giá trị của hai hằng số, $\mu_0 = \const[4]{mu_0}$ và $\varepsilon_0 = \const[4]{epsilon_0}$, nó bằng $\const[4]{c}$, tốc độ của ánh sáng. @sec:mxw-weber-kohlrausch kể lại cách Weber và Kohlrausch đo tốc độ này năm 1856, với các điện tích đứng yên và các điện tích chuyển động, mà hoàn toàn không dùng ánh sáng.

::: remark rem:mxw-monopole (Nếu có từ tích)
Khi có nguồn, tính đối xứng bị phá vỡ: có điện tích, nhưng chưa ai từng tìm thấy từ tích. Nếu từ tích tồn tại, với mật độ $\rho_m$ và mật độ dòng $\mathbf{J}_m$, các phương trình sẽ trở thành $\nabla\cdot\mathbf{B} = \mu_0\rho_m$ và $\nabla\times\mathbf{E} = -\partial\mathbf{B}/\partial t - \mu_0\mathbf{J}_m$, và tính đối xứng sẽ trọn vẹn. Năm 1931, [Dirac]{.idx key="Dirac, Paul"} chỉ ra rằng chỉ cần một từ tích ở bất kì đâu cũng buộc mọi điện tích phải là bội nguyên của một đơn vị, và thực tế chúng đúng là như vậy. Các cuộc tìm kiếm của @sec:mxw-equations chưa tìm thấy từ tích nào, nên chúng ta giữ $\nabla\cdot\mathbf{B} = 0$.
:::

## Hướng đi tiếp theo

Định luật Faraday và định luật Ampère-Maxwell gắn $\mathbf{E}$ và $\mathbf{B}$ với nhau, và trong @eq:mxw-vacuum hai trường có vai trò gần giống nhau. [Thuyết tương đối hẹp]{.idx key="thuyết tương đối!hẹp"} nói rõ điều này: với một người quan sát chuyển động, một phần của điện trường là từ trường, và hai trường là hai phần của một đối tượng duy nhất (R1). Trong ngôn ngữ của các dạng vi phân, bốn phương trình trở thành hai, $\mathrm{d}F = 0$ và $\mathrm{d}{\star F} = \mu_0 J$, và $\mathrm{d}F = 0$ chứa hai phương trình không có nguồn (math3:N2, Chương 16).
