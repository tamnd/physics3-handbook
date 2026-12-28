---
title: Tóm tắt
source: content/F5-computational-physics/07-hamiltonian-integrators/summary.md
source_hash: "e47dd8ad"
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
