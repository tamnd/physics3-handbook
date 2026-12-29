---
title: Vật rắn
source: content/M3-analytical-mechanics/07-rigid-bodies/index.md
source_hash: "761eb476"
translator: agent:m1ch12
reviewed_by: ""
---

::: figure fig:rgd-opening {fig=m3-07-opening width=1}
(a) Chiếc điện thoại và ba trục đi qua tâm của nó: trục 1 dọc cạnh dài, trục 2 dọc cạnh ngắn, trục 3 xuyên qua màn hình. (b) Ba thành phần của vận tốc góc sau khi tung máy quay quanh trục 2 với \qty{10}{rad/s}. Độ lắc quanh hai trục kia là một phần trăm. Sự quay quanh trục 2 cứ lật đi lật lại, dù không có gì đẩy chiếc điện thoại khi nó bay.
:::

Hãy cầm điện thoại phía trên giường và tung nó lên sao cho nó quay quanh cạnh dài. Máy quay êm quanh cạnh ấy và rơi xuống đúng như lúc rời tay. Cho nó quay quanh trục xuyên qua màn hình, như một cái đĩa xoay trên bàn, nó cũng làm như vậy. Bây giờ hãy cho nó quay quanh cạnh ngắn, lộn đầu qua đuôi. Dù bạn tung cẩn thận đến đâu, trong lúc quay nó vẫn lật nửa vòng quanh cạnh dài và rơi xuống với màn hình úp ngược lại. Cây vợt tennis cũng thế khi bạn tung nó quay quanh trục nằm trong mặt lưới, vuông góc với cán.

Khi chiếc điện thoại bay, không có gì đẩy nó ngoài trọng lực. Trọng lực đặt vào khối tâm nên không gây mômen lực nào quanh điểm ấy. Vì vậy mômen động lượng của máy giữ nguyên. Thế nhưng trong @fig:rgd-opening (b), sự quay quanh trục 2 đổi dấu sau mỗi \qty{1.61}{s}. Xen giữa là những đợt quay ngắn quanh hai trục kia. Làm sao sự quay có thể lật ngược trong khi mômen động lượng đứng yên? Vật xoay bên dưới nó. Để hiểu vì sao, ta cần mối liên hệ giữa mômen động lượng và sự quay của một vật không đối xứng.

M1 đã chỉ ra rằng mômen động lượng của một vật đang quay không nhất thiết nằm dọc theo trục quay (@sec:l-not-parallel-to-omega). F4 viết mối liên hệ ấy dưới dạng một tenxơ và tìm các trục chính của nó (@sec:tns-inertia). Chương này đưa vật rắn vào cơ học của tập sách. Chương mô tả sự quay của vật bằng một vectơ duy nhất, vận tốc góc. Chương rút ra tenxơ quán tính từ động năng, đúng thứ mà các phương trình Lagrange cần. Sau đó chương tìm các phương trình chuyển động Euler và chỉ ra rằng sự quay quanh trục giữa không thể kéo dài.

Chương dùng sáu bậc tự do của vật rắn (@sec:cns-degrees-of-freedom). Từ M1, chương dùng mômen quán tính và các định lí về trục (@sec:moment-of-inertia, @sec:axis-theorems). Chương cũng dùng các hệ quy chiếu quay của M1 (@sec:rotating-frames) và giá trị riêng của ma trận đối xứng (@sec:eig-symmetric).

## Mục tiêu

Sau chương này bạn có thể:

- mô tả chuyển động của vật rắn bằng vận tốc góc, và tìm vận tốc của từng điểm từ $\mathbf{v} = \mathbf{v}_C + \boldsymbol\omega\times(\mathbf{r} - \mathbf{r}_C)$;
- viết tenxơ quán tính của một vật từ động năng của nó, và thấy vì sao $\mathbf{L}$ và $\boldsymbol\omega$ chỉ theo hai hướng khác nhau;
- tìm các trục chính và mômen chính của một vật, kể cả quanh một điểm không phải khối tâm;
- tách động năng của vật thành $\tfrac12Mv_\mathrm{cm}^2 + \tfrac12\boldsymbol\omega\cdot\mathsf{I}\boldsymbol\omega$, và vẽ các đường mà $\mathbf{L}$ có thể đi trong vật;
- rút ra các phương trình Euler, và chứng minh rằng sự quay quanh trục giữa không bền;
- mô tả con quay đối xứng tự do và sự lắc tự do của Trái Đất;
- tung một chiếc điện thoại, ghi sự quay của nó bằng con quay hồi chuyển trong máy, và so các lần lật với các phương trình Euler.

## Bạn đã sẵn sàng chưa?

Chương này dùng tích có hướng, mômen quán tính và giá trị riêng của ma trận đối xứng. Hãy thử trả lời các câu hỏi. Nếu sai, hãy đọc lại @sec:moment-of-inertia, @sec:axis-theorems, @sec:tns-inertia hoặc @sec:eig-symmetric.

::: check chk:rgd-ready
1. Tìm $\boldsymbol\omega\times\mathbf{r}$ với $\boldsymbol\omega = (0, 0, 3)$ và $\mathbf{r} = (2, 1, 5)$. Thành phần nào của $\mathbf{r}$ không đóng góp?
2. Một thanh đồng chất khối lượng $m$, chiều dài $l$ quay quanh trục đi qua tâm và vuông góc với thanh. Cho biết mômen quán tính của nó, rồi mômen quanh trục song song đi qua một đầu thanh.
3. Một đĩa khối lượng $M$, bán kính $R$ có $I = \tfrac12MR^2$ quanh trục của nó. Dùng định lí trục vuông góc để tìm mômen quanh một đường kính.
4. Tìm các giá trị riêng và vectơ riêng của ma trận có các hàng $(5, 2)$ và $(2, 2)$. Kiểm tra rằng các vectơ riêng vuông góc với nhau.
5. Một bánh xe khối lượng $M$, bán kính $R$, có $I_\mathrm{cm} = \tfrac12MR^2$, lăn không trượt với tốc độ $v$. Cho biết động năng của nó.
:::

## Dự đoán

::: figure fig:rgd-predict {fig=m3-07-predict width=0.78}
Một cuốn sách bìa cứng được giữ kín bằng dây chun. Ba trục đi qua tâm của nó chạy dọc gáy sách, ngang qua bìa và xuyên qua các trang. Lần lượt bạn truyền cho nó cùng một mômen động lượng quanh mỗi trục.
:::

Trước khi đọc tiếp, hãy nhìn @fig:rgd-predict. Cuốn sách là một khối hộp giống chiếc điện thoại nhưng dày hơn, và ba mômen quán tính của nó khác nhau nhiều. Tung nó ba lần với cùng một mômen động lượng, mỗi lần quanh một trục. Lần quay nào mang nhiều động năng nhất, và lần nào ít nhất? Lần quay có nhiều năng lượng nhất có phải cũng là lần quay nhanh nhất không? Hãy ghi lại dự đoán và lí do. @sec:rgd-kinetic-energy sẽ trả lời câu hỏi này.
