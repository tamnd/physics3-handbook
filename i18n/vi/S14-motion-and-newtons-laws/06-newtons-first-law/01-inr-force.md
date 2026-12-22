---
title: Lực và hợp lực
source: content/S14-motion-and-newtons-laws/06-newtons-first-law/01-inr-force.md
source_hash: "7bff887b"
translator: agent
reviewed_by: ""
---

Bạn đẩy một cánh cửa, kéo một ngăn kéo và đá một quả bóng. Mỗi lần như vậy, bạn tác dụng lên một vật khác. Mục này gọi những tác dụng này là lực. Mục này đo chúng, vẽ chúng thành các mũi tên và cộng chúng.

## Một lực cần hai vật

Một **lực** là một sự đẩy hoặc một sự kéo của một vật lên một vật khác. Vì vậy mỗi lực có hai vật: vật đẩy hoặc kéo, và vật mà lực tác dụng lên. Hãy gọi tên một lực bằng cả hai vật: "lực đẩy của bàn tay lên cái hộp", "lực kéo của Trái Đất lên quả táo". Nếu bạn không gọi được tên vật đẩy hoặc kéo, thì không có lực nào cả.

Một số lực cần sự tiếp xúc. Bàn tay chạm vào cái hộp mà nó đẩy, và sàn nhà chạm vào cái hộp đặt trên nó. Những lực khác tác dụng qua một khoảng trống: Trái Đất kéo một quả táo đang rơi, và một nam châm kéo một cái đinh trước khi chạm vào cái đinh.

Ở @fig:inr-box-forces một người đẩy một cái hộp dọc theo sàn nhà. Ba vật tác dụng lên cái hộp: bàn tay, Trái Đất và sàn nhà. Sàn nhà tác dụng theo hai cách. Nó đẩy cái hộp lên, và nó cọ vào đáy hộp ngược chiều chuyển động. Chương 10 gọi lực thứ hai này là lực ma sát. Hình (b) vẽ bốn lực tác dụng lên cái hộp và gọi tên mỗi lực bằng vật tác dụng lực đó.

::: figure fig:inr-box-forces {fig=s14-06-box-forces width=1}
(a) Một người đẩy một cái hộp dọc theo sàn nhà. (b) Các lực tác dụng lên cái hộp. Mỗi mũi tên bắt đầu ở giữa cái hộp, và tên của nó cho biết vật nào đẩy hoặc kéo.
:::

## Độ lớn, đơn vị và mũi tên

Một lực có độ lớn và hướng, nên nó là một vectơ. Đơn vị của nó là niutơn, N. Để giữ một quả táo nhỏ \qty{100}{g} trong tay, bạn đẩy nó lên với khoảng \qty{1}{N}. Để giữ một cái túi đầy \qty{5}{kg}, bạn kéo lên với khoảng \qty{50}{N}. Chương 7 định nghĩa chính xác niutơn, từ định luật 2 Newton. Cho tới lúc đó, một lực kế đo một lực: lò xo của nó dãn ra nhiều hơn với một lực kéo lớn hơn, và một thang chia bên cạnh lò xo cho số đọc của lực theo niutơn.

Ta vẽ một lực thành một mũi tên. Mũi tên bắt đầu trên vật mà lực tác dụng lên, thường là ở giữa vật. Nó chỉ theo hướng của lực đẩy hoặc lực kéo, và chiều dài của nó chỉ độ lớn của lực theo một tỉ lệ, như với vận tốc ở Chương 5. Trong sách in, một lực là $\mathbf{F}$, in đậm, và độ lớn của nó là $F$. Trong các hình vẽ của chương này, một lực là một mũi tên đặc, và một vận tốc là một mũi tên rỗng.

## Hợp lực trên một đường thẳng

Phần lớn các vật có nhiều lực tác dụng lên chúng cùng một lúc. **Hợp lực** tác dụng lên một vật là tổng vectơ của tất cả các lực tác dụng lên vật đó. Ta viết nó là $\mathbf{F}_\text{net}$. Chỉ các lực tác dụng lên một vật đó mới được đưa vào tổng; một lực mà vật tác dụng lên một thứ khác thì không.

