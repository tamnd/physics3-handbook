---
title: Thông lượng
source: content/E1-electricity-and-magnetism/03-gauss-law/01-gau-flux.md
source_hash: "ec8eacca"
translator: agent:e1ch03
reviewed_by: ""
---

Hãy giữ một chiếc vợt lưới trong dòng suối. Nước qua lưới nhiều khi miệng vợt đón dòng nước, và không qua chút nào khi bạn xoay cho miệng vợt nằm dọc theo dòng. Định luật Gauss hỏi điều tương tự về điện trường: có bao nhiêu điện trường đi qua một mặt. Đại lượng này là thông lượng. Ý tưởng này bắt nguồn từ [dòng nước chảy]{.idx key="thông lượng!của dòng nước"}, nên chúng ta bắt đầu từ đó.

## Nước chảy qua một vòng dây

Nước chảy trong một con kênh rộng với cùng một vận tốc $\mathbf{v}$ ở mọi nơi. Hãy giữ một vòng dây có diện tích $A$ trong dòng chảy, với mặt phẳng của vòng vuông góc với dòng chảy. Trong thời gian $\mathrm{d}t$, lượng nước đi qua vòng lấp đầy một hình hộp có đáy $A$ và chiều dài $v\,\mathrm{d}t$. Vậy thể tích nước đi qua vòng trong một giây là $vA$.

Bây giờ hãy nghiêng vòng, để mặt phẳng của nó không còn vuông góc với dòng chảy. Ít nước đi qua vòng hơn. @fig:gau-water-loop cho thấy lí do: nhìn dọc theo dòng chảy, vòng bị nghiêng trông hẹp lại, nên nó chắn một phần nhỏ hơn của dòng. Nếu pháp tuyến của vòng hợp góc $\theta$ với dòng chảy, vòng chắn diện tích $A\cos\theta$, và thể tích trong một giây là $vA\cos\theta$. Tại $\theta = 90°$, vòng nằm dọc theo dòng chảy và không có nước đi qua nó.

::: figure fig:gau-water-loop {fig=e1-03-water-loop width=1}
Nước chảy sang phải qua một vòng dây, nhìn từ một bên. (a) Vòng đối diện với dòng chảy, và 10 trong số các đường dòng cách đều nhau đi qua nó. (b) Cùng vòng đó nghiêng một góc $55°$ chắn một phần nhỏ hơn của dòng chảy, và 6 đường đi qua nó. Số đường giảm theo $\cos\theta$: $10\cos 55° = 5{,}7$.
:::

Thể tích trong một giây là *thông lượng* của nước qua vòng. Nó phụ thuộc vào ba điều: nước chảy nhanh hay chậm, vòng lớn hay nhỏ, và vòng được đặt theo hướng nào.

## Thông lượng của điện trường

Không có gì chảy trong một điện trường. Nhưng điện trường là một vectơ tại mỗi điểm, giống như vận tốc của nước, và chúng ta có thể định nghĩa cùng một đại lượng cho nó. Chúng ta cần thêm một công cụ, một vectơ cho biết cả diện tích lẫn hướng của một mặt phẳng.

