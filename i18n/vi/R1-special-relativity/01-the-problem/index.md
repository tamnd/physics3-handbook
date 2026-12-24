---
title: Vấn đề
source: content/R1-special-relativity/01-the-problem/index.md
source_hash: "18f2370f"
translator: agent
reviewed_by: ""
---

::: figure fig:gal-opening {fig=r1-01-opening width=1}
Hai sự thật mà cơ học Newton không giải thích được, vẽ không theo tỉ lệ. Bên trái: tia vũ trụ đập vào không khí ở độ cao khoảng \qty{15}{km} và tạo ra một trận mưa hạt. Trong số đó có các muon, hạt sống trung bình \qty{2.197}{µs} khi đứng yên [@navas2024]. Trong thời gian ấy, ngay cả ánh sáng cũng chỉ đi được \qty{659}{m}, là đoạn ngắn trên hình. Thế nhưng mỗi phút có khoảng một muon đi qua mỗi xentimét vuông mặt đất. Bên phải: vệ tinh định vị có đồng hồ, nếu không ai hiệu chỉnh, sẽ chạy nhanh hơn đồng hồ trên mặt đất khoảng \qty{38}{µs} mỗi ngày [@ashby2003].
:::

Trên cao, ở độ cao khoảng \qty{15}{km}, tia vũ trụ từ không gian đập vào hạt nhân của các nguyên tử trong không khí và tạo ra những trận mưa hạt. Trong số đó có các muon, họ hàng nặng của electron. Muon đứng yên sống trung bình \qty{2.197}{µs} rồi phân rã [@navas2024]. Không gì chuyển động nhanh hơn ánh sáng, và trong thời gian đó ánh sáng đi được \qty{659}{m}. Vậy muon sinh ra ở độ cao \qty{15}{km} phải phân rã từ lâu trước khi tới mặt đất. Thế nhưng một máy dò đặt trên bàn đếm được khoảng một muon trên mỗi xentimét vuông mỗi phút [@navas2024] (@fig:gal-opening).

Đồng hồ của các vệ tinh định vị kể cùng câu chuyện theo cách khác. Máy thu tìm vị trí của mình từ thời gian tín hiệu đi từ nhiều vệ tinh tới. Đồng hồ trên vệ tinh thuộc loại tốt nhất mà con người làm ra, và chúng được chế tạo để chạy cùng nhịp với đồng hồ trên mặt đất. Trên quỹ đạo, chúng nhanh hơn khoảng \qty{38}{µs} mỗi ngày, như M1, Chương 12, đã kể (@sec:satellites). Nếu không hiệu chỉnh, vị trí của điện thoại sẽ trôi đi hơn \qty{11}{km} mỗi ngày [@ashby2003]. Vì sao một chiếc đồng hồ tốt lại chạy nhanh chỉ vì nó ở trên cao và đang chuyển động?

Cả hai câu đố có chung một lời giải, và tập sách này đi tìm lời giải ấy. Thời gian không như nhau với mọi người: đồng hồ chuyển động chạy chậm, và nhịp của đồng hồ phụ thuộc vào nơi nó đặt. Nghe như chuyện trong truyện, không phải vật lí. Các nhà vật lí không dễ dàng chấp nhận điều đó. Họ đi tới nó vì ánh sáng không khớp với cơ học Newton. Vì vậy chương này hỏi một câu đơn giản trước: vì sao ánh sáng không khớp?

Chương bắt đầu từ những điều cơ học Newton làm đúng. Không thí nghiệm nào bên trong một khoang chuyển động êm có thể cho biết tốc độ của khoang: đó là nguyên lí tương đối của Galilei và Newton. Quy tắc liên hệ các phép đo trong hai khoang như vậy là phép biến đổi Galilei của M1, và các định luật Newton giữ nguyên dạng qua phép biến đổi này. Rồi ánh sáng bước vào. Các phương trình Maxwell trong E1 cho ánh sáng một tốc độ duy nhất, nhưng không nói tốc độ đó so với cái gì. Nếu ánh sáng là sóng trong một môi trường, gọi là ête, thì Trái Đất chuyển động xuyên qua môi trường đó. Khi ấy, trên Trái Đất ánh sáng phải đi nhanh hơn một chút theo chiều này so với chiều kia. Chương này tính xem nhanh hơn bao nhiêu, và chỉ ra vì sao phép thử lại khó đến thế.

