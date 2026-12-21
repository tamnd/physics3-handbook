---
title: "Thực hành: công của một dây chun"
source: content/F3-mathematical-methods-for-physics-i/03-integrals/07-itg-rubber-band-lab.md
source_hash: "6a1875e2"
translator: agent
reviewed_by: ""
---

Phần mở đầu của chương đã hỏi cần bao nhiêu công để kéo giãn một dây chun, khi lực của nó không theo một định luật đơn giản nào. Bài thực hành này trả lời bằng một cái cân nhà bếp, một chai nước và một cây thước. Bạn chất tải lên dây chun theo từng bước và đọc độ giãn của nó ở mỗi bước, trên đường lên và một lần nữa trên đường xuống. Rồi bạn cộng các dải dưới hai đường cong bằng quy tắc hình thang của @sec:itg-numerical. Hai công khác nhau: dây chun trả lại ít hơn nó nhận, và hiệu số là diện tích của vòng giữa hai đường cong. @fig:itg-lab-setup cho thấy cách bố trí.

::: figure fig:itg-lab-setup {fig=f3-03-lab-setup width=1}
(a) Dây chun treo trên một cái móc, với một chai nhựa trên một móc làm từ kẹp giấy ở đầu dưới của nó. Một dải băng dính ở đáy dây chun là vạch đánh dấu, và một cây thước dán thẳng đứng bên cạnh đọc vạch so với số không của thước, là vị trí khi không có tải. Một cái khăn trải trên sàn bên dưới. (b) Cái cân nhà bếp, đã chỉnh về không với chai rỗng đặt trên đó, trong khi nước được rót vào tới bước kế tiếp \qty{200}{g}.
:::

::: lab lab:itg-rubber-band (Công của một dây chun) {kind=home kit=kitchen}
*Mục tiêu.* Đo lực tác dụng lên một dây chun theo độ giãn của nó, khi tải tăng từ 0 đến \qty{1.60}{kg} rồi giảm trở lại. Tính công thực hiện lên dây chun trên đường lên và công nó trả lại trên đường xuống, mỗi công với độ bất định của nó, và năng lượng mất đi trong một chu trình.

*Dụng cụ.* Một dây chun bản rộng, loại dùng để buộc một bó rau. Một cái cân nhà bếp đọc tới \qty{1}{g}. Một chai nhựa \qty{2}{L} có nắp, và một bình nước. Một cái kẹp giấy lớn uốn thành móc chữ S, một cái móc hoặc một cái chốt chắc để treo dây chun, một cây thước \qty{1}{m}, băng dính và một cái khăn.

*Các bước.*

1. Treo dây chun lên móc, và treo chai rỗng vào đầu dưới của nó bằng móc chữ S, dưới vành ở cổ chai. Quấn một dải băng dính quanh đáy dây chun làm vạch đánh dấu, và dán cây thước thẳng đứng bên cạnh, sao cho vạch nằm ở số không của thước. Lấy đây làm mức không của tải: khối lượng của chai rỗng và cái kẹp, khoảng \qty{40}{g}, ở trên dây chun trong mọi số đọc.
2. Tháo chai ra, đặt nó lên cân và chỉnh cân về không. Rót vào \qty{200}{g} nước, đậy nắp chai và treo nó lại vào dây chun.
3. Đợi \qty{30}{s}, vì cao su còn tiếp tục giãn một lúc sau mỗi lần đổi tải. Rồi đọc vạch trên thước, tới milimét, với mắt ngang tầm vạch.
4. Lặp lại các bước 2 và 3 theo từng bước \qty{200}{g}, tới \qty{1600}{g}.
5. Ở đỉnh, đọc một lần và dùng số đọc đó cho cả hai đường cong. Rồi đổ nước ra theo từng bước \qty{200}{g}, kiểm tra mỗi bước trên cân, và đọc vạch sau \qty{30}{s} mỗi lần, cho tới chai rỗng.
6. Lực ở mỗi bước là $F = mg$, với $m$ là khối lượng của nước và $g = \const{g}$. Tính công trên đường lên và trên đường xuống bằng quy tắc hình thang.

