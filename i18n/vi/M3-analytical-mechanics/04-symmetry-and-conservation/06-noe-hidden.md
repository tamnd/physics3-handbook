---
title: Những đối xứng không phải là chuyển động
source: content/M3-analytical-mechanics/04-symmetry-and-conservation/06-noe-hidden.md
source_hash: "f39e21a6"
translator: agent:m1ch12
reviewed_by: ""
---

Mọi đối xứng cho đến giờ đều dời các điểm của không gian hay dời đồng hồ. Một đĩa trượt buộc vào chốt bằng lò xo có nhiều đại lượng bảo toàn hơn những gì các chuyển động đó giải thích được. Mọi quỹ đạo của nó khép kín sau một vòng, và mỗi elip giữ nguyên độ nghiêng mãi mãi. Phải có cái gì đó giữ cố định độ nghiêng. Mục này tìm ra đối xứng đứng sau nó, một đối xứng trộn lẫn vị trí với vận tốc.

## Đĩa trượt trên lò xo

Một đĩa trượt khối lượng $m$ trượt trên bàn đệm khí. Một lò xo độ cứng $k$ buộc nó vào một cái chốt ở gốc tọa độ và kéo như nhau theo mọi phương. Hàm Lagrange của nó là

$$ \mathcal{L} = \tfrac12 m(\dot x^2 + \dot y^2) - \tfrac12 k(x^2 + y^2) . $$ {#eq:noe-puck}

Phép dời theo thời gian giữ năng lượng, và phép quay quanh chốt giữ $L_z = m(x\dot y - y\dot x)$. Nhưng hai phương hoàn toàn không trộn lẫn. Mỗi phương là một dao động tử với tần số góc $\omega = \sqrt{k/m}$, nên năng lượng của hai chuyển động được giữ riêng từng cái:

$$ A_{xx} = \tfrac12 m\dot x^2 + \tfrac12 kx^2 , \qquad A_{yy} = \tfrac12 m\dot y^2 + \tfrac12 ky^2 . $$

Còn một đại lượng nữa. Đại lượng

$$ A_{xy} = \tfrac12\bigl(m\dot x\dot y + kxy\bigr) $$ {#eq:noe-axy}

có tốc độ biến thiên $\tfrac12(m\ddot x\dot y + m\dot x\ddot y + k\dot xy + kx\dot y)$. Với $m\ddot x = -kx$ và $m\ddot y = -ky$, bốn số hạng triệt tiêu từng cặp. Ba số $A_{xx}$, $A_{yy}$ và $A_{xy}$ lập thành một bảng hằng số hai hàng hai cột, và $A_{xx} + A_{yy}$ là năng lượng.

## Các hằng số xác định điều gì

Quỹ đạo là một elip có tâm ở chốt, và các hằng số cho hình dạng của nó. Độ nghiêng $\beta$ của trục lớn so với trục $x$ suy ra từ

$$ \tan 2\beta = \frac{2A_{xy}}{A_{xx} - A_{yy}} . $$ {#eq:noe-tilt}

Các bán trục $a$ và $b$ làm cho $\tfrac12 ka^2$ và $\tfrac12 kb^2$ là hai giá trị mà tại đó bảng có định thức bằng không (@exr:noe-puck-axes). Mômen động lượng xác định diện tích: $L_z = m\omega ab$. Độ nghiêng giữ nguyên nghĩa là quỹ đạo khép kín, và hằng số thêm vào giữ đúng điều đó.

::: example ex:noe-puck (Elip của đĩa trượt)
*Bài toán.* Một đĩa trượt \qty{0.10}{kg} buộc vào chốt bằng lò xo \qty{4.0}{N/m}. Nó bắt đầu ở $(\qty{0.20}{m}, 0)$ với vận tốc $(\qty{0.30}{m/s}, \qty{0.60}{m/s})$. Tìm chu kì, năng lượng và $L_z$ của nó, độ nghiêng của elip, và các bán trục.

*Lời giải.* Ở đây $\omega = \sqrt{k/m} = \qty{6.32}{rad/s}$, và chu kì là \qty{0.993}{s}. Lúc đầu $A_{xx} = \tfrac12(\qty{0.10}{kg})(\qty{0.30}{m/s})^2 + \tfrac12(\qty{4.0}{N/m})(\qty{0.20}{m})^2 = \qty{0.0845}{J}$. Tương tự, $A_{yy} = \qty{0.0180}{J}$ và $A_{xy} = \qty{0.0090}{J}$. Năng lượng là \qty{0.1025}{J}, và $L_z = (\qty{0.10}{kg})(\qty{0.20}{m})(\qty{0.60}{m/s}) = \qty{0.0120}{kg.m^2/s}$. @eq:noe-tilt cho $\tan 2\beta = 0{,}271$, nên $\beta = 7{,}6^\circ$. Hai giá trị của bảng là \qty{0.0857}{J} và \qty{0.0168}{J}, nên $a = \qty{0.207}{m}$ và $b = \qty{0.092}{m}$.

*Kiểm tra.* $m\omega ab = (\qty{0.10}{kg})(\qty{6.32}{rad/s})(\qty{0.207}{m})(\qty{0.092}{m}) = \qty{0.0120}{kg.m^2/s}$, đúng bằng $L_z$.
:::

::: figure fig:noe-oscillator {fig=m3-04-oscillator width=1}
Những đĩa trượt buộc vào chốt, tính bằng máy. (a) Đĩa trượt của @ex:noe-puck trong \qty{5}{s}: năm vòng trên cùng một elip, nghiêng $7{,}6^\circ$. (b) Cùng điểm đầu với lò xo cứng gấp đôi theo $y$: quỹ đạo không bao giờ khép kín, và trong \qty{5}{s} nó phủ gần kín một hình chữ nhật.
:::

## Đối xứng đứng sau độ nghiêng

Họ biến đổi nào giữ $A_{xy}$? Thử một biến đổi dời mỗi tọa độ một lượng bằng tốc độ biến thiên của tọa độ kia:

$$ \delta x = \varepsilon\dot y , \qquad \delta y = \varepsilon\dot x . $$

Sự thay đổi của @eq:noe-puck là

$$ \delta\mathcal{L} = \varepsilon\bigl(m\dot x\ddot y + m\dot y\ddot x - kx\dot y - ky\dot x\bigr) = \varepsilon\,\frac{\mathrm{d}}{\mathrm{d}t}\bigl(m\dot x\dot y - kxy\bigr) , $$

một đạo hàm toàn phần với mọi quỹ đạo, thật hay không. Định lí Noether, với $K_x = \dot y$, $K_y = \dot x$ và $F = m\dot x\dot y - kxy$, giữ

$$ Q = m\dot x\,\dot y + m\dot y\,\dot x - (m\dot x\dot y - kxy) = m\dot x\dot y + kxy = 2A_{xy} . $$

Biến đổi này không phải là một chuyển động của không gian. Bước dời của mỗi điểm phụ thuộc vào vận tốc của nó, nên hai đĩa trượt ở cùng một chỗ nhưng có vận tốc khác nhau sẽ dời khác nhau. Một đối xứng loại này được gọi là ẩn. Nó không hiện ra trong hình vẽ của thế năng, nhưng hiện ra trong những quỹ đạo khép kín (@fig:noe-oscillator). Khi lò xo cứng hơn theo một phương, họ biến đổi không còn là đối xứng, và quỹ đạo không còn khép kín.

## Nhìn trước: bài toán Kepler

Một hành tinh đi quanh Mặt Trời trên một elip khép kín. Lực kéo $1/r^2$ là lực xuyên tâm còn lại, ngoài lò xo, có mọi quỹ đạo đều khép kín. Hằng số ẩn của nó là một vectơ dọc theo trục lớn của elip, từ Mặt Trời đến điểm gần nhất. Với thế năng $U = -\kappa/r$ nó có dạng

$$ \mathbf{A} = \mathbf{p}\times\mathbf{L} - m\kappa\,\frac{\mathbf{r}}{r} , $$ {#eq:noe-runge-lenz}

gọi là vectơ Runge-Lenz. Độ dài của nó bằng $m\kappa$ nhân với tâm sai. Chương 12 rút ra nó, tìm họ biến đổi giữ nó, và dùng nó để có quỹ đạo trong hai dòng.

Một lực thêm nhỏ phá vỡ đối xứng, và trục bắt đầu quay. Trục quỹ đạo của Sao Thủy quay thêm khoảng 43 giây cung mỗi thế kỉ so với mức mà lực kéo của các hành tinh khác giải thích được. Lí thuyết hấp dẫn của Einstein, vốn sửa định luật $1/r^2$ một chút, cho đúng sự quay này.

::: check chk:noe-hidden
1. Kiểm tra rằng $A_{xx}$ không đổi với đĩa trượt của @eq:noe-puck.
2. Một đĩa trượt chuyển động trên đường tròn quanh chốt. $A_{xx} - A_{yy}$ và $A_{xy}$ bằng bao nhiêu? Khi đó @eq:noe-tilt nói gì về độ nghiêng?
3. Vì sao $\delta x = \varepsilon\dot y$, $\delta y = \varepsilon\dot x$ không phải là một chuyển động của không gian?
4. Với lò xo cứng gấp đôi theo $y$, những đại lượng nào trong $A_{xx}$, $A_{yy}$, $A_{xy}$, $L_z$ giữ nguyên?
:::
