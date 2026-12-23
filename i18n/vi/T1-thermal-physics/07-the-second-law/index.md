---
title: Nguyên lí thứ hai
source: content/T1-thermal-physics/07-the-second-law/index.md
source_hash: "ed9042a1"
translator: agent
reviewed_by: ""
---

::: figure fig:sdl-opening {fig=t1-07-opening width=1}
Cốc trà trong phòng ở \qty{20}{°C}, được quay phim trong nửa giờ. (a) Phim chiếu xuôi: trà nguội từ \qty{80}{°C} xuống \qty{38}{°C}, hơi nước bốc lên. (b) Cũng cuốn phim ấy chiếu ngược: trà nóng lên từ \qty{38}{°C} tới \qty{80}{°C} trong căn phòng mát, và hơi nước chìm vào cốc. Năng lượng được bảo toàn trong cả hai cuốn phim.
:::

Hãy quay phim một cốc trà đang nguội trên bàn, rồi chiếu ngược cuốn phim. Không ai bị lừa. Trong phim thật, trà nguội dần từ \qty{80}{°C} về phía \qty{20}{°C} của căn phòng, và hơi nước bốc lên (@fig:sdl-opening). Trong phim chiếu ngược, trà lấy nhiệt từ không khí mát hơn nó để nóng lên, còn hơi nước thì trôi xuống, chui vào cốc.

Nguyên lí thứ nhất không phản đối gì cuốn phim thứ hai. Năng lượng trà nhận được đúng bằng năng lượng không khí mất đi, không thiếu một jun. Quả bóng nảy rồi nằm yên trên sàn cũng vậy (@sec:hwk-first-law). Năng lượng của nó cuối cùng thành nội năng của quả bóng, của sàn và của không khí. Chiếu ngược lại, sàn sẽ lạnh đi và tung quả bóng lên, và năng lượng vẫn không mất đi chút nào. Định luật nào cấm những cuốn phim chiếu ngược, và phát biểu nó thế nào để nó giới hạn được mọi cỗ máy?

Đó là nguyên lí thứ hai của nhiệt động lực học. Chương 6 đã dùng một dạng của nó, dạng của Kelvin, như một sự thật rút ra từ kinh nghiệm: không động cơ nào biến hết nhiệt lượng nhận được thành công. Chương này phát biểu nguyên lí ấy cẩn thận, và chỉ ra rằng nó có hai dạng nói cùng một điều. Từ nó, ta suy ra định lí Carnot, điều mà Chương 6 mới chỉ thừa nhận. Sau đó động cơ thuận nghịch cho ta một thang nhiệt độ không cần đến chất khí, và thang ấy hoá ra chính là thang của Chương 1. Dọc đường, ta gặp Carnot, Kelvin và Clausius, cùng chất nhiệt mà họ đã phải từ bỏ.

Chương này dùng nguyên lí thứ nhất và giản đồ năng lượng của Chương 6, với $Q_\mathrm{h}$, $Q_\mathrm{c}$ và $W_\mathrm{out}$ là các số dương. Nó cũng dùng chu trình Carnot của khí lí tưởng và tỉ số $Q_\mathrm{c}/Q_\mathrm{h} = T_\mathrm{c}/T_\mathrm{h}$ của chu trình ấy.

## Mục tiêu

Học xong chương này, bạn có thể:

- phân biệt quá trình thuận nghịch với quá trình không thuận nghịch, và kể ra các nguồn gốc của tính không thuận nghịch;
- phát biểu nguyên lí thứ hai theo cách của Kelvin và của Clausius, và chứng minh rằng mỗi cách suy ra được từ cách kia;
- chứng minh định lí Carnot: không động cơ nào chạy giữa hai nguồn nhiệt vượt được động cơ thuận nghịch, và mọi động cơ thuận nghịch có cùng hiệu suất;
- định nghĩa nhiệt độ nhiệt động lực học từ một động cơ thuận nghịch, và chỉ ra rằng nó chính là nhiệt độ của khí lí tưởng;
- đo một mô-đun Peltier khi nó chạy như động cơ và như bơm nhiệt, rồi so nó với các giới hạn thuận nghịch.

## Bạn đã sẵn sàng chưa?

Hãy thử các câu sau trước. Nếu trả lời sai, hãy đọc lại @sec:eng-cycles và @sec:eng-carnot, hoặc @sec:hwk-first-law.

::: check chk:sdl-ready
1. Mỗi chu trình, một động cơ lấy \qty{500}{J} từ nguồn nóng và sinh công \qty{150}{J}. Tìm nhiệt lượng nó nhả cho nguồn lạnh, và hiệu suất của nó.
2. Tìm hiệu suất Carnot giữa \qty{450}{K} và \qty{300}{K}.
3. Một động cơ Carnot lấy \qty{900}{J} ở \qty{450}{K} và nhả nhiệt ở \qty{300}{K}. Tìm $Q_\mathrm{c}$.
4. \qty{0.10}{mol} khí lí tưởng bị nén ở nhiệt độ không đổi \qty{300}{K}, từ \qty{2.0}{L} xuống \qty{1.0}{L}. Tìm công mà khí nhận, và nhiệt lượng mà khí nhả ra.
5. Một khối \qty{2.0}{kg} trượt trên sàn với tốc độ \qty{3.0}{m/s} rồi dừng lại. Động năng của nó đi đâu, và có bao nhiêu?
:::

## Dự đoán

Trước khi đọc tiếp, hãy xem @fig:sdl-predict. Một mô-đun mỏng hình vuông nằm giữa một cốc nước và một bát nước, cả hai ở \qty{21}{°C} như căn phòng. Một nguồn điện \qty{5}{V} cho dòng điện chạy qua mô-đun trong mười phút. Cốc và bát sẽ vẫn cùng nhiệt độ, hay một bên sẽ ấm hơn bên kia? Hãy ghi lại dự đoán của bạn, và tự hỏi câu trả lời ấy có vi phạm định luật nào không. @lab:sdl-peltier sẽ cho câu trả lời.

::: figure fig:sdl-predict {fig=t1-07-predict width=0.7}
Mô-đun Peltier giữa một cốc nước ở trên và một bát nước ở dưới, lúc đầu cả hai ở \qty{21}{°C} như căn phòng. Một nguồn điện \qty{5}{V} cho dòng điện chạy qua mô-đun.
:::
