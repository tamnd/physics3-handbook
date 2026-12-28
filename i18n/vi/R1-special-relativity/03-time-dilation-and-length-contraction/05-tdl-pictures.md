---
title: Máy ảnh thấy gì
source: content/R1-special-relativity/03-time-dilation-and-length-contraction/05-tdl-pictures.md
source_hash: "8978a011"
translator: agent
reviewed_by: ""
---

Một quả bóng bay với tốc độ $0{,}866c$ thì ngắn đi một nửa theo phương chuyển động, theo phép đo của @sec:tdl-length-contraction. Vậy ảnh chụp nó có cho thấy một quả bóng bẹp không? Suốt năm mươi năm sau 1905, phần lớn các nhà vật lí nghĩ là có. Năm 1959, James Terrell và Roger Penrose chỉ ra rằng không [@terrell1959; @penrose1959]. Lí do nằm ở thời gian ánh sáng cần để tới máy ảnh.

## Bức ảnh không phải là một phép đo

Để đo một thanh đang chuyển động, một hệ quy chiếu đánh dấu hai đầu thanh cùng một lúc theo các đồng hồ của chính nó. Máy ảnh làm một việc khác. Bức ảnh được tạo nên từ ánh sáng tới ống kính cùng một lúc. Ánh sáng từ một phần ở xa của vật phải đi đường dài hơn, nên nó đã rời vật sớm hơn. Lúc nó rời đi, vật còn ở chỗ khác.

Vì thế bức ảnh trộn lẫn vật ở nhiều thời điểm. Những phần ở xa máy ảnh hiện ra ở chỗ chúng đã ở sớm hơn một chút. Một phép đo trừ đi thời gian bay của ánh sáng, như @sec:pst-clocks đã làm với mọi sự kiện. Bức ảnh thì giữ nguyên nó.

## Khối lập phương bay nhanh

Lấy một khối lập phương cạnh $L_0$ chuyển động sang phải với tốc độ $v = \beta c$, đi ngang qua một máy ảnh đặt rất xa về một phía đường đi của nó (@fig:tdl-terrell). Máy ảnh nhìn ngang qua phương chuyển động. Các tia sáng tới nó song song với nhau, vì nó ở rất xa. Một mặt của khối quay về phía máy ảnh; ta gọi nó là mặt gần. Mặt nằm ở phía sau theo chiều chuyển động là mặt sau.

::: derivation der:tdl-terrell (Hai mặt trong bức ảnh)
Mặt gần nằm vuông góc với đường nhìn, nên ánh sáng từ mọi điểm của nó phải đi những quãng đường như nhau. Ánh sáng ấy rời mặt gần cùng một lúc. Vì vậy hình của mặt gần là mặt gần tại một thời điểm, với độ dài đo được của nó. Theo @eq:tdl-contraction, bề rộng của nó là $L_0/\gamma$.

Khi khối đứng yên, mặt sau nằm dọc theo đường nhìn, và máy ảnh chỉ thấy cạnh của nó. Khi khối chuyển động thì khác. Lấy một điểm của mặt sau ở độ sâu $y$ phía sau mặt gần. Ánh sáng của nó phải đi thêm quãng $y$, nên nó rời khối sớm hơn một khoảng $y/c$. Trong khoảng thời gian đó, khối đi được quãng $vy/c = \beta y$. Vì thế điểm ấy hiện ra lùi lại $\beta y$ so với chỗ hiện ra của mép sau của mặt gần.

Độ sâu $y$ chạy từ 0 tới $L_0$, vì một độ dài vuông góc với phương chuyển động thì không co. Vậy mặt sau hiện ra thành một dải rộng $\beta L_0$ nằm cạnh mặt gần. Hai bề rộng trong bức ảnh là

