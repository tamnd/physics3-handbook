---
title: Quãng đường dừng xe
source: content/S14-motion-and-newtons-laws/03-acceleration-on-a-line/05-acc-stopping.md
source_hash: "e25e760b"
translator: agent
reviewed_by: ""
---

Một đứa trẻ chạy ra đường, và người lái một ô tô dừng xe. Ô tô không dừng ngay lập tức. Trước hết người lái thấy mối nguy và đưa chân sang bàn đạp phanh, và trong thời gian đó ô tô giữ nguyên tốc độ. Sau đó phanh làm ô tô chậm dần cho tới khi đứng yên. Mục này cho mỗi phần một công thức từ @sec:acc-equations. Sau đó nó kiểm tra công thức với bảng của Bộ luật Giao thông Đường bộ Anh (Highway Code), các quy tắc đi đường ở Vương quốc Anh [@dft-highway-code].

## Phản xạ và phanh

**Quãng đường phản xạ** là quãng đường mà ô tô đi được trong khi người lái phản ứng, trước khi phanh có tác dụng. Thời gian này là thời gian phản xạ $t_r$. Trong thời gian đó ô tô giữ nguyên tốc độ $v$, nên quãng đường phản xạ là $v t_r$.

**Quãng đường phanh** là quãng đường mà ô tô đi được từ lúc phanh có tác dụng cho tới khi xe dừng. Trong mục này $a$ là độ lớn của gia tốc hãm, một số dương. Trên trục theo chiều chuyển động, gia tốc là $-a$. Phương trình $v^2 = v_0^2 + 2a\,\Delta x$ của @sec:acc-equations, với vận tốc đầu $v$, vận tốc cuối bằng không và gia tốc $-a$, cho $0 = v^2 - 2a\,\Delta x$. Vậy quãng đường phanh là $v^2/(2a)$.

**Quãng đường dừng xe** $d$ là tổng của hai phần:
$$ d = v t_r + \frac{v^2}{2a}. $$
Công thức đúng cho một ô tô trên một con đường thẳng, với một thời gian phản xạ và một gia tốc hãm không đổi trong khi ô tô phanh. @fig:acc-stopping-vt cho thấy hai phần trên một đồ thị vận tốc theo thời gian. Như ở @sec:acc-area, quãng đường phản xạ là diện tích của hình chữ nhật và quãng đường phanh là diện tích của tam giác.

::: figure fig:acc-stopping-vt {fig=s14-03-stopping-vt width=0.9}
Vận tốc của một ô tô dừng lại từ 30 dặm/giờ (mph) (\qty{13.4}{m/s}), với các quãng đường của Bộ luật Giao thông Đường bộ Anh. Trong \qty{0.67}{s} người lái phản ứng và ô tô giữ nguyên tốc độ: hình chữ nhật màu xám là quãng đường phản xạ, \qty{9}{m}. Sau đó ô tô chậm lại, ở đây vẽ với tốc độ giảm đều, và dừng tại \qty{2.76}{s}: tam giác tô đậm là quãng đường phanh, \qty{14}{m}.
:::

## Bảng của Bộ luật Giao thông Đường bộ Anh

Quy tắc 126 của Bộ luật Giao thông Đường bộ Anh cho các quãng đường dừng xe điển hình của một ô tô ở sáu tốc độ, tính bằng mét và bằng feet [@dft-highway-code]. Các tốc độ tính bằng dặm trên giờ (mph); một dặm trên giờ đúng bằng \qty{0.44704}{m/s}. Bảng cho các quãng đường tính bằng mét, kèm các tốc độ tính bằng m/s, và @fig:acc-stopping-bars vẽ chúng thành các thanh. Bộ luật gọi các quãng đường này là một hướng dẫn chung. Chúng phụ thuộc vào sự chú ý của người lái, mặt đường, thời tiết và tình trạng của xe.

