---
title: Tóm tắt
source: content/F3-mathematical-methods-for-physics-i/01-vectors-complex/summary.md
source_hash: "337a6da6"
translator: agent
reviewed_by: ""
---

- Một đại lượng vectơ có độ lớn và hướng, và cộng theo cách của độ dịch chuyển: theo quy tắc nối đuôi, hoặc theo quy tắc hình bình hành. Lực, vận tốc và các phép quay nhỏ là các đại lượng vectơ. Các phép quay lớn thì không, vì kết quả phụ thuộc vào thứ tự.
- Khi đã chọn hai hoặc ba trục vuông góc với nhau, ta viết một vectơ bằng các thành phần, và cộng các vectơ theo từng thành phần. Độ dài là $\sqrt{a_x^2 + a_y^2 + a_z^2}$, và góc trong mặt phẳng lấy từ $\operatorname{atan2}(a_y, a_x)$, hàm này chọn đúng góc phần tư của mặt phẳng.
- Một vật ở trạng thái cân bằng khi các lực tác dụng lên nó có tổng bằng không. Viết theo các thành phần, mỗi trục có một phương trình. Hãy chọn các trục phù hợp với bài toán, chẳng hạn dọc theo và vuông góc với một mặt dốc.
- Tích vô hướng $\mathbf{a} \cdot \mathbf{b} = ab\cos\theta = a_x b_x + a_y b_y + a_z b_z$ là một con số. Nhờ tích vô hướng ta tính được công $\mathbf{F} \cdot \mathbf{d}$, góc giữa hai vectơ và thành phần của một vectơ theo một vectơ đơn vị. Hai vectơ vuông góc với nhau khi tích vô hướng của chúng bằng không.
- Tích có hướng $\mathbf{a} \times \mathbf{b}$ là một vectơ vuông góc với cả hai, có độ dài $ab\sin\theta$, bằng diện tích của hình bình hành mà chúng tạo thành. Quy tắc bàn tay phải xác định hướng của tích, và $\mathbf{b} \times \mathbf{a} = -\mathbf{a} \times \mathbf{b}$. Dùng tích có hướng, ta viết được mômen lực $\mathbf{r} \times \mathbf{F}$, lực từ $q\mathbf{v} \times \mathbf{B}$ và vận tốc $\boldsymbol{\omega} \times \mathbf{r}$ của một điểm trên một vật đang quay.
- Tích hỗn tạp $\mathbf{c} \cdot (\mathbf{a} \times \mathbf{b})$ là thể tích của hình hộp có ba cạnh đó, kèm theo một dấu. Tích này bằng không khi ba vectơ nằm trong một mặt phẳng.
- Theo số liệu của JPL Horizons, khi Trái Đất đi trên quỹ đạo, $\mathbf{h} = \mathbf{r} \times \mathbf{v}$ giữ nguyên trong suốt năm, sai khác không quá 2 phần $10^5$. Việc độ dài đó không đổi chính là định luật thứ hai của Kepler.
- Một số phức $z = x + iy$, với $i^2 = -1$, là một điểm của mặt phẳng và một mũi tên từ gốc tọa độ. Các số phức cộng như vectơ. Ở dạng mũ $z = re^{i\varphi}$, với $e^{i\varphi} = \cos\varphi + i\sin\varphi$, nhân hai số phức là nhân các độ dài và cộng các góc. Nhân với $e^{i\varphi}$ là quay mũi tên một góc $\varphi$.
- Biểu diễn phức viết một dao động $A\cos(\omega t - \varphi)$ thành phần thực của $\tilde{x}e^{i\omega t}$, với $\tilde{x} = Ae^{-i\varphi}$: một mũi tên quay với tốc độ $\omega$. Muốn cộng các dao động cùng tần số, ta cộng các biên độ phức. Lấy đạo hàm theo thời gian là nhân $\tilde{x}$ với $i\omega$. Hãy lấy phần thực ở bước cuối cùng; riêng với tích của hai dao động, hãy lấy các phần thực trước.
- Gia tốc kế của một điện thoại đứng yên cho số đọc là một vectơ có độ dài $g$, viết theo các trục của điện thoại. Trong bài thực hành, độ dài của năm số đọc khớp nhau với sai lệch khoảng 1 phần trăm, và các góc tính từ tích vô hướng khớp với thước đo góc với sai lệch $0{,}5^\circ$. Với mỗi trục, có thể tìm một hệ số tỉ lệ và một độ lệch từ hai số đọc, khi điện thoại đặt ngửa và đặt úp, và nhờ đó loại bỏ phần lớn sai số.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathbf{a}$, $\lvert \mathbf{a} \rvert$, $a$ | một vectơ, và độ dài của nó | @sec:vec-adding |
| $\hat{\mathbf{x}}$, $\hat{\mathbf{y}}$, $\hat{\mathbf{z}}$ | các vectơ đơn vị theo các trục | @sec:vec-adding |
| $a_x$, $a_y$, $a_z$ | các thành phần của $\mathbf{a}$ | @sec:vec-adding |
| $\theta$ | góc của một vectơ tính từ trục $+x$, hoặc góc giữa hai vectơ | @sec:vec-adding |
| $\mathbf{a} \cdot \mathbf{b}$ | tích vô hướng | @sec:vec-dot-product |
| $\hat{\mathbf{u}}$ | một vectơ đơn vị | @sec:vec-dot-product |
| $a_u$ | thành phần của $\mathbf{a}$ theo $\hat{\mathbf{u}}$ | @sec:vec-dot-product |
| $\mathbf{a} \times \mathbf{b}$ | tích có hướng | @sec:vec-cross-product |
| $\boldsymbol{\tau}$ | mômen lực | @sec:vec-cross-product |
| $\cos\alpha$, $\cos\beta$, $\cos\gamma$ | các côsin chỉ phương | @sec:vec-three-dimensions |
| $\boldsymbol{\omega}$ | vận tốc góc | @sec:vec-three-dimensions |
| $\lambda$ | vĩ độ | @sec:vec-three-dimensions |
| $\mathbf{h}$ | mômen động lượng trên một đơn vị khối lượng, $\mathbf{r} \times \mathbf{v}$ | @sec:vec-three-dimensions |
| $i$ | đơn vị ảo, $i^2 = -1$ | @sec:vec-complex |
| $z$, $\bar{z}$ | một số phức, và số phức liên hợp của nó | @sec:vec-complex |
| $r$, $\varphi$ | môđun và acgumen của $z$ | @sec:vec-complex |
| $\omega$ | tần số góc | @sec:vec-oscillations |
| $A$ | biên độ | @sec:vec-oscillations |
| $\tilde{x}$ | biên độ phức | @sec:vec-oscillations |
