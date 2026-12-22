---
title: Bài tập
source: content/F2-measurement-and-uncertainty/01-why-measure/exercises.md
source_hash: "8d799f4b"
translator: agent
reviewed_by: ""
---

## Một phép đo là gì

::: exercise exr:msr-predict-check {level=1 kind=computation}
Hãy quay lại hai cặp giá trị của @fig:msr-predict. (a) Với mỗi cặp, tìm hiệu của hai giá trị, độ bất định chuẩn của hiệu theo @eq:msr-u-difference, và tỉ số của hai đại lượng đó. (b) Cặp nào bất đồng nhiều hơn? Cặp nào không tương thích theo @eq:msr-compatible? (c) Giải thích trong một câu vì sao một hiệu tính bằng gam và một hiệu tính bằng milimét có thể so sánh được với nhau khi mỗi hiệu đã được chia cho độ bất định chuẩn của nó.
:::

::: exercise exr:msr-coin-thickness {level=1 kind=context}
Bạn muốn đo độ dày của một đồng xu đến 0,01 mm bằng một thước cặp điện tử. Đồng xu có một vành nổi và một hình nổi trên mỗi mặt. Hãy viết một đại lượng đo được xác định đủ rõ cho mục đích này. Nêu hai lựa chọn mà "độ dày của đồng xu" còn để ngỏ, và nói ảnh hưởng của mỗi lựa chọn có thể lớn đến đâu.
:::

::: exercise exr:msr-short-form {level=1 kind=computation}
Một giấy chứng nhận cho khối lượng của một quả cân thép là 199,999 87(15) g. (a) Viết kết quả bằng lời và với dấu $\pm$. (b) Tìm độ bất định chuẩn tương đối. (c) Vẽ kết quả thành một khoảng trên một trục số, có đánh dấu khối lượng danh nghĩa 200 g. Quả cân có tương thích với khối lượng danh nghĩa đúng bằng 200 g của nó không?
:::

::: exercise exr:msr-four-results {level=2 kind=computation}
Bốn phòng thí nghiệm đo cùng một quả cân chuẩn, độc lập với nhau. Các kết quả của họ là A: 200,012(5) g, B: 200,020(4) g, C: 199,998(6) g và D: 200,009(3) g (@fig:msr-exr-four-results). (a) Với mỗi cặp trong sáu cặp, tìm tỉ số của hiệu với độ bất định chuẩn của nó. (b) Những cặp nào không tương thích? (c) Từ các con số này, bạn có thể nói phòng thí nghiệm nào có vấn đề không? Bạn sẽ hỏi các phòng thí nghiệm điều gì?
:::

::: figure fig:msr-exr-four-results {fig=f2-01-exr-four-results width=0.8}
Bốn kết quả cho cùng một quả cân chuẩn, từ bốn phòng thí nghiệm, vẽ thành các điểm với các thanh bằng một độ bất định chuẩn: A 200,012(5) g, B 200,020(4) g, C 199,998(6) g và D 200,009(3) g. Đường nét đứt đánh dấu 200,000 g.
:::

## Sai số và độ bất định

::: exercise exr:msr-error-or-uncertainty {level=1 kind=context}
Hãy nói mỗi câu dưới đây dùng "sai số" hoặc "độ bất định" đúng hay sai, và viết lại những câu sai. (a) "Sai số của số đọc của tôi là $\pm 0{,}5$ mm." (b) "Trong mô phỏng, giá trị thực là 10,00 g, nên sai số của số đọc 10,03 g là $+0{,}03$ g." (c) "Độ bất định của độ dài là 0,3 mm, nên độ dài cách giá trị thực nhiều nhất 0,3 mm." (d) "Cái cân đọc cao hơn 0,02 g so với một quả cân có chứng nhận, nên tôi áp dụng một số hiệu chính $-0{,}02$ g, với độ bất định lấy từ giấy chứng nhận."
:::

::: exercise exr:msr-four-sets {level=1 kind=data}
Một khối lượng chuẩn 100,0 g được cân năm lần trên mỗi cân trong bốn cân P, Q, R và S. Các số đọc, tính bằng gam, là P: 100,1; 99,9; 100,0; 100,1; 99,9. Q: 102,1; 102,0; 102,2; 101,9; 102,0. R: 98,5; 101,6; 100,4; 99,1; 100,6. S: 103,5; 100,9; 102,2; 104,1; 101,4 (@fig:msr-exr-four-sets). (a) Tìm giá trị trung bình và khoảng biến thiên của mỗi bộ số đọc. (b) Với mỗi cân, hãy nói nó có chụm không, có đúng không, và có chính xác không, theo các từ của VIM. (c) Bạn sẽ hiệu chính cân nào, và hiệu chính bao nhiêu?
:::

