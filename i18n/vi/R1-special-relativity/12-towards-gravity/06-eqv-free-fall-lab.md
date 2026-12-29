---
title: "Thực hành: một chiếc điện thoại rơi tự do"
source: content/R1-special-relativity/12-towards-gravity/06-eqv-free-fall-lab.md
source_hash: "8ed253b8"
translator: agent
reviewed_by: ""
---

Theo nguyên lí tương đương, một hệ quy chiếu rơi tự do là hệ quán tính, và một căn phòng trên mặt đất là một tên lửa có gia tốc riêng $g$ (@sec:eqv-principle). Một chiếc điện thoại mang trong nó một gia tốc kế, và gia tốc kế chỉ gia tốc riêng (M1, @sec:accelerometer). Trong bài thực hành này, bạn thả một chiếc điện thoại rơi xuống một tấm đệm và quan sát số chỉ của nó. Khi đứng yên, nó chỉ $g$, còn khi rơi, nó chỉ gần bằng không. M1 đã tìm $g$ từ âm thanh của một lần rơi (M1, @lab:free-fall-g). Ở đây chính chiếc điện thoại đo thời gian rơi của nó, và thời gian của mỗi lần rơi cho ta $g$.

## Điện thoại chỉ gì

Ứng dụng miễn phí phyphox đọc các cảm biến của điện thoại [@staacks2018]. Thí nghiệm "Acceleration with g" của nó cho các số đọc thô của gia tốc kế, theo ba trục và dưới dạng độ lớn [@phyphox-acceleration-g]. Bên trong cảm biến, một khối lượng nhỏ xíu treo trên một lò xo, và cảm biến đo xem vỏ phải đẩy nó mạnh đến đâu. Vậy số chỉ là lực đẩy của mọi thứ trừ hấp dẫn lên điện thoại, tính cho mỗi kilôgam. Đó là gia tốc riêng của @sec:eqv-acceleration. Hãy dùng độ lớn, để điện thoại có nghiêng một chút cũng không sao. Một chiếc điện thoại xoay trong lúc rơi còn chỉ thêm $\omega^2 r$, với $r$ là khoảng cách từ cảm biến tới tâm điện thoại. Với một vòng mỗi giây và \qty{5}{cm}, phần thêm ấy là \qty{2.0}{m/s^2}, lớn hơn phần do không khí. Vì thế hãy buông điện thoại nằm ngang, và làm lại lần thả nào mà bạn thấy nó xoay.

Khi điện thoại rơi, hấp dẫn kéo vỏ và khối lượng nhỏ xíu như nhau, và chỉ có không khí đẩy. Không khí đẩy với lực $\tfrac{1}{2}\rho C_\mathrm{d} A v^2$. Ở đây $\rho = \qty{1.2}{kg/m^3}$ là khối lượng riêng của không khí, $A$ là diện tích của điện thoại, còn $C_\mathrm{d}$ vào khoảng 1 với một tấm phẳng. Xét một chiếc điện thoại có khối lượng $m = \qty{0.18}{kg}$, dài \qty{15}{cm} và rộng \qty{7.5}{cm}, rơi nằm phẳng. Số chỉ của nó là $kv^2$, với $k = \rho C_\mathrm{d} A/(2m) = \qty{0.0375}{m^{-1}}$. Ở cuối một lần rơi \qty{1}{m}, $v^2 = 2gh = \qty{19.6}{m^2/s^2}$. Vậy số chỉ ở đó là \qty{0.74}{m/s^2}, chưa tới một phần mười của $g$.

::: lab lab:eqv-fall (Một chiếc điện thoại rơi tự do) {kind=home kit=phone}
*Mục tiêu.* Quan sát số chỉ của một chiếc điện thoại rơi tự do, và tìm $g$ từ thời gian rơi.

*Dụng cụ.* Một chiếc điện thoại có cài phyphox, để trong ốp của nó. Một tấm đệm dày hoặc một chiếc gối, một thước dây và một ít băng dính.

