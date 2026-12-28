---
title: Sơ lược về nguyên lí Hamilton
source: content/F4-mathematical-methods-for-physics-ii/13-variations/06-var-action.md
source_hash: "6aa76c61"
translator: agent
reviewed_by: ""
---

Ánh sáng làm một thời gian dừng. Có con số nào mà chuyển động của vật làm dừng theo cùng cách ấy không? Có, và đó là ý tưởng chính của M3. Mục này trình bày nó trên một con lắc, bằng các công cụ của chương này, và để phần vật lí lại cho M3.

## Tác dụng của con lắc

Quả nặng \qty{0.200}{kg} treo trên sợi dây dài \qty{1.00}{m}. Nó qua điểm thấp nhất lúc $t = 0$ và tới góc $\theta = 0{,}50$, tức $28{,}6^\circ$, lúc $t = \qty{0.40}{s}$. Có nhiều chuyển động $\theta(t)$ nối hai đầu này. Gán cho mỗi chuyển động con số
$$ S[\theta] = \int_0^{t_1}\Bigl(\tfrac12 m\ell^2\dot\theta^2 - mg\ell(1 - \cos\theta)\Bigr)\,\mathrm{d}t , $$ {#eq:var-action}
tức động năng trừ thế năng, cộng dồn theo thời gian. Phiếm hàm này là tác dụng của chuyển động, và hàm dưới dấu tích phân $L = \tfrac12 m\ell^2\dot\theta^2 - mg\ell(1 - \cos\theta)$ là hàm Lagrange. Bây giờ thời gian là biến số thay cho $x$, và đường đi là $\theta(t)$ thay cho $y(x)$.

Chuyển động thật được tìm bằng cách giải phương trình con lắc từng bước. Muốn tới góc $0{,}50$ sau \qty{0.40}{s}, quả nặng phải qua đáy với tốc độ góc \qty{1.64}{rad/s}. Tác dụng của chuyển động thật là \qty{26.35}{mJ.s}. Hãy thử các chuyển động khác có cùng hai đầu. Quay đều, $\theta = 0{,}50\,t/t_1$, cho \qty{30.21}{mJ.s}, nhiều hơn \qty{15}{\%}. Họ $\theta = 0{,}50\,t/t_1 + a\sin(\pi t/t_1)$ tốt nhất tại $a = 0{,}059$, với \qty{26.59}{mJ.s}, vẫn cao hơn chuyển động thật \qty{0.9}{\%} (@fig:var-action). Như với các parabol của @sec:var-functionals, họ đường đi thử tiến gần đáp số từ phía trên.

::: figure fig:var-action {fig=f4-13-action width=1}
Tác dụng của con lắc dài \qty{1.00}{m} đi từ điểm thấp nhất lúc $t = 0$ tới $\theta = 0{,}50$ lúc $t = \qty{0.40}{s}$. (a) Các chuyển động thử $\theta = 0{,}50\,t/t_1 + a\sin(\pi t/t_1)$ với $a = 0$, $0{,}059$ và $0{,}12$ (màu mực), cùng chuyển động thật (màu nhấn). (b) Tác dụng $S$ theo $a$, nhỏ nhất tại $a = 0{,}059$ với \qty{26.59}{mJ.s}. Chuyển động thật có \qty{26.35}{mJ.s} (nét đứt), ít hơn mọi thành viên của họ.
:::

## Phương trình Euler-Lagrange là định luật Newton

Áp dụng @eq:var-euler-lagrange cho $L(\theta, \dot\theta)$, với $t$ thay cho $x$. Hai đạo hàm là
$$ \frac{\partial L}{\partial\theta} = -mg\ell\sin\theta , \qquad \frac{\partial L}{\partial\dot\theta} = m\ell^2\dot\theta , $$
và phương trình trở thành
$$ m\ell^2\ddot\theta = -mg\ell\sin\theta . $$ {#eq:var-pendulum}
Đây là định luật Newton cho chuyển động quay của quả nặng. Vế trái là mômen quán tính của quả nặng đối với điểm treo nhân với gia tốc góc. Vế phải là mômen của trọng lực. Tác dụng dừng và định luật chuyển động là hai cách nói cùng một điều.

Các tích phân đầu của @sec:var-euler-lagrange cũng dùng được ở đây. Hàm $L$ không chứa $t$, nên @eq:var-first-integral-x cho
$$ \dot\theta\,\frac{\partial L}{\partial\dot\theta} - L = \tfrac12 m\ell^2\dot\theta^2 + mg\ell(1 - \cos\theta) = E . $$
Tích phân đầu chính là năng lượng, đại lượng giữ nguyên trong chuyển động. Với chuyển động thật, $E = \tfrac12\times 0{,}200\times 1{,}00^2\times 1{,}64^2\ \unit{J} = \qty{0.269}{J}$; tại $\theta = 0{,}50$ quả nặng đã chậm lại còn \qty{0.54}{rad/s}, và hai năng lượng khớp nhau. Nếu hàm Lagrange không chứa $\theta$, nó sẽ cho tích phân đầu thứ hai, @eq:var-first-integral-y, tức một động lượng giữ nguyên. M3, Chương 4 lấy mối liên hệ giữa biến vắng mặt và đại lượng được bảo toàn làm chủ đề chính.

Điều kiện Legendre đúng ở mọi nơi, vì $\partial^2L/\partial\dot\theta^2 = m\ell^2 > 0$. Với chuyển động ngắn này, tác dụng là cực tiểu, như @fig:var-action cho thấy. Với chuyển động dài hơn nửa chu kì dao động nhỏ, ở đây là \qty{1.00}{s}, thì không: khi đó chuyển động thật là yên ngựa, như @sec:var-euler-lagrange đã nói. Vậy định luật chuyển động chỉ đòi tác dụng dừng. Phát biểu rằng chuyển động thật làm tác dụng dừng trong mọi chuyển động có cùng hai đầu là nguyên lí Hamilton [@hamilton1834].

## Ánh sáng và cơ học

Hamilton đến với cơ học từ quang học tia, và hai lĩnh vực khớp nhau chặt chẽ. Trong lớp không khí nóng trên mặt đường, tia sáng cong như nhau ở mọi chỗ và là một parabol, @eq:var-mirage-parabola. Quả bóng ném trong trọng trường đều cũng vậy. Với tia sáng, chiết suất đóng vai trò tốc độ của quả bóng. M3, Chương 3 xây dựng cơ học trên tác dụng, với dao động tử, tiêu điểm động học và mối liên hệ với cơ học lượng tử. Ở đây chỉ cần thấy rằng phương pháp của chương này bao quát cả ánh sáng lẫn chuyển động.

::: check chk:var-action
1. Vật khối lượng $m$ gắn lò xo độ cứng $k$ có $L = \tfrac12 m\dot x^2 - \tfrac12 kx^2$. Tìm phương trình Euler-Lagrange và tích phân đầu.
2. Giải thích vì sao chuyển động quay đều $\theta = 0{,}50\,t/t_1$ cho tác dụng lớn hơn chuyển động thật.
3. Tìm thời điểm $t_1$ mà tại đó tác dụng của dao động nhỏ của con lắc dài \qty{0.25}{m} thôi là cực tiểu.
:::
