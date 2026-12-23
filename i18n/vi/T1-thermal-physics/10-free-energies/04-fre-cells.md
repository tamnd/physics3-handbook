---
title: "Pin và phản ứng"
source: content/T1-thermal-physics/10-free-energies/04-fre-cells.md
source_hash: "644123b6"
translator: agent
reviewed_by: ""
---

Tiệm tạp hoá bán pin kiềm bốn cỡ. Viên to nhất cầm nặng tay, viên nhỏ nhất nhẹ chẳng hơn nắp bút. Vậy mà trên vỏ viên nào cũng in cùng một con số, \qty{1.5}{V}. Viên to thắp đèn được cả tuần, viên nhỏ chỉ được một buổi tối, nhưng viên to không hề đẩy mạnh hơn. Vì sao nhiều kẽm hay ít kẽm lại không quan trọng, và ai đã định ra con số 1,5 mà không phải là 15?

## Hai nửa và một sợi dây

Hãy trộn hạt kẽm với hạt mangan đioxit trong một cái cốc đậy kín. Electron nhảy thẳng từ hạt này sang hạt kia, và ta chỉ nhận được nhiệt. Viên pin thì giữ cho hai chất cách nhau (@fig:fre-halves). Ở cực âm, mỗi nguyên tử kẽm nhả ra hai electron. Ở cực dương, mangan đioxit cần electron. Ở giữa là một lớp giấy ướt mỏng, cho ion đi qua mà chặn electron lại. Thế là electron phải đi đường vòng, ra ngoài, qua dây dẫn và bóng đèn. Cắt dây thì phản ứng dừng.

::: figure fig:fre-halves {fig=t1-10-halves width=0.8}
Viên pin giữ hai nửa của phản ứng cách xa nhau. Electron đi qua dây dẫn và sinh công ở bóng đèn. Bên trong, các ion mang điện tích qua lớp giấy ướt và khép kín mạch.
:::

