---
title: Tóm tắt
source: content/M3-analytical-mechanics/01-constraints/summary.md
source_hash: "b254b3e7"
translator: agent:m1ch12
reviewed_by: ""
---

- Một liên kết giới hạn các vị trí hay các vận tốc của một hệ. Lực của nó không được cho trước: nó là bất kì lực nào duy trì liên kết, và các định luật Newton phải tìm nó cùng với chuyển động.
- Số bậc tự do là số tọa độ còn lại được tự do thay đổi. Với $N$ hạt và $k$ phương trình liên kết độc lập, $n = 3N - k$, hay $2N - k$ trong một mặt phẳng. Một vật rắn có sáu, và một vật rắn có các điểm nằm trên một đường thẳng có năm.
- Tọa độ suy rộng là $n$ con số bất kì $q_1, \ldots, q_n$ xác định vị trí của mọi hạt. Khi đó các liên kết thỏa mãn với mọi giá trị của các $q_j$, và phản lực liên kết biến mất khỏi cách mô tả.
- Không gian cấu hình là tập hợp mọi vị trí của một hệ, mỗi vị trí ứng với một điểm. Với một hạt cườm trên vòng, nó là một đường tròn. Với một con lắc kép, nó là một mặt xuyến, một hình vuông có các cạnh đối diện được dán lại.
- Động năng theo tọa độ suy rộng là một tổng các tích của các tốc độ biến thiên của chúng. Các hệ số của nó có thể phụ thuộc vào các tọa độ, như trong số hạng chứa $\cos(\theta_1 - \theta_2)$ của con lắc kép.
- Với một hạt cườm trên vòng, các định luật Newton cần lực của vòng và hai phương trình. Một tọa độ và sự không đổi của $K + U$ cho chuyển động trong một dòng. Lực đến sau, từ phương trình theo bán kính: $F_\mathrm{N} = mg(2 + 3\cos\theta)$ với hạt cườm được thả ở đỉnh.
- Một liên kết holonom là một phương trình giữa các vị trí, và có thể cả thời gian. Mỗi liên kết độc lập loại bỏ một tọa độ. Một liên kết chuyển động, như một cái vòng do động cơ quay, có thể sinh công, và khi đó $K + U$ không phải là hằng số.
- Một liên kết là bất đẳng thức có thể buông ra. Một khối trên một mái vòm trơn rời khỏi nó ở chỗ $\cos\phi = 2/3$, với $\phi$ là góc tính từ đỉnh, ở hai phần ba bán kính trên tâm.
- Lăn không trượt trên một đường thẳng là holonom, $x = R\phi$. Lăn trên một mặt phẳng là một liên kết đối với vận tốc mà không phương trình nào giữa các tọa độ thay thế được: một liên kết không holonom. Số vòng quay của một đồng xu phụ thuộc vào đường đi của nó, không phụ thuộc vào hai đầu đường, và một chiếc ô tô có thể dời sang ngang bằng một chuỗi bước không bao giờ trượt ngang.
- Một dịch chuyển ảo là một thay đổi của các vị trí mà các liên kết cho phép khi thời gian được giữ cố định. Trên một liên kết chuyển động, nó khác với dịch chuyển thực trong một thời gian $\mathrm{d}t$.
- Một liên kết lí tưởng là liên kết có lực không sinh công ảo: một mặt nhẵn, một thanh cứng, một sợi dây vắt qua một ròng rọc nhẵn, một bánh xe lăn không trượt. Một liên kết lí tưởng chuyển động vẫn có thể sinh công thực.
- Nguyên lí công ảo: một hệ đứng yên sẽ vẫn đứng yên khi các lực hoạt động không sinh công ảo với mọi dịch chuyển ảo. Nó cho lực kéo $mg/n$ lên một palăng $n$ nhánh dây và định luật đòn bẩy, không có phản lực liên kết nào trong phép tính.
- Lực suy rộng $Q_j$ là công ảo trên một đơn vị thay đổi của $q_j$. Một hệ cân bằng khi mọi $Q_j$ đều bằng không, và $Q_j = -\partial U/\partial q_j$ khi các lực hoạt động suy ra từ một thế năng.
- Nguyên lí d'Alembert thêm lực quán tính $-m_i\ddot{\mathbf{r}}_i$ vào các lực hoạt động, và đòi hỏi công ảo của chúng bằng không. Với một hạt cườm trên một vòng dây quay với tốc độ góc $\Omega$, nó cho $\ddot\theta = (\Omega^2\cos\theta - g/R)\sin\theta$. Trên $\Omega_\mathrm{c} = \sqrt{g/R}$, điểm thấp nhất không bền, và hạt cườm nằm yên ở bên này hay bên kia.
- Ma sát làm cho lực kéo nâng một vật qua một palăng lớn hơn lực kéo hạ nó xuống. Trung bình của hai lực gần bằng $mg/n$, và khoảng cách giữa chúng đo ma sát trong các ròng rọc.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $n$ | số bậc tự do | @sec:cns-degrees-of-freedom |
| $k$ | số phương trình liên kết độc lập | @sec:cns-degrees-of-freedom |
| $q_j$ | một tọa độ suy rộng | @sec:cns-generalized-coordinates |
| $\psi$ | hướng của một đồng xu hay một chiếc ô tô | @sec:cns-rolling |
| $\delta\mathbf{r}_i$ | một dịch chuyển ảo của hạt $i$ | @sec:cns-virtual-displacement |
| $\mathbf{F}_i^{(\mathrm{a})}$ | lực hoạt động lên hạt $i$ | @sec:cns-virtual-displacement |
| $\mathbf{F}_i^{(\mathrm{c})}$ | phản lực liên kết lên hạt $i$ | @sec:cns-virtual-displacement |
| $\delta W$ | công ảo của các lực hoạt động | @sec:cns-virtual-work |
| $Q_j$ | lực suy rộng của tọa độ $q_j$ | @sec:cns-virtual-work |
