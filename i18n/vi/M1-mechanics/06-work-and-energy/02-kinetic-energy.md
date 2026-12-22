---
title: Động năng
source: content/M1-mechanics/06-work-and-energy/02-kinetic-energy.md
source_hash: "0a6a0e2e"
translator: agent:m1ch06
reviewed_by: ""
---

Trong @ex:sledge-work, công toàn phần lên xe trượt tuyết bằng không, và tốc độ của xe không đổi. Đó là một quy luật chung, và quy luật này còn một nửa thứ hai: khi công toàn phần khác không, nó cho bạn biết tốc độ thay đổi bao nhiêu. Để thấy vì sao, ta theo dõi một vật dọc theo đường đi và áp dụng định luật 2 Newton trên từng đoạn ngắn. Khi cộng các đoạn lại, ta sẽ gặp một tổ hợp của khối lượng và tốc độ, $\tfrac12 mv^2$, nên ta đặt tên cho nó trước.

## Định lí động năng

::: definition def:kinetic-energy (Động năng)
Một vật khối lượng $m$ chuyển động với tốc độ $v$ có **động năng**
$$ K = \tfrac12 m v^2 . $$ {#eq:kinetic-energy}
Đơn vị SI của động năng là jun, giống đơn vị của công.
:::

::: derivation der:work-energy (Từ định luật 2 Newton đến định lí động năng)
Một vật khối lượng $m$ chuyển động dọc theo một đường đi từ A đến B dưới tác dụng của hợp lực $\mathbf{F}_\text{net}$. Trong khoảng thời gian ngắn $\mathrm{d}t$, vật đi được độ dịch chuyển $\mathrm{d}\mathbf{r} = \mathbf{v}\,\mathrm{d}t$. Công toàn phần trên đoạn này là
$$ \mathbf{F}_\text{net}\cdot\mathrm{d}\mathbf{r} = m\frac{\mathrm{d}\mathbf{v}}{\mathrm{d}t}\cdot\mathbf{v}\,\mathrm{d}t . $$
Quy tắc đạo hàm của tích vô hướng (math3:N1, Chương 7) cho $\frac{\mathrm{d}}{\mathrm{d}t}(\mathbf{v}\cdot\mathbf{v}) = 2\,\mathbf{v}\cdot\frac{\mathrm{d}\mathbf{v}}{\mathrm{d}t}$. Vì $\mathbf{v}\cdot\mathbf{v} = v^2$,
$$ \mathbf{F}_\text{net}\cdot\mathrm{d}\mathbf{r} = \frac{\mathrm{d}}{\mathrm{d}t}\left(\tfrac12 m v^2\right)\mathrm{d}t = \mathrm{d}K . $$
Mỗi phần công toàn phần bằng độ biến thiên của $\tfrac12 mv^2$ trên đoạn tương ứng. Cộng các đoạn từ A đến B. Vế trái trở thành công toàn phần, còn vế phải trở thành $K_B - K_A$.
:::

::: theorem thm:work-energy (Định lí động năng)
Công toàn phần thực hiện lên một chất điểm, tức là một vật chuyển động như một điểm, giữa hai điểm trên đường đi của nó bằng độ biến thiên động năng của vật:
$$ W_\text{net} = \Delta K = \tfrac12 m v_B^2 - \tfrac12 m v_A^2 . $$ {#eq:work-energy}
:::

::: lean def:kinetic-energy
Lean định nghĩa động năng của một vật khối lượng $m$ có vận tốc $\mathbf{v}$ là $\tfrac12 m\lvert\mathbf{v}\rvert^2$, với tốc độ $v = \lvert\mathbf{v}\rvert$, như trong @eq:kinetic-energy.
:::

::: lean der:work-energy
Lean kiểm tra bước của phép suy ra tại mỗi thời điểm. Với một vật có khối lượng $m$ không đổi tuân theo định luật 2 Newton, tốc độ biến thiên của $K = \tfrac12 m v^2$ là công suất $\mathbf{F}_\text{net}\cdot\mathbf{v}$. Tổng các phần từ A đến B là @thm:work-energy.
:::

::: lean thm:work-energy
Lean kiểm tra @eq:work-energy cho một vật tuân theo định luật 2 Newton. Nó lấy công toàn phần từ $t_A$ đến $t_B$ là tích phân của công suất, $W_\text{net} = \int_{t_A}^{t_B} \mathbf{F}_\text{net}\cdot\mathbf{v}\,\mathrm{d}t$, và giả thiết rằng tích phân này tồn tại. Vật đi qua A tại thời điểm $t_A$ và qua B tại thời điểm $t_B$.
:::

Ta gọi @thm:work-energy là **định lí động năng**. Phép suy luận dùng một vận tốc $\mathbf{v}$ cho cả vật, nên định lí đúng cho một chất điểm. Một ô tô hay một người có các bộ phận chuyển động khác nhau cần dạng của @sec:energy-of-systems. @fig:work-energy-derivation cho thấy ý tưởng của chứng minh. Chỉ phần hợp lực dọc theo vận tốc thực hiện công, và chỉ phần đó làm thay đổi tốc độ. Phần vuông góc với vận tốc làm vật đổi hướng, như trong chuyển động tròn ở Chương 2, nhưng giữ nguyên $v$ và $K$. Định lí này không chứa vật lí mới. Nó chính là định luật 2 Newton, được lấy tích phân dọc theo đường đi.

::: figure fig:work-energy-derivation {fig=m1-06-work-energy-derivation width=0.9}
Hợp lực tác dụng lên một vật chuyển động theo đường cong, được tách thành một phần dọc theo vận tốc và một phần vuông góc với vận tốc. Phần dọc theo $\mathbf{v}$ làm thay đổi tốc độ và thực hiện công. Phần vuông góc làm cong đường đi và không thực hiện công.
:::

Định lí này hữu ích vì nó bỏ qua thời gian. Định luật 2 Newton cho gia tốc, và bạn phải lấy tích phân hai lần mới biết vật ở đâu và đi nhanh bao nhiêu. Khi bạn biết các lực dưới dạng hàm của vị trí, định lí động năng cho tốc độ tại mỗi điểm chỉ trong một bước. Bạn mất thông tin về thời điểm vật đến đó, nhưng thường thì bạn không cần thông tin này.

Động năng có ba tính chất cần ghi nhớ. Nó không bao giờ âm. Nó không phụ thuộc vào hướng chuyển động, chỉ phụ thuộc vào tốc độ. Và nó phụ thuộc vào hệ quy chiếu. Một cái cốc nằm yên trên bàn trong một toa tàu đang chạy có động năng bằng không trong hệ quy chiếu gắn với tàu, nhưng có động năng lớn đối với một người đứng trên sân ga. Công thực hiện lên cái cốc cũng phụ thuộc vào hệ quy chiếu theo cùng cách đó, nên định lí đúng trong mọi hệ quy chiếu quán tính.

::: example ex:fall-speed (Tốc độ sau khi rơi)
Một hòn đá rơi từ trạng thái nghỉ qua độ cao $h = \qty{20}{m}$. Lực cản của không khí nhỏ. Hòn đá chạm đất với tốc độ bao nhiêu?

*Ước lượng.* Với $g \approx \qty{10}{m/s^2}$, $v^2 \approx 2 \times 10 \times 20 = 400$, nên $v \approx \qty{20}{m/s}$.

*Lời giải.* Chỉ có trọng lượng tác dụng. Theo @eq:work-gravity, công của trọng lượng là $W_g = -mg\,\Delta y = mgh$. Định lí động năng cho $mgh = \tfrac12 mv^2 - 0$, nên
$$ v = \sqrt{2gh} = \sqrt{2 \times \const{g} \times \qty{20}{m}} = \qty{19.8}{m/s} . $$

*Kiểm tra.* Khối lượng bị triệt tiêu, nên khi không có không khí, hòn đá nặng và hòn đá nhẹ chạm đất với cùng tốc độ. Điều này phù hợp với các thí nghiệm của Galilei. Cùng kết quả này cũng suy ra từ phương trình của chuyển động có gia tốc không đổi $v^2 = v_0^2 + 2a\Delta x$ ở Chương 1, vốn chính là định lí động năng cho một lực không đổi.
:::

## Quãng đường phanh

Một chiếc ô tô phanh gấp trên đường bằng và khô. Các bánh xe bị bó cứng, hoặc hệ thống [phanh chống bó cứng]{.idx} giữ chúng ở gần giới hạn, và mặt đường đẩy ngược lại lốp xe bằng một lực ma sát vào khoảng $\mu mg$. @fig:braking-fbd cho thấy giản đồ lực.

::: figure fig:braking-fbd {fig=m1-06-braking-fbd width=0.9}
(a) Một ô tô phanh trên đường bằng. (b) Giản đồ lực của ô tô khi coi là chất điểm: trọng lượng $\mathbf{F}_g$, phản lực pháp tuyến $\mathbf{F}_N$ của mặt đường và lực ma sát $\mathbf{F}_f$ ngược chiều chuyển động. Chỉ lực ma sát thực hiện công.
:::

::: example ex:braking-distance (Ô tô trượt đi bao xa?)
Một ô tô chạy với tốc độ $v_0 = \qty{30}{m/s}$ (\qty{108}{km/h}) trên đường khô, hệ số ma sát giữa lốp và mặt đường là $\mu = 0{,}7$. Người lái phanh gấp. Xe đi được bao xa trước khi dừng lại? Bỏ qua thời gian phản ứng của người lái.

*Ước lượng.* Lực ma sát gây ra gia tốc hãm vào khoảng $\qty{7}{m/s^2}$. Từ \qty{30}{m/s}, xe cần khoảng \qty{4}{s} để dừng, với tốc độ trung bình \qty{15}{m/s}: khoảng \qty{60}{m}.

*Lời giải.* Trọng lượng và phản lực pháp tuyến vuông góc với chuyển động và không thực hiện công. Lực ma sát thực hiện công $W_f = -\mu mg\,d$. Định lí động năng cho $-\mu mg\,d = 0 - \tfrac12 mv_0^2$, nên
$$ d = \frac{v_0^2}{2\mu g} = \frac{(\qty{30}{m/s})^2}{2 \times 0.7 \times \const{g}} = \qty{65.5}{m} . $$ {#eq:braking-distance}

*Kiểm tra.* Đơn vị là $\mathrm{m^2/s^2}$ chia cho $\mathrm{m/s^2}$, tức là mét. Khối lượng bị triệt tiêu: một xe tải nặng có cùng loại lốp và cùng $\mu$ dừng lại sau cùng một quãng đường.
:::

Chỉ cần chạy nhanh hơn một chút, xe đã cần thêm rất nhiều đường để dừng lại. Theo @eq:braking-distance, [quãng đường phanh]{.idx key="quãng đường phanh"} tăng theo bình phương của tốc độ, như @fig:braking-distance-vs-v cho thấy. Tốc độ gấp đôi thì quãng đường phanh gấp bốn. Ở \qty{25}{m/s} thay vì \qty{30}{m/s}, quãng đường giảm từ \qty{65.5}{m} xuống \qty{45.5}{m}. Giả sử một ô tô phanh từ tốc độ \qty{25}{m/s} và dừng lại ngay trước mặt một em nhỏ. Nếu cùng chiếc xe đó phanh tại đúng chỗ đó từ tốc độ \qty{30}{m/s}, thì khi đến chỗ em nhỏ, xe vẫn còn chạy với tốc độ $\sqrt{30^2 - 25^2} = \qty{16.6}{m/s}$, khoảng \qty{60}{km/h}.

::: figure fig:braking-distance-vs-v {fig=m1-06-braking-distance-vs-v width=0.9}
Quãng đường phanh $d = v_0^2/(2\mu g)$ theo tốc độ ban đầu, trên đường khô ($\mu = 0{,}7$) và trên đường ướt ($\mu = 0{,}4$), không tính thời gian phản ứng của người lái. Quãng đường tăng theo bình phương của tốc độ.
:::

Mô hình này có giới hạn. Hệ số ma sát không phải là hằng số: nó thay đổi theo tốc độ, theo nhiệt độ của lốp và theo mặt đường. Người lái cần khoảng một giây để phản ứng, và trong thời gian đó xe vẫn chạy với nguyên tốc độ ban đầu. @exr:stopping-distance cộng thêm quãng đường phản ứng.

::: check chk:kinetic-energy
1. Tốc độ của một ô tô tăng từ \qty{10}{m/s} lên \qty{20}{m/s}. Động năng của nó tăng lên bao nhiêu lần?
2. Một quả bóng buộc vào sợi dây chuyển động tròn với tốc độ không đổi. Sợi dây thực hiện lên quả bóng một công bằng bao nhiêu trong một vòng?
3. Một cái hộp \qty{2.0}{kg} trượt trên sàn với $\mu_k = 0{,}25$ và dừng lại sau \qty{3.0}{m}. Lúc đầu hộp chuyển động nhanh bao nhiêu?
4. Hai vật có cùng động lượng, nhưng vật này có khối lượng gấp đôi vật kia. Vật nào có động năng lớn hơn, và lớn hơn bao nhiêu lần?
:::
