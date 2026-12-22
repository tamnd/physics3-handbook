---
title: Độ tự cảm và mạch điện xoay chiều
source: content/E1-electricity-and-magnetism/11-inductance-ac/index.md
source_hash: "43d65870"
translator: agent
reviewed_by: ""
---

::: figure fig:lac-opening {fig=e1-11-opening width=1}
(a) Dòng điện sau khi đóng khóa, theo đơn vị giá trị cuối $I_\mathrm{f}$ của nó, theo thời gian tính bằng đơn vị $\tau$. Với một điện trở và không có cuộn dây, dòng điện nhảy ngay tới giá trị cuối (nét đứt). Khi có một cuộn dây trong mạch, nó tăng lên liên tục (nét liền). (b) Dòng điện trong một mạch cộng hưởng theo tần số của tín hiệu, với một mạch được chỉnh tới $\qty{999}{kHz}$ và có hệ số phẩm chất 100. Các vạch xám đánh dấu các đài phát thanh cách nhau $\qty{9}{kHz}$. Mạch nhận một đài và cho các đài bên cạnh chưa tới một nửa dòng điện.
:::

Quấn vài trăm vòng dây mảnh lên một chiếc bút chì, và mắc cuộn dây nối tiếp với một pin, một khóa và một bóng đèn. Khi đóng khóa, bạn thấy bóng đèn sáng gần như ngay lập tức. Thật ra dòng điện cần một khoảng thời gian ngắn để tăng lên, như trong @fig:lac-opening (a), nhưng với cuộn dây nhỏ như thế, mắt bạn không kịp thấy. Khi mở khóa, một tia lửa điện nhỏ có thể nhảy qua hai tiếp điểm, dù pin chỉ cho vài vôn. Cuộn dây chống lại mọi sự thay đổi dòng điện của nó.

Bây giờ hãy xoay núm của một chiếc đài cũ. Tín hiệu của nhiều đài phát cùng lúc truyền đến chỗ bạn, trên những tần số cách nhau vài kilôhéc. Chiếc đài chỉ cho bạn nghe một đài phát và bỏ qua các đài khác. Bên trong nó, một cuộn dây và một tụ điện tạo thành một mạch đáp ứng mạnh với một tần số và yếu với các tần số còn lại, như trong @fig:lac-opening (b).

Câu hỏi của chương này là: vì sao một cuộn dây chống lại sự thay đổi dòng điện của nó, và làm thế nào một chiếc đài chọn được một đài trong nhiều đài?

Câu trả lời cho cả hai phần là cùng một định luật, định luật Faraday của Chương 10, áp dụng cho từ trường của một cuộn dây đi qua chính cuộn dây đó. Trong @sec:lac-inductance, ta đo hiệu ứng này bằng một con số, độ tự cảm, và tính nó cho một vài cuộn dây. Trong @sec:lac-lr, ta thấy dòng điện của một cuộn dây tăng lên và tắt dần, và vì sao nó sinh ra tia lửa điện. Trong @sec:lac-energy, ta tìm năng lượng mà cuộn dây tích trữ trong từ trường của nó. Trong @sec:lac-lc, một cuộn dây và một tụ điện chuyển năng lượng này qua lại, như một vật nặng gắn vào lò xo, và điện trở làm dao động tắt dần. Trong @sec:lac-ac, một điện áp xoay chiều kích thích một mạch như vậy, và ta tìm ra hiện tượng cộng hưởng dùng để dò đài. Trong @sec:lac-power, ta tìm công suất của một mạch điện xoay chiều, và xem một máy biến áp thật mất năng lượng ở đâu. Trong bài thực hành của @sec:lac-transformer-lab, bạn quấn một máy biến áp trên một chiếc đinh và điều hưởng một cuộn dây bằng một tụ điện.

## Mục tiêu

Sau chương này, bạn có thể:

- Định nghĩa độ tự cảm và hệ số hỗ cảm, và tính $L$ của một ống dây và một cuộn dây hình xuyến.
- Giải các mạch RL, LC và RLC, và tính năng lượng của một từ trường.
- Dùng tổng trở phức cho các mạch điện xoay chiều, và tính tần số cộng hưởng, độ rộng dải và hệ số phẩm chất.
- Tính công suất của một mạch điện xoay chiều bằng các giá trị hiệu dụng và hệ số công suất.
- Làm một máy biến áp từ hai cuộn dây quấn trên một chiếc đinh và đo tỉ số điện áp của nó bằng điện thoại.

## Kiến thức cần có

Bạn cần định luật Faraday và định luật Lenz của Chương 10, từ trường của một ống dây dài của Chương 8, và mạch RC cùng các quy tắc Kirchhoff của Chương 6. Năng lượng của một tụ điện lấy từ Chương 5. Từ M1 Cơ học, bạn cần năng lượng của một vật nặng gắn vào lò xo (M1, Chương 6). Phần toán là phương trình vi phân tuyến tính cấp hai với hệ số hằng (math3:N4, Chương 2) và hàm mũ phức $e^{i\theta}$ (math3:N1, Chương 16).

## Bạn đã sẵn sàng chưa?

::: check chk:lac-ready
1. Một vòng dây phẳng diện tích $\qty{20}{cm^2}$ nằm trong một từ trường đều vuông góc với vòng dây. Từ trường tăng với tốc độ $\qty{0.50}{T/s}$. Tìm suất điện động trong vòng dây (Chương 10).
2. Một ống dây dài có 1000 vòng trên chiều dài $\qty{0.50}{m}$ và có dòng điện $\qty{2.0}{A}$. Tìm từ trường bên trong nó (Chương 8).
3. Một tụ điện $\qty{100}{\mu F}$ phóng điện qua một điện trở $\qty{10}{k\Omega}$. Tìm hằng số thời gian, và phần điện tích còn lại sau một hằng số thời gian (Chương 6).
4. Chứng tỏ rằng $x(t) = x_0\cos(\omega t)$ là nghiệm của $\ddot{x} = -\omega^2 x$. Tại $t = 0$, $x$ và $\dot{x}$ bằng bao nhiêu? (math3:N4, Chương 2)
:::

Đáp số có trong phần lời giải ở cuối chương.

## Dự đoán

Năm 1832, Joseph Henry đã thấy một tia lửa điện khi ông ngắt mạch của một cuộn dây lớn [@henry1832]. @fig:lac-predict vẽ một thí nghiệm về cùng hiệu ứng đó. Một pin cấp điện cho hai nhánh mắc song song. Nhánh A có một cuộn dây lớn với lõi sắt và một bóng đèn. Nhánh B có một điện trở và một bóng đèn giống hệt. Điện trở có cùng giá trị với điện trở của dây quấn cuộn dây, nên một thời gian dài sau khi đóng khóa, hai bóng đèn sáng như nhau.

::: figure fig:lac-predict {fig=e1-11-predict width=0.6}
Một pin $\mathcal{E}$ và một khóa $S$ cấp điện cho hai nhánh mắc song song. Nhánh A là một cuộn dây $L$ có lõi sắt và một bóng đèn. Nhánh B là một điện trở $R$ và một bóng đèn giống hệt. $R$ bằng điện trở của dây quấn cuộn dây.
:::

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. Bạn đóng khóa. Bóng đèn A sáng cùng lúc với bóng đèn B, trước nó, hay sau nó? Sau đó bạn mở khóa ra. Bóng đèn B có tắt ngay không? @sec:lac-lr trả lời câu hỏi thứ nhất, và một bài tập ở cuối chương trả lời câu hỏi thứ hai.
