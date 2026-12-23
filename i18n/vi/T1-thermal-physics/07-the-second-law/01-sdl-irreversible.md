---
title: Những quá trình chỉ đi một chiều
source: content/T1-thermal-physics/07-the-second-law/01-sdl-irreversible.md
source_hash: "353da7a9"
translator: agent
reviewed_by: ""
---

Cốc trà nguội không phải chuyện hiếm, vì phần lớn những gì xảy ra quanh ta sẽ trông sai nếu chiếu ngược phim. Trước khi phát biểu định luật, ta gom các quá trình chỉ đi một chiều lại và tìm xem chúng giống nhau ở đâu.

## Bốn quá trình chỉ đi một chiều

Thứ nhất là ma sát: một khối trượt trên sàn, chậm dần rồi dừng, còn khối và sàn ấm lên đôi chút. Quả bóng nảy ở @sec:hwk-first-law cũng thế: \qty{0.559}{J} của nó cuối cùng thành nội năng của quả bóng, của sàn và của không khí. Chưa ai thấy một khối đang ấm tự nguội đi rồi bắt đầu trượt.

Thứ hai là dòng nhiệt chảy qua một độ chênh nhiệt độ. Trà nhả nhiệt cho không khí vì trà nóng hơn. Định luật Fourier, @eq:htr-fourier, nói rằng dòng nhiệt tỉ lệ với độ chênh, và luôn đi từ nóng sang lạnh. Áp một viên gạch nóng vào một viên gạch lạnh, hai viên sẽ về cùng một nhiệt độ, không bao giờ theo chiều ngược lại.

Thứ ba là sự trộn lẫn. Đổ \qty{0.20}{kg} nước ở \qty{80}{°C} vào \qty{0.20}{kg} nước ở \qty{20}{°C}, ta được \qty{0.40}{kg} nước ở \qty{50}{°C}. Khuấy hỗn hợp bao lâu tuỳ thích, nó cũng không tách ra thành một nửa nóng và một nửa lạnh. Giọt mực trong cốc nước loang ra theo cách ấy, và không bao giờ tự gom lại. @fig:sdl-one-way vẽ cả ba quá trình.

::: figure fig:sdl-one-way {fig=t1-07-one-way width=1}
Ba quá trình chỉ đi một chiều. (a) Một khối trượt rồi dừng, khối và sàn ấm lên. (b) Nhiệt chảy từ viên gạch nóng sang viên gạch lạnh cho tới khi hai viên cùng nhiệt độ. (c) Nước ở \qty{80}{°C} và nước ở \qty{20}{°C} trộn lại thành nước ở \qty{50}{°C}. Trong mỗi trường hợp, nguyên lí thứ nhất đều cho phép quá trình ngược lại.
:::

Thứ tư là sự giãn nở tự do của chất khí. Một hộp có thành cứng, không cho nhiệt đi qua, được ngăn đôi bằng một vách ở giữa. Nửa trái chứa khí, nửa phải trống. Rút vách ra, khí ùa sang nửa phải và chiếm đầy hộp (@fig:sdl-free-expansion). Khí không đẩy vật gì nên không sinh công, và cũng không có nhiệt chảy vào. Theo nguyên lí thứ nhất, nội năng của khí giữ nguyên, và với khí lí tưởng thì nhiệt độ cũng vậy.

::: figure fig:sdl-free-expansion {fig=t1-07-free-expansion width=0.8 interactive=sdl-free-expansion}
Sự giãn nở tự do của chất khí. (a) Khí chiếm nửa trái của hộp, nửa phải trống. (b) Sau khi rút vách, khí chiếm cả hộp, ở cùng nhiệt độ. Mỗi phân tử ở mỗi nửa một nửa thời gian, nên xác suất để cả $N$ phân tử cùng ở nửa trái tại một thời điểm là $(1/2)^N$.
:::

Vì sao khí không bao giờ tự quay về nửa trái? Mỗi phân tử chuyển động hỗn loạn, và tại mỗi thời điểm nó ở nửa trái với xác suất $1/2$. Xác suất để cả $N$ phân tử cùng ở đó là $(1/2)^N$. Với bốn phân tử, đó là một lần nhìn trong mười sáu lần. Với \qty{0.10}{mol}, tức $N = 6{,}0 \times 10^{22}$, xác suất ấy là $10^{-1{,}8 \times 10^{22}}$, và sẽ không bao giờ có ai thấy điều đó. Chương 14 theo đuổi lập luận này một cách cẩn thận.

::: example ex:sdl-undo (Đảo ngược một sự giãn nở tự do)
\qty{0.10}{mol} khí lí tưởng ở \qty{300}{K} giãn nở tự do từ \qty{1.0}{L} tới \qty{2.0}{L}. Hãy dùng một pit-tông đưa khí về trạng thái ban đầu, ở nhiệt độ không đổi \qty{300}{K}. Tìm công bạn phải thực hiện và nhiệt lượng đi vào căn phòng.

