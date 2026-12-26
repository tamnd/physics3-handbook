---
title: Tóm tắt
source: content/F5-computational-physics/03-roots-and-minima/summary.md
source_hash: "99285305"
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
