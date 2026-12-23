---
title: Tóm tắt
source: content/F3-mathematical-methods-for-physics-i/05-gradient/summary.md
source_hash: "c7b38d58"
translator: agent
reviewed_by: ""
---

- Trường vô hướng có giá trị là một con số tại mỗi điểm, như nhiệt độ trong phòng, áp suất không khí hay độ cao mặt đất. Hãy vẽ nó thành bản đồ đồng mức: các đường nối những điểm có cùng giá trị, và nằm sát nhau ở nơi trường thay đổi nhanh. Trong không gian ba chiều, các đường này trở thành các mặt mức.
- Đạo hàm riêng là độ dốc của trường theo một trục, khi các tọa độ khác giữ cố định. Đơn vị của nó là đơn vị của trường chia cho mét.
- Trường vectơ có giá trị là một mũi tên tại mỗi điểm, như gió, dòng nước sông hay trọng trường. Hãy vẽ nó bằng các mũi tên trên một lưới, hoặc bằng các đường sức chạy dọc theo các mũi tên. Đường sức không phải là quỹ đạo của một vật: trọng trường cho biết gia tốc, không phải vận tốc.
- Gradient $\nabla f = (\partial f/\partial x)\,\hat{\mathbf{x}} + (\partial f/\partial y)\,\hat{\mathbf{y}} + (\partial f/\partial z)\,\hat{\mathbf{z}}$ cho độ thay đổi trên một bước nhỏ, $\mathrm{d}f = \nabla f \cdot \mathrm{d}\mathbf{r}$. Gradient chỉ hướng tăng nhanh nhất, có độ dài bằng tốc độ tăng đó, và vuông góc với các đường đồng mức. Trên ngọn đồi tròn ở @sec:grd-gradient, tại một điểm cách đỉnh \qty{361}{m}, độ dốc lớn nhất là 0,24, hướng thẳng về đỉnh.
- Nhiệt truyền ngược chiều gradient nhiệt độ: $\mathbf{q} = -\lambda \nabla T$. Bức tường nét đứt dày \qty{0.25}{m}, hai mặt chênh nhau \qty{16}{K}, mất \qty{44.8}{W} qua mỗi mét vuông.
- Đạo hàm theo hướng $D_{\hat{\mathbf{u}}} f = \hat{\mathbf{u}} \cdot \nabla f = \lvert \nabla f \rvert \cos\theta$ là độ dốc của trường theo hướng $\hat{\mathbf{u}}$. Một lối đi bộ có độ dốc $G$ trên sườn đồi hợp với đường dốc nhất một góc $\theta$, với $\cos\theta = G/\lvert \nabla h \rvert$. Số chỉ của một đầu dò chuyển động với vận tốc $\mathbf{v}$ thay đổi với tốc độ $\nabla f \cdot \mathbf{v}$.
- Lực có thế năng bằng gradient của thế năng, lấy dấu trừ: $\mathbf{F} = -\nabla U$. Từ $U = mgz$ ta được trọng lực, từ $U = -GMm/r$ ta được định luật hấp dẫn, và từ $U = \tfrac12 k(x^2 + y^2)$ ta được định luật Hooke theo hai hướng. Áp suất trong chất lưu đẩy mỗi thể tích nhỏ với lực $-\nabla p\,\mathrm{d}V$, nên trong không khí lặng $\partial p/\partial z = -\rho g$.
- Gradient của một lưới độ cao được tính bằng sai phân trung tâm từ các điểm kề bên. Bước càng dài thì sai số cắt cụt càng tăng, còn ảnh hưởng của sai số độ cao càng giảm. Một giá trị dốc bất thường, đứng lẻ loi, thường là nhiễu. Trên lưới SRTM của Núi Bà Đen, một điểm cách đỉnh \qty{371}{m} về phía nam có độ dốc lớn nhất 0,457, ứng với góc $24{,}5^\circ$.
- Trong không khí đứng yên, áp suất giảm khi lên cao: $\mathrm{d}p/\mathrm{d}z = -\rho g$. Trong @lab:grd-stairwell, từ số đọc mô phỏng của khí áp kế điện thoại trên sáu chiếu nghỉ, ta được hệ số góc \qty{-11.71(3)}{Pa/m} và khối lượng riêng của không khí \qty{1.194(8)}{kg/m^3}. Độ chính xác của kết quả bị giới hạn bởi độ cao bậc thang, không phải bởi khí áp kế.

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
| $G$ | độ dốc của một lối đi bộ | @sec:grd-directional |
| $U$ | thế năng | @sec:grd-force-potential |
| $k$ | độ cứng của lò xo | @sec:grd-force-potential |
| $\rho$ | khối lượng riêng | @sec:grd-force-potential |
| $\Delta x$ | bước của một lưới từ tây sang đông | @sec:grd-maps |
| $\Delta y$ | bước của một lưới từ nam lên bắc | @sec:grd-maps |
