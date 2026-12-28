---
title: Bài tập
source: content/R1-special-relativity/07-four-vectors/exercises.md
source_hash: "dde6e026"
translator: agent
reviewed_by: ""
---

## Vectơ bốn chiều

::: exercise exr:fvc-event {level=1 kind=computation}
Một sự kiện có $(ct, x, y, z) = (10, 6, 3, 0)$ mét trong hệ quy chiếu $S$. (a) Tìm tọa độ của nó trong một hệ quy chiếu $S'$ chuyển động với tốc độ $0{,}8c$ dọc theo $x$. (b) Tìm khoảng không thời gian giữa gốc và sự kiện trong cả hai hệ quy chiếu.
:::

::: exercise exr:fvc-indices {level=1 kind=computation}
(a) Viết $x'^2 = \Lambda^2{}_\nu x^\nu$ thành tổng của bốn số hạng, cho phép chuyển hệ của @eq:fvc-boost. Những số hạng nào khác không? (b) Khi viết đầy đủ, $\eta_{\mu\nu} A^\mu B^\nu$ có bao nhiêu số hạng, và bao nhiêu số hạng trong đó có thể khác không? (c) Trong các biểu thức $A^\mu B^\mu$, $\Lambda^\mu{}_\nu x^\nu$ và $\eta_{\mu\nu} A^\nu$, biểu thức nào tuân theo quy ước lấy tổng? Với mỗi biểu thức tuân theo, hãy chỉ ra chỉ số tự do của nó.
:::

::: exercise exr:fvc-two-boosts {level=2 kind=computation}
Độ dịch chuyển của con tàu ở @ex:fvc-ship là $(5, 4, 0, 0)$ trong $S$, tính bằng năm và năm ánh sáng. Một hệ quy chiếu $S'$ chuyển động với tốc độ $0{,}6c$ dọc theo $S$, và một hệ quy chiếu $S''$ chuyển động với tốc độ $0{,}6c$ dọc theo $S'$, tất cả dọc theo $x$. (a) Tìm các thành phần trong $S''$ bằng hai phép chuyển hệ liên tiếp. (b) Tìm tốc độ của $S''$ trong $S$ bằng @eq:lrt-two-boosts, và tìm các thành phần trong $S''$ bằng một phép chuyển hệ duy nhất với tốc độ ấy. (c) Kiểm tra chuẩn trong $S''$.
:::

::: exercise exr:fvc-turn {level=2 kind=derivation}
Các trục không gian của một hệ quy chiếu $S'$ là các trục của $S$ quay một góc $\theta$ quanh trục $z$, sao cho $x' = x\cos\theta + y\sin\theta$, $y' = -x\sin\theta + y\cos\theta$, $z' = z$ và $t' = t$. (a) Viết ma trận $4 \times 4$ của phép đổi hệ quy chiếu này. (b) Chứng tỏ rằng nó giữ nguyên khoảng không thời gian giữa hai sự kiện bất kì. (c) Viết ma trận của phép chuyển hệ với tốc độ $\beta c$ dọc theo $y$. Áp dụng nó ở $0{,}6c$ cho sự kiện $(ct, x, y, z) = (5, 0, 4, 0)$.
:::

## Tích vô hướng

::: exercise exr:fvc-sort {level=1 kind=computation}
Cho các vectơ bốn chiều $A = (3, 2, 2, 0)$, $B = (1, 3, 0, 0)$, $C = (5, 3, 4, 0)$ và $D = (-2, 1, 1, 1)$. (a) Tìm chuẩn của mỗi vectơ, và cho biết nó thuộc kiểu thời gian, kiểu ánh sáng hay kiểu không gian. (b) Trong các vectơ thuộc kiểu thời gian và kiểu ánh sáng, những vectơ nào chỉ vào nửa trên của nón ánh sáng? (c) Tìm $A \cdot B$, $A \cdot C$ và $C \cdot D$.
:::

