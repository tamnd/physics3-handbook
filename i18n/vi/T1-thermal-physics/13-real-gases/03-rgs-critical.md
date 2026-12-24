---
title: Điểm tới hạn
source: content/T1-thermal-physics/13-real-gases/03-rgs-critical.md
source_hash: "c8beb837"
translator: agent
reviewed_by: ""
---

Một con tàu chở metan lỏng ở \qty{-162}{°C}, còn một chiếc xe tải chở propan lỏng ở nhiệt độ của không khí. Sao không chở metan ở nhiệt độ của không khí luôn, trong một cái bồn chắc hơn? Không có bồn nào đủ chắc. Trên \qty{-83}{°C}, metan không có chất lỏng nào tách riêng khỏi chất khí của nó. Đó là nhiệt độ tới hạn của metan, và Chương 12 đã tìm thấy một điểm như thế ở cuối đường ranh giới giữa chất lỏng và chất khí (@def:phs-critical-point). Phương trình van der Waals cho biết điểm ấy nằm ở đâu, và vì sao nó phải tồn tại.

## Nơi chỗ uốn chấm dứt

Hãy nâng nhiệt độ của một đường đẳng nhiệt có chỗ uốn. Cực đại và cực tiểu lại gần nhau, đoạn nằm ngang giữa chúng ngắn dần, và chất lỏng với chất khí ngày càng giống nhau. Ở một nhiệt độ nào đó, cực đại và cực tiểu gặp nhau. Tại đây đường đẳng nhiệt nằm ngang ở đúng một điểm, và nó thôi không cong về phía nào nữa. Đó là *điểm tới hạn* của khí van der Waals. Các giá trị ở đó là $T_\mathrm{c}$, $p_\mathrm{c}$ và $V_\mathrm{c}$.

