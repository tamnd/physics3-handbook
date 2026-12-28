---
title: Năng lượng qua những con số
source: content/B2-energy-and-environmental-physics/01-energy-in-numbers/index.md
source_hash: "b0b8d26c"
translator: agent
reviewed_by: ""
---

::: figure fig:enu-opening {fig=b2-01-opening width=1}
Công suất sơ cấp của một người năm 2025 [@owid2026energy]. Đó là năng lượng mà một nước dùng trong năm, chia cho số dân và cho 8760 giờ của năm. Đường nét đứt sát số không là công suất của 2000 kcal thức ăn mỗi ngày, $\qty{97}{W}$. Mỗi thanh tính than, dầu, khí, hạt nhân, thuỷ điện, gió và mặt trời, theo phương pháp hàm lượng năng lượng vật lí của @sec:enu-primary-final. Củi và phân gia súc đốt trong nhà không được tính.
:::

Mỗi ngày một người ăn khoảng 2000 kilôcalo. Chia đều cho 24 giờ, đó là một công suất khoảng $\qty{100}{W}$, bằng một bóng đèn sợi đốt kiểu cũ. Năm 2025, mỗi người trên thế giới trung bình dùng $\qty{2.31}{kW}$ năng lượng sơ cấp, gấp hơn hai mươi lần. Mỗi người Việt Nam trung bình dùng $\qty{1.47}{kW}$, còn mỗi người Mỹ $\qty{8.57}{kW}$. @fig:enu-opening so sánh mười một con số như vậy với công suất của thức ăn.

Tất cả công suất ấy đi đâu là câu hỏi của chương này. Nó không nằm trong cơ thể của mỗi người. Phần lớn được đốt trong nhà máy điện, động cơ, lò nung và bếp. Một phần lớn rời khỏi chúng dưới dạng nhiệt trước khi làm được việc gì mà con người cần. Để lần theo nó, chúng ta cần những con số so sánh được với nhau: năng lượng của một bữa ăn, một bình xăng, một nhà máy điện và cả một nước.

Chương này xây dựng những con số đó. Trước hết là các đơn vị mà thống kê năng lượng dùng, và cách đổi năng lượng của một năm ra số oát cho mỗi người. Sau đó bạn đọc các số liệu thật của thế giới, Việt Nam và các nước khác, từ 1965 tới 2025. Tiếp theo, năng lượng của một nước được tách thành năng lượng sơ cấp, cuối cùng và hữu ích, và bạn sẽ thấy rằng ngay cả cách đếm năng lượng sơ cấp cũng phụ thuộc vào việc chọn phương pháp. Cuối cùng, bạn lần theo mọi dòng năng lượng của Việt Nam trên một giản đồ, tự làm các ước lượng, và đo điện năng của một ngôi nhà.

## Mục tiêu

Sau chương này bạn có thể:

- chuyển giữa các đơn vị năng lượng mà thống kê dùng (J, kW h, TW h, EJ và toe), và đổi năng lượng của một năm ra công suất trung bình tính bằng oát;
- đổi năng lượng của một nước ra công suất cho mỗi người, và so sánh nó với công suất của thức ăn, có ghi năm và nguồn của số liệu;
- đọc sự tăng trưởng của năng lượng và điện năng của Việt Nam từ năm 1965, và nói được một giá trị trung bình của cả nước che giấu điều gì;
- phân biệt năng lượng sơ cấp, cuối cùng và hữu ích, và lần theo một kilôoát giờ từ than tới nước nóng cùng với phần mất mát ở mỗi bước;
- giải thích phương pháp thay thế và phương pháp hàm lượng năng lượng vật lí, và tính tỉ trọng của một nguồn theo cả hai cách;
- đọc và vẽ giản đồ Sankey của một nước từ cân bằng năng lượng của nó, và kiểm tra rằng mỗi nút bảo toàn năng lượng;
- ước lượng năng lượng của một chuyến đi, một lần tắm hay một chuyến bay, sai không quá hai lần, và đối chiếu ước lượng với một giá trị trung bình;
- đo điện năng của một ngôi nhà trong một ngày, và so sánh với giá trị trung bình của cả nước.

## Bạn đã sẵn sàng chưa?

Chương này dùng công suất, kilôoát giờ và hiệu suất của S15, và nhiệt lượng làm nóng nước của T1. Hãy thử các câu hỏi. Nếu một đáp án sai, hãy đọc lại chỗ được nêu sau câu hỏi.

::: check chk:enu-ready
1. Một bóng đèn $\qty{9.0}{W}$ sáng trong $\qty{5.0}{h}$. Tìm năng lượng tính bằng jun và bằng kilôoát giờ. (S15, @eq:pwr-kwh)
2. Một động cơ nhận $\qty{500}{J}$ điện năng và thực hiện công $\qty{400}{J}$. Tìm hiệu suất của nó. (S15, @eq:pwr-efficiency)
3. Một nhà máy điện có hiệu suất $0{,}40$ cấp điện cho một đường dây có hiệu suất $0{,}95$. Tìm hiệu suất của cả hai. (S15, @eq:pwr-chain)
4. Tìm nhiệt lượng làm $\qty{2.0}{kg}$ nước nóng thêm $\qty{10}{K}$. Lấy $c = \qty{4.19}{kJ/(kg.K)}$. (T1, @eq:cal-specific)
:::

## Dự đoán

Một nước dùng $\qty{1305}{TW h}$ năng lượng sơ cấp trong một năm và có 102 triệu dân. Trước khi đọc tiếp, hãy ghi lại dự đoán của bạn về công suất của mỗi người: gần $\qty{100}{W}$, gần $\qty{1500}{W}$ hay gần $\qty{15000}{W}$. Sau đó hãy đoán phần năng lượng của than đốt trong nhà máy điện cuối cùng thành nhiệt trong nước của một ấm đun. @sec:enu-one-person trả lời câu hỏi thứ nhất, còn @sec:enu-primary-final trả lời câu hỏi thứ hai.
