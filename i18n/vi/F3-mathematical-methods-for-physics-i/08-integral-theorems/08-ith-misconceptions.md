---
title: Các quan niệm sai
source: content/F3-mathematical-methods-for-physics-i/08-integral-theorems/08-ith-misconceptions.md
source_hash: "3ddb3784"
translator: agent
reviewed_by: ""
---

Sáu ý nghĩ sai về các định lí tích phân là phổ biến, cả ở những học sinh biết dùng chúng. Mỗi ý dưới đây đi kèm bằng chứng chống lại nó.

::: misconception mis:ith-shape (Thông lượng qua một mặt kín phụ thuộc vào hình dạng của mặt)
Theo định luật Gauss, thông lượng điện trường ra khỏi một mặt kín bằng điện tích bên trong chia cho $\varepsilon_0$, dù mặt có hình dạng gì (@sec:ith-gauss-law). Trong @fig:ith-misc-shapes, một điện tích \qty{1.0}{nC} nằm bên trong một mặt cầu, một hình lập phương và một hộp dẹt, và thông lượng ra khỏi mỗi mặt là \qty{112.9}{V.m}. Hình dạng chỉ thay đổi cách thông lượng được chia ra. Các mặt của hình lập phương mang từ 9,7 đến \qty{35.3}{V.m}, và hai mặt lớn của hộp dẹt mang 91 phần trăm của tổng.
:::

::: figure fig:ith-misc-shapes {fig=f3-08-misc-shapes width=1}
Một điện tích $q = \qty{1.0}{nC}$ (chấm) bên trong ba mặt kín, cắt qua điện tích. (a) Một mặt cầu bán kính \qty{5}{cm} quanh điện tích. (b) Một hình lập phương cạnh \qty{10}{cm} với điện tích tại $(3, 2, -1)$ cm tính từ tâm của nó. Các mặt từ $+x$ đến $-z$ của nó cho ra 35,3; 9,7; 25,3; 10,9; 12,6 và \qty{19.1}{V.m}. (c) Một hộp dẹt \qty{20}{cm} nhân \qty{20}{cm} nhân \qty{2}{cm} với điện tích ở tâm; mỗi mặt lớn cho ra \qty{51.4}{V.m} và mỗi mặt hẹp \qty{2.5}{V.m}. Thông lượng ra khỏi mỗi mặt kín là $q/\varepsilon_0 = \qty{112.9}{V.m}$ (màu nhấn).
:::

::: misconception mis:ith-charge-outside (Một điện tích ở ngoài một mặt kín không tạo ra trường trên mặt đó)
Một điện tích ở ngoài tạo ra thông lượng bằng không ra khỏi mặt, không phải trường bằng không trên mặt (@sec:ith-gauss-law). Đặt một điện tích \qty{1.0}{nC} trên trục của một hình lập phương cạnh \qty{10}{cm}, cách mặt gần \qty{5}{cm}. Trường bằng \qty{3595}{V/m} tại tâm của mặt gần và \qty{399}{V/m} tại tâm của mặt xa. Mặt gần nhận vào \qty{18.8}{V.m}, mặt xa cho ra \qty{3.6}{V.m} và mỗi mặt bên cho ra \qty{3.8}{V.m}: sáu giá trị cộng lại bằng không, như các hình nón của @fig:ith-charge-outside cho thấy. Cũng như vậy, từ trường của Trái Đất đi qua mỗi mặt của một hộp, nhưng không thêm gì vào từ thông tổng của hộp (@exr:ith-lab-earth).
:::

::: misconception mis:ith-only-spheres (Định lí divergence chỉ đúng với các mặt cầu)
Định lí của @sec:ith-gauss-theorem được xây dựng từ các hộp nhỏ, và nó đúng với mỗi miền bị chặn có mặt kín trơn từng mảnh, với một trường có các đạo hàm cấp một liên tục trong miền và trên mặt của nó. @ex:ith-cube kiểm tra nó trên một hình lập phương, với $5/2$ cả từ sáu mặt lẫn từ divergence, và @ex:ith-can-volume dùng nó cho một cái lon. Các mặt cầu hay gặp trong các ví dụ vì trường của một điện tích điểm có cùng một độ lớn trên một mặt cầu quanh nó, nên thông lượng bằng độ lớn đó nhân với diện tích. Đó là một lối tắt nhờ đối xứng, không phải một giới hạn của định lí. Hộp các tông của @lab:ith-magnet-box không có đối xứng nào, và từ thông tổng của nó cũng bằng không.
:::

