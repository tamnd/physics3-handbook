---
title: Tóm tắt
source: content/M1-mechanics/07-collisions/summary.md
source_hash: "ac7da9db"
translator: agent:m1ch07
reviewed_by: ""
---

- Va chạm ngắn. Khi thời gian tiếp xúc ngắn, các ngoại lực chỉ truyền một xung lượng nhỏ, và động lượng toàn phần như nhau trước và sau va chạm (@eq:momentum-1d). Động năng chỉ như nhau trong một va chạm đàn hồi. Trong một va chạm không đàn hồi, một phần động năng trở thành nội năng, âm thanh và dao động.
- Các vật dính vào nhau. Trong một va chạm mềm, cả hai vật tiếp tục chuyển động với vận tốc của khối tâm (@eq:sticky). Khi vật 2 đứng yên, phần $m_2/(m_1 + m_2)$ của động năng bị mất (@eq:sticky-energy-ratio). Động lượng không bao giờ bị mất.
- Va chạm đàn hồi trên một đường thẳng. Động lượng và động năng cho hai nghiệm: các vật không chạm nhau, hoặc chúng va chạm như @eq:elastic-1d cho biết. Vận tốc tương đối đổi chiều (@eq:relative-velocity-reverses). Hai vật có khối lượng bằng nhau trao đổi vận tốc cho nhau. Một vật nhẹ nảy ngược lại khi va vào một vật nặng.
- Hệ số phục hồi. $e$ là tỉ số của các tốc độ tương đối sau và trước va chạm (@eq:restitution), từ 0 với một va chạm mềm đến 1 với một va chạm đàn hồi. Một quả bóng trên sàn rời sàn với tốc độ bằng $e$ lần tốc độ lúc chạm sàn và nảy lên đến độ cao bằng $e^2$ lần độ cao lúc rơi (@eq:e-from-heights). Các khoảng thời gian giữa các lần nảy của nó tạo thành một cấp số nhân với công bội $e$ (@eq:bounce-intervals), và các lần nảy kết thúc sau khoảng thời gian hữu hạn $t_0(1 + e)/(1 - e)$ (@eq:total-bounce-time). Giá trị của $e$ phụ thuộc vào cả hai vật, vào tốc độ và vào nhiệt độ.
- Hệ quy chiếu khối tâm. Trong hệ quy chiếu khối tâm, hai vật có động lượng bằng nhau và ngược chiều, $\pm\mu v_\text{rel}$, với khối lượng rút gọn $\mu = m_1 m_2/(m_1 + m_2)$ (@eq:reduced-mass). Động năng bằng $\tfrac12 Mv_\mathrm{cm}^2 + \tfrac12 \mu v_\text{rel}^2$ (@eq:k-cm-mu). Một va chạm đàn hồi làm đổi chiều các vận tốc trong hệ quy chiếu này (@eq:elastic-cm). Một va chạm có hệ số $e$ biến $(1 - e^2)\,\tfrac12 \mu v_\text{rel}^2$ thành các dạng khác (@eq:energy-loss-e), và không va chạm nào có thể biến nhiều hơn $\tfrac12 \mu v_\text{rel}^2$.
- Hai vật như một vật. Khoảng cách giữa hai vật chỉ tác dụng lên nhau biến đổi như chuyển động của một vật duy nhất có khối lượng $\mu$ dưới tác dụng của cùng lực đó (@eq:two-body). Từ đó ta tìm được dao động của một phân tử và chu kì quay của Mặt Trăng quanh Trái Đất.
- Va chạm trong mặt phẳng. Mỗi thành phần của động lượng cho một phương trình (@eq:momentum-2d), và ba động lượng tạo thành một tam giác. Hai vật có khối lượng bằng nhau, một vật đứng yên, rời khỏi một va chạm đàn hồi theo hai hướng vuông góc, trừ khi va chạm là trực diện (@eq:right-angle).
- Giản đồ vận tốc. Trong hệ quy chiếu khối tâm, một va chạm đàn hồi chỉ làm quay các vận tốc, một góc bằng góc tán xạ $\theta'$. Cho vật 2 đứng yên và vật 1 tới với tốc độ $v$. Khi đó, trong hệ phòng thí nghiệm vận tốc cuối của vật 1 có đầu mút nằm trên một đường tròn bán kính $m_2 v/M$ quanh đầu mút của $\mathbf{v}_\mathrm{cm}$ (@eq:velocity-diagram). Một vật nặng va vào một vật nhẹ chỉ lệch hướng nhiều nhất một góc $\theta_\text{max}$, với $\sin\theta_\text{max} = m_2/m_1$ (@eq:max-scattering-angle). Với các đĩa cứng nhẵn, tham số va chạm $b$ xác định góc: $\cos(\theta'/2) = b/d$ (@eq:hard-disc-angle).
- Va chạm thực. Lực tiếp xúc lớn hơn trọng lượng hàng trăm lần, nên có thể bỏ qua ngoại lực trong một va chạm ngắn. Lực trung bình bằng xung lượng chia cho thời gian tiếp xúc (@eq:mean-contact-force). Con lắc đạn đạo giữ động lượng trong va chạm và giữ cơ năng trong lúc lắc lên (@eq:ballistic-pendulum).
- Trợ lực hấp dẫn. Một lần tàu thăm dò bay qua một hành tinh là một va chạm đàn hồi trong hệ quy chiếu của hành tinh. Trong hệ quy chiếu của Mặt Trời, tàu thăm dò có thể nhận thêm tốc độ lên tới hai lần tốc độ của hành tinh (@eq:gravity-assist-head-on), và hành tinh mất đi cùng lượng năng lượng đó.
- Cú va chạm của DART. Nhờ lực giật lùi của vật chất bắn ra, tiểu hành tinh Dimorphos nhận được động lượng khoảng 3,5 lần động lượng của DART (@eq:momentum-enhancement). Cú đẩy được suy ra từ sự thay đổi đo được của chu kì quỹ đạo, $\Delta P/P = 3\Delta v/v$ (@eq:period-change-push).

