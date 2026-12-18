---
title: Lời giải
source: content/M1-mechanics/10-statics/solutions.md
source_hash: "b35d7973"
translator: agent:m1ch10
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:statics-ready
1. $\tau = rF = 0{,}25 \times 20\ \mathrm{N\,m} = 5{,}0\ \mathrm{N\,m}$.
2. $f_{s,\max} = \mu_s mg = 0{,}50 \times 12 \times 9{,}81\ \mathrm{N} = 59\ \mathrm{N}$ (58,9 N).
3. $x_\mathrm{cm} = (2{,}0 \times 0 + 3{,}0 \times 1{,}0)/5{,}0\ \mathrm{m} = 0{,}60\ \mathrm{m}$.
4. Không bền. $U'(0) = 0$ và $U''(0) = -U_0/b^2 < 0$, nên $x = 0$ là một cực đại của $U$.
5. Cộng hai phương trình: $3a = 6$, nên $a = 2$ và $b = 3$.
:::

::: answer chk:equilibrium
1. Không. Các lực có thể có tổng bằng không mà vẫn cho một mômen lực. Hai lực bằng nhau và ngược chiều tác dụng lên hai đầu của một vô lăng, cùng với một lực thứ ba bằng không, tạo thành một ngẫu lực: vô lăng bắt đầu quay.
2. $H_x$ và $H_y$ tác dụng tại bản lề, nên cánh tay đòn của chúng đối với bản lề bằng không. Phần nằm ngang của lực căng tác dụng dọc theo thanh, trên một đường đi qua bản lề, nên cánh tay đòn của nó cũng bằng không.
3. Đối với gốc tọa độ, $\tau_z = xF_y - yF_x = 3 \times 10 - 4 \times 0 = 30\ \mathrm{N\,m}$. Đối với $(3, 0)\ \mathrm{m}$, vị trí của điểm đặt lực là $(0, 4)\ \mathrm{m}$, nên $\tau_z = 0 \times 10 - 4 \times 0 = 0$: giá của lực đi qua điểm đó.
4. Mỗi gối đỡ cho $W/2$. Dầm và các gối đỡ của nó đối xứng qua điểm giữa, nên không có gì khiến một gối đỡ chịu nhiều hơn gối đỡ kia. Tính chất đã dùng là trọng tâm của một cái dầm đồng chất nằm ở điểm giữa của nó.
:::

::: answer chk:centre-of-gravity
1. Ở tâm của chiếc vòng, nơi không có vật chất. Lấy một chữ L gồm hai thanh bằng nhau dài $\ell$ gặp nhau ở một góc. Trọng tâm của nó ở trung điểm của đoạn thẳng nối trung điểm của hai thanh, cách mỗi thanh một khoảng $\ell/4$, cũng ở ngoài vật chất.
2. Trên một đinh ghim tự do, tấm bìa quay cho đến khi tổng mômen lực đối với đinh ghim bằng không, điều này đặt trọng tâm trên đường thẳng đứng đi qua đinh ghim. Nếu đinh ghim giữ chặt tấm bìa, đinh ghim có thể cho một mômen lực, và tấm bìa có thể treo ở bất kì vị trí nào.
3. Cân phía đầu. Hai tay dịch về phía đầu, nên trọng tâm của người dịch về phía đầu, và gối đỡ ở đó chịu nhiều trọng lượng hơn.
4. Có, với độ gần đúng tốt. Trường hấp dẫn của Mặt Trăng thay đổi một lượng không đáng kể trên một vật có kích thước vài mét. Vậy trường là đều trên vật, và trong một trường đều hai điểm này trùng nhau.
:::

::: answer chk:levers-and-beams
1. Cách trục quay $1{,}0\ \mathrm{m}$, ở phía bên kia: $30 \times x = 20 \times 1{,}5$, nên $x = 1{,}0\ \mathrm{m}$.
2. Lực không thay đổi. Lực của cơ, lực của khớp, trọng lượng của cẳng tay và trọng lượng của vật đều thẳng đứng, nên mỗi cánh tay đòn là khoảng cách theo phương ngang tính từ khuỷu tay. Khi cẳng tay chúc xuống dưới phương ngang $30^\circ$, mỗi khoảng cách này bằng $\cos 30^\circ$ lần khoảng cách khi cẳng tay nằm ngang, và $\cos 30^\circ$ bị triệt tiêu trong phương trình mômen lực.
3. Khi người đứng ngay trên $B$, người không có cánh tay đòn đối với $B$. Các mômen lực đối với $B$ cho $F_A \times 2{,}50\ \mathrm{m} = 30 \times 9{,}81 \times 1{,}00\ \mathrm{N\,m}$, nên $F_A = 118\ \mathrm{N}$ và $F_B = 883\ \mathrm{N} - 118\ \mathrm{N} = 765\ \mathrm{N}$.
4. Không, kệ là siêu tĩnh. Với các tải trọng thẳng đứng lên một cái kệ thẳng, có hai phương trình, phương trình của các lực thẳng đứng và phương trình mômen lực đối với một điểm, và ba lực chưa biết của các giá đỡ.
:::

