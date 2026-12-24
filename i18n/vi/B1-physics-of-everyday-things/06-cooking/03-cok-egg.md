---
title: Luộc trứng
source: content/B1-physics-of-everyday-things/06-cooking/03-cok-egg.md
source_hash: "b30295ac"
translator: agent
reviewed_by: ""
---

Công thức nấu ăn ghi thời gian luộc trứng bằng phút, nhưng thời gian đúng phụ thuộc vào quả trứng và vào căn bếp. Quả trứng là phép thử tốt cho mục trước. Hình dạng của nó đơn giản, bên trong phần lớn là nước, và trạng thái của lòng đỏ cho biết bên trong đã nóng tới đâu. Trong mục này ta tìm thời gian để lòng đỏ còn mềm và để lòng đỏ chín cứng. Sau đó ta xem thời gian ấy thay đổi ra sao theo cỡ trứng, theo việc lấy trứng từ tủ lạnh và theo độ cao của căn bếp.

## Quả trứng mô hình

Quả trứng thật có vỏ, lòng trắng và lòng đỏ, và nó dài hơn rộng. Quả trứng mô hình của ta là một hình cầu làm bằng một chất duy nhất (@fig:cok-egg-model). Ta cho nó khối lượng riêng của nước, $\rho = \qty{1000}{kg/m^3}$, nên quả trứng $\qty{60}{g}$ có bán kính
$$ R = \left(\frac{3m}{4\pi\rho}\right)^{1/3} = \left(\frac{3 \times \qty{0.060}{kg}}{4\pi \times \qty{1000}{kg/m^3}}\right)^{1/3} = \qty{2.43}{cm} . $$
Với lòng đỏ, ta dùng khối lượng các phần trong bảng của USDA. Một quả trứng to $\qty{50}{g}$ khi bỏ vỏ có lòng đỏ $\qty{17}{g}$ và lòng trắng $\qty{33}{g}$ [@usda2019sr]. Lòng đỏ chiếm 34 phần trăm khối lượng. Nếu lòng đỏ là một hình cầu ở tâm với cùng khối lượng riêng, bán kính của nó là $0{,}34^{1/3}R = 0{,}70\,R$.

::: figure fig:cok-egg-model {fig=b1-06-egg-model width=0.85}
(a) Mặt cắt quả trứng, với vỏ, lòng trắng và lòng đỏ. (b) Quả trứng mô hình: một hình cầu bán kính $R$ có khối lượng riêng của nước và cùng một giá trị $D$ ở mọi chỗ. Mép lòng đỏ ở $0{,}70\,R$.
:::

Hệ số khuếch tán nhiệt của mô hình là $D = \qty{1.5e-7}{m^2/s}$. Vega và Mercadé-Prieto cho $\qty{1.41e-7}{m^2/s}$ với lòng trắng, $\qty{1.22e-7}{m^2/s}$ với lòng đỏ và $\qty{1.53e-7}{m^2/s}$ với nước. Trong mô hình quả trứng của chính họ, họ dùng $\qty{1.5e-7}{m^2/s}$ [@vega2011]. Lớp vỏ mỏng và túi khí ở đầu tù được bỏ qua.

## Nhiệt trong hình cầu

