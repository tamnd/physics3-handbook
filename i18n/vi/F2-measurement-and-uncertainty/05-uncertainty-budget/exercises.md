---
title: Bài tập
source: content/F2-measurement-and-uncertainty/05-uncertainty-budget/exercises.md
source_hash: "245285ff"
translator: agent
reviewed_by: ""
---

## Mô hình và các nguồn của nó

::: exercise exr:bdg-predict-check {level=1 kind=context}
Quay lại các dự đoán của bạn ở đầu chương. (a) Tìm độ bất định chuẩn tổng hợp của ba thành phần độc lập 0,3 mm, 0,4 mm và 1,2 mm. (b) Cách nào làm $u_\mathrm{c}$ giảm nhiều hơn, giảm một nửa thành phần lớn nhất hay thành phần lớn thứ hai? Hãy nêu các con số từ @ex:bdg-improve. (c) Bạn có được bỏ một hiệu chính bằng một phần mười $u_\mathrm{c}$, cùng với độ bất định của nó không?
:::

::: exercise exr:bdg-coin-density {level=1 kind=context}
Bạn tìm khối lượng riêng của một đồng xu từ khối lượng và thể tích của nó. Một cái cân nhà bếp cân một chồng mười đồng xu. Một ống đong cho thể tích của chúng từ mức nước dâng lên khi thả chúng vào (@fig:bdg-exr-coin). (a) Viết mô hình đo của khối lượng riêng của một đồng xu, và gọi tên các đại lượng đầu vào và đại lượng đầu ra của nó. (b) Thêm hai hiệu chính vào mô hình, một cho cái cân và một cho việc đọc mức nước, mỗi hiệu chính có ước lượng của nó. (c) Xếp năm nguồn độ bất định vào năm nhóm của @fig:bdg-fishbone.
:::

::: figure fig:bdg-exr-coin {fig=f2-05-exr-coin width=0.8}
Một phép đo khối lượng riêng. (a) Một chồng mười đồng xu trên một cái cân nhà bếp. (b) Một ống đong có nước ở mức $V_1$. (c) Cùng ống đong đó với các đồng xu ở đáy và nước ở mức cao hơn $V_2$; mặt cong của nước được vẽ ở mỗi mức.
:::

::: exercise exr:bdg-free-fall {level=2 kind=context}
Cách thứ hai của Chương 1 thả một quả bóng từ trạng thái đứng yên qua một độ cao $H$ và tìm $g = 2H/t^2$. Thời gian $t$ là khoảng thời gian mà điện thoại nghe được giữa tiếng tách lúc thả và tiếng đập lúc chạm đất (@fig:bdg-exr-free-fall). (a) Vẽ một sơ đồ nhân quả với ít nhất mười nguyên nhân. (b) Với mỗi nguyên nhân, nói nó đi vào mô hình, bị phương pháp loại bỏ, có thể được đánh giá và chỉ ra là nhỏ, hay chưa thể được đánh giá. (c) Âm thanh truyền với tốc độ khoảng 343 m/s. Điện thoại nằm trên sàn. Âm thanh nào trong hai âm thanh đến điện thoại muộn, và muộn bao lâu, với $H = \qty{1.50}{m}$? Đó là một hiệu chính hay một độ bất định?
:::

::: figure fig:bdg-exr-free-fall {fig=f2-05-exr-free-fall width=0.8}
Cách dùng rơi tự do. Một quả bóng được giữ sát cạnh một chiếc bàn rồi được thả; nó rơi qua độ cao $H$ xuống sàn. Một chiếc điện thoại nằm trên sàn gần điểm chạm đất, và ghi âm thanh lúc thả và lúc chạm đất.
:::

## Đánh giá và tổng hợp

