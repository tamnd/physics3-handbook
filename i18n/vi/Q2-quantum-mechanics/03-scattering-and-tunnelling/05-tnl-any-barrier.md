---
title: Rào có hình dạng bất kì
source: content/Q2-quantum-mechanics/03-scattering-and-tunnelling/05-tnl-any-barrier.md
source_hash: "3a6b0040"
translator: agent
reviewed_by: ""
---

Trong tự nhiên không có rào nào là chiếc hộp với đỉnh phẳng. Ngọn đồi quanh hạt nhân có một sườn dựng đứng và một sườn thoai thoải kéo dài. Khoảng trống giữa hai mẩu kim loại thì có các góc tròn. Chỉ vài hình dạng như thế có nghiệm chính xác. Nhưng với một rào dày thì ta không cần đến nó. Số mũ làm gần hết phần việc, và số mũ thì hình dạng nào ta cũng tính được.

## Cắt đồi thành lát

@fig:tnl-slices vẽ một ngọn đồi thoải $U(x)$ và một hạt có năng lượng $E$. Một quả bóng có năng lượng ấy sẽ leo đến chỗ $x_1$, nơi $U = E$, rồi lăn trở về. Đó là một điểm quay lui. Ở sườn bên kia có điểm thứ hai, $x_2$. Giữa hai điểm này, $U$ lớn hơn $E$, và ở đó sóng không có đỉnh nào. Nó là một cái đuôi.

::: figure fig:tnl-slices {fig=q2-03-slices width=1}
(a) Một ngọn đồi thoải được cắt thành lát giữa hai điểm quay lui $x_1$ và $x_2$. (b) Hằng số của cái đuôi ở từng chỗ, đối với electron. Diện tích dưới đường cong này bằng một nửa số mũ $G$.
:::

