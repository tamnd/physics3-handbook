---
title: Tọa độ cong
source: content/F3-mathematical-methods-for-physics-i/09-curvilinear/index.md
source_hash: "3eb131d6"
translator: agent
reviewed_by: ""
---

Hãy cầm một kim la bàn có thể nghiêng tự do, như một kim từ khuynh, và nó không nằm ngang. Ở Thành phố Hồ Chí Minh đầu bắc của kim chúc xuống khoảng $10^\circ$ dưới phương ngang, ở Hà Nội $32^\circ$ và ở London $67^\circ$, còn ở Singapore đầu bắc ngóc lên $13^\circ$ [@beggan2026]. Trường của Trái Đất gần với trường của một nam châm nhỏ đặt ở tâm của nó (@fig:crv-opening). Các phần tự nhiên của nó không phải là đông, bắc và lên trên một bản đồ phẳng, mà là phần dọc theo bán kính, ra xa tâm, và phần dọc theo kinh tuyến, về phía nam. Cả hai thay đổi từ nơi này sang nơi khác một cách đơn giản, theo khoảng cách $r$ tới tâm và góc $\theta$ tính từ trục.

::: figure fig:crv-opening {fig=f3-09-opening width=1}
Trường của một nam châm nhỏ ở tâm Trái Đất, hướng về phía nam. Tại ba nơi trên một kinh tuyến, trường được tách thành phần dọc theo bán kính, $B_r$, và phần dọc theo kinh tuyến, $B_\theta$. Hãy so sánh hai phần ở ba nơi, và độ nghiêng của trường dưới phương ngang.
:::

Nhiều trường của vật lí thuộc loại này. Lực hấp dẫn của một hành tinh phụ thuộc vào khoảng cách tới tâm của nó, từ trường của một dây dẫn vào khoảng cách tới trục của dây, và nhiệt độ trong một bồn tròn chứa nước nóng vào khoảng cách tới giữa bồn. Với mỗi trường như vậy, các tọa độ $x$, $y$ và $z$ của một cái hộp che mất dạng đơn giản. Chương 4 đã cho các tọa độ tròn và các phần tử thể tích của chúng: tọa độ cực $(r, \varphi)$ trong mặt phẳng, tọa độ trụ $(s, \varphi, z)$ quanh một trục, và tọa độ cầu $(r, \theta, \varphi)$ quanh một điểm. Chương này viết gradient, divergence, rôta và toán tử Laplace của Chương 5 và 6 trong các tọa độ đó.

Bước mới là các hướng của tọa độ thay đổi từ điểm này sang điểm khác. Hướng ra xa tâm ở Bắc Cực là hướng lên theo trục, còn ở xích đạo nó nằm trong mặt phẳng xích đạo. Vì thế mỗi điểm có ba vectơ đơn vị riêng, và chúng quay khi điểm chuyển động. Chương bắt đầu với các vectơ quay này và chuyển động của một ô tô trên khúc cua, tìm độ dài của một bước nhỏ trong mỗi hệ, và dựng bốn toán tử từ đó. Sau đó mỗi trường của một điểm, một đường hay một hành tinh được kiểm tra trong một dòng. Phần cuối đọc trường của Trái Đất tại nơi bạn ở từ Mô hình Từ trường Thế giới và so sánh nó với từ kế trong điện thoại của bạn.

Math 3.0 cho các chứng minh. Phép đổi biến có trong math3:N2, Chương 11, tọa độ cực, tọa độ trụ, tọa độ cầu và toán tử Laplace trong Chương 11 và 15, và các đường cong trong mặt phẳng trong Chương 3. Ở đây mỗi toán tử bắt đầu từ một bước nhỏ hay một hộp nhỏ mà bạn có thể vẽ, và kết thúc bằng một con số mà bạn có thể kiểm tra.

## Mục tiêu

Sau chương này bạn có thể:

- viết các vectơ đơn vị của tọa độ cực, tọa độ trụ và tọa độ cầu tại một điểm, và nói chúng quay thế nào khi điểm chuyển động;
- viết vận tốc và gia tốc của một vật trong tọa độ cực, và gọi tên số hạng hướng tâm và số hạng Coriolis;
- tìm các hệ số tỉ lệ của một hệ từ độ dài của một bước nhỏ, và dùng chúng để viết gradient, divergence, rôta và toán tử Laplace;
- kiểm tra các trường của một chất điểm, một dây dẫn và một hành tinh, mỗi trường trong một dòng, và tìm nguồn của một trường từ divergence hay rôta của nó;
- đọc từ trường của Trái Đất theo các phần cầu tại nơi bạn ở từ Mô hình Từ trường Thế giới, và so sánh nó với điện thoại của bạn.

## Bạn đã sẵn sàng chưa?

Chương này dùng tọa độ cực, tọa độ trụ và tọa độ cầu của Chương 4, gradient của Chương 5, và divergence, rôta và toán tử Laplace của Chương 6. Hãy thử các câu hỏi. Nếu một câu trả lời sai, hãy đọc phần mà câu hỏi nêu tên.

::: check chk:crv-ready
1. Viết $x$, $y$ và $z$ của điểm có tọa độ cầu $r = \qty{2.0}{m}$, $\theta = 60^\circ$ và $\varphi = 90^\circ$. (@sec:mul-cylindrical-spherical)
2. Tìm phần tử thể tích của tọa độ cầu, và thể tích của lớp vỏ giữa $r = \qty{1.0}{m}$ và $r = \qty{1.1}{m}$. (@sec:mul-cylindrical-spherical)
3. Tìm $\nabla f$ với $f = x^2 + y^2 + z^2$. (@sec:grd-gradient)
4. Tìm $\nabla \cdot \mathbf{v}$ với $\mathbf{v} = x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}}$. (@sec:dvc-sources)
5. Lấy đạo hàm của $\cos(\omega t)$ và $\sin(\omega t)$ theo $t$, với $\omega$ là một hằng số. (@sec:ser-rates)
:::

## Dự đoán

::: figure fig:crv-predict {fig=f3-09-predict width=0.8}
Một trường trong không gian mà các mũi tên đều hướng ra xa tâm và đều có cùng độ dài, vẽ trong một mặt phẳng qua tâm. Một hộp cong nhỏ nằm giữa hai mặt cầu quanh tâm, cắt mặt phẳng theo hai đường tròn.
:::

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn cho câu hỏi này về @fig:crv-predict. Mọi mũi tên đều chỉ thẳng ra ngoài và có cùng độ dài, nên trường không lớn lên hay nhỏ đi dọc theo các đường của nó. Nó có nguồn, tức một divergence dương, tại cái hộp không? Nếu có, nguồn mạnh hơn ở gần tâm hay ở xa tâm? @sec:crv-divergence-curl cho câu trả lời, và @exr:crv-predict-check yêu cầu bạn tính nó.
