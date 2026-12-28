---
title: Tín hiệu và các hàm sin của nó
source: content/E2-electronics/02-signals-in-time-and-frequency/01-sig-signals.md
source_hash: "deda0a54"
translator: agent
reviewed_by: ""
---

Một *tín hiệu* là một hiệu điện thế hay một dòng điện mang thông tin qua cách nó thay đổi theo thời gian. Số đọc của một chip đo nhiệt độ, tín hiệu ra của một micrô, các bit trên dây USB và tiếng xì của một bộ khuếch đại khi không có gì ở đầu vào đều là tín hiệu. Mục này gọi tên các dạng thường gặp, mô tả một hàm sin bằng ba con số, rồi nêu ý tưởng xuyên suốt chương: mọi tín hiệu mà ta quan tâm đều là một tổng các hàm sin.

## Các dạng thường gặp

::: figure fig:sig-waveforms {fig=e2-02-waveforms width=1}
Năm tín hiệu trong cùng một khoảng thời gian. (a) Một hiệu điện thế không đổi, tín hiệu một chiều (DC). (b) Một hàm sin. (c) Một sóng vuông, nhảy qua lại giữa hai mức. (d) Một dãy xung ngắn. (e) Nhiễu, một hiệu điện thế thay đổi ngẫu nhiên quanh giá trị trung bình của nó; đường này do một chương trình tạo ra, chỉ để minh hoạ.
:::

@fig:sig-waveforms cho thấy năm dạng tín hiệu sẽ trở lại trong mọi chương của tập sách này. Một hiệu điện thế *không đổi*, như của một cục pin, được gọi là DC (viết tắt của dòng một chiều, kể cả khi đó là hiệu điện thế). Một *hàm sin*, như điện lưới hay tín hiệu của một âm thoa đặt trước micrô, lên xuống đều đặn và lặp lại. Một *sóng vuông* nhảy giữa hai mức, như chân của một vi điều khiển khi nó bật và tắt; E1 đã đưa một sóng vuông vào mạch RC ở @der:cur-rc-square. Một *xung* là một thay đổi ngắn so với một mức không đổi, như một bit trên đường dữ liệu hay tiếng tách của một ống đếm Geiger. *Nhiễu* thay đổi ngẫu nhiên, và Chương 7 dành riêng cho nó.

Phần lớn tín hiệu gồm một phần không đổi cộng với một phần biến thiên. Phần không đổi là giá trị trung bình của tín hiệu trong một thời gian dài, và một đồng hồ ở thang vôn một chiều đọc được nó, như @sec:ckt-multimeter đã chỉ ra với một sóng vuông. Phần biến thiên là phần còn lại: tín hiệu trừ đi giá trị trung bình. Một mạch có thể xử lí hai phần này rất khác nhau, và phần lớn chương này nói về những mạch giữ lại phần này và loại bỏ phần kia.

## Ba con số của một hàm sin

