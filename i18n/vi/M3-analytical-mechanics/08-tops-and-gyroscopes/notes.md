---
title: Ghi chú
source: content/M3-analytical-mechanics/08-tops-and-gyroscopes/notes.md
source_hash: "0d88ce01"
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

## Đi tiếp về đâu

Chương này xác định vị trí của con quay bằng ba góc Euler và viết hàm Lagrange của nó. Hai góc là cyclic, nên động lượng của chúng không đổi. Khi đó độ nghiêng chuyển động trong một thế năng hiệu dụng, giữa hai điểm quay lui. Tuế sai đều có hai tốc độ, và tốc độ chậm cho quy tắc của M1 đối với con quay nhanh. Các mục sau theo dõi sự gật của trục và sự quay chậm của trục Trái Đất. Chương 9 viết cùng con quay này bằng các phương trình Hamilton, ở đó hai góc cyclic của nó biến mất ngay.

## Các sách khác

Goldstein, Poole và Safko [@goldstein2002classical] định nghĩa các góc Euler và viết vận tốc góc qua chúng. Sau đó họ giải con quay đối xứng nặng với cùng đa thức bậc ba theo $\cos\theta$. Landau và Lifshitz [@landau1976] trình bày các góc Euler và con quay nặng trong vài trang cô đọng, cùng điều kiện để con quay ngủ. Taylor [@taylor2005] xét các góc Euler, hàm Lagrange của con quay và tuế sai đều của nó ở trình độ của chương này, với các ví dụ có số liệu.
