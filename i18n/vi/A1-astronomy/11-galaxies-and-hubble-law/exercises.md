---
title: Bài tập
source: content/A1-astronomy/11-galaxies-and-hubble-law/exercises.md
source_hash: "fd557502"
translator: agent:m1ch12
reviewed_by: ""
---

Ghi mỗi đáp số với số chữ số có nghĩa của dữ liệu. Lấy $\qty{1}{pc} = 3{,}2616$ năm ánh sáng và bỏ qua độ tắt sáng do bụi, trừ khi bài tập nói khác. Dùng @eq:hub-period-luminosity làm định luật của các sao Cepheid.

## Những vũ trụ đảo

::: exercise exr:hub-light-time (Ánh sáng cũ) {level=1 kind=computation}
(a) Ánh sáng mà bạn thấy từ M31, ở cách $\qty{783}{kpc}$, đã rời nó cách đây bao nhiêu năm? (b) Trả lời câu hỏi tương tự cho Đám Mây Magellan Lớn, ở cách $\qty{51}{kpc}$ [@mcconnachie2012].
:::

::: exercise exr:hub-old-distances (Ba khoảng cách đến Andromeda) {level=1 kind=computation}
Năm 1922, Öpik đặt M31 ở $\qty{450}{kpc}$, và năm 1929, Hubble đặt nó ở $\qty{275}{kpc}$; giá trị ngày nay là $\qty{783}{kpc}$. (a) Mỗi người tìm được bao nhiêu phần của khoảng cách ngày nay? (b) Ngân Hà của Shapley rộng $\qty{60}{kpc}$. M31 ở cách bao nhiêu lần đường kính ấy, theo khoảng cách của Hubble và theo khoảng cách ngày nay?
:::

::: exercise exr:hub-nebula-size (Kích thước của một tinh vân xoắn ốc) {level=2 kind=computation}
Một tinh vân xoắn ốc trải trên $\qty{3}{°}$ trong một tấm ảnh phơi sáng lâu. (a) Tìm đường kính của nó nếu nó ở cách $\qty{10}{kpc}$, trong Ngân Hà của Shapley, ở $\qty{275}{kpc}$ của Hubble và ở $\qty{783}{kpc}$. (b) So sánh mỗi giá trị với hai Ngân Hà ở @fig:hub-debate. Những khoảng cách nào làm tinh vân xoắn ốc thành một thiên hà giống thiên hà của ta?
:::

::: exercise exr:hub-novae (Sao mới ở ba khoảng cách) {level=2 kind=computation}
Các sao mới của M31 đạt cực đại gần $m = 16{,}5$ [@hubble1929m31, p. 103]. Tìm cấp sao tuyệt đối lúc cực đại của chúng trong ba trường hợp. (a) M31 ở cách $\qty{20}{kpc}$, trong Ngân Hà của Shapley. (b) M31 có môđun khoảng cách 22,2 của Hubble. (c) M31 ở cách $\qty{783}{kpc}$ như ngày nay. (d) Lúc cực đại, một sao mới ở (c) sáng hơn một sao mới ở (a) bao nhiêu lần? Vì sao các sao mới không thể giải quyết cuộc tranh luận?
:::

::: exercise exr:hub-triangulum (Bạn có thấy M33 không?) {level=2 kind=computation}
Thiên hà xoắn ốc M33, trong chòm Tam Giác, có $M_V = -18{,}8$ và ở cách $\qty{809}{kpc}$ [@mcconnachie2012]. (a) Tìm cấp sao biểu kiến $m_V$ của nó. (b) Ở nơi tối trời, mắt thấy được các sao đến chừng cấp 6. Bạn có thấy M33 ở đó không? Vì sao nó khó thấy hơn nhiều so với một ngôi sao cùng cấp sao?
:::

## Định luật Leavitt

::: exercise exr:hub-leavitt-read (Đọc đường thẳng của Leavitt) {level=1 kind=data}
@fig:hub-exr-leavitt vẽ 25 sao của Leavitt ở ánh sáng trung bình cùng đường khớp. (a) Đọc cấp sao trung bình của một sao Cepheid chu kì 10 ngày. (b) Một sao Cepheid trong cùng đám mây có cấp sao trung bình 13,0. Đọc chu kì của nó. (c) Các sao Cepheid chu kì 3 ngày và 30 ngày chênh nhau bao nhiêu cấp sao, và tỉ số thông lượng của chúng là bao nhiêu?
:::

::: figure fig:hub-exr-leavitt {fig=a1-11-exr-leavitt width=0.8}
25 sao Cepheid của Leavitt trong Đám Mây Magellan Nhỏ ở ánh sáng trung bình [@leavitt1912], theo $\log_{10}(P/\qty{1}{d})$, sáng hơn ở phía trên. Ánh sáng trung bình là trung bình của cấp sao lúc cực đại và lúc cực tiểu. Các đường lưới cách nhau 0,1 theo $\log_{10} P$ và 0,2 theo cấp sao. Đường thẳng là đường khớp của @lab:hub-leavitt (@exr:hub-leavitt-read).
:::

