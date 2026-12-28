---
title: Đồ thị Bode
source: content/E2-electronics/02-signals-in-time-and-frequency/03-sig-bode.md
source_hash: "2dc8af8e"
translator: agent
reviewed_by: ""
---

Các đường cong ở @fig:sig-rc-gain-phase dồn mọi điều đáng chú ý vào một góc nhỏ: hệ số khuếch đại lúc đầu giảm nhanh rồi bò dần về không, và trên hình không thể phân biệt hệ số $0{,}01$ với $0{,}001$. Thế nhưng các bộ lọc, bộ khuếch đại và loa lại được mô tả trên một dải tần từ vài héc đến hàng chục kilôhéc, với hệ số khuếch đại từ một nghìn xuống một phần nghìn. Cả hai điều đó đều đòi hỏi logarit. Mục này lấy logarit của hệ số khuếch đại, tính theo đêxiben, và logarit của tần số, rồi thấy rằng các đường cong ở mục trước gần như trở thành những đường thẳng.

## Đêxiben

::: definition def:sig-decibel (Hệ số khuếch đại tính theo đêxiben)
**Hệ số khuếch đại tính theo đêxiben** của một mạng có hệ số khuếch đại điện áp $\lvert H\rvert$ là
$$ G_\mathrm{dB} = 20\log_{10}\lvert H\rvert . $$ {#eq:sig-db}
Với tỉ số của hai công suất $P_2/P_1$, nó bằng $10\log_{10}(P_2/P_1)$.
:::

Hai cách viết này khớp nhau. Công suất trên một điện trở tỉ lệ với bình phương hiệu điện thế, nên tỉ số hai công suất trên cùng một điện trở bằng bình phương tỉ số hai hiệu điện thế, và $10\log_{10}\lvert H\rvert^2 = 20\log_{10}\lvert H\rvert$. Cái tên này đến từ các kĩ sư điện thoại những năm 1920. Họ đo độ suy hao của một đường dây bằng đơn vị một phần mười *ben*, mà một ben là mười lần về công suất, đặt theo tên Alexander Graham Bell [@martin1929].

| Tỉ số điện áp | 1000 | 100 | 10 | 2 | $\sqrt{2}$ | 1 | $1/\sqrt{2}$ | 0,5 | 0,1 | 0,01 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Đêxiben | 60 | 40 | 20 | 6,02 | 3,01 | 0 | $-3{,}01$ | $-6{,}02$ | $-20$ | $-40$ |

Có vài con số nên thuộc lòng. Mười lần về điện áp là 20 đêxiben; hai lần là 6 đêxiben; $\sqrt{2}$ lần, tức hai lần về công suất, là 3 đêxiben. Hệ số khuếch đại nhỏ hơn 1 thì số đêxiben âm. Vì vậy tần số gãy của một bộ lọc, nơi hệ số khuếch đại bằng $1/\sqrt{2}$ và công suất còn một nửa, là điểm $-3$ dB, và các kĩ sư cũng gọi tần số gãy theo cách ấy. Đêxiben hữu ích nhất trong một chuỗi. Khi các tầng nối tiếp nhau, tầng sau nhận tín hiệu ra của tầng trước mà không làm tải nó, các hệ số khuếch đại nhân với nhau, và logarit biến tích thành tổng: một bộ khuếch đại $+40$ dB, tiếp theo là một bộ lọc $-3$ dB và một bộ khuếch đại $+20$ dB, cho tổng cộng $+57$ dB.

Riêng đêxiben chỉ là một tỉ số, không phải một lượng. Một mức tính theo đêxiben cần có mức so sánh, và mức so sánh được ghi sau hai chữ dB: dBV là đêxiben so với $\qty{1}{V}$ hiệu dụng, còn mức to của âm tính theo đêxiben là so với một áp suất nhỏ cố định, gần với âm nhỏ nhất mà tai ta nghe được. Vậy "60 đêxiben" chưa nói lên điều gì cho đến khi ta biết đó là so với cái gì.

## Trục tần số chia theo logarit

Trên một trục logarit, cùng một khoảng cách nghĩa là cùng một tỉ số. Mười lần về tần số gọi là một *đêcac*, còn hai lần gọi là một *quãng tám*, tên gọi vốn có trong âm nhạc. Miền nghe được, từ $\qty{20}{Hz}$ đến $\qty{20}{kHz}$, rộng ba đêcac, hay mười quãng tám, vì $2^{10} = 1024$. Trên trục logarit, âm trầm và âm bổng có chỗ rộng như nhau, và một hệ số khuếch đại tỉ lệ với một luỹ thừa của $\omega$ trở thành một đường thẳng, như các dòng dưới đây cho thấy.

## Đồ thị Bode của bộ lọc RC

::: figure fig:sig-bode-rc {fig=e2-02-bode-rc width=1}
Đồ thị Bode của bộ lọc thông thấp RC ở @ex:sig-corner, với $f_\mathrm{c} = \qty{1.59}{kHz}$. (a) Hệ số khuếch đại tính theo đêxiben theo tần số trên trục logarit: đường thật (nét liền) và đường phác bằng các đoạn thẳng (nét đứt), nằm ngang ở $0$ dB đến tần số gãy rồi đi xuống $20$ dB mỗi đêcac. Hai đường lệch nhau nhiều nhất tại tần số gãy, $3{,}01$ dB. (b) Độ lệch pha: đường thật và đường phác của nó, bằng $0^\circ$ dưới $f_\mathrm{c}/10$, bằng $-90^\circ$ trên $10f_\mathrm{c}$, và ở giữa là một đoạn thẳng đi qua $-45^\circ$ tại tần số gãy.
:::

**Đồ thị Bode** là một cặp đồ thị của đáp ứng tần số theo tần số trên trục logarit: hệ số khuếch đại tính theo đêxiben, và độ lệch pha tính theo độ. Hendrik Bode ở Bell Labs dùng chúng vào những năm 1930 để thiết kế các bộ khuếch đại cho đường điện thoại đường dài, và ông chỉ ra rằng chỉ riêng các đường thẳng đã đưa người thiết kế đi được xa đến đâu [@bode1945]. @fig:sig-bode-rc là đồ thị Bode của bộ lọc thông thấp ở @ex:sig-corner.

::: derivation der:sig-straight-lines (Các đường thẳng của bộ lọc thông thấp RC)
Theo @eq:sig-lowpass-gain, hệ số khuếch đại tính theo đêxiben là
$$ G_\mathrm{dB} = -10\log_{10}\left(1 + (\omega/\omega_\mathrm{c})^2\right) . $$
Khi $\omega \ll \omega_\mathrm{c}$, biểu thức trong ngoặc gần bằng 1, và $G_\mathrm{dB} \approx 0$. Khi $\omega \gg \omega_\mathrm{c}$, biểu thức trong ngoặc gần bằng $(\omega/\omega_\mathrm{c})^2$, và
$$ G_\mathrm{dB} \approx -20\log_{10}\frac{\omega}{\omega_\mathrm{c}} . $$ {#eq:sig-slope}
Vẽ theo $\log_{10}\omega$, đây là một đường thẳng. Nó giảm 20 đêxiben mỗi khi $\omega$ tăng mười lần, và cắt mức $0$ dB tại $\omega = \omega_\mathrm{c}$, nơi nó gặp đường của miền tần số thấp.
:::

Hai đường thẳng đó tạo thành *đường phác* của hệ số khuếch đại: nằm ngang ở 0 dB đến tần số gãy, rồi đi xuống $20$ dB mỗi đêcac, tức $6$ dB mỗi quãng tám. Đường thật luôn nằm dưới đường phác và sát nó nhất ở xa tần số gãy. Tại tần số gãy, đường thật thấp hơn $3{,}01$ dB, trong khi đường phác chỉ $0$. Cách tần số gãy một quãng tám, tại $f_\mathrm{c}/2$ và $2f_\mathrm{c}$, giá trị thật là $-0{,}97$ dB và $-6{,}99$ dB, còn đường phác cho $0$ và $-6{,}02$: ở đó đường phác sai 1 đêxiben, và càng ra xa càng sai ít hơn. Một đường phác không bao giờ sai quá 3 đêxiben, vẽ trong vài giây bằng thước kẻ, chính là cách người thiết kế suy nghĩ về các bộ lọc.

Độ lệch pha cũng có đường phác: $0^\circ$ đến một phần mười tần số gãy, $-90^\circ$ từ mười lần tần số gãy trở lên, và ở giữa là một đoạn thẳng qua $-45^\circ$ tại tần số gãy. Nó không bao giờ sai quá $5{,}7^\circ$, chính là độ lệch pha ở @ex:sig-corner tại một phần mười tần số gãy. Bộ lọc thông cao ở @eq:sig-highpass là ảnh qua gương của nó: hệ số khuếch đại tăng $20$ dB mỗi đêcac đến tần số gãy rồi nằm ngang, còn độ lệch pha giảm từ $+90^\circ$ về $0^\circ$.

Vì sao độ dốc lại đúng bằng $20$ dB mỗi đêcac? Ở xa phía trên tần số gãy, tụ điện gần như là một dây dẫn, dòng điện do riêng $R$ quyết định, và hiệu điện thế trên tụ bằng dòng điện đó nhân với $1/(\omega C)$: một thừa số $\omega$ ở mẫu số. Mỗi thừa số như thế cho $20$ dB mỗi đêcac. Một mạch có hai tụ điện, hay một tụ điện và một cuộn cảm, có thể có $\omega^2$ ở đó, và @sec:sig-second-order sẽ gặp độ dốc $40$ dB mỗi đêcac đi kèm với nó.

## Các tầng nối thành chuỗi

::: figure fig:sig-cascade {fig=e2-02-cascade width=1}
Các đường phác bằng đoạn thẳng của một dải tần tạo bởi hai bộ lọc nối thành chuỗi, tầng sau không làm tải tầng trước. (a) Một bộ lọc thông cao có tần số gãy $\qty{100}{Hz}$ và một bộ lọc thông thấp có tần số gãy $\qty{10}{kHz}$, từng cái riêng rẽ. (b) Cả chuỗi: các đêxiben cộng lại, nên đường phác đi lên $20$ dB mỗi đêcac đến $\qty{100}{Hz}$, nằm ngang đến $\qty{10}{kHz}$, rồi đi xuống $20$ dB mỗi đêcac. Đường thật (nét liền) thấp hơn $3$ dB tại mỗi tần số gãy.
:::

Đồ thị Bode thật sự phát huy tác dụng với các bộ lọc nối thành chuỗi. Nếu tầng thứ hai hầu như không lấy dòng từ tầng thứ nhất, thì tín hiệu ra của tầng thứ nhất là tín hiệu vào của tầng thứ hai, và đáp ứng tần số của cả chuỗi là tích $H = H_1H_2$. Trên đồ thị Bode, các đêxiben cộng lại và các độ lệch pha cộng lại, nên đồ thị của cả chuỗi là tổng các đồ thị của từng tầng, và đường phác của nó cũng vậy.

@fig:sig-cascade ghép một bộ lọc thông cao ở $\qty{100}{Hz}$ với một bộ lọc thông thấp ở $\qty{10}{kHz}$. Tổng giữ lại dải tần giữa hai tần số gãy và cắt ở cả hai phía: đó là một bộ lọc thông dải bậc một, và tầng vào của nhiều bộ khuếch đại âm thanh có đúng dạng này, để chặn hiệu điện thế không đổi ở phía dưới và tín hiệu vô tuyến ở phía trên. Tại $\qty{1}{kHz}$, cách mỗi tần số gãy một đêcac, mỗi tầng có hệ số khuếch đại $0{,}995$, nên cả chuỗi có $0{,}990$, tức $-0{,}09$ dB. Hai tầng thông thấp cùng tần số gãy cho độ dốc $40$ dB mỗi đêcac phía trên nó, và $-6{,}02$ dB tại tần số gãy, gấp đôi $-3{,}01$.

Điều kiện "không làm tải" là quan trọng. Hai tầng RC nối thẳng vào nhau, cùng $R$ và $C$, không cho tích của hai đáp ứng, vì tầng thứ hai lấy dòng từ tụ điện của tầng thứ nhất. Người thiết kế hoặc làm tầng thứ hai có tổng trở lớn hơn nhiều, từ mười lần trở lên, hoặc đặt giữa hai tầng một tầng đệm: một bộ khuếch đại không lấy dòng ở đầu vào và cấp được dòng bao nhiêu cũng được ở đầu ra, mà Chương 5 sẽ dựng từ một op-amp.

## Sóng vuông của câu hỏi dự đoán

::: figure fig:sig-predict-answer {fig=e2-02-predict-answer width=1}
Sóng vuông ở @fig:sig-predict đi qua bộ lọc thông thấp có tần số gãy $\qty{1}{kHz}$. (a) Phổ của phần biến thiên, tín hiệu vào (cột rỗng) và tín hiệu ra (cột tô đặc): mỗi hoạ âm bị cắt mạnh hơn hoạ âm trước, lần lượt $3{,}0$, $10{,}0$, $14{,}1$ và $17{,}0$ dB. (b) Sóng theo thời gian: tín hiệu vào (nét mảnh màu xám) và tín hiệu ra (nét liền), tăng và giảm với hằng số thời gian $\qty{0.16}{ms}$ và dao động từ $\qty{0.041}{V}$ đến $\qty{0.959}{V}$.
:::

::: example ex:sig-predict-square (Sóng vuông qua bộ lọc thông thấp có tần số gãy bằng tần số của nó)
*Bài toán.* Một sóng vuông $\qty{1}{kHz}$ giữa $\qty{0}{V}$ và $\qty{1}{V}$ đi vào một bộ lọc thông thấp RC có tần số gãy $f_\mathrm{c} = \qty{1}{kHz}$, đầu ra để hở. Hãy mô tả tín hiệu ra qua các hàm sin của nó, và qua các mức của nó theo thời gian.

*Lời giải.* Qua các hàm sin. Sóng này bằng giá trị trung bình của nó, $\qty{0.5}{V}$, cộng với một sóng vuông giữa $\qty{-0.5}{V}$ và $\qty{0.5}{V}$. Giá trị trung bình ứng với tần số không, nơi hệ số khuếch đại bằng 1, nên nó đi qua nguyên vẹn. Theo @eq:sig-square-series với $A = \qty{0.5}{V}$, phần biến thiên gồm các hàm sin ở $\qty{1}{kHz}$, $\qty{3}{kHz}$, $\qty{5}{kHz}$ và $\qty{7}{kHz}$, với biên độ $\qty{0.637}{V}$, $\qty{0.212}{V}$, $\qty{0.127}{V}$ và $\qty{0.091}{V}$. Ở tần số gấp $n$ lần tần số gãy, @eq:sig-lowpass-gain cho hệ số khuếch đại $1/\sqrt{1 + n^2}$: $0{,}707$, $0{,}316$, $0{,}196$ và $0{,}141$, tức $-3{,}0$, $-10{,}0$, $-14{,}1$ và $-17{,}0$ dB. Các hàm sin đi ra có biên độ $\qty{0.450}{V}$, $\qty{0.067}{V}$, $\qty{0.025}{V}$ và $\qty{0.013}{V}$, với độ lệch pha $-45^\circ$, $-71{,}6^\circ$, $-78{,}7^\circ$ và $-81{,}9^\circ$. Hoạ âm bậc ba lúc vào bằng một phần ba thành phần cơ bản, lúc ra chỉ còn $0{,}067/0{,}450 = 0{,}149$ của nó: tín hiệu ra chủ yếu là một hàm sin $\qty{1}{kHz}$, kèm các hoạ âm nhỏ hơn làm nó nhọn thêm.

Qua các mức theo thời gian. Hằng số thời gian là $RC = 1/(2\pi f_\mathrm{c}) = \qty{0.159}{ms}$, và mỗi nửa chu kì $\qty{0.5}{ms}$ dài $\pi$ lần hằng số thời gian. Theo @eq:cur-rc-square của E1, với $\beta = \mathrm{e}^{-\pi} = 0{,}0432$, tín hiệu ra tăng lên $\qty{1}{V}/(1 + \beta) = \qty{0.959}{V}$ và giảm xuống $\qty{1}{V} \times \beta/(1 + \beta) = \qty{0.041}{V}$. Trong mỗi nửa chu kì nó đi theo một đường hàm mũ: đó là một sóng vuông bị bo tròn các góc.

*Kiểm tra.* Riêng thành phần cơ bản sẽ dao động $\qty{0.450}{V}$ về mỗi phía của $\qty{0.5}{V}$, từ $\qty{0.050}{V}$ đến $\qty{0.950}{V}$. Các hoạ âm bậc cao, bị cắt nhưng chưa mất hẳn, đẩy biên độ dao động ra xa thêm một chút, đến $\qty{0.041}{V}$ và $\qty{0.959}{V}$. Hai cách nhìn mô tả cùng một sóng. Tần số gãy của một bộ lọc không phải là một bức tường: một sóng vuông ở ngay tần số gãy vẫn giữ gần trọn biên độ dao động của nó, và cái bị mất là những bước nhảy sắc nét, vốn nằm ở các hoạ âm bậc cao.
:::

::: check chk:sig-bode
1. Hãy biểu diễn theo đêxiben các hệ số khuếch đại điện áp $5$, $0{,}2$ và $3000$. Tỉ số điện áp nào ứng với $-12$ dB?
2. Một micrô cho $\qty{5.0}{mV}$ hiệu dụng. Nó cấp tín hiệu cho một bộ khuếch đại $+40$ dB, một bộ lọc $-3{,}0$ dB và một bộ khuếch đại $+20$ dB. Tìm tín hiệu ra, tính bằng vôn hiệu dụng.
3. Theo đường phác, hệ số khuếch đại tính theo đêxiben của một bộ lọc thông thấp RC có $f_\mathrm{c} = \qty{1.0}{kHz}$ tại $\qty{30}{kHz}$ là bao nhiêu? Hệ số khuếch đại thật ở đó là bao nhiêu?
4. Giữa $\qty{50}{Hz}$ và $\qty{12.8}{kHz}$ có bao nhiêu đêcac và bao nhiêu quãng tám?
:::
