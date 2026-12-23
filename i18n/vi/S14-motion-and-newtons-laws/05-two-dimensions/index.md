---
title: Chuyển động trong hai chiều
source: content/S14-motion-and-newtons-laws/05-two-dimensions/index.md
source_hash: "b4130e02"
translator: agent
reviewed_by: ""
---

::: figure fig:tdm-opening {fig=s14-05-opening width=1}
Một quả bóng lăn khỏi một cái bàn cao \qty{0.80}{m} với \qty{1.5}{m/s} (tình huống giả định, vẽ theo tỉ lệ). Quả bóng được vẽ sau mỗi \qty{0.1}{s}, và mũi tên rỗng là vận tốc của nó ở mép bàn. Dấu chấm hỏi là khoảng cách từ điểm nằm ngay dưới mép bàn tới vết chạm sàn.
:::

Một quả bóng lăn dọc một cái bàn với \qty{1.5}{m/s} và rời mép bàn, @fig:tdm-opening. Cái bàn cao \qty{0.80}{m}. Trong mỗi \qty{0.1}{s}, quả bóng đi được cùng một quãng đường theo phương ngang. Theo phương thẳng đứng, mỗi bước nó đi xuống xa hơn bước trước, như trong lần rơi của Chương 4. Vì vậy đường đi của nó là một đường cong.

Câu hỏi của chương này là: quả bóng chạm sàn ở đâu? Để trả lời, bạn cần các vectơ, những đại lượng có một hướng cũng như một độ lớn. Chương này cộng các vectơ bằng hình vẽ theo tỉ lệ, và tách một vectơ thành hai thành phần vuông góc với nhau. Chương dùng vectơ cho một chiếc thuyền trên một dòng sông và một chiếc máy bay trong gió. Sau đó chương chỉ ra rằng chuyển động theo phương ngang và chuyển động theo phương thẳng đứng không làm thay đổi nhau. Cuối chương, bạn kiểm tra dự đoán bằng một viên bi, một cái máng và một chiếc điện thoại.

::: note {for=teachers}
Mục tiêu: hai chuyển động vuông góc không làm thay đổi nhau. Chương này không dùng lượng giác: một hướng có được từ một hình vẽ theo tỉ lệ hoặc từ một tỉ số như "sang ngang 3 ứng với lên 4". Những ý mà học sinh mang tới: một quả bóng bị đẩy khỏi bàn rơi chậm hơn quả bóng được thả. Học sinh cũng nghĩ rằng một "đà" (impetus) giữ quả bóng trên đường cong sau khi nó rời một ống cong [@mccloskey1980]. Cách giúp: buông hai quả bóng cùng lúc, một quả được thả và một quả bị đẩy sang ngang, và yêu cầu lớp học lắng nghe xem có một tiếng hay hai tiếng. Hãy vẽ mỗi chuyển động trên trục riêng của nó trước.
:::

## Mục tiêu

Sau chương này bạn có thể:

- phân biệt một vectơ với một đại lượng vô hướng, và cộng, trừ các vectơ bằng một hình vẽ theo tỉ lệ;
- tách một vectơ thành hai thành phần vuông góc, tìm độ lớn của nó bằng định lí Pythagoras, và nêu hướng của nó bằng một tỉ số của các thành phần;
- tìm vận tốc so với mặt đất của một chiếc thuyền trên một dòng sông hoặc một chiếc máy bay trong gió, dưới dạng một tổng vectơ;
- chỉ ra bằng thí nghiệm rằng chuyển động theo phương ngang và chuyển động theo phương thẳng đứng của một quả bóng không làm thay đổi nhau;
- dự đoán nơi một quả bóng được ném ngang chạm sàn, $R = v\sqrt{2h/g}$, với một sàn phẳng và không có không khí, và kiểm tra dự đoán đó.

## Bạn đã sẵn sàng chưa?

Chương này dùng hình vẽ theo tỉ lệ, định lí Pythagoras, căn bậc hai và sự rơi tự do của Chương 4. Hãy thử các câu hỏi. Nếu một câu trả lời sai, hãy đọc lại chỗ được nêu sau câu hỏi.

::: check chk:tdm-ready
1. Trên một bản đồ, \qty{1}{cm} ứng với \qty{2}{km}. Hai thị trấn cách nhau \qty{3.5}{cm} trên bản đồ. Chúng cách nhau bao xa? (math3:S9, Chương 10)
2. Một tam giác vuông có hai cạnh ngắn là 6 và 8. Tìm cạnh dài. (math3:S12, Chương 9)
3. Tìm khoảng cách giữa hai điểm $(1, 2)$ và $(4, 6)$ trong mặt phẳng. (math3:S12, Chương 10)
4. Tìm $\sqrt{13}$ với ba chữ số có nghĩa. Giải $t^2 = 0{,}16$ với $t > 0$. (math3:S15, Chương 2)
5. Một quả bóng được thả từ trạng thái đứng yên. Nó cần bao lâu để rơi \qty{0.80}{m} khi không khí không đáng kể? (@sec:ffa-g)
:::

## Dự đoán

Đặt hai quả bóng ở mép một cái bàn, @fig:tdm-predict. Cùng một lúc, thả một quả rơi và đẩy quả kia sang ngang khỏi bàn. Quả bóng nào chạm sàn trước, hay chúng chạm sàn cùng lúc? Hãy viết ra câu trả lời của bạn và một lí do trước khi đọc tiếp. @sec:tdm-independent cho câu trả lời.

::: figure fig:tdm-predict {fig=s14-05-predict width=0.9}
Hai quả bóng ở mép một cái bàn. Cùng một lúc, một quả rơi từ trạng thái đứng yên và quả kia bị đẩy sang ngang khỏi bàn. Quả nào chạm sàn trước?
:::
