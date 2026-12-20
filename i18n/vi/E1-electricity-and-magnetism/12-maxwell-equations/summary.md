---
title: Tóm tắt
source: content/E1-electricity-and-magnetism/12-maxwell-equations/summary.md
source_hash: "e8e92c1c"
translator: agent:m1ch12
reviewed_by: ""
---

- Lỗ hổng trong định luật Ampère. Định luật Ampère cần điện tích không dồn lại ở đâu cả. Trong khi một tụ điện được nạp, một mặt cắt qua dây có dòng điện $I$ đi qua, còn một mặt đi qua khe thì không có dòng nào, nên định luật cho hai đáp số (@fig:mxw-opening).
- Dòng điện dịch. Theo định luật Gauss và sự bảo toàn điện tích, tổng của dòng điện và $\varepsilon_0\,\mathrm{d}\Phi_E/\mathrm{d}t$ là như nhau với mọi mặt trên cùng một vòng (@eq:mxw-same-sum). Dòng điện dịch là $I_d = \varepsilon_0\,\mathrm{d}\Phi_E/\mathrm{d}t$, với mật độ $\varepsilon_0\,\partial\mathbf{E}/\partial t$ (@def:mxw-displacement). Trong khe của một tụ điện, nó bằng dòng điện trong dây, $C\,\mathrm{d}V/\mathrm{d}t$. Nó là một trường biến thiên, không phải một dòng điện tích.
- Định luật Ampère-Maxwell. $\oint\mathbf{B}\cdot\mathrm{d}\boldsymbol{\ell} = \mu_0 I_\text{enc} + \mu_0\varepsilon_0\,\mathrm{d}\Phi_E/\mathrm{d}t$ (@law:mxw-ampere-maxwell). Giữa hai bản tròn bán kính $R$, $B = \mu_0 I r/(2\pi R^2)$ ở bên trong và $\mu_0 I/(2\pi r)$ ở bên ngoài. Với một tụ \qty{1}{nF} nạp với tốc độ \qty{1}{V/\mu s}, $B$ ở mép là \qty{2}{nT}. Trong đồng ở \qty{50}{Hz}, dòng điện dịch bằng $5 \times 10^{-17}$ lần dòng điện.
- Bốn phương trình. Ở dạng tích phân (@law:mxw-maxwell): thông lượng của $\mathbf{E}$ ra khỏi một mặt kín là $Q_\text{enc}/\varepsilon_0$; thông lượng của $\mathbf{B}$ bằng không; lưu số của $\mathbf{E}$ là $-\mathrm{d}\Phi_B/\mathrm{d}t$; lưu số của $\mathbf{B}$ là $\mu_0 I_\text{enc} + \mu_0\varepsilon_0\,\mathrm{d}\Phi_E/\mathrm{d}t$. Cùng với lực Lorentz $q(\mathbf{E} + \mathbf{v}\times\mathbf{B})$, chúng chứa lí thuyết cổ điển.
- Curl và định lí Stokes. Curl là lưu số trên một đơn vị diện tích quanh một vòng nhỏ (@eq:mxw-curl). Định lí Stokes biến lưu số quanh $C$ thành thông lượng của rôta qua một mặt trên $C$ (@eq:mxw-stokes).
- Dạng vi phân. $\nabla\cdot\mathbf{E} = \rho/\varepsilon_0$, $\nabla\cdot\mathbf{B} = 0$, $\nabla\times\mathbf{E} = -\partial\mathbf{B}/\partial t$, $\nabla\times\mathbf{B} = \mu_0\mathbf{J} + \mu_0\varepsilon_0\,\partial\mathbf{E}/\partial t$ (từ @eq:mxw-diff-gauss đến @eq:mxw-diff-ampere). Một dạng $E_0\cos(kz - \omega t)$ thỏa mãn chúng trong không gian trống chỉ khi nó chuyển động với tốc độ $1/\sqrt{\mu_0\varepsilon_0}$ (@ex:mxw-check-field).
- Bằng chứng. Định luật Gauss đúng tốt hơn một phần $10^{15}$. Chưa tìm thấy từ tích nào. Máy phát điện và nam châm trong ống đồng kiểm tra định luật Faraday. Các cuộn dây, từ trường bên trong một tụ điện đang nạp và sóng của Hertz kiểm tra định luật Ampère-Maxwell.
- Bảo toàn điện tích. Divergence của một rôta bằng không (@eq:mxw-div-curl), nên các phương trình cho $\partial\rho/\partial t + \nabla\cdot\mathbf{J} = 0$ (@eq:mxw-continuity). Nếu không có dòng điện dịch, điện tích không bao giờ có thể dồn lại.
- Không phải bốn định luật độc lập. Các phương trình rôta đưa các trường tiến lên theo thời gian. Chúng giữ cho các phương trình divergence luôn đúng, một khi các phương trình này đúng lúc ban đầu.
- Tính đối xứng. Khi không có điện tích, phép thay $\mathbf{E} \to c\mathbf{B}$ và $\mathbf{B} \to -\mathbf{E}/c$ giữ nguyên các phương trình, với $c = 1/\sqrt{\mu_0\varepsilon_0} = \const[4]{c}$.