Trên đường đi, electron sinh bao nhiêu công? Điện tích $q$ đi qua điện áp $\mathcal{E}$ thì sinh công $q\mathcal{E}$. Một mol electron có điện tích
$$ F_\mathrm{c} = N_\mathrm{A}e = \qty{96485}{C/mol} . $$ {#eq:fre-faraday}
Đó là hằng số Faraday. Ở đây ta viết nó kèm một chỉ số, vì chữ $F$ đã có chủ. Nếu một mol phản ứng đưa $z$ mol electron đi hết vòng thì công điện là $zF_\mathrm{c}\mathcal{E}$.

Công này là công có ích, sinh ra ở nhiệt độ và áp suất của căn phòng. Theo @eq:fre-work-g, nó lớn nhất là $-\Delta G$. Viên pin đạt tới giới hạn ấy khi không có entropy nào sinh ra, tức là khi dòng điện gần như bằng không. Vậy điện áp của viên pin lúc nghỉ do phản ứng của nó quyết định:
$$ \Delta G = -zF_\mathrm{c}\mathcal{E} . $$ {#eq:fre-cell}
Điện áp lúc nghỉ này gọi là suất điện động của pin.

Bây giờ thì ta hiểu được tiệm tạp hoá. Gấp đôi lượng kẽm cho gấp đôi năng lượng Gibbs, nhưng cũng đẩy gấp đôi số electron đi vòng. Một vôn là một jun cho mỗi culông, và tỉ số ấy vẫn như cũ. Các chất định ra điện áp, còn kích cỡ định ra viên pin dùng được bao lâu.

::: example ex:fre-cell-voltage (Điện áp của một viên pin kiềm)
Phản ứng trong pin kiềm gần đúng là
$$ \mathrm{Zn + 2\,MnO_2 \to ZnO + Mn_2O_3} , \qquad z = 2 . $$
Bảng dưới cho entanpi, tính từ các nguyên tố, và entropy của một mol mỗi chất rắn ở \qty{298.15}{K} [@robie1995]. Tìm điện áp.

| | $\mathrm{Zn}$ | $\mathrm{MnO_2}$ | $\mathrm{ZnO}$ | $\mathrm{Mn_2O_3}$ |
| --- | --- | --- | --- | --- |
| $H$ (kJ/mol) | 0 | −520,0 | −350,5 | −959,0 |
| $S$ (J/(mol K)) | 41,63 | 52,8 | 43,2 | 113,7 |

*Ước lượng.* Vỏ pin ghi \qty{1.5}{V}.

*Giải.* Lấy các chất sau phản ứng trừ đi các chất ban đầu. Entanpi biến thiên $-350{,}5 - 959{,}0 + 2 \times 520{,}0 = \qty{-269.5}{kJ/mol}$. Entropy biến thiên $43{,}2 + 113{,}7 - 41{,}63 - 2 \times 52{,}8 = \qty{9.7}{J/(mol.K)}$, nên $T\,\Delta S = \qty{2.9}{kJ/mol}$. Khi đó $\Delta G = -269{,}5 - 2{,}9 = \qty{-272.4}{kJ/mol}$, và
$$ \mathcal{E} = \frac{\qty{272400}{J/mol}}{2 \times \qty{96485}{C/mol}} = \qty{1.41}{V} . $$

*Kiểm tra.* Jun chia cho culông là vôn. Viên pin mới cho tới \qty{1.6}{V}. Bảng số nói về thứ khoáng vật đen và cứng, còn nhà máy dùng một loại bột có tinh thể khác, sẵn nhiều năng lượng Gibbs hơn để cho đi. Một bảng năng lượng mà phòng thí nghiệm lập ra cho đá lại nói đúng con số trên vỏ pin, chỉ lệch chưa tới một phần mười.
:::

## Nhiệt của viên pin

Trong cốc đậy kín, phản ứng toả nhiệt $-\Delta H$ và không sinh công điện. Trong viên pin làm việc chậm, $-\Delta G$ đi ra theo dây dẫn. Phần còn lại là hiệu của hai lượng ấy. Từ $\Delta G = \Delta H - T\,\Delta S$ ta thấy viên pin nhận của căn phòng nhiệt lượng $T\,\Delta S$.

Với kẽm và mangan đioxit, đó là \qty{2.9}{kJ} cho mỗi mol, và nó đi *vào*. Một viên pin kiềm lí tưởng cho công nhỉnh hơn nhiệt của phản ứng một chút, phần thêm là do căn phòng góp. Đây chính là chuyện làm các nhà hoá học trước thời Helmholtz bối rối. Phần lớn phản ứng đi theo chiều ngược lại, như hai phản ứng bên phải ở @fig:fre-budget. Entropy của chúng giảm, nên một phần của $-\Delta H$ phải ra đi dưới dạng nhiệt.

::: figure fig:fre-budget {fig=t1-10-budget width=1}
Ba phản ứng có thể cho những gì, tính cho một mol ở \qty{298.15}{K}. Cột trái của mỗi cặp là nhiệt lượng toả ra trong cốc kín, $-\Delta H$. Cột phải là công điện lớn nhất, $-\Delta G$. Con số phía trên mỗi cặp là nhiệt lượng mà viên pin lí tưởng nhận từ căn phòng. Dấu trừ nghĩa là nhiệt đi ra ngoài.
:::

Thế nhưng viên pin trong đèn của bạn đâu có lạnh đi. Nó hơi ấm lên. Dòng điện thật phải chen qua lớp bột, lớp gel và lớp giấy ướt, và việc ấy sinh ra entropy. Khi đó bóng đèn nhận được ít hơn $-\Delta G$, còn công bị mất thì làm nóng viên pin từ bên trong. Ta sẽ đo nó ở mục sau.

Entropy của phản ứng còn đọc được bằng cách khác, chẳng cần hứng lấy nhiệt. Theo @eq:fre-dg, độ dốc của mỗi $G$ theo $T$ là $-S$, nên độ dốc của $\Delta G$ là $-\Delta S$. Thay $\Delta G$ bằng $-zF_\mathrm{c}\mathcal{E}$, ở áp suất không đổi ta được
$$ \frac{\mathrm{d}\mathcal{E}}{\mathrm{d}T} = \frac{\Delta S}{zF_\mathrm{c}} . $$ {#eq:fre-cell-slope}
Làm viên pin đang nghỉ ấm lên vài độ và nhìn những chữ số cuối của một vôn kế tốt. Điện áp cho biết $\Delta G$, độ dốc của nó cho biết $\Delta S$. Tổng $\Delta G + T\,\Delta S$ là nhiệt của phản ứng, tìm được mà không cần ngọn lửa nào.

## Pin nhiên liệu hay động cơ

Chiếc xe buýt dừng lại, và từ ống xả của nó nước sạch nhỏ xuống. Nó chạy bằng hiđro. Có thể đốt hiđro trong một động cơ. Cũng có thể dùng pin nhiên liệu, thứ cho electron một sợi dây để đi (@fig:fre-fuel-cell). Hiđro vào ở một bên, oxi của không khí vào ở bên kia. Màng nhựa mỏng ở giữa chỉ cho proton đi qua. Từ một kilôgam hiđro, cách nào cho nhiều công hơn?

::: figure fig:fre-fuel-cell {fig=t1-10-fuel-cell width=0.85}
Một pin nhiên liệu hiđro. Hiđro để electron của nó lại ở bản bên trái, còn proton đi qua màng. Electron đi vòng qua động cơ điện. Ở bên phải, cả hai gặp oxi và tạo thành nước.
:::

::: example ex:fre-fuel-cell (Giới hạn của pin nhiên liệu hiđro)
Phản ứng $\mathrm{H_2 + \tfrac12\,O_2 \to H_2O}$ đưa $z = 2$ electron đi vòng cho mỗi phân tử nước. Với một mol nước lỏng ở \qty{298.15}{K} và \qty{1}{bar}, $\Delta H = \qty{-285.8}{kJ/mol}$ và $\Delta S = \qty{-163.3}{J/(mol.K)}$ [@cox1989]. Tìm điện áp, và phần lớn nhất của nhiệt phản ứng có thể thành công.

*Giải.* Một mol rưỡi khí biến thành chất lỏng, nên entropy giảm, và $T\,\Delta S = 298{,}15 \times (-163{,}3) = \qty{-48.7}{kJ/mol}$. Khi đó $\Delta G = -285{,}8 + 48{,}7 = \qty{-237.1}{kJ/mol}$. Điện áp là $237\,100/(2 \times 96\,485) = \qty{1.23}{V}$, và phần thành công là
$$ \frac{\Delta G}{\Delta H} = \frac{237.1}{285.8} = 0.830 . $$

*Kiểm tra.* Cứ mỗi mol, căn phòng phải nhận \qty{48.7}{kJ} để bù cho phần entropy mà các khí đã mất. Đó là \qty{17}{\%}, và $83 + 17 = 100$.
:::

Động cơ đi con đường khác. Trước hết nó biến phản ứng thành nhiệt. Rồi nó biến nhiệt thành công, và từ một vật nóng ở $T_\mathrm{h}$ nó lấy được nhiều nhất phần $1 - T_0/T_\mathrm{h}$. Với hơi nước ở \qty{820}{K}, phần ấy là 0,64 (@fig:fre-engine). Muốn bằng pin nhiên liệu, nó cần một vật nóng ở \qty{1750}{K}, nóng hơn mức thép chịu nổi.

::: figure fig:fre-engine {fig=t1-10-engine width=0.85}
Phần lớn nhất của nhiệt phản ứng có thể thành công. Đường cong là giới hạn Carnot cho động cơ có vật nóng ở nhiệt độ $T_\mathrm{h}$, trong căn phòng ở \qty{298.15}{K}. Đường nằm ngang là giới hạn của pin nhiên liệu hiđro trong cùng căn phòng.
:::

Pin nhiên liệu có phá vỡ nguyên lí thứ hai không? Không. Giới hạn Carnot dành cho động cơ lấy *nhiệt* từ một vật nóng. Trong pin nhiên liệu chẳng có gì nóng, và năng lượng đi từ phân tử sang electron mà không dừng lại ở dạng nhiệt. Nó có giới hạn riêng, và đó là $-\Delta G$. Ngọn lửa ban đầu cũng có đúng $-\Delta G$ ấy. Nhưng cháy thì sinh ra entropy, nên nó đã bỏ phí một phần trước khi động cơ kịp bắt đầu.

Pin nhiên liệu thật cũng không đạt tới giới hạn của mình. Nếu một pin cho \qty{0.70}{V} trong lúc xe buýt leo dốc thì phần thành công là $0{,}70/1{,}48 = 0{,}47$. Ở đây \qty{1.48}{V} là điện áp mà pin sẽ có nếu toàn bộ $-\Delta H$ biến thành công.

::: check chk:fre-cells
1. Một viên pin cho \qty{2.0}{A.h} ở \qty{1.2}{V}. Đó là bao nhiêu công?
2. Hai viên pin mắc nối tiếp cho \qty{3}{V}, mắc song song cho \qty{1.5}{V}. Trong mỗi trường hợp, một electron đi hết vòng thì qua mấy phản ứng?
3. Viết phản ứng của pin nhiên liệu cho hai mol, $\mathrm{2\,H_2 + O_2 \to 2\,H_2O}$. Bây giờ $\Delta G$, $z$ và $\mathcal{E}$ là bao nhiêu?
4. Điện áp lúc nghỉ của một viên pin giảm khi nó ấm lên. Khi làm việc chậm, viên pin này toả nhiệt ra phòng hay nhận nhiệt của phòng?
5. Trong viên pin đã cạn hẳn, $\Delta G$ của phản ứng bằng bao nhiêu?
:::
