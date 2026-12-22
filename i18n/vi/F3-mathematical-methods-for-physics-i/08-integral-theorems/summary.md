---
title: Tóm tắt
source: content/F3-mathematical-methods-for-physics-i/08-integral-theorems/summary.md
source_hash: "7b2aeef8"
translator: agent
reviewed_by: ""
---

- Thông lượng của một trường ra khỏi một hộp nhỏ bằng divergence của nó nhân với thể tích của hộp. Các hộp có chung một mặt triệt tiêu thông lượng qua mặt đó. Vậy thông lượng ra khỏi một mặt kín $S$ bằng tích phân của $\nabla\cdot\mathbf{F}$ trên miền $V$ bên trong: đó là định lí divergence. Định lí cần một miền bị chặn, một mặt kín trơn từng mảnh với pháp tuyến hướng ra ngoài, và một trường có các đạo hàm cấp một liên tục trên miền và trên mặt của nó. Trên hình lập phương đơn vị, trường $x^2\,\hat{\mathbf{x}} + xy\,\hat{\mathbf{y}} + z\,\hat{\mathbf{z}}$ cho $\tfrac52$ theo cả hai cách.
- Với $\mathbf{F} = \mathbf{r}$, divergence bằng 3, nên một thể tích bằng một phần ba thông lượng của $\mathbf{r}$ ra khỏi mặt của nó. Theo cách này, một lon nước giải khát bán kính \qty{3.3}{cm} và chiều cao \qty{12.2}{cm} có thể tích \qty{4.174e-4}{m^3}, bằng $\pi a^2 h$.
- Trường $\mathbf{r}/r^3$ có divergence bằng không ở xa gốc và có thông lượng $4\pi$ ra khỏi mọi mặt kín bao quanh gốc. Định lí không áp dụng được ở đó, vì trường không xác định tại gốc. Một mặt để gốc ở bên ngoài có thông lượng bằng không.
- Thông lượng của trường của một điện tích điểm qua một mảnh bằng $q/(4\pi\varepsilon_0)$ nhân với góc khối của mảnh. Mọi mặt kín bao quanh điện tích đều nhìn thấy góc khối $4\pi$, điều này cho định luật Gauss, $\oint_S \mathbf{E}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = Q_\text{enc}/\varepsilon_0$. Định lí divergence biến nó thành $\nabla\cdot\mathbf{E} = \rho_q/\varepsilon_0$ ở nơi trường trơn. Một quả cầu bán kính \qty{0.10}{m} với \qty{5.0}{nC} phân bố đều có \qty{4494}{N/C} tại bề mặt và một nửa giá trị đó ở nửa bán kính.
- Trọng trường tuân theo cùng định luật đó với $-4\pi G$ thay cho $1/\varepsilon_0$: $\oint_S \mathbf{g}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = -4\pi G M_\text{enc}$. Một Trái Đất đồng chất sẽ có \qty{9.820}{m/s^2} tại bề mặt và một nửa giá trị đó ở nửa đường tới tâm. PREM đặt \qty{1.940e24}{kg} bên trong nhân, điều này cho \qty{10.69}{m/s^2} ở mặt ngoài của nhân, gấp đôi giá trị của Trái Đất đồng chất ở đó.
- Khối lượng trong một miền chỉ thay đổi bởi lượng chảy qua mặt của miền. Định lí divergence biến điều này thành phương trình liên tục, $\partial\rho/\partial t + \nabla\cdot(\rho\mathbf{v}) = 0$, và điều tương tự đúng với điện tích, với $\rho_q$ và $\mathbf{J}$. Trong một dòng chảy ổn định, $\dot{m} = \rho v A$ như nhau tại mọi mặt cắt của một ống: \qty{0.1414}{kg/s} không khí đạt \qty{129.6}{m/s} ở một chỗ thắt \qty{3.5}{cm}. Tại một nút của các dây dẫn, tổng các dòng điện đi vào bằng tổng các dòng điện đi ra.
- Lưu số của một trường quanh một vòng nhỏ bằng rôta của nó nhân với diện tích, và các vòng có chung một cạnh triệt tiêu lưu số dọc theo cạnh đó. Trong mặt phẳng, điều này cho định lí Green. Một diện tích bằng một nửa lưu số của $x\,\mathrm{d}y - y\,\mathrm{d}x$ quanh biên của nó, đi theo chiều ngược chiều kim đồng hồ, đó là cách một diện tích kế hoạt động.
- Định lí Stokes nói rằng lưu số quanh một đường cong kín $C$ bằng thông lượng của rôta qua mọi mặt định hướng $S$ có $C$ làm biên. Trường phải có các đạo hàm bậc nhất liên tục trên $S$ và $C$. Pháp tuyến và chiều dọc theo $C$ tuân theo quy tắc bàn tay phải. Hai mặt có cùng một biên có cùng thông lượng của rôta, vì một rôta có divergence bằng không. Một mâm quay bán kính \qty{0.15}{m} quay 33⅓ vòng mỗi phút có lưu số \qty{0.4935}{m^2/s} tại vành.
- Định luật Faraday, và định luật Ampère cho dòng điện không đổi, đều có một dạng tích phân, quanh một vòng, và một dạng vi phân, tại một điểm, và định lí Stokes biến dạng này thành dạng kia. Một từ trường tăng với tốc độ \qty{0.50}{T/s} bên trong một ống dây dài tạo ra \qty{0.010}{V/m} tại \qty{4.0}{cm} tính từ trục của nó. Một dây dẫn mang \qty{10}{A} có \qty{4.00e-5}{T} tại \qty{5.0}{cm}, dù dòng điện phân bố thế nào ở bên trong dây, nếu sự phân bố có tính đối xứng trụ. Trường $(-y, x)/(x^2 + y^2)$ có rôta bằng không ở xa trục nhưng có lưu số $2\pi$ quanh trục, vì mọi mặt có vòng làm biên đều bị trục cắt qua.
- Từ trường có thông lượng bằng không ra khỏi mọi mặt kín, và $\nabla\cdot\mathbf{B} = 0$. Trên mặt cầu của Mô hình Từ trường Thế giới năm 2025, trường đi ra khỏi các ô với thông lượng \qty{7.8555e9}{Wb}, phần lớn các ô đó ở nửa nam. Cùng thông lượng đó đi vào qua các ô còn lại, và thông lượng tổng giảm tới không khi lưới mịn dần.
- Trong @lab:ith-magnet-box, từ kế của một điện thoại đọc từ trường của một nam châm trong một hộp tại 150 điểm trên các mặt của hộp (số đọc mô phỏng). Từ thông tổng là \qty{-0.013(61)}{\mu Wb}, bằng không trong phạm vi độ bất định của nó, trong khi riêng mặt đáy có \qty{-1.273(36)}{\mu Wb}. Vị trí của cảm biến, không phải nhiễu của nó, giới hạn kết quả. Hộp kiểm tra dạng tích phân của định luật, không kiểm tra định luật tại một điểm.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\oint_S$ | một tích phân trên một mặt kín $S$ | @sec:ith-gauss-theorem |
| $\hat{\mathbf{n}}$ | pháp tuyến đơn vị của một mặt, hướng ra ngoài trên một mặt kín | @sec:ith-gauss-theorem |
| $\mathrm{d}A$ | một mảnh nhỏ của một mặt, hay diện tích của nó | @sec:ith-gauss-theorem |
| $\mathrm{d}V$ | một phần tử thể tích | @sec:ith-gauss-theorem |
| $\mathrm{d}\Omega$ | một góc khối nhỏ | @sec:ith-gauss-law |
| $Q_\text{enc}$ | điện tích bên trong một mặt kín | @sec:ith-gauss-law |
| $\varepsilon_0$ | hằng số điện | @sec:ith-gauss-law |
| $\rho_q$ | mật độ điện tích, điện tích trên một đơn vị thể tích | @sec:ith-gauss-law |
| $\nabla\cdot\mathbf{E}$ | divergence của điện trường | @sec:ith-gauss-law |
| $\mathbf{g}$ | trọng trường | @sec:ith-gauss-law |
| $M_\text{enc}$ | khối lượng bên trong một mặt kín | @sec:ith-gauss-law |
| $\rho$ | khối lượng riêng, khối lượng trên một đơn vị thể tích | @sec:ith-gauss-law |
| $\mathbf{J}$ | mật độ dòng điện | @sec:ith-continuity |
| $\dot{m}$ | khối lượng trên một đơn vị thời gian qua một mặt cắt của một ống | @sec:ith-continuity |
| $\oint_C$ | một tích phân quanh một đường cong kín $C$ | @sec:ith-stokes-theorem |
| $\mathrm{d}\mathbf{r}$ | một bước nhỏ dọc theo một đường cong | @sec:ith-stokes-theorem |
| $\nabla\times\mathbf{F}$ | rôta của một trường | @sec:ith-stokes-theorem |
| $\Gamma$ | lưu số quanh một đường cong kín | @sec:ith-stokes-theorem |
| $\mu_0$ | hằng số từ | @sec:ith-faraday-ampere |
| $I_\text{enc}$ | dòng điện qua một đường cong kín | @sec:ith-faraday-ampere |
| $\mathbf{B}$ | từ trường | @sec:ith-faraday-ampere |
