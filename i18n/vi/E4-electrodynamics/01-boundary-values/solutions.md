---
title: Lời giải
source: content/E4-electrodynamics/01-boundary-values/solutions.md
source_hash: "1f82f192"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bnd-ready
1. Poisson: $\nabla^2V = -\rho/\varepsilon_0$; Laplace: $\nabla^2V = 0$. Một nghiệm của phương trình Laplace bằng giá trị trung bình của nó trên mọi mặt cầu quanh một điểm, nên không điểm nào có thể cao hơn tất cả các điểm xung quanh.
2. $\sigma = \varepsilon_0E = 8{,}854\times 10^{-12} \times 300\ \unit{C/m^2} = \qty{2.66}{nC/m^2}$. Điện trường vuông góc với mặt: nó hướng ra xa điện tích dương và hướng vào điện tích âm.
3. Ảnh $-q$ nằm ở độ sâu $h$ dưới tấm, trên cùng đường pháp tuyến. Điện tích bị hút về phía tấm với lực $q^2/(4\pi\varepsilon_0(2h)^2)$.
4. $V = \sum_\ell (A_\ell r^\ell + B_\ell r^{-\ell - 1})P_\ell(\cos\theta)$. Gần gốc toạ độ chỉ các số hạng $r^\ell$ là hữu hạn. Ở xa, các số hạng $r^{-\ell - 1}$ tắt dần; một số hạng $r^\ell$ chỉ được phép có ở đó khi có một trường đặt từ bên ngoài, như $-E_0r\cos\theta$.
5. Mỗi số hạng là một hàm sin theo phương dọc cạnh nóng, $\sin(n\pi x/a)$, nhân với một hàm $\sinh$ theo phương vuông góc với cạnh đó, bằng không ở cạnh xa.
:::

::: answer chk:bnd-uniqueness
1. Quay quả cầu quanh tâm của nó. Nghiệm sau khi quay có cùng điện tích trên cùng vật dẫn, nên theo @thm:bnd-second nó chính là nghiệm cũ. Một điện tích không đổi sau mọi phép quay thì phân bố đều.
2. Các thành khay trở thành một vật dẫn có thế chưa biết, nhận tổng dòng điện bằng không, tức là điều kiện 3. Nghiệm vẫn duy nhất, nhưng là một nghiệm khác: bây giờ dòng điện chạy dọc theo các thành.
3. Các phép quay giữ tâm cố định đưa bốn mặt của một tứ diện đều vào nhau. Bốn bài toán cộng lại cho $V_0$ ở mọi nơi, nên tâm ở thế $V_0/4$.
4. $q_\mathrm{M}$ tỉ lệ với $1/\Omega^2$, nên giảm còn $0{,}367/4 = 0{,}092$. Tần số thế kỉ tỉ lệ với $q_\mathrm{M}\Omega$, nên giảm một nửa, còn \qty{0.65}{MHz}. Độ sâu $q_\mathrm{M}eV_0/8$ giảm còn \qty{3.4}{eV}.
:::

::: answer chk:bnd-images
1. Góc $120°$ không có dạng $\pi/n$. Đặt $q$ ở góc $\theta_0$ bên trong góc từ $0$ đến $120°$. Ba lần lấy đối xứng, qua tấm ở $120°$, rồi qua tấm ở $0$, rồi lại qua tấm ở $120°$, đặt ảnh $-q$ tại $120° - \theta_0$. Điểm đó nằm trong góc, nơi không có điện tích nào.
2. Quả cầu mang $-qa/d$, nên một phần ba số đường sức từ $q$ kết thúc trên nó.
3. Khi đó tâm mang $Q + qa/d = \qty{1.40}{nC}$, đẩy với lực \qty{5.03}{\micro N}, ngược với lực hút \qty{2.04}{\micro N} của ảnh: quả cầu đẩy với lực \qty{2.99}{\micro N}. Với $Q = q$, lực đổi dấu tại $d = 1{,}618\,a = \qty{3.24}{cm}$, tỉ lệ vàng của @fig:bnd-sphere.
:::

::: answer chk:bnd-lines
1. Trên mặt phẳng nằm giữa hai dây, $x = 0$, nơi $r_- = r_+$.
2. $\operatorname{arccosh}50/\operatorname{arccosh}100 = 4{,}605/5{,}298 = 0{,}869$. Điện dung giảm 13 phần trăm, còn \qty{5.25}{pF/m}.
3. Ba điện áp lệch nhau một phần ba chu kì và có tổng bằng không ở mọi thời điểm. Điện trường của chúng ở mặt đất cộng lại như các biên độ phức và triệt tiêu một phần, nhiều nhất là dưới pha giữa, nơi gần cả ba pha.
:::

