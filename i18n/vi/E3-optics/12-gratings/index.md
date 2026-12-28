---
title: Cách tử và quang phổ học
source: content/E3-optics/12-gratings/index.md
source_hash: "6af4462a"
translator: agent
reviewed_by: ""
---

Ngọn đèn đường kiểu cũ dùng hơi natri áp suất thấp cho ánh sáng vàng cam, khiến mọi màu sắc trên phố chuyển thành xám. Nhìn đèn qua một kính quang phổ, bạn thấy gần như toàn bộ ánh sáng của nó dồn vào một vạch vàng gần \qty{589}{nm}. Một dụng cụ tốt hơn tách vạch đó thành hai, ở \qty{588.995}{nm} và \qty{589.592}{nm} trong không khí [@kramida2026]. Hai vạch chỉ cách nhau \qty{0.597}{nm}. Chúng mang chữ D, lấy từ vạch tối D trong quang phổ Mặt Trời mà Fraunhofer đã đặt tên [@fraunhofer1817].

::: figure fig:grt-opening {fig=e3-12-opening width=1}
Ánh sáng vàng của đèn natri áp suất thấp, tính toán. (a) Ngọn đèn và khe của máy quang phổ đặt trước đèn. (b) Quang phổ qua một dụng cụ làm nhòe mỗi vạch trên khoảng \qty{1}{nm}: chỉ có một đỉnh vàng gần \qty{589}{nm}. (c) Cũng ánh sáng đó qua một cách tử phân giải được $\lambda/2000$. Quang phổ cho thấy hai đỉnh, D2 ở \qty{588.995}{nm} và D1 ở \qty{589.592}{nm} trong không khí. D2 sáng gấp đôi D1.
:::

A1 và Q1 đều đã làm một kính quang phổ từ một mảnh đĩa DVD, một chiếc hộp và một điện thoại. Cả hai đều thấy rằng kính làm nhòe mỗi vạch trên khoảng \qty{1}{nm}, nên hai vạch D nhập làm một (@sec:spc-dvd-lab). Chương 11 đã tìm ra rằng $N$ khe cho các bậc sắc nét, với độ rộng giảm theo $1/N$ (@eq:fop-n-slits). Độ rộng vạch trong máy quang phổ do đâu mà có, và chiếc kính DVD gắn điện thoại có tách được hai vạch D không?

Chương này trả lời bằng cách tử. Trước hết chương tìm hướng đi của các bậc, với góc tới bất kì, cho cách tử truyền qua hay phản xạ (@sec:grt-equation). Tiếp theo chương hỏi hai màu rơi cách nhau bao xa, và mỗi bậc rộng bao nhiêu. Tỉ số của hai đại lượng này cho năng suất phân giải $mN$, còn sự chồng bậc cho khoảng phổ tự do (@sec:grt-resolving). Sau đó chương coi các rãnh ghi của đĩa CD và đĩa DVD là những cách tử. Một bút laser và một tấm bìa đo được bước rãnh của chúng (@sec:grt-cd-dvd). Tiếp đó chương dựng một máy quang phổ từ một khe, một cách tử và một camera. Chương đổi các điểm ảnh thành bước sóng nhờ **hiệu chuẩn máy quang phổ** trên các vạch đã biết bước sóng (@sec:grt-spectrometer). Rồi chương đọc các vạch của các loại đèn và các vạch tối của Mặt Trời, đối chiếu với bảng của NIST (@sec:grt-lines). Một bài thực hành dựng máy quang phổ từ đĩa DVD và tách được hai vạch D (@sec:grt-dvd-lab). Chương khép lại với năm quan niệm sai thường gặp (@sec:grt-misconceptions).

## Mục tiêu

Sau chương này bạn có thể:

- cộng trường của $N$ khe bằng phasor, rồi viết ảnh nhiễu xạ của cách tử, các bậc và các bậc bị khuyết;
- dùng phương trình cách tử cho ánh sáng tới theo góc bất kì, trên cách tử truyền qua hay phản xạ;
- tính độ tán sắc góc, độ rộng của một bậc, năng suất phân giải $mN$ và khoảng phổ tự do của cách tử;
- đo bước rãnh của đĩa CD và đĩa DVD bằng bút laser;
- dựng máy quang phổ dùng điện thoại, hiệu chuẩn nó trên các vạch của đèn huỳnh quang, và phân giải hai vạch D;
- đọc các vạch tối của Mặt Trời, đối chiếu với bảng vạch của NIST.

## Bạn đã sẵn sàng chưa?

Chương này dùng các phasor của Chương 7, khe và tiêu chuẩn Rayleigh của Chương 10, và $N$ khe của Chương 11. Hãy thử trả lời các câu hỏi. Nếu trả lời sai, hãy đọc mục mà câu hỏi nêu tên.

::: check chk:grt-ready
1. Bốn phasor, mỗi phasor dài 1, được cộng nối đuôi nhau, và mỗi phasor quay $90^\circ$ so với phasor trước nó. Tìm độ dài của tổng. (Chương 7, @fig:ifr-phasors)
2. Ánh sáng \qty{589}{nm} đi qua một khe rộng \qty{2.0}{\micro m}. Tìm góc của điểm không đầu tiên trong ảnh nhiễu xạ ở xa. (Chương 10, @eq:dif-slit-zeros)
3. Theo tiêu chuẩn Rayleigh, khi nào hai đỉnh bằng nhau và cùng hình dạng được thấy là hai đỉnh? (Chương 10, @sec:dif-circle)
4. Một cách tử có $N$ khe cách nhau $d$. Tính theo tần số không gian, điểm không đầu tiên bên cạnh một bậc cách bậc đó bao xa? (Chương 11, @eq:fop-n-slits)
5. Hai vạch có tần số chênh nhau đúng một khoảng phổ tự do của etalon. Etalon cho thấy gì? (Chương 9, @sec:fpi-etalon)
:::

## Dự đoán

::: figure fig:grt-predict {fig=e3-12-predict width=0.8}
Một máy quang phổ cách tử nhìn vào đèn natri. Khi toàn bộ cách tử được chiếu sáng, máy cho thấy hai vạch D thành hai đỉnh, với một chỗ lõm giữa chúng. Một tấm bìa có thể trượt ngang qua cách tử và che một phần các vạch của nó.
:::

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn cho câu hỏi về @fig:grt-predict. Bạn trượt tấm bìa cho tới khi nó che một nửa số vạch của cách tử. Hai đỉnh tách xa nhau hơn, giữ nguyên chỗ nhưng mờ đi, hay nhập làm một? Hãy nghĩ thêm về điều xảy ra khi bạn dùng một cách tử cùng bề rộng nhưng có số vạch trên milimét gấp đôi. @sec:grt-resolving cho câu trả lời.
