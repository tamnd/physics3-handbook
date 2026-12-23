---
title: Bài tập
source: content/Q1-modern-physics/07-radioactivity/exercises.md
source_hash: "a6fab882"
translator: agent
reviewed_by: ""
---

Bài tập mức 1 chỉ dùng một ý trong một mục, còn bài tập mức 2 kết hợp hai hoặc ba ý. Bài tập mức 3 đòi hỏi bạn tự lập kế hoạch giải. Lời giải nằm ở cuối chương.

## Alpha, beta và gamma

::: exercise exr:dcy-equations (Bốn phân rã) {level=1 kind=computation}
Viết mỗi phân rã thành phương trình có ghi $Z$ và $A$, và gọi tên hạt nhân được tạo thành. (a) Urani 238 phân rã alpha. (b) Thori 234 phân rã beta. (c) Natri 22 phát ra pozitron. (d) Kali 40 phân rã beta phát ra electron. Số điện tích của các nguyên tố là U 92, Th 90, Pa 91, Na 11, Ne 10, K 19, Ar 18 và Ca 20.
:::

::: exercise exr:dcy-lead-brick (Viên gạch chì) {level=1 kind=computation}
Viên gạch chì dày $\qty{5.0}{cm}$ được đặt chắn một chùm hẹp tia gamma của coban 60, với $\mu = \qty{0.6669}{cm^{-1}}$. (a) Bao nhiêu phần tia đi qua được viên gạch? (b) Lớp chì phải dày bao nhiêu để cường độ tia giảm 1000 lần?
:::

::: exercise exr:dcy-royds-helium (Có đủ heli để thấy không?) {level=3 kind=estimation}
Ước lượng thể tích heli, ở $\qty{0}{°C}$ và áp suất một atmôtphe, đã tích tụ trong ống T của @xp:dcy-royds sau sáu ngày. Khí phóng xạ của $\qty{140}{mg}$ radi có cùng độ phóng xạ với lượng radi đó, tức $\qty{3.658e10}{Bq}$ cho mỗi gam. Mỗi phân rã của radon nhanh chóng kéo theo hai phân rã alpha nữa của các sản phẩm của nó. Giả sử mọi hạt alpha đều dừng lại trong T, và dùng $2{,}687 \times 10^{19}$ nguyên tử trong mỗi $\mathrm{cm^3}$ khí. Có hợp lí không khi cho rằng ống phóng điện hiện được các vạch phổ của một lượng khí ít ỏi như vậy?
:::

## Định luật phóng xạ

::: exercise exr:dcy-c14-times (Các thời gian của cacbon 14) {level=1 kind=computation}
Cacbon 14 có chu kì bán rã $\qty{5700}{yr}$ [@kondev2021]. Tìm hằng số phóng xạ của nó tính theo năm và theo giây, thời gian sống trung bình, và phần còn lại sau $\qty{1000}{yr}$.
:::

::: exercise exr:dcy-co60-source (Nguồn coban cũ) {level=1 kind=computation}
Một nguồn coban 60 có độ phóng xạ $\qty{3.7e10}{Bq}$ khi mới chế tạo. Coban 60 có chu kì bán rã $\qty{5.2714}{yr}$ [@kondev2021]. (a) Tìm độ phóng xạ của nguồn sau mười năm. (b) Khi mới chế tạo, nguồn chứa bao nhiêu hạt nhân coban 60, và khối lượng của chúng là bao nhiêu? Lấy khối lượng mol $\qty{59.934}{g/mol}$ và $\qty{1}{yr} = \qty{3.1557e7}{s}$.
:::

::: exercise exr:dcy-dice-lambda (Xúc xắc và hằng số phóng xạ) {level=2 kind=derivation}
Trong một trò chơi, sau mỗi lần gieo, mỗi con xúc xắc bị lấy ra với xác suất $p$. (a) Chứng tỏ số con dự kiến còn lại sau $n$ lần gieo là $N_0(1 - p)^n = N_0e^{-\lambda n}$ với $\lambda = -\ln(1 - p)$. (b) Chứng tỏ $\lambda \approx p$ khi $p$ nhỏ. (c) Tìm chu kì bán rã, tính theo số lần gieo, với $p = 1/6$ và $p = 1/20$, rồi so sánh mỗi giá trị với $\ln 2/p$.
:::

