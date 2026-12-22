---
title: Dùng tính đối xứng
source: content/E1-electricity-and-magnetism/03-gauss-law/03-gau-symmetry.md
source_hash: "7f719779"
translator: agent:e1ch03
reviewed_by: ""
---

Định luật Gauss đúng cho mọi mặt kín và mọi phân bố điện tích. Nhưng nó chỉ cho một con số, là thông lượng, trong khi điện trường có một độ lớn và một hướng tại mọi điểm. Nói chung, một con số không thể xác định cả một điện trường. Nó làm được điều đó khi điện tích có đủ tính đối xứng. Khi đó tính đối xứng cho ta biết hướng của điện trường và các mặt trên đó độ lớn của nó không đổi, còn định luật Gauss cho độ lớn. Mục này trả lời câu hỏi của chương theo cách đó.

## Tính đối xứng cho ta biết gì

Lấy một quả cầu có điện tích phân bố bên trong, sao cho nhìn từ tâm mọi hướng đều như nhau. Điện tích trên một đơn vị thể tích có thể thay đổi theo khoảng cách đến tâm, nhưng không thay đổi theo hướng. Ta nói điện tích có [đối xứng cầu]{.idx key="đối xứng!cầu"}. Điện trường tại một điểm $P$ ở bên ngoài có thể trông như thế nào? @fig:gau-symmetry (a) đưa ra lập luận. Giả sử điện trường tại $P$ có một thành phần vuông góc với đường thẳng nối tâm $O$ với $P$. Quay toàn bộ hình nửa vòng quanh đường thẳng $OP$. Điện tích trông vẫn như trước, nên điện trường cũng phải như trước. Nhưng phép quay đã đưa thành phần vuông góc với $OP$ sang phía bên kia. Vậy thành phần đó bằng không, và điện trường tại $P$ hướng dọc theo $OP$, thẳng ra xa tâm hoặc thẳng về phía tâm. Phép quay quanh tâm cũng giữ nguyên điện tích, nên độ lớn của điện trường chỉ có thể phụ thuộc vào khoảng cách $r = OP$.

::: figure fig:gau-symmetry {fig=e1-03-symmetry width=1}
Hai lập luận đối xứng. (a) Một quả cầu tích điện. Một điện trường tại $P$ có thành phần vuông góc với bán kính (màu xám, nét đứt) sẽ đổi chiều sau nửa vòng quay quanh đường thẳng $OP$, mà phép quay này không làm thay đổi điện tích. Vậy điện trường nằm dọc theo $OP$ (màu nhấn). (b) Một đường thẳng dài tích điện. Một điện trường tại $P$ có thành phần dọc theo đường thẳng sẽ đổi thành phần đó qua phép đối xứng gương qua mặt phẳng đi qua $P$ và vuông góc với đường thẳng, mà phép đối xứng này không làm thay đổi điện tích. Vậy điện trường hướng thẳng ra xa đường thẳng.
:::

Một đường thẳng dài tích điện, với cùng điện tích $\lambda$ trên mỗi mét, có hai tính đối xứng khác, @fig:gau-symmetry (b). Phép đối xứng gương qua một mặt phẳng vuông góc với đường thẳng giữ nguyên điện tích, nên điện trường không có thành phần dọc theo đường thẳng. Phép đối xứng gương qua mặt phẳng chứa đường thẳng và $P$ giữ nguyên điện tích, nên điện trường không có thành phần vòng quanh đường thẳng. Phép quay quanh đường thẳng giữ nguyên điện tích, nên độ lớn của điện trường chỉ phụ thuộc vào khoảng cách $r$ đến đường thẳng. Một mặt phẳng rộng có cùng điện tích trên mỗi mét vuông có các tính đối xứng của mặt phẳng. Điện trường của nó hướng thẳng ra xa mặt phẳng, với độ lớn chỉ có thể phụ thuộc vào khoảng cách đến mặt phẳng.

Mỗi tính đối xứng này ứng với một mặt. Một **mặt Gauss** là một mặt kín mà ta chọn để áp dụng định luật Gauss. Nó không phải là một vật thật; nó là một mặt tưởng tượng, và nó có thể đi qua vật chất hoặc khoảng không. Ta chọn nó sao cho trên mỗi phần của nó, điện trường hoặc dọc theo pháp tuyến với độ lớn không đổi, hoặc nằm dọc theo mặt. Khi đó tích phân thông lượng chỉ còn là một phép nhân. @fig:gau-gauss-surfaces cho thấy ba mặt đó.

