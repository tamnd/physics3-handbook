---
title: "Thí nghiệm: sao xung Con Cua quay chậm dần"
source: content/A1-astronomy/09-how-stars-die/07-die-crab-lab.md
source_hash: a90af05d
translator: agent:m1ch08
reviewed_by: ""
---

Từ tháng 2 năm 1982, mỗi tháng Đài thiên văn Jodrell Bank ở Anh đều đo thời gian các xung của sao xung Con Cua. Mỗi tháng bảng số liệu có thêm một dòng: ngày đo, tốc độ quay và mức giảm của tốc độ ấy. Trong 44 năm, chu kì đã tăng từ 33,268 lên 33,860 mili giây, chưa tới hai phần trăm. Siêu tân tinh sinh ra sao xung này được người Trung Quốc nhìn thấy năm 1054, tức là 972 năm trước năm 2026. Liệu một bảng chu kì có cho biết tuổi của một ngôi sao?

@sec:die-neutron-stars đã cho hai công thức: công suất hãm quay @eq:die-spin-down-power và tuổi đặc trưng @eq:die-characteristic-age. Cả hai đều cần $\dot P$, tốc độ tăng của chu kì. Trong @lab:crab-pulsar, M1 đã tìm nó từ dòng đầu và dòng cuối của bảng. Thí nghiệm này dùng cả 560 dòng: khớp một đường thẳng, tìm độ bất định của hệ số góc, rồi xem đường thẳng bỏ sót điều gì.

## Bản ghi

Bảng lịch thiên văn của Jodrell Bank cho một dòng vào ngày 15 mỗi tháng [@lyne1993]. Mỗi dòng ghi tần số quay $f$, tốc độ biến thiên $\dot f$ và các độ bất định, còn chu kì là $P = 1/f$. Bảng được cập nhật liên tục tại http://www.jb.man.ac.uk/pulsar/crab.html. Sách giữ bản sao 560 dòng, từ ngày 15 tháng 2 năm 1982 đến ngày 15 tháng 10 năm 2026, trong `data/M1/crab-pulsar-ephemeris/`. Tệp `crab-monthly.csv` có mỗi tháng một hàng, ghi ngày theo ngày Julius biến đổi (MJD), tức là một số đếm ngày.

Sáu dòng của bảng, cách nhau chừng chín năm:

| Ngày | MJD | $f$ (Hz) | $\sigma_f$ (Hz) | $\dot f$ ($10^{-10}$ Hz/s) | $P$ (ms) |
| --- | --- | --- | --- | --- | --- |
| 1982-02-15 | 45015 | 30,0592241133 | $3 \times 10^{-10}$ | $-3.8101$ | 33,267658 |
| 1991-04-15 | 48361 | 29,9495778381 | $2 \times 10^{-10}$ | $-3.7766$ | 33,389452 |
| 2000-08-15 | 51771 | 29,8388091390 | $2.1 \times 10^{-9}$ | $-3.7449$ | 33,513402 |
| 2009-07-15 | 55027 | 29,7338536727 | $1 \times 10^{-10}$ | $-3.7160$ | 33,631698 |
| 2018-02-24 | 58173 | 29,6332654878 | $2 \times 10^{-10}$ | $-3.6926$ | 33,745859 |
| 2026-10-15 | 61328 | 29,5331322520 | $1 \times 10^{-10}$ | $-3.6576$ | 33,860276 |

Sai số $\sigma_f$ của tần số cho sai số $\sigma_P = \sigma_f / f^2$ của chu kì. Sai số lớn nhất trong sáu dòng, $\qty{2.1e-9}{Hz}$, cho $\qty{2.4e-12}{s}$, và không dòng nào của bản ghi vượt quá $\qty{1.1e-11}{s}$. Vậy mỗi chu kì được biết đến cỡ $10^{-5}$ micrô giây.

## Đường thẳng và những gì nó bỏ sót

Nếu $\dot P$ không đổi, chu kì sẽ tăng theo đường thẳng $P = P_0 + \dot P\,t$. Đường bình phương tối thiểu qua các điểm cho hệ số góc và độ bất định của nó, như F2, Chương 9 trình bày. Đo $t$ theo năm thì hệ số góc có đơn vị giây trên năm. Chia nó cho $\qty{3.1558e7}{s}$ của một năm sẽ được $\dot P$, một số thuần túy, số giây tăng thêm sau mỗi giây.

Đường thẳng khớp tốt để lại các phần dư, tức hiệu giữa số liệu và đường thẳng, tản mát ngẫu nhiên quanh số không. Nếu $\dot P$ thay đổi chậm thì phần dư lại theo một khuôn mẫu. Giả sử bản thân $\dot P$ thay đổi đều với tốc độ $\ddot P$, khi đó chu kì đi theo một parabol và đường thẳng tốt nhất cắt ngang qua nó. Với bản ghi dài $T$, parabol lệch khỏi đường thẳng $\ddot P\,T^2/12$ ở cả hai đầu và $\ddot P\,T^2/24$ theo chiều ngược lại ở giữa.

