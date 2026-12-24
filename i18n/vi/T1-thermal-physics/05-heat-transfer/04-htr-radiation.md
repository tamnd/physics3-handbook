---
title: Bức xạ
source: content/T1-thermal-physics/05-heat-transfer/04-htr-radiation.md
source_hash: "bd909927"
translator: agent
reviewed_by: ""
---

Ngồi bên đống lửa trại trong một đêm lạnh, mặt bạn nóng rát còn lưng thì buốt. Không khí giữa bạn và đống lửa cũng lạnh như không khí sau lưng. Bây giờ có ai đó đi ngang qua trước ngọn lửa. Trong khoảnh khắc, hơi nóng trên mặt biến mất, như thể có người tắt đèn. Không luồng khí nào bắt đầu và dừng lại nhanh đến thế. Hơi nóng này đến thẳng từ đám than hồng, theo đường thẳng, như ánh sáng.

## Mọi vật đều phát sáng

Nó đúng là ánh sáng, nhưng thuộc loại mắt không nhìn thấy.

::: definition def:htr-radiation (Bức xạ nhiệt)
**Bức xạ nhiệt** là bức xạ điện từ mà một vật phát ra do nhiệt độ của nó. Bức xạ mang năng lượng ra khỏi vật, và không cần môi trường vật chất nào để truyền đi. Truyền nhiệt bằng bức xạ là phần năng lượng còn lại sau khi các vật có nhiệt độ khác nhau trao đổi với nhau theo cách này.
:::

