---
title: Thí nghiệm
source: content/M1-mechanics/08-rotation/08-rotation-labs.md
source_hash: "e29b6d9d"
translator: agent:m1ch08
reviewed_by: ""
---

Chương này có hai bài thí nghiệm. Trong bài thứ nhất, bạn chạy lại cuộc đua ở đầu chương trên một tấm ván ở nhà, và kiểm tra @eq:rolling-acceleration bằng một chiếc điện thoại. Trong bài thứ hai, bạn tìm xem sao xung Con Cua, một sao neutron đang quay, mất động năng quay nhanh đến đâu, từ bản ghi hơn bốn mươi năm đo thời gian bằng sóng vô tuyến.

::: lab lab:rolling-race (Một cuộc đua lăn) {kind=home kit=phone}
*Mục tiêu.* Đo thời gian lăn của bốn vật tròn xuống cùng một tấm ván, và so sánh với dự đoán $t = \sqrt{2L(1 + I_\mathrm{cm}/MR^2)/(g\sin\theta)}$ đến 3 phần trăm.

*Dụng cụ.* Một tấm ván thẳng và nhẵn dài khoảng $\qty{1}{m}$, chẳng hạn một tấm kệ. Vài quyển sách để kê một đầu ván. Một lon súp đầy, một vỏ lon nước ngọt rỗng còn nắp, một quả cầu đặc và một vành. Quả cầu có thể là một quả bi da, một quả bóng cao su đặc hay một viên bi lớn. Vành có thể là một cuộn băng dính có thành mỏng. Một thước dây. Một điện thoại quay được 240 khung hình mỗi giây. Một hộp giày có lót khăn, để hứng các vật.

*Cách bố trí.* @fig:race-lab-setup cho thấy cách bố trí.

1. Đặt tấm ván trên bàn hoặc trên sàn, và kê một đầu lên chồng sách. Đo chiều dài $L$ dọc theo tấm ván từ vạch xuất phát đến vạch đích, và độ cao $h$ của vạch xuất phát so với vạch đích. Khi đó $\sin\theta = h/L$. Hãy chọn $h/L$ khoảng 0,17, tức là $\qty{10}{°}$.
2. Đặt một cây thước ngang qua tấm ván ở vạch xuất phát, để giữ vật trước khi xuất phát.
3. Đặt hộp hứng ở cuối tấm ván, với chiếc khăn bên trong.
4. Đặt điện thoại trên một giá đỡ ở bên cạnh tấm ván, sao cho nó thấy cả vạch xuất phát và vạch đích trong một khung hình.

::: figure fig:race-lab-setup {fig=m1-08-race-lab-setup width=1}
Cách bố trí cuộc đua lăn. Một tấm ván dài $L$ được kê trên sách ở độ cao $h$. Một cây thước giữ vật ở vạch xuất phát, và một hộp có lót khăn hứng vật ở cuối ván. Một điện thoại đặt bên cạnh quay toàn bộ tấm ván.
:::

*Phương pháp.*

1. Bắt đầu quay video. Đặt một vật áp vào cây thước, rồi nhấc thước lên thật nhanh, thẳng lên trên, để thước không đẩy vật.
2. Để vật lăn vào hộp hứng. Dừng quay video.
3. Chạy năm lần với mỗi vật. Chạy các vật theo một thứ tự ngẫu nhiên, để một thay đổi chậm của tấm ván không có lợi cho một vật nào.
4. Cho hai vật đua cạnh nhau một lần, để nhìn bằng mắt.

*Phân tích.*

1. Trong video, tìm khung hình mà vật bắt đầu chuyển động, và khung hình mà mép trước của nó qua vạch đích. Thời gian là số khung hình giữa hai khung đó chia cho 240. Mỗi thời gian có sai số khoảng hai khung hình, tức là $\qty{0.008}{s}$.
2. Với mỗi vật, tính giá trị trung bình của năm thời gian và độ lệch chuẩn $s$ của chúng. Độ bất định của giá trị trung bình là $s/\sqrt5$.
3. Tính dự đoán của @eq:rolling-acceleration với $I_\mathrm{cm}/MR^2 = 0{,}4$ cho quả cầu và 1 cho vành. Với các lon, dùng các giá trị của @sec:rolling: 0,10 cho lon đầy và 0,87 cho lon rỗng.
4. Tìm độ bất định của dự đoán. Một sai số $\qty{1}{mm}$ của $h$ làm $\sin\theta$ thay đổi 0,6 phần trăm và $t$ thay đổi 0,3 phần trăm.
5. Từ thời gian trung bình của mỗi vật, tính $I_\mathrm{cm}/MR^2 = g\sin\theta\,t^2/(2L) - 1$.