Hãy đọc mỗi bước sau cùng một khoảng thời gian kể từ lúc đổi tải. Dây chun bị rão, và một số đọc lấy muộn cho độ giãn lớn hơn một số đọc lấy sớm.

::: safety
Một dây chun bị kéo giãn tích trữ năng lượng, và nếu nó đứt hoặc tuột khỏi móc thì nó bật lại rất mạnh. Hãy đeo kính, giữ mặt ra khỏi đường thẳng của dây chun, và đừng cúi người qua nó để đọc vạch. Đừng chất tải lên dây chun quá các bước của bài thực hành, và hãy bỏ một dây chun có vết nứt. Đặt cái khăn dưới chai, giữ nắp đậy, và giữ chân ra khỏi phía dưới chai.
:::
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc của mục này là số đọc mô phỏng, không phải một phép đo: một bộ số được đặt ra để minh họa cách phân tích. Hãy tự làm các lần đo và dùng số của chính bạn.

| $m$ (kg) | $F$ (N) | $x$ lên (cm) | $x$ xuống (cm) |
| --- | --- | --- | --- |
| 0 | 0 | 0 | 1,0 |
| 0,20 | 1,962 | 2,4 | 5,0 |
| 0,40 | 3,924 | 6,1 | 9,4 |
| 0,60 | 5,886 | 10,2 | 13,6 |
| 0,80 | 7,848 | 14,0 | 17,0 |
| 1,00 | 9,810 | 17,3 | 19,8 |
| 1,20 | 11,772 | 20,0 | 22,0 |
| 1,40 | 13,734 | 22,2 | 23,4 |
| 1,60 | 15,696 | 24,0 | 24,0 |

*Công đưa vào.* Các độ giãn có các bước không đều, nhưng các lực có các bước đều, $h = \qty{1.962}{N}$. Vậy hãy cộng các dải theo trục lực. Diện tích giữa đường cong và trục lực là $\int x\,\mathrm{d}F$, và hình chữ nhật $F_8 x_8$ tách thành diện tích này và công: $W = F_8 x_8 - \int_0^{F_8} x\,\mathrm{d}F$, một trường hợp của tích phân từng phần, @eq:itg-parts. Theo @eq:itg-trapezoid,
$$ \int_0^{F_8} x\,\mathrm{d}F \approx h\Bigl( \tfrac12 x_0 + x_1 + \dots + x_7 + \tfrac12 x_8 \Bigr) = (\qty{1.962}{N})(\qty{1.042}{m}) = \qty{2.0444}{J} , $$
vì tổng trong ngoặc là $0 + 92{,}2 + 12{,}0 = \qty{104.2}{cm}$. Với $F_8 x_8 = (\qty{15.696}{N})(\qty{0.240}{m}) = \qty{3.76704}{J}$, công thực hiện lên dây chun là $W_\text{in} = \qty{1.7226}{J}$. Đây là cùng một tổng như các dải dọc theo trục độ giãn, @fig:itg-opening b, theo một thứ tự khác.

*Công lấy ra.* Trên đường xuống, dây chun bắt đầu ở $x_8$ và kết thúc ở $x_0 = \qty{1.0}{cm}$, nơi lực bằng không. Tổng trong ngoặc là $0{,}5 + 110{,}2 + 12{,}0 = \qty{122.7}{cm}$, nên dây chun trả lại $W_\text{out} = \qty{3.76704}{J} - (\qty{1.962}{N})(\qty{1.227}{m}) = \qty{1.3597}{J}$.

*Phần mất đi.* Hiệu của hai công là diện tích của vòng, bằng $h$ nhân với hiệu của hai tổng trong ngoặc: $(\qty{1.962}{N})(\qty{0.185}{m}) = \qty{0.3630}{J}$. Dây chun mất 21,1 phần trăm công thực hiện lên nó trong một chu trình (@fig:itg-lab-results). Năng lượng không biến mất: nó làm ấm cao su, và @exr:itg-lab-heat tìm xem ấm lên bao nhiêu.

