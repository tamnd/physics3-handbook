---
title: Những quan niệm sai
source: content/M3-analytical-mechanics/08-tops-and-gyroscopes/08-gyr-misconceptions.md
source_hash: "3fa7ecbf"
translator: agent:m1ch12
reviewed_by: ""
---

Năm [quan niệm sai]{.idx key="quan niệm sai!về con quay"} về con quay và con quay hồi chuyển khá phổ biến, kể cả ở những sinh viên đã làm được các ví dụ của chương này. Mỗi quan niệm dưới đây đi kèm bằng chứng bác bỏ nó.

::: misconception mis:gyr-spin-holds (Sự tự quay giữ cho con quay đứng)
Sự tự quay không đẩy gì lên cả. Mặt bàn giữ con quay, bằng một lực tại mũi có giá trị trung bình là $mg$, và trọng lực vẫn cho mômen lực $mgl\sin\theta$ quanh mũi (@eq:gyr-torque). Điều sự tự quay làm là chuyển tác dụng của mômen lực ấy sang một bên. Mômen lực nằm dọc theo đường nút, nên nó làm thay đổi hướng của $\mathbf{L}$ quanh phương thẳng đứng chứ không làm thay đổi độ nghiêng (@sec:gyr-lagrangian). Lúc đầu trục quả có rơi một chút: con quay của @ex:gyr-let-go chúc $8{,}1^\circ$ ở 20 vòng mỗi giây và $0{,}24^\circ$ ở 100 vòng mỗi giây trước khi quay lui. Tự quay nhanh hơn làm độ chúc nhỏ hơn, như $1/\omega_3^2$, nhưng không bao giờ bằng không.
:::

::: misconception mis:gyr-same-rate (Con quay tuế sai với cùng một tốc độ ở mọi tốc độ tự quay)
Tốc độ chậm $mgl/(I_3\omega_3)$ giảm khi sự tự quay tăng, nên con quay chậm dần sẽ đi vòng ngày càng nhanh. Con quay hồi chuyển đồ chơi của @fig:gyr-lab-run đi một vòng trong \qty{3.55}{s} ở đầu lần chạy và trong \qty{1.19}{s} ở cuối, khi tốc độ tự quay giảm từ 80 xuống 25 vòng mỗi giây. Tốc độ không phụ thuộc vào độ nghiêng, ở bậc nhất, nhưng có phụ thuộc vào sự tự quay (@eq:gyr-fast-top, @sec:gyr-precession). Con quay cũng có thể tuế sai đều với một tốc độ thứ hai, nhanh, tăng theo sự tự quay (@fig:gyr-rates).
:::

::: misconception mis:gyr-cancels-gravity (Con quay hồi chuyển triệt tiêu trọng lực)
Con quay hồi chuyển đang quay nặng bằng con quay hồi chuyển đứng yên. Tháp đẩy nó lên với lực $mg$ bất kể tốc độ tự quay, vì khối tâm của nó không rơi. Không có gì trong các phương trình của @sec:gyr-lagrangian làm thay đổi $m$ hay $g$; sự tự quay chỉ đi vào qua $p_\psi$. Con quay hồi chuyển đặt trên cân cho đủ trọng lượng của nó, dù có quay hay không. Cái thiếu đi là sự rơi, và chuyển động vòng quanh tháp thế chỗ nó. Đường tròn đều của khối tâm cần một lực ngang nhỏ tại mũi, $m\Omega^2 l$, quá nhỏ để thấy được ở một đồ chơi.
:::

::: misconception mis:gyr-friction-nod (Chương động sinh ra do ma sát)
Sự gật đến từ cách khởi động. Con quay thả không vận tốc đầu có $\dot\phi = 0$, không phải tốc độ đều, nên nó phải gật (@sec:gyr-nutation). Con quay hoàn toàn không có ma sát gật mãi mãi, giữa các điểm quay lui của @fig:gyr-potential. Ma sát làm điều ngược lại. Nó làm tắt sự gật trong vài giây, để chỉ còn lại tuế sai đều. Con quay được khởi động với đúng tốc độ đều thì không gật chút nào.
:::

::: misconception mis:gyr-seasons (Tuế sai làm thay đổi độ nghiêng của trục)
Tuế sai làm trục quay quanh cực hoàng đạo với độ nghiêng cố định khoảng $23{,}4^\circ$ (@sec:gyr-earth). Nó không làm thay đổi độ nghiêng, thứ quyết định các mùa. Sự gật 18,6 năm có làm thay đổi độ nghiêng, nhưng chỉ \qty{9.2}{″} về mỗi phía. Điều tuế sai thực sự làm thay đổi là thời điểm trong năm khi Trái Đất gần Mặt Trời nhất. Ngày nay thời điểm ấy rơi vào đầu tháng Một, giữa mùa đông ở bán cầu bắc. Trục quay, và trục lớn của quỹ đạo quay chậm theo chiều ngược lại, nên khoảng 11 000 năm nữa điểm gần nhất sẽ rơi vào mùa hè ở bán cầu bắc. Bản thân độ nghiêng dao động giữa khoảng $22{,}1^\circ$ và $24{,}5^\circ$ trong 41 000 năm, vì một lí do khác: lực hút của các hành tinh lên quỹ đạo Trái Đất.
:::
