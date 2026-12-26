---
title: Cân bằng pha
source: content/T1-thermal-physics/12-phase-equilibria/index.md
source_hash: "71612a68"
translator: agent
reviewed_by: ""
---

::: figure fig:phs-opening {fig=t1-12-opening width=1}
Năm nồi nước trên năm bếp lửa, ở năm độ cao. Mỗi nồi sôi ở nhiệt độ mà hơi nước đẩy mạnh bằng không khí ở nơi đó. Ở Hà Nội, cao \qty{10}{m}, nước sôi ở \qty{99.9}{°C}, ở Đà Lạt ở \qty{95.0}{°C}, còn trên Fansipan ở \qty{89.5}{°C}. Ở La Paz nước sôi ở \qty{87.8}{°C}, và trên đỉnh Everest ở \qty{70.2}{°C}. Các áp suất lấy theo khí quyển chuẩn [@ussa1976], còn nhiệt độ sôi lấy từ số liệu NIST [@lemmon2026].
:::

Trên đỉnh Everest, một nhà leo núi đun tuyết trên chiếc bếp nhỏ cho tới khi sôi. Nước sôi ở khoảng \qty{70}{°C}. Thế là đủ nóng để pha trà, dù trà nhạt, nhưng quá nguội để luộc mì: sau nửa giờ mì vẫn cứng. Trong nồi áp suất ở nhà, cũng thứ nước ấy sôi ở khoảng \qty{120}{°C}, và đậu mềm nhanh gấp bốn. Vì sao nhiệt độ sôi giảm theo áp suất, và giảm bao nhiêu?

Chương 7 của B1 đã trả lời nửa sau của câu hỏi. Chương ấy lấy độ dốc của đường áp suất hơi từ phương trình Clausius-Clapeyron và tìm nhiệt độ sôi ở từng nơi trong @fig:phs-opening. Phương trình được nêu ra mà không chứng minh, kèm lời hẹn phần suy ra thuộc về T1. Chương này đưa ra phần suy ra ấy, và lí do đằng sau nó rộng hơn chuyện sôi. Hai dạng của cùng một chất có thể gặp nhau, như nước và hơi nước, nước đá và nước, hay đá khô và khí của nó. Mỗi dạng có một năng lượng Gibbs cho mỗi mol. Chất đi từ dạng có năng lượng ấy cao hơn sang dạng có năng lượng ấy thấp hơn. Hai dạng chỉ sống cạnh nhau được ở nơi hai năng lượng bằng nhau.

Riêng điều kiện ấy đã vẽ nên một tấm bản đồ. Với mỗi chất, mặt phẳng nhiệt độ và áp suất chia thành các vùng rắn, lỏng và khí, ngăn cách bởi các đường. Các đường gặp nhau tại một điểm, và một trong số chúng dừng lại ở một điểm khác. Độ dốc của mỗi đường cũng suy ra từ điều kiện ấy, chỉ với ba dòng đại số. Trên đường giữa nước và hơi nước, độ dốc cho nhiệt độ sôi trên núi. Trên đường giữa nước đá và nước, nó cho biết nước đá tan khi bị nén, dù chỉ một chút.

Chương bắt đầu với bản đồ của nước và của cacbon điôxit. Sau đó chương biến điều kiện năng lượng Gibbs bằng nhau thành một quy tắc và suy ra từ đó độ dốc của mỗi đường. Độ dốc ấy được thử trên số liệu NIST của nước, từ điểm nóng chảy tới gần cuối đường. Rồi chương lấy tích phân nó để tìm nhiệt độ sôi trên Everest, chính xác tới vài phần mười kelvin. Tiếp đến là đường giữa nước đá và nước, với người trượt băng, sông băng và sợi dây cắt nước đá. Cuối cùng, một bài thực hành làm nước nóng sôi trong một xilanh và đo đường áp suất hơi bão hoà. Chương dùng ẩn nhiệt của @sec:cal-latent-heat, entropy nóng chảy của @sec:ent-changes và năng lượng Gibbs của @sec:fre-gibbs.

## Mục tiêu

Sau chương này bạn có thể:

- đọc một giản đồ pha, tìm điểm ba và điểm tới hạn của nó, và cho biết pha nào bền ở một trạng thái cho trước;
- giải thích vì sao một bình cacbon điôxit lỏng giữ nguyên áp suất cho tới khi gần cạn;
- định nghĩa thế hóa học của một chất tinh khiết và dùng nó để biết chất đi theo chiều nào giữa hai pha;
- suy ra phương trình Clausius-Clapeyron từ đẳng thức của các thế hóa học, và thử nó trên số liệu của nước;
- lấy tích phân phương trình ấy với một ẩn nhiệt thay đổi theo nhiệt độ, và tìm nhiệt độ sôi ở áp suất bất kì;
- tìm xem áp suất hạ nhiệt độ nóng chảy của nước đá bao nhiêu, và đánh giá liệu áp suất có giải thích được giày trượt, sông băng và sợi dây;
- đo áp suất hơi bão hoà của nước bằng một xilanh và một cảm biến áp suất, và tìm ẩn nhiệt từ các số đọc.

## Bạn đã sẵn sàng chưa?

Hãy thử các câu hỏi này trước. Câu nào sai thì đọc lại @sec:cal-latent-heat, @sec:ent-changes hoặc @sec:fre-gibbs.

::: check chk:phs-ready
1. Cần bao nhiêu nhiệt để làm sôi hết \qty{0.20}{kg} nước ở \qty{100}{°C}, với $L_\mathrm{v} = \qty{2256}{kJ/kg}$?
2. Tìm độ biến thiên entropy của lượng nước ấy khi nó sôi.
3. Viết năng lượng Gibbs $G$ theo $H$, $T$ và $S$, và vi phân $\mathrm{d}G$ của nó theo $\mathrm{d}T$ và $\mathrm{d}p$.
4. Một quá trình diễn ra ở nhiệt độ không đổi và áp suất không đổi. Dấu của $\Delta G$ cho biết gì về nó?
5. Một mol khí lí tưởng bị nén ở nhiệt độ không đổi từ áp suất $p_1$ tới $p_2$. Chứng tỏ rằng năng lượng Gibbs của nó tăng thêm $RT\ln(p_2/p_1)$.
:::

## Dự đoán

Trước khi đọc tiếp, hãy nhìn @fig:phs-predict. Một máy làm nước có ga tại nhà sục khí cho nước từ một bình thép nhỏ chứa cacbon điôxit. Bình đặt trong bếp ở \qty{20}{°C}, và một đồng hồ chỉ áp suất của nó. Mỗi chai nước có ga lấy đi một ít khí trong bình. Số chỉ của đồng hồ thay đổi ra sao từ chai đầu tiên tới chai cuối cùng? Hãy phác đồ thị áp suất theo số chai, kèm lí do. @sec:phs-phases sẽ cho lời đáp.

::: figure fig:phs-predict {fig=t1-12-predict width=0.7}
Một bình thép chứa cacbon điôxit của máy làm nước có ga tại nhà, với đồng hồ áp suất trên van, trong căn bếp ở \qty{20}{°C}. Bên cạnh là một chai đầy và một chai rỗng.
:::
