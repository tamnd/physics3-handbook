---
title: Tóm tắt
source: content/F1-estimation-scaling-and-dimensional-analysis/01-fermi-problems/summary.md
source_hash: "4060aa23"
translator: agent:f1
reviewed_by: ""
---

- Một bài toán Fermi hỏi về một đại lượng mà bạn không đo hay tra cứu ngay được. Bạn trả lời nó theo năm bước: xác định cái bạn đếm và đơn vị của nó, tách nó thành các thừa số mà bạn đoán được, đoán mỗi thừa số từ hai cận, nhân, và kiểm tra. Số thợ lên dây đàn piano của vùng Chicago ra khoảng 160.
- Hãy vẽ cách tách thành một cây, với đơn vị trên mỗi ô. Một lá tốt là một thứ bạn đã thấy hoặc đã đếm. Hai cây không có lá chung là cách kiểm tra tốt nhất cho nhau. Với lượng nước của một thành phố một triệu người, một cây theo người dùng và một cây theo đường ống khớp nhau trong phạm vi một hệ số 1,3. Không khí trong một lớp học có khối lượng khoảng 200 kg.
- Hãy đoán một thừa số dương từ một cận dưới $a$ và một cận trên $b$ mà bạn dám cược hai ăn một. Lấy trung bình nhân $\sqrt{ab}$, giá trị cách mỗi cận cùng một hệ số và là điểm giữa của hai cận trên một trục logarit. Trung bình cộng bị kéo về phía cận trên. Một cái đầu có khoảng $10^{5}$ sợi tóc.
- Độ trải của một giá trị đoán trên thang logarit là $s = \tfrac12 \ln(b/a)$, và hệ số bất định của nó là $\mathrm{e}^{s}$. Với các sai số độc lập, độ trải của các thừa số của một tích cộng theo căn bậc hai của tổng bình phương, $s_N = \sqrt{\sum s_i^2}$, vì logarit của một tích là tổng các logarit. Ước lượng số thợ lên dây bất định một hệ số 2,6, và năm thừa số 3 cho một hệ số khoảng 12, không phải 243.
- Một giá trị đoán đi vào một tích hai lần, hoặc với một lũy thừa, có một sai số chung: hãy thêm số hạng hiệp phương sai, $s_N^2 = \sum s_i^2 + 2 \sum_{i<j} \rho_{ij} s_i s_j$. Một giá trị đoán dùng $p$ lần có độ trải $p\,s$. Kích thước hạt cát, đi vào dưới dạng lập phương, quyết định phần lớn độ bất định của số hạt cát trên một bãi biển.
- Hãy kiểm tra một ước lượng với số liệu, và trước hết đọc xem số liệu đo cái gì. Một thợ lên dây cho mỗi 60 000 người khớp với số đếm của BLS cho cả nước trong phạm vi 5 %, và cả 11 vùng đô thị đều nằm trong phạm vi hệ số bất định. New York dùng 447 lít nước cho mỗi người trong một ngày năm 2024, nằm trong khoảng 192 đến 703 lít của ước lượng; trước năm 1992, phần lớn các năm nằm trên khoảng đó. Một lần trượt cho bạn biết lá nào cần sửa.
- Hãy vẽ cây cho lượng nước của nhà bạn trước khi đọc đồng hồ, rồi đọc đồng hồ trong một ngày và đo từng lá. Với số đọc mô phỏng, một nhà bốn người đã dùng 634 lít, so với 726 lít từ cây, nằm trong hệ số bất định 1,76 của nó. Hai lá có chung một nguyên nhân, số lít mỗi lần xả và tỉ phần của bồn cầu, mỗi lá trượt 25 % và bù trừ nhau. Chuyển lên cỡ một thành phố, số đọc cho 336 lít cho mỗi người, và New York đã dùng 447 lít năm 2024.
- Sáu ý tưởng về ước lượng là sai. Một giá trị đoán với các cận mà bạn bảo vệ được mang theo điều bạn biết, và thêm thừa số có ích khi mỗi thừa số dễ đoán hơn. Điểm giữa của hai cận là trung bình nhân, và trường hợp xấu nhất rộng hơn nhiều so với hệ số bất định. Nhiều chữ số hơn không có nghĩa là chính xác hơn, và một sự khớp sát có thể là may mắn.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $N$ | đại lượng mà một ước lượng cho ra, dưới dạng một số đếm | @sec:fer-first-estimate |
| $P$ | số người của một thành phố hay một vùng | @sec:fer-first-estimate |
| $h$ | số hộ trên mỗi người | @sec:fer-first-estimate |
| $q$ | số đàn piano trên mỗi hộ | @sec:fer-first-estimate |
| $t$ | số lần lên dây của một đàn piano trong một năm | @sec:fer-first-estimate |
| $k$ | số lần lên dây mà một thợ làm trong một năm | @sec:fer-first-estimate |
| $L$ | chiều dài của một phòng hay của một bãi biển | @sec:fer-factors |
| $W$ | chiều rộng của một phòng hay của một bãi biển | @sec:fer-factors |
| $H$ | chiều cao của một phòng; bề dày của lớp cát của một bãi biển | @sec:fer-factors |
| $V$ | một thể tích; lượng nước của một nhà trong một ngày | @sec:fer-factors |
| $\rho$ | khối lượng riêng của không khí | @sec:fer-factors |
| $u$ | lượng nước mà một người dùng ở nhà trong một ngày | @sec:fer-factors |
| $r$ | tỉ số giữa lượng nước của một thành phố và lượng nước của các hộ của nó | @sec:fer-factors |
| $Q$ | lượng nước mà một thành phố dùng trong một ngày | @sec:fer-factors |
| $n$ | số ống lớn; số thừa số | @sec:fer-factors |
| $d$ | đường kính của một ống; kích thước của một hạt cát | @sec:fer-factors |
| $v$ | tốc độ của nước trong một ống | @sec:fer-factors |
| $A$ | một diện tích | @sec:fer-factors |
| $m$ | khối lượng của không khí trong một phòng | @sec:fer-factors |
| $R$ | nhịp của một trái tim lúc nghỉ | @sec:fer-factors |
| $T$ | độ dài của một đời người | @sec:fer-factors |
| $a$ | cận dưới của một giá trị đoán | @sec:fer-bounds |
| $b$ | cận trên của một giá trị đoán | @sec:fer-bounds |
| $x$ | giá trị của một giá trị đoán, trung bình nhân của hai cận | @sec:fer-bounds |
| $D$ | số sợi tóc trên mỗi xentimét vuông | @sec:fer-bounds |
| $s$ | độ trải của một giá trị đoán trên thang logarit | @sec:fer-errors-cancel |
| $f$ | hệ số bất định, $\mathrm{e}^{s}$ | @sec:fer-errors-cancel |
| $s_N$ | độ trải của một tích trên thang logarit | @sec:fer-errors-cancel |
| $f_N$ | hệ số bất định của một tích | @sec:fer-errors-cancel |
| $\rho_{ij}$ | hệ số tương quan của sai số của các giá trị đoán $i$ và $j$ | @sec:fer-errors-cancel |
