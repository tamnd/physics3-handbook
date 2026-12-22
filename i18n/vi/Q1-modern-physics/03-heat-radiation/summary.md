---
title: Tóm tắt
source: content/Q1-modern-physics/03-heat-radiation/summary.md
source_hash: "ae172db2"
translator: agent
reviewed_by: ""
---

- Vật đen và hốc. Một bề mặt hấp thụ phần $\alpha_\nu$ của ánh sáng có tần số $\nu$; một vật đen hấp thụ toàn bộ. Theo định luật Kirchhoff, một vật mà vật chất của nó ở cân bằng nhiệt tại $T$ phát ra $e_\nu = \alpha_\nu B_\nu(T)$ ở mỗi tần số, mỗi hướng và mỗi phân cực (@eq:bbr-kirchhoff), nên hệ số phát xạ của nó bằng hệ số hấp thụ, và không vật nào ở $T$ phát ra nhiều hơn một vật đen (@sec:bbr-black-body). Một lỗ nhỏ trên một hốc gần như đen: với thành có $\alpha = 0{,}5$ và một lỗ chiếm 1 phần trăm bề mặt, nó hấp thụ 0,990 (@eq:bbr-hole). Độ chói phổ $B_\nu$ là công suất trên một đơn vị diện tích nhìn dọc theo hướng, trên một đơn vị góc khối và trên một đơn vị tần số (@eq:bbr-radiance); một bề mặt đen phát ra $\pi B_\nu$, và bức xạ của một hốc có $B_\nu = cu_\nu/(4\pi)$ (@eq:bbr-b-u). Trên một đơn vị bước sóng, $B_\lambda = (c/\lambda^2)B_\nu$ (@eq:bbr-jacobian).
- Các định luật Stefan và Wien. Một vật đen phát ra $M = \sigma T^4$ trên một đơn vị diện tích với $\sigma = \const{sigma}$ (@eq:bbr-stefan). Stefan tìm ra luỹ thừa bậc bốn năm 1879 từ tỉ số 11,7 của Tyndall, và Boltzmann suy ra nó năm 1884 từ áp suất $u/3$ của bức xạ (@sec:bbr-stefan-wien). Một người ở $\qty{307}{K}$ phát ra khoảng $\qty{889}{W}$ và mất ròng khoảng $\qty{151}{W}$ cho các bức tường ở $\qty{293}{K}$. Hằng số Mặt Trời $\qty{1361}{W/m^2}$ cho Mặt Trời nhiệt độ hiệu dụng $\qty{5772}{K}$. Định luật dịch chuyển Wien đặt đỉnh của $B_\lambda$ tại $\lambda_\mathrm{max} = b/T$, $\qty{502}{nm}$ với Mặt Trời, nhưng đỉnh của $B_\nu$ ở $\qty{5.879e10}{Hz/K} \times T$, ánh sáng $\qty{883}{nm}$ với Mặt Trời: đỉnh phụ thuộc vào biến số. Mặt Trời gần một vật đen trong vùng đỏ và vùng hồng ngoại và thấp hơn nó trong vùng tử ngoại, nên đỉnh của nó cho $\qty{6139}{K}$ đến $\qty{6286}{K}$ theo định luật Wien.
- Đếm lại các mode. Định luật cổ điển trên một đơn vị bước sóng là $B_\lambda = 2ck_\mathrm{B}T/\lambda^4$ (@eq:bbr-rj-lambda), tăng theo $T$ và không có tổng hữu hạn. Định luật Wien năm 1896, $B_\lambda = c_1\lambda^{-5}\mathrm{e}^{-c_2/(\lambda T)}$ (@eq:bbr-wien-law), có một đỉnh và một tổng hữu hạn nhưng ngừng tăng theo $T$ ở bước sóng dài (@sec:bbr-modes). Rubens và Kurlbaum đo các tia dư của muối mỏ ở $\qty{51.2}{\micro m}$ từ $\qty{85}{K}$ đến $\qty{1773}{K}$. Trên nhiệt độ phòng, các số đọc theo đường thẳng Rayleigh-Jeans với sai lệch dưới 1,3 phần trăm, và ở $\qty{1773}{K}$ chúng vượt giới hạn trên 194,5 của định luật Wien; ở $\qty{85}{K}$ số đọc $-20{,}6$ có độ lớn nhỏ hơn giá trị $-28{,}0$ của Rayleigh-Jeans một phần tư. Rayleigh-Jeans đúng khi $x = c_2/(\lambda T)$ nhỏ, Wien đúng khi $x$ lớn, và Planck tìm ra một định luật cho mọi $x$ vào tháng Mười năm 1900, vài ngày sau khi ông thấy các số đọc này.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\alpha_\nu$ | hệ số hấp thụ ở tần số $\nu$ | @sec:bbr-black-body |
| $e_\nu$ | độ chói mà một vật phát ra ở tần số $\nu$ | @sec:bbr-black-body |
| $\varepsilon_\nu$ | hệ số phát xạ ở tần số $\nu$ | @sec:bbr-black-body |
| $\varepsilon$ | hệ số phát xạ, như nhau ở mọi tần số | @sec:bbr-black-body |
| $B_\nu$ | độ chói phổ: công suất trên một đơn vị diện tích, một đơn vị tần số và một đơn vị góc khối | @sec:bbr-black-body |
| $B_\lambda$ | độ chói phổ: công suất trên một đơn vị diện tích, một đơn vị bước sóng và một đơn vị góc khối | @sec:bbr-black-body |
| $u_\nu$ | năng lượng trên một đơn vị thể tích và trên một đơn vị tần số trong một hốc | @sec:bbr-black-body |
| $M_\nu$ | độ trưng trên một đơn vị tần số | @sec:bbr-black-body |
| $M$ | độ trưng tổng trên mọi tần số | @sec:bbr-black-body |
| $f$ | phần của mặt trong của một hốc mà lỗ chiếm | @sec:bbr-black-body |
| $P_\mathrm{out}$ | xác suất để ánh sáng đi vào một lỗ lại đi ra | @sec:bbr-black-body |
| $\sigma$ | hằng số Stefan-Boltzmann | @sec:bbr-stefan-wien |
| $a$ | hằng số bức xạ $4\sigma/c$ | @sec:bbr-stefan-wien |
| $S$ | độ rọi của ánh sáng Mặt Trời bên trên khí quyển ở $\qty{1}{au}$ | @sec:bbr-stefan-wien |
| $\lambda_\mathrm{max}$ | bước sóng của đỉnh của $B_\lambda$ | @sec:bbr-stefan-wien |
| $\nu_\mathrm{max}$ | tần số của đỉnh của $B_\nu$ | @sec:bbr-stefan-wien |
| $b$ | hằng số dịch chuyển Wien | @sec:bbr-stefan-wien |
| $c_1$ | hằng số thứ nhất của định luật Wien | @sec:bbr-modes |
| $c_2$ | hằng số thứ hai của định luật Wien, $hc/k_\mathrm{B}$ | @sec:bbr-modes |
| $E$ | số đọc của Rubens và Kurlbaum theo thang trong bài báo của họ | @sec:bbr-modes |
| $\theta$ | nhiệt độ $c_2/\lambda$ | @sec:bbr-modes |
| $x$ | số $c_2/(\lambda T)$ | @sec:bbr-modes |
