---
title: "Thực hành: độ dịch Doppler của các vệ tinh dẫn đường đo bằng điện thoại"
source: content/R1-special-relativity/10-light-and-doppler/06-dop-gnss-lab.md
source_hash: "70508d42"
translator: agent
reviewed_by: ""
---

Các vệ tinh GPS phát tín hiệu vô tuyến ở những tần số cố định, và tín hiệu mà mọi điện thoại đều thu có tần số \qty{1575.42}{MHz}. Mỗi vệ tinh chuyển động với tốc độ \qty{3874}{m/s} (@ex:twn-gps trong @sec:twn-clocks-flown), và chuyển động của nó làm tần số tới chỗ bạn dịch đi vài kilôhéc. Con chip trong điện thoại đo độ dịch này cho từng vệ tinh nhìn thấy được, vì nó phải dò theo từng tín hiệu. Android cho phép một ứng dụng ghi lại các số đo đó. Trong bài thực hành này, bạn ghi chúng trong một giờ và đọc ra chuyển động của các vệ tinh từ đó.

::: lab lab:dop-gnss (Độ dịch Doppler của các vệ tinh dẫn đường) {kind=home kit=phone}
*Dụng cụ.* Một điện thoại Android ghi được các số đo thô của bộ thu vệ tinh, với ứng dụng miễn phí GnssLogger của Google. Không phải điện thoại Android nào cũng cho các số đo thô, và ứng dụng sẽ cho bạn biết máy của bạn có cho hay không. iPhone hoàn toàn không cho các ứng dụng lấy các số đo này [@vitale2027]. Nếu không có điện thoại như thế, hãy dùng bản ghi mô phỏng của @fig:dop-gnss, bộ dữ liệu `gnss-phone-log`, cho các bước 3 đến 6. Một công viên hoặc một khoảng sân nhìn được rộng ra bầu trời. Một máy tính có Python hoặc một bảng tính.

*Các bước.*

1. Ra công viên hoặc ra sân. Đặt điện thoại nằm phẳng, mặt hướng lên, trên một băng ghế hoặc một bức tường thấp có bầu trời thoáng phía trên, và để yên nó ở đó.
2. Trong GnssLogger, bật chế độ ghi số đo thô và bắt đầu một bản ghi. Ghi trong 30 đến 60 phút.
3. Chép tệp ghi sang máy tính. Giữ lại các dòng bắt đầu bằng "Raw". Mỗi dòng cho thời điểm, số hiệu của vệ tinh (Svid), hệ thống của nó (ConstellationType, bằng 1 với GPS), tần số (CarrierFrequencyHz), tốc độ thay đổi khoảng cách tới nó (PseudorangeRateMetersPerSecond) và cường độ tín hiệu (Cn0DbHz).
4. Giữ lại các dòng của GPS có tần số gần \qty{1575.42}{MHz}. Tốc độ $\dot r$ dương khi vệ tinh đi ra xa. Đổi nó thành độ dịch Doppler bằng $f_\mathrm{D} = -\dot r f/c$, nên \qty{1}{m/s} ứng với \qty{5.25}{Hz}.
5. Bỏ đi sai số của chính đồng hồ trong điện thoại. Cột DriftNanosPerSecond cho tốc độ trôi của đồng hồ, tính bằng nano giây trên giây; lấy mỗi tốc độ ở cùng thời điểm trừ đi $0{,}2998$ lần giá trị đó, tính bằng mét trên giây. Nếu cột này trống, hãy dùng hiệu các tốc độ của hai vệ tinh ở từng thời điểm.
6. Vẽ tốc độ đã hiệu chỉnh của từng vệ tinh theo thời gian. Ghi lại độ lớn lớn nhất của một tốc độ, và các thời điểm một tốc độ đi qua số không.

::: safety
Hãy làm bài thực hành trong công viên hoặc trong sân, không bao giờ làm trên đường hay ở mép đường: người đang nhìn vào điện thoại thì không thấy xe cộ. Ở gần điện thoại trong lúc nó ghi, và tránh nắng nếu trời nóng.
:::
:::

## Điện thoại đo được gì

Điện thoại dò theo từng tín hiệu và đo tần số của nó so với đồng hồ của chính điện thoại. Ứng dụng cho kết quả dưới dạng tốc độ thay đổi khoảng cách, $\dot r = -c f_\mathrm{D}/f$, theo @eq:dop-series ở bậc nhất với $\beta = -\dot r/c$. Các tốc độ này chưa được hiệu chỉnh: một sai số về tần số của đồng hồ điện thoại cộng thêm cùng một lượng vào tất cả các tốc độ. Một sai số một phần triệu ở đồng hồ đó cộng thêm \qty{300}{m/s} vào mỗi tốc độ. Đó là lí do bước 5 bỏ nó đi.

Một vệ tinh chuyển động với tốc độ \qty{3874}{m/s}, nhưng chỉ phần vận tốc dọc theo đường nhìn của bạn mới làm tín hiệu dịch đi. Khi nó đi qua ngay trên đầu, nó chuyển động ngang qua đường nhìn, và tốc độ đi qua số không. Gần chân trời, một phần lớn hơn của chuyển động nằm dọc theo đường nhìn.

