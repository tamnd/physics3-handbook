---
title: Monte Carlo chuỗi Markov
source: content/F6-data-analysis-for-physicists/05-markov-chain-monte-carlo/index.md
source_hash: "ebd8ac7f"
translator: agent:m1ch08
reviewed_by: ""
---

::: figure fig:mcm-opening {fig=f6-05-opening width=1}
Hai hậu nghiệm của các siêu tân tinh trong DES-SN5YR có dịch chuyển đỏ dưới $z = 0.5$ [@sanchez2024; @des2024]. (a) Độ dời $\Delta$ và độ giảm tốc $q_0$ của Chương 4, trên lưới 128 nhân 120 ô của chương ấy. Dọc mỗi trục, cứ tám ô thì vẽ một ô thành một chấm, và chỉ 29 trong 240 chấm nằm trong đường cong chứa 95 phần trăm. (b) Hai mươi độ dời, mỗi độ dời cho một nhóm 47 hoặc 48 siêu tân tinh theo dịch chuyển đỏ. Các thanh là đáp số chính xác, trung bình có trọng số của mỗi nhóm cùng độ lệch chuẩn của nó. Các chấm đến từ một chuỗi 100 000 bước dịch chuyển cả hai mươi độ dời cùng lúc. Một lưới 100 ô dọc mỗi trục sẽ cần $10^{40}$ ô.
:::

Chương 4 tính mọi hậu nghiệm trên một lưới. Với độ dời $\Delta$ của các môđun và độ giảm tốc $q_0$, lưới có $128 \times 120 = 15\,360$ ô. Chương trình tính hậu nghiệm ở từng ô (@sec:bay-grid). Ô (a) của @fig:mcm-opening cho thấy phần công sức có ích nhỏ đến mức nào. Trong 240 chấm, có 211 chấm nằm ngoài đường cong chứa 95 phần trăm hậu nghiệm. Lưới tiêu phần lớn thời gian ở những nơi hậu nghiệm gần như bằng không.

Với hai chiều, cái giá ấy còn nhỏ: 15 360 tổng trên 955 siêu tân tinh. Với hai mươi chiều thì hết hi vọng. Ô (b) chia 955 siêu tân tinh thành 20 nhóm theo dịch chuyển đỏ, và cho mỗi nhóm một độ dời riêng quanh đường cong của Chương 4. Một lưới 100 ô dọc mỗi trục cần $100^{20} = 10^{40}$ ô cho hậu nghiệm này. Với một micrô giây cho mỗi ô, việc ấy mất $10^{34}$ giây, lâu hơn rất nhiều so với tuổi của vũ trụ, $4 \times 10^{17}$ giây. Các chấm của ô (b) đến từ 100 000 lần tính hậu nghiệm. Chúng khớp với các trung bình chính xác trong phạm vi 0,06 độ lệch chuẩn.

Chương trình đứng sau các chấm ấy không hề dựng lưới. Nó đi trong không gian của các tham số, mỗi lần một bước. Mỗi bước tới một điểm gần đó, và một quy tắc ngẫu nhiên quyết định nên chuyển tới đó hay đứng yên. Quy tắc được dựng sao cho bước đi ghé qua mỗi vùng với tần suất đúng như hậu nghiệm đòi hỏi. Sau nhiều bước, các điểm của bước đi là một mẫu của hậu nghiệm. Biểu đồ tần số của chúng cho hình dạng của hậu nghiệm, trung bình của chúng cho trung bình, còn các phân vị cho các khoảng. Bước đi như thế là một chuỗi Markov, vì mỗi bước chỉ phụ thuộc vào điểm mà bước đi đang đứng. Lấy mẫu bằng nó gọi là Monte Carlo chuỗi Markov, viết tắt là MCMC.

Chương 13 của F5 dùng cùng thuật toán này trong cơ học thống kê, để lấy mẫu các trạng thái của một mô hình spin với trọng số Boltzmann. Chính ở đó Metropolis và các đồng nghiệp đã phát minh ra nó, năm 1953 [@metropolis1953]. Ở đây trọng số là một hậu nghiệm, và trạng thái là các giá trị của tham số. Phần vật lí khác nhau, nhưng thuật toán vẫn là một.

