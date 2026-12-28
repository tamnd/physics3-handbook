---
title: Bài tập
source: content/E3-optics/12-gratings/exercises.md
source_hash: "b3c837a2"
translator: agent
reviewed_by: ""
---

## Phương trình cách tử

::: exercise exr:grt-wall {level=1 kind=computation}
Một laser lục \qty{532}{nm} chiếu vuông góc lên một cách tử. Một bức tường đặt sau cách tử \qty{1.50}{m}, vuông góc với chùm tia. @fig:grt-exr-wall cho thấy các chấm sáng trên tường. (a) Từ các chấm bậc một, tìm chu kì của cách tử và số vạch trên milimét của nó. (b) Kiểm tra kết quả bằng các chấm bậc hai. (c) Các chấm bậc ba sẽ rơi vào đâu trên tường, và có bậc bốn không?

::: figure fig:grt-exr-wall {fig=e3-12-exr-wall width=0.9}
Nhìn từ trên xuống: một laser lục, một cách tử, và một bức tường đặt sau cách tử \qty{1.50}{m}. Các chấm trên tường nằm ở 0, $\pm\qty{414}{mm}$ và $\pm\qty{943}{mm}$ tính từ chùm tia đi thẳng.
:::
:::

::: exercise exr:grt-oblique {level=2 kind=computation}
Ánh sáng lục \qty{532}{nm} tới một cách tử 1200 vạch trên milimét dưới góc $\theta_\mathrm{i} = 40^\circ$. (a) Tìm hướng của mọi bậc ra khỏi cách tử truyền qua. (b) Với góc tới nào thì bậc $-1$ ra dọc theo pháp tuyến? (c) Giờ cách tử là một gương. Với góc tới nào thì bậc $-1$ quay thẳng ngược lại dọc theo chùm tới?
:::

::: exercise exr:grt-missing {level=2 kind=derivation}
Một cách tử có sáu khe, mỗi khe rộng một phần ba chu kì, $a = d/3$, và ánh sáng tới vuông góc. (a) Những bậc nào bị khuyết? (b) Tìm độ rọi năng lượng của bậc 1 và bậc 2 theo tỉ lệ so với bậc 0. (c) Giữa bậc 0 và bậc 1 có bao nhiêu điểm không và bao nhiêu cực đại phụ? (d) Chu kì là \qty{1.50}{\micro m}. Trong ánh sáng \qty{532}{nm}, có bao nhiêu bậc ra khỏi cách tử?
:::

::: exercise exr:grt-peak-shape {level=3 kind=derivation}
Gần một cực đại chính, đặt $\phi = 2\pi m + \psi$ vào thừa số mạng của @eq:grt-pattern, với $\psi$ nhỏ. (a) Chứng tỏ rằng thừa số trở thành $[\sin(N\psi/2)/(N\psi/2)]^2$, tức là ảnh nhiễu xạ của một khe rộng. (b) Hàm $(\sin u/u)^2$ giảm còn một nửa tại $u = 1{,}392$. Tìm độ rộng toàn phần ở nửa chiều cao của bậc, theo $\psi$ và theo $\sin\theta$. (c) So sánh độ rộng đó với nửa độ rộng $\lambda/(Nd)$ tính từ đỉnh tới điểm không đầu tiên.
:::

## Độ tán sắc và năng suất phân giải

::: exercise exr:grt-dispersion-camera {level=1 kind=computation}
Một cách tử 1200 vạch trên milimét được chiếu vuông góc và dùng ở bậc một gần \qty{500}{nm}. Một ống kính máy ảnh \qty{50}{mm} tạo ảnh quang phổ trên một cảm biến có điểm ảnh rộng \qty{5.0}{\micro m}. (a) Tìm độ tán sắc góc. (b) Tìm xem mỗi nanômét chiếm bao nhiêu micrômét trên cảm biến. (c) Tìm xem một điểm ảnh chiếm bao nhiêu nanômét.
:::

