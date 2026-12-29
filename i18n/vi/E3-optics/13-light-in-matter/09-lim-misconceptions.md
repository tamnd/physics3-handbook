---
title: Các quan niệm sai
source: content/E3-optics/13-light-in-matter/09-lim-misconceptions.md
source_hash: "20dba668"
translator: agent
reviewed_by: ""
---

Có sáu ý sai về ánh sáng trong vật chất khá phổ biến. Mỗi ý dưới đây đi kèm bằng chứng chống lại nó.

::: misconception mis:lim-reemit (Ánh sáng đi chậm trong thủy tinh vì các nguyên tử hấp thụ nó rồi phát lại sau đó)
Nếu các nguyên tử nhận ánh sáng vào rồi phát ra sau một độ trễ, chúng sẽ phát nó theo mọi hướng, và cửa kính sẽ làm nhòe mọi cảnh nhìn qua nó. Thủy tinh trong hầu như không hấp thụ gì trong dải nhìn thấy (@sec:lim-absorption). Độ trễ đến từ tổng của hai sóng cùng truyền với tốc độ $c$. Sóng do các electron bị rung phát ra trễ một phần tư chu kì so với sóng làm chúng rung, và tổng của chúng trễ hơn sóng trong chân không (@der:lim-sheet). Độ lớn của độ trễ tăng dần đều khi tần số tiến gần cộng hưởng (@der:lim-index-grows). Không có photon bị hấp thụ nào phải chờ ở đâu cả.
:::

::: misconception mis:lim-high-index (Thủy tinh có chiết suất cao hơn thì trải các màu rộng hơn)
Độ trải của các màu do $n_\mathrm{F} - n_\mathrm{C}$ quyết định, không phải do $n$. N-LAK33B có $n_\mathrm{d} = 1{,}755$ và $n_\mathrm{F} - n_\mathrm{C} = 0{,}0144$. N-F2 có $n_\mathrm{d} = 1{,}620$ thấp hơn, nhưng $n_\mathrm{F} - n_\mathrm{C} = 0{,}0170$ [@schott2017catalogue]. Một lăng kính mỏng bằng N-F2 trải các màu rộng hơn \qty{18}{\%} so với một lăng kính bằng N-LAK33B có cùng góc chiết quang. Với các thấu kính cùng độ tụ, sai số màu là $f/V_\mathrm{d}$ (@eq:lns-chromatic), và N-F2 có $V_\mathrm{d} = 36{,}4$ so với 52,3. Chiết suất và sự tán sắc phụ thuộc vào những đặc điểm khác nhau của các cộng hưởng: cường độ và vị trí của chúng (@sec:lim-dispersion).
:::

::: misconception mis:lim-water-sky (Nước có màu lam vì nó phản chiếu bầu trời)
Một bể bơi đáy trắng trông có màu lam dưới bầu trời xám, và một ống dài chứa nước tinh khiết được chiếu ánh sáng trắng cũng vậy [@braun1993]. Nước hấp thụ ánh sáng đỏ yếu nhưng đo được. Một quãng \qty{4}{m} cho \qty{96}{\%} ánh sáng lam ở \qty{450}{nm} đi qua, nhưng chỉ \qty{8}{\%} ánh sáng đỏ ở \qty{700}{nm} (@ex:lim-water-red của @sec:lim-absorption). Nước nặng, có các dải hấp thụ nằm xa hơn trong vùng hồng ngoại, gần như không màu. Bầu trời phản chiếu góp thêm vào màu của một hồ nước, nhưng màu lam của nước sâu và trong là màu của chính nó.
:::

::: misconception mis:lim-index-below-one (Chiết suất nhỏ hơn 1 nghĩa là tín hiệu đi nhanh hơn ánh sáng)
Tia X trong thủy tinh, sóng vô tuyến trong tầng điện li và ánh sáng tử ngoại trong natri đều gặp chiết suất nhỏ hơn 1 (@sec:lim-metals). Ở đó các đỉnh sóng đi nhanh hơn $c$. Nhưng một đỉnh sóng không mang thông tin nào. Trong plasma, chiết suất nhóm là $1/n$, lớn hơn 1, nên một xung đi chậm hơn $c$ (@der:lim-tec). Ngay cả ở nơi chiết suất nhóm nhỏ hơn 1, mặt đầu của tín hiệu vẫn đi với tốc độ $c$, vì các electron không thể đáp ứng trước khi trường tới chúng (@sec:lim-group).
:::

::: misconception mis:lim-shine (Kim loại sáng bóng vì bề mặt của nó nhẵn)
Thủy tinh và nước có thể nhẵn hơn bất kì kim loại nào, vậy mà khi tới vuông góc chúng chỉ phản xạ khoảng \qty{4}{\%} và \qty{2}{\%} (@eq:frs-normal-rt). Bạc và nhôm phản xạ gần như toàn bộ ánh sáng nhìn thấy vì các electron tự do của chúng theo kịp trường và chắn nó lại ở dưới tần số plasma (@eq:lim-free), như @sec:lim-metals chỉ ra. Trên tần số đó, kim loại trở nên trong suốt. Một màng natri là gương trong dải nhìn thấy và là cửa sổ ở \qty{200}{nm} (@tbl:lim-alkali). Độ nhẵn chỉ quyết định sự phản xạ tạo thành ảnh hay chỉ là một ánh bóng.
:::

::: misconception mis:lim-dense-scatter (Càng nhiều phân tử thì luôn tán xạ càng nhiều ánh sáng)
Thủy tinh trong chứa số phân tử trên mỗi mét khối nhiều gấp khoảng một nghìn lần không khí, vậy mà một chùm sáng bên trong nó khó nhìn thấy từ bên cạnh. Trong một vật đồng nhất, các sóng tỏa sang bên của các phân tử triệt tiêu nhau từng cặp, và chỉ các sóng hướng về phía trước cộng lại, thành chiết suất (@sec:lim-scattering). Tán xạ đến từ sự thăng giáng của số phân tử từ chỗ này sang chỗ khác. Sự thăng giáng đó lớn trong chất khí, nơi các phân tử nằm ngẫu nhiên, và nhỏ trong chất lỏng hay thủy tinh, nơi các phân tử xếp sát nhau.
:::