## Bài tập

::: answer exr:seesaw
(a) Cách trục quay $1{,}4\ \mathrm{m}$ (1,41 m), ở phía bên kia. (b) $7{,}1 \times 10^2\ \mathrm{N}$ (706 N), hướng lên.
:::

::: solution exr:seesaw
(a) Tấm ván đồng chất và trục quay ở điểm giữa của nó, nên trọng lượng của ván không có cánh tay đòn. Các mômen lực đối với trục quay cho $32\ \mathrm{kg} \times g \times x = 30\ \mathrm{kg} \times g \times 1{,}5\ \mathrm{m}$, nên $x = 1{,}41\ \mathrm{m}$. Giá trị của $g$ bị triệt tiêu.

(b) Phương trình lực cho lực của trục quay: $F = (30 + 32 + 10) \times 9{,}81\ \mathrm{N} = 706\ \mathrm{N}$, hướng lên. Trục quay đỡ trọng lượng của hai em bé và của tấm ván.
:::

::: answer exr:door-hinges
(a) Mỗi bản lề $66\ \mathrm{N}$: bản lề trên kéo cửa về phía khung cửa, bản lề dưới đẩy cửa ra xa khung. (b) Chỉ tìm được tổng của chúng, $235\ \mathrm{N}$; với giả thiết hai bản lề chia đều, mỗi bản lề $118\ \mathrm{N}$.
:::

::: solution exr:door-hinges
(a) Lấy mômen lực đối với bản lề dưới, để cả hai lực của bản lề này không có mặt trong phương trình. Trọng lượng $24 \times 9{,}81\ \mathrm{N} = 235\ \mathrm{N}$ tác dụng cách đường thẳng qua hai bản lề $0{,}45\ \mathrm{m}$ và có xu hướng làm phần trên của cửa quay ra xa khung. Lực nằm ngang $F$ của bản lề trên có cánh tay đòn $1{,}60\ \mathrm{m}$: $F \times 1{,}60\ \mathrm{m} = 235{,}4\ \mathrm{N} \times 0{,}45\ \mathrm{m}$, nên $F = 66\ \mathrm{N}$ (66,2 N). Bản lề trên phải kéo phần trên của cửa về phía khung. Các lực nằm ngang có tổng bằng không, nên bản lề dưới đẩy phần dưới của cửa ra xa khung với lực $66\ \mathrm{N}$. Các con vít của bản lề trên chịu kéo, và bạn thấy điều này khi một cánh cửa cũ bị xệ.

(b) Các lực thẳng đứng của hai bản lề không có cánh tay đòn đối với đường thẳng qua hai bản lề và có tổng bằng $235\ \mathrm{N}$, nhưng không phương trình cân bằng nào cho phần của mỗi bản lề. Cánh cửa là siêu tĩnh đối với các lực thẳng đứng. Phần chia phụ thuộc vào việc mỗi bản lề được lắp khít đến đâu. Nếu bạn giả thiết hai bản lề chịu như nhau, mỗi bản lề chịu $118\ \mathrm{N}$.
:::

::: answer exr:l-bracket
(a) Cách mỗi mép ngoài $13{,}6\ \mathrm{cm}$, trên đường chéo đi qua góc ngoài. (b) Không: nó nằm ở góc trống của chữ L. (c) Dọc theo đường chéo đó, hợp với mỗi cánh góc $45^\circ$.
:::

::: solution exr:l-bracket
(a) Đặt góc ngoài tại gốc tọa độ, với hai cánh nằm dọc theo hai trục. Chia chữ L thành hai hình chữ nhật. Hình thứ nhất có kích thước $40\ \mathrm{cm} \times 10\ \mathrm{cm}$ dọc theo trục $x$, với diện tích $400\ \mathrm{cm^2}$ và tâm tại $(20, 5)\ \mathrm{cm}$. Hình thứ hai có kích thước $10\ \mathrm{cm} \times 30\ \mathrm{cm}$ dọc theo trục $y$, với diện tích $300\ \mathrm{cm^2}$ và tâm tại $(5, 25)\ \mathrm{cm}$. Tấm thép đồng chất, nên khối lượng của mỗi phần tỉ lệ với diện tích của nó:
$$ x_\mathrm{cg} = \frac{400 \times 20 + 300 \times 5}{700}\ \mathrm{cm} = 13.6\ \mathrm{cm} , \qquad y_\mathrm{cg} = \frac{400 \times 5 + 300 \times 25}{700}\ \mathrm{cm} = 13.6\ \mathrm{cm} . $$
Hai giá trị bằng nhau, đúng như tính đối xứng của chữ L qua đường chéo của nó đòi hỏi.

