---
title: Thí nghiệm Franck-Hertz
source: content/Q1-modern-physics/09-franck-hertz/02-frh-experiment.md
source_hash: "402e7895"
translator: agent
reviewed_by: ""
---

Theo Mục 1, electron trong hơi thuỷ ngân giữ nguyên năng lượng cho tới khi có đủ để kích thích một nguyên tử. Khoảnh khắc ấy xảy ra bên trong chất khí, ngoài tầm mắt. Làm sao một đồng hồ đo dòng điện biết được khi nào nó đến? Năm 1914, Franck và Hertz tìm ra cách làm điều đó với ba điện cực và một điện áp nhỏ đẩy electron lùi lại.

## Ống thí nghiệm

Để bắt được khoảnh khắc va chạm, ống phân loại electron theo năng lượng còn lại ở cuối đường bay, @fig:frh-tube. Catôt được nung nóng phát ra electron. Lưới, một tấm lưới mịn đặt ở khoảng cách $L$, được giữ ở điện áp $V_\mathrm{a}$ cao hơn catôt, nên electron được tăng tốc về phía nó. Phần lớn electron bay qua lưới, và ngay sau lưới là một tấm cực góp, giữ ở điện áp thấp hơn lưới một lượng $V_\mathrm{r}$. Electron chỉ tới được cực góp nếu động năng tại lưới lớn hơn $eV_\mathrm{r}$, còn những electron chậm hơn quay trở lại. Một đồng hồ đo dòng điện $I$ của các electron tới được cực góp. **Thí nghiệm Franck-Hertz** đo dòng điện này theo $V_\mathrm{a}$, với hơi thuỷ ngân hay một chất khí khác trong ống.

::: figure fig:frh-tube {fig=q1-09-tube width=1}
Phác hoạ một ống Franck-Hertz ngày nay, không theo tỉ lệ. Nguồn $V_\mathrm{a}$ tăng tốc electron từ catôt nung nóng về phía lưới. Nguồn $V_\mathrm{r}$ giữ cực góp thấp hơn lưới một chút, nên chỉ những electron có đủ năng lượng tại lưới mới được đếm. Lò nung quyết định áp suất của hơi thuỷ ngân.
:::

Trong ống có một giọt thuỷ ngân, và ống được đặt trong lò nung. Thuỷ ngân hợp với thí nghiệm vì ba lí do. Hơi của nó gồm các nguyên tử đơn lẻ, nên không có phân tử nào nhận được những lượng năng lượng nhỏ vào chuyển động quay hay dao động. Nguyên tử của nó nặng, nên như Mục 1 đã chỉ ra, một va chạm đàn hồi chỉ lấy của electron $1{,}1 \times 10^{-5}$ năng lượng. Và trong một ống thuỷ tinh đặt trong lò từ $\qty{100}{°C}$ đến $\qty{200}{°C}$, nó có áp suất hơi vừa phải để dùng được, @fig:frh-vapour.

::: figure fig:frh-vapour {fig=q1-09-vapour width=1}
(a) Áp suất hơi của thuỷ ngân theo công thức khớp của Rapior, Sengstock và Baev [@rapior2006]. (b) Quãng đường tự do trung bình của các va chạm kích thích, tính từ @eq:frh-free-path với $\sigma = \qty{2.1e-19}{m^2}$. Các dải đánh dấu nhiệt độ của Franck và Hertz năm 1914 và của ống hiện đại năm 2006.
:::

Nhiệt độ lò quyết định mật độ của hơi. Hơi càng đặc thì quãng đường tự do trung bình càng ngắn, nên electron kích thích một nguyên tử ngay sau khi vượt ngưỡng.

## Năng lượng của electron dọc theo ống

Hãy theo dõi một electron trong mô hình đơn giản nhất, @fig:frh-potential. Điện trường giữa catôt và lưới là đều, và electron xuất phát từ trạng thái nghỉ. Nó kích thích một nguyên tử ngay khi động năng đạt $E_\mathrm{x} = \qty{4.9}{eV}$, nghĩa là quãng đường tự do trung bình được coi bằng không. Sau lưới, điện áp hãm là $V_\mathrm{r} = \qty{1.5}{V}$.

