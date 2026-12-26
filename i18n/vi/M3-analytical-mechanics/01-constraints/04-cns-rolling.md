---
title: "Chuyển động lăn: một liên kết đối với vận tốc"
source: content/M3-analytical-mechanics/01-constraints/04-cns-rolling.md
source_hash: "dafd1919"
translator: agent:m1ch12
reviewed_by: ""
---

Hãy lăn một đồng xu trên mặt bàn, lái nó bằng một ngón tay, và đưa nó về chỗ xuất phát, quay về cùng hướng. Hãy nhìn vết đánh dấu trên vành của nó. Vết có thể ở trên cùng, cũng có thể không. Điều đó phụ thuộc vào đường đi. Chuyển động lăn ràng buộc các vận tốc của đồng xu với nhau, nhưng nó không ràng buộc các vị trí. Mục này tìm xem điều đó có nghĩa gì đối với phép đếm của các mục trước.

## Một bánh xe trên một đường thẳng

Hãy bắt đầu với một bánh xe lăn dọc theo một đường thẳng, như trong M1 (@sec:rolling). Gọi $x$ là vị trí của tâm nó và $\phi$ là góc mà nó đã quay được. [[rolling-without-slipping|Lăn không trượt]] cho $v_\mathrm{cm} = \omega R$ (@eq:rolling-condition), mà theo các tọa độ này được viết là

