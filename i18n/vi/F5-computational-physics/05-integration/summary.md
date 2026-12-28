---
title: Tóm tắt
source: content/F5-computational-physics/05-integration/summary.md
source_hash: "f00bbd97"
translator: agent
reviewed_by: ""
---

- Một hệ dẫn đường quán tính lấy tích phân hai lần các gia tốc đo được. Một độ lệch nền $b$ trong các số đọc gây ra sai số vị trí $b t^2/2$. Độ lệch nền của chiếc điện thoại, 0,0163 m/s², sẽ trôi 106 km trong một giờ.
- Quy tắc hình thang @eq:qdr-trapezoid nối các giá trị bằng dây cung, còn quy tắc Simpson @eq:qdr-simpson dựng một parabol qua mỗi cặp khoảng. Quy tắc Simpson cần một số chẵn khoảng.
- Một khai triển Taylor quanh điểm giữa của khoảng cho sai số hình thang $h^3 f''/12$ trên mỗi khoảng. Nếu $f''$ liên tục trên $[a; b]$, sai số của quy tắc ghép là $(b - a)h^2 f''(\xi)/12$, @eq:qdr-trapezoid-error, bậc 2.
- Nếu $f''''$ liên tục, sai số Simpson là $(b - a)h^4 f''''(\xi)/180$, @eq:qdr-simpson-error, bậc 4. Không có các đạo hàm đó thì bậc giảm xuống. Với $\sqrt{x}$ trên $[0; 1]$, cả hai sai số đều giảm như $h^{3/2}$.
- Với $\int_0^\pi \sin x\,\mathrm{d}x$ và 4 khoảng, các sai số là $-0{,}1039$ và $+0{,}00456$. Mỗi lần tăng gấp đôi số khoảng, chúng giảm 4,00 và 16,0 lần.
- Hai bước cho phép ước lượng sai số mà không cần giá trị chính xác: $T(h/2) - I \approx (T(h) - T(h/2))/3$, @eq:qdr-two-step. Với quy tắc Simpson, số chia là 15. Với hàm sin, ước lượng khớp với sai số thật tới khoảng 1 phần trăm khi dùng 4 và 8 khoảng.
- Nếu $f$ có đủ các đạo hàm liên tục, sai số hình thang là một chuỗi theo các lũy thừa chẵn của $h$, tức là công thức Euler-Maclaurin @eq:qdr-euler-maclaurin. Các hằng số của nó chỉ phụ thuộc vào các đạo hàm cấp lẻ tại hai đầu đoạn.
- Một bước ngoại suy Richardson của quy tắc hình thang, @eq:qdr-richardson, chính là quy tắc Simpson. Bảng Romberg @eq:qdr-romberg khử thêm một lũy thừa chẵn ở mỗi cột. Với hàm sin, 33 giá trị cho sai số cỡ $10^{-12}$, so với $1{,}0 \times 10^{-6}$ của quy tắc Simpson.
- Với một hàm dưới dấu tích phân trơn và tuần hoàn trên đoạn, mọi hằng số của công thức Euler-Maclaurin đều bằng 0. Khi đó quy tắc hình thang hội tụ nhanh hơn mọi lũy thừa của $h$. Với tích phân lưỡng cực $Z = 2\pi I_0(1)$, nó đạt $1{,}3 \times 10^{-6}$ với 8 khoảng, còn quy tắc Simpson kém hơn ở mọi hàng.
- Một quy tắc với $n$ nút và $n$ trọng số tự do, @eq:qdr-gauss-form, có thể đúng chính xác với mọi đa thức bậc không quá $2n - 1$. Quy tắc hai điểm dùng $\pm 1/\sqrt3$ với các trọng số bằng 1.
- Các nút Gauss-Legendre là nghiệm của $P_n$, tìm từ hệ thức truy hồi @eq:qdr-legendre và phương pháp Newton. Các trọng số @eq:qdr-gauss-weights của quy tắc đều dương. Nếu $f$ có đạo hàm cấp $2n$ liên tục, sai số là @eq:qdr-gauss-error.
- Với hàm sin, 8 điểm Gauss đạt $4 \times 10^{-15}$. Quy tắc Gauss cần giá trị tại các nút riêng của nó, nên nó không hợp với các mẫu lấy ở những bước bằng nhau.
- Chu kì của con lắc, @eq:qdr-pendulum, có hàm dưới dấu tích phân vô hạn tại điểm quay lại. Sai số của quy tắc trung điểm chỉ giảm như $n^{-1/2}$, còn sai số Gauss giảm như $1/n$.
- Phép thế $\sin(\theta/2) = k\sin\varphi$ cho hàm dưới dấu tích phân trơn của @eq:qdr-pendulum-smooth. Ở 170°, chu kì bằng 2,4394 lần chu kì dao động nhỏ. Với 32 điểm, sai số Gauss là $4 \times 10^{-11}$, và quy tắc hình thang thắng quy tắc Simpson từ 16 khoảng trở đi.
- Một khoảng vô hạn, như trong tích phân Planck @eq:qdr-planck, có thể được cắt ở chỗ phần đuôi chắc chắn nhỏ. Nó cũng có thể được biến thành $[0; 1]$ bằng $x = u/(1 - u)$. Ở đây, cắt tại 30 đạt $4 \times 10^{-9}$, còn phép biến đổi cần 32 điểm để đạt $3 \times 10^{-6}$.
- Các tích phân tích lũy @eq:qdr-running cho vận tốc và vị trí từ các số đọc ở bước cố định. Sai số của chính quy tắc nhỏ so với sai số của các số đọc.
- Một độ lệch nền $b$ cộng thêm đúng $b t$ vào vận tốc và $b t^2/2$ vào vị trí, @eq:qdr-offset-drift. Một độ lệch nền đo từ $N_\mathrm{r}$ số đọc lúc đứng yên để lại độ bất định $\sigma/\sqrt{N_\mathrm{r}}$, và phần này vẫn trôi.
- Nhiễu độc lập $\sigma$ cho $\sigma_v = \sigma\sqrt{\Delta t\,t}$, @eq:qdr-noise-v, và $\sigma_x = \sigma\sqrt{\Delta t\,t^3/3}$, @eq:qdr-noise-x. Trong một giờ đứng yên, nhiễu của chiếc điện thoại cho khoảng 390 m, so với 106 km do độ lệch nền của nó.
- Độ lệch nền còn dư trôi nhiều hơn nhiễu khi chuyển động kéo dài hơn $\tfrac43$ khoảng thời gian đứng yên dùng để đo nó, @eq:qdr-drift-ratio. Tích phân lấy trung bình các sai số ngẫu nhiên, nên chính độ lệch nền mới làm hỏng nó.
- Trong bài thực hành, các số đọc mô phỏng của một chiếc điện thoại bị đẩy cho độ lệch nền $0{,}01626$ m/s² với $u = 0{,}00174$ m/s². Khi lấy tích phân trên toàn bộ bản ghi mà để nguyên độ lệch nền, vị trí đạt 0,486 m.
- Khi lấy tích phân từ lúc đứng yên tới lúc đứng yên, giữa 0,95 s và 1,70 s, các số đọc cho $x = 0{,}3627 \pm 0{,}0013$ m. Thước cho $0{,}363 \pm 0{,}002$ m. Vận tốc ở cuối là 0,0022 m/s, nằm trong độ bất định 0,0030 m/s của nó.
- Các bằng chứng của chương bác bỏ ba quan niệm sai. Quy tắc Simpson không phải lúc nào cũng tốt hơn quy tắc hình thang, và thêm điểm không phải lúc nào cũng có ích. Tích phân của dữ liệu có nhiễu trơn hơn chính dữ liệu.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $h$ | độ rộng của một khoảng | @sec:qdr-trapezoid |
| $n$ | số khoảng, hoặc số điểm của một quy tắc Gauss | @sec:qdr-trapezoid |
| $T(h)$ | quy tắc hình thang với bước $h$ | @sec:qdr-trapezoid |
| $S(h)$ | quy tắc Simpson với bước $h$ | @sec:qdr-trapezoid |
| $I$ | tích phân chính xác | @sec:qdr-trapezoid |
| $\xi$ | một điểm của đoạn trong công thức sai số | @sec:qdr-trapezoid |
| $c_j$ | hằng số của số hạng chứa $h^{2j}$ trong sai số hình thang | @sec:qdr-romberg |
| $T_{i,j}$ | phần tử ở hàng $i$ và cột $j$ của bảng Romberg | @sec:qdr-romberg |
| $Z$ | tích phân của thừa số Boltzmann của một lưỡng cực trên một vòng quay | @sec:qdr-romberg |
| $t_k$, $w_k$ | các nút và trọng số của một quy tắc trên $[-1; 1]$ | @sec:qdr-gauss |
| $P_n$ | đa thức Legendre bậc $n$ | @sec:qdr-gauss |
| $G_n$ | quy tắc Gauss-Legendre với $n$ điểm | @sec:qdr-gauss |
| $\theta_0$ | biên độ của con lắc | @sec:qdr-singular |
| $P$, $P_0$ | chu kì của con lắc, và chu kì dao động nhỏ của nó | @sec:qdr-singular |
| $k$ | môđun $\sin(\theta_0/2)$ | @sec:qdr-singular |
| $\varphi$ | biến mới, với $\sin(\theta/2) = k\sin\varphi$ | @sec:qdr-singular |
| $\Delta t$ | thời gian giữa hai số đọc | @sec:qdr-twice |
| $b$, $\hat b$ | độ lệch nền của gia tốc kế, và giá trị ước lượng của nó | @sec:qdr-twice |
| $e_i$ | sai số ngẫu nhiên của số đọc thứ $i$ | @sec:qdr-twice |
| $\sigma$ | độ lệch chuẩn của sai số ngẫu nhiên | @sec:qdr-twice |
| $\sigma_v$, $\sigma_x$ | độ lệch chuẩn của sai số vận tốc và sai số vị trí | @sec:qdr-twice |
| $N_\mathrm{r}$, $T_\mathrm{r}$ | số các số đọc lúc đứng yên, và thời gian của chúng | @sec:qdr-twice |
