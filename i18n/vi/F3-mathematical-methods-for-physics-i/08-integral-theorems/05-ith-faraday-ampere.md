---
title: Định luật Faraday và định luật Ampère ở hai dạng
source: content/F3-mathematical-methods-for-physics-i/08-integral-theorems/05-ith-faraday-ampere.md
source_hash: "25d9409d"
translator: agent
reviewed_by: ""
---

@sec:ith-gauss-law đã biến định luật Gauss từ một định luật về các mặt kín thành một định luật về các điểm, nhờ định lí divergence. Hai định luật khác của E1 nói về các vòng: định luật cảm ứng Faraday và định luật Ampère. Định lí Stokes biến mỗi định luật đó thành một định luật về rôta của một trường tại một điểm. Cách làm gồm cùng ba bước: viết lượng ở bên trong dưới dạng một tích phân, dùng định lí cho vế kia, và cho mặt co nhỏ lại.

## Định luật Faraday

Định luật Faraday nói rằng một từ trường biến thiên tạo ra một điện trường quanh mọi vòng kín. Với một vòng $C$ cố định trong không gian, và một mặt $S$ có $C$ làm biên,
$$ \oint_C \mathbf{E}\cdot\mathrm{d}\mathbf{r} = -\frac{\mathrm{d}}{\mathrm{d}t} \int_S \mathbf{B}\cdot\hat{\mathbf{n}}\,\mathrm{d}A . $$ {#eq:ith-faraday-integral}
Vế trái là suất điện động quanh vòng, tức là công trên một đơn vị điện tích mà trường thực hiện lên một điện tích được mang đi một vòng quanh nó. Vế phải là trừ tốc độ biến thiên của từ thông qua vòng. Đây là dạng tích phân của E1, @eq:far-integral. Chiều của $C$ và $\hat{\mathbf{n}}$ đi cùng nhau theo quy tắc bàn tay phải, và dấu trừ là định luật Lenz: suất điện động tạo ra một dòng điện mà từ trường riêng của nó chống lại sự biến thiên.

Vòng cố định, nên đạo hàm theo thời gian đi vào trong tích phân dưới dạng $\partial\mathbf{B}/\partial t$. Định lí Stokes biến vế trái thành thông lượng của $\nabla\times\mathbf{E}$ qua $S$:
$$ \int_S (\nabla\times\mathbf{E})\cdot\hat{\mathbf{n}}\,\mathrm{d}A = -\int_S \frac{\partial \mathbf{B}}{\partial t}\cdot\hat{\mathbf{n}}\,\mathrm{d}A . $$
Đẳng thức này đúng với mọi mặt. Lấy một đĩa phẳng nhỏ tại một điểm, với pháp tuyến theo $\hat{\mathbf{x}}$: hai hàm dưới dấu tích phân có cùng thành phần $x$ tại đó. Làm tương tự với $\hat{\mathbf{y}}$ và $\hat{\mathbf{z}}$, và hai vectơ bằng nhau:
$$ \nabla\times\mathbf{E} = -\frac{\partial \mathbf{B}}{\partial t} . $$ {#eq:ith-faraday-differential}
Đây là định luật Faraday tại một điểm, dạng của @eq:far-curl trong E1. Một từ trường biến thiên tại một điểm làm điện trường cuộn quanh điểm đó, dù có hay không có một dây dẫn ở đó để mang dòng điện. Trong một trường không biến thiên, $\nabla\times\mathbf{E} = \mathbf{0}$, và điện trường có thế, như trong E1. @fig:ith-faraday-loop cho thấy trường mà một từ trường đang tăng tạo ra.


::: figure fig:ith-faraday-loop {fig=f3-08-faraday-loop width=1}
Một từ trường đều theo $+z$ (các chấm, hướng ra khỏi trang), bên trong một ống dây dài, tăng với tốc độ \qty{0.50}{T/s}. Điện trường cảm ứng (các mũi tên) chạy theo các đường tròn quanh trục, theo chiều kim đồng hồ khi nhìn từ phía $+z$, và tăng tỉ lệ với khoảng cách tới trục. Đường tròn bán kính \qty{4.0}{cm} (màu nhấn) có suất điện động \qty{2.513}{mV}.
:::

::: example ex:ith-faraday (Trường bên trong một ống dây có từ trường đang tăng)
Bên trong một ống dây dài bán kính \qty{10}{cm}, từ trường đều, theo $+z$, và tăng với tốc độ $\dot{B} = \qty{0.50}{T/s}$. Tìm suất điện động quanh một đường tròn bán kính $r = \qty{0.040}{m}$ quanh trục, và điện trường trên đường tròn đó. Sau đó kiểm tra dạng vi phân.

*Ước lượng.* Đường tròn có diện tích khoảng \qty{5e-3}{m^2}, nên suất điện động khoảng $\qty{5e-3}{m^2} \times \qty{0.5}{T/s} = \qty{2.5e-3}{V}$. Đường tròn dài khoảng \qty{0.25}{m}, nên trường gần \qty{0.01}{V/m}.

*Dạng tích phân.* Thông lượng qua đĩa là $B\pi r^2$, nên theo @eq:ith-faraday-integral, độ lớn của suất điện động là $\pi r^2 \dot{B} = \qty{2.513e-3}{V}$. Theo tính đối xứng, trường chạy dọc theo đường tròn với cùng độ lớn $E$ tại mọi điểm, nên suất điện động là $2\pi r E$, và
$$ E = \frac{r\dot{B}}{2} = \qty{0.010}{V/m} . $$
Dấu trừ làm trường chạy theo chiều kim đồng hồ khi nhìn từ phía $+z$, sao cho một dòng điện trong một vòng dây sẽ tạo ra một từ trường theo $-z$, chống lại sự tăng.

*Dạng vi phân.* Trường của các đường tròn với mọi bán kính là $\mathbf{E} = \tfrac{1}{2}\dot{B}\,(y\,\hat{\mathbf{x}} - x\,\hat{\mathbf{y}})$. Rôta của nó có thành phần $z$ là $\partial E_y/\partial x - \partial E_x/\partial y = -\tfrac{1}{2}\dot{B} - \tfrac{1}{2}\dot{B} = -\dot{B}$, tức là $-\partial B_z/\partial t$, như @eq:ith-faraday-differential nói.

*Kiểm tra.* Về đơn vị: một mét nhân một tesla trên giây là một vôn trên mét, vì một tesla là một vôn giây trên mét vuông.
:::

## Định luật Ampère

Định luật Ampère nói rằng một dòng điện không đổi tạo ra một từ trường quanh nó. Với một vòng $C$ và một mặt $S$ có $C$ làm biên,
$$ \oint_C \mathbf{B}\cdot\mathrm{d}\mathbf{r} = \mu_0 I_\text{enc} = \mu_0 \int_S \mathbf{J}\cdot\hat{\mathbf{n}}\,\mathrm{d}A , $$ {#eq:ith-ampere-integral}
với $I_\text{enc}$ là dòng điện qua $S$ và $\mathbf{J}$ là mật độ dòng điện. Đây là @eq:bsv-ampere của E1. Định lí Stokes ở vế trái, và cùng bước đó với ba đĩa nhỏ, cho
$$ \nabla\times\mathbf{B} = \mu_0 \mathbf{J} . $$ {#eq:ith-ampere-differential}
Tại mỗi điểm, rôta của từ trường bằng $\mu_0$ nhân với mật độ dòng điện tại đó. Ở ngoài các dây dẫn, nơi $\mathbf{J} = \mathbf{0}$, từ trường không có rôta, dù nó chạy theo các đường tròn quanh các dây. @fig:ith-wire-ampere cho thấy cả hai mặt của điều này với một dây dẫn.


::: figure fig:ith-wire-ampere {fig=f3-08-wire-ampere width=1}
(a) Một dây dẫn thẳng dài bán kính \qty{1.0}{mm} mang dòng điện \qty{10}{A}, và các đường tròn của từ trường quanh nó. Đường tròn bán kính \qty{5.0}{cm} (màu nhấn) có $B = \qty{40.0}{\mu T}$. (b) Độ lớn của trường theo khoảng cách tới trục. Nó tăng tỉ lệ với khoảng cách ở trong dây, nơi rôta bằng $\mu_0 J$, và giảm tỉ lệ nghịch với khoảng cách ở ngoài dây, nơi rôta bằng không.
:::

::: example ex:ith-wire (Trường của một dây dẫn dày)
Một dây đồng dài bán kính $a = \qty{1.0e-3}{m}$ mang dòng điện $I = \qty{10}{A}$, phân bố đều trên tiết diện của nó. Dùng $\mu_0 = \const{mu_0}$. Tìm trường tại $s_1 = \qty{0.050}{m}$ tính từ trục và mật độ dòng điện, và kiểm tra @eq:ith-ampere-differential ở trong dây.

*Ước lượng.* Trường của một dòng điện gia dụng ở cách vài xentimét gần bằng từ trường của Trái Đất, cỡ vài chục micrôtesla.

*Bên ngoài.* Theo tính đối xứng, trường chạy theo các đường tròn quanh trục, với độ lớn $B$ chỉ phụ thuộc vào khoảng cách $s$. Một đường tròn bán kính $s_1$ cho $2\pi s_1 B_1 = \mu_0 I$, nên
$$ B_1 = \frac{\mu_0 I}{2\pi s_1} = \qty{4.00e-5}{T} . $$

*Bên trong.* Mật độ dòng điện là $J = I/(\pi a^2) = \qty{3.183e6}{A/m^2}$. Một đường tròn bán kính $s$ ở trong dây bao dòng điện $J\pi s^2$, nên $2\pi s B = \mu_0 J \pi s^2$ và $B = \tfrac{1}{2}\mu_0 J s$. Ở dạng Descartes, $\mathbf{B} = \tfrac{1}{2}\mu_0 J\,(-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})$, là trường của mâm quay trong @ex:ith-turntable với $\omega$ thay bằng $\tfrac{1}{2}\mu_0 J$. Rôta của nó bằng hai lần giá trị đó, $\mu_0 J\,\hat{\mathbf{z}}$, với độ lớn
$$ \mu_0 J = \qty{4.000}{T/m} , $$
như @eq:ith-ampere-differential nói.

*Kiểm tra.* Tại $s = a$, hai công thức cho cùng một trường, $\mu_0 I/(2\pi a) = \qty{2.0e-3}{T}$. Về đơn vị: một tesla trên mét là $\mu_0$, tính bằng $\mathrm{T\,m/A}$, nhân với $\mathrm{A/m^2}$.
:::

## Rôta bằng không và lưu số khác không

Ở ngoài dây, trường là $\mathbf{B} = \mu_0 I\,\hat{\boldsymbol{\varphi}}/(2\pi s)$, và rôta của nó bằng không tại mọi điểm. Thế nhưng lưu số quanh mỗi vòng đi một lần quanh dây bằng $\mu_0 I$, không bằng không. Định lí Stokes không bị phá vỡ. Một mặt có một vòng như vậy làm biên phải cắt qua dây, nơi rôta bằng $\mu_0\mathbf{J}$, và toàn bộ thông lượng của rôta đi qua tiết diện của dây. Một vòng không đi quanh dây là biên của một mặt ở ngoài dây, và lưu số của nó bằng không, như @fig:ith-wire-hole cho thấy.

::: figure fig:ith-wire-hole {fig=f3-08-wire-hole width=1}
Không gian quanh một dây dẫn dài, nhìn dọc theo dây. (a) Một vòng đi quanh dây không là biên của mặt nào ở ngoài dây: mỗi mặt có biên đó đều bị dây cắt qua. Lưu số của $\mathbf{B}$ quanh vòng bằng $\mu_0 I$ (màu nhấn). (b) Một vòng ở bên cạnh dây là biên của một mặt ở ngoài dây, nơi rôta bằng không, và lưu số quanh vòng bằng không. Vòng gồm hai cung tròn quanh dây, nối với nhau bởi hai đoạn xuyên tâm. Trường mạnh hơn trên cung gần dây, nhưng cung đó ngắn hơn theo cùng tỉ số, và trên các đoạn xuyên tâm, trường vuông góc với đường đi.
:::

Vậy miền ở ngoài một dây dẫn không đơn liên, và từ trường ở đó có rôta bằng không nhưng không có thế. Hãy thử xây dựng một thế: đi một vòng quanh dây, cộng dồn $\mathbf{B}\cdot\mathrm{d}\mathbf{r}$, và bạn quay về điểm xuất phát với lượng dư $\mu_0 I$. Một thế đơn trị không thể làm điều đó. Đây là giới hạn mà @sec:ith-stokes-theorem đã nêu. Rôta bằng không là đủ để có một thế trong một miền mà mỗi vòng là biên của một mặt nằm trong miền; trong một miền có lỗ thủng thì có thể không.

## Khi nào định luật Ampère sai

Lấy divergence của @eq:ith-ampere-differential. Divergence của một rôta bằng không, nên định luật đòi hỏi $\nabla\cdot\mathbf{J} = 0$. Theo phương trình liên tục, @eq:ith-charge-continuity, điều này chỉ đúng khi mật độ điện tích không thay đổi. Bây giờ hãy nạp điện cho một tụ điện, như trong @ex:ith-node. Lấy một vòng quanh dây, và hai mặt có vòng đó làm biên: một đĩa phẳng mà dây cắt qua, và một cái túi đi qua khoảng giữa hai bản tụ. Dòng điện qua đĩa là $I$, và dòng điện qua túi bằng không, nhưng lưu số quanh vòng chỉ là một số. Vậy định luật Ampère ở dạng này sai trong khi điện tích đang tích tụ. Maxwell đã sửa nó bằng một số hạng thứ hai ở vế phải, $\mu_0\varepsilon_0\,\partial\mathbf{E}/\partial t$, mà divergence của nó bù cho sự thay đổi của điện tích. E1 cho định luật đầy đủ trong @sec:mxw-equations. Các định lí của chương này đã tìm ra chỗ sai mà không cần một phép đo nào: hai mặt có cùng một biên phải có cùng một thông lượng của rôta.

::: check chk:ith-faraday-ampere
1. Trong @ex:ith-faraday, tìm điện trường tại \qty{2.0}{cm} tính từ trục, và suất điện động quanh một hình vuông cạnh \qty{4.0}{cm} có tâm trên trục, trong một mặt phẳng vuông góc với trục.
2. Một trường là $\mathbf{B} = k(-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})$ trong một miền, với $k$ là một hằng số. Tìm mật độ dòng điện tạo ra nó, và cho biết dòng điện chạy theo chiều nào.
3. Chứng tỏ rằng trường $\hat{\boldsymbol{\varphi}}/s$ có rôta bằng không với $s > 0$, và tìm lưu số của nó quanh đường tròn đơn vị quanh trục $z$.
:::