::: exercise exr:bdg-thermometer {level=1 kind=computation}
Một nhiệt kế số hiển thị theo bước 0,01 °C. Mười số đọc của một bể nước có giá trị trung bình 23,46 °C với $s = \qty{0.035}{K}$. Giấy chứng nhận của nhiệt kế cho một hiệu chính +0,12 °C với độ bất định mở rộng 0,10 K cho $k = 2$. Bản thân bể nước thay đổi trong phạm vi $\pm 0{,}05$ K. (a) Viết mô hình, với một hiệu chính cho bể có ước lượng bằng không. (b) Đánh giá mỗi đầu vào, và nói nó thuộc loại A hay loại B. (c) Tìm nhiệt độ và độ bất định chuẩn tổng hợp của nó, và tỉ phần của mỗi đầu vào. (d) Với độ tản của các số đọc, độ phân giải của màn hiển thị có nên có một dòng riêng không?
:::

::: exercise exr:bdg-bars {level=1 kind=computation}
@fig:bdg-exr-bars cho thấy bảng tổng hợp của một chiều dài: bốn thành phần độc lập 0,30 mm, 0,12 mm, 0,08 mm và 0,05 mm. (a) Tìm $u_\mathrm{c}$ và tỉ phần của mỗi đầu vào. (b) Tìm tổng thông thường, và nói nó phóng đại $u_\mathrm{c}$ bao nhiêu. (c) Tìm $u_\mathrm{c}$ nếu thành phần lớn nhất được giảm một nửa, và nếu thay vào đó ba thành phần nhỏ hơn bị loại bỏ.
:::

::: figure fig:bdg-exr-bars {fig=f2-05-exr-bars width=0.8}
Bảng tổng hợp của một chiều dài dưới dạng bốn cột nằm ngang của các thành phần, tính bằng mm, có nhãn từ A đến D: 0,30, 0,12, 0,08 và 0,05.
:::

::: exercise exr:bdg-spring {level=2 kind=computation}
Trong bài thực hành lò xo của Chương 2, một chiếc điện thoại khối lượng $m$ dao động lên xuống trên một lò xo khối lượng $m_\mathrm{s}$ với chu kì $T$ (@fig:bdg-exr-spring). Độ cứng là $k = 4\pi^2 (m + m_\mathrm{s}/3)/T^2$, trong đó $m_\mathrm{s}/3$ hiệu chính cho phần lò xo chuyển động. Một cái cân nhà bếp có bước 1 g và sai số cho phép lớn nhất $\pm 2$ g cho $m = \qty{191.2}{g}$ và $m_\mathrm{s} = \qty{12}{g}$; lấy $u(m_\mathrm{s}) = \qty{1}{g}$. Chu kì là $T = \qty{0.8104}{s}$ với $u(T) = \qty{0.4}{ms}$. (a) Tìm $u(m)$. (b) Tìm $k$, và thành phần của mỗi đầu vào bằng cách thay đổi từng đầu vào một. (c) Đầu vào nào chiếm ưu thế? (d) $k$ thay đổi bao nhiêu nếu bạn bỏ hiệu chính $m_\mathrm{s}/3$?
:::

::: figure fig:bdg-exr-spring {fig=f2-05-exr-spring width=0.6}
Một chiếc điện thoại trong túi zip treo dưới một lò xo xoắn gắn vào một giá đỡ và dao động lên xuống. Các nhãn đánh dấu khối lượng của điện thoại $m$, khối lượng của lò xo $m_\mathrm{s}$ và chu kì $T$.
:::

::: exercise exr:bdg-curvature {level=2 kind=derivation}
Cho $Y = X^2$. (a) Với $x = 2{,}0$ và $u(x) = 0{,}1$, tìm các thay đổi của $y$ cho một bước $+u$ và một bước $-u$, và so sánh chúng với $2x\,u(x)$. (b) Làm lại với $x = 0{,}1$ và $u(x) = 0{,}1$, với sự giúp đỡ của @fig:bdg-exr-curvature. Mô hình có gần tuyến tính trên bước đó không? (c) Tại $x = 0$, @eq:bdg-step cho gì? Với một $X$ theo phân bố chuẩn có giá trị trung bình 0 và độ lệch chuẩn 0,1, độ lệch chuẩn của $X^2$ là 0,0141. Vì sao phương pháp bước bỏ sót nó?
:::

