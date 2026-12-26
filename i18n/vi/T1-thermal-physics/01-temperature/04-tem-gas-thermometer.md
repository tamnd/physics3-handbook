---
title: Nhiệt kế khí
source: content/T1-thermal-physics/01-temperature/04-tem-gas-thermometer.md
source_hash: "c38bcd5f"
translator: agent
reviewed_by: ""
---

Các thang của @sec:tem-thermometers không khớp nhau vì mỗi thang phụ thuộc vào cách một chất phản ứng khi nóng lên. Bạch kim, chromel và thủy ngân mỗi chất có cách riêng. Một chất khí ở áp suất thấp thì khác: ở giới hạn, mọi chất khí cho cùng một số đọc. Mục này cho thấy nhiệt kế khí hoạt động thế nào và giới hạn đó cho một thang không thuộc về chất nào ra sao.

## Nhiệt kế khí đẳng tích

Một **nhiệt kế khí đẳng tích** là một bầu khí giữ ở thể tích cố định, với một đồng hồ đo đọc áp suất của khí (@fig:tem-gas-thermometer). Tính chất nhiệt kế của nó là áp suất đó. Ở dạng cổ điển, bầu được nối bằng một ống mảnh với một cột thủy ngân. Trước mỗi lần đọc, người quan sát nâng lên hoặc hạ xuống một bình chứa thủy ngân cho đến khi thủy ngân trong cột chạm một vạch. Khi đó khí chiếm cùng thể tích như trước, và áp suất của nó bằng áp suất của không khí cộng với áp suất của thủy ngân phía trên vạch. Một dụng cụ hiện đại thay thủy ngân bằng một đồng hồ đo áp suất điện tử và một thể tích nhỏ, cứng. Chương 2 cho thấy áp suất của một chất khí là lực của các phân tử của nó lên các thành bình. Chương này dùng áp suất như một số đọc.

::: figure fig:tem-gas-thermometer {fig=t1-01-gas-thermometer width=0.8}
Một nhiệt kế khí đẳng tích. Bầu chứa một lượng khí cố định nằm trong bể. Một ống mảnh nối bầu với một cột thủy ngân. Trước mỗi lần đọc, bình chứa được nâng lên hoặc hạ xuống cho đến khi thủy ngân chạm vạch, để khí có cùng một thể tích. Áp suất của khí bằng áp suất của không khí cộng với áp suất của cột có chiều cao $h$.
:::

Một nhiệt kế khí chỉ cần một điểm cố định, không cần hai, vì thang của nó bắt đầu từ một tỉ số áp suất. Điểm cố định đó là điểm ba của nước: trạng thái duy nhất mà nước đá, nước lỏng và hơi nước cùng cân bằng với nhau, ở áp suất \qty{611.657}{Pa}. Một bình thủy tinh kín chứa nước tinh khiết đạt đến trạng thái đó, và có thể tạo lại nó chính xác đến một phần mười milikelvin. Đổ khí vào bầu, đặt bầu vào một bình điểm ba, và đọc áp suất $p_\mathrm{tp}$. Trong một bể, đọc áp suất $p$. Số đọc của nhiệt kế khí là
$$ T^* = T_\mathrm{tp} \frac{p}{p_\mathrm{tp}} , \qquad T_\mathrm{tp} = \qty{273.16}{K} , $$
trong đó con số $T_\mathrm{tp}$ là một lựa chọn, được chọn để một bước của thang bằng một bước của thang Celsius. Đơn vị là kelvin. @sec:tem-absolute-zero kể lịch sử của nó.

## Mọi chất khí, mọi lượng khí nạp

