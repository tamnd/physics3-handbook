---
title: Bài tập
source: content/F3-mathematical-methods-for-physics-i/11-eigenvalues/exercises.md
source_hash: "5b9305a4"
translator: agent
reviewed_by: ""
---

## Những hướng không bị quay

::: exercise exr:eig-shear {level=1 kind=computation}
Phép trượt $\mathsf{S} = \begin{pmatrix} 1 & 0{,}5 \\ 0 & 1 \end{pmatrix}$ dời mỗi đường nằm ngang của một tấm cao su sang phải một đoạn bằng nửa độ cao của đường đó so với gốc tọa độ, như trong @fig:eig-exr-shear. (a) Tìm phương trình đặc trưng và các trị riêng. (b) Tìm mọi vectơ riêng. Có bao nhiêu phương không bị đổi? (c) Nhìn hình vẽ, giải thích vì sao không có phương nào khác như vậy, và vì sao điều này không mâu thuẫn với @sec:eig-symmetric.
:::

::: figure fig:eig-exr-shear {fig=f3-11-exr-shear width=0.7}
Phép trượt của @exr:eig-shear tác dụng lên một hình vuông đơn vị và một đường tròn đơn vị. Trục nằm ngang (màu nhấn) vẫn nằm trên đường của nó.
:::

::: exercise exr:eig-rotation-3d {level=2 kind=computation}
(a) Chứng tỏ rằng phép quay $\mathsf{R}_z(\theta)$ của @eq:mtx-rotation-z có vectơ riêng $(0, 0, 1)$ với trị riêng 1, và tìm hai trị riêng còn lại của nó. (b) Ma trận có các hàng $(0, 0, 1)$, $(1, 0, 0)$ và $(0, 1, 0)$ đưa trục $x$ thành trục $y$, trục $y$ thành trục $z$ và trục $z$ thành trục $x$, như trong @fig:eig-exr-rotation-3d. Tìm vectơ riêng với trị riêng 1: đó là trục quay. (c) Một phép quay một góc $\theta$ quanh một trục bất kì có vết $1 + 2\cos\theta$. Tìm góc quay trong (b).
:::

::: figure fig:eig-exr-rotation-3d {fig=f3-11-exr-rotation-3d width=0.7}
Phép quay của @exr:eig-rotation-3d đưa mỗi trục đến trục kế tiếp. Trục quay (màu nhấn) là đường thẳng đi qua gốc tọa độ và $(1, 1, 1)$.
:::

## Các vật liên kết

::: exercise exr:eig-three-masses {level=2 kind=computation}
Ba vật có cùng khối lượng $m$ trên một đường thẳng được nối với nhau và với hai bức tường bằng bốn lò xo $k$, như trong @fig:eig-exr-three-masses. (a) Viết $\mathsf{K}$, và chứng tỏ rằng phương trình đặc trưng của nó là $(2 - \lambda)\big[(2 - \lambda)^2 - 2\big] = 0$, với $\lambda$ tính theo đơn vị $k$. (b) Tìm ba trị riêng và các dạng mode. (c) Cho các tần số dưới dạng bội của $\sqrt{k/m}$, và kiểm tra các trị riêng bằng vết và định thức. (d) Trong mode nào vật ở giữa đứng yên, và vì sao?
:::

::: figure fig:eig-exr-three-masses {fig=f3-11-exr-three-masses width=1}
Ba vật khối lượng $m$ và bốn lò xo $k$ giữa hai bức tường, cho @exr:eig-three-masses, với các độ dịch chuyển $x_1$, $x_2$ và $x_3$.
:::

::: exercise exr:eig-unequal-carts {level=2 kind=computation}
Các xe của @ex:eig-carts được thay đổi: xe bên phải giờ có khối lượng $2m$, như trong @fig:eig-exr-unequal-carts, với $m = \qty{0.50}{kg}$ và $k = \qty{20}{N/m}$. (a) Viết $\det(\mathsf{K} - \omega^2\mathsf{M}) = 0$ thành một phương trình bậc hai theo $u = m\omega^2/k$, và tìm hai tần số. (b) Tìm hai dạng mode. Chúng có vuông góc với nhau không? (c) Chứng tỏ rằng $\mathbf{a}_1^\mathsf{T}\mathsf{M}\,\mathbf{a}_2 = 0$.
:::