::: answer chk:bnd-slots
1. Số hạng $n = m = 1$, số hạng tắt chậm nhất khi đi xa mặt nóng.
2. Tốc độ tắt tỉ lệ với $1/w$, nên độ sâu cần thiết giảm một nửa.
3. Ống, với $a = \qty{2}{mm}$, giữ lại $e^{-2{,}405 \times 2} = 0{,}0081$. Khe giữ lại $e^{-\pi} = 0{,}043$. Ống che chắn tốt hơn $e^{4{,}81 - 3{,}14} = 5{,}3$ lần.
:::

## Hai định lí duy nhất

::: answer exr:bnd-two-faces
(a) $V_0/3$. (b) $V_0/3$. (c) $V_0/2$. (d) Bằng không trên toàn bộ mặt phẳng.
:::

::: solution exr:bnd-two-faces
Theo @ex:bnd-cube, riêng mỗi tấm ở thế $V_0$ cho tâm thế $V_0/6$, và thế của các bài toán riêng lẻ cộng lại được. Vậy hai tấm cho $V_0/3$ dù đó là hai tấm nào, còn ba tấm cho $V_0/2$. (d) Lấy đối xứng hình lập phương qua mặt phẳng nằm giữa tấm 1 và tấm 2, rồi đổi dấu mọi thế. Các giá trị trên biên vẫn như cũ, nên theo @thm:bnd-first thế cũng như cũ. Trên chính mặt phẳng đó phép đối xứng không làm gì cả, nên ở đó $V = -V$, tức là $V = 0$.
:::

::: answer exr:bnd-neumann-flux
(a) $\oint_S\partial V/\partial n\,\mathrm{d}A = -Q/\varepsilon_0$. (b) $W$ có gradient bằng không. (c) Dòng vào và dòng ra phải bằng nhau. Đồng hồ chỉ đo hiệu số, không bao giờ đo được thế của cả khay.
:::

::: solution exr:bnd-neumann-flux
(a) Theo định lí divergence, $\oint_S\partial V/\partial n\,\mathrm{d}A = \int_{\mathcal{V}}\nabla^2V\,\mathrm{d}V = -\int_{\mathcal{V}}\rho\,\mathrm{d}V/\varepsilon_0 = -Q/\varepsilon_0$. Đó là định luật Gauss: thông lượng của $\mathbf{E}$ đi ra bằng $Q/\varepsilon_0$. Dữ kiện nào vi phạm quy tắc này thì không có nghiệm.

(b) Hiệu $W$ của hai nghiệm thoả mãn phương trình Laplace với $\partial W/\partial n = 0$ trên toàn bộ $S$. Khi đó vế phải của @eq:bnd-energy-identity bằng không, nên $\nabla W = 0$ và $W$ là một hằng số. Vì không có giá trị nào của $V$ được cho ở đâu cả, không có gì xác định hằng số đó.

(c) Trong nước $\nabla\cdot\mathbf{J} = 0$, nên dòng điện đi vào một lá nhôm phải bằng dòng điện đi ra khỏi lá kia. Khi đó điện trường trong nước được xác định. Có thể cộng thêm một hằng số bất kì vào thế, nên đồng hồ, vốn đo hiệu thế giữa hai điểm, cho đúng mọi số chỉ như trước. Nó không thể cho biết thế của khay so với đất.
:::

::: answer exr:bnd-ring-balance
(a) $-Q/(4\pi\varepsilon_0R^3)$. (b) $+Q/(8\pi\varepsilon_0R^3)$. (c) Bền trong mặt phẳng của vòng, không bền dọc theo trục; ngược lại khi hai điện tích trái dấu. (d) \qty{3.0}{Hz}; cú đẩy lớn lên $e$ lần sau \qty{37}{ms}.
:::

::: solution exr:bnd-ring-balance
(a) $V = (Q/4\pi\varepsilon_0)(R^2 + z^2)^{-1/2}$, và $\mathrm{d}^2V/\mathrm{d}z^2 = (Q/4\pi\varepsilon_0)(2z^2 - R^2)(R^2 + z^2)^{-5/2}$. Tại $z = 0$, giá trị này bằng $-Q/(4\pi\varepsilon_0R^3)$.

(b) Nhìn từ mọi hướng trong mặt phẳng của nó, vòng đều như nhau, nên $\partial^2V/\partial x^2 = \partial^2V/\partial y^2$. Ba đạo hàm bậc hai có tổng bằng không, nên mỗi đạo hàm trong hai đạo hàm này bằng $+Q/(8\pi\varepsilon_0R^3)$.