*Độ bất định.* Mỗi độ giãn được đọc tới khoảng \qty{1}{mm}, và mỗi số đọc đi vào công với trọng số riêng của nó. Trong $W_\text{in}$, các số đọc từ $x_1$ đến $x_7$ có trọng số $-h$, $x_0$ có $-h/2$, và $x_8$ có $F_8 - h/2 = \qty{14.715}{N}$. Với các sai số độc lập \qty{1}{mm}, độ bất định là
$$ \sigma_W = (\qty{0.001}{m})\sqrt{14.715^2 + 7 \times 1.962^2 + 0.981^2}\ \mathrm{N} = \qty{0.016}{J} , $$
và $W_\text{in} = \qty{1.723(16)}{J}$, $W_\text{out} = \qty{1.360(16)}{J}$. Số đọc ở đỉnh chiếm phần lớn: nó mang cả hình chữ nhật $F_8 x_8$. Phần mất đi dùng số đọc ở đỉnh một lần cho cả hai đường cong, nên nó triệt tiêu, và 14 số đọc khác với trọng số $\pm h$ cùng hai số đọc có trọng số $\pm h/2$ cho $\sigma = (\qty{1.962}{N})(\qty{0.001}{m})\sqrt{14 + 0{,}5} = \qty{0.0075}{J}$. Phần mất đi \qty{0.3630}{J} lớn gấp 48 lần độ bất định của nó: nó có thật. Khối lượng của nước, biết tới \qty{1}{g} trong \qty{200}{g}, góp thêm ít hơn nhiều.

*Quy tắc.* Quy tắc hình thang ở đây có đủ tốt không? Quy tắc Simpson trên cùng các số đọc có các trọng số 1; 4; 2; ...; 4; 1 chia cho 3. Nó cho tổng trong ngoặc \qty{104.2}{cm} trên đường lên, bằng với quy tắc hình thang, và \qty{123.0}{cm} trên đường xuống, nên $W_\text{out} = \qty{1.3538}{J}$. Hai quy tắc khác nhau \qty{0.006}{J}, nhỏ hơn độ bất định của các số đọc. Thêm số đọc sẽ có ích hơn một quy tắc tốt hơn.

::: figure fig:itg-lab-results {fig=f3-03-lab-results width=1}
Số đọc mô phỏng của @lab:itg-rubber-band. (a) Lực theo độ giãn trên đường lên (chấm đặc) và trên đường xuống (vòng tròn rỗng), nối với nhau bằng các đoạn thẳng; vòng giữa hai đường được tô màu. (b) Tám dải của vòng giữa các tải kề nhau, mỗi dải có chiều cao $h$ theo trục lực: diện tích của chúng dưới dạng các cột theo lực ở giữa dải. Tổng của chúng là \qty{0.363}{J}, và phần rộng nhất của vòng nằm giữa 3,9 và \qty{7.8}{N}.
:::

*Bài thực hành cho thấy gì.* Một lò xo tuân theo định luật Hooke sẽ cần $\tfrac12 F_8 x_8 = \qty{1.8835}{J}$ cho cùng lực cuối và độ giãn cuối, nhiều hơn 9,3 phần trăm so với công dây chun nhận. Dây chun mềm hơn ở giữa quãng giãn và cứng hơn ở gần cuối, nên phần lớn đường cong của nó nằm dưới đoạn thẳng từ gốc tọa độ đến số đọc ở đỉnh. Không cần một công thức nào cho công: quy tắc hình thang trên các số đọc cho ra nó, với một độ bất định đến từ các số đọc. Dây chun còn khác một lò xo ở một điểm thứ hai. Nó trả lại ít công hơn nó nhận, và vòng cho biết ít hơn bao nhiêu. @exr:itg-lab-uncertainty hỏi cách làm phép đo tốt hơn.
