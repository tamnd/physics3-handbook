---
title: Tóm tắt
source: content/F3-mathematical-methods-for-physics-i/08-integral-theorems/summary.md
source_hash: "f8e0ffc6"
translator: agent
reviewed_by: ""
---

- Thông lượng ra khỏi một hộp nhỏ bằng divergence nhân với thể tích của hộp, và các hộp có chung một mặt triệt tiêu thông lượng qua mặt đó. Vậy thông lượng ra khỏi một mặt kín $S$ bằng tích phân của $\nabla\cdot\mathbf{F}$ trên miền $V$ bên trong: đó là định lí divergence. Định lí cần một miền bị chặn, một mặt kín trơn từng mảnh với pháp tuyến hướng ra ngoài, và một trường có các đạo hàm cấp một liên tục trên miền và trên mặt của nó.
- Với $\mathbf{F} = \mathbf{r}$, divergence bằng 3, nên thể tích của một vật bằng một phần ba thông lượng của $\mathbf{r}$ ra khỏi mặt ngoài của vật.
- Trường $\mathbf{r}/r^3$ có divergence bằng không ngoài gốc tọa độ nhưng có thông lượng $4\pi$ ra khỏi mọi mặt kín bao quanh gốc. Định lí không áp dụng được ở đó, vì trường không xác định tại gốc.
- Thông lượng của trường của một điện tích điểm qua một mảnh bằng $q/(4\pi\varepsilon_0)$ nhân với góc khối của mảnh, và một mặt kín bao quanh điện tích chắn góc khối $4\pi$. Từ đó ta có định luật Gauss, $\oint_S \mathbf{E}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = Q_\text{enc}/\varepsilon_0$. Ở nơi trường trơn, định lí divergence chuyển định luật này thành $\nabla\cdot\mathbf{E} = \rho_q/\varepsilon_0$.
- Trọng trường tuân theo cùng định luật đó với $-4\pi G$ thay cho $1/\varepsilon_0$: $\oint_S \mathbf{g}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = -4\pi G M_\text{enc}$. Một Trái Đất đồng chất có \qty{9.820}{m/s^2} tại bề mặt.
- Khối lượng trong một miền chỉ thay đổi do dòng chảy qua mặt bao của miền. Định lí divergence chuyển điều này thành phương trình liên tục, $\partial\rho/\partial t + \nabla\cdot(\rho\mathbf{v}) = 0$, và điều tương tự đúng với điện tích, với $\rho_q$ và $\mathbf{J}$. Trong một dòng chảy ổn định, $\dot{m} = \rho v A$ như nhau tại mọi mặt cắt của một ống.
- Lưu số quanh một vòng nhỏ bằng rôta nhân với diện tích của vòng, và các vòng có chung một cạnh triệt tiêu lưu số dọc theo cạnh đó. Trong mặt phẳng, đó là định lí Green. Một hệ quả là diện tích của một hình bằng một nửa lưu số của $x\,\mathrm{d}y - y\,\mathrm{d}x$ quanh đường biên, đi ngược chiều kim đồng hồ, như trong một diện tích kế.
- Định lí Stokes: lưu số quanh một đường cong kín $C$ bằng thông lượng của rôta qua mọi mặt định hướng $S$ có $C$ làm biên. Trường phải có các đạo hàm cấp một liên tục trên $S$ và $C$, và pháp tuyến cùng chiều dọc theo $C$ tuân theo quy tắc bàn tay phải. Hai mặt có cùng một biên có cùng thông lượng của rôta, vì một rôta có divergence bằng không.
- Định luật Faraday, và định luật Ampère cho dòng điện không đổi, đều có một dạng tích phân quanh một vòng và một dạng vi phân tại một điểm, và định lí Stokes chuyển dạng này thành dạng kia. Trường $(-y, x)/(x^2 + y^2)$ có rôta bằng không ngoài trục nhưng có lưu số $2\pi$ quanh trục, vì mọi mặt có vòng làm biên đều bị trục cắt qua.
- Từ trường có thông lượng bằng không ra khỏi mọi mặt kín, và $\nabla\cdot\mathbf{B} = 0$. Trên mặt cầu của Mô hình Từ trường Thế giới năm 2025, \qty{7.8555e9}{Wb} đi ra khỏi một số ô, và cùng thông lượng đó đi vào qua các ô còn lại.
- Trong @lab:ith-magnet-box, một điện thoại đọc từ trường của một nam châm trong một hộp tại 150 điểm trên các mặt của hộp (số đọc mô phỏng). Từ thông tổng là \qty{-0.013(61)}{\mu Wb}, bằng không trong phạm vi độ bất định, trong khi riêng mặt đáy có \qty{-1.273(36)}{\mu Wb}. Cái giới hạn độ chính xác là vị trí của cảm biến, không phải nhiễu.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\oint_S$ | một tích phân trên một mặt kín $S$ | @sec:ith-gauss-theorem |
| $\hat{\mathbf{n}}$ | pháp tuyến đơn vị của một mặt, hướng ra ngoài trên một mặt kín | @sec:ith-gauss-theorem |
| $\mathrm{d}A$ | một mảnh nhỏ của một mặt, hay diện tích của nó | @sec:ith-gauss-theorem |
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
| $\Gamma$ | lưu số quanh một đường cong kín | @sec:ith-stokes-theorem |
| $\mu_0$ | hằng số từ | @sec:ith-faraday-ampere |
| $I_\text{enc}$ | dòng điện qua một đường cong kín | @sec:ith-faraday-ampere |
| $\mathbf{B}$ | từ trường | @sec:ith-faraday-ampere |