(c) Năng lượng $U = qV$ có độ cong bằng $q$ nhân với các số này. Với $qQ > 0$, $U$ cong lên trong mặt phẳng của vòng và cong xuống dọc theo trục: điện tích bị giữ trong mặt phẳng và trượt ra dọc theo trục. Với $qQ < 0$ mọi dấu đều đảo ngược, và điện tích bị giữ trên trục nhưng rơi về phía vòng trong mặt phẳng của vòng. Trong cả hai trường hợp, không phải cả ba phương đều bền, đúng như định lí Earnshaw.

(d) $Q/(4\pi\varepsilon_0R^3) = 8{,}99\times 10^9 \times 10^{-8}/(0{,}05)^3\ \unit{V/m^2} = \qty{7.19e5}{V/m^2}$. Trong mặt phẳng, hằng số lò xo bằng $q$ nhân với một nửa giá trị này, \qty{3.60e-4}{N/m}, và $\omega = \sqrt{3{,}60\times 10^{-4}/10^{-6}}\ \unit{s^{-1}} = \qty{19.0}{s^{-1}}$, nên $f = \qty{3.0}{Hz}$. Dọc theo trục, phương trình là $m\ddot z = +q \times \qty{7.19e5}{V/m^2} \times z$, có nghiệm lớn lên theo $e^{t/\tau}$ với $1/\tau = \sqrt{7{,}19\times 10^{-4}/10^{-6}}\ \unit{s^{-1}} = \qty{26.8}{s^{-1}}$, nên $\tau = \qty{37}{ms}$.
:::

::: answer exr:bnd-paul-masses
(a) \qty{16.1}{u}. (b) $q_\mathrm{M} = 0{,}0857$, \qty{0.303}{MHz}, \qty{3.2}{eV}. (c) \qty{2.70}{GHz}. (d) Điện áp nuôi đặt ra một khối lượng nhỏ nhất còn ở lại được.
:::

::: solution exr:bnd-paul-masses
(a) Trong @eq:bnd-secular, $q_\mathrm{M} = 2eV_0/(mr_0^2\Omega^2)$ chỉ chứa $m$ ở mẫu số. Ion của @ex:bnd-paul có $m = \qty{39.96}{u}$ và $q_\mathrm{M} = 0{,}3667$. Ion nhẹ nhất còn ở lại có $q_\mathrm{M} = 0{,}908$, nên $m = 39{,}96 \times 0{,}3667/0{,}908\ \unit{u} = \qty{16.1}{u}$. Một ion oxy, \qty{16.0}{u}, bị mất, dù chỉ thiếu rất ít.

(b) $q_\mathrm{M} = 0{,}3667 \times 39{,}96/170{,}94 = 0{,}0857$. Tần số thế kỉ là $0{,}0857 \times \qty{10.0}{MHz}/(2\sqrt2) = \qty{0.303}{MHz}$, và độ sâu là $q_\mathrm{M}eV_0/8 = \qty{3.2}{eV}$. Ion nặng bị giữ yếu hơn.

(c) Khối lượng electron chỉ bằng $1/72\,900$ khối lượng ion, vì $\qty{6.64e-26}{kg}/\qty{9.11e-31}{kg} = 72\,900$. Để giữ nguyên $q_\mathrm{M}$, tần số nuôi phải tăng theo căn bậc hai của số này, 270 lần, lên \qty{2.70}{GHz}, một nguồn nuôi vi sóng.

(d) Các ion có $m < 2eV_0/(0{,}908\,r_0^2\Omega^2)$ bị văng ra, còn các ion nặng hơn ở lại. Hạ $\Omega$ thì khối lượng đó tăng lên, nên các ion lần lượt rời bẫy theo từng khối lượng, ion nhẹ nhất đi trước. Một máy dò bên ngoài bẫy đếm chúng khi $\Omega$ được quét sẽ cho một phổ khối lượng. Các bẫy dùng làm khối phổ kế hoạt động theo cách này, phần lớn quét $V_0$ và giữ $\Omega$ cố định.
:::

## Ảnh điện

::: answer exr:bnd-corner-sixty
(c) $0{,}673\,q^2/(4\pi\varepsilon_0r^2)$. (d) Bằng $0{,}673$ lực hút của một tấm; \qty{60}{\micro N}.
:::

::: solution exr:bnd-corner-sixty
(a) Đo góc từ một tấm, sao cho $q$ ở $30°$. Các ảnh là $-q$ ở $-30°$, $-q$ ở $90°$, $+q$ ở $150°$, $-q$ ở $210°$ và $+q$ ở $270°$, tất cả đều cách cạnh góc một khoảng $r$.

