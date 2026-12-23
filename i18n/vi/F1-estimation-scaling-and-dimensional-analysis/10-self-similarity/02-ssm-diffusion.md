---
title: Khuếch tán và căn bậc hai của thời gian
source: content/F1-estimation-scaling-and-dimensional-analysis/10-self-similarity/02-ssm-diffusion.md
source_hash: "0a19792f"
translator: agent:f1
reviewed_by: ""
---

Mực trong nước, đường trong trà và nhiệt trong miếng thịt bò đều lan theo cùng một cách. Mỗi thứ tuân theo một phương trình, và phương trình đó không có thang đo riêng. Vì vậy các nghiệm của nó xuất phát từ một điểm hay từ một mặt là tự đồng dạng, và chúng lan theo căn bậc hai của thời gian. Mục này tìm nghiệm xuất phát từ một điểm và dùng nó.

## Phương trình khuếch tán

Xét một chất chỉ lan dọc theo $x$, như trong một ống dài hay qua một lớp rộng. Gọi $u(x, t)$ là lượng chất trên mỗi đơn vị chiều dài. Ở chỗ $u$ thay đổi dọc theo $x$, chất chảy từ nơi nhiều sang nơi ít, với thông lượng $-D\,\partial u/\partial x$ của định luật Fick. Lượng chất trong một đoạn ngắn thay đổi bằng phần chảy vào trừ phần chảy ra. Gộp lại, ta được *phương trình khuếch tán*
$$ \frac{\partial u}{\partial t} = D\,\frac{\partial^{2} u}{\partial x^{2}} . $$ {#eq:ssm-diffusion}
B1 suy ra cùng phương trình này cho nhiệt, @eq:cok-heat-equation, với hệ số khuếch tán nhiệt $D = k/(\rho c_p)$. Phương trình đúng khi $D$ như nhau ở mọi chỗ và mọi lúc, và khi bản thân nước không chuyển động. Một dòng chảy hay một chiếc thìa khuấy mang chất đi nhanh hơn nhiều so với khuếch tán.

Phương trình không chứa chiều dài hay thời gian nào, chỉ có $D$, và điều đó thể hiện qua một phép đổi thang đo. Giả sử $u(x, t)$ là nghiệm của @eq:ssm-diffusion, và lấy một số $\lambda > 0$. Khi đó $u(\lambda x, \lambda^{2} t)$ cũng là nghiệm, vì theo quy tắc đạo hàm hàm hợp, mỗi vế nhận cùng một thừa số $\lambda^{2}$. Kéo giãn vị trí với hệ số $\lambda$ và thời gian với hệ số $\lambda^{2}$, thì một nghiệm vẫn là nghiệm. Căn bậc hai của thời gian đã có sẵn trong phương trình.

## Thả chất tại một điểm

Tại $t = 0$, một lượng $M$ của chất được đặt tại $x = 0$, và trong nước không có gì khác. Lượng chất trên mỗi đơn vị chiều dài có thể phụ thuộc vào $M$, $D$, $x$ và $t$. Thứ nguyên của $u$ là thứ nguyên của $M$ chia cho một chiều dài. Vậy các nhóm là $u\sqrt{Dt}/M$ và $x/\sqrt{Dt}$, và
$$ u = \frac{M}{\sqrt{D t}}\, F(\eta) , \qquad \eta = \frac{x}{\sqrt{D t}} . $$ {#eq:ssm-point-form}
Lượng chất không đổi, nên $\int u \, \mathrm{d}x = M$ tại mọi thời điểm. Với $\mathrm{d}x = \sqrt{Dt}\,\mathrm{d}\eta$, điều này cho $\int F \, \mathrm{d}\eta = 1$. Độ cao của phân bố giảm theo $1/\sqrt{t}$ trong khi bề rộng của nó tăng theo $\sqrt{t}$, và diện tích giữ nguyên.

::: derivation der:ssm-gaussian (Hàm Gauss từ biến đồng dạng)
Thay @eq:ssm-point-form vào @eq:ssm-diffusion. Với $\partial \eta/\partial t = -\eta/(2t)$ và $\partial \eta/\partial x = 1/\sqrt{Dt}$,
$$ \frac{\partial u}{\partial t} = -\frac{M}{2 t \sqrt{D t}} \left( F + \eta F' \right) , \qquad D\,\frac{\partial^{2} u}{\partial x^{2}} = \frac{M}{t \sqrt{D t}}\, F'' . $$
Cho hai vế bằng nhau và giản ước $M/(t\sqrt{Dt})$:
$$ F'' + \frac{1}{2} \left( F + \eta F' \right) = 0 , \quad \text{tức là} \quad \left( F' + \frac{\eta F}{2} \right)' = 0 . $$
Vậy $F' + \eta F/2$ là một hằng số. Ở xa chỗ thả, $F$ và $F'$ tiến về không, nên hằng số bằng không, và $F' = -\eta F/2$. Nghiệm của nó là $F = C\,e^{-\eta^{2}/4}$. Tích phân của $e^{-\eta^{2}/4}$ trên mọi $\eta$ là $\sqrt{4\pi}$ (math3:N1), nên $C = 1/\sqrt{4\pi}$. Trở lại $x$ và $t$,
$$ u(x, t) = \frac{M}{\sqrt{4\pi D t}}\, e^{-x^{2}/(4 D t)} . $$ {#eq:ssm-gauss}
:::

Phương trình hai biến đã trở thành một phương trình một biến, và phương trình này giải được bằng tay. Đó là việc mà một biến đồng dạng làm. @eq:ssm-gauss là một hàm Gauss có độ lệch chuẩn
$$ \sigma = \sqrt{2 D t} . $$ {#eq:ssm-width}
@fig:ssm-gauss vẽ nó tại bốn thời điểm. Chất lan sang cả hai phía, và khoảng hai phần ba của nó nằm trong khoảng $\sigma$ quanh chỗ thả.

::: figure fig:ssm-gauss {fig=f1-10-gauss width=0.8}
Lượng chất trên mỗi đơn vị chiều dài khi thả tại một điểm, @eq:ssm-gauss, tại bốn thời điểm, mỗi thời điểm gấp đôi thời điểm trước. Các vạch cho độ lệch chuẩn $\sigma = \sqrt{2Dt}$ tại mỗi thời điểm. Các đường cong thấp dần và rộng dần, và diện tích dưới mỗi đường như nhau.
:::

::: example ex:ssm-ink (Mực lan trong một giờ)
Một giọt mực rơi vào nước đứng yên. Lấy $D = \qty{1e-9}{m^2/s}$, giá trị tròn của @ex:ssm-sugar-half. Hãy tìm độ lệch chuẩn của đám mây theo một phương sau 1 phút, 1 giờ và 1 ngày.

*Ước lượng.* Sau một giờ, $\sqrt{Dt} = \sqrt{10^{-9} \times 4000}$, vào khoảng 2 mm.

*Lời giải.* Theo @eq:ssm-width, sau 1 giờ $\sigma = \sqrt{2 \times 10^{-9} \times 3600}\ \unit{m} = \qty{2.7}{mm}$. Sau 1 phút $\sigma = \qty{0.35}{mm}$, và sau 1 ngày $\sigma = \qty{13}{mm}$.

*Kiểm tra.* Một ngày bằng 24 lần một giờ, và $\sqrt{24} = 4.9$. Vậy $2.7 \times 4.9 = \qty{13}{mm}$, đúng như đã tìm.
:::

Điều này trả lời câu hỏi của ô Dự đoán. Một giờ bằng 60 lần một phút, nên đám mây rộng gấp $\sqrt{60} = 7.7$ lần, vào khoảng 15 mm. Lúc đầu đám mây lớn nhanh, rồi càng lúc càng chậm. Để lan tới $\sigma = \qty{1}{m}$, mực cần $t = \sigma^{2}/(2D) = \qty{5e8}{s}$, vào khoảng 16 năm. Trên một khoảng cách lớn, khuếch tán chậm, và một dòng chảy hay một lần khuấy mang mực đi xa hơn nhiều.

## Nhiệt trong miếng thịt bò

Nhiệt tuân theo @eq:ssm-diffusion với hệ số khuếch tán nhiệt, vào khoảng $\qty{1.4e-7}{m^2/s}$ cho thực phẩm có phần lớn là nước (@ex:cok-water-d). Một miếng thịt bò trong một bể nước nóng có cả hai mặt được giữ ở nhiệt độ $T_\mathrm{s}$ của bể. Gần một mặt, miếng thịt trông như một khối dày, và nhiệt đi vào giống như đường ở @sec:ssm-similarity-variable. Phần của bước nhảy nhiệt độ đã tới độ sâu $x$ là $\operatorname{erfc}\!\left(x/(2\sqrt{Dt})\right)$. Mỗi mặt gửi vào miếng thịt một mặt truyền nhiệt riêng loại này.

::: example ex:ssm-steak (Nhiệt tới giữa miếng thịt bò)
Một miếng thịt bò dày 3 cm, ở nhiệt độ $T_0$ khắp nơi, được thả vào một bể ở $T_\mathrm{s}$. Lấy $D = \qty{1.4e-7}{m^2/s}$. Giữa miếng thịt cần bao lâu để nhận một nửa bước nhảy $T_\mathrm{s} - T_0$?

*Thang đo.* Điểm giữa cách mỗi mặt $L/2 = \qty{1.5}{cm}$. Thời gian duy nhất là $(L/2)^{2}/D = 0.015^{2}/(1.4 \times 10^{-7})\ \unit{s} = \qty{1610}{s}$, tức là 27 phút.

*Hai mặt truyền nhiệt.* Khi hai mặt truyền nhiệt còn cách xa nhau, chúng cộng lại. Tại điểm giữa, mỗi mặt mang tới $\operatorname{erfc}(\eta/2)$ của bước nhảy, với $\eta = (L/2)/\sqrt{Dt}$. Một nửa bước nhảy cần $2\operatorname{erfc}(\eta/2) = 1/2$, nên $\operatorname{erfc}(\eta/2) = 0.25$ và $\eta = 1.627$.

*Thời gian.* $t = (L/2)^{2}/(D \eta^{2}) = 1610/1.627^{2}\ \unit{s} = \qty{607}{s}$, vào khoảng 10 phút. Một phần mười bước nhảy tới sau 3,5 phút.

*Kiểm tra.* Chuỗi của B1, @eq:cok-slab-series, cho một nửa bước nhảy tại điểm giữa sau cùng 10 phút đó. Thang đo 27 phút có dạng đúng, nhưng con số đứng trước là 0,38 chứ không phải 1.
:::

@fig:ssm-steak so sánh hai mặt truyền nhiệt với nghiệm đầy đủ. Cho tới 10 phút, chúng khớp nhau. Sau đó hai mặt truyền nhiệt chồng lên nhau ngày càng nhiều, và tổng của hai nghiệm tự đồng dạng không còn tốt nữa. Tại 30 phút, tổng này cho nhiều hơn cả bước nhảy ở gần các mặt, điều không thể xảy ra. Mỗi mặt truyền nhiệt tự đồng dạng giả thiết một khối không có đáy, còn miếng thịt kết thúc ở mặt bên kia.

::: figure fig:ssm-steak {fig=f1-10-steak width=1}
Phần của bước nhảy nhiệt độ đã tới qua một miếng thịt bò dày 3 cm, tại bốn thời điểm. Cả hai mặt nằm trong bể từ $t = 0$. Các đường liền là chuỗi của B1. Các đường đứt là tổng của hai mặt truyền nhiệt tự đồng dạng, mỗi mặt một cái.
:::

## Bước đi ngẫu nhiên

Vì sao khuếch tán lan theo $\sqrt{t}$? Hãy nhìn một phân tử, bị các phân tử bên cạnh đẩy lúc theo hướng này, lúc theo hướng kia. Lấy một mô hình đơn giản của điều này, một *bước đi ngẫu nhiên* trên một đường thẳng. Cứ sau mỗi thời gian $\tau$, phần tử đi một bước dài $a$ sang trái hoặc sang phải, với cơ hội bằng nhau.

Các bước độc lập với nhau, mỗi bước có trung bình 0 và phương sai $a^{2}$, và phương sai của các bước độc lập cộng lại. Vậy sau $N$ bước, trung bình của bình phương khoảng cách tới điểm xuất phát là $N a^{2}$, và khoảng cách căn quân phương là $a\sqrt{N}$. Với $N = t/\tau$, nó bằng $\sqrt{2Dt}$ của @eq:ssm-width khi
$$ D = \frac{a^{2}}{2\tau} . $$ {#eq:ssm-walk-d}
Nhiều phần tử được thả tại một điểm sẽ lan theo hàm Gauss của @eq:ssm-gauss. @fig:ssm-walk cho thấy điều này với 2000 phần tử mô phỏng, mỗi phần tử đi 1000 bước.

::: figure fig:ssm-walk {fig=f1-10-walk width=1 interactive=ssm-random-walk}
Các bước đi ngẫu nhiên mô phỏng với các bước $\pm 1$. Bên trái, năm bước đi 1000 bước theo số bước, cùng các đường cong $\pm\sqrt{N}$. Bên phải, biểu đồ tần số của các điểm cuối của 2000 bước đi sau 1000 bước, cùng hàm Gauss có độ lệch chuẩn $\sqrt{1000}$.
:::

@fig:ssm-spread vẽ khoảng cách căn quân phương của cùng các phần tử đó theo số bước, trên các trục log-log. Các điểm nằm trên một đường thẳng có độ dốc 0,505, gần với $\frac{1}{2}$. Sau 1000 bước, mô phỏng cho 31,2 so với $\sqrt{1000} = 31.6$. Với 2000 phần tử, giá trị căn quân phương phân tán khoảng 1,6 %, nên hai giá trị khớp nhau. Bảy điểm đến từ cùng các phần tử, nên chúng không độc lập. Như với các số đếm ở @sec:pwl-gutenberg-richter, độ bất định của một phép khớp với các điểm như vậy sẽ quá nhỏ.

::: figure fig:ssm-spread {fig=f1-10-spread width=0.8}
Khoảng cách căn quân phương của 2000 phần tử mô phỏng theo số bước, trên các trục log-log. Đường thẳng có độ dốc $\frac{1}{2}$ của $\sqrt{N}$.
:::

Mỗi bước đi đều gồ ghề và không có hình dạng riêng. Độ lan của nhiều bước đi có một định luật, và định luật đó đến từ cùng một căn bậc hai. Các tập sau dùng lại bước đi ngẫu nhiên, cho các sai số cộng lại và cho chuyển động của các hạt nhỏ trong chất lỏng.

::: check chk:ssm-diffusion
1. Một đám mây thuốc nhuộm có $\sigma = \qty{1}{mm}$ sau 10 phút. Hãy tìm $\sigma$ sau 40 phút.
2. Một miếng thịt bò dày 6 cm được thả vào bể của @ex:ssm-steak. Giữa miếng thịt cần bao lâu để nhận một nửa bước nhảy?
3. Một phần tử đi một bước 1 mm mỗi giây. Hãy tìm $D$, và khoảng cách căn quân phương sau một giờ.
:::