::: figure fig:gau-gauss-surfaces {fig=e1-03-gauss-surfaces width=1}
Ba mặt Gauss. (a) Với đối xứng cầu, một mặt cầu: điện trường dọc theo pháp tuyến và có cùng độ lớn ở mọi chỗ trên mặt. (b) Với một đường thẳng dài, một hình trụ bán kính $r$ và chiều dài $L$: điện trường dọc theo pháp tuyến trên mặt bên, và nằm dọc theo hai mặt đáy, nên hai mặt đáy không có thông lượng. (c) Với một mặt phẳng rộng, một hình trụ ngắn cắt ngang qua nó, gọi là hộp dẹt: điện trường dọc theo pháp tuyến trên hai mặt đáy, và nằm dọc theo mặt bên.
:::

## Vỏ cầu và quả cầu đặc

::: derivation der:gau-shell (Điện trường của một vỏ cầu tích điện)
Một [vỏ cầu]{.idx} mỏng bán kính $R$ mang điện tích $Q$, phân bố đều. Theo tính đối xứng, điện trường hướng theo bán kính, $\mathbf{E} = E(r)\,\hat{\mathbf{r}}$. Lấy mặt Gauss là một mặt cầu bán kính $r$ cùng tâm. Trên mặt đó $\mathbf{E}\cdot\hat{\mathbf{n}} = E(r)$ không đổi, nên thông lượng là $E(r)\,4\pi r^2$. Bên ngoài vỏ, $r > R$, mặt cầu bao toàn bộ $Q$:
$$ E(r)\,4\pi r^2 = \frac{Q}{\varepsilon_0} , \qquad E(r) = \frac{Q}{4\pi\varepsilon_0 r^2} . $$
Bên trong, $r < R$, mặt cầu không bao điện tích nào, nên $E(r)\,4\pi r^2 = 0$ và $E(r) = 0$.
:::

::: lean der:gau-shell
Lean kiểm tra, với $\varepsilon_0 \ne 0$, bước từ định luật Gauss tới điện trường trong phép suy ra này và trong hai phép suy ra khác. Với vỏ cầu và $r \ne 0$, từ $E(r)\,4\pi r^2 = Q/\varepsilon_0$ nó chỉ ra $E(r) = Q/(4\pi\varepsilon_0r^2)$, và từ $E(r)\,4\pi r^2 = 0$ nó chỉ ra $E(r) = 0$. Trong @der:gau-line, với $r \ne 0$ và $L \ne 0$, từ $E\,2\pi rL = \lambda L/\varepsilon_0$ nó chỉ ra @eq:gau-line. Trong @der:gau-plane, với $A \ne 0$, từ $2EA = \sigma A/\varepsilon_0$ nó chỉ ra @eq:gau-plane. Thông lượng qua các mặt Gauss đến từ tính đối xứng, và chúng là giả thiết trong Lean.
:::

Đây là câu trả lời cho câu hỏi của chương. Bên ngoài, vỏ cầu có điện trường của một điện tích điểm $Q$ đặt tại tâm, vì thông lượng qua một mặt cầu được xác định bởi điện tích bên trong, và tính đối xứng trải đều thông lượng đó trên mặt cầu. Một điện tích điểm ở tâm cho cùng thông lượng với cùng tính đối xứng, nên nó cho cùng điện trường. Bên trong, điện trường bằng không ở mọi chỗ, không chỉ ở tâm. Đây là kết quả mà phép kiểm tra của Cavendish ở Chương 1 và phép kiểm tra của @xp:gau-williams dựa vào.

Một quả cầu có điện tích phân bố trong thể tích là một tập hợp các vỏ cầu lồng nhau. Bên ngoài, mỗi vỏ tác dụng như một điện tích điểm ở tâm, nên cả quả cầu cũng vậy. Bên trong, tại bán kính $r$, các vỏ ở ngoài $r$ không tạo ra điện trường, còn các vỏ ở trong $r$ tác dụng như một điện tích điểm bằng điện tích bên trong $r$. @fig:gau-ball-enclosed cho thấy điều này với một quả cầu đều.

