---
title: Những quan niệm sai
source: content/F4-mathematical-methods-for-physics-ii/12-tensors/08-tns-misconceptions.md
source_hash: "cc8a6020"
translator: agent
reviewed_by: ""
---

Người ta thường gặp tenxơ lần đầu dưới dạng một bảng số, và một bảng số dễ sinh ra những thói quen mà vật lí không ủng hộ. Dưới đây là sáu thói quen phổ biến. Mỗi điều đi kèm mục hoặc bài thí nghiệm trả lời nó.

::: misconception mis:tns-any-table (Bảng chín số nào cũng là một tenxơ)
Một tenxơ là một đối tượng duy nhất được nhìn từ nhiều hệ trục, và các bảng của nó trong hai hệ trục phải liên hệ với nhau theo @eq:tns-tensor-rule. Công thức "bình phương vận tốc trên đường chéo, số không ở ngoài" cho một bảng trong mọi hệ trục, nhưng các bảng trong hai hệ trục không khớp với quy tắc, nên nó không phải là tenxơ (@sec:tns-rotations). Một bảng nối hai vectơ trong một định luật đúng với mọi hệ trục, như $\mathsf{I}$, $\sigma_{ij}$ hay $k_{ij}$, bao giờ cũng qua được phép thử.
:::

::: misconception mis:tns-l-along-axis (Mômen động lượng hướng dọc theo trục quay)
$\mathbf{L} = \mathsf{I}\boldsymbol{\omega}$ chỉ cùng hướng với $\boldsymbol{\omega}$ khi vật quay quanh một trục chính. Một quả tạ đôi quay quanh một trục xiên với thanh nối có $\mathbf{L}$ lệch $60^\circ$ so với trục quay, và các ổ trục phải tạo ra một mômen lực để xoay nó vòng quanh (@sec:tns-inertia). Một chiếc điện thoại quay quanh đường chéo của mặt máy có $\mathbf{L}$ lệch $38{,}0^\circ$ so với $\boldsymbol{\omega}$, ngả về phía cạnh ngắn.
:::

::: misconception mis:tns-pressure-vector (Áp suất là một vectơ, vì nó đẩy theo một hướng)
Áp suất không có hướng riêng. Nó là ứng suất $-p\,\delta_{ij}$, cùng một bảng trong mọi hệ trục (@sec:tns-stress). Lực $-p\,\hat{\mathbf{n}}A$ lấy hướng từ mặt mà nó tác dụng lên, vì thế nước trong cốc đè xuống đáy và đẩy ngang vào thành cốc.
:::

::: misconception mis:tns-stress-force (Ứng suất là một lực)
Ứng suất thậm chí không phải là một vectơ. Nó cho lực trên mỗi mét vuông của một mặt, và lực ấy phụ thuộc vào cách mặt được đặt nghiêng, $t_i = \sigma_{ij}n_j$ (@sec:tns-stress). Một thanh bị kéo dọc theo trục chịu $\sigma_0$ trên mặt cắt ngang, nhưng trên mặt cắt nghiêng $45^\circ$ chỉ chịu ứng suất pháp $\sigma_0/2$, kèm một ứng suất tiếp bằng chừng ấy. Mẫu bê tông hình trụ vỡ theo các mặt xiên là vì thế.
:::

::: misconception mis:tns-trace-axes (Các phần tử trên đường chéo của một tenxơ, và tổng của chúng, phụ thuộc vào hệ trục)
Mỗi phần tử trên đường chéo đúng là phụ thuộc vào hệ trục, nhưng tổng của chúng thì không. Vết bằng tổng các giá trị chính, và các giá trị này thuộc về chính vật (@sec:tns-invariants). Mômen quán tính của chiếc điện thoại đối với ba đường thẳng bất kì vuông góc với nhau qua tâm của nó cộng lại luôn bằng \qty{7.69e-4}{kg m^2}, và ứng suất pháp trên hai mặt cắt bất kì vuông góc với nhau qua con bu lông cộng lại luôn bằng \qty{400}{MPa}.
:::

::: misconception mis:tns-pseudo-sign (Giả vectơ là một vectơ bị sai dấu)
Khi quay hệ trục, giả vectơ biến đổi y hệt một vectơ, nên trong mọi hệ trục thuận không có dấu nào sai cả. Chỉ khi qua gương nó mới nhận thêm thừa số $\det\mathsf{R} = -1$ (@sec:tns-invariants). Ảnh của một bánh xe đang quay thật sự quay theo đúng chiều mà thừa số ấy cho biết (@fig:tns-mirror). Giả vectơ là bảng phản đối xứng $a_jb_k - a_kb_j$ được viết bằng ba con số, và tương tác yếu, thứ phân biệt được trái với phải, cho thấy sự khác biệt ấy là vật lí, không phải chuyện ghi chép sổ sách.
:::