(b) Hai điểm trên đường tròn bán kính $r$, lệch nhau góc $\phi$, cách nhau $2r\sin(\phi/2)$. Đường nối $q$ với điểm kia hợp với bán kính qua $q$ một góc $90° - \phi/2$. Vậy thành phần của lực dọc theo bán kính bằng $\sin(\phi/2)$ lần toàn bộ lực. Điều đó cho $q^2\sin(\phi/2)/(4\pi\varepsilon_0\,4r^2\sin^2(\phi/2))$, đúng dạng đã nêu, hướng về cạnh góc với $-q$ và ra xa với $+q$. Các ảnh nằm theo cặp ở $\pm\phi$ so với $q$, cùng dấu, nên các thành phần vuông góc với bán kính triệt tiêu nhau. Ảnh ở $210°$ không có cặp, và nó nằm trên bán kính.

(c) Hai ảnh $-q$ ở $\phi = 60°$ cho $2/\sin 30° = 4$, ảnh $-q$ ở $180°$ cho $1$, và hai ảnh $+q$ ở $120°$ cho $-2/\sin 60° = -2{,}309$. Tổng cộng là $(4 + 1 - 2{,}309)/4 = 0{,}673$, theo đơn vị $q^2/(4\pi\varepsilon_0r^2)$.

(d) Điện tích cách mỗi tấm $r\sin 30° = r/2$. Một tấm sẽ hút với lực $q^2/(4\pi\varepsilon_0(2 \cdot r/2)^2) = q^2/(4\pi\varepsilon_0r^2)$, nên góc hút bằng $0{,}673$ lực đó, cũng như góc vuông hút yếu hơn hai tấm. Với \qty{1}{nC} ở \qty{1}{cm}, $F = 0{,}673 \times 8{,}99\times 10^9 \times 10^{-18}/10^{-4}\ \unit{N} = \qty{60}{\micro N}$.
:::

::: answer exr:bnd-sphere-work
(a) $W = -q^2a/(8\pi\varepsilon_0(d^2 - a^2))$. (c) \qty{-42.8}{nJ}.
:::

::: solution exr:bnd-sphere-work
(a) Lực hút về phía quả cầu, nên người đưa điện tích phải giữ nó lại và thực hiện công $W = \int_\infty^d(-F_\mathrm{pull})\,\mathrm{d}s$. Với @eq:bnd-sphere-force, $W = -\frac{q^2a}{4\pi\varepsilon_0}\int_d^\infty\frac{s\,\mathrm{d}s}{(s^2 - a^2)^2} = -\frac{q^2a}{8\pi\varepsilon_0(d^2 - a^2)}$.

(b) Ảnh $-qa/d$ tại $a^2/d$ cho tại $q$ thế $V_\mathrm{i} = -qa/(4\pi\varepsilon_0d(d - a^2/d)) = -qa/(4\pi\varepsilon_0(d^2 - a^2))$, nên $W = \tfrac12qV_\mathrm{i}$. Ảnh không phải là một điện tích cố định. Nó lớn lên và di chuyển khi $q$ tiến vào, và lực ở mỗi bước là lực của ảnh ở bước đó. Công của nó bằng một nửa công mà một điện tích cố định có độ lớn cuối cùng sẽ cho. Nói cách khác, năng lượng chỉ nằm trong trường bên ngoài quả cầu, tức là một nửa không gian của điện tích và ảnh của nó.

(c) $V_\mathrm{i} = 8{,}99\times 10^9 \times (-0{,}40\times 10^{-9})/0{,}042\ \unit{V} = \qty{-85.6}{V}$, và $W = \tfrac12 \times \qty{1.0e-9}{C} \times (\qty{-85.6}{V}) = \qty{-42.8}{nJ}$. Công này âm: điện trường thực hiện công lên điện tích khi nó tiến vào.
:::

::: answer exr:bnd-inside-sphere
(b) $-q$. (c) \qty{0.80}{\micro N}, hướng về phía thành gần. (d) Chỉ tại tâm, và cân bằng ở đó không bền.
:::

::: solution exr:bnd-inside-sphere
(a) Phép suy ra @der:bnd-sphere-image chỉ dùng hai khoảng cách từ một điểm trên mặt cầu. Với $d < a$ và $b = a^2/d > a$, phép tính vẫn như cũ, và $r_2/r_1 = a/d$ vẫn đúng. Ảnh nằm ngoài miền bên trong quả cầu, đúng như một ảnh phải thế.

