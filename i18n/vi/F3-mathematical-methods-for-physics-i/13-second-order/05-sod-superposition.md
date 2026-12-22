---
title: Nguyên lí chồng chất
source: content/F3-mathematical-methods-for-physics-i/13-second-order/05-sod-superposition.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Một cây cầu cùng lúc chịu gió, xe cộ và bước chân, và một ăng-ten radio thu mọi đài trong tầm. Phương trình là tuyến tính, nên đáp số cho nhiều lực cưỡng bức là tổng các đáp số cho từng lực. Phần này phát biểu quy tắc, dùng nó cho hai lực cưỡng bức, chỉ tới một lực cưỡng bức gồm nhiều tần số, và nói quy tắc dừng lại ở đâu.

## Hai lực cưỡng bức

Gọi $x_1$ là một nghiệm của @eq:sod-driven với lực $F_1(t)$ ở vế phải và $x_2$ là một nghiệm với $F_2(t)$. Cộng hai phương trình: đạo hàm của tổng là tổng các đạo hàm, nên $x_1 + x_2$ là nghiệm của phương trình với lực $F_1 + F_2$. Đây là *nguyên lí chồng chất*. Nó đúng cho mọi phương trình tuyến tính, với bất kì lực nào, và nó đúng cho cả trạng thái ổn định lẫn phần chuyển tiếp. Với $F_1 = F_{01}\cos\omega_1 t$ và $F_2 = F_{02}\cos\omega_2 t$, mỗi trạng thái ổn định suy ra từ @eq:sod-steady-state với tần số riêng của nó, và trạng thái ổn định của cặp lực là
$$ x(t) = X(\omega_1)\cos(\omega_1 t - \varphi_1) + X(\omega_2)\cos(\omega_2 t - \varphi_2) . $$
Mỗi phần có biên độ và độ trễ pha mà đường cong cộng hưởng cho tại tần số của nó. Dao động tử cân các lực cưỡng bức theo đường cong của nó: một lực yếu gần $\omega_0$ có thể cho chuyển động lớn hơn một lực mạnh ở xa (@fig:sod-two-drives). Một dao động tử với $Q = 10$ chịu lực \qty{0.2}{N} ở $\omega_0$ và \qty{1.0}{N} ở $3\omega_0$, với một lò xo mà một lực tĩnh \qty{1}{N} kéo giãn \qty{1}{m}, dao động \qty{2.0}{m} ở tần số thứ nhất và \qty{0.125}{m} ở tần số thứ hai: lực yếu hơn cho chuyển động lớn gấp mười sáu lần. Một mạch cộng hưởng chọn ra một đài từ tổng của tất cả các đài theo cách này.

::: figure fig:sod-two-drives {fig=f3-13-two-drives width=1}
Một dao động tử với $\omega_0 = \qty{1}{s^{-1}}$, $k = \qty{1}{N/m}$ và $Q = 10$. (a) Lực $0{,}2\cos t + 1{,}0\cos 3t$ tính bằng newton (nét liền) và hai thành phần của nó (màu nhạt). (b) Trạng thái ổn định tính bằng mét: tổng (nét liền) của đáp ứng $2{,}0\cos(t - \pi/2)$ với thành phần thứ nhất và đáp ứng $0{,}125\cos(3t - \varphi_2)$ với thành phần thứ hai, với $\varphi_2 = \pi - \qty{0.0375}{rad}$ (màu nhạt). Chuyển động gần như là một dao động thuần ở $\omega_0$.
:::

## Một lực cưỡng bức có nhiều tần số

Quy tắc mở rộng cho bất kì số lực cưỡng bức nào. Một lực cưỡng bức lặp lại với chu kì $T$, như cú đẩy của một động cơ hay nhịp của một sóng vuông, có thể viết thành một tổng các hàm cosin và sin ở các tần số $2\pi n/T$, *chuỗi Fourier* của nó. Mỗi số hạng cho một trạng thái ổn định theo @eq:sod-steady-state, và tổng của chúng là trạng thái ổn định cho toàn bộ lực cưỡng bức. Chương 14 tìm các số hạng của chuỗi. Một dao động tử có $Q$ cao được cưỡng bức bởi một sóng vuông dao động gần như một hàm cosin thuần ở bội số nào của $2\pi/T$ nằm gần $\omega_0$, và đó là cách một mạch cộng hưởng tạo ra một âm sạch từ một âm thô.

## Giới hạn của tính tuyến tính

Nguyên lí chồng chất là một tính chất của phương trình, không phải của vật, và nó không còn đúng ngay khi phương trình thôi tuyến tính. Con lắc tuân theo $\ddot\theta + (g/\ell)\sin\theta = 0$, và chỉ với góc nhỏ, nơi $\sin\theta \approx \theta$, nó mới là phương trình tuyến tính của @sec:sod-damped. Chu kì của nó tăng theo biên độ: ở biên độ \qty{10}{\degree} nó bằng 1,0019 lần chu kì của dao động nhỏ, ở \qty{30}{\degree} bằng 1,0174 lần và ở \qty{90}{\degree} bằng 1,1803 lần, theo chu kì chính xác của @sec:ser-pendulum. Một con lắc được cưỡng bức mạnh hơn không dao động theo tỉ lệ, và hai lực cưỡng bức không cộng lại được.

Một lò xo bị kéo quá giới hạn đàn hồi, một sợi dây chun, không khí trong một chiếc loa ở âm lượng lớn và một tụ điện có điện áp gần mức định danh đều có độ cứng thay đổi theo độ lớn của chuyển động. Với chúng, đường cong cộng hưởng phụ thuộc vào lực cưỡng bức, đỉnh nghiêng về một phía, và một lực cưỡng bức ở một tần số tạo ra các chuyển động ở các bội số của nó. Mô hình tuyến tính là số hạng đầu tiên của một chuỗi Taylor của lực quanh vị trí nghỉ, như trong Chương 2, và nó tốt khi số hạng kế tiếp nhỏ. Đó là điều kiện để mọi kết quả của chương này đúng.

::: check chk:sod-superposition
1. Một dao động tử đáp ứng $2\cos(t - 0{,}1)$ với một lực cưỡng bức và $0{,}5\cos(4t - 3{,}0)$ với một lực khác. Trạng thái ổn định của nó là gì khi cả hai cùng tác dụng?
2. Vì sao nguyên lí chồng chất đúng cho phần chuyển tiếp cũng như cho trạng thái ổn định?
3. Một con lắc dao động với biên độ \qty{30}{\degree}. Chu kì của nó dài hơn chu kì của dao động nhỏ bao nhiêu phần trăm?
4. Nêu một lí do vì sao một chiếc loa ở âm lượng lớn không phải là một hệ tuyến tính.
:::
