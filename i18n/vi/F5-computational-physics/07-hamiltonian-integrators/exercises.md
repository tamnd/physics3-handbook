---
title: Bài tập
source: content/F5-computational-physics/07-hamiltonian-integrators/exercises.md
source_hash: "f2f4eea4"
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
