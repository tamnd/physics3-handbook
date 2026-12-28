---
title: Bài tập
source: content/F5-computational-physics/07-hamiltonian-integrators/exercises.md
source_hash: "09431bd4"
translator: agent
reviewed_by: ""
---

## Không gian pha

::: exercise exr:ham-predict-check {level=1 kind=context}
Hãy quay lại các dự đoán của bạn ở đầu chương. (a) Trong một chu kì gồm 64 bước, phương pháp Euler làm năng lượng của dao động tử thay đổi bao nhiêu lần? Tính chất nào của bước Euler gây ra điều đó? (b) Sau một triệu chu kì với 64 bước mỗi chu kì, RK4 giữ lại bao nhiêu phần năng lượng? Vì sao sự hao hụt không dừng lại? (c) Năng lượng của phương pháp nhảy cóc nằm trong dải nào? (d) Chuyển động thật của một con lắc mang theo một đĩa các trạng thái. Diện tích của đĩa thay đổi ra sao?
:::

::: exercise exr:ham-hamilton-check {level=1 kind=derivation}
Một quả bóng khối lượng $m$ chuyển động lên xuống trong trường đều $g$, với độ cao $z$ và động lượng $p$. Năng lượng của nó là $H = p^2/(2m) + mgz$. (a) Viết các phương trình Hamilton, và kiểm tra rằng chúng cho định luật thứ hai của Newton. (b) Giải chúng với $z(0) = z_0$, $p(0) = p_0$. (c) Trong mặt phẳng pha, các đường $H$ không đổi có hình dạng gì? (d) Viết ánh xạ từ $(z_0, p_0)$ tới $(z(t), p(t))$ dưới dạng một ma trận tác dụng lên $(z_0, p_0)$ cộng với một phép tịnh tiến. Chứng tỏ rằng nó giữ nguyên diện tích.
:::

::: exercise exr:ham-friction {level=2 kind=derivation}
Dao động tử tắt dần tuân theo $\ddot q = -q - \gamma\dot q$, với $\gamma > 0$. (a) Viết phương trình này thành một hệ cho $(q, p)$ với $p = \dot q$. (b) Tìm độ phân kì của vận tốc $(\dot q, \dot p)$ trong mặt phẳng pha. (c) Dùng các bước lập luận của @sec:ham-phase-space để chứng tỏ rằng mọi diện tích đều co lại theo $e^{-\gamma t}$. (d) Với $\gamma = 0{,}1$, sau bao lâu thì một diện tích giảm còn một nửa? (e) Hệ này có thể có một hàm Hamilton theo dạng @eq:ham-equations không?
:::

::: exercise exr:ham-euler-area {level=2 kind=computation}
Ở mỗi bước, phương pháp Euler nhân năng lượng của dao động tử với $1 + h^2$. (a) Chứng tỏ rằng với $n$ bước mỗi chu kì, năng lượng được nhân với $(1 + 4\pi^2/n^2)^n$ sau một chu kì. (b) Tìm $n$ nhỏ nhất để năng lượng tăng dưới 1 phần trăm trong một chu kì. (c) Với 64 bước mỗi chu kì, phương pháp nhảy cóc giữ năng lượng lệch không quá 0,25 phần trăm mãi mãi. Để năng lượng chỉ tăng 1 phần trăm trong đúng một chu kì, phương pháp Euler cần nhiều bước gấp bao nhiêu lần?
:::

## Phương pháp nhảy cóc

::: exercise exr:ham-symplectic-matrix {level=2 kind=derivation}
Với dao động tử, phương pháp Euler symplectic có ma trận $\begin{pmatrix} 1 - h^2 & h \\ -h & 1 \end{pmatrix}$. (a) Chứng tỏ rằng nó giữ đúng $K = q^2 + p^2 - hqp$. (b) Với $h$ nhỏ, $K = 1$ là đường gì? (c) Dùng vết và định thức để chứng tỏ rằng phương pháp ổn định khi $h < 2$. (d) Thực hiện ba bước với $h = 0{,}5$ từ $(1, 0)$, và kiểm tra $K$ sau mỗi bước.
:::

::: exercise exr:ham-verlet-stormer {level=1 kind=derivation}
(a) Suy ra @eq:ham-velocity-verlet từ @eq:ham-leapfrog. (b) Thực hiện một bước của @eq:ham-velocity-verlet từ $(q_n, p_n)$ với bước $-h$. Chứng tỏ rằng nó dừng ở $q_{n-1} = q_n - h\,p_n + \tfrac{h^2}{2}a(q_n)$. (c) Chứng tỏ rằng $p_n = (q_{n+1} - q_{n-1})/(2h)$ một cách chính xác. (d) Để bắt đầu, @eq:ham-stormer cần $q_0$ và $q_1$. Dạng nào cho $q_1$ từ $q_0$ và $p_0$?
:::

