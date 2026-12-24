---
title: Âm sắc
source: content/B1-physics-of-everyday-things/09-music/04-mus-timbre.md
source_hash: "9a78503a"
translator: agent
reviewed_by: ""
---

Nhờ một người bạn chơi nốt La trên Đô giữa bằng sáo, rồi bằng violin, trong khi bạn đứng ở phòng bên. Hai nốt có cùng cao độ, $\qty{440}{Hz}$, và chúng có thể to như nhau. Vậy mà bạn biết ngay nốt nào là của cây nào, và một cây clarinet hay một cây guitar trên cùng nốt đó cũng dễ nhận ra như thế. Cao độ và độ to như nhau, nên phải có một điều khác trong sóng khác đi. Đó là gì?

## Một nốt là một tổng các hoạ âm

Mọi âm lặp lại với chu kì $1/f_1$ đều có thể dựng từ các âm thuần ở $f_1$, $2f_1$, $3f_1$ và tiếp tục như thế. M2 chỉ cách tìm phần của mỗi âm, bằng phương pháp Fourier (@sec:stw-fourier-series). Một dây hay một ống tự tạo ra một tổng như vậy, vì nó dao động ở nhiều mode cùng lúc (@sec:mus-strings). Tai nghe tổng đó như một nốt duy nhất ở cao độ $f_1$. Độ mạnh của các hoạ âm cho nốt màu sắc của nó, tức [âm sắc]{.idx} của nó.

Một danh sách các độ mạnh, mỗi độ mạnh cho một hoạ âm, là [phổ]{.idx} của nốt. Ta ghi mỗi độ mạnh bằng một mức tính bằng đêxiben, so với hoạ âm mạnh nhất của cùng nốt đó. Một hoạ âm ở $-20$ dB có biên độ bằng một phần mười biên độ của hoạ âm mạnh nhất, theo quy tắc của @eq:mus-decibel. Một hoạ âm ở $-40$ dB có một phần trăm.

Bộ dữ liệu `instrument-notes` chứa bốn nốt thật, thu âm ở Đại học Iowa [@fritts2026]. Một cây sáo, một cây clarinet, một cây violin và một cây guitar, mỗi cây chơi nốt A4, to. Chương trình `fetch.py` của bộ dữ liệu lấy nửa giây của mỗi bản thu. Nó tìm tần số cơ bản rồi đo mười hai hoạ âm đầu tiên. @fig:mus-spectra cho thấy bốn phổ.

::: figure fig:mus-spectra {fig=b1-09-spectra width=1}
Phổ của nốt A4 trên bốn nhạc cụ, từ bộ dữ liệu `instrument-notes` [@fritts2026]. Các ô cho thấy (a) sáo, (b) clarinet, (c) violin và (d) guitar. Mỗi cột là mức của một hoạ âm, tính bằng đêxiben so với hoạ âm mạnh nhất của nốt đó. Các tần số cơ bản đo được là 444,75; 440,50; 442,50 và $\qty{434.50}{Hz}$.
:::

Bốn nốt có chung các tần số, ở các bội nguyên của khoảng $\qty{440}{Hz}$. Chúng khác nhau ở độ cao của các cột.

- Sáo có ba hoạ âm mạnh. Hoạ âm thứ hai của nó mạnh nhất, với hoạ âm thứ nhất ở $-5{,}0$ dB và hoạ âm thứ ba ở $-3{,}5$ dB. Từ hoạ âm thứ tư trở lên, hoạ âm nào cũng thấp hơn ít nhất 16 dB. Ít hoạ âm cho một nốt êm và tròn.
- Clarinet có một tần số cơ bản mạnh, và bốn hoạ âm kế tiếp của nó nằm giữa $-9$ và $-19$ dB. @sec:mus-pipes chỉ thấy các hoạ âm lẻ ở một ống kín một đầu. Quy tắc đó đúng với các nốt trầm của clarinet. Nốt A4 này là một nốt cao hơn, được chơi với ống ở một mode cao hơn, và các hoạ âm chẵn của nó có mặt.
- Violin giàu hoạ âm nhất. Hoạ âm thứ năm của nó chỉ thấp hơn tần số cơ bản 4,3 dB, và hoạ âm thứ bảy chỉ thấp hơn 5,1 dB. Cả bảy hoạ âm đầu tiên đều nằm trong khoảng 15 dB dưới tần số cơ bản. Nhiều hoạ âm mạnh cho một nốt sáng và gắt.
- Guitar có hai hoạ âm đầu tiên bằng nhau, ba hoạ âm kế tiếp gần $-11$ dB, rồi một chỗ hụt ở hoạ âm thứ bảy, ở $-30{,}6$ dB.

