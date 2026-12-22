---
title: Chuyển động ném
source: content/M1-mechanics/02-motion-in-space/03-projectiles.md
source_hash: "15d07a1b"
translator: agent:m1ch02
reviewed_by: ""
---

Khi ném bóng cho bạn mình, bạn chọn được góc và tốc độ gần đúng mà không cần tính toán gì. Mục này làm phép tính đó. Ở gần mặt đất, và khi không khí không đáng kể, gia tốc của quả bóng như nhau tại mọi điểm của đường đi: $\mathbf{g}$, hướng thẳng xuống. Cùng với các vectơ của @sec:vectors-for-motion và @sec:velocity-and-acceleration-vectors, chừng ấy đủ để tìm đường đi, tầm xa và độ cao. Cuối mục, ta kiểm tra kết quả với những con số mà Galilei ghi lại vào khoảng năm 1608, và bạn làm lại phép thử của ông với một viên bi.

## Mô hình {#sec:projectile-model}

::: definition def:projectile-motion (Chuyển động ném)
**Chuyển động ném** là chuyển động của một vật có gia tốc bằng vectơ không đổi $\mathbf{g}$, có độ lớn $g$ và hướng xuống. Một vật chuyển động ném gọi là [vật bị ném]{.idx}.
:::

Một quả bóng ném trong thực tế không hoàn toàn đúng với định nghĩa này. Không khí đẩy vào nó, Trái Đất quay bên dưới nó, và $\mathbf{g}$ thay đổi một chút từ nơi này sang nơi khác. Định nghĩa mô tả một mô hình, và ta phải nói rõ mô hình đúng trong phạm vi nào.

::: model mod:projectile (Mô hình chuyển động ném và giới hạn của nó)
Mô hình đưa ra bốn giả thiết.

1. Vật là một chất điểm. Sự quay và kích thước của nó không làm thay đổi đường đi.
2. Độ lớn của $\mathbf{g}$ không đổi. Khi lên cao $h = \qty{10}{m}$, $g$ thay đổi một phần $2h/R_\oplus \approx 3 \times 10^{-6}$, trong đó $R_\oplus = \const{R_E_mean}$ là bán kính Trái Đất (Chương 11).
3. Hướng của $\mathbf{g}$ không đổi. Nó hướng về tâm Trái Đất, nên nó quay 1° sau mỗi $\qty{111}{km}$ đi theo phương ngang.
4. Không khí không tác dụng gì. Điều này đúng khi tốc độ nhỏ so với tốc độ giới hạn của vật (@sec:projectiles-in-air). Với một viên bi ném với vài mét trên giây, nó đúng đến khoảng 1 phần trăm. Với một quả bóng bàn, nó sai sau vài mét.

Sự quay của Trái Đất thêm vào một gia tốc không quá $2\Omega v$, với $\Omega = \qty{7.3e-5}{rad/s}$. Với một quả bóng bay $\qty{10}{m/s}$, gia tốc này là $\qty{1.5e-3}{m/s^2}$, khoảng $1{,}5 \times 10^{-4}$ lần $g$ (Chương 13). Ta bỏ qua nó.
:::

::: lean mod:projectile
Lean phát biểu mô hình này dưới dạng một cấu trúc. Một vật bị ném có độ lớn $g > 0$ của gia tốc trọng trường, một tốc độ ném $v_0$, một góc ném $\theta$, một vị trí $(x, y)$ và một vận tốc $(v_x, v_y)$. Nó xuất phát từ gốc tọa độ với $v_x = v_0\cos\theta$ và $v_y = v_0\sin\theta$, và tại mọi thời điểm $\dot v_x = 0$ và $\dot v_y = -g$. Vậy vật là một chất điểm, không có không khí, $\mathbf{g}$ không đổi và Trái Đất không quay. Từ các giả thiết này Lean suy ra $x(t)$, $y(t)$ và $v_y(t)$ của @eq:projectile-position và @eq:projectile-velocity.
:::

## Hai thành phần không ảnh hưởng đến nhau {#sec:independent-components}