Một sóng hình sin là hiệu điện thế
$$ V(t) = V_0\cos(\omega t + \varphi) . $$ {#eq:sig-sine}
*Biên độ* $V_0$ là giá trị lớn nhất; khoảng dao động từ điểm thấp nhất đến điểm cao nhất, giá trị *đỉnh–đỉnh*, là $2V_0$. Tần số góc $\omega$ tính bằng radian trên giây, còn tần số $f = \omega/2\pi$ tính bằng héc đếm số chu kì trong mỗi giây; một chu kì kéo dài $T = 1/f$. *Pha* $\varphi$ cho biết hàm sin đang ở chỗ nào trong chu kì của nó tại $t = 0$. Pha là một góc: pha $90^\circ$ là một phần tư chu kì.

Giá trị hiệu dụng của một hàm sin là $V_0/\sqrt{2}$ (@eq:lac-rms), và nó quyết định công suất trên một điện trở. Điện lưới ở Việt Nam là $\qty{220}{V}$ hiệu dụng, nên biên độ của nó là $\qty{311}{V}$. Bảng thông số và đồng hồ đo cho giá trị hiệu dụng nếu không nói khác; chương này cho biên độ nếu không nói là hiệu dụng.

::: figure fig:sig-sine-terms {fig=e2-02-sine-terms width=0.9}
Hai hàm sin cùng tần số $\qty{1}{kHz}$. Đường liền có biên độ $V_0$ và chu kì $T = \qty{1}{ms}$. Đường đứt nét có biên độ nhỏ hơn và trễ $\Delta t = \qty{0.1}{ms}$, một phần mười chu kì, nên pha của nó là $-36^\circ$ so với đường thứ nhất.
:::

Pha thường là một độ trễ. Một hàm sin trễ một khoảng thời gian $\Delta t$ là $V_0\cos(\omega(t - \Delta t)) = V_0\cos(\omega t - \omega\Delta t)$, nên độ trễ cho pha $\varphi = -\omega\Delta t$. Ở @fig:sig-sine-terms, hàm sin đứt nét $\qty{1}{kHz}$ đến muộn $\qty{0.1}{ms}$, một phần mười chu kì của nó, và pha của nó là $-360^\circ/10 = -36^\circ$. Cùng một độ trễ là một pha khác ở tần số khác: $-3{,}6^\circ$ ở $\qty{100}{Hz}$, $-360^\circ$ ở $\qty{10}{kHz}$, trông như không dịch chút nào. Pha và độ trễ chỉ là một khi xét từng hàm sin một, và @sec:sig-frequency-response sẽ gặp những mạch có pha không ứng với một độ trễ cố định.

## Sóng vuông là một tổng các hàm sin

::: figure fig:sig-square-sum {fig=e2-02-square-sum width=1}
Một sóng vuông giữa $-A$ và $+A$ (nét mảnh màu xám) và tổng của các số hạng đầu tiên trong @eq:sig-square-series. (a) Một số hạng, hàm sin cùng tần số: biên độ của nó là $4A/\pi = 1{,}27A$. (b) Ba số hạng, ở $f$, $3f$ và $5f$. (c) Hai mươi số hạng, đến $39f$: các đoạn đỉnh gần như phẳng, và gần mỗi bước nhảy tổng vọt lố khoảng 9 phần trăm của bước nhảy.
:::

Xét một sóng vuông tần số $f$ nhảy giữa $-A$ và $+A$, các bước nhảy được đặt sao cho sóng bằng $+A$ trong nửa đầu của mỗi chu kì. Nó là một tổng các hàm sin:
$$ V(t) = \frac{4A}{\pi}\left[\sin(\omega t) + \frac{1}{3}\sin(3\omega t) + \frac{1}{5}\sin(5\omega t) + \frac{1}{7}\sin(7\omega t) + \cdots\right] , $$ {#eq:sig-square-series}
với $\omega = 2\pi f$. Chỉ có các bội lẻ của $f$, và số hạng thứ $n$ có biên độ $4A/(\pi n)$. Hàm sin cùng tần số với sóng là *thành phần cơ bản* của nó; các hàm sin ở $3f$, $5f$ và các tần số còn lại là các *hoạ âm* của nó. Cách tìm độ lớn của chúng, bằng một tích phân trên một chu kì, là chuỗi Fourier [@fourier1822], và math3:C6 chứng minh rằng tổng đó cho lại đúng sóng ban đầu. Ở đây chỉ cần nhìn tổng lớn dần trong @fig:sig-square-sum. Một hàm sin là một bản sao thô. Ba hàm sin đã có các đoạn đỉnh phẳng còn gợn sóng. Hai mươi hàm sin bám sát sóng vuông ở mọi chỗ, trừ gần các bước nhảy.

Hai đặc điểm của chuỗi nói lên nhiều điều về tín hiệu. Thứ nhất, các hoạ âm giảm chậm, theo $1/n$. Sự giảm chậm đó là do các bước nhảy: một sóng có bước nhảy đột ngột cần những hàm sin tần số cao để dựng nên nó, và bước nhảy càng dốc thì tần số cần càng cao. Một sóng trơn, như sóng tam giác ở @exr:sig-triangle, có các hoạ âm giảm theo $1/n^2$. Thứ hai, tổng với một số hữu hạn số hạng vọt lố gần mỗi bước nhảy khoảng 9 phần trăm của bước nhảy, và thêm số hạng chỉ làm chỗ vọt lố hẹp hơn chứ không thấp hơn. Một mạch cho qua các hàm sin đến một tần số nào đó và cắt hết phía trên cũng tạo ra chỗ vọt lố như vậy trên một sóng vuông, và @sec:sig-second-order sẽ gặp một mạch bậc hai dao động rung sau một bước nhảy.

Công suất của một tổng các hàm sin có tần số khác nhau bằng tổng công suất của chúng. Trong một thời gian dài, tích của hai hàm sin khác tần số có trung bình bằng không, nên trung bình bình phương của tổng bằng tổng các trung bình bình phương, mỗi cái là $V_n^2/2$. Điều này cho một phép kiểm tra @eq:sig-square-series, và một con số hữu ích.

::: example ex:sig-square-power (Công suất của sóng vuông nằm ở đâu)
*Bài toán.* Một sóng vuông giữa $-A$ và $+A$ được đặt vào hai đầu một điện trở. Phần công suất nằm trong thành phần cơ bản là bao nhiêu? Phần nằm trong ba số hạng đầu, ở $f$, $3f$ và $5f$, là bao nhiêu?

*Lời giải.* Sóng vuông luôn bằng $A$ hoặc $-A$, nên trung bình bình phương của nó là $A^2$. Thành phần cơ bản có biên độ $4A/\pi$, nên trung bình bình phương của nó là $(4A/\pi)^2/2 = 8A^2/\pi^2$. Tỉ lệ là
$$ \frac{8}{\pi^2} = 0{,}811 . $$
Các hoạ âm ở $3f$ và $5f$ thêm $1/9$ và $1/25$ của thành phần cơ bản, nên ba số hạng đầu chứa $0{,}811 \times (1 + 1/9 + 1/25) = 0{,}933$ công suất.

*Kiểm tra.* Tất cả các số hạng gộp lại phải cho toàn bộ công suất, nên $(8/\pi^2)(1 + 1/9 + 1/25 + \cdots) = 1$, và tổng nghịch đảo bình phương các số lẻ là $\pi^2/8 = 1{,}2337$. Cộng năm số hạng đầu: $1 + 0{,}1111 + 0{,}0400 + 0{,}0204 + 0{,}0123 = 1{,}1838$, và phần còn lại của chuỗi bù vào phần thiếu một cách chậm chạp, như các số hạng $1/n^2$ vẫn thế. Một sóng vuông giữ bốn phần năm công suất trong thành phần cơ bản, và một phần mười lăm ở phía trên hoạ âm bậc năm.
:::

## Phổ

::: figure fig:sig-spectra {fig=e2-02-spectra width=1}
Hai phổ: biên độ của mỗi hàm sin theo tần số của nó, với các tín hiệu lặp lại ở $\qty{1}{kHz}$. (a) Một sóng vuông giữa $\qty{-0.5}{V}$ và $\qty{0.5}{V}$: các vạch ở các bội lẻ của $\qty{1}{kHz}$, cao $\qty{0.637}{V}$, $\qty{0.212}{V}$, $\qty{0.127}{V}$, v.v. (b) Một dãy xung từ $\qty{0}{V}$ đến $\qty{1}{V}$, mỗi xung kéo dài một phần mười chu kì: các vạch ở mọi bội của $\qty{1}{kHz}$, lúc đầu gần bằng nhau, với một khoảng trống ở $\qty{10}{kHz}$; như vậy các xung hẹp trải công suất của chúng ra nhiều hoạ âm.
:::

Đồ thị biên độ của các hàm sin theo tần số của chúng là *phổ* của tín hiệu. Một tín hiệu lặp lại với tần số $f$ chỉ có vạch ở $f$ và các bội của nó, như ở @fig:sig-spectra. Sóng vuông $\qty{1}{kHz}$ giữa $\qty{-0.5}{V}$ và $\qty{0.5}{V}$ có các vạch $\qty{0.637}{V}$ ở $\qty{1}{kHz}$, $\qty{0.212}{V}$ ở $\qty{3}{kHz}$, $\qty{0.127}{V}$ ở $\qty{5}{kHz}$, theo @eq:sig-square-series với $A = \qty{0.5}{V}$. Một dãy xung ngắn có vạch ở mọi bội của tần số của nó, gần bằng nhau cho đến cỡ nghịch đảo của độ rộng một xung: xung càng ngắn, phổ của nó càng rộng. Phần không đổi, giá trị trung bình, là một vạch ở tần số không. Một tín hiệu không lặp lại, như tiếng nói, có phổ là một đường cong trơn chứ không phải một tập các vạch, còn nhiễu có phổ trải ra trên mọi tần số.

Máy tính tìm phổ của một tín hiệu đã ghi bằng phép biến đổi Fourier nhanh, một thuật toán mà math3:C6 giải thích. Có những chương trình miễn phí hiện phổ của tín hiệu ở đầu vào âm thanh của máy tính ngay khi bạn đang xem, và nửa sau của chương này biến điều đó thành một dụng cụ đo. Huýt sáo vào micrô, phổ hiện một vạch dịch chuyển khi cao độ thay đổi. Ngân nga, phổ hiện một hàng vạch, một thành phần cơ bản và các hoạ âm của nó. Hai bức tranh của một tín hiệu, đường vẽ theo thời gian và phổ của nó, chứa cùng một thông tin, và mỗi bức tranh trả lời một số câu hỏi dễ hơn.

## Vì sao là hàm sin

Vì sao lại tách tín hiệu thành các hàm sin mà không thành các sóng vuông hay các xung? Vì điều mà một mạch gồm điện trở, tụ điện và cuộn cảm làm với một hàm sin. Ở @sec:lac-ac, E1 đã chỉ ra rằng sau khi quá trình ban đầu tắt đi, một mạch như thế được kích thích bằng một hàm sin có những hàm sin cùng tần số ở mọi chỗ trong mạch: chỉ biên độ và pha của chúng khác nhau. Không dạng nào khác giữ được hình dạng của mình. Một sóng vuông đi vào mạch RC thì đi ra bị bo tròn (@fig:cur-rc-square); một hàm sin đi vào thì đi ra vẫn là hàm sin.

Các mạch này cũng tuyến tính, như @sec:ckt-node-voltages đã chỉ ra với điện trở: đáp ứng với một tổng các tín hiệu vào bằng tổng các đáp ứng với từng tín hiệu. Vậy kế hoạch là thế này. Tách tín hiệu vào thành các hàm sin. Tìm xem mạch làm gì với hàm sin ở mỗi tần số: một thay đổi biên độ và một độ dịch pha. Cộng các hàm sin đi ra. Bước thứ hai là việc của mục sau, và nó chỉ cần phasor của E1.

::: check chk:sig-signals
1. Điện lưới $\qty{220}{V}$ hiệu dụng có tần số $\qty{50}{Hz}$. Cho biên độ, giá trị đỉnh–đỉnh, chu kì và tần số góc của nó.
2. Một hàm sin $\qty{2}{kHz}$ đến trễ $\qty{50}{\mu s}$. Pha của nó là bao nhiêu? Pha của một hàm sin $\qty{20}{kHz}$ có cùng độ trễ là bao nhiêu?
3. Một sóng vuông giữa $\qty{0}{V}$ và $\qty{2.0}{V}$ có tần số $\qty{500}{Hz}$. Giá trị trung bình của nó là bao nhiêu? Cho tần số và biên độ của ba hàm sin đầu tiên trong phần biến thiên của nó.
4. Một tín hiệu gồm $\qty{1.0}{V}$ không đổi cộng với một hàm sin biên độ $\qty{1.0}{V}$. Giá trị hiệu dụng của nó là bao nhiêu?
:::