Bây giờ hãy làm phép thử mà @sec:tem-thermometers đã làm với bạch kim và cặp nhiệt điện. Nạp khí nitơ vào bầu đến áp suất $p_\mathrm{tp} = \qty{100}{kPa}$ tại điểm ba và đặt bầu vào một bể dầu được khuấy, giữ ở một nhiệt độ ổn định gần \qty{100}{°C}. Rồi làm như vậy với các chất khí khác, và với ít khí hơn trong bầu, để $p_\mathrm{tp}$ là 50 hoặc \qty{25}{kPa}. Bảng cho các số đọc $T^*$. Chúng được tính từ các hệ số virial thứ hai đo được của các chất khí, mà Chương 13 giải thích [@dymond1980]. Một phép đo cẩn thận bằng nhiệt kế khí cho cùng các con số đó.

| Chất khí | $p_\mathrm{tp} = \qty{100}{kPa}$ | $p_\mathrm{tp} = \qty{50}{kPa}$ | $p_\mathrm{tp} = \qty{25}{kPa}$ |
| --- | --- | --- | --- |
| heli | \qty{373.142}{K} | \qty{373.146}{K} | \qty{373.148}{K} |
| hiđrô | \qty{373.175}{K} | \qty{373.162}{K} | \qty{373.156}{K} |
| nitơ | \qty{373.424}{K} | \qty{373.287}{K} | \qty{373.219}{K} |
| ôxi | \qty{373.451}{K} | \qty{373.300}{K} | \qty{373.225}{K} |
| cacbon điôxit | \qty{374.415}{K} | \qty{373.783}{K} | \qty{373.466}{K} |

Các số đọc phụ thuộc vào chất khí, như số đọc của các nhiệt kế khác phụ thuộc vào chất. Nhưng có hai điều mới. Các chênh lệch nhỏ: nitơ và heli lệch nhau \qty{0.28}{K} ở \qty{100}{kPa}, trong khi bạch kim và cặp nhiệt điện lệch nhau một kelvin. Và các chênh lệch co lại khi lượng khí nạp giảm. Giảm lượng khí nạp đi một nửa, và mỗi số đọc dịch khoảng nửa đường về một giá trị chung. @fig:tem-gas-limit vẽ các số đọc theo lượng khí nạp: mỗi chất khí nằm trên một đường thẳng, và mọi đường thẳng gặp nhau tại lượng khí nạp bằng không, ở \qty{373.15}{K}.

::: figure fig:tem-gas-limit {fig=t1-01-gas-limit width=0.8 interactive=tem-gas-limit}
Số đọc $T^*$ của một nhiệt kế khí đẳng tích trong một bể dầu gần \qty{100}{°C}, theo áp suất $p_\mathrm{tp}$ của lượng khí nạp tại điểm ba, với năm chất khí. Các đường thẳng gặp nhau tại lượng khí nạp bằng không ở \qty{373.15}{K}, nhiệt độ khí lí tưởng của bể. Các số đọc được tính từ các hệ số virial thứ hai của các chất khí.
:::

Lí do nằm ở các phân tử. Trong một chất khí ở áp suất thấp, các phân tử ở xa nhau, và chúng dành gần như toàn bộ thời gian để bay giữa các lần va chạm. Điều mỗi loại phân tử làm khi gặp một phân tử khác, chính là chỗ heli và cacbon điôxit khác nhau, ngày càng ít quan trọng khi khí loãng dần. Ở giới hạn, áp suất chỉ phụ thuộc vào số phân tử và vào nhiệt độ, như Chương 2 cho thấy, và không phụ thuộc vào các phân tử là gì.

::: example ex:tem-gas-limit (Nhiệt độ của một bể từ hai lượng khí nạp)
Một nhiệt kế khí đẳng tích dùng nitơ đọc áp suất $p_{\mathrm{tp},1} = \qty{100.000}{kPa}$ tại điểm ba và $p_1 = \qty{136.7054}{kPa}$ trong một bể. Khi nạp một nửa lượng khí, nó đọc $p_{\mathrm{tp},2} = \qty{50.000}{kPa}$ tại điểm ba và $p_2 = \qty{68.3276}{kPa}$ trong cùng bể đó. Với $T_\mathrm{tp} = \qty{273.16}{K}$, tìm nhiệt độ của bể trên thang khí lí tưởng.

