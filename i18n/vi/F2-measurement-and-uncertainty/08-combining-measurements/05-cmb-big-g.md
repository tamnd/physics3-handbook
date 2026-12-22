---
title: Hằng số hấp dẫn
source: content/F2-measurement-and-uncertainty/08-combining-measurements/05-cmb-big-g.md
source_hash: "153f623d"
translator: agent
reviewed_by: ""
---

Chương 6 tìm $G$ từ khối lượng riêng của Trái Đất, đến khoảng 0,7 phần trăm. Các phép đo tốt nhất trong phòng thí nghiệm tự nhận chính xác hơn chừng một nghìn lần. Thế nhưng @fig:cmb-opening cho thấy chúng không khớp với nhau tốt như chúng tự nhận. Giá trị tốt nhất của $G$ là bao nhiêu, và nó được biết tốt đến đâu? CODATA đã phải trả lời cả hai câu hỏi vào năm 2018 và lại vào năm 2022 [@tiesinga2021; @mohr2025]. Cả hai lần điều chỉnh đều dùng cùng mười sáu giá trị, và bộ dữ liệu `codata-g` chứa các giá trị đó.

## Mười sáu giá trị

Các giá trị trải từ năm 1982 đến năm 2018, và chúng đến từ bảy kiểu thí nghiệm (@fig:cmb-g-methods). Phần lớn treo một cân xoắn bằng một sợi dây hay một dải mảnh, rồi để các khối lượng lớn làm nó xoắn đi. Số khác cân một khối lượng thử trong khi các khối lượng lớn di chuyển quanh nó, hoặc đo xem các khối lượng lớn kéo lệch một vật treo đi bao xa. Một thí nghiệm thả các đám nguyên tử rơi qua một khối lượng nguồn. Theo đơn vị $10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}$, chúng trải từ 6,67191 đến 6,67559. Khoảng trải đó là 5,5 phần $10^4$, gấp 48 lần độ bất định chuẩn tương đối nhỏ nhất trong bộ, $1{,}15 \times 10^{-5}$.

Ba cặp giá trị có chung thiết bị hay phương pháp, nên CODATA cho hệ số tương quan của chúng. Đó là 0,351 cho NIST-82 và LANL-97, 0,134 cho HUST-05 và HUST-09, và 0,068 cho HUST-09 và HUST_T-18. Vậy giá trị trung bình cần dạng ma trận của @sec:cmb-correlated. Với dạng ấy, trung bình có trọng số là 6,674300 với $u = 0{,}000038$, và $\chi^2 = 195{,}7$ với 15 bậc tự do. Tỉ số Birge là $R_\mathrm{B} = \sqrt{195{,}7/15} = 3{,}61$. Bỏ các tương quan đi thì các con số gần như không đổi: 6,674290 và $R_\mathrm{B} = 3{,}63$.

Con số 3,61 bất thường đến đâu? Với mười sáu kết quả nhất quán, 95 phần trăm số bộ cho $R_\mathrm{B}$ dưới 1,29 (@fig:cmb-birge-n). Vậy 3,61 không phải do ngẫu nhiên. Chín trong mười sáu giá trị nằm cách giá trị trung bình hơn hai lần $u$ của chính chúng. Xa nhất là BIPM-14, cao hơn 7,75 lần $u$ của nó, và JILA-18, thấp hơn 6,80 lần.

::: figure fig:cmb-g-methods {fig=f2-08-g-methods width=1 interactive=birge-ratio}
Mười sáu giá trị của $G$ từ `codata-g`, theo đơn vị $10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}$, xếp nhóm theo phương pháp, mỗi giá trị có một thanh dài một độ bất định chuẩn. Trên cùng là các cân xoắn dùng sợi dây, ở chế độ động (6 giá trị) và với bù động (2). Tiếp theo là các cân xoắn dùng dải mảnh (3) và một cân xoắn đông lạnh (1). Bên dưới là các vật treo (2), một vật đứng yên được cân khi các khối lượng di chuyển (1), và giao thoa nguyên tử (1). Đường thẳng đứng là trung bình có trọng số, 6,674300, và dải xám là giá trị CODATA với $\pm 0{,}00015$. Hai cân dải mảnh của BIPM cho các giá trị lớn nhất. Vật treo của JILA nằm xa nhất về phía dưới giá trị trung bình, tính theo độ bất định của chính nó. Trong hình trực tuyến, bạn bật hoặc tắt từng giá trị; trung bình có trọng số và $R_\mathrm{B}$ thay đổi theo, bắt đầu từ 3,61 khi cả mười sáu giá trị đều bật.
:::

## CODATA đã làm gì

