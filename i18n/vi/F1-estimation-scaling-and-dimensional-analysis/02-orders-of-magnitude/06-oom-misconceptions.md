---
title: Các quan niệm sai
source: content/F1-estimation-scaling-and-dimensional-analysis/02-orders-of-magnitude/06-oom-misconceptions.md
source_hash: "9862ec99"
translator: agent:f1
reviewed_by: ""
---

Sáu ý tưởng sai về lũy thừa của mười và thang logarit là phổ biến. Mỗi ý tưởng dưới đây đi kèm với bằng chứng chống lại nó.

::: misconception mis:oom-exponent-is-order (Bậc độ lớn của một số là số mũ của nó)
Số mũ là một quy tắc, nhưng nó xếp $9 \times 10^{5}$ chung với $10^{5}$, cách một thừa số 9, chứ không chung với $10^{6}$, cách một thừa số 1,1. Sách này lấy lũy thừa của mười gần nhất trên thang logarit, với ranh giới ở $\sqrt{10} = 3.16$ (@sec:oom-powers-of-ten). Vậy bậc độ lớn của $3 \times 10^{5}$ là $10^{5}$, còn của $5 \times 10^{5}$ là $10^{6}$. Khi bạn cho một bậc độ lớn, hãy nói bạn dùng quy tắc nào.
:::

::: misconception mis:oom-log-exaggerates (Một thang logarit làm các chênh lệch nhỏ trông lớn)
Một thang logarit cho thấy các tỉ số. Một chênh lệch 10 giữa 1 và 11 là một thừa số 11 và trông dài. Một chênh lệch 10 giữa 1000 và 1010 là một thừa số 1,01, quá ngắn để nhìn thấy (@sec:oom-log-scales, @fig:oom-linear-log). Thang logarit làm các tỉ số nhỏ trông nhỏ và các tỉ số lớn trông lớn. Hãy đọc nó theo tỉ số, và nó không gây hiểu sai.
:::

::: misconception mis:oom-log-zero (Một trục logarit có thể bắt đầu từ số không)
Logarit của số không không tồn tại: $\log_{10} x$ tiến tới âm vô cùng khi $x$ tiến tới không. Một trục logarit bắt đầu ở một lũy thừa của mười, như $10^{-3}$ hay $10^{-15}$, và nó có thể đi xuống thấp đến mức dữ liệu cần (@sec:oom-log-scales). Một giá trị bằng không hay một giá trị âm hoàn toàn không đặt được lên một trục logarit.
:::

::: misconception mis:oom-planck-smallest (Độ dài Planck là độ dài nhỏ nhất tồn tại)
Độ dài Planck là độ dài mà $G$, $c$ và $\hbar$ cùng nhau cho ra (@sec:oom-natural-scales, @eq:oom-planck-units). Nó đánh dấu nơi ta cho rằng các hiệu ứng lượng tử của hấp dẫn là lớn, và nơi các lí thuyết mà ta có dừng lại. Chưa thí nghiệm nào đến gần nó, và không lí thuyết nào đã được kiểm chứng nói rằng không gian có một độ dài nhỏ nhất ở đó.
:::

::: misconception mis:oom-prefix-new-quantity (Một đại lượng có tiền tố là một đại lượng khác)
Một tiền tố là một lũy thừa của mười mà đơn vị mang theo: 3 km và 3000 m là cùng một độ dài (@sec:oom-powers-of-ten). Một tiền tố không thay đổi loại đại lượng, và nó không thay đổi giá trị của đại lượng. Trước khi bạn kết hợp các đại lượng trong một công thức, hãy viết mỗi đại lượng theo các đơn vị cơ bản, và các tiền tố trở thành các lũy thừa của mười.
:::

::: misconception mis:oom-factor-ten-small (Một thừa số 10 là một sai số nhỏ)
Trong một ước lượng đúng trong phạm vi một thừa số vài lần, một thừa số 10 là một nấc sai của thang. Đó là bước từ một chiếc ô tô đến một đoàn tàu, hay từ một tháng đến gần một năm. Trong @lab:oom-pinhole-sun, một sai số 10 lần ở số đọc của $d$ sẽ đặt Mặt Trời lên nấc $10^{10}$ m, với thể tích lớn quá một nghìn lần. Một ước lượng lệch 10 lần là sai, và các thang của @sec:oom-ladders giúp bạn tìm ra một lỗi như vậy.
:::
