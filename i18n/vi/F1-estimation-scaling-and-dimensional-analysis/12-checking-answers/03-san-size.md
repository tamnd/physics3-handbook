---
title: Độ lớn có đúng không?
source: content/F1-estimation-scaling-and-dimensional-analysis/12-checking-answers/03-san-size.md
source_hash: "47b7bc68"
translator: agent:f1
reviewed_by: ""
---

Một kết quả có thể có đơn vị đúng, qua được mọi giới hạn, mà vẫn lớn gấp trăm lần, vì một sơ suất khi tính hay một con số sai trong dữ liệu vào. **Phép kiểm tra bậc độ lớn** so sánh kết quả với một ước lượng làm trước phép tính, bằng các phương pháp của Chương 1 và 2. Nếu hai số khớp nhau trong phạm vi một hệ số vài lần, hãy đi tiếp. Nếu chúng khác nhau một hệ số mười hay hơn, thì một trong hai số sai, và bạn phải tìm ra số nào trước khi tin vào số nào.

## Ước lượng trước

Hãy làm ước lượng trước phép tính, không phải sau, để kết quả không thể lái nó. Làm tròn mỗi dữ liệu vào còn một chữ số và nhân nhẩm.

::: example ex:san-car-energy (Năng lượng của một ô tô, kiểm tra bằng độ lớn)
Một học sinh tìm được động năng của một ô tô 1500 kg ở 100 km/h là $\frac{1}{2} \times 1500 \times 100^{2} = \qty{7.5e6}{J}$. Hãy kiểm tra độ lớn.

*Ước lượng.* 100 km/h là khoảng 30 m/s. Khi đó $\frac{1}{2} \times 1500 \times 30^{2} \approx 1000 \times 900 \approx \qty{1e6}{J}$.

*So sánh.* Kết quả bằng khoảng 8 lần ước lượng. Một dữ liệu vào không theo đơn vị SI: học sinh đặt 100 km/h vào như thể đó là 100 m/s.

*Sửa.* $v = 100/3.6 = \qty{27.8}{m/s}$, nên $E = \frac{1}{2} \times \qty{1500}{kg} \times (\qty{27.8}{m/s})^{2} = \qty{5.80e5}{J}$, trong phạm vi hệ số 2 so với ước lượng.
:::

Phép kiểm tra đơn vị của @sec:san-units cũng đã tìm ra lỗi này, nếu các đơn vị được viết ra. Phép kiểm tra độ lớn tìm ra nó ngay cả khi chúng không được viết. Hai phép kiểm tra thấy những điều khác nhau, và mỗi phép tìm ra những lỗi mà phép kia bỏ sót.

Khi kết quả và ước lượng khác nhau, hãy hỏi nên ngạc nhiên đến mức nào. Một ước lượng của Chương 1 có một hệ số bất định, thường là 3 đến 10. Một kết quả nằm ngoài hệ số đó là một điều ngạc nhiên, và một kết quả nằm ngoài nó một hệ số một nghìn là một điều ngạc nhiên lớn. Một điều ngạc nhiên lớn thường là một lỗi hơn nhiều so với một khám phá. Hãy tìm lỗi trước.

## Neutrino nhanh hơn ánh sáng

Tháng 9 năm 2011, thí nghiệm OPERA báo cáo rằng neutrino đi nhanh hơn ánh sáng [@opera2011]. Một chùm neutrino muon rời CERN, gần Geneva, và đi xuyên qua đá của Trái Đất tới máy dò OPERA dưới núi Gran Sasso ở Ý. Đường đi chạy theo một đường thẳng, dưới mặt đất, dài $\qty{730534.61}{m}$ (@fig:san-opera). Các neutrino tới sớm hơn $(60.7 \pm 6.9 \pm 7.4)$ ns so với thời gian ánh sáng cần để đi cùng quãng đường đó [@opera2011]. Độ bất định thứ nhất đến từ số sự kiện đếm được, còn độ bất định thứ hai từ hệ thống đo thời gian.