*Một bản ghi mẫu.* Bảng dưới đây cho một bản ghi với $L = \qty{1.000}{m}$ và $h = \qty{0.174}{m}$, nên $\theta = \qty{10.0}{°}$. Bản ghi được tính từ một mô hình của các lần chạy như vậy, với một lực cản lăn nhỏ và một độ tản mát ngẫu nhiên của các thời gian. Nó không phải là một phép đo. Thời gian tính bằng giây, và mỗi độ bất định là một độ bất định chuẩn.

| Vật | Các lần chạy (s) | Trung bình (s) | Dự đoán (s) | Chênh lệch |
| --- | --- | --- | --- | --- |
| lon đầy | 1,15; 1,19; 1,16; 1,16; 1,16 | $1{,}164 \pm 0{,}007$ | $1{,}134 \pm 0{,}003$ | \qty{2.6}{%} |
| quả cầu đặc | 1,30; 1,31; 1,30; 1,29; 1,28 | $1{,}296 \pm 0{,}005$ | $1{,}281 \pm 0{,}004$ | \qty{1.2}{%} |
| lon rỗng | 1,48; 1,50; 1,51; 1,53; 1,51 | $1{,}506 \pm 0{,}008$ | $1{,}481 \pm 0{,}005$ | \qty{1.7}{%} |
| vành | 1,56; 1,56; 1,55; 1,52; 1,57 | $1{,}552 \pm 0{,}009$ | $1{,}531 \pm 0{,}005$ | \qty{1.4}{%} |

@fig:race-lab-times vẽ bảng này. Thứ tự đúng như lí thuyết: lon đầy, quả cầu, lon rỗng và vành. Mỗi thời gian trung bình nằm trong khoảng 3 phần trăm quanh dự đoán của nó. Nhưng cả bốn đều dài hơn dự đoán, từ 1 đến 3 phần trăm, nhiều hơn độ bất định của chúng. Một sai số ngẫu nhiên sẽ làm một số thời gian dài hơn và một số ngắn hơn. Trong bản ghi mẫu, nguyên nhân là lực cản lăn của mô hình. Trong bản ghi của bạn, một kiểu sai lệch như vậy chỉ ra một sai số hệ thống làm chậm mọi vật, như lực cản lăn của @sec:rolling, lực cản của không khí, hay một cây thước cần một chút thời gian để nhấc lên.

::: figure fig:race-lab-times {fig=m1-08-race-lab-times width=1}
Thời gian trung bình của bản ghi mẫu mô phỏng (các chấm, với vạch sai số bằng một độ bất định chuẩn) và dự đoán của @eq:rolling-acceleration (các ô vuông rỗng) cho bốn vật, theo tỉ số $I_\mathrm{cm}/MR^2$ của mỗi vật. Đường cong là dự đoán cho mọi tỉ số. Đường nét đứt là thời gian của một lon súp đông đá, lon này quay như một hình trụ đặc.
:::

Lon đầy là vật thú vị nhất. Thời gian của nó, $\qty{1.16}{s}$, gần với dự đoán cho một lon mà súp bên trong không quay, $\qty{1.13}{s}$, và khác xa thời gian của một lon mà súp quay cùng nó như một vật rắn, $\qty{1.33}{s}$. Mô hình của bản ghi để súp đứng yên, nên bản ghi chỉ cho thấy điều cần tìm: nếu lon đầy của bạn cho một thời gian như vậy, thì phần lớn súp không quay. Lon đầy cũng là vật có chênh lệch lớn nhất, 2,6 phần trăm. Phần súp gần thành lon có thể quay một chút: thành lon kéo theo một lớp súp mỏng. Một loại súp đặc, bị kéo theo nhiều hơn, làm hộp chậm hơn.

