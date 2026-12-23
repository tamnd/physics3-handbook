---
title: Bài tập
source: content/S14-motion-and-newtons-laws/07-newtons-second-law/exercises.md
source_hash: "79136a64"
translator: agent
reviewed_by: ""
---

Hãy cho mỗi đáp số kèm đơn vị và với số chữ số có nghĩa mà dữ liệu cho phép. Trọng lượng được cho dưới dạng lực tính bằng niutơn; Chương 9 cho thấy chúng suy ra từ khối lượng như thế nào. Hãy bỏ qua không khí trừ khi bài nói khác. Hãy làm việc trong hệ quy chiếu gắn với mặt đất, một hệ quy chiếu quán tính tốt, trừ khi bài nêu một hệ quy chiếu khác. Hãy vẽ mỗi lực thành một mũi tên bắt đầu từ vật mà lực tác dụng lên, và gọi tên nó bằng vật tác dụng lực đó.

## Lực kéo, khối lượng và gia tốc

::: exercise exr:snd-wagon (Một chiếc xe kéo và một cậu em trai) {level=1 kind=computation}
Một cô bé kéo một chiếc xe kéo có khối lượng \qty{12}{kg} dọc theo một lối đi nằm ngang bằng một lực kéo đều, và chiếc xe tăng tốc với \qty{0.40}{m/s^2}. Bỏ qua lực ma sát. Hãy trả lời (a) tới (c) bằng các tỉ số, như ở @ex:snd-proportion. (a) Cô bé kéo mạnh gấp đôi. Tìm gia tốc. (b) Cô bé kéo mạnh như lúc đầu, nhưng em trai cô, cũng có khối lượng \qty{12}{kg}, ngồi trong xe. Tìm gia tốc. (c) Lực kéo nào cho chiếc xe có người ngồi một gia tốc \qty{0.40}{m/s^2}? Hãy cho nó dưới dạng một bội số của lực kéo ban đầu. (d) Tìm lực kéo ban đầu theo niutơn.
:::

::: exercise exr:snd-two-carts (Hai xe đẩy trên một đồ thị) {level=2 kind=data}
@fig:snd-exr-two-carts cho thấy gia tốc theo hợp lực của hai xe đẩy, P và Q, trên một đường ray không có ma sát (số liệu giả định). (a) Tìm độ dốc của mỗi đường thẳng, cùng với đơn vị của nó. (b) Tìm khối lượng của mỗi xe đẩy. (c) Xe đẩy Q là xe đẩy P có đặt các thanh kim loại lên trên. Tìm khối lượng của các thanh. (d) Một lực kéo \qty{0.30}{N} tác dụng lên P. Tìm gia tốc của nó, và tìm lực kéo cho Q cùng gia tốc đó.
:::

::: figure fig:snd-exr-two-carts {fig=s14-07-exr-two-carts width=0.9}
Gia tốc của hai xe đẩy theo hợp lực tác dụng lên chúng (tình huống giả định, @exr:snd-two-carts). Mỗi chấm là một lần chạy. Hãy so sánh độ dốc của hai đường thẳng.
:::

## Định luật và niutơn

::: exercise exr:snd-units (Kiểm tra đơn vị) {level=1 kind=computation}
(a) Hãy viết niutơn theo các đơn vị kg, m và s, bằng @eq:snd-second-law. (b) Trong vở ghi của một học sinh, $F$ là một lực, $m$ là một khối lượng và $t$ là một thời gian. Tìm đơn vị của mỗi vế phải: (i) $a = F/m$, (ii) $a = m/F$, (iii) $v = F t/m$, (iv) $\Delta x = F t/m$. Công thức nào trong bốn công thức chắc chắn sai? Một phép kiểm tra đơn vị có thể cho thấy một công thức là đúng không? (c) Một xe cứu hộ tác dụng lên một ô tô có khối lượng \qty{1250}{kg} một hợp lực \qty{2.5e3}{N}. Tìm gia tốc, và mang các đơn vị theo suốt phép tính.
:::

::: exercise exr:snd-which-way (Nhanh hơn, chậm hơn hay rẽ hướng) {level=1 kind=context}
Với mỗi vật, hãy nói tốc độ của nó tăng, giảm hay giữ nguyên, và nó có rẽ hướng không. (a) Một quả bóng lăn về phía đông trên một bãi cỏ, và hợp lực tác dụng lên nó hướng về phía tây. (b) Một ô tô lùi ra khỏi gara về phía nam, và hợp lực tác dụng lên nó hướng về phía bắc. (c) Một hòn đá rơi thẳng xuống, và hợp lực tác dụng lên nó hướng xuống. (d) Một tàu thăm dò không gian ở xa mọi ngôi sao không chịu hợp lực nào. (e) Một cái đĩa trượt về phía bắc trên mặt băng nhẵn, và một cây gậy gõ nhẹ vào nó về phía đông. (f) Ở (b) một người bạn nói rằng gia tốc hướng về phía nam, theo chiều ô tô chuyển động. Hãy sửa lại cho bạn ấy.
:::

