---
title: Tọa độ cong
source: content/F3-mathematical-methods-for-physics-i/09-curvilinear/index.md
source_hash: "35b15d15"
translator: agent
reviewed_by: ""
---

Hãy cầm một kim la bàn có thể nghiêng tự do, gọi là kim từ khuynh, bạn sẽ thấy nó không nằm ngang. Ở Thành phố Hồ Chí Minh đầu bắc của kim chúc xuống khoảng $10^\circ$ dưới phương ngang, ở Hà Nội $32^\circ$ và ở London $67^\circ$, còn ở Singapore đầu bắc ngóc lên $13^\circ$ [@beggan2026]. Từ trường Trái Đất gần giống từ trường của một nam châm nhỏ đặt ở tâm Trái Đất (@fig:crv-opening). Trên một bản đồ phẳng, người ta tách trường thành các phần hướng đông, hướng bắc và hướng lên. Với một quả cầu, có hai phần khác hợp hơn: phần dọc theo bán kính, hướng ra xa tâm, và phần dọc theo kinh tuyến, hướng về phía nam. Cả hai theo một quy luật đơn giản: chúng chỉ phụ thuộc vào khoảng cách $r$ tới tâm và góc $\theta$ tính từ trục.

::: figure fig:crv-opening {fig=f3-09-opening width=1}
Trường của một nam châm nhỏ ở tâm Trái Đất, hướng về phía nam. Tại ba nơi trên một kinh tuyến, trường được tách thành phần dọc theo bán kính, $B_r$, và phần dọc theo kinh tuyến, $B_\theta$. Hãy so sánh hai phần ở ba nơi, và độ nghiêng của trường dưới phương ngang.
:::

Trong vật lí có nhiều trường như thế. Trường hấp dẫn của một hành tinh phụ thuộc vào khoảng cách tới tâm hành tinh. Từ trường của một dây dẫn phụ thuộc vào khoảng cách tới trục dây, còn nhiệt độ trong một bồn nước nóng hình tròn phụ thuộc vào khoảng cách tới giữa bồn. Nếu viết chúng theo các tọa độ $x$, $y$, $z$ của một cái hộp, ta không còn nhận ra dạng đơn giản đó. Chương 4 đã cho bạn những tọa độ thích hợp: tọa độ cực $(r, \varphi)$ trong mặt phẳng, tọa độ trụ $(s, \varphi, z)$ quanh một trục, và tọa độ cầu $(r, \theta, \varphi)$ quanh một điểm. Chương này viết gradient, divergence, rôta và toán tử Laplace của Chương 5 và 6 trong các tọa độ đó.

Ở đây có một điều mới: hướng của các tọa độ thay đổi từ điểm này sang điểm khác. "Ra xa tâm" ở Bắc Cực là dọc theo trục, còn ở xích đạo là nằm trong mặt phẳng xích đạo. Vì thế mỗi điểm có ba vectơ đơn vị riêng, và chúng quay khi điểm chuyển động. Ta bắt đầu với các vectơ quay này và áp dụng cho một ô tô trên khúc cua. Tiếp theo, ta tìm chiều dài của một bước nhỏ trong mỗi hệ rồi dựng bốn toán tử từ đó. Sau đó, chỉ cần một dòng tính là kiểm tra được trường của một điểm, một đường hay một hành tinh. Ở cuối chương, bạn tra từ trường Trái Đất tại nơi mình ở trong Mô hình Từ trường Thế giới, rồi so với từ kế trong điện thoại.

Các chứng minh có trong Math 3.0. Ở math3:N2, phép đổi biến nằm ở Chương 11, các tọa độ tròn và toán tử Laplace ở Chương 11 và 15, còn các đường cong trong mặt phẳng ở Chương 3. Ở đây mỗi toán tử bắt đầu từ một bước nhỏ hay một hộp nhỏ mà bạn có thể vẽ, và kết thúc bằng một con số mà bạn có thể kiểm tra.

## Mục tiêu

Sau chương này bạn có thể:

- viết các vectơ đơn vị của tọa độ cực, tọa độ trụ và tọa độ cầu tại một điểm, và nói chúng quay thế nào khi điểm chuyển động;
- viết vận tốc và gia tốc của một vật trong tọa độ cực, và gọi tên số hạng hướng tâm và số hạng Coriolis;
- tìm các hệ số tỉ lệ của một hệ từ chiều dài của một bước nhỏ, và dùng chúng để viết gradient, divergence, rôta và toán tử Laplace;
- kiểm tra trường của một chất điểm, một dây dẫn hay một hành tinh trong một dòng, và tìm nguồn của một trường từ divergence hay rôta;
- tìm các phần trong tọa độ cầu của từ trường Trái Đất tại nơi bạn ở từ Mô hình Từ trường Thế giới, và so chúng với điện thoại.

## Bạn đã sẵn sàng chưa?

Chương này dùng tọa độ cực, tọa độ trụ và tọa độ cầu của Chương 4, gradient của Chương 5, và divergence, rôta và toán tử Laplace của Chương 6. Hãy thử các câu hỏi dưới đây. Nếu trả lời sai câu nào, hãy đọc lại mục ghi ở cuối câu đó.

::: check chk:crv-ready
1. Viết $x$, $y$ và $z$ của điểm có tọa độ cầu $r = \qty{2.0}{m}$, $\theta = 60^\circ$ và $\varphi = 90^\circ$. (@sec:mul-cylindrical-spherical)
2. Tìm phần tử thể tích của tọa độ cầu, và thể tích của lớp vỏ giữa $r = \qty{1.0}{m}$ và $r = \qty{1.1}{m}$. (@sec:mul-cylindrical-spherical)
3. Tìm $\nabla f$ với $f = x^2 + y^2 + z^2$. (@sec:grd-gradient)
4. Tìm $\nabla \cdot \mathbf{v}$ với $\mathbf{v} = x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}}$. (@sec:dvc-sources)
5. Lấy đạo hàm của $\cos(\omega t)$ và $\sin(\omega t)$ theo $t$, với $\omega$ là một hằng số. (@sec:ser-rates)
:::

## Dự đoán

::: figure fig:crv-predict {fig=f3-09-predict width=0.8}
Một trường trong không gian, vẽ trong một mặt phẳng qua tâm. Mọi mũi tên đều hướng ra xa tâm và dài bằng nhau. Hai đường tròn là vết cắt của hai mặt cầu quanh tâm, và một hộp cong nhỏ nằm giữa chúng.
:::

Trong @fig:crv-predict, mọi mũi tên đều chỉ thẳng ra ngoài và dài bằng nhau, nên dọc theo đường sức trường không mạnh lên cũng không yếu đi. Tại cái hộp, trường có nguồn, tức divergence dương, hay không? Nếu có, nguồn mạnh hơn ở gần tâm hay ở xa tâm? Hãy viết câu trả lời của bạn trước khi đọc tiếp. @sec:crv-divergence-curl đưa ra câu trả lời của chúng tôi, và trong @exr:crv-predict-check bạn sẽ tính nó.
