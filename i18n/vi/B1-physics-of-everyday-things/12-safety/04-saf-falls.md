---
title: Ngã và rơi
source: content/B1-physics-of-everyday-things/12-safety/04-saf-falls.md
source_hash: "6168a423"
translator: agent
reviewed_by: ""
---

Một cú ngã là một vụ va chạm mà động cơ là trọng lực. Cơ thể tăng tốc trên đường rơi xuống, và mặt đất phải lấy đi tốc độ ấy. Cũng như với ô tô và cái đầu, độ cao quyết định tốc độ, còn quãng đường dừng quyết định lực. Mục này tìm lực lên đôi chân khi ta nhảy từ trên tường xuống, và lực lên chiếc điện thoại tuột khỏi tay.

## Tốc độ khi chạm đất

Một vật rơi từ trạng thái đứng yên qua độ cao $h$ chạm đất với tốc độ $v = \sqrt{2gh}$, như trong @ex:fall-speed của M1. @tbl:saf-fall-speeds cho tốc độ ấy với vài cú rơi thường gặp trong đời sống. Một cú rơi từ cửa sổ tầng 2, cao $\qty{3}{m}$, kết thúc ở tốc độ của một chiếc ô tô chạy $\qty{28}{km/h}$. Một cú ngã từ tư thế đứng, đập đầu xuống đất, chính là cú thả trong phép thử mũ bảo hiểm ở @sec:saf-helmets.