@sec:mcm-metropolis-hastings dựng thuật toán Metropolis và thử nó trên hậu nghiệm của một giá trị trung bình Poisson, một hậu nghiệm đã biết công thức. Mục ấy cho thấy vì sao thuật toán đúng, trên một không gian ba trạng thái. Sau đó nó thêm hệ số Hastings cho những bước không đối xứng, và chạy chuỗi trên các siêu tân tinh của Chương 4. @sec:mcm-tuning chọn độ dài của bước và tìm tỉ lệ chấp nhận trên một phân bố đích Gauss. Mục ấy cũng tìm xem chuỗi cần bao lâu để quên điểm xuất phát. @sec:mcm-ensemble thả tự do độ giật $j_0$, và hậu nghiệm trở thành một thung lũng dài, hẹp. Ở đó bước kéo giãn của Goodman và Weare đi với 32 người đi cùng lúc và không cần cỡ bước. @sec:mcm-hamiltonian gán cho mỗi tham số một động lượng và dịch chuyển chuỗi dọc các quỹ đạo của bước nhảy cóc trong Chương 7 của F5. @sec:mcm-convergence chạy các chuỗi trên một hậu nghiệm có những đỉnh giả và hỏi khi nào một chuỗi đã hội tụ. Thống kê $\hat R$ của Gelman và Rubin so sánh nhiều chuỗi, và mục ấy cho thấy nó thấy được gì và không thấy được gì. Bài thực hành của @sec:mcm-supernova-lab khớp mật độ vật chất, $H_0$ và cấp sao tuyệt đối với DES-SN5YR cùng các sai số hệ thống của nó. Mã nguồn là gói Go `examples/F6/mcmc`, và mô phỏng `mcmc` ghi ra các chuỗi của các hình. Các phép kiểm thử thử từng bộ lấy mẫu trên những phân bố đích đã biết đáp số, rồi so với lưới của Chương 4.

## Mục tiêu

Sau chương này, bạn có thể:

- giải thích vì sao một lưới thất bại khi có nhiều chiều còn một chuỗi Markov thì không;
- viết thuật toán Metropolis cho một hậu nghiệm, và nói vì sao không bao giờ cần đến bằng chứng;
- chứng tỏ rằng một nhân chuyển có cân bằng chi tiết giữ nguyên phân bố đích của nó, và kiểm tra điều đó trên một không gian hữu hạn;
- thêm hệ số Hastings cho một đề xuất không đối xứng, và nói điều gì sai khi thiếu nó;
- chọn bước của một chuỗi từ tỉ lệ chấp nhận và các bước nhảy của nó, và nhận ra một chuỗi rụt rè và một chuỗi liều lĩnh;
- tìm giai đoạn khởi động của một chuỗi từ vết của nó và từ logarit của hậu nghiệm;
- chạy một tập hợp người đi với bước kéo giãn, và nói khi nào nó thắng thuật toán Metropolis;
- chạy Monte Carlo Hamilton với bước nhảy cóc, và chọn bước của nó từ giới hạn ổn định;
- tính $\hat R$ từ nhiều chuỗi, và nói nó không phát hiện được điều gì;
- khớp một mô hình có ma trận hiệp phương sai đầy đủ bằng MCMC, và báo cáo hậu nghiệm kèm một phép kiểm định sự hội tụ.

## Bạn đã sẵn sàng chưa?

Chương này dùng hậu nghiệm trên lưới và các siêu tân tinh của Chương 4 (@sec:bay-grid). Chương cũng dùng lát cắt và phân bố biên của một hậu nghiệm có tương quan (@sec:bay-marginal), cùng phép đổi biến của một mật độ (@sec:prb-transform). Các mục sau của chương dùng bước nhảy cóc của Chương 7 của F5 (@sec:ham-leapfrog) và các cực tiểu giả của Chương 3 (@sec:nlf-traps). Hãy thử các câu hỏi sau.

::: check chk:mcm-ready
1. Với tiên nghiệm phẳng, 12 số đếm cho hậu nghiệm $\mu^{12} e^{-\mu}/12!$. Trung bình và độ lệch chuẩn của nó là bao nhiêu? (@sec:bay-theorem)
2. Một lưới 100 ô mỗi trục tốn một micrô giây cho mỗi ô. Với 6 tham số thì mất bao lâu? (@sec:bay-grid)
3. Một hậu nghiệm Gauss của hai tham số có các độ lệch chuẩn bằng 1 và hệ số tương quan 0,9. Độ lệch chuẩn của một tham số trên lát cắt tại một giá trị cố định của tham số kia là bao nhiêu? (@sec:bay-marginal)
4. Biến $u$ phân bố đều trên $[1, 2]$. Mật độ của $z = u^2$ là gì? (@sec:prb-transform)
5. Bước nhảy cóc với bước $h$ theo dõi một dao động tử có tần số góc $\omega$. Với những $h$ nào thì nó ổn định? (@sec:ham-energy)
:::

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. (1) Một chuỗi chấp nhận 93 phần trăm số bước được đề xuất, một chuỗi khác chấp nhận 21 phần trăm. Chuỗi nào khám phá hậu nghiệm nhanh hơn? (2) Một chuỗi xuất phát ở xa hậu nghiệm. Điểm đầu tiên của nó có phải là một mẫu của hậu nghiệm không? (3) Một hậu nghiệm là một thung lũng dài, hẹp nằm dọc một đường chéo. Các bước nên dài bằng thung lũng, rộng bằng nó, hay ở khoảng giữa? (4) Bốn chuỗi xuất phát từ cùng một điểm khớp nhau tới ba chữ số thập phân. Chúng đã tìm ra hậu nghiệm chưa? @sec:mcm-tuning, @sec:mcm-ensemble và @sec:mcm-convergence cho câu trả lời, và @exr:mcm-predict-check mời bạn kiểm tra câu trả lời của mình.
