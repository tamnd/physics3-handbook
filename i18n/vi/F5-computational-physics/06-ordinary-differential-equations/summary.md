---
title: Tóm tắt
source: content/F5-computational-physics/06-ordinary-differential-equations/summary.md
source_hash: "f30914c1"
translator: agent
reviewed_by: ""
---

- Năm 1758, Clairaut, Lalande và Lepaute tính tay ngày trở lại của sao chổi Halley, có kể đến lực hút của Sao Mộc và Sao Thổ. Sao chổi 2P/Encke, được theo dõi trong mười năm và so với lịch thiên văn của JPL Horizons, là phép thử cho chương trình của chương này.
- Một phương trình chuyển động cấp $n$ trở thành một hệ cấp một, @eq:ode-system, với trạng thái gồm ẩn và $n - 1$ đạo hàm đầu tiên của nó. Con lắc @eq:ode-pendulum có trạng thái gồm 2 số, còn sao chổi cùng Mặt Trời và tám hành tinh có trạng thái gồm 60 số.
- Nếu $\mathbf{f}$ liên tục và thoả mãn điều kiện Lipschitz @eq:ode-lipschitz gần điểm đầu, thì bài toán giá trị ban đầu có đúng một nghiệm trên một khoảng nào đó. Thiếu điều kiện này, $y' = 3y^{2/3}$ có hai nghiệm xuất phát từ 0. Có điều kiện này, khoảng ấy vẫn có thể kết thúc, như với $y' = y^2$.
- Phương pháp Euler @eq:ode-euler đi theo độ dốc ở đầu mỗi bước. Sai số của một bước là $h^2\mathbf{y}''/2$. Nếu $\mathbf{f}$ thoả mãn @eq:ode-lipschitz và $|\mathbf{y}''|$ bị chặn, thì sai số toàn cục tuân theo @eq:ode-euler-bound, có bậc 1.
- Với dao động tử, phương pháp Euler nhân năng lượng với $1 + h^2$ sau mỗi bước, @eq:ode-euler-growth. Với bước một ngày, sau một chu kì nó đưa sao chổi Encke từ điểm cận nhật ra cách Mặt Trời 12,09 au. Ngay cả 77 248 bước vẫn để sao chổi cách Mặt Trời 0,79 au.
- Phương pháp điểm giữa @eq:ode-midpoint lấy độ dốc tại nửa bước. Kết quả của nó khớp với chuỗi Taylor đến số hạng $h^2$, nên nó có bậc 2 với hai lần tính độ dốc mỗi bước.
- RK4, @eq:ode-rk4, lấy bốn độ dốc với các trọng số 1, 2, 2 và 1 chia cho 6. Khi $\mathbf{f}$ chỉ phụ thuộc vào $t$, nó chính là quy tắc Simpson. Với $y' = \lambda y$, nó nhân $y_n$ với chuỗi Taylor của $e^{h\lambda}$ cắt sau luỹ thừa bậc bốn, @eq:ode-rk4-linear.
- Giả sử $\mathbf{f}$ có các đạo hàm liên tục đến cấp 4 và thoả mãn điều kiện Lipschitz. Khi đó sai số của RK4 tại một thời điểm cố định không vượt quá $C h^4$. Với dao động tử, giảm bước một nửa làm sai số của ba phương pháp giảm khoảng 2, 4 và 16 lần. Với $h = 0{,}1$, RK4 lệch $3{,}9 \times 10^{-6}$ tại $t = 10$, còn phương pháp Euler lệch 0,57.
- Với cùng chi phí, RK4 thắng: trên quỹ đạo của sao chổi Encke, 4828 lần tính độ dốc cho sai số $5{,}4 \times 10^{-4}$ au với RK4 và 0,195 au với phương pháp điểm giữa. Một bước cố định để đạt $10^{-8}$ của $a$ cần khoảng 14 200 bước RK4.
- Tại điểm cận nhật, sao chổi Encke chuyển động nhanh gấp 12 lần so với tại điểm viễn nhật, nên trên phần lớn quỹ đạo một bước cố định là lãng phí. Phép chia đôi bước ước lượng sai số của một bước bằng @eq:ode-doubling, với số chia $2^4 - 1 = 15$. Trên quỹ đạo, ước lượng này khớp với sai số thật đến 0,1 phần trăm.
- Bước mới @eq:ode-new-step tăng hoặc giảm theo căn bậc năm của $\mathrm{Tol}/\mathrm{err}$, với hệ số an toàn 0,9. Một bước có ước lượng vượt quá dung sai sẽ được làm lại với bước ngắn hơn.
- Với $\mathrm{Tol} = 10^{-10}$, các bước kéo dài từ 0,374 ngày tại điểm cận nhật đến 28,4 ngày tại điểm viễn nhật. Để đạt $10^{-8}$ của $a$, bước thích nghi cần số lần tính độ dốc ít hơn 12 lần so với bước cố định. Mỗi lần giảm dung sai mười lần, số bước tăng theo thừa số $10^{1/5} = 1{,}58$.
- Dung sai chặn sai số của từng bước, chứ không chặn sai số ở cuối. Sau một vòng quỹ đạo, sai số ấy, tính theo phần của $a$, lớn gấp 650 đến 830 lần dung sai. Tính bằng au, nó lớn gấp 1440 đến 1840 lần, vì $a = 2{,}218$ au (@exr:ode-tol-steps). Các sai số cộng dồn, và một sai số về năng lượng làm lệch chu kì. Chạy lại lần thứ hai với dung sai nhỏ hơn mười lần sẽ đo được sai số đó.
- Các thư viện ước lượng sai số bằng một cặp công thức lồng nhau bậc 4 và bậc 5, chẳng hạn cặp của Dormand và Prince. Bước thích nghi cũng thu ngắn lại khi đi gần một hành tinh, nơi thang thời gian là khoảng cách chia cho tốc độ tương đối.
- Bismut-214 và poloni-214, @eq:ode-bipo, phân rã với các tốc độ chênh nhau $7{,}30 \times 10^6$ lần. Sau 5 ms, poloni bám theo bismut với tỉ số cố định @eq:ode-bipo-ratio, và nghiệm biến đổi trên thang thời gian 1723 s.
- Với một hệ tuyến tính, một bước Runge-Kutta hiện nhân mỗi mode với hệ số $R(h\lambda)$ của nó, và mỗi hệ số phải nằm trong $[-1; 1]$. Khi đó phương pháp Euler cần $h \le 2/\lambda_\mathrm{Po}$, @eq:ode-euler-limit, còn RK4 cần $h \le 2{,}785/\lambda_\mathrm{Po}$. Một giờ tốn $7{,}63 \times 10^6$ và $5{,}48 \times 10^6$ bước. Với bước 0,48 ms thay cho 0,46 ms, phương pháp Euler cho lượng poloni âm.
- Một phương trình là cứng khi độ ổn định, chứ không phải độ chính xác, quyết định bước của một phương pháp hiện. Miền ổn định của mọi phương pháp hiện đều bị chặn, vì $R(z)$ của nó là một đa thức.
- Bước Euler ẩn @eq:ode-implicit lấy độ dốc ở cuối bước. Với $y' = \lambda y$, nó nhân với $1/(1 - z)$, @eq:ode-implicit-factor, có độ lớn không quá 1 với mọi $z$ có phần thực không lớn hơn 0. Nó ổn định A, và xoá một quá trình phân rã nhanh chỉ trong một bước. Với một hệ tuyến tính, mỗi bước giải $(I - hA)\mathbf{y}_{n+1} = \mathbf{y}_n$, còn với một hệ phi tuyến, nó cần đến phương pháp Newton.
- Với các bước 600 s, dài gấp 1,27 triệu lần giới hạn của phương pháp Euler, bước ẩn vẫn cho nghiệm giảm dần. Nó có bậc 1: bismut lệch 3,6 phần trăm với bước 60 s và 35 phần trăm với bước 600 s, và poloni có cùng sai số phần trăm. Bài toán sao chổi không cứng: độ chính xác quyết định các bước của nó.
- Sao chổi tuân theo @eq:ode-nbody, với phần đóng góp của các hành tinh @eq:ode-planet-pull, khí phụt @eq:ode-jets và tương đối tính @eq:ode-gr. Gần điểm cận nhật, Mặt Trời hút mạnh hơn Sao Kim 780 000 lần, và lực đẩy của khí phụt bằng $3{,}55 \times 10^{-7}$ lực hút ấy. Vào tháng 1 năm 2022, phần của Sao Mộc là 1,86 phần trăm.
- Sau mười năm, với dung sai $10^{-12}$, sai số là 42 triệu km khi chỉ có riêng Mặt Trời. Sao Mộc và Sao Thổ đưa nó xuống 1,45 triệu km, và cả tám hành tinh đưa xuống 25 741 km. Khí phụt đưa nó xuống 1132 km và tương đối tính xuống 114 km. Phần lớn sai số nằm dọc theo quỹ đạo: ở cuối, sao chổi tính được đến muộn 3,1 s. Horizons biết sao chổi tới mức 96 đến 476 km.
- Trong bài thực hành, bỏ bất kì hành tinh nào cũng để lại ít nhất 2954 km, và thứ hạng không theo độ lớn của các lực hút. Với các bước ngắn hơn, sai số giảm tới một sàn 2 đến 3 km, là chênh lệch giữa mô hình này và mô hình của Horizons. Vậy 114 km gần như toàn bộ là sai số của các bước.
- Với mô hình đầy đủ, các bước cố định 0,125 ngày kết thúc ở mức lệch 4 km với 116 800 lần tính độ dốc, so với 13 km với 121 968 lần của bước thích nghi. Bộ giải đo sai số của cả trạng thái, nên Sao Thuỷ giữ bước trong khoảng từ 0,38 đến 0,80 ngày. Số bước tỉ lệ với độ dài của trạng thái mũ $-1/5$.
- Một phương trình cứng không nhất thiết biến đổi nhanh, và một lực yếu hơn lực hấp dẫn cả triệu lần vẫn có thể đáng kể. Bước thích nghi có thể tốn kém hơn bước cố định. Sự khớp với một lịch thiên văn kiểm tra chương trình, chứ không kiểm tra bầu trời.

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
| $\mathbf{k}_i$ | các độ dốc trong một bước của một phương pháp Runge-Kutta, $i = 1$ đến 4 | @sec:ode-runge-kutta |
| $\lambda$, $z$ | hệ số của $y' = \lambda y$, và $z = h\lambda$ | @sec:ode-runge-kutta |
| $\mathbf{y}_\mathrm{one}$, $\mathbf{y}_\mathrm{two}$ | kết quả của một bước và của hai nửa bước | @sec:ode-adaptive |
| $\mathbf{C}$ | hằng số của số hạng chính trong sai số của một bước | @sec:ode-adaptive |
| $\mathrm{Tol}$ | dung sai cho sai số của một bước | @sec:ode-adaptive |
| $\mathrm{err}$ | sai số ước lượng của một bước, so với trạng thái | @sec:ode-adaptive |
| $N_\mathrm{Bi}$ | số nguyên tử bismut-214, tính theo phần của lượng bismut lúc đầu | @sec:ode-stiff |
| $N_\mathrm{Po}$ | số nguyên tử poloni-214, tính theo phần của lượng bismut lúc đầu | @sec:ode-stiff |
| $\lambda_\mathrm{Bi}$ | hằng số phân rã của bismut-214 | @sec:ode-stiff |
| $\lambda_\mathrm{Po}$ | hằng số phân rã của poloni-214 | @sec:ode-stiff |
| $P$ | giá trị của poloni mà một bước của phương pháp Euler giữ nguyên | @sec:ode-stiff |
| $R(z)$ | hệ số mà một bước nhân vào $y_n$ khi $y' = \lambda y$ | @sec:ode-stiff |
| $GM_j$ | tham số hấp dẫn của vật $j$ | @sec:ode-comet |
| $\mathbf{r}_j$ | vị trí của vật $j$ | @sec:ode-comet |
| $\mathbf{r}_\odot$ | vị trí của Mặt Trời | @sec:ode-comet |
| $\mathbf{a}_j$ | phần đóng góp của hành tinh $j$ vào gia tốc của sao chổi so với Mặt Trời | @sec:ode-comet |
| $A_1$ | cường độ theo phương bán kính của lực đẩy khí phụt tại 1 au | @sec:ode-comet |
| $A_2$ | cường độ theo phương ngang của lực đẩy khí phụt tại 1 au | @sec:ode-comet |
| $g(r)$ | tốc độ phụt khí theo khoảng cách tới Mặt Trời, bằng 1 tại 1 au | @sec:ode-comet |
| $\hat{\mathbf{r}}$ | vectơ đơn vị hướng ra xa Mặt Trời | @sec:ode-comet |
| $\hat{\mathbf{t}}$ | vectơ đơn vị vuông góc với nó trong mặt phẳng quỹ đạo, về phía chuyển động | @sec:ode-comet |
| $c$ | tốc độ ánh sáng | @sec:ode-comet |
| $\mathbf{a}_\mathrm{jet}$ | gia tốc do khí phụt | @sec:ode-comet |
| $\mathbf{a}_\mathrm{GR}$ | gia tốc do tương đối tính | @sec:ode-comet |
