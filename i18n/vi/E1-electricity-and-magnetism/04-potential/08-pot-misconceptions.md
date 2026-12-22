---
title: Quan niệm sai
source: content/E1-electricity-and-magnetism/04-potential/08-pot-misconceptions.md
source_hash: "44a5eeb9"
translator: agent
reviewed_by: ""
---

Có sáu ý tưởng sai về điện thế thường gặp. Mỗi ý tưởng dưới đây đi kèm với bằng chứng chống lại nó.

::: misconception mis:pot-same-as-energy (Điện thế và thế năng là một)
Thế năng $U$ thuộc về một điện tích ở một vị trí, và được đo bằng jun. Điện thế $V$ chỉ thuộc về vị trí, và được đo bằng vôn, tức là jun trên culông (@sec:pot-potential). Một proton và một electron ở cùng một điểm có cùng $V$ nhưng có thế năng trái dấu, $U = qV$. Một điểm có điện thế cao là nơi có năng lượng cao đối với một điện tích dương và năng lượng thấp đối với một điện tích âm. Đó là lí do lực điện đẩy electron về phía điện thế cao hơn.
:::

::: misconception mis:pot-zero-field (Nơi điện thế bằng không, điện trường bằng không)
Điện trường phụ thuộc vào việc $V$ thay đổi nhanh thế nào, không phụ thuộc vào giá trị của nó, $\mathbf{E} = -\nabla V$ (@sec:pot-equipotentials). @fig:pot-mis-zero cho thấy hai trường hợp. Ở chính giữa $+q$ và $-q$, điện thế bằng không, nhưng điện trường mạnh: cả hai điện tích đẩy một điện tích thử về cùng một phía. Ở chính giữa hai điện tích bằng nhau, điện trường bằng không, nhưng điện thế gấp đôi điện thế của một điện tích. Giá trị của $V$ tại một điểm còn phụ thuộc vào chỗ ta chọn làm gốc điện thế, còn điện trường thì không.
:::

::: figure fig:pot-mis-zero {fig=e1-04-mis-zero width=1}
Điện thế $V$ (màu, theo đơn vị $kq/d$) và điện trường $E_x$ dọc theo trục (nét đứt, theo đơn vị $kq/d^2$) giữa hai điện tích cách nhau một khoảng $d$, gốc tọa độ ở chính giữa. (a) Với $+q$ và $-q$, điểm giữa có $V = 0$ nhưng $E_x = 8\,kq/d^2$. (b) Với hai điện tích $+q$, điểm giữa có $E_x = 0$ nhưng $V = 4\,kq/d$. Các đường cong bị cắt ở chỗ chúng ra khỏi khung hình gần các điện tích.
:::

::: misconception mis:pot-voltage-flows (Điện áp chạy qua mạch điện)
Điện áp là hiệu điện thế giữa hai điểm, giống như hiệu độ cao giữa hai nơi. Nó không di chuyển và không bị tiêu hao. Thứ chạy là điện tích. Trong khay của @sec:pot-tray-lab, dòng điện mang điện tích từ vỏ lon này sang vỏ lon kia, và điện thế tại mỗi điểm của nước vẫn giữ nguyên trong lúc đó. Nói "điện áp giữa hai đầu bóng đèn" là đúng, còn nói "điện áp chạy qua bóng đèn" là sai.
:::

::: misconception mis:pot-equipotential-path (Một điện tích nằm trên một mặt đẳng thế sẽ chuyển động dọc theo nó)
Trên một mặt đẳng thế, lực không có thành phần nào dọc theo mặt, nên một điện tích có thể chuyển động dọc theo nó mà điện trường không thực hiện công (@sec:pot-equipotentials). Điều đó không làm nó chuyển động dọc theo mặt. Lực vuông góc với mặt đẳng thế, nên một điện tích đang đứng yên bắt đầu chuyển động cắt ngang qua mặt, về phía điện thế thấp hơn nếu nó dương. Các mặt đẳng thế không phải là đường đi; các đường sức điện cho biết hướng của lực.
:::

::: misconception mis:pot-high-voltage (Điện áp cao lúc nào cũng nguy hiểm)
Một điện thế cao cần có điện tích (@sec:pot-potential), nhưng thứ gây hại là năng lượng và dòng điện. Vòm của một máy phát Van de Graaff ở trường học, ở \qty{300}{kV}, giữ vài micrôculông và chưa tới một jun (@exr:pot-dome-spark). Một tia lửa điện từ nó gây đau, nhưng nó mang quá ít điện tích và năng lượng để gây hại cho một người khỏe mạnh. Quả bóng bay đã cọ xát của @ex:chg-balloon-data, với \qty{0.33}{µC} trên bán kính \qty{12}{cm}, ở khoảng \qty{25}{kV}. Một [ổ cắm điện lưới]{.idx key="điện lưới!nguy hiểm của"} ở vài trăm vôn có thể gây chết người, vì nó tiếp tục đẩy một dòng điện qua cơ thể chừng nào còn tiếp xúc. @fig:pot-mis-spark so sánh hai nguồn qua cùng một điện trở. Điện áp cao là nguy hiểm khi có một nguồn duy trì được dòng điện.
:::

::: figure fig:pot-mis-spark {fig=e1-04-mis-spark width=0.95}
Một tia lửa điện từ vòm của @exr:pot-dome-spark (màu) và điện lưới ở \qty{230}{V} (nét đứt). Trong mô hình này, mỗi nguồn được nối vào lúc $t = 0$ với một điện trở \qty{1.0}{k\Omega} thay cho cơ thể, và bỏ qua điện trở của tia lửa điện và của da. (a) Dòng điện. Tia lửa điện bắt đầu ở \qty{300}{A}, nhưng vòm chỉ giữ \qty{5.0}{\mu C}, nên dòng điện hết trước \qty{1}{\mu s}. Điện lưới duy trì \qty{0.23}{A}. (b) Năng lượng truyền cho cơ thể. Tia lửa điện truyền \qty{0.75}{J} của nó rồi dừng. Điện lưới truyền cùng năng lượng đó sau \qty{14}{ms} và \qty{53}{J} trong mỗi giây.
:::

::: misconception mis:pot-battery-charge (Pin tích trữ điện tích)
Con số "9 V" trên một cục pin là hiệu điện thế giữa hai cực của nó (@sec:pot-potential), và pin chứa lượng điện tích dương và âm bằng nhau, như mọi vật trung hòa điện. Nó tích trữ năng lượng hóa học, và dùng năng lượng đó để nâng mỗi culông đi qua nó lên \qty{9}{J}. Một cục pin hết điện có cùng điện tích như một cục pin mới. Thứ đã hết là các chất hóa học dùng để nâng điện tích.
:::