::: figure fig:eig-exr-unequal-carts {fig=f3-11-exr-unequal-carts width=1}
Hai xe khối lượng $m$ và $2m$ cùng ba lò xo $k$, cho @exr:eig-unequal-carts.
:::

::: exercise exr:eig-two-floor {level=1 kind=computation}
Một tòa tháp có hai tầng \qty{0.200}{kg} đặt trên các tầng cột \qty{800}{N/m}, như trong @fig:eig-exr-two-floor. (a) Viết $\mathsf{K}/k$ và tìm các trị riêng của nó. (b) Chứng tỏ rằng hai tần số là $\sqrt{k/m}/\varphi$ và $\varphi\sqrt{k/m}$, trong đó $\varphi = (1 + \sqrt{5})/2$ là tỉ lệ vàng, và cho chúng bằng héc. (c) Tìm các dạng mode, và cho biết trong mode nào hai tầng chuyển động ngược chiều nhau.
:::

::: figure fig:eig-exr-two-floor {fig=f3-11-exr-two-floor width=0.6}
Một tòa tháp hai tầng khối lượng $m$ đặt trên các tầng cột có độ cứng $k$, cho @exr:eig-two-floor.
:::

::: exercise exr:eig-beat-design {level=2 kind=estimation}
Bạn muốn hai con lắc dài \qty{1.00}{m} với quả nặng \qty{0.50}{kg} đổi dao động cho nhau sau mỗi \qty{15}{s}, để chu kì phách là \qty{30}{s}. (a) Tìm độ cứng của lò xo liên kết. (b) Hóa ra một sợi dây dài hơn sợi kia \qty{1.0}{cm}. Tìm $\delta$ và $c$ của @eq:eig-detuned, và cho biết sự trao đổi có còn gần như trọn vẹn không. (c) Nhiều nhất là phần $c^2/(c^2 + \delta^2)$ của năng lượng truyền sang quả nặng thứ hai. Hiệu chiều dài của hai sợi dây có thể lớn đến đâu trước khi chỉ còn một nửa năng lượng truyền sang?
:::

## Phân tử và vật rắn

::: exercise exr:eig-co2-isotope {level=2 kind=data}
Trong khí cacbon điôxit tạo từ cacbon-13, $m_\mathrm{C} = \qty{13.003}{u}$, và các lò xo là các lò xo của @ex:eig-co2. (a) Dự đoán số sóng của dao động co giãn phản đối xứng, và so sánh với dải phổ tại \qty{2284.5}{cm^-1} mà Nielsen đo năm 1938 [@nielsen1938]. (b) Dự đoán số sóng của dao động co giãn đối xứng. Vì sao mô hình không cho độ dịch nào? (c) Kết quả của (a) nói gì về giả thiết rằng các lò xo không phụ thuộc vào các khối lượng?
:::

::: exercise exr:eig-plate-square {level=1 kind=computation}
Một tấm phẳng hình vuông \qty{1.0}{kg}, cạnh \qty{0.20}{m}, quay quanh các trục nằm trong mặt phẳng của nó và đi qua một góc, như trong @fig:eig-exr-plate-square. (a) Viết tenxơ quán tính @eq:eig-inertia của nó. (b) Tìm các mômen quán tính chính và các trục quán tính chính. (c) Một trục quán tính chính là đường chéo đi qua góc. Kiểm tra mômen đối với trục này bằng cách so sánh với mômen của một hình vuông đối với một đường thẳng đi qua tâm và nằm trong mặt phẳng của nó, $Ma^2/12$.
:::

::: figure fig:eig-exr-plate-square {fig=f3-11-exr-plate-square width=0.6}
Một tấm phẳng hình vuông quay quanh góc của nó, cho @exr:eig-plate-square, với đường chéo đi qua góc (nét đứt).
:::