(b) Mọi đường sức từ $q$ đều kết thúc trên mặt trong, nên theo định luật Gauss mặt đó mang điện tích $-q$. Ảnh $-qa/d = -2q$ lớn hơn. Nó không phải là điện tích trên mặt, chỉ là một cách viết điện trường bên trong. Bên ngoài quả cầu thế bằng không, chứ không phải là trường của $q$ và ảnh của nó.

(c) Ảnh $-\qty{2.0}{nC}$ cách tâm \qty{20}{cm}, cách $q$ \qty{15}{cm}. $F = 8{,}99\times 10^9 \times 10^{-9} \times 2\times 10^{-9}/(0{,}15)^2\ \unit{N} = \qty{0.80}{\micro N}$, hướng ra xa tâm, về phía thành gần.

(d) Do đối xứng, lực chỉ bằng không tại tâm. Một bước nhỏ lệch khỏi tâm cho một lực hướng ra ngoài, về phía thành gần, nên cân bằng không bền, đúng như định lí Earnshaw.
:::

## Điện tích dây và hình trụ

::: answer exr:bnd-apollonius
(c) Các điện tích dây cách điểm giữa \qty{1.73}{mm}, tức là lệch \qty{0.27}{mm} khỏi mỗi trục về phía dây kia.
:::

::: solution exr:bnd-apollonius
(a) $(x + c)^2 + y^2 = k^2[(x - c)^2 + y^2]$ cho $(k^2 - 1)(x^2 + y^2) - 2c(k^2 + 1)x + (k^2 - 1)c^2 = 0$. Chia cho $k^2 - 1$: $(x - h)^2 + y^2 = h^2 - c^2$ với $h = c(k^2 + 1)/(k^2 - 1)$. Bán kính là $a = \sqrt{h^2 - c^2}$, và $h^2 - c^2 = c^2[(k^2 + 1)^2 - (k^2 - 1)^2]/(k^2 - 1)^2 = 4c^2k^2/(k^2 - 1)^2$, nên $a = 2ck/(k^2 - 1)$.

(b) $(h - c)(h + c) = h^2 - c^2 = a^2$.

(c) Ở đây $h = \qty{2.0}{mm}$ và $a = \qty{1.0}{mm}$, nên $c = \sqrt{4 - 1}\ \unit{mm} = \qty{1.73}{mm}$.
:::

::: answer exr:bnd-twin-spark
(b) \qty{110.8}{V/m} cho mỗi vôn, cao hơn ước lượng \qty{108.6}{V/m} 2 phần trăm. (c) $E_\mathrm{c} = \qty{5.9}{MV/m}$ và khoảng \qty{53}{kV}, gấp đôi \qty{27}{kV} mà \qty{3}{MV/m} cho. Hiện tượng bắt đầu là một vầng sáng quanh mỗi dây, tức là phóng điện vầng quang, chứ không phải tia lửa điện vượt qua khe. (d) \qty{2164}{V/m} cho mỗi vôn. Với \qty{3}{MV/m}, tia lửa xuất hiện ở \qty{1.4}{kV}, một ước lượng thấp; với \qty{5}{MV/m}, nó xuất hiện ở gần \qty{2.3}{kV}. Ước lượng dây mảnh cho \qty{546}{V/m}, chỉ bằng một phần tư giá trị đúng.
:::

::: hint exr:bnd-twin-spark
Tại điểm gần, hai điện tích dây đẩy điện trường theo cùng một hướng; tại điểm xa, chúng tác dụng ngược nhau.
:::

::: solution exr:bnd-twin-spark
(a) Dây bên phải có trục tại $x = h$, và các điện tích dây nằm tại $\pm c$ với $c = \sqrt{h^2 - a^2}$. Điểm gần $x = h - a$ cách $+\lambda$ một khoảng $c - h + a$ và cách $-\lambda$ một khoảng $h - a + c$; cả hai điện trường đều hướng về phía $-\lambda$, nên
$$ E_\mathrm{near} = \frac{\lambda}{2\pi\varepsilon_0}\left(\frac{1}{c - h + a} + \frac{1}{c + h - a}\right) , \qquad E_\mathrm{far} = \frac{\lambda}{2\pi\varepsilon_0}\left(\frac{1}{h + a - c} - \frac{1}{h + a + c}\right) , $$
với $U = (\lambda/\pi\varepsilon_0)\operatorname{arccosh}(h/a)$.

(b) Với $h = \qty{50}{mm}$, $c = \qty{49.990}{mm}$, các khoảng cách là \qty{0.990}{mm} và \qty{98.99}{mm}, và $E_\mathrm{near}/U = (1010{,}1 + 10{,}1)\ \unit{m^{-1}}/(2 \times 4{,}605) = \qty{110.8}{m^{-1}}$. Điểm xa có \qty{106.4}{m^{-1}}. Ước lượng dây mảnh là $1/(2 \times \qty{1}{mm} \times \ln 100) = \qty{108.6}{m^{-1}}$, thấp hơn 2 phần trăm tại điểm gần.

