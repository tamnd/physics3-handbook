---
title: Dòng chảy chậm
source: content/B1-physics-of-everyday-things/08-water-at-small-scales/04-srf-viscosity.md
source_hash: "47c9fa30"
translator: agent
reviewed_by: ""
---

Nhúng một cái thìa vào mật ong và một cái khác vào nước, rồi giữ cả hai phía trên một cái đĩa. Nước rời thìa trong chốc lát, thành từng giọt. Mật ong treo thành một sợi mảnh dần, và phải nhiều giây sau mới đứt. Khối lượng riêng của mật ong chỉ lớn hơn của nước khoảng bốn mươi phần trăm, nên trọng lượng không giải thích được sự khác biệt. Có cái gì đó bên trong mật ong cản lại chính dòng chảy. Đó là gì, và vì sao nó chi phối cuộc sống của những sinh vật bơi nhỏ nhất?

## Các lớp trượt lên nhau

Hãy hình dung một chất lỏng như một chồng lớp mỏng, như các trang của một cuốn sách nằm phẳng. Khi chất lỏng chảy, các lớp trượt lên nhau. Mỗi lớp kéo lê các lớp bên cạnh, như hai tờ giấy cọ vào nhau khi bạn trượt tờ này trên tờ kia. Lực cản này bên trong một chất lỏng là *độ nhớt* của nó.