::: exercise exr:dcy-memory (Không có trí nhớ) {level=2 kind=derivation}
(a) Một hạt nhân đã tồn tại tới thời điểm $t$. Dùng @eq:dcy-decay-law để chứng tỏ xác suất nó tồn tại thêm một khoảng thời gian $s$ nữa không phụ thuộc $t$. (b) Chứng tỏ một nửa số hạt nhân sống ngắn hơn $t_{1/2}$, nên chu kì bán rã là thời gian sống trung vị. (c) Vì sao thời gian sống trung bình dài hơn thời gian sống trung vị?
:::

::: exercise exr:dcy-two-point (Chu kì bán rã từ hai số đọc) {level=1 kind=data}
Dùng bảng trong @xp:dcy-thoron. (a) Tìm $\lambda$ và $t_{1/2}$ chỉ từ các số đọc ở $t = 0$ và $t = \qty{155}{s}$. (b) Làm lại với các số đọc ở 28 s và 360 s. (c) Vì sao khớp với cả tám điểm cho giá trị tốt hơn mỗi cặp điểm?
:::

::: exercise exr:dcy-thoron-offset (Dòng điện không đổi chồng lên phân rã) {level=3 kind=data}
Giả sử dòng điện trong @xp:dcy-thoron là $I = I_0e^{-\lambda t} + C$, trong đó $C$ là dòng điện không đổi do cặn phóng xạ trên thành buồng. (a) Với $\lambda$ cố định, mô hình tuyến tính theo $I_0$ và $C$. Khớp hai đại lượng này bằng phương pháp bình phương tối thiểu với trọng số $1/I^2$, trọng số này cho mọi số đọc cùng độ bất định tương đối. Sau đó lặp lại với một dải giá trị $\lambda$ và giữ lại giá trị tốt nhất. (b) So sánh chu kì bán rã với $\qty{60.6}{s}$ và với $\qty{55.6}{s}$. (c) Với tám số đọc chỉ có hai chữ số, số liệu có quyết định được $C$ có mặt hay không?
:::

## Phân rã ngẫu nhiên và số đếm Poisson

::: exercise exr:dcy-zero-count (Khoảng thời gian im lặng) {level=1 kind=computation}
Nguồn năm 1910 cho trung bình 3,87 số đếm trong 7,5 s. Tìm xác suất không có số đếm nào trong một khoảng 15 s, và số khoảng như thế dự kiến có trong 1304 khoảng 15 s.
:::

::: exercise exr:dcy-poisson-mean (Tổng, giá trị trung bình và phương sai) {level=2 kind=derivation}
Dùng chuỗi $e^{\mu} = \sum_{k=0}^{\infty}\mu^k/k!$. Chứng tỏ các xác suất Poisson @eq:dcy-poisson cộng lại bằng 1, giá trị trung bình của chúng là $\mu$, và phương sai của chúng là $\mu$. Để tìm phương sai, trước hết hãy tìm giá trị trung bình của $k(k - 1)$.
:::

::: exercise exr:dcy-background (Nguồn trên phông nền) {level=2 kind=computation}
Đặt gần một nguồn, máy đếm cho 1200 số đếm trong $\qty{10}{min}$, còn khi bỏ nguồn đi thì cho 400 số đếm trong $\qty{10}{min}$. (a) Tìm số đếm thực của nguồn trong $\qty{10}{min}$ và độ bất định chuẩn của nó. (b) Hai số đếm độc lập với nhau. Vì sao phương sai của chúng cộng lại, dù các số đếm bị trừ cho nhau?
:::

::: exercise exr:dcy-count-time (Đếm trong bao lâu?) {level=2 kind=computation}
Một nguồn cho khoảng 5 số đếm mỗi giây, trên một phông nền có thể bỏ qua. (a) Phải đếm trong bao lâu để đo tốc độ đếm với độ bất định 1 phần trăm? (b) Thật ra phông nền cũng là 5 số đếm mỗi giây, được đo trong thời gian bằng thời gian đếm nguồn. Bây giờ mỗi lần đếm phải kéo dài bao lâu để tốc độ đếm thực có độ bất định 1 phần trăm?
:::

## Chuỗi phân rã và năng lượng của phân rã

