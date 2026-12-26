---
title: Điện thế nút
source: content/E2-electronics/01-circuits-as-models/02-ckt-node-voltages.md
source_hash: "1689dbb9"
translator: agent
reviewed_by: ""
---

E1 giải các mạng điện bằng [[junction-rule|quy tắc nút]] và [[loop-rule|quy tắc vòng]] của Kirchhoff (@eq:cur-junction, @eq:cur-loop-rule). Với một mạng có hai vòng thì cách đó nhanh. Với các mạng của điện tử học, có mười hay một trăm linh kiện, nó chậm, và dễ bỏ sót một vòng hay viết một vòng hai lần. Mục này nêu phương pháp mà các chương trình mô phỏng mạch dùng, và một người cũng có thể dùng bằng tay cho vài nút. Nó cần một phương trình cho mỗi nút, và không cần gì khác.

## Nút gốc

Một *nút* là chỗ các cực của hai hay nhiều linh kiện được nối với nhau, cùng với mọi dây nối chúng. Dọc theo một dây dẫn không có hiệu điện thế, nên cả dây ở cùng một điện thế, và một nút có một điện thế. Hãy chọn một nút và gọi điện thế của nó là không. Đó là **nút gốc**. Mỗi nút khác khi đó có một *điện thế nút*, là điện thế của nó so với nút gốc. Sơ đồ đánh dấu nút gốc bằng kí hiệu nối đất ở @fig:ckt-nodes, ba vạch ngắn. Cái tên lấy từ dây nối đất trong nhà, nhưng trong tập sách này kí hiệu nối đất chỉ có nghĩa là "nút mà ta gọi là không". Một mạch chạy bằng pin hoàn toàn không nối với đất.

Khi đã chọn nút gốc, hiệu điện thế giữa hai đầu một linh kiện bất kì là hiệu của các điện thế nút ở hai đầu nó. Một mạng có $n$ nút thì có $n - 1$ điện thế nút cần tìm. Khi một nguồn áp lí tưởng nối một nút với nút gốc, điện thế của nút đó biết ngay, và còn ít hơn một ẩn. Thường nhất, nút gốc là cực âm của nguồn chính.

## Điện dẫn