*Mỗi lượng khí nạp.* Các số đọc là
$$ T_1 = T_\mathrm{tp} \frac{p_1}{p_{\mathrm{tp},1}} = \qty{373.424}{K} , \qquad T_2 = T_\mathrm{tp} \frac{p_2}{p_{\mathrm{tp},2}} = \qty{373.287}{K} . $$
*Giới hạn.* Số đọc giảm theo một đường thẳng khi lượng khí nạp giảm. Lượng khí nạp thứ hai bằng một nửa lượng thứ nhất, nên đường thẳng giảm từ $T_1$ xuống $T_2$ trên nửa quãng đường về không, và giá trị tại không thấp hơn thêm đúng một bước như vậy nữa:
$$ T = 2 T_2 - T_1 = \qty{373.150}{K} . $$
*Kiểm tra.* Các số đọc của nitơ trong bảng là của một bể ở \qty{373.15}{K} trên thang khí lí tưởng, và giới hạn cho lại đúng nhiệt độ đó. Nhiệt kế với lượng khí nạp \qty{100}{kPa} đã cao quá \qty{0.27}{K}. Một lần nạp thứ hai với áp suất thấp hơn là cách các phòng thí nghiệm quốc gia hiệu chỉnh một nhiệt kế khí.
:::

## Thang nhiệt độ khí lí tưởng

Giới hạn của nhiệt kế khí cho một thang không phụ thuộc vào chất khí, cũng không phụ thuộc vào lượng khí nạp hay kích thước của bầu.

::: definition def:tem-ideal-gas-scale (Thang nhiệt độ khí lí tưởng)
**Thang nhiệt độ khí lí tưởng** gán cho một vật nhiệt độ
$$ T = T_\mathrm{tp} \lim_{p_\mathrm{tp} \to 0} \frac{p}{p_\mathrm{tp}} , $$ {#eq:tem-ideal-gas-scale}
trong đó $p$ là áp suất của một chất khí ở thể tích cố định cân bằng với vật, $p_\mathrm{tp}$ là áp suất của nó tại điểm ba của nước, và $T_\mathrm{tp} = \qty{273.16}{K}$. Giới hạn này như nhau với mọi chất khí.
:::

Thang khí lí tưởng dùng được ở nơi nhiệt kế khí dùng được: xuống đến khoảng \qty{1}{K}, nơi ngay cả heli cũng ngưng tụ, và lên đến khoảng \qty{1400}{K}, nơi bầu bị mềm ra. Chương 7 tìm một thang hoàn toàn không cần chất khí, từ hiệu suất của một động cơ lí tưởng, và cho thấy nó khớp với thang khí lí tưởng ở mọi nơi cả hai cùng tồn tại. Đó là nhiệt độ nhiệt động lực học $T$ của phần còn lại của cuốn sách này.

Thang khí lí tưởng còn một tính chất nữa, mà mục sau dùng đến. Ở thể tích cố định và áp suất thấp, áp suất của khí tỉ lệ với $T$. Vậy áp suất giảm về không tại $T = 0$, và không chất khí nào có thể lạnh hơn thế, vì áp suất của nó không thể âm.

::: check chk:tem-gas-thermometer
1. Một nhiệt kế khí đọc \qty{80.0}{kPa} tại điểm ba và \qty{109.4}{kPa} trong một bể. Tìm số đọc $T^*$ của nó.
2. Vì sao một nhiệt kế khí chỉ cần một điểm cố định, trong khi một cảm biến bạch kim cần hai?
3. Trong bảng, chất khí nào có hành vi gần với giới hạn nhất ở lượng khí nạp \qty{100}{kPa}? Chất khí nào xa nhất?
4. Vì sao thủy ngân của một nhiệt kế khí đẳng tích phải chạm cùng một vạch trước mỗi lần đọc?
:::
