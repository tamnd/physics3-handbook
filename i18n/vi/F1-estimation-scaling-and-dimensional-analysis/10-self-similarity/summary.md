---
title: Tóm tắt
source: content/F1-estimation-scaling-and-dimensional-analysis/10-self-similarity/summary.md
source_hash: "086b51c9"
translator: agent:f1
reviewed_by: ""
---

- Một số bài toán có các hằng số không tự cho một chiều dài hay một thời gian nào. Một bài toán như vậy có một biến đồng dạng: vị trí và thời gian chỉ đi vào đáp số thông qua một nhóm. Với khuếch tán từ một lớp, đó là $\eta = x/\sqrt{Dt}$, và nồng độ là $c_\mathrm{s} F(\eta)$. Mỗi mức của phân bố nằm tại một giá trị của $\eta$, nên nó dịch chuyển theo $\sqrt{t}$, và phân bố giữ nguyên hình dạng khi lớn lên. Một nghiệm như vậy là tự đồng dạng. Các phân bố tại nhiều thời điểm, khi vẽ theo biến đồng dạng, rơi trên một đường cong. Phép chập dữ liệu này kiểm tra định luật tăng mà không cần một lí thuyết về $F$. Một chiều dài của bài toán, như chiều cao của cốc, thêm vào một nhóm. Khi đó nghiệm chỉ đúng khi độ lan nhỏ hơn nhiều so với chiều dài đó. Thời gian cũng phải dài hơn nhiều so với các thời gian của lúc bắt đầu.
- Phương trình khuếch tán $\partial u/\partial t = D\,\partial^{2} u/\partial x^{2}$ đúng khi $D$ không đổi và môi trường không chuyển động. Nó không có thang đo: $u(\lambda x, \lambda^{2} t)$ là nghiệm khi $u(x, t)$ là nghiệm. Thả một lượng $M$ tại một điểm cho hàm Gauss $u = M e^{-x^{2}/(4Dt)}/\sqrt{4\pi D t}$, với độ lệch chuẩn $\sigma = \sqrt{2Dt}$. Với $D = \qty{1e-9}{m^2/s}$, mực lan tới 2,7 mm trong một giờ và tới 13 mm trong một ngày, và nó cần 16 năm để lan tới 1 m. Nhiệt đạt một nửa bước nhảy ở giữa một miếng thịt bò dày 3 cm sau 10 phút, bằng 0,38 lần thang đo $(L/2)^{2}/D$. Tổng của hai mặt truyền nhiệt từ hai mặt chỉ đúng khi chúng chưa chồng lên nhau nhiều. Một bước đi ngẫu nhiên với bước dài $a$ sau mỗi thời gian $\tau$ lan theo $a\sqrt{N}$, cùng định luật đó với $D = a^{2}/(2\tau)$.
- Phía sau một mặt sóng nổ mạnh, dòng chảy là tự đồng dạng theo $\xi = r/R$. Một sóng xung kích mạnh trong một chất khí có tỉ số $\gamma$ cho $\rho_2 = \rho_0(\gamma + 1)/(\gamma - 1)$, $u_2 = 2U/(\gamma + 1)$ và $p_2 = 2\rho_0 U^{2}/(\gamma + 1)$, khi $p_2$ lớn hơn nhiều so với $p_0$. Phần lớn không khí nằm trong một lớp vỏ mỏng và đặc, còn vùng tâm thì nóng và loãng. Tích phân năng lượng cho $E = \alpha \rho_0 R^{5}/t^{2}$, với $\alpha = 0.851$ khi $\gamma = 1.4$, nên $R = \xi_0 (E t^{2}/\rho_0)^{1/5}$ với $\xi_0 = 1.033$. Năng lượng tỉ lệ với $\xi_0^{-5}$. Các bán kính của Taylor cho $E = 16.6 \pm 0.4$ kt từ độ phân tán, còn các điểm sớm và các điểm muộn cho 17,8 và 15,3 kt, nên $E = 17 \pm 1$ kt. Đó là hai phần ba của 24,8 kt của Selby và các cộng sự. Một $\gamma$ nhỏ hơn của không khí nóng và năng lượng mất đi dưới dạng ánh sáng có thể giải thích khoảng cách này.
- Nước dâng lên trong một ống hẹp vì mặt cong tạo ra hiệu áp suất $\Delta p = 2\gamma_\mathrm{s}\cos\theta/r_\text{t}$. Khi trọng lượng của cột nước còn nhỏ, dòng chảy Poiseuille cho định luật Lucas và Washburn, $h = \sqrt{\gamma_\mathrm{s} r_\text{t} \cos\theta\, t/(2\mu)}$. Lực đẩy không đổi và lực cản tăng theo $h$, nên mặt nước dịch chuyển theo $\sqrt{t}$, như trong khuếch tán. Một tờ giấy ăn tuân theo cùng định luật đó với một hệ số mà bạn đo. Một giọt dầu làm ướt một tấm phẳng loang ra theo $R \propto t^{1/10}$, định luật Tanner. Riêng các thứ nguyên chỉ để lại một hàm của hai nhóm. Định luật của mép chuyển động, $\mathrm{d}R/\mathrm{d}t \approx (\gamma_\mathrm{s}/\mu)\theta^{3}/C$, xác định số mũ.
- Một nghiệm tự đồng dạng đúng trong một cửa sổ thời gian, $t_1 \ll t \ll t_2$, một tiệm cận trung gian. Sóng nổ trở thành một sóng âm gần $R_0 = (E/p_0)^{1/3}$, tức là 890 m với Trinity, và bản thân quả bom có ảnh hưởng ở dưới khoảng 10 m. Các điểm của Taylor nằm giữa hai giới hạn đó, vì thế định luật khớp với chúng. Ống dừng lại ở độ cao Jurin $h_\text{J} = 2\gamma_\mathrm{s}\cos\theta/(w r_\text{t})$, với thang thời gian $\tau_\text{J}$, và $t/\tau_\text{J} = -x - \ln(1 - x)$ với $x = h/h_\text{J}$. Một phép khớp trên các điểm ngoài cửa sổ cho một số mũ sai. Trong một sóng xung kích chạy vào trong, $R \propto (t_\text{c} - t)^{\beta}$ với $\beta = 0.717$ khi $\gamma = 1.4$. Các thứ nguyên không thể cho $\beta$, và các phương trình của dòng chảy xác định nó: tự đồng dạng loại hai.
- Trong thí nghiệm, một điện thoại quay một dải giấy ăn nhúng trong nước màu. Một phép khớp $\log_{10} h$ theo $\log_{10} t$ kiểm tra định luật căn bậc hai. Các số đọc mô phỏng cho $n = 0.498 \pm 0.014$ và $h^{2}/t = \qty{0.20}{cm^2/s}$ từ các điểm sớm. Các điểm muộn uốn xuống dưới đường thẳng khi gần $h_\text{J}$, và cả mười hai điểm cho 0,41.
- Một định luật tự đồng dạng chỉ đúng trong cửa sổ của nó, và các thứ nguyên không cho toàn bộ nghiệm cũng không cho mọi số mũ. Khuếch tán không phải là một dòng chảy với tốc độ cố định, và một ống rộng hơn không nâng nước lên cao hơn. Các bức ảnh của một vụ nổ chỉ cho năng lượng của nó với một giá trị của $\gamma$.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $c$ | nồng độ của đường | @sec:ssm-similarity-variable |
| $c_\mathrm{s}$ | nồng độ ở lớp đường | @sec:ssm-similarity-variable |
| $x$ | độ cao phía trên lớp đường, vị trí dọc theo một đường thẳng, hoặc $h/h_\text{J}$ | @sec:ssm-similarity-variable |
| $t$ | thời gian | @sec:ssm-similarity-variable |
| $D$ | hệ số khuếch tán | @sec:ssm-similarity-variable |
| $F$ | hàm của biến đồng dạng | @sec:ssm-similarity-variable |
| $\eta$ | biến đồng dạng của khuếch tán | @sec:ssm-similarity-variable |
| $\eta_{1/2}$ | giá trị của $\eta$ tại mức một nửa | @sec:ssm-similarity-variable |
| $\beta$ | một số mũ thử của sự tăng, hoặc số mũ của một sóng xung kích chạy vào trong | @sec:ssm-similarity-variable |
| $H$ | chiều cao của cốc | @sec:ssm-similarity-variable |
| $u$ | lượng chất trên mỗi đơn vị chiều dài, hoặc tốc độ của không khí | @sec:ssm-diffusion |
| $\lambda$ | thừa số của một phép đổi thang đo | @sec:ssm-diffusion |
| $M$ | lượng chất thả tại một điểm | @sec:ssm-diffusion |
| $\sigma$ | độ lệch chuẩn của đám mây | @sec:ssm-diffusion |
| $L$ | bề dày của miếng thịt bò | @sec:ssm-diffusion |
| $T_0$ | nhiệt độ ban đầu của miếng thịt | @sec:ssm-diffusion |
| $T_\mathrm{s}$ | nhiệt độ của bể | @sec:ssm-diffusion |
| $a$ | độ dài một bước của bước đi ngẫu nhiên | @sec:ssm-diffusion |
| $\tau$ | thời gian của một bước | @sec:ssm-diffusion |
| $N$ | số bước | @sec:ssm-diffusion |
| $r$ | khoảng cách tới tâm vụ nổ | @sec:ssm-blast |
| $R$ | bán kính của mặt sóng nổ, hoặc của một giọt đang loang | @sec:ssm-blast |
| $U$ | tốc độ của mặt sóng | @sec:ssm-blast |
| $E$ | năng lượng của vụ nổ | @sec:ssm-blast |
| $\rho_0, p_0$ | khối lượng riêng và áp suất của không khí phía trước mặt sóng | @sec:ssm-blast |
| $\rho, p$ | khối lượng riêng và áp suất phía sau mặt sóng | @sec:ssm-blast |
| $\rho_2$ | khối lượng riêng ngay phía sau mặt sóng | @sec:ssm-blast |
| $u_2$ | tốc độ của chất khí ngay phía sau mặt sóng | @sec:ssm-blast |
| $p_2$ | áp suất ngay phía sau mặt sóng | @sec:ssm-blast |
| $\gamma$ | tỉ số các nhiệt dung của chất khí | @sec:ssm-blast |
| $\xi$ | biến đồng dạng của sóng nổ, $r/R$ | @sec:ssm-blast |
| $f$ | phân bố của tốc độ | @sec:ssm-blast |
| $g$ | phân bố của khối lượng riêng | @sec:ssm-blast |
| $h$ | phân bố của áp suất, hoặc độ cao của một cột chất lỏng | @sec:ssm-blast |
| $\alpha$ | con số trong năng lượng của vụ nổ | @sec:ssm-blast |
| $\xi_0$ | hằng số của định luật sóng nổ | @sec:ssm-blast |
| $A$ | tung độ gốc của phép khớp với số mũ cố định | @sec:ssm-blast |
| $r_\text{t}$ | bán kính trong của ống | @sec:ssm-rising-liquids |
| $\gamma_\mathrm{s}$ | sức căng bề mặt | @sec:ssm-rising-liquids |
| $\theta$ | góc tiếp xúc, hoặc góc tại mép của một giọt | @sec:ssm-rising-liquids |
| $\Delta p$ | hiệu áp suất qua mặt cong | @sec:ssm-rising-liquids |
| $\mu$ | độ nhớt của chất lỏng | @sec:ssm-rising-liquids |
| $w$ | trọng lượng trên một đơn vị thể tích của chất lỏng | @sec:ssm-rising-liquids |
| $h_\text{J}$ | độ cao Jurin | @sec:ssm-rising-liquids |
| $\tau_\text{J}$ | thang thời gian của sự dâng lên | @sec:ssm-rising-liquids |
| $V$ | thể tích của giọt | @sec:ssm-rising-liquids |
| $C$ | con số trong định luật của mép chuyển động | @sec:ssm-rising-liquids |
| $R_0$ | bán kính của quả cầu mà năng lượng lấp đầy ở áp suất $p_0$ | @sec:ssm-limits |
| $t_1$ | thời gian dài nhất của lúc bắt đầu | @sec:ssm-limits |
| $t_2$ | thời gian ngắn nhất của các thành chắn | @sec:ssm-limits |
| $t_\text{c}$ | thời điểm mặt sóng chạy vào trong tới tâm | @sec:ssm-limits |
| $n$ | hệ số góc của đường thẳng trên thang logarit | @sec:ssm-wicking-lab |
| $k$ | tung độ gốc của đường thẳng trên thang logarit | @sec:ssm-wicking-lab |