::: derivation der:rgs-critical (Điểm tới hạn từ hai hằng số)
Tại điểm tới hạn, cả độ dốc lẫn độ cong của đường đẳng nhiệt đều bằng không:
$$ \frac{\partial p}{\partial V_\mathrm{m}} = -\frac{RT}{(V_\mathrm{m}-b)^2} + \frac{2a}{V_\mathrm{m}^3} = 0 , \qquad \frac{\partial^2 p}{\partial V_\mathrm{m}^2} = \frac{2RT}{(V_\mathrm{m}-b)^3} - \frac{6a}{V_\mathrm{m}^4} = 0 . $$
Viết phương trình thứ nhất thành $RT/(V_\mathrm{m}-b)^2 = 2a/V_\mathrm{m}^3$ và phương trình thứ hai thành $2RT/(V_\mathrm{m}-b)^3 = 6a/V_\mathrm{m}^4$. Chia phương trình thứ nhất cho phương trình thứ hai:
$$ \frac{V_\mathrm{m} - b}{2} = \frac{V_\mathrm{m}}{3} , \qquad\text{nên}\qquad V_\mathrm{c} = 3b . $$
Đặt vào phương trình thứ nhất: $RT_\mathrm{c} = 2a(2b)^2/(27b^3)$. Sau đó phương trình van der Waals cho áp suất. Gộp lại,
$$ V_\mathrm{c} = 3b , \qquad T_\mathrm{c} = \frac{8a}{27Rb} , \qquad p_\mathrm{c} = \frac{a}{27b^2} . $$ {#eq:rgs-critical}
:::

::: lean der:rgs-critical
Lean kiểm tra phép suy ra này với $a > 0$ và $b > 0$. Nó tìm hai đạo hàm của đường đẳng nhiệt. Sau đó nó chỉ ra rằng, với thể tích lớn hơn $b$, cả hai bằng không khi và chỉ khi $V_\mathrm{m} = 3b$ và $T = 8a/(27Rb)$. Vậy chỉ có một điểm tới hạn. Áp suất tại đó là $a/(27b^2)$.
:::

$T_\mathrm{c}$ tăng theo lực hút và giảm theo kích thước. Điều này dễ tin. Một chất lỏng chỉ giữ được mình nếu lực hút níu nổi các phân tử trước chuyển động nhiệt của chúng, và ở $T_\mathrm{c}$ nó vừa vặn không níu nổi.

Đảo ngược @eq:rgs-critical, ta tìm được hai hằng số từ một điểm tới hạn đo được:
$$ a = \frac{27R^2T_\mathrm{c}^2}{64p_\mathrm{c}} , \qquad b = \frac{RT_\mathrm{c}}{8p_\mathrm{c}} . $$ {#eq:rgs-ab-critical}
Bảng hằng số ở @sec:rgs-van-der-waals được lập như thế. Phương trình chỉ có hai hằng số, nên nó không thể khớp cả ba đại lượng $T_\mathrm{c}$, $p_\mathrm{c}$ và $V_\mathrm{c}$. Thể tích là phép thử còn lại.

::: example ex:rgs-1873 (Van der Waals đã có thể dự đoán được gì)
Van der Waals lấy các hằng số của mình từ những phép đo của Regnault với cacbon điôxit ở thể khí, dưới áp suất không quá \qty{27}{atm}. Lấy thể tích ở \qty{0}{°C} và \qty{1}{atm} làm đơn vị thể tích, và atmôtphe làm đơn vị áp suất, ông có $a = 0{,}00874$ và $b = 0{,}0023$ [@vanderwaals1890]. Tìm điểm tới hạn.

*Giải.* Trong các đơn vị này, $RT$ bằng 1,0064 ở \qty{273.15}{K}, vì $(1+a)(1-b) = 1{,}0064$. Theo @eq:rgs-critical, $RT_\mathrm{c} = 8a/(27b) = 0{,}06992/0{,}0621 = 1{,}126$. Vậy $T_\mathrm{c} = 273{,}15 \times 1{,}126/1{,}0064 = \qty{305.6}{K}$, tức \qty{32.4}{°C}. Áp suất là $0{,}00874/(27 \times 0{,}0023^2) = \qty{61}{atm}$.

*Kiểm tra.* Andrews đã tìm được \qty{30.9}{°C} và một áp suất hơn \qty{70}{atm} một chút. Một chất khí loãng, còn xa mới thành chất lỏng, đã để lộ nhiệt độ mà ở trên đó nó không bao giờ hoá lỏng được, chỉ sai chưa tới \qty{2}{K}.
:::

Tại chính điểm tới hạn, khí van der Waals có hệ số nén
$$ Z_\mathrm{c} = \frac{p_\mathrm{c}V_\mathrm{c}}{RT_\mathrm{c}} = \frac{a}{27b^2}\cdot 3b\cdot\frac{27b}{8a} = \frac38 = 0.375 . $$ {#eq:rgs-zc}
Các hằng số đã triệt tiêu, nên giá trị này phải đúng cho mọi chất khí. Giá trị đo được là 0,304 với heli; 0,290 với argon; 0,289 với nitơ; 0,286 với metan; 0,275 với cacbon điôxit và 0,229 với nước [@lemmon2026]. Không giá trị nào bằng 0,375. Nhưng hãy nhìn lại xem chúng gần nhau tới mức nào. Lực hút chênh nhau tới 160 lần, vậy mà ở đây, trừ nước ra, tất cả đều nằm trong khoảng \qty{6}{\%} quanh 0,29. Con số trong phương trình sai, còn ý tưởng đằng sau nó thì đúng.

## Một định luật cho mọi chất khí

Hãy đo áp suất, nhiệt độ và thể tích của một chất khí bằng đơn vị là điểm tới hạn của chính nó. Các đại lượng mới không có đơn vị, và được gọi là các đại lượng *rút gọn*:
$$ p_\mathrm{r} = \frac{p}{p_\mathrm{c}} , \qquad T_\mathrm{r} = \frac{T}{T_\mathrm{c}} , \qquad V_\mathrm{r} = \frac{V_\mathrm{m}}{V_\mathrm{c}} . $$
Đặt $p = p_\mathrm{r}\,a/(27b^2)$ và hai đại lượng kia vào @eq:rgs-vdw. Các hằng số triệt tiêu, và phần còn lại là
$$ p_\mathrm{r} = \frac{8T_\mathrm{r}}{3V_\mathrm{r} - 1} - \frac{3}{V_\mathrm{r}^2} . $$ {#eq:rgs-reduced}
Trong đó không có $a$, cũng không có $b$. Heli và nước có cùng một phương trình.

::: law law:rgs-corresponding (Định luật các trạng thái tương ứng)
Hai chất khí có cùng nhiệt độ rút gọn và cùng áp suất rút gọn thì có hệ số nén gần bằng nhau và thể tích rút gọn gần bằng nhau. Đó là **định luật các trạng thái tương ứng**. Nó đúng tốt với các chất khí có phân tử nhỏ, tròn, không phân cực. Nó kém đúng hơn với phân tử dài và phân tử có cực như nước, và nó sai với heli và hiđrô ở nhiệt độ thấp, nơi vật lí lượng tử lên tiếng.
:::

Định luật nói nhiều hơn phương trình đã dẫn tới nó. @eq:rgs-reduced chỉ là một trong những phương trình không còn hằng số riêng của chất khí. Phương trình thật có dạng khác, nhưng nó cũng gần như một với argon, krypton, metan và ôxi (@fig:rgs-reduced). Chỉ cần tất cả chúng có phân tử cùng một kiểu hình dạng và cùng một kiểu lực là đủ. Khi đó một chất khí chỉ có hai thang đo của riêng mình, một cho kích thước và một cho độ mạnh của lực, và hai giá trị tới hạn đã dùng hết chúng.

::: figure fig:rgs-reduced {fig=t1-13-reduced width=1 interactive=rgs-corresponding}
Định luật các trạng thái tương ứng [@lemmon2026]. (a) Mật độ của chất lỏng và chất khí khi cân bằng, vẽ theo nhiệt độ, cho tám chất lưu. (b) Cũng những điểm ấy theo đơn vị rút gọn. Chúng rơi gần như lên cùng một đường. Đường nét đứt là phương trình van der Waals. Trong hình động, bạn tự chọn chất lưu và kéo giãn hai trục.
:::

::: example ex:rgs-methane (Metan suy từ argon)
Argon và metan có điểm tới hạn lần lượt ở \qty{150.7}{K}, \qty{4.863}{MPa} và \qty{190.6}{K}, \qty{4.599}{MPa}. Điểm sôi của argon đã biết ở mọi áp suất. Dự đoán điểm sôi của metan ở \qty{1}{atm}.

*Giải.* Với metan, áp suất \qty{0.1013}{MPa} ứng với $p_\mathrm{r} = 0{,}1013/4{,}599 = 0{,}0220$. Áp suất tương ứng của argon là $0{,}0220 \times 4{,}863 = \qty{0.107}{MPa}$. Bảng số cho biết argon sôi ở \qty{87.8}{K} dưới áp suất này, nên $T_\mathrm{r} = 87{,}8/150{,}7 = 0{,}583$. Với metan, đó là $0{,}583 \times 190{,}6 = \qty{111.1}{K}$.

*Kiểm tra.* Giá trị đo là \qty{111.7}{K}. Một chất khí gồm các nguyên tử đơn lẻ đã cho ta biết, sai chưa tới một kelvin, khi nào khí thiên nhiên sôi. Cũng các bước ấy cho kết quả lệch \qty{0.02}{K} với krypton và \qty{1.3}{K} với nitơ.
:::

Khi van der Waals tìm ra định luật này năm 1880, chưa ai từng thấy một cốc hiđrô lỏng, và heli mới chỉ được biết qua ánh sáng Mặt Trời. Định luật cho những người làm thí nghiệm biết họ phải xuống lạnh tới đâu. Heike Kamerlingh Onnes ở Leiden tính trước từ các đường đẳng nhiệt của heli rằng nhiệt độ tới hạn của nó phải nằm vào khoảng \qty{5}{K}. Năm 1908, ông có heli lỏng trong cốc. Nhiệt độ tới hạn là \qty{5.2}{K}.

## Vòng quanh điểm tới hạn

Trở lại chiếc ống ở Belfast. Andrews còn làm một việc nữa. Ông lấy khí ở \qty{50}{°C}, nén nó tới áp suất gấp 150 lần áp suất không khí, rồi để nó nguội về nhiệt độ phòng. Cuối cùng trong ống là chất lỏng. Không lúc nào có một mặt phân cách xuất hiện (@fig:rgs-around).

::: figure fig:rgs-around {fig=t1-13-around width=0.9}
Hai con đường từ khí tới lỏng của cacbon điôxit, trên đồ thị áp suất theo nhiệt độ. Đường liền nét là nơi chất khí và chất lỏng cùng tồn tại, và nó kết thúc ở điểm tới hạn. Đường A cắt ngang nó, và một chất lỏng hiện ra cùng với mặt phân cách. Đường B đi vòng qua đầu mút của nó. Chất biến đổi trơn tru, và không ai nói được chất khí hết ở đâu.
:::

Vậy chất lỏng là gì? Khi nhìn thấy mặt phân cách thì câu hỏi dễ: phần đặc hơn trong hai phần là chất lỏng. Nhưng chất khí ở đầu đường B và chất lỏng ở cuối đường được nối với nhau bằng những trạng thái không hề đứt đoạn. Andrews viết rằng hai thứ ấy "chỉ là những dạng cách xa nhau của cùng một trạng thái vật chất". Chất khí và chất lỏng khác nhau về con số, không khác về loại. Tinh thể thì khác. Các nguyên tử của nó đứng thành hàng, và chưa ai tìm được con đường vòng nào từ chất lỏng sang tinh thể.

Bạn có thể xem đầu mút của đường ranh giới trong một ống thuỷ tinh dày. Ống được nạp cacbon điôxit ở gần khối lượng riêng tới hạn rồi hàn kín. Khi lạnh, một mặt phân cách sắc nét nằm gần giữa ống (@fig:rgs-tubes). Hãy làm ấm nó thật chậm. Chất lỏng nở ra và loãng dần, còn hơi ở trên nó đặc dần. Mặt phân cách phẳng ra, mờ đi, và ở \qty{31}{°C} thì biến mất. Nó không dâng lên đỉnh, cũng không chìm xuống đáy. Hai phía đã trở thành một.

::: figure fig:rgs-tubes {fig=t1-13-tubes width=1}
Một ống hàn kín chứa cacbon điôxit ở khối lượng riêng tới hạn. Độ xám biểu thị khối lượng riêng, và hai con số ở mỗi ống cho giá trị của nó theo \unit{kg/m^3} [@lemmon2026]. Khi ống ấm lên, chất lỏng và hơi tiến lại gần nhau. Ở \qty{31}{°C} chỉ còn một chất lưu.
:::

Gần thời điểm ấy, ống trở nên đục như sữa. Ở đó đường đẳng nhiệt gần như nằm ngang, nên một thay đổi rất nhỏ của áp suất gây ra một thay đổi lớn của khối lượng riêng. Chỉ riêng chuyển động nhiệt đã tạo ra những mảng loãng hơn và đặc hơn. Chúng lớn dần tới cỡ bước sóng ánh sáng và làm ánh sáng tán xạ. Hiện tượng này gọi là *sự trắng đục tới hạn*, và tập về vật lí thống kê sẽ trở lại với nó.

Trên điểm tới hạn, chất lưu đặc như chất lỏng mà vẫn choán đầy bình như chất khí. Một chất lưu *siêu tới hạn* như thế rất hữu ích. Cacbon điôxit ở \qty{45}{°C} và \qty{200}{bar} có khối lượng riêng khoảng \qty{810}{kg/m^3} và hoà tan được caffein trong hạt cà phê. Xả áp suất đi, nó bay ra thành khí, không để lại gì trong cà phê.

::: check chk:rgs-critical
1. Khí A có $a$ gấp đôi và $b$ gấp đôi khí B. So sánh nhiệt độ tới hạn và áp suất tới hạn của chúng.
2. Nitơ có $T_\mathrm{c} = \qty{126.2}{K}$. Một bình nitơ ở nhiệt độ phòng có thể chứa chất lỏng không?
3. Nhiệt độ tới hạn của ôxi là \qty{154.6}{K}. Ở nhiệt độ nào nó có cùng nhiệt độ rút gọn với cacbon điôxit ở \qty{300}{K}?
4. Bạn lắc một bình cacbon điôxit ở \qty{20}{°C} và nghe thấy chất lỏng. Ngoài nắng, ở \qty{40}{°C}, bạn không nghe thấy gì. Chất lỏng đã rò ra ngoài chăng?
5. Vì sao có thể đi vòng qua đầu mút của đường ranh giới giữa lỏng và khí, mà không thể đi vòng qua đường ranh giới giữa nước đá và nước?
:::