Chương dùng các hệ quy chiếu và phép biến đổi Galilei của M1, Chương 2, các định luật chuyển động và định luật bảo toàn động lượng, cùng sóng điện từ của E1, Chương 13.

## Mục tiêu

Sau chương này, bạn có thể:

- phát biểu nguyên lí tương đối của cơ học, và giải thích vì sao không thí nghiệm cơ học nào bên trong một khoang chuyển động êm tìm được tốc độ của khoang;
- dùng phép biến đổi Galilei, và chứng tỏ rằng định luật II Newton và định luật bảo toàn động lượng đúng trong mọi hệ quy chiếu quán tính;
- giải thích vì sao các phương trình Maxwell cho ánh sáng một tốc độ duy nhất, và vì sao phép biến đổi Galilei không giữ nguyên tốc độ đó;
- tính thời gian đi và về của ánh sáng dọc theo và vuông góc với gió ête, và độ lớn của hiệu ứng với tốc độ của Trái Đất;
- nêu điều mà thí nghiệm Michelson và Morley chờ đợi và điều nó tìm thấy, và đánh giá các lối thoát mà các nhà vật lí đề xuất;
- đo tốc độ của tín hiệu trong dây cáp bằng vi điều khiển, và so sánh nó với tốc độ mà lớp cách điện của dây cáp dự đoán.

## Bạn đã sẵn sàng chưa?

Chương này dùng phép cộng vận tốc, tốc độ của sóng điện từ và các số hạng đầu của chuỗi nhị thức. Hãy thử các câu hỏi. Nếu trả lời sai, hãy đọc lại M1, Chương 2 (@sec:velocities-add) hoặc E1, Chương 13 (@eq:emw-c), hoặc phần về chuỗi trong math3:N1.

::: check chk:gal-ready
1. Thuyền đi với tốc độ \qty{4.0}{m/s} so với nước sông, thẳng xuôi dòng. Nước chảy với tốc độ \qty{1.5}{m/s} so với bờ. Tìm tốc độ của thuyền so với bờ, rồi tìm tốc độ của nó khi quay lại đi ngược dòng.
2. Từ $c = 1/\sqrt{\mu_0\varepsilon_0}$, với $\mu_0 = \const{mu_0}$ và $\varepsilon_0 = \const{epsilon_0}$, hãy tìm tốc độ ánh sáng với bốn chữ số.
3. Ánh sáng mất bao lâu để đi qua căn phòng rộng \qty{6.0}{m} rồi quay lại? Hãy cho đáp số theo nanô giây.
4. Với $x$ nhỏ, $1/(1 - x) \approx 1 + x$ và $1/\sqrt{1 - x} \approx 1 + x/2$. Hãy kiểm tra cả hai với $x = 0{,}01$ bằng máy tính, và cho sai số của từng công thức.
5. Quả bóng được thả rơi trong toa tàu chuyển động với vận tốc không đổi. Nó rơi xuống đâu, so với điểm ngay dưới bàn tay?
:::

## Dự đoán

::: figure fig:gal-predict {fig=r1-01-predict width=0.85}
Ô tô chạy trên con đường thẳng với tốc độ \qty{30}{m/s}. Một hành khách ném quả bóng về phía trước với tốc độ \qty{20}{m/s} so với xe, và cùng lúc đó người lái bật đèn pha.
:::

Trước khi đọc tiếp, hãy nhìn @fig:gal-predict. Ô tô chạy với tốc độ \qty{30}{m/s} trên đường. Một hành khách ném quả bóng ra ngoài cửa sổ về phía trước với tốc độ \qty{20}{m/s} so với xe, và người lái bật đèn. Bóng chuyển động nhanh bao nhiêu so với mặt đường? Ánh sáng của đèn chuyển động nhanh bao nhiêu so với mặt đường, và so với xe? Hãy viết ra câu trả lời, kèm lí do cho từng câu. @sec:gal-transformation trả lời cho quả bóng, và @sec:gal-light-speed đặt câu hỏi ấy cho ánh sáng.
