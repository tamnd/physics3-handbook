---
title: Những quả bóng chồng lên nhau
source: content/B1-physics-of-everyday-things/03-bounces-and-collisions/05-bnc-stacked-balls.md
source_hash: "217c1b5c"
translator: agent
reviewed_by: ""
---

Giữ một quả bóng bàn trên đỉnh một quả bóng rổ và thả cả hai cùng lúc. Quả bóng rổ nảy lên từ sàn và ngay lập tức va vào quả bóng bàn, lúc này vẫn đang đi xuống. Quả bóng nhỏ bay lên cao hơn nhiều so với độ cao thả. M1 có thí nghiệm này như một bài tập về va chạm đàn hồi của các chất điểm (M1, Chương 7). Trong giới hạn của một quả bóng trên gần như không có khối lượng, nó rời đi với tốc độ gấp ba tốc độ lúc tới và nâng lên tới chín lần độ cao thả. Ở đây chúng ta thêm vào sự mất năng lượng của những quả bóng thật và lực cản của không khí.

::: figure fig:bnc-stack {fig=b1-03-stack width=1}
Hai quả bóng chồng lên nhau trong ba khung hình. (a) Hai quả bóng cùng rơi và chạm sàn với tốc độ $v$. (b) Quả bóng lớn đã nảy lên từ sàn và đi lên với tốc độ $ev$; quả bóng nhỏ vẫn đi xuống với tốc độ $v$. (c) Sau va chạm của chúng, quả bóng nhỏ đi lên nhanh và quả bóng lớn đi lên chậm. Một khe nhỏ giữa hai quả bóng được vẽ để cho thấy thứ tự của các va chạm.
:::

## Hai va chạm nối tiếp nhau

Cho quả bóng lớn có khối lượng $M$ và quả bóng nhỏ có khối lượng $m$, và viết $r = m/M$. Cả hai rơi từ độ cao $h$ và chạm sàn với tốc độ $v = \sqrt{2gh}$. Lấy mô hình đơn giản nhất: quả bóng lớn nảy lên từ sàn trước, và chỉ sau đó nó mới va vào quả bóng nhỏ (@fig:bnc-stack). Cho cả hai va chạm có cùng hệ số phục hồi $e$.

