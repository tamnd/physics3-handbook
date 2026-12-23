---
title: "Thực hành: máy biến áp đinh sắt và cộng hưởng LC"
source: content/E1-electricity-and-magnetism/11-inductance-ac/07-lac-transformer-lab.md
source_hash: "2426308e"
translator: agent
reviewed_by: ""
---

Một cây [đinh sắt]{.idx sub="máy biến áp trên"}, một ít dây mảnh và điện thoại của bạn là đủ để kiểm tra hai kết quả của chương. Bạn quấn hai cuộn dây trên cây đinh. Trong phần thứ nhất, điện thoại phát một âm vào một cuộn, và bạn so sánh điện áp của cuộn kia với tỉ số vòng dây của máy biến áp lí tưởng, @eq:far-transformer. Trong phần thứ hai, một cuộn dây và một tụ điện mắc song song chọn ra một tần số của âm, và bạn so sánh nó với $1/\sqrt{LC}$. @fig:lac-lab-setup cho thấy hai cách bố trí. Bạn cần bộ dụng cụ chế tạo cho các cuộn dây và đồng hồ vạn năng, và điện thoại làm nguồn. Bài này không có phiên bản chỉ dùng bộ dụng cụ điện thoại.

::: figure fig:lac-lab-setup {fig=e1-11-lab-setup width=1}
(a) Máy biến áp đinh sắt. Cây đinh và chiều dài của các cuộn dây đúng tỉ lệ, nhưng các lớp dây quấn được vẽ dày hơn thực tế. Cuộn sơ cấp 200 vòng là một lớp trên $\qty{7}{cm}$ của cây đinh. Cuộn thứ cấp 400 vòng gồm hai lớp quấn bên trên, với các đầu ra ở vòng 50, 100 và 200. Điện thoại cấp điện cho cuộn sơ cấp qua $R_\mathrm{s} = \qty{33}{\Omega}$, và đồng hồ vạn năng lần lượt đo $V_R$, $V_1$ và $V_2$. (b) Mạch LC. Toàn bộ cuộn thứ cấp mắc song song với một tụ điện $C$, được cấp điện từ điện thoại qua $R_\mathrm{f} = \qty{1.0}{k\Omega}$. Đồng hồ vạn năng đo điện áp ở hai đầu cặp này.
:::

::: lab lab:lac-nail-transformer (Tỉ số điện áp của máy biến áp đinh sắt) {kind=home kit=maker}
*Dụng cụ.* Một điện thoại có phyphox, để dùng [bộ phát âm]{.idx} của nó. Một dây âm thanh có giắc $\qty{3.5}{mm}$ mà bạn có thể mở đầu kia ra, chẳng hạn một tai nghe cũ, với một bộ chuyển USB-C nếu điện thoại không có lỗ cắm tai nghe. Một cây đinh sắt dày khoảng $\qty{6}{mm}$ và dài $\qty{15}{cm}$. Khoảng $\qty{15}{m}$ dây đồng tráng men, đường kính $\qty{0.3}{mm}$. Các điện trở $\qty{33}{\Omega}$ và $\qty{1.0}{k\Omega}$, bảng mạch thử, dây kẹp và đồng hồ vạn năng. Băng dính, giấy nhám mịn và một bút đánh dấu.

*Các bước.*

