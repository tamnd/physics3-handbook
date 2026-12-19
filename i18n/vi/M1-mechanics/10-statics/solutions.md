---
title: Lời giải
source: content/M1-mechanics/10-statics/solutions.md
source_hash: "228d3571"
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

::: answer chk:ladder
1. $45^\circ$. Với $\mu_w = 0$, @eq:ladder-slip cho $\tan\theta_\text{min} = 1/(2 \times 0{,}50) = 1$.
2. Mỗi lực trong các phương trình tỉ lệ với $mg$: trọng lượng, và qua các phương trình lực, cả các phản lực pháp tuyến và các lực ma sát. Vì vậy $m$ bị giản ước khỏi phương trình mômen lực, và $L$ cũng vậy, vì mỗi cánh tay đòn tỉ lệ với $L$.
3. Có, với một khoảng dư rất nhỏ. Với $M = 20\ \mathrm{kg}$ ở $s = 1$, @eq:ladder-climber cho $\mu_\text{need} = (6 + 20) \times 0{,}364/32 = 0{,}296$, nhỏ hơn $0{,}30$ một chút. Gần như không có biên an toàn, nên một sai số nhỏ của $\mu_f$ sẽ làm thang trượt.
4. Dưới trọng tâm mới, giữa điểm giữa của thanh và cái búa. Lập luận trong bài chỉ dùng các khoảng cách tới trọng tâm, nên hai ngón tay luôn dồn về phía trọng tâm, dù nó nằm ở đâu.
:::

::: answer chk:stability
1. Đứng trên đáy phẳng thì nó ở cân bằng bền: khi nghiêng, trọng tâm của nó được nâng lên. Nằm nghiêng thì nó ở cân bằng phiếm định: nó lăn, và trọng tâm của nó giữ nguyên độ cao. Dựng trên mũi nhọn thì nó ở cân bằng không bền: khi nghiêng, trọng tâm của nó hạ xuống.
2. $\tan\phi_\text{tip} = 0{,}30/0{,}90$, nên $\phi_\text{tip} = 18^\circ$ ($18{,}4^\circ$). Góc này không đổi: cát lấp đầy hộp một cách đều giữ trọng tâm ở tâm, và góc chỉ phụ thuộc vào hình dạng.
3. Đứng dạng chân cho mặt chân đế lớn hơn. Khi xe buýt tăng tốc, giảm tốc hay rẽ, đường thẳng đứng qua trọng tâm của bạn dịch chuyển trong hệ quy chiếu gắn với xe buýt, và một mặt chân đế rộng hơn giữ nó ở bên trong khi bị đẩy mạnh hơn.
4. $\tfrac{L}{2}(1 + \tfrac12 + \tfrac13 + \tfrac14 + \tfrac15) = \tfrac{L}{2} \times 2{,}283 = 1{,}14\,L$.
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

::: answer exr:fridge-tilt
(a) $18^\circ$ ($18{,}4^\circ$). (b) Không. (c) Lớn hơn.
:::

::: solution exr:fridge-tilt
(a) Tủ lạnh quay quanh cạnh sau. Nó lật khi trọng tâm của nó ở ngay trên cạnh đó, tức là khi $\tan\phi_\text{tip} = 0{,}60/1{,}80$ theo @eq:tipping-angle, nên $\phi_\text{tip} = 18^\circ$ ($18{,}4^\circ$).

(b) Không. Góc lật phụ thuộc vào vị trí của trọng tâm, không phụ thuộc vào khối lượng. Một tủ lạnh rỗng cần một lực đẩy nhỏ hơn để nghiêng tới $18^\circ$, nhưng nó lật ở cùng góc đó.

(c) Cạnh sau cách trọng tâm $0{,}30\ \mathrm{m}$ theo phương ngang, ở bất kỳ độ cao nào. Khi trọng tâm ở độ cao $y < 0{,}90\ \mathrm{m}$, $\tan\phi_\text{tip} = 0{,}30\ \mathrm{m}/y$ lớn hơn, nên góc lật lớn hơn.
:::

::: answer exr:ladder-person
(a) Tường đẩy với lực $240\ \mathrm{N}$, sàn đẩy lên với lực $883\ \mathrm{N}$, và lực ma sát của sàn là $240\ \mathrm{N}$ hướng về phía tường. (b) $0{,}27$ (0,272).
:::