::: figure fig:san-opera {fig=f1-12-opera width=1}
Đường đi của các neutrino của OPERA từ CERN tới phòng thí nghiệm Gran Sasso, một đường thẳng dài 730,5 km xuyên qua Trái Đất, theo @opera2012. Đường cong là mặt đất, vẽ đúng tỉ lệ dọc theo đường đi và kéo giãn 10 lần theo độ cao. Ở giữa, đường đi nằm sâu 10,5 km dưới mặt đất.
:::

::: example ex:san-opera-size (Nhanh hơn $c$ bao nhiêu?)
Tìm $(v - c)/c$ từ việc tới sớm 60,7 ns trên 730,5 km.

*Thời gian của ánh sáng.* $t_c = L/c = \qty{730534.61}{m}/\const{c} = \qty{2.4368}{ms}$.

*Tỉ số.* Các neutrino mất $t_c - \delta t$. Tốc độ của chúng là $v = L/(t_c - \delta t)$, nên
$$ \frac{v - c}{c} = \frac{\delta t}{t_c - \delta t} \approx \frac{\delta t}{t_c} = \frac{\qty{60.7e-9}{s}}{\qty{2.4368e-3}{s}} = 2.5 \times 10^{-5} . $$ {#eq:san-opera-ratio}

*Kiểm tra.* $\delta t$ bằng 25 phần triệu của $t_c$, nên phép gần đúng làm thay đổi kết quả 25 phần triệu của chính nó. Bài báo cho $(2.48 \pm 0.28 \pm 0.30) \times 10^{-5}$ [@opera2011].
:::

Kết quả bằng 6 lần độ bất định của nó, và bài báo gọi nó là một dị thường [@opera2011]. Độ lớn của nó có phải là một điều ngạc nhiên không? Thuyết tương đối, đã được kiểm nghiệm theo nhiều cách trong một thế kỉ, nói rằng không gì có khối lượng đi nhanh hơn ánh sáng. Riêng điều đó đã làm cho tuyên bố trở thành một điều ngạc nhiên lớn. Nhưng còn có một phép kiểm tra thuộc loại khác, từ một ngôi sao.

## Một phép kiểm tra từ một siêu tân tinh

Ngày 23 tháng 2 năm 1987, một ngôi sao nổ trong Đám Mây Magellan Lớn, một thiên hà nhỏ gần thiên hà của chúng ta. Hai máy dò đặt trong hầm mỏ, Kamiokande II ở Nhật Bản và IMB ở Hoa Kỳ, bắt được một loạt neutrino từ nó. Kamiokande II thấy 11 sự kiện trong 13 s, lúc 7:35:35 UT [@hirata1987], và IMB thấy 8 sự kiện trong 6 s vào cùng lúc đó [@bionta1987]. Ánh sáng của vụ nổ được thấy muộn hơn. Những tấm ảnh sớm nhất cho thấy nó trong báo cáo đầu tiên về siêu tân tinh được chụp ở Siding Spring, Úc, vào ngày 23,443 tháng 2 UT [@kunkel1987], tức 10:38 UT. Đó là khoảng 3,0 h sau các neutrino. Đám Mây Magellan Lớn cách chúng ta $49.59$ kpc [@pietrzynski2019], nên ánh sáng mất khoảng 162 000 năm để tới chúng ta. Các neutrino và ánh sáng đã chạy đua trong 162 000 năm và tới nơi cách nhau chỉ vài giờ.

::: example ex:san-sn1987a-bound (Cận từ SN 1987A)
Đặt cận cho $|v - c|/c$ của các neutrino của SN 1987A. Sau đó tìm xem các neutrino sẽ tới trước ánh sáng bao lâu nếu chúng có tốc độ của OPERA.

*Cận.* Trong thời gian $T$ ánh sáng đi, một tốc độ khác $c$ một phần $\epsilon$ làm lệch thời điểm tới khoảng $\epsilon T$. Các neutrino và ánh sáng rời ngôi sao cách nhau vài giờ, nên $|\epsilon| T$ nhiều nhất là vài giờ. Với $T = 162\,000$ năm $= \qty{1.42e9}{h}$,
$$ |\epsilon| \lesssim \frac{\qty{3}{h}}{\qty{1.42e9}{h}} = 2 \times 10^{-9} . $$ {#eq:san-sn-bound}
Bài báo OPERA cho cùng cận đó, $|v - c|/c < 2 \times 10^{-9}$ [@opera2012].

*Ở tốc độ của OPERA.* $\epsilon T = 2.48 \times 10^{-5} \times 162\,000\ \text{năm} = 4.0$ năm. Các neutrino sẽ tới trước ánh sáng bốn năm, vào năm 1983.

*Kiểm tra.* Hai giá trị của $\epsilon$ khác nhau một hệ số $10^{4}$. @fig:san-bounds đặt chúng trên cùng một trục.
:::

::: figure fig:san-bounds {fig=f1-12-bounds width=1 interactive=san-neutrino-lead}
Phần $|v - c|/c$ mà tốc độ của neutrino khác $c$, trên cùng một trục logarit. Tuyên bố đầu tiên của OPERA năm 2011 là $2.48 \times 10^{-5}$ [@opera2011]. Kết quả đã sửa năm 2012 là $(2.7 \pm 4.6) \times 10^{-6}$, với hai độ bất định gộp lại [@opera2012], và vạch của nó kéo xuống tới không. Cận từ SN 1987A là $2 \times 10^{-9}$, và vùng tô bóng phía trên nó bị loại trừ.
:::

Phép kiểm tra mạnh, nhưng nó không phải là một chứng minh. Các neutrino của siêu tân tinh có năng lượng khoảng 10 MeV, còn các neutrino của OPERA khoảng 17 GeV, lớn hơn gần 2000 lần [@opera2012]. Một tốc độ tăng theo năng lượng về nguyên tắc có thể qua được phép thử thứ nhất mà không qua được phép thử thứ hai. Vậy cận không giải quyết được câu hỏi. Nó nói điều ngạc nhiên lớn đến mức nào. Một tuyên bố cần một ngoại lệ một hệ số $10^{4}$ đối với một cận thì cần bằng chứng mạnh.

## Sợi cáp lỏng

Lỗi được tìm thấy ở phần cứng. Từ tháng 12 năm 2011 đến tháng 2 năm 2012, nhóm nghiên cứu kiểm tra lại hệ thống đo thời gian của họ. Tín hiệu thời gian của một đồng hồ GPS tới đồng hồ chủ của máy dò qua một sợi quang dài 8,3 km, và độ trễ của nó lớn hơn 73,2 ns so với năm 2006 và 2007. Một cáp quang đã không được nối đúng cách, nên ít ánh sáng hơn tới được bộ thu, và tín hiệu tới muộn [@opera2012]. Một đồng hồ chạy muộn làm các neutrino có vẻ tới sớm. Một lỗi thứ hai, một bộ dao động chạy nhanh 0,124 phần triệu, đẩy theo hướng ngược lại. Khi sửa cả hai lỗi, các neutrino tới sớm $(6.5 \pm 7.4\ ^{+8.3}_{-8.0})$ ns, tức bằng không trong phạm vi độ bất định [@opera2012]. Trong khi đó ICARUS, một máy dò thứ hai trong cùng phòng thí nghiệm, đo thời gian của 7 neutrino từ một chùm mới gồm các xung ngắn từ CERN. Thời gian của chúng khớp với tốc độ ánh sáng [@antonello2012].

Bài báo năm 2011 không tuyên bố một khám phá. Nó cho dị thường cùng với cả hai độ bất định và các phép kiểm tra thời gian đã làm, và các nhóm khác có thể thử nó. Đó là cách báo cáo một điều ngạc nhiên.

- Cho kết quả cùng với mọi độ bất định của nó, và nói bạn đã làm những phép kiểm tra nào.
- So sánh nó với điều đã biết, và nói sự khác biệt lớn đến mức nào.
- Đề nghị một phép thử độc lập, bởi một nhóm khác với thiết bị khác.

::: check chk:san-size
1. Một học sinh tìm được rằng một người 70 kg leo 3 m cầu thang thì tăng $\qty{2.1e5}{J}$ thế năng. Hãy ước lượng nhẩm năng lượng đó và tìm lỗi.
2. Ánh sáng từ Mặt Trời mất 500 s để tới Trái Đất. Nếu một hạt nhanh hơn ánh sáng một phần $10^{-5}$, nó sẽ tới trước bao lâu?
3. Vì sao khi một kết quả khác xa mọi điều đã biết thì nên tìm lỗi trước là đúng?
:::
