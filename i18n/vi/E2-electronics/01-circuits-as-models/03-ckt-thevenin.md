---
title: Mạch tương đương Thévenin
source: content/E2-electronics/01-circuits-as-models/03-ckt-thevenin.md
source_hash: "6088fa4d"
translator: agent
reviewed_by: ""
---

Cục pin ở phần mở đầu có hai con số, $\mathcal{E}$ và $r$, và hai số chỉ đã tìm ra chúng. Bên trong, một cục pin là một vật đơn giản. Nhưng chiếc hộp ở @fig:ckt-predict có thể chứa ba cục pin và mười điện trở, và đầu ra của một bộ khuếch đại còn chứa nhiều hơn thế. Mục này cho thấy điều đó không quan trọng. Nhìn từ hai cực, mọi mạng tuyến tính tác dụng như một nguồn áp lí tưởng mắc nối tiếp với một điện trở, và hai con số nói lên mọi điều nó có thể làm với một tải.

## Một nguồn và một điện trở

**Định lí Thévenin** phát biểu: một mạng tuyến tính gồm các điện trở và nguồn lí tưởng, nhìn từ hai cực của nó, tác dụng lên bất cứ thứ gì nối vào hai cực đó như một nguồn áp lí tưởng $V_\mathrm{Th}$ mắc nối tiếp với một điện trở $R_\mathrm{Th}$ (@fig:ckt-thevenin-idea). Cặp này là *mạch tương đương Thévenin* của mạng. Chữ "tác dụng lên" là then chốt: với mọi tải, dòng điện và hiệu điện thế ở hai cực là như nhau đối với mạng và đối với mạch tương đương của nó. Điều xảy ra bên trong hộp là một chuyện khác.

::: figure fig:ckt-thevenin-idea {fig=e2-01-thevenin-idea width=1}
(a) Một mạng tuyến tính gồm các nguồn và điện trở trong một chiếc hộp, nhìn từ hai cực $a$ và $b$ của nó. (b) Mạch tương đương Thévenin của nó, một nguồn áp lí tưởng $V_\mathrm{Th}$ mắc nối tiếp với $R_\mathrm{Th}$. (c) Cả hai cho cùng một đường hiệu điện thế giữa hai cực theo dòng điện, $V = V_\mathrm{Th} - R_\mathrm{Th}I$, nên không tải nào phân biệt được chúng.
:::

::: derivation der:ckt-thevenin (Vì sao một mạng tuyến tính là một nguồn và một điện trở) {lean="none: physics3-lean does not state a network of resistors yet; it is asked for, with the node equations"}
Cho tải lấy dòng điện $I$ ra khỏi cực $a$ và trả về cực $b$, và gọi $V$ là hiệu điện thế của $a$ so với $b$. Mạng bên trong chỉ cảm nhận tải qua dòng điện này. Vậy hãy thay tải bằng một nguồn dòng lí tưởng $I$: mạng không thể phân biệt được, và hiệu điện thế $V$ của nó vẫn như cũ.

