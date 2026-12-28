---
title: "Thực hành: chiếc lò xo của một phân tử"
source: content/Q2-quantum-mechanics/04-the-harmonic-oscillator/09-qho-molecule-lab.md
source_hash: "1dde2842"
translator: agent
reviewed_by: ""
---

Chương này có hai bài thực hành. Ở bài thứ nhất, bạn lấy các mức của cacbon monoxit và tìm ra chiếc lò xo của nó, độ phi điều hoà của nó và dải của một phân tử nặng hơn. Bạn cần giấy và thước, hoặc một bảng tính. Ở bài thứ hai, bạn dựng một phân tử bằng hai chai nước, và tự tay kiểm tra khối lượng rút gọn.

::: lab lab:qho-molecule (Lò xo của cacbon monoxit) {kind=data data=nist-co-levels}
*Mục tiêu.* Tìm $\hbar\omega$ và $\chi$ của cacbon monoxit từ các mức thấp nhất của nó. Sau đó đoán trước dải của $\mathrm{^{13}CO}$ và độ sâu của cái giếng.

*Các con số lấy từ đâu.* Cacbon monoxit nóng phát sáng trong vùng hồng ngoại, vì các phân tử của nó bước xuống thang. Một máy quang phổ đo số sóng của hàng trăm vạch. Người ta khớp chúng với một công thức cho các mức, có sáu hằng số. Các hằng số nằm trong bảng của Huber và Herzberg [@huber1979], và NIST Chemistry WebBook cho xem miễn phí. @tbl:qho-levels ghi các mức suy ra từ chúng. Chúng được tính từ mức thấp nhất chứ không từ đáy giếng, vì ánh sáng chỉ cho thấy các hiệu.

| $n$ | $E_n - E_0$ ($\unit{cm^{-1}}$) | $n$ | $E_n - E_0$ ($\unit{cm^{-1}}$) |
| --- | --- | --- | --- |
| 0 | 0,0 | 6 | 12463,8 |
| 1 | 2143,3 | 7 | 14449,2 |
| 2 | 4260,1 | 8 | 16408,5 |
| 3 | 6350,4 | 9 | 18341,9 |
| 4 | 8414,5 | 10 | 20249,4 |
| 5 | 10452,2 | | |

