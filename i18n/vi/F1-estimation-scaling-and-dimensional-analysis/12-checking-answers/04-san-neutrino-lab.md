---
title: "Thí nghiệm: neutrino nhanh đến đâu?"
source: content/F1-estimation-scaling-and-dimensional-analysis/12-checking-answers/04-san-neutrino-lab.md
source_hash: "6e7f5f83"
translator: agent:f1
reviewed_by: ""
---

@sec:san-size đã đặt cận cho tốc độ của các neutrino của SN 1987A bằng hai thời điểm, thời điểm của loạt neutrino và thời điểm của những tấm ảnh đầu tiên. Trong thí nghiệm này bạn lấy chính các sự kiện từ những bảng đã công bố và đặt chúng trên cùng một trục thời gian. Bạn tìm được hai cận. Cận thứ nhất là cho phần $(v - c)/c$ của các neutrino. Cận thứ hai là cho mức mà phần đó có thể thay đổi từ một neutrino năng lượng thấp tới một neutrino năng lượng cao, mối nghi ngờ ở cuối @sec:san-size.

::: lab lab:san-neutrino-speed (Neutrino nhanh đến đâu?) {kind=data data=sn1987a-neutrinos}
*Mục tiêu.* Từ thời điểm và năng lượng của các neutrino của SN 1987A, đặt cận cho $(v - c)/c$ của các neutrino khoảng 10 MeV, và đặt cận cho sự thay đổi của nó giữa năng lượng thấp nhất và cao nhất của loạt neutrino.

*Dữ liệu.* Bộ dữ liệu `sn1987a-neutrinos` có một hàng cho mỗi sự kiện: 16 sự kiện của Kamiokande II và 8 của IMB [@hirata1988; @bratton1988]. Mỗi hàng cho thời điểm tính từ sự kiện đầu tiên của cùng máy dò, năng lượng với sai số của nó, và một cờ cho các sự kiện mà hai nhóm coi là nền. Các bảng được chép từ @fiorillo2023 và được đối chiếu với @loredo2002. Năng lượng là năng lượng của electron hoặc positron mà neutrino tạo ra trong nước, nhỏ hơn năng lượng của neutrino một chút.

*Các bước.*

1. Đọc tệp và bỏ đi 5 hàng có cờ nền. Đếm các sự kiện của mỗi máy dò, và tìm thời điểm của sự kiện cuối cùng cùng năng lượng thấp nhất và cao nhất.
2. Vẽ năng lượng của mỗi sự kiện theo thời điểm của nó cho cả hai máy dò trên cùng một đồ thị, như trong @fig:san-sn-events.
3. Đặt đồng hồ. Sự kiện đầu tiên của IMB tới lúc 7:35:41,37 UT [@fiorillo2023]. Đồng hồ của Kamiokande II có độ bất định khoảng một phút [@hirata1987], nên hãy dùng thời điểm của IMB cho loạt neutrino.
4. Những tấm ảnh sớm nhất cho thấy siêu tân tinh được chụp vào ngày 23,443 tháng 2 UT [@kunkel1987]. Viết thời điểm này theo giờ và phút, và tìm khoảng thời gian $\Delta t$ từ neutrino đầu tiên tới ánh sáng.
5. Ánh sáng mất thời gian $T = \qty{5.10e12}{s}$ để đi từ Đám Mây Magellan Lớn, từ khoảng cách 49,59 kpc của nó [@pietrzynski2019]. Đặt cận cho $\epsilon = (v - c)/c$ từ $\Delta t$ và $T$, và ghi lại những gì bạn giả định.
6. Đặt cận cho hiệu của $\epsilon$ giữa năng lượng thấp nhất và cao nhất từ khoảng thời gian mà các sự kiện của một máy dò tới.
7. So sánh cả hai cận với $2.48 \times 10^{-5}$ của OPERA năm 2011.
:::

::: figure fig:san-sn-events {fig=f1-12-sn-events width=1}
Năng lượng của mỗi sự kiện neutrino của SN 1987A theo thời điểm của nó tính từ sự kiện đầu tiên của cùng máy dò, với một vạch sai số của năng lượng. Các chấm đặc là các sự kiện của Kamiokande II, và các vòng tròn rỗng là các sự kiện của IMB. Các vòng tròn nhỏ màu xám là năm sự kiện của Kamiokande II mà nhóm coi là nền. 19 sự kiện còn lại tới trong vòng 12,4 s, với năng lượng từ 7,5 MeV tới 39 MeV. Dữ liệu của @hirata1988 và @bratton1988, như được in trong @fiorillo2023.
:::

## Phân tích

Không kể nền, Kamiokande II có 11 sự kiện trong 12,44 s, với năng lượng từ 7,5 MeV tới 35,4 MeV. IMB có 8 sự kiện trong 5,58 s, từ 19 MeV tới 39 MeV. @fig:san-sn-events cho thấy cả hai. Các sự kiện của IMB có năng lượng cao hơn, vì IMB có ngưỡng năng lượng cao hơn Kamiokande II [@fiorillo2023].