::: misconception mis:ith-flat (Định lí Stokes cần một mặt phẳng)
Định lí Stokes đúng với mỗi mặt có hai phía nhận vòng làm biên, với một trường trơn trên toàn bộ mặt (@sec:ith-stokes-theorem). Trong @ex:ith-turntable, thông lượng của rôta qua đĩa phẳng và qua một cái bát trên vành là như nhau, \qty{0.4935}{m^2/s}. Trong @fig:ith-bowl-disc, cái bát giãn ra thành một chiếc tất dài với cùng thông lượng. Định lí Green chỉ là trường hợp phẳng. Một vòng dây bị uốn ra khỏi một mặt phẳng có cùng một từ thông của $\mathbf{B}$ qua mọi mặt nhận dây làm biên, và định luật Faraday dùng từ thông đó. Định lí cần hai phía, không cần phẳng: nó không đúng với một dải Möbius, nhưng đúng với một cái bát.
:::

::: misconception mis:ith-zero-somewhere (Một từ trường có divergence bằng không phải bằng không ở đâu đó)
Divergence bằng không nghĩa là không có đường sức nào bắt đầu hay kết thúc tại một điểm, không phải là trường nhỏ (@sec:ith-no-monopoles). Một trường đều có divergence bằng không và không ở đâu bằng không. Độ lớn của từ trường Trái Đất tại mặt đất đi từ khoảng 22 đến \qty{67}{\mu T} trong Mô hình Từ trường Thế giới (@sec:ith-no-monopoles), không ở đâu bằng không, vậy mà divergence của nó bằng không tại mỗi điểm. Trong @lab:ith-magnet-box, mặt $-z$ nhận vào \qty{1.27}{\mu Wb}. Cái bằng không là tổng trên một mặt kín: từ thông rời khỏi miền bằng từ thông đi vào miền.
:::

::: misconception mis:ith-no-hole (Một trường có rôta bằng không tại mỗi điểm của một miền luôn có một thế trong miền đó)
Rôta bằng không là đủ để có một thế trong một miền mà mỗi vòng là biên của một mặt nằm trong miền (@sec:ith-stokes-theorem); trong một miền có lỗ thủng thì có thể không. Bên ngoài một dây dẫn dài, trường $\mathbf{B} = \mu_0 I\,\hat{\boldsymbol{\varphi}}/(2\pi s)$ có rôta bằng không, nhưng miền có một lỗ thủng dọc theo dây (@sec:ith-faraday-ampere). Hãy thử $U = -\mu_0 I\varphi/(2\pi)$, hàm này cho $\mathbf{B} = -\nabla U$. Sau một vòng quanh dây, $U$ giảm $\mu_0 I$, tức \qty{1.26e-5}{T.m} với dòng điện \qty{10}{A}, nên nó có hai giá trị tại điểm bạn xuất phát (@fig:ith-misc-hole). Trong một miền không có lỗ thủng, như một hộp bên cạnh dây, $U$ là một thế tốt. Trường của @exr:ith-vortex có cùng lỗ thủng đó tại gốc.
:::

::: figure fig:ith-misc-hole {fig=f3-08-misc-hole width=1}
Trường của một dây dẫn dài, nhìn dọc theo dây, với dòng điện $I$ hướng ra khỏi trang; các đường sức là các đường tròn quanh dây. (a) Các đường đồng mức của $U = -\mu_0 I\varphi/(2\pi)$ là các tia đi ra từ dây, vẽ cứ 45° một tia, sao cho $U$ giảm $\mu_0 I/8$ từ một tia sang tia kế tiếp, theo chiều ngược chiều kim đồng hồ. Một vòng quanh dây (màu nhấn) cắt cả tám tia, và khi trở lại điểm đầu, $U$ đã giảm $\mu_0 I$. (b) Một vòng nằm bên cạnh dây cắt mỗi tia mà nó gặp hai lần, mỗi chiều một lần, và $U$ trở lại giá trị của nó.
:::
