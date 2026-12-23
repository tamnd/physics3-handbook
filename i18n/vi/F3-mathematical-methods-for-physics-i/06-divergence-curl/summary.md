---
title: Tóm tắt
source: content/F3-mathematical-methods-for-physics-i/06-divergence-curl/summary.md
source_hash: "60024735"
translator: agent
reviewed_by: ""
---

- Divergence của một trường vectơ là thông lượng ròng của nó ra khỏi một hộp nhỏ, tính trên một đơn vị thể tích: $\nabla \cdot \mathbf{v} = \partial v_x/\partial x + \partial v_y/\partial y + \partial v_z/\partial z$. Mỗi số hạng cho biết một thành phần có tăng dọc theo trục của chính nó hay không. Với một chất lưu, divergence là mật độ nguồn, và trong một chất khí không có nguồn, nó là tốc độ tăng tương đối của mỗi thể tích nhỏ: $\mathrm{d}\rho/\mathrm{d}t = -\rho\,\nabla \cdot \mathbf{v}$. Một đám khí với $\mathbf{v} = c\,\mathbf{r}$ và $c = \qty{0.50}{s^{-1}}$ có $\nabla \cdot \mathbf{v} = \qty{1.5}{s^{-1}}$; không khí trong một cái bơm bị bịt kín có \qty{-1.333}{s^{-1}}.
- Một trường có các mũi tên tỏa ra và ngắn dần có thể có divergence bằng không. Dòng chảy của một lớp nước mỏng ra xa một tia nước, $v = Q/(2\pi h r)$, không có divergence trừ tại tia nước.
- Rôta của một trường vectơ là lưu số của nó quanh một vòng kín nhỏ, tính trên một đơn vị diện tích, với chiều của vòng kín theo quy tắc bàn tay phải: $(\nabla \times \mathbf{v})_z = \partial v_y/\partial x - \partial v_x/\partial y$, và các thành phần khác bằng cách xoay vòng các chữ cái. Nó là mật độ lưu số. Một bánh xe cánh gạt nhỏ quay với tốc độ góc bằng một nửa thành phần của rôta dọc theo trục bánh xe. Gần bờ của một dòng sông rộng \qty{20}{m} chảy với \qty{1.5}{m/s} ở giữa, rôta là \qty{0.30}{s^{-1}}, và một bánh xe quay một vòng trong \qty{41.9}{s}.
- Khi gặp một trường mới, hãy so sánh nó với năm trường đơn giản. Dòng chảy đều không có divergence cũng không có rôta. Nguồn $c\,\mathbf{r}$ trong mặt phẳng có divergence $2c$. Dòng xoáy $\Gamma/(2\pi r)$ không có cả hai, trừ trên trục. Chuyển động quay như vật rắn $\boldsymbol{\Omega} \times \mathbf{r}$ có rôta $2\boldsymbol{\Omega}$, và dòng trượt $ay\,\hat{\mathbf{x}}$ có rôta $-a$. Đường dòng cong không tạo ra rôta, và đường dòng thẳng không loại trừ rôta.
- Divergence và rôta cho biết một trường vật lí có nguồn ở đâu. Trường hấp dẫn có $\nabla \cdot \mathbf{g} = -4\pi G\rho$ và không có rôta; với một Trái Đất có khối lượng riêng đều, divergence là \qty{-4.619e-6}{s^{-2}} và khối lượng riêng trung bình \qty{5508}{kg/m^3}. Trường của một dây dẫn có $\nabla \times \mathbf{B} = \mu_0 \mathbf{J}$ bên trong và rôta bằng không bên ngoài; \qty{10}{A} trong một dây bán kính \qty{1.0}{mm} cho \qty{4.00}{T/m}. Mọi từ trường đều có $\nabla \cdot \mathbf{B} = 0$, và trường của một nam châm không có nguồn tại các cực của nó.
- Hai cách lấy nối tiếp các đạo hàm cho kết quả bằng không với mọi trường có đạo hàm cấp hai liên tục: $\nabla \times \nabla f = \mathbf{0}$ và $\nabla \cdot (\nabla \times \mathbf{A}) = 0$. Một lực có rôta không thể có thế năng. Một lực không có rôta thì có thế năng, trong một miền mà mọi vòng kín có thể co lại về một điểm. Divergence của một gradient là toán tử Laplace $\nabla^2 f$, so sánh một giá trị với trung bình của các điểm lân cận: $\bar f - f \approx h^2\,\nabla^2 f/4$ trong mặt phẳng. Tại đỉnh của ngọn đồi tròn của Chương 5 nó là \qty{-3.000e-3}{m^{-1}}.
- Trên một lưới, sai phân trung tâm của bốn điểm lân cận cho divergence và rôta. Sai số giảm theo bình phương của bước, và nó lớn khi một xoáy hay một nam châm chỉ rộng vài điểm lưới. Trên bản đồ OSCAR của dòng Gulf Stream ngày 2 tháng 7 năm 2012, một xoáy có độ xoáy tương đối khoảng \qty{3.3e-5}{s^{-1}}, số Rossby 0,38, và quay một vòng trong 4,4 ngày. Divergence của bản đồ nhỏ hơn rôta 32 lần.
- Một chiếc điện thoại đo trường của một nam châm trên một lưới gồm hai lớp cách nhau \qty{2.0}{cm}. Trong các số đọc mô phỏng của bài thực hành, mỗi số hạng trong ba số hạng của divergence lớn tới \qty{29}{\mu T/cm}. Chúng triệt tiêu nhau, còn lại nhiều nhất 13 phần trăm của số hạng lớn nhất, \qty{-2.0(14)}{\mu T/cm} tại $(12, 0)$, nằm trong sai số của các số đọc và của lưới. Sai số của lưới tăng theo $h^2$ và sai số của các số đọc tăng theo $1/h$, nên bước tốt nhất cân bằng hai sai số này.
- Rôta của một dòng chảy trong mặt phẳng có hai phần, độ cong của các đường dòng và sự thay đổi của tốc độ theo phương ngang qua chúng, $(\nabla \times \mathbf{v})_z = v/R - \partial v/\partial n$. Các đường dòng cong có thể không có rôta, như trong dòng xoáy, và các đường dòng thẳng có thể có rôta, như trong dòng trượt. Một trường có thể có divergence hoặc rôta tại nơi nó bằng không.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\nabla \cdot \mathbf{v}$ | divergence của $\mathbf{v}$ | @sec:dvc-sources |
| $\Delta V$ | thể tích của một hộp nhỏ | @sec:dvc-sources |
| $Q$ | thể tích nước mỗi giây từ một tia nước | @sec:dvc-sources |
| $h$ | độ sâu của một lớp nước mỏng | @sec:dvc-sources |
| $\Gamma$ | lưu số quanh một vòng kín | @sec:dvc-turning |
| $\nabla \times \mathbf{v}$ | rôta của $\mathbf{v}$ | @sec:dvc-turning |
| $\omega$ | tốc độ quay của một bánh xe cánh gạt | @sec:dvc-turning |
| $\boldsymbol{\Omega}$ | vận tốc góc của một chuyển động quay như vật rắn | @sec:dvc-examples |
| $a$ | tốc độ trượt, hoặc bán kính của một lõi | @sec:dvc-examples |
| $\mathbf{J}$ | mật độ dòng điện | @sec:dvc-physics-fields |
| $\mathbf{m}$ | mômen từ của một lưỡng cực | @sec:dvc-physics-fields |
| $\nabla^2 f$ | toán tử Laplace của $f$ | @sec:dvc-identities |
| $\phi$ | thế hấp dẫn, năng lượng trên một đơn vị khối lượng | @sec:dvc-identities |
| $\zeta$ | độ xoáy tương đối, rôta thẳng đứng của một dòng chảy | @sec:dvc-grids |
| $f$ | hai lần thành phần thẳng đứng của sự quay của Trái Đất, $2\Omega\sin\varphi$ | @sec:dvc-grids |
| $w$ | dòng chảy hướng lên | @sec:dvc-grids |
| $R$ | bán kính của chỗ uốn của một đường dòng | @sec:dvc-misconceptions |