::: figure fig:gau-ball-enclosed {fig=e1-03-ball-enclosed width=1 interactive=gauss-ball-radius}
(a) Một mặt cầu Gauss bán kính $r$ bên trong một quả cầu đều bán kính $R$, nhìn theo mặt cắt. Nó chỉ bao quả cầu nhỏ màu sẫm hơn ở bên trong. (b) Theo $r/R$: điện tích bên trong tăng theo $(r/R)^3$, diện tích mặt cầu tăng theo $(r/R)^2$, và điện trường, là tỉ số của chúng, tăng theo $r/R$. Trên trang web, một thanh trượt di chuyển mặt cầu Gauss qua quả cầu.
:::

::: example ex:gau-ball (Một quả cầu tích điện đều)
Một quả cầu nhựa bán kính $R = \qty{0.050}{m}$ mang điện tích $Q = \qty{20}{nC}$, phân bố đều trong thể tích. Tìm điện trường tại $r = \qty{0.020}{m}$ tính từ tâm, tại mặt quả cầu, và tại $\qty{0.10}{m}$ tính từ tâm.

*Ước lượng.* Tại mặt quả cầu, điện trường là điện trường của một điện tích điểm ở cách $\qty{5}{cm}$, khoảng $10^{10} \times 2 \times 10^{-8}/0{,}0025 = 8 \times 10^4$ tính bằng N/C.