*Các bước.*

1. Trước khi bắt đầu, hãy viết ra một dự đoán. Điện thoại chỉ gì khi nó rơi? Nó chỉ gì khi đang đi lên sau một cú tung nhẹ?
2. Đặt tấm đệm trên sàn, xa đồ đạc. Bên cạnh đệm, dùng băng dính đánh dấu các độ cao \qty{0.50}{m}, \qty{0.75}{m} và \qty{1.00}{m} tính từ mặt trên của đệm, trên tường hoặc trên chân bàn.
3. Trong phyphox, mở "Acceleration with g" và cho hiện độ lớn.
4. Cầm điện thoại nằm phẳng bằng các mép của nó, mặt dưới ngang vạch \qty{0.50}{m}, phía trên giữa tấm đệm. Bắt đầu ghi. Giữ điện thoại yên trong hai giây, rồi mở các ngón tay ra mà không đẩy.
5. Dừng ghi khi điện thoại đã nằm yên. Thả ba lần từ mỗi vạch.
6. Xuất dữ liệu thành một bảng và mở nó trong một bảng tính. Thời điểm của các hàng cho biết số lần đọc trong mỗi giây.
7. Với mỗi lần thả, tìm số đọc đầu tiên dưới $g/2$, tức \qty{4.9}{m/s^2}, và số đọc tiếp theo trên mức ấy. Khoảng thời gian giữa chúng là thời gian rơi $T$.
8. Cầm điện thoại nằm phẳng phía trên tấm đệm và bắt đầu ghi. Tung nhẹ nó lên khoảng \qty{20}{cm} rồi bắt lấy. Xem các số đọc lúc đi lên và lúc đi xuống.

::: safety
Chỉ thả điện thoại từ độ cao tối đa \qty{1}{m}, xuống một tấm đệm dày, với điện thoại trong ốp. Chỉ tung nó lên một chút, phía trên tấm đệm, và bắt nó bằng cả hai tay. Giữ cho sàn quanh tấm đệm trống, và đừng bao giờ đứng lên ghế hay bàn để thả nó.
:::
:::

## Phân tích

Trước khi thả, số chỉ nằm ở $g$. Nó tụt xuống gần bằng không ngay khi các ngón tay mở ra, và tăng chậm trong lúc rơi, vì không khí đẩy mạnh hơn lên chiếc điện thoại đang nhanh dần. Lúc chạm đệm cho một đỉnh nhọn cao. Nhiều điện thoại chỉ đọc được tới $8g$ hoặc $16g$, nên ngọn của đỉnh bị cắt phẳng. Ở đây chỉ các thời điểm là quan trọng, nên việc cắt ngọn không gây hại. Một lần nảy ngắn trên đệm lại cho số chỉ gần bằng không (@fig:eqv-lab-record).

Mỗi lần thả cho $g = 2h/T^2$. Hãy lấy tốc độ đọc của điện thoại từ bảng ở bước 6. Với 200 lần đọc mỗi giây, các lần đọc cách nhau \qty{5}{ms}. Vì thế mỗi lần vượt qua $g/2$ có thể bị ghi muộn tới \qty{5}{ms}. Với một lần rơi từ \qty{0.50}{m}, kéo dài \qty{0.32}{s}, độ muộn ấy lên tới 1,6 phần trăm của $T$, và gấp đôi chừng ấy trong $g$. Nhiều điện thoại chỉ đọc khoảng 100 lần mỗi giây, và khi đó sai số của một lần vượt qua tăng gấp đôi, tới 3 phần trăm của $T$ ở \qty{0.50}{m}. Hãy lấy trung bình của chín giá trị. Độ bất định của nó là $s/\sqrt{9}$, với $s$ là độ lệch chuẩn của chúng. Đồ thị của $h$ theo $T^2$ là một đường thẳng qua gốc, có hệ số góc $g/2$.