Khi tất cả các lực nằm trên một đường thẳng, hãy chọn một chiều dương, như với vận tốc ở Chương 2. Một lực theo chiều dương mang dấu cộng, và một lực theo chiều ngược lại mang dấu trừ. Khi đó hợp lực là tổng của các lực có dấu:
$$ F_\text{net} = F_1 + F_2 + F_3 + \dots $$ {#eq:inr-net-line}
Một $F_\text{net}$ dương hướng theo chiều dương, và một $F_\text{net}$ âm hướng theo chiều ngược lại.

@fig:inr-one-line cho thấy ba trường hợp, với chiều dương hướng sang phải. Hai lực đẩy \qty{30}{N} và \qty{20}{N} sang phải cho một hợp lực \qty{50}{N} sang phải. Cùng hai lực đẩy đó theo hai chiều ngược nhau cho $30 - 20 = \qty{10}{N}$, theo chiều của lực đẩy lớn hơn. Hai lực đẩy \qty{30}{N} theo hai chiều ngược nhau cho một hợp lực bằng không.

::: figure fig:inr-one-line {fig=s14-06-one-line width=0.9}
Hai lực tác dụng lên một cái hộp, trên một đường thẳng, với chiều dương hướng sang phải. (a) Cả hai lực đều hướng sang phải. (b) Hai lực hướng theo hai chiều ngược nhau. (c) Hai lực bằng nhau theo hai chiều ngược nhau. Bên cạnh mỗi cái hộp, cùng các lực đó được vẽ nối đầu với đuôi, và hợp lực là mũi tên có màu.
:::

Các lực có hợp lực bằng không là **các lực cân bằng**. Một sợi dây trong trò kéo co không chuyển động có các lực cân bằng tác dụng lên nó: hai đội kéo mạnh như nhau theo hai chiều ngược nhau. Các lực cân bằng không giống như không có lực nào. Ở @fig:inr-one-line (c) hai lực \qty{30}{N} tác dụng lên cái hộp, nhưng chúng triệt tiêu nhau.

::: example ex:inr-sled (Ba lực trên một đường thẳng)
Ba đứa trẻ dùng dây kéo một chiếc xe trượt trên băng (số liệu giả định). Hai đứa kéo sang phải với \qty{60}{N} và \qty{45}{N}, và một đứa kéo sang trái với \qty{80}{N}, @fig:inr-sled. Tìm hợp lực tác dụng lên xe trượt dọc theo mặt băng. Bỏ qua lực ma sát của mặt băng; nó nhỏ.

Chọn chiều dương hướng sang phải. Các lực kéo của dây là $F_1 = \qty{60}{N}$, $F_2 = \qty{45}{N}$ và $F_3 = \qty{-80}{N}$. Theo @eq:inr-net-line,
$$ F_\text{net} = F_1 + F_2 + F_3 = \qty{25}{N}. $$
Hợp lực là \qty{25}{N} sang phải.

Kiểm tra: hai đứa trẻ ở bên phải kéo cùng nhau với \qty{105}{N}, lớn hơn \qty{80}{N} sang trái, nên hợp lực phải hướng sang phải. Lực kéo của Trái Đất và lực đẩy của mặt băng lên xe trượt hướng lên và xuống, vuông góc với đường thẳng này, nên chúng không có mặt trong tổng này.
:::

::: figure fig:inr-sled {fig=s14-06-sled width=1}
(a) Xe trượt của @ex:inr-sled nhìn từ trên xuống, với lực kéo của mỗi sợi dây. (b) Ba lực kéo được vẽ nối đầu với đuôi trên một đường thẳng. Hợp lực có màu đi từ gốc của mũi tên thứ nhất tới đầu của mũi tên cuối cùng.
:::

## Các lực hợp với nhau một góc

Khi các lực không nằm trên một đường thẳng, hãy cộng chúng như các vectơ, nối đầu với đuôi, như các độ dịch chuyển ở @sec:tdm-vectors. Một thí nghiệm cho thấy các lực cộng với nhau theo cách này. Buộc ba lực kế vào một cái vòng nhỏ trên một mặt bàn nhẵn, và kéo chúng ra theo các góc bằng nhau, @fig:inr-ring. Khi ba lực kế chỉ cùng một số đọc, cái vòng đứng yên tại chỗ, nên ba lực kéo cân bằng nhau. Các độ lớn cộng lại thành $2{,}0 + 2{,}0 + 2{,}0 = \qty{6.0}{N}$, không phải bằng không. Nhưng khi được vẽ nối đầu với đuôi, ba mũi tên khép kín thành một tam giác, và tổng vectơ của chúng bằng không. Hãy kéo với các lực khác theo các góc khác: mỗi khi cái vòng đứng yên, các mũi tên khép kín.

::: figure fig:inr-ring {fig=s14-06-ring width=1}
(a) Ba lực kế kéo một cái vòng trên một mặt bàn, nhìn từ trên xuống. Các góc giữa chúng bằng nhau. (b) Ba lực kéo được vẽ nối đầu với đuôi khép kín thành một tam giác, nên tổng vectơ của chúng bằng không.
:::

Với hai lực vuông góc với nhau, định lí Pythagoras (@eq:tdm-pythagoras) cho độ lớn của hợp lực mà không cần hình vẽ:
$$ F_\text{net} = \sqrt{F_1^2 + F_2^2}. $$ {#eq:inr-net-right}
Hướng có được từ tỉ số của hai lực, hoặc từ một thước đo góc trên một hình vẽ theo tỉ lệ.

::: example ex:inr-right-angle (Hai lực vuông góc với nhau)
Hai sợi dây kéo một cái hộp trên một sàn nhà nhẵn (số liệu giả định). Một sợi kéo với \qty{30}{N} về phía đông và sợi kia với \qty{40}{N} về phía bắc, @fig:inr-right-angle. Tìm hợp lực tác dụng lên cái hộp dọc theo sàn nhà.

Bằng hình vẽ: chọn một ô ứng với \qty{10}{N}. Vẽ một mũi tên dài 3 ô về phía đông. Từ đầu của nó, vẽ một mũi tên dài 4 ô về phía bắc. Hợp lực là mũi tên từ gốc của mũi tên thứ nhất tới đầu của mũi tên thứ hai. Một cây thước cho 5 ô, nên hợp lực là \qty{50}{N}.

Bằng định lí Pythagoras: các lực là $F_1 = \qty{30}{N}$ và $F_2 = \qty{40}{N}$, vuông góc với nhau. Theo @eq:inr-net-right,
$$ F_\text{net} = \sqrt{F_1^2 + F_2^2} = \qty{50}{N}. $$
Hướng của nó là 4 về phía bắc ứng với 3 về phía đông. Một thước đo góc trên hình vẽ chỉ khoảng $53^\circ$ từ hướng đông về phía bắc.

Kiểm tra: hợp lực lớn hơn mỗi lực và nhỏ hơn tổng của chúng, \qty{70}{N}.
:::

::: figure fig:inr-right-angle {fig=s14-06-right-angle width=1}
(a) Cái hộp của @ex:inr-right-angle nhìn từ trên xuống, với các lực kéo của hai sợi dây. (b) Hình vẽ theo tỉ lệ trên giấy kẻ ô, một ô ứng với \qty{10}{N}. Hợp lực có màu là cạnh dài của tam giác vuông.
:::

## Hợp lực làm gì

Một hợp lực làm gì đối với chuyển động của một vật? @sec:inr-inertia đưa ra định luật, nhưng @fig:inr-net-force cho thấy câu trả lời trước. Một cái hộp trượt trên một sàn nhà không có ma sát, và hai bàn tay đẩy nó dọc theo đường chuyển động của nó. Các hình của cái hộp được chụp sau những khoảng thời gian bằng nhau, và mũi tên rỗng trên mỗi hình là vận tốc của cái hộp.

Ở (a) các lực cân bằng. Cái hộp đi được cùng một quãng đường trong mỗi khoảng thời gian, và vận tốc của nó không đổi. Ở (b) hợp lực hướng về phía trước. Các quãng đường tăng lên, và vận tốc tăng lên. Ở (c) hợp lực hướng về phía sau. Các quãng đường giảm đi, và vận tốc giảm đi. Trong hình động, bạn tự đặt các lực và quan sát cái hộp. Vận tốc chỉ thay đổi khi hợp lực khác không.

::: figure fig:inr-net-force {fig=s14-06-net-force width=1 interactive=inr-net-force}
Một cái hộp trên một sàn nhà nhẵn, được vẽ sau những khoảng thời gian bằng nhau, với hai lực tác dụng lên nó. (a) Các lực cân bằng: vận tốc không đổi. (b) Hợp lực hướng về phía trước: vận tốc tăng lên. (c) Hợp lực hướng về phía sau: vận tốc giảm đi.
:::

::: check chk:inr-force
1. Với mỗi lực, hãy gọi tên vật tác dụng lực đó và vật mà lực tác dụng lên. (a) Một nam châm giữ một mẩu giấy trên cửa tủ lạnh. (b) Một cái ghế đỡ bạn. (c) Một hòn đá rơi xuống đất.
2. Các lực \qty{12}{N} sang trái và \qty{20}{N} sang phải tác dụng lên một chiếc xe đẩy. Tìm hợp lực, cùng với dấu của nó, khi chiều dương hướng sang phải.
3. Một lực \qty{50}{N} về phía đông tác dụng lên một cái hộp. Lực thứ hai nào làm cho hai lực cân bằng nhau?
4. Hai lực \qty{6}{N} và \qty{8}{N} tác dụng lên một vật. Tìm hợp lực lớn nhất mà chúng có thể cho, hợp lực nhỏ nhất, và hợp lực khi chúng vuông góc với nhau.
5. Một người bạn nói: "Một quả bóng đang bay mang theo lực ném cùng với nó." Khi quả bóng đã rời khỏi tay, vật nào tác dụng lực này?
:::
