---
title: Các cận và trung bình nhân
source: content/F1-estimation-scaling-and-dimensional-analysis/01-fermi-problems/03-fer-bounds.md
source_hash: "3eee526b"
translator: agent:f1
reviewed_by: ""
---

Bước thứ ba đòi một con số mà bạn không biết. Phần lớn mọi người thấy khó cho một con số cho một thừa số như vậy, nhưng dễ cho hai con số. "Bao nhiêu hộ trong một trăm hộ có đàn piano?" không có câu trả lời sẵn. "Có nhiều hơn một hộ trong một trăm hộ không? Có nhiều hơn một hộ trong hai hộ không?" thì có. Câu trả lời thứ nhất là có, và câu thứ hai là không. Vậy thừa số nằm giữa hai cận, và câu hỏi tiếp theo là lấy con số nào giữa chúng.

## Những cận mà bạn bảo vệ được

Một cận là tốt khi bạn đưa ra được một lí do cho nó. Tỉ lệ hộ có đàn piano lớn hơn một trong 30, vì bạn biết vài người có đàn piano và bạn bè của bạn không phải là một mẫu bất thường. Nó nhỏ hơn một trong 10, vì trong phần lớn các nhóm mười hộ mà bạn biết, không ai chơi đàn. Mỗi cận đến từ một hình dung, không đến từ một cảm giác.

Hãy làm cho khoảng trung thực. Một khoảng quá hẹp là một lần đoán quá chắc chắn về chính nó, và ước lượng sẽ trượt thường xuyên hơn nó nói. Một khoảng quá rộng che giấu những gì bạn biết. Trong chương này, một khoảng là khoảng mà bạn dám cược hai ăn một: giá trị thật có khả năng nằm trong nó gấp hai lần khả năng nằm ngoài nó. @sec:fer-errors-cancel dùng lựa chọn này để cho một con số cụ thể về độ bất định của đáp số.

Khi bạn hoàn toàn không có ý niệm gì, hãy đặt câu hỏi theo các lũy thừa của mười. Số sợi tóc trên một đầu có lớn hơn 1000 không? Có: một mảng da nhỏ một xentimét vuông có hơn mười sợi tóc. Nó có lớn hơn một triệu không? Không: chúng không thể vừa. Mỗi câu hỏi thu hẹp khoảng, và sau vài câu khoảng chỉ còn một hệ số mười hoặc nhỏ hơn.

## Điểm giữa của hai cận

Lấy hai cận 10 và 1000. Điểm giữa xét như những con số là trung bình cộng, $(10 + 1000)/2 = 505$. Nhưng 505 bằng 50 lần cận dưới và chỉ bằng một nửa cận trên. Nếu giá trị thật gần cận dưới, giá trị đoán 505 sai một hệ số 50. Nếu nó gần cận trên, giá trị đoán sai một hệ số 2. Đó không phải là điểm giữa theo nghĩa có giá trị cho một tích.

Với một thừa số trong một tích, cái có giá trị là tỉ số giữa giá trị đoán và giá trị thật, không phải hiệu của chúng. Một giá trị đoán lớn gấp hai lần và một giá trị đoán nhỏ hơn hai lần là tệ như nhau. Điểm giữa theo nghĩa này là con số cách mỗi cận cùng một hệ số. Với 10 và 1000, nó là 100: gấp mười lần cận dưới, và bằng một phần mười cận trên.

