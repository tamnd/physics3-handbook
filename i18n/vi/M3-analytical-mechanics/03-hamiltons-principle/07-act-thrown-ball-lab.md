---
title: "Thực hành: tác dụng của một quả bóng được ném"
source: content/M3-analytical-mechanics/03-hamiltons-principle/07-act-thrown-ball-lab.md
source_hash: "4a9e1aa9"
translator: agent:m1ch12
reviewed_by: ""
---

Nguyên lí Hamilton đưa ra một khẳng định mà một chiếc điện thoại có thể kiểm tra. Quay video một quả bóng được ném, và tính tác dụng của đường đi nó đã đi và của các đường đi bị uốn khỏi nó. Nếu nguyên lí đúng, đường đi quay được nằm ở đáy của tác dụng, và các độ uốn của cả hai dấu làm nó tăng cùng một lượng. Quả bóng phải bay tự do, nên phép thử cần nhìn rõ cả chuyến bay. @fig:act-lab-setup cho thấy cách bố trí.

::: figure fig:act-lab-setup {fig=m3-03-lab-setup width=1}
Cách bố trí, không đúng tỉ lệ. (a) Như điện thoại nhìn thấy: một quả bóng được tung dọc theo một bức tường trơn, từ người này sang người kia. Một cây thước mét trên tường cho thang đo, ở ngay phía sau mặt phẳng của cú ném. (b) Nhìn từ trên xuống: điện thoại quay từ khoảng \qty{4}{m} phía trước, vuông góc với tường.
:::

## Những gì mô hình bỏ qua

Tác dụng của @sec:act-action có $\mathcal{L} = K - U$ cho một quả bóng trong trọng trường đều, không có không khí. Một quả bóng tennis chịu lực cản của không khí. Ở \qty{5}{m/s} lực này vào khoảng một phần hai mươi trọng lượng của nó, nên đường đi quay được không hẳn là một parabol. Bài thực hành vẫn dùng $\mathcal{L}$ không có lực cản, và hỏi đáy của tác dụng dời đi bao xa.

Nó dời ít. Các độ uốn của bài thực hành là $\varepsilon\sin(\pi t/T)$, như nhau trên hai nửa chuyến bay. Thành phần thẳng đứng của lực cản hướng xuống khi quả bóng đi lên và hướng lên khi nó rơi xuống. Tác dụng của nó lên độ uốn đối xứng gần như triệt tiêu nhau, và đáy dời đi chưa tới một milimét.

::: lab lab:act-thrown-ball (Tác dụng của một quả bóng được ném) {kind=home kit=extras}
*Mục tiêu.* Quay video một quả bóng được ném, tính tác dụng của đường đi của nó và của các đường đi bị uốn khỏi nó, và tìm độ uốn có tác dụng thấp nhất.

*Dụng cụ.* Một quả bóng tennis và một cân nhà bếp đọc tới \qty{1}{g}. Một cây thước mét và băng dính. Một điện thoại quay chậm được ở 240 khung hình một giây, và một giá đỡ cho nó. Một máy tính có Tracker, phần mềm phân tích video miễn phí, và một bảng tính. Một người bạn.

*Các bước.*

1. Cân quả bóng.
2. Dán cây thước mét nằm ngang lên một bức tường trơn, cao khoảng \qty{1}{m} trên sàn.
3. Đứng cách người bạn khoảng \qty{2.5}{m}, cả hai quay vai về phía tường, để cú ném đi qua ngay phía trước cây thước. Đo khoảng cách $d$ từ tường đến đường nối hai bàn tay ném và bắt, khoảng \qty{0.35}{m}.
4. Đặt điện thoại vuông góc với tường, khoảng \qty{4}{m} phía trước nó, để cả chuyến bay và cây thước lấp đầy khung hình. Đo khoảng cách $D$ từ nó đến tường.
5. Tung quả bóng từ dưới lên dọc theo tường, để nó lên cao khoảng \qty{0.8}{m}, và để bạn bắt nó. Quay mười cú ném.
6. Trong Tracker, tự đặt tốc độ khung hình là 240, đặt thang đo bằng cây thước, và theo dõi quả bóng trong mỗi khung hình của chuyến bay tự do. Cây thước ở xa điện thoại hơn quả bóng, nên hãy nhập chiều dài của nó là $(D - d)/D$ mét.
7. Chọn 193 khung hình bay tự do, \qty{0.800}{s}, và giữ một khung hình trong mỗi bốn khung hình: 49 điểm, cách nhau một phần sáu mươi giây.
8. Trong bảng tính, tính tác dụng của đường đi theo dõi được bằng @eq:act-discrete-action. Sau đó tính nó cho các đường đi có độ cao $z + \varepsilon\sin(\pi t/T)$, với $\varepsilon$ từ \qty{-0.10}{m} đến \qty{0.10}{m}.