: Các mức dao động thấp nhất của $\mathrm{^{12}C^{16}O}$, tính theo số sóng. {#tbl:qho-levels}

*Các bước làm.*

1. Lấy mỗi mức trừ đi mức đứng ngay trước nó. Bạn được mười bậc, từ $n = 0$ đến $n = 9$.
2. Vẽ độ lớn của mỗi bậc theo $n + 1$. Cho trục đứng chạy từ 1900 đến $\qty{2200}{cm^{-1}}$, nếu không bạn sẽ chẳng thấy gì nhiều. Ở bên trái, chừa chỗ cho $n + 1 = 0$.
3. Đặt thước dọc theo mười điểm và kẻ đường thẳng khớp nhất. Trong bảng tính thì hãy cho nó khớp đường thẳng.
4. Đọc giá trị của đường thẳng tại $n + 1 = 0$. Theo @eq:qho-shrink, đó là $\hbar\omega$ viết theo số sóng. Ở chỗ này không có bậc nào. Đó là bậc mà phân tử sẽ có nếu nó ở mãi dưới đáy giếng.
5. Tìm độ dốc của đường thẳng. Theo @eq:qho-shrink, nó là $-2\chi\,\hbar\omega$. Tính $\chi$.
6. Tính $D$ từ @eq:qho-depth. Số sóng $\qty{8065.5}{cm^{-1}}$ ứng với $\qty{1}{eV}$.
7. Đoán bậc thứ nhất của $\mathrm{^{13}CO}$ như trong @ex:qho-isotope, bằng các con số của chính bạn.
8. Với mỗi điểm, ghi lại hiệu giữa độ lớn của bậc và đường thẳng của bạn. Vẽ cả mười con số nhỏ này theo $n + 1$.
:::

## Bạn sẽ thấy gì

Các điểm nằm trên một đường thẳng đi xuống $\qty{26.2}{cm^{-1}}$ từ điểm này sang điểm kế tiếp, @fig:qho-lab-steps. Nếu phân tử là một lò xo hoàn hảo, đường thẳng sẽ nằm ngang.

::: figure fig:qho-lab-steps {fig=q2-04-lab-steps width=1}
(a) Mười bậc của cacbon monoxit và đường thẳng khớp nhất. Vòng tròn tại $n + 1 = 0$ là $\hbar\omega$. (b) Phần còn lại của các bậc khi bỏ đường thẳng đi. Thang chia ở đây mịn hơn 100 lần.
:::

Khớp qua cả mười điểm, ta được $\hbar\omega = \qty{2169.1}{cm^{-1}}$ và độ dốc $\qty{-26.20}{cm^{-1}}$. Vậy $\chi = 0{,}00604$. Trong bảng là 2169,81 và 0,00612. Tần số khớp đến 3 phần 10 000, và $\chi$ khớp đến 1,4 %. Dùng thước, bạn nên đạt sai lệch không quá $\qty{3}{cm^{-1}}$ và 3 %.

Độ sâu là $D = 2169{,}1/(4 \times 0{,}00604) = \qty{8.98e4}{cm^{-1}} = \qty{11.1}{eV}$, còn giá trị đo được là $\qty{11.2}{eV}$. Hãy dè dặt một chút với thành công này. Bạn mới nhìn 10 bậc mà đã kéo đường thẳng đến bậc 82. Đến cuối mà nó vẫn chỉ đúng như thế thì một phần là nhờ may.

Với $\mathrm{^{13}CO}$, các con số của bạn cho $2169{,}05 \times 0{,}97771 - 26{,}20 \times 0{,}95591 = \qty{2095.7}{cm^{-1}}$. Bậc đo được là $\qty{2096.07}{cm^{-1}}$.

*Nhìn vào phần còn lại.* Các con số nhỏ của bước 8 không rải rác một cách ngẫu nhiên. Chúng nằm trên một đường cong: số đầu tiên khoảng $+0{,}4$, các số ở giữa âm, và các số cuối lại dương. Sai số ngẫu nhiên của phép đo thì sẽ nhảy lên nhảy xuống. Một đường cong trơn nói rằng công thức quá đơn giản. Số hạng tiếp theo, có $(n + \frac12)^3$, đang thiếu. Vì thế, đường thẳng bạn kẻ hơi quá thoải ở đoạn đầu, và $\hbar\omega$ hơi quá nhỏ. Chỉ lấy năm bậc đầu tiên thì được 2169,6, $\chi = 0{,}00608$, và $\qty{2096.0}{cm^{-1}}$ cho $\mathrm{^{13}CO}$. Ở đây ít điểm hơn lại tốt hơn, vì sai số của công thức lớn hơn sai số của số liệu.

## Hai chai nước làm một phân tử

::: lab lab:qho-two-bottles (Hai chai nước trên một lò xo) {kind=home kit=kitchen}
*Mục tiêu.* Cho thấy hai vật trên một lò xo dao động nhanh hơn một vật, và khối lượng rút gọn cho đúng thừa số.

*Dụng cụ.* Hai chai nửa lít giống nhau và một chai 1,5 lít, tất cả đổ đầy nước và vặn chặt nắp. Một cán chổi, hai cái bàn cao bằng nhau, dây mảnh mà chắc, băng dính. Khoảng năm sợi dây chun mảnh. Một điện thoại quay được phim. Một cái thước.

*Dựng thí nghiệm.*

1. Gác cán chổi ngang qua khoảng trống giữa hai bàn, và dán chặt hai đầu xuống. Đánh dấu hai chỗ trên cán, cách nhau $\qty{40}{cm}$.
2. Ở mỗi chỗ đánh dấu, treo một chai nhỏ bằng dây buộc quanh cổ chai. Điểm giữa của mỗi chai phải ở dưới cán chổi $\qty{50}{cm}$.
3. Buộc các sợi dây chun nối tiếp nhau thành một chuỗi. Treo vào nó một thanh sô-cô-la $\qty{100}{g}$. Chuỗi phải dài thêm từ 6 đến $\qty{10}{cm}$. Nếu nó dài thêm nhiều hơn, hãy bỏ bớt dây chun.
4. Dán mỗi đầu chuỗi vào một chai, ở nửa chiều cao của chai. Chọn chuỗi ngắn đến mức nó kéo mỗi chai lệch khỏi phương thẳng đứng khoảng $\qty{6}{cm}$, @fig:qho-lab-setup. Khi đó nó luôn căng trong lúc hai chai dao động.

*Đo.* Quay phim mỗi lần chạy, và tìm trong phim thời gian của mười dao động đầy đủ.

5. *Không có lò xo.* Đẩy cả hai chai $\qty{2}{cm}$ về cùng một phía, dọc theo chuỗi, rồi thả ra. Chuỗi giữ nguyên độ dài, và bạn chỉ đo dao động của con lắc.
6. *Một đầu cố định.* Giữ yên một chai tại chỗ của nó, tì khuỷu tay lên bàn. Kéo chai kia ra xa $\qty{2}{cm}$ dọc theo chuỗi, rồi thả ra.
7. *Hai đầu tự do.* Kéo hai chai ra khỏi chỗ của chúng $\qty{2}{cm}$, về hai phía ngược nhau. Thả cả hai cùng một lúc.
8. *Hai đầu không bằng nhau.* Treo chai lớn vào chỗ của một chai nhỏ. Lại để điểm giữa của nó ở $\qty{50}{cm}$, và vẫn dùng chuỗi cũ. Bây giờ chai nặng chỉ bị kéo lệch đi một phần ba so với trước. Kéo chai nhỏ $\qty{3}{cm}$ và chai lớn $\qty{1}{cm}$, về hai phía ngược nhau, rồi thả ra.

::: safety
Một chai đầy nước rơi xuống có thể làm đau chân, nên hãy dán cán chổi thật chắc và đừng ngồi ở dưới. Đừng kéo căng chuỗi dây chun về phía mặt mình hay mặt người khác: dây có thể đứt và bật ra.
:::
:::

::: figure fig:qho-lab-setup {fig=q2-04-lab-setup width=1}
Phân tử làm bằng hai chai nước. Chuỗi dây chun kéo mỗi chai lệch một chút khỏi phương thẳng đứng (đường đứt nét). (a) Một chai được giữ, chai kia dao động. (b) Cả hai dao động ngược chiều nhau.
:::

*Phân tích.* Có hai lò xo tác dụng lên mỗi chai: trọng lượng của nó, làm cho nó thành một con lắc có tần số góc $\omega_\mathrm{p}$, và chuỗi dây chun có độ cứng $k$. Khi một đầu cố định, $\omega^2 = \omega_\mathrm{p}^2 + k/m$. Khi hai đầu tự do, chỉ khoảng cách là đáng kể, và khối lượng là khối lượng rút gọn: $\omega^2 = \omega_\mathrm{p}^2 + k/\mu$. Với hai chai giống nhau, đó là mode thứ hai của @eq:cpl-mode-2. Vậy hãy tính $\omega^2$ cho mỗi lần chạy rồi trừ đi $\omega_\mathrm{p}^2$ của bước 5. Phần còn lại là phần của chuỗi.

*Số đọc mô phỏng.* Các thời gian trong @tbl:qho-bottles lấy từ một phép tính với $k = \qty{12}{N/m}$, làm tròn đến $\qty{0.1}{s}$. Chúng không phải là số đo. Hãy dùng số đo của bạn.

| Lần chạy | Mười dao động (s) | $\omega^2$ ($\unit{s^{-2}}$) | sau khi trừ $\omega_\mathrm{p}^2$ | so với khi một đầu cố định |
| --- | --- | --- | --- | --- |
| không có lò xo | 14,2 | 19,6 | 0 | |
| một đầu cố định | 9,5 | 43,7 | 24,2 | 1 |
| hai đầu tự do, bằng nhau | 7,6 | 68,3 | 48,8 | 2,0 |
| hai đầu tự do, 0,5 và $\qty{1.5}{kg}$ | 8,7 | 52,2 | 32,6 | 1,35 |

: Số đọc mô phỏng của các chai nước. {#tbl:qho-bottles}

Lí thuyết nói rằng $m/\mu = 2$ với hai chai giống nhau. Với 0,5 và $\qty{1.5}{kg}$, khối lượng rút gọn là $\qty{0.375}{kg}$, và thừa số là $\frac43$. Sai số $\qty{0.1}{s}$ trong mười dao động làm các thừa số thay đổi khoảng 0,1. Vậy bạn phân biệt được 2 với $\frac43$, và cả hai với 1. Dây chun còn có một chút ma sát, và dao động tắt dần. Điều đó hầu như không làm thay đổi chu kì.

*Nếu không thành công.* Thừa số quá nhỏ: chuỗi bị chùng ở một đầu của dao động, hãy làm nó ngắn hơn hoặc cho dao động nhỏ hơn. Hai chai đung đưa lúc rộng lúc hẹp: bạn đã thả chúng không cùng lúc, và dao động của con lắc lẫn vào. Khi đó hãy đếm các thay đổi của khoảng cách giữa hai chai, đừng đếm dao động của một chai. Các chai gật gù: băng dính không ở nửa chiều cao của chúng.

::: check chk:qho-lab
1. Vì sao trong bài thứ nhất phải vẽ các điểm theo $n + 1$, và nếu vẽ theo $n$ thì kết quả nào sai?
2. Vì sao phần của con lắc được trừ đi dưới dạng $\omega_\mathrm{p}^2$ chứ không phải $\omega_\mathrm{p}$?
3. Hai chai của bạn đóng vai hai nguyên tử của một phân tử. Bạn sẽ lấy hai chai nào cho cacbon monoxit, và hai chai nào cho hiđrô clorua?
:::
