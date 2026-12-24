---
title: Tàu lượn siêu tốc
source: content/S15-energy-momentum-and-rotation/04-energy-is-conserved/02-cen-roller-coaster.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Trở lại với tàu lượn siêu tốc ở @fig:cen-opening. Xích thực hiện công lên toa trên đường lên đồi đầu tiên rồi nhả toa ra. Từ đỉnh trở đi, chỉ trọng lực thực hiện công lên toa, miễn là lực ma sát và lực cản còn nhỏ. Phản lực pháp tuyến của đường ray không thực hiện công, như @sec:cen-mechanical-energy đã cho thấy. Vậy cơ năng của toa và Trái Đất giữ cùng một giá trị suốt chuyến đi.

## Năng lượng dọc đường ray

Đặt mức không ở mặt đất, nơi có các điểm thấp nhất của đường ray. Cho toa bắt đầu từ trạng thái đứng yên ở A, đỉnh đồi đầu tiên, cao \qty{40}{m}. Ở đó toàn bộ năng lượng của toa là thế năng trọng trường. @fig:cen-coaster theo dõi các cột trong suốt chuyến đi.

::: figure fig:cen-coaster {fig=s15-04-coaster width=1 interactive=cen-coaster}
Tàu lượn siêu tốc ở @fig:cen-opening với bốn điểm được đánh dấu, và các cột của toa ở mỗi điểm, không có ma sát. A là đỉnh đồi đầu tiên và B là chân dốc đầu tiên. C là đỉnh đồi thứ hai, và D là đỉnh đồi thứ ba. Đường nét đứt là cơ năng $E$. Hãy so sánh tổng các cột ở mỗi điểm với đường đó.
:::

Ở B, trên mặt đất, thế năng bằng không, và toàn bộ năng lượng là động năng. Ở C toa cao \qty{25}{m}, nên $U_g$ bằng $25/40$ tổng, và $K$ giữ $15/40$ còn lại. Ở D, cao \qty{18}{m}, toa chuyển động nhanh hơn ở C, vì toa thấp hơn. Cột $E_\text{th}$ để trống ở mọi điểm, vì trong mô hình này không có gì cọ xát. Tổng các cột không bao giờ thay đổi.

Trong hình động của @fig:cen-coaster, các thanh trượt đặt độ cao của đồi C và đồi D và di chuyển toa, còn các cột và tốc độ thay đổi theo toa.

## Tốc độ trên đồi thứ hai

Các cột cho các phần của năng lượng. Để tìm tốc độ trên một đồi, hãy đưa hai độ cao vào @eq:cen-conservation.

::: example ex:cen-coaster (Tốc độ trên đồi thứ hai)
Toa bắt đầu từ trạng thái đứng yên trên đỉnh đồi đầu tiên, cao \qty{40}{m} so với mặt đất, @fig:cen-ex-coaster. Toa tự chạy tới đỉnh đồi thứ hai, cao \qty{25}{m}. Toa và hành khách có khối lượng \qty{500}{kg}. Tìm tốc độ của toa trên đỉnh đồi thứ hai.

Dữ kiện: $m = \qty{500}{kg}$; $h_1 = \qty{40}{m}$ và $h_2 = \qty{25}{m}$, độ cao của hai đỉnh; $v_1 = 0$; $g = \const{g}$.

Mô hình bỏ qua lực ma sát ở bánh xe và lực cản. Mô hình cũng coi toa là một điểm và bỏ qua năng lượng của các bánh xe đang quay. Chương 11 sẽ thêm phần năng lượng đó.

Ước lượng: tính chung, toa hạ xuống \qty{15}{m}. Với $g \approx \qty{10}{m/s^2}$, $v^2 \approx 2 \times 10 \times 15 = 300$ trong đơn vị SI, nên $v$ lớn hơn \qty{17}{m/s} một chút.

*Hệ và các thời điểm.* Hệ là toa và Trái Đất, với mức không ở mặt đất. Thời điểm 1 ở trên đỉnh đồi đầu tiên, và thời điểm 2 ở trên đỉnh đồi thứ hai.

*Các năng lượng.* Ở thời điểm 1, $K_1 = 0$ và
$$ U_1 = m g h_1 = \qty{500}{kg} \times \const{g} \times \qty{40}{m} = \qty{196.2}{kJ} . $$
Ở thời điểm 2,
$$ U_2 = m g h_2 = \qty{500}{kg} \times \const{g} \times \qty{25}{m} = \qty{122.625}{kJ} . $$
Theo @eq:cen-conservation, $K_2 = U_1 - U_2 = \qty{73.575}{kJ}$.

*Tốc độ.* Từ $K_2 = \frac{1}{2} m v_2^2$,
$$ v_2 = \sqrt{\frac{2 K_2}{m}} = \sqrt{\frac{2 \times \qty{73575}{J}}{\qty{500}{kg}}} = \qty{17.155}{m/s} \approx \qty{17.2}{m/s} . $$

Đơn vị: jun trên kilôgam là $\mathrm{m^2/s^2}$, và căn bậc hai của nó là tốc độ tính bằng m/s.