::: definition def:gau-flux (Vectơ diện tích và thông lượng điện trường)
*[Vectơ diện tích]{.idx key="vectơ diện tích"}* của một mặt phẳng có diện tích $A$ là $\mathbf{A} = A\hat{\mathbf{n}}$, trong đó $\hat{\mathbf{n}}$ là một vectơ đơn vị vuông góc với mặt. **Thông lượng điện trường** của một điện trường đều $\mathbf{E}$ qua mặt đó là
$$ \Phi_E = \mathbf{E}\cdot\mathbf{A} = EA\cos\theta , $$ {#eq:gau-flux-flat}
trong đó $\theta$ là góc giữa $\mathbf{E}$ và $\hat{\mathbf{n}}$. Với một mặt cong, hoặc một điện trường thay đổi từ điểm này sang điểm khác, hãy chia mặt thành các mảnh nhỏ $\mathrm{d}A$ có pháp tuyến $\hat{\mathbf{n}}$, rồi cộng thông lượng của chúng:
$$ \Phi_E = \int_S \mathbf{E}\cdot\hat{\mathbf{n}}\,\mathrm{d}A . $$ {#eq:gau-flux}
Đơn vị SI của thông lượng là $\mathrm{N\,m^2/C}$. Chương 4 cho thấy đơn vị này cũng chính là vôn mét, $\mathrm{V\,m}$.
:::

Một mặt có hai phía, nên $\hat{\mathbf{n}}$ có thể hướng về phía nào cũng được. Với một [mặt hở]{.idx}, chẳng hạn một vòng dây hay một tấm, bạn chọn một phía và nói rõ phía nào. Với lựa chọn kia, thông lượng đổi dấu. @fig:gau-area-vector cho thấy một mảnh phẳng và đồ thị thông lượng của nó theo góc. Thông lượng lớn nhất khi điện trường đi qua mảnh theo phương vuông góc, bằng không khi điện trường nằm dọc theo mảnh, và âm khi điện trường đi qua mảnh từ phía bên kia.

::: figure fig:gau-area-vector {fig=e1-03-area-vector width=1 interactive=flux-tilt}
(a) Một mảnh phẳng có diện tích $A$ trong một điện trường đều $\mathbf{E}$, với pháp tuyến $\hat{\mathbf{n}}$ hợp góc $\theta$ với điện trường. (b) Thông lượng qua mảnh, chia cho $EA$, theo $\theta$. Thông lượng dương khi $\theta < 90°$ và âm khi $\theta > 90°$. Trên trang web, bạn có thể quay mảnh và xem thông lượng thay đổi.
:::

@eq:gau-flux là một [tích phân mặt]{.idx}, như trong math3:N2, Chương 14. Chỉ thành phần của $\mathbf{E}$ dọc theo pháp tuyến được tính. Thành phần dọc theo mặt không đi xuyên qua mặt. Trong chương này, bạn hiếm khi cần tính một tích phân mặt khó. Hoặc điện trường không đổi trên mặt và tích phân chỉ còn là một phép nhân, hoặc tính đối xứng cho ngay kết quả.

Có một cách hình dung thông lượng. Hãy vẽ các đường sức điện sao cho số đường đi qua một diện tích nhỏ vuông góc với điện trường tỉ lệ với $E$, như ở Chương 2. Khi đó thông lượng qua một mặt tỉ lệ với số đường đi qua mặt, trong đó các đường đi qua theo chiều của $\hat{\mathbf{n}}$ được tính là cộng và các đường khác được tính là trừ.

## Mặt kín

Một *[mặt kín]{.idx}* có một phía trong và một phía ngoài, như một mặt cầu, một hình lập phương hay vỏ của một củ khoai tây. Với một mặt kín, chúng ta luôn lấy pháp tuyến hướng ra ngoài. Vậy thông lượng dương ở chỗ điện trường đi ra và âm ở chỗ điện trường đi vào, và tích phân trên toàn mặt,
$$ \Phi_E = \oint_S \mathbf{E}\cdot\hat{\mathbf{n}}\,\mathrm{d}A , $$
đếm phần đi ra trừ phần đi vào. Vòng tròn trên dấu tích phân cho biết mặt là mặt kín. @fig:gau-closed-sign cho thấy một mặt kín trong một điện trường đều. Mọi đường sức đi vào mặt ở bên trái đều đi ra ở bên phải, nên phần âm và phần dương triệt tiêu nhau.

::: figure fig:gau-closed-sign {fig=e1-03-closed-sign width=0.9}
Mặt cắt của một mặt kín trong một điện trường đều. Ở phía bên phải, pháp tuyến hướng ra ngoài có thành phần cùng chiều với điện trường, và thông lượng dương. Ở phía bên trái, pháp tuyến có thành phần ngược chiều với điện trường, và thông lượng âm. Mỗi đường sức đi qua mặt hai lần, một lần vào và một lần ra, nên thông lượng tổng bằng không.
:::

::: example ex:gau-cube-field (Hình lập phương trong điện trường đều)
Một hình lập phương có cạnh $a = \qty{0.10}{m}$ đặt trong một điện trường đều $E = \qty{2.0e3}{N/C}$ hướng dọc theo trục $x$, vuông góc với hai mặt của nó, @fig:gau-cube-uniform. Tìm thông lượng qua mỗi mặt và qua toàn bộ hình lập phương.

*Ước lượng.* Điện trường phủ mỗi mặt có diện tích khoảng $\qty{0.01}{m^2}$, nên thông lượng qua một mặt mà điện trường đi qua vào khoảng $2000 \times 0{,}01 = 20$, tính bằng $\mathrm{N\,m^2/C}$.

*Lời giải.* Trên mặt tại $x = 0$, pháp tuyến hướng ra ngoài theo chiều $-x$, ngược chiều điện trường, nên $\theta = 180°$ và
$$ \Phi_E = -Ea^2 = \qty{-20.0}{N m^2/C} . $$
Trên mặt tại $x = a$, pháp tuyến cùng chiều điện trường, $\theta = 0$, và
$$ \Phi_E = Ea^2 = \qty{20.0}{N m^2/C} . $$
Trên bốn mặt còn lại, pháp tuyến vuông góc với điện trường, $\cos\theta = 0$, và thông lượng bằng không. Thông lượng tổng qua hình lập phương là $-Ea^2 + Ea^2 + 0 = 0$.

*Kiểm tra.* Hình lập phương không chứa điện tích nào, và các đường sức đi thẳng qua nó. Mỗi đường đi vào đều đi ra, nên hình ảnh đường sức cũng dự đoán thông lượng tổng bằng không.
:::

::: figure fig:gau-cube-uniform {fig=e1-03-cube-uniform width=0.8}
Một hình lập phương cạnh $a$ trong một điện trường đều dọc theo $x$. Điện trường đi vào qua mặt bên trái, tại $x = 0$ (thông lượng $-Ea^2$), đi ra qua mặt bên phải, tại $x = a$ (thông lượng $+Ea^2$), và chạy dọc theo bốn mặt còn lại (thông lượng 0).
:::

::: example ex:gau-hemisphere (Thông lượng qua một mái vòm)
Một bán cầu bán kính $R = \qty{0.20}{m}$, hở ở đáy, đặt trong một điện trường đều thẳng đứng $E = \qty{500}{N/C}$ hướng lên, @fig:gau-hemisphere. Tìm thông lượng qua mặt cong, với pháp tuyến hướng ra xa tâm.

*Ước lượng.* Điện trường đi qua mái vòm chính là điện trường đi qua cái đĩa phẳng bên dưới nó, khoảng $500 \times 3 \times 0{,}04 = 60$, tính bằng $\mathrm{N\,m^2/C}$.

*Lời giải.* Dùng tọa độ cầu với góc cực $\theta$ tính từ phương thẳng đứng. Pháp tuyến hướng ra ngoài của một mảnh là $\hat{\mathbf{r}}$, nên $\mathbf{E}\cdot\hat{\mathbf{n}} = E\cos\theta$, và mảnh có $\mathrm{d}A = R^2\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\phi$. Mái vòm ứng với $0 \le \theta \le \pi/2$:
$$ \Phi_E = \int_0^{2\pi}\!\!\int_0^{\pi/2} E\cos\theta\,R^2\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\phi = 2\pi R^2 E\cdot\tfrac12 = \pi R^2 E . $$
Với các số liệu,
$$ \Phi_E = \pi R^2 E = \qty{62.8}{N m^2/C} . $$

*Kiểm tra.* Hãy đóng mái vòm bằng cái đĩa phẳng ở đáy của nó. Mặt kín này không chứa điện tích nào trong một điện trường đều, nên thông lượng tổng của nó bằng không, như với hình lập phương. Qua cái đĩa, với pháp tuyến hướng ra ngoài chỉ xuống dưới, thông lượng là $-\pi R^2 E$. Vậy mái vòm phải có $+\pi R^2 E$, đúng kết quả của tích phân.
:::

::: figure fig:gau-hemisphere {fig=e1-03-hemisphere width=0.8}
Một bán cầu bán kính $R$ trong một điện trường đều thẳng đứng. Mỗi đường sức đi qua đáy phẳng cũng đi qua mái vòm, nên cả hai có thông lượng $\pi R^2 E$. Chương trình của hình kiểm tra tích phân bằng một tổng trên các mảnh nhỏ.
:::

Phép kiểm tra cho mái vòm cho ta một mẹo có ích. Khi hai mặt hở có cùng một mép, pháp tuyến của chúng hướng về cùng một phía, và không có điện tích nào nằm giữa chúng, cùng một thông lượng đi qua cả hai mặt. Bạn có thể thay một mặt khó bằng một mặt dễ có cùng mép. @sec:gau-law chỉ ra vì sao cách này đúng.

::: check chk:gau-flux
1. Một tấm phẳng $\qty{0.50}{m^2}$ đặt trong một điện trường đều $\qty{300}{N/C}$. Điện trường hợp góc $30°$ với tấm, không phải với pháp tuyến của tấm. Độ lớn của thông lượng là bao nhiêu?
2. Bạn quay pháp tuyến của một mặt hở sang phía bên kia. Thông lượng thay đổi thế nào?
3. Một mặt kín đặt trong một điện trường đều. Vì sao thông lượng tổng của nó bằng không, dù mặt có hình dạng nào?
:::