Cách gọn nhất để đo nó là dùng hai tấm phẳng với một lớp chất lỏng mỏng ở giữa (@fig:srf-layers). Giữ tấm dưới đứng yên và kéo tấm trên sang ngang với tốc độ $v$. Chất lỏng chạm vào mỗi tấm chuyển động cùng tấm ấy, và ở giữa tốc độ tăng đều từ $0$ tới $v$. Muốn tấm trên tiếp tục chuyển động, bạn phải kéo nó. Lực tăng theo diện tích $A$ và theo tốc độ của tấm, và giảm khi khe $d$ rộng ra:
$$ F = \frac{\eta A v}{d} . $$ {#eq:srf-viscosity}
Thừa số $\eta$ là độ nhớt của chất lỏng, tính bằng pascal giây. $\eta$ lớn nghĩa là một chất lỏng sánh và chảy chậm.

::: figure fig:srf-layers {fig=b1-08-layers width=0.7}
Một chất lỏng nằm giữa một tấm đứng yên và một tấm bị kéo sang ngang với tốc độ $v$ bởi lực $F$. Các mũi tên chỉ tốc độ của chất lỏng ở mỗi độ cao. Tốc độ tăng đều từ không ở tấm dưới tới $v$ ở tấm trên, qua khe $d$.
:::

@tbl:srf-viscosity cho một vài giá trị. Các giá trị của nước lấy từ bộ dữ liệu `water-properties` [@lemmon2026; @huber2009]. Các giá trị còn lại là điển hình: mật ong và dầu thay đổi từ lọ này sang lọ khác, và theo nhiệt độ.

| Chất lưu | $\eta$ (Pa s) |
| --- | --- |
| không khí, 20 °C | 1,81e-5 |
| nước, 0 °C | 1,79e-3 |
| nước, 20 °C | 1,00e-3 |
| nước, 60 °C | 4,66e-4 |
| nước, 100 °C | 2,82e-4 |
| dầu ô liu, 20 °C | khoảng 0,08 |
| glixerin, 20 °C | khoảng 1,4 |
| mật ong, 20 °C | khoảng 10 |

: Độ nhớt của một số chất lưu. Các hàng của nước đọc từ phần trích `water-surface.csv`; các hàng khác là giá trị điển hình. {#tbl:srf-viscosity}

Mật ong nhớt gấp mười nghìn lần nước, nhưng chỉ nặng hơn khoảng bốn mươi phần trăm. Vậy một lọ mật ong sánh chứ không nặng. Chính nước cũng loãng đi khi ấm lên: từ $\qty{20}{°C}$ tới $\qty{60}{°C}$ độ nhớt của nó giảm 2,15 lần. Nước nóng chảy nhanh hơn qua giấy lọc cà phê và vào các sợi của một miếng vải bẩn.

## Khi độ nhớt thắng

Một người bơi ngừng đạp chân vẫn lướt thêm một thân người hay hơn. Một con vi khuẩn ngừng quẫy đuôi thì dừng ngay lập tức. Cả hai chuyển động trong cùng một thứ nước. Sự khác biệt nằm ở một con số duy nhất, so sánh lực đẩy của nước đang chuyển động với lực cản của độ nhớt.

Một vật kích thước $L$ chuyển động với tốc độ $v$ qua một chất lưu khối lượng riêng $\rho$ phải đẩy chất lưu dạt sang bên. Lực đẩy ấy tăng như $\rho v^2$. Lực cản nhớt lên vật tăng như $\eta v/L$, giống lực của @eq:srf-viscosity trên mỗi mét vuông. Tỉ số của chúng là *số Reynolds*,
$$ \mathrm{Re} = \frac{\rho v L}{\eta} . $$ {#eq:srf-reynolds}
Năm 1883 Reynolds tìm ra rằng tỉ số này quyết định khi nào dòng chảy trong một ống chuyển từ êm sang cuộn xoáy [@reynolds1883]. Khi $\mathrm{Re}$ lớn, lực đẩy của chất lưu chi phối, và vật lướt tiếp. Khi $\mathrm{Re}$ nhỏ hơn hẳn 1, độ nhớt chi phối, và vật dừng ngay khi nó ngừng đẩy.

::: example ex:srf-reynolds (Một người bơi và một con vi khuẩn)
Hãy tìm số Reynolds của một người bơi dài $\qty{2.0}{m}$ chuyển động với $\qty{1.5}{m/s}$, và của một con vi khuẩn dài $\qty{2.0}{µm}$ bơi với $\qty{30}{µm/s}$. Lấy nước ở $\qty{20}{°C}$, với $\eta = \qty{1.00e-3}{Pa.s}$.

*Ước lượng.* Với nước, $\rho/\eta$ vào khoảng $10^6$ giây trên mỗi mét vuông. Người bơi có $vL$ khoảng $\qty{3}{m^2/s}$, còn vi khuẩn khoảng $\qty{6e-11}{m^2/s}$.

*Lời giải.* Theo @eq:srf-reynolds, với người bơi
$$ \mathrm{Re} = \frac{\qty{998.2}{kg/m^3} \times \qty{1.5}{m/s} \times \qty{2.0}{m}}{\qty{1.00e-3}{Pa.s}} = 3.0 \times 10^{6} , $$
và với vi khuẩn
$$ \mathrm{Re} = \frac{\qty{998.2}{kg/m^3} \times \qty{3.0e-5}{m/s} \times \qty{2.0e-6}{m}}{\qty{1.00e-3}{Pa.s}} = 6.0 \times 10^{-5} . $$

*Kiểm tra.* Hai con số khác nhau $5 \times 10^{10}$ lần. Với người bơi, độ nhớt gần như không đáng kể. Với vi khuẩn, lực đẩy của nước gần như không đáng kể.
:::

@fig:srf-reynolds đặt hai trường hợp này cạnh những sinh vật bơi và bay khác. Một con cá nhỏ dài $\qty{5}{cm}$ bơi với $\qty{10}{cm/s}$ có $\mathrm{Re}$ gần 5000. Một con ong dài $\qty{1}{cm}$ bay với $\qty{3}{m/s}$ trong không khí có $\mathrm{Re}$ gần 2000. Một giọt sương mù rơi trong không khí có $\mathrm{Re}$ gần 0,02. Purcell gọi thế giới dưới $\mathrm{Re} = 1$ là "sự sống ở số Reynolds thấp" [@purcell1977]. Ở đó, một con sò điệp chỉ biết mở rồi khép vỏ thì không đi tới đâu: mỗi nhịp lại xóa đi nhịp trước.

::: figure fig:srf-reynolds {fig=b1-08-reynolds width=0.85}
Số Reynolds của một con vi khuẩn, một giọt sương mù đang rơi, một con ong, một con cá nhỏ và một người bơi. Trục lôgarit chạy từ $10^{-5}$ tới $10^{7}$. Dưới $\mathrm{Re} = 1$ độ nhớt chi phối. Trên khoảng 1000, lực đẩy của chất lưu đang chuyển động chi phối.
:::

Một con vi khuẩn lướt được bao xa? Coi nó là một hình cầu bán kính $\qty{1}{µm}$ chuyển động với $\qty{30}{µm/s}$. Lực cản ở phần sau cho nó thời gian dừng $2\rho r^2/(9\eta) = \qty{0.22}{µs}$ (@exr:srf-coast). Trong thời gian ấy nó đi được $\qty{6.7e-12}{m}$, nhỏ hơn kích thước của một nguyên tử.

## Định luật Stokes

Thả một hạt cát mịn vào một cốc nước. Nó chìm với một tốc độ đều và chậm, và một giọt sương mù trong không khí cũng vậy. Trong cả hai trường hợp, trọng lượng được cân bằng bởi một lực cản phụ thuộc vào độ nhớt. Năm 1851 Stokes tính ra lực cản này cho một hình cầu bán kính $r$ chuyển động chậm với tốc độ $v$ [@stokes1851]:
$$ F = 6\pi\eta r v . $$ {#eq:srf-stokes}
Đây là định luật Stokes. Nó đúng khi số Reynolds, tính với đường kính $2r$, nhỏ hơn hẳn 1. Khi đó lực cản tăng tỉ lệ với tốc độ, chứ không theo bình phương tốc độ như với một quả bóng bị đá bay trong không khí.

Một hình cầu rơi trong chất lưu tăng tốc cho tới khi lực cản và lực nổi cùng nhau cân bằng trọng lượng của nó. Gọi khối lượng riêng của hình cầu là $\rho_\mathrm{s}$ và của chất lưu là $\rho_\mathrm{f}$. Trọng lượng trừ lực nổi là $\tfrac{4}{3}\pi r^3(\rho_\mathrm{s} - \rho_\mathrm{f})g$. Cho nó bằng lực cản của @eq:srf-stokes, ta được tốc độ giới hạn
$$ v_\mathrm{t} = \frac{2(\rho_\mathrm{s} - \rho_\mathrm{f})g r^2}{9\eta} . $$ {#eq:srf-terminal}
Tốc độ tăng theo bình phương của bán kính. Một giọt rộng gấp mười lần rơi nhanh gấp một trăm lần, chừng nào định luật còn đúng.

::: example ex:srf-fog-drop (Một giọt sương mù)
Một giọt sương mù có bán kính $\qty{10}{µm}$. Hãy tìm tốc độ giới hạn của nó trong không khí ở $\qty{20}{°C}$, với $\eta = \qty{1.81e-5}{Pa.s}$ và khối lượng riêng $\qty{1.20}{kg/m^3}$. Kiểm tra rằng định luật Stokes đúng.

*Ước lượng.* $g r^2/\eta$ bằng $10 \times 10^{-10}/(2 \times 10^{-5}) = 5 \times 10^{-5}$ theo đơn vị SI. Nhân với $2\rho/9$, khoảng 200, ta được khoảng một xentimét mỗi giây.

*Lời giải.* Theo @eq:srf-terminal,
$$ v_\mathrm{t} = \frac{2 \times (\qty{998.2}{kg/m^3} - \qty{1.20}{kg/m^3}) \times \qty{9.81}{m/s^2} \times (\qty{1.0e-5}{m})^2}{9 \times \qty{1.81e-5}{Pa.s}} = \qty{0.0120}{m/s} . $$
Số Reynolds tính với đường kính là
$$ \mathrm{Re} = \frac{\qty{1.20}{kg/m^3} \times \qty{0.0120}{m/s} \times \qty{2.0e-5}{m}}{\qty{1.81e-5}{Pa.s}} = 0.016 , $$
nhỏ hơn hẳn 1, nên định luật đúng.

*Kiểm tra.* Với $\qty{1.20}{cm/s}$, giọt cần 83 giây để rơi một mét. Một luồng khí bốc lên nhẹ nhất cũng giữ được nó, và vì thế sương mù đọng lại trong thung lũng.
:::

@fig:srf-terminal so sánh @eq:srf-terminal với các tốc độ mà Gunn và Kinzer đo được cho các giọt nước trong không khí lặng [@gunn1949]. Định luật khớp với những giọt nhỏ nhất. Một hạt mưa bán kính $\qty{1}{mm}$ rơi với $\qty{6.49}{m/s}$, trong khi định luật Stokes cho $\qty{120}{m/s}$. Số Reynolds của nó trong không khí gần 860, và ở đó lực cản tăng gần như theo bình phương tốc độ.

::: figure fig:srf-terminal {fig=b1-08-terminal width=0.85}
Tốc độ giới hạn của các giọt nước trong không khí lặng theo bán kính của chúng, trên các trục lôgarit. Các chấm là số đo của @gunn1949, và đường thẳng là định luật Stokes, @eq:srf-terminal. Giọt sương mù của @ex:srf-fog-drop được đánh dấu. Trên bán kính khoảng $\qty{0.05}{mm}$, các giọt rơi chậm hơn định luật.
:::

Trong nước, cùng định luật ấy phân loại các hạt theo kích thước. Một hạt phù sa bằng thạch anh bán kính $\qty{10}{µm}$, khối lượng riêng $\qty{2650}{kg/m^3}$, chìm với $\qty{0.36}{mm/s}$. Nó rơi $\qty{10}{cm}$ trong khoảng năm phút. Một hạt đất sét bán kính $\qty{1}{µm}$ chìm chậm hơn một trăm lần và mất gần tám giờ. Vì thế nước sông đục để trong cốc sẽ trong dần qua một ngày. Các hạt thô lắng ở đáy, còn các hạt mịn nằm bên trên.

Cùng định luật ấy đo được độ nhớt. Một viên bi thép bán kính $\qty{1.0}{mm}$ rơi trong glixerin với khoảng $\qty{1}{cm/s}$, và thời gian nó đi giữa hai vạch cho $\eta$ (@exr:srf-falling-ball). Trong mật ong viên bi sẽ chậm hơn khoảng bảy lần. Mật ong giữ nó lại bằng độ nhớt, không phải bằng trọng lượng.

::: check chk:srf-viscosity
1. Một tấm $\qty{0.010}{m^2}$ trượt với $\qty{2.0}{cm/s}$ trên một lớp dầu ô liu dày $\qty{0.50}{mm}$. Với $\eta = \qty{0.08}{Pa.s}$, nó cần một lực bao nhiêu?
2. Theo @eq:srf-terminal, một giọt sương mù bán kính $\qty{20}{µm}$ rơi nhanh hơn một giọt $\qty{10}{µm}$ bao nhiêu lần?
3. Một hạt phù sa chìm nhanh hơn trong nước ở $\qty{60}{°C}$ hay ở $\qty{20}{°C}$? Nhanh hơn bao nhiêu lần, nếu các khối lượng riêng giữ nguyên?
:::
