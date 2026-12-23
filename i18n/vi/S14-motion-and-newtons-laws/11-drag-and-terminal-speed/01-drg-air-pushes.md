---
title: Không khí đẩy lại
source: content/S14-motion-and-newtons-laws/11-drag-and-terminal-speed/01-drg-air-pushes.md
source_hash: "6e347a28"
translator: agent
reviewed_by: ""
---

Nếu bạn từng thò tay ra ngoài cửa sổ ô tô đang chạy, bạn đã thấy không khí đẩy tay về phía sau. Xoay lòng bàn tay hướng về phía trước, và lực đẩy tăng lên; xe chạy nhanh hơn, và nó tăng lên nhiều hơn nữa. Mục này đo lực đẩy đó và xây dựng mô hình cho nó, như Chương 10 đã làm với lực ma sát.

## Lực đẩy của không khí

Không khí gồm các phân tử lấp đầy khoảng không quanh vật. Vật chuyển động phải đẩy không khí phía trước ra khỏi đường đi, và không khí đẩy ngược lại vật (@sec:ffa-air). Lực mà không khí tác dụng lên vật chuyển động trong nó là **lực cản**, $F_D$. Lực này ngược chiều với vận tốc của vật so với không khí.

Cụm từ "so với không khí" là quan trọng: khi không khí lặng, lực cản lên ô tô hướng về phía sau dọc theo mặt đường. Người đi xe đạp gặp gió ngược chịu lực cản lớn hơn so với khi không khí lặng, ở cùng tốc độ. Chiếc lông chim gặp cơn gió thậm chí có thể chịu lực cản đẩy nó về phía trước. Trong chương này không khí lặng, nên lực cản ngược chiều với vận tốc của vật.

Lực cản phụ thuộc vào hình dạng của vật và vào cách vật hướng về phía luồng khí. @fig:drg-hand-window cho thấy bàn tay ngoài cửa sổ ở một tốc độ. Khi nằm ngang, bàn tay rạch qua không khí, và lực cản nhỏ. Khi lòng bàn tay hướng về phía trước, nó phải gạt một vùng không khí rộng sang bên, và lực cản lớn hơn nhiều.

::: figure fig:drg-hand-window {fig=s14-11-hand-window width=0.9}
Bàn tay thò ra ngoài cửa sổ ô tô đang chuyển động sang phải, nhìn từ bên cạnh, với không khí chảy qua nó. (a) Bàn tay nằm ngang. (b) Lòng bàn tay hướng về trước. Hãy nhìn độ dài mũi tên lực cản của không khí ở mỗi hình.
:::

## Lực cản tăng theo tốc độ

Lực cản thay đổi thế nào khi ô tô chạy nhanh hơn? Các phép đo trong ống khí động với ô tô, quả bóng và người đi xe đạp cho câu trả lời. Ở tốc độ gấp đôi, lực cản lớn gấp khoảng bốn lần, và ở tốc độ gấp ba, nó lớn gấp khoảng chín lần. Vậy lực cản tăng theo bình phương của tốc độ, và một hình dung đơn giản cho thấy vì sao. Ở tốc độ gấp đôi, mỗi giây vật gặp lượng không khí gấp đôi. Vật cũng phải đẩy mỗi phần không khí mạnh gấp đôi để gạt nó ra khỏi đường đi.

Với vật cỡ thường ngày chuyển động trong không khí nhanh hơn khoảng một mét trên giây, lực cản theo mô hình