::: solution exr:ladder-person
(a) Tường nhẵn, nên lực duy nhất của nó là phản lực pháp tuyến $N_w$, nằm ngang. Các lực theo phương thẳng đứng cho $N_f = (15 + 75) \times 9{,}81\ \mathrm{N} = 883\ \mathrm{N}$. Lấy mômen lực đối với chân thang. Trọng lượng của thang tác dụng tại điểm cách chân $2{,}5\ \mathrm{m}$ dọc theo thang và trọng lượng của người tại điểm cách chân $3{,}0\ \mathrm{m}$, mỗi lực có cánh tay đòn bằng khoảng cách đó nhân với $\cos 65^\circ$. Tường tác dụng tại điểm cách chân $5{,}0\ \mathrm{m}$ dọc theo thang, với cánh tay đòn $5{,}0\ \mathrm{m} \times \sin 65^\circ$:
$$ N_w \times 5.0 \sin 65^\circ = (15 \times 2.5 + 75 \times 3.0) \times 9.81 \times \cos 65^\circ , $$
nên $N_w = 240\ \mathrm{N}$. Các lực theo phương ngang cho lực ma sát của sàn, $f_f = N_w = 240\ \mathrm{N}$, hướng về phía tường.

(b) Thang đứng yên nếu $f_f \leq \mu_f N_f$, nên $\mu_f \geq 240/883 = 0{,}27$. Đây là @eq:ladder-climber với $s = 0{,}60$: $(7{,}5 + 45) \times \cot 65^\circ/90 = 0{,}272$.
:::

::: answer exr:crate-tip-or-slide
(a) Xem lời giải. (b) Nó trượt trước, ở góc $22^\circ$ ($21{,}8^\circ$). (c) Nó lật trước, ở góc $27^\circ$ ($26{,}6^\circ$).
:::

::: solution exr:crate-tip-or-slide
(a) Thùng đứng vuông góc với mặt dốc, nên trong hệ quy chiếu gắn với thùng, phương thẳng đứng bị quay đi một góc $\alpha$. Đường thẳng đứng qua trọng tâm chạm tới cạnh dưới của đáy thùng khi $\tan\alpha = (0{,}30\ \mathrm{m})/(0{,}60\ \mathrm{m}) = b/h$, giống như một cái hộp nghiêng một góc $\alpha$ trên sàn nằm ngang. Quá góc đó, mômen lực của trọng lượng đối với cạnh dưới làm thùng lật, và phản lực pháp tuyến không thể ngăn nó, vì phản lực này tác dụng bên trong đáy. Vậy thùng lật ở $\alpha = \phi_\text{tip} = \arctan 0{,}50 = 26{,}6^\circ$.

(b) Một vật trên mặt dốc trượt khi $\tan\alpha > \mu_s$, như trong @lab:friction-tilt. Với $\mu_s = 0{,}40$ điều này xảy ra ở $\alpha = \arctan 0{,}40 = 21{,}8^\circ$, trước khi thùng tới $26{,}6^\circ$. Vậy nó trượt trước.

(c) Với $\mu_s = 0{,}60$ thùng sẽ trượt ở $31{,}0^\circ$, nhưng nó lật ở $26{,}6^\circ$ trước. Quy tắc: thùng lật trước nếu $\mu_s > b/h$, và trượt trước nếu $\mu_s < b/h$.
:::

::: answer exr:slip-formula
(a) Xem lời giải. (b) $48^\circ$ ($48{,}4^\circ$), nhỏ hơn ba độ so với $51{,}3^\circ$ của thang đồng chất.
:::

::: solution exr:slip-formula
(a) Các phương trình lực không đổi: $f_f = N_w$ và $N_f + f_w = mg$. Ở giới hạn, $N_w = \mu_f N_f$, $f_w = \mu_w\mu_f N_f$, và $N_f = mg/(1 + \mu_w\mu_f)$. Trọng lượng bây giờ tác dụng tại điểm cách chân $cL$ dọc theo thang, nên mômen lực đối với chân thang cho
$$ N_w L\sin\theta + f_w L\cos\theta = mg\,cL\cos\theta . $$
Chia cho $L\cos\theta$ và thay các lực vào: $\mu_f N_f(\tan\theta + \mu_w) = c\,mg$. Vậy $\tan\theta + \mu_w = c\,(1 + \mu_w\mu_f)/\mu_f$, đó là kết quả cần tìm. Với $c = \tfrac12$,
$$ \frac{1 + \mu_w\mu_f}{2\mu_f} - \mu_w = \frac{1 + \mu_w\mu_f - 2\mu_w\mu_f}{2\mu_f} = \frac{1 - \mu_w\mu_f}{2\mu_f} , $$
đó chính là @eq:ladder-slip.

(b) Với $\mu_w = 0$, $\tan\theta_\text{min} = c/\mu_f = 0{,}45/0{,}40 = 1{,}125$, nên $\theta_\text{min} = 48{,}4^\circ$. Một trọng tâm thấp cho trọng lượng một cánh tay đòn nhỏ hơn đối với chân thang, nên tường phải đẩy ít hơn, và sàn cần ít lực ma sát hơn.
:::