::: exercise exr:hub-trial-period (Chu kì đúng) {level=2 kind=data}
@fig:hub-exr-period gấp 52 cấp sao Gaia của Z Lac, đo trong 992 ngày, theo ba chu kì thử. (a) Ô nào cho một đường cong trơn? (b) Với mỗi chu kì trong ba chu kì, bao nhiêu chu trình nằm gọn trong 992 ngày? (c) Với mỗi chu kì sai, các điểm cuối lệch so với các điểm đầu bao nhiêu phần của một chu trình, so với chu kì đúng? Dùng câu trả lời để giải thích các ô.
:::

::: figure fig:hub-exr-period {fig=a1-11-exr-period width=1}
52 cấp sao Gaia DR3 của Z Lacertae trong dải $G$ [@vallenari2023], sáng hơn ở phía trên. Chúng được gấp theo các chu kì thử (a) 10,80 ngày, (b) 10,97 ngày và (c) 10,886 ngày (@exr:hub-trial-period).
:::

::: exercise exr:hub-far-cepheid (Sao Cepheid trong một thiên hà xa) {level=2 kind=computation}
Một sao Cepheid trong một thiên hà có chu kì 30 ngày và cấp sao trung bình $m_V = 20{,}0$. (a) Tìm cấp sao tuyệt đối và khoảng cách đến sao. (b) Các sao Cepheid thật tản quanh định luật 0,32 cấp sao. Khoảng cách thật có lẽ nằm giữa những khoảng cách nào?
:::

::: exercise exr:hub-many-cepheids (Nhiều sao Cepheid tốt hơn một) {level=3 kind=estimation}
(a) Sai số 0,1 cấp sao trong môđun khoảng cách làm khoảng cách thay đổi bao nhiêu lần? (b) Một sao Cepheid cho môđun khoảng cách với độ tản 0,32 cấp sao. Trung bình của $N$ sao Cepheid trong cùng một thiên hà có độ tản $0{,}32/\sqrt{N}$. Bao nhiêu sao Cepheid cho môđun chính xác đến 0,1 cấp sao? Đến 0,05? (c) Những sai số nào không giảm khi $N$ lớn hơn?
:::

::: exercise exr:hub-pulsation-radius (Một ngôi sao lớn hơn) {level=3 kind=computation}
Hai sao Cepheid có cùng khối lượng, và sao thứ hai có bán kính gấp đôi sao thứ nhất. (a) Theo @eq:hub-pulsation, chu kì của nó dài hơn bao nhiêu lần? (b) Ở cùng nhiệt độ, nó sáng hơn bao nhiêu cấp sao? (c) Với chu kì ở (a), @eq:hub-period-luminosity cho nó sáng hơn bao nhiêu cấp sao? Vì sao (b) và (c) có thể khác nhau?
:::

## Vườn bách thú thiên hà

::: exercise exr:hub-scale-model (Nhóm Địa phương trong một căn phòng) {level=1 kind=computation}
Dựng mô hình Nhóm Địa phương với Mặt Trời ở một bức tường và M31 cách đó $\qty{1}{m}$. Dùng các khoảng cách ở @fig:hub-exr-local. (a) Hai Đám Mây Magellan, M33 và NGC 300 nằm ở đâu? (b) Trong mô hình này, một thiên hà rộng $\qty{30}{kpc}$ rộng bao nhiêu?
:::

::: figure fig:hub-exr-local {fig=a1-11-exr-local width=1}
Khoảng cách từ Mặt Trời đến bảy thiên hà, tính bằng kiloparsec trên thang lôgarit [@mcconnachie2012] (@exr:hub-scale-model).
:::

::: exercise exr:hub-ellipticity (Phân loại theo hình dạng) {level=1 kind=computation}
Ba thiên hà elip có ảnh với các trục (a) 6 và 3, (b) 4 và 4 và (c) 5 và 2, cùng đơn vị. Cho biết lớp của mỗi thiên hà theo @eq:hub-ellipticity. (d) Thiên hà ở (b) có thể dẹt không?
:::

## Định luật Hubble

::: exercise exr:hub-share (Giãn nở và vận tốc riêng) {level=1 kind=computation}
Lấy $H_0 = \qty{70}{km/(s Mpc)}$. (a) Tìm vận tốc lùi xa và dịch chuyển đỏ của thiên hà ở $\qty{20}{Mpc}$ và của thiên hà ở $\qty{150}{Mpc}$. (b) Vận tốc riêng $\qty{300}{km/s}$ bằng bao nhiêu phần của mỗi vận tốc? (c) Thiên hà nào trong hai thiên hà cho giá trị $H_0$ tốt hơn?
:::