| Tốc độ (mph) | 20 | 30 | 40 | 50 | 60 | 70 |
| --- | --- | --- | --- | --- | --- | --- |
| Tốc độ $v$ (m/s) | 8,94 | 13,41 | 17,88 | 22,35 | 26,82 | 31,29 |
| Quãng đường phản xạ (m) | 6 | 9 | 12 | 15 | 18 | 21 |
| Quãng đường phanh (m) | 6 | 14 | 24 | 38 | 55 | 75 |
| Quãng đường dừng xe $d$ (m) | 12 | 23 | 36 | 53 | 73 | 96 |
| $d/v$ (s) | 1,34 | 1,71 | 2,01 | 2,37 | 2,72 | 3,07 |

::: figure fig:acc-stopping-bars {fig=s14-03-stopping-bars width=1 interactive=acc-stopping}
Các quãng đường dừng xe điển hình của Bộ luật Giao thông Đường bộ Anh ở sáu tốc độ. Mỗi thanh gồm quãng đường phản xạ (màu xám) và quãng đường phanh (tô đậm), với quãng đường dừng xe ở đầu thanh [@dft-highway-code].
:::

Mỗi phần tăng theo tốc độ như thế nào? Quãng đường phản xạ tăng tỉ lệ với tốc độ: mỗi quãng đường phản xạ chia cho tốc độ tương ứng cho cùng một thời gian, \qty{0.67}{s}. Quãng đường phanh tăng nhanh hơn. Từ 30 mph tới 60 mph tốc độ tăng gấp đôi, và quãng đường phanh tăng từ \qty{14}{m} lên \qty{55}{m}, khoảng bốn lần. Đó là điều mà công thức $v^2/(2a)$ nói cho một $a$ không đổi.

## Khớp công thức với bảng

Liệu một thời gian phản xạ và một gia tốc hãm có cho được cả bảng không? Hãy chia công thức của $d$ cho $v$:
$$ \frac{d}{v} = t_r + \frac{1}{2a}\,v. $$
Biểu thức này có dạng $y = mx + b$. Vậy đồ thị của $d/v$ theo $v$ là một đường thẳng, với tung độ gốc $t_r$ và độ dốc $1/(2a)$. Hình (b) của @fig:acc-stopping-fit vẽ hàng cuối của bảng theo hàng thứ hai. Sáu điểm nằm gần một đường thẳng. Một đường xu hướng (@sec:msr-graphs) cho tung độ gốc \qty{0.66}{s} và độ dốc \qty{0.0767}{s^2/m}. Vậy thời gian phản xạ là $t_r = \qty{0.66}{s}$, và gia tốc hãm là
$$ a = \frac{1}{2 \times \qty{0.0767}{s^2/m}} = \qty{6.52}{m/s^2}. $$
Với hai số này, công thức cho mỗi quãng đường dừng xe của bảng sai lệch không quá \qty{0.4}{m}, như hình (a) của @fig:acc-stopping-fit cho thấy.

::: figure fig:acc-stopping-fit {fig=s14-03-stopping-fit width=1}
Khớp công thức $d = v t_r + v^2/(2a)$ với các quãng đường dừng xe của Bộ luật Giao thông Đường bộ Anh. (a) Quãng đường dừng xe theo tốc độ, với đường cong khớp, và riêng phần phản xạ $v t_r$, vẽ nét đứt. (b) Quãng đường dừng xe chia cho tốc độ, theo tốc độ. Đường xu hướng cắt trục đứng tại $t_r = \qty{0.66}{s}$, và độ dốc $1/(2a)$ của đường này là \qty{0.0767}{s^2/m}.
:::

Thời gian phản xạ tìm được từ phép khớp, \qty{0.66}{s}, gần với \qty{0.67}{s} của cột phản xạ. Sai khác nhỏ đến từ các quãng đường phanh, mà bảng làm tròn tới mét. Hai hàng của bảng là đủ để tìm hai ẩn số, như ví dụ sau cho thấy.

