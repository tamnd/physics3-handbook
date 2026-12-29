---
title: Phương trình liên tục
source: content/S15-energy-momentum-and-rotation/13-fluids-in-motion/03-flu-continuity.md
source_hash: "bb849367"
translator: agent
reviewed_by: ""
---

Lấy ngón tay cái bịt bớt đầu ống tưới, nước sẽ phun xa hơn. Mỗi giây ống vẫn dẫn gần như cùng một lượng nước. Nhưng giờ lượng nước đó phải ra qua một khe nhỏ hơn, nên nó ra nhanh hơn. Mục này biến ý tưởng đó thành một phương trình.

## Cùng một thể tích mỗi giây

Xét nước chảy trong một ống không rò rỉ. Tiết diện là một mặt cắt phẳng ngang qua ống, có diện tích $A$. Trong thời gian $t$, nước chảy với tốc độ $v$ lấp đầy một đoạn ống dài $v t$. Vậy thể tích nước đi qua tiết diện là $A v t$. Thể tích đi qua mỗi giây là lưu lượng [@ling2016, Section 14.5]:
$$ Q = A v . $$
Đơn vị của lưu lượng là m³/s, nhưng vòi nước và máy bơm thường cho $Q$ theo lít trên phút, với một lít là $10^{-3}\,\mathrm{m^3}$.

