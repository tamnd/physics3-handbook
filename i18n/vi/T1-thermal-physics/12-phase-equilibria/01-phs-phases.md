---
title: Pha và giản đồ pha
source: content/T1-thermal-physics/12-phase-equilibria/01-phs-phases.md
source_hash: "a6892d95"
translator: agent
reviewed_by: ""
---

Nước trong một lọ kín ở \qty{20}{°C} nằm dưới hơi của nó, và ngày này qua ngày khác chẳng có gì thay đổi. Làm ấm lọ thì một ít nước rời đi; làm nguội thì một ít quay về. Muốn biết khi nào hai dạng có thể nằm cạnh nhau, trước hết ta cần đặt tên cho chúng và vẽ bản đồ nơi mỗi dạng tồn tại.

## Pha là gì

Nước đá, nước lỏng và hơi nước đều gồm cùng những phân tử, vậy điều gì khiến chúng thành ba dạng? Chúng khác nhau ở cách các phân tử xếp chặt và chuyển động, và mỗi dạng chiếm một phần riêng của lọ, với ranh giới sắc nét.

::: definition def:phs-phase (Pha)
Một **pha** là một phần của hệ đồng nhất ở mọi chỗ, về thành phần lẫn trạng thái. Một ranh giới sắc nét ngăn nó với phần còn lại. Một chất tinh khiết có thể có một pha khí, một hoặc nhiều pha lỏng và nhiều pha rắn.
:::

Nước đá trong tủ đông là một pha rắn của nước, gọi là nước đá Ih, với các phân tử nằm trên một mạng lục giác. Bị nén tới vài trăm megapascal, nước đông thành những chất rắn khác: nước đá III, V, VI và VII. Mỗi loại có một kiểu mạng và một khối lượng riêng khác nhau. Nước đá VII vẫn rắn ở \qty{100}{°C} dưới \qty{2.45}{GPa}. Cacbon cũng có hai pha rắn quen thuộc, than chì và kim cương. Pha không đồng nghĩa với chất: một cốc nước đá chứa một chất ở hai pha.

## Bản đồ của nước

Ở một nhiệt độ và áp suất cho trước, nước có pha nào? Lời đáp là một tấm bản đồ trên mặt phẳng $T$ và $p$. Mỗi điểm của mặt phẳng là một trạng thái, và mỗi vùng chứa các trạng thái mà ở đó một pha là bền. Bản đồ này là **giản đồ pha** của chất. @fig:phs-water-diagram vẽ giản đồ pha của nước, với thang áp suất trải qua mười hai lũy thừa của mười.

::: figure fig:phs-water-diagram {fig=t1-12-water-diagram width=1 interactive=phs-diagram}
Giản đồ pha của nước, với áp suất theo thang lũy thừa của mười. Đường giữa lỏng và hơi là áp suất hơi bão hoà theo số liệu NIST [@lemmon2026], lên tới điểm tới hạn C. Các đường của nước đá Ih với hơi và với lỏng, và của các nước đá áp suất cao với lỏng, lấy từ các phương trình IAPWS [@iapws2011]. Chúng gặp đường của hơi tại điểm ba T. Đường nét đứt đánh dấu áp suất không khí ở mực nước biển.
:::

Ba đường cắt ngang bản đồ. Đường giữa lỏng và hơi là đường $p_\mathrm{s}(T)$ của @def:bol-saturation, mà B1 đã vẽ từ \qty{0}{°C} tới \qty{150}{°C}. Trên bản đồ, nó tiếp tục lên tới những áp suất cao hơn nhiều. Ở \qty{20}{°C} nó qua \qty{2.34}{kPa}, ở \qty{100}{°C} qua \qty{101.4}{kPa}, và ở \qty{300}{°C} qua \qty{8.59}{MPa}. Đường giữa nước đá và hơi nằm ở vùng áp suất thấp. Ở \qty{-20}{°C}, nước đá cân bằng với hơi ở \qty{103.2}{Pa}, và dưới áp suất này nó biến thành hơi mà không tan. Lớp sương giá trên xe hơi biến mất theo cách ấy vào một buổi sáng khô, nắng, dưới điểm đông.

Đường thứ ba, giữa nước đá và lỏng, đi lên gần như thẳng đứng. Nó hơi nghiêng sang trái. Áp suất cao hơn khiến nước đá tan ở nhiệt độ thấp hơn, dù chỉ một chút: nước đá ở \qty{-1}{°C} tan ở \qty{13.2}{MPa}, hơn một trăm atmôtphe. Ở khoảng \qty{209}{MPa}, đường này gặp nước đá III, và các nước đá áp suất cao nối tiếp nó về bên phải.

Ba đường gặp nhau tại một điểm. Ở đó, và chỉ ở đó, nước đá, nước lỏng và hơi nước cùng nằm cân bằng.