$$
w_\mathrm{near} = \frac{L_0}{\gamma} = L_0\sqrt{1 - \beta^2}, \qquad w_\mathrm{rear} = \beta L_0 .
$$ {#eq:tdl-terrell-widths}
:::

Bây giờ hãy nhìn một khối lập phương đứng yên, xoay đi một góc $\alpha$ quanh trục thẳng đứng của nó (@fig:tdl-terrell c). Nhìn từ máy ảnh, hai mặt của nó có bề rộng $L_0\cos\alpha$ và $L_0\sin\alpha$. Hai bề rộng này khớp với @eq:tdl-terrell-widths nếu

$$
\sin\alpha = \beta ,
$$ {#eq:tdl-terrell}

vì khi đó $\cos\alpha = \sqrt{1 - \beta^2}$. Vậy bức ảnh của khối lập phương đang chuyển động chính là bức ảnh của một khối đứng yên, bị xoay đi góc $\alpha$. Khối trông như bị xoay, không bị ép bẹp. Đó là **phép xoay Terrell**.

::: figure fig:tdl-terrell {fig=r1-03-terrell width=1 interactive=tdl-terrell}
Một khối lập phương cạnh $L_0$ chuyển động sang phải với tốc độ $0{,}8c$, đi ngang qua một máy ảnh đặt rất xa về một phía đường đi của nó, nên $\gamma = 5/3$. (a) Nhìn từ trên xuống, máy ảnh ở rất xa, phía dưới mép hình vẽ. Khối được vẽ ở lúc ánh sáng rời mặt gần của nó, đã co lại còn $0{,}6L_0$. Nét đứt là khối đó sớm hơn $L_0/c$, lúc ánh sáng rời mép xa của mặt sau. Đường xiên nối các điểm mà ánh sáng của mặt sau rời khối; từ đó ánh sáng đi thẳng xuống dưới hình vẽ tới máy ảnh. (b) Bức ảnh: mặt sau rộng $0{,}8L_0$ nằm cạnh mặt gần rộng $0{,}6L_0$. (c) Một khối đứng yên, xoay đi $\alpha = 53{,}1^\circ$, cho đúng hai bề rộng ấy.
:::

::: example ex:tdl-terrell (Một khối lập phương bay với tốc độ $0{,}6c$)
*Bài toán.* Một khối lập phương cạnh \qty{1.00}{m} bay ngang qua một máy ảnh ở xa với tốc độ $0{,}6c$, vuông góc với đường nhìn. Trong bức ảnh, hai mặt của nó trông rộng bao nhiêu, và khối có vẻ bị xoay đi một góc bằng bao nhiêu? Nếu vật chuyển động không co lại thì bức ảnh sẽ cho thấy gì?

*Lời giải.* Với $\beta = 0{,}6$ thì $\gamma = 1{,}25$. Theo @eq:tdl-terrell-widths, mặt gần trông rộng $\qty{1.00}{m}/1{,}25 = \qty{0.80}{m}$, còn mặt sau rộng $0{,}6 \times \qty{1.00}{m} = \qty{0.60}{m}$. Theo @eq:tdl-terrell, khối có vẻ bị xoay đi

$$
\alpha = \arcsin 0.6 = 36.9^\circ .
$$

Nếu không có sự co độ dài, mặt gần sẽ trông rộng \qty{1.00}{m}, còn mặt sau vẫn rộng \qty{0.60}{m}.

*Kiểm tra.* Với một khối đứng yên bị xoay, $w_\mathrm{near}^2 + w_\mathrm{rear}^2 = L_0^2$. Có sự co độ dài thì $0{,}80^2 + 0{,}60^2 = 1{,}00$. Không có nó thì $1{,}00^2 + 0{,}60^2 = 1{,}36$. Không khối đứng yên nào cho ra bức ảnh ấy: khối sẽ trông như bị kéo giãn. Vậy bức ảnh có phụ thuộc vào sự co độ dài. Chính sự co độ dài cùng với thời gian bay của ánh sáng tạo nên hình một khối bị xoay.
:::

## Quả cầu vẫn tròn

Với quả cầu, Penrose tìm ra một kết quả mạnh hơn [@penrose1959]. Ở mọi tốc độ và theo mọi hướng, đường viền của một quả cầu đang chuyển động trong bức ảnh luôn là một đường tròn. Máy ảnh không bao giờ cho thấy quả bóng bẹp của @sec:tdl-length-contraction. Hình vẽ trên mặt quả cầu thì có thay đổi. Một tấm bản đồ vẽ trên nó trông như bị xoay, giống khối lập phương.

Phép xoay chỉ đúng chính xác với một vật trông nhỏ, để các tia tới máy ảnh song song với nhau. Một góc nhìn rộng còn thêm những thay đổi khác. Vật tiến về phía máy ảnh trông như bị kéo dài, còn vật đi ra xa trông như ngắn lại, vì ánh sáng từ đầu trước và đầu sau của chúng rời đi ở những thời điểm khác nhau. Không điều nào trong số đó làm thay đổi độ dài mà một hệ quy chiếu đo được. Độ dài ấy đến từ những dấu được đánh cùng một lúc, bằng các đồng hồ chỉnh theo quy tắc Einstein.

::: check chk:tdl-pictures
1. Vì sao ánh sáng từ mặt gần của một khối lập phương cùng tới máy ảnh một lúc lại rời khối cùng một lúc?
2. Một khối lập phương bay ngang qua một máy ảnh ở xa với tốc độ $0{,}8c$. Với cạnh $L_0 = \qty{2.0}{m}$, mặt sau của nó trông rộng bao nhiêu?
3. Một khối lập phương bay ngang qua phải có tốc độ bao nhiêu để trông như bị xoay đi $30^\circ$?
:::