::: exercise exr:snd-sailboard (Một ván buồm trong một cơn gió giật) {level=1 kind=computation}
Một người lướt ván buồm và tấm ván của cô có khối lượng tổng cộng \qty{90}{kg}, @fig:snd-exr-sailboard. Lực đẩy của gió lên cánh buồm là \qty{240}{N} hướng về phía trước, và lực cản của nước là \qty{150}{N} hướng về phía sau (số liệu giả định). (a) Tìm gia tốc. (b) Gió yếu đi, và lực đẩy của nó giảm xuống \qty{60}{N}. Trong một lúc, lực cản vẫn giữ ở \qty{150}{N}. Bây giờ hãy tìm gia tốc. Tấm ván có còn chuyển động về phía trước không? (c) Lực đẩy nào của gió giữ cho tốc độ đều khi có lực cản này? (d) Hãy gọi tên hai lực hướng lên và hướng xuống tác dụng lên cô và tấm ván. Vì sao chúng không có mặt trong (a)?
:::

::: figure fig:snd-exr-sailboard {fig=s14-07-exr-sailboard width=0.9}
Một người lướt ván buồm trên tấm ván của cô (tình huống giả định, @exr:snd-sailboard). (a) Cảnh nhìn từ bên cạnh. (b) Các lực tác dụng lên cô và tấm ván, vẽ từ một điểm. Hãy so sánh hai lực dọc theo mặt nước.
:::

## Khối lượng

::: exercise exr:snd-cargo-bag (Một cái túi trên trạm vũ trụ) {level=1 kind=computation}
Trên Trạm Vũ trụ Quốc tế, một nhà du hành đẩy một cái túi đang lơ lửng, đứng yên so với trạm. Cô đẩy với một lực đều \qty{8.0}{N} trong \qty{0.60}{s}, và sau đó cái túi chuyển động với \qty{0.40}{m/s} (số liệu giả định). Hãy coi trạm là một hệ quy chiếu quán tính trong khi đẩy; Chương 9 giải thích vì sao cái túi lơ lửng. (a) Tìm gia tốc của cái túi và khối lượng của nó. (b) Vì sao một cân nhà bếp không tìm được khối lượng này trên trạm? (c) Cùng lực đẩy đó cho một cái túi thứ hai tốc độ \qty{0.25}{m/s}. Hãy tìm khối lượng của nó bằng một tỉ số.
:::

::: exercise exr:snd-slammd-range (Phạm vi đo của SLAMMD) {level=2 kind=computation}
SLAMMD, @sec:snd-mass, kéo một nhà du hành với một lực đều \qty{23.3}{N}. Nó dùng được cho các khối lượng từ 41 tới \qty{109}{kg}, với độ chính xác \qty{0.23}{kg} [@nlsp2026]. (a) Tìm gia tốc của nhà du hành nhẹ nhất và nặng nhất. (b) Một nhà du hành có khối lượng \qty{75}{kg}. Tìm gia tốc của cô. \qty{0.23}{kg} là bao nhiêu phần khối lượng của cô? Thiết bị phải đo gia tốc của cô chính xác đến mức nào? (c) Giả sử lực của các lò xo lệch 1 phần trăm. Khối lượng của cô sẽ lệch khoảng bao nhiêu? Vì sao thiết bị phải được kiểm tra với một khối lượng đã biết?
:::

## Dùng định luật 2 Newton

::: exercise exr:snd-cyclist (Một người đi xe đạp tăng tốc) {level=2 kind=computation}
Một người đi xe đạp và chiếc xe của cô, tổng cộng \qty{85}{kg}, tăng tốc đều từ 4,0 tới \qty{7.0}{m/s} trong \qty{5.0}{s} trên một con đường nằm ngang, @fig:snd-exr-cyclist. Lực cản của không khí lên cô là \qty{12}{N} và lực cản lăn của mặt đường là \qty{6.0}{N}, cả hai hướng về phía sau và cả hai không đổi (số liệu giả định). (a) Hãy theo năm bước của @sec:snd-method để tìm lực đẩy của mặt đường lên bánh sau. (b) Cô đi được bao xa trong \qty{5.0}{s} đó?
:::

::: figure fig:snd-exr-cyclist {fig=s14-07-exr-cyclist width=0.9}
Các lực tác dụng lên một người đi xe đạp và chiếc xe của cô khi cô tăng tốc trên một con đường nằm ngang (tình huống giả định, @exr:snd-cyclist). Hãy nhìn các lực dọc theo mặt đường: một lực hướng về phía trước và hai lực hướng về phía sau.
:::

