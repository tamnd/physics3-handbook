---
title: Áp suất
source: content/S15-energy-momentum-and-rotation/13-fluids-in-motion/01-flu-pressure.md
source_hash: "11426679"
translator: agent
reviewed_by: ""
---

Dùng ngón cái ấn một chiếc đinh ghim vào tấm ván. Mũi ghim lún vào gỗ, nhưng đầu ghim không làm đau ngón tay bạn. Đinh ghim nhẹ và đứng yên, nên ngón tay và tấm ván đẩy lên nó những lực có cùng độ lớn. Ở mũi ghim, lực này tác dụng lên một diện tích rất nhỏ, còn ở đầu ghim, nó trải ra trên một diện tích rộng. Vì sao diện tích lại quan trọng đến vậy?

## Lực trên một diện tích

Lực đẩy vuông góc lên một bề mặt thì trải ra trên diện tích của mặt đó. Độ lớn của lực này chia cho diện tích gọi là **áp suất** [@urone2022, Section 11.3]:
$$ p = \frac{F}{A} . $$ {#eq:flu-pressure}
Ở đây $F$ là lực vuông góc với bề mặt, giống như phản lực pháp tuyến ở @sec:wgt-normal. Diện tích mà lực tác dụng lên là $A$. Đơn vị của áp suất là **paxcan**, kí hiệu Pa, và một paxcan là một niutơn trên mỗi mét vuông: $\qty{1}{Pa} = \qty{1}{N/m^2}$. Bạn đã gặp đơn vị này cho ứng suất ở @sec:spr-materials. Một paxcan là áp suất nhỏ: tờ giấy văn phòng \qty{80}{g/m^2} chỉ ép lên mặt bàn một áp suất khoảng \qty{0.8}{Pa}.

Một người \qty{60}{kg} đứng trên tuyết xốp, @fig:flu-snow. Theo @eq:wgt-weight, trọng lượng của người đó là $\qty{60}{kg} \times \const{g} = \qty{589}{N}$. Khi đi ủng, hai đế ủng có tổng diện tích khoảng \qty{0.040}{m^2}, nên áp suất lên tuyết là
$$ p = \frac{\qty{589}{N}}{\qty{0.040}{m^2}} = \qty{14.7}{kPa} . $$
Giày tuyết có diện tích gấp 10 lần, khoảng \qty{0.40}{m^2} cho cả đôi. Khi đó cùng trọng lượng ấy chỉ gây ra áp suất bằng 1/10, tức \qty{1.5}{kPa}, và người đó lún ít hơn nhiều. Lốp rộng giúp máy kéo đi trên nền đất mềm theo cùng cách đó, vì chúng trải trọng lượng của máy kéo ra trên một diện tích lớn hơn.

::: figure fig:flu-snow {fig=s15-13-snow width=0.7}
Cùng một người đứng trên tuyết khi đi ủng và khi đi giày tuyết. Hãy nhìn xem bàn chân lún sâu tới đâu trong mỗi trường hợp, và diện tích đỡ trọng lượng.
:::

## Áp suất của không khí

Không khí quanh ta cũng gây ra áp suất, và ở mực nước biển áp suất của nó vào khoảng \qty{101}{kPa} [@urone2022, Section 11.4]. Như ở @sec:wgt-lift-lab, mỗi mét vuông mặt đất đỡ trọng lượng của không khí phía trên nó. Trọng lượng đó vào khoảng \qty{101}{kN}, bằng trọng lượng của khoảng \qty{10000}{kg}. Làm sao chúng ta chịu được sức nặng này?

Chất lưu là chất lỏng hoặc chất khí, tức là bất cứ chất nào chảy được. Trong chất lưu đứng yên, áp suất tại một điểm đẩy như nhau theo mọi hướng [@ling2016, Section 14.1]. Lực do áp suất gây ra luôn vuông góc với bề mặt mà nó đẩy lên [@urone2022, Section 11.3]. Vì vậy không khí đẩy lên mặt dưới bàn tay bạn mạnh đúng bằng khi nó đẩy xuống mặt trên. Chất lưu bên trong cơ thể bạn đẩy ra ngoài với áp suất gần như vậy, nên các lực đẩy cân bằng nhau và bạn không cảm thấy chúng.

## Áp suất trong chất lỏng

Áp suất thay đổi thế nào khi bạn xuống sâu dưới nước? Hãy hình dung một cột nước trong bể, @fig:flu-column. Đỉnh cột ở mặt thoáng, còn đáy cột ở độ sâu $h$ dưới mặt thoáng. Tiết diện của cột có diện tích $A$. Khối lượng riêng của một chất là khối lượng của một đơn vị thể tích chất đó, $\rho = m/V$, tính bằng $\mathrm{kg/m^3}$. Nước ngọt có khối lượng riêng \qty{1000}{kg/m^3} [@urone2022, Section 11.2].

::: figure fig:flu-column {fig=s15-13-column width=0.5}
Một cột nước trong bể, từ mặt thoáng xuống tới độ sâu $h$. Hãy nhìn ba lực theo phương thẳng đứng, và các lực đẩy ở hai bên triệt tiêu nhau.
:::

Cột nước có thể tích $Ah$, nên khối lượng của nó là $\rho A h$ và trọng lượng là $\rho A h g$. Không khí đẩy xuống đỉnh cột với lực $p_0 A$, trong đó $p_0$ là áp suất không khí ở mặt thoáng. Nước bên dưới đẩy lên đáy cột với lực $pA$, trong đó $p$ là áp suất ở độ sâu $h$. Các lực đẩy lên hai bên cột triệt tiêu nhau. Cột nước đứng yên, nên lực hướng lên bằng tổng hai lực hướng xuống (@sec:inr-equilibrium):
$$ pA = p_0 A + \rho A h g . $$
Chia cả hai vế cho $A$, ta được **áp suất chất lỏng** ở độ sâu $h$:
$$ p = p_0 + \rho g h . $$ {#eq:flu-depth}

Công thức này đúng cho chất lỏng đứng yên có cùng một khối lượng riêng ở mọi chỗ, với $h$ là độ sâu dưới mặt thoáng. Diện tích $A$ đã bị triệt tiêu, nên áp suất chỉ phụ thuộc vào độ sâu, không phụ thuộc vào hình dạng hay bề rộng của bình chứa [@ling2016, Section 14.1]. Số hạng $\rho g h$ là phần áp suất tăng thêm do lớp nước phía trên, và nhiều áp kế chỉ đo phần tăng thêm này.

## Thợ lặn và con đập

::: example ex:flu-depth (Thợ lặn ở độ sâu 10 m)
Một thợ lặn bơi ở độ sâu \qty{10.0}{m} dưới mặt thoáng của một hồ nước ngọt. Tìm áp suất tác dụng lên thợ lặn, và so sánh với áp suất không khí ở mặt thoáng.

Dữ kiện: $h = \qty{10.0}{m}$, độ sâu dưới mặt thoáng; $\rho = \qty{1000}{kg/m^3}$; $p_0 = \qty{101}{kPa}$; $g = \const{g}$.

Ước lượng: với $g \approx \qty{10}{m/s^2}$, nước góp thêm khoảng $1000 \times 10 \times 10 = 100000$ paxcan, tức \qty{100}{kPa}. Vậy $p$ vào khoảng \qty{200}{kPa}.

*Phần do nước.* Áp suất tăng thêm do nước là
$$ \rho g h = \qty{1000}{kg/m^3} \times \const{g} \times \qty{10.0}{m} = \qty{98100}{Pa} = \qty{98.1}{kPa} . $$

*Áp suất toàn phần.* Theo @eq:flu-depth, cộng thêm áp suất không khí:
$$ p = \qty{101}{kPa} + \qty{98.1}{kPa} = \qty{199.1}{kPa} \approx \qty{199}{kPa} . $$

Đơn vị: $\mathrm{kg/m^3} \times \mathrm{m/s^2} \times \mathrm{m} = \mathrm{(kg\,m/s^2)/m^2} = \mathrm{N/m^2} = \mathrm{Pa}$.

Kiểm tra: tại $h = 0$, công thức cho $p_0$, tức áp suất ở mặt thoáng. Ở độ sâu \qty{10.0}{m}, $p$ lớn gấp khoảng 2 lần $p_0$. Vậy cứ mỗi \qty{10}{m} nước lại góp thêm một áp suất cỡ bằng áp suất của toàn bộ lớp không khí phía trên.
:::

Ở độ sâu \qty{20}{m}, các bước tương tự cho \qty{297}{kPa}, gấp khoảng 3 lần $p_0$, @fig:flu-diver. Thợ lặn cảm thấy sự thay đổi trước tiên ở tai. Nước đẩy màng nhĩ vào trong, trong khi không khí phía sau màng nhĩ vẫn ở áp suất của mặt thoáng. Thợ lặn đẩy không khí từ họng vào khoảng trống phía sau màng nhĩ, và các lực đẩy lên màng nhĩ lại cân bằng.

::: figure fig:flu-diver {fig=s15-13-diver width=0.9}
(a) Áp suất trong hồ ở ba độ sâu, với thợ lặn ở hai trong ba độ sâu đó. (b) Con đập chặn nước của một hồ. Hãy nhìn xem lực đẩy của nước lên đập tăng dần ra sao từ mặt thoáng xuống đáy.
:::

Vì sao đập dày ở dưới hơn ở trên? Áp suất lên thân đập tăng theo độ sâu, nên lực đẩy lên mỗi mét vuông lớn nhất ở đáy. Vì vậy thân đập phải chắc nhất, và dày nhất, ở đáy [@urone2022, Section 11.4]. Không khí đẩy lên cả hai mặt của đập, nên chỉ phần $\rho g h$ được tính.

::: check chk:flu-pressure
1. Ngón cái của bạn đẩy lên đầu một chiếc đinh ghim với lực \qty{20}{N}. Đầu ghim có diện tích \qty{1.0e-4}{m^2}, còn mũi ghim có diện tích \qty{1.0e-7}{m^2}. Tìm áp suất lên ngón cái và áp suất dưới mũi ghim.
2. Bể bơi chứa nước ngọt sâu \qty{2.0}{m}. Tìm áp suất tăng thêm do nước ở đáy bể, và áp suất toàn phần ở đó.
3. Ở độ sâu nào trong nước ngọt thì áp suất gấp 3 lần áp suất không khí ở mặt thoáng?
4. Một ống hẹp và một bể rộng đều chứa nước ngọt tới độ sâu \qty{0.50}{m}. So sánh áp suất ở đáy của chúng, và nêu lí do.
:::