## Tính toán

::: exercise exr:eig-go-tower {level=2 kind=computation}
Gói Go `examples/F3/towermodes` tìm các mode của một tòa tháp $n$ tầng giống nhau bằng các phép quay Jacobi, và `numpy.linalg.eigh` làm điều tương tự trong Python. (a) Chạy nó với $n = 3$ cho tòa tháp của @ex:eig-tower, và kiểm tra ba tần số. (b) Chạy nó với $n = 10$ tầng \qty{0.200}{kg} trên các tầng cột \qty{800}{N/m}, và tìm các tỉ số $f_2/f_1$ và $f_3/f_1$. (c) Một bức tường cao chỉ biến dạng do cắt có các tần số mode theo tỉ lệ $1 : 3 : 5$. So sánh với (b), và giải thích vì sao tòa tháp 3 tầng ở xa tỉ lệ đó hơn.
:::

## Thực hành tòa tháp

::: exercise exr:eig-lab-predict {level=1 kind=computation}
Trong @lab:eig-tower, một người đọc tìm được cùng một độ cứng \qty{800(20)}{N/m} cho mỗi tầng cột, với một sai số chung cho cả ba, và cân được mỗi tầng \qty{200}{g}. (a) Từ @ex:eig-tower, hãy cho ba tần số mode cùng độ bất định của chúng. (b) Video cho 4,42; 12,37 và \qty{17.82}{Hz}. Mỗi giá trị cách dự đoán bao nhiêu lần độ bất định? (c) Khối lượng mỗi tầng bằng bao nhiêu thì tần số thấp nhất giảm xuống \qty{4.42}{Hz}? So sánh khối lượng thêm vào với các cột, \qty{7.2}{g} một tầng cột.
:::

::: exercise exr:eig-lab-ratios {level=2 kind=derivation}
(a) Chứng tỏ rằng nếu mọi độ cứng tầng cột của một tòa tháp được nhân với cùng một hệ số $s$ và mọi khối lượng tầng được nhân với cùng một hệ số $\mu$, thì mỗi tần số mode được nhân với $\sqrt{s/\mu}$, và các tỉ số $f_2/f_1$ và $f_3/f_1$ không đổi. (b) Trong @lab:eig-tower, tờ giấy kẻ li đứng hơi lùi sau các vạch dấu, nên mọi độ dịch chuyển đều được đọc lớn hơn \qty{2}{\%}. Điều này ảnh hưởng thế nào tới ba giá trị $k$, tới các tần số của mô hình và tới các tỉ số? (c) Một tòa tháp có các tầng \qty{200}{g} và các tầng cột \qty{800}{N/m}, trừ một tầng cột \qty{880}{N/m}. Bằng một chương trình, hãy tìm các tỉ số với mỗi lựa chọn của tầng cột cứng, và so sánh chúng với 2,802 và 4,049 khi các tầng cột bằng nhau. Các tỉ số đo tới \qty{0.1}{\%} có cho biết tầng cột nào cứng hơn không?
:::

::: exercise exr:eig-lab-shape {level=2 kind=data}
Tracker theo dõi cả ba tầng của @lab:eig-tower, nên mỗi đỉnh có một độ cao trên mỗi tầng. Sau cú gõ vào tầng 3, đỉnh của mode 1 cao 765,2; 1396,6 và \qty{1742.3}{\mu m} trên các tầng 1, 2 và 3. Sau cú gõ vào tầng 1, đỉnh của mode 3 cao 50,5; 65,2 và \qty{30.2}{\mu m}. (a) Chia tỉ lệ mỗi bộ số để phần tử lớn nhất của nó bằng 1, và so sánh với các dạng $\mathbf{a}_1$ và $\mathbf{a}_3$ của @ex:eig-tower. (b) Các độ cao không mang dấu. Làm thế nào để tìm từ video những tầng nào chuyển động ngược nhau trong mode 3? (c) Cửa sổ Hann làm thấp mỗi đỉnh. Vì sao nó không làm thay đổi dạng mode tìm được ở (a)?
:::
