---
title: Tóm tắt
source: content/F3-mathematical-methods-for-physics-i/07-line-surface/summary.md
source_hash: "91b621ff"
translator: agent
reviewed_by: ""
---

- Công của một lực dọc theo một đường đi là tổng của $\mathbf{F} \cdot \Delta\boldsymbol{\ell}$ trên các bước nhỏ, và ở giới hạn là tích phân đường $\int_C \mathbf{F} \cdot \mathrm{d}\boldsymbol{\ell}$. Chỉ thành phần của lực dọc theo đường đi được tính.
- Để tính một tích phân đường, hãy viết đường đi dưới dạng $\mathbf{r}(t)$. Khi đó $\mathrm{d}\boldsymbol{\ell} = \mathbf{r}'(t)\,\mathrm{d}t$, và tích phân đường trở thành một tích phân thông thường theo $t$. Kết quả không phụ thuộc vào tốc độ của $\mathbf{r}(t)$ dọc theo đường đi, nhưng đổi dấu khi bạn đi theo chiều ngược lại.
- Trọng lực sinh công $-mg\,\Delta z$ trên mọi đường đi. Với một người đi bộ \qty{70}{kg} leo lên \qty{120}{m}, công này là \qty{-82.4}{kJ} trên cả tuyến dốc lẫn tuyến thoải. Công của lực ma sát phụ thuộc vào đường đi. Với một cái hộp \qty{20}{kg}, ma sát lấy đi \qty{294}{J} trên đường thẳng dài \qty{5.0}{m}, và \qty{412}{J} trên đường dọc theo các bức tường.
- Với một gradient, $\int_C \nabla\varphi \cdot \mathrm{d}\boldsymbol{\ell} = \varphi(\mathrm{B}) - \varphi(\mathrm{A})$. Đây là tính độc lập với đường đi, và tích phân đường quanh mọi đường đi kín bằng không. Một lực $\mathbf{F} = -\nabla U$ sinh công $U(\mathrm{A}) - U(\mathrm{B})$.
- Trong mặt phẳng, một trường có các đạo hàm liên tục qua được phép thử $\partial F_y/\partial x - \partial F_x/\partial y = 0$ nếu nó là một gradient. Trên một miền không có lỗ, phép thử cũng là điều kiện đủ. Trường của @eq:lsi-wire-field qua được phép thử tại mọi điểm trừ gốc tọa độ, nhưng vẫn cho $2\pi$ quanh một vòng bao quanh gốc.
- Lưu số của trường là tích phân đường của nó quanh một vòng kín. Nước trà quay với \qty{3.0}{rad/s} trong một cái cốc bán kính \qty{4.0}{cm} có lưu số \qty{0.0302}{m^2/s} quanh thành cốc. Quanh một dây dẫn dài, $\oint \mathbf{B} \cdot \mathrm{d}\boldsymbol{\ell} = \mu_0 I$ với mọi vòng đi quanh nó một lần, và \qty{10}{A} cho \qty{4.00e-5}{T} ở \qty{5.0}{cm}.
- Thông lượng của trường qua một mặt là $\int_S \mathbf{F} \cdot \hat{\mathbf{n}}\,\mathrm{d}A$. Với một mặt phẳng trong một trường đều, nó bằng $FA\cos\theta$: một tấm lưới \qty{0.15}{m^2} trong một con suối \qty{0.40}{m/s} cho đi qua \qty{0.060}{m^3/s} khi quay mặt về phía dòng chảy và một nửa lượng đó ở $60^\circ$. Lựa chọn $\hat{\mathbf{n}}$ quyết định dấu.
- Trên một mặt trụ $\mathrm{d}\mathbf{A} = \hat{\mathbf{s}}\,s\,\mathrm{d}\varphi\,\mathrm{d}z$, và trên một mặt cầu $\mathrm{d}\mathbf{A} = \hat{\mathbf{r}}\,r^2\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi$. Thông lượng của một điện tích điểm ra khỏi mọi mặt kín bao quanh nó là $q/\varepsilon_0$, bằng \qty{112.9}{N m^2/C} với \qty{1.0}{nC}, và bằng không nếu điện tích ở bên ngoài.
- Một chiếc ô hứng nhiều mưa nhất khi quay mặt về phía mưa tới bạn. Nếu bạn đi với tốc độ \qty{2.0}{m/s} trong mưa rơi với tốc độ \qty{6.0}{m/s}, góc nghiêng tốt nhất là $18{,}4^\circ$ về phía trước.
- Chiều dài của một vết đường đi gồm các điểm định vị là tổng của các bước. Trong chuyến đi bộ mô phỏng của chương, nhiễu của các điểm định vị làm chiều dài thành \qty{3.14}{km} thay vì \qty{2.98}{km}, dư 5,2 phần trăm, và bước càng ngắn thì càng sai. Trong công của trọng lực, nhiễu ở giữa hai đầu triệt tiêu: các độ cao thật và các độ cao có nhiễu đều cho \qty{-640}{kJ}.
- Trong @lab:lsi-two-routes, các số đọc mô phỏng của khí áp kế trên điện thoại cho đỉnh đồi cao hơn chân đồi \qty{23.96}{m} khi đi theo các bậc thang dài \qty{62}{m}, và \qty{24.03}{m} khi đi theo lối đi dài \qty{360}{m}. Hiệu, \qty{0.07(11)}{m}, nằm trong phạm vi nhiễu, và công của trọng lực lên một người đi bộ \qty{60}{kg} là \qty{-14.1}{kJ} trên cả hai tuyến đường.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $C$ | một đường đi, hay một đường cong | @sec:lsi-work |
| $\mathrm{d}\boldsymbol{\ell}$ | một bước nhỏ dọc theo một đường đi | @sec:lsi-work |
| $\mathbf{r}(t)$ | một đường đi viết theo tham số $t$ | @sec:lsi-work |
| $\mathbf{r}'(t)$ | vận tốc dọc theo đường đi | @sec:lsi-work |
| $W$ | công của một lực | @sec:lsi-work |
| $\mu$ | hệ số ma sát | @sec:lsi-work |
| $\varphi$ | một thế, với $\mathbf{F} = \nabla\varphi$ | @sec:lsi-conservative |
| $U$ | một thế năng, với $\mathbf{F} = -\nabla U$ | @sec:lsi-conservative |
| $\oint_C$ | tích phân quanh một đường đi kín | @sec:lsi-conservative |
| $\Gamma$ | lưu số | @sec:lsi-circulation |
| $\omega$ | tốc độ góc | @sec:lsi-circulation |
| $\mathbf{B}$ | từ trường | @sec:lsi-circulation |
| $I$ | dòng điện trong một dây dẫn | @sec:lsi-circulation |
| $\mu_0$ | hằng số từ | @sec:lsi-circulation |
| $\Phi$ | thông lượng qua một mặt | @sec:lsi-flux |
| $\hat{\mathbf{n}}$ | pháp tuyến đơn vị của một mặt | @sec:lsi-flux |
| $\mathrm{d}\mathbf{A}$ | phần tử diện tích vectơ, $\hat{\mathbf{n}}\,\mathrm{d}A$ | @sec:lsi-flux |
| $S$ | một mặt | @sec:lsi-flux |
| $\mathbf{E}$ | điện trường | @sec:lsi-flux |
| $\varepsilon_0$ | hằng số điện | @sec:lsi-curved |
| $Q$ | điện tích bên trong một mặt kín | @sec:lsi-curved |
| $c$ | thể tích mưa trên một đơn vị thể tích không khí | @sec:lsi-curved |
| $\boldsymbol{\delta}$ | sai số của một bước giữa hai điểm định vị | @sec:lsi-paths-data |
| $\sigma_\delta$ | độ lệch chuẩn của mỗi phần của $\boldsymbol{\delta}$ | @sec:lsi-paths-data |