::: answer exr:climber-safe-angle
(a) $s_\text{max} = \left(\mu_f(m + M)\tan\theta - \tfrac12 m\right)/M$. (b) $0{,}52$, $0{,}66$, $0{,}87$, rồi tới đỉnh thang ở $75^\circ$ và $80^\circ$. (c) $72^\circ$ ($72{,}2^\circ$). Có: $76^\circ$ để lại một biên an toàn khoảng $4^\circ$.
:::

::: solution exr:climber-safe-angle
(a) Thang đứng yên khi $\mu_\text{need}(s) \leq \mu_f$. Cho hai vế bằng nhau trong @eq:ladder-climber và giải theo $s$:
$$ s_\text{max} = \frac{\mu_f(m + M)\tan\theta - \tfrac12 m}{M} = \frac{27.6\tan\theta - 6}{80} . $$

(b) Với $\tan\theta = 1{,}732$, $2{,}145$, $2{,}747$, $3{,}732$ và $5{,}671$:

| $\theta$ | $60^\circ$ | $65^\circ$ | $70^\circ$ | $75^\circ$ | $80^\circ$ |
| --- | --- | --- | --- | --- | --- |
| $s_\text{max}$ | $0{,}52$ | $0{,}66$ | $0{,}87$ | $1{,}21$ | $1{,}88$ |

Một giá trị lớn hơn 1 có nghĩa là người thợ sơn có thể lên tới đỉnh thang.

(c) Cho $s_\text{max} = 1$: $\tan\theta = 86/27{,}6 = 3{,}12$, nên $\theta = 72{,}2^\circ$. Quy tắc bốn trên một cho $76^\circ$, góc này an toàn trên sàn này, với biên an toàn khoảng $4^\circ$. Trên một sàn có ít ma sát hơn, chẳng hạn một sàn ướt, góc $72^\circ$ tăng lên, và biên an toàn mất đi.
:::

::: answer exr:lab-ladder
(a) $0{,}362$. (b) Nó lớn hơn $0{,}012$, khoảng một độ bất định tổng hợp; đầu thanh có thể bám vào giấy chặt hơn mặt phẳng của thanh một chút. (c) $54^\circ$ ($54{,}1^\circ$).
:::

::: solution exr:lab-ladder
(a) @eq:ladder-slip cho $2\mu_f\tan\theta = 1 - \mu_w\mu_f$, nên
$$ \mu_f = \frac{1}{2\tan\theta + \mu_w} = \frac{1}{2 \times 1.231 + 0.30} = 0.362 . $$
Sai số $0{,}5^\circ$ của góc cho sai số khoảng $0{,}006$ của $\mu_f$.

(b) Hiệu số so với $0{,}35$ là $0{,}012$. Độ bất định tổng hợp là $\sqrt{0{,}010^2 + 0{,}006^2} = 0{,}012$, nên hiệu số khoảng bằng một độ bất định tổng hợp: tự nó chưa phải là một sự bất đồng rõ ràng. Nhưng cả ba lần đo của bài thí nghiệm đều nằm về cùng một phía. Một cách giải thích là đầu thanh, với cạnh sắc của nó, bám vào giấy chặt hơn một chút so với mặt phẳng mà phép nghiêng tấm ván đo được. Một cách kiểm tra là đo $\mu_f$ khi thanh dựng trên đầu của nó, chẳng hạn bằng một khối nhỏ dán vào đầu thanh.

(c) Với $\mu_w = 0$, $\tan\theta_\text{min} = 1/(2 \times 0{,}362) = 1{,}381$, nên $\theta_\text{min} = 54{,}1^\circ$.
:::

::: answer exr:pisa-lead
(a) Khoảng $5{,}6\ \mathrm{m}$. (b) $0{,}21\ \mathrm{m}$; mômen giảm khoảng $30\ \mathrm{MN\,m}$, khoảng 9 phần trăm. (c) Khoảng 300 năm (325 năm) theo tốc độ của năm 1990.
:::

::: solution exr:pisa-lead
(a) Trọng lượng của khối chì là $600 \times 10^3 \times 9{,}81\ \mathrm{N} = 5{,}89\ \mathrm{MN}$. Mức giảm 10 phần trăm của $327\ \mathrm{MN\,m}$ là $32{,}7\ \mathrm{MN\,m}$, nên khối chì tác dụng tại điểm cách tâm $32{,}7/5{,}89\ \mathrm{m} = 5{,}6\ \mathrm{m}$ về phía bắc. Điểm này nằm bên trong vành gạch đá, trải từ $2{,}25\ \mathrm{m}$ đến $9{,}80\ \mathrm{m}$ tính từ tâm.

