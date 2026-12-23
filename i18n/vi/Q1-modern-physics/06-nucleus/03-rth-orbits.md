---
title: Quỹ đạo hypebol trong trường Coulomb
source: content/Q1-modern-physics/06-nucleus/03-rth-orbits.md
source_hash: "ca1f9553"
translator: agent
reviewed_by: ""
---

Ý tưởng của Rutherford biến bài toán tán xạ hạt alpha thành một bài toán cơ học. Một điện tích điểm chuyển động ngang qua một điện tích điểm cố định, và lực giảm theo nghịch đảo bình phương khoảng cách. Newton đã giải đúng bài toán này cho sao chổi đi ngang qua Mặt Trời, và M1 giải nó trong @sec:orbit-shape. Chỉ có một chỗ khác là dấu của lực: hạt nhân đẩy hạt alpha ra xa. Ta sẽ tìm quỹ đạo, góc mà hạt bị lệch, và khoảng cách gần nhất mà hạt alpha tới được hạt nhân.

## Lực và các đại lượng bảo toàn

Mục 2 đòi hỏi một cú đẩy lớn, nên ta theo dõi một hạt bay qua một hạt nhân. Cho hạt nhân điện tích $+Ze$ đứng yên ở gốc toạ độ. Một hạt alpha, hay bất kì hạt nào có điện tích $+ze$ và khối lượng $m$, đi tới từ rất xa. Nó có tốc độ $v_0$ và động năng $K = \frac{1}{2}mv_0^2$. Ở xa hạt nhân, hạt chuyển động trên một đường thẳng đi cách gốc toạ độ một khoảng $b$, gọi là tham số va chạm, @fig:rth-orbit-geometry. Ở khoảng cách $r$, hạt nhân đẩy hạt ra xa với lực