Một bản thu là một ví dụ, không phải chính nhạc cụ. Một cây sáo khác, một người chơi khác hay một căn phòng khác cho các cột khác. Dù vậy, dạng chung đủ bền để bạn gọi được tên nhạc cụ từ phổ.

## Chỗ gảy dây

Một người chơi guitar có thể đổi âm sắc mà không đổi nốt. Gảy ở trên lỗ thoát âm cho một nốt ấm và êm. Gảy sát ngựa đàn cho một nốt mỏng và sáng, ở cùng cao độ. M2 tìm biên độ của mỗi mode của một dây bị kéo lệch ở một điểm rồi thả ra (@eq:stw-pluck-coefficients). Với một cú gảy tới độ cao $h$ ở phần $\beta$ của chiều dài, mode $n$ có biên độ
$$ b_n = \frac{2h}{n^2\pi^2\beta(1 - \beta)}\,\sin(n\pi\beta) . $$ {#eq:mus-pluck}
Định luật đúng cho một dây mảnh, mềm, bị kéo thành một góc nhọn, với độ dốc nhỏ. Thừa số $1/n^2$ làm các hoạ âm cao yếu. Hàm sin bằng không với mỗi mode có một nút ở điểm gảy, nên một cú gảy ở đó không thể khởi động mode ấy.

@fig:mus-pluck so sánh hai cú gảy. Ở giữa dây, $\beta = 1/2$, mọi mode chẵn có một nút ở điểm gảy và vắng mặt. Các mode lẻ giảm nhanh: mode thứ ba có biên độ bằng $1/9$ biên độ của tần số cơ bản, tức $-19{,}1$ dB. Gần ngựa đàn, ở $\beta = 1/10$, hoạ âm thứ hai ở $-6{,}5$ dB và hoạ âm thứ ba ở $-10{,}7$ dB. Phần lớn hơn của âm nằm ở các hoạ âm cao, và nốt nghe sáng hơn. Trong bản động của hình, bạn có thể gảy dây ở bất kì điểm nào và xem phổ thay đổi.

::: figure fig:mus-pluck {fig=b1-09-pluck width=1 interactive=mus-string-modes}
Một dây được gảy (a) ở giữa và (b) ở một phần mười chiều dài tính từ ngựa đàn, vẽ ở lúc thả ra. Mỗi ô cũng cho mức của mười hai hoạ âm đầu tiên so với tần số cơ bản, từ @eq:mus-pluck. Một cú gảy ở giữa không có hoạ âm chẵn. Một cú gảy gần đầu dây có các hoạ âm cao mạnh, và chỉ hoạ âm thứ mười của nó vắng mặt.
:::

Cây guitar của @fig:mus-spectra chơi A4 ở phím đàn thứ năm, nên dây của nó dao động trên $\qty{487}{mm}$. Hoạ âm thứ bảy của nó yếu. Một cú gảy ở một phần bảy chiều dài, cách ngựa đàn khoảng $\qty{7}{cm}$, sẽ cho đúng một chỗ hụt như thế. Tuy vậy, các mức khác của nó không theo @eq:mus-pluck. Một ngón tay tạo một góc tròn chứ không nhọn, và thân đàn truyền một số tần số tốt hơn các tần số khác. Hình mở đầu chương, @fig:mus-opening, dùng một cú gảy ở một phần năm, không có hoạ âm thứ năm.

## Lúc bắt đầu và lúc kết thúc của một nốt

Một phổ mô tả phần ổn định của một nốt, nhưng một nốt còn bắt đầu và dừng lại. Bấm nút ghi âm trên điện thoại và gảy một dây guitar. Âm vọt lên trong vài phần nghìn giây rồi tắt dần. Sáo hay violin bắt đầu chậm hơn. Hơi thổi hay cây vĩ cần vài phần trăm giây để dựng nên dao động. Sau đó nó giữ nốt chừng nào người chơi còn tiếp tục. Lúc bắt đầu của một nốt là [phần khởi âm]{.idx} của nó, và tai dùng nó, cùng với phổ, để phân biệt các nhạc cụ.

@fig:mus-decay theo dõi ba hoạ âm đầu tiên của nốt guitar sau cú gảy. Trong 0,3 s đầu tiên, tần số cơ bản giảm 13 dB. Rồi nó giảm đều, khoảng 14 dB mỗi giây từ 0,5 s tới 2,5 s, sau đó nhanh hơn, và thấp hơn 60 dB sau 3,1 s. Hoạ âm thứ hai và thứ ba tắt nhanh hơn và chạm tới nhiễu của bản thu, ở $-60$ dB, trong vòng 1,3 s. Vậy nốt tối dần khi nó tắt.

::: figure fig:mus-decay {fig=b1-09-decay width=0.85}
Mức của ba hoạ âm đầu tiên của nốt guitar A4 theo thời gian sau cú gảy, từ bộ dữ liệu `instrument-notes` [@fritts2026]. Mỗi mức được đo trên một khoảng 0,05 s và ghi bằng đêxiben so với mức lớn nhất của tần số cơ bản. Các mức ở $-60$ dB nằm ở nhiễu của bản thu.
:::

Vì sao các hoạ âm cao tắt trước? Một dây mất một ít năng lượng trong mỗi chu kì: vào không khí, vào ngựa đàn, và vào ma sát bên trong kim loại khi nó uốn. Một hoạ âm cao thực hiện nhiều chu kì mỗi giây hơn tần số cơ bản, và nó uốn dây thành những đường cong ngắn hơn. Vì thế nó mất năng lượng sớm hơn.

## Một phổ trên điện thoại

Một chiếc điện thoại có thể vẽ một phổ. Ứng dụng miễn phí phyphox có một công cụ tên Audio Spectrum, ghi một đoạn âm ngắn và cho thấy độ mạnh ở mỗi tần số. Cầm điện thoại gần một cây guitar và gảy một dây buông. Một hàng đỉnh hiện ra, ở các bội nguyên của tần số cơ bản. Điện thoại có một micro nhỏ và căn phòng thêm tiếng vang, nên độ cao của các đỉnh chỉ gần đúng. Tần số của chúng thì rõ nét.

Giọng của chính bạn cũng dùng được. Hát "u" trên một nốt đều, rồi "i" trên cùng nốt đó. Các đỉnh ở nguyên các tần số cũ, vì cao độ không đổi. Độ cao của chúng thay đổi. Hình dạng miệng bạn làm một số hoạ âm to hơn các hoạ âm khác, và bạn nghe sự thay đổi đó như một nguyên âm khác.

::: check chk:mus-timbre
1. Dùng @eq:mus-pluck. Những hoạ âm nào vắng mặt khi một dây được gảy ở một phần ba chiều dài?
2. Với một cú gảy ở giữa, tìm mức của hoạ âm thứ năm tính bằng đêxiben so với tần số cơ bản.
3. Một điện thoại cho thấy các đỉnh ở $\qty{196}{Hz}$, $\qty{392}{Hz}$, $\qty{588}{Hz}$ và $\qty{784}{Hz}$. Cao độ của nốt là gì, và một cây guitar và một cây violin trên nốt này khác nhau thế nào trên màn hình?
:::
