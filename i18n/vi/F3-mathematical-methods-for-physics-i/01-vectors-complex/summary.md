---
title: Tóm tắt
source: content/F3-mathematical-methods-for-physics-i/01-vectors-complex/summary.md
source_hash: "337a6da6"
translator: agent
reviewed_by: ""
---

- Một đại lượng vectơ có độ lớn và hướng, và nó cộng như một độ dịch chuyển: theo quy tắc nối đuôi, hoặc theo quy tắc hình bình hành. Lực, vận tốc và các phép quay nhỏ là các đại lượng vectơ. Các phép quay lớn thì không, vì thứ tự của chúng có ý nghĩa.
- Chọn hai hoặc ba trục vuông góc với nhau, và một vectơ trở thành các thành phần của nó. Các vectơ cộng theo từng thành phần. Độ dài là $\sqrt{a_x^2 + a_y^2 + a_z^2}$, và góc trong mặt phẳng lấy từ $\operatorname{atan2}(a_y, a_x)$, hàm này chọn đúng góc phần tư của mặt phẳng.
- Một vật ở trạng thái cân bằng khi các lực tác dụng lên nó có tổng bằng không. Với các thành phần, đây là một phương trình cho mỗi trục. Hãy chọn các trục phù hợp với bài toán, chẳng hạn dọc theo và vuông góc với một mặt dốc.
- Tích vô hướng $\mathbf{a} \cdot \mathbf{b} = ab\cos\theta = a_x b_x + a_y b_y + a_z b_z$ là một con số. Nó cho công $\mathbf{F} \cdot \mathbf{d}$, góc giữa hai vectơ và thành phần của một vectơ theo một vectơ đơn vị. Hai vectơ vuông góc với nhau khi tích vô hướng của chúng bằng không.
- Tích có hướng $\mathbf{a} \times \mathbf{b}$ là một vectơ vuông góc với cả hai, có độ dài $ab\sin\theta$, bằng diện tích của hình bình hành mà chúng tạo thành. Quy tắc bàn tay phải xác định hướng của nó, và $\mathbf{b} \times \mathbf{a} = -\mathbf{a} \times \mathbf{b}$. Nó cho mômen lực $\mathbf{r} \times \mathbf{F}$, lực từ $q\mathbf{v} \times \mathbf{B}$ và vận tốc $\boldsymbol{\omega} \times \mathbf{r}$ của một điểm trên một vật đang quay.
- Tích hỗn tạp $\mathbf{c} \cdot (\mathbf{a} \times \mathbf{b})$ là thể tích của hình hộp có ba cạnh đó, kèm theo một dấu. Nó bằng không khi ba vectơ nằm trong một mặt phẳng.
- Với Trái Đất trên quỹ đạo của nó, $\mathbf{h} = \mathbf{r} \times \mathbf{v}$ giữ nguyên đến 2 phần $10^5$ trong suốt năm, theo số liệu của JPL Horizons. Độ dài không đổi của nó là định luật thứ hai của Kepler.
- Một số phức $z = x + iy$, với $i^2 = -1$, là một điểm của mặt phẳng và một mũi tên từ gốc tọa độ. Các số phức cộng như các vectơ. Ở dạng lượng giác $z = re^{i\varphi}$, với $e^{i\varphi} = \cos\varphi + i\sin\varphi$, phép nhân nhân các độ dài và cộng các góc. Nhân với $e^{i\varphi}$ quay một mũi tên một góc $\varphi$.
- Biểu diễn phức viết một dao động $A\cos(\omega t - \varphi)$ thành phần thực của $\tilde{x}e^{i\omega t}$, với $\tilde{x} = Ae^{-i\varphi}$: một mũi tên quay với tốc độ $\omega$. Các dao động cùng tần số cộng với nhau như các biên độ phức của chúng cộng với nhau. Một đạo hàm theo thời gian nhân $\tilde{x}$ với $i\omega$. Hãy lấy phần thực ở cuối cùng, và với tích của hai dao động, hãy lấy các phần thực trước.
- Gia tốc kế của một điện thoại đứng yên đọc một vectơ có độ dài $g$ theo các trục của chính nó. Trong bài thực hành, độ dài của năm số đọc khớp nhau với sai lệch khoảng 1 phần trăm, và các góc tính từ tích vô hướng khớp với thước đo góc với sai lệch $0{,}5^\circ$. Một hệ số tỉ lệ và một độ lệch cho mỗi trục, tìm từ các số đọc với điện thoại đặt ngửa và đặt úp, loại bỏ phần lớn sai số.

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
