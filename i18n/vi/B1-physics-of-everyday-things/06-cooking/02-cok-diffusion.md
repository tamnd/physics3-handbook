---
title: Thời gian khuếch tán
source: content/B1-physics-of-everyday-things/06-cooking/02-cok-diffusion.md
source_hash: "2b539915"
translator: agent
reviewed_by: ""
---

Nhiệt đi qua bề mặt miếng bít tết không tới tâm ngay lập tức. Nó làm nóng lớp ngoài trước, rồi lớp ấy truyền một phần nhiệt vào trong. Trong mục này ta theo dõi sự lan chậm đó bằng cân bằng năng lượng. Từ đó ta có một phương trình cho nhiệt độ bên trong thức ăn và một con số duy nhất cho mỗi vật liệu. Ta cũng có một thời gian tăng theo bình phương của kích thước.

## Cân bằng năng lượng của một tấm mỏng

Xét một tấm thức ăn rộng hơn nhiều so với bề dày, để nhiệt chỉ truyền theo bề dày, dọc theo $x$. Cắt ra một lớp mỏng giữa $x$ và $x + \Delta x$, có diện tích $A$ (@fig:cok-slab-balance). Nhiệt đi vào lớp qua một mặt và đi ra qua mặt kia. Phần còn lại làm nóng lớp.

::: figure fig:cok-slab-balance {fig=b1-06-slab-balance width=0.7}
Một lớp mỏng của tấm, giữa $x$ và $x + \Delta x$, có diện tích $A$. Mật độ dòng nhiệt $q(x)$ đi vào qua mặt trái và $q(x + \Delta x)$ đi ra qua mặt phải. Phần chênh lệch ở lại trong lớp và làm nóng nó.
:::

