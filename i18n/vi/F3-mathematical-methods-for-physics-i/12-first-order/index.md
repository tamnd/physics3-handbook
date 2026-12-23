---
title: Phương trình vi phân cấp một
source: content/F3-mathematical-methods-for-physics-i/12-first-order/index.md
source_hash: "7e9a3e91"
translator: agent
reviewed_by: ""
---

Hãy rót một cốc cà phê, đặt một nhiệt kế vào trong và đọc nó sau mỗi vài phút. Trong một căn phòng ở \qty{20}{°C}, nhiệt kế có thể chỉ \qty{80}{°C} lúc đầu và \qty{60}{°C} mười phút sau (@fig:fod-opening). Khi nào cà phê ở \qty{40}{°C}, đủ nguội để uống một hơi? Một đường thẳng qua hai số đọc nói rằng thêm mười phút nữa. Thật ra cà phê cần lâu hơn, vì nó nguội ngày càng chậm. Càng nóng hơn căn phòng, nó càng mất nhiệt nhanh, và khi gần tới nhiệt độ phòng thì nó hầu như không mất nhiệt nữa.

::: figure fig:fod-opening {fig=f3-12-opening width=1}
(a) Một cốc cà phê với một nhiệt kế que trong một căn phòng ở \qty{20}{°C}. (b) Nhiệt độ của nó theo thời gian: các số đọc \qty{80}{°C} lúc đầu và \qty{60}{°C} sau mười phút (các chấm), và đường cong của định luật làm nguội Newton đi qua chúng, đường này giảm về phía nhiệt độ phòng (nét đứt) và gặp mức \qty{40}{°C} (nét chấm) tại \qty{27.1}{min}.
:::

Đó là một quy tắc về tốc độ. Biết nhiệt độ tại một thời điểm, quy tắc cho bạn biết lúc đó nhiệt độ đang thay đổi nhanh thế nào. Còn nhiệt độ một giờ sau thì nó không nói trực tiếp. Một phương trình như vậy, nối một đại lượng với đạo hàm cấp một của chính nó, là một phương trình vi phân cấp một. Nhiều định luật vật lí có dạng này. Một mẫu radon phân rã với tốc độ tỉ lệ với lượng radon còn lại. Áp suất không khí giảm theo độ cao với tốc độ tỉ lệ với chính áp suất đó. Tụ điện tích điện nhanh hay chậm là do phần hiệu điện thế còn thiếu. Tờ giấy lọc cà phê đang rơi tăng tốc nhanh hay chậm là do hiệu giữa trọng lượng và lực cản.

Trong chương này, từ những quy tắc như vậy bạn sẽ tìm ra các hàm của thời gian. Trước hết bạn vẽ quy tắc thành một trường các độ dốc, và hỏi khi nào nó xác định một nghiệm duy nhất. Sau đó bạn giải phương trình tách biến và phương trình tuyến tính, hai loại gặp trong phần lớn vật lí ở trình độ này. Từ chúng bạn đọc được hằng số thời gian và chu kì bán rã. Vật rơi có lực cản cần một phương trình tách biến chứa một bình phương. Khi không có công thức, máy tính đi từng bước theo các độ dốc, và bạn sẽ đo xem sai số giảm thế nào khi bước ngắn lại. Các phần cuối hỏi quy tắc của Newton không còn đúng ở đâu (@sec:fod-limits), và đo hằng số thời gian của một chiếc cốc thật trong bếp nhà bạn (@lab:fod-cooling-mug).

Các chứng minh có trong Math 3.0. Phương trình vi phân cấp một nằm ở math3:N1, Chương 17, và math3:N4, Chương 1, còn sự tồn tại và duy nhất của nghiệm ở math3:N4, Chương 3. Về các phương pháp số, hãy xem math3:N1, Chương 13, và math3:C1. Ở đây mỗi phương pháp bắt đầu từ một quy tắc vật lí và kết thúc bằng một con số. Bạn có thể kiểm tra con số đó bằng cách thay nghiệm trở lại phương trình.

## Mục tiêu

Sau chương này bạn có thể:

- từ một quy tắc vật lí về tốc độ viết ra một phương trình cấp một, cho sự làm nguội, sự phân rã, áp suất của không khí, sự tích điện và lực cản;
- vẽ trường hướng của một phương trình, và nói khi nào một nghiệm duy nhất đi qua mỗi điểm;
- giải các phương trình cấp một tách biến và tuyến tính, và kiểm tra mỗi nghiệm bằng cách thay nó trở lại;
- đọc hằng số thời gian từ một phương trình và từ một đường cong, và dùng chu kì bán rã;
- tìm tốc độ giới hạn của một vật rơi và thời gian để đạt tốc độ đó;
- giải một phương trình bằng phương pháp Euler và bằng phương pháp Euler cải tiến, và chỉ ra sai số của chúng giảm thế nào theo bước;
- nói khi nào định luật làm nguội Newton không còn đúng, và đo hằng số thời gian của một chiếc cốc, kèm độ bất định, từ một đồ thị logarit và các phần dư.

## Bạn đã sẵn sàng chưa?

Chương này dùng đạo hàm và hàm mũ của Chương 2 và tích phân của Chương 3. Hãy thử các câu hỏi. Nếu một câu trả lời sai, hãy đọc phần mà câu hỏi nêu tên.

::: check chk:fod-ready
1. Lấy đạo hàm của $T(t) = 20 + 60\,e^{-t/\tau}$ theo $t$, với $\tau$ là một hằng số. (@sec:ser-rates)
2. Giải $e^{-x} = 1/3$ để tìm $x$. (@sec:ser-taylor)
3. Tìm $\int_1^3 \mathrm{d}x/x$. (@sec:itg-techniques)
4. Ước lượng $e^{-0{,}1}$ từ tiếp tuyến của $e^{-x}$ tại $x = 0$, @eq:ser-tangent-line, và so sánh với giá trị $0{,}904837$. (@sec:ser-taylor)
5. Một đại lượng giảm theo $N = N_0\,e^{-t/\tau}$ với $\tau = \qty{3.0}{s}$. Tại thời điểm nào thì $N = N_0/2$? (@ex:itg-mean-life)
:::

## Dự đoán

::: figure fig:fod-predict {fig=f3-12-predict width=0.8}
Hai số đọc của cốc cà phê, \qty{80}{°C} lúc đầu và \qty{60}{°C} sau mười phút, trong một căn phòng ở \qty{20}{°C} (nét đứt). Đường thẳng qua chúng tới \qty{40}{°C} ở phút thứ hai mươi. Khi đó nhiệt kế chỉ bao nhiêu?
:::

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn cho câu hỏi này về @fig:fod-predict. Cà phê mất \qty{20}{°C} trong mười phút đầu. Ở phút thứ hai mươi nó sẽ trên, đúng bằng hay dưới \qty{40}{°C}? Và nó có bao giờ xuống tới \qty{20}{°C} như căn phòng không? @sec:fod-separable cho câu trả lời, và @exr:fod-predict-check yêu cầu bạn tính nó.