::: exercise exr:ham-leapfrog-order {level=2 kind=computation}
(a) Khai triển $q(t \pm h)$ thành chuỗi Taylor, và chứng tỏ rằng $q(t + h) - 2q(t) + q(t - h) = h^2\ddot q + \tfrac{1}{12}h^4q^{(4)} + O(h^6)$. (b) Thực hiện một bước nhảy cóc cho dao động tử từ $(1, 0)$. So sánh $q_1$ và $p_1$ với $\cos h$ và $-\sin h$, tới số hạng đầu tiên khác nhau. (c) Với $h = 0{,}5$, phương pháp nhảy cóc chạy nhanh 1,07 phần trăm. Sau bao nhiêu chu kì thì nó đi trước dao động tử thật nửa chu kì? (d) Sai số pha tại một thời điểm cố định phụ thuộc vào $h$ như thế nào?
:::

::: exercise exr:ham-hexagon {level=2 kind=computation}
Dùng phương pháp nhảy cóc cho dao động tử với bước dài $h = 1$. (a) Viết ma trận @eq:ham-leapfrog-matrix. (b) Tính tay sáu bước từ $(1, 0)$. Bước thứ sáu dừng ở đâu? (c) Chứng tỏ rằng cả sáu điểm đều nằm trên elip $\tfrac34 q^2 + p^2 = \tfrac34$, và liên hệ elip này với @eq:ham-shadow-osc. (d) Chu kì thật là $2\pi$. Phương pháp nhảy cóc chạy nhanh bao nhiêu phần trăm?
:::

## Năng lượng qua những lần chạy dài

::: exercise exr:ham-drift-cost {level=3 kind=computation}
RK4 theo dao động tử trong một triệu chu kì, với $n$ bước mỗi chu kì. (a) Dùng $|R(ih)|^2 \approx 1 - h^6/72$ để chứng tỏ rằng năng lượng giảm khoảng $10^6 (2\pi)^6/(72\,n^5)$. (b) Tìm $n$ nhỏ nhất để mức giảm này ở dưới 0,24096 phần trăm, tức là bề rộng dải của phương pháp nhảy cóc với 64 bước. (c) Khi đó RK4 cần bao nhiêu lần tính lực mỗi chu kì, và con số ấy gấp bao nhiêu lần 64 lần của phương pháp nhảy cóc?
:::

::: exercise exr:ham-shadow-check {level=3 kind=derivation}
(a) Áp dụng @eq:ham-shadow cho dao động tử, $V = q^2/2$. (b) Chứng tỏ rằng kết quả bằng $(1 + h^2/6)$ nhân với $\tilde H$ của @eq:ham-shadow-osc, sai khác các số hạng cỡ $h^4$. (c) Vì sao khi giữ $\tilde H$ thì phương pháp nhảy cóc cũng giữ mọi hàm của $\tilde H$? Điều đó nói gì về tính duy nhất của hàm Hamilton bóng? (d) Con lắc bắt đầu từ 90 độ, không vận tốc đầu. Với $h = 0{,}1$, hãy tìm $\tilde H_0 - H_0$ từ @eq:ham-shadow.
:::

::: exercise exr:ham-energy-size {level=2 kind=computation}
Trong một mô phỏng nước, liên kết giữa oxy và hiđrô dao động với số sóng $3700\ \mathrm{cm^{-1}}$. Chu kì của nó là $1/(c\tilde\nu)$, với $c = 2{,}99792458 \times 10^{10}\ \mathrm{cm/s}$. Một bước thường dùng là 1 fs. (a) Tìm chu kì và $\omega h$. (b) Tìm bề rộng $\omega^2h^2/4$ của dải năng lượng của liên kết khi dùng phương pháp nhảy cóc. (c) Tìm bước ổn định dài nhất. (d) Bước nào làm dải rộng 1 phần trăm?
:::

## Quỹ đạo

::: exercise exr:ham-lrl {level=3 kind=derivation}
Một hành tinh chuyển động trong mặt phẳng theo $\dot{\mathbf{q}} = \mathbf{p}$ và $\dot{\mathbf{p}} = -GM\,\mathbf{q}/r^3$. Đặt $\ell = q_xp_y - q_yp_x$, và gọi $\mathbf{A}$ là vectơ của @eq:ham-lrl. (a) Chứng tỏ rằng $\ell$ không đổi. (b) Chứng tỏ rằng $dA_x/dt = 0$. Các bước tương tự cho $dA_y/dt = 0$. (c) Tại điểm cận nhật, $\mathbf{q} = (a(1 - e), 0)$ và $\mathbf{p} = (0, v)$ với $v^2 = GM(1 + e)/(a(1 - e))$. Chứng tỏ rằng $\mathbf{A} = (GMe, 0)$. (d) Chứng tỏ rằng $\mathbf{A} \cdot \mathbf{q} = \ell^2 - GMr$. Gọi $\phi$ là góc giữa $\mathbf{A}$ và $\mathbf{q}$. Suy ra phương trình quỹ đạo $r = (\ell^2/GM)/(1 + e\cos\phi)$.
:::