::: safety
Tung từ dưới lên và nhẹ nhàng, tránh xa cửa sổ, đèn và mặt người. Để điện thoại ngoài đường bay của cú ném.
:::
:::

## Tác dụng của một đường đi quay được

Quả bóng đi ngang và đi lên, nên mỗi bước của tổng có hai thành phần của tốc độ. Với $\Delta t = 1/60$ giây, tác dụng là

$$ S_\mathrm{d} = \sum_{k=0}^{N-1}\Delta t\left[\frac{m}{2}\,\frac{(x_{k+1} - x_k)^2 + (z_{k+1} - z_k)^2}{\Delta t^2} - \frac{mg}{2}\,(z_k + z_{k+1})\right] . $$ {#eq:act-lab-action}

Một độ uốn chỉ đổi các độ cao, một lượng $\varepsilon\sin(\pi k/N)$ tại điểm $k$, và giữ nguyên hai đầu.

Vì sao một khung hình trong mỗi bốn? Mỗi dấu theo dõi được tản mát khoảng \qty{1}{mm}. Một tốc độ từ hai dấu cách nhau $\Delta t$ mang độ tản mát $\sqrt2\,\sigma/\Delta t$, và bình phương của nó thêm một độ lệch hệ thống vào số hạng động năng. Theo mỗi tọa độ độ lệch vào khoảng $m\sigma^2N/\Delta t$, tăng lên khi các khung hình gần nhau hơn. Trong các số đọc dưới đây nó là \qty{5.8}{mJ.s} khi dùng mọi khung hình, 8 phần trăm của tác dụng, và \qty{0.6}{mJ.s} khi dùng một trong bốn. Độ lệch gần như như nhau với mọi độ uốn, nên nó nâng cả đường cong và hầu như không dời đáy.

## Các số đọc

*Số đọc mô phỏng.* Các số dưới đây là số đọc mô phỏng, không phải đo thật. Chúng được lấy từ một mô hình quả bóng có lực cản của không khí, và độ tản mát \qty{1.0}{mm} ở mỗi dấu theo dõi được. Hãy tự làm một lần chạy và dùng số đọc của chính bạn.

Quả bóng có $m = \qty{58}{g}$, và chuyến bay theo dõi được kéo dài $T = \qty{0.800}{s}$. Nó đi ngang \qty{2.33}{m} và lên cao \qty{0.80}{m}. Tác dụng của đường đi theo dõi được là $S_0 = \qty{73.1}{mJ.s}$.

| $\varepsilon$ (m) | $S_\mathrm{d} - S_0$ (mJ s) | $\pi^2 m\varepsilon^2/(4T)$ (mJ s) |
| --- | --- | --- |
| -0,10 | 1,775 | 1,789 |
| -0,05 | 0,440 | 0,447 |
| -0,02 | 0,069 | 0,072 |
| 0 | 0 | 0 |
| 0,02 | 0,074 | 0,072 |
| 0,05 | 0,454 | 0,447 |
| 0,10 | 1,802 | 1,789 |

Mọi độ uốn đều làm tăng tác dụng, và mức tăng gần như như nhau ở hai phía (@fig:act-lab-path). Nó theo $\pi^2 m\varepsilon^2/(4T)$ của @eq:act-sine-bend trong vòng 1 phần trăm tại \qty{0.10}{m}. Khớp $S_\mathrm{d} - S_0 = b\varepsilon + c\varepsilon^2$ với các số đọc. Kết quả là $c = \qty{0.1788}{J.s/m^2}$, và đáy tại $\varepsilon^* = -b/(2c) = \qty{-0.37}{mm}$.

::: figure fig:act-lab-path {fig=m3-03-lab-path width=1}
Số đọc mô phỏng, không phải đo thật. (a) Các độ cao theo dõi được của quả bóng theo thời gian, một trong mỗi bốn khung hình (các chấm), và các đường đi bị uốn một lượng $\varepsilon = \pm\qty{0.10}{m}$ (màu xám). (b) Mức tăng của tác dụng theo độ uốn. Các thanh sai số, bằng một độ lệch chuẩn từ độ tản mát của các dấu, nhỏ hơn các chấm. Đường cong là $\pi^2 m\varepsilon^2/(4T)$. Đáy của nó nằm tại đường đi quay được.
:::

Hãy đọc kết quả cẩn thận. Độ cong $c$ do $m$ và $T$ quyết định, dù đường đi là gì. Độ uốn được cộng vào các số đọc, và số hạng động năng là một bình phương, nên $c$ chỉ kiểm tra phép tính. Vật lí nằm ở độ dốc $b$ tại $\varepsilon = 0$. Nó chỉ bằng không nếu đường đi quay được làm tác dụng dừng. Đáy nằm cách đường đi quay được \qty{0.4}{mm}, với các độ uốn \qty{100}{mm}.

## Độ bất định

Độ dốc $b$ là một tổng theo các độ cao theo dõi được, nên độ tản mát của các dấu cũng làm nó tản mát. Từ cú ném này sang cú ném khác đáy dời khoảng \qty{0.9}{mm}, và \qty{-0.37}{mm} nằm gọn trong khoảng đó. Các thanh sai số của @fig:act-lab-path (b) đến từ cùng tổng đó. Lực cản dời đáy một lượng \qty{-0.24}{mm} trong mô hình, nhỏ hơn độ tản mát.

Thang đo quan trọng hơn. Một thang đo sai 10 phần trăm làm các độ cao bằng 0,9 lần độ cao thật, như thể trọng trường là $0{,}9\,g$. Khi đó đường đi theo dõi được là một parabol cho một $g$ sai, và đáy dời một lượng $4T^2(0{,}1\,g)/\pi^3 = \qty{81}{mm}$ (@exr:act-lab-scale). Cây thước trên tường ở phía sau quả bóng, nên trông ngắn hơn thật. Nếu nhập nó là đủ một mét, với $D = \qty{4.0}{m}$ và $d = \qty{0.35}{m}$, mọi độ dài thành 1,10 lần độ dài thật. Khi đó đáy dời \qty{78}{mm} theo chiều ngược lại. Nếu nhập $(D - d)/D = 0{,}91$ mét, chỉ còn lại sai số của $d$: \qty{2}{cm} trên \qty{4}{m} là nửa phần trăm, tức \qty{4}{mm} ở đáy. Các số đọc mô phỏng không có sai số này; số đọc của bạn sẽ có. Tốc độ khung hình quan trọng nhất. Nhiều điện thoại lưu video quay chậm thành một video phát ở 30 khung hình một giây. Nếu để ở 30, mọi thời gian dài gấp tám lần, quả bóng có vẻ rơi với $g/64$, và đáy dời đi khoảng \qty{50}{m}.

Khối lượng nhân mọi tác dụng với cùng một thừa số. Một cái cân lệch \qty{1}{g} trên \qty{58}{g} làm các số trong bảng đổi 1,7 phần trăm và để đáy ở nguyên chỗ cũ.

::: check chk:act-lab
1. Vì sao độ cong của $S_\mathrm{d}(\varepsilon)$ không kiểm tra nguyên lí Hamilton, còn vị trí đáy của nó thì có?
2. Vì sao bài thực hành dùng một khung hình trong mỗi bốn mà không dùng tất cả?
3. Quả bóng nặng hơn bạn nghĩ \qty{1}{g}. Điều gì xảy ra với các số trong bảng và với đáy?
:::