(c) Với \qty{3}{MV/m}, $U = \qty{3e6}{V/m}/\qty{110.8}{m^{-1}} = \qty{27}{kV}$. Nhưng điện trường giảm còn một nửa trong vòng một milimét tính từ dây, mà sự đánh thủng cần một trường mạnh trên một quãng dài hơn. Quy tắc Peek cho $E_\mathrm{c} = \qty{3}{MV/m} \times (1 + 0{,}301\sqrt{10}) = \qty{5.9}{MV/m}$ với $a = \qty{1}{mm}$. Vậy các dây chịu được khoảng gấp đôi, gần \qty{53}{kV}. Ngay cả khi đó, không khí cũng chỉ bị đánh thủng trong một lớp mỏng quanh mỗi dây, và lớp đó phát sáng: đó là phóng điện vầng quang. Ở giữa khe, điện trường bằng $U/(c\operatorname{arccosh}(h/a)) = \qty{0.23}{MV/m}$, quá yếu để có tia lửa điện vượt qua \qty{10}{cm}.

(d) Với $h = \qty{1.25}{mm}$, $c = \qty{0.75}{mm}$. Điểm gần cách $+\lambda$ \qty{0.5}{mm} và cách $-\lambda$ \qty{1.0}{mm}, nên $E_\mathrm{near}/U = (2000 + 1000)\ \unit{m^{-1}}/(2 \times 0{,}693) = \qty{2164}{m^{-1}}$. Với \qty{3}{MV/m}, tia lửa xuất hiện ở \qty{1.4}{kV}, một ước lượng thấp. Qua một khe \qty{0.5}{mm}, không khí cần trường gần \qty{5}{MV/m}, nên tia lửa xuất hiện ở gần \qty{2.3}{kV}. Điện trường mạnh trên suốt khe, nên sự đánh thủng là một tia lửa điện từ dây này sang dây kia, chứ không phải phóng điện vầng quang. Ước lượng dây mảnh cho $1/(2 \times \qty{1}{mm} \times \ln 2{,}5) = \qty{546}{m^{-1}}$. Nó coi điện tích phân bố đều. @fig:bnd-exr-spark cho thấy điện tích dồn về hai mặt quay vào nhau, nơi điện trường gấp ba lần giá trị trung bình và gấp chín lần điện trường ở mặt phía xa.
:::

::: answer exr:bnd-ground-conductor
(a) $\tau \approx \qty{90}{ns}$ với đất khô, bằng $4\times 10^{-6}$ chu kì. (b) \qty{7.2e-8}{C/m^2} và \qty{2.3e-5}{A/m^2}. (c) Khoảng \qty{0.05}{V/m}, chỉ bằng vài phần triệu điện trường trong không khí.
:::

::: solution exr:bnd-ground-conductor
(a) $\partial\rho/\partial t = -\nabla\cdot\mathbf{J} = -\sigma_\mathrm{s}\nabla\cdot\mathbf{E} = -(\sigma_\mathrm{s}/\varepsilon)\rho$, nên $\rho$ tắt dần theo $e^{-t/\tau}$ với $\tau = \varepsilon/\sigma_\mathrm{s}$. Với đất khô, $\tau = 10 \times 8{,}85\times 10^{-12}/10^{-3}\ \unit{s} = \qty{89}{ns}$, và với đất ẩm là \qty{8.9}{ns}. Chu kì bằng \qty{20}{ms}, dài hơn trên $10^5$ lần, nên điện tích trong đất bám theo điện trường ở mọi thời điểm.

(b) $\sigma = \varepsilon_0E = 8{,}85\times 10^{-12} \times 8100\ \unit{C/m^2} = \qty{7.2e-8}{C/m^2}$. Nó dao động với $\omega = \qty{314}{s^{-1}}$, nên dòng điện đi vào mỗi mét vuông là $\omega\sigma = \qty{2.3e-5}{A/m^2}$.

(c) Một dải rộng \qty{20}{m} nhận vào $\qty{2.3e-5}{A/m^2} \times \qty{20}{m} = \qty{4.5e-4}{A}$ cho mỗi mét dọc theo đường dây. Qua một tiết diện sâu \qty{10}{m}, đó là \qty{4.5e-5}{A/m^2}, và trong đất khô điện trường đẩy dòng đó là $J/\sigma_\mathrm{s} = \qty{0.045}{V/m}$. Giá trị này bằng $6\times 10^{-6}$ của \qty{8.1}{kV/m} trong không khí, và với đất ẩm chỉ bằng một phần mười giá trị đó. Với độ chính xác này, mặt đất là một mặt đẳng thế, và đó chính là ý nghĩa của một mặt phẳng nối đất.
:::

