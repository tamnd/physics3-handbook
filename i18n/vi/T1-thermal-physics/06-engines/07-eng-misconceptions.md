---
title: Những quan niệm sai
source: content/T1-thermal-physics/06-engines/07-eng-misconceptions.md
source_hash: "8c600d62"
translator: agent
reviewed_by: ""
---

Động cơ có mặt ở khắp nơi, và chuyện kể về chúng cũng vậy. Những cách nói như "nhiệt thải" hay "năng lượng bị mất" khiến ta tưởng rằng kĩ thuật tốt hơn sẽ bỏ được phía lạnh. Dưới đây là sáu chỗ hay nhầm, kèm bằng chứng bác bỏ từng chỗ.

::: misconception mis:eng-hundred (Động cơ không có ma sát sẽ biến hết nhiệt lượng thành công)
Bỏ hết mọi hao hụt do ma sát và mọi chỗ rò, chu trình vẫn phải nhả nhiệt cho nguồn lạnh. Giữa hơi nước ở \qty{820}{K} và nước sông ở \qty{290}{K}, không động cơ nào vượt được $\eta = 0{,}646$ (@ex:eng-steam-limit). Chu trình Otto lí tưởng với $r = 10$ đạt $0{,}602$, còn động cơ Stirling hoàn hảo trên cốc nước nóng đạt $0{,}146$. Giới hạn $1 - T_\mathrm{c}/T_\mathrm{h}$ chỉ do các nhiệt độ quyết định (@sec:eng-carnot). Ma sát chỉ kéo động cơ thật xuống thấp hơn giới hạn ấy.
:::

::: misconception mis:eng-energy-lost (Động cơ tiêu hao năng lượng)
Động cơ chuyển năng lượng đi, chứ không huỷ chút năng lượng nào. Trong mỗi chu trình, nhiệt lượng $Q_\mathrm{h}$ đi vào lại đi ra hết, dưới dạng công $W_\mathrm{out}$ và nhiệt lượng $Q_\mathrm{c}$ (@sec:eng-cycles). Công cũng không ở lại. Ô tô chạy đều trên đường bằng phải rẽ không khí và làm lốp biến dạng, và toàn bộ công của nó cuối cùng thành nhiệt trong không khí và mặt đường. Việc động cơ làm là lấy năng lượng từ chỗ nóng và chuyển một phần thành công trên đường năng lượng đi tới chỗ lạnh.
:::

::: misconception mis:eng-waste-heat-fault (Nhiệt lượng nhả cho phía lạnh là lỗi thiết kế)
Không chu trình nào biến được nhiệt thành công mà không nhả gì cho một vật lạnh hơn. Đó là nguyên lí thứ hai theo cách phát biểu của Kelvin, điều mà @sec:eng-cycles coi là giả thiết và Chương 7 phát biểu đầy đủ. Nhà máy sinh công \qty{1}{GW} với $\eta = 0{,}34$ phải nhả khoảng \qty{1.94}{GW} vào sông hay tháp giải nhiệt (@ex:eng-river). Kĩ sư có thể làm phần ấy nhỏ đi bằng cách nâng $T_\mathrm{h}$ hay hạ $T_\mathrm{c}$, nhưng không bao giờ làm nó bằng không. Nhà máy chu trình hỗn hợp dùng khí xả nóng của tuabin khí để chạy một chu trình hơi nước, nhờ vậy mà nó đạt khoảng $0{,}45$.
:::

::: misconception mis:eng-carnot-fastest (Nhà máy điện thật nên chạy càng gần chu trình Carnot càng tốt)
Động cơ Carnot nhận nhiệt qua một độ chênh nhiệt độ tiến tới không. Vì thế nhiệt chảy vào chậm, và động cơ đạt hiệu suất Carnot thì hoàn toàn không cho công suất. Nhà máy bán công suất, nên nó để nhiệt chảy qua một độ chênh thật. Curzon và Ahlborn chỉ ra rằng động cơ chạy ở công suất lớn nhất có $\eta \approx 1 - \sqrt{T_\mathrm{c}/T_\mathrm{h}}$ (@sec:eng-real). Giữa \qty{838}{K} và \qty{298}{K}, công thức này cho $0{,}40$, gần với $0{,}36$ mà West Thurrock đạt được, và xa giá trị Carnot $0{,}64$.
:::

::: misconception mis:eng-fuel (Động cơ diesel có hiệu suất cao hơn vì dầu diesel chứa nhiều năng lượng hơn)
Một kilôgam dầu diesel và một kilôgam xăng chứa năng lượng như nhau, chênh nhau không quá vài phần trăm [@heywood1988]. Nhiên liệu hoàn toàn không có mặt trong @eq:eng-otto hay @eq:eng-diesel. Động cơ diesel tốt hơn vì nó nén không khí mạnh hơn, với tỉ số nén từ 12 đến 24 so với 8 đến 12 ở động cơ xăng (@sec:eng-otto-diesel). Động cơ xăng không theo được, vì hỗn hợp nhiên liệu và không khí của nó sẽ bị kích nổ. Ở cùng tỉ số nén, chu trình Otto thật ra có hiệu suất cao hơn trong hai chu trình.
:::

::: misconception mis:eng-stirling-flame (Động cơ Stirling cần một thứ gì đó nóng mới chạy được)
Động cơ Stirling cần một độ chênh nhiệt độ, và phía nào ấm hơn không quan trọng. Số đọc mô phỏng của @lab:eng-stirling cho thấy động cơ đồ chơi chạy trên bát nước đá, với không khí trong phòng làm nguồn nóng. Nó quay theo chiều ngược lại, khoảng nửa vòng mỗi giây với độ chênh \qty{17}{K}. Độ chênh vài kelvin là quá nhỏ với đồ chơi này, nhưng không phải vì không có gì nóng. Dưới khoảng \qty{8}{K}, công của nó trong một vòng không còn bù nổi ma sát.
:::