::: definition def:phs-triple-point (Điểm ba)
Một **điểm ba** của một chất là trạng thái mà ở đó ba pha của chất cùng cân bằng với nhau. Một chất tinh khiết chỉ có ba pha ấy cùng nhau ở một nhiệt độ và một áp suất duy nhất. Với nước đá Ih, nước lỏng và hơi nước, đó là \qty{273.16}{K} và \qty{611.657}{Pa} [@wagner2002].
:::

Đây là điểm ba mà Chương 1 dùng để dựng nhiệt kế khí (@sec:tem-gas-thermometer). Một bình kín giữ nó ở một nhiệt độ duy nhất, vì ba pha không để lại chút tự do nào. Ở bất kì nhiệt độ hay áp suất nào khác, một trong ba pha sẽ biến mất. @sec:phs-equilibrium chỉ ra vì sao. Nước còn có những điểm ba khác ở áp suất cao, nơi hai loại nước đá gặp chất lỏng, hoặc ba loại nước đá gặp nhau.

## Nơi đường sôi kết thúc

Đường của hơi có kéo dài mãi không? Hãy lần theo nó từ điểm ba lên trên. Khi nhiệt độ tăng, chất lỏng nở ra và loãng dần, còn hơi phía trên bị chính áp suất đang tăng của nó nén lại và đặc dần. Ở \qty{100}{°C}, chất lỏng đặc gấp 1602 lần hơi. Ở \qty{300}{°C} nó chỉ đặc gấp 15,4 lần, và ở \qty{370}{°C} chỉ còn 2,2 lần (@fig:phs-densities). Hai khối lượng riêng gặp nhau ở \qty{322}{kg/m^3}, và đường dừng lại ở đó.

::: definition def:phs-critical-point (Điểm tới hạn)
**Điểm tới hạn** là đầu mút của đường giữa lỏng và hơi. Ở nhiệt độ $T_\mathrm{c}$ và áp suất $p_\mathrm{c}$ của nó, hai pha có cùng khối lượng riêng và hoà làm một. Với nước, $T_\mathrm{c} = \qty{647.096}{K}$ và $p_\mathrm{c} = \qty{22.064}{MPa}$ [@wagner2002]. Trên $T_\mathrm{c}$, không áp suất nào làm xuất hiện được một chất lỏng có ranh giới với hơi.
:::

::: figure fig:phs-densities {fig=t1-12-densities width=1}
Khối lượng riêng của lỏng và của hơi trên đường bão hoà, theo số liệu NIST [@lemmon2026]. (a) Nước, từ \qty{1}{°C} tới \qty{373}{°C}. (b) Cacbon điôxit, từ điểm ba của nó tới \qty{31}{°C}. Trong mỗi hình, hai đường gặp nhau tại điểm tới hạn, đánh dấu bằng một chấm.
:::

Vậy một chất lỏng có thể thành chất khí mà không hề sôi. Đun nước trong một bình chắc, đổ đầy tới miệng và đậy kín, tới \qty{400}{°C}, khi đó áp suất vượt $p_\mathrm{c}$. Rồi, vẫn ở trên $T_\mathrm{c}$, để nó giãn tới vài kilôpascal. Nó bắt đầu là một chất lỏng đặc và kết thúc là một thứ hơi loãng. Dọc đường không có bọt nào, vì đường đi vòng qua đầu mút của đường sôi. Trên điểm tới hạn, chất được gọi là chất lưu siêu tới hạn. Nước siêu tới hạn hoà tan được dầu, và các nhà máy điện cho nồi hơi chạy trên $p_\mathrm{c}$ để tránh sự sôi trong ống. Chương 13 cho thấy một mô hình khí thực tạo ra điểm tới hạn như thế nào.

## Cacbon điôxit

Bản đồ của cacbon điôxit trong @fig:phs-co2-diagram có cùng ba đường, nhưng điểm ba của nó nằm ở \qty{216.59}{K} và \qty{0.51795}{MPa}. Áp suất ấy gấp 5,11 lần áp suất không khí. Dưới áp suất này, cacbon điôxit hoàn toàn không có pha lỏng. Ngoài không khí ở \qty{101.325}{kPa}, cacbon điôxit rắn chuyển thẳng thành khí ở \qty{194.69}{K}, tức \qty{-78.46}{°C}. Đó là đá khô, và nó khô vì không bao giờ tan chảy. Đường nóng chảy của nó nghiêng sang phải, khác với của nước: chất rắn đặc hơn chất lỏng, nên nén lại giúp nó đông.

::: figure fig:phs-co2-diagram {fig=t1-12-co2-diagram width=1}
Giản đồ pha của cacbon điôxit, với áp suất theo thang lũy thừa của mười. Các đường của chất rắn với hơi và với lỏng lấy từ các phương trình của Span và Wagner [@span1996]. Đường của hơi lấy từ số liệu NIST, lên tới điểm tới hạn C [@lemmon2026]. Đường nét đứt đánh dấu áp suất không khí ở mực nước biển. Nó chỉ gặp đường của chất rắn, ở \qty{-78.5}{°C}.
:::

