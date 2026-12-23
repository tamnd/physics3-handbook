---
title: "Các bài toán cột mốc"
source: content/S14-motion-and-newtons-laws/13-laws-at-work/06-nla-milestone.md
source_hash: "8f5e2524"
translator: agent
reviewed_by: ""
---

Cột mốc của tập này đòi hỏi hai việc. Thứ nhất, giải một bài toán chuyển động dưới các lực không đổi. Thứ hai, kiểm tra đáp số bằng một phép đo có nêu độ bất định. Mục này giải trọn ba bài toán như vậy, theo phương pháp ở @sec:nla-method. Mỗi bài toán đưa ra dự đoán trước, khi bạn chưa nhìn vào phép đo. Sau đó nó so sánh hai giá trị. Hai giá trị khớp nhau khi chúng chênh nhau ít hơn tổng các độ bất định, như ở @sec:nla-atwood-lab. Ba phép đo lấy từ các bài thực hành của Chương 10, 13 và 9, với số đọc mô phỏng.

## Khối vật trên mặt dốc có ma sát

Ở @lab:frc-tilt-board, một quyển sách trượt trên tấm ván gỗ, và các lần trượt cho $\mu_s = 0{,}35 \pm 0{,}02$ giữa bìa sách và gỗ. Điều gì xảy ra với hai quyển sách chồng lên nhau? Định luật 2 trả lời được trước khi làm thêm lần trượt nào.

::: example ex:nla-ms-slope (Hai quyển sách trên tấm ván nghiêng)
Chồng hai quyển sách cùng loại với quyển ở @lab:frc-tilt-board, và coi mỗi quyển có khối lượng \qty{1.0}{kg}. Chúng nằm trên tấm ván gỗ dài \qty{1.000}{m}, và bạn nâng từ từ một đầu ván. Tìm độ nghiêng $h/d$ làm chồng sách bắt đầu trượt và độ cao $h$ của đầu được nâng. Tìm cả các lực tác dụng lên chồng sách ngay trước lúc trượt.

Dữ kiện: $m = \qty{2.0}{kg}$, $L = \qty{1.000}{m}$, $\mu_s = 0{,}35 \pm 0{,}02$ đo với một quyển sách, $g = \const{g}$.

Ước lượng: lực ma sát và thành phần của trọng lượng dọc theo tấm ván đều tăng theo khối lượng. Vì vậy quyển sách thứ hai lẽ ra không làm thay đổi độ nghiêng. Độ nghiêng 0,35 vào khoảng một phần ba, nên đầu được nâng cao khoảng một phần ba mét.

*Vật và các lực.* Hai quyển sách chuyển động cùng nhau, nên coi chúng là một vật. Ba lực tác dụng lên vật này, như @fig:nla-ms-slope (a) vẽ. Đó là trọng lượng $mg$ hướng xuống, phản lực pháp tuyến $F_N$ của tấm ván và lực ma sát nghỉ $F_{f,s}$ hướng lên dốc. Chọn một trục dọc theo tấm ván và một trục vuông góc với nó.

