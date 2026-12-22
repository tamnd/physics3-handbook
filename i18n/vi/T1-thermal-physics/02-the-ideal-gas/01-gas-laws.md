---
title: Các định luật chất khí
source: content/T1-thermal-physics/02-the-ideal-gas/01-gas-laws.md
source_hash: "c91b0d13"
translator: agent
reviewed_by: ""
---

Lấy ngón tay bịt đầu ra của bơm xe đạp rồi ấn cán bơm xuống. Cán càng xuống sâu thì không khí đẩy ngược lại càng mạnh. Để chai nhựa đậy nắp ngoài nắng, thành chai sẽ căng lên. Chất khí chiếm đầy bình chứa nó và đẩy lên mọi thành bình. Khí đẩy mạnh đến đâu là tùy ta nén nó bao nhiêu và nó nóng đến mức nào. Ba định luật tìm ra trong khoảng từ năm 1662 đến năm 1802 cho biết con số cụ thể, và mục này gộp chúng lại thành một phương trình.

## Áp suất

Muốn nói khí đẩy mạnh đến đâu, ta cần một con số không phụ thuộc vào cỡ của thành bình. Thành lớn chịu lực lớn hơn thành nhỏ, nên ta chia lực cho diện tích. Khí đẩy lên từng phần của thành bình theo phương pháp tuyến với thành. Lực ấy tác dụng lên một diện tích nhỏ của thành, chia cho diện tích đó, là **áp suất** của chất khí:
$$ p = \frac{F}{A} . $$ {#eq:gas-pressure}
Đơn vị áp suất là pascal, tức một niutơn trên mỗi mét vuông. Đây là đơn vị nhỏ. Không khí ở mực nước biển có áp suất khoảng \qty{101}{kPa}, nghĩa là mỗi mét vuông mặt đất đỡ trọng lượng của mười tấn không khí. Khí ở trạng thái cân bằng có áp suất như nhau lên mọi thành, theo mọi hướng và tại mọi điểm, miễn là trọng lượng của khí nhỏ. Chương 1 đọc áp suất trên đồng hồ đo, nhưng lực ấy từ đâu mà có? @sec:gas-kinetic-pressure sẽ trả lời câu hỏi này.

Đồng hồ đo lốp xe lại không chỉ áp suất này. Nó chỉ áp suất dư, tức áp suất của khí trừ đi áp suất của không khí bên ngoài. Lốp xẹp vẫn chứa không khí ở áp suất của căn phòng, thế mà đồng hồ chỉ số không. Để phân biệt hai đại lượng, người ta đôi khi gọi bản thân áp suất là áp suất tuyệt đối. Trong mọi công thức của cuốn sách này, $p$ luôn là áp suất tuyệt đối.

## Định luật Boyle

Khi ta nén khí thì áp suất thay đổi ra sao? Năm 1662, Robert Boyle trả lời bằng một ống thủy tinh uốn hình chữ J (@fig:gas-boyle-tube) [@boyle1662]. Thủy ngân ở chỗ uốn nhốt không khí trong nhánh ngắn bịt kín. Ông rót thêm thủy ngân vào nhánh dài để hở, mỗi lần một ít. Thủy ngân trong nhánh ngắn cũng dâng lên và ép cột không khí ngắn lại. Sau mỗi lần rót, ông đọc chiều dài cột không khí và độ chênh $h$ giữa hai mực thủy ngân. Khi đó khí bị nhốt chịu áp suất của khí quyển, hôm ấy là 29 1/8 insơ thủy ngân, cộng thêm cột $h$.

::: figure fig:gas-boyle-tube {fig=t1-02-boyle-tube width=0.7}
Ống chữ J của Boyle, hình vẽ không theo tỉ lệ. Không khí bị nhốt trong nhánh ngắn bịt kín. Thủy ngân rót vào nhánh dài nén nó lại. Áp suất lên không khí bị nhốt bằng áp suất của khí quyển cộng với áp suất của cột có chiều cao $h$; chiều dài cột không khí cho biết thể tích khí.
:::

Ống có tiết diện đều suốt chiều dài, nên chiều dài cột không khí đo luôn thể tích. Boyle đọc 25 lần, từ 48 phần tư insơ xuống đến 12. Dưới đây là một phần bảng số liệu của ông, với áp suất tính bằng insơ thủy ngân:

| Chiều dài cột không khí (phần tư insơ) | Áp suất (insơ thủy ngân) | Chiều dài nhân áp suất |
| --- | --- | --- |
| 48 | 29,13 | 1398 |
| 40 | 35,31 | 1413 |
| 32 | 44,19 | 1414 |
| 24 | 58,81 | 1412 |
| 16 | 87,88 | 1406 |
| 12 | 117,56 | 1411 |

Hãy nhìn cột cuối. Thể tích không khí giảm một nửa thì áp suất tăng gấp đôi, nên tích của hai đại lượng không đổi. Tích ấy giữ nguyên trong phạm vi 1 % trong khi áp suất tăng lên bốn lần. @fig:gas-boyle-data vẽ cả 25 số đọc. Theo thể tích, áp suất giảm dọc một đường cong. Theo nghịch đảo của thể tích, các điểm nằm trên một đường thẳng qua gốc tọa độ.

::: figure fig:gas-boyle-data {fig=t1-02-boyle-data width=1}
Các số đọc của Boyle năm 1662 [@boyle1662]. (a) Áp suất của không khí bị nhốt, tính bằng insơ thủy ngân, theo chiều dài cột không khí tính bằng phần tư insơ, đại lượng đo thể tích của nó: một đường hypebol. (b) Cũng áp suất đó theo nghịch đảo của chiều dài. Các điểm nằm gần đường thẳng qua gốc tọa độ có hệ số góc 1407, đường khớp tốt nhất.
:::

::: definition def:gas-boyle (Định luật Boyle)
**Định luật Boyle**: với một lượng khí cố định ở một nhiệt độ cố định, áp suất tỉ lệ nghịch với thể tích,
$$ pV = \text{hằng số} . $$ {#eq:gas-boyle}
:::

Boyle không giữ nhiệt độ cố định. Nhưng căn phòng của ông ít thay đổi trong lúc đọc số, còn không khí trong ống mảnh thì luôn theo nhiệt độ của phòng. Định luật đúng với mọi chất khí ở áp suất thấp. Ở áp suất cao thì nó sai, mức sai tùy từng chất khí, và @sec:gas-mixtures cho thấy sai bao nhiêu.

## Đường đẳng nhiệt

Định luật Boyle dễ thấy nhất trên hình vẽ. Trạng thái của một lượng khí cố định được xác định bởi hai số, chẳng hạn áp suất và thể tích. Vậy mỗi trạng thái là một điểm trên đồ thị của áp suất theo thể tích, gọi là giản đồ $p$-$V$. Các trạng thái có cùng nhiệt độ tạo thành đường đẳng nhiệt, thuật ngữ của @sec:tem-zeroth-law. Theo định luật Boyle, mỗi đường đẳng nhiệt của chất khí là một hypebol $p = \text{hằng số}/V$ (@fig:gas-isotherms). Khí nóng hơn có tích $pV$ lớn hơn, nên đường đẳng nhiệt nằm cao hơn và xa gốc hơn.

::: figure fig:gas-isotherms {fig=t1-02-isotherms width=0.8 interactive=gas-isotherms}
Ba đường đẳng nhiệt của một mol khí ở áp suất thấp trên giản đồ $p$-$V$, ở 200, 300 và \qty{400}{K}. Mỗi đường là một hypebol. Điểm đánh dấu một trạng thái ở \qty{300}{K}, \qty{100}{kPa} và \qty{24.9}{L}; nén khí từ từ ở nhiệt độ đó làm điểm di chuyển dọc theo đường đẳng nhiệt.
:::

## Định luật Charles

Boyle giữ nhiệt độ cố định. Thế nếu ta giữ áp suất cố định rồi làm nóng khí thì sao? Khí nở ra, và theo một quy luật bất ngờ. Khoảng năm 1787, Jacques Charles nhận thấy nhiều chất khí nở ra cùng một tỉ lệ khi được làm nóng như nhau, nhưng ông không công bố. Năm 1802, Joseph Louis Gay-Lussac đo lại cẩn thận [@gaylussac1802]. Từ nước đá đang tan đến nước đang sôi, không khí, ôxi, nitơ, hiđrô và cacbon điôxit đều nở thêm 100/266,66 thể tích. Thể tích tăng đều từng bước theo nhiệt độ của nhiệt kế thủy ngân. Giá trị ngày nay là 100/273,15.

Vậy ở áp suất cố định, đồ thị thể tích của khí theo nhiệt độ Celsius là một đường thẳng. Hãy kéo dài nó xuống đến thể tích bằng không. Với mọi lượng khí và mọi áp suất, đường thẳng đều chạm đến đó tại \qty{-273.15}{°C} (@fig:gas-charles). Đây chính là điểm không của thang kelvin, mà Chương 1 tìm ra từ áp suất của khí ở thể tích cố định. Hai thí nghiệm khác nhau cùng chỉ về một điểm không. Trên thang kelvin, cả hai đường thẳng đều đi qua gốc tọa độ.

::: figure fig:gas-charles {fig=t1-02-charles width=1}
(a) Thể tích của ba lượng khí ở một áp suất cố định theo nhiệt độ Celsius. Các đường thẳng đi xuống đến thể tích bằng không tại \qty{-273.15}{°C}; khí thực ngưng tụ trước khi đến đó. (b) Định luật của Chương 1: áp suất của khí ở thể tích cố định theo nhiệt độ kelvin, với ba lượng khí nạp. Các đường thẳng đi qua gốc tọa độ.
:::

::: definition def:gas-charles (Định luật Charles)
**Định luật Charles**: với một lượng khí cố định ở một áp suất cố định, thể tích tỉ lệ với nhiệt độ nhiệt động lực học,
$$ \frac{V}{T} = \text{hằng số} . $$ {#eq:gas-charles}
:::

Định luật về áp suất ở thể tích cố định, $p/T = \text{hằng số}$, thường được gọi là định luật Gay-Lussac, dù Guillaume Amontons đã tìm ra dạng đầu tiên của nó vào khoảng năm 1700. @sec:tem-absolute-zero đã dùng định luật này để tìm độ không tuyệt đối.

## Phương trình trạng thái

Mỗi định luật giữ cố định một trong ba đại lượng, nên ba định luật là ba lát cắt của cùng một định luật. Để tìm định luật ấy, ta đưa một lượng khí cố định từ trạng thái $(p_1, V_1, T_1)$ sang $(p_2, V_2, T_2)$ qua hai bước. Trước hết đổi thể tích ở nhiệt độ $T_1$ đến $V'$, sao cho áp suất thành $p_2$. Theo định luật Boyle, $p_1 V_1 = p_2 V'$. Rồi làm nóng khí ở áp suất $p_2$ đến $T_2$. Theo định luật Charles, $V'/T_1 = V_2/T_2$. Khử $V'$:
$$ \frac{p_1 V_1}{T_1} = \frac{p_2 V_2}{T_2} . $$ {#eq:gas-combined}
Vậy với một lượng khí cố định ở áp suất thấp, $pV/T$ là hằng số. Hệ thức kiểu này, giữa áp suất, thể tích và nhiệt độ của một vật, là **phương trình trạng thái** của vật. Biết hai trong ba đại lượng thì nó xác định đại lượng thứ ba. Nhờ vậy mỗi trạng thái của khí là một điểm trên giản đồ $p$-$V$. Nhưng hằng số ấy bằng bao nhiêu? @sec:gas-ideal-law tìm ra nó cho một lượng khí cho trước.

::: example ex:gas-bubble (Bọt khí của thợ lặn)
Một thợ lặn ở độ sâu \qty{20}{m} trong hồ thở ra một bọt khí \qty{1.0}{cm^3}. Nước ở độ sâu đó có nhiệt độ \qty{10}{°C}, còn ở mặt hồ là \qty{20}{°C}. Không khí phía trên hồ ở \qty{101.3}{kPa}. Tìm thể tích bọt khí khi lên đến mặt hồ, nếu bọt khí luôn có nhiệt độ của nước xung quanh.

*Các áp suất.* Ở độ sâu đó, áp suất bằng áp suất không khí cộng với áp suất của lớp nước phía trên, $\rho g h = 1000 \times 9{,}81 \times 20 = \qty{196.2}{kPa}$, nên $p_1 = \qty{297.5}{kPa}$. Ở mặt hồ $p_2 = \qty{101.3}{kPa}$. Các nhiệt độ là $T_1 = \qty{283.15}{K}$ và $T_2 = \qty{293.15}{K}$.

*Giải.* Theo @eq:gas-combined,
$$ V_2 = V_1 \frac{p_1}{p_2} \frac{T_2}{T_1} = \qty{1.0}{cm^3} \times \frac{297.5}{101.3} \times \frac{293.15}{283.15} = \qty{3.04}{cm^3} . $$
*Kiểm tra.* Áp suất giảm 2,94 lần, và thể tích tăng khoảng chừng ấy lần, thêm 3,5 % do được làm nóng. Thợ lặn nín thở khi nổi lên cũng gặp đúng chuyện này bên trong phổi. Vì thế thợ lặn được dạy phải thở ra trên đường nổi lên.
:::

::: check chk:gas-laws
1. Một đồng hồ đo chỉ \qty{150}{kPa} với một chất khí trong căn phòng có không khí ở \qty{100}{kPa}. Áp suất của chất khí là bao nhiêu?
2. Một xilanh chứa \qty{60}{mL} không khí ở \qty{100}{kPa}. Đầu ra được bịt lại và pit-tông được đẩy vào từ từ đến \qty{20}{mL}. Tìm áp suất.
3. Một quả bóng bay \qty{2.0}{L} ở \qty{27}{°C} được cho vào tủ đông ở \qty{-23}{°C}. Tìm thể tích của bóng, nếu áp suất không đổi.
4. Boyle đọc được 70 11/16 insơ thủy ngân ở chiều dài 20 phần tư insơ. Số đọc này có khớp với định luật của ông trong phạm vi 1 % không?
:::