Kiểm tra: khối lượng bị triệt tiêu, nên $v_2 = \sqrt{2 g (h_1 - h_2)}$. Hai đồi cao bằng nhau cho $v_2 = 0$: toa tới đỉnh thứ hai mà không còn chút tốc độ nào. Toa qua đỉnh thứ nhất với tốc độ \qty{2.0}{m/s} thì tới đỉnh thứ hai với tốc độ $\sqrt{(\qty{2.0}{m/s})^2 + 2 \times \const{g} \times \qty{15}{m}} = \qty{17.27}{m/s}$. Xuất phát chậm làm kết quả thay đổi rất ít.
:::

::: figure fig:cen-ex-coaster {fig=s15-04-ex-coaster width=1}
Toa của @ex:cen-coaster trên đỉnh đồi đầu tiên và trên đỉnh đồi thứ hai. Mức không ở mặt đất. Các cột cho biết năng lượng của toa ở hai đỉnh, tính bằng kilôjun. Cột $E_\text{th}$ để trống trong mô hình này.
:::

Trên đường đi, toa thật mất một ít năng lượng cho lực ma sát và lực cản. Vì vậy toa tới đỉnh thứ hai chậm hơn chút ít. Trong chuyến đi thật, các bánh xe ấm lên, và không khí quanh toa cũng vậy.

## Không đồi nào cao hơn đồi đầu tiên

Đồi phía sau có thể cao hơn đồi đầu tiên không, như phần Dự đoán của chương đã hỏi? Toa bắt đầu từ trạng thái đứng yên ở A, nên năng lượng của toa là $m g h_1$, toàn bộ là thế năng. Trên đồi phía sau cao $h$, quy tắc năng lượng cho $K = m g (h_1 - h)$. Động năng không bao giờ âm, nên toa chỉ tới được đồi nếu $h$ không lớn hơn $h_1$. Trên đồi cao bằng đồi đầu tiên, toa tới nơi với tốc độ bằng không.

Toa gặp đồi cao hơn sẽ dừng lại trên đường lên, ở độ cao xuất phát. Rồi toa lăn ngược lại. Vậy khi không có ma sát, không đồi nào phía sau được cao hơn đồi đầu tiên, @fig:cen-later-hills. Khi có ma sát, một phần năng lượng trở thành nhiệt năng, và toa thậm chí không lên tới được độ cao xuất phát. Vậy mọi đồi phía sau của tàu lượn thật phải thấp hơn đồi đầu tiên, với một khoảng dư. Đó là lí do các đồi của tàu lượn thấp dần về cuối.

::: figure fig:cen-later-hills {fig=s15-04-later-hills width=1}
Toa lên được cao tới đâu sau khi bắt đầu từ trạng thái đứng yên trên đồi đầu tiên. (a) Trên đường ray nhẵn, toa lên được tới đường nét đứt ở độ cao xuất phát, không cao hơn. Toa dừng lại trên sườn của đồi cao hơn và lăn ngược lại. (b) Trên đường ray thật, lực ma sát hạ thấp đường đó qua từng đồi, nên mỗi đồi phía sau phải thấp hơn.
:::

Quy tắc này dành cho toa bắt đầu từ trạng thái đứng yên. Một số tàu lượn dùng động cơ phóng toa đi với tốc độ lớn ngay lúc xuất phát. Khi đó $K_1$ khác không, và đồi phía sau có thể cao hơn điểm xuất phát.

Điều này cũng trả lời câu hỏi của chương. Trên đồi đầu tiên, xích cung cấp cho toa toàn bộ năng lượng của chuyến đi. Sau đó trọng lực chỉ chuyển năng lượng qua lại giữa $U_g$ và $K$. Lực ma sát thì từ từ biến một phần năng lượng thành nhiệt năng. Không cần thêm năng lượng nào nữa cho tới khi phanh lấy đi phần còn lại.

## Vòng nhào lộn

Nhiều tàu lượn có vòng nhào lộn. Toa chuyển động nhanh nhất ở đáy vòng, và chậm nhất ở đỉnh vòng. Quy tắc năng lượng chỉ cần độ cao là cho được tốc độ của toa ở mỗi điểm của vòng. Liệu tốc độ nào cũng giữ được toa trên đường ray? Không: ở đỉnh vòng, toa vẫn phải chuyển động đủ nhanh để đi theo đường cong. Vậy điểm xuất phát phải cao hơn đỉnh vòng, không phải ngang bằng. Tập S17 tìm cao hơn bao nhiêu, từ các lực tác dụng lên vật chuyển động tròn.

::: check chk:cen-roller-coaster
1. Toa bắt đầu từ trạng thái đứng yên trên đỉnh đồi cao \qty{30}{m} và chạy xuống mặt đất, không có ma sát. Tìm tốc độ của toa trên mặt đất.
2. Sau đó toa leo lên đồi cao \qty{20}{m}. Tìm tốc độ của toa trên đỉnh đồi.
3. Toa ở câu 1 có vượt qua được đồi cao \qty{32}{m} không? Dùng năng lượng để nêu lí do.
4. Vì sao các đồi phía sau của tàu lượn thật thấp hơn đồi đầu tiên?
5. Toa nặng gấp đôi chạy trên cùng đường ray nhẵn, từ trạng thái đứng yên ở cùng chỗ. So sánh tốc độ của toa này trên đồi thứ hai với tốc độ của toa thứ nhất.
:::