| Cú rơi | Độ cao (m) | Tốc độ khi chạm đất (m/s) | Cùng tốc độ ấy (km/h) |
| --- | --- | --- | --- |
| Từ một chiếc ghế | 0,5 | 3,13 | 11,3 |
| Từ một chiếc bàn | 1,0 | 4,43 | 15,9 |
| Từ tư thế đứng, đập đầu | 1,5 | 5,42 | 19,5 |
| Từ cửa sổ tầng 2 | 3,0 | 7,67 | 27,6 |
| Từ cửa sổ tầng 3 | 6,0 | 10,85 | 39,1 |
: Tốc độ khi chạm đất sau một cú rơi từ trạng thái đứng yên, theo $v = \sqrt{2gh}$ với $g = \const{g_n}$ và bỏ qua không khí. {#tbl:saf-fall-speeds}

Ở những độ cao này, không khí hầu như không đáng kể. Một người rơi với tay chân dang rộng có tốc độ giới hạn khoảng $\qty{50}{m/s}$. Với cú rơi $\qty{6}{m}$, lực cản bậc hai chỉ làm tốc độ khi chạm đất giảm khoảng $1\,\%$. Tốc độ chỉ tăng theo căn bậc hai của độ cao. Độ cao gấp bốn cho tốc độ gấp đôi và năng lượng gấp bốn.

## Tiếp đất bằng hai chân

Khi ta nhảy từ trên tường xuống, bàn chân chạm đất lúc cơ thể vẫn còn đang chuyển động. Đầu gối và cổ chân gập lại, và khối tâm hạ thêm một quãng $s$ rồi mới dừng. Trong suốt lúc dừng ấy, sàn đẩy ngược lên bàn chân.

::: derivation der:saf-landing (Lực trung bình khi tiếp đất)
Cho khối tâm rơi qua độ cao $h$ trước khi bàn chân chạm đất, rồi hạ thêm một quãng $s$ trong khi chân gập lại, tới lúc đứng yên. Sàn không sinh công lên bàn chân, vì bàn chân không chuyển động. Nhưng, như trong @der:jmp-push-work, tích phân của các ngoại lực dọc theo đường đi của khối tâm bằng độ biến thiên động năng của nó. Cơ thể bắt đầu từ trạng thái đứng yên và kết thúc cũng đứng yên, nên độ biến thiên ấy bằng không. Trọng lực tác dụng trên quãng $h + s$, còn lực của sàn tác dụng trên quãng $s$. Gọi $\bar F$ là giá trị trung bình của lực sàn trên quãng $s$. Khi đó
$$ mg\,(h + s) - \bar F s = 0 , \qquad \bar F = mg\left(1 + \frac{h}{s}\right) . $$ {#eq:saf-landing}
:::

Đây chính là @eq:jmp-push-height của @sec:jmp-standing-jump, giải ra lực. Tiếp đất giống một cú nhảy được tua ngược. Pha đẩy của cú nhảy cho cơ thể tốc độ trên quãng đường đẩy, còn lúc tiếp đất lấy tốc độ ấy đi trên quãng đường dừng. Lực phụ thuộc vào tỉ số $h/s$, chứ không phụ thuộc riêng vào $h$ hay $s$. Rơi từ độ cao gấp đôi thì cần quãng dừng dài gấp đôi để lực giữ nguyên.

::: example ex:saf-jump (Chân cứng và khuỵu gối)
Một người nặng $\qty{70}{kg}$ nhảy từ trên tường xuống, và khối tâm rơi $\qty{1.0}{m}$ trước khi bàn chân chạm đất. Nếu giữ chân cứng, khối tâm dừng trong khoảng $\qty{0.10}{m}$. Nếu khuỵu gối, nó dừng trong khoảng $\qty{0.40}{m}$. Tìm lực trung bình lên đôi chân và thời gian dừng, với một lực không đổi.

*Ước lượng.* @eq:saf-landing cho $1 + 1/0{,}1 = 11$ lần trọng lượng khi giữ chân cứng, và $1 + 1/0{,}4 = 3{,}5$ lần khi khuỵu gối. Trọng lượng khoảng $\qty{700}{N}$, nên các lực vào cỡ $\qty{7.7}{kN}$ và $\qty{2.5}{kN}$.

*Lời giải.* Trọng lượng là $mg = \qty{70}{kg} \times \const{g_n} = \qty{686}{N}$. Khi giữ chân cứng, $\bar F = 11 \times \qty{686}{N} = \qty{7.55}{kN}$. Khi khuỵu gối, $\bar F = 3{,}5 \times \qty{686}{N} = \qty{2.40}{kN}$. Bàn chân chạm đất ở tốc độ $v = \sqrt{2 \times \const{g_n} \times \qty{1.0}{m}} = \qty{4.43}{m/s}$. Một lực không đổi làm cơ thể chậm lại đều, nên tốc độ trung bình trong lúc dừng là $v/2$ và thời gian dừng là $T = 2s/v$. Tức là $0{,}20/4{,}43 = \qty{45}{ms}$ khi giữ chân cứng và $0{,}80/4{,}43 = \qty{181}{ms}$ khi khuỵu gối.

*Kiểm tra.* Xung lượng của lực sàn, trừ đi phần của trọng lượng, là $(\bar F - mg)\,T = mg\,(h/s)(2s/v) = 2mgh/v = mv$. Đó là động lượng lúc chạm đất, $\qty{70}{kg} \times \qty{4.43}{m/s} = \qty{310}{N s}$, như nhau ở cả hai cách dừng, đúng như phải thế.
:::

@fig:saf-landing vẽ hai cách dừng của @ex:saf-jump theo thời gian. Khuỵu gối làm thời gian dừng dài gấp bốn và lực giảm ba lần. Lực không giảm tới bốn lần, vì trọng lượng vẫn còn đó trong lúc dừng. Sàn vừa phải đỡ cơ thể, vừa phải hãm nó lại.

::: figure fig:saf-landing {fig=b1-12-landing width=0.87}
Lực của sàn lên bàn chân, tính theo đơn vị trọng lượng, theo thời gian kể từ lúc chạm đất, cho cú nhảy của @ex:saf-jump. Lực được coi là không đổi trong mỗi cách dừng, đây là mô hình chứ không phải số đo. Khi giữ chân cứng, cơ thể dừng trong $\qty{0.10}{m}$, ở 11 lần trọng lượng trong $\qty{45}{ms}$. Khi khuỵu gối, cơ thể dừng trong $\qty{0.40}{m}$, ở 3,5 lần trọng lượng trong $\qty{181}{ms}$. Đường nét đứt là trọng lượng. Hai phần tô màu phía trên nó bằng nhau: mỗi phần là động lượng lúc chạm đất chia cho trọng lượng.
:::

Lực thật không giữ nguyên, và giá trị trung bình trên quãng đường che mất cực đại. Nếu đôi chân đẩy ngược như một lò xo, như ở @sec:jmp-legs-as-springs, lực sẽ tăng từ không lúc chạm đất. Giá trị trung bình trên quãng đường khi đó bằng nửa cực đại, nên cực đại gấp đôi trung bình, tức 22 lần trọng lượng khi giữ chân cứng. Các cơ gập gối một cách có kiểm soát có thể giữ lực gần như đều, giống lớp xốp của lớp lót mũ. Chúng nhận năng lượng dưới dạng công. Một cơ thể tiếp đất đúng cách trả lại rất ít năng lượng ấy. Người nhảy dù được dạy tiếp đất với hai bàn chân khép lại, khuỵu gối rồi lăn nghiêng người. Cú lăn kéo dài quãng dừng và dàn nó ra trên nhiều phần của cơ thể hơn.

## Độ cao an toàn

Đảo ngược @eq:saf-landing. Gọi $n = \bar F/(mg)$ là lực trung bình lớn nhất, tính theo đơn vị trọng lượng, mà đôi chân chịu được. Khi đó độ cao rơi an toàn lớn nhất là
$$ h = s\,(n - 1) . $$
Số $n$ không phải là một hằng số của cơ thể. Nó phụ thuộc vào xương, vào sự luyện tập và vào cách cơ thể chạm đất. Nhưng quy tắc này cho thấy ta có thể thay đổi được điều gì. Với mọi $n$, quãng dừng dài gấp bốn cho phép rơi từ độ cao gấp bốn. Giả sử, chỉ để làm ví dụ, $n = 5$. Khi đó tiếp đất với chân cứng, $s = \qty{0.10}{m}$, an toàn tới $\qty{0.4}{m}$. Khi khuỵu gối, $s = \qty{0.40}{m}$, an toàn tới $\qty{1.6}{m}$. Nền mềm cộng thêm độ lún của chính nó vào $s$, vì thế vận động viên thể dục dụng cụ tiếp đất trên đệm và vận động viên nhảy xa tiếp đất trên cát.

Ngã đập đầu thì không có đầu gối nào đỡ. Với mặt nền dưới xích đu và khung leo trèo, tiêu chuẩn châu Âu EN 1177 thả một đầu giả xuống mặt nền từ những độ cao tăng dần [@en1177]. Độ cao rơi tới hạn của một mặt nền là độ cao thả lớn nhất mà HIC của @def:saf-hic còn dưới 1000 và cực đại còn dưới 200 $g$. Một lớp vỏ cây hay cát dày cho cái đầu những xentimét mà một chiếc mũ bảo hiểm lẽ ra sẽ cho.

## Chiếc điện thoại rơi xuống sàn

::: estimate est:saf-phone (Điện thoại rơi xuống nền bê tông và xuống thảm)
Một chiếc điện thoại nặng $\qty{0.20}{kg}$ tuột khỏi bàn tay ở độ cao $\qty{1.2}{m}$ so với sàn và rơi nằm phẳng xuống sàn. Nó chạm sàn ở tốc độ $\sqrt{2 \times \const{g_n} \times \qty{1.2}{m}} = \qty{4.85}{m/s}$, với động lượng $\qty{0.97}{N s}$. Trên nền bê tông, ốp lưng và sàn lún tổng cộng khoảng $\qty{1}{mm}$. Trên một tấm thảm dày, quãng dừng khoảng $\qty{10}{mm}$.

- Trên nền bê tông, @eq:saf-landing cho $\bar F = mg(1 + 1200) = \qty{1.96}{N} \times 1201 = \qty{2.4}{kN}$, khoảng 1200 lần trọng lượng của điện thoại. Thời gian dừng là $2s/v = \qty{0.41}{ms}$.
- Trên tấm thảm, $\bar F = \qty{1.96}{N} \times 121 = \qty{237}{N}$, khoảng 120 lần trọng lượng. Thời gian dừng là $\qty{4.1}{ms}$.

Tấm thảm hầu như không làm thay đổi xung lượng, vốn gần bằng động lượng của điện thoại trong cả hai trường hợp. Nó dàn xung lượng ấy ra trên thời gian dài gấp mười, và lực giảm khoảng mười lần.
:::

@fig:saf-phone vẽ hai cách dừng. Nếu điện thoại rơi chúi một góc xuống, một lực cỡ này dồn lên một vùng nhỏ. Chính điều đó làm nứt kính màn hình. Một chiếc ốp có các góc nhô cao thêm một hai milimét để bị nén, nên có thể làm lực giảm một nửa. Đó là vùng biến dạng của @sec:saf-crumple-zones ở cỡ một chiếc điện thoại.

::: figure fig:saf-phone {fig=b1-12-phone width=0.8}
Lực lên một chiếc điện thoại nặng $\qty{0.20}{kg}$ rơi từ độ cao $\qty{1.2}{m}$, theo thời gian kể từ lúc chạm sàn, với một lực không đổi trong mỗi cách dừng. Trên nền bê tông, nó dừng trong $\qty{1}{mm}$, với lực $\qty{2.4}{kN}$ trong $\qty{0.41}{ms}$. Trên tấm thảm, nó dừng trong $\qty{10}{mm}$, với lực $\qty{237}{N}$ trong $\qty{4.1}{ms}$. Hai phần tô màu gần như cùng một xung lượng, khoảng $\qty{0.97}{N s}$.
:::

::: check chk:saf-falls
1. Tìm tốc độ khi chạm đất sau một cú rơi từ trạng thái đứng yên qua độ cao $\qty{2.0}{m}$, theo m/s và theo km/h.
2. Một con mèo rơi từ độ cao $\qty{1.5}{m}$, và khối tâm của nó dừng lại trong $\qty{15}{cm}$ sau khi các bàn chân chạm đất. Tìm lực trung bình lên chân nó, tính theo đơn vị trọng lượng của nó.
3. Một người tiếp đất với chân cứng từ độ cao $\qty{0.5}{m}$ chịu cùng lực trung bình với một người khuỵu gối nhảy từ một bức tường cao hơn. Với quãng dừng $\qty{0.10}{m}$ và $\qty{0.40}{m}$, bức tường cao hơn ấy cao bao nhiêu?
:::