(b) Phần thép chỉ chiếm vùng $x < 10\ \mathrm{cm}$ hoặc $y < 10\ \mathrm{cm}$. Điểm $(13{,}6;\ 13{,}6)\ \mathrm{cm}$ không thuộc vùng nào, nên nó nằm ở góc trong bị khoét trống.

(c) Dây dọi treo từ góc ngoài đi qua trọng tâm, nên nó rủ xuống dọc theo đường chéo $y = x$, trục đối xứng của chữ L.
:::

::: answer exr:stool
$211\ \mathrm{N}$ ở mỗi chân trong hai chân nằm trên trục $x$ và $264\ \mathrm{N}$ ở chân thứ ba.
:::

::: solution exr:stool
Trọng lượng là $70 \times 9{,}81\ \mathrm{N} = 687\ \mathrm{N}$. Lấy mômen lực đối với trục $x$, đường thẳng đi qua hai chân đầu. Chỉ chân thứ ba và trọng lượng có cánh tay đòn đối với trục này, bằng tọa độ $y$ của chúng: $F_3 \times 0{,}52\ \mathrm{m} = 687\ \mathrm{N} \times 0{,}20\ \mathrm{m}$, nên $F_3 = 264\ \mathrm{N}$. Hai chân đầu và điểm nằm dưới người đối xứng qua đường thẳng $x = 0{,}30\ \mathrm{m}$, và các mômen lực đối với đường thẳng đó cho $F_1 = F_2$. Các lực thẳng đứng cho $F_1 + F_2 = 687\ \mathrm{N} - 264\ \mathrm{N}$, nên $F_1 = F_2 = 211\ \mathrm{N}$.

Với các lực vuông góc với mặt sàn, một vật có ba phương trình: phương trình của các lực thẳng đứng và các phương trình mômen lực đối với hai trục nằm ngang. Ba chân cho ba ẩn số, và các phương trình xác định được chúng. Bốn chân cho bốn ẩn số, nên cái ghế bốn chân là siêu tĩnh.
:::

::: answer exr:sign-strut
Lực căng là $222\ \mathrm{N}$. Bản lề đẩy với lực $290\ \mathrm{N}$, hướng lên trên phương ngang góc $40^\circ$, ra xa tường.
:::

::: solution exr:sign-strut
Lấy mômen lực đối với bản lề. Tấm biển kéo xuống tại đầu trên, cách tường $1{,}00\ \mathrm{m}$, và trọng lượng của thanh chống đặt tại điểm giữa của nó, cách tường $0{,}50\ \mathrm{m}$. Sợi cáp kéo theo phương ngang về phía tường tại đầu trên, cao hơn bản lề $0{,}75\ \mathrm{m}$:
$$ F_T \times 0.75\ \mathrm{m} = 15 \times 9.81 \times 1.00\ \mathrm{N\,m} + 4.0 \times 9.81 \times 0.50\ \mathrm{N\,m} = 166.8\ \mathrm{N\,m} , $$
nên $F_T = 222\ \mathrm{N}$. Các lực nằm ngang cho bản lề một lực đẩy $222\ \mathrm{N}$ ra xa tường. Các lực thẳng đứng cho nó một lực đẩy $(15 + 4{,}0) \times 9{,}81\ \mathrm{N} = 186\ \mathrm{N}$ hướng lên. Hợp lại, chúng cho $\sqrt{222^2 + 186^2}\ \mathrm{N} = 290\ \mathrm{N}$, hướng lên trên phương ngang góc $\arctan(186/222) = 40^\circ$.

Lực của bản lề không nằm dọc theo thanh chống, thanh này hợp với phương ngang góc $\arctan(0{,}75/1{,}00) = 37^\circ$. Một thanh chống có trọng lượng không phải là một thanh của giàn: trọng lượng tác dụng ở giữa hai đầu thanh, nên các lực ở hai đầu không nhất thiết nằm dọc theo thanh.
:::

::: answer exr:tower-crane
(a) $589\ \mathrm{kN\,m}$, về phía đối trọng. (b) $3{,}0\ \mathrm{t}$ ở $40\ \mathrm{m}$, $6{,}0\ \mathrm{t}$ ở $20\ \mathrm{m}$. (c) Tải lớn nhất giảm khi khoảng cách tăng.
:::

