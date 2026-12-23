---
title: Tóm tắt
source: content/Q1-modern-physics/03-heat-radiation/summary.md
source_hash: "04702e84"
translator: agent
reviewed_by: ""
---

- Vật đen và hốc. Một bề mặt hấp thụ phần $\alpha_\nu$ của ánh sáng có tần số $\nu$, còn vật đen hấp thụ toàn bộ. Theo định luật Kirchhoff, một vật có vật chất ở cân bằng nhiệt tại $T$ phát ra $e_\nu = \alpha_\nu B_\nu(T)$ ở mỗi tần số, mỗi hướng và mỗi phân cực (@eq:bbr-kirchhoff). Vậy hệ số phát xạ của nó bằng hệ số hấp thụ, và không vật nào ở $T$ phát ra nhiều hơn vật đen (@sec:bbr-black-body). Lỗ nhỏ trên một hốc gần như đen. Với thành có $\alpha = 0{,}5$ và lỗ chiếm 1 phần trăm bề mặt, nó hấp thụ 0,990 (@eq:bbr-hole). Độ chói phổ $B_\nu$ là công suất trên một đơn vị diện tích nhìn dọc theo hướng, trên một đơn vị góc khối và trên một đơn vị tần số (@eq:bbr-radiance). Bề mặt đen phát ra $\pi B_\nu$, và bức xạ của hốc có $B_\nu = cu_\nu/(4\pi)$ (@eq:bbr-b-u). Trên một đơn vị bước sóng, $B_\lambda = (c/\lambda^2)B_\nu$ (@eq:bbr-jacobian).
- Các định luật Stefan và Wien. Một vật đen phát ra $M = \sigma T^4$ trên một đơn vị diện tích với $\sigma = \const{sigma}$ (@eq:bbr-stefan). Stefan tìm ra luỹ thừa bậc bốn năm 1879 từ tỉ số 11,7 của Tyndall, và Boltzmann suy ra nó năm 1884 từ áp suất $u/3$ của bức xạ (@sec:bbr-stefan-wien). Một người ở $\qty{307}{K}$ phát ra khoảng $\qty{889}{W}$ và mất ròng khoảng $\qty{151}{W}$ cho các bức tường ở $\qty{293}{K}$. Hằng số Mặt Trời $\qty{1361}{W/m^2}$ cho Mặt Trời nhiệt độ hiệu dụng $\qty{5772}{K}$. Định luật dịch chuyển Wien đặt đỉnh của $B_\lambda$ tại $\lambda_\mathrm{max} = b/T$, tức $\qty{502}{nm}$ với Mặt Trời. Nhưng đỉnh của $B_\nu$ ở $\qty{5.879e10}{Hz/K} \times T$, ánh sáng $\qty{883}{nm}$ với Mặt Trời, nên đỉnh phụ thuộc vào biến số. Mặt Trời gần vật đen trong vùng đỏ và vùng hồng ngoại và thấp hơn vật đen trong vùng tử ngoại. Vì vậy đỉnh của nó cho $\qty{6139}{K}$ đến $\qty{6286}{K}$ theo định luật Wien.
- Đếm lại các mode. Định luật cổ điển trên một đơn vị bước sóng là $B_\lambda = 2ck_\mathrm{B}T/\lambda^4$ (@eq:bbr-rj-lambda), tăng theo $T$ và không có tổng hữu hạn. Định luật Wien năm 1896, $B_\lambda = c_1\lambda^{-5}\mathrm{e}^{-c_2/(\lambda T)}$ (@eq:bbr-wien-law), có đỉnh và tổng hữu hạn nhưng ngừng tăng theo $T$ ở bước sóng dài (@sec:bbr-modes). Rubens và Kurlbaum đo các tia dư của muối mỏ ở $\qty{51.2}{\micro m}$ từ $\qty{85}{K}$ đến $\qty{1773}{K}$. Trên nhiệt độ phòng, các số đọc theo đường thẳng Rayleigh-Jeans với sai lệch dưới 1,3 phần trăm, và ở $\qty{1773}{K}$ chúng vượt giới hạn trên 194,5 của định luật Wien. Ở $\qty{85}{K}$ số đọc $-20{,}6$ có độ lớn nhỏ hơn giá trị $-28{,}0$ của Rayleigh-Jeans một phần tư. Rayleigh-Jeans đúng khi $x = c_2/(\lambda T)$ nhỏ và Wien đúng khi $x$ lớn. Planck tìm ra một định luật cho mọi $x$ vào tháng Mười năm 1900, vài ngày sau khi ông thấy các số đọc này.
- Các lượng tử của Planck. Nếu một dao động tử có tần số $\nu$ chỉ có thể có các năng lượng $E_n = nh\nu$ (@eq:bbr-levels), năng lượng trung bình của nó ở $T$ là $\bar{\varepsilon} = h\nu/(e^{h\nu/(k_\mathrm{B}T)} - 1)$ (@eq:bbr-mean-energy). Nó gần $k_\mathrm{B}T$ khi $h\nu$ nhỏ so với $k_\mathrm{B}T$, và gần 0 khi $h\nu$ lớn. Với năng lượng trung bình này thay cho $k_\mathrm{B}T$, các mode của Chương 1 cho định luật Planck $B_\nu = (2h\nu^3/c^2)/(e^{h\nu/(k_\mathrm{B}T)} - 1)$ (@eq:bbr-planck-nu). Nó trở thành định luật Rayleigh-Jeans khi $x$ nhỏ và định luật Wien khi $x$ lớn, với $c_2 = hc/k_\mathrm{B}$ (@sec:bbr-planck). Nó đi gần cả chín số đọc của muối mỏ, nơi định luật Wien lệch 49 tại $\qty{1773}{K}$. Từ $\lambda_\mathrm{max}T$ và hằng số $a$, năm 1901 Planck tìm được $h = \qty{6.55e-34}{J s}$ và $k_\mathrm{B} = \qty{1.346e-23}{J/K}$. Từ $k_\mathrm{B}$ ông còn tìm được hằng số Avogadro và điện tích của electron.
- Hằng số Stefan từ định luật Planck. Tích phân của $x^3/(e^{x} - 1)$ từ 0 đến vô cùng là $6\zeta(4) = \pi^4/15$ (@der:bbr-zeta-four), nên $\sigma = 2\pi^5k_\mathrm{B}^4/(15h^3c^2)$ (@eq:bbr-sigma), chính xác từ năm 2019. Các đỉnh của $B_\lambda$ và $B_\nu$ ở các nghiệm $4{,}965$ và $2{,}821$ của $x = 5(1 - e^{-x})$ và $x = 3(1 - e^{-x})$, cho $b$ và $\nu_\mathrm{max}$ (@sec:bbr-integrals). Một hốc chứa $16\pi\zeta(3)(k_\mathrm{B}T/(hc))^3$ photon trong một đơn vị thể tích (@eq:bbr-photon-number), 411 photon trong mỗi xentimét khối của bức xạ nền.
- Bức xạ phông vi sóng vũ trụ. Năm 1965 Penzias và Wilson tìm thấy tiếng ồn dư $\qty{3.5}{K}$ ở $\qty{4.08}{GHz}$. Sau đó FIRAS trên COBE đo phổ ở 43 tần số bằng cách so với một vật đen trên vệ tinh (@sec:bbr-cmb). Phép khớp bình phương tối thiểu của định luật Planck cho $T = \qty{2.725015}{K}$ với độ bất định thống kê $\qty{7.6}{\micro K}$ và $\chi^2 = 45{,}1$ với 42 bậc tự do (@lab:bbr-firas-fit). Độ dịch $\qty{15}{\micro K}$ so với $\qty{2.725}{K}$ của tệp đến từ các hằng số năm 1986 dùng để lập tệp. Giá trị $\chi^2$ không cho thấy độ dịch này. Nhiệt độ tuyệt đối $\qty{2.72548}{K}$ có độ bất định $\qty{0.57}{mK}$, do sự hiệu chuẩn các nhiệt kế đặt ra, một sai số hệ thống. Phổ là phổ của vật đen vì vật chất và ánh sáng đã cân bằng trong vũ trụ sơ khai. Sự giãn nở của vũ trụ giữ hình dạng của định luật Planck (@ex:bbr-redshift-shape).
- Lượng tử trong chất rắn. Einstein coi chất rắn là $3N_\mathrm{A}$ dao động tử trên một mol, cùng một tần số $\nu_\mathrm{E}$ với các bậc $h\nu_\mathrm{E}$. Ông thu được $C_V = 3R\,y^2e^{y}/(e^{y} - 1)^2$ với $y = \Theta_\mathrm{E}/T$ và $\Theta_\mathrm{E} = h\nu_\mathrm{E}/k_\mathrm{B}$ (@eq:bbr-einstein). Nó tiến đến $3R$ ở nhiệt độ cao, định luật Dulong và Petit, và tiến đến không theo $y^2e^{-y}$ ở nhiệt độ thấp (@sec:bbr-solids). Một điểm của kim cương của Weber cho $\Theta_\mathrm{E} = \qty{1317}{K}$, và phép khớp với cả mười hai điểm cho $\qty{1296}{K}$ với căn quân phương của phần dư $\qty{0.50}{J/(mol.K)}$. Nhưng các phần dư có quy luật. Kim cương, đồng ($\qty{235.7}{K}$) và chì ($\qty{50.2}{K}$) nằm gần một đường cong theo $T/\Theta_\mathrm{E}$. Ở nhiệt độ thấp, nhiệt dung đo được giảm theo $T^3$, chậm hơn mô hình. Lí do là các nguyên tử chuyển động cùng nhau thành sóng với một dải tần số, như Debye đã chỉ ra năm 1912.
- Thực hành: nhiệt độ của dây tóc bóng đèn pin. Tỉ số $R_\mathrm{f}/R_{295}$ của dây tóc vonfram cho nhiệt độ của nó từ bảng của Forsythe và Worthing (@eq:bbr-filament-ratio). Một bản ghi mẫu mô phỏng cho $\qty{1496}{K}$ đến $\qty{2232}{K}$ ở sáu mức, và hệ số góc $4{,}784 \pm 0{,}019$ của $\ln P$ theo $\ln T$ (@lab:bbr-filament). Bức xạ đi theo $T^5$, không theo $T^4$, vì hệ số phát xạ của vonfram tăng theo $T$. Sự dẫn nhiệt đến các dây dẫn làm hệ số góc nhỏ hơn. Tỉ số của hai phổ từ điện thoại ở năm bước sóng cho hiệu của $1/T$ ở hai mức (@eq:bbr-filament-spectra). Nó cho $T_4 = \qty{1963}{K}$ so với $\qty{1972.3}{K}$ từ điện trở. Sai số của $R_{295}$ làm mọi nhiệt độ dịch cùng nhau, nên nó không làm thay đổi hệ số góc. Với sai số 1 phần trăm, nó chỉ làm hiệu của hai giá trị $T_4$ thay đổi $\qty{2.1}{K}$.
- Những quan niệm sai. Một vật đen chỉ trông màu đen khi nó nguội; Mặt Trời gần với một vật đen. Đỉnh của một phổ phụ thuộc vào biến của đồ thị. Planck gán các bậc $h\nu$ cho các dao động tử của các thành, không cho ánh sáng, và photon là của Einstein. Không phép đo nào cho thấy một thảm họa tử ngoại; các sóng dài của Rubens và Kurlbaum khiến Planck thay đổi định luật của ông. Một vật nóng chỉ phát 13 phần trăm công suất của nó trong phạm vi 10 phần trăm quanh bước sóng đỉnh. Bức xạ nền là một vật đen ở $\qty{2.725}{K}$, không phải ánh sáng của các ngôi sao (@sec:bbr-misconceptions).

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
| $E_n$ | năng lượng của mức $n$ của một dao động tử | @sec:bbr-planck |
| $h$ | hằng số Planck | @sec:bbr-planck |
| $y$ | số $h\nu/(k_\mathrm{B}T)$ | @sec:bbr-planck |
| $Z$ | tổng các trọng số Boltzmann của các mức của một dao động tử | @sec:bbr-planck |
| $\bar{\varepsilon}$ | năng lượng trung bình của một dao động tử hay một mode ở nhiệt độ $T$ | @sec:bbr-planck |
| $N_\mathrm{A}$ | hằng số Avogadro | @sec:bbr-planck |
| $\zeta$ | hàm zeta Riemann | @sec:bbr-integrals |
| $n$ | số photon trong một đơn vị thể tích | @sec:bbr-integrals |
| $\chi^2$ | tổng có trọng số của bình phương các phần dư của một phép khớp | @sec:bbr-cmb |
| $\sigma_T$ | độ bất định chuẩn của một nhiệt độ làm khớp | @sec:bbr-cmb |
| $s$ | thừa số mà mọi bước sóng bị kéo dài | @sec:bbr-cmb |
| $\Theta_\mathrm{E}$ | nhiệt độ Einstein của một chất rắn, $h\nu_\mathrm{E}/k_\mathrm{B}$ | @sec:bbr-solids |
| $\nu_\mathrm{E}$ | tần số của các dao động tử của chất rắn Einstein | @sec:bbr-solids |
| $C_V$ | nhiệt dung mol ở thể tích không đổi | @sec:bbr-solids |
| $R$ | hằng số khí mol | @sec:bbr-solids |
| $R_\mathrm{f}$ | điện trở của dây tóc | @sec:bbr-filament-lab |
| $R_{295}$ | điện trở của dây tóc tại $\qty{295}{K}$ | @sec:bbr-filament-lab |
| $R_\mathrm{s}$ | điện trở mắc nối tiếp với bóng đèn | @sec:bbr-filament-lab |
| $V_\mathrm{b}$ | hiệu điện thế giữa hai đầu bóng đèn | @sec:bbr-filament-lab |
| $V_\mathrm{s}$ | hiệu điện thế giữa hai đầu điện trở nối tiếp | @sec:bbr-filament-lab |
| $N$ | số đọc của camera tại một bước sóng, theo số đếm | @sec:bbr-filament-lab |