$$ F_D = b v^2 , $$ {#eq:drg-quadratic}

trong đó $v$ là tốc độ của vật so với không khí. Số $b$ là **thừa số cản** của vật. Nó phụ thuộc vào kích thước và hình dạng của vật, và vào không khí. Đơn vị của nó là kilôgam trên mét, vì $\mathrm{kg/m} \times \mathrm{m^2/s^2} = \mathrm{kg\,m/s^2}$, tức là niutơn. Lực cản ngược chiều với vận tốc của vật so với không khí.

Như các quy tắc ma sát ở @sec:frc-friction, @eq:drg-quadratic là mô hình có điều kiện, không phải định luật chính xác [@ling2016, Section 6.4]. Mô hình đúng tốt với ô tô, quả bóng, người đi xe đạp, người nhảy dù và giọt mưa từ một milimét trở lên. Nó không đúng với vật nhỏ và chậm, như bụi và các giọt rất nhỏ của sương mù, như @sec:drg-raindrops cho thấy. @fig:drg-drag-speed vẽ mô hình cho ô tô thành đồ thị: một đường cong bắt đầu nằm ngang rồi ngày càng dốc.

::: figure fig:drg-drag-speed {fig=s14-11-drag-speed width=0.9}
Lực cản của không khí lên ô tô của @ex:drg-car theo tốc độ của ô tô, từ $F_D = b v^2$. Hai chấm đánh dấu hai tốc độ của ví dụ. Hãy nhìn xem tốc độ gấp đôi làm lực cản cao gấp bốn lần.
:::

::: example ex:drg-car (Lực cản lên ô tô)
Ô tô gia đình có thừa số cản $b = \qty{0.40}{kg/m}$. Nó chạy với $v = \qty{30}{m/s}$ (khoảng \qty{110}{km/h}) khi không khí lặng. (a) Tìm lực cản của không khí lên ô tô. (b) Tìm lực cản khi ô tô chạy nhanh gấp đôi.

Dữ kiện: $b = \qty{0.40}{kg/m}$, $v = \qty{30}{m/s}$. Không khí lặng.

Ước lượng: bình phương của 30 là 900, và 0,4 nhân 900 gần bằng 400. Vậy lực cản cỡ vài trăm niutơn, khoảng bằng trọng lượng của một đứa trẻ.

(a) Theo @eq:drg-quadratic,
$$ F_D = b v^2 = \qty{360}{N} . $$

(b) Ở $v = \qty{60}{m/s}$, lực cản là
$$ F_D = b v^2 = \qty{1440}{N} , $$
lớn gấp bốn lần, vì $2^2 = 4$.

Đơn vị: $\mathrm{kg/m} \times \mathrm{m^2/s^2} = \mathrm{kg\,m/s^2}$, tức là niutơn.

Kiểm tra: kết quả ở (a) gần với ước lượng. Ở \qty{100}{km/h}, cùng mô hình cho khoảng \qty{310}{N}, gần với \qty{320}{N} của @ex:inr-car.
:::

Ví dụ này giải thích một điều thường gặp trên đường. Ở tốc độ không đổi, lực đẩy của động cơ phải bằng tổng lực cản của không khí và lực cản lăn (@ex:inr-car). Ở tốc độ cao, lực cản của không khí chiếm phần lớn tổng này. Vì vậy ô tô chạy nhanh tốn nhiều nhiên liệu hơn hẳn cho mỗi kilômét.

## Kích thước và hình dạng

Hai vật ở cùng tốc độ có thể chịu lực cản khác nhau. Thừa số cản tăng theo diện tích mà vật hướng về phía luồng khí: xe tải lớn có $b$ lớn hơn ô tô nhỏ. Nó cũng phụ thuộc vào hình dạng. Phần đầu nhẵn, tròn cùng phần đuôi dài, thon dần giúp không khí chảy qua mà vật ít bị đẩy. Hình dạng như vậy gọi là có dạng khí động (dạng thuôn). Tấm phẳng hướng vào luồng khí có $b$ lớn hơn nhiều so với vật có dạng khí động cùng diện tích mặt trước.

Vì sao các tay đua xe đạp cúi người thấp như vậy? Người đi xe đạp thay đổi $b$ bằng tư thế thân người, như @fig:drg-cyclist cho thấy. Khi ngồi thẳng, cô hướng một diện tích lớn về phía luồng khí, và thừa số cản của cô khoảng \qty{0.3}{kg/m}. Khi cúi thấp trên ghi đông, cô hướng diện tích nhỏ hơn về phía luồng khí, và thừa số cản giảm xuống khoảng \qty{0.2}{kg/m}. Khi đó, ở \qty{10}{m/s}, lực cản giảm từ khoảng \qty{30}{N} xuống \qty{20}{N}. Trên đường bằng ở tốc độ này, lực cản chiếm phần lớn lực giữ cô lại. Vì vậy lực cản nhỏ hơn giúp cô đi nhanh hơn.

::: figure fig:drg-cyclist {fig=s14-11-cyclist width=1}
Người đi xe đạp ở cùng tốc độ trong không khí lặng, với lực cản của không khí lên cô, vẽ theo một tỉ lệ. (a) Ngồi thẳng. (b) Cúi thấp trên ghi đông. Hãy nhìn diện tích cô hướng về phía luồng khí, và độ dài mũi tên lực cản.
:::

Thừa số cản cũng phụ thuộc vào không khí. Không khí loãng trên đỉnh núi cho $b$ nhỏ hơn không khí ở mực nước biển, và nước cho $b$ lớn hơn nhiều. Tập M1 xây dựng $b$ ở Chương 4 của tập đó, từ diện tích, hình dạng và khối lượng riêng của không khí. Trong tập này, bạn tìm $b$ từ phép đo, như ở bài thực hành của @sec:drg-cases-lab.

::: check chk:drg-air-pushes
1. Quả bóng bay sang trái trong không khí lặng. Lực cản lên quả bóng hướng theo chiều nào?
2. Tốc độ của ô tô tăng từ \qty{20}{m/s} lên \qty{60}{m/s}. Lực cản lên ô tô tăng lên gấp bao nhiêu lần?
3. Quả bóng có $b = \qty{0.0020}{kg/m}$. Tìm lực cản lên quả bóng ở \qty{20}{m/s}.
4. Nêu hai cách để người đi xe đạp làm thừa số cản của mình nhỏ đi.
5. Người đi xe đạp đi với \qty{8}{m/s} và gặp gió ngược \qty{2}{m/s}. Tốc độ của cô so với không khí bằng bao nhiêu?
:::
