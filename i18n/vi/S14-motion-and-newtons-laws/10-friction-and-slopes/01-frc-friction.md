---
title: Lực ma sát
source: content/S14-motion-and-newtons-laws/10-friction-and-slopes/01-frc-friction.md
source_hash: "501dcb9d"
translator: agent
reviewed_by: ""
---

Thoạt tiên hãy đẩy nhẹ cái hộp nặng đặt trên sàn, và không có gì xảy ra. Đẩy mạnh hơn, và tới một lúc nào đó hộp bỗng trượt đi. Khi hộp đã trượt, lực đẩy nhỏ hơn cũng giữ được nó chuyển động. Một lực của sàn giải thích cả ba điều bạn cảm thấy, và mục này xây dựng mô hình cho lực đó.

## Lực đẩy không làm hộp chuyển động

Hộp đứng yên trong khi bạn đẩy, nên hợp lực tác dụng lên nó bằng không (@law:inr-first-law). Phải có lực nào đó ngược chiều lực đẩy và bằng lực đẩy. Vật nào có thể tác dụng lực ấy? Chỉ có sàn chạm vào hộp, nên sàn tác dụng lực này dọc theo bề mặt của sàn: đó là lực ma sát của sàn, $F_f$. Theo phương thẳng đứng, phản lực pháp tuyến của sàn cân bằng với trọng lượng, như ở @sec:wgt-normal.

Khi hộp và sàn chưa trượt lên nhau, lực ma sát là **lực ma sát nghỉ**, $F_{f,s}$. Đẩy với \qty{10}{N}, và lực ma sát nghỉ bằng \qty{10}{N} theo chiều ngược lại. Đẩy với \qty{30}{N}, và nó bằng \qty{30}{N}. Lực ma sát nghỉ lớn đúng bằng mức giữ cho hai bề mặt không trượt, không hơn, @fig:frc-push-box. Không có lực đẩy thì không có lực ma sát nghỉ. Quyển sách nằm yên trên mặt bàn nằm ngang, không bị gì khác đẩy, không chịu lực ma sát nào.

::: figure fig:frc-push-box {fig=s14-10-push-box width=1 interactive=frc-push-box}
Bàn tay đẩy cái hộp dọc theo sàn nằm ngang. Các lực dọc theo sàn được vẽ bên phải hộp, theo cùng một tỉ lệ. (a) Lực đẩy nhỏ: hộp đứng yên, và lực ma sát của sàn bằng lực đẩy. (b) Lực đẩy lớn hơn: lực ma sát tăng theo và đạt tới giới hạn. (c) Hộp trượt: lúc này lực ma sát nhỏ hơn lực đẩy. Hãy nhìn độ dài mũi tên lực ma sát ở mỗi hình.
:::

Lực ma sát nghỉ không thể tăng mãi, và tới một lực đẩy nào đó thì hộp bắt đầu trượt. Với hộp này, sàn có một lực ma sát nghỉ lớn nhất, gọi là **lực ma sát nghỉ cực đại**. Thí nghiệm với các khối vật và quả cân cho thấy nó tỉ lệ thuận với phản lực pháp tuyến. Đặt thêm một hộp giống hệt lên trên, và giới hạn tăng gấp đôi. Vậy giới hạn bằng một số nhân với $F_N$, và số $\mu_s$ phụ thuộc vào hai bề mặt:

$$ F_{f,s} \le \mu_s F_N . $$ {#eq:frc-static}

Quy tắc này nói hai điều. Dưới giới hạn, lực ma sát nghỉ bằng đúng mức mà các lực khác đòi hỏi. Vì vậy bạn tìm nó từ định luật 1 hay định luật 2, không phải từ $\mu_s F_N$. Ở giới hạn, $F_{f,s} = \mu_s F_N$, và lực đẩy lớn hơn bất kì sẽ làm hộp trượt. Lực ma sát nghỉ có hướng ngăn không cho hai bề mặt trượt lên nhau. Chương 8 đã cho thấy hướng này có thể là về phía trước, như ở bàn chân người đi bộ (@sec:trd-walking, @mis:trd-friction-opposes).

## Lực ma sát trượt

Khi hộp đã trượt, lực ma sát thay đổi thế nào? Sàn vẫn kéo hộp về phía sau dọc theo bề mặt. Lực ma sát giữa hai bề mặt đang trượt lên nhau là **lực ma sát trượt**, $F_{f,k}$. Nó ngược chiều với sự trượt của hộp trên sàn. Với bề mặt khô, nó gần như không đổi ở mọi lực đẩy và mọi tốc độ, và tỉ lệ thuận với phản lực pháp tuyến:

$$ F_{f,k} = \mu_k F_N . $$ {#eq:frc-kinetic}

Các số $\mu_s$ và $\mu_k$ là các **hệ số ma sát** của hai bề mặt, nghỉ và trượt. Chúng là tỉ số của hai lực, nên không có đơn vị. Với phần lớn các cặp bề mặt, $\mu_k$ nhỏ hơn $\mu_s$, và vì vậy hộp bắt đầu chuyển động bằng một cú giật. Lúc hộp bắt đầu trượt, lực đẩy của bạn bằng giới hạn, lớn hơn lực ma sát trượt. Khi đó hợp lực làm hộp nhanh dần, trừ khi bạn đẩy nhẹ bớt.

@fig:frc-friction-graph gói cả câu chuyện vào một đồ thị. Khi hộp còn đứng yên, lực ma sát bằng lực đẩy, nên đồ thị là đường thẳng đi qua gốc. Ở giới hạn, hộp trượt, lực ma sát giảm xuống $\mu_k F_N$ và giữ nguyên ở đó, dù bạn đẩy mạnh đến đâu.

::: figure fig:frc-friction-graph {fig=s14-10-friction-graph width=0.9}
Lực ma sát của sàn lên cái hộp của @ex:frc-box-start, theo lực đẩy của tay. Bên trái giới hạn, hộp đứng yên và lực ma sát bằng lực đẩy. Ở giới hạn, hộp bắt đầu trượt, và lực ma sát giảm xuống giá trị trượt. Hãy nhìn khoảng cách giữa hai mức: chính nó làm hộp giật.
:::

::: example ex:frc-box-start (Làm hộp chuyển động và giữ cho nó chuyển động)
Cái hộp khối lượng \qty{10}{kg} đặt trên sàn nằm ngang. Giữa hộp và sàn, $\mu_s = 0{,}5$ và $\mu_k = 0{,}4$, và bạn đẩy hộp dọc theo sàn. (a) Tìm lực ma sát khi bạn đẩy với \qty{30}{N}. (b) Tìm lực đẩy làm hộp bắt đầu chuyển động. (c) Tìm lực đẩy giữ cho hộp trượt với tốc độ đều. (d) Sau khi hộp trượt, bạn vẫn đẩy bằng lực đẩy lúc bắt đầu. Tìm gia tốc của hộp.

Dữ kiện: $m = \qty{10}{kg}$; $g = \const{g}$; $\mu_s = 0{,}5$; $\mu_k = 0{,}4$. Không có gì khác đẩy hộp lên hay xuống.

Ước lượng: trọng lượng khoảng \qty{100}{N}, nên giới hạn bằng khoảng một nửa trọng lượng, \qty{50}{N}, và lực ma sát trượt khoảng \qty{40}{N}.

Hộp không chuyển động lên hay xuống, nên phản lực pháp tuyến bằng trọng lượng:
$$ F_N = m g = \qty{98.1}{N} . $$

(a) Giới hạn là \qty{49}{N}, và \qty{30}{N} nhỏ hơn, nên hộp đứng yên. Hợp lực bằng không, và lực ma sát nghỉ bằng lực đẩy: $F_{f,s} = \qty{30}{N}$, ngược chiều lực đẩy.

(b) Hộp bắt đầu chuyển động khi lực đẩy đạt tới giới hạn:
$$ F_{f,s} = \mu_s F_N = \qty{49.05}{N} \approx \qty{49}{N} . $$

(c) Với tốc độ đều, hợp lực lại bằng không, nên lực đẩy bằng lực ma sát trượt:
$$ F_{f,k} = \mu_k F_N = \qty{39.24}{N} \approx \qty{39}{N} . $$

(d) Lúc này lực đẩy \qty{49.05}{N} gặp lực ma sát trượt \qty{39.24}{N}. Theo định luật 2 (@law:snd-second-law),
$$ a = \frac{\qty{49.05}{N} - \qty{39.24}{N}}{m} = \qty{0.981}{m/s^2} . $$

Đơn vị: $\mu_s$ và $\mu_k$ không có đơn vị, nên mỗi lực ma sát tính bằng niutơn. Một niutơn trên mỗi kilôgam là một mét trên giây bình phương.

Kiểm tra: các kết quả gần với ước lượng. Lực ma sát ở (a) không bằng $\mu_s F_N$: dưới giới hạn, lực đẩy quyết định lực ma sát.
:::

## Mô hình và các điều kiện của nó

Hai quy tắc @eq:frc-static và @eq:frc-kinetic là một mô hình, không phải định luật chính xác. Chúng đúng với bề mặt khô, sạch và không quá mềm. Trong các điều kiện này, lực ma sát ít phụ thuộc vào diện tích tiếp xúc và vào tốc độ trượt [@ling2016, Section 6.2]. Mô hình không đúng với bề mặt có dầu hay ướt, với cao su mềm, và khi trượt với tốc độ cao. Lực ma sát nghỉ cũng tăng chậm theo thời gian hai bề mặt tiếp xúc nhau [@persson2000].

Các quy tắc dùng phản lực pháp tuyến, không dùng trọng lượng. Trên sàn nằm ngang, khi theo phương thẳng đứng chỉ có trọng lượng và phản lực pháp tuyến, hai lực bằng nhau. Lực ấn hộp xuống, lực kéo hộp lên, hay mặt dốc làm hai lực khác nhau, như ở @sec:wgt-normal. Bảng dưới đây cho các hệ số điển hình, và @fig:frc-coefficients vẽ chúng thành các cột.

| Bề mặt | $\mu_s$ | $\mu_k$ |
| --- | --- | --- |
| cao su trên bê tông khô | 1,0 | 0,7 |
| giày trên gỗ | 0,9 | 0,7 |
| thép trên thép, khô | 0,6 | 0,3 |
| gỗ trên gỗ | 0,5 | 0,3 |
| giày trên băng | 0,1 | 0,05 |
| thép trên băng | 0,04 | 0,02 |
| Teflon trên thép | 0,04 | 0,04 |

::: figure fig:frc-coefficients {fig=s14-10-coefficients width=1}
Hệ số ma sát nghỉ và hệ số ma sát trượt điển hình của bảy cặp bề mặt khô, lấy từ Bảng 6.1 của [@ling2016]. Hãy nhìn xem cột trượt ngắn hơn hoặc bằng cột nghỉ, và các giá trị nhỏ trên băng.
:::

Đây là các giá trị điển hình, không phải chính xác. Hai bề mặt thật cùng loại có thể khác các giá trị này khá nhiều, vì bụi, nước và mài mòn làm chúng thay đổi. Vì vậy hệ số ma sát chỉ đúng tới khoảng một chữ số có nghĩa, trừ khi bạn đo nó, như ở @sec:frc-tilt-lab.

## Vì sao diện tích ít quan trọng

Viên gạch trượt dễ như nhau khi nằm trên mặt nhỏ hay trên mặt lớn, @fig:frc-faces. Mặt lớn chạm vào sàn nhiều hơn, vậy sao nó không cho lực ma sát lớn hơn? Câu trả lời nằm ở hình dạng các bề mặt, ở thang nhỏ tới mức mắt không thấy được.

::: figure fig:frc-faces {fig=s14-10-faces width=1}
Cùng một viên gạch được lực kế kéo với tốc độ đều dọc theo cùng một sàn. (a) Viên gạch nằm trên mặt lớn. (b) Viên gạch đứng trên mặt nhỏ. Ở cả hai hình, phản lực pháp tuyến bằng trọng lượng. Hãy nhìn các lực kế: chúng chỉ cùng một số chỉ.
:::

Dưới kính hiển vi, ngay cả bề mặt nhẵn cũng có chỗ lồi. Hai bề mặt ép vào nhau chỉ chạm nhau ở đỉnh các chỗ lồi cao nhất, @fig:frc-contacts. Diện tích tiếp xúc thực chỉ là một phần rất nhỏ của diện tích mặt [@bowden2001]. Ở mỗi chỗ tiếp xúc, các đỉnh bị ép và dính vào nhau một chút. Lực ma sát sinh ra khi các chỗ tiếp xúc này bị bứt ra lúc một bề mặt trượt đi.

::: figure fig:frc-contacts {fig=s14-10-contacts width=1}
Hai bề mặt nhìn dưới kính hiển vi, các chỗ lồi được vẽ lớn hơn thực tế rất nhiều. (a) Ép nhẹ vào nhau: chúng chạm nhau ở ít điểm nhỏ. (b) Ép mạnh hơn: các đỉnh bị ép dẹt, và các điểm lớn hơn và nhiều hơn. Hãy nhìn tổng chiều dài các điểm tiếp xúc ở mỗi hình.
:::

Ép hai bề mặt mạnh hơn, các đỉnh bị ép dẹt, nên các điểm tiếp xúc lớn thêm và nhiều thêm. Diện tích tiếp xúc thực tăng tỉ lệ thuận với phản lực pháp tuyến, và lực ma sát cũng vậy. Giờ hãy dựng viên gạch trên mặt nhỏ. Trọng lượng vẫn như cũ, nhưng nó tựa trên mặt nhỏ hơn, nên mỗi điểm bị ép mạnh hơn và dẹt hơn. Diện tích tiếp xúc thực gần như không đổi, và lực ma sát cũng vậy.

::: check chk:frc-friction
1. Thùng hàng \qty{20}{kg} đặt trên sàn nằm ngang, với $\mu_s = 0{,}6$. Bạn đẩy nó dọc theo sàn với \qty{50}{N}, và nó không chuyển động. Tìm lực ma sát của sàn lên thùng hàng.
2. Tìm lực đẩy nhỏ nhất dọc theo sàn làm thùng hàng ở câu 1 bắt đầu chuyển động.
3. Khi thùng hàng đã trượt, $\mu_k = 0{,}4$. Tìm lực đẩy giữ cho nó chuyển động với tốc độ đều.
4. Vì sao cái hộp thường bắt đầu chuyển động bằng một cú giật?
5. Quyển sách nằm yên trên mặt bàn nằm ngang, và không có gì đẩy nó dọc theo mặt bàn. Lực ma sát lên nó bằng bao nhiêu?
:::