**Ước lượng bằng trung bình nhân** của một đại lượng dương có cận dưới $a$ và cận trên $b$ là
$$ x = \sqrt{a b} . $$ {#eq:fer-geomean}
Nó cách mỗi cận cùng một hệ số $\sqrt{b/a}$: $x/a = b/x = \sqrt{b/a}$. Quy tắc cần $a > 0$ và $b > 0$. Nó dành cho một đại lượng chỉ có thể dương, như một số đếm, một độ dài hay một khoảng thời gian, và có hai cận khác nhau một hệ số thay vì một tổng.

Trên thang logarit, trung bình nhân là điểm giữa. Lấy logarit của @eq:fer-geomean:
$$ \ln x = \tfrac12 (\ln a + \ln b) . $$ {#eq:fer-geomean-log}
Vậy $\ln x$ là trung bình cộng của $\ln a$ và $\ln b$, và trên một trục có độ dài bằng nhau cho các tỉ số bằng nhau, $x$ nằm ở chính giữa $a$ và $b$. @fig:fer-bounds-axes cho thấy hai giá trị trung bình của 10 và 1000 trên một trục tuyến tính và trên một trục logarit.

::: figure fig:fer-bounds-axes {fig=f1-01-bounds-axes width=0.8 interactive=fer-geomean}
Hai cận 10 và 1000 và hai giá trị trung bình của chúng. (a) Trên một trục tuyến tính, trung bình cộng, 505, ở giữa, và trung bình nhân, 100, ở gần cận dưới. (b) Trên một trục logarit, nơi mỗi hệ số mười có cùng một độ dài, trung bình nhân ở giữa, và trung bình cộng ở gần cận trên.
:::

Trung bình nhân luôn nằm giữa hai cận, và nó không bao giờ lớn hơn trung bình cộng: $\sqrt{ab} \le (a + b)/2$, dấu bằng chỉ xảy ra khi $a = b$. Chứng minh chỉ có một dòng: $(a + b)/2 - \sqrt{ab} = (\sqrt b - \sqrt a)^2/2 \ge 0$. Khi hai cận gần nhau, hai giá trị trung bình cũng gần nhau. Với hai cận cách nhau một hệ số 2, chúng khác nhau 6 %, mức mà không ước lượng Fermi nào thấy được. Với hai cận cách nhau một hệ số 100, trung bình cộng bằng 5 lần trung bình nhân.

Trong @ex:fer-tuners, tỉ lệ hộ có đàn piano có hai cận $1/30$ và $1/10$. Trung bình cộng là $0.0667$ và trung bình nhân là $0.0577$. Chúng khác nhau 16 %, nên ở đó lựa chọn không quan trọng lắm. Nó quan trọng với các thừa số có hai cận cách xa nhau, và nó quan trọng nhất khi bạn bắt đầu với một khoảng tính bằng các lũy thừa của mười.

## Không dùng máy tính

Trung bình nhân của hai lũy thừa của mười là lũy thừa của mười nằm ở chính giữa chúng: $\sqrt{10^{2} \times 10^{6}} = 10^{4}$. Khi tổng các số mũ là một số lẻ, trước hết hãy viết một cận với một thừa số 10. Với $10^{1}$ và $10^{4}$, tích là $10^{5} = 10 \times 10^{4}$, và căn bậc hai của nó là $\sqrt{10} \times 10^{2} \approx 3 \times 10^{2}$. Với các số có hệ số, hãy lấy căn của các hệ số và của các lũy thừa riêng rẽ: $\sqrt{(2 \times 10^{3}) \times (8 \times 10^{5})} = \sqrt{16} \times 10^{4} = 4 \times 10^{4}$.

::: example ex:fer-hairs (Số sợi tóc trên đầu)
Ước lượng số sợi tóc trên đầu của một người lớn có mái tóc dày đủ.

*Tách.* Số sợi tóc bằng diện tích da đầu nhân số sợi tóc trên mỗi xentimét vuông: $N = A D$.

*Đoán.* Da đầu chiếm khoảng một nửa phần da của đầu phía trên hai tai. Diện tích của nó nằm giữa $\qty{400}{cm^2}$ và $\qty{600}{cm^2}$, nên
$$ A = \sqrt{\qty{400}{cm^2} \times \qty{600}{cm^2}} = \qty{490}{cm^2} . $$
Hãy rẽ tóc và nhìn da qua một chiếc gương. Các sợi tóc cách nhau nhỏ hơn 1 mm và lớn hơn 0,5 mm, nên một xentimét vuông chứa 100 đến 400 sợi tóc:
$$ D = \sqrt{\qty{100}{cm^{-2}} \times \qty{400}{cm^{-2}}} = \qty{200}{cm^{-2}} . $$
*Nhân.*
$$ N = A D = 9.8 \times 10^{4} . $$
*Kiểm tra đơn vị.* Xentimét vuông nhân số sợi tóc trên mỗi xentimét vuông cho số sợi tóc. Giá trị thường được nêu cho một người lớn là khoảng $10^{5}$ sợi tóc, nhiều hơn với tóc vàng nhạt và ít hơn với tóc đỏ. Ước lượng khớp trong phạm vi vài phần trăm, và đó là may mắn: hệ số bất định của nó khoảng 2.
:::

Khoảng cách giữa các sợi tóc từ 0,5 mm đến 1 mm là một khoảng một hệ số 2. Nó cho một khoảng một hệ số 4 của $D$, vì $D$ bằng một chia cho bình phương của khoảng cách. Một giá trị đoán của một độ dài đi vào một thừa số dưới dạng bình phương làm khoảng của nó gấp đôi trên thang logarit. Đó là hiệu ứng mà cây B của @ex:fer-city-water đã cho thấy với đường kính của một ống.

::: check chk:fer-bounds
1. Tìm trung bình nhân của 3 và 300, và của $2 \times 10^{2}$ và $5 \times 10^{4}$, không dùng máy tính.
2. Một học sinh đoán rằng một thừa số nằm giữa 0,1 và 10, và lấy 5 làm giá trị. Trong trường hợp xấu nhất, giá trị này có thể sai một hệ số bao nhiêu? Bạn sẽ lấy giá trị nào?
3. Vì sao bạn không thể dùng @eq:fer-geomean cho một nhiệt độ tính bằng độ Celsius nằm giữa $\qty{-10}{°C}$ và $\qty{30}{°C}$?
:::
