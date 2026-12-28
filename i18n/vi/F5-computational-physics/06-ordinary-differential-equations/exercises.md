---
title: Bài tập
source: content/F5-computational-physics/06-ordinary-differential-equations/exercises.md
source_hash: "efab002d"
translator: agent
reviewed_by: ""
---

## Hệ phương trình và phương pháp Euler

::: exercise exr:ode-predict-check {level=1 kind=context}
Hãy quay lại các dự đoán của bạn ở đầu chương. (a) Sau một vòng quỹ đạo, phương pháp Euler với bước một ngày đặt sao chổi Encke ở đâu? Vì sao sai số lại đẩy sao chổi ra xa? (b) Khi bước của RK4 giảm một nửa, sai số của nó giảm bao nhiêu lần, với dao động tử của @ex:ode-oscillator và với quỹ đạo của sao chổi Encke? (c) Với dung sai $10^{-10}$, bước thích nghi dài nhất dài hơn bước ngắn nhất bao nhiêu lần? (d) Phương pháp Euler cần bao nhiêu bước để theo bismut-214 và poloni-214 trong một giờ? Chất nào trong hai chất quyết định con số ấy?
:::

::: exercise exr:ode-drag {level=1 kind=computation}
Một quả bóng được ném với vận tốc $(10, 10)$ m/s, theo phương ngang và lên trên. Nó chịu lực cản $-(k/m)|\mathbf{v}|\mathbf{v}$ với $k/m = 0{,}01\ \mathrm{m^{-1}}$, và $g = 9{,}81\ \mathrm{m/s^2}$. (a) Viết chuyển động của nó thành một hệ cho trạng thái $(x, z, v_x, v_z)$. (b) Thực hiện một bước Euler dài 0,1 s từ gốc toạ độ. (c) So sánh $v_z$ với bước khi không có lực cản.
:::

::: exercise exr:ode-blowup {level=2 kind=derivation}
Xét $y' = y^2$ với $y(0) = 1$. (a) Tách biến và tìm $y(t)$. Nghiệm trở nên vô hạn ở đâu? (b) Chứng tỏ rằng $f(y) = y^2$ thoả mãn điều kiện Lipschitz trên $|y| \le Y$ với $L = 2Y$. Vì sao định lí ở @sec:ode-first-order vẫn để nghiệm bùng nổ? (c) Phương pháp Euler với $h = 0{,}1$; 0,01 và 0,001 cho $y(1) = 6{,}13$; 30,4 và 193. Các con số này cho bạn biết điều gì, và làm sao một chương trình có thể nhận ra trục trặc?
:::

::: exercise exr:ode-euler-energy {level=2 kind=derivation}
(a) Dùng @eq:ode-euler-growth để chứng tỏ rằng sau thời gian $T$, phương pháp Euler nhân biên độ của dao động tử với $(1 + h^2)^{T/(2h)}$. Chứng tỏ rằng với bước ngắn, thừa số này gần bằng $e^{hT/2}$. (b) Bước nào giữ cho biên độ tăng dưới 1 phần trăm sau mười chu kì, $T = 20\pi$? Khi đó cần bao nhiêu bước? (c) Mỗi bước, RK4 làm biên độ giảm khoảng $h^6/144$. Bước nào giữ phần hao hụt ấy dưới 1 phần trăm trong cùng khoảng thời gian, và khi đó cần bao nhiêu bước?
:::

## Các phương pháp Runge-Kutta

::: exercise exr:ode-heun {level=2 kind=derivation}
Phương pháp Heun lấy $k_1 = f(t_n, y_n)$, $k_2 = f(t_n + h, y_n + h k_1)$ và $y_{n+1} = y_n + h(k_1 + k_2)/2$. (a) Dùng phép khai triển ở @sec:ode-runge-kutta, chứng tỏ rằng phương pháp này có bậc 2. (b) Nó trở thành gì khi $f$ chỉ phụ thuộc vào $t$? (c) Chứng tỏ rằng với $y' = \lambda y$, nó nhân $y_n$ với $1 + z + z^2/2$, giống như phương pháp điểm giữa.
:::

::: exercise exr:ode-rk4-stability {level=3 kind=derivation}
Với $y' = \lambda y$, RK4 nhân $y_n$ với thừa số $R(z)$ của @eq:ode-rk4-linear, trong đó $z = h\lambda$. (a) Lấy $\lambda < 0$, tức một quá trình suy giảm. Chứng tỏ rằng $R(-2) = 1/3$ và $R(-3) = 1{,}375$. Tìm giá trị $z$ âm nhất mà $|R(z)| \le 1$, chính xác đến ba chữ số. (b) Với dao động tử, $z = ih$. Chứng tỏ rằng RK4 làm biên độ giảm khi $h < 2\sqrt{2}$ và làm biên độ tăng khi $h > 2\sqrt{2}$. (c) Một quá trình suy giảm có tốc độ $1000\ \mathrm{s^{-1}}$. Bước dài nhất là bao nhiêu để RK4 không làm nghiệm tính được tăng lên?
:::