Bây giờ hãy cắt miền cấm thành những lát mỏng, mỗi lát rộng $\Delta x$. Trong một lát, $U$ gần như không đổi. Vậy ở mỗi lát, cái đuôi có một hằng số riêng:
$$ \kappa(x) = \frac{\sqrt{2m[U(x) - E]}}{\hbar} . $$ {#eq:tnl-kappa-x}
Đi hết một lát, biên độ được nhân với $e^{-\kappa(x)\,\Delta x}$. Lát sau bắt đầu với phần mà lát trước để lại. Vì vậy các thừa số nhân với nhau, còn các số mũ thì cộng lại. Khi các lát mỏng dần, tổng của các số mũ trở thành một tích phân. Xác suất truyền qua tỉ lệ với bình phương của biên độ, nên có thêm thừa số 2:
$$ T \approx e^{-G} , \qquad G = 2\int_{x_1}^{x_2}\kappa(x)\,\mathrm{d}x . $$ {#eq:tnl-gamow}

Số mũ $G$ là một số không có đơn vị. Trong @fig:tnl-slices, nó gấp đôi diện tích dưới đường cong (b). Bạn có thể tìm nó bằng cách đếm ô trên giấy kẻ.

Hãy cẩn thận xem cái gì được nhân với nhau. Đó là độ tắt dần bên trong mỗi lát. Đó không phải là $T$ của mỗi lát khi ta coi nó là một rào đứng riêng. Hãy thử với rào của @ex:tnl-barrier, cắt thành mười lát bằng nhau. Một lát đứng riêng giữa hai khoảng trống sẽ cho 93,7 % electron đi qua. Mười thừa số 0,937 nhân lại được 0,52, trong khi giá trị đúng là 0,0235. Lát đứng riêng thì có hai mép dựng đứng, và chính hai mép ấy tạo ra sóng của nó. Bên trong ngọn đồi không có mép nào. Những mép đó là do nhát cắt của ta mà có.

## Các lát bỏ sót điều gì

Quy tắc này là một ước lượng, và bạn nên biết giới hạn của nó.

- *Thừa số đứng trước.* Với rào vuông, @eq:tnl-thick có thừa số $16(E/U_0)(1 - E/U_0)$, nằm giữa 0 và 4. Nó do hai mép dựng đứng mà ra, còn quy tắc của ta thay nó bằng 1. Đồi thoải không có mép dựng đứng, và khi đó 1 là một giá trị tốt. Chương 12 cho thấy vì sao.
- *Phần tăng.* Ta mới chỉ theo phần sóng giảm dần. Điều này đúng khi $G$ lớn hơn 1 nhiều. Với rào mỏng thì quy tắc sai, giống như công thức gọn.
- *Hai điểm quay lui.* Ở gần $x_1$ và $x_2$, hằng số $\kappa$ tiến về không, và ở đó cái đuôi chưa hẳn là cái đuôi. Nhưng $\kappa$ nhỏ thì góp vào tích phân rất ít, nên sai lệch cũng nhỏ.

## Một ngọn đồi tròn

Một ngọn đồi hình parabol cho ta biết quy tắc này tốt đến đâu. Cho $U = U_0(1 - x^2/b^2)$ ở giữa $-b$ và $b$, và bằng không ở ngoài.

::: derivation der:tnl-round (Số mũ của một ngọn đồi tròn)
Phần đồi nằm trên mức năng lượng $E$ là
$$ U - E = (U_0 - E) - U_0\frac{x^2}{b^2} = (U_0 - E)\left(1 - \frac{x^2}{c^2}\right) , \qquad c = b\sqrt{1 - \frac{E}{U_0}} . $$
Vậy $c$ là nửa bề rộng của đồi ở độ cao $E$. Gọi giá trị lớn nhất của $\kappa$, ở đỉnh đồi, là $\kappa_\mathrm{m}$. Khi đó @eq:tnl-kappa-x trở thành $\kappa(x) = \kappa_\mathrm{m}\sqrt{1 - x^2/c^2}$. Đường cong này là một nửa của elip có hai bán trục $\kappa_\mathrm{m}$ và $c$. Diện tích của nó là $\frac12\pi\kappa_\mathrm{m}c$, và $G$ gấp đôi diện tích ấy.
:::

Số mũ của một ngọn đồi tròn là
$$ G = \pi\kappa_\mathrm{m}c . $$ {#eq:tnl-round}
Một chiếc hộp cao bằng nó và cũng rộng $2c$ thì có $4\kappa_\mathrm{m}c$. Gọt tròn các góc làm số mũ bớt đi một phần năm.

::: example ex:tnl-round (Qua một ngọn đồi tròn)
Các electron $\qty{1.0}{eV}$ gặp một ngọn đồi tròn có $U_0 = \qty{2.0}{eV}$ và $b = \qty{1.0}{nm}$. Phần nào của chúng qua được?

Ở độ cao bằng năng lượng của electron, nửa bề rộng của đồi là $c = \qty{1.0}{nm} \times \sqrt{1/2} = \qty{0.707}{nm}$. Đỉnh đồi cao hơn năng lượng $\qty{1.0}{eV}$, nên $\kappa_\mathrm{m} = \qty{5.123}{nm^{-1}}$. Khi đó $G = \pi \times 5{,}123 \times 0{,}707 = 11{,}4$, và
$$ T \approx e^{-11.4} = 1.1 \times 10^{-5} . $$
Chiếc hộp cùng độ cao và cùng bề rộng có số mũ 14,5. Nó cho số electron đi qua ít hơn khoảng 20 lần.
:::

Máy tính có thể giải phương trình Schrödinger cho ngọn đồi này bằng hàng nghìn bước nhỏ. @tbl:tnl-round so sánh hai kết quả.

| $b$, tính bằng nm | $G$ | $e^{-G}$ | $T$, tính bằng máy |
| --- | --- | --- | --- |
| 0,25 | 2,85 | 0,058 | 0,128 |
| 0,50 | 5,69 | 0,0034 | 0,0052 |
| 1,0 | 11,4 | $1{,}14 \times 10^{-5}$ | $1{,}08 \times 10^{-5}$ |

: Các electron $\qty{1.0}{eV}$ gặp những ngọn đồi tròn $\qty{2.0}{eV}$. {#tbl:tnl-round}

Quy tắc sai 2 lần với đồi mỏng, và sai 5 % với đồi dày. Cũng qua ba dòng ấy, bản thân $T$ giảm $12\,000$ lần. Ở mục sau, nó giảm $10^{25}$ lần. Khi đó chẳng ai bận tâm đến chuyện sai 2 lần.

::: check chk:tnl-any-barrier
1. Một chiếc hộp và một ngọn đồi tròn cao hơn $E$ như nhau và rộng như nhau ở mức $E$. Với chiếc hộp, $G = 20$. Bên nào cho nhiều hạt đi qua hơn, và hơn bao nhiêu lần?
2. Với electron, một ngọn đồi có $T = 10^{-4}$. Theo quy tắc, $T$ bằng bao nhiêu đối với một hạt nặng gấp bốn lần và có cùng năng lượng?
3. Bạn tăng năng lượng lên một chút. Hãy nêu hai lí do làm cho $G$ nhỏ đi.
:::
