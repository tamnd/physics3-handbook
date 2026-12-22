---
title: Mạch điện gồm các điện trở
source: content/E1-electricity-and-magnetism/06-current/04-cur-circuits.md
source_hash: "1ca9e83e"
translator: agent
reviewed_by: ""
---

Bật thêm một bóng đèn trong nhà, và bóng thứ nhất vẫn sáng như cũ. Nhưng mắc hai bóng đèn nối đuôi nhau vào một viên pin, và cả hai đều sáng yếu. Cũng những linh kiện ấy, mắc theo cách khác, lại có những dòng điện khác. Một chiếc đèn pin có một viên pin và một bóng đèn. Một chiếc ô tô, một chiếc điện thoại và một ngôi nhà có nhiều nguồn và nhiều tải, được dây dẫn nối với nhau thành một mạng. Trong mục này, dây dẫn không có điện trở, mỗi nguồn là một suất điện động có điện trở trong, và mỗi tải là một điện trở. Khi đó, hai quy tắc cho ta mọi dòng điện trong mạng. Gustav Kirchhoff phát biểu chúng năm 1845, khi ông còn là sinh viên ở Königsberg [@kirchhoff1845].

## Hai quy tắc của Kirchhoff

Một *nút* là một điểm nơi ba dây dẫn trở lên gặp nhau. Một *nhánh* là một đường đi giữa hai nút, và khi dòng điện không đổi thì trên cả nhánh có cùng một dòng điện. Một **mạch vòng** là một đường kín bất kì trong mạng.