Bạn cũng phát ra bức xạ, và cái ghế, bức tường hay viên đá trong ngăn đông cũng thế. Một bề mặt phát ra bao nhiêu là tùy nhiệt độ của nó và tùy nó làm bằng gì. Định luật Stefan-Boltzmann, được phát biểu và kiểm tra ở Q1 (@law:bbr-stefan), cho công suất rời khỏi mỗi mét vuông:
$$ M = \varepsilon \sigma T^4 , \qquad \sigma = \const{sigma} . $$ {#eq:htr-stefan}
Ở đây $T$ là nhiệt độ tuyệt đối. *Hệ số phát xạ* $\varepsilon$ là một số từ 0 đến 1. Vật đen có $\varepsilon = 1$, và ở cùng nhiệt độ thì không vật nào phát ra nhiều hơn. Một bức tường ở \qty{20}{°C} với $\varepsilon = 1$ sẽ phát ra \qty{419}{W/m^2}, suốt ngày đêm. Sao nó không nguội đi ngay? Vì các bức tường khác gửi lại cho nó đúng chừng ấy.

Mỗi mét vuông bề mặt Mặt Trời phát ra gấp khoảng 150000 lần một mét vuông tường. Hai nguồn còn khác nhau ở loại ánh sáng (@fig:htr-spectra). Đỉnh của Mặt Trời nằm ở bước sóng \qty{0.50}{\micro m}, giữa vùng ánh sáng nhìn thấy. Vật ở \qty{20}{°C} có đỉnh gần \qty{10}{\micro m}, sâu trong vùng hồng ngoại. Hầu như không có bước sóng nào chung cho cả hai. Vì vậy màu của một vật cho biết rất ít về hệ số phát xạ của nó ở nhiệt độ phòng. Sơn trắng hắt trả ánh nắng Mặt Trời, thế mà trong vùng hồng ngoại nó gần như đen.

::: figure fig:htr-spectra {fig=t1-05-spectra width=0.9}
Bức xạ của vật đen ở \qty{5772}{K}, nhiệt độ bề mặt Mặt Trời, và ở \qty{20}{°C}. Trục bước sóng là trục lôgarit, và mỗi đường cong được co giãn theo đỉnh của chính nó. Dải màu đánh dấu ánh sáng nhìn thấy.
:::

| Bề mặt | $\varepsilon$ | Bề mặt | $\varepsilon$ |
| --- | --- | --- | --- |
| nước | 0,96 | gạch đỏ | 0,93 |
| giấy trắng | 0,95 đến 0,98 | gỗ | 0,80 đến 0,90 |
| thủy tinh | 0,94 | sắt gỉ | 0,61 đến 0,85 |
| sơn trắng | 0,89 đến 0,97 | thép không gỉ đánh bóng | 0,07 đến 0,17 |
| sơn đen bóng | 0,90 | đồng đánh bóng | 0,02 |

Bảng này cho hệ số phát xạ gần nhiệt độ phòng [@lienhard2024, Table 10.1]. Trong vùng hồng ngoại, hầu hết mọi thứ trong nhà đều gần như đen. Ngoại lệ lớn duy nhất là kim loại trần, sáng bóng. Theo định luật Kirchhoff (@law:bbr-kirchhoff), ở mỗi bước sóng, bề mặt phát ra được bao nhiêu phần so với vật đen thì cũng hấp thụ bấy nhiêu phần. Vậy kim loại sáng bóng phát ra ít mà cũng nhận vào ít. Phần còn lại nó phản xạ, và nó là tấm gương đối với nhiệt.

## Dòng nhiệt tổng cộng

Một vật trong phòng vừa cho vừa nhận cùng một lúc. Vật có diện tích $A$, hệ số phát xạ $\varepsilon$ và nhiệt độ $T_\mathrm{s}$. Các bức tường quanh nó rộng và ở nhiệt độ $T_\mathrm{w}$. Khi ấy căn phòng đầy bức xạ của vật đen ở $T_\mathrm{w}$, và vật hấp thụ phần $\varepsilon$ của bức xạ đó. Dòng nhiệt ra khỏi vật là hiệu của hai phần,
$$ \Phi = \varepsilon \sigma A \left(T_\mathrm{s}^4 - T_\mathrm{w}^4\right) . $$ {#eq:htr-radiation}
Cả hai nhiệt độ phải tính bằng kelvin, vì lũy thừa bậc bốn không cho phép chọn một điểm không khác. Công thức cần các bức tường lớn so với vật, và một hệ số phát xạ chung cho mọi bước sóng đáng kể. Trong hầu hết các căn phòng, cả hai điều kiện đều thỏa mãn.

Các lũy thừa bậc bốn đứng cạnh những hiệu đơn giản của @eq:htr-fourier và @eq:htr-convection thì khá bất tiện. Nhưng trong phòng, hai nhiệt độ gần nhau, nên ta làm được tốt hơn.

::: derivation der:htr-linear (Hệ số truyền nhiệt bức xạ)
Viết hiệu của hai lũy thừa bậc bốn thành tích, $T_\mathrm{s}^4 - T_\mathrm{w}^4 = (T_\mathrm{s} - T_\mathrm{w})(T_\mathrm{s} + T_\mathrm{w})(T_\mathrm{s}^2 + T_\mathrm{w}^2)$. Gọi $T_\mathrm{m}$ là trung bình của hai nhiệt độ. Thừa số thứ hai bằng $2T_\mathrm{m}$. Khi hai nhiệt độ chênh nhau ít, thừa số thứ ba gần bằng $2T_\mathrm{m}^2$. Vậy
$$ \Phi \approx h_\mathrm{r} A\,(T_\mathrm{s} - T_\mathrm{w}) , \qquad h_\mathrm{r} = 4\varepsilon\sigma T_\mathrm{m}^3 . $$ {#eq:htr-linear}
:::

::: lean der:htr-linear
Lean kiểm tra phần đại số của phép suy ra này với $T_\mathrm{m} \ne 0$. Nó chỉ ra rằng thông lượng đúng bằng $h_\mathrm{r} A(T_\mathrm{s} - T_\mathrm{w})$ nhân với $1 + \bigl((T_\mathrm{s} - T_\mathrm{w})/(2T_\mathrm{m})\bigr)^2$. Vậy độ lớn của phần bị bỏ đi ở đây là chính xác, không phải ước lượng.
:::

Vậy gần nhiệt độ phòng, bức xạ cư xử như đối lưu, với hệ số $h_\mathrm{r}$. Với $\varepsilon = 0{,}9$ và $T_\mathrm{m} = \qty{293}{K}$, hệ số này là \qty{5.1}{W/(m^2 K)}. Cộng thêm \qty{2.5}{W/(m^2 K)} của không khí cạnh tường, ta được \qty{7.6}{W/(m^2 K)}. Nghịch đảo của nó là \qty{0.13}{m^2 K/W}, nhiệt trở mà người làm nhà dùng cho mặt tường trong nhà. Ở @sec:htr-conduction ta đã mượn con số ấy, và giờ ta biết trong đó có gì: hai phần ba là bức xạ, một phần ba là đối lưu.

::: example ex:htr-cold-wall (Tường lạnh trong phòng ấm)
Bạn ngồi trong căn phòng có không khí ở \qty{20}{°C}. Mặt ngoài quần áo của bạn ở \qty{27}{°C}, với $\varepsilon = 0{,}95$, và \qty{1.6}{m^2} của nó hướng về các bức tường. Cả ba là giá trị mô hình. Bạn mất bao nhiêu nhiệt do bức xạ nếu tường ở \qty{20}{°C}, và bao nhiêu nếu đó là gạch trần ở \qty{12}{°C}?

*Giải.* Tính bằng kelvin, quần áo ở \qty{300.15}{K} và bức tường ấm hơn ở \qty{293.15}{K}. Theo @eq:htr-radiation,
$$ \Phi = 0.95 \times \const{sigma} \times \qty{1.6}{m^2} \times \left(300.15^4 - 293.15^4\right)\,\unit{K^4} = \qty{63}{W} . $$
Với tường ở \qty{285.15}{K}, cũng công thức ấy cho \qty{130}{W}.

*Kiểm tra.* Trong trường hợp đầu, dạng tuyến tính có $T_\mathrm{m} = \qty{296.65}{K}$. Khi đó $h_\mathrm{r} = \qty{5.6}{W/(m^2 K)}$, và $5{,}6 \times 1{,}6 \times 7 = \qty{63}{W}$, vẫn như trên. Không khí trong hai phòng như nhau, vậy mà tường lạnh hơn lấy đi gấp đôi. Cơ thể lúc nghỉ chỉ sinh ra khoảng \qty{100}{W}, nên bạn run lên giữa không khí \qty{20}{°C}. Đó là lí do ngôi nhà cũ có thể vẫn lạnh dù lò sưởi đang bật.
:::

Với những vật nóng hơn, lũy thừa bậc bốn bỏ xa đường thẳng (@fig:htr-pan). Chảo sắt phủ lớp ôxit đen mờ có $\varepsilon = 0{,}94$. Ở \qty{200}{°C}, mỗi mét vuông của nó phát ra nhiều hơn nhận vào \qty{2280}{W}. Đường thẳng khớp ở \qty{20}{°C} chỉ cho chưa tới một nửa số đó. Chảo thép đánh bóng ở cùng nhiệt độ, với $\varepsilon = 0{,}10$, chỉ phát ra \qty{240}{W}. Nó giữ nhiệt lâu hơn, còn bàn tay để bên cạnh thì hầu như không thấy nóng.

::: figure fig:htr-pan {fig=t1-05-pan width=0.85}
Công suất tổng cộng mà mỗi mét vuông chảo nóng bức xạ vào căn bếp ở \qty{20}{°C}, theo nhiệt độ của chảo. Đường đứt nét là dạng tuyến tính của @eq:htr-linear cho chảo đen, với $T_\mathrm{m} = \qty{293}{K}$.
:::

*Phích nước* dùng chính tấm gương ấy. Chân không giữa hai lớp vỏ chặn dẫn nhiệt và đối lưu, nhưng bức xạ dễ dàng vượt qua chân không. Với hai vách song song cùng hệ số phát xạ $\varepsilon$, mật độ dòng nhiệt tổng cộng là $\sigma(T_1^4 - T_2^4)/(2/\varepsilon - 1)$, như @exr:htr-shield suy ra. Khi bên trong là nước nóng \qty{95}{°C} và căn phòng ở \qty{20}{°C}, vách có $\varepsilon = 0{,}95$ sẽ cho qua \qty{564}{W/m^2}. Kim loại sáng bóng với $\varepsilon = 0{,}10$ chỉ cho qua \qty{33}{W/m^2}.

## Nhiệt kế không cần chạm

Chĩa *nhiệt kế hồng ngoại* vào cái nồi, bấm nút, và một con số hiện ra. Bên trong, thấu kính gom tia hồng ngoại từ một đốm nhỏ vào cảm biến. Máy đổi công suất thành nhiệt độ bằng định luật Stefan-Boltzmann, nhưng nó không thể biết hệ số phát xạ. Nhà sản xuất đặt sẵn giá trị này, thường là 0,95. Với nước, da, thức ăn, gỗ và sơn thì như thế là đủ gần.

Kim loại sáng bóng thì đánh lừa được nó. Lấy chiếc chảo thép đánh bóng có $\varepsilon = 0{,}10$, đựng nước ở \qty{80}{°C}. Chảo chỉ phát ra một phần mười so với vật đen. Chín phần mười còn lại đi vào thấu kính là bức xạ của căn bếp, do chảo phản xạ (@fig:htr-ir-thermometer). Trong mô hình đơn giản của ta, với $T^4$ trên mọi bước sóng, máy đặt ở 0,95 chỉ \qty{28}{°C}. Nhìn số ấy, bạn sẽ đặt tay lên chảo. Cách chữa chẳng tốn gì: dán một mẩu băng giấy lên kim loại rồi đo băng giấy, hoặc đo chính mặt nước.

::: figure fig:htr-ir-thermometer {fig=t1-05-ir-thermometer width=0.95}
Nhiệt kế hồng ngoại đo một chảo thép đựng nước nóng \qty{80}{°C}. (a) Từ kim loại sáng bóng, thấu kính nhận ít bức xạ của chảo và nhiều bức xạ phản xạ của căn phòng. (b) Mẩu băng giấy dán trên chảo có nhiệt độ của chảo và phát ra gần đúng bức xạ của vật đen.
:::

::: check chk:htr-radiation
1. Nhiệt độ tuyệt đối của dây tóc bóng đèn tăng \qty{10}{\%}. Bức xạ của nó tăng bao nhiêu phần trăm?
2. Một lò sưởi \qty{1.5}{m^2} sơn trắng, $\varepsilon = 0{,}92$, ở \qty{60}{°C} trong căn phòng ở \qty{20}{°C}. Tìm công suất bức xạ tổng cộng của nó bằng @eq:htr-radiation.
3. Buổi tối của một ngày nóng, bạn đứng gần một bức tường. Má bạn thấy ấm trước cả khi chạm vào tường. Vì sao?
4. Chăn cứu hộ là một tấm màng mỏng phủ lớp kim loại sáng bóng. Nhiệt dẫn qua nó rất dễ. Làm sao nó giữ ấm được cho người?
5. Nhiệt kế hồng ngoại chỉ \qty{31}{°C} trên chiếc ấm sáng bóng đang đun sôi nước. Sai ở đâu, và làm sao để đo đúng?
:::