::: exercise exr:hub-old-times (Thời gian Hubble trong quá khứ) {level=1 kind=computation}
Tìm thời gian Hubble ứng với giá trị $\qty{625}{km/(s Mpc)}$ năm 1927 của Lemaître và giá trị $\qty{75}{km/(s Mpc)}$ năm 1958 của Sandage. So sánh mỗi thời gian với tuổi Trái Đất, 4,54 tỉ năm.
:::

::: exercise exr:hub-sun-motion (Chuyển động của Mặt Trời) {level=2 kind=computation}
Mặt Trời chuyển động qua các thiên hà lân cận với tốc độ chừng $\qty{300}{km/s}$. Lấy $H_0 = \qty{70}{km/(s Mpc)}$ và hai thiên hà ở $\qty{2}{Mpc}$, thiên hà thứ nhất nằm thẳng phía trước Mặt Trời và thiên hà thứ hai nằm thẳng phía sau. (a) Bạn đo được vận tốc nào cho mỗi thiên hà? (b) Mỗi thiên hà cho giá trị $v/d$ nào? (c) Lặp lại (a) và (b) với hai thiên hà ở $\qty{100}{Mpc}$. (d) Vì sao Hubble phải khớp chuyển động của Mặt Trời, trong khi phép khớp ở @fig:hub-modern-law có thể bỏ qua chuyển động đó?
:::

::: exercise exr:hub-hand-fit (Khớp bằng tay) {level=2 kind=computation}
Ba thiên hà của bài thực hành có khoảng cách và vận tốc ($\qty{44.9}{Mpc}$, $\qty{2764}{km/s}$), ($\qty{198.9}{Mpc}$, $\qty{13955}{km/s}$) và ($\qty{240.2}{Mpc}$, $\qty{17029}{km/s}$). (a) Tìm hệ số góc của đường thẳng qua gốc tọa độ và sai số theo @eq:hub-slope. (b) Tìm $v/d$ của mỗi thiên hà. (c) Thiên hà gần nhất có $v/d$ lệch nhiều nhất. Vì sao thiên hà này làm hệ số góc thay đổi ít như vậy?
:::

## Thang khoảng cách

::: exercise exr:hub-phillips-use (Hiệu chỉnh siêu tân tinh) {level=2 kind=data}
@fig:hub-exr-phillips trình bày cấp sao tuyệt đối cực đại $M_B$ của 11 siêu tân tinh ở @fig:hub-snia-curves theo độ giảm $\Delta m_{15}$. (a) Đọc trên đường thẳng cực đại của siêu tân tinh có $\Delta m_{15} = 0{,}9$ và của siêu tân tinh có 1,3. (b) Siêu tân tinh loại Ia trong thiên hà xa đạt cực đại ở $m_B = 17{,}0$ và có $\Delta m_{15} = 1{,}35$. Tìm khoảng cách bằng @eq:hub-phillips. (c) Tìm lại khoảng cách với cực đại trung bình $M_B = -18{,}950$ cho mọi siêu tân tinh. Khoảng cách thay đổi theo thừa số nào? Bỏ qua sự tắt sáng do bụi.
:::

::: figure fig:hub-exr-phillips {fig=a1-11-exr-phillips width=0.8}
Cấp sao tuyệt đối cực đại $M_B$ của 11 siêu tân tinh ở @fig:hub-snia-curves theo độ giảm $\Delta m_{15}$ trong 15 ngày sau cực đại [@krisciunas2017], càng lên trên càng sáng. Khoảng cách lấy từ dịch chuyển đỏ với $H_0 = \qty{70}{km/(s Mpc)}$. Các đường lưới cách nhau 0,2 theo $\Delta m_{15}$ và theo $M_B$, và đường thẳng là @eq:hub-phillips (@exr:hub-phillips-use).
:::

::: exercise exr:hub-error-budget (Ngân sách sai số) {level=2 kind=computation}
Thang có ba bậc với sai số độc lập 0,02; 0,03 và 0,04 cấp sao trong điểm không. (a) Khoảng cách ở đỉnh thang chính xác đến bao nhiêu phần trăm? (b) Sau phép hiệu chỉnh của @eq:hub-phillips, mỗi siêu tân tinh tản 0,087 cấp sao. Bạn phải lấy trung bình bao nhiêu siêu tân tinh để đưa phần sai số này xuống 0,01 cấp sao? (c) Trung bình của 42 siêu tân tinh của SH0ES cho kết quả gì? (d) Những sai số nào không giảm khi có thêm siêu tân tinh?
:::