::: exercise exr:grt-deuterium {level=2 kind=computation}
Vạch đỏ của hiđrô, vạch H-alpha, nằm ở \qty{656.279}{nm} trong không khí. Cùng vạch đó của đơteri ngắn hơn \qty{0.179}{nm}, vì hạt nhân đơteri nặng gấp đôi. (a) Tìm năng suất phân giải cần để tách hai vạch. (b) Ở bước sóng này, với ánh sáng tới vuông góc, cách tử 1200 vạch trên milimét có những bậc nào? Phải chiếu sáng một phần cách tử rộng bao nhiêu? (c) Trả lời lại câu (b) cho cách tử 300 vạch trên milimét ở bậc ba.
:::

::: exercise exr:grt-echelle {level=2 kind=computation}
Cách tử echelle là một cách tử blaze thưa vạch, dùng ở bậc cao. Một cách tử echelle có 79 vạch trên milimét và góc blaze $63{,}4^\circ$, được dùng trong cách bố trí Littrow (@fig:grt-exr-echelle). (a) Tìm bậc có bước sóng blaze gần \qty{589}{nm} nhất, và bước sóng blaze đó. (b) Tìm khoảng phổ tự do ở đó. (c) Ánh sáng phủ \qty{50}{mm} của cách tử. Tìm năng suất phân giải và bước nhỏ nhất mà cách tử phân giải được. (d) Giải thích vì sao cách tử echelle cần một cách tử thứ hai hoặc một lăng kính trải ánh sáng theo phương vuông góc.

::: figure fig:grt-exr-echelle {fig=e3-12-exr-echelle width=0.8}
Cách tử echelle trong cách bố trí Littrow, hình phác không theo tỉ lệ. Các mặt rãnh dốc, nghiêng $63{,}4^\circ$, quay về phía chùm tới, và ánh sáng có bước sóng blaze quay thẳng ngược lại. Các rãnh cách nhau \qty{12.7}{\micro m}.
:::
:::

::: exercise exr:grt-etalon-grating {level=3 kind=context}
Etalon của @ex:fpi-etalon-5mm, với hai gương cách nhau \qty{5.00}{mm}, có khoảng phổ tự do \qty{0.0347}{nm} gần \qty{589}{nm}. Trước hết, một cách tử phải cho biết một vạch thuộc về đỉnh nào của etalon. (a) Giải thích vì sao cách tử phải phân giải được những bước nhỏ hơn khoảng phổ tự do của etalon. (b) Tìm năng suất phân giải cần thiết, và so sánh nó với bậc của etalon. (c) Phải chiếu sáng một phần rộng bao nhiêu của cách tử 1200 vạch trên milimét ở bậc một?
:::

::: exercise exr:grt-blaze-range {level=3 kind=derivation}
Trong cách bố trí Littrow ở góc blaze, qua mỗi chu kì đường đi tới và về của ánh sáng tăng thêm $2d\sin\theta_\mathrm{B} = \lambda_\mathrm{B}$. Trong một mô hình đơn giản, trên mỗi chu kì cách tử nhân trường với pha $e^{i2\pi\alpha x/d}$, với $\alpha = \lambda_\mathrm{B}/\lambda$. (a) Chứng tỏ rằng phần ánh sáng ở bậc $m$ là $\eta_m = [\sin(\pi(m - \alpha))/(\pi(m - \alpha))]^2$. (b) Chứng tỏ rằng tại $\lambda = \lambda_\mathrm{B}$, toàn bộ ánh sáng đi vào bậc 1. (c) Tìm hai bước sóng tại đó $\eta_1 = 1/2$.
:::

## Rãnh ghi là cách tử

::: exercise exr:grt-cd-spots {level=1 kind=computation}
Một bút laser đỏ \qty{650}{nm} chiếu qua lỗ trên một tấm bìa A4 dài \qty{297}{mm}, vuông góc lên một đĩa CD cách bìa \qty{75}{mm}. (a) Trên tấm bìa, hai chấm bậc một cách nhau bao xa, và hai chấm bậc hai cách nhau bao xa? (b) Cả bốn chấm có nằm vừa trên tấm bìa không? (c) Tấm bìa được dời ra cách đĩa \qty{150}{mm}. Những chấm nào vẫn còn nằm trên bìa?
:::