1. Quấn một lớp băng dính quanh cây đinh. Quấn cuộn sơ cấp: 200 vòng sát nhau thành một lớp trên $\qty{7}{cm}$ của cây đinh, chừa $\qty{20}{cm}$ dây tự do ở mỗi đầu. Dán các vòng dây lại, và đánh nhám lớp men ở $\qty{1}{cm}$ cuối của mỗi đầu dây. Đo điện trở $R_1$ của cuộn sơ cấp bằng đồng hồ vạn năng, rồi trừ đi số đọc khi hai que đo chạm nhau.
2. Quấn cuộn thứ cấp lên trên cuộn sơ cấp, cùng chiều và trên cùng $\qty{7}{cm}$ đó: 400 vòng thành hai lớp. Tại vòng 50, vòng 100 và vòng 200, kéo ra một vòng dây dài khoảng $\qty{5}{cm}$, xoắn nó lại và đánh nhám lớp men ở đầu của nó. Đó là các đầu ra. Đánh dấu chúng bằng bút.
3. Mở đầu dây âm thanh ra. Với đồng hồ vạn năng ở thang đo điện trở, tìm dây nối với đầu mũi của giắc (kênh trái) và dây nối với phần thân của giắc (dây chung). Mắc nối tiếp dây đầu mũi, điện trở $R_\mathrm{s} = \qty{33}{\Omega}$, cuộn sơ cấp và dây thân trên bảng mạch thử, rồi cắm dây vào điện thoại.
4. Trong phyphox, mở bộ phát âm. Chọn sóng sin ở $\qty{400}{Hz}$, và đặt âm lượng của điện thoại khoảng một nửa.
5. Đặt đồng hồ vạn năng ở thang AC $\qty{2}{V}$, và đọc điện áp $V_R$ ở hai đầu $R_\mathrm{s}$. Sau đó đặt nó ở thang AC $\qty{200}{mV}$, và đọc điện áp $V_1$ ở hai đầu cuộn sơ cấp. Đọc điện áp $V_2$ giữa đầu đầu tiên của cuộn thứ cấp và đầu ra ở vòng 50.
6. Lặp lại bước 5 với các đầu ra ở vòng 100 và vòng 200, và với toàn bộ cuộn thứ cấp. Mỗi lần, đọc lại $V_R$ và $V_1$, vì điện thoại có thể thay đổi đầu ra một chút.
7. Không bắt buộc, một dòng điện không đổi. Rút điện thoại ra, và nối một pin AA vào chỗ của nó, vẫn có $R_\mathrm{s}$ mắc nối tiếp. Đọc điện áp của toàn bộ cuộn thứ cấp ở thang DC $\qty{200}{mV}$. Nó luôn bằng không. Nó có thể nhảy lên trong một khoảnh khắc khi bạn nối hoặc ngắt pin.

::: safety
Chỉ dùng điện thoại, một pin AA, hoặc một bộ đổi điện xoay chiều điện áp thấp từ $\qty{12}{V}$ trở xuống. Không bao giờ nối bất kì phần nào của mạch với điện lưới. Luôn mắc nối tiếp một điện trở hoặc một cầu chì với pin hay bộ đổi điện, và không bao giờ nối một cuộn dây trực tiếp vào hai cực của pin. Một cuộn dây tạo ra một tia lửa mạnh khi dòng điện của nó bị ngắt (@sec:lac-lr), nên đừng cầm các đầu dây trần khi bạn ngắt dòng điện. Dây và cây đinh nóng lên khi có dòng điện lớn chạy qua: hãy tắt nguồn giữa các lần đọc, và chạm vào cây đinh cẩn thận sau mỗi lần đo. Các đầu dây bị cắt rất sắc.
:::
:::

## Phân tích tỉ số điện áp

Nếu máy biến áp là lí tưởng, nó sẽ cho $V_2/V_1 = N_2/N_1$, như trong @sec:far-transformer. Vẽ $V_2/V_1$ theo $N_2/N_1$. Các điểm phải nằm trên một đường thẳng đi qua gốc tọa độ, và một máy biến áp lí tưởng cho hệ số góc bằng 1.

*Một bản ghi mẫu.* Các số liệu của bài thực hành này lấy từ một lần chạy mô phỏng, tính từ các công thức của chương này với các sai số ngẫu nhiên. Chúng không phải là một phép đo. Hãy tự làm các lần đo của bạn và dùng số liệu của chính bạn.

Trong lần chạy mô phỏng, $R_1 = \qty{1.1}{\Omega}$, và các số đọc nằm trong bảng. Giá trị trung bình của $V_R$ là $\qty{0.4818}{V}$, và giá trị trung bình của $V_1$ là $\qty{46.4}{mV}$.

| Số vòng $N_2$ | $V_R$ (V) | $V_1$ (mV) | $V_2$ (mV) | $V_2/V_1$ |
|---|---|---|---|---|
| 50 | 0,481 | 46,6 | 11,0 | 0,236 |
| 100 | 0,482 | 46,1 | 20,7 | 0,449 |
| 200 | 0,482 | 46,5 | 41,5 | 0,892 |
| 400 | 0,482 | 46,4 | 83,1 | 1,791 |

@fig:lac-lab-ratio cho thấy bốn tỉ số. Đường thẳng đi qua gốc tọa độ khớp với chúng nhất có hệ số góc 0,896, với sai số chuẩn 0,003. Các điểm nằm trên một đường thẳng, đúng như máy biến áp lí tưởng dự đoán, nhưng hệ số góc nhỏ hơn 1 mười phần trăm.

::: figure fig:lac-lab-ratio {fig=e1-11-lab-ratio width=0.7}
Một lần chạy mô phỏng của máy biến áp đinh sắt, không phải một phép đo. Tỉ số điện áp $V_2/V_1$ theo tỉ số vòng dây $N_2/N_1$, với thanh sai số từ sai số đọc $\qty{0.3}{mV}$. Đường liền đi qua gốc tọa độ khớp nhất, với hệ số góc 0,896. Đường nét đứt, với hệ số góc 1, là máy biến áp lí tưởng.
:::

