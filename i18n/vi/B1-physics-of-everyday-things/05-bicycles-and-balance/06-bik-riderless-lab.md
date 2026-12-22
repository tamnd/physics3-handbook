---
title: "Thực hành: xe đạp tự chạy"
source: content/B1-physics-of-everyday-things/05-bicycles-and-balance/06-bik-riderless-lab.md
source_hash: "4f4bac2f"
translator: agent
reviewed_by: ""
---

Xe đạp của bạn có tự chạy được không, và ở những tốc độ nào? @sec:bik-self-stability đã tìm ra khoảng tốc độ đó cho xe đạp chuẩn từ các phương trình của nó. Trong bài thực hành này, bạn đẩy một chiếc xe đạp không người lái ở năm tốc độ rồi buông tay. Một điện thoại gắn trên khung ghi lại cách độ nghiêng dao động. Từ bản ghi, bạn tìm xem dao động lắc lớn dần hay tắt dần ở mỗi tốc độ.

::: lab lab:bik-riderless (Xe đạp không người lái) {kind=home kit=phone}
*Mục tiêu.* Tìm quãng đường xe đạp không người lái lăn được trước khi đổ, ở năm tốc độ. Từ tốc độ nghiêng, tìm chu kì của dao động lắc và tốc độ nó lớn dần hay tắt dần. Rồi tìm tốc độ tại đó nó chuyển từ kiểu này sang kiểu kia.

*Dụng cụ.* Một chiếc xe đạp cũ có chân chống gập lên được, lốp bơm căng. Một điện thoại có ứng dụng ghi con quay hồi chuyển, như phyphox, kẹp chắc trên khung. Một điện thoại thứ hai trên chân máy để quay phim từ phía sau. Phấn, thước dây dài ít nhất $\qty{10}{m}$, và một người bạn.

::: safety
Làm ở một bãi đỗ xe trống hoặc một sân kín không có xe cộ, trên mặt phẳng và nhẵn. Đánh dấu một đường chạy $\qty{30}{m}$ kết thúc ở bãi cỏ, hoặc đặt một tấm thảm hay một chiếc đệm ở cuối. Đội mũ bảo hiểm và đi giày đế chắc. Đừng chạy nhanh hơn mức bạn có thể dừng an toàn, và đừng đuổi theo xe sau khi buông tay. Người bạn đứng cách xa đường chạy về một bên, và chỉ giữ xe lại khi xe đã chậm hoặc đã đổ. Dùng một chiếc xe mà bạn không ngại bị trầy, và kiểm tra phanh và tay lái sau mỗi lần đổ.
:::

*Cách làm.* @fig:bik-lab-setup cho thấy cách bố trí. Dùng phấn kẻ một vạch thả, một vạch ở $\qty{2}{m}$ sau đó, rồi cứ $\qty{5}{m}$ một vạch tới cuối đường chạy. Kẹp điện thoại trên khung sao cho một trục của con quay hồi chuyển nằm dọc theo xe. Bật ghi, và bắt đầu quay phim.

1. Chỉ giữ xe ở yên, và đẩy xe thẳng dọc theo đường chạy.
2. Buông tay ở vạch thả. Đừng đẩy xe sang bên.
3. Đọc trên phim thời gian giữa vạch thả và vạch ở $\qty{2}{m}$ sau đó, rồi tìm tốc độ lúc thả.
4. Ghi lại chỗ xe đổ, hoặc xe có tới được cuối đường chạy hay không.
5. Đẩy năm lần, từ đi bộ nhanh tới chạy, khoảng 2 tới $\qty{6}{m/s}$.

