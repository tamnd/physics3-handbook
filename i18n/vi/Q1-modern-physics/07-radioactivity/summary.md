---
title: Tóm tắt
source: content/Q1-modern-physics/07-radioactivity/summary.md
source_hash: "f7f74691"
translator: agent
reviewed_by: ""
---

- Alpha, beta và gamma. Tia alpha bị chặn lại sau vài xentimét không khí hoặc bởi một tờ giấy, còn tia beta sau vài milimét nhôm. Tia gamma giảm theo $I = I_0e^{-\mu x}$ (@eq:dcy-attenuation); với coban 60 trong chì, $\mu = \qty{0.6669}{cm^{-1}}$, nên lớp chì dày $\qty{1.04}{cm}$ làm cường độ giảm một nửa. Nam châm làm tia đi cong theo đường tròn bán kính $r = p/(|q|B)$. Hạt alpha $\qty{5}{MeV}$ có động lượng gấp 136 lần electron $\qty{1}{MeV}$. Năm 1908, Rutherford và Geiger tìm ra điện tích $2e$ của hạt alpha. Năm 1909, Rutherford và Royds chứng tỏ hạt alpha trở thành heli (@xp:dcy-royds). Trong phân rã alpha, $A$ giảm 4 và $Z$ giảm 2 (@eq:dcy-radium-alpha). Trong phân rã beta, $Z$ thay đổi 1 còn $A$ giữ nguyên (@eq:dcy-carbon-beta). Phân rã gamma không làm thay đổi cả hai số này (@eq:dcy-cobalt).
- Định luật phóng xạ. Nếu mỗi hạt nhân có cùng xác suất $\lambda\,\mathrm{d}t$ để phân rã trong mỗi khoảng $\mathrm{d}t$, bất kể tuổi và môi trường xung quanh (@law:dcy-constant-chance), thì $N(t) = N_0e^{-\lambda t}$ (@thm:dcy-decay-law). Chu kì bán rã là $t_{1/2} = \ln 2/\lambda$ (@eq:dcy-half-life) và thời gian sống trung bình là $\tau = 1/\lambda = 1{,}443\,t_{1/2}$ (@eq:dcy-mean-life). Độ phóng xạ $A = \lambda N$ (@eq:dcy-activity) được tính bằng becquerel; một gam radi có $\qty{3.658e10}{Bq}$, khoảng một curi. Các dòng điện thoron năm 1900 của Rutherford nằm trên một đường thẳng theo $\ln I$, với $t_{1/2} = \qty{60.6(22)}{s}$ (@xp:dcy-thoron), cao hơn giá trị ngày nay $\qty{55.6}{s}$ 2,2 độ bất định chuẩn.
- Phân rã ngẫu nhiên và số đếm Poisson. Với $n$ hạt nhân độc lập, mỗi hạt nhân phân rã với xác suất nhỏ $p$, số phân rã $k$ tuân theo định luật Poisson $P(k) = \mu^ke^{-\mu}/k!$ với $\mu = np$ (@thm:dcy-poisson). Giá trị trung bình và phương sai của định luật này đều bằng $\mu$, nên số đếm $N$ có độ bất định khoảng $\sqrt{N}$. Các số đếm năm 1910 trong 2608 khoảng cho $\chi^2 = 12{,}96$ với 10 bậc tự do khi so với định luật Poisson có $\mu = 3{,}87$ (@eq:dcy-chi2), ứng với $p = 0{,}23$. Bốn phần của chúng tản mạn nhiều hơn một chút so với mức các số đếm cho phép, với $\chi^2 = 8{,}56$ cho 3 bậc tự do. Khi $\mu$ lớn, định luật Poisson dần tới phân bố Gauss với độ lệch chuẩn $\sqrt{\mu}$.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $I$ | cường độ chùm tia gamma | @sec:dcy-three-rays |
| $I_0$ | cường độ chùm tia trước khi qua vật hấp thụ | @sec:dcy-three-rays |
| $x$ | bề dày vật hấp thụ | @sec:dcy-three-rays |
| $\mu$ | hệ số suy giảm | @sec:dcy-three-rays |
| $\rho$ | khối lượng riêng | @sec:dcy-three-rays |
| $r$ | bán kính đường tròn của hạt mang điện trong từ trường | @sec:dcy-three-rays |
| $p$ | động lượng của hạt | @sec:dcy-three-rays |
| $q$ | điện tích của hạt | @sec:dcy-three-rays |
| $B$ | từ trường | @sec:dcy-three-rays |
| $Z$ | số điện tích, tức số proton | @sec:dcy-three-rays |
| $A$ | số khối, tức số nucleon | @sec:dcy-three-rays |
| $N$ | số neutron, $A - Z$ | @sec:dcy-three-rays |
| $\bar{\nu}$, $\nu$ | phản neutrino và neutrino | @sec:dcy-three-rays |
| $\gamma$ | photon của tia gamma | @sec:dcy-three-rays |
| $\lambda$ | hằng số phóng xạ | @sec:dcy-decay-law |
| $N(t)$ | số hạt nhân còn lại ở thời điểm $t$ | @sec:dcy-decay-law |
| $N_0$ | số hạt nhân ở $t = 0$ | @sec:dcy-decay-law |
| $n$ | số lần gieo trong trò chơi xúc xắc | @sec:dcy-decay-law |
| $t_{1/2}$ | chu kì bán rã | @sec:dcy-decay-law |
| $\tau$ | thời gian sống trung bình | @sec:dcy-decay-law |
| $A$ | độ phóng xạ, số phân rã trong một đơn vị thời gian | @sec:dcy-decay-law |
| $I$ | dòng điện trong buồng thoron | @sec:dcy-decay-law |
| $n$ | số hạt nhân được theo dõi | @sec:dcy-poisson |
| $p$ | xác suất để một hạt nhân phân rã trong $\Delta t$ | @sec:dcy-poisson |
| $\Delta t$ | thời gian của một lần đếm | @sec:dcy-poisson |
| $k$ | số phân rã hoặc số đếm trong một khoảng | @sec:dcy-poisson |
| $\mu$ | số đếm trung bình trong một khoảng | @sec:dcy-poisson |
| $P(k)$ | xác suất có $k$ số đếm | @sec:dcy-poisson |
| $O_k$, $E_k$ | số khoảng quan sát được và số khoảng dự kiến trong lớp $k$ | @sec:dcy-poisson |
| $\chi^2$ | tổng $(O_k - E_k)^2/E_k$ trên các lớp của một bảng số đếm | @sec:dcy-poisson |
| $N$ | số đếm | @sec:dcy-poisson |