Nước hầu như không bị nén. Vì vậy, lượng nước đi vào một đoạn ống trong mỗi giây phải đi ra khỏi đoạn đó ngay trong giây ấy. Nước không thể dồn lại trong ống, cũng không thể rò ra ngoài. Khi đó $Q$ như nhau tại mọi tiết diện. Với hai tiết diện 1 và 2 của cùng một ống, ta có **phương trình liên tục** [@urone2022, Section 12.1]:
$$ A_1 v_1 = A_2 v_2 . $$ {#eq:flu-continuity}

Phương trình này đúng cho dòng chảy ổn định của chất lỏng có khối lượng riêng không đổi, trong ống không rò rỉ. Tốc độ $v$ là tốc độ trung bình trên tiết diện, vì nước sát thành ống chảy chậm hơn. Chỗ ống hẹp, nước chảy nhanh, còn chỗ ống rộng, nước chảy chậm. Chất khí dễ bị nén, nên phương trình chỉ đúng cho chất khí khi khối lượng riêng của nó gần như không đổi.

Ống tưới ở phần mở đầu hoạt động đúng như vậy. Bịt ba phần tư đầu ống thì diện tích khe hở chỉ còn 1/4. Nếu lưu lượng gần như giữ nguyên, nước ra nhanh gấp bốn lần. Tia nước nhanh hơn bay xa hơn, giống như quả bóng được ném nhanh hơn.

::: example ex:flu-pipe (Ống thu hẹp)
Một ống nằm ngang thu hẹp từ đường kính \qty{2.0}{cm} xuống \qty{1.0}{cm}. Nước chảy với tốc độ \qty{0.50}{m/s} ở phần rộng. Tìm tốc độ ở phần hẹp và lưu lượng.

Dữ kiện: $d_1 = \qty{0.020}{m}$; $d_2 = \qty{0.010}{m}$; $v_1 = \qty{0.50}{m/s}$. Tiết diện tròn đường kính $d$ có diện tích $A = \pi d^2/4$ (math3:S12).

Ước lượng: đường kính còn một nửa thì diện tích chỉ còn 1/4, nên nước chảy nhanh gấp bốn lần, khoảng \qty{2}{m/s}. $A_1$ vào khoảng \qty{3e-4}{m^2}, nên $Q$ vào khoảng \qty{1.5e-4}{m^3/s}, tức 9 lít mỗi phút.

*Diện tích tiết diện.*
$$ A_1 = \frac{\pi \times (\qty{0.020}{m})^2}{4} = \qty{3.14e-4}{m^2} , \qquad A_2 = \frac{\pi \times (\qty{0.010}{m})^2}{4} = \qty{7.85e-5}{m^2} . $$

*Tốc độ.* Theo @eq:flu-continuity,
$$ v_2 = \frac{A_1 v_1}{A_2} = \frac{\qty{3.14e-4}{m^2} \times \qty{0.50}{m/s}}{\qty{7.85e-5}{m^2}} = \qty{2.0}{m/s} . $$

*Lưu lượng.* $Q = A_1 v_1 = \qty{3.14e-4}{m^2} \times \qty{0.50}{m/s} = \qty{1.57e-4}{m^3/s}$. Một mét khối là 1000 lít và một phút là 60 giây. Vậy $Q = 1{,}57 \times 10^{-4} \times 1000 \times 60$ lít mỗi phút, tức \qty{9.42}{L/min}.

Đơn vị: $\mathrm{m^2} \times \mathrm{m/s} = \mathrm{m^3/s}$.

Kiểm tra: ở phần hẹp, $A_2 v_2 = \qty{7.85e-5}{m^2} \times \qty{2.0}{m/s} = \qty{1.57e-4}{m^3/s}$, vẫn là lưu lượng đó. Nếu ống giữ nguyên bề rộng thì $d_2 = d_1$ cho $v_2 = v_1$.
:::

::: figure fig:flu-pipe {fig=s15-13-pipe width=0.9 interactive=flu-pipe}
Ống ở @ex:flu-pipe, không theo tỉ lệ. Nước chảy nhanh gấp bốn lần ở phần hẹp, nơi diện tích tiết diện chỉ còn 1/4. Trong mỗi ống thẳng đứng hở miệng ở phía trên, nước dâng tới một độ cao do áp suất trong ống bên dưới quyết định.
:::

Các ống thẳng đứng ở @fig:flu-pipe cho thấy áp suất ở phần hẹp thấp hơn; @sec:flu-bernoulli giải thích vì sao. Trong hình động, bạn có thể thu hẹp ống và xem tốc độ cùng mực nước trong các ống đứng thay đổi.

## Dòng nước chảy từ vòi

Mở vòi nước một chút và quan sát dòng nước: dòng nước to nhất ở vòi và nhỏ dần khi rơi xuống. Nước rơi nhanh dần, như mọi vật rơi. Theo @eq:flu-continuity, nước chảy nhanh hơn thì chiếm một tiết diện nhỏ hơn.

Xét dòng nước có đường kính \qty{1.0}{cm} ra khỏi vòi với tốc độ \qty{0.50}{m/s}. Sau khi rơi được $h = \qty{0.10}{m}$, @eq:acc-v2 ở Tập S14 với gia tốc $g$ cho
$$ v^2 = v_0^2 + 2 g h = (\qty{0.50}{m/s})^2 + 2 \times \const{g} \times \qty{0.10}{m} = \qty{2.21}{m^2/s^2} , $$
nên $v = \qty{1.49}{m/s}$. Nước chảy nhanh gấp khoảng ba lần, nên diện tích chỉ còn khoảng 1/3: $A/A_0 = v_0/v = 0{,}34$. Diện tích tỉ lệ với bình phương bề rộng, nên bề rộng là $\qty{1.0}{cm} \times \sqrt{0{,}50/1{,}49} = \qty{0.58}{cm}$, @fig:flu-tap. Dòng nước thu hẹp nhanh ở gần vòi, nơi nước còn chậm, và thu hẹp chậm hơn ở phía dưới.

::: figure fig:flu-tap {fig=s15-13-tap width=0.55}
Dòng nước chảy từ vòi, vẽ theo tỉ lệ. Nước ra khỏi vòi với đường kính 1,0 cm và tốc độ 0,50 m/s. Sau khi rơi 10 cm, nước chảy với tốc độ 1,49 m/s và dòng nước có đường kính 0,58 cm.
:::

Điều này trả lời câu hỏi ở phần mở đầu. Dòng nước thu hẹp vì nước chảy nhanh dần, mà mỗi giây vẫn có cùng một thể tích nước đi qua mỗi mức ngang. Tia nước phun thẳng lên thì chậm dần khi đi lên, nên nó to dần ra.

::: check chk:flu-continuity
1. Nước chảy với tốc độ \qty{0.80}{m/s} trong một ống có tiết diện \qty{5.0}{cm^2}. Ống thu hẹp còn \qty{2.0}{cm^2}. Tìm tốc độ ở phần hẹp.
2. Tìm lưu lượng ở câu 1 theo m³/s và theo lít mỗi phút.
3. Một ống rộng ra, đường kính tăng gấp ba lần. Tốc độ của nước thay đổi thế nào?
4. Một vòi nước làm đầy một cái xô 10 lít trong \qty{40}{s}. Tìm lưu lượng theo m³/s.
5. Vì sao dòng nước chảy từ vòi nhỏ dần khi rơi xuống?
:::