Các phương trình nút cộng các dòng điện, nên viết định luật Ohm với dòng điện ở vế trái thì tiện hơn. **Điện dẫn** của một điện trở là nghịch đảo của điện trở của nó,
$$ G = \frac{1}{R} , \qquad I = GV . $$ {#eq:ckt-conductance}
Đơn vị của nó là simen, $\qty{1}{S} = \qty{1}{A/V}$, nghịch đảo của ôm. Một điện trở $\qty{1}{kΩ}$ có điện dẫn $\qty{1}{mS}$: một vôn giữa hai đầu nó đẩy qua một miliampe. Các điện trở mắc song song có cùng hiệu điện thế, và các dòng điện của chúng cộng lại, nên các điện dẫn của chúng cộng lại, như các điện trở mắc nối tiếp (@eq:cur-parallel). Trong điện tử học, một bộ đơn vị tốt cho việc tính tay là vôn, kilôôm, miliampe và milisimen. Chúng khớp với nhau mà không cần luỹ thừa của mười.

## Mỗi nút một phương trình

**Phương pháp điện thế nút** tìm mọi điện thế nút của một mạng gồm điện trở và nguồn theo ba bước.

1. Chọn nút gốc, và đặt tên các điện thế nút chưa biết là $V_1$, $V_2$, v.v.
2. Với mỗi nút có điện thế chưa biết, viết quy tắc nút: các dòng điện rời nút qua mọi linh kiện của nó có tổng bằng không. Dòng điện rời nút $j$ qua một điện trở $R$ tới nút $k$ là $(V_j - V_k)/R$, tức là $G(V_j - V_k)$; dòng điện tới nút gốc là $V_j/R$. Một nguồn dòng đẩy dòng điện $I_\mathrm{s}$ vào nút được tính là $-I_\mathrm{s}$ ở phía các dòng điện rời nút.
3. Giải các phương trình, mỗi phương trình cho một ẩn.

Sau đó mọi dòng điện suy ra từ định luật Ohm. Quy tắc ở bước 2 không quan tâm dòng điện thật sự chạy theo chiều nào. Nếu nó chạy vào nút, số hạng của nó âm, và tổng vẫn bằng không. E1 đã dùng phương pháp này một lần, như một lối tắt qua @ex:cur-two-loop. Ở đây nó xuất hiện lại, như một phương pháp.

::: figure fig:ckt-nodes {fig=e2-01-nodes width=1}
Mạng điện của E1, @fig:cur-two-loop, với nút $b$ làm nút gốc (kí hiệu nối đất). Ẩn duy nhất là điện thế nút $V$ của nút $a$. Các điện thế nút được ghi cạnh các nút, và các mũi tên chỉ ba dòng điện mà phương trình nút tìm ra: $\qty{2.0}{A}$ đi vào từ bên trái, $\qty{1.33}{A}$ đi xuống qua tải và $\qty{0.67}{A}$ đi ra bên phải, vào nguồn $\qty{6.0}{V}$.
:::

::: example ex:ckt-two-loop-node (Mạng điện của E1 bằng một phương trình nút)
*Bài toán.* Ở @fig:ckt-nodes, một nguồn $\qty{12}{V}$ với $\qty{2.0}{Ω}$ và một nguồn $\qty{6.0}{V}$ với $\qty{3.0}{Ω}$ cấp điện cho một tải $\qty{6.0}{Ω}$. Tìm hiệu điện thế của tải và ba dòng điện.

*Lời giải.* Lấy nút $b$ làm nút gốc. Nhánh trái có điện thế nút $\qty{12}{V}$ ở đỉnh nguồn của nó, và nhánh phải có $\qty{6.0}{V}$. Nút $a$, với điện thế $V$, là ẩn duy nhất. Các dòng điện rời nút qua ba nhánh có tổng bằng không:
$$ \frac{V - \qty{12}{V}}{\qty{2.0}{Ω}} + \frac{V}{\qty{6.0}{Ω}} + \frac{V - \qty{6.0}{V}}{\qty{3.0}{Ω}} = 0 . $$
Nhân với $\qty{6.0}{Ω}$: $3V - \qty{36}{V} + V + 2V - \qty{12}{V} = 0$. Vậy $6V$ bằng $\qty{48}{V}$, và $V = \qty{8.0}{V}$. Dòng điện vào từ bên trái là $(\qty{12}{V} - V)/\qty{2.0}{Ω} = \qty{2.0}{A}$, dòng điện xuống qua tải là $V/\qty{6.0}{Ω} = \qty{1.33}{A}$, và dòng điện ra bên phải là $(V - \qty{6.0}{V})/\qty{3.0}{Ω} = \qty{0.67}{A}$.

*Kiểm tra.* Đáp số trùng với đáp số của E1, vốn cần ba dòng điện chưa biết và ba phương trình. Các dòng điện vào và ra ở nút $a$ cân bằng: $2{,}0 = 1{,}33 + 0{,}67$.
:::

## Ma trận của một mạng

Khi có nhiều hơn một nút chưa biết, các phương trình tạo thành một hệ tuyến tính. Mỗi phương trình có các điện thế nút ở vế trái và các nguồn ở vế phải, và cả hệ là
$$ \mathsf{G}\,\mathbf{V} = \mathbf{I} , $$
trong đó $\mathbf{V}$ là danh sách các điện thế nút chưa biết, $\mathbf{I}$ là danh sách các dòng điện mà các nguồn đẩy vào các nút, và $\mathsf{G}$ là *ma trận điện dẫn*. Có thể viết $\mathsf{G}$ bằng mắt, không cần đại số:

- phần tử $G_{jj}$ trên đường chéo là tổng điện dẫn của mọi điện trở nối với nút $j$;
- phần tử $G_{jk}$ ngoài đường chéo là điện dẫn của điện trở nằm giữa hai nút $j$ và $k$, lấy dấu âm, hoặc bằng không nếu không có điện trở nào;
- phần tử $I_j$ là dòng điện mà các nguồn đẩy vào nút $j$: $I_\mathrm{s}$ với một nguồn dòng, và $V_\mathrm{s}/R$ với một nguồn áp $V_\mathrm{s}$ nối với nút qua một điện trở $R$.

Vậy $\mathsf{G}$ đối xứng, vì điện trở giữa $j$ và $k$ cũng là điện trở giữa $k$ và $j$. Nếu mỗi nút được nối với nút gốc qua một đường nào đó gồm các điện trở, hệ có đúng một nghiệm: đó là kết quả của Kirchhoff mà E1 đã nêu ở @rem:cur-unique. Một chương trình mô phỏng như SPICE viết ma trận này cho một mạng hàng nghìn nút và giải nó trong chốc lát. Bằng tay, hai hay ba nút là giới hạn, như ba nút của mạch hình thang ở @fig:ckt-ladder.

::: figure fig:ckt-ladder {fig=e2-01-ladder width=1}
Một thang điện trở gồm các điện trở $\qty{1}{kΩ}$ và $\qty{2}{kΩ}$ được cấp bởi $\qty{8.0}{V}$, với ba nút chưa biết, và ma trận điện dẫn của nó tính bằng milisimen. Mỗi điện thế nút bằng một nửa điện thế nút trước nó: $\qty{4.0}{V}$, $\qty{2.0}{V}$ và $\qty{1.0}{V}$.
:::

::: example ex:ckt-ladder (Một thang ba nút)
*Bài toán.* Ở @fig:ckt-ladder, một nguồn $\qty{8.0}{V}$ cấp điện cho nút 1 qua $\qty{1}{kΩ}$. Mỗi nút có $\qty{2}{kΩ}$ nối tới nút gốc, nút 1 với nút 2 và nút 2 với nút 3 được nối bằng $\qty{1}{kΩ}$, và nút 3 có thêm một điện trở $\qty{2}{kΩ}$ thứ hai nối tới nút gốc. Viết ma trận điện dẫn và tìm các điện thế nút.

*Lời giải.* Tính bằng vôn, kilôôm, miliampe và milisimen. Nút 1 có $\qty{1}{mS}$ tới nguồn, $\qty{0.5}{mS}$ tới nút gốc và $\qty{1}{mS}$ tới nút 2, nên $G_{11}$ bằng $\qty{2.5}{mS}$. Nút 2 có ba điện dẫn như thế, và nút 3 có $\qty{1}{mS}$ tới nút 2 và hai điện dẫn $\qty{0.5}{mS}$ tới nút gốc, nên bằng $\qty{2}{mS}$. Nguồn đẩy $\qty{8.0}{V} \times \qty{1}{mS} = \qty{8.0}{mA}$ vào nút 1. Hệ phương trình là
$$ \begin{pmatrix} 2.5 & -1 & 0 \\ -1 & 2.5 & -1 \\ 0 & -1 & 2 \end{pmatrix} \begin{pmatrix} V_1 \\ V_2 \\ V_3 \end{pmatrix} = \begin{pmatrix} 8 \\ 0 \\ 0 \end{pmatrix} . $$
Nhân mỗi hàng với $\qty{1}{kΩ}$, để nó tính bằng vôn. Hàng cuối là $-V_2 + 2V_3 = 0$, nên $V_2 = 2V_3$. Hàng thứ hai là $-V_1 + 2{,}5V_2 - V_3 = 0$, trở thành $-V_1 + 4V_3 = 0$, nên $V_1 = 4V_3$. Hàng đầu là $2{,}5V_1 - V_2 - \qty{8}{V} = 0$, trở thành $8V_3 - \qty{8}{V} = 0$. Vậy $V_3 = \qty{1.0}{V}$, $V_2 = \qty{2.0}{V}$ và $V_1 = \qty{4.0}{V}$.

*Kiểm tra.* Thay các số này vào từng hàng: $2{,}5 \times 4 - 2 = 8$, $-4 + 5 - 1 = 0$, $-2 + 2 = 0$. Và một cách nhanh hơn: nhìn từ nút 3 sang phải, mạng là $\qty{1}{kΩ}$, từ nút 2 cũng vậy, và từ nút 1 cũng vậy, nên mỗi bước là một mạch chia điện áp gồm hai nửa bằng nhau.
:::

Việc chia đôi ở mỗi bước không phải là một sự trùng hợp của các con số. Một thang gồm $R$ và $2R$ chia đôi ở mỗi nút, dù thang dài bao nhiêu. Chương 9 dùng nó để biến một số nhị phân thành một hiệu điện thế.

## Mạch tuyến tính và sự chồng chất

Mỗi phương trình nút là một tổng các số hạng, mỗi số hạng là một điện dẫn nhân với một điện thế nút hoặc một nguồn. Không có gì bị bình phương, và không điện thế nút nào nhân với điện thế nút khác. Một mạch có các phương trình thuộc loại này là một **mạch tuyến tính**: mọi linh kiện của nó là điện trở, nguồn lí tưởng và, ở Chương 2, tụ điện và cuộn cảm. Khi đó các điện thế nút của nó tuyến tính theo các nguồn của nó. Nhân đôi mọi nguồn thì mọi hiệu điện thế và dòng điện đều nhân đôi. Và mỗi điện thế nút là một tổng các phần, mỗi phần ứng với một nguồn, như thể nguồn đó đứng một mình. Đó là [[superposition-principle|nguyên lí chồng chất]] của E1, @sec:chg-superposition, nay áp dụng cho mạch điện.

Để dùng nó, hãy giữ một nguồn và đặt mọi nguồn khác bằng không. Một nguồn áp đặt bằng không giữ không vôn giữa hai đầu nó dù dòng điện bằng bao nhiêu: nó trở thành một dây dẫn. Một nguồn dòng đặt bằng không giữ dòng điện bằng không: nó trở thành một mạch hở. Giải từng mạch đơn giản hơn, và cộng các đáp số lại (@fig:ckt-superposition).

::: figure fig:ckt-superposition {fig=e2-01-superposition width=1}
Sự chồng chất trong mạng điện ở @fig:ckt-nodes. (a) Nguồn $\qty{12}{V}$ đứng một mình, nguồn kia được thay bằng dây dẫn: nút $a$ ở $\qty{6.0}{V}$. (b) Nguồn $\qty{6.0}{V}$ đứng một mình: nút $a$ ở $\qty{2.0}{V}$. Với cả hai nguồn, nút $a$ ở giá trị tổng, $\qty{8.0}{V}$.
:::

Ở @fig:ckt-superposition a, nguồn $\qty{12}{V}$ thấy $\qty{2.0}{Ω}$ nối tiếp với $\qty{3.0}{Ω}$ và $\qty{6.0}{Ω}$ mắc song song, tức là $\qty{2.0}{Ω}$, nên nút $a$ nhận một nửa của $\qty{12}{V}$. Ở @fig:ckt-superposition b, nguồn $\qty{6.0}{V}$ thấy $\qty{3.0}{Ω}$ nối tiếp với $\qty{1.5}{Ω}$, và nút $a$ nhận một phần ba của $\qty{6.0}{V}$. Tổng, $\qty{6.0}{V} + \qty{2.0}{V} = \qty{8.0}{V}$, là đáp số của @ex:ckt-two-loop-node. Bóng đèn ở @sec:ckt-parts-as-models không tuyến tính, và sự chồng chất không đúng với nó: một nửa hiệu điện thế giữa hai đầu bóng đèn không cho một nửa dòng điện.

## Cầu Wheatstone

Nhiều cảm biến là những điện trở có điện trở thay đổi một chút theo đại lượng mà chúng cảm nhận. Một tấm điện trở biến dạng dán lên một thanh dầm thay đổi điện trở một phần nhỏ của một phần trăm khi thanh bị uốn; một nhiệt kế bạch kim thay đổi 0,39 % cho mỗi kelvin. Để đo một thay đổi như thế, có thể đặt cảm biến vào một mạch chia điện áp và đọc điện áp của nó. Nhưng một thay đổi 1 % ở một nhánh của một mạch chia điện áp $\qty{9.0}{V}$ chỉ dời điện áp ra của nó từ $\qty{4.500}{V}$ tới $\qty{4.522}{V}$: phải đọc bốn chữ số, và một sự trôi 1 % của pin che mất thay đổi đó.

**Cầu Wheatstone** giải quyết việc này bằng hai mạch chia điện áp mắc trên cùng một nguồn và một đồng hồ đo nối giữa hai đầu ra của chúng (@fig:ckt-bridge). Đồng hồ đọc hiệu
$$ V_\mathrm{out} = V_\mathrm{b} - V_\mathrm{a} = V_\mathrm{s}\left(\frac{R_4}{R_3 + R_4} - \frac{R_2}{R_1 + R_2}\right) . $$ {#eq:ckt-bridge}
Khi $R_1/R_2 = R_3/R_4$, hai đầu ra bằng nhau, và đồng hồ chỉ không. Khi đó cầu *cân bằng*, và sự cân bằng hoàn toàn không phụ thuộc vào điện áp của nguồn. Gần trạng thái cân bằng, điện áp ra nhỏ, nên đồng hồ có thể dùng thang đo nhạy nhất của nó, và nó chỉ đọc phần thay đổi. Với bốn nhánh bằng nhau và một thay đổi theo tỉ lệ $\delta$ ở $R_4$, điện áp ra gần bằng $V_\mathrm{s}\delta/4$.

::: figure fig:ckt-bridge {fig=e2-01-bridge width=1}
(a) Một cầu Wheatstone: các mạch chia điện áp $R_1, R_2$ và $R_3, R_4$ mắc trên nguồn $V_\mathrm{s}$, với đồng hồ đo nối giữa hai đầu ra $a$ và $b$ của chúng. (b) Điện áp ra theo thay đổi của $R_4$ tính bằng phần trăm, với $V_\mathrm{s} = \qty{9.0}{V}$ và ba nhánh $\qty{1.000}{kΩ}$ (nét liền), và đường thẳng $V_\mathrm{s}\delta/4$ (nét đứt). Một thay đổi 1 % cho $\qty{22.4}{mV}$.
:::

::: example ex:ckt-bridge (Một cầu và một đồng hồ có lấy dòng điện)
*Bài toán.* Một cầu có $V_\mathrm{s} = \qty{9.0}{V}$, $R_1 = \qty{1.000}{kΩ}$, $R_2 = \qty{1.000}{kΩ}$, $R_3 = \qty{1.000}{kΩ}$, và một cảm biến $R_4 = \qty{1.010}{kΩ}$. (a) Tìm điện áp ra mà một đồng hồ không lấy dòng điện đọc được. (b) Một đồng hồ kim ở thang đo thấp nhất có $R_\mathrm{in} = \qty{10}{kΩ}$. Tìm số chỉ của nó.

*Lời giải.* (a) Khi không có dòng điện qua đồng hồ, mỗi bên là một mạch chia điện áp: $V_\mathrm{a} = V_\mathrm{s}R_2/(R_1 + R_2) = \qty{4.500}{V}$ và $V_\mathrm{b} = V_\mathrm{s}R_4/(R_3 + R_4) = \qty{4.522}{V}$. Điện áp ra là $V_\mathrm{b} - V_\mathrm{a} = \qty{22.4}{mV}$.

(b) Đồng hồ nối $a$ với $b$ qua $\qty{10}{kΩ}$, nên hai mạch chia điện áp không còn tách rời. Gọi các điện thế nút lúc này là $V_\mathrm{a}'$ và $V_\mathrm{b}'$. Quy tắc nút ở mỗi nút cho
$$ \frac{V_\mathrm{a}' - V_\mathrm{s}}{R_1} + \frac{V_\mathrm{a}'}{R_2} + \frac{V_\mathrm{a}' - V_\mathrm{b}'}{R_\mathrm{in}} = 0 , \qquad \frac{V_\mathrm{b}' - V_\mathrm{s}}{R_3} + \frac{V_\mathrm{b}'}{R_4} + \frac{V_\mathrm{b}' - V_\mathrm{a}'}{R_\mathrm{in}} = 0 . $$
Nhân mỗi phương trình với $\qty{1}{kΩ}$: $2{,}1\,V_\mathrm{a}' - 0{,}1\,V_\mathrm{b}' - \qty{9}{V} = 0$ và $-0{,}1\,V_\mathrm{a}' + 2{,}0901\,V_\mathrm{b}' - \qty{9}{V} = 0$, là các hàng của ma trận điện dẫn tính bằng milisimen. Chúng cho $V_\mathrm{a}' = \qty{4.50102}{V}$ và $V_\mathrm{b}' = \qty{4.52137}{V}$, và đồng hồ đọc $V_\mathrm{b}' - V_\mathrm{a}' = \qty{20.35}{mV}$.

*Kiểm tra.* Đồng hồ đọc thấp đi khoảng 9 %, vì nó lấy một dòng điện từ cầu. @sec:ckt-thevenin tìm ra cùng con số này với ít công sức hơn.
:::

::: check chk:ckt-nodes
1. Một điện trở $\qty{470}{Ω}$ mắc song song với một điện trở $\qty{2.2}{kΩ}$. Tìm điện dẫn của mỗi điện trở và của cả cặp, và điện trở của cả cặp.
2. Một nút nối ba điện trở: $\qty{1}{kΩ}$ tới một nút ở $\qty{5.0}{V}$, $\qty{2}{kΩ}$ tới một nút ở $\qty{2.0}{V}$, và $\qty{2}{kΩ}$ tới nút gốc. Viết phương trình nút của nó và tìm điện thế của nó.
3. Viết ma trận điện dẫn của cầu ở @ex:ckt-bridge có đồng hồ, tính bằng milisimen. Nó có đối xứng không?
4. Trong một cầu có bốn nhánh $\qty{350}{Ω}$ trên $\qty{5.0}{V}$, một tấm điện trở biến dạng thay đổi 0,10 %. Một đồng hồ không lấy dòng điện đọc được khoảng bao nhiêu?
:::