::: exercise exr:grt-bluray {level=2 kind=context}
Đĩa Blu-ray có các rãnh ghi cách nhau \qty{0.32}{\micro m}. (a) Chứng tỏ rằng bút laser tím \qty{405}{nm}, chiếu vuông góc, không cho bậc một nào ra khỏi đĩa. (b) Với những góc tới nào thì ánh sáng này có bậc $-1$? (c) Tìm bước sóng dài nhất mà đĩa Blu-ray có thể gửi vào một bậc một nào đó. (d) Dưới ngọn đèn, đĩa Blu-ray chỉ cho thấy màu khi bạn nhìn xiên, từ gần hướng của đèn. Giải thích vì sao.
:::

::: exercise exr:grt-disc-colour {level=2 kind=context}
Một ngọn đèn đặt thẳng phía trên một đĩa CD trên bàn. Bạn nhìn đĩa dưới góc $\theta$ so với pháp tuyến của nó (@fig:grt-exr-disc). (a) Những bước sóng nào tới mắt bạn tại $\theta = 25^\circ$, $40^\circ$ và $60^\circ$? (b) Bạn thấy màu gì theo mỗi hướng? (c) Đĩa DVD cho thấy màu gì ở $40^\circ$?

::: figure fig:grt-exr-disc {fig=e3-12-exr-disc width=0.8}
Một ngọn đèn đặt thẳng phía trên một đĩa CD trên bàn, và một con mắt nhìn đĩa dưới góc $\theta$ so với pháp tuyến. Các rãnh ghi chạy vuông góc với trang giấy.
:::
:::

::: exercise exr:grt-green-pitch {level=3 kind=context}
Làm lại phép đo của @ex:grt-dvd-pitch với bút laser lục \qty{532}{nm}, chính xác tới \qty{1}{nm}, và kết quả $d = \qty{741}{nm}$. Đọc $L$ và $X$ chính xác tới \qty{1}{mm}. (a) Tìm vị trí các chấm và độ bất định của $d$ khi tấm bìa ở cách \qty{75}{mm}. (b) Các chấm phải nằm cách hai đầu tấm bìa A4 dài \qty{297}{mm} ít nhất \qty{3}{mm}, với lỗ ở giữa bìa. Tìm khoảng cách $L$ lớn nhất còn giữ được các chấm trên bìa. (c) Tìm độ bất định của $d$ ở khoảng cách đó. Giờ nguồn sai số nào lớn nhất?
:::

## Máy quang phổ

::: exercise exr:grt-slit-choice {level=1 kind=computation}
Một máy quang phổ có ống chuẩn trực tiêu cự \qty{100}{mm} và một cách tử 600 vạch trên milimét được chiếu vuông góc. Ống kính camera của nó có tiêu cự \qty{100}{mm}, với các điểm ảnh rộng \qty{5.0}{\micro m}. Máy làm việc ở bậc một gần \qty{589}{nm}. (a) Khe được phép rộng bao nhiêu, nếu ảnh của nó chỉ được phủ \qty{0.20}{nm}? (b) Một điểm ảnh phủ bao nhiêu nanômét? (c) Ảnh của khe rộng bao nhiêu điểm ảnh, và như thế có đủ theo quy tắc lấy mẫu không?
:::

::: exercise exr:grt-pupil-limit {level=2 kind=computation}
Một camera điện thoại có $f = \qty{4.25}{mm}$ ở f/1,8 và các điểm ảnh cách nhau \qty{1.41}{\micro m}. Nó nhìn vào một cách tử truyền qua 1000 vạch trên milimét. Cách tử được chiếu vuông góc, và camera thu bậc một gần hai vạch D. (a) Tìm góc của bậc, và năng suất phân giải mà đồng tử cho phép. (b) Tìm bước tăng của bước sóng giữa hai điểm ảnh kề nhau, và khoảng cách giữa hai vạch D tính bằng điểm ảnh. (c) Ở đây giới hạn nào tệ nhất: đồng tử, các điểm ảnh, hay một khe rộng \qty{0.1}{mm} đặt sau ống chuẩn trực \qty{333}{mm}? (d) Với điện thoại, cách tử này hay đĩa DVD là lựa chọn tốt hơn?
:::