::: figure fig:msr-exr-four-sets {fig=f2-01-exr-four-sets width=0.9}
Năm số đọc của một khối lượng chuẩn 100,0 g trên mỗi cân trong bốn cân P, Q, R và S, vẽ thành các chấm trên bốn trục khối lượng từ 98 g đến 105 g. Một đường nét đứt thẳng đứng đánh dấu 100,0 g.
:::

::: exercise exr:msr-thermometer {level=2 kind=computation}
Một nhiệt kế đọc một cốc nước là 20,4 °C và, mười phút sau, là 23,1 °C. Mỗi số đọc có một độ bất định chuẩn 0,1 °C từ màn hiển thị và nhiễu, độc lập giữa các số đọc, và 0,3 °C từ phép hiệu chuẩn nhiệt kế, như nhau ở cả hai số đọc. (a) Tìm độ bất định chuẩn của mỗi nhiệt độ. (b) Tìm độ bất định chuẩn của độ tăng nhiệt độ, trước hết theo cách sai, như thể các số đọc độc lập, rồi bằng @eq:msr-u-difference-shared. (c) Giải thích vì sao độ tăng được biết tốt hơn từng nhiệt độ.
:::

::: exercise exr:msr-tape-correction {level=2 kind=computation}
Giấy chứng nhận của một thước dây thép nói rằng nó đọc thiếu 0,4 mm ở 2000 mm, với độ bất định chuẩn 0,1 mm, và rằng sai số tăng tỉ lệ với độ dài. Bạn đọc được một độ dài 1843,0 mm, với độ bất định chuẩn 0,3 mm do cách đặt thước. (a) Tìm số hiệu chính ở độ dài này và giá trị đã hiệu chính. (b) Tìm độ bất định chuẩn của giá trị đã hiệu chính, giả sử hai phần là độc lập. (c) Với độ bất định đó, số hiệu chính có đáng kể không?
:::

## SI và bảy hằng số của nó

::: exercise exr:msr-light-time {level=1 kind=computation}
(a) Ánh sáng đi được bao xa trong chân không trong một nanôgiây? (b) Một máy thu định vị vệ tinh tìm khoảng cách của nó đến một vệ tinh bằng cách đo thời gian của một tín hiệu truyền với tốc độ $c$. Với một sai số 10 ns về thời gian, sai số của khoảng cách lớn đến đâu? (c) Bạn đã dùng những hằng số xác định nào, và vì sao chúng không thêm độ bất định nào?
:::

::: exercise exr:msr-kilogram-formula {level=2 kind=derivation}
Tài liệu SI viết kilôgam theo $h$, $\Delta\nu_\mathrm{Cs}$ và $c$. (a) Xuất phát từ đơn vị của $h$ (kg m² s⁻¹), của $c$ (m s⁻¹) và của $\Delta\nu_\mathrm{Cs}$ (s⁻¹), chứng tỏ rằng $h\Delta\nu_\mathrm{Cs}/c^2$ có đơn vị của một khối lượng. (b) Dùng các giá trị chính xác, chứng tỏ rằng 1 kg bằng $1{,}475\,521 \times 10^{40}$ lần $h\Delta\nu_\mathrm{Cs}/c^2$, đến các chữ số đã cho. (c) Vì sao công thức này không cho một cách thực tế để làm ra một kilôgam?
:::

::: exercise exr:msr-old-second {level=2 kind=context}
<!-- phb:allow U008 the exact or rounded value of the constant is the subject here -->
Trước năm 1967, giây là một phần của năm 1900. (a) Hãy nêu hai nhược điểm của một đơn vị được định nghĩa bằng chuyển động của Trái Đất, theo các tiêu chí của @sec:msr-si. (b) Giá trị 9 192 631 770 được chọn để giây xêzi bằng giây cũ. Vì sao điều quan trọng là đơn vị mới phải phù hợp với đơn vị cũ trong phạm vi độ bất định của đơn vị cũ?
:::

## Một kilôgam từ hằng số Planck

::: exercise exr:msr-kibble-units {level=1 kind=derivation}
(a) Chứng tỏ rằng hai vế của @eq:msr-kibble, $mgv$ và $UI$, có cùng đơn vị. (b) Thừa số $BL$ có đơn vị tesla mét. Từ $mg = BLI$, chứng tỏ rằng một tesla mét là một niutơn trên ampe, và từ $U = BLv$, chứng tỏ rằng nó cũng là một vôn giây trên mét. (c) Một cân Kibble có $BL = \qty{400}{T m}$ và cân một khối lượng 500 g ở nơi $g$ bằng \qty{9.80}{m/s^2}. Tìm cường độ dòng điện.
:::

