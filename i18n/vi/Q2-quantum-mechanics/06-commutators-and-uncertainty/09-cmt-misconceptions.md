---
title: Quan niệm sai
source: content/Q2-quantum-mechanics/06-commutators-and-uncertainty/09-cmt-misconceptions.md
source_hash: "38d4b434"
translator: agent
reviewed_by: ""
---

Trong những bài nói chuyện về cuộc đời, không câu nào của vật lí được trích nhiều như hệ thức bất định. Phần lớn những lần trích ấy đều sai. Dưới đây là bảy câu, mỗi câu kèm theo chỗ trong chương này sửa lại nó.

::: misconception mis:cmt-kick (Hệ thức nói rằng phép đo nào cũng hích vào hạt)
Đúng là phép đo làm thay đổi trạng thái. Nhưng chứng minh trong @sec:cmt-robertson không có phép đo nào. Nó so sánh hai độ tản của cùng một trạng thái. Bạn tìm $\Delta x$ bằng một nửa số bản sao và $\Delta p$ bằng nửa kia, và không bản nào bị đo hai lần. Thế mà tích vẫn tuân theo giới hạn. Độ tản đã có sẵn trước khi dụng cụ đầu tiên được bật lên.
:::

::: misconception mis:cmt-one-error ($\Delta x$ là sai số của một lần đo)
Một lần đo vị trí có thể chính xác đến hết mức mà dụng cụ cho phép. $\Delta x$ là độ tản mạn của nhiều kết quả chính xác, lấy từ nhiều bản sao của cùng một trạng thái. Dụng cụ tốt hơn không làm nó nhỏ đi. Photon ở $30°$ lần nào cũng cho một kết quả $+1$ hoặc $-1$ gọn gàng, vậy mà độ tản của nó vẫn khác không (@fig:cmt-spread ở @sec:cmt-robertson).
:::

::: misconception mis:cmt-never-both (Hai đại lượng không giao hoán thì không bao giờ cùng xác định)
Với $x$ và $p$ thì đúng, vì giao hoán tử của chúng là con số $i\hbar$. Trong những trường hợp khác, giao hoán tử là một toán tử, và ở vài trạng thái riêng lẻ nó có thể có giá trị bằng không. @ex:cmt-common-vector có một trạng thái như thế. Cái còn thiếu là cả một *cơ sở* gồm những trạng thái chung (@sec:cmt-compatible).
:::

::: misconception mis:cmt-half-hbar (Giới hạn lúc nào cũng là $\hbar/2$)
Con số này chỉ thuộc về những cặp như $x$ và $p$. Nói chung, giới hạn bằng một nửa giá trị trung bình của giao hoán tử, và nó tuỳ thuộc trạng thái (@eq:cmt-robertson). Với một spin hướng lên, nó là $\hbar^2/4$ (@ex:cmt-spin). Với một spin hướng theo $x$, nó bằng không. Và nếu đo bề rộng theo cách khác, bạn được một con số khác: phía sau một cái khe, con số ấy là $h$ (@sec:cmt-least).
:::

::: misconception mis:cmt-borrow (Một hạt có thể vay năng lượng nếu trả lại nhanh)
Không có ngân hàng nào cả. $\hat{H}$ giao hoán với chính nó, nên mỗi năng lượng giữ nguyên xác suất của mình ở mọi thời điểm (@sec:cmt-conserved). Người ta hay nói thế về chui hầm: hạt vay năng lượng để vượt bức tường. Nhưng năng lượng của nó trước, trong và sau tường vẫn là một. Sóng của nó trong tường không bằng không, và để có điều ấy nó chẳng cần vay gì. Thời gian trong @eq:cmt-energy-time cho biết mọi thứ thay đổi nhanh đến đâu, chứ không cho biết một định luật có thể bị vi phạm trong bao lâu.
:::

::: misconception mis:cmt-same (Hai đại lượng giao hoán thì là một, hoặc cái này gây ra cái kia)
Vị trí theo $x$ và động lượng theo $y$ giao hoán với nhau, mà chúng chẳng liên quan gì đến nhau. Giao hoán chỉ có nghĩa là đại lượng này không làm phiền đại lượng kia: bạn có thể biết cả hai (@sec:cmt-compatible). Trong bốn cái giếng, hai cái gương giao hoán với nhau, và mỗi cái cho biết một điều mà cái kia không cho biết (@fig:cmt-labels).
:::

::: misconception mis:cmt-small-only (Hệ thức chỉ đúng với những vật nhỏ)
Trong hệ thức không có kích thước nào. C70 được ghép từ 70 nguyên tử cacbon. Vậy mà chùm của nó vẫn rộng ra khi bạn khép khe, và bạn kiểm tra được điều đó trong @lab:cmt-molecules. Với một hạt bụi, giới hạn cũng đúng. Nhưng ở đó $\hbar/2m$ nhỏ đến mức bạn không nhận ra (@tbl:wfn-doubling).
:::