::: solution exr:tower-crane
(a) Đối trọng cho $15\ \mathrm{t} \times g \times 10\ \mathrm{m} = 150\ \mathrm{t\,m} \times g$ và cánh tay cần cho $5{,}0\ \mathrm{t} \times g \times 18\ \mathrm{m} = 90\ \mathrm{t\,m} \times g$ theo chiều ngược lại. Tổng mômen lực là $60\ \mathrm{t\,m} \times g = 60\,000 \times 9{,}81\ \mathrm{N\,m} = 589\ \mathrm{kN\,m}$, về phía đối trọng.

(b) Một tải $m$ ở khoảng cách $d$ thêm mômen lực $mgd$ về phía cánh tay cần. Tổng mômen lực về phía cánh tay cần là $(90 + md - 150)\ \mathrm{t\,m} \times g$, và nó không được lớn hơn $60\ \mathrm{t\,m} \times g$. Vậy $md \le 120\ \mathrm{t\,m}$: $m \le 3{,}0\ \mathrm{t}$ ở $40\ \mathrm{m}$ và $m \le 6{,}0\ \mathrm{t}$ ở $20\ \mathrm{m}$.

(c) Giới hạn áp dụng cho tích $md$, không phải cho $m$. Cần trục có thể nâng một tải nặng ở gần tháp nhưng chỉ nâng được một tải nhẹ ở đầu cánh tay cần. Các cần trục thật còn có giới hạn do độ bền của móc và cáp, nên bảng tải trọng thôi tăng ở gần tháp.
:::

::: answer exr:knee-squat
Khoảng $1{,}5\ \mathrm{kN}$, khoảng 2 lần trọng lượng của bạn.
:::

::: solution exr:knee-squat
Lấy mômen lực đối với đầu gối cho cẳng chân và bàn chân. Sàn đẩy lên bàn chân với lực bằng trọng lượng của bạn, $70 \times 9{,}81\ \mathrm{N} = 687\ \mathrm{N}$, trên một đường cách đầu gối $0{,}11\ \mathrm{m}$. Gân kéo với cánh tay đòn $0{,}05\ \mathrm{m}$:
$$ F_T \times 0.05\ \mathrm{m} \approx 687\ \mathrm{N} \times 0.11\ \mathrm{m} , $$
nên $F_T \approx 1{,}5\ \mathrm{kN}$, gấp $0{,}11/0{,}05 = 2{,}2$ lần trọng lượng của bạn. Dữ liệu có một hoặc hai chữ số có nghĩa, nên hãy nói khoảng $1{,}5\ \mathrm{kN}$, khoảng hai lần trọng lượng của bạn.

Khi ngồi xổm sâu, đường tác dụng của trọng lượng dịch ra xa hơn về phía sau đầu gối, nên cánh tay đòn của tải tăng lên trong khi cánh tay đòn của gân gần như không đổi. Với một thanh tạ có khối lượng bằng cơ thể bạn đặt trên vai, lực căng lại tăng gấp đôi. Lực của khớp, lực ép xương bánh chè lên xương, cũng tăng theo cách đó.
:::

::: answer exr:plank-roof
(a) $0{,}13\ \mathrm{m}$ (12,5 cm). (b) Đừng làm thế: hãy cố định tấm ván, hoặc đặt một vật nặng lên đầu trong của nó.
:::

::: solution exr:plank-roof
(a) Khi tấm ván sắp lật, mái chỉ đẩy lên ván tại mép mái. Gọi $a$ là đoạn ván nhô ra. Lấy mômen lực đối với mép mái. Người thợ sơn, ở đầu ngoài, có cánh tay đòn $a$. Trọng tâm của tấm ván ở điểm giữa, cách đầu ngoài $1{,}0\ \mathrm{m}$, nên cánh tay đòn của nó ở phía bên kia là $(1{,}0\ \mathrm{m} - a)$. Ở giới hạn, $70\ \mathrm{kg} \times g \times a = 10\ \mathrm{kg} \times g \times (1{,}0\ \mathrm{m} - a)$, nên $a = 10/80\ \mathrm{m} = 0{,}13\ \mathrm{m}$ (12,5 cm).

(b) Một tấm ván chỉ nhô ra $12{,}5\ \mathrm{cm}$ thì vô ích đối với người thợ sơn, còn khi nhô ra xa hơn, tấm ván sẽ lật ngay khi người thợ sơn bước qua mép mái. Hãy cố định đầu trong vào mái, hoặc đặt một vật nặng lên đó. Một vật nặng $M$ đặt ở đầu trong, xa mép mái hơn trọng tâm của tấm ván $1{,}0\ \mathrm{m}$, cho phép phần nhô ra dài hơn mà vẫn an toàn. Tốt hơn nữa, hãy dùng giàn giáo.
:::
