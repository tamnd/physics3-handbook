---
title: "Thực hành: ấm đun nước và đồng xu"
source: content/T1-thermal-physics/04-heat-capacity-and-latent-heat/06-cal-kettle-lab.md
source_hash: "2aa31cac"
translator: agent
reviewed_by: ""
---

Trong bếp có đo được nhiệt dung riêng của nước chính xác tới vài phần trăm không? Ấm đun nước điện biến điện năng thành nhiệt lượng trong nước, và ổ cắm đo điện năng giá rẻ đếm năng lượng ấy. Thêm cái cân và đầu dò của @lab:tem-jar-zero là đủ. Cùng bộ dụng cụ đó còn đo được nhiệt dung riêng của một nắm đồng xu, bằng phương pháp hỗn hợp của @sec:cal-calorimetry (@fig:cal-lab-setup).

::: figure fig:cal-lab-setup {fig=t1-04-lab-setup width=1}
Bộ dụng cụ phần 1 của @lab:cal-kettle, hình không theo tỉ lệ. Ấm cắm vào ổ cắm đo điện năng, ổ này đếm năng lượng ấm tiêu thụ. Đầu dò DS18B20 nối dây với Arduino, thò qua nắp mở vào trong nước. Cân nhà bếp cân lượng nước.
:::

::: lab lab:cal-kettle (Ấm đun nước và đồng xu) {kind=home kit=maker}
*Mục tiêu.* Đun năm khối lượng nước trong ấm, đọc năng lượng và độ tăng nhiệt độ của mỗi lần. Khớp một đường thẳng, tìm nhiệt dung riêng của nước và nhiệt dung của ấm. Sau đó thả đồng xu nóng vào nước lạnh trong bình giữ nhiệt và tìm nhiệt dung riêng của đồng xu.

*Dụng cụ.* Cần ấm đun nước điện tắt được bằng tay, và ổ cắm đo điện năng đọc tới \qty{0.001}{kW.h}. Thêm cân nhà bếp đọc tới \qty{1}{g}, cùng đầu dò DS18B20 và Arduino của @lab:tem-jar-zero. Phần 2 cần bình giữ nhiệt có nút, nồi nhỏ, rây lọc trà, kẹp gắp và \qty{0.100}{kg} đồng xu màu bạc. Hai mươi đồng năm xu của Mỹ nặng \qty{0.100}{kg}. Chúng làm bằng đồng bạch, ba phần đồng và một phần niken theo khối lượng. Tiền xu của nước khác có thể là hợp kim khác.

*Các bước, phần 1.*

1. Cắm ổ đo vào ổ điện trên tường, rồi cắm đế ấm vào ổ đo. Cân ấm rỗng.
2. Rót \qty{0.50}{kg} nước máy lạnh vào ấm. Cân lại để kiểm tra khối lượng.
3. Đặt ấm lên đế, mở nắp và thả đầu dò vào nước. Khuấy bằng đầu dò và ghi số đọc $\theta_1$. Đặt bộ đếm năng lượng của ổ đo về không.
4. Bật ấm. Tắt bằng tay khi đầu dò đọc khoảng \qty{57}{°C}. Khuấy và chờ số đọc thôi tăng. Ghi số đọc cao nhất $\theta_2$ và năng lượng $E$ trên ổ đo.
5. Đổ nước, tráng ấm bằng nước lạnh cho tới khi ấm gần bằng nhiệt độ nước máy. Lặp lại các bước 2 tới 5 với \qty{0.75}{kg}, \qty{1.00}{kg}, \qty{1.25}{kg} và \qty{1.50}{kg} nước.

*Các bước, phần 2.*

6. Tìm nhiệt dung của bình. Rót \qty{0.100}{kg} nước ở nhiệt độ phòng vào bình rồi đọc nhiệt độ. Thêm \qty{0.100}{kg} nước khoảng \qty{60}{°C}, đọc nhiệt độ nước nóng ngay trước khi rót. Đậy bình, lắc nhẹ và ghi số đọc cao nhất.
7. Đổ nước và để bình trở về nhiệt độ phòng. Rót vào \qty{0.150}{kg} nước ở nhiệt độ phòng, rồi luồn đầu dò qua nút bình.
8. Cho đồng xu vào rây và treo rây trong nồi nước sôi năm phút. Khi đó đồng xu ở \qty{100}{°C}.
9. Bắt đầu đọc, mỗi \qty{15}{s} một lần. Ở giây thứ 60, nhấc rây lên, vẩy sạch giọt nước và đổ đồng xu vào bình. Đậy bình, lắc nhẹ và đọc tiếp cho đủ năm phút.

