---
title: Đối xứng và bảo toàn
source: content/M3-analytical-mechanics/04-symmetry-and-conservation/index.md
source_hash: "9ea6243f"
translator: agent:m1ch12
reviewed_by: ""
---

::: figure fig:noe-opening {fig=m3-04-opening width=1}
Một viên bi trượt trong cái bát tròn bán kính \qty{0.15}{m}, tính bằng máy. (a) Nhìn từ trên xuống, đường đi của nó là một hình hoa thị giữa hai đường tròn. Nó chạy vòng nhanh ở đường tròn trong và chậm ở đường tròn ngoài. (b) Nhìn từ bên cạnh, nó đung đưa giữa nửa chiều cao và một điểm gần đáy.
:::

Cho một viên bi chạy vòng bên trong cái bát đựng xa lát, thấp hơn miệng bát một chút. Nó không ở yên một độ cao. Nó trượt xuống, leo lên lại, rồi lại trượt xuống, và nhìn từ trên xuống đường đi của nó là một hình hoa thị (@fig:noe-opening). Hãy để ý tốc độ chạy vòng của nó. Gần đáy nó chạy vòng nhanh, còn ở trên gần miệng bát nó chạy vòng chậm. Thế mà không có gì đẩy nó dọc theo miệng bát: bát đẩy nó thẳng ra khỏi mặt bát, và trọng lực kéo nó xuống.

M1 đã có tên cho cái giữ nguyên: mômen động lượng đối với trục của bát (@sec:conservation-of-angular-momentum). Gần trục, cùng một mômen động lượng cần tốc độ lớn hơn. M1 rút ra điều này từ các mômen lực, vốn bằng không đối với trục. Chương này rút ra nó theo một cách khác. Cái bát trông như cũ sau mọi phép quay quanh trục của nó, và sự giống nhau đó là lí do mômen động lượng giữ nguyên.

Quy tắc này là chung. Khi hàm Lagrange không đổi dưới một phép dời mọi vị trí, động lượng toàn phần được bảo toàn. Khi nó không đổi dưới một phép quay, mômen động lượng được bảo toàn. Khi nó không đổi theo thời gian, một đại lượng gần với năng lượng được bảo toàn. Emmy Noether gộp các điều này thành một định lí vào năm 1918, và các mục sau phát biểu nó.

Chương bắt đầu với trường hợp đơn giản nhất, một tọa độ không có mặt trong hàm Lagrange. Động lượng suy rộng của nó giữ không đổi, như Chương 2 đã thấy ở hai ví dụ. Sau đó chương xét các phép dời và phép quay cả hệ, và sự giống nhau của thời gian, vốn giữ một đại lượng gọi là hàm năng lượng. Trên một cái vòng do động cơ làm quay, đại lượng đó được giữ còn năng lượng thì không.

Chương dùng phương trình Lagrange của Chương 2 (@eq:lag-euler-lagrange) và hạt cườm trên vòng quay (@sec:lag-turning-hoop). Nó cũng dùng định luật bảo toàn động lượng và mômen động lượng của M1 (@sec:conservation-of-momentum, @sec:conservation-of-angular-momentum) và các giản đồ năng lượng của M1, Chương 6 (@sec:energy-diagrams).

## Mục tiêu

Sau chương này bạn có thể:

- tìm các tọa độ cyclic của một hàm Lagrange, và các động lượng suy rộng bảo toàn đi kèm;
- rút ra định luật bảo toàn động lượng từ sự giống nhau của không gian ở mọi chỗ, và của mômen động lượng từ sự giống nhau của nó theo mọi hướng;
- rút ra hàm năng lượng bảo toàn từ sự giống nhau của thời gian, và nói khi nào nó khác năng lượng;
- phát biểu và dùng định lí Noether cho một đối xứng liên tục, với một hàm Lagrange đổi một đạo hàm toàn phần;
- gặp một đối xứng không phải là một chuyển động của không gian, ở dao động tử kéo như nhau theo mọi hướng;
- đo các vị trí cân bằng của một hạt cườm trên vòng quay, và chỗ rẽ nhánh tại $\Omega^2 = g/R$.

## Bạn đã sẵn sàng chưa?

Chương này dùng phương trình Lagrange, mômen động lượng của một hạt, khối tâm và giản đồ năng lượng. Hãy thử các câu hỏi. Nếu trả lời sai, hãy đọc lại @sec:lag-recipe, @sec:conservation-of-angular-momentum, @sec:centre-of-mass hoặc @sec:energy-diagrams.

::: check chk:noe-ready
1. Viết hàm Lagrange của một hạt tự do theo tọa độ cực $r$ và $\phi$ của một mặt phẳng, và tìm $\partial\mathcal{L}/\partial\dot\phi$.
2. Một đĩa trượt \qty{0.10}{kg} chạy với tốc độ \qty{2.0}{m/s} trên một đường thẳng đi cách một điểm \qty{0.50}{m}. Tìm mômen động lượng của nó đối với điểm đó.
3. Hai xe \qty{1.0}{kg} và \qty{3.0}{kg} lăn trên một đường ray nằm ngang với vận tốc \qty{2.0}{m/s} và \qty{-1.0}{m/s}. Tìm động lượng toàn phần và tốc độ khối tâm của chúng.
4. Với $\mathcal{L} = \tfrac12 m\dot x^2 - mgx\sin\alpha$, tìm phương trình Lagrange. Vế phải cho lực nào?
5. Một vận động viên trượt băng quay 2 vòng mỗi giây với hai tay dang ra rồi thu tay lại. Mômen quán tính của cô giảm còn một phần ba. Cô quay nhanh bao nhiêu, và động năng thêm vào từ đâu ra?
:::

## Dự đoán

::: figure fig:noe-predict {fig=m3-04-predict width=0.6}
Một viên bi trong cái bát tròn, nhìn từ bên cạnh. Nó chạy vòng theo phương ngang ở nửa chiều cao của bát, hướng ra khỏi trang giấy, với tốc độ \qty{0.60}{m/s}. Đường nét đứt là một độ cao thấp hơn mà nó có thể tới.
:::

Trước khi đọc tiếp, hãy nhìn @fig:noe-predict. Viên bi bắt đầu ở nửa chiều cao và chạy vòng theo phương ngang, quá chậm để giữ được độ cao đó. Nó trượt xuống. Khi ở thấp hơn, gần trục hơn, nó chạy vòng nhanh hơn, chậm hơn hay cùng tốc độ? Câu trả lời có đổi không nếu thay cái bát bằng một mặt nón? Hãy viết ra dự đoán của bạn kèm một lí do. @sec:noe-cyclic trả lời câu hỏi này.