::: example ex:dop-gps-shift (Độ dịch Doppler của một tín hiệu GPS)
*Bài toán.* Một vệ tinh GPS mọc ở chân trời trên một quỹ đạo đi qua ngay trên đầu. Coi Trái Đất không quay. Bán kính quỹ đạo là $a = \qty{26562}{km}$, và bán kính Trái Đất là $R = \qty{6371}{km}$. (a) Tìm tốc độ thay đổi khoảng cách, và độ dịch Doppler của tín hiệu ở \qty{1575.42}{MHz}. (b) Tìm độ dịch ngang bậc hai, bằng $\beta^2/2$ tần số, với $\beta = v/c$ là tốc độ của vệ tinh.

*Lời giải.* (a) Vận tốc của vệ tinh vuông góc với bán kính $CS$ của nó, với $C$ là tâm Trái Đất. Ở chân trời, đường nhìn $OS$ của bạn vuông góc với bán kính $CO$ của bạn. Vậy góc giữa vận tốc và đường nhìn bằng góc $\varphi$ giữa hai bán kính, và $\cos\varphi = R/a$. Tốc độ thay đổi khoảng cách là

$$
|\dot r| = v\cos\varphi = \frac{vR}{a} = \frac{3874 \times 6371}{26\,562} = \qty{929}{m/s} .
$$

Vệ tinh đang mọc tiến lại gần, nên độ dịch của nó dương:

$$
f_\mathrm{D} = \frac{|\dot r|}{c}\,f = \frac{929.2}{2.998 \times 10^8} \times \qty{1575.42e6}{Hz} = \qty{4883}{Hz} .
$$

(b) Với $v^2/2c^2 = 8{,}35 \times 10^{-11}$ từ @ex:twn-gps, độ dịch ngang là $8{,}35 \times 10^{-11} \times \qty{1575.42e6}{Hz} = \qty{0.13}{Hz}$.

*Kiểm tra.* Khoảng cách $\rho$ tới vệ tinh thỏa mãn $\rho^2 = a^2 + R^2 - 2aR\cos\varphi$, và $\varphi$ thay đổi với tốc độ $v/a$. Đạo hàm là $\dot\rho = vR\sin\varphi/\rho$. Ở chân trời $\rho = a\sin\varphi$, và ta lại được $vR/a$. Độ dịch bậc nhất gấp $37\,000$ lần độ dịch bậc hai.
:::

Trái Đất cũng quay, và nó mang bạn về phía đông với tốc độ tới \qty{465}{m/s}, cùng chiều các vệ tinh đi vòng quanh. Một phép tính cho mọi quỹ đạo GPS, với các mặt phẳng quỹ đạo nghiêng $55°$, cho tốc độ lớn nhất từ 670 đến \qty{760}{m/s}, đi từ xích đạo tới vĩ độ $60°$. Vậy các tốc độ trong bản ghi của bạn sẽ ở dưới khoảng \qty{800}{m/s}, và các độ dịch ở dưới khoảng \qty{4}{kHz}.

@fig:dop-gnss cho thấy các số đọc mô phỏng của một bản ghi dài một giờ.

::: figure fig:dop-gnss {fig=r1-10-gnss width=1}
Số đọc mô phỏng, không phải số đo. Các tốc độ thay đổi khoảng cách đã hiệu chỉnh tới bốn vệ tinh GPS, tính bằng mét trên giây, theo thời gian tính bằng phút, cứ \qty{30}{s} một chấm, cho một điện thoại ở vĩ độ $45°$. Trục bên phải cho độ dịch Doppler tính bằng kilôhéc. Một vệ tinh đang mọc bắt đầu với tốc độ âm lớn rồi tăng dần về số không; một vệ tinh đang lặn đi ra xa ngày càng nhanh. Các đường chấm ở $\pm\qty{929}{m/s}$ đánh dấu giới hạn của @ex:dop-gps-shift cho một Trái Đất không quay.
:::

## Bài thực hành thấy được gì và không thấy được gì

Bài thực hành đo độ dịch bậc nhất, ứng với phần chuyển động dọc theo đường nhìn. Độ dịch bậc hai, \qty{0.13}{Hz}, ứng với tốc độ \qty{0.025}{m/s}. Giá trị đó thường nhỏ hơn độ bất định mà điện thoại cho với mỗi tốc độ, trong cột PseudorangeRateUncertaintyMetersPerSecond. Nó cũng đã được bỏ đi ngay tại nguồn. Đồng hồ của các vệ tinh chạy ở một tần số được đặt thấp hơn trước khi phóng, để giãn thời gian và hấp dẫn của Trái Đất cùng nhau giữ cho tín hiệu đúng giờ (@ex:twn-gps).

::: check chk:dop-gnss-lab
1. Một tốc độ trong bản ghi của bạn là $-\qty{500}{m/s}$. Vệ tinh đang tiến lại gần hay đi ra xa, và độ dịch Doppler của nó ở \qty{1575.42}{MHz} là bao nhiêu?
2. Vì sao phải bỏ đi độ trôi của đồng hồ điện thoại trước khi so sánh tốc độ lớn nhất với \qty{929}{m/s}?
3. Vì sao một vệ tinh ở ngay trên đầu không cho độ dịch bậc nhất?
:::