Không khí làm mỗi lần rơi kéo dài hơn $\sqrt{2h/g}$ một chút. Với độ cao \qty{1.00}{m}, lần rơi kéo dài \qty{0.454}{s} thay vì \qty{0.452}{s}. Vậy $2h/T^2$ cho \qty{9.69}{m/s^2}, thấp hơn 1,2 phần trăm. Một chiếc điện thoại rơi nghiêng trên mép của nó gặp ít không khí hơn.

::: figure fig:eqv-lab-record {fig=r1-12-lab-record width=1}
Số đọc mô phỏng, không phải một phép đo. Chiếc điện thoại mẫu \qty{0.18}{kg} rơi nằm phẳng, và không khí đẩy nó như trong bài. Bàn tay buông ra trong \qty{20}{ms}, và mỗi độ cao có sai số ngẫu nhiên \qty{1}{cm}. Tấm đệm là một lò xo có giảm chấn. Cảm biến đọc 200 lần mỗi giây, tới tối đa $16g$, với sai số ngẫu nhiên \qty{0.03}{m/s^2}. (a) Một lần thả từ \qty{1.00}{m}. Số chỉ nằm ở $g$, tụt xuống gần bằng không khi bàn tay mở ra, và tăng lên khoảng \qty{0.7}{m/s^2} ở cuối lần rơi. Lúc chạm đệm, số chỉ vượt ra ngoài đồ thị, và một lần nảy ngắn cho số chỉ gần bằng không. Thời gian rơi giữa hai lần vượt qua $g/2$ là \qty{0.455}{s}. (b) Độ cao $h$ theo $T^2$ cho ba lần thả từ mỗi vạch. Đường thẳng $h = \tfrac{1}{2}gT^2$ dùng giá trị trung bình của $2h/T^2$, bằng \qty{9.76}{m/s^2}.
:::

## Bài thực hành kiểm tra điều gì

Trong các số đọc mô phỏng, chín lần thả cho $g = \qty{9.76}{m/s^2}$, với độ bất định \qty{0.06}{m/s^2}. Không khí làm giá trị trung bình thấp đi khoảng 1 phần trăm, nằm trong phạm vi hai lần độ bất định. Các lần thả của bạn sẽ phân tán nhiều hơn, vì bàn tay không buông ra giống hệt nhau mỗi lần.

Các số đọc kiểm tra nguyên lí tương đương ở dạng đơn giản nhất. Chiếc điện thoại nằm yên trên đệm chỉ $g$, như một chiếc điện thoại trên sàn của một tên lửa. Khi rơi, nó chỉ gần bằng không. Vậy một chiếc điện thoại rơi tự do là một hệ quy chiếu quán tính, nếu bỏ qua lực đẩy của không khí. Cú tung cho thấy rơi tự do bao gồm cả lúc đi lên. Một cú tung cao \qty{20}{cm} kéo dài \qty{0.40}{s}, và số chỉ của nó luôn dưới \qty{0.15}{m/s^2}, lúc lên cũng như lúc xuống. Ở đây các hiệu ứng tương đối tính quá nhỏ. Qua \qty{1}{m}, nhịp của các đồng hồ chênh nhau $gh/c^2 = 1{,}1 \times 10^{-16}$. Một tia sáng đi ngang \qty{1}{m} hạ xuống \qty{5.5e-17}{m}, nhỏ hơn rất nhiều so với kích thước của một proton.

::: check chk:eqv-fall-lab
1. Một chiếc điện thoại rơi \qty{0.60}{m}. Lần rơi kéo dài bao lâu, và với 200 lần đọc mỗi giây thì có khoảng bao nhiêu số đọc nằm dưới $g/2$?
2. Ở đỉnh của một cú tung, nơi điện thoại dừng lại trong chốc lát, nó chỉ bao nhiêu?
3. Một lần thả từ \qty{1.00}{m} cho $T = \qty{0.445}{s}$. Nó cho giá trị nào của $g$?
4. Vì sao số chỉ tăng chậm trong lúc rơi?
:::