::: derivation der:bnc-stack (Tốc độ của quả bóng trên)
Sau lần nảy từ sàn, quả bóng lớn đi lên với tốc độ $ev$. Quả bóng nhỏ đi xuống với tốc độ $v$. Lấy chiều đi lên là chiều dương và dùng vận tốc cuối của @eq:collision-e cho quả bóng nhỏ, với $v_{1\mathrm{i}} = ev$ cho quả bóng lớn và $v_{2\mathrm{i}} = -v$ cho quả bóng nhỏ:
$$ v_\mathrm{top} = \frac{M\,ev - m v + eM\,(ev + v)}{M + m} . $$
Chia cả tử và mẫu cho $M$:
$$ v_\mathrm{top} = \frac{e(2 + e) - r}{1 + r}\,v . $$ {#eq:bnc-stack}
Khi không có không khí, quả bóng nhỏ nâng lên trên điểm va chạm tới độ cao $v_\mathrm{top}^2/(2g)$, tức là
$$ H = \left(\frac{e(2 + e) - r}{1 + r}\right)^2 h . $$ {#eq:bnc-stack-height}
:::

Với các quả bóng đàn hồi, $e = 1$, @eq:bnc-stack cho $v_\mathrm{top} = (3 - r)v/(1 + r)$, và trong giới hạn $r \to 0$ đây là $3v$ của M1. Lí do nằm ở tốc độ tương đối. Quả bóng nhỏ gặp quả bóng lớn với tốc độ tương đối $2v$, và một va chạm đàn hồi đảo ngược vận tốc tương đối. Quả bóng lớn gần như không đổi tốc độ, nên quả bóng nhỏ rời đi với tốc độ $v + 2v = 3v$.

@fig:bnc-stack-ratio cho thấy @eq:bnc-stack-height theo tỉ số khối lượng với ba giá trị của $e$. Độ cao giảm nhanh khi $e$ giảm, vì $e$ xuất hiện hai lần, một lần ở sàn và một lần giữa hai quả bóng, và sau đó tốc độ còn được bình phương.

::: figure fig:bnc-stack-ratio {fig=b1-03-stack-ratio width=0.8 interactive=bnc-stack}
Độ cao $H$ của quả bóng trên, tính theo số lần độ cao thả $h$, theo tỉ số khối lượng $r = m/M$, từ @eq:bnc-stack-height khi không có không khí. Ba đường cong ứng với $e = 1$, $0{,}9$ và $0{,}8$. Tại $r = 0$ chúng bắt đầu ở $9$, $6{,}81$ và $5{,}02$. Tại $r = 1$, quả bóng trên đàn hồi lại nâng lên tới $h$, như thể nó đã nảy lên từ sàn. Trong hình động, các thanh trượt đặt $r$ và $e$. Các tốc độ sau va chạm và độ cao của quả bóng trên thay đổi theo.
:::

::: example ex:bnc-pingpong (Một quả bóng bàn trên một quả bóng rổ)
Một quả bóng bàn $\qty{2.7}{g}$ [@ittf2022] nằm trên một quả bóng rổ $\qty{600}{g}$, và cả hai rơi từ $h = \qty{1.00}{m}$. Quả bóng bàn nâng lên cao bao nhiêu nếu cả hai va chạm đều đàn hồi, và nếu cả hai có $e = 0{,}8$? Trước hết bỏ qua không khí.

*Ước lượng.* Tỉ số khối lượng nhỏ, nên quả bóng đàn hồi phải nâng lên gần tới $9h$, khoảng $\qty{9}{m}$. Với $e = 0{,}8$, thừa số $3$ trở thành khoảng $0{,}8 \times 2{,}8 = 2{,}24$, và độ cao khoảng $5h$.

*Lời giải.* Ở đây $r = 2{,}7/600 = 0{,}0045$. Với $e = 1$, @eq:bnc-stack cho
$$ \frac{v_\mathrm{top}}{v} = \frac{3 - 0.0045}{1.0045} = 2.982 , \qquad H = 2.982^2 \times \qty{1.00}{m} = \qty{8.89}{m} . $$
Với $e = 0{,}8$, $e(2 + e) = 2{,}24$, và
$$ \frac{v_\mathrm{top}}{v} = \frac{2.24 - 0.0045}{1.0045} = 2.225 , \qquad H = 2.225^2 \times \qty{1.00}{m} = \qty{4.95}{m} . $$

*Kiểm tra.* Tốc độ ở sàn là $v = \sqrt{2 \times \const{g} \times \qty{1.00}{m}} = \qty{4.43}{m/s}$, nên quả bóng trên đàn hồi rời đi với tốc độ $\qty{13.2}{m/s}$, và $(\qty{13.2}{m/s})^2/(2\const{g}) = \qty{8.9}{m}$. Quả bóng lớn giữ $0{,}982$ tốc độ của nó: quả bóng nhẹ lấy đi ít năng lượng của nó.
:::

## Vì sao một chồng bóng thật làm được ít hơn

Hãy thử thí nghiệm ở ngoài trời và quả bóng bàn nâng lên vài mét, không phải chín mét. Mô hình bỏ qua bốn điều.

- *Sự mất năng lượng.* Một quả bóng rổ và một quả bóng bàn đều mất năng lượng ở mỗi lần nảy, nên $e < 1$ trong cả hai va chạm. @ex:bnc-pingpong cho thấy $e = 0{,}8$ làm độ cao giảm gần một nửa.
- *Không khí.* Một quả bóng bàn nhẹ và to. Tốc độ giới hạn của nó chỉ là $v_t = \qty{8.38}{m/s}$ (@sec:kck-flight-without-air), và quả bóng trên rời đi nhanh hơn thế. Trên đường đi lên, cả trọng lực lẫn lực cản đều làm nó chậm lại.
- *Thứ tự của các va chạm.* Một quả bóng rổ ở trên sàn trong vài mili giây. Quả bóng bàn có thể va vào nó trước khi nó rời sàn. Khi đó ba vật đẩy lên nhau cùng một lúc, và phép cộng đơn giản của hai va chạm không còn đúng.
- *Độ thẳng hàng.* Hai quả bóng phải nằm đúng chồng lên nhau. Một độ lệch nhỏ làm quả bóng trên bay sang một bên, và một phần tốc độ của nó đi dọc theo mặt đất.

Độ cao của một lần nâng lên có lực cản là @eq:bnc-rise-drag của @sec:bnc-measuring-e, với tốc độ $v_0$ ở đầu lần nâng lên thay cho $v'$. Với quả bóng bàn đàn hồi của @ex:bnc-pingpong, $v_0 = \qty{13.21}{m/s}$ và $v_0^2/v_t^2 = 2{,}485$, nên $H = \qty{3.579}{m} \times \ln 3{,}485 = \qty{4.47}{m}$. Không khí lấy đi một nửa độ cao. Với $e = 0{,}8$ và không khí, $v_0 = \qty{9.86}{m/s}$ và $H = \qty{3.11}{m}$. Thứ tự của các va chạm và độ thẳng hàng còn lấy đi thêm độ cao.

## Ba quả bóng

Đặt thêm một quả bóng thứ ba, còn nhỏ hơn, lên trên cùng. Trong giới hạn tỉ số khối lượng gần bằng không và các quả bóng đàn hồi, quả bóng giữa rời đi với tốc độ $3v$, và nó gặp quả bóng trên cùng, lúc này vẫn đi xuống với tốc độ $v$. Tốc độ tương đối của chúng là $4v$, nên quả bóng trên cùng rời đi với tốc độ $3v + 4v = 7v$ và nâng lên tới $49h$. Với $n$ quả bóng, quả trên cùng rời đi với tốc độ $(2^n - 1)v$. Sự mất năng lượng của những quả bóng thật tăng lên theo mỗi va chạm, nên một chồng ba quả bóng thật làm được ít hơn $49h$ rất nhiều.

Chồng bóng cho thấy một vật lớn, chậm có thể truyền tốc độ của nó cho một vật nhỏ như thế nào. Vật lớn tiếp tục chuyển động với tốc độ gần bằng tốc độ cũ, và vật nhỏ rời đi với tốc độ của vật lớn cộng với tốc độ tương đối đã đảo chiều. Cùng quy tắc về tốc độ tương đối này quyết định tốc độ của một quả bóng rời khỏi một cây gậy hay một cây vợt đang chuyển động, điều mà @sec:bnc-bats-and-rackets xét đến.

::: check chk:bnc-stacked-balls
1. Trong giới hạn đàn hồi $r \to 0$, vì sao quả bóng trên rời đi với tốc độ $3v$ mà không phải $2v$?
2. Hai quả bóng có khối lượng bằng nhau, $r = 1$, được thả quả này trên quả kia. Với $e = 1$, quả bóng trên nâng lên cao bao nhiêu?
3. Một chồng hai quả bóng đàn hồi với $r \to 0$ rơi từ $\qty{0.50}{m}$. Quả bóng trên nâng lên cao bao nhiêu khi không có không khí?
:::