::: figure fig:bdg-exr-curvature {fig=f2-05-exr-curvature width=0.8}
Đường cong $y = x^2$. (a) Từ $x = -0{,}3$ đến 2,3: gần $x = 2{,}0$, các bước tới 1,9 và 2,1 làm $y$ thay đổi $-0{,}39$ và $+0{,}41$, gần như cùng độ lớn. (b) Phóng to gần gốc tọa độ: gần $x = 0{,}1$, các bước tới 0,0 và 0,2 làm $y$ thay đổi $-0{,}01$ và $+0{,}03$.
:::

## Đầu vào chiếm ưu thế

::: exercise exr:bdg-many-lines {level=2 kind=context}
Một học sinh nộp bảng tổng hợp của một con lắc điện thoại trong @fig:bdg-exr-many-lines, với mười dòng. Học sinh đã dùng $L = \qty{804}{mm}$ từ điểm treo đến điểm giữa của điện thoại và $g = 4\pi^2 L/T^2$, và báo cáo $g = \qty{9.7940}{m/s^2}$ với $u_\mathrm{c} = \qty{0.0064}{m/s^2}$. (a) Dòng nào tính một nguồn hai lần? (b) Nguồn nào chiếm ưu thế trong bảng tổng hợp của @ex:bdg-g-steps bị thiếu? (c) Mô hình còn thiếu gì nữa, và điều đó làm giá trị dịch đi bao nhiêu? (d) Những dòng nào lẽ ra mỗi dòng chỉ cần là một câu trong hồ sơ?
:::

::: figure fig:bdg-exr-many-lines {fig=f2-05-exr-many-lines width=1}
Bảng tổng hợp của một học sinh cho một con lắc điện thoại, dưới dạng mười cột nằm ngang của các thành phần của $g$ tính bằng m/s². Năm cột đầu là cấp của thước dây, số đọc ở đầu trên, số đọc ở đầu dưới, nhiệt độ của thước dây và đồng hồ. Năm cột sau là việc lấy mẫu, độ tản của các lượt, khối lượng của sợi chỉ, sự tắt dần và thủy triều. Ba cột của thước dây mỗi cột bằng 0,0035; các cột khác nằm dưới 0,0013, và hai cột cuối quá ngắn để nhìn thấy. Giá trị tổng hợp được ghi là 0,0064.
:::

::: exercise exr:bdg-improve-options {level=2 kind=computation}
Sau khi dùng bút chì, bảng tổng hợp của @sec:bdg-pendulum-lab có $u_\mathrm{c}(g) = \qty{0.0187}{m/s^2}$. Có ba thay đổi để lựa chọn. (i) Một thước dây cấp I, với sai số cho phép lớn nhất $\pm 0{,}2$ mm tới 1 m, cho cả $\ell$ và $d$. (ii) Cạnh của một thước thép thay cho bút chì, xác định đường thăng bằng tới $\pm 0{,}5$ mm. (iii) Một phép đo $r_\mathrm{g}^2$ tới 5 phần trăm. (a) Tìm $u_\mathrm{c}$ cho mỗi thay đổi riêng lẻ. (b) Có cặp thay đổi nào đạt mục tiêu 0,0098 m/s² không? Cả ba thay đổi thì sao? (c) Vì sao thước dây tốt hơn lợi được ít như vậy?
:::

::: exercise exr:bdg-length-choice {level=2 kind=computation}
Cùng chiếc điện thoại đó treo trên một sợi chỉ sao cho $L = \qty{0.5}{m}$ hoặc $L = \qty{1.5}{m}$. Các độ bất định của các đầu vào giống như trong @sec:bdg-pendulum-lab, và độ bất định tương đối của chu kì cũng vậy. (a) Các thành phần của $d$ và của $r_\mathrm{g}^2$ thay đổi thế nào theo $L$? Hãy lập luận từ @eq:bdg-pendulum-model trước khi tính. (b) Tìm $u_\mathrm{c}(g)$ ở cả hai chiều dài bằng cách thay đổi từng đầu vào một. (c) Chiều dài nào gần đạt mục tiêu 1 phần 1000 nhất, và điều gì giới hạn một con lắc dài hơn nữa trong một căn phòng?
:::