Mỗi phòng thí nghiệm đã rà soát các thí nghiệm của mình mà không tìm ra nguyên nhân của khoảng trải, nên mọi bảng tổng hợp độ bất định vẫn đứng vững. Vì thế CODATA theo quy tắc thứ hai và thứ ba của @sec:cmb-consistency: giữ cả mười sáu giá trị và mở rộng độ bất định của chúng. CODATA nhân mọi $u$ với 3,9. Con số này gần với hệ số nhỏ nhất đưa mọi phần dư về 2 hoặc thấp hơn: $7{,}748/2 = 3{,}87$ cho BIPM-14. Các hiệp phương sai tăng theo $3{,}9^2$, nên giá trị trung bình không dịch chuyển, còn độ bất định của nó tăng 3,9 lần, thành 0,000148. Sau khi mở rộng, $\chi^2 = 12{,}9$, $R_\mathrm{B} = 0{,}93$, và xác suất gặp một $\chi^2$ lớn như thế là 0,61. Giá trị khuyến nghị của CODATA 2022 là
$$ G = 6.674\,30(15) \times 10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}} , $$
với độ bất định chuẩn tương đối $2{,}2 \times 10^{-5}$ [@mohr2025].

Quy tắc của chính Birge sẽ nhân $u$ với 3,61, cho 0,000137. Lựa chọn của CODATA thận trọng hơn một chút, và CODATA nói rõ đã làm gì và vì sao. Cả hai lựa chọn đều giả định mọi thí nghiệm sai theo cùng một hệ số, và không có dữ liệu nào ủng hộ điều đó. Nếu một hiệu ứng ẩn chỉ ảnh hưởng đến vài thí nghiệm, giá trị thật của $G$ có thể nằm ngoài dải.

::: example ex:cmb-g-pair (Hai giá trị xa nhau nhất của G)
BIPM-14 cho $6{,}67554$ với $u = 0{,}00016$, và JILA-18 cho $6{,}67260$ với $u = 0{,}00025$, theo đơn vị $10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}$. Hai giá trị độc lập. Kiểm tra tính tương thích của chúng, trước hết với các độ bất định đã công bố, rồi với cả hai được mở rộng theo hệ số 3,9.

*Ước lượng.* Chúng chênh nhau khoảng 0,003, còn các độ bất định vào khoảng 0,0002 và 0,0003. Hiệu bằng chừng mười lần độ bất định của nó.

*Giải.* $d = 6{,}67260 - 6{,}67554 = -0{,}00294$. Với các giá trị đã công bố, $u(d) = \sqrt{0{,}00016^2 + 0{,}00025^2} = 0{,}00029682$, nên $\zeta = -9{,}9$. Khi mở rộng cả hai, $u(d) = 3{,}9 \times 0{,}00029682 = 0{,}0011576$, và $\zeta = -2{,}54$.

*Kiểm tra.* Mở rộng cả hai $u$ theo cùng một hệ số thì $\zeta$ chia cho đúng hệ số đó: $9{,}9/3{,}9 = 2{,}5$.

*Ý nghĩa.* Ngay cả sau khi mở rộng, hai giá trị vẫn không qua phép kiểm tra của @eq:cmb-compatible. Hệ số 3,9 làm mười sáu giá trị nhất quán với giá trị trung bình của chúng, xét từng giá trị một. Nó không làm mọi cặp tương thích với nhau. Ít nhất một trong hai giá trị có một sai số mà chưa ai tìm ra.
:::

## Cộng đồng làm gì

Bỏ hai giá trị xa nhất cũng không chữa được bộ số. Mười bốn giá trị còn lại vẫn cho $R_\mathrm{B} = 2{,}61$, so với giới hạn 1,31 cho mười bốn giá trị nhất quán (@exr:cmb-g-subset). Các giá trị từ cân xoắn và các giá trị từ phương pháp khác đều tản với $R_\mathrm{B}$ gần 3,6, nên phương pháp cũng không phải toàn bộ nguyên nhân. Vì vậy cộng đồng xây các thí nghiệm mới với phương pháp khác, và làm lại các thí nghiệm cũ với những bộ phận đã thay đổi. Mười sáu giá trị là bản ghi của cuộc tìm kiếm đó. Khi tìm ra một nguyên nhân, kết quả bị nó ảnh hưởng sẽ được hiệu chính, và hệ số 3,9 sẽ nhỏ lại. Chương 12 quay lại việc tìm các sai số hệ thống.

::: check chk:cmb-big-g
1. Trung bình có trọng số của mười sáu giá trị có $u = 0{,}000038$. Tìm độ bất định chuẩn tương đối của nó, và so sánh với của CODATA.
2. Vì sao mở rộng mọi $u$ theo cùng một hệ số lại giữ nguyên trung bình có trọng số?
3. Con số nào trong mục này cho bạn biết khoảng trải của các giá trị không phải do ngẫu nhiên?
:::
