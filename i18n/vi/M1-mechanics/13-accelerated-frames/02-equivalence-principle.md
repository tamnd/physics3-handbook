---
title: Nguyên lí tương đương
source: content/M1-mechanics/13-accelerated-frames/02-equivalence-principle.md
source_hash: "64c877b8"
translator: agent:m1ch13
reviewed_by: ""
---

Hãy nghĩ lại về chiếc xe buýt đang hãm, lần này với mặt sàn trơn như băng. Một cái rương nặng và một cái túi nhẹ trên sàn cùng trượt về phía trước, cạnh nhau, với cùng gia tốc $-\mathbf{A}$. Lực quán tính $-m\mathbf{A}$ tác dụng lên cái rương lớn hơn, tỉ lệ với khối lượng của nó. Vì vậy mọi vật trong hệ quy chiếu có cùng một gia tốc, dù làm bằng chất gì. Lực của lò xo, của dây, lực ma sát và lực của các điện tích không có tính chất này. Chỉ có một lực khác có tính chất như vậy: trọng lực. Mục này theo dõi sự giống nhau đó từ một thí nghiệm tưởng tượng đến các phép kiểm tra tốt nhất ngày nay.

## Cái hộp của Einstein {#sec:einstein-box}

Hãy tự nhốt mình trong một cái hộp không có cửa sổ. Trong @fig:einstein-elevator (a), cái hộp đứng yên trên mặt đất. Bạn thả một quả bóng, và nó rơi xuống sàn với gia tốc $g$. Trong @fig:einstein-elevator (b), cái hộp ở xa mọi ngôi sao và hành tinh, và một tên lửa ở dưới nó làm nó tăng tốc với gia tốc $g$. Bạn thả quả bóng. Bây giờ không có lực nào tác dụng lên quả bóng, nên nó giữ vận tốc mà cái hộp có ở thời điểm đó. Sàn tăng tốc về phía nó, và trong hệ quy chiếu gắn với hộp, quả bóng rơi với gia tốc $g$. Một quả bóng nhẹ và một quả bóng nặng, một quả bằng gỗ và một quả bằng chì, đều rơi như nhau trong cả hai hộp.

::: figure fig:einstein-elevator {fig=m1-13-einstein-elevator width=0.8}
Hai cái hộp kín. (a) Đứng yên trên Trái Đất, trong trọng trường $\mathbf{g}$. (b) Ở xa ngoài không gian, tăng tốc với gia tốc $\mathbf{A}$ có độ lớn $g$. Trong mỗi hộp, một quả bóng được thả, và các chấm cho vị trí của nó sau mỗi \qty{0.1}{s}. Hai hình giống nhau: không thí nghiệm nào với các vật rơi phân biệt được hai cái hộp.
:::

Phương trình chuyển động trong hộp cho thấy vì sao. Trong cái hộp đứng yên trên Trái Đất, quả bóng chịu trọng lượng $m\mathbf{g}$ của nó. Trong cái hộp ngoài không gian, theo @eq:linear-inertial-force, nó chịu lực quán tính $-m\mathbf{A}$. Với $\mathbf{A} = -\mathbf{g}$, hai lực như nhau, bằng $m\mathbf{g}$, với mọi khối lượng. Một cái cân trên sàn chỉ như nhau, và gia tốc kế của một điện thoại cũng chỉ như nhau. Năm 1907, [Albert Einstein]{.idx key="Einstein, Albert"} hỏi liệu có thí nghiệm nào, với các vật rơi, với ánh sáng hay với đồng hồ, phân biệt được hai cái hộp hay không [@will2014]. Câu trả lời của ông là không, và ông biến nó thành một nguyên lí.