*Bản ghi của bạn.* Lập bảng cho các vật của chính bạn. Thứ tự có như vậy không? Các chênh lệch có cùng dấu không? Hãy thử một lon súp đặc, một lon súp loãng và một lon nước. Hãy thử một quả cầu có khối lượng khác nhưng cùng kích thước.

::: safety
Đặt hộp hứng vào chỗ trước mỗi lần chạy, để một lon không rơi khỏi bàn xuống chân ai. Một lon đầy thì nặng. Giữ tấm ván chắc chắn trên chồng sách, và để các quả cầu nhỏ và viên bi xa tầm tay trẻ nhỏ.
:::
:::

::: lab lab:crab-pulsar (Sự quay chậm dần của sao xung Con Cua) {kind=data data=crab-pulsar-ephemeris}
*Mục tiêu.* Tìm tốc độ mà sao xung Con Cua mất động năng quay, và so sánh nó với công suất ánh sáng của tinh vân Con Cua.

*Bối cảnh.* Năm 1054, các nhà thiên văn Trung Quốc thấy một ngôi sao mới trong chòm sao Kim Ngưu. Đó là một siêu tân tinh, và tàn tích của nó là tinh vân Con Cua. Ở tâm tinh vân có một sao neutron có khối lượng khoảng 1,4 lần khối lượng Mặt Trời, với bán kính khoảng $\qty{10}{km}$. Nó quay khoảng 30 vòng mỗi giây, và mỗi vòng gửi một xung sóng vô tuyến đến Trái Đất. Một sao neutron có bán kính và khối lượng này, nếu là một quả cầu đồng chất, có $I = \tfrac25MR^2 = \qty{1.1e38}{kg m^2}$. Một sao neutron thật đặc hơn ở tâm, và ta lấy $I = \qty{1e38}{kg m^2}$. Giá trị này bất định trong khoảng một thừa số 2.

*Số liệu.* Từ năm 1982, Đài thiên văn Jodrell Bank của Đại học Manchester đã đo thời gian các xung của sao Con Cua mỗi tháng và công bố một bảng lịch thiên văn, tức là một bảng về sự quay [@lyne1993]. Mỗi mục cho tần số quay $f$ ở một ngày, tốc độ thay đổi $\dot f$ của nó, và các độ bất định của chúng. Bộ số liệu `crab-pulsar-ephemeris` (trong `data/M1/crab-pulsar-ephemeris/`) chứa 560 mục từ ngày 15 tháng 2 năm 1982 đến ngày 15 tháng 10 năm 2026, đọc từ bản sao của bảng tại HEASARC của NASA. Độ bất định của $f$ nhỏ hơn $\qty{1e-8}{Hz}$, và độ bất định của $\dot f$ nhỏ hơn 0,03 phần trăm giá trị của nó. Ba mục là:

| Ngày | $f$ (Hz) | $\dot f$ ($10^{-10}\ \mathrm{Hz/s}$) | $T = 1/f$ (ms) |
| --- | --- | --- | --- |
| 1982-02-15 | 30,0592241 | $-3{,}8101$ | 33,26766 |
| 2004-01-15 | 29,7984918 | $-3{,}7336$ | 33,55875 |
| 2026-10-15 | 29,5331323 | $-3{,}6576$ | 33,86028 |

*Phân tích.*

1. Vẽ đồ thị chu kì $T = 1/f$ theo ngày. Tìm tốc độ thay đổi trung bình của nó từ mục đầu tiên và mục cuối cùng.
2. Động năng quay là $K = \tfrac12I\omega^2 = 2\pi^2If^2$. Chứng tỏ rằng nó thay đổi với tốc độ $\mathrm{d}K/\mathrm{d}t = 4\pi^2If\dot f$.
3. Tính $K$ và công suất $-\mathrm{d}K/\mathrm{d}t$ cho mục cuối cùng.
4. So sánh công suất đó với ánh sáng của tinh vân Con Cua, khoảng $\qty{1.3e31}{W}$ [@hester2008], và với ánh sáng của Mặt Trời, $\qty{3.8e26}{W}$.
5. Với tốc độ hiện nay, sao xung sẽ mất toàn bộ năng lượng của nó trong bao lâu? So sánh với tuổi của nó.

