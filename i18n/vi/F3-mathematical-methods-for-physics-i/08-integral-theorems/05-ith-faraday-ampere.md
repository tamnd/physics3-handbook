---
title: Định luật Faraday và định luật Ampère ở hai dạng
source: content/F3-mathematical-methods-for-physics-i/08-integral-theorems/05-ith-faraday-ampere.md
source_hash: "c3873bce"
translator: agent
reviewed_by: ""
---

@sec:ith-gauss-law đã dùng định lí divergence để biến định luật Gauss thành một định luật tại một điểm. Định lí Stokes làm điều tương tự với hai định luật của E1 nói về các vòng, định luật cảm ứng Faraday và định luật Ampère. Ba bước vẫn như cũ: viết lượng ở bên trong dưới dạng một tích phân, dùng định lí cho vế kia, và cho mặt co nhỏ lại.

## Định luật Faraday

Định luật Faraday nói rằng một từ trường biến thiên tạo ra một điện trường quanh mọi vòng kín. Với một vòng $C$ cố định trong không gian, và một mặt $S$ có $C$ làm biên,
$$ \oint_C \mathbf{E}\cdot\mathrm{d}\mathbf{r} = -\frac{\mathrm{d}}{\mathrm{d}t} \int_S \mathbf{B}\cdot\hat{\mathbf{n}}\,\mathrm{d}A . $$ {#eq:ith-faraday-integral}
Vế trái là suất điện động quanh vòng, và vế phải là trừ tốc độ biến thiên của từ thông qua vòng, như trong @eq:far-integral. Chiều của $C$ và $\hat{\mathbf{n}}$ đi cùng nhau theo quy tắc bàn tay phải, và dấu trừ là định luật Lenz: suất điện động tạo ra một dòng điện mà từ trường riêng của nó chống lại sự biến thiên.

Vòng cố định, nên đạo hàm theo thời gian đi vào trong tích phân dưới dạng $\partial\mathbf{B}/\partial t$. Định lí Stokes biến vế trái thành thông lượng của $\nabla\times\mathbf{E}$ qua $S$:
$$ \int_S (\nabla\times\mathbf{E})\cdot\hat{\mathbf{n}}\,\mathrm{d}A = -\int_S \frac{\partial \mathbf{B}}{\partial t}\cdot\hat{\mathbf{n}}\,\mathrm{d}A . $$
Đẳng thức này đúng với mọi mặt. Một đĩa phẳng nhỏ tại một điểm, với pháp tuyến theo $\hat{\mathbf{x}}$, cho thấy hai hàm dưới dấu tích phân có cùng thành phần $x$ tại đó. Các đĩa theo $\hat{\mathbf{y}}$ và $\hat{\mathbf{z}}$ làm tương tự với các thành phần còn lại, nên
$$ \nabla\times\mathbf{E} = -\frac{\partial \mathbf{B}}{\partial t} . $$ {#eq:ith-faraday-differential}
Đây là định luật Faraday tại một điểm, @eq:far-curl. Một từ trường biến thiên làm điện trường cuộn quanh mỗi điểm, dù có dây dẫn ở đó hay không. Trong một trường không đổi, $\nabla\times\mathbf{E} = \mathbf{0}$, và điện trường có thế. @fig:ith-faraday-loop cho thấy trường mà một từ trường đang tăng tạo ra.


::: figure fig:ith-faraday-loop {fig=f3-08-faraday-loop width=1}
Một từ trường đều theo $+z$ (các chấm, hướng ra khỏi trang), bên trong một ống dây dài, tăng với tốc độ \qty{0.50}{T/s}. Điện trường cảm ứng (các mũi tên) chạy theo các đường tròn quanh trục, theo chiều kim đồng hồ khi nhìn từ phía $+z$, và tăng tỉ lệ với khoảng cách tới trục. Đường tròn bán kính \qty{4.0}{cm} (màu nhấn) có suất điện động \qty{2.513}{mV}.
:::

Với một từ trường tăng đều bên trong một ống dây dài, dạng tích phân cho $E = r\dot{B}/2$ trên một đường tròn bán kính $r$ quanh trục, như @ex:far-solenoid tìm ra. Trong @fig:ith-faraday-loop giá trị này là \qty{0.010}{V/m} ở \qty{4.0}{cm}. Dạng vi phân kiểm tra lại kết quả đó. Trường $\mathbf{E} = \tfrac{1}{2}\dot{B}\,(y\,\hat{\mathbf{x}} - x\,\hat{\mathbf{y}})$ có rôta $(\partial E_y/\partial x - \partial E_x/\partial y)\,\hat{\mathbf{z}} = -\dot{B}\,\hat{\mathbf{z}}$, bằng $-\partial\mathbf{B}/\partial t$, đúng như @eq:ith-faraday-differential nói.

## Định luật Ampère

Định luật Ampère nói rằng một dòng điện không đổi tạo ra một từ trường quanh nó. Với một vòng $C$ và một mặt $S$ có $C$ làm biên,
$$ \oint_C \mathbf{B}\cdot\mathrm{d}\mathbf{r} = \mu_0 I_\text{enc} = \mu_0 \int_S \mathbf{J}\cdot\hat{\mathbf{n}}\,\mathrm{d}A , $$ {#eq:ith-ampere-integral}
với $I_\text{enc}$ là dòng điện qua $S$ và $\mathbf{J}$ là mật độ dòng điện. Đây là @eq:bsv-ampere. Định lí Stokes ở vế trái, và cùng bước đó với ba đĩa nhỏ, cho
$$ \nabla\times\mathbf{B} = \mu_0 \mathbf{J} . $$ {#eq:ith-ampere-differential}
Ở ngoài các dây dẫn, nơi $\mathbf{J} = \mathbf{0}$, từ trường không có rôta, dù nó chạy theo các đường tròn quanh các dây. @fig:ith-wire-ampere cho thấy cả hai mặt của điều này với một dây dẫn.


::: figure fig:ith-wire-ampere {fig=f3-08-wire-ampere width=1}
(a) Một dây dẫn thẳng dài bán kính \qty{1.0}{mm} mang dòng điện \qty{10}{A}, và các đường tròn của từ trường quanh nó. Đường tròn bán kính \qty{5.0}{cm} (màu nhấn) có $B = \qty{40.0}{\mu T}$. (b) Độ lớn của trường theo khoảng cách tới trục. Nó tăng tỉ lệ với khoảng cách ở trong dây, nơi rôta bằng $\mu_0 J$, và giảm tỉ lệ nghịch với khoảng cách ở ngoài dây, nơi rôta bằng không.
:::

::: example ex:ith-wire (Trường của một dây dẫn dày)
Một dây đồng dài bán kính $a = \qty{1.0e-3}{m}$ mang dòng điện $I = \qty{10}{A}$, phân bố đều trên tiết diện của nó. Dùng $\mu_0 = \const{mu_0}$. Tìm trường tại $s_1 = \qty{0.050}{m}$ tính từ trục, và kiểm tra @eq:ith-ampere-differential ở trong dây.

*Ước lượng.* Một dòng điện gia dụng cho cỡ vài chục micrôtesla ở cách vài xentimét, gần bằng từ trường của Trái Đất.

*Bên ngoài.* Theo tính đối xứng, trường chạy theo các đường tròn quanh trục, với độ lớn $B$ chỉ phụ thuộc vào $s$. Một đường tròn bán kính $s_1$ cho $2\pi s_1 B_1 = \mu_0 I$, nên
$$ B_1 = \frac{\mu_0 I}{2\pi s_1} = \qty{4.00e-5}{T} . $$

*Bên trong.* Mật độ dòng điện là $J = I/(\pi a^2) = \qty{3.183e6}{A/m^2}$. Một đường tròn bán kính $s$ ở trong dây bao dòng điện $J\pi s^2$, nên $2\pi s B = \mu_0 J \pi s^2$ và $B = \tfrac{1}{2}\mu_0 J s$. Vậy $\mathbf{B} = \tfrac{1}{2}\mu_0 J\,(-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})$, là mâm quay của @ex:ith-turntable với $\tfrac{1}{2}\mu_0 J$ thay cho $\omega$. Rôta của nó là $\mu_0 J\,\hat{\mathbf{z}}$, với độ lớn
$$ \mu_0 J = \qty{4.000}{T/m} , $$
như @eq:ith-ampere-differential nói.

*Kiểm tra.* Tại $s = a$, hai công thức cho cùng một trường, $\mu_0 I/(2\pi a) = \qty{2.0e-3}{T}$. Về đơn vị: $(\mathrm{T\,m/A})(\mathrm{A/m^2}) = \mathrm{T/m}$.
:::

## Rôta bằng không và lưu số khác không

Ở ngoài dây, trường $\mathbf{B} = \mu_0 I\,\hat{\boldsymbol{\varphi}}/(2\pi s)$ có rôta bằng không tại mọi điểm. Thế nhưng lưu số của nó quanh mỗi vòng đi một lần quanh dây bằng $\mu_0 I$. Định lí Stokes không bị phá vỡ. Một mặt có biên là một vòng như vậy phải cắt qua dây, nơi rôta bằng $\mu_0\mathbf{J}$, và toàn bộ thông lượng của rôta đi qua tiết diện của dây. Một vòng không đi quanh dây là biên của một mặt ở ngoài dây, và lưu số của nó bằng không (@fig:ith-wire-hole).

::: figure fig:ith-wire-hole {fig=f3-08-wire-hole width=1}
Không gian quanh một dây dẫn dài, nhìn dọc theo dây. (a) Một vòng đi quanh dây không là biên của mặt nào ở ngoài dây: mỗi mặt có biên đó đều bị dây cắt qua. Lưu số của $\mathbf{B}$ quanh vòng bằng $\mu_0 I$ (màu nhấn). (b) Một vòng ở bên cạnh dây là biên của một mặt ở ngoài dây, nơi rôta bằng không, và lưu số quanh vòng bằng không. Vòng gồm hai cung tròn quanh dây, nối với nhau bởi hai đoạn xuyên tâm. Trường mạnh hơn trên cung gần dây, nhưng cung đó ngắn hơn theo cùng tỉ số, và trên các đoạn xuyên tâm, trường vuông góc với đường đi.
:::

Vậy miền ở ngoài một dây dẫn không đơn liên (@sec:ith-stokes-theorem), và từ trường ở đó có rôta bằng không nhưng không có thế. Hãy thử xây dựng một thế: đi một vòng quanh dây, cộng dồn $\mathbf{B}\cdot\mathrm{d}\mathbf{r}$, và bạn quay về điểm xuất phát với lượng dư $\mu_0 I$. Một thế đơn trị không thể làm điều đó.

## Khi nào định luật Ampère sai

Divergence của một rôta bằng không, nên @eq:ith-ampere-differential đòi hỏi $\nabla\cdot\mathbf{J} = 0$. Theo phương trình liên tục, @eq:ith-charge-continuity, điều này chỉ đúng khi mật độ điện tích không thay đổi. Bây giờ hãy nạp điện cho một tụ điện, như trong @fig:ith-node-charge (b). Một vòng quanh dây là biên của một đĩa phẳng mà dây cắt qua và của một cái túi đi qua khoảng giữa hai bản tụ. Dòng điện qua đĩa là $I$ và qua túi bằng không, nhưng lưu số quanh vòng chỉ là một số. Vậy định luật Ampère ở dạng này sai trong khi điện tích đang tích tụ. Maxwell đã sửa nó bằng một số hạng thứ hai ở vế phải, $\mu_0\varepsilon_0\,\partial\mathbf{E}/\partial t$, mà divergence của nó bù cho sự thay đổi của điện tích. Định luật đầy đủ có trong @sec:mxw-equations. Các định lí của chương này đã tìm ra chỗ sai mà không cần phép đo nào: hai mặt có cùng một biên phải có cùng một thông lượng của rôta.

::: check chk:ith-faraday-ampere
1. Trong @fig:ith-faraday-loop, tìm điện trường tại \qty{2.0}{cm} tính từ trục, và suất điện động quanh một hình vuông cạnh \qty{4.0}{cm} có tâm trên trục, trong một mặt phẳng vuông góc với trục.
2. Một trường là $\mathbf{B} = k(-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})$ trong một miền, với $k$ là một hằng số. Tìm mật độ dòng điện tạo ra nó, và cho biết dòng điện chạy theo chiều nào.
3. Chứng tỏ rằng trường $\hat{\boldsymbol{\varphi}}/s$ có rôta bằng không với $s > 0$, và tìm lưu số của nó quanh đường tròn đơn vị quanh trục $z$.
:::
