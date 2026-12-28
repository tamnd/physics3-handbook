---
title: Tóm tắt
source: content/F5-computational-physics/06-ordinary-differential-equations/summary.md
source_hash: "5291cebb"
translator: agent
reviewed_by: ""
---

- Năm 1759, Clairaut, Lalande và Lepaute tính tay ngày trở lại của sao chổi Halley, có kể đến lực hút của Sao Mộc và Sao Thổ. Sao chổi 2P/Encke, được theo dõi trong mười năm và so với lịch thiên văn của JPL Horizons, là phép thử cho chương trình của chương này.
- Một phương trình chuyển động cấp $n$ trở thành một hệ cấp một, @eq:ode-system, với trạng thái gồm ẩn và $n - 1$ đạo hàm đầu tiên của nó. Con lắc @eq:ode-pendulum có trạng thái gồm 2 số, còn sao chổi cùng Mặt Trời và tám hành tinh có trạng thái gồm 60 số.
- Nếu $\mathbf{f}$ liên tục và thoả mãn điều kiện Lipschitz @eq:ode-lipschitz gần điểm đầu, thì bài toán giá trị ban đầu có đúng một nghiệm trên một khoảng nào đó. Thiếu điều kiện này, $y' = 3y^{2/3}$ có hai nghiệm xuất phát từ 0. Có điều kiện này, khoảng ấy vẫn có thể kết thúc, như với $y' = y^2$.
- Phương pháp Euler @eq:ode-euler đi theo độ dốc ở đầu mỗi bước. Sai số của một bước là $h^2\mathbf{y}''/2$. Nếu $\mathbf{f}$ thoả mãn @eq:ode-lipschitz và $|\mathbf{y}''|$ bị chặn, thì sai số tích luỹ tuân theo @eq:ode-euler-bound, có bậc 1.
- Với dao động tử, phương pháp Euler nhân năng lượng với $1 + h^2$ sau mỗi bước, @eq:ode-euler-growth. Với bước một ngày, sau một chu kì nó đưa sao chổi Encke từ điểm cận nhật ra cách Mặt Trời 12,09 au. Ngay cả 77 248 bước vẫn để sao chổi cách Mặt Trời 0,79 au.
- Phương pháp điểm giữa @eq:ode-midpoint lấy độ dốc tại nửa bước. Kết quả của nó khớp với chuỗi Taylor đến số hạng $h^2$, nên nó có bậc 2 với hai lần tính độ dốc mỗi bước.
- RK4, @eq:ode-rk4, lấy bốn độ dốc với các trọng số 1, 2, 2 và 1 chia cho 6. Khi $\mathbf{f}$ chỉ phụ thuộc vào $t$, nó chính là quy tắc Simpson. Với $y' = \lambda y$, nó nhân $y_n$ với chuỗi Taylor của $e^{h\lambda}$ cắt sau luỹ thừa bậc bốn, @eq:ode-rk4-linear.
- Giả sử $\mathbf{f}$ có các đạo hàm liên tục đến cấp 4 và thoả mãn điều kiện Lipschitz. Khi đó sai số của RK4 tại một thời điểm cố định không vượt quá $C h^4$. Với dao động tử, giảm bước một nửa làm sai số của ba phương pháp giảm khoảng 2, 4 và 16 lần. Với $h = 0{,}1$, RK4 lệch $3{,}9 \times 10^{-6}$ tại $t = 10$, còn phương pháp Euler lệch 0,57.
- Với cùng chi phí, RK4 thắng: trên quỹ đạo của sao chổi Encke, 4828 lần tính độ dốc cho sai số $5{,}4 \times 10^{-4}$ au với RK4 và 0,195 au với phương pháp điểm giữa. Một bước cố định để đạt $10^{-8}$ của $a$ cần khoảng 14 200 bước RK4.
- Tại điểm cận nhật, sao chổi Encke chuyển động nhanh gấp 12 lần so với tại điểm viễn nhật, nên trên phần lớn quỹ đạo một bước cố định là lãng phí. Phép chia đôi bước ước lượng sai số của một bước bằng @eq:ode-doubling, với số chia $2^4 - 1 = 15$. Trên quỹ đạo, ước lượng này khớp với sai số thật đến 0,1 phần trăm.
- Bước mới @eq:ode-new-step tăng hoặc giảm theo căn bậc năm của $\mathrm{Tol}/\mathrm{err}$, với hệ số an toàn 0,9. Một bước có ước lượng vượt quá dung sai sẽ được làm lại với bước ngắn hơn.
- Với $\mathrm{Tol} = 10^{-10}$, các bước kéo dài từ 0,374 ngày tại điểm cận nhật đến 28,4 ngày tại điểm viễn nhật. Để đạt $10^{-8}$ của $a$, bước thích nghi cần số lần tính độ dốc ít hơn 12 lần so với bước cố định. Mỗi lần giảm dung sai mười lần, số bước tăng theo thừa số $10^{1/5} = 1{,}58$.
- Dung sai chặn sai số của từng bước, chứ không chặn sai số ở cuối. Sau một vòng quỹ đạo, sai số ấy, tính theo phần của $a$, lớn gấp 650 đến 830 lần dung sai. Các sai số cộng dồn, và một sai số về năng lượng làm lệch chu kì. Chạy lại lần thứ hai với dung sai nhỏ hơn mười lần sẽ đo được sai số đó.
- Các thư viện ước lượng sai số bằng một cặp công thức lồng nhau bậc 4 và bậc 5, chẳng hạn cặp của Dormand và Prince. Bước thích nghi cũng thu ngắn lại khi đi gần một hành tinh, nơi thang thời gian là khoảng cách chia cho tốc độ tương đối.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathbf{y}$ | trạng thái, vectơ của các ẩn | @sec:ode-first-order |
| $\mathbf{f}(t, \mathbf{y})$ | độ dốc, vế phải của hệ | @sec:ode-first-order |
| $t_0$, $\mathbf{y}_0$ | thời điểm và trạng thái ban đầu | @sec:ode-first-order |
| $L$ | hằng số Lipschitz | @sec:ode-first-order |
| $h$ | bước thời gian | @sec:ode-first-order |
| $t_n$, $\mathbf{y}_n$ | thời điểm và trạng thái tính được sau $n$ bước | @sec:ode-first-order |
| $\mu$ | $GM$ của Mặt Trời | @sec:ode-first-order |
| $q$ | khoảng cách cận nhật $a(1 - e)$ | @sec:ode-first-order |
| $\mathbf{k}_1, \dots, \mathbf{k}_4$ | các độ dốc trong một bước của một phương pháp Runge–Kutta | @sec:ode-runge-kutta |
| $\lambda$, $z$ | hệ số của $y' = \lambda y$, và $z = h\lambda$ | @sec:ode-runge-kutta |
| $\mathbf{y}_\mathrm{one}$, $\mathbf{y}_\mathrm{two}$ | kết quả của một bước và của hai nửa bước | @sec:ode-adaptive |
| $\mathbf{C}$ | hằng số của số hạng chính trong sai số của một bước | @sec:ode-adaptive |
| $\mathrm{Tol}$ | dung sai cho sai số của một bước | @sec:ode-adaptive |
| $\mathrm{err}$ | sai số ước lượng của một bước, so với trạng thái | @sec:ode-adaptive |