::: exercise exr:msr-sphere-atoms {level=2 kind=estimation}
Một quả cầu silicon-28 có đường kính 93,6 mm, và ô lập phương của mạng tinh thể của nó có cạnh 0,543 nm và chứa 8 nguyên tử. (a) Ước lượng số nguyên tử trong quả cầu. (b) Khối lượng mol của silicon-28 vào khoảng 28,0 g/mol. Ước lượng khối lượng của quả cầu bằng \const{N_A}, và kiểm tra rằng nó gần 1 kg. (c) Để thực hiện kilôgam đến 2 phần $10^8$, đường kính phải được đo với độ bất định tương đối bao nhiêu? (Thể tích tỉ lệ với lập phương của đường kính.)
:::

::: exercise exr:msr-planck-pairs {level=2 kind=data}
Dùng tám giá trị của `planck-2017` (@fig:msr-planck-values; bảng số liệu ở `data/F2/planck-2017/extract/planck.csv`). (a) Với mỗi cặp trong 28 cặp, tìm tỉ số của hiệu với độ bất định chuẩn của nó, như thể cả tám giá trị đều độc lập. Có bao nhiêu tỉ số lớn hơn 2? (b) Cặp nào có tỉ số lớn nhất, và hai giá trị của nó có cùng một phương pháp không? (c) Với cặp nào thì giả thiết độc lập là sai, và vì sao? (d) Nếu tám giá trị có các sai số độc lập với cỡ như các độ bất định của chúng nêu, thì khoảng 1 cặp trong 20 cặp sẽ có tỉ số trên 2 do ngẫu nhiên. Hãy so sánh với số bạn đếm được.
:::

::: exercise exr:msr-drift {level=1 kind=computation}
Các bản sao của kilôgam nặng thêm khoảng 50 μg trong một thế kỉ so với mẫu chuẩn. (a) Tìm tốc độ đó tính bằng micrôgam mỗi năm và bằng phần $10^9$ của một kilôgam mỗi năm. (b) Một cân Kibble thực hiện kilôgam với độ bất định chuẩn tương đối $1 \times 10^{-8}$. Một sự trôi như thế cần bao nhiêu năm để đạt đến cỡ đó?
:::

## Liên kết chuẩn đo lường

::: exercise exr:msr-ladder {level=2 kind=computation}
Một chuỗi bốn phép hiệu chuẩn cho một khối lượng 1 kg có các độ bất định chuẩn của chính các phép so sánh của nó, với sai số độc lập: 10 μg ở viện đo lường quốc gia, 30 μg ở một chuẩn quốc gia thứ hai, 0,5 mg ở một phòng thí nghiệm hiệu chuẩn và 20 mg ở cân của một nhà máy (@fig:msr-exr-ladder). (a) Tìm độ bất định chuẩn ở mỗi bậc, từ trên xuống. (b) Độ bất định ở đáy thay đổi bao nhiêu nếu viện đo lường quốc gia tốt hơn mười lần? Nếu phòng thí nghiệm hiệu chuẩn tốt hơn mười lần? (c) Bậc nào quyết định độ bất định ở đáy?
:::

::: figure fig:msr-exr-ladder {fig=f2-01-exr-ladder width=0.85}
Một chuỗi bốn phép hiệu chuẩn cho 1 kg, vẽ thành các thanh nằm ngang bằng độ bất định chuẩn của mỗi phép so sánh, trên một thang theo lũy thừa của mười từ 1 μg đến 100 mg: viện đo lường quốc gia 10 μg, một chuẩn quốc gia thứ hai 30 μg, một phòng thí nghiệm hiệu chuẩn 0,5 mg và cân của một nhà máy 20 mg.
:::

::: exercise exr:msr-coins-covariance {level=3 kind=derivation}
Một chồng xu có $n$ đồng xu. Mỗi đồng xu có độ bất định chuẩn $u$ của khối lượng, và mỗi cặp đồng xu có hiệp phương sai $\rho u^2$, với cùng một $\rho$ nằm giữa 0 và 1 cho mọi cặp. (a) Phương sai của một tổng là tổng của mọi phương sai và hai lần mọi hiệp phương sai (Chương 7). Chứng tỏ rằng độ bất định chuẩn của khối lượng chồng xu là $u\sqrt{n + n(n-1)\rho}$. (b) Kiểm tra rằng nó cho hai trường hợp của @ex:msr-coins với $\rho = 0$ và $\rho = 1$. (c) Với 20 đồng xu có $u = \qty{0.115}{g}$ và $\rho = 0{,}1$, tìm độ bất định chuẩn của chồng xu. Một tương quan nhỏ giữa các đồng xu có ảnh hưởng nhỏ không?
:::

## Một chiếc điện thoại đo g tốt đến đâu?

