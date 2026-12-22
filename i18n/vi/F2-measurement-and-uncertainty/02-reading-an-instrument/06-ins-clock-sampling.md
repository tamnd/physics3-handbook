---
title: Thời gian từ một chiếc điện thoại
source: content/F2-measurement-and-uncertainty/02-reading-an-instrument/06-ins-clock-sampling.md
source_hash: "a70eb544"
translator: agent
reviewed_by: ""
---

Một chiếc điện thoại không theo dõi gia tốc kế của nó mọi lúc. Nó đọc gia tốc kế với một **tần số lấy mẫu** cố định $f_\mathrm{s}$, tính bằng số mẫu mỗi giây, nên các mẫu cách nhau một **chu kì lấy mẫu** $\Delta t = 1/f_\mathrm{s}$. Mỗi mẫu mang một dấu thời gian từ đồng hồ thạch anh của điện thoại. Gia tốc kế của các điện thoại có các tần số từ khoảng 12 Hz đến hơn 1 kHz [@bosch2020bmi160; @st2024lsm6dso]. Hai điều giới hạn thời điểm của một sự kiện trong một bản ghi như thế: các khoảng trống giữa các mẫu, và đồng hồ.

## Một đỉnh nằm giữa hai mẫu

Để đo thời gian một dao động, bạn tìm thời điểm của mỗi đỉnh của tín hiệu. Quy tắc đơn giản nhất lấy thời điểm của mẫu lớn nhất. Với một đỉnh trơn và nhiễu nhỏ, mẫu lớn nhất là mẫu gần đỉnh thật nhất, nên sai số của thời điểm đỉnh nằm giữa $-\Delta t/2$ và $+\Delta t/2$ (@fig:ins-sampled-peak). Đỉnh rơi vào đâu giữa các mẫu thì không biết, nên sai số có phân bố chữ nhật với $a = \Delta t/2$.

::: figure fig:ins-sampled-peak {fig=f2-02-sampled-peak width=1 interactive=peak-sampling}
Một đỉnh nằm giữa hai mẫu. (a) Phần đỉnh của một sóng hình sin có chu kì 0,81 s, 60 ms ở mỗi phía của đỉnh, và các mẫu của nó lấy ở 50 Hz. Mẫu lớn nhất, được đánh dấu, nằm sau đỉnh thật 6 ms. (b) Sai số của thời điểm đỉnh, tức thời điểm của mẫu lớn nhất trừ thời điểm của đỉnh thật, theo pha của các mẫu: một đường răng cưa giữa $-\Delta t/2$ và $+\Delta t/2$. Trong hình động, các thanh trượt đặt tần số lấy mẫu và pha, và các mẫu cùng sai số thay đổi theo.
:::