$$
\dot x = R\dot\phi .
$$ {#eq:cns-wheel}

Đây là một liên kết đối với vận tốc. Nhưng bạn có thể tích phân nó ngay: $x - R\phi$ có tốc độ biến thiên bằng không, nên $x - R\phi = \text{const}$. Đó là một phương trình giữa các tọa độ, một liên kết holonom trá hình. Bánh xe có một bậc tự do, và chỉ cần $x$ là xác định nó: mười vòng quay luôn đưa tâm đi được mười lần chu vi vành.

## Một đồng xu trên mặt bàn

Bây giờ hãy cho bánh xe lăn trên một mặt phẳng, và lái nó. Hãy nghĩ tới một đồng xu được một ngón tay giữ đứng thẳng, hay một bánh xe đơn như bánh của xe đạp một bánh. Bốn con số xác định nó (@fig:cns-coin): vị trí $(x, y)$ của điểm tiếp xúc, hướng $\psi$ của đồng xu, và góc $\phi$ mà nó đã quay quanh trục của nó. Khi nó lăn không trượt, điểm tiếp xúc chuyển động theo hướng của đồng xu với tốc độ $R\dot\phi$:

$$
\dot x = R\dot\phi\cos\psi , \qquad \dot y = R\dot\phi\sin\psi .
$$ {#eq:cns-coin}

::: figure fig:cns-coin {fig=m3-01-coin width=0.75}
Một đồng xu lăn đứng thẳng trên mặt bàn. Điểm tiếp xúc của nó ở $(x, y)$, nó quay theo hướng $\psi$, và nó đã quay một góc $\phi$ quanh trục của chính nó, thể hiện bằng một vết trên vành. Chuyển động lăn ràng buộc vận tốc của điểm tiếp xúc với $\dot\phi$ và $\psi$.
:::

Hãy thử tích phân @eq:cns-coin như bạn đã làm với @eq:cns-wheel. Việc đó thất bại, vì $\cos\psi$ và $\sin\psi$ thay đổi khi đồng xu được lái. Phép thử của @fig:cns-two-paths cho thấy vì sao nó phải thất bại. Hãy lăn một đồng xu bán kính \qty{11.6}{mm} từ A tới B, cách nhau \qty{0.30}{m}, theo hai đường. Trên đường 1 nó lăn thẳng. Trên đường 2 nó lăn trên cùng đường thẳng đó, nhưng giữa chừng nó chạy một vòng quanh một đường tròn bán kính \qty{5.0}{cm} rồi đi tiếp.

::: figure fig:cns-two-paths {fig=m3-01-two-paths interactive=cns-coin width=0.9}
Hai đường đi của một đồng xu lăn, nhìn từ trên xuống, từ A tới B. Đường 1 thẳng. Đường 2 thêm một vòng bán kính \qty{5.0}{cm}. Đồng xu kết thúc ở cùng một điểm và cùng một hướng trên cả hai đường. Thế nhưng nó đã quay 4,12 vòng trên đường 1 và 8,43 vòng trên đường 2, nên vết trên vành của nó dừng ở một chỗ khác.
:::

Cả hai đường đều kết thúc ở B, với đồng xu quay về cùng một hướng. Trên đường 1 đồng xu lăn \qty{0.30}{m} và quay một góc $\phi = 0{,}30/0{,}0116 = 25{,}9$ radian, tức 4,12 vòng. Trên đường 2 nó lăn thêm \qty{0.314}{m} quanh đường tròn, nên $\phi = 52{,}9$ radian, tức 8,43 vòng. Cùng $x$, $y$ và $\psi$; khác $\phi$. Trong phiên bản chuyển động của @fig:cns-two-paths, các thanh trượt đặt bán kính của vòng và số lần đồng xu chạy quanh nó, và vết trên vành chuyển động theo.

Vậy không phương trình $f(x, y, \psi, \phi) = 0$ nào có thể đúng cho đồng xu. Với những vòng có kích thước thích hợp, nó có thể đạt mọi giá trị của $\phi$ tại mọi $(x, y, \psi)$. Không gian cấu hình của nó có đủ bốn chiều, và đồng xu có thể tới mọi điểm của không gian đó. Thế nhưng tại mỗi thời điểm nó chỉ có thể chuyển động theo hai cách: lăn tới hay lùi, và quay tại chỗ. Một liên kết đối với vận tốc mà không thể tích phân thành một phương trình giữa các tọa độ là một **liên kết không holonom**.

## Tọa độ và vận tốc

Đồng xu cần bốn tọa độ, nhưng nó chỉ có hai vận tốc độc lập, $\dot\phi$ và $\dot\psi$. Con số nào là số bậc tự do của nó? Các sách nói khác nhau. Sách này giữ phép đếm của @sec:cns-degrees-of-freedom, số tọa độ mà hệ có thể tự do đạt tới, với đồng xu là bốn. Sách gọi phép đếm kia là số vận tốc độc lập, với đồng xu là hai.

Với một hệ holonom hai phép đếm trùng nhau. Với một hệ không holonom thì không, và điều đó làm thay đổi phương pháp. Các liên kết của @eq:cns-coin không thể dùng để loại bỏ một tọa độ. Chúng phải được mang theo như những phương trình giữa các vận tốc. Chương 2 làm việc đó bằng nhân tử Lagrange.

## Đỗ một chiếc ô tô

Làm sao một chiếc ô tô đỗ ngang được vào một khe trống khi bánh của nó không bao giờ trượt? Ô tô cho thấy cùng điều đó như đồng xu, ở quy mô lớn hơn. Hãy xác định vị trí của nó bằng điểm $(x, y)$ ở giữa trục sau, và hướng của nó bằng $\psi$. Các bánh sau của nó lăn và không trượt ngang, nên trục sau chỉ chuyển động theo hướng của xe:

$$
\dot x\sin\psi - \dot y\cos\psi = 0 .
$$ {#eq:cns-no-sideslip}

Chiếc xe không thể đi ngang. Thế nhưng ai đỗ xe song song cũng đưa được xe sang ngang vào một khoảng trống. Bí quyết là một chuỗi ngắn các bước di chuyển (@fig:cns-parking). Lùi theo một cung với bánh xe đánh lái về một phía, rồi lùi theo một cung với bánh xe đánh lái về phía kia, rồi tiến lên. Mỗi bước tuân theo @eq:cns-no-sideslip; tổng các bước là một bước sang ngang. Vậy @eq:cns-no-sideslip không phải là một phương trình giữa $x$, $y$ và $\psi$. Nó là liên kết không holonom, và chiếc xe có thể tới mọi vị trí và mọi hướng trong mặt phẳng, đó chính là lí do người ta đỗ xe được.

::: figure fig:cns-parking {fig=m3-01-parking width=1}
Đỗ xe song song. Mỗi bước tuân theo liên kết là trục sau chỉ chuyển động theo hướng của xe. Hai cung khi lùi, đánh lái ngược chiều nhau, kết thúc với chiếc xe song song với lúc bắt đầu, nhưng dời sang ngang vào khoảng trống.
:::

Một liên kết duy nhất đối với vận tốc của hai tọa độ, $a(x, y)\,\dot x + b(x, y)\,\dot y = 0$, luôn là holonom. Nó nói rằng $\mathrm{d}y/\mathrm{d}x = -a/b$, một phương trình vi phân cấp một có nghiệm là một họ đường cong $g(x, y) = \text{const}$ (math3:N4). Vậy một liên kết không holonom cần ít nhất ba tọa độ, như chiếc xe có. Đồng xu có bốn, và hai liên kết.

::: check chk:cns-rolling
1. Một bánh xe đạp bán kính \qty{0.35}{m} lăn \qty{22}{m} dọc theo một con đường thẳng. Nó quay được bao nhiêu vòng? Câu trả lời có phụ thuộc vào điều gì khác ngoài quãng đường không?
2. Một đồng xu lăn một vòng theo một đường khép kín và quay lại với cùng hướng. Vết trên vành của nó có nhất thiết trở về chỗ ban đầu không?
3. Một lưỡi giày trượt băng có thể lướt dọc theo lưỡi và quay, nhưng không trượt ngang. Hãy cho các tọa độ của nó trong mặt phẳng, liên kết của nó, và số vận tốc độc lập của nó.
4. Vì sao một liên kết duy nhất đối với vận tốc của một hệ có hai tọa độ không bao giờ có thể là không holonom?
:::
