---
title: Tóm tắt
source: content/F5-computational-physics/07-hamiltonian-integrators/summary.md
source_hash: "683962bb"
translator: agent
reviewed_by: ""
---

- Laskar theo các hành tinh trong 200 triệu năm và thấy rằng chuyển động của chúng là hỗn loạn. Laskar và Gastineau theo 2501 Hệ Mặt Trời trong 5 tỉ năm, với một bước được dựng riêng cho các lần chạy dài. Những lần chạy như vậy cần một phương pháp mà năng lượng không bị trôi.
- Với Trái Đất và 32 bước mỗi năm, RK4 làm quỹ đạo co lại còn $a = 0{,}933$ au sau 1000 năm, và ném Trái Đất ra ngoài vào năm 2169. Phương pháp nhảy cóc, chỉ với một phần tư số lần tính lực, giữ $a$ lệch không quá 0,1 phần trăm so với 1 au trong 100 000 năm.
- Các phương trình Hamilton @eq:ham-equations viết chuyển động qua năng lượng $H(q, p)$, @eq:ham-energy. Nếu $H$ không phụ thuộc vào $t$, quy tắc đạo hàm của hàm hợp cho thấy $H$ không đổi trong suốt chuyển động.
- Trạng thái là một điểm trong mặt phẳng pha, và nó chạy trên một đường mức của $H$. Với con lắc $H = p^2/2 - \cos q$, đường $H = 1$ ngăn cách các dao động qua lại với các chuyển động quay vòng qua đỉnh.
- Định lí Liouville: nếu $H$ có đạo hàm cấp hai liên tục, chuyển động giữ nguyên diện tích của mọi mảng trạng thái trong mặt phẳng pha. Ma trận của một khoảng thời gian ngắn có định thức $1 + O(\delta t^2)$, vì các đạo hàm hỗn hợp của $H$ bằng nhau. Một đĩa trạng thái của con lắc bị kéo thành một cung nhưng vẫn giữ diện tích 0,38485.
- Một ánh xạ giữ nguyên diện tích cùng với hướng của nó gọi là ánh xạ symplectic, và một phương pháp có bước là một ánh xạ như thế gọi là phương pháp tích phân symplectic. Ma sát phá vỡ quy tắc này: diện tích co lại theo $e^{-\gamma t}$.
- Bước Euler @eq:ham-euler có định thức $1 - h^2a'(q)$. Với dao động tử, nó giãn mọi diện tích, và cả năng lượng, theo thừa số $1 + h^2$ mỗi bước, tức là 1,85 lần trong một chu kì 64 bước. Với con lắc, nó làm diện tích tăng ở vùng $|q| < \pi/2$ và co lại ở vùng gần đỉnh hơn.
- Một cú hích đổi $p$ một lượng $h\,a(q)$, còn một bước trôi đổi $q$ một lượng $h\,p$. Mỗi cái là chuyển động đúng của một trong hai phần của $H$, tức là một phép trượt với định thức 1. Mọi chuỗi cú hích và bước trôi đều symplectic.
- Euler symplectic @eq:ham-symplectic-euler gồm một cú hích và một bước trôi, có bậc 1. Phương pháp nhảy cóc @eq:ham-leapfrog gồm một nửa cú hích, một bước trôi và một nửa cú hích. Nó có hai dạng tương đương là Verlet vận tốc @eq:ham-velocity-verlet và dạng Størmer @eq:ham-stormer.
- Phương pháp nhảy cóc có bậc 2, mỗi bước chỉ cần một lần tính lực, là symplectic, và chạy ngược được với bước $-h$.
- Với dao động tử, phương pháp nhảy cóc có ma trận @eq:ham-leapfrog-matrix, với định thức 1 và vết $2 - h^2$. Với $h = 0{,}5$, phương pháp Euler có định thức 1,25, còn hai phương pháp symplectic có định thức 1. Phương pháp nhảy cóc ổn định khi $h < 2/\omega$. Trong khoảng đó, mỗi bước quay trạng thái một góc $\theta$ với $\cos\theta = 1 - h^2/2$. Vì vậy chuyển động tính được chạy nhanh hơn chuyển động thật, nhanh hơn một phần tương đối cỡ $h^2/24$ khi bước ngắn.
- Sự trôi năng lượng là một sự thay đổi đều đặn của năng lượng, lớn dần theo độ dài lần chạy. RK4 nhân năng lượng của dao động tử với $1 - h^6/72 + h^8/576$ ở mỗi bước. Với 64 bước mỗi chu kì, sau một triệu chu kì nó còn giữ 45 phần trăm năng lượng. Với cùng chi phí như phương pháp nhảy cóc, nó chỉ còn giữ $10^{-347}$.
- Phương pháp nhảy cóc giữ đúng hàm Hamilton bóng @eq:ham-shadow-osc của dao động tử. Năng lượng của nó nằm trong dải @eq:ham-band có bề rộng tương đối $\omega^2h^2/4$: với 64 bước mỗi chu kì, năng lượng nằm giữa 0,997590 và 1 trong một triệu chu kì. Để theo kịp, RK4 cần 205 bước mỗi chu kì, tức là số lần tính lực gấp 12,8 lần.
- Với $H$ giải tích, một bước nhỏ cố định và một quỹ đạo bị chặn, một phương pháp symplectic bậc $r$ có hàm Hamilton bóng $H + O(h^r)$. Nó giữ hàm bóng ấy trong những khoảng thời gian dài theo hàm mũ của $1/h$. Hàm Hamilton bóng của phương pháp nhảy cóc bắt đầu bằng @eq:ham-shadow.
- Với con lắc thả từ 90 độ, mỗi lần giảm bước đi một nửa thì sai số của $H$ giảm 4,00 lần, còn sai số của năng lượng đã hiệu chỉnh giảm 16 lần. Sai số của RK4 nhỏ hơn tại $t = 1000$ nhưng tăng tỉ lệ với thời gian, và vượt sai số lớn nhất của phương pháp nhảy cóc khi tới $t = 4000$.
- Phương pháp nhảy cóc giữ năng lượng chứ không giữ pha: với 64 bước mỗi chu kì, sau một triệu chu kì nó đi trước 402 chu kì. Một bước thay đổi từ bước này sang bước khác, hoặc một lực có điểm gãy, sẽ phá vỡ hàm Hamilton bóng.
- Vectơ Laplace-Runge-Lenz @eq:ham-lrl hướng từ Mặt Trời tới điểm cận nhật và có độ dài $GMe$. Dưới một lực đúng bằng $1/r^2$, nó không đổi. Góc của nó, đọc mỗi vòng một lần, cho hướng của điểm cận nhật.
- Phương pháp nhảy cóc đi theo một hàm Hamilton bóng có lực không đúng bằng $1/r^2$, nên các quỹ đạo của nó quay lùi. Với 32 bước mỗi năm, điểm cận nhật của Trái Đất quay 3,35 độ mỗi vòng, trong khi kích thước quỹ đạo vẫn nằm trong khoảng 0,1 phần trăm. Độ quay giảm theo $h^2$.
- Với Sao Thuỷ, độ quay là $71{,}32/n^2$ rad mỗi vòng khi dùng $n$ bước mỗi vòng. Để độ quay nhỏ hơn 1 giây cung mỗi thế kỉ cần $n \ge 78\,200$. Với 11 900 bước, độ quay tính được bằng đúng 43 giây cung của thuyết tương đối, trong khi năng lượng vẫn sai lệch không quá $7{,}6 \times 10^{-8}$.
- Một bước lấy bằng $\eta r^{3/2}$ theo trạng thái ở đầu bước làm phương pháp nhảy cóc không còn khả nghịch, cũng không còn symplectic. Xét một quỹ đạo có $e = 0{,}9$ với 1000 bước mỗi vòng. Sau một vòng, sai số của bước này nhỏ hơn sai số của bước cố định hơn 12 000 lần. Nhưng nó tăng tỉ lệ với số vòng, và vượt bước cố định sau khoảng 14 000 vòng. Một bước chọn theo cả hai đầu làm phương pháp khả nghịch trở lại, và điều đó chặn được sự trôi trên những quỹ đạo như vậy. Một phép đổi thời gian thì giữ được hàm Hamilton bóng.
- Một bước với $-h$ hoàn tác một bước nhảy cóc theo từng giai đoạn, nên phương pháp nhảy cóc khả nghịch theo thời gian. Một bước Euler tới rồi lui nhân khoảng cách tới gốc toạ độ với $1 + h^2$. Trên dao động tử, một cặp bước RK4 nhân biên độ với $1 - h^6/72 + h^8/576$.
- Khi chạy tới rồi lui, phương pháp nhảy cóc đưa con lắc về điểm đầu với sai lệch không quá $6{,}2 \times 10^{-12}$, ở mức sai số làm tròn. RK4 trượt khỏi điểm đầu một khoảng lúc đầu tỉ lệ với $Th^5$ rồi về sau tăng nhanh hơn, khi năng lượng của nó trôi và pha của nó tụt lại. Levesque và Verlet đã làm phương pháp nhảy cóc khả nghịch tuyệt đối bằng phép tính trên số nguyên.
- Bài thực hành thả một chiếc điện thoại từ góc 90 độ và đo từng chu kì nhờ con quay hồi chuyển; các số đọc trình bày ở đây là số liệu mô phỏng. Chu kì giảm từ 2,048 xuống 1,976 s khi biên độ giảm từ 89,55 xuống 79,85 độ. Các chu kì này dài hơn chu kì của dao động nhỏ 1,7373 s lần lượt 18 và 14 phần trăm. Phương pháp nhảy cóc ở từng biên độ đo được khớp với phép đo trong phạm vi của nhiễu: qua 29 chu kì, các hiệu có trung bình 0,04 ms và độ phân tán 0,82 ms. Hai chu kì kề nhau chung một điểm quay đầu, nên sai số chuẩn của trung bình là 0,04 ms, chứ không phải $0{,}82/\sqrt{29}$.
- Bậc cao hơn không có nghĩa là lần chạy dài tốt hơn. Giữ được năng lượng không có nghĩa là chương trình đúng. Phương pháp nhảy cóc không giữ $H$ một cách chính xác, mà chỉ giữ hàm Hamilton bóng. Một bước thay đổi trong lần chạy có thể phá huỷ hàm Hamilton bóng.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $q$ | vị trí, hoặc góc lệch của con lắc | @sec:ham-phase-space |
| $p$ | động lượng, bằng vận tốc khi khối lượng bằng một đơn vị | @sec:ham-phase-space |
| $H$ | hàm Hamilton, năng lượng viết dưới dạng hàm của $q$ và $p$ | @sec:ham-phase-space |
| $V(q)$ | thế năng | @sec:ham-phase-space |
| $a(q)$ | gia tốc, $-V'(q)$ | @sec:ham-phase-space |
| $J$ | ma trận các đạo hàm của một ánh xạ của mặt phẳng pha | @sec:ham-phase-space |
| $\gamma$ | hệ số tắt dần của dao động tử có ma sát | @sec:ham-phase-space |
| $h$ | bước thời gian | @sec:ham-phase-space |
| $q_n$ | vị trí tính được sau $n$ bước | @sec:ham-phase-space |
| $p_n$ | động lượng tính được sau $n$ bước | @sec:ham-phase-space |
| $p_{n+1/2}$ | động lượng sau nửa cú hích đầu tiên của một bước nhảy cóc | @sec:ham-leapfrog |
| $M$ | ma trận của một bước nhảy cóc với dao động tử | @sec:ham-leapfrog |
| $\theta$ | góc mà một bước nhảy cóc quay trạng thái của dao động tử | @sec:ham-leapfrog |
| $\omega$ | tần số góc của dao động tử | @sec:ham-leapfrog |
| $\tilde H$ | hàm Hamilton bóng | @sec:ham-energy |
| $A$ | $1 - h^2/2$, phần tử trên đường chéo của $M$ | @sec:ham-energy |
| $c$ | $1 - h^2/4$, hệ số của $q^2$ trong hàm Hamilton bóng của dao động tử | @sec:ham-energy |
| $r$ | bậc của một phương pháp symplectic | @sec:ham-energy |
| $\mathbf{q}$ | vị trí của một hành tinh | @sec:ham-orbits |
| $\mathbf{p}$ | động lượng của một hành tinh tính trên một đơn vị khối lượng | @sec:ham-orbits |
| $\ell$ | mômen động lượng của một hành tinh tính trên một đơn vị khối lượng | @sec:ham-orbits |
| $\mathbf{A}$ | vectơ Laplace-Runge-Lenz, hướng tới điểm cận nhật | @sec:ham-orbits |
| $e$ | tâm sai của một quỹ đạo | @sec:ham-orbits |
| $C$ | hằng số trong độ quay $C/n^2$ của điểm cận nhật mỗi vòng | @sec:ham-orbits |
| $\eta$ | hệ số trong bước $\eta r^{3/2}$ thay đổi dọc theo quỹ đạo | @sec:ham-orbits |
| $L$ | chiều dài con lắc, từ đường nối hai móc tới tâm điện thoại | @sec:ham-pendulum-lab |
| $g$ | gia tốc trọng trường | @sec:ham-pendulum-lab |
| $\omega_0$ | $\sqrt{g/L}$, tần số góc của dao động nhỏ | @sec:ham-pendulum-lab |
