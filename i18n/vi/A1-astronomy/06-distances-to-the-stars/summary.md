---
title: Tóm tắt
source: content/A1-astronomy/06-distances-to-the-stars/summary.md
source_hash: "e5bf50a1"
translator: agent:m1ch12
reviewed_by: ""
---

- Thị sai. Nhìn từ hai đầu của một đường đáy $b$, một vật ở gần đổi hướng một góc bằng thị sai của nó, $b/d$ tính bằng radian với một góc nhỏ (@eq:dst-small-angle). Thị sai $\varpi$ của một ngôi sao là góc mà $b = \qty{1}{au}$ chắn, nhìn từ ngôi sao. Khi đó $\tan\varpi = b/d$ (@eq:dst-tan), và $d = \qty{1}{au}/\varpi$ (@eq:dst-au).
- Một năm trên bầu trời. Trong một năm, một ngôi sao gần đi trên một elip có trục dài $2\varpi$ và tỉ số hai trục bằng $\sin\beta$, với vĩ độ hoàng đạo $\beta$ (@fig:dst-parallax-ellipse).
- Cuộc tìm kiếm dài. Ptolemy đo vị trí các sao chính xác đến khoảng $\qty{1}{°}$ và Tycho đến $\qty{1}{′}$, quá thô với một thị sai dưới $\qty{1}{″}$. Thay vào đó Bradley tìm ra quang sai của ánh sáng, $\kappa = v/c = \qty{20.49}{″}$, như nhau với mọi ngôi sao (@eq:dst-aberration). Năm 1838 Bessel cho $\varpi = \qty{0.3136}{″}$ với 61 Cygni; Gaia DR3 cho $\qty{0.286}{″}$ (@fig:dst-bessel).
- Parsec. Một ngôi sao ở cách một parsec có thị sai $\qty{1}{″}$, và $\qty{1}{pc} = 648000/\pi$ au $= \qty{206264.8}{au}$, đúng chính xác (@eq:dst-parsec). Với $d$ tính bằng parsec và $\varpi$ tính bằng giây cung, $d = 1/\varpi$ (@eq:dst-parallax). Một parsec bằng $\qty{3.0857e16}{m}$, tức 3,2616 năm ánh sáng.
- Vùng lân cận. Proxima Centauri có $\varpi = 768{,}07$ mas, nên nó ở cách $\qty{1.3020}{pc}$, tức 4,247 năm ánh sáng (@ex:dst-proxima). Trong vòng 10 pc có 540 vật thể đã biết trong 339 hệ, và các sao ở đó cách nhau khoảng 2 pc (@fig:dst-census).
- Gaia. Gaia DR3 cho thị sai của 1,47 tỉ nguồn, với độ bất định $\sigma_\varpi$ gần 0,02 mas từ $G = 9$ đến 14 (@fig:dst-gaia-precision). Các chuẩn tinh cho thấy một điểm không $Z$ khoảng $-17$ µas. Với sai số tương đối nhỏ, khoảng cách có cùng sai số tương đối với thị sai. Với sai số lớn hơn, $1/\varpi$ trung bình quá lớn, theo hệ số $1 + f^2$ với sai số tương đối $f$ (@fig:dst-inverse-bias).
- Cụm Hyades. Thị sai trung bình của 514 thành viên trong Gaia DR3 là $21{,}210 \pm 0{,}108$ mas, nên cụm ở cách $\qty{47.15}{pc} \pm \qty{0.24}{pc}$. Các sao của cụm trải theo chiều sâu $\qty{5.4}{pc}$ về mỗi phía (@lab:dst-hyades).
- Các ngôi sao chuyển động. Mỗi năm một ngôi sao đi ngang bầu trời một góc bằng chuyển động riêng $\mu$ của nó, và vận tốc tiếp tuyến của nó là $v_\mathrm{t} = 4{,}74\,\mu d$, tính bằng km/s với $\mu$ tính bằng giây cung mỗi năm và $d$ tính bằng parsec (@eq:dst-tangential). Cùng với vận tốc xuyên tâm $v_\mathrm{r}$ từ dịch chuyển Doppler, vận tốc không gian là $v = \sqrt{v_\mathrm{r}^2 + v_\mathrm{t}^2}$ (@eq:dst-space-velocity). Sao Barnard có $\mu = \qty{10.39}{″}$ mỗi năm và $v = \qty{142.6}{km/s}$.
- Cùng chuyển động. Chuyển động riêng của các sao Hyades chỉ về một điểm hội tụ cách cụm $\qty{30.5}{°}$, và điểm này cho tốc độ của cụm, $\qty{45.7}{km/s}$. Mặt Trời chuyển động với tốc độ $\qty{18.0}{km/s}$ đối với chuẩn nghỉ địa phương (@sec:dst-motions).
- Cấp sao tuyệt đối. Cấp sao tuyệt đối $M_X$ là cấp sao biểu kiến $m_X$ mà ngôi sao sẽ có ở cách $\qty{10}{pc}$. Khi không có bụi trên đường đi, môđun khoảng cách là $m_X - M_X = 5 \log_{10}(d/\qty{10}{pc})$ (@eq:dst-distance-modulus), và $M_X = m_X + 5 + 5 \log_{10}\varpi$ với $\varpi$ tính bằng giây cung. Sirius A có $M_V = 1{,}43 \pm 0{,}01$ và Mặt Trời có $M_{V,\odot} = 4{,}81$.
- Độ trưng. Trong một dải, $L_X/L_{X,\odot} = 10^{-0{,}4(M_X - M_{X,\odot})}$ (@eq:dst-absolute-luminosity). Procyon A phát ra trong dải $V$ lượng ánh sáng gấp 7,4 lần Mặt Trời (@ex:dst-procyon). Phần lớn các sao gần Mặt Trời là sao lùn M mờ, và phần lớn các sao sáng nhất trên bầu trời là những sao khổng lồ hiếm ở xa (@fig:dst-absolute-apparent).
- Thí nghiệm. Một chiếc điện thoại ở hai đầu của một đường đáy $b$ thấy một ngọn tháp dịch $\Delta n$ điểm ảnh so với một ngọn đồi ở xa, nên $d_0 = b/(\theta_\mathrm{px}\,\Delta n)$ (@eq:dst-lab-pixels). Một vật đã biết kích thước cho thang góc $\theta_\mathrm{px}$ (@eq:dst-lab-scale), và ngọn đồi cộng thêm $1/d_\mathrm{H}$ vào $1/d_0$ (@eq:dst-lab-hill). Bản ghi mô phỏng cho $\qty{356}{m} \pm \qty{8}{m}$, so với $\qty{352}{m}$ trên bản đồ. Sai số của thang góc và của đường đáy có mặt trong mọi cặp ảnh, nên chúng chỉ được tính một lần (@lab:dst-phone-parallax).
- Quan niệm sai. Các ngôi sao không nằm trên một vòm. Năm ánh sáng là một khoảng cách, không phải một thời gian. Không mắt nào thấy được thị sai của một ngôi sao. Sai số lớn hơn của một thị sai không có nghĩa là ngôi sao ở xa hơn. Các sao sáng nhất không phải là các sao gần nhất, và các sao của một chòm sao không ở gần nhau trong không gian (@sec:dst-misconceptions).