*Kết quả.* Chu kì tăng từ $\qty{33.2677}{ms}$ lên $\qty{33.8603}{ms}$ trong 44,7 năm, tức là tăng $\qty{1.33e-5}{s}$, hay 13,3 micrô giây, mỗi năm. Tốc độ trung bình là $\dot T = \qty{4.21e-13}{}$, một số thuần tuý: mỗi giây, chu kì tăng thêm $\qty{4.21e-13}{s}$. @fig:crab-spin-down cho thấy bản ghi. Tốc độ $\dot f$ không hoàn toàn không đổi: độ lớn của nó giảm chậm, 4 phần trăm trong 44 năm.

::: figure fig:crab-spin-down {fig=m1-08-crab-spin-down width=1}
Sao xung Con Cua từ năm 1982 đến năm 2026, theo bảng lịch thiên văn hằng tháng của Jodrell Bank. (a) Chu kì $T = 1/f$ tăng từ \qty{33.27}{ms} lên \qty{33.86}{ms}, gần như theo một đường thẳng. (b) Độ lớn của tốc độ $\dot f$ giảm chậm, với những bậc nhỏ ở các lần đột biến năm 1989, 2004 và 2017. Các vạch sai số nhỏ hơn các chấm.
:::

Với mục cuối cùng, $f = \qty{29.533}{Hz}$ và $\dot f = \qty{-3.6576e-10}{Hz/s}$. Năng lượng của chuyển động quay là
$$ K = 2\pi^2If^2 = 2\pi^2 \times \qty{1e38}{kg m^2} \times (\qty{29.533}{Hz})^2 = \qty{1.72e42}{J} , $$
và công suất là
$$ -\frac{\mathrm{d}K}{\mathrm{d}t} = -4\pi^2If\dot f = 4\pi^2 \times \qty{1e38}{kg m^2} \times \qty{29.533}{Hz} \times \qty{3.6576e-10}{Hz/s} = \qty{4.3e31}{W} . $$
Con số này khoảng $10^5$ lần ánh sáng của Mặt Trời. Ánh sáng của cả tinh vân, từ sóng vô tuyến đến tia gamma, khoảng $\qty{1.3e31}{W}$, bằng 30 phần trăm năng lượng mà sao xung mất. @fig:crab-power so sánh ba công suất này. Phần năng lượng còn lại đi vào chuyển động của khí trong tinh vân và vào các hạt nhanh. Sao xung là nhà máy điện của tinh vân: không có nó, tinh vân đã mờ đi từ lâu. Với tốc độ hiện nay, sao xung sẽ mất toàn bộ năng lượng của nó trong $K/(-\mathrm{d}K/\mathrm{d}t) = f/(2|\dot f|) = 1280$ năm. Tuổi thật là 972 năm. Hai con số gần nhau, điều này cho ta biết sao xung quay nhanh hơn khi mới sinh ra, nhưng không nhanh hơn nhiều lần.

::: figure fig:crab-power {fig=m1-08-crab-power width=1}
Ba công suất trên một thang các luỹ thừa của mười: ánh sáng của Mặt Trời, ánh sáng của tinh vân Con Cua và phần động năng quay mà sao xung Con Cua mất, với $I = \qty{1e38}{kg m^2}$.
:::

*Điều còn ngờ.* Mômen quán tính là độ bất định lớn nhất. Nó phụ thuộc vào khối lượng và bán kính của sao neutron và vào vật chất bên trong sao. Vì vậy công suất chỉ được biết trong khoảng một thừa số 2. Công suất của tinh vân cũng bất định, vì nó phụ thuộc vào khoảng cách đến tinh vân, khoảng 2000 parsec. Đôi khi tần số nhảy lên một chút. Những bước nhảy này là các đột biến, những thay đổi nhỏ và đột ngột của tốc độ quay của sao. Ba đột biến lớn nhất trong bản ghi xảy ra vào năm 1989, 2004 và 2017, với các bước nhảy từ $\qty{3e-6}{Hz}$ đến $\qty{1.5e-5}{Hz}$, và còn có những đột biến nhỏ hơn. Chúng làm $f$ thay đổi ít hơn một phần triệu, nên không làm thay đổi các kết quả trên. Tỉ số của hai con số ở bước 5 phụ thuộc vào cách mômen lực hãm thay đổi theo $f$, điều mà bài thí nghiệm này không đo.
:::