Ta chọn các trục sao cho trọng lực chỉ tác dụng dọc theo một trục. Đặt trục $x$ nằm ngang và trục $y$ hướng lên, với gốc tọa độ tại điểm ném, khi đó $\mathbf{g} = -g\,\hat{\mathbf{y}}$. Một vật bị ném có $\mathbf{a} = \mathbf{g}$, nên theo @prop:vector-derivative các thành phần của gia tốc là $a_x = 0$ và $a_y = -g$. Mỗi thành phần là một chuyển động thẳng với gia tốc không đổi, và bạn đã biết lời giải của nó từ Chương 1. Vật rời gốc tọa độ tại $t = 0$ với tốc độ $v_0$, theo góc $\theta$ phía trên phương ngang, nên $v_{0x} = v_0\cos\theta$ và $v_{0y} = v_0\sin\theta$. Khi đó

$$ x(t) = v_0\cos\theta\; t, \qquad y(t) = v_0\sin\theta\; t - \tfrac12 g t^2, $$ {#eq:projectile-position}

$$ v_x(t) = v_0\cos\theta, \qquad v_y(t) = v_0\sin\theta - g t. $$ {#eq:projectile-velocity}

Ở dạng vectơ, $\mathbf{r}(t) = \mathbf{v}_0 t + \tfrac12\mathbf{g}t^2$. Chuyển động theo phương ngang không phụ thuộc vào chuyển động theo phương thẳng đứng: $x(t)$ không chứa $g$, và $y(t)$ không chứa $\cos\theta$. @fig:projectile-components cho thấy điều này bằng hai cái bóng của chuyển động. Cái bóng trên sàn chuyển động với tốc độ không đổi. Cái bóng trên tường chuyển động như một quả bóng ném thẳng lên.

::: figure fig:projectile-components {fig=m1-02-projectile-components width=0.9}
Một quả bóng được ném với tốc độ $\qty{12}{m/s}$ theo góc 55°, cứ $\qty{0.2}{s}$ có một chấm. Cái bóng của nó trên trục $x$ đi được cùng một đoạn trong mỗi bước. Cái bóng trên trục $y$ chậm dần, dừng lại ở đỉnh rồi quay về, như một quả bóng ném thẳng lên với $v_0\sin\theta$.
:::

Bây giờ ta trả lời được câu hỏi Dự đoán ở đầu chương. Một quả bóng ném ngang có $\theta = 0$, nên $y(t) = -\tfrac12 g t^2$, và biểu thức này không chứa $v_0$. Từ mặt bàn cao $\qty{0.80}{m}$, quả bóng chạm sàn sau $t = \sqrt{2 \times \qty{0.80}{m}/g} = \qty{0.40}{s}$, dù tốc độ ngang là bao nhiêu. Với tốc độ $\qty{4.0}{m/s}$, nó đi được $x = \qty{4.0}{m/s} \times \qty{0.40}{s} = \qty{1.6}{m}$, xa gấp đôi so với $\qty{2.0}{m/s}$ mà vẫn trong ngần ấy thời gian.

## Đường đi là một parabol

Các phương trình của $x(t)$ và $y(t)$ cho biết quả bóng ở đâu tại mỗi thời điểm. Hình dạng của đường đi không cần đến thời gian, nên ta khử $t$ trong @eq:projectile-position. Với $\cos\theta \neq 0$, $t = x/(v_0\cos\theta)$, và

$$ y = x\tan\theta - \frac{g}{2v_0^2\cos^2\theta}\,x^2. $$ {#eq:projectile-path}

Đây là một [parabol]{.idx} có trục thẳng đứng và bề lõm quay xuống dưới. @fig:projectile-parabola cho thấy ba đường đi với tốc độ ném $\qty{20}{m/s}$. Trong sách trực tuyến, bạn có thể thay đổi góc ném và xem tầm xa.

::: figure fig:projectile-parabola {fig=m1-02-projectile-parabola interactive=projectile width=0.9}
Các đường đi với tốc độ $\qty{20}{m/s}$ trong chân không, theo các góc 30°, 45° và 60°. Đường đi theo góc 45° đi xa nhất, $\qty{40.8}{m}$. Các đường đi theo góc 30° và 60° chạm đất tại cùng một điểm, cách $\qty{35.3}{m}$, nhưng đường đi theo góc 60° lên cao gấp ba lần.
:::

**Tầm xa** của một vật bị ném là khoảng cách theo phương ngang từ điểm ném đến điểm mà vật trở về độ cao của điểm ném. Cùng với độ cao và [thời gian bay]{.idx}, nó suy ra từ @eq:projectile-position.

::: derivation der:projectile-range (Thời gian bay, tầm xa và độ cao)
Một vật bị ném rời mặt đất phẳng với tốc độ $v_0$ theo góc $\theta$, với $0 < \theta < \pi/2$, và chạm đất ở cùng độ cao. Nó chạm đất khi $y = 0$ với $t > 0$. Theo @eq:projectile-position, $y = t\,(v_0\sin\theta - \tfrac12 g t)$, bằng không tại $t = 0$ và tại $t_\text{f} = 2v_0\sin\theta/g$, thời gian bay. Tầm xa là $R = x(t_\text{f}) = 2v_0^2\sin\theta\cos\theta/g = v_0^2\sin 2\theta/g$. Ở đỉnh $v_y = 0$, nên đỉnh ở thời điểm $t_\text{f}/2$, và độ cao lớn nhất là $y(t_\text{f}/2) = v_0^2\sin^2\theta/g - v_0^2\sin^2\theta/(2g)$. Gộp lại,

$$ t_\text{f} = \frac{2v_0\sin\theta}{g}, \qquad R = \frac{v_0^2\sin 2\theta}{g}, \qquad y_\text{max} = \frac{v_0^2\sin^2\theta}{2g}. $$ {#eq:projectile-range}

Với $0 < \theta < \pi/2$, $\sin 2\theta \leq 1$, và dấu bằng chỉ xảy ra khi $2\theta = \pi/2$. Vậy với một tốc độ cho trước, tầm xa lớn nhất khi $\theta = \pi/4$, và khi đó $R_\text{max} = v_0^2/g$. Ngoài ra $\sin(2(\pi/2 - \theta)) = \sin(\pi - 2\theta) = \sin 2\theta$, nên hai góc $\theta$ và $\pi/2 - \theta$ cho cùng một tầm xa.
:::

::: lean der:projectile-range
Lean kiểm tra phép suy ra này trong mô hình của @mod:projectile, với $v_0 > 0$ và $0 < \theta < \pi/2$. Với $t > 0$, độ cao bằng không chỉ tại $t_\text{f}$, và ba kết quả của @eq:projectile-range đúng. Tại $t_\text{f}/2$ vận tốc theo phương thẳng đứng bằng không, và không lúc nào độ cao vượt quá $y_\text{max}$. Lean cũng chỉ ra $R \le v_0^2/g$, với dấu bằng chỉ tại $\theta = \pi/4$, và góc $\pi/2 - \theta$ cho cùng một tầm xa.
:::

@fig:range-vs-angle vẽ tầm xa theo góc ném. Gần 45°, đường cong gần như nằm ngang: ở 40° hoặc 50°, tầm xa bằng $\sin 80^\circ = 0{,}985$ lần giá trị lớn nhất. Vì vậy, ném lệch khỏi 45° vài độ chỉ làm tầm xa giảm rất ít. @fig:same-range-pairs cho thấy hai cặp góc ném đến cùng một điểm. Trong mỗi cặp, đường đi dốc hơn ở trong không khí lâu hơn và lên cao hơn.

::: figure fig:range-vs-angle {fig=m1-02-range-vs-angle width=0.6}
Tầm xa tính theo đơn vị $v_0^2/g$ theo góc ném: $R/(v_0^2/g) = \sin 2\theta$. Đường cong đối xứng qua 45°, và các đường đứt nét cho thấy 30° và 60° cho cùng một tầm xa, 0,87.
:::

::: figure fig:same-range-pairs {fig=m1-02-same-range-pairs width=0.85}
Các đường đi với tốc độ $\qty{15}{m/s}$. Các đường đi theo góc 20° và 70° chạm đất tại cùng một điểm, cách $\qty{14.7}{m}$; các đường đi theo góc 35° và 55° chạm đất ở $\qty{21.6}{m}$. Tổng mỗi cặp góc bằng 90°.
:::

::: example ex:football-range (Tầm xa của một quả bóng đá)
Một quả bóng đá rời mặt đất với tốc độ $\qty{25}{m/s}$ theo góc 35° phía trên phương ngang. Bỏ qua không khí. Quả bóng đi xa bao nhiêu, bay trong bao lâu, và lên cao bao nhiêu?

Ước lượng trước. Tầm xa lớn nhất là $v_0^2/g \approx (\qty{25}{m/s})^2/(\qty{10}{m/s^2}) \approx \qty{60}{m}$, và 35° không xa 45°, nên kết quả phải nhỏ hơn $\qty{60}{m}$ một chút. Bây giờ @eq:projectile-range cho tầm xa $R = (\qty{25}{m/s})^2 \sin 70^\circ/(\const{g}) = \qty{59.9}{m}$ và thời gian bay $t_\text{f} = 2 \times \qty{25}{m/s} \times \sin 35^\circ/(\const{g}) = \qty{2.92}{s}$. Độ cao lớn nhất là $y_\text{max} = (\qty{25}{m/s} \times \sin 35^\circ)^2/(2 \times \const{g}) = \qty{10.5}{m}$.

Đừng tin con số này với một cú sút thật. Mô hình của @sec:projectiles-in-air cho quả bóng đá một tốc độ giới hạn vào khoảng $\qty{19}{m/s}$, nhỏ hơn tốc độ ban đầu của nó. Khi đó, ở $\qty{25}{m/s}$, lực cản của không khí vào khoảng $(25/19)^2 \approx 1{,}7$ lần trọng lượng của quả bóng. Vậy không thể bỏ qua không khí, và một cú sút thật với tốc độ này rơi xuống trước mốc $\qty{60}{m}$ khá xa. Mô hình cho một cận trên, không phải một dự đoán chính xác đến 1 phần trăm.
:::

## Ném trúng mục tiêu {#sec:hitting-a-target}

Người chơi biết mục tiêu ở đâu và mình ném được nhanh đến đâu, và cần tìm góc ném. Để ném trúng một điểm $(x, y)$ với một tốc độ cho trước, ta giải @eq:projectile-path để tìm góc. Thay $1/\cos^2\theta = 1 + \tan^2\theta$. Khi đó ta được một phương trình bậc hai theo $\tan\theta$:

$$ \frac{gx^2}{2v_0^2}\tan^2\theta - x\tan\theta + \left(y + \frac{gx^2}{2v_0^2}\right) = 0. $$ {#eq:aim-quadratic}

Một phương trình bậc hai có hai nghiệm thực, một nghiệm kép, hoặc không có nghiệm thực. Vậy có hai góc ném trúng mục tiêu, hoặc một góc, hoặc không góc nào khi mục tiêu ở ngoài tầm ném.

::: example ex:target-angle (Góc để ném trúng mục tiêu)
Bạn ném một quả bóng với tốc độ $\qty{15}{m/s}$ vào một mục tiêu ở cách bạn $\qty{12}{m}$ và cao hơn điểm ném $\qty{5.0}{m}$. Bạn phải ném theo góc nào?

Hệ số là $gx^2/(2v_0^2) = \const{g} \times (\qty{12}{m})^2/(2 \times (\qty{15}{m/s})^2) = \qty{3.139}{m}$. Với các độ dài tính bằng mét, @eq:aim-quadratic trở thành $3{,}139\tan^2\theta - 12\tan\theta + 8{,}139 = 0$. Công thức nghiệm cho $\tan\theta = (12 \pm \sqrt{144 - 4 \times 3{,}139 \times 8{,}139})/(2 \times 3{,}139) = (12 \pm 6{,}465)/6{,}278$.

Các nghiệm là $\tan\theta = 2{,}941$ và $\tan\theta = 0{,}8816$, nên $\theta = 71{,}2^\circ$ hoặc $\theta = 41{,}4^\circ$. @fig:target-two-angles cho thấy hai đường đi. Đường thấp mất $t = x/(v_0\cos\theta) = \qty{12}{m}/(\qty{15}{m/s} \times \cos 41{,}4^\circ) = \qty{1.07}{s}$, và bóng đến nơi ngay sau khi qua điểm cao nhất. Đường cao mất $\qty{2.49}{s}$, và bóng rơi rất dốc xuống mục tiêu. Cầu thủ muốn bóng đến trước hậu vệ thì chọn đường thấp; cầu thủ muốn bóng qua một bức tường thì chọn đường cao.
:::

::: figure fig:target-two-angles {fig=m1-02-target-two-angles width=0.6}
Hai đường đi của @ex:target-angle, theo góc 41,4° và 71,2°, đến được mục tiêu $T$ cách $\qty{12}{m}$ và cao $\qty{5.0}{m}$ với tốc độ $\qty{15}{m/s}$.
:::

## Ném từ một độ cao {#sec:launch-from-height}

@eq:projectile-range chỉ đúng khi vật chạm đất ở đúng độ cao của điểm ném. Một quả bóng rời mặt bàn thì chạm đất ở thấp hơn, và ở trong không khí lâu hơn. Khi đó ta quay lại @eq:projectile-position và cho $y$ bằng độ cao của điểm chạm đất.

::: example ex:ball-off-table (Một quả bóng lăn khỏi mặt bàn)
Một quả bóng lăn khỏi mặt bàn cao $\qty{0.90}{m}$ với tốc độ $\qty{1.6}{m/s}$. Nó chạm sàn ở đâu, và với vận tốc nào?

Đặt gốc tọa độ ở mép bàn. Quả bóng rời bàn theo phương ngang, nên $\theta = 0$, và nó chạm sàn tại $y = \qty{-0.90}{m}$. Từ $\qty{-0.90}{m} = -\tfrac12 g t^2$, thời gian rơi là $t = \sqrt{2 \times \qty{0.90}{m}/(\const{g})} = \qty{0.428}{s}$, và quả bóng chạm sàn tại $x = \qty{1.6}{m/s} \times \qty{0.428}{s} = \qty{0.685}{m}$.

Ở sàn, $v_x = \qty{1.6}{m/s}$ và $v_y = -gt = -\const{g} \times \qty{0.428}{s} = \qty{-4.20}{m/s}$. Tốc độ là $v = \sqrt{v_x^2 + v_y^2} = \qty{4.5}{m/s}$, và vận tốc hướng xuống dưới phương ngang một góc $\arctan(4{,}20/1{,}6) = 69^\circ$, như trên @fig:launch-from-height. Vận tốc nằm trên tiếp tuyến của đường đi, như @sec:velocity-and-acceleration-vectors đã nói, và đường đi rất dốc ở gần sàn.
:::

::: figure fig:launch-from-height {fig=m1-02-launch-from-height width=0.55}
Quả bóng của @ex:ball-off-table, vẽ theo tỉ lệ. Nó chạm sàn cách bàn $\qty{0.685}{m}$, $\qty{0.428}{s}$ sau khi rời mép bàn, với vận tốc hướng 69° dưới phương ngang.
:::

## Đường bao của mọi đường đi {#sec:envelope}

Giữ nguyên tốc độ $v_0$ và thay đổi góc ném. Vật bị ném có thể đến được những điểm nào? Ta ném trúng được mục tiêu $(x, y)$, như ở @ex:target-angle, khi @eq:aim-quadratic có nghiệm thực, tức là khi biệt thức của nó không âm:

$$ x^2 - 4\,\frac{gx^2}{2v_0^2}\left(y + \frac{gx^2}{2v_0^2}\right) \geq 0 \quad\Longleftrightarrow\quad y \leq \frac{v_0^2}{2g} - \frac{g}{2v_0^2}\,x^2. $$ {#eq:safety-envelope}

Đường cong ứng với dấu bằng là một parabol, [đường bao]{.idx} của các đường đi, còn gọi là [parabol an toàn]{.idx}. @fig:safety-envelope vẽ nó với tốc độ $\qty{10}{m/s}$. Mỗi đường đi chạm nó tại một điểm, nơi hai nghiệm của @eq:aim-quadratic trùng nhau. Đỉnh của nó ở độ cao $v_0^2/(2g) = \qty{5.10}{m}$, bằng độ cao mà quả bóng đạt được khi ném thẳng lên. Nó cắt mặt đất tại $v_0^2/g = \qty{10.2}{m}$, tầm xa lớn nhất. Khán giả đứng ngoài parabol này không thể bị trúng một quả bóng ném với tốc độ $\qty{10}{m/s}$, dù ném theo góc nào. Lập luận như vậy cũng cho ta vùng mà các mảnh pháo hoa có thể bay tới, và @exr:envelope yêu cầu bạn tìm tiêu điểm của parabol.

::: figure fig:safety-envelope {fig=m1-02-safety-envelope width=0.85}
Các đường đi với tốc độ $\qty{10}{m/s}$ từ một điểm, theo các góc từ 10° đến 85° cách nhau 5°, cùng với đường bao của chúng (đứt nét), parabol an toàn. Không đường đi nào cắt qua nó.
:::

## Phép thử của Galilei {#sec:galileo-folio}

[Galilei]{.idx key="Galileo"} không có đồng hồ nào đo được một lần rơi $\qty{0.4}{s}$ chính xác đến 1 phần trăm. Ông tìm ra parabol bằng một cách khác. Một trang ghi chép của ông về chuyển động là [tờ 116v]{.idx key="Galileo!tờ 116v"} của bản thảo Ms. Gal. 72 ở Firenze. Trong thí nghiệm ghi trên trang này, ông cho một quả cầu lăn xuống một mặt phẳng nghiêng từ độ cao $h$ đo được, rồi chạy ra mặt bàn. Sau đó ông đo khoảng cách $d$ từ chân bàn đến điểm quả cầu chạm sàn [@drake1973; @naylor1976]. Đơn vị của ông là punto, khoảng $\qty{0.94}{mm}$. Drake đọc chiều cao của bàn là 828 punti, khoảng $\qty{0.78}{m}$. Trang này không ghi ngày; Drake cho rằng nó được viết vào khoảng năm 1608.

| $h$ (punti) | 300 | 600 | 800 | 828 | 1000 |
| --- | --- | --- | --- | --- | --- |
| $d$ (punti) | 800 | 1172 | 1328 | 1340 | 1500 |

@fig:galileo-folio-116v vẽ năm đường đi theo tỉ lệ từ những con số này. Mô hình của ta đưa ra một dự đoán. Một quả cầu được thả từ trạng thái nghỉ và xuống thấp một đoạn $h$ thì rời mặt bàn với tốc độ $v$ tỉ lệ với $\sqrt{h}$ (Chương 6 cho thấy vì sao). Theo @ex:ball-off-table, nó rơi hết chiều cao $H$ của bàn trong thời gian $\sqrt{2H/g}$, như nhau với mọi $h$. Vậy $d = v\sqrt{2H/g}$, và $d$ tỉ lệ với $\sqrt{h}$:

$$ d = A\sqrt{h}. $$ {#eq:galileo-model}

::: figure fig:galileo-folio-116v {fig=m1-02-galileo-folio-116v width=0.9}
Tờ 116v của Galilei vẽ lại từ các con số của nó, theo tỉ lệ tính bằng punti. Quả cầu rời mặt bàn cao 828 punti theo phương ngang sau khi đi xuống độ cao $h$, và chạm sàn ở khoảng cách $d$ ghi trên sàn. Các đường liền và đứt nét xen kẽ từ đường đi này sang đường đi kế tiếp.
:::

Phép thử nào cũng cần một độ bất định, mà Galilei không ghi độ bất định nào. Ta ước lượng nó từ độ tản mát của các điểm. [Đường bình phương tối thiểu]{.idx key="đường bình phương tối thiểu"} đi qua gốc tọa độ có $A = \sum d_i\sqrt{h_i}/\sum h_i = 47{,}09$ punti$^{1/2}$. Các phần dư $d_i - A\sqrt{h_i}$ là $-16$, $+19$, $-4$, $-15$ và $+11$ punti, và độ lệch chuẩn của chúng, với 4 bậc tự do, là 15,4 punti, khoảng 1,2 phần trăm của $d$. Khi đó độ bất định của $A$ là $15{,}4/\sqrt{\sum h_i} = 0{,}26$ punti$^{1/2}$, nên $A = 47{,}09(26)$ punti$^{1/2}$. @fig:galileo-fit cho thấy đường khớp với các vạch sai số 15 punti và các phần dư. Các phần dư không có xu hướng nào, nên quy luật $\sqrt{h}$ mô tả số liệu chính xác đến 1 hoặc 2 phần trăm.

::: figure fig:galileo-fit {fig=m1-02-galileo-fit width=1}
Các khoảng cách của Galilei theo $\sqrt{h}$ với đường khớp $d = A\sqrt{h}$ (liền nét), và đường của một quả cầu lăn không trượt, $d = 2\sqrt{5hH/7}$ (đứt nét). Các vạch sai số, 15 punti, là độ tản mát của các phần dư; Galilei không ghi độ bất định nào. (b) Các phần dư.
:::

Độ lớn của $A$ cho ta biết thêm. Một quả cầu trượt không ma sát rời mặt bàn với $v = \sqrt{2gh}$, nên $d = 2\sqrt{hH}$ và $A = 2\sqrt{828} = 57{,}5$ punti$^{1/2}$, lớn hơn giá trị khớp 22 phần trăm. Một quả cầu lăn không trượt dành một phần năng lượng cho chuyển động quay (Chương 8). Nó rời bàn với $v = \sqrt{10gh/7}$, nên $d = 2\sqrt{5hH/7}$ và $A = 48{,}6$ punti$^{1/2}$. Giá trị này lớn hơn giá trị khớp 3,3 phần trăm, bằng sáu lần độ bất định của $A$. Vậy số liệu thật sự thấp hơn mô hình khoảng 3 phần trăm. Nguyên nhân có thể là ma sát của rãnh và hao hụt ở chỗ mặt phẳng nghiêng nối với mặt bàn. Ngoài ra, một quả cầu trong rãnh lăn trên một bán kính nhỏ hơn bán kính của nó, nên phần năng lượng dành cho chuyển động quay lớn hơn. Breiland nghiên cứu độ lớn của các lực cản này trong các thí nghiệm của Galilei [@breiland2022]. Các con số của Galilei ủng hộ parabol, và khoảng chênh nhỏ dẫn ta đến mô hình tiếp theo.

## Làm lại phép thử ở nhà

@lab:galileo-ramp làm lại phép thử của Galilei với một viên bi và một cây thước, như trên @fig:marble-track-setup.

::: figure fig:marble-track-setup {fig=m1-02-marble-track-setup width=0.9}
Bố trí thí nghiệm, không theo tỉ lệ. Cây thước dốc từ chồng sách xuống mặt bàn và kết thúc nằm ngang ở mép bàn. Viên bi bắt đầu ở độ cao $h$ so với mặt bàn, rời mép bàn theo phương ngang, và chạm sàn ở khoảng cách $d$ tính từ dây dọi dưới mép bàn. Điện thoại quay phim mép bàn.
:::

::: lab lab:galileo-ramp (Mặt phẳng nghiêng của Galilei ở nhà) {kind=home kit=phone}
Mục tiêu là đo $d$ theo $h$, kiểm tra $d \propto \sqrt{h}$, và so sánh $A$ của bạn với mô hình lăn $2\sqrt{5H/7}$.

Bạn cần một cây thước có rãnh, hoặc hai cây thước dán cạnh nhau bằng băng dính để tạo thành một rãnh. Bạn cũng cần vài cuốn sách, một viên bi thủy tinh hoặc bi thép, một cái bàn, một thước dây, và vài tờ giấy cùng giấy than (hoặc một khay bột mì). [Dây dọi]{.idx key="dây dọi"} là một sợi chỉ có buộc một đai ốc. Điện thoại phải quay được 120 hoặc 240 hình mỗi giây.

::: safety
Bi trên sàn làm người ta trượt ngã: hãy đếm số bi trước và sau khi làm, và nhặt từng viên lên. Để bi xa tầm tay trẻ nhỏ, vì trẻ có thể nuốt chúng. Hãy chắc chắn rằng chồng sách không thể rơi khỏi bàn.
:::

Làm theo các bước sau:

1. Dựng đường lăn như trên @fig:marble-track-setup. $\qty{5}{cm}$ cuối của cây thước phải nằm phẳng trên mặt bàn và kết thúc ở mép bàn, để viên bi rời bàn theo phương ngang. Đo chiều cao $H$ của bàn từ sàn đến mặt trên của đường lăn ở mép bàn.
2. Treo dây dọi từ mép bàn, và đánh dấu điểm dưới nó trên tờ giấy.
3. Thả viên bi không vận tốc đầu ở độ cao $h = \qty{5}{cm}$ so với mặt bàn. Đừng đẩy nó. Đánh dấu điểm chạm sàn. Lặp lại năm lần với cùng $h$.
4. Lặp lại với $h = 10$, 15, 20 và $\qty{25}{cm}$.
5. Với một giá trị của $h$, quay phim mép bàn với tốc độ khung hình cao, có một cây thước trong khung hình, và tìm tốc độ rời bàn từ các khung hình. So sánh nó với $d/\sqrt{2H/g}$.

Với mỗi $h$, lấy giá trị trung bình của năm giá trị $d$ và độ bất định chuẩn của nó, bằng độ lệch chuẩn chia cho $\sqrt{5}$. Vẽ $d$ theo $\sqrt{h}$ với các vạch sai số, như trên @fig:galileo-fit. Khớp một đường thẳng đi qua gốc tọa độ và tìm $A$ cùng độ bất định của nó. Với $H = \qty{0.75}{m}$ và $h = \qty{10}{cm}$, mô hình lăn cho $d = 2\sqrt{5hH/7} = \qty{0.46}{m}$. Giá trị $A$ của bạn thường nhỏ hơn $2\sqrt{5H/7}$ vài phần trăm, như Galilei đã thấy.

Sau đó trả lời các câu hỏi sau. Các phần dư của bạn ngẫu nhiên, hay chúng tăng theo $h$? Kết quả của bạn thấp hơn mô hình lăn nhiều hơn hay ít hơn mức 3 phần trăm của Galilei? Một viên bi thép cho kết quả gì so với một viên bi thủy tinh cùng cỡ?
:::

::: pitfall
Đừng dùng $R = v_0^2\sin 2\theta/g$ cho mọi vật bị ném. Công thức này cần điểm ném và điểm chạm đất ở cùng độ cao. Với một quả bóng rời mặt bàn, vách đá hay bàn tay ở trên mặt đất, hãy quay lại @eq:projectile-position và cho $y$ bằng độ cao của điểm chạm đất.
:::

::: check chk:projectiles
1. Một hòn đá được ném với tốc độ $\qty{20}{m/s}$ theo góc 30° phía trên phương ngang từ mặt đất phẳng. Tìm thời gian bay và tầm xa của nó. Với góc nào khác thì nó có cùng tầm xa?
2. Hai quả bóng rời mặt bàn cùng lúc: một quả được thả rơi, một quả được ném ngang với tốc độ $\qty{3.0}{m/s}$. Quả nào chạm sàn trước?
3. Ở đỉnh đường đi, vận tốc và gia tốc của một vật bị ném với tốc độ $\qty{10}{m/s}$ theo góc 60° là gì?
:::