Mỗi lần đun dừng ở khoảng \qty{57}{°C}, còn xa điểm sôi, vì hai lẽ. Gần điểm sôi, nước bắt đầu bay hơi nhanh. Mỗi gam hơi nước mang đi \qty{2.3}{kJ} mà không làm tăng nhiệt độ, như @sec:cal-latent-heat đã chỉ ra. Lúc tắt ấm, dây nung cũng nóng hơn nước. Nó còn toả nhiệt thêm một lúc, nên số đọc tăng thêm chút ít rồi mới ổn định.

::: safety
Nước sôi và hơi nước gây bỏng. Đặt ấm trên mặt phẳng chắc và khô, để dây điện tránh lối đi. Không bao giờ chạm vào dây nung, và không bao giờ bật ấm rỗng. Giữ dây của đầu dò tránh xa hơi nước và nước, vì chỉ ống thép được bịt kín. Cầm rây và đồng xu nóng bằng kẹp gắp, không bao giờ bằng tay. Để trẻ em tránh xa nồi và ấm.
:::
:::

## Phân tích phần 1

*Mô hình.* Ấm truyền nhiệt lượng $E$ cho nước và cho chính nó, vì vỏ ấm và dây nung cũng ấm lên. Gọi $C_\mathrm{k}$ là nhiệt dung của ấm và $\Delta T = \theta_2 - \theta_1$ là độ tăng nhiệt độ. Khi không có hao hụt,
$$ E = c\,m\,\Delta T + C_\mathrm{k}\,\Delta T . $$ {#eq:cal-kettle}
Vẽ $E$ theo $m\,\Delta T$. Nếu độ tăng nhiệt độ của các lần đun gần như bằng nhau, các điểm nằm trên một đường thẳng. Hệ số góc của nó là $c$, còn tung độ gốc là $C_\mathrm{k}\,\Delta T$.

*Số đọc mô phỏng.* Các số đọc dưới đây là số đọc mô phỏng, không phải kết quả đo. Chúng được tạo cho ấm \qty{2.2}{kW} có nhiệt dung \qty{620}{J/K}. Ấm hao hụt \qty{2.5}{W} ra phòng cho mỗi kelvin trên \qty{20}{°C}. Mỗi nhiệt độ được làm tròn theo bước của đầu dò, \qty{0.0625}{K} [@maxim2019ds18b20]. Mỗi năng lượng được làm tròn theo bước của ổ đo, \qty{0.001}{kW.h} hay \qty{3.6}{kJ}.

| $m$ (kg) | $\theta_1$ (°C) | $\theta_2$ (°C) | $\Delta T$ (K) | $m\,\Delta T$ (kg K) | $E$ (kWh) | $E$ (kJ) |
| --- | --- | --- | --- | --- | --- | --- |
| 0,50 | 14,8125 | 59,3125 | 44,500 | 22,25 | 0,034 | 122,4 |
| 0,75 | 15,1875 | 59,1250 | 43,938 | 32,95 | 0,047 | 169,2 |
| 1,00 | 15,0625 | 59,7500 | 44,688 | 44,69 | 0,061 | 219,6 |
| 1,25 | 14,5000 | 60,0000 | 45,500 | 56,88 | 0,075 | 270,0 |
| 1,50 | 14,4375 | 59,8750 | 45,438 | 68,16 | 0,089 | 320,4 |

*Phép khớp.* Đường khớp bình phương tối thiểu qua năm điểm (@fig:cal-lab-fit) có hệ số góc \qty{4.29(3)}{kJ/(kg.K)} và tung độ gốc \qty{27.3(13)}{kJ}. Các phần dư nằm trong \qty{1.4}{kJ}, chưa tới nửa bước của ổ đo. Độ tăng nhiệt độ trung bình là \qty{44.8}{K}, nên ấm có $C_\mathrm{k} = 27{,}3/44{,}8 = \qty{0.61(3)}{kJ/K}$. Ấm khoảng một kilôgam nhựa và thép có nhiệt dung vài trăm jun mỗi kelvin, nên kết quả này hợp lí.

::: figure fig:cal-lab-fit {fig=t1-04-lab-fit width=0.9 interactive=cal-kettle}
Số đọc mô phỏng phần 1 của @lab:cal-kettle. Trên: năng lượng $E$ trên ổ đo theo $m\,\Delta T$, thanh sai số bằng nửa bước của ổ đo. Đường liền là đường khớp bình phương tối thiểu, hệ số góc \qty{4.29}{kJ/(kg.K)}. Đường nét đứt là $E = c\,m\,\Delta T$ khi chỉ có nước. Dưới: phần dư của phép khớp.
:::

*Phần \qty{2.5}{\%} thừa đến từ đâu.* Hệ số góc cao hơn \qty{4.186}{kJ/(kg.K)} là \qty{2.5}{\%}. Ấm hao hụt nhiệt ra phòng trong lúc đun, và lượng nước lớn hơn thì đun lâu hơn. Vì thế hao hụt tăng theo $m$ và làm đường thẳng dốc lên. Có thể đo hao hụt này. Sau lần đun cuối, đọc nhiệt độ ấm đầy nước thêm hai phút. Trong mô phỏng, ấm nguội \qty{0.87}{K/min} ở \qty{60}{°C}, với nhiệt dung \qty{6.9}{kJ/K} thì ứng với khoảng \qty{100}{W}.

Hao hụt tăng theo độ chênh so với phòng. Trong mỗi lần đun, nước bắt đầu thấp hơn phòng \qty{5}{K} và kết thúc cao hơn phòng \qty{40}{K}, nên độ chênh trung bình khoảng \qty{17}{K}. Khi đó hao hụt trung bình là $\qty{100}{W} \times 17/40 = \qty{43}{W}$. Lượng nước lớn nhất đun trong $\qty{320}{kJ}/\qty{2.2}{kW} = \qty{145}{s}$, nên mất khoảng \qty{6}{kJ}. Trừ hao hụt như vậy khỏi mỗi $E$ rồi khớp lại. Hệ số góc giảm còn \qty{4.21}{kJ/(kg.K)}, lệch giá trị trong bảng chưa tới \qty{0.6}{\%}.

*Các sai số.* Ổ đo đọc mỗi năng lượng tới nửa bước, \qty{1.8}{kJ}, bằng \qty{1.5}{\%} của $E$ nhỏ nhất. Đầu dò có thể lệch tới \qty{0.5}{K} [@maxim2019ds18b20], nhưng độ lệch ấy có mặt như nhau trong $\theta_1$ và $\theta_2$, nên triệt tiêu trong $\Delta T$. Cân đọc \qty{0.50}{kg} chính xác tới \qty{0.2}{\%}. Phép khớp cho hệ số góc chính xác tới \qty{0.6}{\%}. Ổ đo giá rẻ còn có thể lệch một hai phần trăm ở mọi số đọc. Sai số này nhân mọi $E$ với cùng một hệ số, nên không lộ ra trong độ phân tán.

## Phân tích phần 2

*Số đọc mô phỏng.* Các số đọc phần 2 là số đọc mô phỏng, không phải kết quả đo. Chúng được tạo cho đồng xu \qty{400}{J/(kg.K)}, bình có nhiệt dung \qty{30}{J/K} và hao hụt chậm ra phòng ở \qty{20}{°C}. Mỗi số đọc được làm tròn theo bước của đầu dò.

*Bình giữ nhiệt.* Nhiệt dung $C$ của bình suy ra từ hỗn hợp ở bước 6. Nước lạnh \qty{20.0000}{°C} và nước nóng \qty{60.0000}{°C} hoà thành \qty{39.3125}{°C}. Nước nóng toả nhiệt, nước lạnh và bình thu nhiệt:
$$ C = \frac{m_2 c\,(\theta_2 - \theta_\mathrm{m})}{\theta_\mathrm{m} - \theta_1} - m_1 c = \frac{418.6 \times 20.6875}{19.3125} - 418.6 = \qty{29.8}{J/K} . $$
Một bước của đầu dò làm giá trị này đổi \qty{2.8}{J/K}, nên $C = \qty{30(3)}{J/K}$.

*Đồng xu.* @fig:cal-lab-coins vẽ số đọc mô phỏng của các bước 7 tới 9. Nước đứng ở \qty{20.0000}{°C} cho tới khi thả đồng xu. Trong vòng một phút, nước lên tới số đọc cao nhất, \qty{24.4375}{°C}. Sau đó nhiệt độ giảm chậm theo đường thẳng, vì bình rò nhiệt ra phòng.

::: figure fig:cal-lab-coins {fig=t1-04-lab-coins width=1}
Phần 2 của @lab:cal-kettle. (a) Đồng xu ở \qty{100}{°C} được đổ vào \qty{0.150}{kg} nước trong bình giữ nhiệt, đầu dò đọc nhiệt độ qua nút bình. (b) Số đọc mô phỏng, mỗi \qty{15}{s} một lần; đồng xu được thả vào ở giây thứ 60. Đường liền là đường khớp các số đọc từ giây thứ 120 trở đi. Đường nét đứt kéo nó ngược về thời điểm thả, cho ra $\theta_\mathrm{f}$.
:::

Số đọc cao nhất vẫn còn quá thấp. Trong lúc đồng xu làm nước ấm lên, bình đã hao hụt nhiệt. Hãy dùng cách hiệu chỉnh nguội của @sec:cal-calorimetry. Khớp đường thẳng với các số đọc từ giây thứ 120 trở đi. Đường này giảm \qty{0.125}{K/min}. Kéo ngược về lúc thả ở giây thứ 60, nó cho $\theta_\mathrm{f} = \qty{24.58(1)}{°C}$. Đó là nhiệt độ hỗn hợp sẽ đạt nếu không có hao hụt.

Đồng xu toả nhiệt khi nguội từ \qty{100}{°C} xuống $\theta_\mathrm{f}$. Nước và bình thu nhiệt khi ấm từ \qty{20.00}{°C} lên $\theta_\mathrm{f}$. Gọi $m_\mathrm{x}$ và $c_\mathrm{x}$ là khối lượng và nhiệt dung riêng của đồng xu, ta có
$$ c_\mathrm{x} = \frac{(m_\mathrm{w} c + C)(\theta_\mathrm{f} - 20.00)}{m_\mathrm{x}(100 - \theta_\mathrm{f})} = \frac{657.7 \times 4.58}{0.100 \times 75.42} = \qty{399}{J/(kg.K)} . $$
Nếu chỉ dùng số đọc cao nhất thì được \qty{386}{J/(kg.K)}, thấp hơn \qty{3}{\%}.

*Các sai số.* Độ tăng \qty{4.58}{K} được biết chính xác khoảng \qty{0.7}{\%}, và $C$ góp thêm \qty{0.5}{\%}. Cân cho khối lượng đồng xu chính xác tới \qty{1}{\%}. Đồng xu còn nguội đi chút ít trong không khí trên đường vào bình. Nguội \qty{1}{K} sẽ làm $100 - \theta_\mathrm{f}$ đổi \qty{1.3}{\%}. Cộng bình phương, các sai số này cho \qty{1.9}{\%}, nên $c_\mathrm{x} = \qty{399(8)}{J/(kg.K)}$. Hợp kim ba phần đồng một phần niken có $0{,}75 \times 385 + 0{,}25 \times 443 = \qty{400}{J/(kg.K)}$ [@chase1998].

*Bài thực hành cho thấy gì.* Ấm và ổ đo giá rẻ tìm được $c$ của nước chính xác tới \qty{2.5}{\%}, và tới \qty{0.6}{\%} sau khi hiệu chỉnh hao hụt. Tung độ gốc cho thấy chính ấm cũng thu nhiệt, khoảng \qty{0.6}{kJ/K}. Trong bình giữ nhiệt, phương pháp hỗn hợp tìm được nhiệt dung riêng của đồng xu chính xác tới \qty{2}{\%}.

::: check chk:cal-kettle-lab
1. Vì sao đường $E$ theo $m\,\Delta T$ không đi qua gốc toạ độ?
2. Một bước của ổ đo đọc tới \qty{0.001}{kW.h} là bao nhiêu kilôjun? Nó chiếm bao nhiêu phần của \qty{122}{kJ} trong lần đun đầu?
3. Một học sinh để ấm tự ngắt khi sôi ở mỗi lần đun. Điều này làm $E$ và hệ số góc thay đổi thế nào?
4. Bỏ qua nhiệt dung của bình, tìm $c_\mathrm{x}$ từ cùng các số đọc.
5. Đồng xu mang theo \qty{1}{g} nước sôi vào bình. $c_\mathrm{x}$ tìm được sẽ cao hơn hay thấp hơn, và khoảng bao nhiêu?
:::
