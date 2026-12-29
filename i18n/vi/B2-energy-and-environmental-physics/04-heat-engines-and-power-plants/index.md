---
title: Động cơ nhiệt và nhà máy điện
source: content/B2-energy-and-environmental-physics/04-heat-engines-and-power-plants/index.md
source_hash: "724bf23a"
translator: agent
reviewed_by: ""
---

::: figure fig:pwp-opening {fig=b2-04-opening width=1}
Nhiệt của than đi về đâu trong một nhà máy nhiệt điện than $\qty{650}{MW}$ có hơi nước ở $\qty{16.5}{MPa}$ và $\qty{566}{°C}$. Các dòng lấy từ nghiên cứu thiết kế của Phòng thí nghiệm Công nghệ Năng lượng Quốc gia Hoa Kỳ [@netl2019, p. 383]. Bề rộng các dòng tính theo đơn vị nhiệt của than. 100 đơn vị là toàn bộ nhiệt của than, kể cả nhiệt mà hơi nước trong khói sẽ nhả ra nếu nó ngưng tụ. Mục 1 gọi đó là nhiệt trị cao. Trong mỗi 100 đơn vị, 39 đơn vị tới lưới điện, 48 đơn vị vào nước làm mát và 13 đơn vị theo ống khói ra ngoài. 3 đơn vị nữa thoát ra từ các bề mặt nóng, động cơ và tro. Dải mảnh bên trái là phần ấm của không khí và nước đi vào.
:::

Một nhà máy nhiệt điện than đốt nhiên liệu trong lò, nơi ngọn lửa nóng hơn $\qty{1000}{°C}$ nhiều. Các ống trong thành lò dẫn nước ở áp suất cao. Nước sôi, và hơi nước rời lò hơi ở khoảng $\qty{566}{°C}$. Hơi làm quay tuabin, tuabin quay máy phát. Sau đó hơi ngưng tụ trong các ống được làm mát bằng nước sông, nước biển hay nước từ tháp giải nhiệt.

@fig:pwp-opening theo dõi nhiệt của than đi qua một nhà máy như thế. Phòng thí nghiệm Công nghệ Năng lượng Quốc gia Hoa Kỳ đã tính chi tiết các dòng của nó, cho một nhà máy $\qty{650}{MW}$ [@netl2019, pp. 376, 383]. Trong mỗi 100 đơn vị nhiệt của than, chỉ 39 đơn vị ra đi dưới dạng điện. Gần một nửa vào nước làm mát, và 13 đơn vị theo khói lên ống khói.

Nước làm mát nhận nhiều nhiệt hơn lưới điện. Ngay cả một động cơ hoàn hảo ở các nhiệt độ này cũng phải nhả đi khoảng một phần ba lượng nhiệt. Chương 6 của T1 đã chỉ ra rằng mọi động cơ nhiệt đều phải nhả nhiệt cho một vật lạnh (T1, @eq:eng-limit). Chương này hỏi các nhà máy thật tiến gần giới hạn ấy tới đâu, và điều gì cản chúng lại.

Ta bắt đầu với chính giới hạn đó, cho các nhiệt độ của một nhà máy thật. Ngọn lửa, thép của các ống và nước làm mát, mỗi thứ đặt ra một nhiệt độ. Sau đó ta theo nước và hơi nước đi một vòng chu trình Rankine của nhà máy nhiệt điện hơi nước, với các số liệu từ bảng hơi nước. Cuối cùng, ta chuyển sang tuabin khí, loại máy đốt khí trong không khí nén và chạy bằng khí nóng. Khí thải của nó vẫn đủ nóng để đun sôi nước. Mục 4 đem nhiệt đó ra dùng trong một chu trình hỗn hợp. Mục 5 theo dấu phần nhiệt mà mọi nhà máy trao cho nước làm mát, còn Mục 6 đọc hiệu suất của hai nhà máy thật theo từng giờ từ dữ liệu công khai.

## Mục tiêu

Sau chương này bạn có thể:

- áp dụng giới hạn Carnot của T1 cho các nhiệt độ của một nhà máy thật, và nói nhà máy chạy thấp hơn giới hạn đó bao nhiêu và vì sao;
- tìm giới hạn do khí lửa đặt ra khi nó nguội dần, và phân biệt nó với giới hạn do kim loại của lò hơi đặt ra;
- so sánh các nhà máy thật với hiệu suất của một động cơ thuận nghịch ở bên trong;
- theo dõi chu trình Rankine trên giản đồ nhiệt độ - entropy, đọc entanpi từ bảng hơi nước, và tính hiệu suất của chu trình;
- tìm nhiệt độ trung bình mà một chu trình nhận nhiệt, và dùng nó để giải thích khoảng cách tới giới hạn Carnot;
- nói hơi quá nhiệt, quá nhiệt trung gian và hơi siêu tới hạn đem lại lợi ích gì;
- suy ra hiệu suất của chu trình Brayton lí tưởng từ tỉ số áp suất, và nói vì sao tuabin khí chạy nóng;
- ghép một tuabin khí với một chu trình hơi nước, và tính hiệu suất của cặp máy (T1, @eq:eng-combined);
- dùng suất tiêu hao nhiệt, nước làm mát và nhiệt thải ra sông, và nói đồng phát nhiệt điện đem lại lợi ích gì;
- tìm hiệu suất của các nhà máy thật theo từng giờ từ dữ liệu công khai, và giải thích nó thay đổi thế nào theo tải và thời tiết.

## Bạn đã sẵn sàng chưa?

Chương này dùng các động cơ nhiệt của T1, Chương 6, chu trình nén hơi của T1, Chương 9, và entropy của T1, Chương 8. Bạn hãy thử trả lời các câu hỏi. Nếu sai câu nào, bạn đọc lại phần được ghi sau câu đó.

::: check chk:pwp-ready
1. Tìm hiệu suất Carnot của một động cơ chạy giữa $\qty{500}{K}$ và $\qty{300}{K}$. (T1, @eq:eng-carnot)
2. Nước chảy ổn định qua một bộ gia nhiệt không có bộ phận chuyển động. Nước vào với $h = \qty{100}{kJ/kg}$ và ra với $h = \qty{400}{kJ/kg}$. Tìm nhiệt mà mỗi kilôgam nhận vào. (T1, @eq:frg-steady-flow)
3. Hơi ẩm ở $\qty{10}{kPa}$ có $s = \qty{6.00}{kJ/(kg K)}$. Ở đó $s_\mathrm{l} = \qty{0.649}{kJ/(kg K)}$ và $s_\mathrm{v} = \qty{8.149}{kJ/(kg K)}$. Tìm phần khối lượng ở thể hơi. (T1, @eq:frg-mix)
4. Một khí lí tưởng có $\gamma = 1{,}4$ ở $\qty{300}{K}$ bị nén không trao đổi nhiệt tới một phần mười thể tích ban đầu. Tìm nhiệt độ mới của nó. (T1, @eq:cal-adiabat-temp)
:::

## Dự đoán

Một nhà máy tạo hơi nước ở $\qty{565}{°C}$ và làm mát nó bằng nước sông ở $\qty{30}{°C}$. Trước khi đọc tiếp, bạn hãy đoán phần lớn nhất của nhiệt trong hơi nước mà một động cơ bất kì chạy giữa hai nhiệt độ này có thể biến thành công. Nó gần 30 phần trăm, 50 phần trăm, 65 phần trăm hay 90 phần trăm? Bạn hãy ghi lại dự đoán và một lí do. Mục 1 trả lời câu hỏi này, rồi hỏi vì sao không nhà máy thật nào đạt tới đó.
