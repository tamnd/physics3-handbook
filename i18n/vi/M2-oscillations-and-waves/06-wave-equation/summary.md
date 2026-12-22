---
title: Tóm tắt
source: content/M2-oscillations-and-waves/06-wave-equation/summary.md
source_hash: "19e5a9d2"
translator: agent:m1ch10
reviewed_by: ""
---

- Một sợi dây là giới hạn liên tục của một chuỗi hạt. Khoảng cách $a$ và khối lượng $m$ của mỗi hạt tiến tới không, còn mật độ khối lượng dài $\mu = m/a$ và tích $\kappa a$ giữ cố định. Sai phân bậc hai của ba hạt cạnh nhau trở thành $a^2$ nhân với đạo hàm bậc hai, nên một sợi dây chỉ chịu một lực ngang ở chỗ nó bị uốn cong.
- Giới hạn đó là phương trình sóng $\partial^2 y/\partial t^2 = v^2\,\partial^2 y/\partial x^2$, với $v^2 = \kappa a/\mu$. Phương trình là định luật 2 Newton cho từng đoạn: gia tốc tỉ lệ với độ uốn.
- Trên một chuỗi, một sóng điều hòa chậm hơn trên sợi dây một phần $(ka)^2/24$. Một sóng trải trên mười hạt trở lên chuyển động gần như trên một sợi dây, và các mode của một chuỗi tiến tới các mode của sợi dây khi $N$ tăng.
- Định luật 2 Newton cho một đoạn ngắn của một sợi dây lí tưởng cho $\mu\,\partial^2 y/\partial t^2 = F_\mathrm{T}\,\partial^2 y/\partial x^2$ và tốc độ truyền sóng $v = \sqrt{F_\mathrm{T}/\mu}$. Sợi dây lí tưởng uốn tự do, có cùng $\mu$ và $F_\mathrm{T}$ ở mọi nơi, và có các độ dốc nhỏ; trọng lực và không khí được bỏ qua.
- Một sóng ngang làm môi trường chuyển động vuông góc với phương truyền sóng. Một sóng dọc làm nó chuyển động dọc theo phương truyền sóng. Một lò xo truyền sóng dọc với tốc độ $L\sqrt{k_\mathrm{s}/M}$, và một thanh mảnh với tốc độ $\sqrt{Y/\rho}$, khoảng \qty{5}{km/s} trong thép.
- Mọi nghiệm của phương trình sóng là một hình dạng $f(x - vt)$ chuyển động sang phải cộng một hình dạng $g(x + vt)$ chuyển động sang trái, cả hai với tốc độ $v$ và không đổi hình dạng. Tốc độ không phụ thuộc vào độ cao cũng như bề rộng của một xung.
- Hình dạng $y_0$ và vận tốc $u_0$ lúc đầu xác định chuyển động theo công thức d'Alembert. Một dây bị gảy tách thành hai bản sao cao một nửa chuyển động ra xa nhau. Một dây bị gõ giữ một đỉnh phẳng ở độ cao $u\ell/v$, mở rộng với tốc độ $v$.
- Một nhiễu động tới một điểm ở khoảng cách $D$ chỉ sau thời gian $D/v$. Không có tín hiệu nào truyền dọc sợi dây nhanh hơn $v$.
- Một sóng điều hòa $A\cos(\omega t - kx - \varphi)$ có bước sóng $\lambda = 2\pi/k$ và chu kì $T = 2\pi/\omega$, và chuyển động với tốc độ $v = \omega/k = f\lambda$. Một ảnh chụp tức thời cho thấy $\lambda$, và đồ thị diễn biến tại một điểm cho thấy $T$. Mỗi đoạn dây dao động điều hòa, với $\partial y/\partial t = -v\,\partial y/\partial x$.
- Ở dạng phức, một đạo hàm theo $t$ nhân sóng với $i\omega$ và một đạo hàm theo $x$ nhân nó với $-ik$. Khi đó phương trình sóng cho $\omega^2 = v^2k^2$, hệ thức tán sắc của một sợi dây: mọi bước sóng chuyển động với cùng một tốc độ, nên một xung giữ nguyên hình dạng.
- Phương trình sóng tuyến tính, nên hai sóng cộng lại với nhau, và hai xung đi xuyên qua nhau mà không thay đổi.
- Phương trình không còn đúng với các độ dốc lớn, và sớm hơn nữa khi lực căng tăng theo biên độ: một dây thép bị kéo lệch \qty{10}{mm} có lực căng lớn hơn 9,6 phần trăm. Tiếng nổ của roi xuất hiện khi một vòng chạy vào phần dây ngày càng nhẹ và vượt quá tốc độ âm thanh.
- Trong bài thực hành, bình phương tốc độ của một xung trên một sợi dây thừng là một đường thẳng qua gốc theo lực căng. Hệ số góc $1/\mu$ của nó cho mật độ khối lượng dài với sai số 1,7 phần trăm, phù hợp với một cân nhà bếp (số đọc mô phỏng).
- Rung mạnh hơn hay nhanh hơn không làm xung đi nhanh hơn, sóng không mang sợi dây đi theo, và hai xung triệt tiêu nhau trong một khoảnh khắc vẫn giữ năng lượng của chúng dưới dạng động năng.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $a$ | khoảng cách giữa các hạt của một chuỗi | @sec:weq-continuum |
| $\kappa$ | độ cứng của một liên kết của chuỗi | @sec:weq-continuum |
| $\mu$ | mật độ khối lượng dài của một sợi dây | @sec:weq-continuum |
| $y$ | độ dịch chuyển của một sợi dây tại một chỗ và một thời điểm | @sec:weq-continuum |
| $v$ | tốc độ truyền sóng | @sec:weq-continuum |
| $F_\mathrm{T}$ | lực căng của một sợi dây | @sec:weq-string |
| $s$ | độ dịch chuyển của một vòng dọc theo lò xo | @sec:weq-string |
| $k_\mathrm{s}$ | độ cứng của cả lò xo | @sec:weq-string |
| $Y$ | suất Young | @sec:weq-string |
| $A_\mathrm{c}$ | diện tích tiết diện của một thanh hoặc một sợi dây kim loại | @sec:weq-string |
| $\xi$ | biến $x - vt$ | @sec:weq-dalembert |
| $\eta$ | biến $x + vt$ | @sec:weq-dalembert |
| $y_0$ | hình dạng của một sợi dây lúc đầu | @sec:weq-dalembert |
| $u_0$ | vận tốc của một sợi dây lúc đầu | @sec:weq-dalembert |
| $h$ | độ cao của một dây bị gảy | @sec:weq-dalembert |
| $w$ | nửa bề rộng của một dây bị gảy | @sec:weq-dalembert |
| $u$ | tốc độ truyền cho một dây bị gõ | @sec:weq-dalembert |
| $\ell$ | nửa chiều dài của phần bị gõ của một sợi dây | @sec:weq-dalembert |
| $k$ | số sóng | @sec:weq-harmonic |
| $\lambda$ | bước sóng | @sec:weq-harmonic |
| $\tilde{y}$ | biên độ phức của một sóng | @sec:weq-harmonic |