::: exercise exr:grt-two-lines {level=2 kind=computation}
Hiệu chuẩn bản ghi mẫu của @sec:grt-dvd-lab chỉ trên hai vạch. Đó là vạch lam của thủy ngân ở \qty{435.8335}{nm}, tại điểm ảnh 1290,2, và vạch lục ở \qty{546.0750}{nm}, tại điểm ảnh 1913,0. Lấy $f = 3014$ và $x_0 = 2016$. (a) Giải @eq:grt-calibration để tìm hai hệ số, rồi tìm $d$ và $\theta_\mathrm{c}$. (b) Đọc hai vạch D ở các điểm ảnh 2190,0 và 2194,2. (c) Đọc vạch tím ở điểm ảnh 1123,7 và vạch vàng ở điểm ảnh 2122,8, rồi so sánh với NIST. Năm vạch cho ta điều gì mà hai vạch không cho được?
:::

::: exercise exr:grt-step-pixel {level=3 kind=derivation}
Một camera nhìn lệch góc $\theta_\mathrm{c}$ so với pháp tuyến của một cách tử được chiếu vuông góc, ở bậc một. (a) Từ @eq:grt-calibration, chứng minh rằng bước tăng của bước sóng từ một điểm ảnh sang điểm ảnh kế tiếp là $(d/f)\cos(\theta_\mathrm{c} + \psi)\cos^2\psi$. (b) Với bản ghi mẫu của @sec:grt-dvd-lab, lấy $d = \qty{740}{nm}$, $\theta_\mathrm{c} = 50^\circ$ và $f = 3014$. Tìm bước tăng đó ở $\psi = -16{,}5^\circ$; $0$; $3{,}3^\circ$ và $13{,}3^\circ$. (c) Giải thích vì sao một đường thẳng qua các vạch thủy ngân không dùng được cho camera này, dù nó dùng được cho A1.
:::

## Đọc các vạch

::: exercise exr:grt-doppler-hg {level=1 kind=computation}
Thủy ngân trong đèn huỳnh quang có nhiệt độ gần \qty{310}{K}. Một nguyên tử thủy ngân có khối lượng \qty{200.59}{u}. (a) Tìm tốc độ điển hình $\sqrt{k_\mathrm{B}T/m}$ của các nguyên tử dọc theo phương nhìn. (b) Tìm độ dịch Doppler mà tốc độ này gây ra cho vạch lục ở \qty{546.075}{nm}. (c) Vạch này hẹp hơn bao nhiêu lần so với các vạch của máy quang phổ điện thoại, rộng khoảng \qty{0.24}{nm}?
:::

::: exercise exr:grt-unknown-lamp {level=2 kind=computation}
Máy quang phổ của bản ghi mẫu ở @sec:grt-dvd-lab nhìn vào một ngọn đèn chưa biết. @fig:grt-exr-lamp vẽ hàng điểm ảnh của nó. Dùng các hệ số của phép khớp, \qty{562.60}{nm} và \qty{474.77}{nm}, với $f = 3014$ và $x_0 = 2016$. (a) Tìm bước sóng của bốn vạch. (b) Trong đèn có khí gì? (c) Một trong các vạch lệch khỏi giá trị NIST của nó \qty{0.19}{nm}, nhiều hơn các vạch khác. Đó là vạch nào, và vì sao?

::: figure fig:grt-exr-lamp {fig=e3-12-exr-lamp width=0.9}
Một hàng mô phỏng của ảnh chụp một ngọn đèn chưa biết, qua máy quang phổ của bản ghi mẫu. Bốn vạch nằm ở các điểm ảnh 1351,1; 1651,9; 2180,0 và 2841,2.
:::
:::