::: exercise exr:bdg-fg5 {level=1 kind=computation}
Dùng bảng của @sec:bdg-gravimeter. (a) Kiểm tra rằng mười lăm số hạng cho $u_\mathrm{c} = \qty{11.05}{nm/s^2}$, và tìm giá trị tương đối của nó. (b) Tìm $u_\mathrm{c}$ khi không có số hạng Coriolis, nếu một cách lắp đặt tốt hơn loại bỏ nó. (c) Tám số hạng 1 nm/s² chiếm bao nhiêu phần phương sai? Loại bỏ tất cả chúng có đáng công sức không?
:::

## Các hiệu chính và bài thực hành

::: exercise exr:bdg-buoyancy {level=3 kind=derivation}
Một quả nặng có khối lượng riêng $\rho_\mathrm{p}$ dao động trong không khí có khối lượng riêng $\rho_\mathrm{a}$. (a) Chứng minh rằng lực đẩy làm lực kéo về tâm giảm theo hệ số $1 - \rho_\mathrm{a}/\rho_\mathrm{p}$, trong khi khối lượng cần di chuyển giữ nguyên. Vậy con lắc dao động như thể $g$ bằng $g(1 - \rho_\mathrm{a}/\rho_\mathrm{p})$. (b) Chứng minh rằng $C_\mathrm{b} = 1/(1 - \rho_\mathrm{a}/\rho_\mathrm{p}) \approx 1 + \rho_\mathrm{a}/\rho_\mathrm{p}$. (c) Tìm $C_\mathrm{b}$ cho chiếc điện thoại, cho một quả nặng bằng thép 7800 kg/m³, và cho một quả bóng bàn 2,7 g có đường kính 40 mm. Với vật nào thì phép gần đúng của (b) không đủ tốt ở mức 1 phần $10^4$?
:::

::: exercise exr:bdg-radius-gyration {level=3 kind=derivation}
Một vật rắn khối lượng $M$ dao động quanh một điểm treo ở khoảng cách $L$ phía trên khối tâm của nó. Mômen quán tính của nó đối với điểm treo là $M(L^2 + r_\mathrm{g}^2)$. (a) Chứng minh rằng $T = 2\pi\sqrt{(L^2 + r_\mathrm{g}^2)/(gL)}$, và do đó chiều dài tương đương là $L + r_\mathrm{g}^2/L$. (b) Chứng minh rằng $T^2 L$ là một hàm bậc nhất của $L^2$, và hệ số góc cùng tung độ gốc cho $g$ và $r_\mathrm{g}^2$. (c) Với $r_\mathrm{g}^2 = \qty{0.00245}{m^2}$, $r_\mathrm{g}^2$ làm chu kì dài thêm bao nhiêu phần ở $L = \qty{0.8}{m}$ và ở $L = \qty{0.2}{m}$? (d) Ở $L = \qty{0.2}{m}$, tìm $u(L^2)$ với $u(L) = \qty{1.354}{mm}$, và so sánh nó với $r_\mathrm{g}^2$. Bạn phải đo cái gì tốt hơn để tìm $r_\mathrm{g}^2$ theo cách này?
:::

::: exercise exr:bdg-lab-own {level=2 kind=context}
Làm bài thực hành của @sec:bdg-pendulum-lab với chiếc điện thoại của chính bạn. (a) Nêu bảng tổng hợp của bạn với đủ bảy cột, và $g$ của bạn cùng $u_\mathrm{c}$. (b) Gọi tên đầu vào chiếm ưu thế của bạn, và nói bạn sẽ thay đổi gì để giảm nó một nửa. (c) So sánh các tỉ phần của bạn với các tỉ phần của các số đọc mô phỏng. Nếu một tỉ phần của bạn khác xa tỉ phần mô phỏng, hãy tìm lí do.
:::