::: example ex:acc-two-rows (Thời gian phản xạ và gia tốc hãm từ hai hàng)
Hãy dùng các hàng cho 30 mph và 70 mph của bảng để tìm $t_r$ và $a$.

Ở 30 mph, $v = \qty{13.41}{m/s}$ và $d = \qty{23}{m}$, nên $d/v = \qty{1.715}{s}$. Ở 70 mph, $v = \qty{31.29}{m/s}$ và $d = \qty{96}{m}$, nên $d/v = \qty{3.068}{s}$. Mỗi hàng cho một phương trình với hai ẩn số:
$$ \qty{1.715}{s} = t_r + \frac{1}{2a} \times \qty{13.41}{m/s}, $$
$$ \qty{3.068}{s} = t_r + \frac{1}{2a} \times \qty{31.29}{m/s}. $$
Trừ phương trình thứ nhất khỏi phương trình thứ hai, để $t_r$ mất đi:
$$ \qty{1.353}{s} = \frac{1}{2a} \times \qty{17.88}{m/s}, $$
nên $1/(2a) = \qty{1.353}{s} / \qty{17.88}{m/s} = \qty{0.0757}{s^2/m}$ và $a = 1/(2 \times \qty{0.0757}{s^2/m}) = \qty{6.61}{m/s^2}$. Khi đó phương trình thứ nhất cho $t_r = \qty{1.715}{s} - \qty{0.0757}{s^2/m} \times \qty{13.41}{m/s} = \qty{0.70}{s}$.

Kiểm tra: phương trình thứ hai cho cùng giá trị $t_r$, $\qty{3.068}{s} - \qty{0.0757}{s^2/m} \times \qty{31.29}{m/s} = \qty{0.70}{s}$. Các kết quả gần với kết quả khớp cả sáu hàng, \qty{0.66}{s} và \qty{6.52}{m/s^2}. Hai hàng cho một kết quả kém chắc chắn hơn, vì sai số làm tròn của mỗi hàng tới mét đi trọn vào đáp số.
:::

## Tốc độ và an toàn

Vì sao một mức tăng nhỏ của tốc độ lại quan trọng đến vậy? Quãng đường phanh tăng theo bình phương của tốc độ, nên mức tăng đó đòi một mức tăng lớn của quãng đường. Ở 30 mph một ô tô cần \qty{23}{m} để dừng; ở 40 mph nó cần \qty{36}{m}. Nếu một đứa trẻ chạy ra ở phía trước \qty{25}{m}, ô tô thứ nhất dừng kịp còn ô tô thứ hai thì không. Quy tắc 126 yêu cầu người lái để đủ khoảng trống để dừng xe. Trên những con đường xe chạy nhanh và trong các đường hầm, người lái cần giữ khoảng cách ít nhất hai giây sau xe phía trước [@dft-highway-code]. Bộ luật yêu cầu ít nhất gấp đôi khoảng cách đó trên đường ướt, và tới mười lần trên đường đóng băng. Đường ướt hoặc đóng băng cho gia tốc hãm nhỏ hơn, nên quãng đường phanh dài hơn. Người lái mệt mỏi, hoặc người lái nhìn vào điện thoại, có thời gian phản xạ dài hơn, nên quãng đường phản xạ dài hơn. Chương 10 tìm gia tốc hãm từ ma sát giữa lốp xe và mặt đường.

::: check chk:acc-stopping
1. Hãy dùng thời gian phản xạ \qty{0.67}{s} để tìm quãng đường phản xạ ở 60 mph (\qty{26.82}{m/s}). So sánh với bảng.
2. Một ô tô phanh với gia tốc hãm không đổi \qty{5.0}{m/s^2} từ \qty{20}{m/s}. Hãy tìm quãng đường phanh. Quãng đường đó là bao nhiêu khi xe phanh từ \qty{10}{m/s}?
3. Tốc độ của một ô tô tăng gấp đôi. Hãy giải thích vì sao quãng đường dừng xe tăng hơn gấp đôi, nhưng chưa tới bốn lần.
:::
