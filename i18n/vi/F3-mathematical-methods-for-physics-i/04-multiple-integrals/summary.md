---
title: Tóm tắt
source: content/F3-mathematical-methods-for-physics-i/04-multiple-integrals/summary.md
source_hash: "cbdac2ea"
translator: agent
reviewed_by: ""
---

- Một tích phân kép cộng một đại lượng trên một miền của mặt phẳng: cắt miền thành các hình chữ nhật nhỏ có diện tích $\mathrm{d}A = \mathrm{d}x\,\mathrm{d}y$, nhân mỗi hình với đại lượng trên một đơn vị diện tích, rồi cộng lại. Khối lượng của một tấm là tích phân của $\sigma$, khối tâm của nó là trung bình của $x$ và $y$ có trọng số $\sigma$, và mômen quán tính của nó là tích phân của $(x^2 + y^2)\sigma$.
- Một tích phân lặp tính từng biến một. Các cận trong có thể phụ thuộc vào biến ngoài; các cận ngoài là các con số. Khi đổi thứ tự, phải đọc lại các cận trên hình vẽ của miền. Đếm ô vuông trên một lưới là cách tính cùng tích phân đó bằng tay.
- Trong tọa độ cực, phần tử diện tích là $r\,\mathrm{d}r\,\mathrm{d}\varphi$, một hộp nhỏ có cạnh dọc theo đường tròn tăng theo $r$. Một đĩa là một chồng các vành có diện tích $2\pi r\,\mathrm{d}r$, và một đĩa đồng chất có $I = \tfrac12 MR^2$, bằng một nửa của vành. Khối tâm của một nửa hình tròn ở $4R/(3\pi)$. Bình phương của tích phân Gauss là một tích phân trên mặt phẳng, và trong tọa độ cực ta tính được ngay: $Q = \sqrt{\pi}\,a$.
- Một tích phân bội ba cộng trên một khối với $\mathrm{d}V = \mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z$. Quy tắc tìm cận vẫn như cũ, sâu thêm một tầng. Khối tâm của một hình nón nằm ở một phần tư chiều cao, và một hình nón đồng chất có $I = \tfrac{3}{10} MR^2$ đối với trục của nó.
- Trong tọa độ trụ $\mathrm{d}V = s\,\mathrm{d}s\,\mathrm{d}\varphi\,\mathrm{d}z$, và trong tọa độ cầu $\mathrm{d}V = r^2\sin\theta\,\mathrm{d}r\,\mathrm{d}\theta\,\mathrm{d}\varphi$; một vật có đối xứng cầu là một chồng các vỏ cầu có thể tích $4\pi r^2\,\mathrm{d}r$. Hệ số $\beta = I/(MR^2)$ bằng 1 với một vành, $\tfrac23$ với một vỏ cầu mỏng, $\tfrac12$ với một đĩa và $\tfrac25$ với một quả cầu.
- Một vật lăn không trượt xuống một con dốc có $a_\mathrm{cm} = g\sin\alpha/(1 + \beta)$. Khối lượng và bán kính triệt tiêu, nên chỉ có cách phân bố khối lượng quyết định cuộc đua. Trên một con dốc $10^\circ$ dài \qty{2.00}{m}, quả cầu mất \qty{1.81}{s}, đĩa \qty{1.88}{s}, vỏ cầu \qty{1.98}{s} và vành \qty{2.17}{s}.
- Mọi phép đổi tọa độ nhân phần tử với độ lớn của Jacobian $J$, diện tích ảnh của một ô đơn vị. Các thừa số $r$, $s$ và $r^2\sin\theta$ là các Jacobian. Một phép kéo giãn theo $a$ và $b$ có $J = ab$, nên một elip có diện tích $\pi ab$.
- Với một khối lượng riêng chỉ phụ thuộc vào $r$, khối lượng của Trái Đất là $\int 4\pi r^2\rho\,\mathrm{d}r$ và mômen quán tính của nó là $\tfrac{8\pi}{3}\int r^4\rho\,\mathrm{d}r$. PREM cho \qty{5.9732e24}{kg} và hệ số 0,3308, và quỹ đạo của các vệ tinh cùng chuyển động quay chậm của trục cho 0,3307. Nếu Trái Đất đồng chất, hệ số sẽ là 0,4. Mô hình hai lớp khớp được cả hai con số khi nhân có khối lượng riêng khoảng \qty{12500}{kg/m^3} và bán kính \qty{3480}{km}.
- Trong bài thực hành, một tấm bìa có vết khoét được treo lần lượt ở ba lỗ. Khi tính khối tâm chính xác, ta coi vết khoét là một nửa hình tròn có khối lượng âm. Trong các số đọc mô phỏng, trung bình các giao điểm của dây dọi nằm cách khối tâm đó không quá \qty{1}{mm}, và kết quả đếm các ô \qty{1}{cm} cũng vậy.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathrm{d}A$ | phần tử diện tích | @sec:mul-double |
| $\sigma$ | khối lượng trên một đơn vị diện tích của một tấm | @sec:mul-double |
| $M$ | khối lượng của một vật | @sec:mul-double |
| $x_\mathrm{cm}$ | tọa độ $x$ của khối tâm | @sec:mul-double |
| $I$ | mômen quán tính đối với một trục | @sec:mul-double |
| $r$ | khoảng cách đến gốc tọa độ, trong mặt phẳng hay trong không gian | @sec:mul-polar |
| $\varphi$ | góc quanh trục $z$ | @sec:mul-polar |
| $\lambda$ | khối lượng trên một đơn vị dài của một vành hay một sợi dây | @sec:mul-polar |
| $Q$ | tích phân của một hàm Gauss trên cả đường thẳng | @sec:mul-polar |
| $R$ | bán kính của một đĩa, một vành, một quả cầu hay Trái Đất | @sec:mul-polar |
| $\rho$ | khối lượng riêng, khối lượng trên một đơn vị thể tích | @sec:mul-triple |
| $\mathrm{d}V$ | phần tử thể tích | @sec:mul-triple |
| $V$ | một thể tích | @sec:mul-triple |
| $s$ | khoảng cách đến trục $z$ | @sec:mul-cylindrical-spherical |
| $\theta$ | góc tính từ trục $+z$ | @sec:mul-cylindrical-spherical |
| $\beta$ | hệ số mômen quán tính, $I/(MR^2)$ | @sec:mul-cylindrical-spherical |
| $a_\mathrm{cm}$ | gia tốc của tâm một vật lăn | @sec:mul-cylindrical-spherical |
| $J$ | Jacobian của một phép đổi tọa độ | @sec:mul-jacobian |
| $u$, $v$ | các tọa độ của một ánh xạ | @sec:mul-jacobian |
| $\xi$, $\eta$ | các tọa độ chia tỉ lệ, không có đơn vị, như $x/a$ và $y/b$ | @sec:mul-jacobian |