*Lời giải.* Điện tích bên trong một mặt cầu bán kính $r$ nằm trong quả cầu là $Q r^3/R^3$, nên định luật Gauss với mặt cầu này cho $E\,4\pi r^2 = Q r^3/(\varepsilon_0 R^3)$. Tại $r = \qty{0.020}{m}$,
$$ E = \frac{Q r}{4\pi\varepsilon_0 R^3} = \qty{2.88e4}{N/C} . $$ {#eq:gau-ball-inside}
Tại mặt quả cầu, nơi $r$ bằng $R$, cả hai công thức cho
$$ E = \frac{Q}{4\pi\varepsilon_0 R^2} = \qty{7.19e4}{N/C} . $$
Bên ngoài, tại $r = \qty{0.10}{m}$,
$$ E = \frac{Q}{4\pi\varepsilon_0 r^2} = \qty{1.80e4}{N/C} . $$

*Kiểm tra.* Tại hai phần năm bán kính, điện trường bên trong bằng $2/5$ giá trị tại mặt, $0{,}4 \times 71900 = 28760$ tính bằng N/C. Tại hai lần bán kính, điện trường bên ngoài bằng một phần tư giá trị đó. Điện trường liên tục tại mặt quả cầu, đúng như ta chờ đợi với điện tích phân bố trong một thể tích.
:::

@fig:gau-ball-field so sánh quả cầu đều với một vỏ cầu mỏng có cùng điện tích và bán kính. Bên ngoài, chúng như nhau. Bên trong, điện trường của quả cầu tăng theo đường thẳng từ không ở tâm, còn điện trường của vỏ cầu bằng không. Các chấm là tổng điện trường của 4169 điện tích điểm đặt trên một mạng lập phương lấp đầy quả cầu, chỉ dùng định luật Coulomb. Chúng khớp với định luật Gauss với sai lệch dưới một phần trăm.

::: figure fig:gau-ball-field {fig=e1-03-ball-field width=0.9}
Điện trường của một quả cầu đều (màu nhấn) và của một vỏ cầu mỏng (nét đứt) có cùng điện tích $Q$ và bán kính $R$, theo $r/R$. Bên ngoài, cả hai đều là $kQ/r^2$. Các chấm là tổng các điện trường Coulomb của 4169 điện tích điểm lấp đầy quả cầu.
:::

Điện tích không cần phân bố đều. Nếu mật độ chỉ phụ thuộc vào $r$, tính đối xứng vẫn như cũ và chỉ có điện tích bên trong thay đổi. Với $\rho = \rho_0 r/R$, điện tích bên trong $r$ tăng theo $r^4$, nên điện trường bên trong tăng theo $r^2$, @fig:gau-ball-slab (a). Bên ngoài nó lại là $kQ/r^2$. @exr:gau-rho-r yêu cầu bạn suy ra kết quả này.

## Lực hấp dẫn cũng có định luật này

Định luật vạn vật hấp dẫn của Newton có cùng dạng với định luật Coulomb: một lực giảm theo $1/r^2$, dọc theo đường thẳng nối hai vật. Chỉ có dấu là khác, vì các khối lượng hút nhau. Vậy [trường hấp dẫn]{.idx key="trường hấp dẫn!định luật Gauss cho"} $\mathbf{g}$ cũng có một định luật Gauss,
$$ \oint_S \mathbf{g}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = -4\pi G M_\text{enc} , $$ {#eq:gau-gravity}
trong đó $M_\text{enc}$ là khối lượng bên trong $S$, và dấu trừ cho biết trường hướng vào trong. Mọi điều ta đã suy ra cho vỏ cầu và quả cầu đều đúng cho lực hấp dẫn. Bên ngoài một hành tinh có đối xứng cầu, hành tinh tác dụng như một chất điểm ở tâm. Đây là định lí mà Newton đã chứng minh bằng hình học, và nó cho phép M1 coi Trái Đất như một điểm. Bên trong, chỉ phần khối lượng ở gần tâm hơn mới tạo ra lực hút.

@fig:gau-earth-g dùng điều này để tìm $g$ bên trong Trái Đất. Với một Trái Đất đồng nhất, $g$ sẽ giảm theo đường thẳng về không ở tâm. Trái Đất thật có một lõi đặc hơn. Một mô hình đơn giản có lõi bán kính $\qty{3480}{km}$ và khối lượng $\qty{1.94e24}{kg}$, cùng một lớp manti đồng nhất. Khi đi xuống, $g$ của mô hình này giảm đến khoảng $\qty{9.3}{m/s^2}$ ở giữa lớp manti, rồi tăng đến khoảng $\qty{10.7}{m/s^2}$ ở đỉnh lõi, lớn hơn ở mặt đất. Chỉ dưới đó nó mới giảm về không. Các mô hình địa chấn của Trái Đất, trong đó lớp manti đặc hơn ở dưới sâu, cũng cho $g$ lớn nhất ở đỉnh lõi.

::: figure fig:gau-earth-g {fig=e1-03-earth-g width=0.9}
Trường hấp dẫn theo khoảng cách đến tâm Trái Đất, tính từ định luật Gauss cho lực hấp dẫn. Nét đứt: một Trái Đất đồng nhất. Màu nhấn: một Trái Đất có lõi đặc (bán kính $\qty{3480}{km}$, khối lượng $\qty{1.94e24}{kg}$) và lớp manti đồng nhất. Bên ngoài, cả hai đều cho $GM/r^2$.
:::

## Đường thẳng và hình trụ

::: derivation der:gau-line (Điện trường của một đường thẳng dài tích điện)
Một đường thẳng dài mang điện tích $\lambda$ trên một đơn vị chiều dài. Theo tính đối xứng, điện trường hướng thẳng ra xa đường thẳng và độ lớn của nó chỉ phụ thuộc vào khoảng cách $r$. Lấy mặt Gauss là một hình trụ bán kính $r$ và chiều dài $L$ bao quanh đường thẳng, @fig:gau-gauss-surfaces (b). Trên mặt bên, điện trường dọc theo pháp tuyến và không đổi, nên mặt bên có thông lượng $E\cdot 2\pi r L$. Trên hai mặt đáy, điện trường nằm dọc theo mặt, nên chúng không có thông lượng. Hình trụ bao điện tích $\lambda L$:
$$ E\,2\pi r L = \frac{\lambda L}{\varepsilon_0} , \qquad E = \frac{\lambda}{2\pi\varepsilon_0 r} . $$ {#eq:gau-line}
:::

Điện trường của một đường thẳng giảm theo $1/r$, chậm hơn điện trường của một điểm. Vì $k = 1/(4\pi\varepsilon_0)$, kết quả là $2k\lambda/r$, giống @eq:efl-line, mà ở Chương 2 cần một tích phân dài. Chiều dài $L$ triệt tiêu, và nó phải triệt tiêu, vì ta tự chọn nó. Cùng lập luận đó đúng cho mọi điện tích có [đối xứng trụ]{.idx key="đối xứng!trụ"}: một ống tích điện, hay một hình trụ dài có điện tích trong thể tích. Bên ngoài, mỗi vật tác dụng như một đường thẳng có cùng điện tích trên một đơn vị chiều dài. Bên trong một ống mỏng tích điện, điện trường bằng không, như bên trong một vỏ cầu.

::: example ex:gau-coax (Điện trường trong cáp đồng trục)
Một [cáp đồng trục]{.idx} có lõi dây bán kính $a = \qty{1.0}{mm}$ và một ống kim loại bên ngoài bán kính $b = \qty{3.5}{mm}$. Lõi dây mang $\lambda = \qty{5.0}{nC/m}$, và ống mang $-\lambda$. Tìm điện trường giữa hai vật dẫn tại $r = \qty{2.0}{mm}$ và tại mặt lõi dây, và điện trường bên ngoài cáp.

*Ước lượng.* Một điện tích $\qty{5}{nC}$ trên mỗi mét, nhìn từ $\qty{2}{mm}$: $2 \times 10^{10} \times 5 \times 10^{-9}/0{,}002 = 5 \times 10^4$ tính bằng N/C.

*Lời giải.* Một hình trụ Gauss bán kính $a < r < b$ chỉ bao lõi dây, @fig:gau-coax (a). Theo @eq:gau-line,
$$ E = \frac{\lambda}{2\pi\varepsilon_0 r} = \qty{4.49e4}{N/C} . $$
Tại mặt lõi dây, $r = \qty{1.0}{mm}$, điện trường lớn gấp đôi:
$$ E = \frac{\lambda}{2\pi\varepsilon_0 r} = \qty{8.99e4}{N/C} . $$
Một hình trụ Gauss bên ngoài ống bao $\lambda - \lambda = 0$. Tính đối xứng cho biết điện trường ở đó hướng theo bán kính và như nhau ở mọi phía, nên $E\,2\pi r L = 0$, và $E = 0$.

*Kiểm tra.* Điện trường lớn nhất ở lõi dây, và khi điện áp quá cao, cáp bị đánh thủng ở đó trước tiên. Bên ngoài, cáp không có điện trường, nên nó không gây nhiễu cho các cáp bên cạnh. Đây là một lí do để dùng cáp đồng trục truyền tín hiệu.
:::

::: figure fig:gau-coax {fig=e1-03-coax width=1}
Một cáp đồng trục với $a = \qty{1}{mm}$, $b = \qty{3.5}{mm}$ và $\lambda = \qty{5}{nC/m}$. (a) Nhìn từ đầu cáp, với một hình trụ Gauss $S_1$ giữa hai vật dẫn và $S_2$ bên ngoài. Các mũi tên có chiều dài tỉ lệ với $E$. (b) Điện trường theo $r$: bằng không trong lõi dây, bằng $\lambda/(2\pi\varepsilon_0 r)$ giữa hai vật dẫn, và bằng không bên ngoài.
:::

## Mặt phẳng và bản dày

::: derivation der:gau-plane (Điện trường của một mặt phẳng rộng tích điện)
Một mặt phẳng rộng mang điện tích $\sigma$ trên một đơn vị diện tích. Theo tính đối xứng, điện trường hướng thẳng ra xa mặt phẳng ở cả hai phía, với cùng độ lớn tại cùng khoảng cách. Lấy mặt Gauss là một [hộp dẹt]{.idx}, một hình trụ ngắn có hai mặt đáy diện tích $A$ ở hai phía của mặt phẳng, @fig:gau-gauss-surfaces (c). Trên mỗi mặt đáy, điện trường dọc theo pháp tuyến hướng ra ngoài, nên mỗi mặt đáy có thông lượng $EA$. Trên mặt bên, điện trường nằm dọc theo mặt. Hộp dẹt bao điện tích $\sigma A$:
$$ 2EA = \frac{\sigma A}{\varepsilon_0} , \qquad E = \frac{\sigma}{2\varepsilon_0} . $$ {#eq:gau-plane}
:::

Đây là @eq:efl-plane của Chương 2, ở đây tìm được trong hai dòng. Điện trường của một mặt phẳng hoàn toàn không giảm theo khoảng cách. Điều đó có vẻ lạ, nhưng hình ảnh đường sức giải thích được: các đường sức rời mặt phẳng song song với nhau, và chúng không loe ra. Qua mặt phẳng, điện trường nhảy một lượng $\sigma/\varepsilon_0$, từ $\sigma/(2\varepsilon_0)$ ở một phía sang cùng độ lớn theo chiều ngược lại ở phía kia. Không có mặt phẳng thật nào là vô hạn. @fig:gau-plane-disc so sánh mặt phẳng với một đĩa bán kính $R$. Gần đĩa, ở khoảng cách nhỏ so với $R$, đĩa tác dụng như một mặt phẳng. Ở xa, nó tác dụng như một điện tích điểm.

::: figure fig:gau-plane-disc {fig=e1-03-plane-disc width=0.9}
Điện trường trên trục của một đĩa đều bán kính $R$ (màu nhấn), và điện trường của một mặt phẳng vô hạn có cùng điện tích trên một đơn vị diện tích (nét đứt), theo độ cao $z/R$. Chương trình kiểm tra công thức của đĩa bằng một tổng trên 4000 vòng.
:::

Một [bản dày]{.idx key="bản dày tích điện"} bề dày $d$ có mật độ điện tích $\rho$ trong thể tích có cùng tính đối xứng. Một hộp dẹt có tâm trên mặt phẳng giữa và vươn tới độ cao $z$ bao $\rho\cdot 2zA$ khi $|z| < d/2$, và bao $\rho dA$ khi hộp vươn ra ngoài bản. Vậy điện trường tăng theo đường thẳng, $E = \rho z/\varepsilon_0$, bên trong, và bằng hằng số $\rho d/(2\varepsilon_0)$ bên ngoài, @fig:gau-ball-slab (b).

::: figure fig:gau-ball-slab {fig=e1-03-ball-slab width=1}
(a) Điện trường của một quả cầu có mật độ điện tích tăng theo $\rho \propto r$: nó tăng theo $r^2$ bên trong, và bằng $kQ/r^2$ bên ngoài. Một quả cầu đều (nét đứt) được vẽ để so sánh. (b) Điện trường của một bản dày có mật độ đều: nó tăng theo đường thẳng qua bản và không đổi bên ngoài.
:::

## Điện tích của Trái Đất

Ngay dưới chân ta có một ví dụ lớn về điện trường của mặt phẳng. Khi [trời quang]{.idx key="điện trường khi trời quang"}, xa các cơn bão, có một điện trường khoảng $\qty{130}{V/m}$ gần mặt đất, và nó hướng xuống. Vôn trên mét là đơn vị mà các nhà khí tượng dùng; Chương 4 cho thấy nó bằng niutơn trên culông. Số liệu tốt nhất về điện trường này trên các đại dương là của tàu nghiên cứu Carnegie, đo trong các chuyến đi biển cho đến năm 1929. @fig:gau-carnegie cho thấy điện trường trung bình của mỗi giờ trong ngày từ các phép đo này, theo bản phân tích lại của [Harrison]{.idx key="Harrison, R. Giles"} năm 2013 [@harrison2013]. Điện trường lớn nhất vào khoảng 19 giờ theo giờ quốc tế, cùng một lúc tại mọi nơi trên các đại dương. Đường cong hằng ngày này, [đường cong Carnegie]{.idx}, thay đổi theo hoạt động dông trên toàn thế giới, mạnh nhất vào buổi chiều ở châu Mĩ. Các cơn dông nạp điện cho Trái Đất, và ở vùng trời quang, điện tích từ từ rò trở lại qua không khí.

::: figure fig:gau-carnegie {fig=e1-03-carnegie width=0.9}
Điện trường khi trời quang trên các đại dương theo giờ quốc tế, từ chuyến đi biển của tàu Carnegie năm 1928 và 1929 [@harrison2013]. Chấm: trung bình của mỗi giờ. Đường cong: đường khớp theo cả năm. Dải: khoảng biến thiên của các đường khớp theo mùa. Thang bên phải cho độ lớn của điện tích trên một đơn vị diện tích trên mặt biển, $\sigma = \varepsilon_0 E$.
:::

Gần mặt đất, Trái Đất gần như là một mặt phẳng. Nhưng khác với mặt phẳng của @eq:gau-plane, Trái Đất là một vật dẫn điện không có điện trường bên trong, nên toàn bộ thông lượng nằm trong không khí phía trên mặt đất. Khi đó một hộp dẹt ở mặt đất cho $EA = \sigma A/\varepsilon_0$, tức là $\sigma = \varepsilon_0 E$. Ở phần sau của chương này, ta suy ra quy tắc này cho mọi vật dẫn điện. Điện trường hướng xuống, nên điện tích của mặt đất là âm.

::: estimate est:gau-earth-charge (Điện tích của Trái Đất)
Lấy giá trị trung bình của đường cong Carnegie, $E = \qty{132}{V/m}$, làm điện trường ở mọi nơi trên một Trái Đất hình cầu bán kính $R = \const[3]{R_E_mean}$. Một mặt cầu ở ngay trên mặt đất một chút bao điện tích của Trái Đất, và điện trường trên mặt cầu đó hướng vào trong, nên từ định luật Gauss ta có độ lớn của điện tích:
$$ Q = 4\pi\varepsilon_0 R^2 E = \qty{6e5}{C} . $$
Điện tích trên một đơn vị diện tích là
$$ \sigma = \varepsilon_0 E = \qty{1.2e-9}{C/m^2} , $$
khoảng $7 \times 10^9$ electron thừa trên mỗi mét vuông mặt đất.
:::

Nửa triệu culông nghe có vẻ lớn, nhưng nó trải trên toàn bộ Trái Đất, và điện trường nó tạo ra ở mặt đất nhỏ hơn nhiều so với điện trường $\qty{3e6}{N/C}$ mà tại đó không khí bị đánh thủng. Điện tích của không khí phía trên cân bằng với nó, nên Trái Đất và không khí cùng nhau trung hòa về điện. Điện trường giảm theo độ cao, và ở độ cao vài chục kilômét nó gần bằng không.

## Khi tính đối xứng không còn

Định luật Gauss đúng cho mọi mặt, nhưng nó chỉ cho điện trường khi tính đối xứng xác định hướng của $\mathbf{E}$ và làm độ lớn của nó không đổi trên mặt. Với một thanh tích điện có chiều dài hữu hạn, cả hai điều đó đều không có. @fig:gau-symmetry-fails cho thấy điện trường trên một hình trụ bao quanh một thanh, cộng từ định luật Coulomb. Gần giữa một thanh dài, điện trường gần với điện trường của một đường thẳng vô hạn. Gần hai đầu, nó nghiêng đi và yếu đi, và ra ngoài hai đầu nó hướng một phần dọc theo thanh. Thông lượng qua hình trụ vẫn là $q_\text{enc}/\varepsilon_0$, nhưng ta không thể đưa $E$ ra ngoài tích phân, nên chỉ với định luật này ta không tìm được $E$.

::: figure fig:gau-symmetry-fails {fig=e1-03-symmetry-fails width=1}
Một thanh chiều dài $2h$ có điện tích $\lambda$ trên một đơn vị chiều dài. (a) Điện trường trên một hình trụ bao quanh thanh, từ một tổng trên 2000 đoạn ngắn: nó hướng theo bán kính gần giữa thanh và nghiêng đi gần hai đầu. (b) Thành phần theo bán kính của điện trường trên hình trụ, chia cho giá trị $2k\lambda/r$ của một đường thẳng vô hạn, theo $z/h$, với hai bán kính $r$ của hình trụ. Với hình trụ mảnh, nó lệch không quá một phần trăm so với giá trị của đường thẳng ở gần giữa, và chỉ bằng một nửa giá trị đó ở hai đầu.
:::

Vậy phương pháp của mục này dùng được cho đúng ba trường hợp: đối xứng cầu, đối xứng trụ và đối xứng phẳng, cùng các tổ hợp của chúng, như một tập hợp các vỏ cầu lồng nhau hay một mặt phẳng bên cạnh một bản dày. Với mọi hình dạng khác, ta phải cộng các điện trường Coulomb, như ở Chương 2, hoặc giải các phương trình của Chương 4 trên máy tính. Một khối lập phương tích điện có tính đối xứng cao, nhưng chưa đủ: không có mặt kín nào có điện trường không đổi trên nó.

::: check chk:gau-symmetry
1. Một vỏ cầu mỏng bán kính $R$ mang điện tích $Q$. Điện trường tại khoảng cách $R/2$ tính từ tâm bằng bao nhiêu? Tại $2R$ thì bằng bao nhiêu?
2. Vì sao điện trường của một đường thẳng dài giảm theo $1/r$, còn điện trường của một mặt phẳng rộng hoàn toàn không giảm?
3. Bạn có thể dùng định luật Gauss để tìm điện trường tại tâm một mặt của một khối lập phương tích điện đều không? Vì sao có hoặc vì sao không?
4. Bên trong Trái Đất, ở đâu một Trái Đất đồng nhất và Trái Đất thật khác nhau nhiều nhất về $g$?
:::
