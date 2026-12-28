---
title: Đường trượt nhanh nhất
source: content/F4-mathematical-methods-for-physics-ii/13-variations/03-var-brachistochrone.md
source_hash: "fbb589b0"
translator: agent
reviewed_by: ""
---

Tháng Sáu năm 1696, Johann Bernoulli đặt cho các nhà toán học châu Âu một bài toán [@bernoulli1696]. Cho hai điểm, điểm này không nằm ngay dưới điểm kia. Hãy tìm cái máng mà trên đó hạt trượt từ điểm thứ nhất tới điểm thứ hai trong thời gian ngắn nhất. Galileo từng nghĩ rằng một cung tròn là nhanh nhất [@galileo1638]. Bernoulli nói đáp số là một đường cong các nhà hình học đã biết rõ, và đó không phải đường tròn. Mục này tìm đường cong ấy bằng lối tắt của @sec:var-euler-lagrange, tính thời gian hạt trượt trên nó, rồi gặp thêm một tính chất bất ngờ của chính đường cong này.

## Tích phân đầu của thời gian

Phiếm hàm thời gian @eq:var-time có $F = \sqrt{(1 + y'^2)/(2gy)}$. Thừa số $1/\sqrt{2g}$ nhân thời gian của mọi đường với cùng một số, nên không đổi việc đường nào là đường đi dừng, và ta bỏ nó đi. Phần còn lại không chứa $x$, nên lối tắt @eq:var-first-integral-x dùng được:

$$ F - y'\frac{\partial F}{\partial y'} = \sqrt{\frac{1 + y'^2}{y}} - \frac{y'^2}{\sqrt{y}\sqrt{1 + y'^2}} = \frac{1}{\sqrt{y}\sqrt{1 + y'^2}} = C . $$

Bình phương lên và đặt hằng số $1/C^2 = 2R$:

$$ y\,(1 + y'^2) = 2R . $$ {#eq:var-brach-first}

Phương trình này cho biết máng tốt nhất phải nghiêng ra sao. Gần điểm xuất phát $y$ nhỏ, nên $y'$ phải lớn: máng bắt đầu dốc đứng. Hạt càng xuống sâu thì máng càng thoải, và tới độ sâu $2R$ thì máng nằm ngang, $y' = 0$. Hạt được tăng tốc ngay từ đầu, khi nó còn đứng yên, và đổi lại phải đi một quãng dài hơn một chút.

## Đường cycloid

Giải @eq:var-brach-first theo độ dốc, $\mathrm{d}y/\mathrm{d}x = \sqrt{(2R - y)/y}$, rồi tách biến: $\mathrm{d}x = \sqrt{y/(2R - y)}\,\mathrm{d}y$. Căn thức gợi ý phép đặt $y = 2R\sin^2(\phi/2) = R(1 - \cos\phi)$. Khi đó $\sqrt{y/(2R - y)} = \tan(\phi/2)$ và $\mathrm{d}y = 2R\sin(\phi/2)\cos(\phi/2)\,\mathrm{d}\phi$. Vậy $\mathrm{d}x = 2R\sin^2(\phi/2)\,\mathrm{d}\phi = R(1 - \cos\phi)\,\mathrm{d}\phi$, và với $x = 0$ tại điểm xuất phát

$$ x = R(\phi - \sin\phi) , \qquad y = R(1 - \cos\phi) . $$ {#eq:var-cycloid}

Đây là đường cycloid. Cho bánh xe bán kính $R$ lăn sát mặt dưới của đường nằm ngang qua điểm xuất phát. Theo dõi một điểm trên vành bánh, lúc đầu trùng với điểm xuất phát (@fig:var-cycloid). Khi bánh quay được góc $\phi$, tâm bánh đã đi được $R\phi$. Lúc ấy điểm nằm sau tâm một đoạn $R\sin\phi$ và cao hơn tâm $R\cos\phi$. Vị trí của điểm chính là @eq:var-cycloid. Đường xuống nhanh nhất là **đường đoản thời** (brachistochrone, theo tiếng Hy Lạp nghĩa là thời gian ngắn nhất). Nó là một đường cycloid lộn ngược.

::: figure fig:var-cycloid {fig=f4-13-cycloid width=1}
Đường cycloid là quỹ đạo của một điểm trên bánh xe bán kính $R$ lăn sát mặt dưới đường nằm ngang qua điểm xuất phát. Bánh xe được vẽ ở bốn góc quay, $\phi = 0{,}8$, $\pi/2$, $\pi$ và $4{,}5$ radian, cùng với điểm trên vành (chấm). Máng bắt đầu dốc đứng và nằm ngang ở độ sâu $2R$, tại $\phi = \pi$.
:::

Qua mỗi điểm cuối có đúng một đường cycloid. Mọi đường cycloid xuất phát từ cùng một điểm đều cùng hình dạng và chỉ khác nhau về kích thước. Vì thế điểm cuối quyết định $R$ và góc $\phi$ lúc hạt tới nơi. Chia hai vế của @eq:var-cycloid cho nhau, ta thấy $\phi$ phải là nghiệm của

$$ \frac{\phi - \sin\phi}{1 - \cos\phi} = \frac{x_\text{cuối}}{y_\text{cuối}} . $$ {#eq:var-cycloid-end}

Vế trái tăng từ $0$ đến $\pi/2$ khi $\phi$ đi từ $0$ đến $\pi$. Nếu khoảng cách theo phương ngang tới điểm cuối lớn hơn $\pi/2$ lần độ sâu của nó thì điểm cuối nằm quá điểm thấp nhất. Khi đó máng phải lượn xuống thấp hơn điểm cuối rồi leo ngược lên.

## Thời gian trên đường cycloid

Trên đường cycloid, một đoạn máng ngắn dài $\mathrm{d}s = R\sqrt{(1 - \cos\phi)^2 + \sin^2\phi}\,\mathrm{d}\phi = 2R\sin(\phi/2)\,\mathrm{d}\phi$. Tốc độ ở độ sâu $y$ là $\sqrt{2gR(1 - \cos\phi)} = 2\sqrt{gR}\,\sin(\phi/2)$. Tỉ số của chúng là $\mathrm{d}t = \sqrt{R/g}\,\mathrm{d}\phi$, như nhau với mọi đoạn. Vậy bánh xe quay đều trong lúc hạt trượt, và

$$ t = \phi\sqrt{R/g} . $$ {#eq:var-cycloid-time}

Hạt tới điểm thấp nhất, $\phi = \pi$, sau thời gian $\pi\sqrt{R/g}$.

::: example ex:var-cycloid (Đường cycloid qua cùng hai đầu)
*Bài toán.* Tìm đường cycloid từ điểm xuất phát đến điểm cuối của bài toán mở đầu, cách \qty{2.0}{m} theo phương ngang và thấp hơn \qty{1.0}{m}. Tìm thời gian hạt trượt trên nó, và máng lượn xuống thấp hơn điểm cuối bao nhiêu.

*Ước lượng.* Parabol tốt nhất của @sec:var-functionals mất \qty{0.830}{s}. Máng tốt nhất trong mọi máng phải nhanh hơn một chút.

*Lời giải.* Theo @eq:var-cycloid-end, $(\phi - \sin\phi)/(1 - \cos\phi) = 2{,}0$. Tại $\phi = \pi$ vế trái bằng $1{,}57$, còn quá nhỏ, nên điểm cuối nằm quá điểm thấp nhất. Chia đôi khoảng giữa $\pi$ và $2\pi$ vài chục lần, ta được $\phi = 3{,}508$, tức $201{,}0^\circ$. Khi đó $R = \qty{1.0}{m}/(1 - \cos\phi) = \qty{0.517}{m}$. Theo @eq:var-cycloid-time, thời gian là

$$ t = 3.508\times\sqrt{\frac{\qty{0.517}{m}}{\qty{9.81}{m/s^2}}} = \qty{0.806}{s} . $$

Điểm thấp nhất ở độ sâu $2R = \qty{1.034}{m}$, tại $x = \pi R = \qty{1.625}{m}$. Vậy máng lượn xuống thấp hơn điểm cuối \qty{3.4}{cm}. Hạt tới đó sau $\pi\sqrt{R/g} = \qty{0.721}{s}$ và leo \qty{3.4}{cm} cuối cùng trong \qty{0.084}{s}. Máng dài $4R(1 - \cos(\phi/2)) = \qty{2.45}{m}$.

*Kiểm tra.* Thời gian này ngắn hơn \qty{1.01}{s} trên máng thẳng và \qty{0.830}{s} trên parabol tốt nhất, đúng như phải thế. Ở điểm cuối hạt chuyển động với tốc độ $\sqrt{2g\times\qty{1.0}{m}} = \qty{4.43}{m/s}$, bằng trên máng thẳng, vì chỉ độ cao tụt xuống quyết định tốc độ. Đơn vị của $\sqrt{\unit{m}/(\unit{m/s^2})}$ là giây.
:::

Cung tròn của Galileo không thua xa. Cung tròn của @fig:var-predict mất \qty{0.830}{s}, còn máng rơi thẳng rồi chạy ngang mất \qty{0.903}{s} (@fig:var-times). Máng rơi thẳng dốc hơn đường cycloid suốt đoạn đi xuống, vậy mà vẫn thua. Dốc chỉ có lợi khi hạt còn chậm. Đường cycloid không phải máng dốc nhất tại mỗi điểm: nó là máng chia độ cao tụt xuống khéo nhất trên cả quãng đường.

::: figure fig:var-times {fig=f4-13-times width=1 interactive=var-race}
Bốn máng từ điểm xuất phát đến điểm cuối của bài toán mở đầu và thời gian hạt trượt trên mỗi máng. (a) Máng thẳng, \qty{1.010}{s}; máng rơi thẳng rồi chạy ngang, \qty{0.903}{s}; cung tròn, \qty{0.830}{s}; đường cycloid, \qty{0.806}{s}. (b) Quãng đường theo phương ngang mỗi hạt đã đi được theo thời gian. Trong \qty{0.3}{s} đầu, hạt trên máng thẳng dẫn trước. Đến lúc đó hạt trên đường cycloid đã xuống sâu hơn, nhanh hơn, và vượt lên. Hạt trên máng rơi thẳng không tiến được chút nào theo phương ngang cho tới \qty{0.45}{s}. Trong hình động, bạn hãy tự uốn một máng rồi cho nó đua với đường cycloid.
:::

## Đường đẳng thời

Cho hạt bắt đầu từ trạng thái nghỉ ở lưng chừng đường cycloid, tại góc $\phi_0$. Bây giờ tốc độ của hạt là $\sqrt{2g(y - y_0)} = \sqrt{2gR(\cos\phi_0 - \cos\phi)}$. Dùng $\cos\phi = 2\cos^2(\phi/2) - 1$, thời gian tới điểm thấp nhất là

$$ t = \int_{\phi_0}^{\pi} \frac{2R\sin(\phi/2)\,\mathrm{d}\phi}{2\sqrt{gR}\,\sqrt{\cos^2(\phi_0/2) - \cos^2(\phi/2)}} . $$

Đặt $u = \cos(\phi/2)$, khi đó $\mathrm{d}u = -\tfrac12\sin(\phi/2)\,\mathrm{d}\phi$, và gọi $u_0 = \cos(\phi_0/2)$:

$$ t = 2\sqrt{\frac{R}{g}}\int_0^{u_0} \frac{\mathrm{d}u}{\sqrt{u_0^2 - u^2}} = 2\sqrt{\frac{R}{g}}\times\frac{\pi}{2} = \pi\sqrt{\frac{R}{g}} . $$ {#eq:var-tautochrone}

Điểm xuất phát đã biến mất khỏi kết quả. Từ bất kì điểm nào trên đường cycloid, hạt cũng tới đáy sau cùng một thời gian. Vì thế đường cycloid còn là *đường đẳng thời*, đường cong của thời gian bằng nhau. Hạt thả từ cao hơn thì đi nhanh hơn trên quãng đường dài hơn, và hai điều ấy bù trừ nhau vừa khít. Huygens tìm ra điều này năm 1659, rất lâu trước bài toán của Bernoulli. Ông treo con lắc giữa hai má cong, khiến quả nặng dao động trên một đường cycloid. Nhờ vậy chu kì giữ nguyên dù biên độ lớn hay nhỏ [@huygens1986].

::: example ex:var-tautochrone (Cùng một thời gian từ mọi điểm xuất phát)
*Bài toán.* Trên đường cycloid của @ex:var-cycloid, tìm thời gian tới điểm thấp nhất của hạt thả từ điểm xuất phát, từ độ sâu \qty{0.52}{m} và từ độ sâu \qty{0.78}{m}.

*Lời giải.* Theo @eq:var-tautochrone, cả ba đều mất $\pi\sqrt{\qty{0.517}{m}/\qty{9.81}{m/s^2}} = \qty{0.721}{s}$. Độ sâu \qty{0.52}{m} ứng với $\phi_0 = \pi/2$, còn \qty{0.78}{m} ứng với $\phi_0 = 2\pi/3$. Máy tính cộng dồn $\mathrm{d}s/v$ dọc máng từ mỗi điểm xuất phát cho \qty{0.721}{s} cả ba lần.

*Kiểm tra.* Gần điểm thấp nhất, đường cycloid cong như đường tròn bán kính $4R = \qty{2.07}{m}$. Hạt trên đường tròn ấy dao động như con lắc có chiều dài bằng bán kính đó. Nó tới đáy sau một phần tư chu kì, $\tfrac14\times 2\pi\sqrt{4R/g} = \pi\sqrt{R/g}$, đúng bằng kết quả trên. Với đường cycloid, quy tắc này đúng cho mọi biên độ, không chỉ biên độ nhỏ.
:::

@fig:var-tautochrone vẽ ba hạt. Nếu đo dọc máng từ điểm thấp nhất, mỗi hạt chuyển động đúng như vật nặng gắn lò xo, và cả ba tới nơi cùng lúc.

::: figure fig:var-tautochrone {fig=f4-13-tautochrone width=1}
Đường đẳng thời. (a) Đường cycloid của @ex:var-cycloid với ba hạt thả cùng lúc từ điểm xuất phát và từ các độ sâu \qty{0.52}{m} và \qty{0.78}{m}, vẽ ở lúc thả (chấm rỗng). Các chấm đặc chỉ vị trí của chúng \qty{0.30}{s} sau đó. (b) Quãng đường $s$ dọc máng từ mỗi hạt tới điểm thấp nhất, theo thời gian. Cả ba đường đều là hàm cosin cùng chu kì, và cùng về không tại \qty{0.721}{s}.
:::

::: check chk:var-brachistochrone
1. Chứng tỏ rằng đường cycloid @eq:var-cycloid thỏa mãn @eq:var-brach-first. Dùng $y' = (\mathrm{d}y/\mathrm{d}\phi)/(\mathrm{d}x/\mathrm{d}\phi)$.
2. Một đường cycloid có $R = \qty{1.0}{m}$. Tìm thời gian hạt đi từ điểm xuất phát tới điểm thấp nhất, và điểm ấy cách điểm xuất phát bao xa theo phương ngang.
3. Ở điểm xuất phát, đường cycloid dốc đứng, dốc nhất mà một máng có thể có. Vì sao điều đó không khiến nó thua máng rơi thẳng của @fig:var-predict, vốn cũng dốc đứng lúc đầu?
:::