::: exercise exr:dcy-tmax (Lượng hạt nhân con lớn nhất) {level=2 kind=derivation}
Suy ra @eq:dcy-tmax từ @eq:dcy-bateman. Sau đó chứng tỏ rằng tại $t_{\max}$, độ phóng xạ của hạt nhân mẹ và hạt nhân con bằng nhau, với hai hằng số phóng xạ bất kì.
:::

::: exercise exr:dcy-actinium-series (Họ actini) {level=1 kind=computation}
Urani 235 phân rã qua một chuỗi tới chì 207. Chuỗi gồm bao nhiêu phân rã alpha và bao nhiêu phân rã beta trừ?
:::

::: exercise exr:dcy-basement (Radon trong tầng hầm) {level=1 kind=computation}
Tầng hầm thể tích $\qty{50}{m^3}$ có độ phóng xạ radon 222 là $\qty{300}{Bq/m^3}$. Tìm số nguyên tử radon trong không khí của tầng hầm và khối lượng của chúng. Dùng $t_{1/2} = \qty{3.8215}{d}$ và khối lượng mol $\qty{222.02}{g/mol}$.
:::

::: exercise exr:dcy-radium-alpha (Hạt alpha của radi) {level=1 kind=computation}
Tìm năng lượng toả ra Q của phân rã alpha của radi 226 và năng lượng của hạt alpha phát ra. Độ dư khối của radi 226 là $\qty{23667.6}{keV}$, của radon 222 là $\qty{16372.0}{keV}$ và của heli 4 là $\qty{2424.9}{keV}$ [@wang2021], còn khối lượng nguyên tử của radon 222 và heli 4 là $\qty{222.0176}{u}$ và $\qty{4.0026}{u}$.
:::

::: exercise exr:dcy-c14-q (Điểm cuối của cacbon 14) {level=1 kind=computation}
Độ dư khối của cacbon 14 và nitơ 14 là $\qty{3019.89}{keV}$ và $\qty{2863.42}{keV}$ [@wang2021]. Tìm điểm cuối của phổ beta của cacbon 14.
:::

::: exercise exr:dcy-potassium-branches (Hai con đường của kali 40) {level=2 kind=computation}
Kali 40 phân rã theo hai cách: phân rã beta trừ thành canxi 40, và bắt electron hoặc phát pozitron để thành argon 40. Độ dư khối của kali 40 là $\qty{-33535.5}{keV}$, của canxi 40 là $\qty{-34846.4}{keV}$ và của argon 40 là $\qty{-35039.9}{keV}$ [@wang2021].

1. Tìm năng lượng toả ra Q của mỗi nhánh từ các khối lượng nguyên tử.
2. Phân rã pozitron tạo ra một pozitron và để lại nguyên tử con với một electron thừa. Chứng tỏ rằng phân rã này chỉ xảy ra được nếu hiệu các khối lượng nguyên tử lớn hơn $2m_ec^2 = \qty{1022.0}{keV}$. Kali 40 có phát được pozitron không, và nếu có thì động năng lớn nhất của pozitron là bao nhiêu?
:::

## Định tuổi và liều bức xạ

::: exercise exr:dcy-charcoal (Than củi trong bếp lửa) {level=1 kind=computation}
Than củi của một bếp lửa cổ cho $\qty{0.085}{Bq}$ trên mỗi gam cacbon, còn cacbon sống cho $\qty{0.226}{Bq}$ trên mỗi gam. Tìm tuổi của than với chu kì bán rã 5700 năm. Sau đó tìm tuổi cacbon phóng xạ quy ước của nó, tức tuổi tính với chu kì bán rã Libby 5568 năm.
:::

::: exercise exr:dcy-young-lava (Dung nham trẻ) {level=1 kind=computation}
Một mẫu dung nham chứa $1{,}0 \times 10^{-5}$ nguyên tử argon 40 sinh ra do phân rã cho mỗi nguyên tử kali 40. Tìm tuổi của nó với các hằng số phóng xạ của @sec:dcy-dating.
:::

::: exercise exr:dcy-kar-short (Khoảng thời gian ngắn trên đồng hồ kali) {level=2 kind=derivation}
Chứng tỏ rằng @eq:dcy-kar-age trở thành $t \approx N_{\mathrm{Ar}}/(\lambda_{\mathrm{e}} N_{\mathrm{K}})$ khi $\lambda t \ll 1$, và giải thích dạng rút gọn này bằng lời. Sai số của nó lớn bao nhiêu đối với mẫu bazan của @ex:dcy-imnaha?
:::