::: exercise exr:fvc-beacon {level=1 kind=computation}
Mũi tên từ lúc con tàu khởi hành tới lúc đèn hiệu lóe sáng ở @fig:fvc-opening là $B = (2, 4, 0, 0)$ trong $S$, tính bằng năm và năm ánh sáng. (a) Tìm tốc độ của hệ quy chiếu trong đó hai sự kiện xảy ra cùng một lúc, và khoảng cách giữa chúng trong hệ quy chiếu ấy. (b) Trong những hệ quy chiếu chuyển động dọc theo $x$ nào thì đèn hiệu lóe sáng trước lúc khởi hành?
:::

::: exercise exr:fvc-polar {level=2 kind=derivation}
(a) Chứng tỏ rằng $A \cdot B = \tfrac{1}{4}\left[(A + B) \cdot (A + B) - (A - B) \cdot (A - B)\right]$ với hai vectơ bốn chiều bất kì. (b) Dùng (a) để chứng tỏ rằng một ma trận giữ nguyên chuẩn của mọi vectơ bốn chiều thì cũng giữ nguyên tích vô hướng của mọi cặp. (c) Kiểm tra (a) với các mũi tên $A = (5, 4, 0, 0)$ và $B = (2, 4, 0, 0)$ của @ex:fvc-three-arrows.
:::

::: exercise exr:fvc-orthogonal {level=3 kind=derivation}
(a) Chứng tỏ rằng một vectơ bốn chiều trực giao với một vectơ bốn chiều thuộc kiểu thời gian thì thuộc kiểu không gian, trừ khi nó bằng không. (b) Hai vectơ bốn chiều thuộc kiểu thời gian có thể trực giao với nhau không? (c) Chứng tỏ rằng hai vectơ bốn chiều thuộc kiểu ánh sáng, không vectơ nào bằng không, chỉ trực giao với nhau khi vectơ này là bội của vectơ kia.
:::

## Vận tốc bốn chiều

::: exercise exr:fvc-gps {level=1 kind=estimation}
Một vệ tinh GPS chuyển động với tốc độ \qty{3.874}{km/s} trong hệ quy chiếu của Trái Đất. (a) Dùng $\gamma_u \approx 1 + u^2/2c^2$ để tìm xem $U^0$ lớn hơn $c$ một phần bao nhiêu. Vì $U^0/c = dt/d\tau$, đây cũng là phần mà đồng hồ của vệ tinh chạy chậm lại do tốc độ của nó. Trong một ngày, lượng ấy là bao nhiêu? (b) Phần không gian của $U$ lớn hơn vận tốc của vệ tinh bao nhiêu mét trên giây? Trong hai hiệu số ấy, hiệu số nào quan trọng đối với hệ thống?
:::

::: exercise exr:fvc-probe-across {level=2 kind=computation}
Một tên lửa chuyển động với tốc độ $0{,}6c$ dọc theo trục $x$ của $S$. Nó phóng một tàu thăm dò với tốc độ $0{,}8c$ dọc theo trục $y$ của chính nó. (a) Viết vận tốc bốn chiều của tàu thăm dò trong hệ quy chiếu của tên lửa. (b) Tìm vận tốc ấy trong $S$ bằng phép chuyển hệ trở về. (c) Tìm vận tốc, tốc độ và hệ số Lorentz của tàu thăm dò trong $S$, và kiểm tra hệ số ấy bằng @eq:fvc-gamma-product.
:::

::: exercise exr:fvc-acceleration {level=3 kind=derivation}
Gia tốc bốn chiều của một vật là $a^\mu = dU^\mu/d\tau$. (a) Lấy đạo hàm của $U \cdot U = c^2$ theo $\tau$ để chứng tỏ rằng $U \cdot a = 0$. (b) Trong một hệ quy chiếu mà vật đứng yên tại một thời điểm, chứng tỏ rằng $a^0 = 0$ tại thời điểm ấy. $a$ thuộc kiểu thời gian, kiểu ánh sáng hay kiểu không gian? (c) Một muon với $\gamma_u = 29{,}33$ chạy vòng với tốc độ không đổi trong vòng lưu trữ của @sec:tdl-storage-ring, có bán kính \qty{7.0}{m}. Chứng tỏ rằng trong hệ quy chiếu của vòng, $a^0 = 0$ và phần không gian của $a$ có độ lớn $\gamma_u^2 u^2/r$. Tìm độ lớn ấy theo đơn vị $g$.
:::
