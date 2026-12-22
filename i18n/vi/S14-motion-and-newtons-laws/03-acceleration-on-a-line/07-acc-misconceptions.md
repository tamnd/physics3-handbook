---
title: Các quan niệm sai về gia tốc
source: content/S14-motion-and-newtons-laws/03-acceleration-on-a-line/07-acc-misconceptions.md
source_hash: "9a21576f"
translator: agent
reviewed_by: ""
---

Gia tốc là tốc độ thay đổi của vận tốc, mà bản thân vận tốc cũng là một tốc độ thay đổi, nên rất dễ nhầm gia tốc với vận tốc. Các cuộc phỏng vấn và các bài kiểm tra học sinh phổ thông và sinh viên đại học tìm thấy cùng một vài ý sai, lặp đi lặp lại [@trowbridge1981; @beichner1994]. Mỗi ô dưới đây nêu một ý sai, nói vì sao nó sai và chỉ tới mục giải quyết nó.

::: misconception mis:acc-negative-slowing (Gia tốc âm luôn có nghĩa là chậm lại)
"Gia tốc âm, nên vật chậm lại." Dấu của $a$ cho biết vận tốc thay đổi theo chiều nào trên trục, chứ không cho biết tốc độ có tăng hay không. Một vật chậm lại khi $v$ và $a$ trái dấu, và nhanh lên khi chúng cùng dấu. Ở @fig:acc-mis-turn một quả bóng lăn lên một máng nghiêng rồi lăn trở lại, với $a = \qty{-0.4}{m/s^2}$ trong suốt thời gian đó. Trong \qty{3}{s} đầu, vận tốc dương, và quả bóng chậm lại. Sau \qty{3}{s}, vận tốc âm, và quả bóng nhanh dần khi lăn xuống máng với cùng gia tốc âm đó. Trowbridge và McDermott đã thấy nhiều sinh viên đại học gắn dấu của gia tốc với việc chậm lại [@trowbridge1981]. @sec:acc-changing-velocity giải quyết điều này bằng bốn trường hợp của các dấu.
:::

::: figure fig:acc-mis-turn {fig=s14-03-mis-turn width=0.9}
Vận tốc của một quả bóng được lăn lên một máng nghiêng thẳng, với trục hướng lên dọc theo máng. Nó bắt đầu với \qty{1.2}{m/s} và có gia tốc \qty{-0.4}{m/s^2} trong \qty{6}{s}. Nó chậm lại trong \qty{3}{s}, dừng trong một khoảnh khắc, rồi nhanh dần khi lăn xuống máng. Độ dốc của đồ thị như nhau tại mọi thời điểm, kể cả tại thời điểm $v = 0$.
:::

::: misconception mis:acc-zero-velocity (Vận tốc bằng không có nghĩa là gia tốc bằng không)
"Ở đỉnh của máng nghiêng quả bóng dừng lại, nên gia tốc của nó ở đó bằng không." Ở @fig:acc-mis-turn vận tốc bằng không tại \qty{3}{s}, nhưng độ dốc ở đó vẫn là \qty{-0.4}{m/s^2}. Gia tốc là tốc độ thay đổi của vận tốc, không phải vận tốc. Nếu gia tốc ở đó bằng không, vận tốc sẽ ngừng thay đổi, và quả bóng sẽ ở yên trên đỉnh. Trowbridge và McDermott đã thấy nhiều sinh viên nhầm vận tốc với sự thay đổi của vận tốc [@trowbridge1981], và ý này là một dạng của sự nhầm lẫn đó. @sec:acc-velocity-graphs đọc gia tốc là độ dốc của đồ thị, dù độ cao của đồ thị là bao nhiêu. Chương 4 gặp lại cùng ý này với một quả bóng ném thẳng lên.
:::

::: misconception mis:acc-same-thing (Gia tốc và vận tốc là một)
"Một ô tô nhanh có gia tốc lớn." Vận tốc cho biết một vật chuyển động nhanh bao nhiêu và theo chiều nào. Gia tốc cho biết vận tốc thay đổi nhanh bao nhiêu. Một ô tô chạy đều \qty{30}{m/s} trên đường cao tốc có vận tốc lớn và gia tốc bằng không. Một ô tô rời đèn đỏ với \qty{2.5}{m/s^2} có vận tốc nhỏ và gia tốc lớn. Hai đại lượng cũng có đơn vị khác nhau, m/s và m/s². Đây là sự nhầm lẫn giữa vận tốc và sự thay đổi của vận tốc mà Trowbridge và McDermott đã thấy [@trowbridge1981]. @sec:acc-changing-velocity định nghĩa gia tốc là $\Delta v / \Delta t$, độ thay đổi của vận tốc chia cho thời gian.
:::

::: misconception mis:acc-area-distance (Diện tích dưới đồ thị luôn là quãng đường)
"Cộng các diện tích dưới đồ thị vận tốc - thời gian lại, và bạn có quãng đường đi được." Diện tích giữa đồ thị và trục thời gian cho độ dịch chuyển, có dấu. Một diện tích ở trên trục được tính là dương, và một diện tích ở dưới trục là âm. Ở @fig:acc-mis-area một người đi bộ tới một cửa hàng với \qty{1.5}{m/s} trong \qty{40}{s} rồi quay về với cùng tốc độ. Hai diện tích là \qty{60}{m} và \qty{-60}{m}, nên độ dịch chuyển bằng không, và người đi bộ kết thúc ở điểm xuất phát. Quãng đường đi được là tổng độ lớn của các diện tích, \qty{120}{m}. Trong bài kiểm tra của Beichner, nhiều sinh viên không nói được diện tích dưới một đồ thị chuyển động có nghĩa là gì [@beichner1994]. @sec:acc-area giải quyết điều này bằng một chuyến đi có quay về.
:::

::: figure fig:acc-mis-area {fig=s14-03-mis-area width=0.9}
Vận tốc của một người đi bộ tới một cửa hàng với \qty{1.5}{m/s} trong \qty{40}{s} rồi quay về với cùng tốc độ. Chỗ quay đầu được vẽ như một bước nhảy đột ngột. Diện tích ở trên trục thời gian là \qty{60}{m} và diện tích ở dưới trục là \qty{-60}{m}. Độ dịch chuyển là tổng của chúng, bằng không; quãng đường đi được là \qty{120}{m}.
:::