::: exercise exr:dcy-patterson-slope (Đường thẳng của chính Patterson) {level=2 kind=computation}
Phép khớp của chính Patterson cho hệ số góc 0,5927. Dùng các hằng số phóng xạ của ông, tìm tuổi mà @eq:dcy-isochron cho với hệ số góc này. Một bảng giá trị thử hoặc một chương trình ngắn sẽ giúp ích.
:::

::: exercise exr:dcy-background-energy (Năng lượng của phông nền) {level=1 kind=computation}
Một người nặng $\qty{70}{kg}$ nhận $\qty{2.4}{mSv}$ trong một năm. Giả sử toàn bộ liều này đến từ tia gamma phân bố đều khắp cơ thể. Cơ thể hấp thụ bao nhiêu năng lượng trong năm đó?
:::

::: exercise exr:dcy-alpha-weight (Liều alpha) {level=1 kind=computation}
Hạt alpha từ các hạt nhân con của radon để lại liều hấp thụ $\qty{1}{mGy}$ trong mô của đường hô hấp. Tìm liều tương đương. Liều hấp thụ của tia gamma phải bằng bao nhiêu để cho cùng liều tương đương?
:::

::: exercise exr:dcy-c14-inventory (Toàn bộ cacbon 14 trên Trái Đất) {level=3 kind=estimation}
Ước lượng khối lượng của toàn bộ cacbon 14 trên Trái Đất từ tốc độ tạo thành ở @sec:dcy-dating.
:::

## Thí nghiệm và các quan niệm sai

::: exercise exr:dcy-lab-time (Phông chính xác tới một phần trăm) {level=1 kind=computation}
Phông trong thí nghiệm cho $\qty{0.384}{s^{-1}}$. Phải đếm trong bao lâu để biết tốc độ đếm này chính xác tới 1 phần trăm?
:::

::: exercise exr:dcy-lab-dead-time (Ống đếm có thời gian chết) {level=2 kind=derivation}
Sau mỗi xung được đếm, ống chết trong thời gian $\tau_\mathrm{d}$, và các xung đến trong thời gian đó bị mất mà không kéo dài nó thêm. Chứng tỏ rằng tốc độ thật $R$ cho tốc độ đếm được $R_\mathrm{c} = R/(1 + R\tau_\mathrm{d})$. Một ống có $\tau_\mathrm{d} = \qty{0.2}{ms}$ đặt gần một nguồn mạnh đếm được $\qty{500}{s^{-1}}$. Tìm tốc độ thật.
:::

::: exercise exr:dcy-lab-lite-salt (Muối nhạt) {level=1 kind=computation}
Một loại "muối nhạt" chứa 66 phần trăm khối lượng là kali clorua. Tìm độ phóng xạ của $\qty{200}{g}$ muối này. Với hiệu suất của bản ghi mẫu, bạn dự đoán tốc độ đếm tăng thêm bao nhiêu khi dùng cùng chiếc đĩa?
:::

::: exercise exr:dcy-lab-1910-ratio (Tỉ số của năm 1910) {level=2 kind=computation}
Hàng `sum` của bộ dữ liệu `rutherford1910-counts` cho số khoảng có mỗi số đếm $k$ năm 1910 (@sec:dcy-poisson). Tìm trung bình, phương sai và tỉ số của chúng cho 2608 khoảng, rồi so sánh tỉ số với độ tản mạn $\sqrt{2/(m - 1)}$ của nó.
:::

::: exercise exr:dcy-old-radon (Một hạt nhân radon đã già) {level=1 kind=computation}
Chu kì bán rã của radon 222 là $\qty{3.8215}{d}$. Tìm xác suất để một hạt nhân radon phân rã trong một ngày tới. Tìm lại xác suất này cho một hạt nhân đã sống được 10 ngày.
:::

::: exercise exr:dcy-two-grams (Radi so với urani) {level=1 kind=computation}
Tìm độ phóng xạ của một gam urani 238, với chu kì bán rã $\qty{4.468e9}{yr}$ và khối lượng mol $\qty{238.051}{g/mol}$. Nó nhỏ hơn độ phóng xạ của một gam radi 226 bao nhiêu lần?
:::