Bây giờ hãy lật ngược ý tưởng này. Cho cái hộp rơi tự do gần Trái Đất, như một thang máy bị đứt cáp, hay như khoang tàu của @fig:falling-frame-inertial. Gia tốc của nó là $\mathbf{A} = \mathbf{g}$. Một vật khối lượng $m$ ở bên trong chịu trọng lượng $m\mathbf{g}$ và lực quán tính $-m\mathbf{A} = -m\mathbf{g}$. Hai lực triệt tiêu nhau với mọi vật, và @eq:linear-inertial-force trở thành
$$ m\mathbf{a}' = \mathbf{F}_\text{other}, $$ {#eq:falling-frame}
trong đó $\mathbf{F}_\text{other}$ là tổng các lực không phải trọng lực. Đây là định luật 2 Newton của một hệ quy chiếu quán tính hoàn toàn không có trọng lực. Một quả bóng được đẩy nhẹ qua khoang tàu chuyển động trên một đường thẳng với tốc độ không đổi, như @fig:falling-frame-inertial (b) cho thấy.

::: figure fig:falling-frame-inertial {fig=m1-13-falling-frame-inertial width=0.85}
Một khoang tàu rơi tự do, và một quả bóng bên trong chuyển động sang ngang. (a) Trong hệ quy chiếu gắn với mặt đất, khoang tàu và quả bóng cùng rơi với gia tốc $\mathbf{g}$, và quả bóng chuyển động trên một đường cong. (b) Trong hệ quy chiếu gắn với khoang tàu, quả bóng chuyển động trên một đường thẳng với vận tốc không đổi $\mathbf{v}'$, như trong một hệ quy chiếu quán tính không có trọng lực.
:::

Vậy một hệ quy chiếu rơi tự do là một hệ quy chiếu quán tính, và trong nó trọng lực đã biến mất. Điều này chỉ đúng gần một điểm. Trọng lực của Trái Đất hướng về tâm Trái Đất và yếu đi theo độ cao, nên nó không như nhau ở mọi phần của một cái hộp lớn. Mục 13.3 tìm phần còn lại.

::: definition def:equivalence-principle (Nguyên lí tương đương)
**Nguyên lí tương đương** phát biểu rằng trong một vùng không gian nhỏ và trong một thời gian ngắn, một hệ quy chiếu rơi tự do là một hệ quy chiếu quán tính. Không thí nghiệm nào bên trong nó phát hiện được một trọng trường đều. Cũng vậy, lực quán tính trong một hệ quy chiếu có gia tốc $\mathbf{A}$ không phân biệt được với một trọng trường đều $-\mathbf{A}$.
:::

## Các phép kiểm tra {#sec:eotvos-tests}

Tất cả dựa trên một sự kiện về thế giới: mọi vật rơi với cùng một gia tốc. Nếu hai chất rơi hơi khác nhau, bạn có thể phân biệt được hai cái hộp. Dạng yếu của nguyên lí chỉ phát biểu sự kiện này, và đó là một định luật mà các thí nghiệm kiểm tra.

::: experiment xp:microscope (MICROSCOPE)
Vệ tinh [MICROSCOPE]{.idx} của cơ quan vũ trụ Pháp CNES bay quanh Trái Đất ở độ cao \qty{710}{km} từ năm 2016 đến năm 2018. Nó mang hai hình trụ rỗng đồng trục, hình trụ trong bằng một hợp kim bạch kim và hình trụ ngoài bằng một hợp kim titan, như @fig:microscope-satellite cho thấy. Cả hai rơi quanh Trái Đất cùng với vệ tinh. Các điện cực giữ mỗi hình trụ ở tâm lồng của nó và đo lực mà chúng cần. Nếu Trái Đất hút hợp kim này mạnh hơn hợp kim kia một chút, hai lực sẽ khác nhau bằng một tín hiệu có tần số đã biết, do quỹ đạo và sự tự quay của vệ tinh quyết định. Các động cơ đẩy nhỏ bù lại lực cản của lớp không khí loãng lên vệ tinh. Một cặp hình trụ thứ hai, cả hai bằng hợp kim bạch kim, dùng làm đối chứng. Trong khoảng ba tháng số liệu với cặp titan và bạch kim, hiệu tương đối của gia tốc của hai hợp kim là $\eta = (-1{,}5 \pm 2{,}7) \times 10^{-15}$, với sai số thống kê và sai số hệ thống cộng theo cầu phương [@touboul2022]. Giá trị đó bằng không trong phạm vi độ bất định của nó.
:::