::: exercise exr:ode-order-measure {level=1 kind=computation}
Dùng bảng của RK4 và phương pháp điểm giữa trên quỹ đạo của sao chổi Encke ở @sec:ode-runge-kutta. (a) Tìm tỉ số giữa các sai số liên tiếp của phương pháp điểm giữa. Chúng cho thấy bậc nào? (b) Cần bao nhiêu bước cố định của RK4 để đạt sai số $10^{-10}$ au? (c) Phương pháp điểm giữa cần bao nhiêu bước để đạt cùng sai số ấy?
:::

## Bước thích nghi

::: exercise exr:ode-doubling-order {level=2 kind=derivation}
(a) Lặp lại phép suy ra @eq:ode-doubling cho phương pháp điểm giữa, có sai số của một bước cỡ $h^3$. Số nào thay cho 15? Luỹ thừa nào thay cho $1/5$ trong @eq:ode-new-step? (b) Làm tương tự cho một phương pháp bậc $p$.
:::

::: exercise exr:ode-tol-steps {level=2 kind=computation}
Dùng bảng của `ExampleSolver` ở @sec:ode-adaptive. (a) Với mỗi dung sai, chia sai số ở cuối, tính bằng au, cho dung sai. Phần tóm tắt cho các tỉ số tương ứng khi sai số được tính theo phần của $a = 2{,}218$ au. Hãy đổi các tỉ số của bạn sang cách tính ấy. (b) Ước lượng dung sai và số bước cho sai số $10^{-10}$ au ở cuối. Một lượt chạy với $\mathrm{Tol} = 5{,}4 \times 10^{-14}$ cần 1123 bước được nhận và 2 bước bị loại, và kết thúc lệch $9{,}97 \times 10^{-11}$ au. (c) So sánh số lần tính độ dốc của nó với số lần tính độ dốc của bước cố định trong @exr:ode-order-measure (b).
:::

::: exercise exr:ode-energy-check {level=3 kind=context}
Trên một quỹ đạo Kepler, năng lượng trên một đơn vị khối lượng $E = v^2/2 - \mu/r$ và mômen động lượng trên một đơn vị khối lượng $L = x v_y - y v_x$ không đổi. (a) Chứng tỏ điều này từ $\mathbf{r}' = \mathbf{v}$ và $\mathbf{v}' = -\mu\mathbf{r}/r^3$. (b) RK4 với 1207 bước cố định theo sao chổi Encke từ điểm cận nhật. Trong mười ngày đầu, nó làm $E$ thay đổi $+7{,}4 \times 10^{-6}$ lần giá trị của chính nó, và $L$ thay đổi $-6 \times 10^{-8}$ lần. Sau đó cả hai giữ nguyên cho đến những ngày cuối. Theo định luật thứ ba của Kepler, chu kì tỉ lệ với $|E|^{-3/2}$. Chu kì của quỹ đạo tính được ngắn đi bao nhiêu? (c) Sao chổi kết thúc cách điểm cận nhật $5{,}4 \times 10^{-4}$ au, gần như hoàn toàn dọc theo quỹ đạo và vượt lên trước. Tốc độ của nó tại điểm cận nhật là 0,0401 au/ngày. Hãy giải thích sai số bằng kết quả của (b). (d) Trong những ngày cuối, khi lại gần điểm cận nhật, các bước lấy lại một nửa phần thay đổi của $E$. Vì sao chỉ kiểm tra $E$ ở cuối lại dễ gây hiểu lầm? (e) Một chương trình giữ $E$ và $L$ chính xác đến $10^{-12}$. Điều đó có chứng tỏ các vị trí của nó đúng không? Hãy nêu một lỗi mà phép kiểm tra này bỏ sót.
:::

## Phương trình cứng

::: exercise exr:ode-implicit-ratio {level=2 kind=derivation}
Gọi $\rho_n = N_{\mathrm{Po},n}/N_{\mathrm{Bi},n}$ là tỉ số sau $n$ bước Euler ẩn @eq:ode-implicit áp dụng cho @eq:ode-bipo với bước $h$. (a) Chứng tỏ rằng $\rho_{n+1} = \bigl[(1 + h\lambda_\mathrm{Bi})\rho_n + h\lambda_\mathrm{Bi}\bigr]/(1 + h\lambda_\mathrm{Po})$. (b) Chứng tỏ rằng tỉ số @eq:ode-bipo-ratio không đổi qua một bước, dù $h$ bằng bao nhiêu. (c) Chứng tỏ rằng mỗi bước nhân khoảng cách từ $\rho_n$ tới tỉ số ấy với $(1 + h\lambda_\mathrm{Bi})/(1 + h\lambda_\mathrm{Po})$. Tìm khoảng cách ấy, so với chính tỉ số, sau một bước 600 s xuất phát từ bismut tinh khiết. (d) Vì sao khi đó poloni có cùng sai số phần trăm với bismut?
:::

