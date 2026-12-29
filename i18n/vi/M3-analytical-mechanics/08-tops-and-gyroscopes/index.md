---
title: Con quay và con quay hồi chuyển
source: content/M3-analytical-mechanics/08-tops-and-gyroscopes/index.md
source_hash: "6ccac742"
translator: agent:m1ch12
reviewed_by: ""
---

::: figure fig:gyr-opening {fig=m3-08-opening width=1}
Con quay \qty{50}{g}, là một đĩa bán kính \qty{3.0}{cm} có tâm cao hơn mũi \qty{3.0}{cm}. Nó được quay 20 vòng mỗi giây rồi thả không vận tốc đầu, trục lệch $30^\circ$ so với phương thẳng đứng. (a) Đường đi của đầu trục con quay trong một vòng quanh phương thẳng đứng. (b) Cũng đường ấy nhìn từ trên xuống. Trục chúc xuống tới $38{,}1^\circ$ rồi trở lại sau mỗi \qty{0.153}{s}, và đi hết một vòng trong \qty{1.10}{s}.
:::

Hãy quay một con quay trên bàn và thả nó ra với trục nghiêng. Trọng lực kéo khối tâm xuống, và con quay không tự quay thì đổ ngay. Con quay đang quay thì không đổ. Trục của nó đi chậm quanh phương thẳng đứng và gật nhẹ trong khi đi. Trong @fig:gyr-opening, trục hạ xuống $8^\circ$, lại nâng lên, và vẽ thành một vòng gồm bảy vòm trong mỗi vòng quay. Trục của Trái Đất cũng đi vòng, rất chậm, khoảng 26 000 năm một vòng. Nó cũng gật, cứ 18,6 năm một lần, nhưng vì một lí do khác: mặt phẳng quỹ đạo của Mặt Trăng quay.

M1 đã tìm tốc độ của chuyển động vòng này cho con quay hồi chuyển quay nhanh, $\Omega = Mgd/(I\omega)$ (@eq:precession-rate). M1 chỉ giữ phần mômen động lượng của sự tự quay và bỏ qua phần còn lại. M1 cũng thấy sự gật trong một mô phỏng (@fig:nutation-path), nhưng không nói được nó từ đâu ra. Vì sao con quay không đổ, và cái gì quyết định độ lớn của sự gật? Chương này trả lời bằng toàn bộ chuyển động, kể cả khi con quay tự quay chậm và khi trục gật.

Công cụ là những công cụ của tập sách này. Ba góc mô tả con quay bị xoay như thế nào, và hàm Lagrange của @sec:lag-from-dalembert cho chuyển động của nó. Hai trong ba góc là tọa độ cyclic, nên hai động lượng giữ nguyên, như ở @sec:noe-cyclic. Cùng với năng lượng, chúng chỉ để lại một tọa độ là độ nghiêng. Độ nghiêng chuyển động trong một thế năng hiệu dụng, giống bán kính của quỹ đạo ở @sec:orb-effective. Chương 7 đã cho các mômen quán tính của vật và con quay tự do (@sec:rgd-principal-axes, @sec:rgd-free-top). Ở đây trọng lực thêm vào một mômen lực. Ở phần sau của chương, cũng các phương trình ấy, với lực kéo của Mặt Trời và Mặt Trăng thay cho trọng lượng, cho chuyển động quay vòng và sự gật của trục Trái Đất (@sec:gyr-earth). Sau đó một con quay hồi chuyển đồ chơi kiểm tra quy tắc của tuế sai chậm tại nhà (@sec:gyr-gyroscope-lab).

## Mục tiêu

Sau chương này bạn có thể:

- mô tả vật bị xoay như thế nào bằng ba góc Euler, và viết vận tốc góc theo chúng;
- viết hàm Lagrange của con quay đối xứng nặng, và tìm hai động lượng bảo toàn cùng năng lượng của nó;
- đưa con quay về một tọa độ là độ nghiêng trong một thế năng hiệu dụng, và tìm các góc mà tại đó trục quay lui;
- tính hai tốc độ tuế sai đều, tốc độ tuế sai của con quay nhanh, và tốc độ tự quay nhỏ nhất để con quay có thể ngủ thẳng đứng;
- mô tả sự gật của trục, với các vòng xoắn, điểm lùi và đường lượn sóng;
- tính tuế sai của trục Trái Đất từ lực hút của Mặt Trời và Mặt Trăng, và đọc nó trong số liệu IERS;
- đo thời gian tuế sai của một con quay hồi chuyển đồ chơi theo tốc độ tự quay của nó.

## Bạn đã sẵn sàng chưa?

Chương này dùng vận tốc góc, các mômen quán tính chính, tọa độ cyclic và thế năng hiệu dụng. Hãy thử trả lời các câu hỏi. Nếu sai, hãy đọc lại @sec:rgd-angular-velocity, @sec:rgd-principal-axes, @sec:noe-cyclic hoặc @sec:orb-effective.

::: check chk:gyr-ready
1. Một khung quay quanh $z$ với tốc độ $\Omega$, và một bánh xe quay trong khung quanh trục $x$ của khung với tốc độ $\omega$. Cho biết vận tốc góc của bánh xe tại thời điểm trục $x$ của khung nằm dọc theo trục $x$ của phòng.
2. Một đĩa đồng chất khối lượng $m$, bán kính $R$ gắn vuông góc trên một thanh nhẹ, cách đầu thanh $l$. Cho biết mômen quán tính của nó quanh thanh, và quanh đường thẳng đi qua đầu thanh và vuông góc với thanh.
3. Một hàm Lagrange có dạng $\mathcal{L} = \tfrac12 m(\dot r^2 + r^2\dot\phi^2) - U(r)$. Tọa độ nào là cyclic, và động lượng của nó là gì?
4. Với hàm Lagrange ở câu 3, hãy viết năng lượng, thay $\dot\phi$ bằng động lượng không đổi. Hàm nào của $r$ đóng vai thế năng?
5. Một bánh xe có $I = \qty{0.18}{kg m^2}$ quay với \qty{62.8}{rad/s} trên một trục nằm ngang được giữ ở một đầu, tâm bánh cách điểm giữ \qty{0.20}{m}. Khối lượng của nó là \qty{2.0}{kg}. Tìm tốc độ tuế sai của nó theo @eq:precession-rate.
:::

## Dự đoán

::: figure fig:gyr-predict {fig=m3-08-predict width=0.8}
Cùng một con quay hai lần, nghiêng cùng một góc. (a) Nó tự quay với tốc độ $f$. (b) Nó tự quay với tốc độ $2f$. Đường tròn đứt nét là đường đi của đầu trục quanh phương thẳng đứng.
:::

Trước khi đọc tiếp, hãy nhìn @fig:gyr-predict. Hai con quay giống nhau nghiêng cùng một góc, và một con tự quay nhanh gấp đôi con kia. Con quay nhanh hơn đi vòng quanh phương thẳng đứng nhanh hơn hay chậm hơn, và nhanh hay chậm bao nhiêu? Hãy nghĩ thêm xem con quay có thể đi vòng đều với hơn một tốc độ không. Hãy ghi lại dự đoán và lí do. @sec:gyr-precession sẽ trả lời câu hỏi này.