@fig:summary-collisions đặt các kết quả chính trên một trang.

::: figure fig:summary-collisions {fig=m1-07-summary-collisions width=1}
Cả chương trên một trang. (a) Hệ số phục hồi từ 0 đến 1: va chạm mềm, va chạm không đàn hồi và va chạm đàn hồi, cùng phần $(1 - e^2)$ của năng lượng $\tfrac12 \mu v_\text{rel}^2$ mà mỗi loại mất đi. (b) Giản đồ vận tốc của một va chạm đàn hồi với một vật đứng yên: đường tròn quanh đầu mút của $\mathbf{v}_\mathrm{cm}$. (c) Hai loại va chạm không có tiếp xúc hoặc có mảnh vỡ: một lần trợ lực hấp dẫn cộng thêm tới $2U$, và vật chất bắn ra của DART nhân cú đẩy của nó lên $\beta$ lần.
:::

| Đại lượng | Kí hiệu | Công thức | Đơn vị |
| --- | --- | --- | --- |
| vận tốc trước và sau va chạm | $v_{1\mathrm{i}}, v_{1\mathrm{f}}$ | | m/s |
| vận tốc sau một va chạm mềm | $v_\mathrm{f}$ | $(m_1 v_{1\mathrm{i}} + m_2 v_{2\mathrm{i}})/(m_1 + m_2)$ | m/s |
| hệ số phục hồi | $e$ | $-(v_{2\mathrm{f}} - v_{1\mathrm{f}})/(v_{2\mathrm{i}} - v_{1\mathrm{i}})$ | 1 |
| vận tốc tương đối | $\mathbf{v}_\text{rel}$ | $\mathbf{v}_1 - \mathbf{v}_2$ | m/s |
| vận tốc trong hệ quy chiếu khối tâm | $\mathbf{v}'$ | $\mathbf{v} - \mathbf{v}_\mathrm{cm}$ | m/s |
| khối lượng rút gọn | $\mu$ | $m_1 m_2/(m_1 + m_2)$ | kg |
| động năng dành cho va chạm | $K_\text{rel}$ | $\tfrac12 \mu v_\text{rel}^2$ | J |
| khoảng thời gian giữa lần nảy $n$ và lần nảy $n + 1$ | $\tau_n$ | $2e^n t_0$ | s |
| tham số va chạm | $b$ | | m |
| góc tán xạ trong hệ phòng thí nghiệm và trong hệ quy chiếu khối tâm | $\theta_1, \theta'$ | $\tan\theta_1 = \sin\theta'/(\cos\theta' + m_1/m_2)$ | rad |
| lực trung bình của một lần tiếp xúc | $\bar{F}$ | $J/\Delta t$ | N |
| hệ số khuếch đại động lượng | $\beta$ | $M\,\Delta v_T/(m U_T)$ | 1 |