(b) $1948$ giây cung là $1948/3600 = 0{,}541^\circ$. Trọng tâm, ở độ cao $22{,}6\ \mathrm{m}$, dịch về phía bắc $22{,}6\ \mathrm{m} \times \sin 0{,}541^\circ = 0{,}21\ \mathrm{m}$. Mômen giảm $142\ \mathrm{MN} \times 0{,}21\ \mathrm{m} = 30\ \mathrm{MN\,m}$, khoảng 9 phần trăm của $327\ \mathrm{MN\,m}$.

(c) $1948/6 = 325$ năm theo tốc độ của năm 1990, tức là khoảng ba thế kỷ.
:::

::: answer exr:ladder-both-ends
(a) Xem gợi ý. (b) $72{,}1^\circ$ khi $\mu_w = 0{,}20$, và $72{,}2^\circ$ khi tường nhẵn. (c) Lực ma sát của tường chỉ mang một phần nhỏ của trọng lượng, và nó tác dụng với một cánh tay đòn nhỏ đối với chân thang.
:::

::: hint exr:ladder-both-ends
Viết các lực ở giới hạn như trong @der:ladder-slip: $N_w = \mu_f N_f$, $f_w = \mu_w\mu_f N_f$ và $N_f(1 + \mu_w\mu_f) = (m + M)g$. Mômen lực đối với chân thang bây giờ có hai trọng lượng, với các cánh tay đòn $\tfrac12 L\cos\theta$ và $sL\cos\theta$. Chia cho $L\cos\theta$. Với câu (b), $(6 + 80) \times 1{,}06/(92 \times 0{,}30) - 0{,}20 = 3{,}103$. Với câu (c), so sánh $f_w$ với $(m + M)g$, và cánh tay đòn $L\cos\theta$ của $f_w$ với cánh tay đòn $L\sin\theta$ của $N_w$ ở $72^\circ$.
:::

::: answer exr:pisa-pressure
(a) $p_0 = 497\ \mathrm{kPa}$. (b) $k = 45{,}3\ \mathrm{kPa/m}$. (c) $940\ \mathrm{kPa}$ ở mép phía nam và $53\ \mathrm{kPa}$ ở mép phía bắc, gần với các giá trị đã công bố.
:::

::: hint exr:pisa-pressure
Phương trình lực là $\int p\,\mathrm{d}A = W$. Số hạng $kx$ cộng lại bằng không trên vành khuyên, vì vành khuyên đối xứng qua $x = 0$, nên $p_0 = W/A$ với $A = \tfrac{\pi}{4}(D^2 - d^2) = 286\ \mathrm{m^2}$. Mômen lực của áp suất đối với tâm là $\int x\,p\,\mathrm{d}A = k\int x^2\,\mathrm{d}A$, vì số hạng $p_0 x$ cộng lại bằng không; cho nó bằng $327\ \mathrm{MN\,m}$, với $\int x^2\,\mathrm{d}A = 7224\ \mathrm{m^4}$. Các mép ở $x = \pm D/2$. Mô hình cho $p_0 \pm 444\ \mathrm{kPa}$. Kết quả này gần với các giá trị đã công bố nhưng không bằng chúng, vì đất thật không phải là một nền cứng với áp suất phân bố theo một đường thẳng.
:::

::: answer exr:cube-on-cylinder
(a) Xem gợi ý. (b) $y''(0) = R - \tfrac12 a$, dương khi $a < 2R$. (c) Không, trên bút chì thì không, vì $2\ \mathrm{cm} > 8\ \mathrm{mm}$; có, trên hộp thiếc thì được, vì $2\ \mathrm{cm} < 7\ \mathrm{cm}$.
:::

::: hint exr:cube-on-cylinder
Sau khi quay, điểm tiếp xúc ở góc $\phi$ tính từ đỉnh hình trụ, tại $R(\sin\phi, \cos\phi)$. Mặt dưới của khối lập phương tiếp xúc với hình trụ tại đó. Khối lập phương lăn không trượt, nên tâm của mặt dưới cách điểm tiếp xúc một khoảng $R\phi$, dọc theo mặt đó, về phía đỉnh cũ. Sau đó đi một đoạn $\tfrac12 a$ theo pháp tuyến $(\sin\phi, \cos\phi)$ tới tâm của khối lập phương. Với câu (b), khai triển $\cos\phi \approx 1 - \tfrac12\phi^2$ và $\phi\sin\phi \approx \phi^2$, nên $y \approx R + \tfrac12 a + \tfrac12(R - \tfrac12 a)\phi^2$. Độ cao có cực tiểu tại $\phi = 0$ chỉ khi $R > \tfrac12 a$.
:::