::: exercise exr:snd-crane (Một thùng hàng trên một cần cẩu) {level=2 kind=computation}
Một cần cẩu nâng một thùng hàng có khối lượng \qty{500}{kg} bằng một sợi cáp, @fig:snd-exr-crane. Trọng lượng của thùng hàng là \qty{4.91e3}{N}, và sợi cáp kéo nó lên với \qty{5.41e3}{N}. Chọn chiều hướng lên là chiều dương. (a) Tìm gia tốc của thùng hàng. (b) Lực kéo nào của sợi cáp nâng thùng hàng lên với tốc độ đều? (c) Gần đỉnh, thùng hàng vẫn đi lên, nhưng nó chậm lại với \qty{0.50}{m/s^2}. Tìm lực kéo của sợi cáp. (d) Sợi cáp đứt khi lực kéo vượt quá \qty{6.0e3}{N}. Tìm gia tốc hướng lên lớn nhất mà nó có thể cho thùng hàng.
:::

::: figure fig:snd-exr-crane {fig=s14-07-exr-crane width=0.9}
Một thùng hàng trên sợi cáp của một cần cẩu (tình huống giả định, @exr:snd-crane). (a) Toàn cảnh. (b) Hai lực tác dụng lên thùng hàng, vẽ theo tỉ lệ. Hãy so sánh chiều dài của chúng.
:::

::: exercise exr:snd-bolt-mid (Bolt ở giữa cuộc đua) {level=2 kind=data}
Bảng cho một số thời gian từng đoạn của Bolt trong trận chung kết 100 m ở Berlin năm 2009, tính từ tiếng súng [@graubner2011]. Mỗi thời gian có độ bất định khoảng \qty{0.02}{s}.

| quãng đường (m) | 10 | 20 | 50 | 60 | 70 | 80 |
| --- | --- | --- | --- | --- | --- | --- |
| thời gian (s) | 1,88 | 2,88 | 5,47 | 6,29 | 7,10 | 7,92 |

(a) Tìm tốc độ trung bình của anh từ 10 tới 20 m và từ 50 tới 60 m. Hãy đặt mỗi tốc độ tại thời điểm giữa của khoảng thời gian tương ứng. (b) Tìm gia tốc trung bình của anh giữa hai thời điểm này. (c) Lấy khối lượng của anh là \qty{94}{kg}, như ở @ex:snd-bolt. Tìm hợp lực trung bình tác dụng lên anh, và so sánh nó với \qty{625}{N} lúc xuất phát. (d) Tìm tốc độ trung bình của anh từ 60 tới 70 m và từ 70 tới 80 m. Hợp lực tác dụng lên anh từ 50 tới 80 m là bao nhiêu? Những lực nào dọc theo đường chạy cân bằng nhau ở đó?
:::

::: exercise exr:snd-takeoff (Một máy bay chở khách cất cánh) {level=2 kind=estimation}
Hãy ước lượng hợp lực tác dụng lên một máy bay chở khách khi nó chạy dọc theo đường băng trước khi cất cánh. Hãy chọn khối lượng của nó, tốc độ của nó lúc cất cánh và thời gian chạy đà, và nói bạn đã chọn mỗi giá trị như thế nào. Giả sử gia tốc không đổi. Sau đó hãy ước lượng lực đẩy của lưng ghế lên một hành khách có khối lượng \qty{75}{kg}.
:::

## Khi lực thay đổi

::: exercise exr:snd-step-push (Một lực đẩy theo từng bậc) {level=2 kind=computation}
Một xe đẩy có khối lượng \qty{0.50}{kg} xuất phát từ trạng thái đứng yên tại $t = 0$ trên một đường ray nằm ngang không có ma sát. @fig:snd-exr-step-push cho thấy hợp lực tác dụng lên nó (số liệu giả định). (a) Hãy vẽ đồ thị gia tốc theo thời gian. (b) Hãy dùng diện tích dưới đồ thị đó, @sec:snd-changing-force, để tìm vận tốc tại 1,0; 2,0; 3,0 và \qty{4.0}{s}. (c) Khi nào lực lớn nhất, và khi nào tốc độ lớn nhất? (d) Tại \qty{4.0}{s} xe đẩy chuyển động theo chiều nào? Nếu lực cuối cùng vẫn tiếp tục, khi nào xe đẩy sẽ dừng lại?
:::

::: figure fig:snd-exr-step-push {fig=s14-07-exr-step-push width=0.9}
Hợp lực tác dụng lên một xe đẩy theo bốn bậc, mỗi bậc một giây (tình huống giả định, @exr:snd-step-push). Hãy chú ý bậc nằm dưới trục ở cuối.
:::