Tấm đã cho ta một thời gian rồi, vậy tại sao hình cầu lại cần công thức riêng? Trong hình cầu, nhiệt đi vào từ mọi phía cùng lúc, và các lớp bên trong nhỏ hơn các lớp bên ngoài. Phương trình truyền nhiệt của @sec:cok-diffusion có dạng khác khi nhiệt độ chỉ phụ thuộc vào khoảng cách $r$ tới tâm. Với hình cầu lúc đầu ở $T_0$ và có bề mặt được giữ ở $T_\mathrm{w}$ từ $t = 0$, đặt $\theta = (T - T_\mathrm{w})/(T_0 - T_\mathrm{w})$ như trước, nghiệm là
$$ \theta = \sum_{n=1}^{\infty} 2\,(-1)^{n+1}\,\frac{\sin(n\pi r/R)}{n\pi r/R}\,e^{-n^2 t/\tau} , \qquad \tau = \frac{R^2}{\pi^2 D} . $$ {#eq:cok-sphere-series}
Ta nêu nghiệm này mà không chứng minh (math3:N9). Ở tâm, $r \to 0$, mỗi tỉ số $\sin(n\pi r/R)/(n\pi r/R)$ dần tới 1, và $\theta_\mathrm{c} = 2\sum_n (-1)^{n+1} e^{-n^2 t/\tau}$.

Với quả trứng $\qty{60}{g}$, $\tau = (\qty{0.02429}{m})^2/(\pi^2 \times \qty{1.5e-7}{m^2/s}) = \qty{398}{s}$, tức 6,6 phút. Khi $t$ lớn hơn $\tau$, số hạng thứ hai nhỏ hơn $e^{-3} = 5$ phần trăm số hạng đầu. Khi đó ở tâm chỉ cần số hạng đầu. Đặt $\theta_\mathrm{c} = 2e^{-t/\tau}$ và giải ra thời điểm tâm đạt $T_\mathrm{c}$:
$$ t = \frac{R^2}{\pi^2 D}\,\ln\frac{2\,(T_\mathrm{w} - T_0)}{T_\mathrm{w} - T_\mathrm{c}} . $$ {#eq:cok-egg-time}
@eq:cok-egg-time đúng cho hình cầu có trạng thái ban đầu đồng đều, bề mặt được giữ ở nhiệt độ cố định và $D$ không đổi. Thời gian mà nó cho cũng phải dài hơn $\tau$. @fig:cok-egg-centre so sánh công thức này với toàn bộ chuỗi. Cũng như với tấm, thời gian tăng theo $R^2$; còn các nhiệt độ nằm trong hàm lôgarit.

::: figure fig:cok-egg-centre {fig=b1-06-egg-centre width=0.8}
Nhiệt độ ở tâm quả trứng mô hình $\qty{60}{g}$ trong nước sôi, bắt đầu từ $\qty{4}{°C}$, theo thời gian. Đường liền là toàn bộ chuỗi của @eq:cok-sphere-series, đường nét đứt là số hạng đầu của nó. Hai đường lệch nhau $\qty{3.5}{K}$ ở $t = \tau = \qty{6.6}{min}$ và lệch ít hơn $\qty{0.5}{K}$ sau $1{,}5\tau$.
:::

## Lòng đỏ mềm và lòng đỏ cứng

Các protein của trứng đông lại ở những nhiệt độ khác nhau. Lòng đỏ sánh lại ở gần $\qty{63}{°C}$ tới $\qty{65}{°C}$, và trở nên cứng, bở khi đã đạt khoảng $\qty{85}{°C}$ [@vega2011]. Ta dùng hai quy ước cho mô hình. Quả trứng *luộc lòng đào* khi mép lòng đỏ, ở $r = 0{,}70\,R$, đạt $\qty{63}{°C}$. Lúc đó lòng trắng đã đông còn lòng đỏ bên trong vẫn lỏng. Quả trứng *luộc chín* khi tâm của nó đạt $\qty{85}{°C}$. @fig:cok-egg-profile vẽ nhiệt độ dọc theo quả trứng ở hai thời điểm đó.

::: figure fig:cok-egg-profile {fig=b1-06-egg-profile width=0.85 interactive=cok-egg}
Nhiệt độ dọc theo quả trứng mô hình $\qty{60}{g}$ trong nước sôi, bắt đầu từ $\qty{4}{°C}$, theo khoảng cách tới tâm, tính từ @eq:cok-sphere-series. Đường trên ứng với thời gian luộc chín, $\qty{16.9}{min}$, và đường dưới ứng với thời gian luộc lòng đào, $\qty{4.8}{min}$. Đường nét đứt đánh dấu mép lòng đỏ, còn các đường chấm đánh dấu $\qty{63}{°C}$ và $\qty{85}{°C}$. Trong hình động, các thanh trượt đặt khối lượng quả trứng, nhiệt độ ban đầu của nó và nhiệt độ nước. Thời gian luộc lòng đào tính từ chuỗi đầy đủ, còn thời gian luộc chín tính từ @eq:cok-egg-time, như trong bài. Mặt cắt quả trứng cho thấy chỗ nào đã trên $\qty{63}{°C}$ và trên $\qty{85}{°C}$ ở mỗi thời điểm.
:::

::: example ex:cok-egg-60 (Quả trứng 60 gam)
Một quả trứng $\qty{60}{g}$ được thả vào nước sôi ở $\qty{100}{°C}$. Cần bao lâu để luộc chín nó khi trứng lấy từ tủ lạnh ở $\qty{4}{°C}$, và khi trứng để trong phòng ở $\qty{20}{°C}$?

*Ước lượng.* $\tau$ vào khoảng 7 phút. Tỉ số $2 \times 96/15$ gần bằng 13, lôgarit của nó nằm giữa 2 và 3, nên thời gian nằm giữa 14 và 20 phút.

*Lời giải.* Với trứng lấy từ tủ lạnh, theo @eq:cok-egg-time,
$$ t = \qty{398.4}{s} \times \ln\frac{2 \times (100 - 4)}{100 - 85} = \qty{398.4}{s} \times \ln 12.8 = \qty{398.4}{s} \times 2.549 = \qty{1016}{s} , $$
tức là $\qty{16.9}{min}$. Với trứng để trong phòng, tỉ số là $2 \times 80/15 = 10{,}67$, lôgarit là 2,367, nên $t = \qty{398.4}{s} \times 2{,}367 = \qty{943}{s}$, tức $\qty{15.7}{min}$.

*Kiểm tra.* Cả hai thời gian đều lớn hơn hai lần $\tau$, nên số hạng đầu là đủ; toàn bộ chuỗi cho cùng kết quả, sai lệch không quá một giây. Thời gian luộc lòng đào là $\qty{4.8}{min}$ với trứng từ tủ lạnh và $\qty{3.8}{min}$ với trứng trong phòng. Các thời gian này cần toàn bộ chuỗi, vì mép lòng đỏ đạt $\qty{63}{°C}$ trước thời điểm $t = \tau$.
:::

Vậy bắt đầu ở nhiệt độ phòng giúp tiết kiệm 1,2 phút khi luộc chín, tức 7 phần trăm thời gian. Khi luộc lòng đào, nó tiết kiệm 1,0 phút, tức một phần năm thời gian. Nhiệt độ ban đầu quan trọng nhất khi thời gian ngắn. Đây là đáp án cho câu hỏi thứ hai của ô Dự đoán.

## Trứng to và trứng nhỏ

Trứng được bán theo cỡ, từ khoảng $\qty{45}{g}$ tới $\qty{70}{g}$. Các quả trứng có hình dạng gần giống nhau, nên theo @eq:cok-mass-law thời gian tăng theo $m^{2/3}$. @fig:cok-egg-mass vẽ thời gian luộc chín và luộc lòng đào của mô hình với năm khối lượng. Với trứng từ tủ lạnh, thời gian luộc chín tăng từ $\qty{14.0}{min}$ ở $\qty{45}{g}$ lên $\qty{18.8}{min}$ ở $\qty{70}{g}$. Quả trứng nặng hơn 40 phần trăm cần thời gian dài gấp $1{,}4^{2/3} = 1{,}25$ lần.

::: figure fig:cok-egg-mass {fig=b1-06-egg-mass width=0.8}
Thời gian luộc chín và luộc lòng đào của quả trứng mô hình theo khối lượng của nó, tính từ @eq:cok-sphere-series. Nước sôi ở $\qty{100}{°C}$, và quả trứng bắt đầu ở $\qty{4}{°C}$ (đường liền) hoặc ở $\qty{20}{°C}$ (đường nét đứt).
:::

## Luộc trứng trên núi

Nước sôi khi áp suất hơi của nó bằng áp suất không khí. Trên núi, áp suất không khí thấp hơn, nên nước sôi ở nhiệt độ thấp hơn. Trên đỉnh Phan Xi Păng, ở độ cao $\qty{3143}{m}$, điểm cao nhất của Việt Nam, khí quyển chuẩn cho áp suất $\qty{68.9}{kPa}$ [@ussa1976]. Đường cong bão hoà của nước trong tập dữ liệu `water-properties` cho nhiệt độ sôi ở áp suất này là $\qty{89.5}{°C}$ [@lemmon2026]. @fig:cok-fansipan vẽ nhiệt độ sôi theo độ cao.

::: figure fig:cok-fansipan {fig=b1-06-fansipan width=0.8}
Nhiệt độ sôi của nước theo độ cao so với mực nước biển. Nó được tính từ áp suất của khí quyển chuẩn [@ussa1976] và đường cong bão hoà của nước [@lemmon2026]. Chấm đánh dấu đỉnh Phan Xi Păng, $\qty{3143}{m}$ và $\qty{89.5}{°C}$.
:::

::: example ex:cok-fansipan (Luộc chín trứng trên Phan Xi Păng)
Quả trứng của @ex:cok-egg-60, bắt đầu từ $\qty{4}{°C}$, cần bao lâu để luộc chín trên đỉnh Phan Xi Păng?

*Ước lượng.* Nước nguội hơn $\qty{10.5}{K}$, nên chỉ cao hơn nhiệt độ cần đạt $\qty{4.5}{K}$, so với $\qty{15}{K}$ ở mực nước biển. Lôgarit tăng, và thời gian cũng tăng theo.

*Lời giải.* Theo @eq:cok-egg-time với $T_\mathrm{w} = \qty{89.5}{°C}$,
$$ t = \qty{398.4}{s} \times \ln\frac{2 \times (89.5 - 4)}{89.5 - 85} = \qty{398.4}{s} \times \ln 38.0 = \qty{398.4}{s} \times 3.638 = \qty{1449}{s} , $$
tức là $\qty{24.2}{min}$, lâu hơn 43 phần trăm so với ở mực nước biển.

*Kiểm tra.* Thời gian lớn hơn $\tau$, nên số hạng đầu dùng được. Đáp án nhạy với nhiệt độ đông. Khi $T_\mathrm{c}$ gần $T_\mathrm{w}$, lôgarit tăng không giới hạn, và trong nước sôi dưới $\qty{85}{°C}$ thì tâm không bao giờ đạt $\qty{85}{°C}$. Trứng lòng đào bị ảnh hưởng ít hơn, $\qty{6.0}{min}$ so với $\qty{4.8}{min}$.
:::

Mô hình có giới hạn. Nó giữ bề mặt ở nhiệt độ của nước, trong khi quả trứng lạnh trước hết làm nguội nước quanh nó. Nó bỏ qua vỏ, và cho lòng trắng và lòng đỏ cùng một giá trị $D$. Vega và Mercadé-Prieto dùng các nồi nước từ $\qty{60}{°C}$ tới $\qty{70}{°C}$. Ở đó quả trứng nóng lên nhanh hơn dự đoán của mô hình dẫn nhiệt dùng hệ số khuếch tán của lòng trắng [@vega2011]. Một mô hình kiểu này cho các xu hướng, tức $R^2$, hàm lôgarit và nhiệt độ sôi, tốt hơn là cho số phút. Quy ước ta chọn cũng quan trọng. Nhiều công thức luộc chín trứng lấy từ tủ lạnh trong 10 tới 12 phút. Trong mô hình, tâm của nó khi đó ở khoảng $\qty{58}{°C}$ tới $\qty{69}{°C}$, lúc lòng đỏ mới bắt đầu đông. Quy ước $\qty{85}{°C}$ của ta cho quả trứng chín cứng hơn mức phần lớn người nấu muốn.

::: check chk:cok-egg
1. Quả trứng mô hình $\qty{60}{g}$ có $\tau = \qty{398}{s}$. $\tau$ của quả trứng $\qty{30}{g}$ cùng hình dạng bằng bao nhiêu?
2. Theo @eq:cok-egg-time, quả trứng $\qty{60}{g}$ cần bao lâu để tâm đạt $\qty{70}{°C}$, bắt đầu từ $\qty{4}{°C}$ trong nước ở $\qty{100}{°C}$?
3. Vì sao bắt đầu ở nhiệt độ phòng làm thời gian luộc lòng đào giảm một phần lớn hơn so với thời gian luộc chín?
:::