*Định luật 2.* Ngay trước lúc trượt, chồng sách đứng yên, nên các lực theo mỗi trục cân bằng nhau (@sec:frc-slope-parts):
$$ F_N = m g \,\frac{d}{L} , \qquad F_{f,s} = m g \,\frac{h}{L} . $$ {#eq:nla-ms-board}

*Điều kiện.* Lúc bắt đầu trượt, lực ma sát đạt giá trị lớn nhất, $\mu_s F_N$ (@eq:frc-static). Thay giá trị này vào phần thứ hai của @eq:nla-ms-board: $\mu_s m g d / L = m g h / L$. Khối lượng và $g$ bị triệt tiêu, và $h/d = \mu_s$, như @eq:frc-slip nói với một quyển sách. Vậy chồng sách bắt đầu trượt ở $h/d = 0{,}35 \pm 0{,}02$.

*Kết quả.* Với $h = \mu_s d$ và $h^2 + d^2 = L^2$,
$$ d = \frac{L}{\sqrt{1 + \mu_s^2}} = \frac{\qty{1.000}{m}}{\sqrt{1.1225}} = \qty{0.9439}{m} , \qquad h = \mu_s d = \qty{0.3304}{m} \approx \qty{0.33}{m} . $$
Với $\mu_s = 0{,}33$ và 0,37, đầu được nâng có độ cao từ \qty{0.313}{m} đến \qty{0.347}{m}. Trọng lượng là $mg = \qty{19.62}{N}$, nên lúc bắt đầu trượt $F_N = \qty{18.52}{N}$ và $F_{f,s} = \qty{6.48}{N}$, hướng lên dọc tấm ván.

Đơn vị: $h/d$ là mét chia cho mét nên không có đơn vị, đúng như hệ số ma sát phải thế. Trong @eq:nla-ms-board, lực nhân với một tỉ số vẫn là lực.

Kiểm tra: $\mu_s F_N = 0{,}35 \times \qty{18.52}{N} = \qty{6.48}{N}$, đúng bằng lực ma sát lúc bắt đầu trượt. Trên tấm ván nhẵn, $\mu_s \to 0$, kết quả cho $h \to 0$: sách trượt ở độ nghiêng nhỏ nhất, như trên mặt băng. Với bìa sách bám rất chặt, $\mu_s$ lớn, $d \to 0$ và $h \to L$: tấm ván phải dựng gần thẳng đứng. Chồng mười quyển sách bắt đầu trượt ở cùng độ nghiêng với một quyển.

*Phép đo.* Bài thực hành cũng cho hai quyển sách trượt trên gỗ năm lần (số đọc mô phỏng). Trung bình của chúng là $h/d = 0{,}350$, và kết quả là $0{,}35 \pm 0{,}02$. Dự đoán từ một quyển sách có trung bình chưa làm tròn 0,345 của @lab:frc-tilt-board và cùng độ bất định. Hai trung bình chênh nhau 0,005, nhỏ hơn nhiều so với tổng 0,04 của hai độ bất định. Dự đoán đạt: độ nghiêng lúc bắt đầu trượt không phụ thuộc vào khối lượng.
:::

::: figure fig:nla-ms-slope {fig=s14-13-ms-slope width=1}
Bài toán 1 của cột mốc, @ex:nla-ms-slope. (a) Các lực tác dụng lên hai quyển sách ngay trước lúc trượt, vẽ theo cùng một tỉ lệ. (b) Phép kiểm tra: dự đoán từ một quyển sách (chấm rỗng) và kết quả với hai quyển sách (chấm đặc, số đọc mô phỏng). Mỗi giá trị có độ bất định 0,02. Hãy xem hai thanh chồng lên nhau đến đâu.
:::

## Hai vật treo qua ròng rọc

Bài toán thứ hai là cặp chai nặng nhất trong @lab:nla-atwood-bottles. Dự đoán của nó lấy lực ma sát ở các ròng rọc từ lần đo ma sát của bài thực hành. Ba lần chạy của cặp chai này không được dùng trong dự đoán, nên phép thử là công bằng.

::: example ex:nla-ms-atwood (Cặp chai nặng nhất)
Hai chai \qty{0.750}{kg} và \qty{1.250}{kg} treo trên sợi dây của @lab:nla-atwood-bottles, vắt qua hai ròng rọc của bài. Lần đo ma sát cho lực ma sát ở các ròng rọc là $\qty{0.196}{N} \pm \qty{0.049}{N}$, bằng trọng lượng của $\qty{20}{g} \pm \qty{5}{g}$ nước. Tìm gia tốc, lực kéo của dây lên mỗi chai, và thời gian để chai nặng rơi \qty{75}{cm} từ trạng thái đứng yên.

Dữ kiện: $m_1 = \qty{0.750}{kg}$, $m_2 = \qty{1.250}{kg}$, $F_f = \qty{0.196}{N}$, $g = \const{g}$. Mỗi khối lượng chắc chắn tới \qty{1}{g}, nên hiệu của chúng chắc chắn tới \qty{2}{g}.

Ước lượng: không có ma sát, @eq:nla-atwood-a cho $a = 0{,}5\,g / 2$, khoảng \qty{2.5}{m/s^2}. Lực ma sát khoảng \qty{0.2}{N} trên \qty{2}{kg} lấy đi khoảng \qty{0.1}{m/s^2}.

*Các vật và các trục.* Mỗi chai là một vật. Chai 1 đi lên, nên trục của nó hướng lên; chai 2 rơi xuống, nên trục của nó hướng xuống. Khi đó cả hai có cùng gia tốc dương $a$. @fig:nla-ms-atwood (a) vẽ các lực lên mỗi chai.

*Định luật 2 và liên kết.* Định luật 2 cho từng chai và lực ma sát giữa hai lực kéo cho ba phương trình của @sec:nla-atwood-lab. Cộng chúng lại, ta được @eq:nla-lab-friction:
$$ a = \frac{(m_2 - m_1)\,g - F_f}{m_1 + m_2} = \frac{\qty{0.500}{kg} \times \const{g} - \qty{0.196}{N}}{\qty{2.000}{kg}} = \qty{2.354}{m/s^2} \approx \qty{2.35}{m/s^2} . $$
Khi đó $F_{T2} = m_2 (g - a) = \qty{9.32}{N}$ và $F_{T1} = m_1 (g + a) = \qty{9.12}{N}$. Từ trạng thái đứng yên, @eq:acc-x cho $t = \sqrt{2 \Delta x / a} = \qty{0.798}{s} \approx \qty{0.80}{s}$ với quãng rơi \qty{0.75}{m}.

*Độ bất định.* Ta tính như ở @sec:nla-atwood-lab. Độ bất định \qty{2}{g} của hiệu hai khối lượng góp thêm \qty{0.0098}{m/s^2}, còn \qty{5}{g} của lần đo ma sát góp thêm \qty{0.0245}{m/s^2}. Vậy dự đoán là $a = \qty{2.354}{m/s^2} \pm \qty{0.034}{m/s^2}$.

Đơn vị: lực chia cho khối lượng cho $\mathrm{N/kg} = \mathrm{m/s^2}$, và khối lượng nhân gia tốc cho niutơn.

Kiểm tra: hai lực kéo chênh nhau $\qty{9.320}{N} - \qty{9.123}{N} = \qty{0.196}{N}$, đúng bằng lực ma sát. Với $F_f = 0$, kết quả là máy Atwood của @eq:nla-atwood-a, $a_0 = \qty{2.4525}{m/s^2}$. Với hai khối lượng bằng nhau, công thức cho $a$ âm, như thể lực ma sát kéo các chai chuyển động. Lực ma sát chỉ có thể giữ chúng lại, nên chúng đứng yên trừ khi $(m_2 - m_1) g > F_f$. Muốn vậy, hai chai phải chênh nhau hơn \qty{20}{g}, như bài thực hành thấy khi không đẩy nhẹ.

*Phép đo.* Ba lần chạy của cặp chai này cho $a = \qty{2.360}{m/s^2} \pm \qty{0.020}{m/s^2}$ (số đọc mô phỏng). Dự đoán có ma sát chênh với giá trị đo \qty{0.006}{m/s^2}, nhỏ hơn tổng \qty{0.054}{m/s^2} của hai độ bất định. Dự đoán đạt. Dự đoán không có ma sát, $\qty{2.4525}{m/s^2} \pm \qty{0.0098}{m/s^2}$, lệch \qty{0.0925}{m/s^2}, lớn hơn tổng \qty{0.030}{m/s^2}, nên không đạt. Trong bài thực hành, chai rơi mất khoảng \qty{0.8}{s}, đúng như dự đoán.
:::

::: figure fig:nla-ms-atwood {fig=s14-13-ms-atwood width=1}
Bài toán 2 của cột mốc, @ex:nla-ms-atwood. (a) Các lực lên hai chai, vẽ theo cùng một tỉ lệ; các mũi tên rỗng chỉ gia tốc. (b) Phép kiểm tra: hai dự đoán, không và có ma sát ở ròng rọc (chấm rỗng), cùng gia tốc đo được (chấm đặc, số đọc mô phỏng). Mỗi giá trị có kèm độ bất định. Hãy tìm thanh không chạm thanh của giá trị đo.
:::

## Thang máy nhanh dần

Bài toán thứ ba là thang máy giống như ở @sec:wgt-lifts. Phép kiểm tra dùng chuyến đi có điện thoại ở @lab:wgt-phone-lift, với một thang máy khác, khởi động êm hơn.

::: example ex:nla-ms-lift (Cân trong thang máy)
Người \qty{60}{kg} đứng trên cân sức khỏe đặt trên sàn thang máy. Thang máy xuất phát từ trạng thái đứng yên và nhanh dần đều hướng lên, tới \qty{3.0}{m/s} trong \qty{2.0}{s}. Cân chỉ bao nhiêu?

Dữ kiện: $m = \qty{60}{kg}$, $\Delta v = \qty{3.0}{m/s}$, $\Delta t = \qty{2.0}{s}$, $g = \const{g}$.

Ước lượng: gia tốc khoảng \qty{1.5}{m/s^2}, lớn hơn một phần bảy của $g$ một chút. Vậy cân chỉ nhiều hơn trọng lượng khoảng 15 phần trăm. Trọng lượng khoảng \qty{590}{N}, nên số chỉ gần \qty{680}{N}.

*Vật và trục.* Vật là người. Hai lực tác dụng lên người: trọng lượng $mg$ hướng xuống và lực đẩy $F_N$ của cân hướng lên, như @fig:nla-ms-lift (a) vẽ. Trục hướng lên, theo chiều thang máy nhanh dần.

*Định luật 2.* Theo @eq:acc-definition, $a = \Delta v / \Delta t = \qty{1.5}{m/s^2}$. Định luật 2 cho $F_N - mg = ma$, nên
$$ F_N = m (g + a) = \qty{60}{kg} \times (\const{g} + \qty{1.5}{m/s^2}) = \qty{678.6}{N} \approx \qty{680}{N} , $$
đúng như @eq:wgt-lift. Cân chia độ theo kilôgam chỉ $\qty{678.6}{N} / \const{g} = \qty{69.2}{kg}$.

Đơn vị: $\mathrm{kg} \times \mathrm{m/s^2}$ là niutơn.

Kiểm tra: với $a = 0$, khi thang máy đứng yên hay chuyển động với tốc độ đều, $F_N = mg = \qty{588.6}{N}$, bằng trọng lượng. Nếu thang máy rơi tự do, $a$ sẽ bằng $-g$ và cân chỉ số không. Số chỉ phụ thuộc vào sự thay đổi tốc độ, không phụ thuộc vào tốc độ.

*Phép đo.* Chuyến đi ở @lab:wgt-phone-lift cũng chở người \qty{60}{kg} (số đọc mô phỏng). Hãy dùng phương pháp của bài toán này cho chuyến đi đó. Tìm $a$ từ một tốc độ và một khoảng thời gian, không dùng độ lớn các số đọc của gia tốc kế. Áp suất cho tốc độ đều, $(\qty{13.3}{m} - \qty{3.7}{m}) / \qty{6.0}{s} = \qty{1.6}{m/s}$. Bướu của bản ghi rộng khoảng \qty{1.8}{s} ở nửa chiều cao (@ex:wgt-lab-trace). Một bản ghi có đỉnh phẳng và cùng độ thay đổi tốc độ sẽ kéo dài đúng khoảng thời gian này. Vậy $a = \qty{1.6}{m/s} / \qty{1.8}{s} = \qty{0.889}{m/s^2}$, và $F_N = m (g + a) = \qty{641.9}{N}$.

Các độ cao chắc chắn tới khoảng \qty{0.1}{m}, nên quãng đi lên \qty{9.6}{m} chắc chắn tới \qty{0.2}{m}. Coi bề rộng của bướu chắc chắn tới \qty{0.1}{s}. Tốc độ nhỏ nhất với thời gian dài nhất, $\qty{9.4}{m}$ trong \qty{6.0}{s} và \qty{1.9}{s}, cho $F_N = \qty{638.1}{N}$. Tốc độ lớn nhất với thời gian ngắn nhất cho \qty{646.2}{N}. Vậy dự đoán vào khoảng $\qty{642}{N} \pm \qty{4}{N}$.

Điện thoại đo được $a = \qty{0.91}{m/s^2}$ trên đỉnh phẳng, nên $F_N = \qty{643.2}{N}$. Độ lệch không của nó được biết tới khoảng \qty{0.01}{m/s^2}, nên giá trị này chắc chắn tới khoảng \qty{0.6}{N}. Nó chênh \qty{1.3}{N} so với \qty{641.9}{N}, nhỏ hơn tổng \qty{4.6}{N} của hai độ bất định. Dự đoán đạt. Phần đều của chuyến đi kiểm tra giới hạn $a = 0$: ở đó điện thoại cho \qty{589.2}{N}, bằng trọng lượng trong phạm vi độ phân tán.
:::

::: figure fig:nla-ms-lift {fig=s14-13-ms-lift width=1}
Bài toán 3 của cột mốc, @ex:nla-ms-lift. (a) Các lực lên người khi thang máy nhanh dần, vẽ theo cùng một tỉ lệ; mũi tên rỗng chỉ gia tốc. (b) Phép kiểm tra trên chuyến đi của @lab:wgt-phone-lift, với số đọc mô phỏng. Chấm rỗng là lực đẩy của sàn dự đoán từ tốc độ và thời gian. Chấm đặc là giá trị từ gia tốc kế của điện thoại. Hãy so sánh bề rộng của hai thanh.
:::

## Điều ba phép kiểm tra cho thấy

Trong cả ba bài toán, phương pháp cho một con số trước phép đo, và con số đó đạt. Các phép kiểm tra cũng cho thấy mô hình phải chứa những gì. Với chồng sách, chỉ cần lực ma sát nghỉ của @eq:frc-static, và khối lượng bị triệt tiêu, đúng như định luật 2 nói. Với các chai, phép thử không đạt cho tới khi lực ma sát ở các ròng rọc được đưa vào mô hình. Khoảng chênh giữa phép đo và dự đoán không có ma sát chính là số đo lực ma sát ấy (@ex:nla-lab-friction). Với thang máy, cần sự thay đổi tốc độ và thời gian của sự thay đổi ấy, không cần gì về bản thân tốc độ. Dự đoán không đạt không phải là vô ích: nó chỉ ra một lực mà mô hình đã bỏ sót.