Cách $\dot P$ thay đổi cho biết ngôi sao bị hãm như thế nào. Viết sự hãm dưới dạng $\dot f \propto -f^{\,n}$, trong đó $n$ là chỉ số hãm. Một nam châm quay trong chân không mất năng lượng theo $f^4$, nên $n = 3$ [@lorimer2004]. Từ $P = 1/f$ và hai lần lấy đạo hàm,
$$
n = 2 - \frac{P \ddot P}{\dot P^2}.
$$ {#eq:die-braking-index}
Với $n = 3$, tích $P \dot P$ không đổi, đúng như giả thiết của @sec:die-neutron-stars cho tuổi đặc trưng. Khi đó $\ddot P = -\dot P^2 / P$ âm, nên $\dot P$ giảm chậm khi chu kì tăng.

## Thí nghiệm

::: lab lab:die-crab-spindown (Sao xung Con Cua quay chậm dần) {kind=data data=crab-pulsar-ephemeris}
*Mục tiêu.* Tìm $\dot P$ của sao xung Con Cua cùng độ bất định từ 44 năm đo thời gian. Sau đó so sánh tuổi đặc trưng với 972 năm kể từ 1054, và kiểm tra xem $\dot P$ có không đổi hay không.

*Dụng cụ.* Một máy tính có bảng tính hoặc Python.

*Số liệu.* 560 dòng hằng tháng của `data/M1/crab-pulsar-ephemeris/extract/crab-monthly.csv`, lấy từ bảng lịch thiên văn của Jodrell Bank [@lyne1993]. Các cột là ngày, MJD, tần số $f$ cùng sai số, và $\dot f$ cùng sai số.

*Phân tích.*

1. Đổi mỗi MJD thành năm, $t = 2000 + (\mathrm{MJD} - 51544.5)/365.25$, và mỗi tần số thành chu kì, $P = 1/f$. Vẽ $P$ theo $t$.
2. Khớp đường thẳng bằng phương pháp bình phương tối thiểu, rồi tìm hệ số góc và độ bất định của nó từ độ tản mát của các phần dư. Đổi hệ số góc thành $\dot P$.
3. Vẽ các phần dư theo $t$. Chúng tản mát ngẫu nhiên, hay theo một khuôn mẫu qua các năm?
4. Khớp lại đường thẳng cho từng thập kỉ của bản ghi, và so sánh các hệ số góc.
5. Tìm $\tau_\mathrm{c}$ theo @eq:die-characteristic-age cho dòng cuối, và công suất hãm quay theo @eq:die-spin-down-power với $I = \qty{1e38}{kg.m^2}$.
6. Tìm $\dot P = -\dot f / f^2$ cho mỗi dòng, khớp đường thẳng cho nó theo thời gian tính bằng giây, và đọc $\ddot P$ là hệ số góc. Tìm $n$ theo @eq:die-braking-index.

*Kết quả.* @fig:die-crab-period cho thấy bản ghi và đường khớp. 560 chu kì nằm sát đường thẳng có hệ số góc $\qty{13.2682}{\micro s}$ mỗi năm, với độ bất định $\qty{0.0003}{\micro s}$ mỗi năm, nên
$$
\dot P = \frac{\qty{13.2682e-6}{s}}{\qty{3.1558e7}{s}} = (4.2045 \pm 0.0010) \times 10^{-13}.
$$
Chu kì tăng $\qty{4.2e-13}{s}$ sau mỗi giây, hay 13 micrô giây mỗi năm. Trong @lab:crab-pulsar, dòng đầu và dòng cuối của bảng cho $4.21 \times 10^{-13}$.

::: figure fig:die-crab-period {fig=a1-09-crab-period width=1}
Chu kì của sao xung Con Cua theo bảng lịch thiên văn hằng tháng của Jodrell Bank, 560 dòng từ 1982 đến 2026 [@lyne1993]. (a) Chu kì $P = 1/f$ tăng từ $\qty{33.268}{ms}$ lên $\qty{33.860}{ms}$; cứ ba tháng vẽ một điểm. Đường thẳng là đường khớp bình phương tối thiểu, với hệ số góc $\qty{13.268}{\micro s}$ mỗi năm, tức $\dot P = 4.204 \times 10^{-13}$. (b) Các phần dư, tức hiệu giữa số liệu và đường thẳng, tính bằng micrô giây. Chúng uốn thành hình vòm từ $\qty{-0.24}{\micro s}$ lên $\qty{+0.10}{\micro s}$ rồi trở xuống, với các bậc ở các lần glitch năm 2004 và 2017. Sai số của các chu kì nhỏ hơn các chấm rất nhiều.
:::

Như ô (b) cho thấy, các phần dư không ngẫu nhiên. Căn quân phương của chúng là $\qty{0.096}{\micro s}$, gần mười nghìn lần sai số lớn nhất của một chu kì. Chúng tạo thành hình vòm: $\qty{-0.24}{\micro s}$ lúc đầu, $\qty{+0.10}{\micro s}$ ở những năm giữa và $\qty{-0.22}{\micro s}$ lúc cuối. Các đường khớp cho từng thập kỉ cũng cho thấy điều đó: hệ số góc giảm từ $4.213 \times 10^{-13}$ cho 1982 đến 1992 xuống $4.198 \times 10^{-13}$ cho 2017 đến 2026. Mức giảm là 0,35 phần trăm, gấp 150 lần độ bất định của hệ số góc khi khớp toàn bộ.

Độ bất định đã nêu, $1.0 \times 10^{-17}$, giả thiết số liệu tản mát ngẫu nhiên quanh một đường thẳng đúng. Ở đây đường thẳng không phải đường cong thật, nên $\dot P$ phụ thuộc vào những năm được khớp. Con số tốt nhất cho hiện nay là giá trị tại chỗ của dòng cuối, $-\dot f/f^2 = 4.1935 \times 10^{-13}$.

Với hệ số góc của đường khớp toàn bộ, tuổi đặc trưng cho dòng cuối là
$$
\tau_\mathrm{c} = \frac{P}{2 \dot P} = \frac{\qty{0.033860}{s}}{2 \times 4.2045 \times 10^{-13}} = \qty{4.027e10}{s} = \qty{1276}{yr}.
$$
Giá trị $\dot P$ tại chỗ của dòng cuối cho $\qty{1279}{yr}$. Sao xung đã 972 tuổi, nên tuổi đặc trưng lớn hơn tuổi thật chừng 300 năm, tức 31 phần trăm.

Công suất hãm quay cho dòng cuối là
$$
\dot E = \frac{4\pi^2 \times \qty{1e38}{kg.m^2} \times 4.2045 \times 10^{-13}}{(\qty{0.033860}{s})^3} = \qty{4.28e31}{W},
$$
lấy từ kho năng lượng quay $E_\mathrm{rot} = 2\pi^2 I / P^2 = \qty{1.72e42}{J}$. Ánh sáng của tinh vân, $\qty{1.3e31}{W}$ [@hester2008], bằng 30 phần trăm công suất ấy, như @ex:die-crab-power đã tìm ra.

Hình vòm đến từ sự giảm chậm của $\dot P$. Đường thẳng qua 560 giá trị tại chỗ của $\dot P$ có hệ số góc $\ddot P = \qty{-1.34e-24}{s^{-1}}$. Bản ghi kéo dài $T = \qty{1.41e9}{s}$, nên hai đầu lệch khỏi đường thẳng $\ddot P\,T^2/12 = \qty{-0.22}{\micro s}$ còn khoảng giữa lệch $\qty{+0.11}{\micro s}$, đúng hình vòm của @fig:die-crab-period. Theo @eq:die-braking-index, với $P = \qty{0.0335}{s}$ và $\dot P = 4.20 \times 10^{-13}$ trung bình,
$$
n = 2 - \frac{\qty{0.0335}{s} \times (\qty{-1.34e-24}{s^{-1}})}{(4.20 \times 10^{-13})^2} = 2.25.
$$
Chỉ số nhỏ hơn 3, nên sao Con Cua không bị hãm như một nam châm quay trong chân không.

*Những gì phương pháp không làm được.* Tuổi đặc trưng giả thiết $n = 3$ và chu kì lúc sinh ngắn hơn hiện nay rất nhiều, nhưng sao Con Cua không thỏa điều nào. Với $n$ không đổi, tuổi thật là $t = \tau_\mathrm{c} \cdot \frac{2}{n-1}\left[1 - (P_0/P)^{n-1}\right]$, trong đó $P_0$ là chu kì lúc sinh [@lorimer2004]. Thay $t = \qty{972}{yr}$ rồi giải ra $P_0$: với $n = 3$ sao xung sinh ra với $P_0 = \qty{16.5}{ms}$, còn với $n = 2.25$ là $\qty{20.2}{ms}$. Dù thế nào, lúc sinh nó cũng chỉ quay nhanh gấp 1,7 đến 2 lần hiện nay, nên tuổi tính từ $P/(2\dot P)$ lớn hơn tuổi thật.

Bản thân chỉ số hãm cũng không chắc chắn, vì các đường khớp cho những đoạn giữa các lần glitch lớn năm 1989, 2004 và 2017 cho $n$ từ 2,28 đến 2,55. Sau mỗi lần glitch, $\dot f$ mất nhiều năm mới ổn định, và một đường khớp vắt qua các lần glitch sẽ trộn chúng vào. Công suất dựa vào $I = \qty{1e38}{kg.m^2}$, chỉ biết đến cỡ hệ số 2, nên $\dot E$ cũng bất định theo cùng hệ số ấy. Tuổi không cần $I$, vì $P$ và $\dot P$ đều đến từ việc đo thời gian các xung.
:::

Như vậy, bản ghi của một sao xung cho hệ số góc đến năm chữ số và tuổi sai không quá một phần ba. Phần lớn sao xung không có siêu tân tinh rõ năm, và tuổi đặc trưng của chúng, như trong @fig:die-ppdot, chỉ để tham khảo.