*Cận từ ánh sáng.* 23,443 ngày là 10,63 h sau nửa đêm, tức 10:38 UT. Khoảng thời gian từ neutrino đầu tiên tới những tấm ảnh là
$$ \Delta t = \text{10:37:55} - \text{7:35:41} = \qty{3.04}{h} = \qty{1.09e4}{s} . $$
Ánh sáng có thể đã tới sớm hơn một chút trước khi được chụp, nên 3,04 h là mức lớn nhất mà các neutrino có thể đi trước. Giả sử các neutrino và ánh sáng rời ngôi sao vào khoảng cùng lúc, trong vòng vài giờ. Khi đó
$$ |\epsilon| \lesssim \frac{\Delta t}{T} = \frac{\qty{1.09e4}{s}}{\qty{5.10e12}{s}} = 2.1 \times 10^{-9} , $$ {#eq:san-lab-light}
cận của @eq:san-sn-bound.

*Cận từ độ trải.* Giả sử $\epsilon$ phụ thuộc vào năng lượng. Khi đó hai neutrino rời ngôi sao cùng nhau sẽ tới cách nhau một khoảng bằng hiệu các $\epsilon$ của chúng nhân với $T$. 11 sự kiện của Kamiokande II, từ 7,5 MeV tới 35,4 MeV, đều tới trong vòng 12,44 s. Trừ khi ngôi sao phát chúng ra theo một thứ tự vừa đúng để che đi độ trễ,
$$ |\epsilon(\qty{35.4}{MeV}) - \epsilon(\qty{7.5}{MeV})| \lesssim \frac{\qty{12.44}{s}}{\qty{5.10e12}{s}} = 2.4 \times 10^{-12} . $$ {#eq:san-lab-spread}
Cận này nhỏ hơn cận từ ánh sáng một nghìn lần, và nó hoàn toàn không cần thời điểm của ánh sáng. Tuy vậy nó kiểm tra một điều khác: không phải neutrino có nhanh hơn ánh sáng hay không, mà là các neutrino có năng lượng khác nhau có tốc độ khác nhau hay không.

*So với OPERA.* Một neutrino 10 MeV với tốc độ của OPERA sẽ tới sớm $2.48 \times 10^{-5} \times \qty{5.10e12}{s}$, tức 4,0 năm. Thay vào đó, giả sử $\epsilon$ tăng tỉ lệ với năng lượng, từ $2.48 \times 10^{-5}$ ở 17 GeV. Khi đó một neutrino 35,4 MeV có $\epsilon = 5.2 \times 10^{-8}$, và một neutrino 7,5 MeV có $1.1 \times 10^{-8}$. Hai neutrino này sẽ tới cách nhau $(5.2 - 1.1) \times 10^{-8} \times \qty{5.10e12}{s} = \qty{2.1e5}{s}$, khoảng 58 giờ. Loạt neutrino kéo dài 12 s. Vậy một tốc độ tỉ lệ với năng lượng không qua được cả hai phép thử, ánh sáng và độ trải.

## Điều dữ liệu không thể nói

Cận của @eq:san-lab-light dựa vào thời điểm ánh sáng rời ngôi sao. Các neutrino rời lõi lúc xảy ra sự sụp đổ, còn ánh sáng rời bề mặt muộn hơn, khi vụ nổ tới đó. Cận chỉ dùng điều là hai thời điểm khác nhau vài giờ, không dùng một mô hình của ngôi sao.

Cả hai cận đều đúng cho các neutrino từ 7,5 MeV tới 39 MeV, phần lớn là phản neutrino electron. OPERA dùng các neutrino muon khoảng 17 GeV. Giữa hai bên là một hệ số 500 về năng lượng mà loạt neutrino không kiểm tra. Độ trải loại trừ một tốc độ tỉ lệ với năng lượng, và @exr:san-lab-square kiểm tra một tốc độ tỉ lệ với bình phương của nó.

Dữ liệu ít. 19 sự kiện không thể cho thấy một xu hướng nhỏ của thời điểm theo năng lượng. @exr:san-lab-order hỏi các sự kiện có năng lượng cao có tới trước hay không.

::: check chk:san-neutrino-lab
1. Một máy dò thấy neutrino đầu tiên của một siêu tân tinh lúc 2:10 UT, và tấm ảnh đầu tiên cho thấy ngôi sao được chụp lúc 5:40 UT. Ánh sáng đã đi 30 000 năm. Đặt cận cho $|v - c|/c$.
2. Các sự kiện của một máy dò, từ 10 MeV tới 40 MeV, tới trong vòng 5 s sau 30 000 năm. Đặt cận cho hiệu của $(v - c)/c$ giữa hai năng lượng.
3. Vì sao cận từ độ trải không cần thời điểm của ánh sáng?
:::