::: derivation der:cur-kirchhoff (Quy tắc nút và quy tắc vòng) {lean="none: physics3-lean does not state a network of resistors yet; it is asked for"}
*Quy tắc nút.* Đặt một mặt kín nhỏ bao quanh một nút. Với dòng điện không đổi, không có điện tích nào tích tụ bên trong mặt đó, nên theo @eq:cur-continuity, dòng điện tổng đi ra khỏi mặt bằng không. Tổng các dòng điện đi vào một nút bằng tổng các dòng điện đi ra khỏi nút đó:
$$ \sum_\text{in} I = \sum_\text{out} I . $$ {#eq:cur-junction}

*Quy tắc vòng.* Đi một vòng quanh một mạch vòng và cộng các độ biến thiên của điện thế. Điện thế là một hàm của điểm (Chương 4), nên khi bạn trở về điểm xuất phát, các độ biến thiên cộng lại bằng không. Điều này đúng khi từ trường không thay đổi; Chương 10 cho thấy điều gì thay đổi khi từ trường thay đổi. Khi bạn đi qua một nguồn từ cực âm sang cực dương, điện thế tăng một lượng $\mathcal{E}$, như ở @sec:cur-emf. Khi bạn đi qua một điện trở $R$ theo chiều dòng điện $I$ của nó, điện thế giảm một lượng $IR$, theo @eq:cur-ohm. Vì vậy, trên mọi mạch vòng
$$ \sum \mathcal{E} = \sum IR , $$ {#eq:cur-loop-rule}
trong đó một suất điện động được tính là dương nếu đường đi qua nó từ $-$ sang $+$, và một số hạng $IR$ được tính là dương nếu đường đi cùng chiều với dòng điện $I$.
:::

**Quy tắc nút** là định luật bảo toàn điện tích. **Quy tắc vòng** là định luật bảo toàn năng lượng: một đơn vị điện tích đi hết một vòng nhận năng lượng $\sum \mathcal{E}$ từ các nguồn và trao năng lượng $\sum IR$ cho các điện trở. Phương trình của @der:cur-loop cho một viên pin và một tải là trường hợp đơn giản nhất. @fig:cur-kirchhoff cho thấy các dấu.

::: figure fig:cur-kirchhoff {fig=e1-06-kirchhoff width=1}
(a) Quy tắc nút: các dòng điện $I_1$ và $I_2$ đi vào nút và $I_3$ đi ra khỏi nút, nên $I_1 + I_2 = I_3$. (b) Các dấu của quy tắc vòng. Khi đường đi qua một nguồn từ $-$ sang $+$, điện thế tăng một lượng $\mathcal{E}$; từ $+$ sang $-$, điện thế giảm một lượng $\mathcal{E}$. Khi đường đi qua một điện trở theo chiều dòng điện, điện thế giảm một lượng $IR$; ngược chiều dòng điện, điện thế tăng một lượng $IR$.
:::

Bạn không cần biết chiều của các dòng điện trước khi bắt đầu. Hãy cho mỗi nhánh một dòng điện với chiều tùy ý. Nếu đáp số của một dòng điện là âm, thì dòng điện đó chạy theo chiều ngược lại. Phương pháp như sau:

1. Vẽ mạch điện, và cho mỗi nhánh một dòng điện có mũi tên.
2. Viết quy tắc nút cho mọi nút trừ một nút. Nút cuối cùng không cho phương trình mới.
3. Viết quy tắc vòng cho đủ số mạch vòng để có số phương trình bằng số dòng điện. Mỗi mạch vòng mới phải đi qua ít nhất một nhánh mà các mạch vòng khác không dùng.
4. Giải hệ phương trình tuyến tính.

## Điện trở mắc nối tiếp và mắc song song

Hai trường hợp đơn giản có mặt trong hầu hết mọi mạch điện (@fig:cur-series-parallel).

::: derivation der:cur-series-parallel (Điện trở mắc nối tiếp và mắc song song) {lean="none: physics3-lean does not state the equivalent resistance yet; it is asked for"}
*Mắc nối tiếp.* Các điện trở $R_1$ và $R_2$ được nối đầu nối đuôi, không có nút nào ở giữa. Khi dòng điện không đổi, cùng một dòng điện $I$ chạy qua cả hai. Các hiệu điện thế cộng lại: $V = IR_1 + IR_2$. Một điện trở duy nhất nhận cùng dòng điện ở cùng hiệu điện thế có **điện trở tương đương** $R_\text{eq} = V/I$:
$$ R_\text{eq} = R_1 + R_2 . $$ {#eq:cur-series}

*Mắc song song.* Các điện trở $R_1$ và $R_2$ được nối vào cùng hai nút. Mỗi điện trở có cùng hiệu điện thế $V$, và theo quy tắc nút, các dòng điện cộng lại: $I = V/R_1 + V/R_2$. Vì vậy
$$ \frac{1}{R_\text{eq}} = \frac{1}{R_1} + \frac{1}{R_2} , \qquad R_\text{eq} = \frac{R_1R_2}{R_1 + R_2} . $$ {#eq:cur-parallel}

Với nhiều điện trở hơn, các bước như trên cho $R_\text{eq} = R_1 + R_2 + R_3 + \cdots$ khi mắc nối tiếp và $1/R_\text{eq} = 1/R_1 + 1/R_2 + 1/R_3 + \cdots$ khi mắc song song.
:::

::: figure fig:cur-series-parallel {fig=e1-06-series-parallel width=1}
(a) Hai điện trở mắc nối tiếp có cùng dòng điện, và hiệu điện thế của chúng cộng lại: $R_\text{eq} = R_1 + R_2$. (b) Hai điện trở mắc song song có cùng hiệu điện thế, và dòng điện của chúng cộng lại: $1/R_\text{eq} = 1/R_1 + 1/R_2$. Mỗi cặp lấy từ pin cùng một dòng điện như một điện trở duy nhất $R_\text{eq}$.
:::

Các quy tắc này ngược với các quy tắc cho tụ điện ở @sec:cap-combinations. Khi mắc nối tiếp, $R_\text{eq}$ lớn hơn điện trở lớn nhất: đường đi dài hơn thì khó đi qua hơn, như ở @eq:cur-wire-resistance. Khi mắc song song, $R_\text{eq}$ nhỏ hơn điện trở nhỏ nhất: mỗi đường đi mới cho thêm dòng điện chạy qua. Các bóng đèn và các ổ cắm trong một ngôi nhà được mắc song song. Mỗi cái có toàn bộ hiệu điện thế của điện lưới, và bạn có thể tắt một cái mà không tắt những cái khác. Mỗi tải mới lấy thêm dòng điện từ nguồn cấp, và một cầu chì hoặc một cầu dao tự động ngắt mạch khi dòng điện tổng quá lớn.

## Mạch chia điện áp

Hai điện trở mắc nối tiếp vào một nguồn chia hiệu điện thế của nguồn theo tỉ lệ điện trở của chúng. Với hiệu điện thế vào $V_\text{in}$ đặt vào cả hai, dòng điện là $V_\text{in}/(R_1 + R_2)$, và hiệu điện thế trên $R_2$ là
$$ V_\text{out} = \frac{R_2}{R_1 + R_2}\,V_\text{in} . $$ {#eq:cur-divider}
Mạch này là một **mạch chia điện áp**. Một chiết áp, cái núm chỉnh âm lượng, là một mạch chia có tiếp điểm trượt dọc theo một điện trở, để $V_\text{out}$ đi từ không đến $V_\text{in}$. Nhưng @eq:cur-divider chỉ đúng khi không có dòng điện nào rời mạch chia ở đầu ra. Một tải $R_\text{L}$ mắc vào $R_2$ thì song song với nó, và nó làm giảm hiệu điện thế ra (@fig:cur-divider).

::: figure fig:cur-divider {fig=e1-06-divider width=1}
(a) Một mạch chia điện áp. Các điện trở $R_1$ và $R_2$ mắc nối tiếp vào $V_\text{in}$, và đầu ra $V_\text{out}$ là hiệu điện thế trên $R_2$. Có thể nối một tải $R_\text{L}$ vào đầu ra. (b) Hiệu điện thế ra của mạch chia ở @ex:cur-divider, với $V_\text{in} = \qty{9.0}{V}$ và $R_1 = R_2 = \qty{10}{kΩ}$, theo tải. Khi không có tải, nó bằng $\qty{4.5}{V}$. Nó giảm xuống $\qty{3.0}{V}$ với một tải $\qty{10}{kΩ}$, và chỉ nằm trong khoảng 1 % quanh $\qty{4.5}{V}$ khi tải lớn hơn khoảng $\qty{500}{kΩ}$.
:::

::: example ex:cur-divider (Một mạch chia cho vi điều khiển)
Lối vào tương tự của một bo mạch vi điều khiển đo được các hiệu điện thế từ $\qty{0}{V}$ đến $\qty{5}{V}$. Để đo hiệu điện thế của một viên pin $\qty{9}{V}$, người ta mắc một mạch chia gồm $R_1 = R_2 = \qty{10}{kΩ}$ vào pin, và nối lối vào với đầu ra. Lấy $V_\text{in} = \qty{9.0}{V}$. (a) Tìm hiệu điện thế ra khi không có tải. (b) Lối vào của bo mạch hầu như không lấy dòng điện; điện trở của nó khoảng $\qty{100}{MΩ}$. Bo mạch cho giá trị bao nhiêu? (c) Một học sinh nối một động cơ nhỏ $\qty{10}{kΩ}$ vào đầu ra thay cho bo mạch. Bây giờ hiệu điện thế là bao nhiêu?

(a) Theo @eq:cur-divider, $V_\text{out} = \qty{9.0}{V} \times \qty{10}{kΩ}/\qty{20}{kΩ} = \qty{4.5}{V}$.

(b) Lối vào mắc song song với $R_2$. Theo @eq:cur-parallel, $\qty{10}{kΩ}$ và $\qty{100}{MΩ}$ cho $\qty{9.999}{kΩ}$, nên hiệu điện thế ra giảm chưa tới $\qty{1}{mV}$. Bo mạch cho giá trị $\qty{4.5}{V}$, và chương trình nhân nó với 2 để có hiệu điện thế của pin.

(c) Bây giờ $R_2$ và động cơ mắc song song cho $\qty{5.0}{kΩ}$, và $V_\text{out} = \qty{9.0}{V} \times \qty{5.0}{kΩ}/\qty{15}{kΩ} = \qty{3.0}{V}$. Một mạch chia là một nguồn hiệu điện thế tốt cho một tải có điện trở lớn, và là một nguồn tồi cho một tải lấy dòng điện. Dòng điện trong mạch chia cũng làm pin hao liên tục: ở đây là $\qty{9.0}{V}/\qty{20}{kΩ} = \qty{0.45}{mA}$.
:::

## Dụng cụ đo

Một đồng hồ vạn năng đo được dòng điện, hiệu điện thế và điện trở. Mỗi phép đo thêm đồng hồ vào mạch, nên nó làm mạch thay đổi một chút (@fig:cur-meters).

- Một **ampe kế** đo dòng điện trong một nhánh. Bạn cắt nhánh ra và mắc đồng hồ nối tiếp, để dòng điện chạy qua nó. Một ampe kế tốt có điện trở nhỏ, để nó ít làm thay đổi dòng điện. Một đồng hồ vạn năng ở thang $\qty{10}{A}$ có điện trở khoảng $\qty{0.01}{Ω}$ đến $\qty{0.1}{Ω}$.
- Một **vôn kế** đo hiệu điện thế giữa hai điểm. Bạn chạm hai que đo vào hai điểm đó, để đồng hồ mắc song song với phần mạch giữa chúng. Một vôn kế tốt có điện trở lớn, để nó lấy ít dòng điện. Một đồng hồ vạn năng số ở các thang vôn có điện trở khoảng $\qty{10}{MΩ}$.
- Ở thang Ω, đồng hồ vạn năng cho một dòng điện nhỏ đã biết chạy qua một linh kiện và đo hiệu điện thế. Linh kiện đó không được nằm trong một mạch có nguồn.

::: figure fig:cur-meters {fig=e1-06-meters width=1}
Cách mắc các dụng cụ đo. Ampe kế $\mathrm{A}$ mắc nối tiếp với điện trở $R_1$, để dòng điện của $R_1$ chạy qua nó. Vôn kế $\mathrm{V}$ mắc song song với $R_2$, vào hai đầu của nó. Một ampe kế mắc song song sẽ làm đoản mạch linh kiện, và một dòng điện lớn sẽ chạy qua nó.
:::

::: example ex:cur-voltmeter-load (Một vôn kế làm thay đổi mạch)
Hai điện trở $\qty{1.0}{MΩ}$ mắc nối tiếp vào một nguồn $\qty{10.0}{V}$. Một vôn kế $\qty{10}{MΩ}$ được mắc vào một trong hai điện trở. Vôn kế chỉ bao nhiêu?

Khi không có đồng hồ, mỗi điện trở có $\qty{5.0}{V}$. Đồng hồ mắc song song với một điện trở, và cặp này có $R_\text{eq} = (\qty{1.0}{MΩ} \times \qty{10}{MΩ})/\qty{11}{MΩ} = \qty{0.91}{MΩ}$. Theo @eq:cur-divider, đồng hồ chỉ $\qty{10.0}{V} \times 0{,}91/1{,}91 = \qty{4.76}{V}$, thấp hơn khoảng 5 %. Với các điện trở $\qty{1}{kΩ}$, sai số chỉ là $0{,}005\,\%$. Một vôn kế cho số đọc tốt khi điện trở của nó lớn hơn nhiều so với các điện trở của mạch.
:::

## Một mạng có hai nguồn

Nhiều mạng không thể tách thành các phần mắc nối tiếp và mắc song song. Hai nguồn ở hai nhánh khác nhau là ví dụ đơn giản nhất, và các quy tắc của Kirchhoff giải được chúng.

::: figure fig:cur-two-loop {fig=e1-06-two-loop width=1}
Mạng của @ex:cur-two-loop. Một nguồn $\mathcal{E}_1 = \qty{12}{V}$ với $R_1 = \qty{2.0}{Ω}$, một nguồn $\mathcal{E}_2 = \qty{6.0}{V}$ với $R_2 = \qty{3.0}{Ω}$, và một tải $R_3 = \qty{6.0}{Ω}$ được mắc giữa hai nút $a$ và $b$. Các mũi tên cho chiều đã chọn của các dòng điện. Đáp số của $I_2$ là âm: dòng điện trong nhánh bên phải chạy xuống, và nguồn $\mathcal{E}_2$ được nạp điện.
:::

::: example ex:cur-two-loop (Hai nguồn và một tải)
Trong @fig:cur-two-loop, tìm ba dòng điện và công suất của mỗi phần.

Lấy $I_1$ đi lên qua nhánh bên trái, $I_2$ đi lên qua nhánh bên phải và $I_3$ đi xuống qua $R_3$. Nút $a$ cho $I_1 + I_2 = I_3$. Mạch vòng bên trái, đi từ $b$ lên qua $\mathcal{E}_1$ và xuống qua $R_3$, cho $\qty{12}{V} = I_1 \times \qty{2.0}{Ω} + I_3 \times \qty{6.0}{Ω}$. Mạch vòng bên phải, đi từ $b$ lên qua $\mathcal{E}_2$ và xuống qua $R_3$, cho $\qty{6.0}{V} = I_2 \times \qty{3.0}{Ω} + I_3 \times \qty{6.0}{Ω}$.

Một cách giải ngắn: gọi $V$ là điện thế của $a$ so với $b$, nên $V = I_3R_3$. Khi đó $I_1 = (\mathcal{E}_1 - V)/R_1$ và $I_2 = (\mathcal{E}_2 - V)/R_2$, và quy tắc nút cho
$$ \frac{\mathcal{E}_1 - V}{R_1} + \frac{\mathcal{E}_2 - V}{R_2} = \frac{V}{R_3} . $$
Thay số, $(\qty{12}{V} - V)/\qty{2.0}{Ω} + (\qty{6.0}{V} - V)/\qty{3.0}{Ω} = V/\qty{6.0}{Ω}$. Nhân với $\qty{6.0}{Ω}$: $\qty{36}{V} - 3V + \qty{12}{V} - 2V = V$, nên $V = \qty{8.0}{V}$. Khi đó $I_1 = \qty{4.0}{V}/\qty{2.0}{Ω} = \qty{2.0}{A}$, $I_2 = \qty{-2.0}{V}/\qty{3.0}{Ω} = \qty{-0.67}{A}$, và $I_3 = \qty{8.0}{V}/\qty{6.0}{Ω} = \qty{1.33}{A}$. Kiểm tra quy tắc nút: $2{,}0 - 0{,}67 = 1{,}33$.

Dòng điện $I_2$ âm, nên $\qty{0.67}{A}$ chạy xuống qua nhánh bên phải, đi vào cực dương của $\mathcal{E}_2$. Nguồn $\mathcal{E}_1$ cho công suất $\mathcal{E}_1I_1 = \qty{24}{W}$. Nguồn $\mathcal{E}_2$ nhận $\qty{6.0}{V} \times \qty{0.67}{A} = \qty{4.0}{W}$: nếu đó là một ắc quy nạp lại được, công suất này đi vào năng lượng hóa học của nó. Các điện trở nhận $I_1^2R_1 = \qty{8.0}{W}$, $I_2^2R_2 = \qty{1.3}{W}$ và $I_3^2R_3 = \qty{10.7}{W}$. Tổng cộng, $\qty{4.0}{W} + \qty{8.0}{W} + \qty{1.3}{W} + \qty{10.7}{W} = \qty{24}{W}$, bằng công suất của $\mathcal{E}_1$, đúng như định luật bảo toàn năng lượng đòi hỏi. Một chiếc ô tô hoạt động theo cách này: khi động cơ chạy, máy phát điện của nó vừa nạp ắc quy vừa cấp điện cho các bóng đèn.
:::

::: remark rem:cur-unique (Chỉ một đáp số)
Các quy tắc có luôn cho một đáp số duy nhất không? Với mọi mạng gồm các nguồn và các điện trở mà mỗi nhánh có điện trở $R > 0$, câu trả lời là có. Các phương trình là tuyến tính, và chúng có đúng một nghiệm. Giả sử hai bộ dòng điện đều thỏa mãn các quy tắc. Hiệu của chúng thỏa mãn quy tắc nút và quy tắc vòng với mọi suất điện động bằng không. Khi đó công suất tổng $\sum I^2R$ trên các điện trở bằng công suất của các nguồn, tức là bằng không, nên mọi dòng điện hiệu đều bằng không. Kirchhoff chứng minh điều này năm 1847, bằng một cách đếm các mạch vòng độc lập mà ngày nay được xem là một khởi đầu của lí thuyết đồ thị [@kirchhoff1847].
:::

::: check chk:cur-circuits
1. Hai điện trở $\qty{3.0}{Ω}$ và $\qty{6.0}{Ω}$ mắc song song. Cặp này mắc nối tiếp với một điện trở $\qty{4.0}{Ω}$. Tìm điện trở tương đương.
2. Một mạch chia có $R_1 = \qty{4.7}{kΩ}$ và $R_2 = \qty{2.2}{kΩ}$ mắc vào $\qty{12}{V}$. Tìm hiệu điện thế ra khi không có tải.
3. Bạn lỡ mắc một ampe kế $\qty{0.05}{Ω}$ vào hai cực của một ắc quy ô tô $\qty{12}{V}$, mắc song song chứ không phải nối tiếp. Lấy điện trở trong của ắc quy là $\qty{0.02}{Ω}$. Dòng điện chạy qua là bao nhiêu, và điều gì xảy ra với đồng hồ?
:::