## Bài thực hành

::: exercise exr:snd-lab-two-bands (Hai sợi dây chun đặt cạnh nhau) {level=1 kind=data}
Một học sinh làm lại bài thực hành của @sec:snd-cart-lab với hai sợi dây chun giống nhau đặt cạnh nhau, mỗi sợi ở độ dãn của bài thực hành. Bảng cho các gia tốc của cô với ba khối lượng chuyển động của bài thực hành (số đọc mô phỏng).

| khối lượng chuyển động $m$ (kg) | 0,812 | 1,214 | 1,607 |
| --- | --- | --- | --- |
| lần chạy thứ nhất (m/s²) | 3,03 | 1,85 | 1,47 |
| lần chạy thứ hai (m/s²) | 2,87 | 1,89 | 1,54 |
| lần chạy thứ ba (m/s²) | 3,07 | 1,94 | 1,49 |

(a) Tìm gia tốc trung bình và $m a$ với mỗi khối lượng. (b) Tìm giá trị trung bình của ba giá trị $m a$. Hãy so sánh nó với lực kéo của một sợi dây chun, \qty{1.18}{N} từ bài thực hành. (c) Hai bài thực hành gộp lại cho thấy điều gì về gia tốc và hợp lực?
:::

::: exercise exr:snd-lab-carpet (Bài thực hành trên một tấm thảm) {level=3 kind=derivation}
Một học sinh làm bài thực hành của @sec:snd-cart-lab trên một tấm thảm dày. Các điểm $a$ theo $1/m$ của cô nằm trên một đường thẳng, nhưng đường thẳng đó không đi qua gốc tọa độ. Đường thẳng là $a = F/m - c$ với $F = \qty{1.15}{N}$ và $c = \qty{0.30}{m/s^2}$. (a) Hãy chứng tỏ rằng một lực hướng về phía sau của tấm thảm $R = k m$, tăng tỉ lệ với khối lượng, cho một đường thẳng có dạng này. Tìm $k$ cùng với đơn vị của nó. (b) Với khối lượng chuyển động lớn hơn bao nhiêu thì dây chun ở độ dãn này không thể làm xe đẩy tăng tốc? (c) Tìm lực hướng về phía sau tác dụng lên mỗi khối lượng chuyển động trong ba khối lượng của bài thực hành. (d) Thay vào đó, một lực hướng về phía sau không đổi sẽ làm gì với đồ thị?
:::

## Các quan niệm sai

::: exercise exr:snd-trolley (Đẩy một xe đẩy siêu thị) {level=2 kind=context}
Một người mua hàng đẩy một xe đẩy siêu thị có khối lượng \qty{30}{kg} dọc theo một lối đi nằm ngang. @fig:snd-exr-trolley cho thấy vận tốc của nó (số liệu giả định). Trong khi xe chuyển động, sàn nhà giữ nó lại bằng một lực cản lăn \qty{6.0}{N}. (a) Tìm gia tốc trong mỗi phần trong ba phần của chuyển động. (b) Tìm hợp lực và lực đẩy của người mua hàng trong mỗi phần. (c) Một người bạn nói: "Lực đẩy lớn nhất từ 2 tới 6 s, khi xe đẩy chuyển động nhanh nhất." Hãy dùng các câu trả lời của bạn để sửa lại cho anh ấy, và gọi tên ý của anh ấy trong @sec:snd-misconceptions.
:::

::: figure fig:snd-exr-trolley {fig=s14-07-exr-trolley width=0.9}
Vận tốc của một xe đẩy siêu thị theo thời gian (tình huống giả định, @exr:snd-trolley). Nó tăng tốc, lăn với tốc độ đều, rồi chậm dần tới khi dừng lại.
:::

::: exercise exr:snd-moon-crate (Một cái thùng trên Mặt Trăng) {level=1 kind=context}
Một cái thùng có khối lượng \qty{60}{kg} đặt trên các bánh xe quay tự do trên một sàn nằm ngang. Trọng lượng của nó là \qty{589}{N} trên Trái Đất và \qty{97}{N} trên Mặt Trăng. Bỏ qua lực ma sát. (a) Một lực đẩy theo phương ngang \qty{30}{N} tác dụng lên cái thùng. Tìm gia tốc của nó trên Trái Đất và trên Mặt Trăng. (b) Một học sinh nói: "Trên Mặt Trăng cái thùng nhẹ hơn sáu lần, nên làm cho nó chuyển động dễ hơn sáu lần." Phần nào của khẳng định này sai? Điều gì trên Mặt Trăng dễ hơn khoảng sáu lần? Hãy gọi tên ý này trong @sec:snd-misconceptions.
:::