::: answer exr:bnd-person-under-line
(b) \qty{27}{nC}. (c) \qty{8.5}{\micro A}. (d) \qty{46}{\micro A}.
:::

::: hint exr:bnd-person-under-line
Thanh được nối đất, nên ở mỗi độ cao, điện tích của chính nó và điện tích của ảnh phải triệt tiêu thế $E_0z$.
:::

::: solution exr:bnd-person-under-line
(a) Cơ thể nối với đất qua bàn chân, nên mặt ngoài cơ thể có thế bằng thế của đất. Riêng điện trường \qty{1}{kV/m} sẽ đặt đầu cao hơn chân \qty{1.75}{kV}. Điện tích trên cơ thể phải triệt tiêu $E_0z$ ở mỗi độ cao, ở đầu nhiều hơn ở chân, nên $\lambda$ tăng theo $z$. Mặt đất cũng là một vật dẫn, và điện tích trên cơ thể hút một điện tích trái dấu vào đất. Điện trường của nó là điện trường của ảnh, theo @eq:cap-image.

(b) Đặt $\lambda\ln(2h/b)/(2\pi\varepsilon_0) = E_0z$ ta được $\lambda(z)$ như đã nêu. Với $\ln(2h/b) = \ln 23{,}3 = 3{,}15$, tổng điện tích là $\int_0^h\lambda\,\mathrm{d}z = \pi\varepsilon_0E_0h^2/\ln(2h/b) = \pi \times 8{,}85\times 10^{-12} \times 1000 \times 1{,}75^2/3{,}15\ \unit{C} = \qty{27}{nC}$.

(c) $I = \omega Q = 314 \times \qty{2.7e-8}{C}/\unit{s} = \qty{8.5}{\micro A}$, cỡ mười micrôampe cho mỗi kilôvôn trên mét.

(d) Dòng điện tăng theo $E_0$: \qty{46}{\micro A} ở \qty{5.47}{kV/m}. Phần yếu nhất là số hạng logarit. Một thanh thật có nhiều điện tích ở đỉnh hơn công thức cho, vì không có gì phía trên đầu thanh chia sẻ phần việc. Cơ thể còn có tay, đầu và giày. Ước lượng này đúng trong khoảng một thừa số hai, đủ để nói rằng dòng điện cỡ vài chục micrôampe chứ không phải miliampe.
:::

## Trường trong hộp, khe và ống

::: answer exr:bnd-box-coefficients
(c) $0{,}1738\,V_0$. (d) Các số hạng đến $n, m = 5$, tất cả chín số hạng.
:::

::: solution exr:bnd-box-coefficients
(a) Trên $0 < x < a$, $\int_0^a\sin(n\pi x/a)\,\mathrm{d}x = 2a/(n\pi)$ với $n$ lẻ và bằng không với $n$ chẵn. Hệ số sin của 1 là $(2/a)(2a/n\pi) = 4/(n\pi)$. Theo hai phương, các hệ số nhân với nhau, cho $16/(\pi^2nm)$.

(b) Mỗi số hạng có dạng $XYZ$ với $X'' = -(n\pi/a)^2X$, $Y'' = -(m\pi/b)^2Y$ và $Z'' = \gamma_{nm}^2Z$, nên $\nabla^2(XYZ) = 0$. Các hàm sin bằng không trên bốn mặt bên, và $\sinh 0 = 0$ trên mặt đáy. Trên mặt trên, tỉ số các hàm $\sinh$ bằng 1, và (a) cho $V_0$.

(c) Tại tâm hình lập phương, $\sin(\pi/2) = 1$ và $\gamma_{11}c = \sqrt2\,\pi$. Số hạng đầu là $(16/\pi^2)\sinh(\pi/\sqrt2)/\sinh(\sqrt2\,\pi) = 1{,}6211 \times 4{,}5564/42{,}508 = 0{,}1738$.

(d) Các tổng với $n, m$ đến 1, 3 và 5 sai khác $1/6$ lần lượt $7{,}1\times 10^{-3}$, $-1{,}9\times 10^{-4}$ và $5{,}9\times 10^{-6}$. Tại tâm, mỗi số hạng mang thừa số $e^{-\gamma_{nm}c/2}$, và các số hạng bậc cao tắt nhanh. Gần mặt nóng, thừa số đó tiến tới 1, và tổng phải dựng nên bước nhảy từ $V_0$ xuống không ở các cạnh của mặt, việc này cần nhiều số hạng.
:::