::: exercise exr:hub-tension-galaxy (Căng thẳng Hubble với từng thiên hà) {level=1 kind=computation}
Thiên hà ra xa với $\qty{7000}{km/s}$. (a) Tìm khoảng cách với giá trị Planck $\qty{67.4}{km/(s Mpc)}$ và với giá trị SH0ES $\qty{73.04}{km/(s Mpc)}$. (b) Tỉ số của hai khoảng cách là bao nhiêu? So sánh tỉ số với độ dịch điểm không ở @ex:hub-zero-point.
:::

## Thực hành: định luật Hubble từ quang phổ SDSS

::: exercise exr:hub-read-halpha (Đọc dịch chuyển đỏ) {level=1 kind=data}
@fig:hub-exr-halpha trình bày phần gần H-alpha trong quang phổ SDSS của ba thiên hà của bài thực hành. (a) Đọc tâm vạch ở mỗi ô. (b) Tìm dịch chuyển đỏ, vận tốc và khoảng cách của mỗi thiên hà, với H-alpha khi đứng yên ở $\qty{656.46}{nm}$ và $H_0 = \qty{69.68}{km/(s Mpc)}$. (c) Cosmicflows-4 cho $\qty{44.9}{Mpc} \pm \qty{2.1}{Mpc}$ với A, $\qty{136.3}{Mpc} \pm \qty{6.3}{Mpc}$ với B và $\qty{240.2}{Mpc} \pm \qty{11.1}{Mpc}$ với C. Thiên hà nào lệch nhiều hơn sai số, và vì sao? (d) Sai số 0,5 nm khi đọc làm vận tốc thay đổi bao nhiêu?
:::

::: figure fig:hub-exr-halpha {fig=a1-11-exr-halpha width=1}
Quang phổ SDSS của ba thiên hà của bài thực hành gần H-alpha, trong bộ dữ liệu `sdss-galaxies` [@almeida2023]. (A) NGC 4332, (B) PGC 3496225 và (C) PGC 214560. Bước sóng tính trong chân không, và mỗi thông lượng được chuẩn hóa theo đỉnh của ô tương ứng. Đường đứt nét đánh dấu H-alpha khi đứng yên, $\qty{656.46}{nm}$, và các đường lưới mảnh cách nhau 1 nm (@exr:hub-read-halpha).
:::

::: exercise exr:hub-weights (Trọng số trong bài thực hành) {level=2 kind=computation}
Trong @eq:hub-lab-variance, lấy $\sigma_\mathrm{p} = \qty{300}{km/s}$ và $H = \qty{69.68}{km/(s Mpc)}$. NGC 4332 nằm ở $\qty{44.9}{Mpc} \pm \qty{2.1}{Mpc}$, với $\sigma_v = \qty{2}{km/s}$. PGC 4401478 nằm ở $\qty{225.2}{Mpc} \pm \qty{13.5}{Mpc}$, với $\sigma_v = \qty{3}{km/s}$. (a) Tìm $\sigma_i$ của mỗi thiên hà. (b) Tìm trọng số $d_i^2/\sigma_i^2$ của mỗi thiên hà trong @eq:hub-weighted-slope. (c) Thiên hà nào kéo hệ số góc mạnh hơn, và vì sao?
:::

::: exercise exr:hub-pulls (Các sai số có đúng không?) {level=3 kind=data}
Độ kéo của thiên hà là phần dư tính theo đơn vị sai số, $p = (v_i - H d_i)/\sigma_i$, với $\sigma_i$ từ @eq:hub-lab-variance. @fig:hub-exr-pulls trình bày độ kéo của 988 thiên hà trong phép khớp ở @fig:hub-modern-law. Nếu các sai số đúng, các độ kéo tuân theo đường cong chuẩn với trung bình 0 và độ tản 1. (a) Trong 988 độ kéo, 708 nằm giữa $-1$ và 1, 930 nằm giữa $-2$ và 2, và 11 nằm xa 0 hơn 3. Đường cong chuẩn dự kiến bao nhiêu trong mỗi trường hợp? (b) Các độ kéo có độ tản 1,058. Trung bình, các sai số $\sigma_i$ nhỏ quá bao nhiêu? (c) Các độ kéo lệch khỏi đường cong chuẩn nhiều nhất ở đâu? Điều gì có thể gây ra độ kéo lớn nhất, 6,88?
:::

::: figure fig:hub-exr-pulls {fig=a1-11-exr-pulls width=0.8}
Độ kéo $p = (v_i - H d_i)/\sigma_i$ của 988 thiên hà có siêu tân tinh ở @fig:hub-modern-law [@tully2023], từ kết quả xuất của `hubblefit`, trong các ngăn rộng 0,5. Đường cong là đường cong chuẩn với trung bình 0 và độ tản 1, được nhân lên cho 988 thiên hà (@exr:hub-pulls).
:::