::: exercise exr:grt-equivalent-width {level=2 kind=derivation}
Mô hình hóa một vạch tối bằng một hình chữ nhật. Thông lượng giảm xuống 0,05 của phổ nền liên tục trên một độ rộng \qty{0.08}{nm}. Một máy quang phổ biến mỗi bước sóng thành một hình chữ nhật rộng \qty{0.30}{nm}, có diện tích bằng 1. (a) Tìm độ rộng tương đương của vạch. (b) Phác họa vạch mà máy quang phổ ghi được, và tìm độ sâu của nó ở giữa. (c) Chứng minh rằng diện tích của chỗ lõm ghi được bằng độ rộng tương đương.
:::

::: exercise exr:grt-d-vacuum {level=1 kind=computation}
(a) Đổi hai vạch D, ở \qty{588.9950}{nm} và \qty{589.5924}{nm} trong không khí, thành bước sóng trong chân không bằng @eq:bhr-edlen. (b) Tìm hiệu các giá trị $1/\lambda$ của chúng theo $\mathrm{cm^{-1}}$, và hiệu năng lượng photon của chúng theo electronvôn. (c) Nếu dùng bước sóng trong không khí, bạn sẽ mắc sai số bao nhiêu ở câu (b)?
:::

## Máy quang phổ bằng đĩa DVD

::: exercise exr:grt-wedge {level=2 kind=context}
Hai lưỡi dao cạo của một khe không hoàn toàn song song. Dọc theo khe, độ rộng của nó tăng từ \qty{0.08}{mm} ở trên xuống \qty{0.14}{mm} ở dưới (@fig:grt-exr-wedge). Khe nằm ở mặt phẳng tiêu của một ống chuẩn trực \qty{333}{mm}, đặt trước một đĩa DVD được chiếu vuông góc. Gần hai vạch D, mỗi điểm ảnh phủ \qty{0.146}{nm}. (a) Tìm độ rộng của ảnh khe ở trên và ở dưới, tính bằng nanômét và bằng điểm ảnh. (b) Khe rộng bao nhiêu thì ảnh của nó rộng bằng khoảng cách giữa hai vạch D? (c) Hai vạch D tách rõ nhất trên hàng nào của ảnh, và vì sao phải đọc mọi vạch trên cùng một hàng?

::: figure fig:grt-exr-wedge {fig=e3-12-exr-wedge width=0.8}
Một khe có hai mép không song song, rộng \qty{0.08}{mm} ở trên và \qty{0.14}{mm} ở dưới. Hai vạch D trên ảnh hẹp ở trên và rộng ở dưới. Hình vẽ không theo tỉ lệ.
:::
:::

::: exercise exr:grt-dvd-littrow {level=3 kind=context}
Một mảnh đĩa DVD còn giữ lớp kim loại là một cách tử phản xạ. Ánh sáng từ khe chiếu lên nó gần cách bố trí Littrow, và điện thoại nhìn ngược lại dọc theo chùm sáng (@fig:grt-exr-littrow). (a) Chứng minh rằng đĩa DVD được chiếu vuông góc không cho bậc hai của hai vạch D. (b) Bậc hai của \qty{589.29}{nm} quay ngược lại dọc theo chùm sáng ở góc nào? (c) Tìm độ tán sắc góc ở đó. Với $f = 3014$ điểm ảnh, tìm bước tăng của bước sóng giữa hai điểm ảnh kề nhau. Tìm cả khoảng cách giữa hai vạch D tính bằng điểm ảnh. (d) Một khe rộng \qty{0.1}{mm} đặt cách đĩa DVD \qty{297}{mm}, không có ống chuẩn trực. Chứng minh rằng hai vạch D vẫn được hội tụ nét. Rồi tìm độ rộng của ảnh khe tính bằng nanômét theo @eq:grt-slit-width. (e) Bước sóng nào của bậc một quay về cùng góc đó, và nó có làm hỏng bức ảnh không?

::: figure fig:grt-exr-littrow {fig=e3-12-exr-littrow width=0.8}
Đĩa DVD dùng làm cách tử phản xạ gần cách bố trí Littrow, nhìn từ trên xuống. Cái ống có khe và chiếc điện thoại nằm cạnh nhau. Cả hai cùng hướng vào đĩa DVD dưới góc $\theta_\mathrm{L}$ so với pháp tuyến của đĩa. Bậc hai quay ngược lại dọc theo chùm sáng.
:::
:::