| Đại lượng | Kí hiệu | Công thức | Đơn vị |
| --- | --- | --- | --- |
| khoảng cách từ thị sai tính bằng radian | $d$ | $\qty{1}{au}/\varpi$ | $\mathrm{m}$ |
| hằng số quang sai | $\kappa$ | $v/c$ | $\mathrm{rad}$ |
| khoảng cách từ thị sai tính bằng giây cung | $d$ | $1/\varpi$ | $\mathrm{pc}$ |
| vận tốc tiếp tuyến | $v_\mathrm{t}$ | $4{,}74\,\mu d$ | $\mathrm{km/s}$ |
| vận tốc không gian | $v$ | $\sqrt{v_\mathrm{r}^2 + v_\mathrm{t}^2}$ | $\mathrm{km/s}$ |
| môđun khoảng cách | $m_X - M_X$ | $5 \log_{10}(d/\qty{10}{pc})$ | 1 |
| cấp sao tuyệt đối từ thị sai | $M_X$ | $m_X + 5 + 5 \log_{10}\varpi$ | 1 |
| độ trưng trong một dải so với Mặt Trời | $L_X/L_{X,\odot}$ | $10^{-0{,}4(M_X - M_{X,\odot})}$ | 1 |
| khoảng cách của ngọn tháp từ độ dịch | $d_0$ | $b/(\theta_\mathrm{px}\,\Delta n)$ | $\mathrm{m}$ |
| thang góc của máy ảnh | $\theta_\mathrm{px}$ | $\ell/(d_\mathrm{c}\,n_\mathrm{c})$ | $\mathrm{rad}$ |
| khoảng cách khi tính đến ngọn đồi | $d$ | $1/(1/d_0 + 1/d_\mathrm{H})$ | $\mathrm{m}$ |

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $b$ | đường đáy của thị sai: 1 au với một ngôi sao, hoặc khoảng cách giữa hai mắt | @sec:dst-parallax |
| $d$ | khoảng cách tới một ngôi sao, từ Mặt Trời; trong một ví dụ, khoảng cách tới ngón tay cái | @sec:dst-parallax |
| $\varpi$ | thị sai của một ngôi sao | @sec:dst-parallax |
| $\beta$ | vĩ độ hoàng đạo của một ngôi sao | @sec:dst-parallax |
| $\kappa$ | hằng số quang sai, v chia c | @sec:dst-parallax |
| $G$ | cấp sao trong dải $G$ của Gaia | @sec:dst-gaia |
| $\sigma_\varpi$ | độ bất định của một thị sai | @sec:dst-gaia |
| $Z$ | điểm không của một thị sai của Gaia | @sec:dst-gaia |
| $f$ | sai số tương đối của một thị sai | @sec:dst-gaia |
| $s$ | độ lệch chuẩn của một tập thị sai | @sec:dst-gaia |
| $\mu$ | chuyển động riêng của một ngôi sao | @sec:dst-motions |
| $v_\mathrm{t}$ | vận tốc tiếp tuyến của một ngôi sao, vuông góc với đường ngắm | @sec:dst-motions |
| $v_\mathrm{r}$ | vận tốc xuyên tâm của một ngôi sao, dọc theo đường ngắm | @sec:dst-motions |
| $v$ | vận tốc không gian của một ngôi sao đối với Mặt Trời | @sec:dst-motions |
| $\theta$ | góc giữa vận tốc của một ngôi sao và đường ngắm | @sec:dst-motions |
| $M_X$ | cấp sao tuyệt đối trong dải $X$ | @sec:dst-luminosity |
| $M_{X,\odot}$ | cấp sao tuyệt đối của Mặt Trời trong dải $X$ | @sec:dst-luminosity |
| $M_{V,\odot}$ | cấp sao tuyệt đối của Mặt Trời trong dải $V$ | @sec:dst-luminosity |
| $L_X$ | độ trưng trong dải $X$ | @sec:dst-luminosity |
| $L_{X,\odot}$ | độ trưng của Mặt Trời trong dải $X$ | @sec:dst-luminosity |
| $\Delta n$ | độ dịch tính bằng điểm ảnh của một vật gần so với một vật xa giữa hai ảnh | @sec:dst-parallax-lab |
| $\theta_\mathrm{px}$ | thang góc của máy ảnh, góc của một điểm ảnh gần giữa ảnh | @sec:dst-parallax-lab |
| $\ell$ | chiều dài của một vật đã biết kích thước, để tìm thang góc của máy ảnh | @sec:dst-parallax-lab |
| $d_\mathrm{c}$ | khoảng cách tới một vật đã biết kích thước, để tìm thang góc của máy ảnh | @sec:dst-parallax-lab |
| $n_\mathrm{c}$ | số điểm ảnh mà một vật đã biết kích thước chiếm trong ảnh | @sec:dst-parallax-lab |
| $d_0$ | khoảng cách của ngọn tháp từ độ dịch so với ngọn đồi, chưa hiệu chỉnh cho ngọn đồi | @sec:dst-parallax-lab |
| $d_\mathrm{H}$ | khoảng cách tới ngọn đồi ở xa sau ngọn tháp | @sec:dst-parallax-lab |
