---
title: Mômen động lượng và năng lượng
source: content/M1-mechanics/09-angular-momentum/03-angular-momentum-and-energy.md
source_hash: "7358145b"
translator: agent:m1ch09
reviewed_by: ""
---

Vận động viên trượt băng ở Mục 9.2 quay nhanh hơn khi cô thu tay vào, và mômen động lượng của cô giữ nguyên. Động năng của cô thì không. Vận tốc góc tăng bao nhiêu lần thì động năng cũng tăng bấy nhiêu lần. Năng lượng đó từ đâu ra? Viên đạn bắn vào cánh cửa rồi cắm lại trong gỗ là trường hợp ngược lại. Mômen động lượng đối với bản lề giữ nguyên, nhưng gần như toàn bộ động năng bị mất. Mục này đặt mômen động lượng cạnh năng lượng và động lượng của Chương 6 và Chương 5, rồi chỉ ra trong mỗi bài toán đại lượng nào được bảo toàn.

## Động năng của chuyển động quay

Một vật rắn quay với vận tốc góc $\omega$ quanh một trục cố định có động năng $K = \tfrac12 I\omega^2$, như Chương 8 đã chỉ ra. Theo @eq:l-i-omega, $\omega = L_z/I$, nên
$$ K = \tfrac12 I\omega^2 = \frac{L_z^2}{2I} . $$ {#eq:k-rot-l}
Đây là dạng quay của biểu thức $K = p^2/(2m)$ cho một hạt. Khi $L_z$ không đổi và $I$ giảm, $K$ tăng. Năng lượng không tự nhiên mà có. Vận động viên dùng cơ bắp sinh công để kéo tay vào, vì hai bàn tay của cô, đang chạy trên đường tròn, cần một lực hướng vào trục thì mới dịch vào trong được. Lực đó là nội lực, nên mômen toàn phần của các nội lực bằng không. Nhưng nó tác dụng dọc theo đường đi của bàn tay, nên nó sinh công. Nội lực không làm thay đổi được mômen động lượng toàn phần, nhưng có thể làm thay đổi động năng.

::: example ex:skater-energy (Công của đôi tay vận động viên trượt băng)
Xét vận động viên trượt băng ở @ex:skater-spin: $I_1 = \qty{3.5}{kg m^2}$ khi quay với tần số $f_1 = \qty{1.5}{Hz}$, sau đó $I_2 = \qty{1.2}{kg m^2}$. Tìm động năng của cô trước và sau, và công của cơ bắp.

*Ước lượng.* $L$ không đổi và $I$ giảm khoảng 3 lần, nên $K$ tăng khoảng 3 lần. $\omega_1 \approx \qty{9}{rad/s}$, nên $K_1 \approx \tfrac12\times\qty{3.5}{kg m^2}\times(\qty{9}{rad/s})^2 \approx \qty{140}{J}$, và công vào khoảng $\qty{300}{J}$.

*Lời giải.* $\omega_1 = 2\pi f_1 = \qty{9.425}{rad/s}$ và $L = I_1\omega_1 = \qty{32.99}{kg m^2/s}$. Theo @eq:k-rot-l,
$$ K_1 = \frac{L^2}{2I_1} = \frac{(\qty{32.99}{kg m^2/s})^2}{2\times\qty{3.5}{kg m^2}} = \qty{155}{J}, \qquad K_2 = \frac{L^2}{2I_2} = \frac{(\qty{32.99}{kg m^2/s})^2}{2\times\qty{1.2}{kg m^2}} = \qty{453}{J} . $$
Cơ bắp của cô sinh công $W = K_2 - K_1 = \qty{298}{J}$.

*Kiểm tra.* $K_2/K_1 = 2{,}92 = I_1/I_2$, đúng như @eq:k-rot-l cho biết. Nếu cô thu tay trong $\qty{0.5}{s}$ thì công suất trung bình là $\qty{600}{W}$: một nỗ lực mạnh nhưng ngắn, giống như chạy nhanh lên cầu thang. Khi cô dang tay ra trở lại, năng lượng quay về cơ bắp và biến thành nhiệt.
:::

@fig:skater-energy biểu diễn $\omega$ và $K$ theo $I$ khi $L$ không đổi. Hai đường cong là $\omega = L/I$ và $K = L^2/(2I)$: cả hai đều tăng khi $I$ giảm.

::: figure fig:skater-energy {fig=m1-09-skater-energy width=1}
Vận động viên trượt băng ở @ex:skater-energy, với $L = \qty{33.0}{kg m^2/s}$ không đổi. (a) Vận tốc góc $\omega = L/I$ của cô theo mômen quán tính. (b) Động năng $K = L^2/(2I)$ của cô. Khi cô thu tay từ $I_1$ về $I_2$, cơ bắp cung cấp năng lượng $K_2 - K_1 = \qty{298}{J}$, phần đánh dấu bằng dấu ngoặc.
:::

## Va chạm với vật có trục quay

[Một viên đạn]{.idx key="va chạm!với vật có trục quay"} $\qty{10}{g}$ bay với tốc độ $\qty{400}{m/s}$ vuông góc vào một cánh cửa và cắm lại trong gỗ. Cánh cửa quay quanh bản lề. Cửa quay nhanh đến đâu? @fig:bullet-rod vẽ cánh cửa nhìn từ trên xuống.

::: figure fig:bullet-rod {fig=m1-09-bullet-rod width=1}
Một cánh cửa nhìn từ trên xuống, bản lề ở $O$. (a) Một viên đạn khối lượng $m$ chạm cửa ở khoảng cách $d$ tính từ bản lề. (b) Sau va chạm, cánh cửa và viên đạn cùng quay với vận tốc góc $\omega$. Trong thời gian va chạm ngắn, bản lề đẩy cánh cửa bằng một lực lớn $\mathbf{F}_{\text{h}}$. Lực này đi qua $O$, nên không gây mômen lực đối với $O$, và mômen động lượng đối với $O$ trước và sau va chạm là như nhau.
:::

Trong va chạm, viên đạn và cánh cửa đẩy nhau bằng những lực lớn, nhưng đó là nội lực. Bản lề cũng đẩy cánh cửa, và lực này là ngoại lực và cũng lớn. Vì vậy động lượng của viên đạn và cánh cửa không được bảo toàn. Nhưng lực của bản lề đặt tại $O$, nên mômen của nó đối với $O$ bằng không. Trọng lực và các lực khác thì nhỏ, còn va chạm thì ngắn, nên chúng chỉ làm $\mathbf{L}$ thay đổi rất ít. Mômen động lượng đối với bản lề trước và sau va chạm là như nhau.

::: example ex:bullet-door (Viên đạn bắn vào cánh cửa)
Viên đạn khối lượng $m = \qty{0.010}{kg}$ chuyển động với tốc độ $v = \qty{400}{m/s}$ và chạm cửa ở $d = \qty{0.80}{m}$ tính từ bản lề. Cánh cửa có khối lượng $M = \qty{20}{kg}$ và bề rộng $\ell = \qty{0.90}{m}$. Tìm $\omega$ sau va chạm và phần động năng còn lại.

*Ước lượng.* Cánh cửa là một tấm phẳng mỏng quay quanh cạnh của nó, nên $I \approx \tfrac13 M\ell^2 \approx \qty{5}{kg m^2}$. Mômen động lượng là $L = mvd \approx \qty{3}{kg m^2/s}$, nên $\omega \approx L/I \approx \qty{0.6}{rad/s}$.

*Lời giải.* Cánh cửa quay quanh cạnh của nó, nên $I_{\text{door}} = \tfrac13 M\ell^2 = \qty{5.40}{kg m^2}$. Viên đạn nằm trong cửa thêm vào $md^2 = \qty{0.0064}{kg m^2}$. Mômen động lượng đối với bản lề trước va chạm là $mvd = \qty{3.20}{kg m^2/s}$. Sau va chạm,
$$ \omega = \frac{mvd}{I_{\text{door}} + md^2} = \frac{\qty{3.20}{kg m^2/s}}{\qty{5.406}{kg m^2}} = \qty{0.592}{rad/s} . $$
Động năng là $\tfrac12mv^2 = \qty{800}{J}$ trước va chạm và $\tfrac12(I_{\text{door}} + md^2)\omega^2 = \qty{0.95}{J}$ sau va chạm. Chỉ còn lại $0{,}12$ phần trăm. Phần còn lại biến thành nhiệt và làm hỏng gỗ.

*Kiểm tra.* Động lượng không được bảo toàn: trước va chạm nó là $mv = \qty{4.0}{kg m/s}$. Sau va chạm, khối tâm của cánh cửa chuyển động với tốc độ $\tfrac12\ell\omega = \qty{0.27}{m/s}$, ứng với $\qty{5.3}{kg m/s}$. Bản lề đã bù phần chênh lệch, bằng một xung lượng $\qty{1.3}{N s}$.
:::

Va chạm này là một va chạm mềm thuộc loại đã gặp ở Chương 7, chỉ khác là có bản lề thay cho một vật tự do. Mômen động lượng đối với bản lề đóng vai trò mà động lượng đã đóng ở đó. Với một cánh cửa tự do, nằm trên mặt băng, thì cả động lượng lẫn mômen động lượng đối với khối tâm đều được bảo toàn; @exr:rod-hit-end dùng cả hai.

## Hai vật đẩy nhau

Một [bàn xoay]{.idx} nặng có thể quay quanh một trục thẳng đứng với ma sát nhỏ. Một người đứng ở mép bàn, lúc đầu cả hai đều đứng yên. Người đó bắt đầu đi dọc theo mép bàn. Bàn xoay quay theo chiều ngược lại, như @fig:turntable-walker cho thấy. Người và bàn đẩy nhau qua lực ma sát ở đế giày, và các lực này là nội lực. Trục không gây mômen lực đối với trục quay. Vì vậy $L_z$ toàn phần vẫn bằng không: mômen động lượng của người theo một chiều bằng và ngược với mômen động lượng của bàn.

::: figure fig:turntable-walker {fig=m1-09-turntable-walker width=1}
Một người đi ngược chiều kim đồng hồ dọc theo mép một bàn xoay lúc đầu đứng yên. (a) Bàn xoay quay theo chiều kim đồng hồ, để mômen động lượng toàn phần vẫn bằng không. (b) Góc mà người và bàn quay được theo thời gian, so với mặt đất: mômen động lượng của chúng bằng nhau và ngược chiều tại mọi thời điểm. Sau một vòng so với bàn, người chỉ đi được hai phần ba vòng so với mặt đất.
:::

::: example ex:turntable-walker (Người đi trên bàn xoay)
Bàn xoay là một đĩa đồng chất khối lượng $M = \qty{200}{kg}$ và bán kính $R = \qty{1.5}{m}$. Một người khối lượng $m = \qty{50}{kg}$ đi dọc theo mép bàn với tốc độ $u = \qty{1.0}{m/s}$ so với bàn. Tìm vận tốc góc của bàn và tốc độ của người so với mặt đất.

*Ước lượng.* Đĩa có $I = \tfrac12 MR^2 = \qty{225}{kg m^2}$, gấp đôi $mR^2 \approx \qty{110}{kg m^2}$ của người. Vì vậy bàn nhận khoảng một phần ba chuyển động: $\omega \approx -\tfrac13 u/R \approx -\qty{0.2}{rad/s}$.

*Lời giải.* Gọi $\omega$ là vận tốc góc của bàn (dương khi ngược chiều kim đồng hồ). Tốc độ của người so với mặt đất là $u + \omega R$. Mômen động lượng toàn phần đối với trục bằng không:
$$ mR(u + \omega R) + I\omega = 0, \qquad \omega = -\frac{mRu}{I + mR^2} = -\frac{\qty{75}{kg m^2/s}}{\qty{337.5}{kg m^2}} = -\qty{0.222}{rad/s} . $$
Tốc độ của người so với mặt đất là $u + \omega R = \qty{1.0}{m/s} - \qty{0.333}{m/s} = \qty{0.67}{m/s}$.

*Kiểm tra.* Mômen động lượng của người là $mR(u + \omega R) = \qty{50}{kg m^2/s}$ và của bàn là $I\omega = -\qty{50}{kg m^2/s}$: tổng của chúng bằng không. Tỉ số $0{,}67/1{,}0 = 2/3$ chính là phần vòng trên @fig:turntable-walker.
:::

Khi người dừng bước, bàn cũng dừng lại: tổng vẫn bằng không. Như vậy bàn đã quay được một góc xác định, và người cũng vậy, mà không cần mômen lực nào từ bên ngoài. Một vật có thể đổi hướng mặt của nó khi mômen động lượng bằng không, nếu các bộ phận của nó lần lượt chuyển động. Một con mèo rơi ngửa dùng cách này để tiếp đất bằng bốn chân.

## Đại lượng nào được bảo toàn

Ba định luật bảo toàn của tập sách này có ba điều kiện. Động lượng được bảo toàn khi tổng ngoại lực bằng không (Chương 5). Mômen động lượng đối với một điểm được bảo toàn khi tổng mômen ngoại lực đối với điểm đó bằng không. Cơ năng được bảo toàn khi các lực sinh công đều là lực thế (Chương 6). Bảng dưới đây tóm tắt các trường hợp của mục này.

| Trường hợp | Động lượng | Mômen động lượng | Cơ năng |
| --- | --- | --- | --- |
| Vận động viên trượt băng thu tay | bảo toàn | bảo toàn | tăng: cơ bắp sinh công |
| Đạn bắn vào cửa có bản lề | không bảo toàn: bản lề đẩy | bảo toàn đối với bản lề | mất gần hết |
| Đạn bắn vào thanh tự do trên mặt băng | bảo toàn | bảo toàn đối với khối tâm | mất một phần |
| Người đi trên bàn xoay | không bảo toàn: trục đẩy | bảo toàn đối với trục | tăng: người sinh công |
| Sao chổi trên quỹ đạo | không bảo toàn: Mặt Trời hút | bảo toàn đối với Mặt Trời | bảo toàn |

Động lượng và mômen động lượng là vectơ, và mỗi đại lượng có thể được bảo toàn theo một phương nhưng không theo phương khác. Năng lượng là một số. Các nội lực triệt tiêu nhau từng đôi trong động lượng và mômen động lượng, nhưng chúng vẫn có thể sinh công và làm thay đổi năng lượng. Khi bắt đầu một bài toán, hãy lần lượt xét ba điều kiện đó.

::: check chk:l-and-energy
1. Một bánh xe có $I = \qty{0.50}{kg m^2}$ quay với vận tốc góc $\qty{10}{rad/s}$. Tìm $L$ và $K$.
2. Một bánh xe thứ hai đang đứng yên, có cùng $I$, lắp trên cùng trục, rơi xuống bánh thứ nhất và hai bánh dính vào nhau. Tìm $\omega$ sau đó, và phần $K$ còn lại.
3. Trong @ex:bullet-door, viên đạn chạm cửa ở $\qty{0.30}{m}$ tính từ bản lề thay vì $\qty{0.80}{m}$. Cánh cửa quay nhanh hơn hay chậm hơn?
4. Khi vận động viên trượt băng dang tay ra trở lại, cô sinh công dương hay âm? Năng lượng đi đâu?
:::