::: exercise exr:ode-trapezoid {level=3 kind=derivation}
Phương pháp hình thang lấy trung bình của các độ dốc ở hai đầu bước: $\mathbf{y}_{n+1} = \mathbf{y}_n + h\bigl[\mathbf{f}(t_n, \mathbf{y}_n) + \mathbf{f}(t_{n+1}, \mathbf{y}_{n+1})\bigr]/2$. (a) Chứng tỏ rằng với $y' = \lambda y$, phương pháp này nhân $y_n$ với $R(z) = (1 + z/2)/(1 - z/2)$. (b) Chứng tỏ rằng nó ổn định A. (c) Khai triển $R(z)$ theo luỹ thừa của $z$ và so với $e^z$. Phương pháp có bậc mấy? (d) Sáu bước 600 s xuất phát từ bismut tinh khiết cho $N_\mathrm{Bi} = 0{,}12107$, so với giá trị chính xác 0,12370, và $N_\mathrm{Po} = -1{,}20 \times 10^{-7}$, so với $1{,}69 \times 10^{-8}$. Tìm $R$ cho poloni, và giải thích cả hai kết quả. Bước Euler ẩn làm tốt hơn ở điểm nào?
:::

## Một sao chổi trong mười năm

::: exercise exr:ode-comet-pulls {level=1 kind=computation}
Dùng @tbl:ode-pulls. (a) Ngày 12 tháng 3 năm 2017, lực hút của Mặt Trời mạnh hơn lực hút của Sao Kim bao nhiêu lần? (b) Cộng phần đóng góp của mọi hành tinh trừ Sao Mộc vào tháng 1 năm 2022. Tổng ấy nhỏ hơn phần của Sao Mộc bao nhiêu lần? Vì sao tổng các độ lớn chỉ là một cận trên cho độ lớn của tổng? (c) Lực đẩy của khí phụt giảm đi bao nhiêu lần từ hàng thứ nhất sang hàng thứ hai? So sánh với số lần giảm của lực hút Mặt Trời.
:::

::: exercise exr:ode-gr-size {level=2 kind=derivation}
(a) Tại điểm cận nhật, $\mathbf{r}\cdot\mathbf{v} = 0$ và $v^2 = \mu(2/q - 1/a)$. Chứng tỏ rằng khi đó @eq:ode-gr bằng $\mu(2/q + 1/a)/c^2$ lần lực hút của Mặt Trời. (b) Tính giá trị này cho sao chổi Encke, với $q = 0{,}3392$ au, $a = 2{,}218$ au, $\mu = 2{,}959122 \times 10^{-4}\ \mathrm{au^3/day^2}$ và $c = 173{,}1446$ au/ngày. (c) Làm tương tự cho Sao Thuỷ, với $q = 0{,}3075$ au và $a = 0{,}3871$ au. Vì sao sau một thế kỉ, tương đối tính làm quỹ đạo của Sao Thuỷ quay nhiều hơn, dù hai số hạng có độ lớn gần nhau? (d) Khi không có khí phụt, tương đối tính đổi sai số sau mười năm từ 25 741 km thành 24 498 km. Khi có khí phụt, nó đổi sai số từ 1132 km thành 114 km. So sánh hai mức thay đổi tính bằng km. Vì sao trong trường hợp đầu, tương đối tính có vẻ vô ích?
:::

## Bài thực hành

::: exercise exr:ode-lab-cost {level=2 kind=computation}
Dùng @tbl:ode-cost. (a) Giữa các dung sai $10^{-12}$ và $10^{-13}$, sai số tỉ lệ với một luỹ thừa của số lần tính độ dốc. Tìm số mũ ấy, và số lần tính độ dốc cho sai số 100 km. (b) Làm tương tự cho các bước cố định 0,25 và 0,125 ngày. (c) Với 100 km, cách nào rẻ hơn, và rẻ hơn bao nhiêu? (d) Vì sao một luỹ thừa khớp qua 148 km và 4 km kém tin cậy hơn một luỹ thừa khớp qua 114 km và 13 km?
:::

::: exercise exr:ode-lab-norm {level=3 kind=context}
Bộ giải của @sec:ode-adaptive chia sai số của một bước cho độ dài của cả trạng thái. Lúc đầu, độ dài ấy là 37,83 au với mô hình đầy đủ, và 32,15 au khi không có Sao Thiên Vương. Với riêng Mặt Trời, nó là 1,398 au, và khi thêm Sao Mộc là 5,628 au. (a) Với một dung sai cố định, số bước phụ thuộc thế nào vào độ dài của trạng thái? (b) Từ 6461 bước của mô hình đầy đủ, hãy dự đoán số bước khi không có Sao Thiên Vương. Lượt chạy đi 6700 bước. (c) Từ 2121 bước với riêng Mặt Trời, hãy dự đoán số bước khi thêm Sao Mộc. Lượt chạy đi 1618 bước. Vì sao ở đây dự đoán khớp kém hơn? (d) Hãy đề xuất một cách đo sai số khiến bước đi theo sao chổi, và cho biết cách ấy tốn kém gì.
:::
