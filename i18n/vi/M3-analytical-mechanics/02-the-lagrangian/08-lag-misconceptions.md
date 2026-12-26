---
title: Những quan niệm sai
source: content/M3-analytical-mechanics/02-the-lagrangian/08-lag-misconceptions.md
source_hash: "eb9e9522"
translator: agent:m1ch12
reviewed_by: ""
---

Sáu [quan niệm sai]{.idx key="quan niệm sai!về hàm Lagrange"} về hàm Lagrange khá phổ biến, kể cả ở những sinh viên đã làm được các ví dụ của chương này. Mỗi quan niệm dưới đây đi kèm bằng chứng bác bỏ nó.

::: misconception mis:lag-is-energy (Hàm Lagrange là năng lượng)
Hàm Lagrange $\mathcal{L} = K - U$ có đơn vị năng lượng, nhưng năng lượng là $K + U$. Với một quả bóng ném thẳng lên, $K + U$ giữ nguyên trong khi bay, còn $\mathcal{L}$ giảm khi bóng đi lên và tăng khi bóng rơi xuống (@chk:lag-from-dalembert). Trên vòng quay, ngay cả $K + U$ cũng thay đổi, vì động cơ sinh công, và hằng số của chuyển động là một đại lượng thứ ba (@sec:lag-turning-hoop). Dấu trừ đến từ việc chuyển $Q_j = -\partial U/\partial q_j$ sang vế trái của @eq:lag-lagrange-k.
:::

::: misconception mis:lag-from-nowhere ($\mathcal{L} = K - U$ là một quy tắc từ trên trời rơi xuống)
Quy tắc này suy ra từ các định luật Newton, qua nguyên lí d'Alembert và hai tính chất của vận tốc (@der:lag-lagrange). Trong tọa độ Descartes, phương trình Lagrange chính là định luật II Newton, từng số hạng một (@sec:lag-from-dalembert). Điều mà phép suy ra thêm vào là cùng một dạng đúng trong mọi hệ tọa độ phù hợp với các liên kết. Chương 3 tìm ra quy tắc này theo cách thứ hai, từ tích phân của $\mathcal{L}$ theo thời gian.
:::

::: misconception mis:lag-needs-potential (Phương trình Lagrange cần mọi lực đều đến từ một thế năng)
Chỉ những lực nằm trong $\mathcal{L}$ mới cần thế năng. Mọi lực hoạt động khác ở lại vế phải dưới dạng lực suy rộng $Q_j'$ (@eq:lag-nonpotential). Cú đẩy của ngón tay lên các thước đã đi vào theo cách đó (@sec:lag-worked-systems). Lực cản tăng theo tốc độ đi vào qua hàm tiêu tán $\mathcal{F}$ (@eq:lag-dissipation). Ma sát ở chốt làm tắt mode nhanh của các thước (@ex:lag-bolt-friction).
:::

::: misconception mis:lag-no-constraint-forces (Phương pháp Lagrange không cho được lực liên kết)
Phương pháp này cố ý bỏ chúng đi, khi các tọa độ phù hợp với các liên kết. Giữ lại một tọa độ mà liên kết cố định, thêm một nhân tử, và lực sẽ trở lại (@eq:lag-multiplier trong @sec:lag-multipliers). Nhân tử của cái vòng là phản lực của sợi dây (@ex:lag-hoop-lambda), còn nhân tử của một sợi dây treo là lực căng của nó (@eq:lag-tension). Dấu của nhân tử còn cho bạn biết khi nào mái vòm để hòn bi rời đi (@ex:lag-dome).
:::

::: misconception mis:lag-unique (Hàm Lagrange của một hệ là duy nhất)
Cộng đạo hàm theo thời gian của một hàm bất kì $F(q, t)$ vào $\mathcal{L}$ của @sec:lag-from-dalembert cho cùng các phương trình chuyển động (@exr:lag-total-derivative). Nhân $\mathcal{L}$ với một hằng số, hay cộng một hằng số vào $U$, cũng vậy. Một quả bóng ném lên có các hàm Lagrange $\tfrac12 m\dot z^2 - mgz$ và $\tfrac12 m\dot z^2 + mgt\dot z$, và cả hai đều cho $\ddot z = -g$. Cái duy nhất là chuyển động, chứ không phải hàm số.
:::

::: misconception mis:lag-chaos-random (Con lắc kép là ngẫu nhiên)
Các phương trình của nó không chứa chút ngẫu nhiên nào (@eq:lag-rulers trong @sec:lag-worked-systems). Cùng một điểm xuất phát luôn cho cùng một lần chạy, trên máy tính thì đến tận chữ số cuối cùng. Điều chuyển động làm là phóng đại những khác biệt nhỏ ở điểm xuất phát: một độ tăng thành ba mươi độ trong chưa đầy ba giây (@fig:lag-parting). Một điểm xuất phát thật không bao giờ được biết chính xác, nên một lần chạy dài không thể dự đoán được, dù mỗi bước của nó đều tuân theo các phương trình. Đó là hỗn loạn, và nó không phải là ngẫu nhiên. Với dao động nhỏ, cũng con lắc ấy đều đặn như một chiếc đồng hồ (@fig:lag-modes).
:::
