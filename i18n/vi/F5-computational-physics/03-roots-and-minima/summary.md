---
title: Tóm tắt
source: content/F5-computational-physics/03-roots-and-minima/summary.md
source_hash: "b87355c2"
translator: agent
reviewed_by: ""
---

- Sao chổi 2P/Encke quay quanh Mặt Trời mỗi 3,30 năm trên một elip có $e = 0{,}84709$. Dị thường trung bình $M = 2\pi(t - t_\mathrm{p})/P$ của nó tăng đều theo thời gian. Vị trí của nó suy ra từ dị thường tâm sai $E$ của phương trình Kepler @eq:rts-kepler. Không có công thức hữu hạn nào cho $E$ theo $M$, nên $E$ là nghiệm của @eq:rts-kepler-f.
- Một phương pháp giải $f(x) = 0$ tạo ra một dãy giá trị đoán. Hai câu hỏi dùng để xếp hạng các phương pháp: nó chắc chắn tới được nghiệm đến mức nào, và nó cần bao nhiêu lần tính $f$.
- Phương pháp chia đôi cần một khoảng chứa nghiệm $[a; b]$ trên đó $f$ liên tục, với $f(a)$ và $f(b)$ trái dấu. Khi đó định lí giá trị trung gian bảo đảm có một nghiệm trong khoảng. Mỗi bước tính $f$ tại trung điểm và giữ lại nửa khoảng có đổi dấu.
- Cận @eq:rts-bisect-bound đúng với mọi hàm $f$ liên tục có khoảng chứa nghiệm. Phương pháp chia đôi hội tụ tuyến tính, mỗi bước thêm một chữ số nhị phân, và @eq:rts-bisect-steps cho biết trước số bước.
- `Bisect` so sánh dấu mà không nhân, từ chối một khoảng không đổi dấu, và dừng khi giữa hai đầu mút không còn số dấu phẩy động nào. Không thể đạt một dung sai nhỏ hơn vài khoảng cách giữa các số dấu phẩy động gần nghiệm. Phương pháp chia đôi không tìm được nghiệm kép, nghiệm phức hay nghiệm của một hệ phương trình.
- Phương pháp Newton @eq:rts-newton bước tới chỗ tiếp tuyến cắt trục hoành, và cần $f'(x_n) \ne 0$. Với $x^2 - 2$, nó là quy tắc Babylon để tính $\sqrt2$.
- Nếu $f''$ liên tục gần nghiệm, các sai số tuân theo @eq:rts-newton-error. Thừa số tiến tới $C = f''(r)/(2f'(r))$, và số chữ số đúng tăng gấp đôi sau mỗi bước. Sự hội tụ được bảo đảm với điểm xuất phát thỏa mãn $K\lvert e_0 \rvert < 1$. Điều kiện là $f'$ không có không điểm trên một khoảng trải ra $\lvert e_0 \rvert$ về cả hai phía của $r$.
- Ở xa nghiệm, phương pháp Newton có thể thất bại: tại một tiếp tuyến nằm ngang, trong một chu trình, hoặc do chạy ra xa. Với phương trình Kepler có $e$ lớn, điểm xuất phát $\pm\pi$ của `Kepler` tránh được các thất bại này.
- Phương pháp dây cung @eq:rts-secant thay $f'(x_n)$ bằng hệ số góc qua hai điểm gần nhất, nên mỗi bước chỉ tốn một giá trị mới của $f$. Với các điều kiện của định luật Newton, sai số của nó tuân theo @eq:rts-secant-error. Định luật đó cho bậc $p = (1 + \sqrt5)/2 = 1{,}618$.
- Một cuộc đua công bằng phải đếm số lần tính hàm. Nếu tính $f'$ tốn bằng tính $f$, bậc của phương pháp Newton trên mỗi lần tính là $\sqrt2 = 1{,}414$. Vậy tính trên mỗi lần tính hàm, phương pháp dây cung nhanh hơn.
- Phương pháp dây cung không giữ khoảng chứa nghiệm, và đường thẳng của nó có thể nằm ngang ở xa nghiệm. `Safe` giữ một khoảng chứa nghiệm và chỉ nhận bước dây cung khi nó nằm bên trong. Nó chia đôi khi hai bước chưa làm khoảng giảm một nửa, nên cần nhiều nhất khoảng gấp ba số bước của phương pháp chia đôi. Phương pháp Brent thêm phép nội suy bậc hai ngược.
- Khi có khoảng chứa nghiệm mà không có đạo hàm, hãy dùng một cách phối hợp an toàn. Khi có điểm xuất phát tốt và đạo hàm rẻ, hãy dùng phương pháp Newton. Phương pháp chia đôi vẫn là phương án dự phòng, có chi phí biết được từ trước khi bắt đầu.
- Một cực tiểu được chặn bởi ba điểm $a < c < b$ với $f(c)$ nhỏ hơn $f(a)$ và $f(b)$. Lát cắt vàng đặt hai điểm bên trong tại các phần $1 - r$ và $r$ của khoảng chứa, với $r = 1/\varphi = 0{,}618034$ theo @eq:rts-golden. Mỗi lần tính giữ lại phần $0{,}618$ của khoảng chứa.
- Gần một cực tiểu, $f$ thay đổi theo bình phương khoảng cách. Một phép tìm kiếm so sánh các giá trị chỉ tìm được vị trí tới cỡ $\sqrt{\epsilon_\mathrm{m}\lvert f \rvert/f''}$, tám chữ số chứ không phải mười sáu. Trên thế Lennard-Jones @eq:rts-lj, lát cắt vàng dừng ở sai số $1{,}39 \times 10^{-9}$ của @eq:rts-min-floor.
- Phương pháp Newton trên $f'$, @eq:rts-newton-min, tìm vị trí cực tiểu với đủ độ chính xác khi $f''(x_\mathrm{m}) > 0$: bảy bước từ $r = 1$ tới được $r_\mathrm{m} = 2^{1/6}$ với sai số $2{,}2 \times 10^{-16}$. Nó tìm bất kì nghiệm nào của $f'$, nên cần một điểm xuất phát tại đó $f'' > 0$. Từ $r = 1{,}3$, bên kia điểm uốn, nó chạy ra xa.
- Hằng số Wien đến từ nghiệm $x = 4{,}965114231744277$ của @eq:rts-wien, đỉnh của định luật Planck @eq:rts-planck. Với $h$, $c$ và $k$ được SI cố định, $b = hc/(xk) = 2{,}8977719552 \times 10^{-3}$ m K là giá trị chính xác. Phép lặp điểm bất động $x \leftarrow g(x)$ hội tụ gần một nghiệm khi $\lvert g'(x) \rvert < 1$, hội tụ tuyến tính với hệ số $\lvert g'(x) \rvert$, ở đây là $0{,}0349$.
- Điểm L1 của hệ Mặt Trời và Trái Đất là nghiệm của điều kiện cân bằng @eq:rts-l1 trong hệ quy chiếu quay. Ước lượng Hill @eq:rts-hill cho khoảng chứa nghiệm, và `Safe` cho khoảng cách 1 497 621 km tính từ Trái Đất, gần hơn ước lượng $0{,}34$ phần trăm.
- Các mức năng lượng của một giếng thế hữu hạn là nghiệm của @eq:rts-well. Nhân với $\cos\xi$ hoặc $-\sin\xi$ sẽ khử các cực điểm, @eq:rts-well-smooth, và đặt một mức vào mỗi phần tư chu kì nằm dưới $z_0$, nên giếng có $\lceil 2z_0/\pi \rceil$ mức. Một giếng rộng $1{,}00$ nm và sâu $2{,}00$ eV có ba mức, thấp hơn các mức của giếng vô hạn từ 39 đến 46 phần trăm.
- Trong bài thực hành, góc của một vật bị kéo qua ròng rọc là nghiệm của điều kiện cân bằng mômen @eq:rts-hang trong $[0, \pi/2]$. Các số đọc mô phỏng bám theo nghiệm với căn quân phương của độ lệch là $0{,}97°$, còn $\tan\theta = M/m$ lệch tới 18°. Nghiệm dịch chuyển theo một đại lượng đầu vào theo @eq:rts-root-shift, cho độ không đảm bảo $0{,}395°$ của góc dự đoán tại $M = 100$ g. Chỉ có tỉ số $M/m$ xuất hiện, nên một sai số chung của cân triệt tiêu.
- Phần quan niệm sai sửa bốn ý nghĩ. Đổi dấu chưa chắc đã có nghiệm, và phương pháp Newton chưa chắc hội tụ nhanh. Cực tiểu không tìm được chính xác như nghiệm, và đáp số không có công thức chưa chắc chỉ là ước lượng.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $M$ | dị thường trung bình, $2\pi(t - t_\mathrm{p})/P$ | @sec:rts-bisection |
| $E$ | dị thường tâm sai | @sec:rts-bisection |
| $e$ | tâm sai của quỹ đạo | @sec:rts-bisection |
| $t_\mathrm{p}$ | thời điểm qua cận nhật | @sec:rts-bisection |
| $P$ | chu kì của quỹ đạo | @sec:rts-bisection |
| $r$ | một nghiệm của $f$ | @sec:rts-bisection |
| $a$, $b$ | hai đầu mút của một khoảng chứa nghiệm | @sec:rts-bisection |
| $\mathrm{tol}$ | dung sai mà tại đó phương pháp dừng | @sec:rts-bisection |
| $x_n$ | giá trị đoán sau $n$ bước | @sec:rts-bisection |
| $e_n$ | sai số $x_n - r$ của giá trị đoán | @sec:rts-newton |
| $C$ | hằng số $f''(r)/(2f'(r))$ của định luật sai số | @sec:rts-newton |
| $K$ | cận của $\lvert f'' \rvert/(2\lvert f' \rvert)$ gần nghiệm | @sec:rts-newton |
| $s_n$ | hệ số góc của dây cung qua hai điểm gần nhất | @sec:rts-secant |
| $p$ | bậc hội tụ | @sec:rts-secant |
| $x_\mathrm{m}$ | vị trí của một cực tiểu | @sec:rts-minima |
| $\varphi$ | tỉ số vàng, $(1 + \sqrt5)/2$ | @sec:rts-minima |
| $V$ | thế năng của một cặp nguyên tử | @sec:rts-minima |
| $\varepsilon$, $\sigma$ | độ sâu và kích thước của thế Lennard-Jones | @sec:rts-minima |
| $b$ | hằng số Wien, $\lambda_\mathrm{max}T$ | @sec:rts-physics |
| $\mu$ | khối lượng của vật nhỏ hơn chia cho tổng khối lượng | @sec:rts-physics |
| $z_0$ | độ mạnh $a\sqrt{2mV_0}/\hbar$ của một giếng thế hữu hạn | @sec:rts-physics |
| $\xi$, $\eta$ | $ka$ và $\kappa a$ trong một giếng thế hữu hạn | @sec:rts-physics |
| $\theta$ | góc của sợi dây so với phương thẳng đứng | @sec:rts-pendulum-lab |
| $d$ | khoảng cách từ điểm treo tới ròng rọc | @sec:rts-pendulum-lab |