::: law law:weak-equivalence (Nguyên lí tương đương yếu) {evidence=xp:microscope lean="none: an empirical law; the evidence is the experiment xp:microscope and the data lab lab:equivalence-tests"}
Tại cùng một chỗ, mọi vật không chịu lực nào khác ngoài trọng lực đều rơi với cùng một gia tốc, bất kể khối lượng và thành phần của chúng.
:::

::: figure fig:microscope-satellite {fig=m1-13-microscope-satellite width=0.8}
Phép kiểm tra của MICROSCOPE [@touboul2022]. (a) Quỹ đạo ở độ cao \qty{710}{km} so với mặt đất, đúng tỉ lệ, với gia tốc rơi tự do $\mathbf{g}$ tại vệ tinh. (b) Một mặt cắt dọc trục của hai khối thử: một hình trụ bằng hợp kim bạch kim bên trong một hình trụ bằng hợp kim titan. Hình vẽ không đúng tỉ lệ.
:::

Các phép kiểm tra đo hiệu tương đối của gia tốc $a_1$ và $a_2$ của hai vật tại cùng một chỗ,
$$ \eta = \frac{2(a_1 - a_2)}{a_1 + a_2}, $$ {#eq:eotvos-parameter}
gọi là [tham số Eötvös]{.idx}. Ở Chương 11, chính sự kiện ấy đã xuất hiện như sự bằng nhau của khối lượng hấp dẫn và khối lượng quán tính: tỉ số của chúng như nhau với mọi vật, và $\eta$ đo hiệu của tỉ số này giữa hai vật. @fig:equivalence-tests vẽ các giới hạn của $\eta$ từ năm 1687 đến năm 2022.

::: figure fig:equivalence-tests {fig=m1-13-equivalence-tests width=1.0}
Giới hạn trên của $|\eta|$ theo năm của phép kiểm tra, trên thang logarit. Newton so sánh các con lắc bằng vàng, bạc, chì, thủy tinh, cát, muối, gỗ, nước và lúa mì [@newton1687]. Eötvös, Pekár và Fekete dùng một cân xoắn [@eotvos1922], và Roll, Krotkov và Dicke [@roll1964], Braginsky và Panov [@braginsky1972], và nhóm Eöt-Wash [@schlamminger2008] cũng vậy. Phép đo khoảng cách Mặt Trăng bằng laser so sánh sự rơi của Trái Đất và của Mặt Trăng về phía Mặt Trời [@williams2012]. MICROSCOPE bay trong không gian [@touboul2017; @touboul2022]. Với một phép kiểm tra đo được $\eta$ với độ bất định chuẩn $\sigma$, điểm vẽ là $|\eta| + 2\sigma$; với một phép kiểm tra chỉ cho một giới hạn, điểm vẽ là giới hạn đó. Số liệu nằm trong bộ số liệu `equivalence-tests`.
:::

Trong 335 năm, giới hạn giảm khoảng $10^{11}$ lần. Newton có thể thấy một hiệu một phần nghìn trong chu kì của các con lắc của ông. MICROSCOPE có thể thấy một hiệu vài phần $10^{15}$. Chưa phép kiểm tra nào tìm thấy một hiệu.

::: estimate est:microscope (Tín hiệu mà MICROSCOPE tìm kiếm)
Ở độ cao \qty{710}{km}, gia tốc rơi tự do là $g_\mathrm{orb} = \qty{7.9}{m/s^2}$, theo định luật vạn vật hấp dẫn của Chương 11. Một hiệu ở mức $\eta = \qty{1e-15}{}$ cho hai hình trụ một hiệu gia tốc
$$ \Delta a = \eta\, g_\mathrm{orb} \sim \qty{8e-15}{m/s^2}. $$
Nếu không có lực nào giữ các hình trụ, hiệu này sẽ làm một hình trụ dịch đi $\tfrac12\Delta a\,t^2$ so với hình trụ kia. Trong một phần tư vòng quỹ đạo, $t = \qty{1.5e3}{s}$, độ dịch đó là
$$ \tfrac12 \Delta a\, t^2 \sim \qty{1e-8}{m}, $$
khoảng một trăm lần kích thước của một nguyên tử. Các điện cực của MICROSCOPE đo lực, không đo chuyển động, nhưng phép ước lượng cho thấy tín hiệu nhỏ đến mức nào.
:::

Hai nhận xét cho thấy ý nghĩa của các phép kiểm tra. Thứ nhất, nguyên lí không chỉ nói về vật chất thông thường. Trái Đất có lõi sắt còn Mặt Trăng có ít sắt, và năng lượng liên kết Trái Đất bằng chính lực hấp dẫn của nó chiếm một phần khối lượng lớn hơn so với ở Mặt Trăng. Phép [đo khoảng cách Mặt Trăng bằng laser]{.idx} cho thấy cả hai rơi về phía Mặt Trời với cùng một gia tốc, đến khoảng $10^{-13}$ [@williams2012]. Vậy năng lượng liên kết hấp dẫn cũng rơi như các dạng khối lượng khác. Thứ hai, một lí thuyết hợp nhất lực hấp dẫn với các lực khác có thể vi phạm nguyên lí ở một mức nào đó. Đó là một lí do để các phép kiểm tra tiếp tục. Một sự vi phạm ở bất kì mức nào cũng sẽ là một khám phá.

## Bước sang thuyết tương đối rộng

Nếu tại mỗi điểm có thể khử trọng lực bằng cách chọn hệ quy chiếu, thì có lẽ trọng lực hoàn toàn không phải là một lực. Einstein đã đi bước này. Trong [thuyết tương đối rộng]{.idx}, mà Tập R2 phát triển, một vật rơi tự do đi theo con đường thẳng nhất có thể trong một không thời gian cong, và các hệ quy chiếu rơi tự do là các hệ quy chiếu quán tính địa phương. Cái hộp của @fig:einstein-elevator còn tiên đoán những hiệu ứng mới. Trong cái hộp đang tăng tốc, một chùm sáng chiếu ngang qua hộp cong về phía sàn, vậy trọng lực làm lệch ánh sáng. Một đồng hồ ở trên đỉnh hộp chạy nhanh hơn một đồng hồ ở trên sàn, vậy các đồng hồ ở các độ cao khác nhau chạy với nhịp khác nhau. Mục 13.7 gặp lại điều này ở các đồng hồ của vệ tinh GPS.

Điều mà không cách chọn hệ quy chiếu nào khử được là sự thay đổi của trọng lực từ điểm này sang điểm khác. Hai quả bóng rơi cạnh nhau về phía tâm Trái Đất xích lại gần nhau, và hai quả bóng ở trên dưới nhau dịch xa nhau. Trong thuyết tương đối rộng, đó là độ cong của không thời gian. Trong cơ học Newton, đó là lực thủy triều, và mục sau tính nó.

::: check chk:equivalence-principle
1. Một nhà du hành trong một khoang kín cảm thấy trọng lượng bình thường của mình. Bằng cách quan sát các vật rơi, cô có thể biết khoang đang đứng trên Trái Đất hay đang tăng tốc với gia tốc $g$ ở xa mọi ngôi sao không? Bằng cách quan sát sự trôi của một quả bóng được thả trong một thời gian dài qua một khoang lớn thì sao?
2. Một phép kiểm tra bằng cân xoắn cho $\eta = (2 \pm 3) \times 10^{-13}$. Đây có phải là một sự vi phạm nguyên lí tương đương không? Nó cho giới hạn nào của $|\eta|$, ở mức khoảng 95 phần trăm?
3. Một quả cầu chì và một quả cầu gỗ được thả cùng lúc từ độ cao \qty{50}{m}. Nếu $\eta$ bằng $10^{-3}$, cỡ giới hạn của Newton, thì khi chạm đất chúng cách nhau bao xa theo độ cao?
4. Vì sao ngọn lửa nến trong một cái hộp rơi tự do trở thành hình cầu?
:::