$$
F = \frac{zZe^2}{4\pi\varepsilon_0}\,\frac{1}{r^2}.
$$ {#eq:rth-coulomb}

Lực này xuyên tâm và chỉ phụ thuộc $r$, nên hạt giữ nguyên năng lượng và mômen động lượng đối với hạt nhân. Ở xa, mômen động lượng là $L = mv_0b$, và năng lượng hoàn toàn là động năng.

Có một độ dài đặt thang đo cho mọi quỹ đạo. Hạt lao thẳng vào hạt nhân, với $b = 0$, sẽ chậm dần và dừng lại ở nơi thế năng bằng $K$. Nó dừng ở khoảng cách $d$ với

$$
K = \frac{zZe^2}{4\pi\varepsilon_0 d}, \qquad d = \frac{zZe^2}{4\pi\varepsilon_0 K}.
$$ {#eq:rth-closest}

Đây là **khoảng cách tiến gần nhất**: khoảng cách nhỏ nhất mà hạt có động năng $K$ có thể tiến tới một điện tích điểm. Hạt có $b > 0$ còn giữ một phần năng lượng ở chuyển động theo phương ngang so với đường hướng vào hạt nhân, nên nó luôn ở xa hơn.

::: example ex:rth-closest (Hạt alpha tiến gần đến mức nào?)
Tìm khoảng cách tiến gần nhất của hạt alpha $\qty{7.7}{MeV}$ tới hạt nhân vàng, $Z = 79$. Rồi tìm khoảng cách ấy với hạt nhân nhôm, $Z = 13$.

Với $e^2/(4\pi\varepsilon_0) = \qty{1.440}{MeV.fm}$ và $z = 2$, @eq:rth-closest cho $d = 2 \times 79 \times \qty{1.440}{MeV.fm}/\qty{7.7}{MeV} = \qty{29.55}{fm}$ với vàng. Với nhôm, nó cho $\qty{4.86}{fm}$, gần hơn sáu lần, vì điện tích nhỏ hơn sáu lần. Cả hai khoảng cách đều cỡ $10^{-4}$ kích thước nguyên tử, và lực ở những khoảng cách này rất lớn. Mục 6 cho thấy hạt nhân nhôm không nhỏ hơn $\qty{4.86}{fm}$ là bao, nên ở đó hạt alpha gần như chạm vào nó.
:::

## Quỹ đạo

M1 tìm hình dạng quỹ đạo bằng phương trình Binet (@eq:binet, @der:binet-equation). Viết quỹ đạo dưới dạng $r(\varphi)$, với góc cực $\varphi$ quanh hạt nhân, và đặt $u = 1/r$. Với lực xuyên tâm độ lớn $F$ hướng ra ngoài, phương trình có dạng $\mathrm{d}^2u/\mathrm{d}\varphi^2 + u = -mF/(L^2u^2)$. Với lực hấp dẫn, lực hướng vào trong, và vế phải là hằng số dương $GMm^2/L^2$. Với lực đẩy của hạt nhân, vế phải là một hằng số âm.

::: derivation der:rth-orbit (Quỹ đạo của điện tích bị một điện tích cố định đẩy)
Thay @eq:rth-coulomb, với $1/r^2 = u^2$, vào phương trình Binet. Với $L^2 = m^2v_0^2b^2 = 2mKb^2$ và @eq:rth-closest, vế phải bằng $-mzZe^2/(4\pi\varepsilon_0L^2) = -Kd\,m/L^2 = -d/(2b^2)$:

$$
\frac{\mathrm{d}^2u}{\mathrm{d}\varphi^2} + u = -\frac{d}{2b^2}.
$$ {#eq:rth-binet}

Đây là phương trình @eq:binet với hằng số đổi dấu. Nghiệm là hàm côsin cộng với hằng số. Đo $\varphi$ từ điểm cận tâm, nơi $u$ lớn nhất. Khi đó

$$
u = \frac{1}{p}\left(e\cos\varphi - 1\right), \qquad p = \frac{2b^2}{d},
$$ {#eq:rth-orbit}

với hằng số $e$ còn phải tìm. Quỹ đạo chỉ tồn tại ở nơi $u > 0$, tức nơi $e\cos\varphi > 1$. Vậy $e > 1$, và quỹ đạo là một nhánh hypebol có tâm sai $e$. Hạt nhân nằm ở tiêu điểm phía ngoài nhánh, nên nhánh cong ra xa hạt nhân.

Ở rất xa, $u = 0$, tại hai góc $\pm\varphi_\infty$ với $\cos\varphi_\infty = 1/e$. Ở đó hạt chuyển động trên đường thẳng cách gốc toạ độ một khoảng $b$. Dọc theo một đường thẳng, $u$ bằng $1/b$ nhân với sin của góc giữa đường thẳng và bán kính, nên $|\mathrm{d}u/\mathrm{d}\varphi| = 1/b$ tại nơi $u = 0$. Theo @eq:rth-orbit, tại đó $|\mathrm{d}u/\mathrm{d}\varphi| = (e/p)\sin\varphi_\infty = \sqrt{e^2 - 1}/p$. Cho hai biểu thức bằng nhau, ta được $\sqrt{e^2 - 1} = p/b = 2b/d$:

$$
e^2 = 1 + \left(\frac{2b}{d}\right)^2.
$$ {#eq:rth-eccentricity}

Đây là @eq:eccentricity-energy của M1 áp dụng cho lực này, với năng lượng $K$ và $L^2 = 2mKb^2$.
:::

Hạt đi tới dọc theo đường thẳng ở góc $-\varphi_\infty$ và đi ra dọc theo đường thẳng ở góc $+\varphi_\infty$, @fig:rth-orbit-geometry. Nhìn từ hạt nhân, góc giữa hai đường là $2\varphi_\infty$. Trên đường thứ nhất hạt đi vào, trên đường thứ hai hạt đi ra. Vì vậy hướng chuyển động của hạt đã quay một góc

$$
\theta = \pi - 2\varphi_\infty.
$$ {#eq:rth-angle-asymptote}

::: figure fig:rth-orbit-geometry {fig=q1-06-orbit-geometry width=1}
Hình học của một quỹ đạo. Hạt nhân nằm ở tiêu điểm của hypebol, phía ngoài nhánh. Hạt đi tới trên một đường thẳng cách hạt nhân một khoảng $b$ và đi ra theo đường tiệm cận kia, lệch một góc $\theta$. Nó tới gần hạt nhân nhất, ở khoảng cách $r_\mathrm{min}$, trên trục đối xứng.
:::

Ta có $\theta/2 = \pi/2 - \varphi_\infty$, nên $\cot(\theta/2) = \tan\varphi_\infty = \sqrt{e^2 - 1}$. Kết hợp với @eq:rth-eccentricity, ta được mối liên hệ giữa tham số va chạm và góc lệch.

::: theorem thm:rth-impact (Tham số va chạm và góc lệch) {lean="none: the trigonometry after der:rth-orbit is a target of the Lean list of Q1 that is not written yet"}
Một điện tích điểm $ze$ có động năng $K$ đi ngang qua một điện tích điểm cố định $Ze$ cùng dấu, với tham số va chạm $b$. Nếu lực Coulomb là lực duy nhất, nó bị lệch một góc $\theta$ với
$$
b = \frac{d}{2}\cot\frac{\theta}{2}, \qquad d = \frac{zZe^2}{4\pi\varepsilon_0 K}.
$$ {#eq:rth-impact}
Quỹ đạo là hypebol có tâm sai $e = 1/\sin(\theta/2)$.
:::

Tham số va chạm nhỏ cho góc lệch lớn, @fig:rth-b-theta. Hạt bay thẳng vào, $b = 0$, sẽ bật thẳng trở lại, $\theta = 180°$. Hạt có $b = d/2$ bị lệch $90°$. Hạt đi qua ở xa bị lệch một góc nhỏ, $\theta \approx d/b$, nhưng không bao giờ bằng không, vì lực vươn tới mọi khoảng cách. Tăng năng lượng lên gấp đôi thì $d$ giảm một nửa. Khi đó mọi tham số va chạm cũng phải giảm một nửa mới cho cùng góc lệch.

::: figure fig:rth-orbits {fig=q1-06-orbits width=1 interactive=orbit-impact}
Quỹ đạo của các hạt alpha cùng năng lượng gần một hạt nhân cố định, với bảy tham số va chạm, @eq:rth-orbit. Độ dài tính theo đơn vị $d$, khoảng cách tiến gần nhất. Tham số va chạm nhỏ cho góc lệch lớn, và không quỹ đạo nào đi vào vòng tròn đứt nét bán kính $d$.
:::

::: figure fig:rth-b-theta {fig=q1-06-b-theta width=0.8}
Tham số va chạm theo góc lệch, @eq:rth-impact, tính theo đơn vị khoảng cách tiến gần nhất. Dấu chấm đánh dấu góc $90°$ ở $b = d/2$.
:::

## Hạt tới gần đến đâu

Hạt ở gần hạt nhân nhất tại $\varphi = 0$, trên trục của hypebol. Tại đó @eq:rth-orbit cho $r_\mathrm{min} = p/(e - 1)$. Vì theo @eq:rth-eccentricity, $p = (d/2)(e^2 - 1)$, nên

$$
r_\mathrm{min} = \frac{d}{2}\left(1 + e\right) = \frac{d}{2}\left(1 + \frac{1}{\sin(\theta/2)}\right).
$$ {#eq:rth-rmin}

Ở $180°$, khoảng cách này bằng $d$, đúng như phải thế, và ở $90°$ nó bằng $1{,}207d$. Hạt bật ngược trở lại có đập vào hạt nhân không? Không hạt nào tới gần hơn $d$, và lực đã đẩy hạt quay lại trước khi nó tới nơi. Góc lệch lớn không có nghĩa là va trúng hạt nhân.

::: example ex:rth-b90 (Tham số va chạm ứng với góc 90°)
Hạt alpha $\qty{7.7}{MeV}$ bị hạt nhân vàng làm lệch $90°$. Tìm tham số va chạm và khoảng cách gần nhất của hạt tới hạt nhân.

Với $\cot 45° = 1$, @eq:rth-impact cho $b = d/2 = \qty{14.77}{fm}$, bằng một nửa $\qty{29.55}{fm}$ ở @ex:rth-closest. Theo @eq:rth-rmin, $r_\mathrm{min} = (d/2)(1 + \sqrt{2}) = \qty{35.67}{fm}$. Tham số va chạm này nhỏ hơn bán kính nguyên tử 11 000 lần. Hạt alpha $\qty{5.0}{MeV}$ cần $b = \qty{22.75}{fm}$, và nó không tới gần hơn $\qty{54.93}{fm}$.
:::

## Sự giật lùi của hạt nhân

Thực ra hạt nhân không cố định. Nó nặng nhưng không nặng vô hạn, nên nó giật lùi. M1 xử lí hệ hai vật bằng vị trí tương đối và khối lượng rút gọn $\mu = mM/(m + M)$ (@eq:reduced-mass, @sec:centre-of-mass-frame). Vị trí tương đối chuyển động như một vật khối lượng $\mu$ quanh một tâm cố định, dưới tác dụng của cùng lực ấy. Vì thế quỹ đạo tìm ở mục này vẫn đúng cho vị trí tương đối. Trong đó, $K$ được thay bằng động năng trong hệ quy chiếu khối tâm, $\frac{1}{2}\mu v_0^2 = KM/(m + M)$, và khoảng cách tiến gần nhất trở thành

$$
d_\mathrm{cm} = d\left(1 + \frac{m}{M}\right).
$$ {#eq:rth-recoil-d}

Góc $\theta$ của @eq:rth-impact giờ là góc trong hệ khối tâm. Trong hệ phòng thí nghiệm, phải cộng thêm vận tốc của khối tâm. Góc $\theta_\mathrm{lab}$ của hạt alpha trong hệ phòng thí nghiệm suy ra từ $\tan\theta_\mathrm{lab} = \sin\theta/(\cos\theta + m/M)$, công thức mà @exr:rth-al-recoil sẽ chứng minh.

Với vàng, $m/M = 0{,}0203$. Khoảng cách tiến gần nhất tăng từ $\qty{29.55}{fm}$ lên $\qty{30.15}{fm}$, và góc $90°$ trong hệ khối tâm trở thành $88{,}8°$ trong hệ phòng thí nghiệm. Các hiệu chỉnh cỡ 2 phần trăm, nên chương này coi hạt nhân vàng là cố định. Với nhôm, $m/M = 0{,}148$, và các hiệu chỉnh không còn nhỏ nữa.

## Khi nào quỹ đạo này đúng

@thm:rth-impact dựa trên bốn điều kiện. Cả hai vật phải hoạt động như điện tích điểm, nên hạt phải ở ngoài hạt nhân; @eq:rth-rmin kiểm tra điều này. Lực Coulomb phải là lực duy nhất: hạt nhân còn hút bằng một lực mạnh tầm ngắn, mà Mục 6 sẽ gặp. Hạt nhân được giữ đứng yên, hoặc ta dùng hệ khối tâm. Và tốc độ phải nhỏ, để cơ học Newton còn đúng. Với vàng và hạt alpha $\qty{7.7}{MeV}$, cả bốn điều kiện đều thoả. Mục 4 thêm hai điều kiện nữa, đến từ các electron và từ lá kim loại.

::: check chk:rth-orbits
1. Tìm khoảng cách tiến gần nhất của proton $\qty{5.0}{MeV}$ tới hạt nhân vàng.
2. Một hạt alpha bị lệch $60°$. Tìm tham số va chạm và khoảng cách tiến gần nhất của hạt theo đơn vị $d$.
3. Vì sao hạt alpha có thể bật thẳng trở lại từ hạt nhân mà không chạm vào nó?
:::