::: example ex:phs-dry-ice (Đá khô trong ống kín)
Vài gam đá khô được nghiền nhỏ cho vào một ống nhựa trong và chắc, rồi đầu ống được kẹp kín. Ống ấm dần trong phòng. Bạn thấy gì, và ở áp suất nào? Điều gì xảy ra khi đầu ống được mở ra lần nữa?

*Giải.* Ban đầu chất rắn nằm trên đường thăng hoa, và khí của nó lấp đầy ống. Khi chất rắn ấm lên, áp suất đi lên theo đường ấy. Ở \qty{-70}{°C} áp suất là \qty{0.198}{MPa}. Ở \qty{216.59}{K}, tức \qty{-56.56}{°C}, nó tới điểm ba ở \qty{0.518}{MPa}. Tại đó chất rắn bắt đầu tan, và một chất lỏng trong suốt xuất hiện ở đáy ống trong khi áp suất đứng yên. Khi chất rắn đã tan hết, chất lỏng và hơi của nó ấm lên dọc đường của hơi, và áp suất tăng nhanh. Khi ống được mở lại, áp suất tụt xuống bằng áp suất không khí. Chất lỏng sôi mạnh, tự làm lạnh mình và đông lại thành tuyết trắng.

*Kiểm tra.* Chất lỏng cần ít nhất \qty{0.518}{MPa}, hơn năm atmôtphe, nên không ai thấy cacbon điôxit lỏng trong cốc. Ở nhiệt độ phòng, áp suất sẽ lên tới vài megapascal, nên phải mở ống trước đó, sau một tấm chắn.
:::

## Lời đáp cho bình nước có ga

Bình trong @fig:phs-predict chứa cacbon điôxit ở \qty{20}{°C}, dưới nhiệt độ tới hạn \qty{304.13}{K}, tức \qty{30.98}{°C}. Bình được nạp nhiều khí hơn lượng mà hơi ở khối lượng riêng ấy chứa nổi, nên phần lớn là chất lỏng. Lỏng và hơi nằm trên đường giữa chúng, nơi áp suất chỉ phụ thuộc vào nhiệt độ.

::: example ex:phs-cylinder (Đồng hồ của bình nước có ga)
Một bình \qty{0.60}{L} chứa \qty{0.425}{kg} cacbon điôxit ở \qty{293}{K}. Ở đó số liệu NIST cho áp suất trên đường là \qty{5.709}{MPa}, chất lỏng có \qty{774.98}{kg/m^3} và hơi có \qty{193.03}{kg/m^3} [@lemmon2026]. Bao nhiêu là chất lỏng? Có thể lấy ra bao nhiêu khí trước khi kim đồng hồ dịch chuyển?

*Giải.* Gọi $V$ là thể tích chất lỏng. Khối lượng của hai pha cộng lại bằng lượng đã nạp:
$$ 774.98\,V + 193.03\,(\qty{6.0e-4}{m^3} - V) = \qty{0.425}{kg} . $$
Do đó $V = (0{,}425 - 0{,}1158)/581{,}95 = \qty{5.313e-4}{m^3}$, tức \qty{0.531}{L} chất lỏng. Lượng lỏng ấy nặng $774{,}98 \times 5{,}313 \times 10^{-4} = \qty{0.412}{kg}$, còn hơi phía trên nặng \qty{0.013}{kg}. Khi khí đi ra, chất lỏng sôi để bù vào, và áp suất giữ ở \qty{5.709}{MPa}. Giọt lỏng cuối cùng biến mất khi cả bình chứa hơi \qty{193.03}{kg/m^3}, tức $193{,}03 \times 6{,}0 \times 10^{-4} = \qty{0.116}{kg}$. Lượng ấy là 27 % lượng đã nạp, nên 73 % được dùng ở áp suất không đổi.

*Kiểm tra.* Lời đáp cho phần dự đoán là một đường nằm ngang ở khoảng \qty{5.7}{MPa} cho gần ba phần tư số chai. Sau đó kim đồng hồ tụt xuống theo lượng hơi còn lại, đại để như với một chất khí, và vài chai cuối có ga yếu. Khi còn chất lỏng, đồng hồ là một nhiệt kế, và chỉ khối lượng của bình cho biết bình còn đầy tới đâu.
:::

Điều này cũng đúng với bật lửa butan và bình gas nấu bếp: áp suất của chúng cho biết nhiệt độ, chứ không cho biết lượng chứa bên trong. Một đồng hồ chỉ \qty{6.41}{MPa} trong căn phòng ấm ở \qty{298}{K} chẳng nói thêm gì về lượng khí.

::: check chk:phs-phases
1. Theo @fig:phs-water-diagram, pha nào của nước là bền ở \qty{50}{°C} và \qty{1}{kPa}? Ở \qty{-10}{°C} và \qty{10}{kPa}?
2. Vì sao nước không thể ở thể lỏng ở bất kì áp suất nào dưới \qty{611.657}{Pa}?
3. Vì sao đá khô không tan chảy trên bàn, còn nước đá thì có?
4. Một bình cacbon điôxit được làm ấm từ \qty{20}{°C} lên \qty{35}{°C}. Chất lỏng trong bình ra sao?
:::