Hai hiệu ứng làm hệ số góc nhỏ hơn 1. Thứ nhất, $V_1$ là điện áp ở hai đầu toàn bộ cuộn sơ cấp, và nó gồm cả điện áp trên điện trở của dây quấn. Theo phasor, $\hat{V}_1 = \hat{I}(R_1 + i\omega L_1)$, và chỉ phần $i\omega L_1\hat{I}$ là suất điện động của từ thông biến thiên. Các số đọc cho độ lớn của mỗi phần. Dòng điện là $I = V_R/R_\mathrm{s} = \qty{0.4818}{V}/\qty{33.0}{\Omega} = \qty{14.60}{mA}$, nên cuộn sơ cấp có $|Z_1| = V_1/I = \qty{3.178}{\Omega}$, và
$$ \omega L_1 = \sqrt{|Z_1|^2 - R_1^2} = \qty{2.982}{\Omega} . $$
Vậy $L_1 = \qty{1.19}{mH}$, và suất điện động bằng phần $\omega L_1/|Z_1| = 0{,}938$ của $V_1$.

Thứ hai, một phần từ thông của cuộn sơ cấp thoát ra giữa các vòng dây và cây đinh, và không đi qua cuộn thứ cấp. Gọi $k$ là phần từ thông của cuộn sơ cấp đi qua các vòng của cuộn thứ cấp. Khi đó
$$ \frac{V_2}{V_1} = k\,\frac{\omega L_1}{|Z_1|}\,\frac{N_2}{N_1} , $$ {#eq:lac-lab-ratio}
và lần chạy mô phỏng cho $k = 0{,}896/0{,}938 = 0{,}955$. Số đọc $R_1$ đến $\qty{0.1}{\Omega}$ cho $k$ một độ bất định khoảng 0,012, lớn hơn nhiều so với độ phân tán của các điểm. Dòng điện Foucault trong cây đinh đặc làm nóng nó, và điều này cộng thêm vào phần thực của $Z_1$ ngoài $R_1$. Vì vậy $k$ thật lớn hơn 0,955 một chút. Một lõi gồm các sợi sắt mảnh, cách điện với nhau, có dòng điện Foucault nhỏ hơn.

Đồng hồ vạn năng đo $V_1$ và $V_2$ trên cùng một thang. Khi đó, sai số thang đo của nó ở $\qty{400}{Hz}$ triệt tiêu trong tỉ số. Nhiều đồng hồ rẻ tiền chỉ đo đúng điện xoay chiều đến vài trăm héc, nên đừng dùng tần số cao hơn cho phần này. Trong bước 7 không bắt buộc, một dòng điện không đổi cho một từ thông không đổi. Khi đó định luật Faraday không cho suất điện động nào trong cuộn thứ cấp: máy biến áp cần một dòng điện biến thiên.

::: lab lab:lac-nail-lc (Cộng hưởng của một cuộn dây và một tụ điện) {kind=home kit=maker}
*Dụng cụ.* Máy biến áp đinh sắt và dây âm thanh của phần thứ nhất. Bốn tụ điện không phân cực, loại màng hoặc [điện phân lưỡng cực]{.idx key="tụ điện!điện phân lưỡng cực"}, khoảng $\qty{4.7}{\mu F}$, $\qty{10}{\mu F}$, $\qty{22}{\mu F}$ và $\qty{47}{\mu F}$. Điện trở $R_\mathrm{f} = \qty{1.0}{k\Omega}$, bảng mạch thử và đồng hồ vạn năng.

*Các bước.*

1. Nếu đồng hồ vạn năng có thang đo điện dung, đo mỗi tụ điện và ghi lại giá trị $C$ của nó.
2. Mắc toàn bộ cuộn thứ cấp song song với tụ điện $\qty{4.7}{\mu F}$. Mắc nối tiếp dây đầu mũi của dây âm thanh, $R_\mathrm{f}$, cặp cuộn dây và tụ điện, và dây thân, như trong @fig:lac-lab-setup (b).
3. Đặt đồng hồ vạn năng ở thang AC $\qty{200}{mV}$ ở hai đầu cặp này. Đặt bộ phát âm ở $\qty{200}{Hz}$ và tăng tần số theo từng bước $\qty{50}{Hz}$, đọc số ở mỗi bước.
4. Gần số đọc lớn nhất, quay lại và dùng các bước $\qty{10}{Hz}$. Ghi lại tần số $f_0$ của số đọc lớn nhất.
5. Lặp lại bước 3 và 4 với mỗi tụ điện còn lại.

::: safety
Các quy tắc của phần thứ nhất vẫn áp dụng. Chỉ dùng điện thoại hoặc một nguồn từ $\qty{12}{V}$ trở xuống, không bao giờ dùng điện lưới. Một tụ điện điện phân lưỡng cực an toàn với điện áp nhỏ của điện thoại, nhưng không bao giờ nối một tụ phân cực, có dấu $+$, với một nguồn xoay chiều.
:::
:::

## Phân tích cộng hưởng

Cuộn dây và tụ điện mắc song song có tổng trở $Z$ cho bởi $1/Z = 1/(i\omega L) + i\omega C$, nên
$$ Z = \frac{i\omega L}{1 - \omega^2LC} . $$
Tại $\omega_0 = 1/\sqrt{LC}$ hai dòng điện triệt tiêu nhau, và $Z$ là vô hạn. Điện áp ở hai đầu cặp này bằng phần $Z/(Z + R_\mathrm{f})$ của điện áp của điện thoại, nên nó đạt cực đại tại $\omega_0$. Điện trở của dây quấn giữ cho $Z$ hữu hạn tại cực đại, và ở đây dịch cực đại đi chưa đến 0,2 phần trăm. Bình phương $f_0 = 1/(2\pi\sqrt{LC})$:
$$ f_0^2 = \frac{1}{4\pi^2L}\,\frac{1}{C} . $$ {#eq:lac-lab-lc}
Vẽ $f_0^2$ theo $1/C$. Các điểm phải nằm trên một đường thẳng đi qua gốc tọa độ, với hệ số góc $1/(4\pi^2L)$.

Lần chạy mô phỏng dùng cùng cuộn dây, cuộn thứ cấp 400 vòng. Mỗi cực đại được tìm đến 1 phần trăm.

| $C$ ($\mu$F) | 4,62 | 10,3 | 21,5 | 48,1 |
|---|---|---|---|---|
| $f_0$ (Hz) | 1078 | 718 | 500 | 333 |

@fig:lac-lab-lc cho thấy $f_0^2$ theo $1/C$. Đường thẳng đi qua gốc tọa độ khớp nhất, với mỗi điểm có trọng số theo thanh sai số của nó, có hệ số góc $\qty{5.35}{H^-1}$, với sai số chuẩn $\qty{0.05}{H^-1}$. Theo @eq:lac-lab-lc,
$$ L_2 = \frac{1}{4\pi^2\times\qty{5.35}{H^-1}} = \qty{4.74}{mH} , $$
với độ bất định $\qty{0.05}{mH}$. Cuộn thứ cấp có số vòng gấp đôi cuộn sơ cấp trên cùng một lõi, và @eq:lac-solenoid nói rằng $L$ tăng theo $N^2$. Quả thật $L_2/L_1 = 4{,}74/1{,}19 = 3{,}98$, gần bằng 4.

::: figure fig:lac-lab-lc {fig=e1-11-lab-lc width=0.7}
Một lần chạy mô phỏng của cộng hưởng LC, không phải một phép đo. Bình phương của tần số cực đại theo $1/C$, cho cuộn thứ cấp 400 vòng và bốn tụ điện, với thanh sai số từ một cực đại được tìm đến 1 phần trăm. Đường thẳng đi qua gốc tọa độ khớp nhất. Hệ số góc của nó là $1/(4\pi^2L_2)$.
:::

Ở $\qty{1}{kHz}$, đồng hồ chỉ giá trị thấp hơn ở $\qty{300}{Hz}$, nhưng số đọc giảm chậm theo tần số, còn cực đại thì nhọn, nên nó chỉ dịch cực đại đi một chút. Lõi sắt ảnh hưởng nhiều hơn: độ từ thẩm của nó thay đổi theo tần số và theo độ lớn của từ trường. Vì vậy $L_2$ của bạn có thể thay đổi vài phần trăm từ tụ điện này sang tụ điện khác. Nếu các điểm trên đồ thị của bạn cong ra khỏi một đường thẳng, đó là lí do. Hãy giữ lại $L_1$, $L_2$ và $k$ cho @exr:lac-lab-mutual và @exr:lac-lab-tune.

::: check chk:lac-lab
1. Vì sao tỉ số $V_2/V_1$ không thay đổi khi bạn tăng hoặc giảm âm lượng của điện thoại?
2. Bạn quấn cuộn thứ cấp ở đầu kia của cây đinh, bên cạnh cuộn sơ cấp chứ không quấn lên trên nó. Khi đó hệ số góc của @fig:lac-lab-ratio lớn hơn hay nhỏ hơn 0,896? Vì sao?
3. Trong phần thứ hai, vì sao $R_\mathrm{f}$ phải lớn so với tổng trở của cặp này khi ở xa cực đại?
:::