::: figure fig:bik-lab-setup {fig=b1-05-lab-setup width=0.9}
Bài thực hành với xe đạp không người lái, nhìn từ trên xuống, không đúng tỉ lệ. Xe đạp được đẩy từ bên trái và được thả ở vạch thả; vạch thứ hai ở $\qty{2}{m}$ sau đó cho tốc độ. Các vạch phấn cách nhau $\qty{5}{m}$ cho quãng đường trước khi đổ, và đường chạy $\qty{30}{m}$ kết thúc ở bãi cỏ. Điện thoại kẹp trên khung ghi tốc độ nghiêng, và điện thoại trên chân máy sau vạch thả quay phim đường chạy. Người bạn đứng về một bên ở cuối đường.
:::

*Phân tích.* Trục con quay hồi chuyển dọc theo xe cho tốc độ nghiêng $\dot\phi$, tức tốc độ thay đổi của độ nghiêng. Trong dao động lắc, $\dot\phi$ đổi qua lại hai bên với chu kì $T_\mathrm{w}$. Lấy hai đỉnh cùng dấu, tại các thời điểm $t_1$ và $t_2$, có độ lớn $A_1$ và $A_2$. Khi đó $T_\mathrm{w} = t_2 - t_1$. Độ lớn thay đổi theo $e^{\sigma t}$, nên
$$ \sigma = \frac{\ln(A_2/A_1)}{T_\mathrm{w}} , \qquad \omega = \frac{2\pi}{T_\mathrm{w}} . $$ {#eq:bik-weave-rate}
$\sigma$ dương nghĩa là dao động lắc lớn dần, còn $\sigma$ âm nghĩa là nó tắt dần. So sánh $\sigma \pm i\omega$ với dao động lắc trên @fig:bik-eigenvalues. Xe chậm dần khi lăn, nên với mỗi lần đẩy hãy lấy tốc độ ở thời điểm giữa hai đỉnh.

*Bản ghi mẫu.* Bản ghi dưới đây là mô phỏng, không phải đo được. Nó lấy từ mô hình tuyến tính của xe đạp chuẩn, @eq:bik-benchmark, với một cú hích ngang lúc thả bằng $\qty{0.10}{rad/s}$ ở tốc độ nghiêng. Xe chậm dần với gia tốc $\qty{0.10}{m/s^2}$. Cả hai đều là giá trị mô hình. Xe đạp chuẩn mang một người lái cứng, nên xe không người lái có các tốc độ khác, nhưng cách làm vẫn vậy. Đổ nghĩa là nghiêng tới $30°$.

| Tốc độ lúc thả (m/s) | Quãng đường trước khi đổ (m) | Đỉnh đầu: $t_1$ (s); $A_1$ (°/s) | Đỉnh cùng dấu kế tiếp: $t_2$ (s); $A_2$ (°/s) |
| --- | --- | --- | --- |
| 2,0 | 2,9 | | |
| 3,0 | 5,4 | | |
| 4,0 | 16,9 | 1,01; 7,64 | 3,24; 34,24 |
| 5,0 | không đổ trong $\qty{30}{m}$ | 0,68; 3,51 | 2,16; 1,36 |
| 6,0 | không đổ trong $\qty{30}{m}$ | 0,52; 2,53 | 1,62; 0,52 |

Ở $\qty{2}{m/s}$ và $\qty{3}{m/s}$ xe đổ trong vài mét, trước khi hết một lần lắc. Ở $\qty{4}{m/s}$ xe lắc vài lần, mỗi lần mạnh hơn, và đổ sau $\qty{16.9}{m}$. Ở 5 và $\qty{6}{m/s}$ các lần lắc tắt dần, và xe lăn tới cuối đường chạy (@fig:bik-lab-roll).

::: figure fig:bik-lab-roll {fig=b1-05-lab-roll width=0.9}
Bản ghi mô phỏng của tốc độ nghiêng $\dot\phi$ theo thời gian sau khi thả. Hình cho thấy các lần thả ở 4, 5 và $\qty{6}{m/s}$ của bản ghi mẫu. Ở $\qty{4}{m/s}$ dao động lớn dần; ở 5 và $\qty{6}{m/s}$ nó tắt dần, nhanh hơn ở $\qty{6}{m/s}$. Các chấm đánh dấu các đỉnh trong bảng. Bản ghi là mô phỏng, không phải đo được.
:::

Dao động lắc ở $\qty{4}{m/s}$. $T_\mathrm{w} = \qty{3.24}{s} - \qty{1.01}{s} = \qty{2.23}{s}$, và $A_2/A_1 = 34{,}24/7{,}64 = 4{,}482$. Theo @eq:bik-weave-rate,
$$ \sigma = \frac{\ln 4.482}{\qty{2.23}{s}} = \frac{1.500}{\qty{2.23}{s}} = \qty{0.673}{s^{-1}} , \qquad \omega = \frac{2\pi}{\qty{2.23}{s}} = \qty{2.82}{s^{-1}} . $$
Thời điểm giữa hai đỉnh là $\qty{2.13}{s}$, khi tốc độ là $\qty{4.0}{m/s} - \qty{0.10}{m/s^2} \times \qty{2.13}{s} = \qty{3.79}{m/s}$.

Dao động lắc ở 5 và $\qty{6}{m/s}$. Làm tương tự, $T_\mathrm{w} = \qty{1.48}{s}$ và $A_2/A_1 = 0{,}3875$ cho $\sigma = -0{,}948/\qty{1.48}{s} = \qty{-0.641}{s^{-1}}$ và $\omega = \qty{4.25}{s^{-1}}$, ở $\qty{4.86}{m/s}$. Còn $T_\mathrm{w} = \qty{1.10}{s}$ và $A_2/A_1 = 0{,}2055$ cho $\sigma = -1{,}582/\qty{1.10}{s} = \qty{-1.438}{s^{-1}}$ và $\omega = \qty{5.71}{s^{-1}}$, ở $\qty{5.89}{m/s}$.

*Mô hình.* @eq:bik-eigen cho dao động lắc của xe đạp chuẩn là $0{,}716 \pm 2{,}874i$ ở $\qty{3.79}{m/s}$, $-0{,}646 \pm 4{,}258i$ ở $\qty{4.86}{m/s}$ và $-1{,}453 \pm 5{,}727i$ ở $\qty{5.89}{m/s}$, tính bằng $\unit{s^{-1}}$. Bản ghi khớp với các giá trị này trong khoảng 6 phần trăm. Nó không thể khớp hoàn toàn, vì tốc độ thay đổi trong một lần lắc, và đỉnh đầu vẫn còn chứa một phần các chuyển động khác. Bản ghi thật có nhiễu của con quay hồi chuyển và chỗ gồ ghề của mặt đất. Nó cũng có thể cho thấy xe thật khác mô hình, vì lốp xe không mỏng và các bộ phận không cứng. Dấu của $\sigma$ đổi giữa $\qty{3.79}{m/s}$ và $\qty{4.86}{m/s}$, gần tốc độ lắc $v_\mathrm{w} = \qty{4.29}{m/s}$ của @sec:bik-self-stability.

*Câu hỏi.* Ở tốc độ nào trong năm tốc độ của bạn thì xe tới được cuối đường chạy? $\sigma$ đổi dấu giữa hai tốc độ nào? Đặt một túi $\qty{10}{kg}$ lên giá chở hàng phía sau và lặp lại một lần đẩy: chu kì và $\sigma$ có thay đổi không?
:::

Bài thực hành cho các con số mà các bài tập dùng. Trong bản ghi mẫu, dao động lắc lớn dần với $\sigma = \qty{0.673}{s^{-1}}$ ở $\qty{3.79}{m/s}$, và tắt dần với $\sigma = \qty{-0.641}{s^{-1}}$ ở $\qty{4.86}{m/s}$ và $\qty{-1.438}{s^{-1}}$ ở $\qty{5.89}{m/s}$. Xe đạp không người lái chỉ tự ổn định trong một khoảng tốc độ. Hai đỉnh của tốc độ nghiêng là đủ để biết một lần đẩy nằm ở phía nào của tốc độ lắc.