Bây giờ mạng cùng với nguồn dòng là một mạch tuyến tính, nên hiệu điện thế $V$ của nó là một tổng các phần, mỗi phần ứng với một nguồn (@sec:ckt-node-voltages). Gom chúng thành hai nhóm. Các nguồn bên trong mạng, khi nguồn dòng được đặt bằng không, cho hiệu điện thế khi không có gì được lấy ra từ hai cực: điện áp hở mạch, $V_\mathrm{oc}$. Riêng nguồn dòng, khi mọi nguồn bên trong được đặt bằng không, chỉ thấy một mạng điện trở. Nó đẩy dòng điện $I$ ra khỏi $a$, nên điện thế của $a$ giảm một lượng tỉ lệ với $I$; gọi tỉ số đó là $R_\mathrm{Th}$. Đó là điện trở giữa hai cực khi các nguồn bên trong được đặt bằng không. Tổng của hai nhóm là
$$ V = V_\mathrm{oc} - R_\mathrm{Th} I . $$ {#eq:ckt-thevenin}
Đây là đường của một nguồn lí tưởng $V_\mathrm{Th} = V_\mathrm{oc}$ mắc nối tiếp với một điện trở $R_\mathrm{Th}$, đường tải của @eq:ckt-load-line. Không bước nào phụ thuộc vào tải là gì, nên kết quả đúng với mọi tải, kể cả một bóng đèn hay một điốt ở ngoài hộp. Chỉ bên trong phải tuyến tính.
:::

Kết quả này đã cũ. Helmholtz chứng minh nó năm 1853 cho các dòng điện trong cơ thể và trong vật dẫn có hình dạng bất kì [@helmholtz1853], và kĩ sư điện báo người Pháp Léon Thévenin tìm lại nó năm 1883 cho các mạng đường dây điện báo [@thevenin1883]. Phần ghi chú của chương kể câu chuyện này.

## Hai con số từ hai phép đo

Hai con số của mạch tương đương đến từ hai thí nghiệm ở hai cực. Để hở hai cực, sao cho $I = 0$: hiệu điện thế là **điện áp hở mạch** $V_\mathrm{oc}$, và @eq:ckt-thevenin nói rằng nó bằng $V_\mathrm{Th}$. Nối hai cực bằng một dây dẫn, sao cho $V = 0$: dòng điện là **dòng đoản mạch** $I_\mathrm{sc}$, và @eq:ckt-thevenin cho $I_\mathrm{sc} = V_\mathrm{Th}/R_\mathrm{Th}$. Do đó
$$ V_\mathrm{Th} = V_\mathrm{oc} , \qquad R_\mathrm{Th} = \frac{V_\mathrm{oc}}{I_\mathrm{sc}} . $$ {#eq:ckt-thevenin-numbers}

Có ba cách tìm $R_\mathrm{Th}$, và mỗi cách có chỗ dùng của nó.

1. Từ $V_\mathrm{oc}$ và $I_\mathrm{sc}$, theo @eq:ckt-thevenin-numbers. Cách này nhanh trên giấy. Với một nguồn thật nó có thể nguy hiểm: một dây dẫn nối qua một cục pin 9 V lấy hơn một ampe, làm nóng pin và dây, và làm thay đổi chính $r$ mà ta muốn đo.
2. Từ sơ đồ mạch: đặt mọi nguồn bên trong bằng không, nguồn áp thành dây dẫn và nguồn dòng thành mạch hở, rồi tìm điện trở giữa hai cực bằng các quy tắc nối tiếp và song song.
3. Từ hai tải: đọc $V_1$ với một tải lấy $I_1$ và $V_2$ với một tải lấy $I_2$. Cả hai điểm nằm trên đường @eq:ckt-thevenin, nên $R_\mathrm{Th} = (V_1 - V_2)/(I_2 - I_1)$, như ở @ex:ckt-two-readings. Đây là cách an toàn với một nguồn thật, và bài thực hành của chương này dùng nó.

## Mạch chia điện áp như một nguồn

Ở @ex:cur-divider, E1 thấy rằng một mạch chia điện áp gồm hai điện trở $\qty{10}{kΩ}$ trên $\qty{9.0}{V}$ cho $\qty{4.5}{V}$ khi không có tải và chỉ $\qty{3.0}{V}$ với một tải $\qty{10}{kΩ}$. Mạch tương đương Thévenin giải thích vì sao trong một dòng (@fig:ckt-thevenin-divider).

::: figure fig:ckt-thevenin-divider {fig=e2-01-thevenin-divider width=1}
(a) Mạch chia điện áp của E1, $\qty{10}{kΩ}$ và $\qty{10}{kΩ}$ trên $\qty{9.0}{V}$, với một tải $R_\mathrm{L}$. (b) Mạch tương đương Thévenin của nó, $\qty{4.5}{V}$ mắc nối tiếp với $\qty{5.0}{kΩ}$, với cùng tải đó. Với $R_\mathrm{L} = \qty{10}{kΩ}$, cả hai cho $\qty{3.0}{V}$.
:::

::: example ex:ckt-divider-thevenin (Mạch chia điện áp của E1 như một nguồn và một điện trở)
*Bài toán.* Một mạch chia điện áp có $R_1 = \qty{10}{kΩ}$ ở trên và $R_2 = \qty{10}{kΩ}$ ở dưới, mắc trên $V_\mathrm{in} = \qty{9.0}{V}$. Tìm mạch tương đương Thévenin của nó ở đầu ra, theo hai cách, và hiệu điện thế của nó trên một tải $R_\mathrm{L} = \qty{10}{kΩ}$.

*Lời giải.* Khi không có tải, điện áp ra là $V_\mathrm{Th} = V_\mathrm{in}R_2/(R_1 + R_2) = \qty{4.5}{V}$. Một dây dẫn nối qua đầu ra mang toàn bộ dòng điện của $R_1$, nên $I_\mathrm{sc} = V_\mathrm{in}/R_1 = \qty{0.90}{mA}$, và $R_\mathrm{Th} = V_\mathrm{Th}/I_\mathrm{sc} = \qty{5.0}{kΩ}$. Cách thứ hai: thay nguồn bằng dây dẫn. Nhìn từ đầu ra, $R_1$ và $R_2$ khi đó mắc song song, và $R_1R_2/(R_1 + R_2) = \qty{5.0}{kΩ}$. Với tải, mạch tương đương là một mạch chia điện áp gồm $R_\mathrm{Th}$ và $R_\mathrm{L}$, và điện áp ra là $V_\mathrm{Th}R_\mathrm{L}/(R_\mathrm{Th} + R_\mathrm{L}) = \qty{3.0}{V}$.

*Kiểm tra.* Đây là $\qty{3.0}{V}$ mà E1 tìm được bằng cách mắc song song $R_2$ với tải. Mạch tương đương cũng cho biết ngay rằng điện áp ra chỉ nằm trong khoảng 1 % quanh $\qty{4.5}{V}$ khi tải lớn hơn $99R_\mathrm{Th}$, khoảng $\qty{500}{kΩ}$, như @fig:cur-divider đã cho thấy.
:::

Mạch tương đương cho cùng hiệu điện thế và dòng điện ở đầu ra, nhưng không cho cùng công suất bên trong. Khi không có tải, mạch chia điện áp thật lấy $\qty{0.45}{mA}$ từ pin và biến $\qty{4}{mW}$ thành nhiệt; mạch tương đương của nó khi không có tải hoàn toàn không có dòng điện. Định lí Thévenin nói về hai cực, không nói về bên trong.

## Một đồng hồ trên một mạch chia điện áp lớn

Mọi vôn kế đều là một tải. Ở @ex:cur-voltmeter-load, E1 thấy rằng một đồng hồ $\qty{10}{MΩ}$ đo một nửa của một mạch chia điện áp gồm hai điện trở $\qty{1.0}{MΩ}$ đọc thấp đi 5 %. Với mạch tương đương, sai số có một dạng đơn giản.

::: example ex:ckt-meter-divider (Một đồng hồ tốt trên một mạch chia điện áp có điện trở lớn)
*Bài toán.* Hai điện trở, $R_1 = \qty{1.0}{MΩ}$ và $R_2 = \qty{1.0}{MΩ}$, mắc nối tiếp trên $V_\mathrm{s} = \qty{10.0}{V}$. Một vôn kế có $R_\mathrm{in} = \qty{10}{MΩ}$ đo hiệu điện thế giữa hai đầu $R_2$. Nó chỉ bao nhiêu, và thấp đi theo tỉ lệ nào?

*Lời giải.* Nhìn từ đồng hồ, mạch chia điện áp có $V_\mathrm{Th} = V_\mathrm{s}R_2/(R_1 + R_2) = \qty{5.00}{V}$ và $R_\mathrm{Th} = R_1R_2/(R_1 + R_2) = \qty{0.50}{MΩ}$. Đồng hồ và $R_\mathrm{Th}$ tạo thành một mạch chia điện áp, và đồng hồ chỉ $V_\mathrm{Th}R_\mathrm{in}/(R_\mathrm{Th} + R_\mathrm{in}) = \qty{4.76}{V}$. Nó thấp đi theo tỉ lệ $R_\mathrm{Th}/(R_\mathrm{Th} + R_\mathrm{in}) = 0{,}048$, khoảng 5 %.

*Kiểm tra.* Đây là số chỉ của E1. Với một đồng hồ lớn hơn nhiều so với $R_\mathrm{Th}$, tỉ lệ gần bằng $R_\mathrm{Th}/R_\mathrm{in}$, ở đây là $0{,}05$: sai số chỉ phụ thuộc vào tỉ số của hai điện trở.
:::

Vậy một số chỉ đáng tin khi điện trở vào của đồng hồ lớn so với điện trở Thévenin của thứ nó đo. Một đồng hồ vạn năng $\qty{10}{MΩ}$ là một đồng hồ hoàn hảo cho một cục pin, và là một đồng hồ kém cho một mạch chia điện áp cỡ megaôm. Một mục sau của chương này quay lại với đồng hồ đo và các giới hạn của nó.

## Chiếc hộp của phần dự đoán

Bây giờ là chiếc hộp ở @fig:ckt-predict. Bên trong nó tuyến tính, gồm pin và điện trở, nên nó có một mạch tương đương Thévenin, và hai số chỉ của nó xác định mạch đó (@fig:ckt-two-loads).

::: figure fig:ckt-two-loads {fig=e2-01-two-loads width=1 interactive=ckt-thevenin-box}
Chiếc hộp ở @fig:ckt-predict trên đồ thị $V$ theo $I$. Hai số chỉ, $\qty{6.0}{V}$ khi để hở và $\qty{4.0}{V}$ với $\qty{1.0}{kΩ}$, xác định đường $V = V_\mathrm{Th} - R_\mathrm{Th}I$ của hộp. Các đường mảnh qua gốc là các tải $\qty{1.0}{kΩ}$ và $\qty{2.0}{kΩ}$. Tải thứ hai cắt đường của hộp ở $\qty{4.8}{V}$. Trên trang web, bạn có thể chỉnh tải và đọc dòng điện, hiệu điện thế và công suất trên nó.
:::

::: example ex:ckt-box (Chiếc hộp của phần dự đoán)
*Bài toán.* Một chiếc hộp chỉ $V_\mathrm{oc} = \qty{6.0}{V}$ khi để hở, và $V_1 = \qty{4.0}{V}$ với tải $R_1 = \qty{1.0}{kΩ}$. (a) Tìm mạch tương đương Thévenin của nó. (b) Tìm hiệu điện thế của nó với $R_2 = \qty{2.0}{kΩ}$. (c) Tìm công suất lớn nhất mà nó có thể cấp cho một điện trở bất kì.

*Lời giải.* (a) $V_\mathrm{Th}$ là điện áp hở mạch, $\qty{6.0}{V}$. Với tải thứ nhất, dòng điện là $I_1 = V_1/R_1 = \qty{4.0}{mA}$, và @eq:ckt-thevenin cho $R_\mathrm{Th} = (V_\mathrm{oc} - V_1)/I_1 = \qty{0.50}{kΩ}$.

(b) Mạch tương đương và tải tạo thành một mạch chia điện áp: $V_2 = V_\mathrm{oc}R_2/(R_\mathrm{Th} + R_2) = \qty{4.8}{V}$ (@fig:ckt-two-loads).

(c) Theo tiểu mục sau, công suất lớn nhất được cấp cho một tải bằng $R_\mathrm{Th}$, và nó là $P_\mathrm{max} = V_\mathrm{oc}^2/(4R_\mathrm{Th}) = \qty{18}{mW}$.

*Kiểm tra.* Nhân đôi tải không nhân đôi hiệu điện thế, và cũng không đưa nó lên nửa đường tới $\qty{6.0}{V}$. Độ giảm thế trên $R_\mathrm{Th}$ đi từ $\qty{2.0}{V}$ xuống $\qty{1.2}{V}$, vì dòng điện giảm từ $\qty{4.0}{mA}$ xuống $\qty{2.4}{mA}$.
:::

Nếu bạn đoán $\qty{5.0}{V}$, ở nửa đường, hay $\qty{8.0}{V}$, điện trở gấp đôi nên hiệu điện thế gấp đôi, thì đường ở @fig:ckt-two-loads cho thấy mỗi dự đoán đã giả định điều gì. Dự đoán thứ nhất coi hiệu điện thế là tuyến tính theo điện trở tải, và dự đoán thứ hai coi hộp là một nguồn dòng. Không dự đoán nào là một mô hình của một hộp chứa pin và điện trở.

## Công suất cấp cho tải

E1 đã tìm tải lấy nhiều công suất nhất từ một cục pin, ở @eq:cur-max-power. Với định lí Thévenin, kết quả đó đúng với mọi mạng tuyến tính. Tải $R_\mathrm{L}$ lấy dòng điện $V_\mathrm{Th}/(R_\mathrm{Th} + R_\mathrm{L})$, nên công suất của nó là
$$ P = \frac{V_\mathrm{Th}^2 R_\mathrm{L}}{(R_\mathrm{Th} + R_\mathrm{L})^2} . $$ {#eq:ckt-load-power}
Nó bằng không khi $R_\mathrm{L} = 0$ và khi $R_\mathrm{L} \to \infty$, và các bước của E1 cho thấy nó lớn nhất khi $R_\mathrm{L} = R_\mathrm{Th}$, lúc đó nó bằng $V_\mathrm{Th}^2/(4R_\mathrm{Th})$ (@fig:ckt-power). Ở tải đó, hiệu điện thế bằng một nửa $V_\mathrm{Th}$, và trong mạch tương đương, công suất làm nóng $R_\mathrm{Th}$ bằng công suất tới được tải.

::: figure fig:ckt-power {fig=e2-01-power width=1}
Công suất mà chiếc hộp ở @fig:ckt-predict cấp cho một tải $R_\mathrm{L}$, theo $R_\mathrm{L}$ trên thang logarit (nét liền). Nó lớn nhất, $\qty{18}{mW}$, khi $R_\mathrm{L} = R_\mathrm{Th} = \qty{0.5}{kΩ}$. Đường nét đứt là phần công suất của mạch tương đương tới được tải, $R_\mathrm{L}/(R_\mathrm{Th} + R_\mathrm{L})$, đọc trên thang bên phải: nó bằng một nửa ở đỉnh.
:::

Vậy công suất lớn nhất và cách dùng năng lượng tốt nhất không phải là một. Một nhà máy điện và một cục pin điện thoại được làm sao cho tải lớn hơn nhiều so với điện trở của nguồn, và ít năng lượng bị mất bên trong. Sự phối hợp $R_\mathrm{L} = R_\mathrm{Th}$ dành cho những tín hiệu yếu đến mức từng chút công suất đều quý, như tín hiệu của một ăng-ten ở Chương 12.

## Cầu nhìn từ đồng hồ của nó

Cầu ở @ex:ckt-bridge cần hai phương trình nút để tìm số chỉ của một đồng hồ $\qty{10}{kΩ}$. Mạch tương đương của nó làm việc đó bằng một mạch chia điện áp.

::: example ex:ckt-bridge-thevenin (Cầu qua mạch tương đương Thévenin của nó)
*Bài toán.* Với cầu ở @ex:ckt-bridge, có $R_1 = \qty{1.000}{kΩ}$, $R_2 = \qty{1.000}{kΩ}$, $R_3 = \qty{1.000}{kΩ}$, $R_4 = \qty{1.010}{kΩ}$ và điện áp ra khi để hở $V_\mathrm{Th} = \qty{22.39}{mV}$, tìm mạch tương đương Thévenin giữa $a$ và $b$, và số chỉ của các đồng hồ có $R_\mathrm{in} = \qty{10}{kΩ}$ và $R_\mathrm{in}' = \qty{10}{MΩ}$.

*Lời giải.* Thay nguồn bằng dây dẫn. Đỉnh và đáy của cầu khi đó là một nút. Nhìn từ $a$, $R_1$ và $R_2$ mắc song song; nhìn từ $b$, $R_3$ và $R_4$ mắc song song; và đồng hồ thấy hai cặp mắc nối tiếp:
$$ R_\mathrm{Th} = \frac{R_1R_2}{R_1 + R_2} + \frac{R_3R_4}{R_3 + R_4} = \qty{1002.5}{Ω} . $$
Đồng hồ $\qty{10}{kΩ}$ chỉ $V_\mathrm{Th}R_\mathrm{in}/(R_\mathrm{Th} + R_\mathrm{in}) = \qty{20.35}{mV}$, và đồng hồ $\qty{10}{MΩ}$ chỉ $V_\mathrm{Th}R_\mathrm{in}'/(R_\mathrm{Th} + R_\mathrm{in}') = \qty{22.39}{mV}$.

*Kiểm tra.* Số chỉ thứ nhất là kết quả của hai phương trình nút ở @ex:ckt-bridge. Một đồng hồ vạn năng $\qty{10}{MΩ}$ chỉ làm tải cầu đi 0,01 %, nên với nó, điện áp ra khi để hở chính là số chỉ.
:::

Phương pháp nút tìm mọi thứ trong một mạng; mạch tương đương Thévenin tìm cái mà một tải thấy, và nó cho biết ngay đáp số thay đổi thế nào khi tải thay đổi. Điện tử học dùng cả hai, và phần còn lại của tập sách này luôn đi qua lại giữa chúng: đầu ra của mỗi tầng là một mạch tương đương Thévenin, và đầu vào của tầng sau là tải của nó.

::: check chk:ckt-thevenin
1. Một mạng chỉ $\qty{12.0}{V}$ khi để hở, và $\qty{30}{mA}$ chạy trong một dây dẫn nối qua hai cực của nó. Tìm $V_\mathrm{Th}$ và $R_\mathrm{Th}$, và hiệu điện thế của nó trên một tải $\qty{200}{Ω}$.
2. Một mạch chia điện áp có $\qty{2.0}{kΩ}$ ở trên và $\qty{1.0}{kΩ}$ ở dưới, mắc trên $\qty{9.0}{V}$. Tìm mạch tương đương Thévenin của nó ở đầu ra.
3. Vì sao tìm $R_\mathrm{Th}$ của một cục pin 9 V bằng cách nối một dây dẫn qua nó là một ý tồi?
4. Tải nào lấy nhiều công suất nhất từ mạch chia điện áp ở câu 2, và công suất đó bằng bao nhiêu?
:::
