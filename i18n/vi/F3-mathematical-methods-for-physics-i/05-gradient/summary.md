---
title: Tóm tắt
source: content/F3-mathematical-methods-for-physics-i/05-gradient/summary.md
source_hash: "ca7dd60f"
translator: agent
reviewed_by: ""
---

- Một trường vô hướng cho một con số tại mỗi điểm, như nhiệt độ của một căn phòng, áp suất của không khí hay độ cao của mặt đất. Hãy vẽ nó thành một bản đồ đường đồng mức: các đường nối các điểm có cùng giá trị, và chúng nằm sát nhau ở nơi trường thay đổi nhanh. Trong không gian, các đường trở thành các mặt mức.
- Một đạo hàm riêng là độ dốc của một trường theo một trục, với các tọa độ khác giữ cố định. Đơn vị của nó là đơn vị của trường trên mét.
- Một trường vectơ cho một mũi tên tại mỗi điểm, như gió, dòng chảy của một con sông hay trọng trường. Hãy vẽ nó thành các mũi tên trên một lưới, hoặc thành các đường sức chạy dọc theo các mũi tên. Một đường sức không phải là quỹ đạo của một vật: trọng trường cho một gia tốc, không phải một vận tốc.
- Gradient $\nabla f = (\partial f/\partial x)\,\hat{\mathbf{x}} + (\partial f/\partial y)\,\hat{\mathbf{y}} + (\partial f/\partial z)\,\hat{\mathbf{z}}$ cho độ thay đổi trên một bước nhỏ, $\mathrm{d}f = \nabla f \cdot \mathrm{d}\mathbf{r}$. Nó hướng theo chiều tăng nhanh nhất, độ dài của nó là tốc độ tăng đó, và nó cắt các đường đồng mức theo một góc vuông. Trên ngọn đồi tròn của chương, tại một điểm cách đỉnh \qty{361}{m}, độ dốc lớn nhất là 0,24, hướng thẳng về đỉnh.
- Nhiệt truyền xuôi theo chiều giảm của gradient nhiệt độ: $\mathbf{q} = -\lambda \nabla T$. Một bức tường gạch dày \qty{0.25}{m} với chênh lệch \qty{16}{K} giữa hai mặt mất \qty{44.8}{W} qua mỗi mét vuông.
- Đạo hàm theo hướng $D_{\hat{\mathbf{u}}} f = \hat{\mathbf{u}} \cdot \nabla f = \lvert \nabla f \rvert \cos\theta$ là độ dốc của trường theo hướng $\hat{\mathbf{u}}$. Một lối mòn có độ dốc $G$ cắt ngang một sườn đồi theo góc $\theta$ so với đường dốc nhất, với $\cos\theta = G/\lvert \nabla h \rvert$. Một đầu dò chuyển động với vận tốc $\mathbf{v}$ đọc được một độ thay đổi với tốc độ $\nabla f \cdot \mathbf{v}$.
- Một lực suy ra từ thế năng bằng trừ gradient của thế năng của nó, $\mathbf{F} = -\nabla U$. Từ $U = mgz$ nó cho trọng lượng, từ $U = -GMm/r$ cho định luật hấp dẫn, và từ $U = \tfrac12 k(x^2 + y^2)$ cho định luật Hooke theo hai hướng. Áp suất của một chất lưu đẩy mỗi thể tích nhỏ với lực $-\nabla p\,\mathrm{d}V$, nên trong không khí lặng $\partial p/\partial z = -\rho g$.
- Gradient của một lưới độ cao được tính bằng sai phân trung tâm của các điểm kề bên. Sai số cắt cụt tăng theo bước, và các sai số của độ cao giảm theo bước, nên một giá trị dốc đơn lẻ thường là nhiễu. Trên lưới SRTM của Núi Bà Đen, một điểm cách đỉnh \qty{371}{m} về phía nam có độ dốc lớn nhất 0,457, ứng với góc $24{,}5^\circ$.
- Trong không khí đứng yên, áp suất giảm theo chiều lên với $\mathrm{d}p/\mathrm{d}z = -\rho g$. Trong @lab:grd-stairwell, các số đọc mô phỏng của một phong vũ biểu điện thoại trên sáu chiếu nghỉ cho hệ số góc \qty{-11.71(3)}{Pa/m} và khối lượng riêng của không khí \qty{1.194(8)}{kg/m^3}. Độ cao của các bậc, không phải phong vũ biểu, giới hạn kết quả.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $T$ | nhiệt độ | @sec:grd-scalar-fields |
| $p$ | áp suất | @sec:grd-scalar-fields |
| $h$ | độ cao của mặt đất | @sec:grd-scalar-fields |
| $w$ | độ rộng của một ngọn đồi | @sec:grd-scalar-fields |
| $\partial f/\partial x$ | đạo hàm riêng của $f$ theo $x$ | @sec:grd-scalar-fields |
| $\mathbf{v}(x, y)$ | một trường vectơ, như vận tốc của một dòng chảy | @sec:grd-vector-fields |
| $\mathbf{g}$ | trọng trường | @sec:grd-vector-fields |
| $\nabla f$ | gradient của $f$ | @sec:grd-gradient |
| $\mathrm{d}\mathbf{r}$ | một bước nhỏ | @sec:grd-gradient |
| $\mathbf{q}$ | mật độ dòng nhiệt | @sec:grd-gradient |
| $\lambda$ | hệ số dẫn nhiệt | @sec:grd-gradient |
| $\hat{\mathbf{u}}$ | vectơ đơn vị của một hướng | @sec:grd-directional |
| $D_{\hat{\mathbf{u}}} f$ | đạo hàm theo hướng của $f$ theo $\hat{\mathbf{u}}$ | @sec:grd-directional |
| $G$ | độ dốc của một lối mòn | @sec:grd-directional |
| $U$ | thế năng | @sec:grd-force-potential |
| $k$ | độ cứng của lò xo | @sec:grd-force-potential |
| $\rho$ | khối lượng riêng | @sec:grd-force-potential |
| $\Delta x$ | bước của một lưới từ tây sang đông | @sec:grd-maps |
| $\Delta y$ | bước của một lưới từ nam lên bắc | @sec:grd-maps |