Ở $V_\mathrm{a} = \qty{4.5}{V}$, electron không bao giờ đạt tới $E_\mathrm{x}$. Nó tới lưới với $\qty{4.5}{eV}$ và tới cực góp với $\qty{3.0}{eV}$, nên được đếm. Ở $V_\mathrm{a} = \qty{5.5}{V}$, nó đạt $E_\mathrm{x}$ tại $x = (4{,}9/5{,}5)L = 0{,}89L$ và trao năng lượng ấy cho một nguyên tử. Trên đoạn còn lại nó chỉ thu thêm $\qty{0.6}{eV}$, ít hơn $eV_\mathrm{r}$, nên quay lại trước khi tới cực góp. Ở $V_\mathrm{a} = \qty{8.0}{V}$, nó kích thích một nguyên tử tại $0{,}61L$, thu thêm $\qty{3.1}{eV}$ sau cú va chạm và tới cực góp với $\qty{1.6}{eV}$.

::: figure fig:frh-potential {fig=q1-09-potential width=1}
Động năng của electron dọc theo ống với ba điện áp tăng tốc, trong mô hình đơn giản nhất. Electron trao $\qty{4.9}{eV}$ cho một nguyên tử ngay khi có đủ chừng ấy, và điện áp hãm là $\qty{1.5}{V}$. Ở $\qty{5.5}{V}$, cú va chạm xảy ra sát lưới đến mức electron không leo nổi tới cực góp.
:::

Vậy dòng điện tăng theo $V_\mathrm{a}$ cho tới khi $eV_\mathrm{a}$ đạt $E_\mathrm{x}$. Khi đó electron mất năng lượng ngay trước lưới, và dòng điện giảm. Dòng điện tăng trở lại khi electron thu được hơn $eV_\mathrm{r}$ sau cú va chạm. Gần $V_\mathrm{a} = 2E_\mathrm{x}/e$, electron có thể kích thích hai nguyên tử trên đường đi, và dòng điện lại giảm. Mỗi đỉnh mới cần thêm một phần $E_\mathrm{x}$, nên các đỉnh cách nhau $E_\mathrm{x}/e$. Điện áp hãm làm các chỗ giảm sắc nét hơn: không có nó, electron vừa mất năng lượng vẫn trôi được tới cực góp.

Đường cong thực thì trơn, không gãy góc. Electron rời catôt với năng lượng trải rộng vài phần mười electronvôn và chúng kích thích nguyên tử ở những chỗ khác nhau. Cả đường cong cũng có thể bị dịch đi. Catôt và lưới làm bằng hai kim loại khác nhau, và hai kim loại tiếp xúc nhau có hiệu điện thế $V_\mathrm{c} = (\phi_\mathrm{G} - \phi_\mathrm{K})/e$, chính là hiệu điện thế tiếp xúc ở @eq:pho-contact. Ở đây $\phi_\mathrm{G}$ là công thoát của lưới, còn $\phi_\mathrm{K}$ là công thoát của catôt. Khi đó electron tới lưới với $e(V_\mathrm{a} - V_\mathrm{c})$ chứ không phải $eV_\mathrm{a}$, và mọi đỉnh đều dịch đi $V_\mathrm{c}$.

