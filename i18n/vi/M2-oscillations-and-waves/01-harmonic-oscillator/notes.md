---
title: Ghi chú
source: content/M2-oscillations-and-waves/01-harmonic-oscillator/notes.md
source_hash: "bf133828"
translator: agent:m1ch10
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Trong Ngày thứ nhất của cuốn *Hai khoa học mới* năm 1638, Galileo viết rằng các lần lắc của một con lắc mất thời gian như nhau, dù lắc mạnh hay nhẹ [@galilei1914]. Ông đã thử điều này với hai con lắc giống nhau được thả từ các độ cao khác nhau. Với các lần lắc nhỏ, điều này khá chính xác, còn sự chênh lệch trong @fig:sho-pendulum-amplitude quá nhỏ nên đồng hồ của ông không nhận ra được. Huygens chế tạo chiếc đồng hồ quả lắc đầu tiên năm 1656. Trong cuốn *Horologium oscillatorium* năm 1673, ông chỉ ra rằng một quả nặng chạy trên một đường tròn không đẳng thời một cách chính xác, còn một quả nặng chạy trên một đường cycloid thì đẳng thời. Ông cũng tìm ra chu kì của một vật rắn có hình dạng bất kì [@huygens1986]. Hooke công bố định luật của mình năm 1676 dưới dạng phép đảo chữ "ceiiinosssttuv", và giải thích nó năm 1678 là *ut tensio, sic vis*: độ giãn thế nào, lực thế ấy. Hooke thấy rằng một lực như vậy làm cho các dao động của một lò xo mất cùng một thời gian, và ông dùng nó trong dây tóc của đồng hồ đeo tay.
:::

## Đi tiếp về đâu

Chương 2 thêm vào ma sát. Khi đó biên độ giảm dần, và hệ số phẩm chất cho biết nó giảm chậm đến mức nào. Chương 3 tác dụng lên dao động tử một lực tuần hoàn và tìm ra cộng hưởng; ở đó, biên độ phức của @sec:sho-complex làm phần lớn công việc. Chương 4 ghép hai dao động tử và tìm các mode chuẩn của chúng, mỗi mode là một dao động tử điều hòa của chương này. Chương 5 đặt nhiều dao động tử thành một hàng, và Chương 6 cho số dao động tử tăng không giới hạn, từ đó có phương trình sóng. Chương 9 viết hầu hết mọi chuyển động thành một tổng của các dao động điều hòa. Ngoài tập này, Chương 11 của E1 tìm ra cùng phương trình đó cho điện tích trong một mạch điện. Tập về nhiệt học gán cho mỗi dao động tử trong một chất rắn năng lượng trung bình $k_\mathrm{B}T$, và tập về cơ học lượng tử thấy rằng năng lượng của một dao động tử thay đổi theo từng bậc $\hbar\omega_0$.

## Chu kì chính xác của một con lắc

Chương 6 của M1 viết chu kì của một con lắc ở biên độ $\theta_0$ dưới dạng một tích phân (@eq:period-integral). Tích phân đó là một tích phân eliptic đầy đủ, và Gauss đã tìm ra một cách tính nhanh nó. Bắt đầu với $a_0 = 1$ và $b_0 = \cos(\theta_0/2)$, rồi lặp lại hai bước $a_{n+1} = \tfrac12(a_n + b_n)$ và $b_{n+1} = \sqrt{a_n b_n}$. Hai số này tiến tới một giới hạn chung, trung bình cộng nhân $M$, và
$$ T = \frac{T_0}{M\left(1, \cos(\theta_0/2)\right)} . $$
Với $\theta_0 = 60^\circ$, $b_0 = 0{,}8660$, và hai bước cho $M = 0{,}93181$ và $T = 1{,}0732\,T_0$, giá trị của @ex:sho-pendulum-60. Mỗi bước nhân đôi số chữ số đúng. Các hình của @sec:sho-examples dùng quy tắc này. Các số hạng đầu tiên của chuỗi của $T$ theo lũy thừa của $\theta_0$ là $T_0\left(1 + \theta_0^2/16 + 11\theta_0^4/3072 + \dots\right)$, và @eq:sho-pendulum-correction giữ hai số hạng đầu.

## Khối lượng chính xác của một lò xo

@der:sho-spring-mass giả thiết rằng tại mỗi thời điểm lò xo giãn đều. Điều đó chỉ đúng khi lò xo nhẹ, vì các vòng lò xo cần thời gian để truyền một thay đổi của lực từ đầu này sang đầu kia. Chương 6 coi lò xo là một môi trường truyền sóng, và tìm điều kiện chính xác cho mode thấp nhất của một lò xo khối lượng $m_\mathrm{s}$ mang tải $m$. Viết $\beta = \omega_0\sqrt{m_\mathrm{s}/k}$. Khi đó
$$ \beta\tan\beta = \frac{m_\mathrm{s}}{m} . $$
Với một lò xo nhẹ, $\beta$ nhỏ và $\tan\beta \approx \beta + \beta^3/3$, và điều kiện cho lại $\omega_0^2 = k/(m + m_\mathrm{s}/3)$. Định nghĩa $m_\mathrm{eff}$ bởi $\omega_0^2 = k/(m + m_\mathrm{eff})$ với mọi tỉ số. Khi đó $m_\mathrm{eff}/m_\mathrm{s}$ bằng 0,3355 với $m_\mathrm{s}/m = 0{,}1$, 0,338 với 0,22, hàng thứ nhất của bài thực hành, 0,351 với 1 và 0,362 với 2. Quy tắc $m_\mathrm{s}/3$ chính xác đến 1,4 phần trăm trong bài thực hành và đến 5 phần trăm với một lò xo nặng bằng tải của nó. Quy tắc này được gọi là giá trị Rayleigh, vì nó suy ra từ phương pháp năng lượng của Lord Rayleigh [@rayleigh1877], trong đó ta giả thiết trước dạng của chuyển động, như trong chứng minh của chương này.

## Các sách khác

French [@french1971waves] trình bày dao động tử điều hòa, mũi tên quay và các dao động tự do của các hệ thực trong ba chương đầu, ở mức độ của tập này, với nhiều ví dụ đo đạc. Feynman, Leighton và Sands [@feynman1963, Chapter 21] suy ra dao động tử và dạng phức của nó trong vài trang, rồi dùng nó cho cộng hưởng trong các chương sau. Morin [@morin2008, Chapter 4] có các bài toán khó hơn về dao động tử, phần lớn có lời giải đầy đủ. Staacks và các đồng nghiệp [@staacks2018] mô tả phyphox, ứng dụng mà phần mở đầu và bài thực hành của chương này dùng.
