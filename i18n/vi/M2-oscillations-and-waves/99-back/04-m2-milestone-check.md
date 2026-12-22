---
title: Kiểm tra cột mốc
source: content/M2-oscillations-and-waves/99-back/04-m2-milestone-check.md
source_hash: "af4e6803"
translator: agent
reviewed_by: ""
---

Năm hạt cườm trên một sợi dây chứa đựng phần lớn các ý tưởng của cuốn sách này. Chúng dao động theo các mode chuẩn, chúng dẫn tới phương trình sóng khi số hạt mỗi lúc một nhiều, và chúng cho thấy hệ thức tán sắc của một chuỗi thật. Ba bước này là cột mốc của cuốn sách, và trang này ghép chúng lại với các số của @lab:chn-beaded-string. Hãy làm từng bước trên giấy trước khi đọc kết quả. Nếu một bước khó, hãy đọc lại mục trong ngoặc.

Các số của bài thực hành là số đọc mô phỏng, không phải một phép đo. Hãy thay chúng bằng số liệu của chính bạn.

## Các mode của chuỗi

Bài thực hành có $N = 5$ hạt có khối lượng $m = \qty{20.6}{g}$ trên một sợi dây có lực căng $F_\mathrm{T} = \qty{2.481}{N}$, căng giữa hai cái kẹp cách nhau $D = \qty{1.200}{m}$. Vậy khoảng cách giữa các hạt là $a = D/6 = \qty{0.200}{m}$. Mỗi đoạn dây tác dụng như một lò xo nối với $\kappa = F_\mathrm{T}/a = \qty{12.41}{N/m}$, và $\omega_0 = \sqrt{\kappa/m} = \qty{24.54}{rad/s}$ (@sec:chn-matrix).

Các vectơ riêng của ma trận ứng với chuỗi là các hàm sin, và mode $n$ có tần số góc của @eq:chn-omega-n (@sec:chn-sine-modes). Với năm hạt, $f_n = (\omega_0/\pi)\sin(n\pi/12)$, với $\omega_0/\pi = \qty{7.81}{Hz}$. Hạt $j$ của mode $n$ chuyển động tỉ lệ với $\sin(jn\pi/6)$, nên mode $n$ đổi dấu $n - 1$ lần dọc theo chuỗi.

## Giới hạn để đi đến phương trình sóng

Hãy cho các hạt nhẹ đi và xích lại gần nhau, với $\mu = m/a$ và $\kappa a$ cố định. Sai phân bậc hai của @eq:weq-chain trở thành $a^2$ nhân với đạo hàm bậc hai, và chuỗi trở thành phương trình sóng @eq:weq-wave với $v^2 = \kappa a/\mu$ (@sec:weq-continuum). Với sợi dây có hạt cườm, $\kappa a = F_\mathrm{T}$, nên $v = \sqrt{F_\mathrm{T}/\mu}$ như trong @eq:weq-speed.

Với bài thực hành, $\mu = \qty{0.103}{kg/m}$ và $v = \qty{4.91}{m/s}$. Số này cũng bằng $a\omega_0$. Một sợi dây trơn có cùng $\mu$ và $F_\mathrm{T}$ có các mode $f_n = nv/(2D) = n \times \qty{2.05}{Hz}$.

## Hệ thức tán sắc so với phép đo

Mode $n$ là một sóng dừng có số sóng $k_n = n\pi/D$ của @eq:chn-k-n. Chuỗi cho $\omega = 2\omega_0|\sin(ka/2)|$ (@eq:chn-dispersion), và sợi dây cho đường thẳng $\omega = vk$ (@eq:chn-long-wave). Hai kết quả khớp nhau khi $ka \ll 1$. Chuỗi có tần số cắt tại $k = \pi/a$, nơi $f = \omega_0/\pi = \qty{7.81}{Hz}$ (@eq:chn-cut-off).

| $n$ | $k_n a$ | $f_n$ đo được (Hz) | $f_n$ của chuỗi (Hz) | dây trơn $nv/2D$ (Hz) |
| --- | --- | --- | --- | --- |
| 1 | 0,524 | 2,023(2) | 2,022(6) | 2,05 |
| 2 | 1,047 | 3,900(9) | 3,906(12) | 4,09 |
| 3 | 1,571 | 5,510(18) | 5,523(18) | 6,14 |
| 4 | 2,094 | 6,766(27) | 6,765(22) | 8,18 |
| 5 | 2,618 | 7,508(34) | 7,545(24) | 10,2 |

Mỗi tần số đo được khớp với giá trị của chuỗi trong phạm vi một độ bất định tổng hợp (@fig:chn-lab-results). Mode 1 thấp hơn dây trơn 1,1 phần trăm, như @eq:weq-chain-speed cho với $ka = 0{,}524$. Mode 5 thấp hơn dây trơn 27 phần trăm, và nằm gần tần số cắt. Các tỉ số $f_n/f_1$ khớp với $\sin(n\pi/12)/\sin(\pi/12)$ trong phạm vi 0,6 phần trăm. Chúng cho phép kiểm tra hình dạng của đường cong mà không cần biết lực căng và khối lượng.

## Tự kiểm tra

1. Vì sao các tỉ số $f_n/f_1$ không phụ thuộc vào $F_\mathrm{T}$ hay $m$?
2. Xâu mười một hạt có khối lượng bằng một nửa vào cùng sợi dây, với khoảng cách bằng một nửa và cùng lực căng. Hãy tìm $f_5$ và so sánh nó với dây trơn.
3. Với bước sóng nào thì một sóng điều hòa trên chuỗi của bài thực hành chạy chậm hơn trên dây trơn 1 phần trăm?

Đáp án. 1. Thừa số $\omega_0/\pi$ như nhau với mọi mode, nên nó bị triệt tiêu, và trong tỉ số chỉ còn lại $N$. 2. Bây giờ $\omega_0$ lớn gấp đôi, và $f_5 = 2 \times \qty{7.81}{Hz} \times \sin(5\pi/24) = \qty{9.51}{Hz}$. Số này thấp hơn dây trơn 7 phần trăm, so với 27 phần trăm khi có năm hạt. 3. Từ @eq:weq-chain-speed, $(ka)^2/24 = 0{,}01$ cho $ka = 0{,}490$, nên $\lambda = 2\pi/k = 12{,}8a = \qty{2.57}{m}$.
