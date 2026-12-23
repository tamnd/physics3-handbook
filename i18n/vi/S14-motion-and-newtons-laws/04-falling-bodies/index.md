---
title: Rơi tự do
source: content/S14-motion-and-newtons-laws/04-falling-bodies/index.md
source_hash: "027c14b3"
translator: agent
reviewed_by: ""
---

::: figure fig:ffa-opening {fig=s14-04-opening width=1}
Một chiếc điện thoại tuột khỏi một bàn tay ở độ cao \qty{1.0}{m} trên sàn (tình huống giả định, vẽ theo tỉ lệ). Bên trái: chiếc điện thoại được vẽ tại các thời điểm cách đều nhau \qty{0.1}{s}, như một đèn chớp cho thấy, bên cạnh một cây thước. Bên phải: độ cao của nó trên sàn theo thời gian. Dấu chấm hỏi là thời gian rơi tới sàn.
:::

Một chiếc điện thoại tuột khỏi tay bạn ở độ cao của một cái bàn, @fig:ffa-opening. Bạn cố bắt nó, nhưng nó đã nằm trên sàn trước khi tay bạn kịp cử động. Ảnh chụp hoạt nghiệm cho thấy lí do. Trong mỗi \qty{0.1}{s}, chiếc điện thoại rơi được xa hơn trong khoảng trước đó, nên nó nhanh dần suốt đường rơi. Đồ thị độ cao của nó cong xuống ngày càng dốc.

Câu hỏi của chương này là: một chiếc điện thoại cần bao lâu để rơi \qty{1}{m}? Để trả lời, bạn cần một con số, đó là gia tốc của một vật đang rơi. Galileo lập luận rằng gia tốc này như nhau cho một vật nặng và một vật nhẹ khi không khí không đáng kể. Với nó, các phương trình của Chương 3 cho thời gian rơi của một vật được thả, độ cao của một cú ném, và độ sâu của một cái giếng. Sau đó chương hỏi khi nào không khí đáng kể, và lấy một giá trị của gia tốc trên Mặt Trăng từ đoạn phim một lần thả vật ở đó. Cuối chương, bạn đo gia tốc này ở nhà bằng âm thanh của một quả bóng rơi.

::: note {for=teachers}
Mục tiêu: khi không khí không đáng kể, mọi vật ở gần Trái Đất rơi với cùng một gia tốc không đổi $g$. Điều này đúng cả khi đi lên và khi đi xuống. Những ý mà học sinh mang tới: vật nặng rơi xuống trước, và quả bóng ném lên có gia tốc bằng không ở điểm cao nhất, nơi vận tốc của nó bằng không. Ý thứ hai là sự lẫn lộn giữa vận tốc và sự thay đổi của vận tốc mà Chương 3 đã gặp [@trowbridge1981]. Cách giúp: thả một quyển sách và một tờ giấy cạnh nhau. Sau đó đặt tờ giấy nằm phẳng trên quyển sách và thả cả hai cùng nhau. Trước khi lớp học xem @fig:ffa-throw, hãy cho học sinh biểu quyết: gia tốc của quả bóng ở điểm cao nhất là bao nhiêu? Hãy giữ kết quả biểu quyết, và quay lại với nó ở @sec:ffa-throw-up.
:::

## Mục tiêu

Sau chương này bạn có thể:

- phát biểu rằng, khi không có không khí, mọi vật ở gần Trái Đất rơi với cùng một gia tốc không đổi $g$, và nêu lập luận của Galileo cho điều đó;
- dùng các phương trình của Chương 3 với một trục $y$ hướng lên và $a_y = -g$, cho một vật được thả và cho một vật ném thẳng đứng lên;
- tìm thời gian rơi $t = \sqrt{2h/g}$ và tốc độ ở cuối một lần rơi;
- chỉ ra rằng gia tốc ở điểm cao nhất của một cú ném là $g$ hướng xuống, không phải bằng không;
- tìm độ cao cực đại và thời gian bay của một cú ném;
- nói được khi nào không khí đáng kể, và tìm $g$ trên Mặt Trăng từ đoạn phim của Apollo 15;
- đo $g$ bằng đồng hồ bấm giờ âm thanh của một chiếc điện thoại và một đường thẳng khớp với $2h$ theo $t^2$, cùng với độ bất định của nó.

## Bạn đã sẵn sàng chưa?

Chương này dùng căn bậc hai, đồ thị của một hàm bậc hai và điểm cao nhất của nó, và công thức nghiệm của phương trình bậc hai. Chương cũng dùng các phương trình của chuyển động có gia tốc không đổi ở Chương 3. Hãy thử các câu hỏi. Nếu một câu trả lời sai, hãy đọc lại chỗ được nêu sau câu hỏi.

::: check chk:ffa-ready
1. Tìm $\sqrt{0{,}25}$ và $\sqrt{2 \times 8}$. Giải $t^2 = 0{,}36$ với $t > 0$. (math3:S15, Chương 2)
2. Phác đồ thị của $y = 4t - t^2$ với $t$ từ 0 tới 4. Tại $t$ nào thì $y$ lớn nhất, và giá trị lớn nhất đó là bao nhiêu? (math3:S15, Chương 9 và 10)
3. Giải $5t^2 + t - 2 = 0$ bằng công thức nghiệm, và giữ nghiệm dương. (math3:S15, Chương 8)
4. Một xe đẩy bắt đầu chuyển động từ trạng thái đứng yên với gia tốc không đổi \qty{2.0}{m/s^2}. Nó đi được bao xa trong \qty{3.0}{s}, và khi đó vận tốc của nó là bao nhiêu? (@sec:acc-equations)
5. Một ô tô chuyển động theo chiều âm của một trục và chậm lại. Vận tốc và gia tốc của nó có dấu gì? (@sec:acc-changing-velocity)
:::

## Dự đoán

Cầm một quả bóng nặng và một quả bóng nhẹ có cùng cỡ ở cùng một độ cao, @fig:ffa-predict. Buông cả hai cùng một lúc. Quả bóng nào chạm sàn trước, hay chúng chạm sàn cùng lúc? Hãy viết ra câu trả lời của bạn và một lí do trước khi đọc tiếp. @sec:ffa-galileo cho câu trả lời.

::: figure fig:ffa-predict {fig=s14-04-predict width=0.9}
Một quả bóng nặng và một quả bóng nhẹ có cùng cỡ, được cầm ở cùng một độ cao trên sàn. Cả hai được buông ra cùng một lúc. Quả nào chạm sàn trước?
:::