::: derivation der:cok-heat-equation (Phương trình truyền nhiệt)
Lớp có khối lượng $\rho A\,\Delta x$. Trong thời gian $\Delta t$, nhiệt độ của nó tăng thêm $\Delta T$, và theo @eq:cok-heat việc này cần $\rho A\,\Delta x\,c_p\,\Delta T$. Năng lượng đến từ hai mặt, $\bigl(q(x) - q(x + \Delta x)\bigr)A\,\Delta t$. Cho hai lượng này bằng nhau rồi chia cho $A\,\Delta x\,\Delta t$:
$$ \rho c_p\,\frac{\Delta T}{\Delta t} = -\frac{q(x + \Delta x) - q(x)}{\Delta x} . $$
Trong giới hạn lớp mỏng và thời gian ngắn, hai tỉ số trở thành đạo hàm. Nhiệt độ phụ thuộc vào $x$ và $t$, nên ta viết chúng là đạo hàm riêng:
$$ \rho c_p\,\frac{\partial T}{\partial t} = -\frac{\partial q}{\partial x} . $$
Định luật Fourier dọc theo $x$ là $q = -k\,\partial T/\partial x$ (@eq:grd-fourier). Với $k$ không đổi,
$$ \frac{\partial T}{\partial t} = D\,\frac{\partial^2 T}{\partial x^2} , $$ {#eq:cok-heat-equation}
$$ D = \frac{k}{\rho c_p} . $$ {#eq:cok-diffusivity}
:::

@eq:cok-heat-equation là *phương trình truyền nhiệt* một chiều. Nó nói rằng một lớp nóng lên khi các lớp bên cạnh, tính trung bình, nóng hơn nó. Khi đó đường cong $T$ theo $x$ cong lên. Số $D$ là **hệ số khuếch tán nhiệt**. Đơn vị của nó là $\unit{W/(m K)}$ chia cho tích $\unit{kg/m^3}$ với $\unit{J/(kg K)}$, tức là $\unit{m^2/s}$. Phương trình đúng khi $k$, $\rho$ và $c_p$ không đổi theo nhiệt độ hay theo vị trí. Nó cũng đòi hỏi không có nhiệt sinh ra bên trong thức ăn và không có gì chảy. Trong nồi canh, chất lỏng chuyển động và mang nhiệt đi, nên phương trình của vật rắn không áp dụng được.

Vật liệu có $D$ lớn truyền nhiệt đi nhanh và cần ít nhiệt để nóng lên. $k$ lớn làm $D$ lớn, còn $\rho c_p$ lớn, tức nhiệt dung của một đơn vị thể tích lớn, làm $D$ nhỏ.

::: example ex:cok-water-d (Hệ số khuếch tán nhiệt của nước)
Hãy tìm $D$ của nước ở $\qty{20}{°C}$ và ở $\qty{60}{°C}$. Tập dữ liệu `water-properties` cho, ở áp suất một átmốtphe [@lemmon2026]: ở $\qty{20}{°C}$, $k = \qty{0.59801}{W/(m K)}$, $\rho = \qty{998.21}{kg/m^3}$ và $c_p = \qty{4184.1}{J/(kg K)}$; ở $\qty{60}{°C}$, $k = \qty{0.65100}{W/(m K)}$, $\rho = \qty{983.20}{kg/m^3}$ và $c_p = \qty{4185.0}{J/(kg K)}$.

*Ước lượng.* $0{,}6/(1000 \times 4000) = \qty{1.5e-7}{m^2/s}$.

*Lời giải.* Theo @eq:cok-diffusivity, ở $\qty{20}{°C}$,
$$ D = \frac{\qty{0.59801}{W/(m K)}}{\qty{998.21}{kg/m^3} \times \qty{4184.1}{J/(kg K)}} = \qty{1.432e-7}{m^2/s} , $$
và ở $\qty{60}{°C}$, $D = 0{,}65100/(983{,}20 \times 4185{,}0)\ \unit{m^2/s} = \qty{1.582e-7}{m^2/s}$.

*Kiểm tra.* Đơn vị là $\unit{m^2/s}$, như đã tìm ở trên. Từ $\qty{20}{°C}$ tới $\qty{60}{°C}$, độ dẫn nhiệt tăng 9 phần trăm trong khi $\rho c_p$ gần như không đổi, nên $D$ tăng khoảng 10 phần trăm. Thức ăn, phần lớn là nước, có $D$ gần $\qty{1.4e-7}{m^2/s}$.
:::

## Định luật bình phương

Phương trình truyền nhiệt chỉ chứa một con số của vật liệu, $D$, tính bằng $\unit{m^2/s}$. Miếng thức ăn mang tới một độ dài, bề dày $L$ của nó. Từ $D$ và $L$ chỉ có một cách tạo ra thời gian, đó là $L^2/D$. Vậy mọi thời gian trong bài toán, chẳng hạn thời gian để tâm nóng thêm một phần cho trước của bước nhảy nhiệt độ, đều bằng một số thuần túy nhân với
$$ t \sim \frac{L^2}{D} . $$ {#eq:cok-diffusion-time}
Ta gọi $L^2/D$ là **thời gian khuếch tán**. F1 đã gặp định luật này khi ước lượng thời gian nguội của một vật (@eq:scl-cooling). Với miếng bít tết dày $\qty{2}{cm}$ và $D = \qty{1.4e-7}{m^2/s}$, $L^2/D = \qty{2860}{s}$, khoảng 48 phút. Thời gian thật là một phần của số này, và tiểu mục sau sẽ tìm phần đó.

Đơn vị chỉ cho biết còn thiếu một số thuần túy. Phép đổi tỉ lệ cho thấy định luật ngay trong phương trình. Giả sử $T(x, t)$ là nghiệm của @eq:cok-heat-equation. Lập trường nhiệt độ mới $T_s(x, t) = T(x/s, t/s^2)$ với một số $s > 0$. Nó mô tả cùng quá trình nóng lên trên một vật dày gấp $s$ lần, được quan sát chậm đi $s^2$ lần. Theo quy tắc đạo hàm hàm hợp, mỗi đạo hàm theo $t$ mang thêm thừa số $1/s^2$, và mỗi đạo hàm theo $x$ mang thêm $1/s$. Vậy cả hai vế của @eq:cok-heat-equation đều nhận cùng thừa số $1/s^2$, và $T_s$ cũng là nghiệm. Một tấm dày gấp đôi, cùng trạng thái ban đầu và cùng điều kiện ở hai mặt, đi qua đúng các nhiệt độ ấy nhưng chậm hơn bốn lần. Đây là đáp án cho câu hỏi thứ nhất của ô Dự đoán. Nếu quả trứng nhỏ cần 5 phút, quả trứng rộng gấp đôi cần 20 phút.

## Tấm được làm nóng từ hai mặt

Miếng bít tết trong nồi nước là một tấm dày $L$. Lúc đầu mọi chỗ trong nó đều ở $T_0$, và từ $t = 0$ nước giữ cả hai mặt ở $T_\mathrm{s}$. Đặt $\theta = (T - T_\mathrm{s})/(T_0 - T_\mathrm{s})$ là phần bước nhảy nhiệt độ còn phải tới, bằng 1 lúc đầu và bằng 0 lúc cuối. Với $x$ đo từ tâm, nghiệm của @eq:cok-heat-equation là chuỗi
$$ \theta = \sum_{n=0}^{\infty} \frac{4\,(-1)^n}{(2n+1)\pi}\,\cos\frac{(2n+1)\pi x}{L}\,e^{-(2n+1)^2\pi^2 Dt/L^2} . $$ {#eq:cok-slab-series}
Ta nêu nghiệm này mà không chứng minh; nó có được nhờ phương pháp tách biến (math3:N9). Mỗi số hạng là nghiệm của @eq:cok-heat-equation và bằng không ở hai mặt, $x = \pm L/2$, còn lúc $t = 0$ các số hạng cộng lại bằng 1 bên trong tấm. @fig:cok-slab-profiles vẽ $\theta$ ở năm thời điểm.

::: figure fig:cok-slab-profiles {fig=b1-06-slab-profiles width=0.8 interactive=cok-slab}
Nhiệt độ trong một tấm có hai mặt được giữ ở $T_\mathrm{s}$ từ $t = 0$, ở năm thời điểm, theo @eq:cok-slab-series. Trục ngang là vị trí từ mặt này sang mặt kia, tính theo đơn vị $L$. Bước nhảy nhiệt độ tới tâm sau cùng, và các đường cong trở thành những vòm cosin. Trong hình động, các thanh trượt đặt độ dày của miếng bít tết ở @ex:cok-steak và thời gian. Nhiệt độ dọc theo tấm và ở tâm thay đổi theo, cùng với thời điểm tâm đạt $\qty{55}{°C}$ (đường nét đứt).
:::

Các số hạng bậc cao tắt nhanh, vì tốc độ tắt của chúng tăng theo $(2n+1)^2$. Khi tâm đã nóng lên một chút, chỉ còn lại số hạng đầu. Ở tâm, $x = 0$, số hạng này cho $\theta_\mathrm{c} = (4/\pi)\,e^{-\pi^2 Dt/L^2}$. Giải ra thời điểm tâm đạt $T_\mathrm{c}$:
$$ t = \frac{L^2}{\pi^2 D}\,\ln\!\left(\frac{4}{\pi}\,\frac{T_\mathrm{s} - T_0}{T_\mathrm{s} - T_\mathrm{c}}\right) . $$ {#eq:cok-slab-time}
Dạng này đúng khi $\theta_\mathrm{c}$ nhỏ hơn khoảng 0,8. Khi đó số hạng thứ hai nhỏ hơn 1 phần trăm số hạng đầu. Nó đòi hỏi trạng thái ban đầu đồng đều, hai mặt được giữ ở cùng một nhiệt độ cố định, và $D$ không đổi.

::: example ex:cok-steak (Miếng bít tết trong nồi nước)
Một miếng bít tết dày $\qty{2.0}{cm}$ lấy từ tủ lạnh ở $\qty{5}{°C}$ cho vào nồi nước ở $\qty{60}{°C}$. Khi nào tâm của nó đạt $\qty{55}{°C}$? Lấy $D = \qty{1.4e-7}{m^2/s}$, một giá trị mô hình gần với giá trị của nước. Miếng bít tết dày $\qty{4.0}{cm}$ cần bao lâu?

*Ước lượng.* $L^2/(\pi^2 D) \approx 4 \times 10^{-4}/(10 \times 1{,}4 \times 10^{-7})\ \unit{s} \approx \qty{290}{s}$. Lôgarit của $1{,}3 \times 11 \approx 14$ nằm giữa 2 và 3, nên vào khoảng 12 phút.

*Lời giải.* Tỉ số là $(60 - 5)/(60 - 55) = 11$. Theo @eq:cok-slab-time,
$$ t = \frac{(\qty{0.020}{m})^2}{\pi^2 \times \qty{1.4e-7}{m^2/s}}\,\ln\!\left(\frac{4}{\pi} \times 11\right) = \qty{289.5}{s} \times 2.640 = \qty{764}{s} , $$
khoảng $\qty{12.7}{min}$. Miếng dày có $L$ gấp đôi, nên theo định luật bình phương nó cần lâu gấp bốn lần, $\qty{3060}{s}$ hay $\qty{51}{min}$.

*Kiểm tra.* $\theta_\mathrm{c} = 5/55 = 0{,}09$ nhỏ hơn nhiều so với 0,8, nên số hạng đầu là đủ. Đơn vị của $L^2/D$ là giây.
:::

## Bước nhảy nhiệt độ ở bề mặt

Lúc đầu, tâm của một miếng dày chưa cảm nhận được nhiệt. Khi đó lớp được làm nóng gần mỗi mặt không biết miếng thức ăn dày bao nhiêu. Vậy ta có thể coi thức ăn là một nửa không gian, một vật chiếm toàn bộ miền $x > 0$. Nó ở $T_0$ cho tới khi mặt $x = 0$ của nó được giữ ở $T_\mathrm{s}$ từ $t = 0$. Với $\theta$ như trước, nghiệm của @eq:cok-heat-equation là
$$ \theta = \operatorname{erf}\frac{x}{2\sqrt{Dt}} , $$ {#eq:cok-erf}
trong đó $\operatorname{erf}$ là hàm sai số, $\operatorname{erf} z = (2/\sqrt{\pi})\int_0^z e^{-u^2}\,\mathrm{d}u$. Hàm này tăng từ 0 ở $z = 0$ tới gần 1 khi $z$ lớn hơn 2. Ta nêu @eq:cok-erf mà không chứng minh (math3:N9). Phép đổi tỉ lệ của định luật bình phương giải thích dạng của nó. Bài toán không có độ dài riêng thì có nghiệm chỉ phụ thuộc vào $x$ và $t$ qua $x/\sqrt{Dt}$.

@fig:cok-collapse cho thấy kết quả. Một nửa bước nhảy nhiệt độ đã tới chỗ $\operatorname{erf} z = 0{,}5$, tức $z = 0{,}477$, nghĩa là ở độ sâu $x = 0{,}954\sqrt{Dt}$. Với $D = \qty{1.4e-7}{m^2/s}$, độ sâu này là $\qty{2.8}{mm}$ sau một phút, $\qty{8.7}{mm}$ sau mười phút và $\qty{21}{mm}$ sau một giờ. Muốn vào sâu gấp ba, nhiệt cần lâu gấp chín. Vì thế lát mỏng rán chín trong một phút, còn tảng thịt quay cần hàng giờ.

::: figure fig:cok-collapse {fig=b1-06-collapse width=1}
(a) Nhiệt độ gần một mặt được giữ ở $T_\mathrm{s}$ từ $t = 0$, ở năm thời điểm từ $\qty{1}{min}$ tới $\qty{60}{min}$, theo @eq:cok-erf với $D = \qty{1.4e-7}{m^2/s}$. (b) Cũng các giá trị đó, vẽ thành chấm theo $x/\sqrt{Dt}$, rơi lên cùng một đường cong.
:::

## Số liệu về gà tây

Định luật bình phương có đúng với việc nấu thật không? Tập dữ liệu `usda-roasting` chứa thời gian quay gà tây nguyên con ở $\qty{163}{°C}$ ($\qty{325}{°F}$). Các số liệu lấy từ một tờ hướng dẫn an toàn thực phẩm của Bộ Nông nghiệp Hoa Kỳ [@usda2019turkey]. Mỗi hàng cho một khoảng khối lượng và một khoảng thời gian, và ta dùng điểm giữa của mỗi khoảng.

Con gà tây không phải là một tấm, nhưng gà tây các cỡ có hình dạng gần giống nhau. Với các hình đồng dạng, khối lượng tăng theo $L^3$, nên $L \propto m^{1/3}$, và định luật bình phương trở thành
$$ t \propto L^2 \propto m^{2/3} . $$ {#eq:cok-mass-law}
Trên trục lôgarit, đây là một đường thẳng có hệ số góc $2/3$. @fig:cok-turkey vẽ năm hàng của gà tây nguyên con không nhồi. Khớp bình phương tối thiểu $\ln t$ theo $\ln m$ cho hệ số góc $0{,}68 \pm 0{,}05$ và $t = \qty{1.04}{h} \times (m/\unit{kg})^{0{,}68}$.

::: figure fig:cok-turkey {fig=b1-06-turkey width=0.8}
Thời gian quay gà tây nguyên con không nhồi ở $\qty{163}{°C}$ theo khối lượng, trên trục lôgarit. Các chấm là điểm giữa của năm hàng trong bảng của USDA, từ 8 tới 24 pao, tức $\qty{3.6}{kg}$ tới $\qty{10.9}{kg}$ [@usda2019turkey]. Đường liền là đường khớp bình phương tối thiểu, hệ số góc 0,68; đường nét đứt có hệ số góc $2/3$ của @eq:cok-mass-law.
:::

Độ dốc khớp với $2/3$ trong phạm vi độ bất định. Con gà tây nặng gấp đôi cần lâu gấp $2^{2/3} = 1{,}59$ lần, không phải gấp đôi. Sự phù hợp này tốt hơn mức mà mô hình có quyền mong đợi. Lò nướng không giữ bề mặt ở nhiệt độ cố định; không khí nóng đưa nhiệt vào chậm qua một lớp mỏng ở bề mặt. Con gà tây có xương, da và khoang rỗng bên trong, và bảng làm tròn thời gian tới từng mười lăm phút. Các thời gian này chỉ để tham khảo, và tờ hướng dẫn yêu cầu người nấu kiểm tra lúc cuối bằng nhiệt kế.

::: check chk:cok-diffusion
1. Hãy chứng tỏ $k/(\rho c_p)$ có đơn vị $\unit{m^2/s}$.
2. Một tấm dày $\qty{3.0}{cm}$ cần $\qty{20}{min}$ để chín trong nồi nước. Tấm dày $\qty{1.5}{cm}$ cần bao lâu, cùng trạng thái ban đầu và cùng nồi nước?
3. Theo @eq:cok-mass-law, con gà tây $\qty{9}{kg}$ cần lâu hơn con $\qty{6}{kg}$ bao nhiêu?
:::
