---
title: Sự giãn thời gian và sự co độ dài
source: content/R1-special-relativity/03-time-dilation-and-length-contraction/index.md
source_hash: "a5163e13"
translator: agent
reviewed_by: ""
---

::: figure fig:tdl-opening {fig=r1-03-opening width=1}
Một proton của tia vũ trụ va vào một hạt nhân của không khí ở độ cao chừng \qty{15}{km}. Va chạm sinh ra các pion, và mỗi pion mang điện chẳng bao lâu phân rã thành một muon. Các muon bay xuống với tốc độ lớn hơn $0{,}99c$. Một muon đứng yên sống trung bình \qty{2.2}{\micro s}, và trong thời gian đó ánh sáng chỉ đi được \qty{660}{m}. Thế mà nhiều muon vẫn tới được máy dò trên mặt đất.
:::

Trên cao, một proton từ vũ trụ va vào một hạt nhân và tạo ra một trận mưa hạt (@fig:tdl-opening). Trong số đó có các muon, những hạt mang điện nặng chừng 200 lần electron. Một muon đứng yên sống trung bình \qty{2.2}{\micro s} rồi phân rã thành một electron và hai neutrino. Kể cả khi bay với tốc độ ánh sáng, trong thời gian đó nó cũng chỉ đi được \qty{660}{m}. Các muon được sinh ra ở độ cao chừng \qty{15}{km}. Vậy mà ở mặt đất, cứ mỗi phút lại có chừng một muon đi qua mỗi xentimét vuông [@navas2024]. Chúng xuống tới nơi bằng cách nào?

Chương 2 đã cho câu trả lời từ trước. Một đồng hồ chuyển động thì chạy chậm đi $\gamma$ lần, và đồng hồ ánh sáng chỉ là ví dụ đầu tiên. Muon cũng là một đồng hồ, vì nó phân rã với một tốc độ không đổi. Chương này gọi sự chạy chậm ấy là sự giãn thời gian và đem nó ra kiểm chứng. Phép thử thứ nhất dùng các muon rơi qua không khí, phép thử thứ hai dùng các muon trong một vòng lưu trữ ở CERN. Muon cũng có cách nhìn của riêng nó. Trong hệ quy chiếu của nó, nó đứng yên và sống \qty{2.2}{\micro s}, nên lớp không khí phải mỏng đi đối với nó. Đó là sự co độ dài: một thanh chuyển động thì ngắn đi theo phương chuyển động.

Chương dùng hệ số Lorentz $\gamma$ của Chương 2 (@eq:pst-gamma) và độ trễ giữa các đồng hồ của một đoàn tàu chuyển động (@eq:pst-lag). Chương cũng dùng định luật phân rã phóng xạ của E1 và math3:N1, tức hàm mũ $e^{-t/\tau}$.

## Mục tiêu

Học xong chương này, bạn có thể:

- tìm khoảng thời gian giữa hai sự kiện trong một hệ quy chiếu bất kì, từ thời gian trên một đồng hồ có mặt ở cả hai sự kiện;
- giải thích vì sao hai người quan sát chuyển động đối với nhau đều thấy đồng hồ của người kia chạy chậm hơn, và vì sao điều đó không mâu thuẫn;
- dự đoán có bao nhiêu muon sống sót sau khi rơi qua không khí, khi có và khi không có sự giãn thời gian, rồi so với số đếm của Frisch và Smith;
- tìm thời gian sống trung bình của muon trong một vòng lưu trữ từ hệ số Lorentz của nó, và nói vòng lưu trữ kiểm chứng được điều gì mà không khí không kiểm chứng được;
- tìm độ dài của một thanh chuyển động từ độ dài khi nó đứng yên, và nói vì sao độ dài theo phương vuông góc với chuyển động không đổi;
- mô tả cú rơi của một muon qua không khí trong hệ quy chiếu của Trái Đất và trong hệ quy chiếu của muon, và chứng tỏ rằng hai cách mô tả cho cùng một số đếm;
- giải thích vì sao ảnh chụp một khối lập phương bay nhanh cho thấy nó bị xoay đi chứ không bị dẹt lại, và tìm góc xoay;
- lên kế hoạch đếm muon trên mái và dưới chân một tòa nhà, rồi dựa vào số đếm và sai số của chúng để quyết định chúng có cho thấy sự giãn thời gian hay không.

## Bạn đã sẵn sàng chưa?

Chương này dùng hệ số Lorentz, độ trễ của các đồng hồ chuyển động và định luật phân rã. Hãy thử các câu hỏi. Nếu trả lời sai, hãy đọc lại @sec:pst-light-clock và @sec:pst-simultaneity, hoặc định luật phân rã trong math3:N1.

::: check chk:tdl-ready
1. Tìm $\gamma$ khi $\beta = 0{,}6$ và khi $\beta = 0{,}995$.
2. Một đồng hồ ánh sáng đứng yên có nhịp \qty{1.0}{ns}. Khi đồng hồ chuyển động với tốc độ $0{,}8c$, một nhịp của nó trên sân ga kéo dài bao lâu?
3. Một đoàn tàu dài \qty{1.8}{km} chuyển động với tốc độ $0{,}6c$. Các đồng hồ của tàu được chỉnh theo quy tắc Einstein. Với mặt đất, đồng hồ ở đuôi tàu chạy nhanh hơn đồng hồ ở đầu tàu bao nhiêu?
4. Một mẫu chất phóng xạ có \num{1000} hạt nhân, với thời gian sống trung bình \qty{10}{s}. Sau \qty{10}{s} còn lại bao nhiêu hạt nhân, và sau \qty{30}{s} còn lại bao nhiêu?
5. Trong \qty{2.2}{\micro s} ánh sáng đi được bao xa?
:::

## Dự đoán

Trước khi đọc tiếp, hãy thử đoán. Một máy dò trên đỉnh một ngọn núi cao \qty{1907}{m} đếm được 563 muon mỗi giờ, tất cả có tốc độ gần như nhau, $0{,}995c$. Với tốc độ đó, chúng cần \qty{6.4}{\micro s} để rơi xuống tới mực nước biển. Một muon đứng yên sống trung bình \qty{2.2}{\micro s}. Hãy ước lượng số đếm mỗi giờ ở mực nước biển theo hai cách. Trước hết, giả sử các muon chuyển động sống lâu bằng các muon đứng yên. Sau đó, giả sử đồng hồ của chúng chạy chậm đi $\gamma$ lần như ở Chương 2. Hãy viết ra cả hai con số, kèm lí do. @sec:tdl-muons-cosmic cho các con số mà Frisch và Smith đo được năm 1963.
