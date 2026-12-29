---
title: Ghi chú
source: content/M3-analytical-mechanics/08-tops-and-gyroscopes/notes.md
source_hash: "57ae0d7d"
translator: agent:m1ch12
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Euler cần một cách xác định vị trí của một vật đang quay bằng một vài con số. Cuốn sách năm 1765 của ông, *Theoria motus corporum solidorum seu rigidorum*, làm việc đó bằng các trục chính của vật [@euler1765, Chapter 15, §809]. Sách cho cung từ một phương cố định đến mỗi trục và góc phương vị của mỗi trục. Ba góc của @sec:gyr-euler-angles xuất hiện trong một bài viết cho Viện Hàn lâm Berlin, in năm 1767 [@euler1767, §1]. Một góc là phương vị của trục của vật, một góc là khoảng cách của trục đến thiên đỉnh. Góc thứ ba là phép quay của vật quanh trục ấy. Ông cũng viết độ lớn của vận tốc góc qua các tốc độ biến thiên của chúng [@euler1767, §11], điều mà @eq:gyr-omega cũng cho. Các quy ước dấu và thứ tự các phép quay của ông không phải là những thứ mà mọi sách ngày nay đều dùng, và các tác giả vẫn chọn những thứ tự khác nhau.
:::

::: note {for=history}
Lagrange xét con quay nặng có một điểm cố định trong cuốn *Méchanique analitique* [@lagrange1788, Part 2, Section VI, arts. 50 to 52]. Ông chọn con quay có hai mômen bằng nhau và khối tâm nằm trên trục, như mọi vật tròn xoay. Ông tìm ra hai động lượng bảo toàn và năng lượng của @sec:gyr-lagrangian. Nhờ chúng, chuyển động quy về một phương trình cho độ nghiêng, như ở @sec:gyr-effective. Trường hợp này vẫn mang tên ông, con quay Lagrange. Chỉ có hai trường hợp khác của vật rắn nặng có một điểm cố định được giải trọn vẹn theo cùng cách.
:::

::: note {for=history}
Newton đưa ra nguyên nhân của tuế sai các điểm phân trong Quyển III của *Principia* [@newton1687, Book III]. Trái Đất bị dẹt, và Mặt Trời cùng Mặt Trăng kéo vành vật chất quanh xích đạo của nó, như với quỹ đạo của một vệ tinh, nên vành trượt lùi. Con số của ông gần với giá trị quan sát được là 50 giây cung mỗi năm, nhưng một số phần trong lập luận của ông không đứng vững. Lí thuyết đầu tiên xuất phát từ các định luật chuyển động của một vật quay là của d'Alembert năm 1749 [@dalembert1749]. Nó cho tuế sai và sự gật của @sec:gyr-earth từ cùng một nguyên nhân.
:::

::: note {for=history}
Bradley tìm ra sự gật trong các vì sao khi ông theo đuổi tiếp phát hiện của mình về quang sai ánh sáng [@bradley1729]. Vị trí của các ngôi sao gần cực trôi qua trôi lại vài giây cung, với chu kì khớp với vòng quay của nút quỹ đạo Mặt Trăng. Ông chờ qua trọn vòng 18,6 năm ấy rồi mới công bố vào năm 1748 [@bradley1748]. Giá trị ông tìm cho biên độ dao động của độ nghiêng, khoảng chín giây cung, gần với \qty{9.205}{″} ngày nay.
:::

## Đi tiếp về đâu

Chương này xác định vị trí của con quay bằng ba góc Euler và viết hàm Lagrange của nó. Hai góc là cyclic, nên động lượng của chúng không đổi. Khi đó độ nghiêng chuyển động trong một thế năng hiệu dụng, giữa hai điểm quay lui. Tuế sai đều có hai tốc độ, và tốc độ chậm cho quy tắc của M1 đối với con quay nhanh. Mọi cách khởi động khác đều làm trục gật, với các vòng xoắn, điểm lùi hoặc đường lượn sóng, và một con quay đủ nhanh có thể ngủ thẳng đứng. Lực kéo của Mặt Trời và Mặt Trăng lên chỗ phình của Trái Đất cũng biến trục của nó thành một con quay chậm, với tuế sai \qty{50}{″/yr} và sự gật 18,6 năm, cả hai đều thấy được trong số liệu của IERS. Một con quay hồi chuyển đồ chơi kiểm tra quy tắc ấy tại nhà. Chương 9 viết cùng con quay này bằng các phương trình Hamilton, ở đó hai góc cyclic của nó biến mất ngay.

## Các sách khác

Goldstein, Poole và Safko [@goldstein2002classical] định nghĩa các góc Euler và viết vận tốc góc qua chúng. Sau đó họ giải con quay đối xứng nặng với cùng đa thức bậc ba theo $\cos\theta$. Landau và Lifshitz [@landau1976] trình bày các góc Euler và con quay nặng trong vài trang cô đọng, cùng điều kiện để con quay ngủ. Taylor [@taylor2005] xét các góc Euler, hàm Lagrange của con quay và tuế sai đều của nó ở trình độ của chương này, với các ví dụ có số liệu. Klein và Sommerfeld [@klein1897] viết bộ sách kinh điển dài về lí thuyết con quay, gồm bốn phần từ 1897 đến 1910, với các đường đi của trục, con quay ngủ và tuế sai của Trái Đất. Bộ Quy ước IERS [@petit2010, Chapter 5] cho mô hình đầy đủ của tuế sai và sự gật của trục Trái Đất, với mọi số hạng trong chuỗi của nó.