::: exercise exr:ham-earth-step {level=1 kind=computation}
Với 128 bước mỗi năm, bài kiểm tra `ExamplePerihelion` làm điểm cận nhật của Trái Đất quay $-3{,}7432 \times 10^{-3}$ rad mỗi vòng. (a) Viết độ quay dưới dạng $C/n^2$ và tìm $C$. (b) Dự đoán độ quay với 1000 bước mỗi năm. (c) Cần bao nhiêu bước mỗi năm để độ quay tính được nhỏ hơn 1 giây cung mỗi thế kỉ? (d) So $C$ với giá trị 71,32 của Sao Thuỷ trong @ex:ham-mercury-step. $C$ phụ thuộc vào kích thước của quỹ đạo hay vào hình dạng của nó?
:::

::: exercise exr:ham-adaptive-cost {level=2 kind=computation}
Dùng @tbl:ham-adaptive. (a) Với 4000 bước mỗi vòng, sai số của bước theo $r$ tăng nhanh đến đâu sau mỗi vòng? Sau khoảng bao nhiêu vòng thì bước cố định đuổi kịp? So với con số 14 000 vòng tìm được cho 1000 bước. (b) Sai số của bước cố định giảm bao nhiêu lần khi đi từ 1000 lên 4000 bước mỗi vòng? Điều đó cho thấy bậc nào? (c) Mức tăng sau mỗi vòng của bước theo $r$ giảm bao nhiêu lần? (d) Một lần chạy phải theo sao chổi qua một triệu vòng. Bạn sẽ chọn bước nào, và vì sao?
:::

## Đảo ngược thời gian

::: exercise exr:ham-reverse-euler {level=2 kind=derivation}
Trên dao động tử, bước Euler có ma trận $E(h) = \begin{pmatrix} 1 & h \\ -h & 1 \end{pmatrix}$. (a) Tính $E(-h)E(h)$, và giải thích thừa số $1 + h^2$ của @sec:ham-reversal. (b) Phương pháp Euler symplectic @eq:ham-symplectic-euler hích trước rồi trôi sau. Chứng tỏ rằng một bước với $h$ rồi một bước với $-h$ không đưa dao động tử về lại điểm xuất phát. (c) Bây giờ hích rồi trôi với $h$, sau đó trôi rồi hích với $-h$. Chứng tỏ rằng cách này đưa mọi hệ về lại điểm xuất phát. (d) Chứng tỏ rằng một lần trôi rồi hích với $h/2$, đi sau một lần hích rồi trôi với $h/2$, tạo thành một bước nhảy cóc.
:::

::: exercise exr:ham-rk4-return {level=2 kind=context}
RK4 cho dao động tử chạy từ $(1, 0)$ với $h = 0{,}2$ tới thời điểm $T$ rồi chạy về. (a) Dùng thừa số $|R(ih)|^2$ để tìm khoảng cách từ điểm cuối tới điểm đầu với $T = 10$ và $T = 1000$. (b) Trong `Example_reversal`, con lắc thả từ 90 độ trượt khỏi điểm đầu $8{,}7 \times 10^{-5}$ và 0,59. Lần chạy nào trong hai lần khớp với dao động tử, lần nào không? (c) Trên dao động tử, điểm cuối nằm trên đường thẳng đi từ gốc toạ độ qua điểm đầu. Vì sao? Vì sao điểm cuối của con lắc không nằm trên đường ấy?
:::

## Bài thực hành

::: exercise exr:ham-lab-series {level=2 kind=computation}
Với một con lắc thả từ góc $\theta_0$, chu kì có chuỗi $T = T_0\bigl(1 + \theta_0^2/16 + 11\theta_0^4/3072 + \dots\bigr)$, với $T_0 = 2\pi\sqrt{L/g}$. (a) Lấy $L = 0{,}75$ m, $g = 9{,}81$ m/s² và $\theta_0 = 89{,}55$ độ. Tìm $T$ từ hai số hạng đầu, rồi từ ba số hạng đầu. So cả hai với chu kì 2,0470 s của phương pháp nhảy cóc trong @tbl:ham-swing. (b) Dùng hai số hạng đầu để tìm biên độ mà tại đó công thức cho dao động nhỏ thiếu 1 phần trăm. (c) Vì sao bài thực hành dùng phương pháp nhảy cóc mà không dùng chuỗi?
:::

::: exercise exr:ham-lab-size {level=2 kind=context}
Trong một lần chạy thật, điện thoại không phải là một chất điểm. Hãy coi nó là một thanh mảnh dài 15 cm, có tâm thấp hơn đường nối hai móc 0,75 m. Mômen quán tính của nó đối với tâm là $mb^2/12$, với $b$ là chiều dài của nó. (a) Con lắc hoạt động như một chất điểm ở chiều dài $L + I/(mL)$. Tìm phần chiều dài tăng thêm. (b) Điều này làm một chu kì 2,047 s dài thêm bao nhiêu phần, và bao nhiêu mili giây? (c) So kết quả với sai số chuẩn 0,04 ms của hiệu trung bình trong @sec:ham-pendulum-lab. Nó có lộ ra trong lần chạy của bạn không? (d) Bạn sẽ sửa phép phân tích thế nào để tính đến nó?
:::
