---
title: Các quan niệm sai
source: content/F3-mathematical-methods-for-physics-i/08-integral-theorems/08-ith-misconceptions.md
source_hash: "c9d8fdab"
translator: agent
reviewed_by: ""
---

Sáu quan niệm sai thường gặp dưới đây, mỗi quan niệm đi kèm bằng chứng cho thấy nó sai.

::: misconception mis:ith-shape (Thông lượng qua một mặt kín phụ thuộc vào hình dạng của mặt)
Theo định luật Gauss, thông lượng điện trường ra khỏi một mặt kín bằng điện tích bên trong chia cho $\varepsilon_0$, dù mặt có hình dạng gì (@sec:ith-gauss-law). Trong @fig:ith-misc-shapes, một điện tích \qty{1.0}{nC} bên trong một mặt cầu, một hình lập phương và một hộp dẹt cho \qty{112.9}{V.m} ra khỏi mỗi mặt. Hình dạng chỉ thay đổi cách thông lượng được chia cho các mặt.
:::

::: figure fig:ith-misc-shapes {fig=f3-08-misc-shapes width=1}
Một điện tích $q = \qty{1.0}{nC}$ (chấm) bên trong ba mặt kín, cắt qua điện tích. (a) Một mặt cầu bán kính \qty{5}{cm} quanh điện tích. (b) Một hình lập phương cạnh \qty{10}{cm}, điện tích tại $(3, 2, -1)$ cm tính từ tâm. Các mặt từ $+x$ đến $-z$ cho ra 35,3; 9,7; 25,3; 10,9; 12,6 và \qty{19.1}{V.m}. (c) Một hộp dẹt \qty{20}{cm} nhân \qty{20}{cm} nhân \qty{2}{cm} với điện tích ở tâm; mỗi mặt lớn cho ra \qty{51.4}{V.m} và mỗi mặt hẹp \qty{2.5}{V.m}. Thông lượng ra khỏi mỗi mặt kín là $q/\varepsilon_0 = \qty{112.9}{V.m}$ (màu nhấn).
:::

::: misconception mis:ith-charge-outside (Một điện tích ở ngoài một mặt kín không tạo ra trường trên mặt đó)
Điện tích đó tạo ra thông lượng bằng không ra khỏi mặt, nhưng trường trên mặt thì khác không (@sec:ith-gauss-law). Đặt một điện tích \qty{1.0}{nC} trên trục của một hình lập phương cạnh \qty{10}{cm}, cách mặt gần \qty{5}{cm}: trường tại tâm của mặt đó là \qty{3595}{V/m}. Mặt gần nhận vào \qty{18.8}{V.m}, mặt xa cho ra \qty{3.6}{V.m} và mỗi mặt bên cho ra \qty{3.8}{V.m}: sáu giá trị cộng lại bằng không (@fig:ith-charge-outside). Cũng như vậy, từ trường của Trái Đất không thêm gì vào từ thông tổng của một hộp (@exr:ith-lab-earth).
:::

::: misconception mis:ith-only-spheres (Định lí divergence chỉ đúng với các mặt cầu)
Định lí divergence của @sec:ith-gauss-theorem đúng với mỗi miền bị chặn có mặt kín trơn từng mảnh, với một trường có các đạo hàm cấp một liên tục trong miền và trên mặt của nó. @ex:ith-cube kiểm tra nó trên một hình lập phương. Bạn hay gặp mặt cầu chỉ vì trường của một điện tích điểm có cùng độ lớn trên khắp một mặt cầu quanh nó, nhờ đó tích phân rất ngắn. Hộp của @lab:ith-magnet-box không có đối xứng nào, và từ thông tổng của nó cũng bằng không.
:::

::: misconception mis:ith-flat (Định lí Stokes cần một mặt phẳng)
Định lí Stokes đúng với mỗi mặt có hai phía nhận vòng làm biên, với một trường trơn trên toàn bộ mặt (@sec:ith-stokes-theorem). Trong @ex:ith-turntable, đĩa phẳng và một cái bát trên vành có cùng thông lượng của rôta, \qty{0.4935}{m^2/s}; định lí Green chỉ là trường hợp phẳng. Một vòng dây bị uốn ra khỏi một mặt phẳng có cùng một từ thông của $\mathbf{B}$ qua mọi mặt nhận nó làm biên, và định luật Faraday dùng từ thông đó. Định lí cần hai phía, không cần phẳng: nó không đúng với một dải Möbius, nhưng đúng với một cái bát.
:::

::: misconception mis:ith-zero-somewhere (Một từ trường có divergence bằng không phải bằng không ở đâu đó)
Divergence bằng không nghĩa là không có đường sức nào bắt đầu hay kết thúc tại một điểm, không phải là trường nhỏ (@sec:ith-no-monopoles). Một trường đều có divergence bằng không và không ở đâu bằng không. Từ trường Trái Đất tại mặt đất, khoảng 22 đến \qty{67}{\mu T} trong Mô hình Từ trường Thế giới, cũng không ở đâu bằng không. Cái bằng không là từ thông ra khỏi một mặt kín: trong @lab:ith-magnet-box, mặt $-z$ nhận vào \qty{1.27}{\mu Wb}, và năm mặt kia cộng lại cho ra đúng từ thông ấy.
:::

::: misconception mis:ith-no-hole (Một trường có rôta bằng không tại mỗi điểm của một miền luôn có một thế trong miền đó)
Nếu mỗi vòng trong miền là biên của một mặt nằm trong miền thì rôta bằng không bảo đảm có thế (@sec:ith-stokes-theorem). Trong một miền có lỗ, điều đó không phải lúc nào cũng đúng. Bên ngoài một dây dẫn dài, trường $\mathbf{B} = \mu_0 I\,\hat{\boldsymbol{\varphi}}/(2\pi s)$ có rôta bằng không, và miền có một lỗ dọc theo dây (@sec:ith-faraday-ampere). Hàm $U = -\mu_0 I\varphi/(2\pi)$ cho $\mathbf{B} = -\nabla U$. Nhưng sau một vòng quanh dây, $U$ giảm $\mu_0 I$, tức \qty{1.26e-5}{T.m} với \qty{10}{A}, nên $U$ có hai giá trị tại điểm xuất phát (@fig:ith-misc-hole). Trong một hộp bên cạnh dây, không có lỗ, $U$ là một thế dùng được; @exr:ith-vortex cũng có một lỗ như thế.
:::

::: figure fig:ith-misc-hole {fig=f3-08-misc-hole width=1}
Một dây dẫn dài nhìn dọc theo chiều dài của nó, với dòng điện $I$ hướng ra khỏi trang; các đường sức là các đường tròn quanh dây. (a) Các đường đồng mức của $U = -\mu_0 I\varphi/(2\pi)$ là các tia đi ra từ dây, cứ 45° một tia, nên $U$ giảm $\mu_0 I/8$ từ một tia sang tia kế tiếp, theo chiều ngược chiều kim đồng hồ. Một vòng quanh dây (màu nhấn) cắt cả tám tia, và khi trở lại điểm đầu, $U$ đã giảm $\mu_0 I$. (b) Một vòng nằm bên cạnh dây cắt mỗi tia mà nó gặp hai lần, mỗi chiều một lần, và $U$ trở lại.
:::
