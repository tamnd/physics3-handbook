---
title: Nguyên lí chồng chất
source: content/F3-mathematical-methods-for-physics-i/13-second-order/05-sod-superposition.md
source_hash: "b6e9909c"
translator: agent
reviewed_by: ""
---

Một cây cầu cùng lúc chịu gió, xe cộ và bước chân. Một ăng-ten radio thu mọi đài trong tầm. Có phải giải lại phương trình cho từng tổ hợp lực cưỡng bức không? Không cần: phương trình là tuyến tính, nên đáp ứng với nhiều lực là tổng các đáp ứng với từng lực. Phần này giải thích vì sao, thử với hai lực rồi với nhiều lực, và kết thúc bằng những vật mà quy tắc này không còn đúng.

## Hai lực cưỡng bức

Gọi $x_1$ là một nghiệm của @eq:sod-driven với lực $F_1(t)$ ở vế phải, và $x_2$ là một nghiệm với $F_2(t)$. Cộng hai phương trình lại. Đạo hàm của tổng bằng tổng các đạo hàm, nên $x_1 + x_2$ là nghiệm của phương trình với lực $F_1 + F_2$. Đây là *nguyên lí chồng chất*. Nó đúng cho mọi phương trình tuyến tính và mọi lực, cho cả phần chuyển tiếp lẫn trạng thái ổn định. Lấy $F_1 = F_{01}\cos\omega_1 t$ và $F_2 = F_{02}\cos\omega_2 t$. Mỗi trạng thái ổn định suy ra từ @eq:sod-steady-state với tần số tương ứng, và khi có cả hai lực, trạng thái ổn định là
$$ x(t) = X(\omega_1)\cos(\omega_1 t - \varphi_1) + X(\omega_2)\cos(\omega_2 t - \varphi_2) . $$
Mỗi phần có biên độ và độ trễ pha mà đường cong cộng hưởng cho ở tần số của phần đó. Vì vậy độ lớn của lực chưa quyết định được tất cả. Một lực yếu ở gần $\omega_0$ có thể gây ra chuyển động lớn hơn một lực mạnh ở xa $\omega_0$ (@fig:sod-two-drives). Lấy một dao động tử có $Q = 10$, với lò xo giãn \qty{1}{m} dưới một lực tĩnh \qty{1}{N}. Cho nó chịu lực \qty{0.2}{N} ở $\omega_0$ và lực \qty{1.0}{N} ở $3\omega_0$. Nó dao động với biên độ \qty{2.0}{m} ở tần số thứ nhất và \qty{0.125}{m} ở tần số thứ hai: lực yếu hơn gây ra chuyển động lớn gấp mười sáu lần. Một mạch cộng hưởng chọn được một đài trong tổng của tất cả các đài cũng theo cách này.

::: figure fig:sod-two-drives {fig=f3-13-two-drives width=1}
Một dao động tử với $\omega_0 = \qty{1}{s^{-1}}$, $k = \qty{1}{N/m}$ và $Q = 10$. (a) Lực $0{,}2\cos t + 1{,}0\cos 3t$ tính bằng niutơn (nét liền) và hai thành phần của nó (màu nhạt). (b) Trạng thái ổn định tính bằng mét (nét liền) và hai thành phần (màu nhạt). Đó là đáp ứng $2{,}0\cos(t - \pi/2)$ với lực thứ nhất và đáp ứng $0{,}125\cos(3t - \varphi_2)$ với lực thứ hai, trong đó $\varphi_2 = \pi - \qty{0.0375}{rad}$. Chuyển động gần như là một dao động thuần ở $\omega_0$.
:::

## Một lực cưỡng bức có nhiều tần số

Quy tắc này đúng cho bao nhiêu lực cưỡng bức cũng được. Nó có ích ngay cả khi chỉ có một lực, như cú đẩy của một động cơ, hay một điện áp nhảy lên nhảy xuống theo sóng vuông. Nếu lực lặp lại với chu kì $T$, bạn viết được nó thành tổng các hàm côsin và sin ở các tần số $2\pi n/T$, gọi là *chuỗi Fourier*. Mỗi số hạng cho một trạng thái ổn định theo @eq:sod-steady-state, và tổng của chúng là trạng thái ổn định cho toàn bộ lực. Chương 14 tìm các số hạng của chuỗi. Bây giờ hãy cưỡng bức một dao động tử có $Q$ cao bằng một sóng vuông. Nó dao động gần như một hàm côsin thuần, ở bội số nào của $2\pi/T$ nằm gần $\omega_0$. Nhờ cách này, một mạch cộng hưởng lọc ra được một âm thuần từ một âm thô.

## Giới hạn của tính tuyến tính

Nguyên lí chồng chất là tính chất của phương trình chứ không phải của vật, và nó mất hiệu lực ngay khi phương trình không còn tuyến tính. Con lắc tuân theo $\ddot\theta + (g/\ell)\sin\theta = 0$. Chỉ với góc nhỏ, khi $\sin\theta \approx \theta$, đây mới là phương trình tuyến tính của @sec:sod-damped. Chu kì chính xác, tính ở @sec:ser-pendulum, tăng theo biên độ. Ở biên độ \qty{10}{\degree}, chu kì bằng 1,0019 lần chu kì của dao động nhỏ, ở \qty{30}{\degree} bằng 1,0174 lần và ở \qty{90}{\degree} bằng 1,1803 lần. Cưỡng bức con lắc mạnh gấp đôi thì biên độ không tăng gấp đôi. Đáp ứng với hai lực cũng không cộng lại được.

Con lắc không phải là trường hợp hiếm. Lò xo bị kéo quá giới hạn đàn hồi có độ cứng thay đổi theo độ lớn của chuyển động. Sợi dây chun, không khí trong chiếc loa mở to và tụ điện có điện áp gần mức định danh cũng vậy. Với những hệ này, đường cong cộng hưởng phụ thuộc vào độ lớn của lực cưỡng bức, và đỉnh nghiêng về một phía. Lực ở một tần số còn gây ra cả chuyển động ở các bội số của tần số đó. Mô hình tuyến tính là số hạng đầu trong chuỗi Taylor của lực quanh vị trí nghỉ, như ở Chương 2. Nó tốt khi số hạng kế tiếp còn nhỏ, và mọi kết quả của chương này đúng dưới điều kiện đó.

::: check chk:sod-superposition
1. Một dao động tử đáp ứng $2\cos(t - 0{,}1)$ với một lực cưỡng bức và $0{,}5\cos(4t - 3{,}0)$ với một lực khác. Trạng thái ổn định của nó là gì khi cả hai cùng tác dụng?
2. Vì sao nguyên lí chồng chất đúng cho phần chuyển tiếp cũng như cho trạng thái ổn định?
3. Một con lắc dao động với biên độ \qty{30}{\degree}. Chu kì của nó dài hơn chu kì của dao động nhỏ bao nhiêu phần trăm?
4. Nêu một lí do khiến chiếc loa ở âm lượng lớn không còn là một hệ tuyến tính.
:::