::: exercise exr:msr-g-latitude {level=1 kind=data}
@fig:msr-exr-g-latitude cho thấy trọng lực chuẩn của mô hình Trái Đất WGS 84 ở mực nước biển theo vĩ độ, từ 9,780 m/s² ở xích đạo đến 9,832 m/s² ở hai cực. (a) Tìm hiệu tương đối giữa hai đầu. (b) Tìm chu kì của một con lắc có độ dài 1,000 m ở mỗi đầu, và hiệu của hai chu kì. (c) Mục tiêu của cuốn sách là một độ bất định chuẩn tương đối $1 \times 10^{-3}$ cho $g$. Một con lắc điện thoại có phân biệt được xích đạo với hai cực không?
:::

::: figure fig:msr-exr-g-latitude {fig=f2-01-exr-g-latitude width=0.85}
Trọng lực chuẩn của mô hình WGS 84 ở mực nước biển theo vĩ độ, từ $0^\circ$ đến $90^\circ$. Đường cong tăng từ 9,780 m/s² ở xích đạo đến 9,832 m/s² ở hai cực, dốc nhất gần $45^\circ$.
:::

::: exercise exr:msr-free-fall-sound {level=2 kind=computation}
Một chiếc điện thoại đặt trên sàn đo thời gian một quả bóng rơi không vận tốc đầu qua $H = \qty{1.000}{m}$, từ tiếng tách lúc thả đến tiếng đập lúc chạm đất (@fig:msr-exr-free-fall). Điện thoại cách điểm chạm đất 0,50 m, nên cách điểm thả $\sqrt{1{,}000^2 + 0{,}50^2}$ m = 1,12 m, và âm thanh truyền với tốc độ \qty{343}{m/s}. (a) Tìm thời gian rơi với $g = \const{g}$. (b) Tiếng tách và tiếng đập đều đến điện thoại muộn. Tìm hai độ trễ và sai số của thời gian đo được. (c) Tìm giá trị của $g$ mà thời gian đo được cho, và sai số của nó tính bằng phần trăm. Sai số đó là ngẫu nhiên hay hệ thống?
:::

::: figure fig:msr-exr-free-fall {fig=f2-01-exr-free-fall width=0.8}
Rơi tự do được đo thời gian bằng âm thanh. Một quả bóng rơi 1,000 m từ một bàn tay xuống sàn. Một chiếc điện thoại trên sàn nằm cách điểm chạm đất 0,50 m và cách điểm thả 1,12 m; các đường nét đứt cho thấy đường đi của hai âm thanh đến điện thoại.
:::

::: exercise exr:msr-pendulum-length {level=2 kind=computation}
Một con lắc điện thoại có độ dài $L = \qty{1.000}{m}$ từ điểm treo đến khối tâm. (a) Tìm chu kì của nó với $g = \const{g}$. (b) Điện thoại dài 15 cm, và bạn đoán khối tâm ở chính giữa, nhưng nó thấp hơn 1,0 cm. Tìm giá trị của $g$ mà phỏng đoán của bạn cho với chu kì thực. (c) So sánh sai số này với sai số 0,010 s của chu kì trong @ex:msr-pendulum-sensitivity, và nói nên cải thiện đại lượng đầu vào nào trước.
:::

## Thực hành và mở rộng

::: exercise exr:msr-lab-own {level=2 kind=data}
Hãy làm @lab:msr-scale-check với cái cân và các đồng xu của chính bạn. (a) Lập bảng của bài thực hành với các số đọc của bạn. (b) Vẽ các hiệu theo số đồng xu, kèm các thanh của chúng. (c) Viết kết quả của bạn bằng lời, như bài thực hành làm, với mọi con số và nguồn gốc của nó. (d) Hãy nêu bậc của chuỗi liên kết chuẩn giới hạn phép kiểm tra của bạn.
:::

::: exercise exr:msr-three-scales-sim {level=3 kind=computation}
Hãy mô phỏng phần mở đầu của chương. Ba cái cân đọc một túi 500,0 g với các độ lệch cố định $-2$ g, 0 g và $+2$ g và một nhiễu ngẫu nhiên có độ lệch chuẩn 2 g, độc lập giữa các cân, và mỗi cân làm tròn đến 1 g. (a) Bằng một bảng tính hoặc một chương trình ngắn, hãy tạo 1000 túi và ba số đọc của mỗi túi. Lấy độ bất định chuẩn của mỗi số đọc là 3 g. Với bao nhiêu phần các túi thì cân thứ nhất và cân thứ ba tương thích theo @eq:msr-compatible? (b) Lặp lại với các độ lệch cố định $-5$ g, 0 g và $+5$ g. (c) Giải thích vì sao "tương thích" không có nghĩa là "không có độ lệch cố định", và vì sao một phép so sánh đơn lẻ hiếm khi tìm ra một độ lệch cố định cỡ bằng độ bất định.
:::
