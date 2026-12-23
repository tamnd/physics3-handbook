---
title: "Thí nghiệm: đếm phông phóng xạ"
source: content/Q1-modern-physics/07-radioactivity/07-dcy-geiger-lab.md
source_hash: "28694923"
translator: agent
reviewed_by: ""
---

Đặt ống đếm Geiger trên bàn, dù không có nguồn nào ở gần, nó vẫn kêu lách cách. Các tiếng ấy đến từ các hạt nhân con của radon trong không khí, từ kali 40 và thori trong tường, và từ muon của tia vũ trụ (@sec:dcy-dating). Năm 1910, Rutherford và Geiger đếm chớp sáng của một nguồn poloni, và số đếm của họ tuân theo định luật Poisson (@sec:dcy-poisson). Thí nghiệm này hỏi xem tiếng lách cách trong phòng bạn có tuân theo cùng định luật ấy không. Sau đó ta dùng ống đếm để thấy kali 40 trong một lọ muối ăn kiêng.

## Ống đếm đếm cái gì

Ống Geiger-Müller là một ống kim loại chứa khí ở áp suất thấp, dọc trục có một sợi dây mảnh mang điện thế khoảng $\qty{400}{V}$. Hạt mang điện đi qua chất khí sẽ giải phóng vài electron. Điện trường mạnh gần sợi dây tăng tốc chúng, chúng lại giải phóng thêm electron, cho tới khi một thác electron chạy dọc khắp sợi dây. Vì thế mỗi hạt cho một xung có cùng độ lớn, bất kể năng lượng của hạt. Máy đếm biến mỗi xung thành một tiếng lách cách và cộng thêm 1 vào số đếm. Sau mỗi xung, ống có một thời gian chết cỡ $\qty{0.2}{ms}$. Ở tốc độ một số đếm mỗi giây, ống bỏ sót khoảng một trong 5000 số đếm, và ta bỏ qua phần này.

Ống chỉ đếm được những hạt tới được chất khí bên trong. Hạt alpha dừng lại ở thành ống. Phần lớn tia gamma đi xuyên qua chất khí mà không va chạm. Hạt beta trên khoảng $\qty{0.5}{MeV}$ xuyên qua được thành thép mỏng và được đếm khá đủ. Vậy tốc độ đếm chỉ là một phần nhỏ $\varepsilon$ của độ phóng xạ gần ống, và ta gọi $\varepsilon$ là hiệu suất của ống đếm.

Nếu mỗi phân rã gần ống độc lập với các phân rã khác, thì số đếm trong những khoảng thời gian bằng nhau tuân theo định luật Poisson @eq:dcy-poisson. Có hai con số để kiểm tra điều này. Con số thứ nhất là tỉ số giữa phương sai mẫu $s^2$ và giá trị trung bình $\bar{n}$, tỉ số này gần bằng 1 với số đếm Poisson. Với $m$ khoảng, nó tản mạn quanh 1 cỡ $\sqrt{2/(m - 1)}$, tức là 0,11 khi $m = 180$. Con số thứ hai là $\chi^2$ của biểu đồ tần suất so với định luật Poisson, theo @eq:dcy-chi2, như trong @ex:dcy-chi2-1910.

## Muối

Muối ăn kiêng chủ yếu là kali clorua, KCl, dành cho những người phải ăn ít natri. Kali chiếm 52,4 phần trăm khối lượng của muối, và 0,0117 phần trăm số nguyên tử kali là kali 40 [@kondev2021]. Như trong @ex:dcy-body-potassium, một gam kali có độ phóng xạ $\qty{31.717}{Bq}$. Do đó một gam KCl có