::: law law:frh-peaks (Các đỉnh cách đều nhau) {evidence=xp:frh-1914 lean="none: an empirical law tested by measurement; Section 3 refines it"}
Trong ống Franck-Hertz chứa hơi thuỷ ngân, dòng điện đạt đỉnh tại các điện áp tăng tốc
$$
V_k = k\,\frac{E_\mathrm{x}}{e} + V_\mathrm{c}, \qquad k = 1, 2, 3, \ldots,
$$ {#eq:frh-peaks}
với cùng một năng lượng $E_\mathrm{x}$ cho mọi đỉnh và một độ dịch không đổi $V_\mathrm{c}$. Quy tắc đúng tới vài phần trăm với các đỉnh đầu khi quãng đường tự do trung bình ngắn hơn $L$ rất nhiều.
:::

## Các đường cong năm 1914

Franck và Hertz làm mọi điện cực bằng platin [@franck1914]. Một sợi dây platin thẳng, được nung ở đoạn giữa mảnh, phát ra electron. Một lưới platin mịn bao quanh nó, cách $\qty{4}{cm}$, là lưới. Một lá platin nằm ngoài lưới, cách từ 1 đến $\qty{2}{mm}$, thu electron và được nối đất qua một điện kế. Một điện áp nhỏ giữa lưới và lá platin giữ các electron chậm lại. Ống đặt trong bể parafin ở nhiệt độ từ 110 đến $\qty{115}{°C}$. Họ viết rằng áp suất vào khoảng $\qty{1}{mm}$ thuỷ ngân và giá trị chính xác của nó không quan trọng. Công thức khớp ở @fig:frh-vapour cho từ 66,5 đến $\qty{84.6}{Pa}$, tức từ 0,50 đến $\qty{0.63}{mm}$ thuỷ ngân.

::: experiment xp:frh-1914 (Các đường cong dòng điện của Franck và Hertz)
Bài báo năm 1914 không in bảng số nào, chỉ có ba đường cong độ lệch của điện kế theo điện áp tăng tốc [@franck1914]. Bộ dữ liệu `franck-hertz1914` chứa các điểm của họ, đọc từ bản quét của tập san. Kurve 3 chạy từ 0 đến $\qty{15}{V}$ với ba đỉnh, @fig:frh-opening. Kurve 4 và Kurve 5 chạy tới khoảng $\qty{13}{V}$, mỗi đường có hai đỉnh. Các số đọc chính xác cỡ $\qty{0.03}{V}$ ở Kurve 3 và $\qty{0.05}{V}$ ở Kurve 4 và Kurve 5. Bài báo không cho điện áp hãm của từng đường cong. Ta lấy số đọc cao nhất của mỗi đỉnh. Khi đó Kurve 3 có đỉnh tại 4,76; 9,55 và $\qty{14.59}{V}$, Kurve 4 tại 4,99 và $\qty{9.96}{V}$, còn Kurve 5 tại 4,78 và $\qty{9.59}{V}$.
:::

Khoảng cách giữa hai đỉnh kề nhau là 4,79 và $\qty{5.04}{V}$ ở Kurve 3, $\qty{4.97}{V}$ ở Kurve 4 và $\qty{4.81}{V}$ ở Kurve 5. Franck và Hertz cho khoảng cách từ 4,8 đến $\qty{5.0}{V}$ và lấy $\qty{4.9}{V}$ làm giá trị tốt nhất. Các đỉnh của Kurve 3 nằm trên một đường thẳng cắt $k = 0$ tại $\qty{-0.20}{V}$. Cả hai điện cực đều bằng platin, nên $V_\mathrm{c}$ nhỏ là điều đã được chờ đợi. Nhưng độ dịch này còn chứa độ sụt áp $\qty{1.3}{V}$ dọc sợi dây nung, làm điện thế xuất phát của các electron trải rộng ra. Vì thế khoảng cách mới là con số đáng tin, chứ không phải vị trí của đỉnh đầu tiên.

::: example ex:frh-spacing-1914 (Khoảng cách từ ba đường cong năm 1914)
Hãy tìm khoảng cách giữa các đỉnh và sai số chuẩn của nó từ các số đọc ở @xp:frh-1914.

Hai khoảng cách của Kurve 3 có chung đỉnh giữa. Một sai số đọc ở đó làm khoảng cách này tăng và khoảng cách kia giảm, nên hai khoảng cách không độc lập. Giá trị trung bình của chúng, $(\qty{14.59}{V} - \qty{4.76}{V})/2 = \qty{4.915}{V}$, hoàn toàn không phụ thuộc vào đỉnh giữa. Vậy ta lấy cho mỗi đường cong một khoảng cách trung bình: $\qty{4.915}{V}$, $\qty{4.97}{V}$ và $\qty{4.81}{V}$. Trung bình của chúng là $\qty{4.898}{V}$, với độ lệch chuẩn $\qty{0.081}{V}$. Sai số chuẩn là $\qty{0.081}{V}/\sqrt{3} = \qty{0.047}{V}$, nên khoảng cách là $\qty{4.90(5)}{V}$.

Sai số đọc $\qty{0.03}{V}$ trên mỗi đỉnh chỉ gây ra $\qty{0.02}{V}$ trên khoảng cách của Kurve 3. Các đường cong chênh nhau nhiều hơn thế, nên điều kiện đo của chúng cũng khác nhau, và chính độ tản mát, chứ không phải sai số đọc, quyết định độ bất định.
:::

## Một đường cong hiện đại

Một ống hiện đại cho thấy nhiều đỉnh hơn hẳn. Rapior, Sengstock và Baev dùng một ống thuỷ ngân thương mại với $L = \qty{7}{mm}$, nung tới $\qty{170}{°C}$, và quét $V_\mathrm{a}$ tới $\qty{60}{V}$ [@rapior2006].

::: experiment xp:frh-2006 (Một đường cong dòng điện hiện đại của thuỷ ngân)
Bộ dữ liệu `rapior2006` chứa đường cong ở Hình 3 của họ [@rapior2006], đọc từ ảnh với độ chính xác cỡ $\qty{0.1}{V}$ và $\qty{0.15}{nA}$, @fig:frh-modern-curve. Dưới khoảng $\qty{16}{V}$, dòng điện ở quanh $\qty{1}{nA}$. Trên mức đó, dòng điện dao động, với các đáy sâu dần khi điện áp tăng. Ta xác định các đáy từ thứ 4 đến thứ 12 bằng một parabol qua năm số đọc quanh mỗi đáy. Chúng nằm tại 19,41; 24,12; 28,94; 33,75; 38,60; 43,54; 48,49; 53,44 và $\qty{58.60}{V}$.
:::

::: figure fig:frh-modern-curve {fig=q1-09-modern-curve width=1}
Dòng điện của một ống thuỷ ngân thương mại ở $\qty{170}{°C}$, lấy từ Hình 3 của Rapior, Sengstock và Baev [@rapior2006]. Các đáy được đánh số theo bậc. Tám khoảng cách từ đáy 4 đến đáy 12 trải trên $\qty{39.19}{V}$, nên trung bình của chúng là $\qty{4.90}{V}$.
:::

Họ đọc các đáy thay vì các đỉnh, và ta cũng làm vậy. Ba đáy đầu chìm trong dòng điện nhỏ ở điện áp thấp. Bậc của mỗi đáy suy ra từ điện áp của nó, vì $\qty{19.41}{V}$ gần bằng $4 \times \qty{4.9}{V}$. Tám khoảng cách có trung bình $\qty{4.90}{V}$, đúng giá trị năm 1914. Nhưng chúng không bằng nhau: chúng tăng từ $\qty{4.71}{V}$ giữa đáy 4 và đáy 5 lên $\qty{5.16}{V}$ giữa đáy 11 và đáy 12. Sai số đọc $\qty{0.1}{V}$ không thể giải thích một mức tăng $\qty{0.45}{V}$ đi cùng một chiều dọc đường cong. Vậy @law:frh-peaks mới chỉ là bước đầu, và Mục 3 sẽ tìm ra điều nó bỏ sót.

::: check chk:frh-experiment
1. Vì sao cực góp được giữ thấp hơn lưới một chút? Các chỗ giảm của dòng điện sẽ ra sao nếu $V_\mathrm{r} = 0$?
2. Kurve 4 có đỉnh tại $\qty{4.99}{V}$ và $\qty{9.96}{V}$. Theo @eq:frh-peaks, chúng cho khoảng cách và độ dịch $V_\mathrm{c}$ bằng bao nhiêu?
3. Vì sao dòng điện của một ống thực không giảm về không tại các đáy?
:::