*Giải.* Nén đẳng nhiệt từ \qty{2.0}{L} xuống \qty{1.0}{L} cần công cho bởi @eq:hwk-isothermal-work,
$$ W = nRT\ln\frac{V_2}{V_1} = 0.10 \times 8.314 \times 300 \times \ln 2 = \qty{173}{J} . $$
Nội năng của khí không đổi, nên khí nhả đúng \qty{173}{J} ấy dưới dạng nhiệt cho căn phòng.

*Kiểm tra.* Khí đã về chỗ cũ, nhưng thế giới thì chưa. Cánh tay bạn mất \qty{173}{J} công, còn căn phòng nhận thêm \qty{173}{J} nhiệt. Muốn đảo ngược cả điều đó, phải có cỗ máy nào đó lấy nhiệt từ căn phòng và biến hết thành công, ngoài ra không có gì thay đổi. @sec:sdl-statements chỉ ra rằng không cỗ máy nào làm được.
:::

## Thuận nghịch và không thuận nghịch

Mỗi quá trình trong bốn quá trình trên để lại trên thế giới một dấu vết không xoá được. Ta có thể đưa hệ về như ở @ex:sdl-undo, nhưng phải trả giá bằng một thay đổi ở chỗ khác. Đó là ranh giới giữa hai loại quá trình.

::: definition def:sdl-reversible (Quá trình thuận nghịch và quá trình không thuận nghịch)
**Quá trình thuận nghịch** là quá trình có thể cho chạy ngược sao cho cả hệ lẫn môi trường xung quanh đều trở về trạng thái ban đầu, không để lại thay đổi nào ở bất kì đâu. Quá trình không đảo ngược được theo cách ấy là **quá trình không thuận nghịch**.
:::

Mọi quá trình thật đều không thuận nghịch. Vì đâu mà như vậy? Nguồn gốc thứ nhất là ma sát và những gì giống nó, như dòng điện qua điện trở hay sự uốn dẻo sợi dây kim loại. Rồi nhiệt chảy qua độ chênh nhiệt độ hữu hạn, các chất khác nhau trộn lẫn, chất khí giãn nở tự do hay rò qua van. Các phản ứng hoá học, nhất là sự cháy, cũng chỉ chạy một chiều. Quá trình chỉ thuận nghịch khi không có điều nào trong số này.

## Quá trình thuận nghịch là một giới hạn

Quá trình thuận nghịch là một giới hạn, như mặt dốc không ma sát trong cơ học. Lấy khối khí trong một xilanh có pit-tông trượt không ma sát. Đẩy pit-tông thật chậm để khí luôn đồng đều, như các quá trình chuẩn tĩnh của Chương 3. Chỉ cho nhiệt chảy vào khí từ một vật nóng hơn khí một lượng rất nhỏ $\delta T$. Khi đó mỗi bước đều có thể chạy ngược bằng một thay đổi rất nhỏ: một lực nhỏ hơn một chút, hay một vật lạnh hơn khí một lượng $\delta T$. Trong giới hạn $\delta T \to 0$, quá trình là thuận nghịch.

Giới hạn ấy phải trả giá gì? Tốc độ của dòng nhiệt tỉ lệ với $\delta T$, nên khi $\delta T \to 0$ dòng nhiệt phải chảy mãi không xong. Vì lẽ đó, các đường đẳng nhiệt của chu trình Carnot ở @sec:eng-carnot là thuận nghịch, và động cơ Carnot không cho công suất.

Chậm là cần, nhưng chậm thôi thì chưa đủ. Nhiệt rò từ một ngôi nhà ấm qua bức tường dày chảy chậm, mà vẫn không thuận nghịch, vì độ chênh nhiệt độ giữa hai mặt tường lớn. Khí rò qua một lỗ kim vào một hộp trống giãn nở chậm, và đó vẫn là giãn nở tự do. Quá trình là thuận nghịch khi nó đi qua những trạng thái đều cân bằng, không có ma sát và không có nhiệt chảy qua một độ chênh hữu hạn.

::: check chk:sdl-irreversible
1. Một ô tô phanh rồi dừng hẳn. Hãy gọi tên quá trình không thuận nghịch, và nói động năng đi đâu.
2. Trộn \qty{0.30}{kg} nước ở \qty{60}{°C} với \qty{0.10}{kg} nước ở \qty{20}{°C}. Tìm nhiệt độ cuối. Hỗn hợp có thể tự tách ra lại không?
3. Tìm công cần để đảo ngược sự giãn nở tự do của \qty{0.20}{mol} khí lí tưởng ở \qty{300}{K}, từ \qty{1.0}{L} tới \qty{3.0}{L}.
4. Một khối khí bị nén chậm trong xilanh có pit-tông cọ vào thành. Quá trình đó có thuận nghịch không?
:::