$$
A_\mathrm{KCl} = \qty{31.717}{Bq/g} \times \frac{39.098}{74.551} = \qty{16.634}{Bq/g}.
$$ {#eq:dcy-kcl-activity}

Trong các phân rã này, 89,3 phần trăm phát ra hạt beta có năng lượng tới $\qty{1.31}{MeV}$, số còn lại phát ra tia gamma $\qty{1.46}{MeV}$ [@kondev2021]. Một lọ $\qty{200}{g}$ chứa khoảng 3300 Bq, gần bằng 4000 Bq của kali trong cơ thể bạn. Phần lớn hạt beta dừng lại ngay trong muối, nên ống chỉ đếm được các hạt beta từ vài milimét trên cùng. @fig:dcy-geiger-kit cho thấy ống đặt trên đĩa muối.

::: figure fig:dcy-geiger-kit {fig=q1-07-geiger-kit width=1}
Bộ dụng cụ của thí nghiệm, hình vẽ phác không theo tỉ lệ. Ống đếm được treo ở một độ cao cố định phía trên một đĩa phẳng đựng muối ăn kiêng. Bảng mạch đếm kêu một tiếng cho mỗi xung và gửi số đếm sang điện thoại.
:::

## Thí nghiệm

::: lab lab:dcy-background-counts (Đếm phông phóng xạ và muối ăn kiêng) {kind=home kit=extras}
*Mục tiêu.* Kiểm tra xem số đếm phông có tuân theo định luật Poisson không, và đo tốc độ đếm tăng thêm do kali 40 trong muối ăn kiêng.

*Dụng cụ.* Một máy đếm Geiger hiện hoặc gửi được số đếm, chẳng hạn một bộ kit có ống SBM-20 và ứng dụng trên điện thoại. Một gói muối ăn kiêng có ghi tỉ lệ kali clorua trên nhãn, một cân nhà bếp, một đĩa phẳng rộng khoảng $\qty{10}{cm}$ và một đồng hồ bấm giờ. Một giá đỡ hoặc một chồng sách để giữ ống ở độ cao cố định. @fig:dcy-geiger-kit cho thấy cách bố trí.

*Các bước.*

1. Bật máy đếm và để nó chạy vài phút, xa máy báo khói, đồng hồ dạ quang cũ và gạch men tráng.
2. Giữ ống cách đĩa rỗng $\qty{1}{cm}$. Ghi số đếm trong 180 khoảng $\qty{10}{s}$, mất $\qty{30}{min}$. Ứng dụng trên điện thoại có thể ghi lại, hoặc bạn đọc tổng số đếm sau mỗi mười giây.
3. Cân $\qty{200}{g}$ muối ăn kiêng và rải phẳng trong đĩa. Đặt đĩa trở lại dưới ống, ở đúng độ cao cũ.
4. Ghi thêm 90 khoảng $\qty{10}{s}$.

*Phân tích.*

1. Với phông, tìm giá trị trung bình $\bar{n}$, phương sai $s^2$ và tỉ số của chúng. Vẽ biểu đồ tần suất của số đếm cùng định luật Poisson với trung bình $\bar{n}$.
2. Gộp các lớp có ít hơn năm khoảng dự kiến. Tìm $\chi^2$ theo @eq:dcy-chi2 và so sánh với số bậc tự do.
3. Từ các tổng, tìm hai tốc độ đếm $R = N/T$, mỗi tốc độ có độ bất định $\sqrt{N}/T$. Hai số đếm độc lập với nhau, nên độ bất định của hiệu là căn của tổng các bình phương.
4. Chia tốc độ tăng thêm cho độ phóng xạ của muối theo @eq:dcy-kcl-activity. Kết quả là hiệu suất $\varepsilon$ của ống với đĩa này.

*Một bản ghi mẫu.* Các số đọc dưới đây là mô phỏng, không phải đo. Máy tính rút số đếm Poisson với trung bình 4,0 cho mỗi khoảng phông và 7,6 cho mỗi khoảng có muối.

| Lần đo | Số khoảng $m$ | Tổng $N$ | Thời gian $T$ | Trung bình $\bar{n}$ | $s^2/\bar{n}$ |
| --- | --- | --- | --- | --- | --- |
| Phông | 180 | 692 | $\qty{1800}{s}$ | 3,844 | 1,00 |
| Có $\qty{200}{g}$ KCl | 90 | 655 | $\qty{900}{s}$ | 7,278 | 1,17 |

: Bản ghi mẫu mô phỏng của thí nghiệm, không phải số đo. Mỗi khoảng dài $\qty{10}{s}$. {#tbl:dcy-lab-record}

*Kết quả.* Tỉ số của phông, $s^2/\bar{n} = 1{,}00$, nằm gọn trong khoảng $1 \pm 0{,}11$. @fig:dcy-lab-counts (b) so sánh biểu đồ tần suất với định luật Poisson. Với bảy lớp 0 hoặc 1, 2, 3, 4, 5, 6 và từ 7 trở lên, $\chi^2 = 8{,}98$ với 5 bậc tự do. Một giá trị lớn như vậy xuất hiện ngẫu nhiên ở 11 phần trăm số bản ghi, nên bản ghi không cho lí do nào để nghi ngờ định luật Poisson. Các tốc độ đếm là $R_\mathrm{b} = 692/\qty{1800}{s} = (0{,}384 \pm 0{,}015)\ \mathrm{s^{-1}}$ và $R_\mathrm{s} = 655/\qty{900}{s} = (0{,}728 \pm 0{,}028)\ \mathrm{s^{-1}}$. Muối làm tốc độ đếm tăng thêm $(0{,}343 \pm 0{,}032)\ \mathrm{s^{-1}}$, gấp hơn mười lần độ bất định. Lượng muối có $200 \times \qty{16.634}{Bq} = \qty{3327}{Bq}$, nên $\varepsilon = 0{,}3433/3327 = 1{,}03 \times 10^{-4}$. Ống đếm được khoảng một trong mười nghìn phân rã.

*Những điều cần lưu ý.* Hiệu suất chỉ đúng cho ống, đĩa và độ cao này, nên thay đổi bất kì thứ nào cũng cần đo lại. Muối ăn kiêng có thể chứa cả muối khác; hãy dùng tỉ lệ KCl ghi trên nhãn. Phông thay đổi theo lượng radon trong phòng, và lượng này tăng khi cửa sổ đóng kín. Hãy đo phông trước và sau khi đo muối, và lấy trung bình hai tốc độ nếu chúng khác nhau.

*Bản ghi của bạn.* Lập bảng tương tự với số đếm của bạn. Nếu không có máy đếm, hãy dùng 2608 khoảng của năm 1910 trong `data/Q1/rutherford1910-counts`: trung bình là 3,872, phương sai 3,696 và tỉ số 0,955. Với $m = 2608$, tỉ số chỉ tản mạn quanh 1 cỡ 0,028, nên tỉ số năm 1910 nằm dưới 1 một khoảng bằng 1,6 lần độ tản mạn đó.

::: safety
Hãy để máy đếm đóng kín trong vỏ, và đừng bao giờ chạm vào bảng mạch khi máy đang bật: ống chạy ở điện thế khoảng $\qty{400}{V}$. Muối ăn kiêng là thực phẩm, nhưng lượng kali lớn gây hại cho người yếu thận, vì vậy đừng ăn muối đã dùng trong thí nghiệm. Hãy cất nó trong lọ kín có dán nhãn.
:::
:::

::: figure fig:dcy-lab-counts {fig=q1-07-lab-counts width=1}
Bản ghi mẫu mô phỏng của thí nghiệm, không phải số đo. (a) Số đếm trong mỗi khoảng 10 s theo thời gian; muối được đặt dưới ống ở phút thứ 30. (b) Biểu đồ tần suất của 180 số đếm phông (cột) và định luật Poisson với trung bình 3,844 (chấm).
:::

Tiếng lách cách trong một căn phòng và chớp sáng năm 1910 tuân theo cùng một định luật, dù nguồn của chúng khác nhau. Không phải ống đếm hay căn phòng quyết định độ tản mạn của số đếm, mà là tính ngẫu nhiên của từng phân rã.

::: check chk:dcy-lab
1. Một máy đếm ghi được 1200 số đếm phông trong $\qty{1}{h}$. Tìm tốc độ đếm và độ bất định của nó.
2. Vì sao ta cộng bình phương của hai độ bất định, chứ không cộng chính các độ bất định, để tìm độ bất định của tốc độ tăng thêm?
3. Một mẫu 100 khoảng cho $s^2/\bar{n} = 1{,}25$. Đây có phải dấu hiệu cho thấy số đếm không tuân theo định luật Poisson không?
:::