Một chu kì là thời gian giữa hai đỉnh, tức hiệu của hai thời điểm như thế. Nếu hai sai số độc lập, sai số của hiệu có phân bố tam giác với $a_\mathrm{T} = \Delta t$ (@eq:ins-triangular). Đo thời gian $N$ chu kì một lần, từ đỉnh đầu tiên đến đỉnh $N$ chu kì sau đó, chia sai số cho $N$:
$$ u(T) = \frac{\Delta t}{N\sqrt{6}} . $$ {#eq:ins-peak-time}
Có ba điều kiện. Nhiễu phải quá nhỏ để có thể dời mẫu lớn nhất: nó phải nhỏ so với độ sụt của tín hiệu trong một chu kì lấy mẫu tính từ đỉnh. Chu kì không được là một số nguyên lần chu kì lấy mẫu, vì điều đó sẽ khóa hai sai số vào nhau. Và phần lẻ của một chu kì lấy mẫu trong $NT$ phải không biết được; nó không biết được, trừ khi bạn đã biết $T$ tốt hơn $\Delta t/N$.

::: example ex:ins-peak-100 (Các đỉnh lấy mẫu ở 100 Hz)
Một gia tốc kế lấy mẫu một dao động ở 100 Hz. Tìm độ bất định chuẩn của một chu kì từ thời điểm của hai đỉnh, và của chu kì tìm từ thời gian của 20 chu kì.

*Ước lượng.* Các mẫu cách nhau 10 ms, nên thời điểm một đỉnh lệch tới 5 ms, và một chu kì lệch vài mili giây.

*Một chu kì.* $\Delta t = 10$ ms, nên theo @eq:ins-triangular hiệu của hai thời điểm đỉnh có $u = 10/\sqrt{6} = 4{,}08$ ms.

*Hai mươi chu kì.* Theo @eq:ins-peak-time, $u(T) = 4{,}08/20 = 0{,}204$ ms.

*Kiểm tra.* Khi đó một chu kì gần 1 s được biết đến 2 phần $10^4$, với ba điều kiện trên.
:::

## Khi nhiễu quyết định

Điều kiện thứ nhất bị vi phạm sớm hơn bạn nghĩ. Gần đỉnh của nó, một sóng sin $A\cos\omega t$ sụt đi $A\omega^2 t^2/2$ trong thời gian $t$ tính từ đỉnh, một lượng nhỏ, vì nó tăng theo $t^2$. Nhiễu của cảm biến tăng theo tần số. Bảng dữ liệu của một gia tốc kế điện thoại cho nhiễu RMS 0,9 mg ở 50 Hz và 1,8 mg ở 200 Hz. Ở đây mg, đơn vị của bảng dữ liệu, là một phần nghìn của gia tốc rơi tự do tiêu chuẩn, 0,009 81 m/s², không phải miligam. Nhiễu tăng theo căn bậc hai của băng thông bộ lọc của nó [@bosch2020bmi160]. Khi độ sụt trong một chu kì lấy mẫu nhỏ hơn vài lần nhiễu, mẫu lớn nhất là mẫu được nhiễu nâng lên cao nhất. Nó có thể nằm ở bất cứ đâu mà tín hiệu cách đỉnh trong khoảng hai lần độ rộng nhiễu $2\sigma$. Như một phán đoán, hãy lấy nửa độ rộng $\delta$ với
$$ \tfrac12 A \omega^2 \delta^2 = 2\sigma $$
thay cho $\Delta t/2$. Khi đó một tần số nhanh hơn cho thời điểm đỉnh tệ hơn, và @fig:ins-peak-error cho thấy tần số tốt nhất với một tín hiệu cho trước.

::: figure fig:ins-peak-error {fig=f2-02-peak-error width=0.8}
Độ bất định chuẩn của một chu kì tìm từ 20 chu kì, cho một dao động có $T = 0{,}81$ s và biên độ gia tốc 3,0 m/s². Nó được vẽ theo tần số lấy mẫu từ 10 Hz đến 1000 Hz, trên các trục logarit. Dưới khoảng 66 Hz, nó giảm theo $1/f_\mathrm{s}$ theo @eq:ins-peak-time. Ở trên, nhiễu của bảng dữ liệu quyết định, và nó tăng chậm. Ở khoảng 66 Hz, nơi nửa độ rộng đổi từ $\Delta t/2$ sang $\delta$, đường cong nhảy lên gấp 2 lần; sự thay đổi thật thì trơn hơn. Đường nằm ngang gần 0,02 ms là đồng hồ. Hai lần chạy mô phỏng của bài thực hành, ở 50 Hz và 200 Hz, được đánh dấu.
:::

## Đồng hồ

Các dấu thời gian đến từ một bộ dao động thạch anh, có tần số lệch vài phần triệu (ppm). Một đồng hồ chạy nhanh 20 ppm đọc mỗi khoảng thời gian dài quá $2 \times 10^{-5}$ của chính nó.

::: example ex:ins-clock (Một đồng hồ chạy nhanh 20 ppm)
Một đồng hồ điện thoại chạy nhanh 20 ppm. Tìm sai số trong một chu kì 2 s. Rồi tìm độ bất định chuẩn nếu bạn chỉ biết đồng hồ nằm trong $\pm 20$ ppm.

*Ước lượng.* Hai mươi phần triệu của 2 s là vài chục micrô giây.

*Độ lệch đã biết.* Số đọc dài quá $2\ \text{s} \times 2 \times 10^{-5} = 40$ μs, một sai số hệ thống đã biết, nên số hiệu chính là $-40$ μs.

*Biên đã biết.* Khi chỉ có biên, sai số có phân bố chữ nhật với $a = 40$ μs, và $u = 40/\sqrt{3} = 23$ μs.

*Kiểm tra.* So với 0,2 ms của @ex:ins-peak-100, đồng hồ gần như không thêm gì: một thành phần bằng một phần mười thành phần lớn nhất thêm chưa đến 1 phần trăm khi cộng theo bình phương.
:::

Đồng hồ của các dấu thời gian là tốt. Tần số lấy mẫu danh nghĩa thì không. Một bảng dữ liệu cho độ chính xác của tần số là $\pm 1$ phần trăm [@bosch2020bmi160]. Một bảng khác cung cấp một thanh ghi báo tần số thực lệch bao nhiêu so với tần số danh nghĩa, theo các bước 0,15 phần trăm [@st2024lsm6dso]. Nếu bạn tính thời gian bằng số thứ tự mẫu chia cho tần số danh nghĩa, một chu kì 2 s mang một hình chữ nhật $\pm 20$ ms, nên $u = 11{,}5$ ms, gấp một trăm lần thành phần lấy mẫu. Hãy dùng các dấu thời gian.

::: check chk:ins-clock-sampling
1. Tìm $u(T)$ cho 10 chu kì lấy mẫu ở 50 Hz, với các điều kiện của @eq:ins-peak-time.
2. Một dao động có chu kì 1,6 s được lấy mẫu ở đúng 50 Hz. $T$ có phải là một số nguyên lần chu kì lấy mẫu không? Điều kiện nào bị vi phạm, và bản ghi trông như thế nào?
3. Một đồng hồ có thông số $\pm 50$ ppm. Tìm độ bất định chuẩn mà nó cho trên một chu kì 0,81 s.
:::