::: answer exr:bnd-slot-closed
(c) $A_n = 4V_0/(n\pi)$, $n$ lẻ. (d) $0{,}05499\,V_0$ và $0{,}05502\,V_0$, sai khác trong vòng 0,06 phần trăm.
:::

::: solution exr:bnd-slot-closed
(a) Đặt $t = e^{-\pi(z - \mathrm{i}x)/w}$. Khi đó $\operatorname{artanh}t = \tfrac12\mathrm{Log}[(1 + t)/(1 - t)]$, và phần ảo của nó là $\tfrac12\arg[(1 + t)(1 - \bar t)] = \tfrac12\arctan[2\,\mathrm{Im}\,t/(1 - \lvert t\rvert^2)]$. Với $\mathrm{Im}\,t = e^{-\pi z/w}\sin(\pi x/w)$ và $\lvert t\rvert^2 = e^{-2\pi z/w}$, phân số bằng $\sin(\pi x/w)/\sinh(\pi z/w)$. Vậy $V$ là phần ảo đã nêu. Nó là một hàm giải tích của $z - \mathrm{i}x$, nên $V$ thoả mãn phương trình Laplace (@sec:anf-potentials).

(b) Trên các thành, $\sin(\pi x/w) = 0$, nên $V = 0$. Khi $z \to 0$ bên trong khe, phân số tăng không giới hạn, arctan tiến tới $\pi/2$, và $V \to V_0$.

(c) $\operatorname{artanh}t = t + t^3/3 + t^5/5 + \cdots$, và phần ảo của $t^n$ là $e^{-n\pi z/w}\sin(n\pi x/w)$. Vậy $V = \sum_{n\ \text{lẻ}}(4V_0/n\pi)\sin(n\pi x/w)\,e^{-n\pi z/w}$.

(d) Tại $x = w/2$ và $z = w$, $V = (2V_0/\pi)\arctan(1/\sinh\pi) = 0{,}05499\,V_0$. Số hạng đầu là $(4V_0/\pi)e^{-\pi} = 0{,}05502\,V_0$. Số hạng tiếp theo, $-(4V_0/3\pi)e^{-3\pi}$, bằng $3\times 10^{-5}V_0$ và bù đúng phần chênh lệch.
:::

::: answer exr:bnd-oven-door
(a) \qty{1226}{m^{-1}}, thấp hơn tốc độ tắt ở tần số không 0,09 phần trăm. (b) 0,29 và 0,025. (c) \qty{17.1}{mm}, \qty{17.6}{GHz}. (d) Đường kính khoảng \qty{7}{cm}.
:::

::: solution exr:bnd-oven-door
(a) Bước sóng là $c/f = \qty{12.24}{cm}$, nên $k = \qty{51.3}{m^{-1}}$. Với $a = \qty{1.5}{mm}$, $j'_{11}/a = \qty{1227}{m^{-1}}$, và $\sqrt{1227^2 - 51{,}3^2}\ \unit{m^{-1}} = \qty{1226}{m^{-1}}$. Sóng làm tốc độ tắt thay đổi 0,09 phần trăm: các lỗ hoạt động như ở tần số không.

(b) $e^{-1{,}226} = 0{,}29$ sau \qty{1}{mm} và $e^{-3{,}68} = 0{,}025$ sau \qty{3}{mm}. Tấm kim loại mỏng, nên cửa che chắn được là nhờ các lỗ nhỏ. Điện trường lọt qua mỗi lỗ tắt đi trong vài lần bề rộng lỗ ở phía ngoài, như trường của một lưỡng cực nhỏ.

(c) Tốc độ tắt trở thành số ảo khi $k > j'_{11}/a$, tức là khi $\lambda < 2\pi a/j'_{11} = 2\pi \times \qty{5}{mm}/1{,}841 = \qty{17.1}{mm}$. Ống che chắn ở mọi tần số dưới $c/\qty{17.1}{mm} = \qty{17.6}{GHz}$.

(d) Sóng của lò truyền qua được khi $2\pi a/j'_{11} > \qty{12.24}{cm}$, tức là khi $2a > 1{,}841 \times \qty{12.24}{cm}/\pi = \qty{7.2}{cm}$. Khi lỗ nhỏ hơn thế nhiều thì sóng tắt nhanh. Một lỗ cỡ vài xentimét vẫn để lọt phần lớn điện trường qua một cửa mỏng, vì vậy các lỗ được giữ ở cỡ milimét.
:::
